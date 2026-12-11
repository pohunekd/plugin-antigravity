# Changelog

All notable changes to `pohunekd/plugin-antigravity` are recorded here.

## 0.1.1

- The supported upstream range runs to the next major: `[1.5.13, 2.0.0)`
  instead of `[1.5.13, 1.6.0)`, so every later `1.x` release is accepted and
  `2.0.0` is refused. The upstream lock in `compat/RELEASE` is unchanged
  (`1.5.16`); the detection rules and the corpus are unchanged.
- `scripts/smoke-agy.sh` checks the range shape: `below` must be the next
  major of `min`, so a bound at the next minor fails the smoke.

## 0.1.0

- Initial release of the Antigravity CLI runtime plugin (`pohunek.runtime.agy`,
  runtime id `agy`), detection-only, verified against Antigravity CLI 1.5.16
  and 1.5.13 with OSC 7501 program-status and screen detection.
