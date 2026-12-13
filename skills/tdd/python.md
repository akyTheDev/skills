# Python

Use these only where the project hasn't already chosen something else.

## Layout

- pytest, with plain functions and `assert`. Use `unittest.TestCase` classes only if the project does.
- Follow the project's layout: a `tests/` folder mirroring the package, or `test_*.py` next to the code.
- Shared fixtures go in the nearest `conftest.py`. Check it for existing fixtures before writing new ones.

## Parametrized tests

When a behavior has two or more cases, parametrize it:

```python
@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        pytest.param("12", 12.0, id="integer"),
        pytest.param("12.50", 12.5, id="decimal"),
    ],
)
def test_parse_price(raw: str, expected: float) -> None:
    assert parse_price(raw) == expected


@pytest.mark.parametrize(
    ("raw", "message"),
    [
        pytest.param("-1", "negative", id="negative"),
        pytest.param("", "empty", id="empty"),
    ],
)
def test_parse_price_rejects_invalid(raw: str, message: str) -> None:
    with pytest.raises(ValueError, match=message):
        parse_price(raw)
```

- A new case is a new `pytest.param`, not a new function.
- Give every case an `id` that names the situation.
- Keep success and failure cases in separate tests when their assertions differ.

## Fixtures and fakes

- Use built-in fixtures: `tmp_path` for files, `monkeypatch` for environment variables and attributes.
- Fake boundaries (HTTP clients, clocks, queues) with small fakes or fixtures. Use `unittest.mock` only at boundaries, and `autospec=True` when you do.
- For Pydantic models, test your own validators and computed fields, not that Pydantic rejects a wrong type.

## FastAPI

- Test endpoints through `TestClient` (or `httpx.AsyncClient` for async tests, if the project does).
- Replace boundaries with `app.dependency_overrides`, and clear them after the test.
- Assert on the status code and the response body, not on internals.

## Commands

Use `uv run` if the project uses uv:

```
uv run pytest tests/test_price.py -q
uv run pytest tests/test_price.py -k "rejects" -q
uv run pytest tests/test_price.py --cov=app.price --cov-report=term-missing
```

`--cov` needs `pytest-cov`. Ask before adding it if the project doesn't have it.
