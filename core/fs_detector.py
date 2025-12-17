import subprocess

def detect_filesystem(device, offset):
    '''Call fsstat to detect filesystem type...'''

    cmd = ["fsstat", "-o", offset, device]

    result = subprocess.run(cmd, capture_output=True, text=True)

    if result.returncode != 0:
        return RuntimeError(result.stderr)
    
    output = result.stdout.lower()

    if "ntfs" in output:
        return "NTFS"
    if "fat32" in output or fat in output:
        return "FAT"
    if "exfat" in output:
        return "exFAT"

    return "Unknown"

