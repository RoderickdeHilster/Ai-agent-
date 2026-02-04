from functions.get_file_content import get_file_content
from config import MAX_CHARS

def main():
    # lorem truncation test
    content = get_file_content("calculator", "lorem.txt")
    expected_suffix = f'[...File "lorem.txt" truncated at {MAX_CHARS} characters]'
    assert len(content) > MAX_CHARS
    assert content.endswith(expected_suffix)
    print("lorem.txt truncation test passed")

    # extra outputs:
    print(get_file_content("calculator", "main.py"))
    print(get_file_content("calculator", "pkg/calculator.py"))
    print(get_file_content("calculator", "/bin/cat"))
    print(get_file_content("calculator", "pkg/does_not_exist.py"))

if __name__ == "__main__":
    main()