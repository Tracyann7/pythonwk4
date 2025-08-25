import os

def process_and_save_file(input_filename, output_filename):
    """
    Reads a file, converts its content to uppercase, and writes the
    modified content to a new file. Handles a FileNotFoundError.

    Args:
        input_filename (str): The name of the file to be read.
        output_filename (str): The name of the file to be written to.
    """
    try:
        # Use a 'with' statement for safe and automatic file handling
        with open(input_filename, 'r', encoding='utf-8') as infile:
            content = infile.read()
            # Perform the modification: convert to uppercase
            modified_content = content.upper()

        # Write the modified content to the new file
        with open(output_filename, 'w', encoding='utf-8') as outfile:
            outfile.write(modified_content)

        print(f"\nSuccess! The file '{input_filename}' was read and its "
              f"uppercase content was saved to '{output_filename}'.")

    except FileNotFoundError:
        # This block catches the specific error if the file doesn't exist
        print(f"\nError: The file '{input_filename}' was not found. "
              "Please make sure the file exists in the same directory as this script.")
    except Exception as e:
        # Catch any other unexpected errors
        print(f"\nAn unexpected error occurred: {e}")


def main():
    """
    Main function to drive the program. Prompts the user for a filename.
    """
    # Ask the user for the input filename
    user_filename = input("Enter the filename to process: ")

    # Define the output filename based on the user's input
    output_filename = f"modified_{user_filename}"

    # Call the processing function
    process_and_save_file(user_filename, output_filename)


# Run the main function if the script is executed directly
if __name__ == "__main__":
    # Create a dummy file for testing purposes if it doesn't exist
    if not os.path.exists("test_file.txt"):
        with open("test_file.txt", "w") as f:
            f.write("This is a test file.\n")
            f.write("Welcome to the Python File I/O Challenge!")
        print("Created a file named 'test_file.txt' for you to try out.\n")

    main()
