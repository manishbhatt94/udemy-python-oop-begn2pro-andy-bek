from string import ascii_letters, punctuation
from random import choices


class Password:
    """A password of customize strength and length.

    Encapsulate a randomly generate password depending on the user-specified strength and length, where the latter
    is optional and automatically set depending on the strength (low -> 8, mid -> 12, high -> 16). If a length is
    user-specified these presets are overridden regardless of the strength.

    :param strength: a measure of the password's effectiveness against brute-force guessing
    :type strength: str, optional

    :param length: the length of the password
    :type length: int, optional
    """

    INPUT_UNIVERSE = {
        "numbers": list(range(10)),
        "letters": list(ascii_letters),
        "punctuation": list(punctuation),
    }

    DEFAULT_LENGTHS = {
        "low": 8,
        "mid": 12,
        "high": 16,
    }

    SAMPLING_CHARS = {
        "low": INPUT_UNIVERSE["letters"],
        "mid": INPUT_UNIVERSE["letters"] + INPUT_UNIVERSE["numbers"],
        "high": INPUT_UNIVERSE["letters"] + INPUT_UNIVERSE["numbers"] + INPUT_UNIVERSE["punctuation"],
    }

    @classmethod
    def show_input_universe(cls):
        """Return the complete input universe from which characters are sampled

        :return: The universe of characters from which random sampling is done to generate passwords
        :rtype: dict (of list-s)
        """
        return cls.INPUT_UNIVERSE

    def __init__(self, strength="mid", length=None):
        """Constructor method"""
        if strength not in ["mid", "low", "high"]:
            raise ValueError("strength must be one of 'mid', 'low', or 'high'")
        if length is None:
            length = self.DEFAULT_LENGTHS.get(strength)
        if type(length) != int:
            raise ValueError("length must be an integer")
        self.strength = strength
        self.length = length
        self.password = self._generate()

    def _generate(self):
        population = self.SAMPLING_CHARS[self.strength]
        sampled = choices(population, k=self.length)
        return "".join(list(map(str, sampled)))


if __name__ == '__main__':
    p1 = Password()
    print("\n>>> p1 = Password()")
    print(">> {strength=mid, length=12}")
    assert p1.strength == "mid"
    assert p1.length == 12
    assert len(p1.password) == 12
    print("> p1.password =", p1.password)

    p2 = Password("low")
    print("\n>>> p2 = Password('low')")
    print(">> {strength=low, length=8}")
    assert p2.strength == "low"
    assert p2.length == 8
    assert len(p2.password) == 8
    print("> p2.password =", p2.password)

    p3 = Password(length=20)
    print("\n>>> p3 = Password(length=20)")
    print(">> {strength=mid, length=20}")
    assert p3.strength == "mid"
    assert p3.length == 20
    assert len(p3.password) == 20
    print("> p3.password =", p3.password)

    p4 = Password("high")
    print("\n>>> p4 = Password('high')")
    print(">> {strength=high, length=16}")
    assert p4.strength == "high"
    assert p4.length == 16
    assert len(p4.password) == 16
    print("> p4.password =", p4.password)

    p5 = Password(strength="high", length=24)
    print("\n>>> p5 = Password(strength='high', length=24)")
    print(">> {strength=high, length=24}")
    assert p5.strength == "high"
    assert p5.length == 24
    assert len(p5.password) == 24
    print("> p5.password =", p5.password)

    p6 = Password("low", 18)
    print("\n>>> p6 = Password(strength='low', length=18)")
    print(">> {strength=low, length=18}")
    assert p6.strength == "low"
    assert p6.length == 18
    assert len(p6.password) == 18
    print("> p6.password =", p6.password)
