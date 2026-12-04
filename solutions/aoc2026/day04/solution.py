import logging

log = logging.getLogger(__name__)


class Barcode:
    def __init__(self, barcode: str):
        self.barcode = barcode

    def __str__(self):
        return self.barcode

    def find_substring(self) -> int:
        """
        Find the length of the shortest substring generating the barcode.

        :return: Length of the shortest substring
        :rtype: int
        """
        # Attempt to fit increasingly large substrings
        for length in range(1, len(self.barcode) + 1):
            log.debug(f"Fitting {self.barcode} with a substring of length {length}")

            # Split barcode into strings of at most the current proposed length
            parts = [
                self.barcode[i : i + length]
                for i in range(0, len(self.barcode), length)
            ]
            log.debug(f"The barcode was split into substrings: {parts}")

            # Check colors appearing in each position of the split barcode
            positions = [
                [part[position] for part in parts if len(part) >= position + 1]
                for position in range(length)
            ]
            log.debug(f"Positions are occupied by colors: {positions}")

            # Check each position and append it to final substring if viable
            final = ""
            for position in range(length):
                # Check all colors in a position
                position_set = set(positions[position])
                position_set.discard("?")

                # Append color to the final substring if no conflict
                if len(position_set) > 1:
                    break
                elif len(position_set) == 0:
                    final += "r"
                else:
                    final += position_set.pop()

            # Return final substring if complete, else try a larger substring
            if len(final) == length:
                log.info(f"Found substring of length {length}: {final}")
                return length


def parse(text: str) -> list[Barcode]:
    """
    Split input text into barcodes.

    :param text: Input text
    :type text: str
    :return: List of barcodes in the input text
    :rtype: list[Barcode]
    """
    return [Barcode(x) for x in text.split("\n")]


def part1(text: str) -> int:
    """
    Find the total length of the shortest substrings of a list of barcodes.

    :param text: _description_
    :type text: str
    :return: Cumulative length of the shortest substrings of all barcodes
    :rtype: int
    """
    barcodes = parse(text)
    return sum([barcode.find_substring() for barcode in barcodes])


def part2(text: str) -> int:
    """
    Find length of the shortest substring in when all barcodes merge into one.

    :param text: Single barcode split by newline characters
    :type text: str
    :return: Length of the shortest substring
    :rtype: int
    """
    barcode = parse(text.replace("\n", ""))[0]
    return barcode.find_substring()
