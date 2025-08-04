import zipfile
import argparse


def extract_zip(zip_path, password_path):
    try:
        with zipfile.ZipFile(zip_path, 'r') as zip_file:
            print(f"Extracting files from {zip_path}...")

            with open(password_path, 'r', errors='ignore') as password_file:
                passwords = password_file.readlines()

            passwords = [p.strip() for p in passwords]

            for i, password in enumerate(passwords):
                try:
                    print(f"Trying password {i + 1}/{len(passwords)}: {password}")
                    zip_file.extractall(pwd=password.encode('utf-8'))
                    print(f"\nSuccessfully extracted files using password: {password}")
                    return
                except zipfile.BadZipFile:
                    print("Error: Bad zip file.")
                except RuntimeError as e:
                    continue
            print("All passwords tried.")
    except FileNotFoundError:
        print(f"Error: File not found - {zip_path} or {password_path}")
    except RuntimeError as e:
        print(f"Error: {e}")





if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Extract files from a zip archive using a list of passwords.')
    parser.add_argument('zip_path', type=str, help='Path to the zip file to extract.')
    parser.add_argument('password_path', type=str, help='Path to the file containing passwords.')
    args = parser.parse_args()

    extract_zip(args.zip_path, args.password_path)