from main import SolutionTemplate

class Solution(SolutionTemplate):
    def __init__(self, args):
        super().__init__(args)
        self.grand_total = 0

    def input(self, filename):
        with open(filename) as file:
            homework = file.read().rstrip()

        if self.part == 1:
            self.solve(homework, 'horizontal')
        elif self.part == 2:
            self.solve(homework, 'vertical')
        
        print(f"{filename}: Solution is: {self.grand_total}.")

        return self.grand_total
    
    def solve(self, homework: str, approach: str):
        """
        Solve homework depending on parsing approach of choice.
        
        :param homework: String representing the homework consisting of algebra problems
        :type homework: str
        :param approach: 'horizontal' for inputs in line, 'vertical' for inputs in columns
        :type approach: str
        """
        lines = homework.split('\n')

        problems = self.parse_problems(lines[:-1], approach)
        ops = [op for op in lines[-1].split()]

        for i in range(len(ops)):
            # Choose and process operation for the current problem
            partial = self.sum(problems[i]) if ops[i] == '+' else self.product(problems[i])
            self.grand_total += partial

            if self.loglevel > 0:
                print(f"Operation {i+1}: {ops[i].join([str(problem) for problem in problems[i]])} = {partial}.")

    def parse_problems(self, lines: list[str], approach: str) -> list[int]:
        """
        Parse problems in the given string depending on the given approach.
        
        :param lines: Array of strings containing inputs to be parsed
        :type lines: list[str]
        :param approach: 'horizontal' for inputs in line, 'vertical' for inputs in columns
        :type approach: str
        :return: Problem inputs separated by problem
        :rtype: list[int]
        """
        problems = []
        if approach == 'horizontal':
            # Split line strings by whitespace for horizontal parsing
            vals = [[int(val) for val in line.split()] for line in lines]
            problems = [[vals[i][j] for i in range(len(vals))] for j in range(len(vals[0]))]
        elif approach == 'vertical':
            # Parse line strings character by character for vertical parsing
            problem = []
            for j in range(len(lines[0])):
                # Combine characters from all lines and remove whitespace
                val = ''.join([lines[i][j] for i in range(len(lines))]).rstrip()

                if val != '':
                    # Add input to current problem's inputs if non-empty column
                    problem.append(int(val))
                else:
                    # Finalize inputs for the current problem if empty column
                    problems.append(problem)
                    problem = []
            
            problems.append(problem) # Ensure last problem is added as well
        
        return problems

    def sum(self, vals: list[int]) -> int:
        """
        Return total sum of integeres in the given list of integers.
        
        :param vals: Values to be summed together
        :type vals: list[int]
        :return: Sum of values in `vals`
        :rtype: int
        """
        total = 0
        for val in vals:
            total += val

        return total

    def product(self, vals: list[int]) -> int:
        """
        Return total product of integeres in the given list of integers.
        
        :param vals: Values to be multiplied
        :type vals: list[int]
        :return: Product of values in `vals`
        :rtype: int
        """
        total = 1
        for val in vals:
            total *= val

        return total
