# Publish-flow lessons (living doc, root)

- 2026-12-30 (udg-verifier): `rsync --exclude fixtures` drops NESTED tests/fixtures/ -> published 0.1.0 test-suite fails standalone. Version immutability -> 0.1.1 republish. FIX: /home/proart/publish_helper.sh - anchored filters (-f '/target/'), full gates on the STAGED copy, tarball `tests/` count printed BEFORE publish. Rule: staged-copy test counts must EQUAL working-tree counts; a 5-vs-3 delta is the bug signal.
- Earlier pattern (camel-codec): .orig files breaking packaging - same family: staging-tree drift between tested tree and published tarball.
- crates.io accepts >200-char descriptions; the <=200/<=5 rules are KEYWORDS. (measured today)
- Repo snapshot always from the PUBLISHED tarball (byte-identity law), never from the working dir.
