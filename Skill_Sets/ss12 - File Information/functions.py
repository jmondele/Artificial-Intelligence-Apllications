import os

def list_dir(current_dir):
    print(f"\nAll files and directories in \"{current_dir}\":")
    for item in os.listdir(current_dir):
        print(item)

def move_up(current_dir):
    new_dir = os.path.dirname(current_dir)
    print(f"\nCurrent working directory:\n{new_dir}")
    return new_dir

def move_down(current_dir):
    subdir = input("Enter directory name: ").strip()
    new_path = os.path.join(current_dir, subdir)
    if os.path.isdir(new_path):
        print(f"\nCurrent working directory:\n{new_path}")
        return new_path
    else:
        print("Invalid subdirectory.")
        return current_dir

def count_files(current_dir):
    total = len([f for f in os.listdir(current_dir) if os.path.isfile(os.path.join(current_dir, f))])
    print(f"\nTotal files: {total}")

def total_size(current_dir):
    total_bytes = 0
    for f in os.listdir(current_dir):
        file_path = os.path.join(current_dir, f)
        if os.path.isfile(file_path):
            total_bytes += os.path.getsize(file_path)

    print(f"\nTotal size:")
    print(f"{total_bytes:,} bytes")
    print(f"{total_bytes / 1024:.2f} KB")
    print(f"{total_bytes / (1024 ** 2):.2f} MB")
    print(f"{total_bytes / (1024 ** 3):.4f} GB")

def search_files(current_dir):
    keyword = input("Enter file name: ").strip()
    print(f"\nFile paths for '{keyword}':")
    for root, dirs, files in os.walk(current_dir):
        for file in files:
            if keyword in file:
                print(os.path.join(root, file))
