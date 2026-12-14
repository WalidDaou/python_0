import sys
from ft_filter import ft_filter


def main():
    try:
        assert len(sys.argv) == 3, "the arg are bad"
        text = sys.argv[1]
        assert isinstance(text, str), "the arg are bad"
        try:
            min_len = int(sys.argv[2])
        except ValueError:
            raise AssertionError("the arg are bad")
        words = text.split(" ")
        result = list(ft_filter(lambda word: len(word) > min_len, words))
        print(result)
    except AssertionError as e:
        print(f"AssertionError: {e}")


if __name__ == "__main__":
    main()
