import logging
import math
from collections import Counter

log = logging.getLogger(__name__)


def parse(text: str) -> list[str]:
    ids = text.split("\n")

    id_frequencies = Counter(ids)
    ids_sorted = id_frequencies.most_common()

    return ids_sorted


def part1(text: str) -> int:
    ids_sorted = parse(text)
    total = math.prod([int(i) for i, _ in ids_sorted[:3]])
    return total


def part2(text: str) -> int:
    ids_sorted = parse(text)
    total = math.prod([int(i) for i, _ in ids_sorted[-3:]])
    return total
