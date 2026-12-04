# `mutable-dataclass-field-default` (`RUF008`)

```toml
target-version = "py315"
lint.select = ["RUF008"]
```

## Dataclasses

Mutable field defaults are reported in both modes. Unannotated attributes, named defaults, factories, immutable annotations, and `ClassVar` attributes are accepted.

```py
import typing
from dataclasses import dataclass, field
from typing import ClassVar, Sequence

KNOWINGLY_MUTABLE_DEFAULT = []
```

```py
@dataclass
class A:
    # snapshot: mutable-dataclass-field-default
    mutable_default: list[int] = []
    immutable_annotation: typing.Sequence[int] = []
    without_annotation = []
    correct_code: list[int] = KNOWINGLY_MUTABLE_DEFAULT
    perfectly_fine: list[int] = field(default_factory=list)
    class_variable: typing.ClassVar[list[int]] = []
```

```snapshot
error[RUF008]: Do not use mutable default values for dataclass attributes
 --> src/mdtest_snippet.py:9:34
  |
9 |     mutable_default: list[int] = []
  |                                  ^^
```

```py
@dataclass
class B:
    # error: [mutable-dataclass-field-default]
    mutable_default: list[int] = []
    immutable_annotation: Sequence[int] = []
    without_annotation = []
    correct_code: list[int] = KNOWINGLY_MUTABLE_DEFAULT
    perfectly_fine: list[int] = field(default_factory=list)
    class_variable: ClassVar[list[int]] = []
```

