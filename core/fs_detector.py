import subprocess

def detect_filesystem(device, offset=None):
    '''Call fsstat to detect filesystem type...'''
    cmd = ["fsstat"]
    if offset:
        cmd += ["-o", offset]
    cmd.append(device)
    result = subprocess.run(cmd, capture_output=True, text=True)

    if result.returncode != 0:
        raise RuntimeError(result.stderr)

    for line in result.stdout.splitlines():
        if "File System Type" in line:
            return line.split(":")[1].strip()
        return Unknown

