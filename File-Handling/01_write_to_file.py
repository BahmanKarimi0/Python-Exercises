"""Append user input to a text file.

When imported, do nothing. When executed as a script, prompt for input
and append it to the correct file name `my_text.txt`.
"""

def append_text_line(text: str, path: str = "my_text.txt") -> None:
    with open(path, "a", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    try:
        text = input("Enter a string: ")
    except EOFError:
        text = ""
    if text:
        append_text_line(text)
        print("Text saved successfully")