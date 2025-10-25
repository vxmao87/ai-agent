from functions import get_files_info, get_file_content, write_file, run_python_file


def test_get_files_info():
    print("=======================================")
    print("TEST #1")
    print(get_files_info.get_files_info("calculator", "."))
    print("=======================================")
    print("TEST #2")
    print(get_files_info.get_files_info("calculator", "pkg"))
    print("=======================================")
    print("TEST #3")
    print(get_files_info.get_files_info("calculator", "/bin"))
    print("=======================================")
    print("TEST #4")
    print(get_files_info.get_files_info("calculator", "../"))
    print("=======================================")
    print("TEST #5")
    print(get_files_info.get_files_info("calculator", "tests.py"))


def test_get_file_content():
    print("=======================================")
    print("TEST #0")
    print(get_file_content.get_file_content("calculator", "lorem.txt"))
    print("=======================================")
    print("TEST #1")
    print(get_file_content.get_file_content("calculator", "main.py"))
    print("=======================================")
    print("TEST #2")
    print(get_file_content.get_file_content("calculator", "pkg/calculator.py"))
    print("=======================================")
    print("TEST #3")
    print(get_file_content.get_file_content("calculator", "/bin/cat"))
    print("=======================================")
    print("TEST #4")
    print(get_file_content.get_file_content("calculator", "pkg/does_not_exist.py"))
    print("=======================================")
    print("TEST #5")
    print(get_file_content.get_file_content("calculator", "pkg"))


def test_write_file():
    print("=======================================")
    print("TEST #1")
    print(write_file.write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
    print("=======================================")
    print("TEST #2")
    print(write_file.write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
    print("=======================================")
    print("TEST #3")
    print(write_file.write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))


def test_run_python_file():
    print("=======================================")
    print("TEST #1")
    print(run_python_file.run_python_file("calculator", "main.py"))
    print("=======================================")
    print("TEST #2")
    print(run_python_file.run_python_file("calculator", "main.py", ["3 + 5"]))
    print("=======================================")
    print("TEST #3")
    print(run_python_file.run_python_file("calculator", "tests.py"))
    print("=======================================")
    print("TEST #4")
    print(run_python_file.run_python_file("calculator", "../main.py"))
    print("=======================================")
    print("TEST #5")
    print(run_python_file.run_python_file("calculator", "nonexistent.py"))
    print("=======================================")
    print("TEST #6")
    print(run_python_file.run_python_file("calculator", "lorem.txt"))

def test_function_dec():
    pass
"""
    uv run main.py "what files are in the root?"
    uv run main.py "what files are in the pkg directory?"
    uv run main.py "read the contents of main.py"
    uv run main.py "write 'hello' to main.txt"
    uv run main.py "run main.py"
    uv run main.py "list the contents of the pkg directory"
"""

# test_get_files_info()
# test_get_file_content()
# test_write_file()
# test_run_python_file()
# test_function_dec()
