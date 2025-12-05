from main import SolutionTemplate

class Solution(SolutionTemplate):
    def __init__(self, args):
        super().__init__(args)
        self.solution = 0

    def input(self, filename):
        with open(filename) as file:
            content = file.read().rstrip()

        if self.part == 1:
            self.solve()
        elif self.part == 2:
            self.solve()
        
        print(f"{filename}: Solution is: {self.solution}.")

        return self.solution
    
    def solve(self):
        return 0
