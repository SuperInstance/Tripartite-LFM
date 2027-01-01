# gcode-diff 0.1.0 results

Date: 2027-01-01. `publish = false`. This lane does not publish.

PRE-REGISTRATION.md sha256
`ee1724e16f4e605720519879e0f69e75f5d331fd50011390742d0ad811db26d3`,
frozen 2027-01-01T05:06:55Z before the first `cargo test`. The freeze
file was not edited after measuring.

Readiness: **NOT-READY**. Frozen K2 failed on the first run and on every
later run. The fixture and the expected row were not retuned.

## Organs [verified-by-fetch]

- camel-codec 0.1.3, checksum `b4bd90c53fe77f62748065ce1aabef46f1e7dc06f5bb81bc7a310edea1bb25c5`
- continued-fractions 0.1.2, checksum `436311878481ead219168808b9553f9f3669f19e6580735b86eb4946724070fc`
- camel-exact 0.2.0, checksum `1f8e3ff77b21d751b4833a1ae4822b7e8612292c73ae9120989322fff6a9dd93`
- gcode-diff name: crates.io HTTP 404

camel-codec 0.1.3 resolves camel-exact 0.1.2. This crate also depends on
camel-exact 0.2.0. The two `Rat` types do not unify. Endpoints are
converted by numerator and denominator before the camel-codec line
witness. Lockfile version 3 contains both camel-exact versions.

## Kills [measured]

| ID | Verdict | Denominators |
| --- | --- | --- |
| K1 | HELD | `changed+added+removed = 0/5` |
| K2 | FAILED | planted line localized `1/1`, but records `2/1`. Expected exactly one `Changed` record. |
| K3 | HELD | canonical bytes `2/2`, digest `2/2` |
| K4 | HELD | `refused_at_line = 4/4` |
| K5 | HELD | `changed+added+removed = 0/5` |

K2 first-run canonical diff, not retuned:

```
changed left_line=4 right_line=4 linear x=10/1 y=21/4 z=5/1 cx=- cy=- feed=100/1 -> linear x=10/1 y=11/2 z=5/1 cx=- cy=- feed=100/1
changed left_line=5 right_line=5 arc_cw x=15/1 y=41/4 z=5/1 cx=15/1 cy=21/4 feed=100/1 -> arc_cw x=15/1 y=41/4 z=5/1 cx=15/1 cy=11/2 feed=100/1
```

The planted edit is on line 4: `Y5.25` (`21/4`) to `Y5.50` (`11/2`).
Under the frozen rule, arc centre is start plus I/J. Line 5 therefore
changes centre Y from `21/4` to `11/2` even though the arc endpoint is
unchanged. The frozen K2 row required exactly one record. That row
missed. The fixture was not rewritten.

## Gates [measured]

- stable `cargo test --locked`: kill suite `5/6` passed, K2 failed.
  README doctest `1/1` passed when run as `--doc`.
- rustc 1.70.0 `cargo test --locked`: same `5/6`, K2 failed. Doctest `1/1`.
- `cargo +1.101.0 clippy --all-targets -- -D warnings`: clean after
  behavior-preserving repairs (iterator loop, range pattern, boxed
  `Record` fields).
- `cargo +1.101.0 fmt --check`: clean.
- Lock stayed version 3.

## Boundary

Named subset only. STEP, 5-axis, cutter compensation, full RS-274, and
M/S/T motion semantics stay [design]. G2/G3 comparison is direction,
absolute endpoint, and absolute centre. Full arc interpolation is not
claimed.

## Blast radius

New crate. No consumers. Scratch print of the K2 pair was done under
`/home/proart/tmp`. No estate tree was edited.
