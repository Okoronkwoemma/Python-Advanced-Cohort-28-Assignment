import os
from datetime import datetime

class DuplicateVisitorError(Exception):
    pass

def main():
    filename = 'visitors.txt'
    while True:
        visitor_name = input("Enter the visitor's name (or 'exit' to quit): ").strip()
        if visitor_name.lower() == 'exit':
            break

        try:
            # Check if file exists and if visitor has already signed in
            if os.path.exists(filename):
                with open(filename, 'r') as file:
                    lines = file.readlines()
                    for line in lines:
                        line = line.strip()
                        if line:
                            existing_name = line.split(' - ')[0] if ' - ' in line else line
                            if existing_name == visitor_name:
                                raise DuplicateVisitorError(f"Visitor '{visitor_name}' has already signed in.")

            # If no duplicate, append the name with timestamp
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            entry = f"{visitor_name} - {timestamp}\n"
            with open(filename, 'a') as file:
                file.write(entry)
            print(f"Visitor '{visitor_name}' added at {timestamp}")

        except DuplicateVisitorError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

        add_another = input("Add another visitor? (y/n): ").strip().lower()
        if add_another != 'y':
            break

if __name__ == "__main__":
    main()
