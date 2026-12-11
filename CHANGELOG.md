# Changelog

All notable changes to `pohunekd/plugin-antigravity` are recorded here.

## 0.1.1

- The CI and release workflows and `CORE_TAG` move from core v0.44.0 to
  v0.46.1: the v0.46.1 workflow provisions the pinned libghostty-vt for the
  nightly row, and its kit polls the screen until it is non-empty instead of
  reading it once too early, which made the v0.44.0 release row fail with
  "the session screen stayed empty".
- The supported upstream range is `[1.5.13, 2.0.0)`: every later minor of the
  current major is supported and `2.0.0` is refused, instead of stopping at the
  next minor (`1.6.0`) until captures of a newer release pass. The descriptor,
  `compat/RELEASE` and `compat/compatibility-lock.json` state the same range,
  and the smoke script checks that it runs to the next major
  (Refs zajca/pohunek#2825).

## 0.1.0

- Initial release of the Antigravity CLI runtime plugin (`pohunek.runtime.agy`,
  runtime id `agy`), detection-only, verified against Antigravity CLI 1.5.16
  and 1.5.13 with OSC 7501 program-status and screen detection.
