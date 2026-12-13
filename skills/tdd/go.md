# Go

Use these only where the project hasn't already chosen something else.

## Layout

- Tests live next to the code: `parse.go` and `parse_test.go`.
- Match the project's package choice: `package parse` (can reach unexported names) or `package parse_test` (black-box, public API only). For new packages, prefer `_test` so tests stay on the public interface.

## Table tests

When a behavior has two or more cases, use a table with subtests:

```go
func TestParsePrice(t *testing.T) {
	tests := []struct {
		name    string
		in      string
		want    float64
		wantErr error
	}{
		{name: "integer", in: "12", want: 12},
		{name: "decimal", in: "12.50", want: 12.5},
		{name: "negative", in: "-1", wantErr: ErrNegativePrice},
		{name: "empty", in: "", wantErr: ErrEmptyPrice},
	}
	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			got, err := ParsePrice(tt.in)
			if !errors.Is(err, tt.wantErr) {
				t.Fatalf("ParsePrice(%q) error = %v, want %v", tt.in, err, tt.wantErr)
			}
			if got != tt.want {
				t.Errorf("ParsePrice(%q) = %v, want %v", tt.in, got, tt.want)
			}
		})
	}
}
```

- A new case is a new row, not a new test function.
- Name rows by the situation (`"empty"`), not by number.
- Compare errors with `errors.Is` or `errors.As`, not by message.
- Use `t.Parallel()` only if the project already does.

## Assertions

- If `github.com/stretchr/testify` is in `go.mod`, use it the way the project does: `require` for checks that make the rest meaningless, `assert` for the rest.
- Otherwise use the standard library with `got, want` messages, as above.
- For structs and slices, use `cmp.Diff` from `github.com/google/go-cmp` if the project has it, otherwise `reflect.DeepEqual`.

## Helpers and fakes

- Mark helpers with `t.Helper()`. Clean up with `t.Cleanup`, use `t.TempDir()` for files.
- Test HTTP handlers with `net/http/httptest`.
- Fake dependencies through small interfaces defined where they're used. Prefer a hand-written fake struct; use generated mocks (mockery, gomock) only if the project already does.
- For Redis or a database, use what the project uses (miniredis, testcontainers, a test database). Ask before adding one.

## Commands

```
go test ./internal/parse/ -run 'TestParsePrice'
go test ./internal/parse/ -cover
go test ./internal/parse/ -coverprofile=/tmp/cover.out && go tool cover -func=/tmp/cover.out
```
