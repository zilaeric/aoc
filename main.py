import argparse
import importlib
import os
import shutil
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
        "-ll",
        "--loglevel",
        type=int,
        required=False,
        default=0,
        help="logging level {'0': only solution, '1': info, '2': debug}",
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
    (challenge_path / "inputs" / "private.in").touch()

    print(f"The folder at {challenge_path} has been created successfully!")


def run(args):
    # Load module for the specified year and challenge
    challenge_path = Path("solutions") / f"aoc{args.year}" / f"day{args.challenge:02d}"
    solution = importlib.import_module(
        f"solutions.aoc{args.year}.day{args.challenge:02d}.solution"
    )

    # Process all input files from the /inputs/ directory
    inputs = os.listdir(challenge_path / "inputs")

    # Process all public inputs
    for filename in filter(lambda i: "public" in i, inputs):
        filepath = challenge_path / "inputs" / filename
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

        # Verify that the output is correct
        output_path = (
            challenge_path / "outputs" / str(args.part) / f"{filename[:-3]}.out"
        )
        if output_path.exists():
            correct_output = int(output_path.read_text().rstrip("\n"))

            if output == correct_output:
                print(f"{filepath}:\033[32m The solution is correct! \033[m")
            else:
                print(f"{filepath}:\033[31m The solution is incorrect. \033[m")

        print(100 * "=")

    # Process all private inputs
    for filename in filter(lambda i: "public" not in i, inputs):
        filepath = challenge_path / "inputs" / filename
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

        print(100 * "=")


if __name__ == "__main__":
    args = parse_args()
    if args.command == "run":
        run(args)
    elif args.command == "new":
        new(args)
