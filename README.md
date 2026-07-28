# ZIP Dictionary Password Tester

A simple Python 3 script that tests passwords from a wordlist against a password-protected ZIP archive. This project is intended for testing ZIP files that you own or are authorized to access.

## Features

- Tests passwords from a text file one by one.
- Stops automatically when the correct password is found.
- Extracts the ZIP archive after finding the correct password.
- Displays each password being tested.
- Works with Python 3.

## Requirements

- Python 3.7 or later
- Standard Python libraries only:
  - `zipfile`
  - `argparse`
  - `os`

No additional packages are required.

## Project Structure

```text
.
├── zip_cracker.py
├── README.md
├── sjj.zip
└── txt.txt
```

## Example Wordlist

`txt.txt`

```text
12345
I LOVE YOU
I LOVE ME
123456789
1234
123
```

## Usage

Basic command:

```bash
python zip_cracker.py -f <zipfile> -d <wordlist>
```

Example:

```bash
python zip_cracker.py -f sjj.zip -d t.txt
```

Specify an output directory:

```bash
python zip_cracker.py -f sjj.zip -d txt.txt -o extracted_files
```

## Command-Line Options

| Option               | Description                                                 |
| -------------------- | ----------------------------------------------------------- |
| `-f`, `--file`       | Path to the ZIP file                                        |
| `-d`, `--dictionary` | Path to the password wordlist                               |
| `-o`, `--output`     | Output directory for extracted files (default: `extracted`) |

## Example Output

```text
Trying: 12345
Trying: I LOVE YOU
Trying: I LOVE ME
Trying: 123456789
Trying: 1234
Trying: 123

=================================
Password Found: 123
Files extracted to: extracted
=================================
```

## Running in Termux

If your files are located in your home directory:

```bash
python zip_cracker.py -f ~/sjj.zip -d ~/txt.txt
```

or, if your Python executable is `python3`:

```bash
python3 zip_cracker.py -f ~/sjj.zip -d ~/txt.txt
```

## Notes

- Passwords are tested in the exact order they appear in the wordlist.
- Empty lines in the wordlist are ignored.
- The script stops after the first successful password.
- If none of the passwords match, the script reports that no password was found.

## Disclaimer

Use this tool only on ZIP archives that you own or have explicit permission to test. Attempting to access password-protected files without authorization may violate laws or agreements.
