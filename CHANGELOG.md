# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/): patch for limit, note or link
fixes, minor for new fields or a limit Google changed, major for changed
ids or file formats.

## [1.0.0] - 2026-12-18

### Added

- Limits and rules of 26 Google Business Profile fields, each with the
  limit or size, the format, what is not allowed or may lead to removal or
  suspension, recommendations with a source (Google guideline or public
  study with author and year), Help Center links and the date of the
  check, in Portuguese, English and Spanish.
- A list of limits, features and sources evaluated and left out, with the
  reason.
- `data/campos.json` as the single source, `data/campos.csv` and
  `data/recomendacoes.csv` generated from it, and `scripts/build.py`,
  which validates the data and writes the tables of the three READMEs.
- A GitHub Actions workflow that runs `python scripts/build.py --check` on
  every push and pull request.
