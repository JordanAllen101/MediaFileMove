# Simple Media Organizational Tool 
# Walks directory tree and places media files in root of destination directory
import os
import shutil

def move_file(src, dest):
    """Move a file from src to dest."""
    try:
        if not os.path.exists(os.path.join(dest, os.path.basename(src))):
            shutil.move(src, dest)
            print(f'Moving {os.path.basename(src)} to {dest}')
    except Exception as e:
        print(f'Error moving {os.path.basename(src)}: {e}')
        pass

def findmedia(source_dir, dest_dir, file_types):
    """Find and move media files from source_dir to dest_dir."""
    for foldername, subfolders, filenames in os.walk(source_dir):
        for filename in filenames:
            if filename.endswith(tuple(file_types)):
                src = os.path.join(foldername, filename)
                move_file(src, dest_dir)

# Example usage
file_types = ['.mp4', '.avi', '.mov', '.mkv']
findmedia('C:\\Users\\jordan\\Documents\\tvshow', 'C:\\Users\\jordan\\Documents\\tvshow', file_types)
