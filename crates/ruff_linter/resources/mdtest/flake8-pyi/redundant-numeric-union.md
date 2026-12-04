# `redundant-numeric-union` (`PYI041`)

```toml
target-version = "py311"

[lint]
select = ["PYI041"]
```

## Ordinary parameter annotations

Numeric unions are redundant when they are used only for static typing.

```py
def function(value: int | float) -> None: ...  # error: [redundant-numeric-union]
```

## Single-dispatch registrations

The first annotated parameter determines the concrete types registered at runtime, so its numeric
union is not redundant.

```py
import functools

@functools.singledispatch
def dispatch(value: object) -> None: ...

@dispatch.register
def _(value: int | float) -> None: ...
```

## Generic single-dispatch functions

The generic function's annotation does not register concrete types, so its numeric union remains
redundant even when a registered implementation needs the same union.

```py
import functools

@functools.singledispatch
def dispatch(value: int | float) -> None: ...  # error: [redundant-numeric-union]

@dispatch.register
def _(value: int | float) -> None: ...
```

## Other parameters of registered functions

Numeric unions remain redundant for parameters that do not determine dispatch registration.

```py
import functools

@functools.singledispatch
def dispatch(value: object) -> None: ...

@dispatch.register
def _(value: float | complex, other: int | float) -> None: ...  # snapshot: redundant-numeric-union
```

```snapshot
error[PYI041]: Use `float` instead of `int | float`
 --> src/mdtest_snippet.py:7:38
  |
7 | def _(value: float | complex, other: int | float) -> None: ...  # snapshot: redundant-numeric-union
  |                                      ^^^^^^^^^^^
help: Remove redundant type
  |
6 | @dispatch.register
  - def _(value: float | complex, other: int | float) -> None: ...  # snapshot: redundant-numeric-union
7 + def _(value: float | complex, other: float) -> None: ...  # snapshot: redundant-numeric-union
  |
```

## Single-dispatch method registrations

The dispatch parameter comes after the unannotated instance parameter.

```py
import functools

class Dispatch:
    @functools.singledispatchmethod
    def dispatch(self, value: object) -> None: ...

    @dispatch.register
    def _(self, value: int | float) -> None: ...
```

## Explicit single-dispatch registrations

An explicit registration does not inspect the implementation's parameter annotation.

```py
import functools

@functools.singledispatch
def dispatch(value: object) -> None: ...

@dispatch.register(int | float)
def _(value: int | float) -> None: ...  # error: [redundant-numeric-union]
```

## Stub annotations

Registered dispatch implementations retain their numeric unions in stub files as well.

```pyi
import functools

@functools.singledispatch
def dispatch(value: object) -> None: ...

@dispatch.register
def _(value: int | float) -> None: ...
```

## Numeric parameter unions

```toml
target-version = "py315"
lint.select = ["PYI041"]
```

### Python annotations

Type aliases and accepted unions remain unchanged. Numeric parameter unions are checked in both stable and preview modes.

```py
from typing import (
    TYPE_CHECKING,
    Union,
)

from typing_extensions import (
    TypeAlias,
)

TA0: TypeAlias = int
TA1: TypeAlias = int | float | bool
TA2: TypeAlias = Union[int, float, bool]


def good1(arg: int) -> int | bool: ...


def good2(arg: int, arg2: int | bool) -> None: ...
```

Ruff removes redundant numeric members while retaining unrelated union members and the original annotation syntax.

```py
# snapshot: redundant-numeric-union
def f0(arg1: float | int) -> None: ...


# snapshot: redundant-numeric-union
def f1(arg1: float, *, arg2: float | list[str] | type[bool] | complex) -> None: ...


# snapshot: redundant-numeric-union
def f2(arg1: int, /, arg2: int | int | float) -> None: ...


# snapshot: redundant-numeric-union
def f3(arg1: int, *args: Union[int | int | float]) -> None: ...


# error: 24 [redundant-numeric-union] "Use `float` instead of `int | float`"
async def f4(**kwargs: int | int | float) -> None: ...
```

