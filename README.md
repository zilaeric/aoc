# Advent of Code solutions

Here are my solutions to [Advent of Code](https://adventofcode.com). To solve puzzles,
I am employing Python without any dependencies.

## Usage

The program has the following required and optional CLI parameters:

```
usage: main.py [-h] [-i INPUT] [-ll LOGLEVEL] year challenge {1,2}

positional arguments:
  year                  Advent of Code edition (e.g. '2025')
  challenge             challenge identifier (e.g. '04')
  {1,2}                 part of challenge identifier (e.g. '1')

options:
  -h, --help            show this help message and exit
  -i, --input INPUT     input file identifier (e.g. 'public')
  -ll, --loglevel LOGLEVEL
                        logging level {'0': only solution, '1': info, '2': debug}
```

For example, to run the "Day 3: Lobby - Part One" puzzle from Advent of Code 2025 for
all available inputs, run:
```
python main.py 2025 03 1
```

In another example, to run the "Day 1: Secret Entrance - Part Two" puzzle from Advent
of Code 2025 for input `public.in` while seeing info-level logs, run:
```
python main.py 2025 01 2 -i public -ll 1
```
