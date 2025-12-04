from main import SolutionTemplate

class Memory:
    def __init__(self, init_vals, init_idxs):
        self.size = len(init_vals) # Memory size
        self.vals = list(init_vals) # Current values in the memory
        self.idxs = list(init_idxs) # Current indices of values in the memory

    def insert(self, val, idx, where):
        if val >= self.vals[where]:
            # Replace value and index from the `where` position
            replaced_val, replaced_idx = self.vals[where], self.idxs[where]
            self.vals[where], self.idxs[where] = val, idx

            # Try to replace value and index from the next position
            if where+1 < self.size:
                self.insert(replaced_val, replaced_idx, where+1)


class Solution(SolutionTemplate):
    def __init__(self, args):
        super().__init__(args)
        self.total_joltage = 0

    def input(self, filename):
        with open(filename) as file:
            while bank := file.readline().rstrip():
                if self.part == 1:
                    self.maximize_bank(bank, 2)
                elif self.part == 2:
                    self.maximize_bank(bank, 12)                
        
        print(f"{filename}: The total output joltage is {self.total_joltage}.")

        return self.total_joltage

    def maximize_bank(self, bank: str, batteries: int):
        """
        Find the maximum possible joltage of the given bank for the given number of 
        batteries to be activated.
        
        :param bank: String of digits representing joltage of each battery in the bank
        :type bank: str
        :param batteries: Number of batteries that can be activated in the bank
        :type batteries: int
        """
        # Generate memory with the ending sequence of the bank
        memory = Memory(bank[-batteries:], [i for i in range(len(bank)-batteries, len(bank))])

        # Iterate over bank from end while attempting to add every battery into memory
        for battery in range(len(bank)-batteries, 0, -1):
            memory.insert(bank[battery-1], battery-1, 0)

        if self.loglevel > 0:
            for i in reversed(memory.idxs):
                bank = self.highlight(bank, i)
            print(f"{bank} => {''.join(memory.vals)}")
        
        # Increment total joltage by the joltage achieved for the current bank
        self.total_joltage += int(''.join(memory.vals))

    def highlight(self, str: str, idx: int) -> str:
        """
        Highlight character of `str` at index `idx` with green color
        
        :param str: Original string
        :type str: str
        :param idx: Position of the character in the original string to highlight
        :type idx: int
        :return: String `str` with character at position `idx` highlighted in green
        :rtype: str
        """
        return str[:idx] + '\033[32m' + str[idx] + '\033[m' + str[idx+1:]
