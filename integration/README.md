# Website review packet

Checked on 2 December 2026. The proposed public repository is `haddad32-cyber/oasis-camel-curd-optics` and the proposed route is `/products/camel-curd-optics/`. Both public requests returned HTTP 404. The public GitHub check cannot see an undisclosed private name. The live product registry contained eight unique IDs and eight unique normalized product paths. None matched the proposal. No repository, PR, production asset or Worker route was created by these checks.

## Where the entries belong

| Surface | Observed owner | Review file |
| --- | --- | --- |
| Research directory and repository list | The small public website repository requests independent projects, a README link and an entry in `animal-monitoring/index.html`. Its main tree contained the directory and no deployed catalog. The one open PR, #2, proposes an older site import. | `research-directory.patch` adds the two links in the existing format. |
| Product files and base homepage | The production source checkout identified by the website repository contains `public/`, an adding-a-product guide and the `oasis-agritech-project-catalog` Cloudflare configuration for both bare and www domains. Its base registry contained PTADSP, Fish, Chicken, PivotEye and Hatch. | Copy this project's `website/products/camel-curd-optics/` to `public/products/camel-curd-optics/` in a disposable review copy. `origin-catalog.patch` adds one registry entry and its static cup illustration. |
| Shared resources served at runtime | Drumline's route configuration intercepts both hostnames' `/data/products.json*` and `/assets/js/home.js*` as well as its own product prefix. Its current Worker fetches upstream and adds Drumline, Wool Ridge and Kid Call plus their homepage visuals. | The patch targets the upstream base. The same shared-resource routes continue serving all projects. No additional Worker registration is needed. |

The live homepage script fetches the registry, uses its visual key and links the kit to `#build`. Its unknown-visual fallback draws thermal livestock. The small cup illustration in the origin patch gives this instrument its own recognizable schematic. The live research-directory URL returned the same HTML bytes as the homepage. The research-directory patch becomes visible in its repository when merged. The homepage integration is a separate release.

The Drumline page uses English, a skip link, a compact header, an immediate lab, an explanation of the decision, an evidence section and a build kit. Its project typography uses Unbounded and IBM Plex Sans/Mono. PivotEye supplies a replayable simulated field, a printable kit, bench checks and explicit first-season calibration work. These are precedents for the offline experiment and separate physical validation in this project.

Source references: [website README](https://github.com/haddad32-cyber/oasisagritech-website/blob/958f325d9d279c098d9edb78bb8c54055ea4f2c9/README.md), [website ownership notes](https://github.com/haddad32-cyber/oasisagritech-website/blob/958f325d9d279c098d9edb78bb8c54055ea4f2c9/CLAUDE.md), [open PR #2](https://github.com/haddad32-cyber/oasisagritech-website/pull/2), [Drumline page source](https://github.com/haddad32-cyber/oasis-drumline/blob/97ee019af95079263664072749324473dc48c731/website/products/drumline/index.html), [Drumline route configuration](https://github.com/haddad32-cyber/oasis-drumline/blob/97ee019af95079263664072749324473dc48c731/website/worker/wrangler.json), [active merge logic in source](https://github.com/haddad32-cyber/oasis-drumline/blob/97ee019af95079263664072749324473dc48c731/website/worker/src/index.js), [PivotEye README](https://github.com/haddad32-cyber/oasis-pivoteye/blob/98cde3198903adaffffd6d22d530294c9e43de6c/README.md), [live catalog](https://oasisagritech.org/data/products.json), [live homepage renderer](https://oasisagritech.org/assets/js/home.js).

## Reproduce the review

Use a disposable copy of each target. In the commands below `$kit` is the absolute path to this project's root and `$drumline` is the absolute path to the Drumline checkout. The website-directory patch was checked against `958f325d9d279c098d9edb78bb8c54055ea4f2c9`; the origin patch was checked against `a4ddf3320f9f036c8fe6ee28e1827b685418efd0`. The origin stores its JSON blob with CRLF and its JavaScript with LF. Preserve the patch bytes.

In the research-directory copy:

```powershell
git apply --check "$kit/integration/research-directory.patch"
git apply "$kit/integration/research-directory.patch"
```

In the origin copy:

```powershell
git apply --check "$kit/integration/origin-catalog.patch"
git apply "$kit/integration/origin-catalog.patch"
Copy-Item "$kit/website/products/camel-curd-optics" public/products -Recurse
node "$kit/integration/check-overlay.mjs" . "$drumline"
python tools/build_kits.py
npm test
```

Both patch applicability checks passed. The coexistence check exercised the actual Worker JavaScript with a local upstream response. The composed registry contained nine unique IDs and routes, with a single Camel Curd Optics entry. Running the merge twice preserved the registry and all four project-specific renderer functions. This test is local. Public responses and checked-in configurations provide evidence about routing; the authenticated Cloudflare configuration and a new deployment were outside this review.

The product directory was copied into a fresh archive of the base site and its kit was rebuilt with the site's own tool. The origin's `npm test` passed all 28 Node tests, its existing device-kit suites, and its deterministic kit rebuild check. The Node checks covered the new page, BOM, kit download and local links.

The future GitHub link in the directory patch resolves after an authorized owner creates the named public repository. Before releasing those links, recheck the live ID and normalized URL, open the remote repository and product route, and confirm the page title, kit download and homepage entry. A generic 200 response can be a fallback page.
