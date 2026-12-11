# Changelog

All notable changes to `pohunekd/plugin-antigravity` are recorded here.

## 0.1.1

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
