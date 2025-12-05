from main import SolutionTemplate

class Range:
    def __init__(self, range):
        self.min = int(range.split('-')[0])
        self.max = int(range.split('-')[1])


class IngredientDatabase:
    def __init__(self, ranges, loglevel):
        self.ranges = [Range(range) for range in ranges]
        self.ranges.sort(key=lambda i: i.min)
        self.loglevel = loglevel

    def collapse_ranges(self):
        """
        Remove overlaps between ranges and combine neighboring ranges.
        """
        if self.loglevel > 0:
            print(f"There were {len(self.ranges)} ranges before pruning.")

        for i in reversed(range(len(self.ranges))):
            min_i = self.ranges[i].min
            max_i = self.ranges[i].max

            if self.loglevel > 1:
                print(f"Trying to prune range {min_i}-{max_i} at index {i}.")

            pruned = False # Logging flag
            for j in reversed(range(i)):
                min_j = self.ranges[j].min
                max_j = self.ranges[j].max

                # Check and prune if there is an overlap with another range
                if min_j-1 <= min_i <= max_j+1 or min_j-1 <= max_i <= max_j+1:
                    # Set lower bound of the collapsed range
                    if min_i < min_j:
                        self.ranges[j].min = min_i

                    # Set upper bound of the collapsed range
                    if max_j < max_i:
                        self.ranges[j].max = max_i

                    if self.loglevel > 1:
                        print(f"Collapsed {min_i}-{max_i} and {min_j}-{max_j} into {self.ranges[j].min}-{self.ranges[j].max}!")
                    
                    # Remove pruned range and move on to the next range
                    self.ranges.pop(i)
                    pruned = True
                    break

            if not pruned and self.loglevel > 1:
                print(f"The range {min_i}-{max_i} was not pruned.")
        
        if self.loglevel > 0:
            print(f"There are {len(self.ranges)} ranges after pruning.")

    def check(self, ingredients: list[int]) -> int:
        """
        For every ingredient ID in `ingredients`, check if it lies within fresh 
        ingredient ID ranges.
        
        :param ingredients: List of ingredient IDs to check for freshness
        :type ingredients: list[int]
        :return: Total number of ingredient IDs from `ingredients` verified as fresh
        :rtype: int
        """
        fresh_ingredients = 0
        for i in ingredients:
            for j in self.ranges:
                if j.min <= i <= j.max:
                    fresh_ingredients += 1
                    break
        
        return fresh_ingredients

    def count(self) -> int:
        """
        Determine the total number of ingredient IDs considered fresh.
        
        :return: Total number of ingredient IDs in fresh ingredient ID ranges
        :rtype: int
        """
        fresh_ingredients = 0
        for range in self.ranges:
            fresh_ingredients += 1 + range.max - range.min

            if self.loglevel > 1:
                print(f"The final range is {range.min}-{range.max} and contains {1+range.max-range.min} ingredient IDs.")
        
        return fresh_ingredients


class Solution(SolutionTemplate):
    def __init__(self, args):
        super().__init__(args)
        self.fresh_ingredients = 0

    def input(self, filename):
        with open(filename) as file:
            # Parse ingredient ranges
            ranges = []
            while line := file.readline().rstrip():
                ranges.append(line)
            
            # Parse ingredients
            ingredients = []
            while line := file.readline().rstrip():
                ingredients.append(line)

        if self.part == 1:
            self.solve(ranges, ingredients)
        elif self.part == 2:
            self.solve(ranges)
        
        print(f"{filename}: A total of {self.fresh_ingredients} of the available ingredient IDs are fresh.")

        return self.fresh_ingredients
    
    def solve(self, ranges, ingredients=None) -> int:
        db = IngredientDatabase(ranges, self.loglevel)
        db.collapse_ranges()

        if ingredients:
            # Check how many of the provided ingredient IDs are fresh
            ingredients = [int(ingredient) for ingredient in ingredients]
            self.fresh_ingredients = db.check(ingredients)
        else:
            # Count how many ingredient IDs are fresh in total
            self.fresh_ingredients = db.count()
