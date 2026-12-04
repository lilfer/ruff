# `suspicious-telnetlib-usage` (`S312`)

```toml
target-version = "py315"
lint.select = ["S312"]
```

## Construction and references

Constructing a Telnet client is reported.

```py
from telnetlib import Telnet

# snapshot: suspicious-telnetlib-usage
Telnet("localhost", 23)
```

```snapshot
error[S312]: Telnet is considered insecure. Use SSH or some other encrypted protocol.
 --> src/mdtest_snippet.py:4:1
  |
4 | Telnet("localhost", 23)
  | ^^^^^^^^^^^^^^^^^^^^^^^
```

Preview also reports references to the constructor.

```py
# https://github.com/astral-sh/ruff/issues/15522
# snapshot(preview): suspicious-telnetlib-usage
map(Telnet, [])
# error(preview): 7 [suspicious-telnetlib-usage]
foo = Telnet
```

```snapshot
error[S312]: Telnet is considered insecure. Use SSH or some other encrypted protocol.
 --> src/mdtest_snippet.py:7:5
  |
7 | map(Telnet, [])
  |     ^^^^^^
```

A qualified reference is reported only in preview.

```py
import telnetlib

# snapshot(preview): suspicious-telnetlib-usage
_ = telnetlib.Telnet
```

```snapshot
error[S312]: Telnet is considered insecure. Use SSH or some other encrypted protocol.
  --> src/mdtest_snippet.py:13:5
   |
13 | _ = telnetlib.Telnet
   |     ^^^^^^^^^^^^^^^^
```

A constructor call inside an annotation is reported, but a bare annotation is accepted.

```py
from typing import Annotated

# snapshot: suspicious-telnetlib-usage
foo: Annotated[Telnet, telnetlib.Telnet()]


def _() -> Telnet: ...
```

```snapshot
error[S312]: Telnet is considered insecure. Use SSH or some other encrypted protocol.
  --> src/mdtest_snippet.py:17:24
   |
17 | foo: Annotated[Telnet, telnetlib.Telnet()]
   |                        ^^^^^^^^^^^^^^^^^^
```
