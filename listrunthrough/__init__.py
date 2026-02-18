import webbrowser
import os
import sys
import pyperclip

def get_keypress():
    """Read a single keypress without requiring Enter."""
    if sys.platform == 'win32':
        import msvcrt
        return msvcrt.getwch()
    else:
        import tty
        import termios
        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
            tty.setraw(fd)
            ch = sys.stdin.read(1)
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
        return ch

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
            component_info = component_info.split(". ", 1)[1].strip()
            # Separate the version from the component name
            # The version is the last part after the last hyphen
            component_parts = component_info.rsplit("-", 1)
            
            if len(component_parts) == 2:
                component_name = component_parts[0]
                version = component_parts[1]
                
                # remove the .tgz extension from the version
                if version.endswith(".tgz"):
                    version = version[:-4]
                component_name_version = f"{component_name} {version}"
            else:
                # If no version is found, fallback to the original component info
                component_name_version = component_info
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
        print("Press Space/Enter to continue, or 'q' to quit: ", end='', flush=True)
        user_input = get_keypress().lower()
        print()  # move to next line after keypress
        if user_input == 'q':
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
