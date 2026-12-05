import logging
import re
from functools import partial

log = logging.getLogger(__name__)


class Microwave:
    def __init__(self, button_labels: list[str]):
        self.buttons = []  # Buttons stored as lambda functions with display as input

        for bl in button_labels:
            # Retrieve digits from button label
            digits = [d for d in re.findall(r"\d", bl)]

            # Determine and store button action
            if re.fullmatch(r"\[(\d)\]", bl):
                self.buttons.append(partial(self.append, digits[0]))
            elif re.fullmatch(r"\[\*(\d)\]", bl):
                self.buttons.append(partial(self.multiply, digits[0]))
            elif re.fullmatch(r"\[\/(\d)\]", bl):
                self.buttons.append(partial(self.divide, digits[0]))
            elif re.fullmatch(r"\[(\d)->(\d)\]", bl):
                self.buttons.append(partial(self.replace, digits[0], digits[1]))
            elif bl == "[oct]":
                self.buttons.append(partial(self.octal))
            elif bl == "[bksp]":
                self.buttons.append(partial(self.backspace))

    def append(self, button_value: str, display: str) -> str:
        return button_value if display == "0" else display + button_value

    def multiply(self, button_value: str, display: str) -> str:
        return str(int(button_value) * int(display))

    def divide(self, button_value: str, display: str) -> str:
        return str(int(int(display) / int(button_value)))

    def replace(self, button_from: str, button_to: str, display: str) -> str:
        return display.replace(button_from, button_to)

    def octal(self, display: str) -> str:
        return oct(int(display))[2:]

    def backspace(self, display: str) -> str:
        return "0" if len(display) == 1 else display[:-1]

    def press_all(self, values_set: set[str]) -> bool:
        """
        Try to press every button for every value in `value_set` to discover new values.

        :param values_set: Values to press buttons for
        :type values_set: set[str]
        :return: True if at least one new value was found
        :rtype: bool
        """
        found_new = False  # Flag to register if a new value is found

        # Press all buttons for all input values
        values_list = list(values_set)
        for value in values_list:
            for button in self.buttons:
                value_found = button(value)

                # Store found value if not found before
                if value_found not in values_set and len(value_found) < 5:
                    values_set.add(value_found)
                    found_new = True

        return found_new


def parse(text: str) -> list[str]:
    """
    Separate microwave button labels passed as a single string.

    :param text: String containing all available microwave buttons
    :type text: str
    :return: List of available microware button labels
    :rtype: list[str]
    """
    return text.strip("\n").split(" ")


def part1(text: str) -> int:
    """
    Discover all possible display values that can be achieved in at most three presses.

    :param text: String containing all available microwave buttons
    :type text: str
    :return: Sum of all possible display values achievable within three presses
    :rtype: int
    """
    button_labels = parse(text)
    microwave = Microwave(button_labels)

    # Find all possible display values achievable in three presses
    vals = set("0")
    for _ in range(3):
        microwave.press_all(vals)

    return sum([int(i) for i in vals])


def part2(text: str) -> int:
    """
    Discover all possible display values of four digits or less.

    :param text: String containing all available microwave buttons
    :type text: str
    :return: Sum of all possible display values of four digits or less
    :rtype: int
    """
    button_labels = parse(text)
    microwave = Microwave(button_labels)

    # Find all possible display values of four digits or less
    vals = set("0")
    while True:
        if not microwave.press_all(vals):
            break

    return sum([int(i) for i in vals])