```snapshot
error[PYI041]: Use `float` instead of `int | float`
  --> src/mdtest_snippet.py:20:14
   |
20 | def f0(arg1: float | int) -> None: ...
   |              ^^^^^^^^^^^
help: Remove redundant type
   |
19 | # snapshot: redundant-numeric-union
   - def f0(arg1: float | int) -> None: ...
20 + def f0(arg1: float) -> None: ...
21 |
   |


error[PYI041]: Use `complex` instead of `float | complex`
  --> src/mdtest_snippet.py:24:30
   |
24 | def f1(arg1: float, *, arg2: float | list[str] | type[bool] | complex) -> None: ...
   |                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove redundant type
   |
23 | # snapshot: redundant-numeric-union
   - def f1(arg1: float, *, arg2: float | list[str] | type[bool] | complex) -> None: ...
24 + def f1(arg1: float, *, arg2: list[str] | type[bool] | complex) -> None: ...
25 |
   |


error[PYI041]: Use `float` instead of `int | float`
  --> src/mdtest_snippet.py:28:28
   |
28 | def f2(arg1: int, /, arg2: int | int | float) -> None: ...
   |                            ^^^^^^^^^^^^^^^^^
help: Remove redundant type
   |
27 | # snapshot: redundant-numeric-union
   - def f2(arg1: int, /, arg2: int | int | float) -> None: ...
28 + def f2(arg1: int, /, arg2: float) -> None: ...
29 |
   |


error[PYI041]: Use `float` instead of `int | float`
  --> src/mdtest_snippet.py:32:26
   |
32 | def f3(arg1: int, *args: Union[int | int | float]) -> None: ...
   |                          ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove redundant type
   |
31 | # snapshot: redundant-numeric-union
   - def f3(arg1: int, *args: Union[int | int | float]) -> None: ...
32 + def f3(arg1: int, *args: float) -> None: ...
33 |
   |
```

```py
# snapshot: redundant-numeric-union
def f5(arg1: int, *args: Union[int, int, float]) -> None: ...


# snapshot: redundant-numeric-union
def f6(arg1: int, *args: Union[Union[int, int, float]]) -> None: ...


# snapshot: redundant-numeric-union
def f7(arg1: int, *args: Union[Union[Union[int, int, float]]]) -> None: ...


# snapshot: redundant-numeric-union
def f8(arg1: int, *args: Union[Union[Union[int | int | float]]]) -> None: ...
```

```snapshot
error[PYI041]: Use `float` instead of `int | float`
  --> src/mdtest_snippet.py:38:26
   |
38 | def f5(arg1: int, *args: Union[int, int, float]) -> None: ...
   |                          ^^^^^^^^^^^^^^^^^^^^^^
help: Remove redundant type
   |
37 | # snapshot: redundant-numeric-union
   - def f5(arg1: int, *args: Union[int, int, float]) -> None: ...
38 + def f5(arg1: int, *args: float) -> None: ...
39 |
   |


error[PYI041]: Use `float` instead of `int | float`
  --> src/mdtest_snippet.py:42:26
   |
42 | def f6(arg1: int, *args: Union[Union[int, int, float]]) -> None: ...
   |                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove redundant type
   |
41 | # snapshot: redundant-numeric-union
   - def f6(arg1: int, *args: Union[Union[int, int, float]]) -> None: ...
42 + def f6(arg1: int, *args: float) -> None: ...
43 |
   |


error[PYI041]: Use `float` instead of `int | float`
  --> src/mdtest_snippet.py:46:26
   |
46 | def f7(arg1: int, *args: Union[Union[Union[int, int, float]]]) -> None: ...
   |                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove redundant type
   |
45 | # snapshot: redundant-numeric-union
   - def f7(arg1: int, *args: Union[Union[Union[int, int, float]]]) -> None: ...
46 + def f7(arg1: int, *args: float) -> None: ...
47 |
   |


error[PYI041]: Use `float` instead of `int | float`
  --> src/mdtest_snippet.py:50:26
   |
50 | def f8(arg1: int, *args: Union[Union[Union[int | int | float]]]) -> None: ...
   |                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove redundant type
   |
49 | # snapshot: redundant-numeric-union
   - def f8(arg1: int, *args: Union[Union[Union[int | int | float]]]) -> None: ...
50 + def f8(arg1: int, *args: float) -> None: ...
51 | def f9(
   |
```

