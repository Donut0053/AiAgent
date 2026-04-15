from functions.get_file_content import get_file_content
from config import max_chars

result = get_file_content("calculator", "lorem.txt")
assert "truncated" in result, "truncate check failed"
assert len(result) > max_chars

print(get_file_content("calculator", "main.py"))

print(get_file_content("calculator", "pkg/calculator.py"))

print(get_file_content("calculator", "/bin/cat"))

print(get_file_content("calculator", "pkg/does_not_exist.py"))
