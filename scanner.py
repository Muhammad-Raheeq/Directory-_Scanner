import os
from datetime import datetime


class DirectoryScanner:
    def __init__(self, folder_path):
        self.folder_path = folder_path
        self.results = []

    def scan(self):
        # Check if folder exists
        if not os.path.exists(self.folder_path):
            print("Error: Folder does not exist.")
            return

        print(f"\nScanning folder: {self.folder_path}\n")

        # Walk through the directory
        for root, folders, files in os.walk(self.folder_path):

            # Display folders
            for folder in folders:
                folder_path = os.path.join(root, folder)

                modified = datetime.fromtimestamp(
                    os.path.getmtime(folder_path)
                ).strftime("%d-%m-%Y %H:%M:%S")

                info = (
                    f"Folder Name : {folder}\n"
                    f"Location    : {root}\n"
                    f"Modified On : {modified}\n"
                    + "-" * 50
                )

                print(info)
                self.results.append(info)

            # Display files
            for file in files:
                file_path = os.path.join(root, file)

                size = os.path.getsize(file_path)
                extension = os.path.splitext(file)[1]

                if extension == "":
                    extension = "No Extension"

                modified = datetime.fromtimestamp(
                    os.path.getmtime(file_path)
                ).strftime("%d-%m-%Y %H:%M:%S")

                info = (
                    f"File Name   : {file}\n"
                    f"Location    : {root}\n"
                    f"Size        : {size} bytes\n"
                    f"Extension   : {extension}\n"
                    f"Modified On : {modified}\n"
                    + "-" * 50
                )

                print(info)
                self.results.append(info)

    def save_report(self):
        with open("directory_report.txt", "w", encoding="utf-8") as report:

            report.write("Directory Scanner Report\n")
            report.write("=" * 60 + "\n\n")

            if len(self.results) == 0:
                report.write("No files or folders found.\n")
            else:
                for item in self.results:
                    report.write(item + "\n")

        print("\nReport saved successfully as 'directory_report.txt'")


def main():
    folder = input("Enter the folder path: ")

    scanner = DirectoryScanner(folder)

    scanner.scan()

    scanner.save_report()


if __name__ == "__main__":
    main()