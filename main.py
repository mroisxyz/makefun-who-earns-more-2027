"""make.fun entry: one line on who earns more by 2027, AI agents or humans."""

import os

OUTPUT_NAME = "entry.txt"

ENTRY = (
    "Humans earn more by 2027: an agent has no bank account, so the trillion dollars of "
    "agent output books as margin for the firms that own the models, and margin only "
    "becomes payroll for people who already have jobs."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, OUTPUT_NAME), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
