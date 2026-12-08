import logging
import math

log = logging.getLogger(__name__)


class Password:
    def __init__(self, seed: str):
        self.seed = seed

    def expand(self, start: int, length: int) -> str:
        """
        Run the string expansion algorithm until the password is reached and read it.

        :param start: Position of the first password letter, counted from 1
        :type start: int
        :param length: Number of letters in the password
        :type length: int
        :return: Password read from the expanded string
        :rtype: str
        """
        password = self.seed

        # Extend the string until it is long enough to contain the password
        step = 1
        while len(password) < start + length:
            # Append current step's substring in reverse order
            substring = password[step - 1 : step + step - 1]
            password += substring[::-1]
            step += 1

        return password[start - 1 : start + length - 1]

    def reduce(self, start: int, length: int) -> str:
        """
        Read the password by tracing each of its letters back to the seed.

        :param start: Position of the first password letter, counted from 1
        :type start: int
        :param length: Number of letters in the password
        :type length: int
        :return: Password read from the expanded string
        :rtype: str
        """
        return "".join(
            self.seed[self.trace(index)]
            for index in range(start - 1, start + length - 1)
        )

    def trace(self, index: int) -> int:
        """
        Find the original letter in the seed for a letter in the expanded string.

        :param index: Index of a letter in the extended string
        :type index: int
        :return: Index of the letter in the seed
        :rtype: int
        """
        seed_length = len(self.seed)

        # Trace the index to its position in the seed
        while index >= seed_length:
            # Calculate the step that the index was generated in
            k = (math.isqrt(8 * (index - seed_length) + 1) - 1) // 2
            step = k + 1

            # Calculate the start of the step's block
            block_start = seed_length + k * (k + 1) // 2

            # Calculate the end of the step's origin block and offset against it
            source_end = 2 * step - 2
            source_idx = source_end - (index - block_start)

            log.debug(f"Index {index} was appended by step {step}, from {source_idx}")
            index = source_idx

        return index


def parse(text: str) -> tuple[str, int, int]:
    """
    Read the seed and password parameters from the puzzle input.

    :param text: Puzzle input with the seed, password start and password length
    :type text: str
    :return: Seed, position of the first password letter and password length
    :rtype: tuple[str, int, int]
    """
    lines = text.split("\n")

    seed = lines[0].split(": ")[1]
    start = int(lines[1].split(": ")[1])
    length = int(lines[2].split(": ")[1])

    return seed, start, length


def part1(text: str) -> str:
    """
    Find the password by extending the seed until the password is reached.

    :param text: Puzzle input with the seed, password start and password length
    :type text: str
    :return: Password read from the expanded string
    :rtype: str
    """
    seed, start, length = parse(text)
    password = Password(seed)

    return password.expand(start, length)


def part2(text: str) -> str:
    """
    Find the password with a shifted start by tracing indices back to the seed.

    :param text: Puzzle input with the seed, password start and password length
    :type text: str
    :return: Password read from the expanded string
    :rtype: str
    """
    seed, start, length = parse(text)
    password = Password(seed)

    return password.reduce(100000000000000 + start, length)
