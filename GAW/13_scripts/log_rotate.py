#!/usr/bin/env python3
import glob, os, shutil, sys

def rotate_keep_5(folder):
    arch = os.path.join(folder, "archiv")
    os.makedirs(arch, exist_ok=True)
    files = [f for f in glob.glob(os.path.join(folder, "*")) if os.path.isfile(f)]
    files.sort(key=os.path.getmtime, reverse=True)
    for old_f in files[5:]:
        shutil.move(old_f, os.path.join(arch, os.path.basename(old_f)))

if __name__ == "__main__":
    for d in sys.argv[1:]:
        rotate_keep_5(d)
