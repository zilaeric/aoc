import logging

log = logging.getLogger(__name__)


class Robot:
    def __init__(self):
        self.pattern = "roygbv"
        self.precompute_distances()

    def precompute_distances(self):
        """
        Calulate distances between all waypoints and store them in memory.
        """
        # Iterate over all origins and calculate distances to all destinations
        self.distances = {}
        for origin in self.pattern:
            self.distances_origin = {}
            for destination in self.pattern:
                position = self.pattern.index(origin)  # Index of the current origin

                # Calculate the distance from the origin to destination
                distance = 0
                while True:
                    distance += 1  # Increment distance travelled

                    # Go back to start if end is reached
                    position = 0 if position == len(self.pattern) - 1 else position + 1

                    # Stop travelling if destination was reached
                    if self.pattern[position] == destination:
                        self.distances_origin[destination] = distance
                        break

            self.distances[origin] = self.distances_origin

        log.debug(f"Distances between waypoints are: {self.distances}.")

    def distance(self, origin: str, destination: str) -> int:
        """
        Get distance between two waypoints.

        :param origin: Initial position
        :type origin: str
        :param destination: Final position
        :type destination: str
        :return: Distance travelled between the initial and final positions
        :rtype: int
        """
        return self.distances[origin][destination]

    def most_distant(self, origin: str, waypoints: list[str]) -> str:
        """
        Return the most distant waypoint from origin in a list of available waypoints.

        :param origin: Initial position
        :type origin: str
        :param options: All available waypoint
        :type options: str
        :return: The most distant waypoint from the initial position
        :rtype: str
        """
        return max(waypoints, key=lambda waypoint: self.distance(origin, waypoint))

    def travel(self, program: str) -> int:
        """
        Calculate total distance travelled in a program.

        :param program: Input sequence of waypoints to visit
        :type program: str
        :return: Total distance travelled
        :rtype: int
        """
        program = "r" + program  # Initialize robot to the correct position
        pairs = [program[i : i + 2] for i in range(len(program) - 1)]
        return sum([self.distance(pair[0], pair[1]) for pair in pairs])


def part1(program: str) -> int:
    """
    Calculate distance robot travels in its program.

    :param program: Input sequence of waypoints to visit
    :type program: str
    :return: Total distance travelled
    :rtype: int
    """
    robot = Robot()
    return robot.travel(program)


def part2(program: str) -> int:
    """
    Calculate the maximum distance that a robot can travel by reorganizing its program.

    :param program: Input sequence of waypoints to visit
    :type program: str
    :return: Maximum distance that can be travelled with the same waypoints
    :rtype: int
    """
    robot = Robot()

    # Calculate frequencies of waypoints in the input sequence
    waypoints = set(program)
    waypoint_frequencies = {i: program.count(i) for i in waypoints}

    # Build maximum-distance program
    position, new_program = "r", ""
    while len(waypoints) != 0:
        # Determine the most distant waypoint from the current position
        position = robot.most_distant(position, list(waypoints))
        waypoints.remove(position)

        # Repeat the most distant waypoint as many time as possible in the new program
        new_program += waypoint_frequencies[position] * position

    return robot.travel(new_program)