Quoted annotations are not resolved in the same way as ordinary annotations ([#15857](https://github.com/astral-sh/ruff/issues/15857)).

```py
@dataclass
class AWithQuotes:
    # snapshot: mutable-dataclass-field-default
    mutable_default: "list[int]" = []
    # error: [mutable-dataclass-field-default]
    immutable_annotation: "typing.Sequence[int]" = []
    without_annotation = []
    correct_code: "list[int]" = KNOWINGLY_MUTABLE_DEFAULT
    perfectly_fine: "list[int]" = field(default_factory=list)
    # snapshot: mutable-dataclass-field-default
    class_variable: "typing.ClassVar[list[int]]" = []
```

```snapshot
error[RUF008]: Do not use mutable default values for dataclass attributes
  --> src/mdtest_snippet.py:27:36
   |
27 |     mutable_default: "list[int]" = []
   |                                    ^^


error[RUF008]: Do not use mutable default values for dataclass attributes
  --> src/mdtest_snippet.py:34:52
   |
34 |     class_variable: "typing.ClassVar[list[int]]" = []
   |                                                    ^^
```

Preview mode also checks mutable values passed as the `default` argument to `dataclasses.field`. Factories, immutable defaults, named values, and class variables are accepted.

```py
@dataclass
class C:
    # snapshot(preview): mutable-dataclass-field-default
    mutable_default: list[int] = field(default=[])  # RUF008
    # error(preview): [mutable-dataclass-field-default]
    mutable_default2: dict[str, int] = field(default={})  # RUF008
    # snapshot(preview): mutable-dataclass-field-default
    mutable_default3: set[int] = field(default=set())  # RUF008
    # snapshot(preview): mutable-dataclass-field-default
    mutable_default4: dict[str, int] = field(default=dict())  # RUF008
    correct_factory: list[int] = field(default_factory=list)  # okay
    immutable_default: tuple[int, ...] = field(default=())  # okay
    immutable_default2: str = field(default="hello")  # okay
    immutable_default3: int = field(default=1)  # okay
    non_mutable_var: list[int] = field(default=KNOWINGLY_MUTABLE_DEFAULT)  # okay
    class_variable: ClassVar[list[int]] = field(default=[])  # okay
```

```snapshot
error[RUF008]: Do not use mutable default values for dataclass attributes
  --> src/mdtest_snippet.py:38:48
   |
38 |     mutable_default: list[int] = field(default=[])  # RUF008
   |                                                ^^


error[RUF008]: Do not use mutable default values for dataclass attributes
  --> src/mdtest_snippet.py:42:48
   |
42 |     mutable_default3: set[int] = field(default=set())  # RUF008
   |                                                ^^^^^


error[RUF008]: Do not use mutable default values for dataclass attributes
  --> src/mdtest_snippet.py:44:54
   |
44 |     mutable_default4: dict[str, int] = field(default=dict())  # RUF008
   |                                                      ^^^^^^
```

## attrs classes

Ruff recognizes both `attrs` and `attr` class decorators. The same exclusions apply to ordinary mutable defaults.

```py
import typing
from typing import ClassVar, Sequence

import attr, attrs
from attr import s
from attrs import define, frozen

KNOWINGLY_MUTABLE_DEFAULT = []
```

```py
@define
class A:
    # snapshot: mutable-dataclass-field-default
    mutable_default: list[int] = []
    immutable_annotation: typing.Sequence[int] = []
    without_annotation = []
    correct_code: list[int] = KNOWINGLY_MUTABLE_DEFAULT
    perfectly_fine: list[int] = field(default_factory=list)
    class_variable: typing.ClassVar[list[int]] = []
```

```snapshot
error[RUF008]: Do not use mutable default values for dataclass attributes
  --> src/mdtest_snippet.py:12:34
   |
12 |     mutable_default: list[int] = []
   |                                  ^^
```

```py
@frozen
class B:
    # error: [mutable-dataclass-field-default]
    mutable_default: list[int] = []
    immutable_annotation: Sequence[int] = []
    without_annotation = []
    correct_code: list[int] = KNOWINGLY_MUTABLE_DEFAULT
    perfectly_fine: list[int] = field(default_factory=list)
    class_variable: ClassVar[list[int]] = []
```

```py
@attr.s
class C:
    # error: [mutable-dataclass-field-default]
    mutable_default: list[int] = []
    immutable_annotation: Sequence[int] = []
    without_annotation = []
    correct_code: list[int] = KNOWINGLY_MUTABLE_DEFAULT
    perfectly_fine: list[int] = field(default_factory=list)
    class_variable: ClassVar[list[int]] = []
```

```py
@s
class D:
    # error: [mutable-dataclass-field-default]
    mutable_default: list[int] = []
    immutable_annotation: Sequence[int] = []
    without_annotation = []
    correct_code: list[int] = KNOWINGLY_MUTABLE_DEFAULT
    perfectly_fine: list[int] = field(default_factory=list)
    class_variable: ClassVar[list[int]] = []
```

Preview mode checks `attrs.field`, `attr.ib`, and `attr.attrib` defaults. A factory, an immutable value, a named default, or a `ClassVar` remains accepted.

```py
@define
class E:
    # snapshot(preview): mutable-dataclass-field-default
    mutable_default: list[int] = attrs.field(default=[])  # RUF008
    # error(preview): [mutable-dataclass-field-default]
    mutable_default2: dict[str, int] = attrs.field(default={})  # RUF008
    # snapshot(preview): mutable-dataclass-field-default
    mutable_default3: set[int] = attrs.field(default=set())  # RUF008
    # error(preview): [mutable-dataclass-field-default]
    mutable_default4: dict[str, int] = attrs.field(default=dict())  # RUF008
    correct_factory: list[int] = attrs.field(factory=list)  # okay
    immutable_default: tuple[int, ...] = attrs.field(default=())  # okay
    immutable_default2: str = attrs.field(default="hello")  # okay
    immutable_default3: int = attrs.field(default=1)  # okay
    non_mutable_var: list[int] = attrs.field(default=KNOWINGLY_MUTABLE_DEFAULT)  # okay
    class_variable: ClassVar[list[int]] = attrs.field(default=[])  # okay
```

```snapshot
error[RUF008]: Do not use mutable default values for dataclass attributes
  --> src/mdtest_snippet.py:48:54
   |
48 |     mutable_default: list[int] = attrs.field(default=[])  # RUF008
   |                                                      ^^


error[RUF008]: Do not use mutable default values for dataclass attributes
  --> src/mdtest_snippet.py:52:54
   |
52 |     mutable_default3: set[int] = attrs.field(default=set())  # RUF008
   |                                                      ^^^^^
```

```py
@attr.s
class F:
    # snapshot(preview): mutable-dataclass-field-default
    mutable_default: list[int] = attr.ib(default=[])  # RUF008
    # error(preview): [mutable-dataclass-field-default]
    mutable_default2: dict[str, int] = attr.ib(default={})  # RUF008
    correct_factory: list[int] = attr.ib(factory=list)  # okay
    immutable_default: tuple[int, ...] = attr.ib(default=())  # okay
```

```snapshot
error[RUF008]: Do not use mutable default values for dataclass attributes
  --> src/mdtest_snippet.py:64:50
   |
64 |     mutable_default: list[int] = attr.ib(default=[])  # RUF008
   |                                                  ^^
```

```py
@attr.s
class G:
    # error(preview): [mutable-dataclass-field-default]
    mutable_default: list[int] = attr.attrib(default=[])  # RUF008
    # snapshot(preview): mutable-dataclass-field-default
    mutable_default2: set[int] = attr.attrib(default=set())  # RUF008
    correct_factory: list[int] = attr.attrib(factory=list)  # okay
```

```snapshot
error[RUF008]: Do not use mutable default values for dataclass attributes
  --> src/mdtest_snippet.py:74:54
   |
74 |     mutable_default2: set[int] = attr.attrib(default=set())  # RUF008
   |                                                      ^^^^^
```
