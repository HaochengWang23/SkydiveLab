# Publish the release candidate

The portable ZIP under `dist/downloads/` is ready to upload to a new GitHub repository. It excludes local virtual environments, upstream downloads, internal handoff notes and Sites identity.

1. Create a new repository under the intended personal account or organization. Use `skydive-lab` unless the project name changes.
2. Extract the ZIP, review the author/team identity and third-party notices, then push its contents as the first commit. Avoid initializing unrelated README files in the destination.
3. To host with GitHub Pages, deploy `dist/` using an artifact-based workflow or another static host. No build step or npm installation is needed for the website.
4. Use `docs/RELEASE_NOTES_v0.1.0.md` as the release description. Attach the source ZIP and link the website.
5. Add actual autonomous-agent results when available. Do not relabel existing development records as Skydive scores.

Rebuild the downloadable source archive with `npm run release:source` whenever source files change. Then run `npm run check:site` before deployment.
