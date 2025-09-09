file_to_read = input("Enter the name of the file to read: ")
try:
    original_file = open(file_to_read, "r")
    content = original_file.read()
    print(content)
    
    original_file.close()

    modified_content = content.upper()
    new_file = open(f"modified_{file_to_read}", "w")
    new_file.write(modified_content)
    new_file.close()
    
except FileNotFoundError:
    print(f"Error: The file '{file_to_read}' does not exist.")
