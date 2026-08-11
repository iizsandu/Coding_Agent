from functions.get_file_content import get_file_content

def main():

    print("Result for lorem text file \n")
    result = get_file_content("calculator", "lorem.txt")
    print(f"lorem.txt length: {len(result)}")
    print(f"lorem.txt truncated: {'truncated' in result}")

    print("\nResult for main.py file \n")
    result = get_file_content("calculator", "main.py")
    print(result)

    print("\nResult for calculator.py file \n")
    result = get_file_content("calculator", "pkg/calculator.py")
    print(result)

    print("\nResult for /bin/cat file \n")
    result = get_file_content("calculator", "/bin/cat")
    print(result)

    print("\nResult for non-existent file \n")
    result = get_file_content("calculator", "pkg/does_not_exist.py")
    print(result)

if __name__=='__main__':
    main()
