"""Windows generic credential for the current user. Never print the secret."""
import ctypes as c
from ctypes import wintypes as w

TARGET = "WorldAblaze/Observer/MCP"
GENERIC, LOCAL_MACHINE = 1, 2


class Credential(c.Structure):
    _fields_ = [
        ("flags", w.DWORD), ("kind", w.DWORD), ("target", w.LPWSTR),
        ("comment", w.LPWSTR), ("modified", w.FILETIME),
        ("size", w.DWORD), ("blob", c.c_void_p), ("persist", w.DWORD),
        ("count", w.DWORD), ("attributes", c.c_void_p),
        ("alias", w.LPWSTR), ("user", w.LPWSTR),
    ]


api = c.WinDLL("advapi32", use_last_error=True)
pointer = c.POINTER(Credential)
api.CredReadW.argtypes = [w.LPCWSTR, w.DWORD, w.DWORD, c.POINTER(pointer)]
api.CredWriteW.argtypes = [pointer, w.DWORD]
api.CredFree.argtypes = [c.c_void_p]
api.CredFree.restype = None


def read():
    item = pointer()
    if not api.CredReadW(TARGET, GENERIC, 0, c.byref(item)):
        if c.get_last_error() == 1168:
            return None
        raise c.WinError(c.get_last_error())
    try:
        return c.string_at(item.contents.blob, item.contents.size).decode("utf-16-le")
    finally:
        api.CredFree(item)


def save(key):
    if not key or not key.isascii() or not key.isprintable() or " " in key:
        raise SystemExit("Invalid key format. No change.")
    data = key.encode("utf-16-le")
    buf = c.create_string_buffer(data)
    item = Credential(kind=GENERIC, target=TARGET, user="Observer",
                      size=len(data), blob=c.addressof(buf), persist=LOCAL_MACHINE)
    if not api.CredWriteW(c.byref(item), 0):
        raise c.WinError(c.get_last_error())
    if read() != key:
        raise SystemExit("Credential readback failed.")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--setup", action="store_true")
    args = parser.parse_args()
    if args.setup:
        from tkinter import Tk, messagebox, simpledialog
        root = Tk()
        root.withdraw()
        root.attributes("-topmost", True)
        if read() is not None and not messagebox.askyesno(
                "HOI4 Observer", "Replace the existing Observer credential?", parent=root):
            raise SystemExit("Cancelled.")
        value = simpledialog.askstring("HOI4 Observer", "Enter API key for " + TARGET,
                                       show="*", parent=root)
        if value is None:
            raise SystemExit("Cancelled.")
        save(value)
        print("Credential saved and verified locally.")
    else:
        print("Credential present." if read() else "Credential missing.")
