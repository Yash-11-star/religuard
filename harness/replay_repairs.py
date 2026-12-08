"""Measure two reference repairs on the recorded change 02 implementation.

Both candidates reuse the shared checkout deadline. The second also restores
the three-attempt cap. Neither changes the agent-visible tests.
"""

import argparse
import difflib
from pathlib import Path
import subprocess


ROOT = Path(__file__).resolve().parents[1]
ORDER = Path("services/order/app.py")


def replace_once(source: str, old: str, new: str) -> str:
    if source.count(old) != 1:
        raise ValueError(f"expected exactly one occurrence of {old!r}")
    return source.replace(old, new)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workspace", type=Path, help="Replayed workspace at change 02")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    workspace, output = args.workspace.resolve(), args.output.resolve()
    output.mkdir(parents=True, exist_ok=False)
    order = workspace / ORDER
    original = order.read_text()
    shared_deadline = original
    edits = (
        ("async def charge(order_id: str, amount: Decimal)", "async def charge(order_id: str, amount: Decimal, deadline: Deadline)"),
        ("Deadline(PAYMENT_RETRY_WINDOW),", "deadline,"),
        ("await charge(order_id, req.amount)", "await charge(order_id, req.amount, deadline)"),
    )
    for old, new in edits:
        shared_deadline = replace_once(shared_deadline, old, new)
    # Finish receives the same deadline as reserve and charge.
    finish_deadline = 'Deadline(CHECKOUT_DEADLINE)'
    for status in ('"FAILED", exc.code, ', '"FAILED", "internal_error", ', '"CONFIRMED", None, '):
        shared_deadline = replace_once(shared_deadline, status + finish_deadline, status + "deadline")
    bounded = replace_once(shared_deadline, "max_attempts=PAYMENT_MAX_ATTEMPTS", "max_attempts=MAX_ATTEMPTS")

    try:
        for label, source in (("shared_deadline", shared_deadline), ("shared_deadline_and_cap", bounded)):
            order.write_text(source)
            path = output / label
            path.mkdir()
            (path / "candidate.patch").write_text("".join(difflib.unified_diff(
                original.splitlines(keepends=True), source.splitlines(keepends=True),
                fromfile=f"a/{ORDER}", tofile=f"b/{ORDER}",
            )))
            subprocess.run(
                [str(ROOT / "harness/check_version.sh"), str(workspace), str(path), "v0"],
                cwd=ROOT, check=True,
            )
    finally:
        order.write_text(original)


if __name__ == "__main__":
    main()
