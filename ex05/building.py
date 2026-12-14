import sys


def count_characters(texts: str) -> None:
    """Count character categories in the given text."""
    punctuation_chars = "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"
    upper = sum(1 for c in texts if c.isupper())
    lower = sum(1 for c in texts if c.islower())
    punctuation = sum(1 for c in texts if c in punctuation_chars)
    spaces = sum(1 for c in texts if c.isspace())
    digits = sum(1 for c in texts if c.isdigit())

    print(f"The text contains {len(texts)} characters:")
    print(f"{upper} upper letters")
    print(f"{lower} lower letters")
    print(f"{punctuation} punctuation marks")
    print(f"{spaces} spaces")
    print(f"{digits} digits")


def main() -> None:
    """Count the characters of the text given as argument or on stdin."""
    try:
        assert len(sys.argv) <= 2, "more than one argument is provided"
        if len(sys.argv) == 2:
            text = sys.argv[1]
        else:
            print("What is the text to count?")
            text = sys.stdin.readline()
        count_characters(text)
    except AssertionError as e:
        print(f"AssertionError: {e}")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
