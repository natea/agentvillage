### Spek pages

[Spek](https://github.com/spekhq/spek) turns the `openspec/` folder into a single page you can read in a browser: the specs, and every active and archived change, each with its proposal, design, tasks and spec deltas as tabs. The `Spek pages` workflow (`.github/workflows/spek.yml`) publishes those pages on the fork's GitHub Pages site. It runs only in `natea/agentvillage`.

#### Where they are

- **The site:** <https://natea.github.io/agentvillage/> lists every published page.
- **A branch:** `https://natea.github.io/agentvillage/branches/<branch>/`, for example [`branches/fractal-boston-edition/`](https://natea.github.io/agentvillage/branches/fractal-boston-edition/).
- **main:** `https://natea.github.io/agentvillage/main/`, once main has an `openspec/` folder.

Each page shows the whole repository's OpenSpec as it is on that branch, so find a change by its name in the page's list of changes.

#### When they're published

- On every push that touches `openspec/`, the workflow or `scripts/publish-spek-page.py`, for that branch.
- From the Actions tab ("Spek pages", "Run workflow") for any branch.
- A branch gets a page only once it contains the workflow file.

#### What not to put in OpenSpec files

The fork and its pages are public. Keep secrets, tokens, internal hostnames and private details about people out of OpenSpec files.
