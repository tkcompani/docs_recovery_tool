import subprocess
import os
from datetime import datetime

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
            recover_file(device, offset, inode, output_path)
            recovered += 1
        except Exception as e:
            print(f"Failed: {path} | {e}")
        
        if recovered >= max_files:
            break

    print(f"Recovered {recovered} files")

def scan_deleted_files(device, offset, report_dir):
    os.makedirs(report_dir, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_path = os.path.join(report_dir, f"deleted_files_scan_{timestamp}.txt")

    cmd = ["fls", "-o", offset, "-rdp", device]
    result = subprocess.run(cmd, capture_output=True, text=True)

    if result.returncode != 0:
        raise RuntimeError(result.stderr)

    lines = result.stdout.splitlines()

    with open(report_path, "w", encoding="utf-8") as report:
        report.write("DELETED FILE SCAN REPORT\n")
        report.write(f"Device : {device}\n")
        report.write(f"Offset : {offset}\n")
        report.write(f"Total : {len(lines)} files\n\n")

        for line in lines:
            report.write(line + "\n")

    print(f"[SCAN COMPLETE]")
    print(f"Deleted files found : {len(lines)}")
    print(f"Report saved to : {report_path}")

    return report_path

