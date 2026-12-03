import importlib
from pathlib import Path

import pytest

SOLUTIONS = Path(__file__).parent.parent / "solutions"


def find_examples():
    """Collect one test case per file in solutions/aocYYYY/dayNN/examples/<part>/."""
    cases = []
    for input_path in sorted(SOLUTIONS.glob("aoc*/day*/examples/*/*.in")):
        year, day, _, part = input_path.parts[-5:-1]

        cases.append(
            pytest.param(
                f"solutions.{year}.{day}.solution",
                int(part),
                input_path,
                id=f"{year}-{day}-part{part}-{input_path.stem}",
            )
        )

    return cases


@pytest.mark.parametrize("module_name, part, input_path", find_examples())
def test_example(module_name: str, part: int, input_path: Path):
    # Load expected output for current example
    output = input_path.with_suffix(".out").read_text().strip()
    if not output:
        pytest.skip("missing expected answer")

    # Load solving function
    solution = importlib.import_module(module_name)
    solve = getattr(solution, f"part{part}", None)
    if solve is None:
        pytest.skip("old-style solution")

    # Check example output against expected output
    input_text = input_path.read_text().rstrip("\n")
    assert str(solve(input_text)) == output
