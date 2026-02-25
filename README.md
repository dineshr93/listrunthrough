# listrunthrough

A small utility to step through list files, copy component names to the clipboard, open associated URLs, and mark processed lines as Done.

## Summary

`listrunthrough` is a lightweight Python CLI utility that helps you process plain-text lists where each line contains a component and a URL. The script copies a parsed "component name + version" to the clipboard, opens the URL in your default browser, waits for a keypress (space/enter to continue or `q` to quit), and then marks the processed line with "Done.".

## Requirements

- Python 3.10 or newer
- `pyperclip` (declared in `pyproject.toml`)

## Installation

Install in editable/development mode from the project root:

```bash
python -m pip install -e .
```

This will also install the `pyperclip` dependency. The project defines a console script entry point `listrunthrough` which points to the package `main()` function.

## Example input file format

Each line should follow this shape:

```
1. component-name-1.2.3.tgz - https://example.com/path/to/component
2. other-component-0.9.0 - https://example.com/other
```

The script will try to parse the component name and version (it treats the first hyphen followed by a digit as the version boundary). If parsing fails for a line, the line will be skipped.

## Usage

Run the installed script or call the package directly:

```bash
listrunthrough
# or
# listrunthrough

A small utility to step through list files, copy component names to the clipboard, open associated URLs, and mark processed lines as Done.

## Summary

`listrunthrough` is a lightweight Python CLI utility that processes plain-text lists where each line contains a component and a URL. For each entry it copies a parsed "component name + version" to the clipboard, opens the URL in your browser, waits for a keypress (Space/Enter to continue or `q` to quit), then marks the line as `Done.` and saves the file.

## Requirements

- Python 3.10 or newer
- `pyperclip` (declared in `pyproject.toml`)

## Installation

Install from the project root into a virtual environment:

```bash
python -m pip install -e .
```

This installs the package and its dependency. A console script entry point named `listrunthrough` is provided and maps to the package `main()` function.

## Example input file format

Each line should be formatted like:

```
1. component-name-1.2.3.tgz - https://example.com/path/to/component
2. other-component-0.9.0 - https://example.com/other
```

The parser treats the first hyphen followed by a digit as the version boundary. If parsing cannot extract a component and version, the line is skipped and a message is printed.

## Usage

Run the installed script or call the package directly:

```bash
listrunthrough
# or
python -m listrunthrough
```

When prompted, provide the path to your list file. For each parsed line the tool will:

- copy `component_name version` (without the `.tgz` suffix) to the clipboard
- open the URL in your default browser
- wait for Space/Enter to continue, or `q` to quit
- mark the processed line with `Done.` and save the file

Notes:

- On Windows the package uses `msvcrt` for single-key reading; on POSIX it uses `tty`/`termios`.
- The console script uses the `pyperclip` backend appropriate for your platform — ensure your environment allows clipboard access.

## Example

Create a file `todo.txt` with the sample lines above, then run:

```bash
listrunthrough
# enter the path to todo.txt when prompted
```

## Development

- Project metadata and the entry point are in `pyproject.toml`.
- Main logic lives in `listrunthrough/__init__.py`.

## License

This project is released under the MIT License — see [LICENSE](../LICENSE) for details.

## Author

Copyright (c) 2026 Dinesh Ravi

