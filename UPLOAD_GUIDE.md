# Initialize the GitHub repository

Repository: https://github.com/thkaratsis/AEROVEX-Experimental-Racing-Platform

The package is a proposed v0.1.0 foundation. The existing README is expanded here; review before replacing it. No license has been selected. No real CAD or integrated simulation exists yet.

## Recommended: Git on Windows

1. Extract the ZIP. Open PowerShell in a separate working directory and clone the existing repository:
   `git clone https://github.com/thkaratsis/AEROVEX-Experimental-Racing-Platform.git`
2. Copy the *contents* of the extracted starter directory into the cloned repository (including `.github`, `.gitignore` and `.gitattributes`). Do not replace the `.git` folder. Review the existing README before accepting the replacement.
3. Run `git status`, `python -m unittest discover -s testing -v`, `git add -A`, and `git diff --cached --stat`. Review changes.
4. Run `git commit -m "Initialize AEROVEX project foundation v0.1.0"` and `git push origin main`.

Alternatively upload the extracted files/folders using GitHub's Add file → Upload files, preserving relative paths. Git is preferred for dotfiles and nested folders. Do not upload the ZIP itself as the repository content.

## Repository settings (manual)

- Settings → General → Social preview: upload `assets/branding/social_preview.png`.
- About → Edit: description and topics. Suggested topics: `robotics`, `rc-car`, `mechanical-engineering`, `vehicle-dynamics`, `freecad`, `webots`, `python`, `simulation`, `pcb-design`, `embedded-systems`.
- Keep Issues enabled. Suggested labels: mechanical, electronics, simulation, firmware, testing, documentation, design-review.
- Create a GitHub Project with Backlog / In progress / Validation / Done. Add initial tasks from ROADMAP.md.
- Optional: after commit, tag `v0.1.0` and create a release labeled **Concept foundation**. No claim of validated hardware.
- Do not add a LICENSE until the owner chooses terms. Name and logo have not been trademark-cleared.

## Next engineering task

Define the master sketch and rear differential. No purchases or printing at this stage.
