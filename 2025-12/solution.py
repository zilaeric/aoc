from main import SolutionTemplate


class Shape:
    def __init__(self, input):
        splits = input.split('\n')
        self.id = int(splits[0].split(':')[0])
        self.grid = [[True if col == '#' else False for col in row] for row in splits[1:]]
        self.size = sum([sum(self.grid[i]) for i in range(len(self.grid))])

    def __str__(self) -> str:
        grid_str = '\n'.join([''.join(['1' if col else '0' for col in row]) for row in self.grid])
        return f"{self.id}: \n{grid_str}"


class Region:
    def __init__(self, input):
        splits = input.split(': ')
        self.w = int(splits[0].split('x')[0])
        self.h = int(splits[0].split('x')[1])
        self.size = self.w * self.h
        self.shapes = [int(i) for i in splits[1].split(' ')]

    def __str__(self) -> str:
        return f"{self.w}x{self.h}: {self.shapes}"


class Solution(SolutionTemplate):
    def __init__(self, args):
        super().__init__(args)
        self.solution = 0

    def input(self, filename):
        with open(filename) as file:
            input = file.read().rstrip()

        if self.part == 1:
            self.solve(input)
        elif self.part == 2:
            self.solve(input)
        
        print(f"{filename}: There are {self.solution} regions that can fit all of the presents listed.")

        return self.solution
    
    def solve(self, input: str):
        splits = input.split('\n\n')
        shapes = [Shape(i) for i in splits[:-1]]
        regions = [Region(i) for i in splits[-1].split('\n')]

        if self.loglevel > 0:
            print(f"There is a total of {len(shapes)} shapes and {len(regions)} regions.")

        solution = {
            'P': 0,
            'U': 0,
            'I': 0
        }
        for region in regions:
            if self.loglevel > 1:
                print(region)

            # Check lower bound of solvable regions
            full_squares = int(region.w/3)*int(region.h/3)
            if full_squares >= sum(region.shapes):
                if self.loglevel > 1:
                    print(f"Possible! It is easy to fit {sum(region.shapes)} shapes when there are {full_squares} squares available.")
                    
                solution['P'] += 1
                continue

            # Check upper bound of solvable regions
            total_size = sum([region.shapes[s]*shapes[s].size for s in range(len(region.shapes))])
            if total_size > region.size:
                if self.loglevel > 1:
                    print(f"Impossible! Trying to fit shapes of size {total_size} into grid of size {region.size}.")

                solution['I'] += 1
                continue

        self.solution = solution['P']

        if self.loglevel > 0:
            print(f"It is definitely possible to fit {solution['P']} shapes.")
            print(f"It is definitely impossible to fit {solution['I']} shapes.")
            print(f"It is uncertain if we can fit the other {len(regions)-solution['P']-solution['I']} shapes.")
