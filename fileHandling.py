try:
    # Ask the user for the filename
    filename = input("Enter the filename to read: ")
    
    # Attempt to read the file
    with open(filename, 'r') as file:
        content = file.read()
    
    # Modify the content (example: convert to uppercase)
    modified_content = content.upper()
    
    # Create a new filename for the modified version
    new_filename = "modified_" + filename
    
    # Write the modified content to the new file
    with open(new_filename, 'w') as new_file:
        new_file.write(modified_content)
    
    print(f"Successfully read '{filename}' and wrote modified version to '{new_filename}'.")

except FileNotFoundError:
    print("Error: The specified file does not exist.")
    
except PermissionError:
    print("Error: Permission denied. Cannot read the file.")
    
except IOError as e:
    print(f"Error: An I/O error occurred while reading the file - {e}")
    
except Exception as e:
    print(f"An unexpected error occurred: {e}")