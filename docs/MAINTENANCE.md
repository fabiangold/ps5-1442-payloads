# Repository maintenance

Changes to `main` go through a pull request. The **docs** check must pass on
the current version before GitHub allows a merge. Automated publishing is
paused. The current release remains a historical snapshot.

## Documentation checks

The documentation workflow reads the tracked Markdown files, validates local
file links and heading anchors, and checks German and English spelling. It
also verifies the artifact inventory against the catalog and checks the
required fields in the issue form.

For local verification, use Python 3.12 and Node.js 24.

```sh
python -m pip install PyYAML==6.0.3 markdown-it-py==4.4.0
python tools/check-docs.py
npm ci --prefix .github/spellcheck --ignore-scripts
node .github/spellcheck/node_modules/cspell/bin.mjs lint --no-config-search -c .github/spellcheck/cspell.json --root . "**/*.md"
```

Add verified names and domain terms to the [spelling configuration](../.github/spellcheck/cspell.json).
Review each new word before adding it.

## Source and license evidence

Update the matching row in the [artifact inventory](../SOURCE-NOTES.md) when
an upstream commit or a license notice is confirmed. Link to evidence from
the recorded revision. Leave uncertain fields marked **Open**. File hashes,
source references and hardware reports document different things.
