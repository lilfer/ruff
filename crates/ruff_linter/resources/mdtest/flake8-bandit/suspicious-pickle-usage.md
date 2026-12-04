# `suspicious-pickle-usage` (`S301`)

```toml
target-version = "py315"
lint.select = ["S301"]
```

## Calls and references

Calling a pickle deserializer is reported.

```py
import pickle

# snapshot: suspicious-pickle-usage
pickle.loads()
```

```snapshot
error[S301]: `pickle` and modules that wrap it can be unsafe when used to deserialize untrusted data, possible security issue
 --> src/mdtest_snippet.py:4:1
  |
4 | pickle.loads()
  | ^^^^^^^^^^^^^^
```

Preview also reports references passed as callbacks or assigned to names.

```py
# https://github.com/astral-sh/ruff/issues/15522
# snapshot(preview): suspicious-pickle-usage
map(pickle.load, [])
# error(preview): 7 [suspicious-pickle-usage]
foo = pickle.load
```

```snapshot
error[S301]: `pickle` and modules that wrap it can be unsafe when used to deserialize untrusted data, possible security issue
 --> src/mdtest_snippet.py:7:5
  |
7 | map(pickle.load, [])
  |     ^^^^^^^^^^^
```
