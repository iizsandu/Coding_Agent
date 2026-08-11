from functions.write_file import write_file

def main():

    print("Write to a file in the working directory")
    result = write_file("calculator", "scratch.txt", "wait, this isn't lorem ipsum")
    print(result)

    print("\nWrite to a file in a subdirectory")
    result = write_file("calculator", "pkg/scratch.txt", "lorem ipsum dolor sit amet")
    print(result)

    print("\nWrite outside the working directory")
    result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    print(result)

if __name__ == "__main__":
    main()