from main import SolutionTemplate

import z3

class Machine:
    def __init__(self, input):
        splits = input.split(' ')

        self.diagram = splits[0][1:-1]

        self.buttons = [[int(j) for j in i[1:-1].split(',')] for i in splits[1:-1]]
        self.buttons_map = [[1 if j in button else 0 for j in range(len(self.diagram))] for button in self.buttons]
        
        self.joltages = [int(j) for j in splits[-1][1:-1].split(',')]

    def solve(self, target: str) -> int:
        """
        Define and solve linear programming optimization problem for the puzzle.
        
        :param target: Optimization target (`'lights'` ~ correct lights, `'joltage'` ~ 
        matching joltage)
        :type target: str
        :return: Solution to the optimization problem
        :rtype: int
        """
        # Initialize variables for linear programming optimization problem
        solution = z3.Int('S') # Final solution
        lights = [z3.Int('L%i' % i) for i in range(len(self.diagram))] # Activations per light
        buttons = [z3.Int('B%i' % i) for i in range(len(self.buttons))] # Presses per button
        
        # Solution is the total number of button presses
        c_solution = [solution == sum(buttons)]

        # Light is activated as many times as the buttons wired to it are pressed
        c_lights = [lights[l] == sum([buttons[b]*self.buttons_map[b][l] for b in range(len(buttons))]) for l in range(len(lights))]

        # Buttons cannot be pressed negative amount of times
        c_buttons = [button >= 0 for button in buttons]

        # Add target-specific optimization constraints
        if target == 'lights':
            # Final light position must match indicator light diagram
            c_target = [lights[l] % 2 == 1 if self.diagram[l] == '#' else lights[l] % 2 == 0 for l in range(len(lights))]
        elif target == 'joltage':
            # Final light activations must match joltage requirements
            c_target = [lights[l] == self.joltages[l] for l in range(len(lights))]
        
        # Initialize optimization problem, add constraints, and find minimal solution
        o = z3.Optimize()
        o.add(c_solution + c_lights + c_buttons + c_target)
        o.minimize(solution)
        o.check()

        return int(str(o.model()[solution]))


class Solution(SolutionTemplate):
    def __init__(self, args):
        super().__init__(args)
        self.solution = 0

    def input(self, filename):
        with open(filename) as file:
            input = file.read().rstrip()

        if self.part == 1:
            self.solve(input, 'lights')
        elif self.part == 2:
            self.solve(input, 'joltage')
        
        print(f"{filename}: The fewest number fo presses possible is {self.solution}.")

        return self.solution
    
    def solve(self, input: str, target: str):
        """
        Solve puzzle depending on the optimization target.
        
        :param input: String containing one machine configuration per line
        :type input: str
        :param target: Optimization target (`'lights'` ~ correct lights, `'joltage'` ~ 
        matching joltage)
        :type target: str
        """
        machines = [Machine(i) for i in input.split('\n')]
        solutions = [machine.solve(target) for machine in machines]
        self.solution = sum(solutions)
