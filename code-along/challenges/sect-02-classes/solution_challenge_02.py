from random import choice


class Password:
    def __init__(self, strength="mid", length=None):
        if strength not in ["mid", "low", "high"]:
            raise ValueError("strength must be one of 'mid', 'low', or 'high'")
        if length is None:
            default_lengths_by_strength = {"low": 8, "mid": 12, "high": 16}
            length = default_lengths_by_strength[strength]
        if type(length) != int:
            raise ValueError("length must be an integer")
        self.strength = strength
        self.length = length
        self.password = self.generate_password()

    @staticmethod
    def show_input_universe():
        return {
            "letters": [chr(i) for i in range(97, 123)] + [chr(i) for i in range(65, 91)],  # 'a' to 'z' and 'A' to 'Z'
            "numbers": [i for i in range(10)],  # digits 0 to 9
            "punctuation": ["~", "`", "!", "@", "#", "$", "%", "^", "&", "*", "(", ")", "-", "_", "+", "=", "{", "}",
                            "[", "]", "|", "\\", ":", ";", "\"", "'", "<", ">", ",", ".", "?", "/"]
        }

    def generate_password(self):
        chars_universe = self.show_input_universe()
        char_types = []
        if self.strength == "low":
            char_types= ["letters"]
        elif self.strength == "mid":
            char_types= ["letters", "numbers"]
        elif self.strength == "high":
            char_types= ["letters", "numbers", "punctuation"]

        password_chars = []
        for _ in range(self.length):
            curr_char = choice(chars_universe[choice(char_types)])
            password_chars.append(str(curr_char))

        return "".join(password_chars)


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
