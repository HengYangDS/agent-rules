# Changelog

The format follows [Keep a Changelog](https://keepachangelog.com/), and versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Changed

- Own every workstation global rule document in `rules/`: move the reply form, record convention and Claude harness rules here and point host entries at them.
- Lock ETHOS `0.2.0` instead of `0.2.0-beta.18`, and converge the hook runtime to it.

### Fixed

- Confine guidance imports to the caller's home after resolving `..` and symlinks, accept `@~/` imports, and cover the size and empty-file refusals with tests.
- Refuse a symlink loop with one line instead of a traceback on Python 3.9, print home-relative import paths when HOME is a symlink, and test that the repository's own rules fit the delivery limit.
