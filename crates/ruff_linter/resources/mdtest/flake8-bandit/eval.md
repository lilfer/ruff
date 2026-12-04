# `eval` (`S307`)

```toml
target-version = "py315"
lint.select = ["S307"]
```

## Calls and references

Calls to the builtin `eval` are reported.

```py
import os

# snapshot: eval
print(eval("1+1"))  # S307
```

```snapshot
error[S307]: Use of possibly insecure function; consider using `ast.literal_eval`
 --> src/mdtest_snippet.py:4:7
  |
4 | print(eval("1+1"))  # S307
  |       ^^^^^^^^^^^
```

A second builtin call is reported, while an unrelated method named `eval` is accepted.

```py
# error: 7 [eval]
print(eval("os.getcwd()"))  # S307


class Class(object):
    def eval(self):
        print("hi")

    def foo(self):
        self.eval()
```

Preview also reports references to the builtin, including callbacks.

```py
# https://github.com/astral-sh/ruff/issues/15522
# snapshot(preview): eval
map(eval, [])
# error(preview): 7 [eval]
foo = eval
```

```snapshot
error[S307]: Use of possibly insecure function; consider using `ast.literal_eval`
  --> src/mdtest_snippet.py:17:5
   |
17 | map(eval, [])
   |     ^^^^
```
