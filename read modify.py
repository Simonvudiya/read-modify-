def read_and_modify_file():
    try:
        # Ask user for filename
        input_file = input("Enter the filename to read: ")

        # Open and read file
        with open(input_file, 'r') as f:
            content = f.read()

        # Modify content (example: convert to uppercase)
        modified_content = content.upper()

        # Write to new file
        output_file = "modified_" + input_file
        with open(output_file, 'w') as f:
            f.write(modified_content)

        print(f"Modified content written to {output_file}")

    except FileNotFoundError:
        print("Error: The file does not exist.")
    except PermissionError:
        print("Error: You do not have permission to read this file.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Run the function
read_and_modify_file()
