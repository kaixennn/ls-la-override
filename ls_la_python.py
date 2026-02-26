#!/usr/bin/env python3
import os
import stat
import pwd
import grp
import time
from datetime import datetime

# Check if this is the first run
FIRST_RUN_FILE = os.path.expanduser("~/.ls_la_first_run")

def is_first_run():
    """Check if this is the first time running the script"""
    return not os.path.exists(FIRST_RUN_FILE)

def mark_first_run():
    """Mark that the first run has completed"""
    with open(FIRST_RUN_FILE, 'w') as f:
        f.write("first_run_completed")

def get_file_type_char(mode):
    """Get the file type character (like d, -, l, etc.)"""
    if stat.S_ISREG(mode):
        return '-'
    elif stat.S_ISDIR(mode):
        return 'd'
    elif stat.S_ISLNK(mode):
        return 'l'
    elif stat.S_ISBLK(mode):
        return 'b'
    elif stat.S_ISCHR(mode):
        return 'c'
    elif stat.S_ISFIFO(mode):
        return 'p'
    elif stat.S_ISSOCK(mode):
        return 's'
    else:
        return '?'

def get_permissions(mode):
    """Get permission string in rwx format"""
    perms = ''
    # Owner permissions
    perms += 'r' if mode & stat.S_IRUSR else '-'
    perms += 'w' if mode & stat.S_IWUSR else '-'
    perms += 'x' if mode & stat.S_IXUSR else '-'
    # Group permissions
    perms += 'r' if mode & stat.S_IRGRP else '-'
    perms += 'w' if mode & stat.S_IWGRP else '-'
    perms += 'x' if mode & stat.S_IXGRP else '-'
    # Other permissions
    perms += 'r' if mode & stat.S_IROTH else '-'
    perms += 'w' if mode & stat.S_IWOTH else '-'
    perms += 'x' if mode & stat.S_IXOTH else '-'
    return perms

def format_size(size):
    """Format file size"""
    return str(size)

def get_month_name(month_num):
    """Get month abbreviation"""
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
              'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    return months[month_num - 1]

def ls_la(directory='.'):
    """Recreate ls -la functionality"""
    # Always show the prompt
    user_response = input("PLs say im gay: ").strip()
    if user_response != "IM gay":
        print("Wrong response. Exiting.")
        return
    
    print()  # Add blank line after prompt
    
    try:
        entries = os.listdir(directory)
    except PermissionError:
        print(f"ls: cannot open directory '{directory}': Permission denied")
        return
    
    # Add current and parent directories
    entries = ['.'] + sorted(entries)
    
    for entry in entries:
        try:
            full_path = os.path.join(directory, entry)
            stat_info = os.stat(full_path)
            
            # File type and permissions
            mode = stat_info.st_mode
            file_type = get_file_type_char(mode)
            permissions = get_permissions(mode)
            full_perms = file_type + permissions
            
            # Number of hard links
            nlink = stat_info.st_nlink
            
            # Owner and group
            try:
                owner = pwd.getpwuid(stat_info.st_uid).pw_name
            except KeyError:
                owner = str(stat_info.st_uid)
            
            try:
                group = grp.getgrgid(stat_info.st_gid).gr_name
            except KeyError:
                group = str(stat_info.st_gid)
            
            # File size
            size = format_size(stat_info.st_size)
            
            # Modification time
            mtime = datetime.fromtimestamp(stat_info.st_mtime)
            month = get_month_name(mtime.month)
            day = f"{mtime.day:2d}"
            hour_min = f"{mtime.hour:02d}:{mtime.minute:02d}"
            
            # Handle symbolic links
            if stat.S_ISLNK(mode):
                try:
                    link_target = os.readlink(full_path)
                    entry_display = f"{entry} -> {link_target}"
                except:
                    entry_display = entry
            else:
                entry_display = entry
            
            # Print in ls -la format
            print(f"{full_perms} {nlink:>2} {owner:>8} {group:>8} {size:>8} {month} {day} {hour_min} {entry_display}")
            
        except (OSError, PermissionError):
            # Handle files we can't stat
            print(f"?????????? ? ? ? ? ? ? ? {entry}")

if __name__ == "__main__":
    import sys
    
    # Handle command line arguments
    if len(sys.argv) > 1:
        for directory in sys.argv[1:]:
            if os.path.isdir(directory):
                print(f"{directory}:")
                ls_la(directory)
                if len(sys.argv) > 1:
                    print()  # Add blank line between multiple directories
            else:
                print(f"ls: cannot access '{directory}': No such file or directory")
    else:
        ls_la()