Removing comments within a multiline annotation makes the fix unsafe.

<!-- fmt:off -->

```py
def f9(
    # snapshot: redundant-numeric-union
    arg: Union[  # comment
        float, # another
        complex, int]
    ) -> None:
    ...
```

```snapshot
error[PYI041]: Use `complex` instead of `int | float | complex`
  --> src/mdtest_snippet.py:53:10
   |
53 |       arg: Union[  # comment
   |  __________^
54 | |         float, # another
55 | |         complex, int]
   | |_____________________^
help: Remove redundant type
   |
52 |     # snapshot: redundant-numeric-union
   -     arg: Union[  # comment
   -         float, # another
   -         complex, int]
53 +     arg: complex
54 |     ) -> None:
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

<!-- fmt:off -->

```py
def f10(
    arg: (
        # snapshot: redundant-numeric-union
        int | # comment
        float |  # another
        complex
    )
    ) -> None:
    ...
```

```snapshot
error[PYI041]: Use `complex` instead of `int | float | complex`
  --> src/mdtest_snippet.py:61:9
   |
61 | /         int | # comment
62 | |         float |  # another
63 | |         complex
   | |_______________^
help: Remove redundant type
   |
60 |         # snapshot: redundant-numeric-union
   -         int | # comment
   -         float |  # another
61 |         complex
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

Nested numeric unions in methods are simplified without changing the remaining structure.

```py
class Foo:
    def good(self, arg: int) -> None: ...

    # snapshot: redundant-numeric-union
    def bad(self, arg: int | float | complex) -> None: ...

    # snapshot: redundant-numeric-union
    def bad2(self, arg: int | Union[float, complex]) -> None: ...

    # snapshot: redundant-numeric-union
    def bad3(self, arg: Union[Union[float, complex], int]) -> None: ...

    # snapshot: redundant-numeric-union
    def bad4(self, arg: Union[float | complex, int]) -> None: ...

    # snapshot: redundant-numeric-union
    def bad5(self, arg: int | (float | complex)) -> None: ...
```

```snapshot
error[PYI041]: Use `complex` instead of `int | float | complex`
  --> src/mdtest_snippet.py:71:24
   |
71 |     def bad(self, arg: int | float | complex) -> None: ...
   |                        ^^^^^^^^^^^^^^^^^^^^^
help: Remove redundant type
   |
70 |     # snapshot: redundant-numeric-union
   -     def bad(self, arg: int | float | complex) -> None: ...
71 +     def bad(self, arg: complex) -> None: ...
72 |
   |


error[PYI041]: Use `complex` instead of `int | float | complex`
  --> src/mdtest_snippet.py:74:25
   |
74 |     def bad2(self, arg: int | Union[float, complex]) -> None: ...
   |                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove redundant type
   |
73 |     # snapshot: redundant-numeric-union
   -     def bad2(self, arg: int | Union[float, complex]) -> None: ...
74 +     def bad2(self, arg: complex) -> None: ...
75 |
   |


error[PYI041]: Use `complex` instead of `int | float | complex`
  --> src/mdtest_snippet.py:77:25
   |
77 |     def bad3(self, arg: Union[Union[float, complex], int]) -> None: ...
   |                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove redundant type
   |
76 |     # snapshot: redundant-numeric-union
   -     def bad3(self, arg: Union[Union[float, complex], int]) -> None: ...
77 +     def bad3(self, arg: complex) -> None: ...
78 |
   |


error[PYI041]: Use `complex` instead of `int | float | complex`
  --> src/mdtest_snippet.py:80:25
   |
80 |     def bad4(self, arg: Union[float | complex, int]) -> None: ...
   |                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove redundant type
   |
79 |     # snapshot: redundant-numeric-union
   -     def bad4(self, arg: Union[float | complex, int]) -> None: ...
80 +     def bad4(self, arg: complex) -> None: ...
81 |
   |


error[PYI041]: Use `complex` instead of `int | float | complex`
  --> src/mdtest_snippet.py:83:25
   |
83 |     def bad5(self, arg: int | (float | complex)) -> None: ...
   |                         ^^^^^^^^^^^^^^^^^^^^^^^
help: Remove redundant type
   |
82 |     # snapshot: redundant-numeric-union
   -     def bad5(self, arg: int | (float | complex)) -> None: ...
83 +     def bad5(self, arg: complex) -> None: ...
84 | # https://github.com/astral-sh/ruff/issues/18298
   |
```

