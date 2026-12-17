# Daily light prune — touched pages only

Run only against pages written or updated in this run's step 5. This is a cheap
sanity check, not the full-wiki sweep (`lab-wiki-weekly-prune` handles that).

For each touched page, check:

1. **Build passed for it** — already covered by SKILL.md step 6; don't re-check here.
2. **Every `[[wikilink]]` it added resolves** — a link to a slug that doesn't exist
   anywhere in `wiki/` is a defect the build may not catch as an error. If found,
   either fix (if it's an obvious typo of a real slug) or add a digest line.
3. **A status change has a source** — if this run moved a project's `status` (e.g.
   `prospective` → `active`), confirm step 5 added a line under that page's
   `## Decisions` citing today's meeting. If not, add it — a status change must
   never land without its source, per AGENTS.md section 5.6.
4. **The page is reachable from `wiki/index.md`** — a newly created page not yet
   linked from the index is a build-script job normally, but confirm the rebuild
   in step 6 actually added it; if `wiki/index.md` still looks unchanged for a
   page you know is new, that's a digest-worthy anomaly, not a silent pass.

Anything here that needs judgement (not a mechanical fix) goes in the same digest
as the confidentiality gate — one combined notification, not two.
