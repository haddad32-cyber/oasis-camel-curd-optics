# Release notes

## v0.1.3 (draft, not released)

Adds a proposed **single-axis pendulum cradle** option for the bench, and a 10-minute water-and-gel repeatability test.

- New: `docs/PENDULUM_CRADLE_SPEC_AND_TEST_PROTOCOL.md` (geometry, drop-time check, parts, bench test with pass targets).
- New: `hardware/openscad/pendulum_cradle.scad` (cradle, weight arm, stanchion, stop post, marker post). **CAD drafted only**: not rendered to STL, sliced or printed.
- Changed: `kit/BOM.csv`, `kit/README.md` and `kit/index.html` list the extra parts and link the spec; `bench-kit-v1.zip` rebuilt.
- Unchanged: the optics code, the three modeled example videos, and revision 1 (hand-lifted stop), which stays as the fallback.

Status: research prototype. The cradle has not been built or measured, and the acceptance targets in the spec are goals, not results. Readings have still not been compared with a rheometer.

Before release: bump `version` in `products.yaml` (the `CITATION.cff` here is generated from it), render and check the CAD, then publish the release so Zenodo mints a new DOI. Do not publish until Hicham approves.
