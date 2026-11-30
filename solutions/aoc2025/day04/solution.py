from main import SolutionTemplate

class Map:
    def __init__(self, map):
        self.grid = self.create_grid(map)
        self.h = len(self.grid)
        self.w = len(self.grid[0])
        self.coverage = [self.w*[0] for i in range(self.h)]

    def cover(self):
        self.coverage = [self.w*[0] for i in range(self.h)]

        for i in range(self.h):
            for j in range(self.w):
                if self.grid[i][j]:
                    # Process top-left
                    if i-1 >= 0 and j-1 >= 0:
                        if self.grid[i-1][j-1] and self.coverage[i-1][j-1] < 4:
                            self.coverage[i-1][j-1] += 1

                    # Process top
                    if i-1 >= 0:
                        if self.grid[i-1][j] and self.coverage[i-1][j] < 4:
                            self.coverage[i-1][j] += 1

                    # Process top-right
                    if i-1 >= 0 and j+1 < self.w:
                        if self.grid[i-1][j+1] and self.coverage[i-1][j+1] < 4:
                            self.coverage[i-1][j+1] += 1

                    # Process left
                    if j-1 >= 0:
                        if self.grid[i][j-1] and self.coverage[i][j-1] < 4:
                            self.coverage[i][j-1] += 1

                    # Process right
                    if j+1 < self.w:
                        if self.grid[i][j+1] and self.coverage[i][j+1] < 4:
                            self.coverage[i][j+1] += 1

                    # Process bottom-left
                    if i+1 < self.h and j-1 >= 0:
                        if self.grid[i+1][j-1] and self.coverage[i+1][j-1] < 4:
                            self.coverage[i+1][j-1] += 1

                    # Process bottom
                    if i+1 < self.h:
                        if self.grid[i+1][j] and self.coverage[i+1][j] < 4:
                            self.coverage[i+1][j] += 1

                    # Process bottom-right
                    if i+1 < self.h and j+1 < self.w:
                        if self.grid[i+1][j+1] and self.coverage[i+1][j+1] < 4:
                            self.coverage[i+1][j+1] += 1

    def remove_rolls(self):
        removed_rolls = 0
        for i in range(self.h):
            for j in range(self.w):
                if self.grid[i][j] and self.coverage[i][j] < 4:
                    removed_rolls += 1
                    self.grid[i][j] = False

        return removed_rolls

    def create_grid(self, map):
        grid = []

        rows = map.split('\n')
        for row in rows:
            grid.append([True if i == '@' else False for i in row])

        return grid

    def print_map(self):
        print(f"Currently, the map ({self.h}x{self.w}) has the following structure:")
        print(self.visualize_map())

    def visualize_map(self):
        out = '\n'.join([''.join(['@' if i else '.' for i in row]) for row in self.grid])

        return out

    def print_coverage(self):
        print(f"The coverage of the map is as follows:")
        print(self.visualize_coverage())

    def visualize_coverage(self):
        out = []
        for i in range(self.h):
            row = []
            for j in range(self.w):
                if self.grid[i][j]:
                    if self.coverage[i][j] < 4:
                        row.append('\033[32m' + str(self.coverage[i][j]) + '\033[m')
                    else:
                        row.append('\033[31m' + str(self.coverage[i][j]) + '\033[m')
                else:
                    row.append('.')
            
            out.append(row)

        return '\n'.join([''.join(row) for row in out])


class Solution(SolutionTemplate):
    def __init__(self, args):
        super().__init__(args)
        self.accessible_rolls = 0

    def input(self, filename):
        with open(filename) as file:
            map = file.read().rstrip()

        if self.part == 1:
            self.optimize_work(map, False)
        elif self.part == 2:
            self.optimize_work(map, True)
        
        print(f"{filename}: There is {self.accessible_rolls} rolls of paper that can be accessed by a forklift.")

        return self.accessible_rolls
    
    def optimize_work(self, map: str, repeated: bool):
        map = Map(map)

        while True:
            if self.loglevel > 0:
                map.print_map()

            map.cover()

            if self.loglevel > 0:
                map.print_coverage()
            
            removed = map.remove_rolls()
            self.accessible_rolls += removed

            if repeated and self.loglevel > 0:
                print(f"A total of {removed} rolls were removed!\n")

            if not repeated or removed == 0:
                break
