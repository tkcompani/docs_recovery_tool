import os
import ctypes

def check_admin():
    '''Ensure admin priviledges are given for this operation...'''
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

def verify_device(device_path):
    '''check if device exists ans is accessible...'''
    if not os.path.exists(device_path):
        raise FileNotFoundError(f'Device {device_path} not found.')
    if not check_admin():
        raise PermissionError(f'Run as Administrator for raw disk access.')
    return True


