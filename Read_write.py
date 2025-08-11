# File Read & Write with Error Handling

# Step 1: Ask for the filename
filename = input("Enter the name of the file to read (e.g., input.txt): ")

try:
    # Step 2: Try to open and read the file
    with open(filename, "r") as infile:
        content = infile.read()

    # Step 3: Modify content (example: convert to Title Case)
    modified_content = content.title()

    # Step 4: Create new filename for output
    output_filename = "modified_" + filename

    # Step 5: Write modified content to new file
    with open(output_filename, "w") as outfile:
        outfile.write(modified_content)

    # Step 6: Success message
    print(f"✅ File processed successfully! Modified file saved as '{output_filename}'")

except FileNotFoundError:
    print("❌ Error: The file you specified does not exist.")
except PermissionError:
    print("❌ Error: You do not have permission to read this file.")
except Exception as e:
    print(f"❌ An unexpected error occurred: {e}")
