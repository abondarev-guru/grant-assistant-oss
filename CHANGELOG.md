# Changelog

All notable changes to `grant-assistant-oss` will be documented in this
file. Format loosely follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the
project adheres to
[Semantic Versioning](https://semver.org/spec/v2.0.0.html) from v1.0.

## [Unreleased]

### Added
- `SECURITY.md` describing how to report a vulnerability.
- `CHANGELOG.md` (this file).

## [0.1.0a1] — initial alpha

### Added
- Declarative donor adapter framework (`Donor`, `DonorSection`,
  `RubricCriterion`).
- Two reference donor adapters: House of Europe; generic EU Horizon
  Europe RIA.
- Stub LLM client so the pipeline can be exercised end-to-end without
  any LLM provider configured.
- CLI commands: `draft`, `match`, `logframe`, `donors`.
- Smoke tests against the stub client.
- CI workflow (Python 3.10 / 3.11 / 3.12).
- Issue templates for bug reports, donor template requests, and pilot
  feedback.
- Contributing guide aimed at non-developer subject-matter
  contributors.
