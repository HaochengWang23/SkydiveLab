# Prepare the first public release

Source repository: https://github.com/HaochengWang23/SkydiveLab . Keep preview access aligned with the selected audience; enable public access only for an approved public release.

1. Keep the website, README.md, README.zh-CN.md, recordings and result records synchronized in the private repository.
2. Finish the review checklist in FIRST_RELEASE_CHECKLIST.md. Verify access to the preview and intended repository.
3. At the first public release, use v0.1.0 consistently in package.json, release title/tag, source archive filename/root and website download links. Internal preview versions are not prior public releases. Upstream/client versions retain their real values.
4. Rebuild the source ZIP with npm run release:source. Check that both READMEs, current media and records are included, and that local credentials, private traces and runtime downloads are excluded.
5. Run npm test and npm run check:site; inspect the actual homepage, demo playback, language links and task setup.
6. Use RELEASE_NOTES_v0.1.0.md after its final review. Change public access only when requested by the owner, then verify the public website/repository links.

Static hosting serves dist/. Live MuJoCo tasks need their local bridges; a static reference recording must not be labeled a remotely running robot. For GitHub Pages paths, build instrument assets using python3 scripts/build_instruments.py --base-path /SkydiveLab. Use no base-path argument for domain-root hosting.

The intended public website address is https://haochengwang23.github.io/SkydiveLab/ . The temporary private preview host is not the final address. GitHub Pages requires a compatible plan for a private source repository; website access is public on personal accounts. Select the intended audience before enabling Pages.

Frontend entry scripts, shared module imports and stylesheet links carry a matching asset revision query. Refresh it when changing shared frontend assets so existing visitors receive the update; it is a cache key, not the release version.
