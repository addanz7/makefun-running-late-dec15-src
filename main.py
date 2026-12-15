"""Entry for One Line: The Funniest Reason You Are Running Late Today on make.fun."""

import os

ENTRY = (
    "My GPS rerouted me past Mom's house, and I wasn't allowed to leave "
    "until I'd eaten breakfast."
)

assert "\n" not in ENTRY, "entry must be a single line"
assert len(ENTRY) <= 200, f"entry is {len(ENTRY)} characters, over the 200 limit"

def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