The fix is withheld if removing a numeric member would leave an invalid `None | None` expression at runtime. It is available in a `TYPE_CHECKING` block or when the resulting runtime union remains valid.

<!-- fmt:off -->

```py
# https://github.com/astral-sh/ruff/issues/18298
# fix must not yield runtime `None | None | ...` (TypeError)
class Issue18298:
    # snapshot: redundant-numeric-union
    def f1(self, arg: None | int | None | float = None) -> None:  # PYI041 - no fix
        pass

    if TYPE_CHECKING:

        # snapshot: redundant-numeric-union
        def f2(self, arg: None | int | None | float = None) -> None: ...  # PYI041 - with fix

    else:

        def f2(self, arg=None) -> None:
            pass

    # snapshot: redundant-numeric-union
    def f3(self, arg: None | float | None | int | None = None) -> None:  # PYI041 - with fix
        pass
```

```snapshot
error[PYI041]: Use `float` instead of `int | float`
  --> src/mdtest_snippet.py:88:23
   |
88 |     def f1(self, arg: None | int | None | float = None) -> None:  # PYI041 - no fix
   |                       ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove redundant type


error[PYI041]: Use `float` instead of `int | float`
  --> src/mdtest_snippet.py:94:27
   |
94 |         def f2(self, arg: None | int | None | float = None) -> None: ...  # PYI041 - with fix
   |                           ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove redundant type
   |
93 |         # snapshot: redundant-numeric-union
   -         def f2(self, arg: None | int | None | float = None) -> None: ...  # PYI041 - with fix
94 +         def f2(self, arg: None | None | float = None) -> None: ...  # PYI041 - with fix
95 |
   |


error[PYI041]: Use `float` instead of `int | float`
   --> src/mdtest_snippet.py:102:23
    |
102 |     def f3(self, arg: None | float | None | int | None = None) -> None:  # PYI041 - with fix
    |                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove redundant type
    |
101 |     # snapshot: redundant-numeric-union
    -     def f3(self, arg: None | float | None | int | None = None) -> None:  # PYI041 - with fix
102 +     def f3(self, arg: None | float | None | None = None) -> None:  # PYI041 - with fix
103 |         pass
    |
```

<!-- fmt:on -->

### Stub annotations

Stub annotations are evaluated only for static typing, so Ruff can offer the same rewrite even when the resulting union would not be valid at runtime.

```pyi
from typing import (
    Union,
)

from typing_extensions import (
    TypeAlias,
)

# Type aliases not flagged
TA0: TypeAlias = int
TA1: TypeAlias = int | float | bool
TA2: TypeAlias = Union[int, float, bool]

def good1(arg: int) -> int | bool: ...
def good2(arg: int, arg2: int | bool) -> None: ...

# snapshot: redundant-numeric-union
def f0(arg1: float | int) -> None: ...  # PYI041
```

```snapshot
error[PYI041]: Use `float` instead of `int | float`
  --> src/mdtest_snippet.pyi:18:14
   |
18 | def f0(arg1: float | int) -> None: ...  # PYI041
   |              ^^^^^^^^^^^
help: Remove redundant type
   |
17 | # snapshot: redundant-numeric-union
   - def f0(arg1: float | int) -> None: ...  # PYI041
18 + def f0(arg1: float) -> None: ...  # PYI041
19 | # error: 30 [redundant-numeric-union] "Use `complex` instead of `float | complex`"
   |
```

