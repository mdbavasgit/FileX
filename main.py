import os
import shutil


FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Music": [".mp3", ".wav", ".aac", ".flac"],
    "Python": [".py", ".pyc"],
    "Archives": [".zip", ".rar", ".7z", ".tar"],
}


def get_category(file_name):

    extension = os.path.splitext(file_name)[1].lower()

    for category, extensions in FILE_CATEGORIES.items():

        if extension in extensions:
            return category

    return "Others"


def get_files(folder_path):

    files = []

    for file_name in os.listdir(folder_path):

        file_path = os.path.join(folder_path, file_name)

        if os.path.isfile(file_path):
            files.append(file_name)

    return files


def organize_files(folder_path):

    if not os.path.isdir(folder_path):
        print("Error: Invalid folder path!")
        return

    files = get_files(folder_path)

    if not files:
        print("No files found in this folder.")
        return

    print("\nFiles found:", len(files))

    print("\nFile Organization Preview")
    print("-" * 35)

    for file_name in files:

        category = get_category(file_name)

        print(f"{file_name} -> {category}")

    confirmation = input(
        "\nDo you want to organize these files? (yes/no): "
    ).strip().lower()

    if confirmation != "yes":

        print("File organization cancelled.")
        return

    moved_count = 0
    skipped_count = 0
    error_count = 0

    for file_name in files:

        category = get_category(file_name)

        source_path = os.path.join(folder_path, file_name)

        destination_folder = os.path.join(folder_path, category)

        destination_path = os.path.join(
            destination_folder, file_name
        )

        try:

            if os.path.exists(destination_path):

                print(f"Skipped: {file_name} already exists.")

                skipped_count += 1
                continue

            os.makedirs(destination_folder, exist_ok=True)

            shutil.move(source_path, destination_path)

            print(f"Moved: {file_name} -> {category}")

            moved_count += 1

        except OSError as error:

            print(f"Error moving {file_name}: {error}")

            error_count += 1

    print("\nOrganization Completed!")
    print("-" * 35)

    print("Files moved:", moved_count)
    print("Files skipped:", skipped_count)
    print("Errors:", error_count)


def main():

    print("=" * 35)
    print("       FileX Organizer")
    print("=" * 35)

    folder_path = input(
        "\nEnter the folder path to organize: "
    ).strip().strip('"')

    organize_files(folder_path)


if __name__ == "__main__":
    main()