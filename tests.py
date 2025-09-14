from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python import run_python_file

'''
cases = [("calculator", "."), ("calculator", "pkg"), ("calculator", "/bin"), ("calculator", "../")]
for casething in cases:
    result = get_files_info(casething[0], casething[1])
    if casething[1] == ".":
        print("Result for current directory:")
    else:
        print(f"Result for '{casething[1]}' directory:")
    print(result)
'''
'''
cases = [("calculator", "lorem.txt")]
for casething in cases:
    result = get_file_content(casething[0], casething[1])
    print(f"Result for '{casething[1]}' directory:")
    print(result)
'''
'''
cases = [("calculator", "main.py"), ("calculator", "pkg/calculator.py"), ("calculator", "/bin/cat"), ("calculator", "pkg/does_not_exist.py")]
for casething in cases:
    result = get_file_content(casething[0], casething[1])
    print(f"Result for '{casething[1]}' directory:")
    print(result)
'''
'''
cases = [("calculator", "lorem.txt", "wait, this isn't lorem ipsum"), ("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"), ("calculator", "/tmp/temp.txt", "this should not be allowed")]
for casething in cases:
    result = write_file(casething[0], casething[1], casething[2])
    print(f"Result for '{casething[1]}' directory:")
    print(result)
'''
cases = [("calculator", "main.py"), ("calculator", "main.py", ["3 + 5"]), ("calculator", "tests.py"), ("calculator", "../main.py"), ("calculator", "nonexistent.py")]
for casething in cases:
    if len(casething) == 2:
        result = run_python_file(casething[0], casething[1])
    elif len(casething) == 3:
        result = run_python_file(casething[0], casething[1], casething[2])
    print(f"Result for '{casething[1]}':")
    print(result)