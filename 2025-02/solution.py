from main import SolutionTemplate

class Solution(SolutionTemplate):
    def __init__(self, args):
        super().__init__(args)
        self.total = 0 # Total sum of invalid IDs


    def input(self, filename):
        with open(filename) as file:
            line = file.readline().rstrip()
        
        ranges = line.split(",")

        for rng in ranges:
            limits = rng.split("-")
            min = int(limits[0])
            max = int(limits[1])

            invalid_ids = self.generate_invalid_ids(min, max)
            for i in invalid_ids:
                self.total += i

            if self.loglevel > 0:
                if len(invalid_ids) > 0:
                    print(f"Range {rng} has {len(invalid_ids)} invalid IDs: {invalid_ids}.")
                else:
                    print(f"Range {rng} contains no invalid IDs.")
        
        print(f"{filename}: The total sum of invidalid IDs is {self.total}.")
        
        return self.total


    def generate_invalid_ids(self, min, max):
        # Calculate orders of magnitude for limits of the range
        oom_min = self.order_of_magnitude(min)
        oom_max = self.order_of_magnitude(max)

        if oom_min == oom_max:
            oom = oom_min

            if self.loglevel > 1:
                print(f"Range {min}-{max} is in the same order of magnitute of {oom}.")

            if self.part == 1:
                invalid_ids = self.generate_invalid_ids_sublen(min, max, oom, 2)
                return invalid_ids

            elif self.part == 2:
                invalid_ids = []
                for sublen in range(2, oom+1):
                    invalid_ids += self.generate_invalid_ids_sublen(min, max, oom, sublen)

                # Deduplicate list of invalid IDs
                invalid_ids = list(set(invalid_ids))
                
                return invalid_ids
        else:
            if self.loglevel > 1:
                print(f"Range {min}-{max} is in different orders of magnitude of {oom_min} and {oom_max}, respectively.")

            invalid_ids = []
            for i in range(oom_min, oom_max+1):
                subrange_min = min if i == oom_min else int('1' + (i-1)*'0')
                subrange_max = max if i == oom_max else int(i*'9')

                invalid_ids += self.generate_invalid_ids(subrange_min, subrange_max)

            return invalid_ids
        

    def generate_invalid_ids_sublen(self, min: int, max: int, oom: int, sublen: int):
        invalid_ids = []

        if oom % sublen == 0:
            # Check combinations if the order of magnitude is divisible by the checked sublength
            cur = str(min)[:int(oom/sublen)]

            while True:
                if min <= int(sublen*cur) <= max:
                    invalid_ids.append(int(sublen*cur))
                elif int(sublen*cur) > max:
                    break
                
                cur = str(int(cur)+1)

        return invalid_ids
    

    def order_of_magnitude(self, num: int):
        """
        Calculate the order of magnitude of a given number.

        ## Examples
        - `order_of_magnitude(5) = 1`
        - `order_of_magnitude(999) = 3`
        
        :param num: Number to calculate the order of magnitude for
        """
        if (num / 10) < 1:
            return 1
        else:
            return self.order_of_magnitude(int(num/10)) + 1
