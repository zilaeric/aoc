import argparse
import importlib
import shutil
import sys
from pathlib import Path


class SolutionTemplate:
    def __init__(self, args):
        self.part = args.part  # Part of the challenge
        self.loglevel = args.loglevel  # Logging output flag

    def input(self, filename: str) -> int:
        raise NotImplementedError()


def parse_args():
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="command", required=True)

    new_parser = subparsers.add_parser(
        "new",
        help="add template for a new solution",
    )
    new_parser.add_argument(
        "year",
        type=str,
        help="Advent of Code edition (e.g. '2025')",
    )
    new_parser.add_argument(
        "challenge",
        type=int,
        help="challenge identifier (e.g. '4')",
    )

    run_parser = subparsers.add_parser(
        "run",
        help="run a solution",
    )
    run_parser.add_argument(
        "year",
        type=str,
        help="Advent of Code edition (e.g. '2025')",
    )
    run_parser.add_argument(
        "challenge",
        type=int,
        help="challenge identifier (e.g. '4')",
    )
    run_parser.add_argument(
        "part",
        type=int,
        choices=[1, 2],
        help="part of challenge identifier (e.g. '1')",
    )
    run_parser.add_argument(
        "path",
        nargs="?",
        type=Path,
        default="private.in",
        help="input file relative to the challenge folder (default: 'private.in')",
    )
    run_parser.add_argument(
        "-ll",
        "--loglevel",
        type=int,
        required=False,
        default=0,
        help="logging level {'0': only solution, '1': info, '2': debug}",
    )

    test_parser = subparsers.add_parser(
        "test",
        help="test a solution",
    )
    test_parser.add_argument(
        "year",
        type=str,
        help="Advent of Code edition (e.g. '2025')",
    )
    test_parser.add_argument(
        "challenge",
        type=int,
        help="challenge identifier (e.g. '4')",
    )
    test_parser.add_argument(
        "part",
        nargs="?",
        type=int,
        choices=[1, 2],
        help="part of challenge identifier (default: both parts)",
    )

    return parser.parse_args()


def new(args):
    year_path = Path("solutions") / f"aoc{args.year}"
    challenge_path = year_path / f"day{args.challenge:02d}"

    # Skip if scaffolding has been created for the challenge already
    if challenge_path.exists():
        print(f"The path {challenge_path} already exists! Skipping the creation.")
        return

    # Initialize year folder if not initialized yet
    year_path.mkdir(exist_ok=True)
    (year_path / "__init__.py").touch()

    # Initialize challenge folder
    shutil.copytree("template", challenge_path)
    (challenge_path / "private.in").touch()

    print(f"The folder at {challenge_path} has been created successfully!")


def run(args):
    # Load module for the specified year and challenge
    challenge_path = Path("solutions") / f"aoc{args.year}" / f"day{args.challenge:02d}"
    solution = importlib.import_module(
        f"solutions.aoc{args.year}.day{args.challenge:02d}.solution"
    )

    # Determine path of the file to run
    filepath = challenge_path / args.path
    print(f"{filepath}: Processing results...")

    # Call relevant puzzle solver
    try:
        text = filepath.read_text().rstrip("\n")
        solve = getattr(solution, f"part{args.part}")
        output = solve(text)
        print(f"{filepath}: The solution to the puzzle is: {output}.")
    except:
        solver = solution.Solution(args)
        output = solver.input(filepath)


def test(args):
    import pytest

    # Determine test cases to run from CLI arguments
    selector = f"aoc{args.year}-day{args.challenge:02d}"
    if args.part:
        selector += f"-part{args.part}"

    # Run all test cases
    sys.exit(pytest.main(["-k", selector]))


if __name__ == "__main__":
    args = parse_args()
    if args.command == "new":
        new(args)
    elif args.command == "run":
        run(args)
    elif args.command == "test":
        test(args)
