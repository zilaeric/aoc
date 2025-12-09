from __future__ import annotations

from main import SolutionTemplate

class JunctionBox:
    def __init__(self, id, input):
        self.id = id
        axes = input.split(',')
        self.x = int(axes[0])
        self.y = int(axes[1])
        self.z = int(axes[2])

    def distance(self, box: JunctionBox) -> float:
        """
        Calculate distance from another junction box as Euclidean distance.
        
        :param box: Junction box to calculate distance to
        :type box: JunctionBox
        :return: Distance between this junction box and the given junction box
        :rtype: float
        """
        return ((self.x-box.x)**2 + (self.y-box.y)**2 + (self.z-box.z)**2)**(1/2)
    
    def __str__(self):
        return f"({self.x},{self.y},{self.z})"
    

class Edge:
    def __init__(self, box_1: JunctionBox, box_2: JunctionBox):
        self.box_1 = box_1
        self.box_2 = box_2
        self.distance = box_1.distance(box_2) # Euclidean distance between the two boxes


class DSU:
    def __init__(self, boxes: list[JunctionBox]):
        self.total = len(boxes)
        self.groups = {box.id : box.id for box in boxes}
        self.sizes = self.total*[1]

    def find(self, box: JunctionBox) -> int:
        """
        For given box, retrieve the group it belongs to.
        
        :param box: Junction box to retrieve group for
        :type box: JunctionBox
        :return: Identifier of the group given junction box belongs to
        :rtype: int
        """
        return self.groups[box.id]
    
    def union(self, box_1: JunctionBox, box_2: JunctionBox) -> bool:
        """
        Connect first and second box by putting them in the same group.
        
        :param box_1: First box that should be connected
        :type box_1: JunctionBox
        :param box_2: Second box that should be connected
        :type box_2: JunctionBox
        :return: True if all boxes in existance belong to the same group at the end
        :rtype: bool
        """
        if self.groups[box_1.id] < self.groups[box_2.id]:
            # Assign second box to group of the first box
            original = self.groups[box_2.id]
            new = self.groups[box_1.id]
            self.groups[box_2.id] = new
        else:
            # Assign first box to group of the second box
            original = self.groups[box_1.id]
            new = self.groups[box_2.id]
            self.groups[box_1.id] = new

        # Move every box from the reassigned group to the new group
        for box, group in self.groups.items():
            if group == original:
                self.groups[box] = new

        # Update group sizes
        self.sizes[new] += self.sizes[original]
        self.sizes[original] = 0

        # Return true if all boxes are in a single group
        return self.sizes[new] == self.total

    def largest(self, n: int) -> int:
        """
        Calculate product of sizes of top `n` largest groups.
        
        :param n: Number of groups to include in the product
        :type n: int
        :return: Product of sizes of 
        :rtype: int
        """
        sizes = self.sizes
        sizes.sort(reverse=True)

        # Multiply sizes of top n groups together
        product = 1
        for size in sizes[:n]:
            product *= size

        return product


class Solution(SolutionTemplate):
    def __init__(self, args):
        super().__init__(args)
        self.solution = 0

    def input(self, filename):
        with open(filename) as file:
            input = file.read().rstrip()

        if self.part == 1:
            if 'public' in filename:
                self.solve(input, 10)
            else:
                self.solve(input, 1000)
        elif self.part == 2:
            self.solve(input, None)
        
        print(f"{filename}: Multiplying the sizes of the three largest circuits together gives {self.solution}.")

        return self.solution
    
    def solve(self, input, iterations):
        # Parse input and construct junction boxes
        lines = input.split('\n')
        boxes = [JunctionBox(i, lines[i]) for i in range(len(lines))]

        # Calculate pairwise distances between all junction boxes and sort by distance
        edges = [Edge(boxes[i], boxes[j]) for i in range(len(boxes)) for j in range(i+1, len(boxes))]
        edges.sort(key=lambda edge: edge.distance)

        # Kruskal's algorithm
        dsu = DSU(boxes)
        if iterations is not None:
            for i in range(iterations):
                # Connect boxes to the same group if they are not already
                if dsu.find(edges[i].box_1) != dsu.find(edges[i].box_2):
                    dsu.union(edges[i].box_1, edges[i].box_2)

            # Calculate product of sizes of top three largest groups 
            self.solution = dsu.largest(3)
        else:
            i = 0
            while True:
                if dsu.find(edges[i].box_1) != dsu.find(edges[i].box_2):
                    final = dsu.union(edges[i].box_1, edges[i].box_2)

                # Finish iterating if all junction boxes are in the same group
                if final:
                    # Multiply x-axis of boxes of the last edge together
                    self.solution = edges[i].box_1.x * edges[i].box_2.x
                    break
                
                i += 1
