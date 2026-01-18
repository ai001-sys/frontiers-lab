"""
File handling utilities with resource management issues
"""

def copy_file(source, destination):
    """Copy file from source to destination"""
    # BUG: Files not closed on error
    src = open(source, 'rb')
    dst = open(destination, 'wb')
    dst.write(src.read())
    src.close()
    dst.close()


def read_lines(filename):
    """Read all lines from a file"""
    lines = []
    # BUG: File handle not closed
    f = open(filename, 'r')
    for line in f:
        lines.append(line.strip())
    return lines


def append_to_file(filename, data):
    """Append data to a file"""
    # Fixed: Now using context manager for proper resource management
    with open(filename, 'a') as file:
        file.write(data)
