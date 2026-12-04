# `suspicious-non-cryptographic-random-usage` (`S311`)

```toml
target-version = "py315"
lint.select = ["S311"]
```

## Generators and references

`SystemRandom` is accepted, while the ordinary pseudo-random generators are reported.

```py
import os
import random

import a_lib

random.SystemRandom()

# snapshot: suspicious-non-cryptographic-random-usage
random.Random()
```

```snapshot
error[S311]: Standard pseudo-random generators are not suitable for cryptographic purposes
 --> src/mdtest_snippet.py:9:1
  |
9 | random.Random()
  | ^^^^^^^^^^^^^^^
```

Other pseudo-random generator methods are reported; unrelated random functions are accepted.

```py
# error: 1 [suspicious-non-cryptographic-random-usage]
random.random()
# error: 1 [suspicious-non-cryptographic-random-usage]
random.randrange()
# error: 1 [suspicious-non-cryptographic-random-usage]
random.randint()
# error: 1 [suspicious-non-cryptographic-random-usage]
random.choice()
# error: 1 [suspicious-non-cryptographic-random-usage]
random.choices()
# error: 1 [suspicious-non-cryptographic-random-usage]
random.uniform()
# error: 1 [suspicious-non-cryptographic-random-usage]
random.triangular()
# error: 1 [suspicious-non-cryptographic-random-usage]
random.randbytes()

os.urandom()
a_lib.random()
```

Preview also reports references to insecure generators.

```py
# https://github.com/astral-sh/ruff/issues/15522
# snapshot(preview): suspicious-non-cryptographic-random-usage
map(random.randrange, [])
# error(preview): 7 [suspicious-non-cryptographic-random-usage]
foo = random.randrange
```

```snapshot
error[S311]: Standard pseudo-random generators are not suitable for cryptographic purposes
  --> src/mdtest_snippet.py:31:5
   |
31 | map(random.randrange, [])
   |     ^^^^^^^^^^^^^^^^
```
