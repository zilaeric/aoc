import logging

log = logging.getLogger(__name__)


class Forest:
    def __init__(self, forest: list[str]):
        # Calculate forest dimensions
        self.rows = len(forest)
        self.cols = len(forest[0])

        # Create a sparse representation of the forest
        self.forest = {}
        for row in range(self.rows):
            # Collect positions of all trees in a row
            forest_row = []
            for col in range(self.cols):
                if forest[row][col] == "#":
                    forest_row.append(col)

            # Exclude row if empty
            if len(forest_row) > 0:
                self.forest[row] = forest_row

        log.debug(f"The sparse representation of the forest: {self.forest}")

    def count_squares(self, rotations: bool = False) -> int:
        """
        Count the number of (possibly rotated) tree-cornered squares in the forest.

        :param rotations: Flag to include rotated squares, defaults to False
        :type rotations: bool, optional
        :return: Number of squares with trees as corners
        :rtype: int
        """
        squares = 0

        # Inspect forest in a row-by-row manner
        for row in self.forest:
            # Include all trees in the current row as candidates for the top-left corner
            tl_candidates = self.forest[row]
            log.info(f"Top-left corner candidates for row {row}: {tl_candidates}")

            for tl_col in tl_candidates:
                log.debug(f"Checking top-left corner candidate {row, tl_col}")

                # Include trees to the candidate's right as top-right candidates
                for tr_col in filter(lambda x: x > tl_col, self.forest[row]):
                    # Determine square coordinate shift
                    shift = tr_col - tl_col

                    # Determine coordinates of all corner trees
                    tl_tree = (row, tl_col)
                    tr_tree = (row, tr_col)
                    bl_tree = (row + shift, tl_col)
                    br_tree = (row + shift, tr_col)

                    # Check all conditions to validate square:
                    # 1. Bottom row is not out of the forest's bounds
                    # 2. Bottom row contains at least one tree
                    # 3. Bottom-left corner tree is in the forest
                    # 4. Bottom-right corner tree is in the forest
                    if (
                        bl_tree[0] < self.rows
                        and bl_tree[0] in self.forest
                        and bl_tree[1] in self.forest[bl_tree[0]]
                        and br_tree[1] in self.forest[br_tree[0]]
                    ):
                        log.debug(f"New: {tl_tree, tr_tree, bl_tree, br_tree}")
                        squares += 1

                if rotations:
                    # Check rows below the candidate for top-right candidates
                    for tr_row in filter(lambda x: x > row, self.forest):
                        for tr_col in filter(lambda x: x > tl_col, self.forest[tr_row]):
                            # Determine square coordinate shift
                            shift_cols = tr_col - tl_col
                            shift_rows = tr_row - row

                            # Determine coordinates of all corner trees
                            tl_tree = (row, tl_col)
                            tr_tree = (tr_row, tr_col)
                            bl_tree = (row + shift_cols, tl_col - shift_rows)
                            br_tree = (tr_row + shift_cols, tr_col - shift_rows)

                            # Check all conditions to validate rotated square:
                            # 1. Bottom-left corner is not out of the forest's bounds
                            # 2. Bottom-right corner is not out of the forest's bounds
                            # 3. Bottom-left corner row contains at least one tree
                            # 4. Bottom-right corner row contains at least one tree
                            # 5. Bottom-left corner tree is in the forest
                            # 6. Bottom-right corner tree is in the forest
                            if (
                                bl_tree[1] >= 0
                                and br_tree[0] <= self.rows
                                and bl_tree[0] in self.forest
                                and br_tree[0] in self.forest
                                and bl_tree[1] in self.forest[bl_tree[0]]
                                and br_tree[1] in self.forest[br_tree[0]]
                            ):
                                log.debug(f"New: {tl_tree, tr_tree, bl_tree, br_tree}")
                                squares += 1

        return squares


def part1(text: str) -> int:
    """
    Count the number of tree-cornered squares in the forest.

    :param text: String representing a forest grid with trees (#) and empty spots (.)
    :type text: str
    :return: Number of squares with trees as corners
    :rtype: int
    """
    forest = Forest(text.split("\n"))
    return forest.count_squares()


def part2(text: str) -> int:
    """
    Count the number of tree-cornered squares in the forest including all rotations.

    :param text: String representing a forest grid with trees (#) and empty spots (.)
    :type text: str
    :return: Number of squares with trees as corners, including all possible rotations
    :rtype: int
    """
    forest = Forest(text.split("\n"))
    return forest.count_squares(rotations=True)