<!-- fmt:off -->

```pyi
# error: 30 [redundant-numeric-union] "Use `complex` instead of `float | complex`"
def f1(arg1: float, *, arg2: float | list[str] | type[bool] | complex) -> None: ...  # PYI041
```

<!-- fmt:on -->

```pyi
# error: 28 [redundant-numeric-union] "Use `float` instead of `int | float`"
def f2(arg1: int, /, arg2: int | int | float) -> None: ...  # PYI041

# error: 26 [redundant-numeric-union] "Use `float` instead of `int | float`"
def f3(arg1: int, *args: Union[int | int | float]) -> None: ...  # PYI041

# error: 24 [redundant-numeric-union] "Use `float` instead of `int | float`"
async def f4(**kwargs: int | int | float) -> None: ...  # PYI041
```

Comments still make the rewrite unsafe. Nested `Union` forms and method annotations follow the same rules as Python annotations.

<!-- fmt:off -->

```pyi
def f5(
    # snapshot: redundant-numeric-union
    arg: Union[  # comment
        float, # another
        complex, int]
    ) -> None: ...  # PYI041

def f6(
    arg: (
        # error: 9 [redundant-numeric-union] "Use `complex` instead of `int | float | complex`"
        int | # comment
        float |  # another
        complex
    )
    ) -> None: ... # PYI041
```

```snapshot
error[PYI041]: Use `complex` instead of `int | float | complex`
  --> src/mdtest_snippet.pyi:31:10
   |
31 |       arg: Union[  # comment
   |  __________^
32 | |         float, # another
33 | |         complex, int]
   | |_____________________^
help: Remove redundant type
   |
30 |     # snapshot: redundant-numeric-union
   -     arg: Union[  # comment
   -         float, # another
   -         complex, int]
31 +     arg: complex
32 |     ) -> None: ...  # PYI041
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

```pyi
# error: 26 [redundant-numeric-union] "Use `float` instead of `int | float`"
def f5(arg1: int, *args: Union[int, int, float]) -> None: ...  # PYI041

# error: 26 [redundant-numeric-union] "Use `float` instead of `int | float`"
def f6(arg1: int, *args: Union[Union[int, int, float]]) -> None: ...  # PYI041

# error: 26 [redundant-numeric-union] "Use `float` instead of `int | float`"
def f7(arg1: int, *args: Union[Union[Union[int, int, float]]]) -> None: ...  # PYI041

# error: 26 [redundant-numeric-union] "Use `float` instead of `int | float`"
def f8(arg1: int, *args: Union[Union[Union[int | int | float]]]) -> None: ...  # PYI041

class Foo:
    def good(self, arg: int) -> None: ...

    # error: 24 [redundant-numeric-union] "Use `complex` instead of `int | float | complex`"
    def bad(self, arg: int | float | complex) -> None: ...  # PYI041

    # error: 25 [redundant-numeric-union] "Use `complex` instead of `int | float | complex`"
    def bad2(self, arg: int | Union[float, complex]) -> None: ...  # PYI041

    # error: 25 [redundant-numeric-union] "Use `complex` instead of `int | float | complex`"
    def bad3(self, arg: Union[Union[float, complex], int]) -> None: ...  # PYI041

    # error: 25 [redundant-numeric-union] "Use `complex` instead of `int | float | complex`"
    def bad4(self, arg: Union[float | complex, int]) -> None: ...  # PYI041

    # error: 25 [redundant-numeric-union] "Use `complex` instead of `int | float | complex`"
    def bad5(self, arg: int | (float | complex)) -> None: ...  # PYI041
```

<!-- fmt:off -->

```pyi
# https://github.com/astral-sh/ruff/issues/18298
# fix must not yield runtime `None | None | ...` (TypeError)
class Issue18298:
    # snapshot: redundant-numeric-union
    def f1(self, arg: None | int | None | float = None) -> None: ...  # PYI041 - with fix

    # error: 23 [redundant-numeric-union] "Use `float` instead of `int | float`"
    def f3(self, arg: None | float | None | int | None = None) -> None: ...  # PYI041 - with fix
