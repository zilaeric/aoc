from __future__ import annotations

import logging

log = logging.getLogger(__name__)


class Light:
    def __init__(self, value: int):
        self.value = value
        self.neighbors = set()  # Lights directly connected to this light by wires
        self.xy = None  # Coordinates of the light, None until placed in the grid
        self.is_queued = False  # Flag to register if the light was queued for placing

    def __str__(self):
        return str(self.value)

    def __len__(self):
        return len(self.neighbors)

    def add_neighbor(self, neighbor: Light):
        self.neighbors.add(neighbor)

    def get_unplaced_neighbors(self):
        """
        Find all neighbors of the light which have not been placed in the grid yet.

        :return: List of neighbors without assigned coordinates
        :rtype: list[Light]
        """
        return [neighbor for neighbor in self.neighbors if not neighbor.xy]

    def count_unplaced_neighbors(self):
        """
        Count all neighbors of the light which have not been placed in the grid yet.

        :return: Number of neighbors without assigned coordinates
        :rtype: int
        """
        return len(self.get_unplaced_neighbors())


class LightGrid:
    def __init__(self, manual):
        # Create all nodes in the light grid
        self.lights: dict[int, Light] = {}
        for left, rights in manual:
            # Make sure the left light is in the grid
            if left not in self.lights:
                self.lights[left] = Light(left)

            for right in rights:
                # Make sure the right light is in the grid
                if right not in self.lights:
                    self.lights[right] = Light(right)

                # Add the right light among the left light's neighbors and vice versa
                self.lights[left].add_neighbor(self.lights[right])
                self.lights[right].add_neighbor(self.lights[left])

        # Calculate grid size needed to capture all lights and initialize grid
        self.size = int(len(self.lights) ** 0.5)
        self.grid = [[None for _ in range(self.size)] for _ in range(self.size)]

        # Fill out grid, starting from arbitrary corner
        self.fill(min(self.lights.values(), key=len))

    def fill(self, first: Light):
        """
        Place all lights in the grid row by row, starting from a corner light.

        :param first: Corner light to place at coordinates (0, 0)
        :type first: Light
        """
        # Start with the corner light followed by one of its neighbors
        second = next(iter(first.neighbors))
        queue: list[Light] = [first, second]
        first.is_queued = second.is_queued = True

        # Place lights one by one, moving along the rows of the grid
        cur_x, cur_y = 0, 0
        while len(queue) > 0:
            log.debug(f"The queue is: {[light.value for light in queue]}")

            # Retrieve the first light in the queue
            light = queue.pop(0)

            # Place the first light in the queue at the current coordinates
            self.grid[cur_x][cur_y] = light
            light.xy = (cur_x, cur_y)
            log.debug(f"Placed {light.value} at {light.xy}")

            # Sort unplaced neighbors
            light_neighbors: list[Light] = sorted(
                light.get_unplaced_neighbors(),
                key=lambda i: i.count_unplaced_neighbors(),
            )

            # If there is a single unplaced neighbor, place it at the end of queue
            if len(light_neighbors) == 1 and not light_neighbors[0].is_queued:
                queue.append(light_neighbors[0])
                light_neighbors[0].is_queued = True

            # If there are two unplaced neighbors:
            # 1. First neighbor goes to the start of queue to get processed next
            # 2. Second neighbor goes to the end of queue
            if len(light_neighbors) == 2:
                if light_neighbors[0].is_queued or light_neighbors[1].is_queued:
                    to_queue = 0 if light_neighbors[1].is_queued else 1
                    queue.append(light_neighbors[to_queue])
                    light_neighbors[to_queue].is_queued = True
                else:
                    queue.insert(0, light_neighbors[0])
                    light_neighbors[0].is_queued = True
                    queue.append(light_neighbors[1])
                    light_neighbors[1].is_queued = True

            # Increment coordinates
            if cur_y == self.size - 1:
                cur_x += 1
                cur_y = 0
            else:
                cur_y += 1

    def get_middle(self) -> int:
        """
        Find the light placed exactly in the middle of the grid.

        :return: Number of the light in the middle of the grid
        :rtype: int
        """
        middle_idx = self.size // 2
        return self.grid[middle_idx][middle_idx].value

    def rotate(self, anchors: dict[int, tuple[int, int]]):
        """
        Flip, rotate and shift the grid to align anchor lights with given coordinates.

        :param anchors: Target coordinates of anchor lights, keyed by their IDs
        :type anchors: dict[int, tuple[int, int]]
        """
        # All eight ways to flip and rotate coordinates
        orientations = [
            lambda x, y: (x, y),
            lambda x, y: (-y, x),
            lambda x, y: (-x, -y),
            lambda x, y: (y, -x),
            lambda x, y: (y, x),
            lambda x, y: (-x, y),
            lambda x, y: (x, -y),
            lambda x, y: (-y, -x),
        ]

        first_id, (target_x, target_y) = next(iter(anchors.items()))
        for orient in orientations:
            # Determine shift moving the first anchor light to its target
            x, y = orient(*self.lights[first_id].xy)
            shift_x, shift_y = target_x - x, target_y - y

            # Compute new coordinates of all lights
            new_xy = {}
            for light_id, light in self.lights.items():
                x, y = orient(*light.xy)
                new_xy[light_id] = (x + shift_x, y + shift_y)

            # Save new coordinates if all anchor lights end up at their targets
            if all(new_xy[light_id] == target for light_id, target in anchors.items()):
                for light_id, light in self.lights.items():
                    light.xy = new_xy[light_id]
                return

    def find_index(self, value: int) -> str:
        """
        Find the coordinates of a light.

        :param value: Number of the light to look up
        :type value: int
        :return: Coordinates of the light separated by a comma
        :rtype: str
        """
        x, y = self.lights[value].xy
        return f"{x},{y}"


def parse(text: str) -> list[tuple[int, list[int]]]:
    """
    Split the instruction manual into lights and the lights they are connected to.

    :param text: Instruction manual with one light and its connections per line
    :type text: str
    :return: List of light numbers paired with the numbers of lights connected to them
    :rtype: list[tuple[int, list[int]]]
    """
    manual = []
    for l in text.split("\n"):
        c = l.split("-")
        manual.append((int(c[0]), [int(i) for i in c[1].split(",")]))

    return manual


def part1(text: str) -> int:
    """
    Find the light in the middle of a light grid.

    :param text: Instruction manual with one light and its connections per line
    :type text: str
    :return: Number of the light in the middle
    :rtype: int
    """
    manual = parse(text)
    light_grid = LightGrid(manual)

    return light_grid.get_middle()


def part2(text: str) -> str:
    """
    Find the coordinates of a specified light in an anchor-aligned grid.

    :param text: Instruction manual with one light and its connections per line
    :type text: str
    :return: Coordinates of the specified light
    :rtype: str
    """
    manual = parse(text)
    light_grid = LightGrid(manual)

    # Orient the grid using anchor coordinates
    if light_grid.size == 3:
        light_grid.rotate({1: (11, 20), 2: (10, 22), 3: (12, 20)})
        return light_grid.find_index(7)
    elif light_grid.size == 41:
        light_grid.rotate({1: (47, 30), 2: (29, 59), 3: (56, 35)})
        return light_grid.find_index(2026)

    return ""
