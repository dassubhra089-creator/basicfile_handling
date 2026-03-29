def find_and_replace(file_name, old_word, new_word):
    try:
        # Step 1: Open and read the file
        with open(file_name, 'r') as file:
            content = file.read()

        print("\n📄 Original File Content:")
        print(content)

        # Step 2: Replace words
        modified_content = content.replace(old_word, new_word)

        # Step 3: Write back to the file
        with open(file_name, 'w') as file:
            file.write(modified_content)

        print("\n✅ Word replaced successfully!")

        print("\n📄 Modified File Content:")
        print(modified_content)

    except FileNotFoundError:
        print("❌ Error: File not found. Please check the file name.")
    
    except PermissionError:
        print("❌ Error: Permission denied. Cannot access the file.")
    
    except Exception as e:
        print(f"❌ Unexpected error: {e}")


# -------- Main Program --------
file_name = input("Enter file name: ")
old_word = input("Enter word to find: ")
new_word = input("Enter replacement word: ")

find_and_replace(file_name, old_word, new_word)