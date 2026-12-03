# Advent of Code solutions

My solutions to [Advent of Code](https://adventofcode.com), written in Python using only the standard library.

## Usage

The solutions include a simple CLI to create scaffolding for new challenges and run existing solutions.

### Start a new challenge

```
usage: main.py new [-h] year challenge

positional arguments:
  year        Advent of Code edition (e.g. '2025')
  challenge   challenge identifier (e.g. '4')

options:
  -h, --help  show this help message and exit
```

For example, to create scaffolding for the "Day 1: Dusty Shed" puzzle from Advent of Code 2026, run:

```
python main.py new 2026 1
```

### Run a solution

```
usage: main.py run [-h] [-ll LOGLEVEL] year challenge {1,2} [path]

positional arguments:
  year                  Advent of Code edition (e.g. '2025')
  challenge             challenge identifier (e.g. '4')
  {1,2}                 part of challenge identifier (e.g. '1')
  path                  input file relative to the challenge folder (default: 'private.in')

options:
  -h, --help            show this help message and exit
  -ll, --loglevel LOGLEVEL
                        logging level {'0': only solution, '1': info, '2': debug}
```

For example, to evaluate the "Day 3: Lobby - Part One" puzzle from Advent of Code 2025, run:
```
python main.py run 2025 3 1
```

### Test a solution

```
usage: main.py test [-h] year challenge [{1,2}]

positional arguments:
  year        Advent of Code edition (e.g. '2025')
  challenge   challenge identifier (e.g. '4')
  {1,2}       part of challenge identifier (default: both parts)

options:
  -h, --help  show this help message and exit
```

For example, to test the solution of the "Day 3: Lobby - Part One" puzzle from Advent of Code 2025, run:
```
python main.py test 2025 3 1
```
