import argparse
import os
from importlib.machinery import SourceFileLoader

class SolutionTemplate:
    def __init__(self, args):
        self.part = args.part # Part of the challenge
        self.loglevel = args.loglevel # Logging output flag {0: solution, 1: info, 2: debug}
    
    def input(self, filename: str):
        raise NotImplementedError()


def parse_args():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "year",
        type=str,
        default='2025',
        help="Advent of Code edition (e.g. '2025')"
    )
    parser.add_argument(
        "challenge",
        type=str,
        help="challenge identifier (e.g. '04')"
    )
    parser.add_argument(
        "part",
        type=int,
        choices=[1,2],
        help="part of challenge identifier (e.g. '1')"
    )
    parser.add_argument(
        "-i", "--input",
        type=str,
        required=False,
        help="input file identifier (e.g. 'public')",
    )
    parser.add_argument(
        "-ll", "--loglevel",
        type=int,
        required=False,
        default=0,
        help="logging level {'0': only solution, '1': info, '2': debug}"
    )

    return parser.parse_args()


def main(args):
    # Load Solution class for the specified year and challenge
    challenge_dir = f"{args.year}-{args.challenge}"
    s = SourceFileLoader("solution",f"{challenge_dir}/solution.py").load_module()

    if args.input:
        # Process input file passed as argument
        solution = s.Solution(args)
        filename = f"{challenge_dir}/inputs/{args.input}.in"
        print(f"{filename}.in: Processing results...")
        solution.input(filename)
    else:
        # Process all input files from the /inputs/ directory
        inputs = os.listdir(f"{challenge_dir}/inputs")
        
        # Process all public inputs
        for filename in filter(lambda i: "public" in i, inputs):
            solution = s.Solution(args)
            filename = f"{challenge_dir}/inputs/{filename}"
            print(f"{filename}: Processing results...")
            solution.input(filename)
            print(100*'=')
        
        # Process all private inputs
        for filename in filter(lambda i: "public" not in i, inputs):
            solution = s.Solution(args)
            filename = f"{challenge_dir}/inputs/{filename}"
            print(f"{filename}: Processing results...")
            solution.input(filename)
            print(100*'=')


if __name__ == "__main__":
    args = parse_args()
    main(args)