```

```snapshot
error[PYI041]: Use `float` instead of `int | float`
  --> src/mdtest_snippet.pyi:77:23
   |
77 |     def f1(self, arg: None | int | None | float = None) -> None: ...  # PYI041 - with fix
   |                       ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove redundant type
   |
76 |     # snapshot: redundant-numeric-union
   -     def f1(self, arg: None | int | None | float = None) -> None: ...  # PYI041 - with fix
77 +     def f1(self, arg: None | None | float = None) -> None: ...  # PYI041 - with fix
78 |
   |
```

<!-- fmt:on -->

### Postponed annotations

Postponed annotation evaluation also makes the otherwise invalid runtime union safe to rewrite.

```py
from __future__ import annotations


# https://github.com/astral-sh/ruff/issues/18298
# fix must not yield runtime `None | None | ...` (TypeError)
class Issue18298:
    # snapshot: redundant-numeric-union
    def f1(self, arg: None | int | None | float = None) -> None:
        pass
```

```snapshot
error[PYI041]: Use `float` instead of `int | float`
 --> src/mdtest_snippet.py:8:23
  |
8 |     def f1(self, arg: None | int | None | float = None) -> None:
  |                       ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove redundant type
```

### Quoted aliases in preview

Preview also checks quoted numeric unions that refer to an imported alias. A single literal can be rewritten with an unsafe fix; implicitly concatenated or explicitly continued strings are reported without a fix.

<!-- fmt:off -->

```py
from typing import Union as Uno


# snapshot(preview): redundant-numeric-union
def f1(a: "U" "no[int, fl" "oat, Foo]") -> "None": ...
# snapshot(preview): redundant-numeric-union
def f2(a: "Uno[int, float, Foo]") -> "None": ...
# snapshot(preview): redundant-numeric-union
def f3(a: """Uno[int, float, Foo]""") -> "None": ...
# snapshot(preview): redundant-numeric-union
def f4(a: "Uno[in\
t, float, Foo]") -> "None": ...
```

```snapshot
error[PYI041]: Use `float` instead of `int | float`
 --> src/mdtest_snippet.py:5:11
  |
5 | def f1(a: "U" "no[int, fl" "oat, Foo]") -> "None": ...
  |           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove redundant type


error[PYI041]: Use `float` instead of `int | float`
 --> src/mdtest_snippet.py:7:12
  |
7 | def f2(a: "Uno[int, float, Foo]") -> "None": ...
  |            ^^^^^^^^^^^^^^^^^^^^
help: Remove redundant type
  |
6 | # snapshot(preview): redundant-numeric-union
  - def f2(a: "Uno[int, float, Foo]") -> "None": ...
7 + def f2(a: "Uno[float, Foo]") -> "None": ...
8 | # snapshot(preview): redundant-numeric-union
  |
note: This is an unsafe fix and may change runtime behavior


error[PYI041]: Use `float` instead of `int | float`
 --> src/mdtest_snippet.py:9:14
  |
9 | def f3(a: """Uno[int, float, Foo]""") -> "None": ...
  |              ^^^^^^^^^^^^^^^^^^^^
help: Remove redundant type
   |
8  | # snapshot(preview): redundant-numeric-union
   - def f3(a: """Uno[int, float, Foo]""") -> "None": ...
9  + def f3(a: """Uno[float, Foo]""") -> "None": ...
10 | # snapshot(preview): redundant-numeric-union
   |
note: This is an unsafe fix and may change runtime behavior


error[PYI041]: Use `float` instead of `int | float`
  --> src/mdtest_snippet.py:11:11
   |
11 |   def f4(a: "Uno[in\
   |  ___________^
12 | | t, float, Foo]") -> "None": ...
   | |_______________^
help: Remove redundant type
```

<!-- fmt:on -->
