# The Shadow Grimoire v3.0

1. Create a public repository named `shadow-grimoire` on GitHub.
2. Extract this ZIP and commit all files, including `.github/workflows`, to the `main` branch.
3. In Settings → Pages select GitHub Actions as source. In Actions run Deploy Pages.
4. Open the URL displayed by the deployment. Install from your browser if supported.
5. Export progress from the old version or manually enter levels. Browser storage is origin-specific.

## Monitoring
The daily workflow is provided but all external checks are disabled by default. Review each provider's terms and automated-access permissions before enabling it in `data/sources.json`. The script uses robots.txt and HEAD metadata only; it cannot reliably detect every guide change and does not fetch or rewrite guide content. Run Daily source monitoring manually once after configuring permissions. It writes a status report, commits it and deploys Pages. If branch protection prevents bot commits, adjust your workflow or use a review branch. No API keys are needed.

## Limitations
Original guide data is preserved from v2.3 and not reverified in this redesign. WoW icons are external CDN assets and require connectivity. The installed app uses an original skull SVG; the header uses the WoW Warlock class icon. Offline cache is available after successful hosted loading. Verify permissions for any external assets before public distribution. The standalone HTML has no service worker when opened via file://.

## v3.2
Endgame split into crafting and pre-raid gear; persistent tier and slot checklists. User-provided icon is remotely referenced because the build environment could not download it. Monitoring remains opt-in, not an automatic content rewrite.

## v3.4
All twelve general professions in a single expandable hub. Existing progress keys retained.

## v3.4.1
Overview uses the same standard Warlock class icon as the favicon. Cache version bumped.
