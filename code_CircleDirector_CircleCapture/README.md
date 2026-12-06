
# Tools - CircleCapture.py and CircleDirector.py
[Top](#go-big "Top")<br>
**CircleCapture.py** is a utility to capture a square/circle portion of one image into a *.bin file for display on the 2.1 or 2.8 inch round display.

**CircleDirector.py** is a utility that steps CircleCapture through an entire directory of image files.

Following are more complete descriptions of these utilities and how to prepare for their use, including generating stand-alone runnable versions.

**Table Of Contents**
* [Top](#tools-\--circlecapturepy-and-circledirectorpy "Top")
* [CircleCapture.py](#circlecapturepy "CircleCapture.py")
* [Run CircleCapture.py and CircleDirector.exe](#run-circlecapturepy-and-circledirectorexe "Run CircleCapture.py and CircleDirector.exe")
* [Install python for CircleCapture.py and CircleCapture.exe](#install-python-for-circlecapturepy-and-circlecaptureexe "Install python for CircleCapture.py and CircleCapture.exe")
  * [Install Python Base](#install-python-base "Install Python Base")
  * [Install Non-Standard Python Libraries](#install-non\-standard-python-libraries "Install Non-Standard Python Libraries")
* [Make CircleCapture.exe and CircleDirector.exe](#make-circlecaptureexe-and-circledirectorexe "Make CircleCapture.exe and CircleDirector.exe")

## CircleCapture.py
[Top](#tools-\--circlecapturepy-and-circledirectorpy "Top")<br>
**CircleCapture.py** does the following:
- Preview image automatically scaled to fit screen with full-resolution coordinate system, and a help screen to the side
- It displays in the preview a controllable inscribed circle/square as if on a round display ornament.
- Commands and mouse actions allow movement and resizing of the circle/square
- Command to save performs resizing (480x480) and saving of the selected portion
- Inputs: JPG / JPEG / PNG / BMP / HEIC / HEIF / TIF / TIFF / WEBP
- Outputs stored in the same directory as the original input image file:
  - 480x480 image file in same directory as input named <original>_circle.png
  - 480x480 TFT binary formatted file named  <original>_circle.bin
  - metadata text file named <original>_circle.txt

The *.bin output of **CircleCapture.py** can be used for the 2.1 inch and 2.8 inch displays.

I used ChatGPT 5.5 to generate **CircleCapture.py**. So far I have made only modest changes by hand.

The **help screen** shows the following commands:

| Control          | Function                |
| ---------------- | ----------------------- |
| F1               | Open help this window   |
| Mouse drag       | Move circle             |
| Mouse wheel      | Radius ±5 px            |
| Arrow            | Move 100 px             |
| Shift+Arrow      | Move 10 px              |
| Ctrl+Shift+Arrow | Move 1 px               |
| +                | Radius +1 px            |
| Shift++          | Radius +10 px           |
| -                | Radius -1 px            |
| Shift+-          | Radius -10 px           |
| M or m           | Center circle of max size |
| Ctrl+S           | Save PNG + metadata TXT |

Here are images of **CircleCapture.py** in action<br>

| Sequence | Image |
| --- | --- |
| **1** If run without command line,<br>File Selector for image file | <img src="https://github.com/Mark-MDO47/SnowGlobe-TFT-Gizmo/blob/master/resources/images/CircleCaptureSelectAnImage.jpg" width="400" alt="Image File Selector window"> | |
| **2** Allows output image selecting and saving | <img src="https://github.com/Mark-MDO47/SnowGlobe-TFT-Gizmo/blob/master/resources/images/circle_capture_robots.jpg" width="400" alt="Circle Selector window"> |

## Run CircleCapture.py and do not run CircleDirector.py
[Top](#tools-\--circlecapturepy-and-circledirectorpy "Top")<br>
If you know someone who has compiled **CircleCapture** and **CircleDirector** into stand-alone executables, you can just ask for those two files (*.exe for Windows versions) and place them in a directory of your choosing.
- This is the easiest approach if you do not normally use python.

You can run **CircleCapture.py** from python if you install the libraries as described below in the install section.

You cannot use **CircleDirector** (either *.exe or *.py) unless you have **CircleCapture.exe**
- This is because it would require python to run **CircleCapture.py** (and a code change in **CircleDirector.py**)
- If you installed python and libraries to do that, you might as well compile into *.exe and give copies to your friends ;^)

To run **CircleCapture.exe** or **CircleCapture.py**
- To process just one image file, double-click **CircleCapture.exe** and choose the file.
- Alternatively, from a command line type "python CircleCapture.py" and choose the file.

To process an entire directory of image files, double-click **CircleDirector.exe**.
- If **CircleCapture.exe** is **not** in the same directory as **CircleDirector.exe**, you will get a file dialog to select **CircleCapture.exe**
- If a directory named **circle_images** is in the same directory as **CircleDirector.exe**, it will use that directory of images to process
  - Otherwise, you will get a directory dialog to select the directory containing your images.

## Install python for CircleCapture.py and CircleCapture.exe
[Top](#tools-\--circlecapturepy-and-circledirectorpy "Top")<br>
In order to run or compile **CircleCapture.py** or **CircleDirector.py**, you must install **python** and also there are some non-standard libraries to install for **CircleCapture.py** to allow it to read iPhone-style *.heic/*.heif images.

### Install Python Base
[Top](#tools-\--circlecapturepy-and-circledirectorpy "Top")<br>
There are many ways to install python on your PC. I used Conda/Anaconda. Otherwise use your installer of choice.
- For help I recommend you to choose **one or more advisors** from the many websites and videos of the internet or the artificial/super intelligence of your choice for advice in this area.

### Install Non-Standard Python Libraries
[Top](#tools-\--circlecapturepy-and-circledirectorpy "Top")<br>
As mentioned earlier, we need this step to process iPhone-style images.
- If you don't need to process iPhone-style images, you can:
  - edit CircleCapture.py
  - change the line **INCLUDE_HEIF = True** to **INCLUDE_HEIF = False**
  - debug to find any bugs from my half-hearted effort to allow this (caveat programmor)
  - ignore the non-standard libraries, ignore the need for avoiding **--mode=onefile**
  - consult **one or more advisors** to determine if you need something like **THIRD-PARTY-NOTICES.txt**, etc.
- Or you can go ahead and use the hints below

In the command below, replace <**your installer**> with your installer. It is likely to be either **pip** (standard Python package manager) or **conda** (Anaconda/Conda).
- In my environment I needed to use **conda install --channel conda-forge** to find pillow-heif before doing the command below.

```
<your installer> install pillow pillow-heif
```

If your "pip install" or "conda install" command gets an error, again consult **one or more advisors**.

Then you can just run CircleCapture.py python. You can run it either with the path to the image file on the command line or just CircleCapture.py itself. If no image file is given, it will open a file dialog for you to choose an image file.

```
python CircleCapture.py <optional path to image filename>
```

Note that some python installations may require you to type python3 instead of python or some such. If so, please consult **one or more advisors**.

## Make CircleCapture.exe and CircleDirector.exe
[Top](#tools-\--circlecapturepy-and-circledirectorpy "Top")<br>
This is optional, you can run CircleCapture from the python command line shown above. 

However, making a *.exe produces a file that can be double-clicked to run. Also, it allows using **CircleDirector** to step **CircleCapture** through an entire directory.

Here are a few hints on turning CircleCapture.py into a stand-alone CircleCapture.exe and CircleDirector.py into CircleDirector.exe. There are several freeware methods to create a standalone *.exe from a python script. I used **Nuitka** and made Windows executables.
- Note that **all** of my experience in this area is using **Nuitka** to produce Windows executables.
- If you are using a different tool or running a different operating system, please consult **one or more advisors**.

When creating executables for these tools, take a look at the license file below which should be included with the compressed executable when it is given to anyone. I don't think it is difficult to comply with, at least in my case.
- https://github.com/Mark-MDO47/SnowGlobe-TFT-Gizmo/blob/master/THIRD-PARTY-NOTICES.txt
- As explained to me by **Gemini 4 Hydrogen**, all the libraries included are compatible with the MIT license used in this repository if we compile with **Niutka** using **--mode=standalone** and include the THIRD-PARTY-NOTICES.txt with the distributed tools. See TLDR below for more details.

**TLDR** Need to include the libheif license/copyright text with your distribution and keep libheif dynamically linked (which Nuitka does automatically by placing the .dll / .so / .dylib files inside your standalone distribution folder). Note: Avoid Nuitka's --onefile mode if you want strict textbook LGPL compliance, as --standalone keeps the shared libraries separate and replaceable by the user.

Here is how I used **Nuitka** to create a standalone *.exe from a python script.
- I suggest making a separate environment for using Nuitka. I named my environment nuitka.
- If you use Conda/Anaconda as I do and have already installed pillow and pillow-heif into the environment that will use Nuitka, it is probably best to remove them and install them using PIP
  - conda remove --force pillow pillow-heif
  - python -m pip install --upgrade --force-reinstall pillow pillow-heif
- Then you can install Nuitka, also using PIP
  - python -m pip install -U "Nuitka[onefile]"
- Finally you can create the standalone *.exe
  - python -m nuitka --mode=standalone --enable-plugin=tk-inter --windows-console-mode=disable --assume-yes-for-downloads CircleCapture.py
  - python -m nuitka --mode=standalone --enable-plugin=tk-inter --windows-console-mode=disable --assume-yes-for-downloads CircleDirector.py
