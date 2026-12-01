import argparse
import importlib
import os


class SolutionTemplate:
    def __init__(self, args):
        self.part = args.part # Part of the challenge
        self.loglevel = args.loglevel # Logging output flag {0: solution, 1: info, 2: debug}
    
    def input(self, filename: str) -> int:
        raise NotImplementedError()


def parse_args():
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="command", required=True)

    run_parser = subparsers.add_parser("run", help="run a solution")
    run_parser.add_argument("year", type=str, help="Advent of Code edition (e.g. '2025')")
    run_parser.add_argument("challenge", type=int, help="challenge identifier (e.g. '4')")
    run_parser.add_argument("part", type=int, choices=[1,2], help="part of challenge identifier (e.g. '1')")
    run_parser.add_argument("-ll", "--loglevel", type=int, required=False, default=0, help="logging level {'0': only solution, '1': info, '2': debug}")

    return parser.parse_args()


def run(args):
    # Load module for the specified year and challenge
    challenge_dir = f"solutions/aoc{args.year}/day{args.challenge:02d}"
    s = importlib.import_module(f"solutions.aoc{args.year}.day{args.challenge:02d}.solution")

    # Process all input files from the /inputs/ directory
    inputs = os.listdir(f"{challenge_dir}/inputs")
    
    # Process all public inputs
    for filename in filter(lambda i: "public" in i, inputs):
        filepath = f"{challenge_dir}/inputs/{filename}"
        print(f"{filepath}: Processing results...")

        # Call relevant puzzle solver
        try:
            text = open(filepath).read().rstrip()
            solve = getattr(s, f"part{args.part}")
            output = solve(text)
        except:
            solution = s.Solution(args)
            output = solution.input(filepath)
            print(f"{filepath}: The solution to the puzzle is: {output}.")

        # Verify that the output is correct
        with open(f"{challenge_dir}/outputs/{args.part}/{filename.replace('.in', '.out')}") as file:
            correct_output = int(file.readline().rstrip())

        if output == correct_output:
            print(f"{filepath}: " + '\033[32m' + f"The solution is correct!" + '\033[m')
        else:
            print(f"{filepath}: " + '\033[31m' + f"The solution is incorrect." + '\033[m')
        
        print(100*'=')
    
    # Process all private inputs
    for filename in filter(lambda i: "public" not in i, inputs):
        filepath = f"{challenge_dir}/inputs/{filename}"
        print(f"{filepath}: Processing results...")

        # Call relevant puzzle solver
        try:
            text = open(filepath).read().rstrip()
            solve = getattr(s, f"part{args.part}")
            output = solve(text)
        except:
            solution = s.Solution(args)
            output = solution.input(filepath)
            print(f"{filepath}: The solution to the puzzle is: {output}.")

        print(100*'=')


if __name__ == "__main__":
    args = parse_args()
    if args.command == "run":
        run(args)
