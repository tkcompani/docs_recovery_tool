import subprocess
import os

def list_deleted_files(device, offset):
    '''List all deleted files recursively using fls...'''
    cmd = ["fls", "-o", offset, "-rdp", device]
    result = subprocess.run(cmd, capture_output=True, text=True)

    if result.returncode != 0:
        raise RuntimeError(result.stderr)

    return result.stdout.splitlines()

def parse_fls_line(line):
    '''Parse fls output to extract inode and path...'''
    parts = line.split(":")
    inode = parts[0].split()[-1]
    path = parts[1].strip()
    return inode, path

def recover_file(device, offset, inode, output_path):
    '''Recover a file using icat...'''
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "wb") as f:
        subprocess.run(
            ["icat", "-o", offset, device, inode],
            stdout=f,
            stderr=subprocess.DEVNULL
        )

def recover_deleted_files(device, offset, output_dir, max_files=100):
    '''Full recovery loop'''
    os.makedirs(output_dir, exist_ok=True)
    lines = list_deleted_files(device, offset)
    recovered = 0

    for line in lines:
        inode, path = parse_fls_line(line)
        filename = os.path.basename(path)
        output_path = os.path.join(output_dir, filename)
        print(f"[RECOVERING] {path}")

        try:
            recover_file(device, OFFSET, inode, output_path)
            recovered += 1
        except Exception as e:
            print(f"Failed: {path} | {e}")
        
        if recovered >= max_files:
            break

    print(f"Recovered {recovered} files") 

