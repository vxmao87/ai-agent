from functions import get_files_info, get_file_content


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

# test_get_files_info()
test_get_file_content()
