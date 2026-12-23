# 📁 FileFlow – Python File Organizer & Renamer

A simple and efficient **Python File Organizer & Renamer** that helps organize files by filtering them according to their extensions and renaming them with custom prefixes and sequential numbering.

The project uses Python's built-in `os` module to automate file management tasks without requiring external dependencies.

## 📑 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [How It Works](#-how-it-works)
- [Technologies Used](#-technologies-used)
- [Project Structure](#-project-structure)
- [Installation and Setup](#-installation-and-setup)
- [Usage](#-usage)
- [Example](#-example)
- [Important Note](#-important-note)
- [Future Improvements](#-future-improvements)
- [License](#-license)
- [Author](#-author)

## 📌 Overview

FileFlow is a Python-based file management utility that automates file renaming.

Users can specify:
- The target file extension.
- The desired output extension.
- A custom filename prefix.

The program finds matching files and renames them sequentially inside an `output` directory.

## ✨ Features

- 🔍 **Extension Filtering:** Finds files based on the specified extension.
- 📝 **Custom File Naming:** Allows users to choose their preferred filename prefix.
- 🔢 **Sequential Numbering:** Automatically numbers renamed files.
- 📂 **Automatic Output Folder:** Creates an `output` directory if it does not exist.
- ⚡ **Batch Processing:** Processes multiple matching files in one execution.
- 🛡️ **Simple Automation:** Uses Python's built-in `os` module without external dependencies.

## ⚙️ How It Works

1. Reads the files available in the current directory.
2. Asks the user for the target extension.
3. Asks for the desired output extension.
4. Takes a custom filename prefix.
5. Filters matching files.
6. Renames the selected files sequentially.
7. Saves the renamed files inside the `output` folder.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Core programming language |
| `os` module | File listing, directory creation and renaming |
| `enumerate()` | Sequential file numbering |

## 📂 Project Structure

```text
FileFlow/
│
├── file_organizer.py       # Main Python script
├── requirements.txt        # Project dependencies
├── README.md               # Project documentation
├── LICENSE                 # MIT License
│
├── output/                 # Renamed files
```

## 🚀 Installation and Setup

### Prerequisites

- Python 3.x installed on your system.
- Git installed (optional, for cloning the repository).

### 1. Clone the Repository

```bash
git clone https://github.com/rrrsahil/fileflow-file-organizer.git
```

### 2. Navigate to the Project Directory

```bash
cd fileflow-file-organizer
```

### 3. Run the Program

```bash
python file_organizer.py
```

No external Python packages are required.

## 🕹️ Usage

After running the program, enter the requested information.

**Example input:**

```text
Enter target extension (e.g. .jpg): .png
Enter new extension (e.g. .png): .png
Enter new file name: img
```

The program will find matching files and rename them sequentially.

## 📸 Example

**Before execution:**

```text
FileFlow/
│
├── file_organizer.py
├── 1.txt
├── photo-1.png
├── photo-2.png
├── photo-3.png
└── photo-4.png
```

**After execution:**

```text
FileFlow/
│
├── file_organizer.py
├── 1.txt
│
└── output/
    ├── img-1.png
    ├── img-2.png
    ├── img-3.png
    └── img-4.png
```

## ⚠️ Important Note

This program renames files; it does not convert their actual file formats.

For example, changing `.jpg` to `.png` using `os.rename()` only changes the filename extension. Actual image conversion requires an image-processing library such as Pillow.

## 🔮 Future Improvements

- Add a graphical user interface using Streamlit.
- Support actual image format conversion using Pillow.
- Add file preview before renaming.
- Support multiple file extensions.
- Add duplicate filename protection.
- Add undo functionality.
- Support drag-and-drop file uploads.

## 📄 License

This project is licensed under the [MIT License](LICENSE).

## 👨‍💻 Author

**Alok Pandit**

GitHub: [@rrrsahil](https://github.com/rrrsahil)

---

If you find this project useful, consider giving it a ⭐ on GitHub!