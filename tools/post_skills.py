#!/usr/bin/env python3
"""Post new or changed skills to the #agent-skills channel on Discord.

Runs in GitHub Actions after a push to the default branch. For every skill
folder under skills/ that the push added or changed, it builds <name>.zip and
sends it through a Discord webhook with the skill's name, description, license
and a link to its folder on GitHub.

Environment:
    DISCORD_WEBHOOK_URL  webhook of the #agent-skills channel (a secret)
    BEFORE, AFTER        commit range of the push; BEFORE may be empty
    SKILLS               space-separated skill names to post instead of the
                         push range (used by manual runs)
    REPO_URL             https://github.com/<owner>/<repo>
    BRANCH               branch the links point to
"""

from __future__ import annotations

import io
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
import uuid
import zipfile
from pathlib import Path

SKILLS_DIR = Path("skills")
MAX_UPLOAD_BYTES = 10 * 1024 * 1024  # Discord's attachment limit for servers without boosts
MAX_DESCRIPTION = 500
USER_AGENT = "agent-skills-poster (https://github.com/Zainium-Dynamics/agent-skills, 1.0)"
ZERO_SHA = "0" * 40
FIELD_RE = re.compile(r"^([A-Za-z_][\w-]*):\s*(.*)$")
BLOCK_SCALARS = {">", ">-", ">+", "|", "|-", "|+"}
COPYRIGHT_RE = re.compile(r"^Copyright\s+(?:\(c\)|©)?\s*[\d\s,\-–]+\s+(.+)$", re.IGNORECASE)


def scalar(value: str) -> str:
    """Unquote a YAML scalar. Double-quoted values may hold escapes such as \\n."""
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] == '"':
        try:
            return json.loads(value).strip()
        except json.JSONDecodeError:
            return value[1:-1].strip()
    if len(value) >= 2 and value[0] == value[-1] == "'":
        return value[1:-1].replace("''", "'").strip()
    return value


def frontmatter(skill_md: Path) -> dict[str, str]:
    """Read a SKILL.md frontmatter block.

    Top-level keys come back as-is, block scalars (description: >) are joined
    into one line, and keys one level under a mapping come back as
    "parent.child" (metadata.author).
    """
    lines = skill_md.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError(f"{skill_md} has no frontmatter block")
    fields: dict[str, str] = {}
    block_key = parent = None
    child_indent = 0
    for line in lines[1:]:
        if line.strip() == "---":
            return fields
        if line[:1].isspace():
            indent = len(line) - len(line.lstrip())
            if block_key:
                fields[block_key] = f"{fields[block_key]} {line.strip()}".strip()
            elif parent and (match := FIELD_RE.match(line.strip())):
                child_indent = child_indent or indent
                if indent == child_indent:
                    fields[f"{parent}.{match[1]}"] = scalar(match[2])
            continue
        block_key = parent = None
        child_indent = 0
        match = FIELD_RE.match(line)
        if not match:
            continue
        value = match[2].strip()
        if value in BLOCK_SCALARS:
            block_key = match[1]
            fields[block_key] = ""
        elif value:
            fields[match[1]] = scalar(value)
        else:
            parent = match[1]
    raise ValueError(f"{skill_md} has an unclosed frontmatter block")


def changed_skills(before: str, after: str) -> list[str]:
    diff = subprocess.run(
        ["git", "diff", "--name-only", before, after, "--", str(SKILLS_DIR)],
        check=True, text=True, capture_output=True,
    ).stdout.split()
    names = {Path(p).parts[1] for p in diff if len(Path(p).parts) > 2}
    return sorted(n for n in names if (SKILLS_DIR / n / "SKILL.md").is_file())


def build_zip(name: str) -> bytes:
    """Zip skills/<name>/ as <name>/..., in a stable order."""
    buf = io.BytesIO()
    root = SKILLS_DIR / name
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(p for p in root.rglob("*") if p.is_file()):
            archive.write(path, Path(name) / path.relative_to(root))
    return buf.getvalue()


