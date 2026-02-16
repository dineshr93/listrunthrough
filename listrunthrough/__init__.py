import webbrowser
import os
import pyperclip

def process_file(file_path):
    # Read the file content
    with open(file_path, 'r') as file:
        lines = file.readlines()

    for i, line in enumerate(lines):
        # Skip lines that are already marked as "Done"
        if line.strip().endswith("Done."):
            continue

        # Extract the component name, version, and URL from the line
        try:
            # Split the line into two parts: the component info and the URL
            component_info, url = line.split(" - ")
            # Remove the line number (everything before the first dot and space)
            component_name_version = component_info.split(". ", 1)[1].replace("-", " ").strip()
        except (ValueError, IndexError):
            print(f"Skipping invalid line format: {line.strip()}")
            continue

        # Copy the component name and version to the clipboard
        pyperclip.copy(component_name_version)
        print(f"Copied to clipboard: {component_name_version}")

        # Open the URL in the default web browser
        print(f"Opening: {url.strip()}")
        webbrowser.open(url.strip())

        # Wait for the user to decide whether to continue or quit
        user_input = input("Press Enter after closing the browser tab to continue, or type 'q' to quit: ").strip().lower()
        if user_input in ['q', 'quit']:
            print("Exiting the script. Progress saved.")
            break

        # Mark the line as "Done"
        lines[i] = line.strip() + " Done.\n"

        # Write the updated content back to the file
        with open(file_path, 'w') as file:
            file.writelines(lines)

        print(f"Marked line {i + 1} as Done.")
def main():
    file_path = input("Enter the path to the file: ").strip()
    
    if not os.path.exists(file_path):
        print("File not found. Please provide a valid file path.")
    else:
        try:
            import pyperclip
        except ImportError:
            print("The 'pyperclip' library is required but not installed. Install it using 'pip install pyperclip'.")
            exit(1)
        process_file(file_path)

if __name__ == "__main__":
    main()
