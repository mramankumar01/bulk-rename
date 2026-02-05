import os

def arrange_files(file, ext):
    files_with_ext = [file for file in files if file.endswith(ext)]
    print(files_with_ext)

    if not(os.path.exists("images")):
        os.mkdir("images")

    # i=1
    # for file in files_with_ext:
    #     os.rename(file, f"photo-{i}{ext}")
    #     i+=1

    for i, file in enumerate(files_with_ext):
        os.rename(file, f"images/photo-{i+1}{ext}")


if __name__ == "__main__":
    files = os.listdir()
    arrange_files(files, ".jpg")


'''
# ============================================================================
# FILE ORGANIZATION SCRIPT - IMAGE ORGANIZER
# ============================================================================
# This script finds all files with a specific extension in the current directory,
# creates an "images" folder, and moves/renames them with sequential numbering
# Example: DSC001.jpg, vacation.jpg → images/photo-1.jpg, images/photo-2.jpg
# ============================================================================

import os  # Import os module for file/directory operations (rename, mkdir, listdir, etc.)

# ============================================================================
# FUNCTION: ORGANIZE AND RENAME FILES BY EXTENSION
# ============================================================================
def arrange_files(files, ext):
    """
    Organizes files with a specific extension into a folder with sequential naming.
    
    Parameters:
    - files: List of all filenames in the current directory
    - ext: File extension to filter (e.g., ".jpg", ".png", ".pdf")
    
    Process:
    1. Filters files by extension
    2. Creates destination folder if it doesn't exist
    3. Moves and renames files with sequential numbering
    """
    
    # ------------------------------------------------------------------------
    # STEP 1: Filter files by extension
    # ------------------------------------------------------------------------
    # List comprehension that creates a new list containing only files
    # that end with the specified extension
    # 
    # Example:
    # files = ["photo.jpg", "document.pdf", "image.jpg", "notes.txt"]
    # ext = ".jpg"
    # Result: ["photo.jpg", "image.jpg"]
    #
    # How it works:
    # [file for file in files if file.endswith(ext)]
    # ─┬──   ───┬────────   ──────────┬─────────────
    #  │        │                      │
    #  │        │                      └─ Condition: only include if filename ends with ext
    #  │        └─ Loop through each filename in the files list
    #  └─ Add this filename to the new list
    files_with_ext = [file for file in files if file.endswith(ext)]
    
    # Display the filtered list in console for verification
    # Helps user see which files will be organized
    print(files_with_ext)
    
    # ------------------------------------------------------------------------
    # STEP 2: Create destination folder if it doesn't exist
    # ------------------------------------------------------------------------
    # Check if "images" directory exists in the current location
    # os.path.exists() returns True if path exists, False otherwise
    if not(os.path.exists("images")):
        # If folder doesn't exist, create it
        # os.mkdir() creates a new directory with the specified name
        # Note: mkdir() will fail if parent directory doesn't exist
        # (use os.makedirs() for creating nested directories)
        os.mkdir("images")
    
    # ------------------------------------------------------------------------
    # COMMENTED OUT: Old approach using manual counter
    # ------------------------------------------------------------------------
    # This was the original implementation that used a separate counter variable
    # Left here for educational purposes to show the evolution of the code
    #
    # i=1  # Initialize counter starting at 1
    # for file in files_with_ext:  # Loop through each file
    #     os.rename(file, f"photo-{i}{ext}")  # Rename: photo-1.jpg, photo-2.jpg, etc.
    #     i+=1  # Increment counter for next iteration
    
    # ------------------------------------------------------------------------
    # STEP 3: Move and rename files with sequential numbering
    # ------------------------------------------------------------------------
    # enumerate() returns both index and value while looping
    # Syntax: enumerate(iterable, start=0)
    # 
    # Example:
    # files_with_ext = ["vacation.jpg", "sunset.jpg", "beach.jpg"]
    # 
    # Loop iteration breakdown:
    # i=0, file="vacation.jpg" → renamed to "images/photo-1.jpg"
    # i=1, file="sunset.jpg"   → renamed to "images/photo-2.jpg"
    # i=2, file="beach.jpg"    → renamed to "images/photo-3.jpg"
    #
    # Why i+1?
    # - enumerate() starts at 0 by default (i=0, 1, 2...)
    # - We want filenames to start at 1 (photo-1, photo-2, photo-3...)
    # - So we add 1 to the index: i+1 = 1, 2, 3...
    for i, file in enumerate(files_with_ext):
        # os.rename(old_name, new_name) renames/moves a file
        # 
        # Parameters:
        # - old_name: current filename (e.g., "vacation.jpg")
        # - new_name: new path and filename (e.g., "images/photo-1.jpg")
        #
        # f-string breakdown:
        # f"images/photo-{i+1}{ext}"
        # │        │      │   │
        # │        │      │   └─ Extension from parameter (e.g., ".jpg")
        # │        │      └─ Sequential number (1, 2, 3...)
        # │        └─ Fixed prefix "photo-"
        # └─ Destination folder "images/"
        #
        # Example transformations:
        # "DSC001.jpg" → "images/photo-1.jpg"
        # "IMG_2023.jpg" → "images/photo-2.jpg"
        os.rename(file, f"images/photo-{i+1}{ext}")

# ============================================================================
# MAIN EXECUTION BLOCK
# ============================================================================
# This block only runs when the script is executed directly
# (not when imported as a module in another script)
if __name__ == "__main__":
    # ------------------------------------------------------------------------
    # Get list of all files and folders in current directory
    # ------------------------------------------------------------------------
    # os.listdir() returns a list of all items (files and folders)
    # in the current working directory
    # 
    # If you want to specify a different directory:
    # files = os.listdir("/path/to/directory")
    # 
    # Example return value:
    # ["photo1.jpg", "photo2.jpg", "document.pdf", "folder1", "notes.txt"]
    files = os.listdir()
    
    # ------------------------------------------------------------------------
    # Call the arrange_files function to organize JPG images
    # ------------------------------------------------------------------------
    # Parameters:
    # - files: List of all items in current directory
    # - ".jpg": Extension to filter and organize
    #
    # You can change ".jpg" to any extension:
    # - arrange_files(files, ".png")   # Organize PNG images
    # - arrange_files(files, ".pdf")   # Organize PDF documents
    # - arrange_files(files, ".mp4")   # Organize video files
    arrange_files(files, ".jpg")

# ============================================================================
# HOW TO USE THIS SCRIPT:
# ============================================================================
# 1. Place this script in a folder with images (or any files to organize)
# 2. Run: python file_organizer.py
# 3. All .jpg files will be moved to "images/" folder and renamed sequentially
#
# BEFORE:                          AFTER:
# ├── vacation.jpg                 ├── images/
# ├── sunset.jpg          →        │   ├── photo-1.jpg
# ├── beach.jpg                    │   ├── photo-2.jpg
# ├── document.pdf                 │   └── photo-3.jpg
# └── file_organizer.py            ├── document.pdf
#                                  └── file_organizer.py
# ============================================================================

# ============================================================================
# POTENTIAL IMPROVEMENTS:
# ============================================================================
# 1. Add error handling for permission issues
# 2. Check if destination files already exist (avoid overwriting)
# 3. Make folder name configurable (not hardcoded as "images")
# 4. Add option to copy instead of move/rename
# 5. Support multiple extensions in one run
# 6. Add undo functionality
# ============================================================================
'''
