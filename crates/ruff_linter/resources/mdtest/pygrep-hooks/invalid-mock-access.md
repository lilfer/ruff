# Invalid mock access (`PGH005`)

```toml
target-version = "py315"
lint.select = ["PGH005"]
```

## Mock assertions

Ruff reports assertions that refer to nonexistent mock methods, and assertion methods that are
accessed without being called.

```py
assert my_mock.not_called()  # snapshot: invalid-mock-access
```

```snapshot
error[PGH005]: Non-existent mock method: `not_called`
 --> src/mdtest_snippet.py:1:8
  |
1 | assert my_mock.not_called()  # snapshot: invalid-mock-access
  |        ^^^^^^^^^^^^^^^^^^^^
```

```py
assert my_mock.called_once_with()  # error: [invalid-mock-access]
assert my_mock.not_called  # error: [invalid-mock-access]
assert my_mock.called_once_with  # error: [invalid-mock-access]
my_mock.assert_not_called  # snapshot: invalid-mock-access
```

```snapshot
error[PGH005]: Mock method should be called: `assert_not_called`
 --> src/mdtest_snippet.py:5:1
  |
5 | my_mock.assert_not_called  # snapshot: invalid-mock-access
  | ^^^^^^^^^^^^^^^^^^^^^^^^^
```

```py
my_mock.assert_called  # error: [invalid-mock-access]
my_mock.assert_called_once_with  # error: [invalid-mock-access]
my_mock.assert_called_once_with  # error: [invalid-mock-access]
MyMock.assert_called_once_with  # error: [invalid-mock-access]
```

Valid mock attributes and calls are accepted. References to mock methods in strings are ignored.

```py
assert my_mock.call_count == 1
assert my_mock.called
my_mock.assert_not_called()
my_mock.assert_called()
my_mock.assert_called_once_with()
"""like :meth:`Mock.assert_called_once_with`"""
"""like :meth:`MagicMock.assert_called_once_with`"""
```

## Standalone mock accesses

In preview mode, Ruff also reports standalone references to nonexistent mock methods.

```py
my_mock.not_called()  # snapshot(preview): invalid-mock-access
```

```snapshot
error[PGH005]: Non-existent mock method: `not_called`
 --> src/mdtest_snippet.py:1:1
  |
1 | my_mock.not_called()  # snapshot(preview): invalid-mock-access
  | ^^^^^^^^^^^^^^^^^^^^
```

```py
my_mock.called_once()  # error(preview): [invalid-mock-access]
my_mock.called_once_with()  # error(preview): [invalid-mock-access]
my_mock.called_with()  # error(preview): [invalid-mock-access]
my_mock.has_calls()  # error(preview): [invalid-mock-access]
my_mock.any_call()  # error(preview): [invalid-mock-access]
my_mock.not_called  # error(preview): [invalid-mock-access]
my_mock.called_once  # error(preview): [invalid-mock-access]
```

## Async mock assertions

The same checks apply to `AsyncMock` assertion methods and nonexistent awaited-method names.

```py
assert my_mock.not_awaited()  # error: [invalid-mock-access]
assert my_mock.awaited_once_with()  # error: [invalid-mock-access]
assert my_mock.not_awaited  # error: [invalid-mock-access]
assert my_mock.awaited_once_with  # error: [invalid-mock-access]
my_mock.assert_not_awaited  # error: [invalid-mock-access]
my_mock.assert_awaited  # error: [invalid-mock-access]
my_mock.assert_awaited_once_with  # error: [invalid-mock-access]
my_mock.assert_awaited_once_with  # error: [invalid-mock-access]
MyMock.assert_awaited_once_with  # error: [invalid-mock-access]
assert my_mock.awaited  # error: [invalid-mock-access]

assert my_mock.await_count == 1
my_mock.assert_not_awaited()
my_mock.assert_awaited()
my_mock.assert_awaited_once_with()
"""like :meth:`Mock.assert_awaited_once_with`"""
"""like :meth:`MagicMock.assert_awaited_once_with`"""
```

Standalone async mock accesses are also reported only in preview mode.

```py
my_mock.not_awaited()  # error(preview): [invalid-mock-access]
my_mock.awaited()  # error(preview): [invalid-mock-access]
my_mock.awaited_once()  # error(preview): [invalid-mock-access]
my_mock.awaited_with()  # error(preview): [invalid-mock-access]
my_mock.awaited_once_with()  # error(preview): [invalid-mock-access]
my_mock.any_await()  # error(preview): [invalid-mock-access]
my_mock.has_awaits()  # error(preview): [invalid-mock-access]
my_mock.not_awaited  # error(preview): [invalid-mock-access]
my_mock.awaited  # error(preview): [invalid-mock-access]
```
