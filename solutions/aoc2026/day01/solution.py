import logging
import math
from collections import Counter

log = logging.getLogger(__name__)


def parse(text: str) -> list[str]:
    """
    Count container IDs in a list and sort them from the most to least common.

    :param text: List of container IDs.
    :type text: str
    :return: Sorted
    :rtype: list[str]
    """
    ids = text.split("\n")

    id_frequencies = Counter(ids)
    ids_sorted = id_frequencies.most_common()

    return ids_sorted


def part1(text: str) -> int:
    """
    Find the three most common container IDs in a list and calculate their product.

    :param text: List of container IDs.
    :type text: str
    :return: Product of the three most common container IDs.
    :rtype: int
    """
    ids_sorted = parse(text)
    total = math.prod([int(i) for i, _ in ids_sorted[:3]])
    return total


def part2(text: str) -> int:
    """
    Find the three least common container IDs in a list and calculate their product.

    :param text: List of container IDs.
    :type text: str
    :return: Product of the three least common container IDs.
    :rtype: int
    """
    ids_sorted = parse(text)
    total = math.prod([int(i) for i, _ in ids_sorted[-3:]])
    return total
