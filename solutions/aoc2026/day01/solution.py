import logging

log = logging.getLogger(__name__)


def parse(text: str) -> tuple[dict[str, int], list[str]]:
    ids = text.split("\n")

    # Count container ID frequencies
    id_frequencies = {}
    for id in ids:
        id_frequencies[id] = id_frequencies.get(id, 0) + 1

    log.debug(f"The map of ID frequencies is: {id_frequencies}")

    # Sort container IDs by frequency
    ids_unsorted = list(id_frequencies.keys())
    ids_sorted = sorted(ids_unsorted, key=lambda id: id_frequencies[id])

    return ids_sorted


def product(ids: list[str]) -> int:
    total = 1
    for id in ids:
        total *= int(id)

    return total


def part1(text: str) -> int:
    ids_sorted = parse(text)
    total = product(ids_sorted[-3:])

    return total


def part2(text: str) -> int:
    ids_sorted = parse(text)
    total = product(ids_sorted[:3])

    return total