def license_file_info(name: str) -> tuple[str | None, str | None]:
    """Return (license, holder) from skills/<name>/LICENSE, e.g. ("MIT", "Cloudflare, Inc.")."""
    path = SKILLS_DIR / name / "LICENSE"
    if not path.is_file():
        return None, None
    lines = [l.strip() for l in path.read_text(encoding="utf-8", errors="replace").splitlines() if l.strip()]
    license_name = lines[0].removesuffix(" License") if lines else None
    holder = next((m[1] for l in lines[:5] if (m := COPYRIGHT_RE.match(l))), None)
    return license_name, holder


def message(name: str, fields: dict[str, str], new: bool, repo_url: str, branch: str) -> str:
    description = fields.get("description", "")
    if len(description) > MAX_DESCRIPTION:
        description = description[: MAX_DESCRIPTION - 3].rsplit(" ", 1)[0] + "..."
    file_license, holder = license_file_info(name)
    author = fields.get("author") or fields.get("metadata.author") or holder
    lines = [f"**{name}**{'' if new else ' (updated)'}", description]
    details = []
    if author:
        details.append(f"By: {author}")
    details.append(f"License: {fields.get('license') or file_license or 'see the repository license'}")
    lines.append(" · ".join(details))
    lines.append(f"<{repo_url}/tree/{branch}/skills/{name}>")
    return "\n".join(lines)


def post(webhook: str, content: str, filename: str | None, data: bytes | None) -> None:
    payload = {"content": content, "allowed_mentions": {"parse": []}}
    boundary = uuid.uuid4().hex
    parts = [
        f"--{boundary}\r\nContent-Disposition: form-data; name=\"payload_json\"\r\n"
        "Content-Type: application/json\r\n\r\n".encode() + json.dumps(payload).encode() + b"\r\n"
    ]
    if data is not None:
        parts.append(
            f"--{boundary}\r\nContent-Disposition: form-data; name=\"files[0]\"; filename=\"{filename}\"\r\n"
            "Content-Type: application/zip\r\n\r\n".encode() + data + b"\r\n"
        )
    body = b"".join(parts) + f"--{boundary}--\r\n".encode()
    headers = {"Content-Type": f"multipart/form-data; boundary={boundary}", "User-Agent": USER_AGENT}
    url = webhook + ("&" if "?" in webhook else "?") + "wait=true"
    for _ in range(5):
        req = urllib.request.Request(url, data=body, method="POST", headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=60):
                return
        except urllib.error.HTTPError as err:
            if err.code != 429:
                raise RuntimeError(f"Discord answered {err.code}: {err.read()[:300]!r}") from None
            retry_after = float(json.loads(err.read() or b"{}").get("retry_after", 1))
            time.sleep(retry_after + 0.5)
    raise RuntimeError("Discord kept rate limiting the webhook")


def main() -> int:
    repo_url = os.environ["REPO_URL"]
    branch = os.environ["BRANCH"]
    before = os.environ.get("BEFORE", "")
    manual = bool(os.environ.get("SKILLS", "").strip())

    if not manual and (not before or before == ZERO_SHA):
        print("First push of the branch; nothing to announce.")
        return 0
    webhook = os.environ.get("DISCORD_WEBHOOK_URL", "")
    if not webhook:
        print("DISCORD_WEBHOOK_URL is not set; add it as a repository secret.", file=sys.stderr)
        return 2

    if manual:
        names = os.environ["SKILLS"].split()
        missing = [n for n in names if not (SKILLS_DIR / n / "SKILL.md").is_file()]
        if missing:
            print(f"No such skill: {', '.join(missing)}", file=sys.stderr)
            return 2
        new_names = set(names)
    else:
        names = changed_skills(before, os.environ["AFTER"])
        existed_before = subprocess.run(
            ["git", "ls-tree", "--name-only", before, f"{SKILLS_DIR}/"],
            check=True, text=True, capture_output=True,
        ).stdout.split()
        new_names = {n for n in names if f"{SKILLS_DIR}/{n}" not in existed_before}

    if not names:
        print("No skill folders changed.")
        return 0

    for name in names:
        fields = frontmatter(SKILLS_DIR / name / "SKILL.md")
        text = message(name, fields, name in new_names, repo_url, branch)
        data = build_zip(name)
        if len(data) > MAX_UPLOAD_BYTES:
            post(webhook, text + "\n(Too big to attach; download it from GitHub.)", None, None)
        else:
            post(webhook, text, f"{name}.zip", data)
        print(f"Posted {name} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
