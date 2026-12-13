# TypeScript and JavaScript

Use these only where the project hasn't already chosen something else.

## Layout

- Find the runner in `package.json`: Jest or Vitest. Don't mix them.
- Follow the project's layout: `*.test.ts` next to the code, or a `__tests__/` folder.
- Follow its style: `describe` and `it`, or flat `test` calls.
- Use the package manager the lockfile points to: `pnpm-lock.yaml`, `yarn.lock` or `package-lock.json`.

## Table tests

When a behavior has two or more cases, use `it.each`:

```ts
describe("parsePrice", () => {
  it.each([
    { raw: "12", expected: 12 },
    { raw: "12.50", expected: 12.5 },
  ])("parses $raw", ({ raw, expected }) => {
    expect(parsePrice(raw)).toBe(expected);
  });

  it.each([
    { raw: "-1", message: /negative/ },
    { raw: "", message: /empty/ },
  ])("rejects $raw", ({ raw, message }) => {
    expect(() => parsePrice(raw)).toThrow(message);
  });
});
```

- A new case is a new row, not a new `it`.
- Keep success and failure cases in separate tables when their assertions differ.

## Express

- Test routes through HTTP with `supertest` if the project has it. Assert on the status code and the body.
- Replace boundaries (external APIs, queues, the clock) with fakes passed in, or with `jest.mock` / `vi.mock` on the boundary module only. Never mock the project's own modules.

## React

- Use Testing Library: query by role, label or text, the way a user finds things. Drive interactions with `@testing-library/user-event`.
- Assert on what the user sees, not on component state or props.
- No snapshot tests unless the project already relies on them.
- Mock network calls at the boundary: with `msw` if the project uses it, otherwise at the API client module.

## Zod

Test your own schemas' refinements and transforms, not that Zod rejects a wrong type.

## Commands

```
pnpm vitest run src/price.test.ts
pnpm vitest run src/price.test.ts -t "rejects"
pnpm vitest run src/price.test.ts --coverage

pnpm jest src/price.test.ts
pnpm jest src/price.test.ts -t "rejects"
pnpm jest src/price.test.ts --coverage --collectCoverageFrom=src/price.ts
```

Vitest coverage needs `@vitest/coverage-v8`. Ask before adding it if the project doesn't have it.
