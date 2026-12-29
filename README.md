# PS5 14.42 Payload Archive

This repository records 46 patched PS5 14.42 artifacts and one separately
contributed build, `ps5-db-restore` v0.1.0. The historical survey classifies
102 entries, including 56 upstream entries.

## Release status

Automated publishing is paused. [v1.0-14.42](https://github.com/fabiangold/ps5-1442-payloads/releases/tag/v1.0-14.42)
is a historical snapshot. GitHub release immutability applies to future releases.

## Evidence and sources

| Reference | Contents |
| --- | --- |
| [Survey inventory](docs/CONFIRMED-14.42.md) | Static classifications from the December 29, 2026 survey |
| [Artifact provenance](SOURCE-NOTES.md) | Recorded versions, upstream commits, license evidence, and open items |
| [Changelog](CHANGELOG.md) | Repository history |
| [Repository maintenance](docs/MAINTENANCE.md) | Branch rules, documentation checks and evidence review |
| [License](LICENSE) | License for this repository. Upstream license evidence is listed per artifact. |

The survey records file inspection. A SHA-256 comparison checks a file against
its recorded digest. An upstream statement is reported evidence from that
project. Hardware confirmation requires a dated report naming the exact
artifact and scenario.

## Transfer tools

[FTP transfer status](docs/FTP-TRANSFER-STATUS.md) compares local and remote
file sizes and can watch an existing transfer from the command line.

## Report a problem

Use the [repository issue form](https://github.com/fabiangold/ps5-1442-payloads/issues/new?template=bug_report.yml)
for checksum, source, release, or documentation issues. Include the release tag
or commit, the exact filename, and what you expected to see.
