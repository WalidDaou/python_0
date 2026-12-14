# 42 Piscine Python for Data Science - Module 0 (ex00 - ex07) Evaluation Guide

## Instructions for Claude Code
You are acting as a strict **42 School Peer Evaluator / Moulinette** auditing the student's repository for **Python for Data Science - Module 0 (Starting)**, covering **ex00 through ex07**. 

Please inspect all directories (`ex00/` to `ex07/`), run tests against each script, check code style/norm compliance, and provide a detailed pass/fail report with actionable comments on any missing edge cases, norm violations, or formatting discrepancies.

---

## Global Rules & Constraints (Applies to ALL Exercises)
Before evaluating individual exercises, verify these repository-wide rules:
1. **Python Version:** Must be compatible with **Python 3.10**.
2. **Explicit Imports Only:** Wildcard imports (e.g., `from sys import *`) are strictly forbidden and result in an automatic `0`.
3. **No Global Variables:** Global variables are forbidden across all exercises (constants like `NESTED_MORSE` inside a function or passed cleanly are fine, or verify how constants are handled in `ex07` without violating the global rule).
4. **No Unexpected Crashes:** Uncaught tracebacks/exceptions invalidate the exercise—even when invalid arguments are passed! Errors requested by the subject (like `AssertionError`) must be caught and printed cleanly (e.g., `AssertionError: <message>`), not crashed with a raw Python traceback.
5. **No Leftover Test Files:** Ensure no unauthorized test files (`tester.py`, `__pycache__`, etc.) are accidentally submitted if only specific files are requested.

### Additional Rules Starting from `ex05` (Chapter VII)
For **ex05, ex06, and ex07**, strictly enforce:
- **No code in the global scope:** Everything must be encapsulated in functions, using the standard entry point:
  ```python
  def main():
      # code & error handling

  if __name__ == "__main__":
      main()
  ```
- **Docstrings Required:** Every function (including `main()` and helper functions) MUST have a valid docstring (`"""..."""`).
- **Norm Compliance (`flake8`):** Run `flake8` across `ex05/`, `ex06/`, and `ex07/`. Zero warnings/errors are allowed.

---

## Exercise-by-Exercise Audit Checklist

