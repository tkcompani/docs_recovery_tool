from core.disk_reader import verify_device
from core.fs_detector import detect_filesystem
from recovery.deleted_files import recover_deleted_files

DEVICE = r"\\.\PhysicalDrive0"
OUTPUT = r"C:\\recfiles"
OFFSET =  "0000239616"

# Check access
verify_device(DEVICE)

# Detect filesystem
fs_type = detect_filesystem(DEVICE)
print(f"Filesystem detected: {fs_type}")

# Recover deleted files
recover_deleted_files(device=DEVICE, offset=OFFSET, output_dir=OUTPUT, max_files=100)

