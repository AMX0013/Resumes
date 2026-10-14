import ctypes
from ctypes import wintypes
import os

GENERIC_READ = 0x80000000
FILE_SHARE_READ = 0x00000001
FILE_SHARE_WRITE = 0x00000002
FILE_SHARE_DELETE = 0x00000004
OPEN_EXISTING = 3
FILE_ATTRIBUTE_NORMAL = 0x80

kernel32 = ctypes.WinDLL('kernel32', use_last_error=True)
CreateFileW = kernel32.CreateFileW
CreateFileW.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD, wintypes.LPVOID, wintypes.DWORD, wintypes.DWORD, wintypes.HANDLE]
CreateFileW.restype = wintypes.HANDLE

ReadFile = kernel32.ReadFile
ReadFile.argtypes = [wintypes.HANDLE, wintypes.LPVOID, wintypes.DWORD, ctypes.POINTER(wintypes.DWORD), wintypes.LPVOID]
ReadFile.restype = wintypes.BOOL

CloseHandle = kernel32.CloseHandle
CloseHandle.argtypes = [wintypes.HANDLE]
CloseHandle.restype = wintypes.BOOL

def copy_locked_file(src, dst):
    h = CreateFileW(src, GENERIC_READ, FILE_SHARE_READ | FILE_SHARE_WRITE | FILE_SHARE_DELETE, None, OPEN_EXISTING, FILE_ATTRIBUTE_NORMAL, None)
    if h == wintypes.HANDLE(-1).value or h == -1:
        raise OSError(f"CreateFileW failed with error {ctypes.get_last_error()}")
    
    buf_size = 64 * 1024
    buf = ctypes.create_string_buffer(buf_size)
    bytes_read = wintypes.DWORD()
    
    with open(dst, "wb") as f_out:
        while True:
            success = ReadFile(h, buf, buf_size, ctypes.byref(bytes_read), None)
            if not success or bytes_read.value == 0:
                break
            f_out.write(buf.raw[:bytes_read.value])
    CloseHandle(h)

src = r"C:\Users\Amudh\AppData\Local\Google\Chrome\User Data\Default\Network\Cookies"
dst = r"C:\Users\Amudh\tmp_test_cookies.db"

try:
    copy_locked_file(src, dst)
    print("SUCCESS: Copied locked file, size =", os.path.getsize(dst))
    os.remove(dst)
except Exception as e:
    print("FAILED:", e)
