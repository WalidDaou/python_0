import sys
from ft_filter import ft_filter


def main():
    """Print the words of a string longer than the given length."""
    try:
        assert len(sys.argv) == 3, "the arguments are bad"
        text = sys.argv[1]
        assert all(ch.isalnum() or ch == " " for ch in text), \
            "the arguments are bad"
        try:
            min_len = int(sys.argv[2])
        except ValueError:
            raise AssertionError("the arguments are bad")
        words = [w for w in text.split(" ") if w]
        result = list(ft_filter(lambda word: len(word) > min_len, words))
        print(result)
    except AssertionError as e:
        print(f"AssertionError: {e}")


if __name__ == "__main__":
    main()
