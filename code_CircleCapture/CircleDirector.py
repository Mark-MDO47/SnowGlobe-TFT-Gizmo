#!/usr/bin/env python3
"""
CircleDirector.py - step CircleCapture.exe through a directory of images
https://github.com/Mark-MDO47/SnowGlobe-TFT-Gizmo
"""

import os
import sys
import subprocess
import argparse

from tkinter import filedialog
from tkinter import messagebox
from pathlib import Path

CIRC_CAPT_EXE = "CircleCapture.exe"
CIRC_IMAGES_DIR = "circle_images"

IMAGE_EXTENSIONS = ("*.heic *.heif *.jpg *.jpeg *.png *.bmp *.webp *.tif *.tiff")

###################################################################################
# main() routine
#
def main(argv_0):
    cwd_dir = Path(os.getcwd())
    circ_capt_exe = os.path.join(cwd_dir,CIRC_CAPT_EXE)
    circle_images_dir =os.path.join(cwd_dir,CIRC_IMAGES_DIR)
    list_images = [] # we will use length to determine if images in selected directory
    keep_trying = True
    IMAGE_EXT_CHECK = IMAGE_EXTENSIONS.replace("*", "").split(" ")

    # loop until we find CircleCapture.exe or user chooses to not keep_trying
    while keep_trying and ((not os.path.isfile(circ_capt_exe)) or (-1 == circ_capt_exe.find(CIRC_CAPT_EXE))):
        circ_capt_exe = filedialog.askopenfilename(initialdir=cwd_dir,
                title="Select %s" % CIRC_CAPT_EXE,
                filetypes=[(CIRC_CAPT_EXE, "*.exe"),("All files", "*.*")])
        if (not circ_capt_exe) or (-1 == circ_capt_exe.find(CIRC_CAPT_EXE)):
            keep_trying = messagebox.askretrycancel("Keep trying?", "%s not selected. Keep trying?" % CIRC_CAPT_EXE)
            continue

    # loop until we find a directory with images or user chooses to not keep_trying
    while keep_trying and (0 == len(list_images)):
        if not os.path.isdir(circle_images_dir):
            circle_images_dir = filedialog.askdirectory(initialdir=cwd_dir,
                title="Select directory with Images to process")
            if not circle_images_dir:
                keep_trying = messagebox.askretrycancel("Keep trying?", "Directory with Images not selected. Keep trying?")
                circle_images_dir  = ""
                continue

        list_images = os.listdir(circle_images_dir)
        for idx in range(len(list_images)-1,-1,-1):
            ext_lc = os.path.splitext(list_images[idx])[1].lower()
            # generated image files are *_circle.png so don't keep those
            if (0 == len(ext_lc)) or (ext_lc not in IMAGE_EXT_CHECK) or (-1 != list_images[idx].find("_circle.")):
                list_images.pop(idx) # remove this one from the list

        if 0 == len(list_images):
            keep_trying = messagebox.askretrycancel("Keep trying?", "Selected directory had no Images. Keep trying?")
            circle_images_dir  = ""
            continue

    if keep_trying:
        # subprocess.CREATE_NO_WINDOW is Windows only; causes exception for Linux/Mac
        cflags = subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0
        xbase_path = os.path.split(circ_capt_exe)[0]
        for name in list_images:
            full_name = os.path.join(circle_images_dir,name)
            # result = subprocess.run([circ_capt_exe, full_name],
            #             creationflags=cflags, cwd=xbase_path)
            result = subprocess.run([circ_capt_exe, full_name],
                        creationflags=cflags, capture_output=True, cwd=xbase_path)
            text = result.stdout.decode("utf-8", errors="replace")
            print("Output for %s:\n%s" % (name, text))
            print("")

    # end main()

###################################################################################
# "__main__" processing for CircleDirector
#
# use argparse to process command line arguments
# python CircleDirector.py -h to see what the calling sequence is
#
if __name__ == "__main__":

    my_parser = argparse.ArgumentParser(prog='CircleDirector',
        formatter_class=argparse.RawTextHelpFormatter,
        description="step %s through a directory of images" % CIRC_CAPT_EXE,
        epilog="""Example:
python CircleDirector.py
   easiest when CircleDirector is run from the same directory as %s
   and optionally with a subdirectory named %s
python CircleDirector.py
   if no %s found, open dialog to find it
   if no %s found, open dialog to find it
""" % (CIRC_CAPT_EXE, CIRC_IMAGES_DIR, CIRC_CAPT_EXE, CIRC_IMAGES_DIR),
        usage='%(prog)s')
    args = my_parser.parse_args()

    # all the real work is done here
    main(sys.argv[0])

    # end of "__main__"
