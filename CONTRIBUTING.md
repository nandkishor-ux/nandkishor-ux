# Maintaining the profile README

This repository powers the public [GitHub profile](https://github.com/nandkishor-ux). The README is the primary content; the images under `assets/code-pet/` provide the visual theme.

## Updating projects or skills

- Update the matching project description, repository link, and demo link in `README.md`.
- Keep all project claims supported by the linked repository and evaluation methodology. Preserve benchmark denominators, baselines, estimated-cost disclosures, and limitations.
- If updating a flagship metric or a skill, update the corresponding SVG and accessible alt text in the same pull request. The text version should remain useful when images are disabled.

## Editing theme assets

- Use self-contained SVGs with a viewBox, readable text, and meaningful titles/descriptions. Do not add scripts, tracking pixels, or external assets to the SVG files.
- Keep illustrations within the viewBox, use high-contrast colors, and ensure animation is decorative: the static first frame must still communicate all important information.
- Validate the XML locally before opening a pull request:

  ```sh
  python -c "from pathlib import Path; import xml.etree.ElementTree as ET; [ET.parse(p) for p in Path('assets/code-pet').glob('*.svg')]"
  ```

- Check the rendered README on GitHub at desktop and narrow widths, including the project-card links and section navigation. GitHub's image renderer may cache updates briefly.

## Automatic activity

The Code Pet device and contribution log are served by GitSkins. The project activity snapshot is separately updated by GitHub Actions from public repository metadata. Keep the source links and the distinction between repository activity and personal contribution counts intact.

## Before merging

- Verify that the diff only touches the intended content.
- Confirm that all repository and demo links remain correct and no project details or skills were accidentally removed.
- Do not commit secrets, personal information beyond the public profile, fabricated metrics, or misleading badges.
- Submit code changes and substantive automation changes for appropriate review; small documentation fixes can be handled separately.