### Exercise 00: First python script
- **Directory:** `ex00/`
- **Required File:** `Hello.py`
- **Allowed Functions/Imports:** None
- **Requirements:**
  - Modify `ft_list`, `ft_tuple`, `ft_set`, and `ft_dict` in-place/appropriately to display:
    - `['Hello', 'World!']`
    - `('Hello', '<Country>!')` (e.g., `'France!'` or student's campus country)
    - `{'Hello', '<City>!'}` (Note: sets are unordered, so `{'Hello', 'Paris!'}` or `{'Paris!', 'Hello'}` is valid)
    - `{'Hello': '<Campus>!'}` (e.g., `'42Paris!'` or student's campus name)
- **Verification Command:** `python3 ex00/Hello.py | cat -e`

---

### Exercise 01: First use of package
- **Directory:** `ex01/`
- **Required File:** `format_ft_time.py`
- **Allowed Libraries:** `time`, `datetime`, or other standard date/time libraries.
- **Requirements:**
  - Must print two lines matching this exact format:
    1. `Seconds since January 1, 1970: 1,666,355,857.3622 or 1.67e+09 in scientific notation$` (Comma-separated thousands, 4 decimal places for standard float, 2 decimal places in scientific notation `e+09`).
    2. `Oct 21 2022$` (Current date formatted as `Mon DD YYYY`, e.g., `%b %d %Y`).
- **Verification Command:** `python3 ex01/format_ft_time.py | cat -e`

---

### Exercise 02: First function python
- **Directory:** `ex02/`
- **Required File:** `find_ft_type.py`
- **Allowed Functions/Imports:** None
- **Prototype:** `def all_thing_is_obj(object: any) -> int:`
- **Requirements:**
  - Running `python3 find_ft_type.py` directly must output **nothing**.
  - Must print the exact type format for `list`, `tuple`, `set`, `dict`, and `str`:
    - `List : <class 'list'>`
    - `Tuple : <class 'tuple'>`
    - `Set : <class 'set'>`
    - `Dict : <class 'dict'>`
    - `<Name> is in the kitchen : <class 'str'>` (for any string passed)
  - For any other type (e.g., `int` like `10`), print `Type not found`.
  - Always returns `42`.
- **Check:** Verify exact spacing around colons (`:` vs ` : `) against the subject PDF (`List : <class 'list'>$`).

---

### Exercise 03: NULL not found
- **Directory:** `ex03/`
- **Required File:** `NULL_not_found.py`
- **Allowed Functions/Imports:** None
- **Prototype:** `def NULL_not_found(object: any) -> int:`
- **Requirements:**
  - Running `python3 NULL_not_found.py` directly must output **nothing**.
  - Must identify and print all 5 "Null"/falsy types:
    - `None` -> `Nothing: None <class 'NoneType'>$`
    - `float("NaN")` -> `Cheese: nan <class 'float'>$` (Must handle `NaN` properly, e.g. `object != object` or `math.isnan`, without violating allowed imports—note: allowed functions says `None`, so `object != object` is safest!)
    - `0` (int, NOT `False`!) -> `Zero: 0 <class 'int'>$` (**CRITICAL:** In Python `isinstance(False, int)` is `True`! Ensure `False` does not trigger `Zero`).
    - `""` (empty string) -> `Empty: <class 'str'>$` (Watch exact spacing: `Empty: <class 'str'>` vs `Empty:  <class 'str'>`).
    - `False` (bool) -> `Fake: False <class 'bool'>$`
  - Returns `0` if a valid "Null" type was matched.
  - For anything else (e.g., `"Brian"`, `42`, `[ ]`), print `Type not Found$` (note capital `F` in `Found`) and return `1`.

---

### Exercise 04: The Even and the Odd
- **Directory:** `ex04/`
- **Required File:** `whatis.py`
- **Allowed Libraries:** `sys` (or other arg-parsing library)
- **Requirements:**
  - `python3 whatis.py` (0 args) -> Prints **nothing** and exits cleanly.
  - `python3 whatis.py 14` -> `I'm Even.$`
  - `python3 whatis.py -5` -> `I'm Odd.$`
  - `python3 whatis.py 0` -> `I'm Even.$`
  - `python3 whatis.py Hi!` -> `AssertionError: argument is not an integer$` (Must NOT crash with an unhandled traceback).
  - `python3 whatis.py 13 5` -> `AssertionError: more than one argument is provided$` (Must NOT crash with an unhandled traceback).

---

### Exercise 05: First standalone program python
- **Directory:** `ex05/`
- **Required File:** `building.py`
- **Allowed Libraries:** `sys` (or other arg-parsing library)
- **Chapter VII Rules Active:** `main()`, docstrings on all functions, `flake8` clean, no global code.
- **Requirements:**
  - Takes a single string argument and counts:
    1. Total characters
    2. Upper-case letters
    3. Lower-case letters
    4. Punctuation marks (verify standard ASCII punctuation characters like `!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~`)
    5. Spaces (including `\n`, `\r`, `\t`, `' '`)
    6. Digits
  - **No argument provided (`python3 building.py`):** Prompts `What is the text to count?` and reads from standard input (`sys.stdin.readline()` or `input()`). **CRITICAL:** Note the subject tip: *"the carriage return counts as a space, if you don't want to return one use ctrl + D"*. Using `sys.stdin.readline()` preserves the trailing `\n` when the user presses Enter (so `"Hello World!\n"` = 13 chars, 2 spaces), whereas `input()` strips `\n`! Check how the student implemented this.
  - **More than 1 argument:** Prints `AssertionError: ...` cleanly without crashing.

---

### Exercise 06: ft_filter & filterstring
- **Directory:** `ex06/`
- **Required Files:** `ft_filter.py`, `filterstring.py`
- **Allowed Libraries:** `sys` (or other arg-parsing library)
- **Chapter VII Rules Active:** `main()`, docstrings on all functions, `flake8` clean, no global code.
- **Part 1 (`ft_filter.py`):**
  - Built-in `filter()` is **STRICTLY FORBIDDEN**.
  - Must use **list comprehensions** inside `ft_filter`.
  - `print(ft_filter.__doc__)` MUST match `print(filter.__doc__)` identically.
  - Must behave like built-in `filter(function, iterable)` (including when `function is None`, filtering out falsy items, and returning an iterator/generator or iterable compatible with `list(ft_filter(...))`).
- **Part 2 (`filterstring.py`):**
  - Accepts 2 arguments: `S` (string) and `N` (integer).
  - Outputs a list of words from `S` (separated by spaces) with `len(word) > N`.
  - Must contain **at least one list comprehension** and **at least one `lambda`**.
  - Must import and use `ft_filter` (recommended/good practice) or follow the exact constraints.
  - Error handling: If `len(sys.argv) != 3`, or `N` cannot be cast to `int`, or `S` contains invalid characters (punctuation/invisible chars if checked—verify subject: *"Strings do not contain any special characters (punctuation or invisible)"*), print `AssertionError: the arguments are bad` cleanly without a traceback.

---

### Exercise 07: Dictionaries SoS
- **Directory:** `ex07/`
- **Required File:** `sos.py`
- **Allowed Libraries:** `sys` (or other arg-parsing library)
- **Chapter VII Rules Active:** `main()`, docstrings on all functions, `flake8` clean, no global code, no global variables.
- **Requirements:**
  - Takes 1 string argument and encodes it into Morse code using a dictionary (`NESTED_MORSE`—define it inside a function or `main()` so it does not violate the "no global variables" rule!).
  - Supports **spaces** and **alphanumeric characters** (`A-Z`, `a-z`, `0-9`)—case-insensitive.
  - Space character (`' '`) is represented by `'/'`.
  - Complete Morse characters are separated by a **single space** (no trailing space at the end!).
  - Example: `python3 sos.py "sos" | cat -e` -> `... --- ...$`
  - If number of arguments != 1, or if any character in the string is not alphanumeric or space (e.g., `'h$llo'`), print `AssertionError: the arguments are bad` cleanly without a traceback.

---

## Output Format Requested from Claude Code
After auditing all files, provide:
1. **Summary Table:** Exercise (`ex00`–`ex07`), Status (`PASS` / `FAIL` / `WARNING`), and `flake8` status.
2. **Detailed Findings & Comments:** For any exercise that has bugs, edge-case failures, missing docstrings, global variable violations, or formatting mismatches, explain what is wrong and what needs to be fixed.
3. **Final Verdict:** Whether the repository is ready for peer evaluation and Deepthought grading.