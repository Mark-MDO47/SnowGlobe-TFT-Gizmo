# CircleCapture.py and CircleDirector.py
**CircleCapture.py** is a utility to capture a square/circle portion of one image for display on the 2.1 or 2.8 inch round display.

**CircleDirector.py** is a utility that steps CircleCapture through an entire directory of image files.

Both of these can be compiled into *.exe files that can be run by double-clicking. I have done this for Windows files.

**Table Of Contents**
* [Top](#circlecapturepy-and-circledirectorpy "Top")
* [CircleCapture.py](#circlecapturepy "CircleCapture.py")

## CircleCapture.py
[Top](#circlecapturepy-and-circledirectorpy "Top")<br>
**CircleCapture.py** does the following
- Preview automatically scaled to fit screen with full-resolution coordinate system
- It does this by displaying a controllable inscribed circle as if on a round display ornament.
- Commands and mouse actions allow movement and resizing of the circle
- Command to save performs resizing (480x480) and saving of the selected portion
- Inputs: JPG / PNG / BMP / HEIC / HEIF
- Outputs stored in the same directory as the original input image file:
  - 480x480 image file in same directory as input named <original>_circle.png
  - 480x480 TFT binary formatted file named  <original>_circle.bin
  - metadata text file named <original>_circle.txt

I used ChatGPT using GPT 5.5 to generate the original version of **CircleCapture.py**.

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


You can read about the hardware that uses these *.bin image files here
- https://github.com/Mark-MDO47/SnowGlobe-TFT-Gizmo/blob/master/GO_BIG.md

In order to run CircleCapture, there are some non-standard libraries to install. In the command below, replace **<your installer>** with your installer. It is likely to be either **pip** (standard Python package manager) or **conda** (Anaconda/Conda).<br>
```
<your installer> install pillow pillow-heif
```

More details on installing and/or compiling to a *.exe can be found here
- https://github.com/Mark-MDO47/SnowGlobe-TFT-Gizmo/blob/master/GO_BIG.md

Here is an image of **CircleCapture.py** in action<br>
<img src="https://github.com/Mark-MDO47/SnowGlobe-TFT-Gizmo/blob/master/resources/images/circle_capture_robots.jpg" width="400" alt="Circle Selector window">

