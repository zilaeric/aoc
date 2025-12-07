from __future__ import annotations

from main import SolutionTemplate

class Node:
    def __init__(self, row: int, column: int):
        self.row = row
        self.column = column
        self.left = None
        self.right = None
        self.parents = []
        self.timelines = 0

    def add_parent(self, parent: Node):
        self.parents.append(parent)

    def __str__(self):
        if len(self.parents) > 0:
            return '\033[32m' + '^' + '\033[m'
        else:
            return '^'


class Tree:
    def __init__(self, grid: str):
        self.grid = [list(row) for row in grid.split('\n')]
        self.S = ''.join(self.grid[0]).find('S')
        self.h = len(self.grid)
        self.w = len(self.grid[0])

    def process_grid(self):
        """
        Remove empty lines and the first line from the grid.
        """
        for i in reversed(range(len(self.grid))):
            if ''.join(self.grid[i]) == self.w*'.':
                self.grid.pop(i)

        self.grid.pop(0)
        self.h = len(self.grid)

    def create_tree(self):
        # Add a line of leaf nodes
        self.grid.append([Node(self.h, j) for j in range(self.w)])

        # Create tree from top to bottom
        self.add_node(0, self.S, None)

        # Save root of the tree
        self.root = self.grid[0][self.S]

    def add_node(self, row: int, column: int, parent: Node):
        """
        Recursively build tree while inserting nodes in the grid.
        
        :param row: Row of the grid to process
        :type row: int
        :param column: Column of the grid to process
        :type column: int
        :param parent: Node that should be set as the parent of the added node
        :type parent: Node
        """
        node = self.grid[row][column] # Retrieve the node to process

        if type(node) == Node:
            # Add parent and return node if the current grid position already has one
            node.add_parent(parent)
            return node
        
        elif node == '^':
            # Create node if the current grid position does not have a node yet
            node = Node(row, column)
            node.add_parent(parent)

            # Save the new node in the grid
            self.grid[row][column] = node

            # Ensure the new node has correct children assigned
            node.left = self.add_node(row+1, column-1, node)
            node.right = self.add_node(row+1, column+1, node)

            return node
        
        elif node == '.':
            # Continue downwards if the current grid position is empty
            return self.add_node(row+1, column, parent)
        
    def count_nodes(self) -> int:
        """
        Count the total number of non-leaf nodes in the tree.
        
        :return: Number of non-leaf nodes in the tree
        :rtype: int
        """
        total = 0

        for i in range(self.h):
            for j in range(self.w):
                node = self.grid[i][j]
                if type(node) == Node and (node.left or node.right):
                    total += 1

        return total
    
    def count_paths(self) -> int:
        """
        Count the total number of paths in the tree.
        
        :return: Number of possible paths from the root node to a leaf node
        :rtype: int
        """
        self.root.timelines = 1 # Set the number of possible timelines for the root node
        for i in range(1, self.h+1):
            for j in range(self.w):
                if type(self.grid[i][j]) == Node:
                    node = self.grid[i][j]
                    # Timelines of a node are the sum of its parents' timelines
                    node.timelines = sum([parent.timelines for parent in node.parents])
        
        return sum([leaf.timelines for leaf in self.grid[-1]])

    def print(self):
        print(f"Current dimensions of the tree are ({self.h}x{self.w}):")
        print('\n'.join([''.join([str(item) for item in row]) for row in self.grid]))


class Solution(SolutionTemplate):
    def __init__(self, args):
        super().__init__(args)
        self.solution = 0

    def input(self, filename):
        with open(filename) as file:
            grid = file.read().rstrip()

        if self.part == 1:
            self.solve(grid, False)
        elif self.part == 2:
            self.solve(grid, True)
        
        print(f"{filename}: The beam will be split a total of {self.solution} times.")

        return self.solution
    
    def solve(self, grid: str, quantum: bool):
        """
        Solve problem defined by tree in `grid` string.
        
        :param grid: Grid representation of the tree
        :type grid: str
        :param quantum: Boolean selecting approach to calculating solution
        :type quantum: bool
        """
        tree = Tree(grid)

        if self.loglevel > 0:
            tree.print()

        # Remove redundant lines from grid
        tree.process_grid()

        if self.loglevel > 0:
            tree.print()

        # Parse grid into tree that can be navigated
        tree.create_tree()

        if self.loglevel > 0:
            tree.print()

        if quantum:
            # Retrieve all possible timelines for lightbeam
            self.solution = tree.count_paths()
        else:
            # Count all nodes activated by lightbeam
            self.solution = tree.count_nodes()
