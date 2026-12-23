import os


def arrange_files(files, target_ext, convert_ext, prefix):
    os.makedirs("output", exist_ok=True)

    files_with_ext = [
        file for file in files if file.lower().endswith(target_ext.lower())
    ]

    print("\nFiles found:", files_with_ext)

    for i, file in enumerate(files_with_ext, start=1):
        destination = f"output/{prefix}-{i}{convert_ext}"

        os.rename(file, destination)

        print(f"{file} -> {destination}")


if __name__ == "__main__":
    files = os.listdir()

    target_ext = input("Enter target extension (e.g. jpg): ").strip()
    convert_ext = input("Enter new extension (e.g. png): ").strip()

    target_ext = "." + target_ext.lstrip(".")
    convert_ext = "." + convert_ext.lstrip(".")
    prefix = input("Enter new file name: ")

    arrange_files(files, target_ext, convert_ext, prefix)
