# Agent Skills

Skills for AI coding agents such as Claude Code and Codex, collected by the
[Zainium Dynamics](https://zainiumdynamics.tech) community.

A skill is a folder with a `SKILL.md` file: instructions, and sometimes scripts or
reference files, that an agent loads when a task needs them.

## Skills

| Skill | What it does | From | License |
| --- | --- | --- | --- |
| [avoid-ai-tells](skills/avoid-ai-tells) | Finds the patterns that make writing read as AI-made and helps rewrite them. Based on Wikipedia's "Signs of AI writing". | Ali Zain | MIT (this repo) |
| [lean-coding](skills/lean-coding) | Habits for AI-written code: check real APIs instead of guessing, no dead or placeholder code, research new features in a file, and prove it runs before calling it done. | Ali Zain | MIT (this repo) |
| [improve](skills/improve) | Reads a whole codebase like a senior reviewer and writes ranked, self-contained plans for another agent to carry out. Never edits code itself. | [shadcn](https://github.com/shadcn) | MIT |
| [reverse-engineer](skills/reverse-engineer) | Uses [REA](https://github.com/morluto/rea) 6.5.0 to study apps, binaries, JavaScript bundles and browser behavior you are allowed to study, then rebuild and test a feature. | [morluto](https://github.com/morluto) | MIT |
| [security-audit](skills/security-audit) | Source-first security review for code, APIs, CLI tools, libraries and daemons, with evidence, safe reproduction and the smallest fix. | Cloudflare | MIT |

## Install

### Claude Code

Copy a skill folder into your personal skills folder:

```sh
git clone https://github.com/Zainium-Dynamics/agent-skills
cp -r agent-skills/skills/improve ~/.claude/skills/
```

To share a skill with everyone working on one project, put it in that project's
`.claude/skills/` folder instead.

### Other agents

Any agent that reads the `SKILL.md` format can use these folders. Check your agent's
docs for where it looks for skills.

### From Discord

Every skill is also posted as a zip in `#agent-skills` on the Zainium Dynamics
Discord. Unzip it into your skills folder.

## Add a skill

Open a pull request that adds one folder under `skills/`. See
[CONTRIBUTING.md](CONTRIBUTING.md) for the rules. Once it is merged, a GitHub Action
posts the skill's zip to `#agent-skills` on Discord by itself.

## License

Each skill keeps the license in its own folder. Everything without its own license,
including the tools in `tools/`, is under the [MIT license](LICENSE).
