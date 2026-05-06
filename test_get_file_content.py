from functions.get_file_content import get_file_content

print('--- Testing lorem.txt (Truncation Test) ---')
lorem_content = get_file_content("calculator", "lorem.txt")
print(f"Total characters returned: {len(lorem_content)}")
print("Last 150 characters to verify truncation message:")
print(lorem_content[-150:])
print("\n" + "="*50 + "\n")

print('--- get_file_content("calculator", "main.py") ---')
print(get_file_content("calculator", "main.py"))
print("\n" + "="*50 + "\n")

print('--- get_file_content("calculator", "pkg/calculator.py") ---')
print(get_file_content("calculator", "pkg/calculator.py"))
print("\n" + "="*50 + "\n")

print('--- get_file_content("calculator", "/bin/cat") ---')
print(get_file_content("calculator", "/bin/cat"))
print("\n" + "="*50 + "\n")

print('--- get_file_content("calculator", "pkg/does_not_exist.py") ---')
print(get_file_content("calculator", "pkg/does_not_exist.py"))
