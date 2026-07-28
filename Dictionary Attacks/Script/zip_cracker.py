import zipfile
import argparse
import os


def extract_zip(zip_path, wordlist_path, output_dir):
    try:
        with zipfile.ZipFile(zip_path) as zf:
            with open(wordlist_path, "r", encoding="utf-8") as wf:

                for line in wf:
                    password = line.strip()

                    if not password:
                        continue

                    print(f"Trying: {password}")

                    try:
                        zf.extractall(path=output_dir, pwd=password.encode("utf-8"))
                        print("\n=================================")
                        print(f"Password Found: {password}")
                        print(f"Files extracted to: {output_dir}")
                        print("=================================")
                        return

                    except RuntimeError:
                        # Wrong password
                        pass

                    except zipfile.BadZipFile:
                        print("Error: Invalid ZIP file.")
                        return

                print("\nPassword not found in the wordlist.")

    except FileNotFoundError as e:
        print(f"File not found: {e.filename}")

    except Exception as e:
        print(f"Error: {e}")


def main():
    parser = argparse.ArgumentParser(
        description="Dictionary attack on a password-protected ZIP file."
    )

    parser.add_argument("-f", "--file", required=True,
                        help="Path to ZIP file")

    parser.add_argument("-d", "--dictionary", required=True,
                        help="Path to password list")

    parser.add_argument("-o", "--output", default="extracted",
                        help="Extraction folder (default: extracted)")

    args = parser.parse_args()

    os.makedirs(args.output, exist_ok=True)

    extract_zip(args.file, args.dictionary, args.output)


if __name__ == "__main__":
    main()