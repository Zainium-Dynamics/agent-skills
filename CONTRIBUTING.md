# Adding a skill

1. Fork the repo and add one folder: `skills/<your-skill-name>/`.
2. Put a `SKILL.md` at the top of that folder. It must start with frontmatter:

   ```markdown
   ---
   name: your-skill-name
   description: What the skill does and when an agent should use it.
   license: MIT
   ---
   ```

   `name` uses lowercase letters, digits and hyphens, at most 64 characters, and
   matches the folder name. `description` is at most 1024 characters.
3. Add any reference files or scripts the skill needs inside the same folder.
4. If the skill is someone else's work, keep their `LICENSE` file and credit them in
   the pull request. Only send skills whose license allows sharing.
5. Add a row for your skill to the table in `README.md`.
6. Open a pull request with one skill per pull request.

## Not accepted

- Skills for malware, cracking paid software, stealing data or getting around
  security controls you don't own.
- Scripts that download and run code from unpinned sources.

## AI disclosure

If AI helped you write the skill or the pull request, say so on the last line of
the pull request description, for example:
`AI Disclosure: drafted with Claude, checked by me.`

## After merge

A GitHub Action zips the new skill and posts it to `#agent-skills` on the Zainium
Dynamics Discord. Changes to an existing skill are posted again, marked "(updated)".
