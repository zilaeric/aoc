from __future__ import annotations

from main import SolutionTemplate


class Tile:
    def __init__(self, input):
        axes = input.split(',')
        self.col = int(axes[0])
        self.row = int(axes[1])

    def __str__(self) -> str:
        return f"({str(self.row)},{str(self.col)})"


class Rectangle:
    def __init__(self, tile_1: Tile, tile_2: Tile):
        self.tile_1 = tile_1
        self.tile_2 = tile_2

        # Calculate position of the bottom-left corner
        self.col = min(tile_1.col, tile_2.col)
        self.row = min(tile_1.row, tile_2.row)

        # Calculate width and height of the rectangle
        self.width = abs(tile_1.col - tile_2.col) + 1
        self.height = abs(tile_1.row - tile_2.row) + 1

        # Calculate area of the rectangle
        self.area = self.width*self.height

    def __str__(self):
        return f"{str(self.tile_1)}x{str(self.tile_2)} => Rectangle starting at ({self.col},{self.row}) with {self.width}x{self.height} (wxh) with size {str(self.area)}"
    
    def collision(self, other: Rectangle):
        """
        Check if the current rectangle collides with the given rectangle.
        
        :param other: Rectangle to check for collision with the current rectangle
        :type other: Rectangle
        """
        # Check for collision using AABB collision detection
        if self.col + 1 < other.col + other.width and   \
            self.col + self.width - 1 > other.col and   \
            self.row + 1 < other.row + other.height and \
            self.row + self.height - 1 > other.row:
            return True
        else:
            return False


class Solution(SolutionTemplate):
    def __init__(self, args):
        super().__init__(args)
        self.solution = 0

    def input(self, filename):
        with open(filename) as file:
            inputs = file.read().rstrip()

        if self.part == 1:
            self.solve(inputs, False)
        elif self.part == 2:
            self.solve(inputs, True)
        
        print(f"{filename}: The maximum size of a rectangle formed across tiles is {self.solution}.")

        return self.solution
    
    def solve(self, inputs: str, restricted: bool):
        """
        Determine the maximum size of a rectangle with corners on input tiles.
        
        :param inputs: String containing one input tile per line
        :type inputs: str
        :param restricted: Flag determining whether formed rentangle must be within
        bounds of the polygon created by adding edges between input tiles
        :type restricted: bool
        """
        tiles = [Tile(input) for input in inputs.split('\n')]
        rectangles = [Rectangle(tiles[i], tiles[j]) for i in range(len(tiles)) for j in range(i, len(tiles))]

        # Sort all rectangles by decreasing size
        rectangles.sort(key=lambda rectangle: rectangle.area, reverse=True)

        if not restricted:
            self.solution = rectangles[0].area
        else:
            tiles.append(tiles[0]) # Add first tile to the end to connect last and first

            for rectangle in rectangles:
                no_collision = True

                if self.loglevel > 1:
                    print(f"{str(rectangle)}")

                # Check that no edge collides with the inner rectangle
                for i in range(len(tiles)-1):
                    if rectangle.collision(Rectangle(tiles[i], tiles[i+1])):
                        no_collision = False

                        if self.loglevel > 1:
                            print(f"{str(rectangle)} collided with edge from {str(tiles[i])} to {str(tiles[i+1])}!")
                        
                        break

                if no_collision:
                    self.solution = rectangle.area
                    break
