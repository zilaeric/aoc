from main import SolutionTemplate

class Solution(SolutionTemplate):
    def __init__(self, args):
        super().__init__(args)
        self.position = 50 # Current dial position
        self.password = 0 # Decrypted password

        if self.loglevel > 0:
            print(f"The dial starts by pointing at {self.position}")


    def input(self, filename):
        with open(filename) as file:
            while line := file.readline():
                rotation = line.rstrip() # Remove whitespace

                direction = rotation[0] # Parse rotation direction
                distance = int(rotation[1:]) # Parse rotation distance

                self.rotate(direction, distance) # Rotate dial by the current rotation

                if self.loglevel > 0:
                    print(f"The dial is rotated {rotation} to point at {self.position}.")
        
        print(f"{filename}: The actual password to open the door is {self.password}.")

        return self.password


    def rotate(self, direction, distance):
        current = self.position # Save current dial position

        sign = -1 if direction == 'L' else 1 # Determine rotation direction
        self.position += sign*distance # Determine new dial position with cropping
        self.position = self.position % 100 # Use modulo to crop to rotation space
        
        # Update password using password decryption method of choice
        self.update_password(current, sign, distance)


    def update_password(self, current, sign, distance):
        if self.part == 1:
            # Increment password if the final position is zero
            self.password += self.position == 0
        
        elif self.part == 2:
            # Remove full rotations and increment password accordingly
            full_rotations = int(distance/100)
            distance -= full_rotations*100
            self.password += full_rotations

            # Check if remaining rotation passes through zero
            if distance > 0:
                # Increment password if remaining rotation passes through zero
                new = current + sign*distance
                if (current > 0 and new < 0) or (new > 100):
                    self.password += 1

                # Increment password if the final position is zero
                self.password += self.position == 0
