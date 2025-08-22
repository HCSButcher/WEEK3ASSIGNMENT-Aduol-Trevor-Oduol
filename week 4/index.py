def main():
    try:
        # Ask user for input file name
        filename = input("Enter the name of the file to read: ")

        # Try to open and read the file
        with open(filename, "r") as infile:
            content = infile.read()

        # Modify the content (example: make uppercase)
        modified_content = content.upper()

        # Create a new file and write modified content
        new_filename = "modified_" + filename
        with open(new_filename, "w") as outfile:
            outfile.write(modified_content)

        print(f" File processed successfully! Modified content saved in '{new_filename}'.")

    except FileNotFoundError:
        print("Error: File not found. Please check the filename and try again.")
    except PermissionError:
        print(" Error: You don’t have permission to read this file.")
    except Exception as e:
        print(f" An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
