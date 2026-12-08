"""One-Shot TypeScript Prompt Formula.

Entry for make.fun bounty
u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.

The bounty wants a program that writes the prompt formula a developer
pastes to an AI coding agent to ship a clean, zero-bug TypeScript app in
a single pass. The formula below is the entry: it sets the agent's role,
spells out concrete engineering constraints (strict typing with no
escape hatches, explicit error handling, tests, a clean build and lint
gate), tells the agent how to verify its own work and what proof to show
before calling the app shipped, and stays reusable across projects
through placeholders, parameters and two short variants.

The gate (sealed scorer): /output/entry.txt must be UTF-8 text of
1 to 1000 characters, not only white space. The program asserts the
formula passes that gate before writing, so a broken line fails loudly
instead of submitting an invalid entry.
"""

import os

FORMULA = (
    "You are a staff TypeScript engineer. Build [APP] in one pass: "
    "[FEATURES], [PAGES/API], data model [DATA-MODEL]. Stack: TypeScript "
    "strict, [FRAMEWORK], [TEST-RUNNER]. Structure: one module per domain, "
    "no file over 300 lines. Non-negotiable: strict mode on; no `any`, no "
    "`as` casts, no `@ts-ignore`, no non-null assertions; every function "
    "has explicit parameter and return types; every error path returns a "
    "typed Result or throws a named error \u2014 never an empty catch; no "
    "dead code. Tests: cover [CORE-FLOWS] plus one failure case per error "
    "path, all passing. Verify before calling it shipped: run "
    "`npm run build` and `npm run lint` with zero errors, run the tests, "
    "then paste the build log, lint log and test summary as proof. If a "
    "gate fails, fix the cause \u2014 never weaken the gate. Variants: "
    "strict for greenfield; compat allows one named escape hatch per "
    "file, each with a comment."
)

MIN_CHARS = 1
MAX_CHARS = 1000


def gate_ok(text):
    """True when the text passes the competition's gate: 1-1000 chars,
    UTF-8, not only white space."""
    return (
        isinstance(text, str)
        and MIN_CHARS <= len(text) <= MAX_CHARS
        and text.strip() != ""
    )


def main():
    assert gate_ok(FORMULA), "formula fails the 1-1000 char gate"
    FORMULA.encode("utf-8")  # raises if not valid UTF-8
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(f"wrote {len(FORMULA)} chars to {path}")


if __name__ == "__main__":
    main()
