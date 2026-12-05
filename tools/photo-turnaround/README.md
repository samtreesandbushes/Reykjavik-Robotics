# Photo turnaround → stabilised GIF

Turns a set of hand-turned photos of a toy robot (on a plain coloured backdrop)
into a steady, looping turnaround animation.

1. `01_segment.py RAW_DIR WORK_DIR` – finds the robot in each photo by separating
   it from the backdrop colour; writes masks and `stats.json`.
2. `02_align_and_animate.py RAW_DIR WORK_DIR OUT_DIR` – lines the frames up and renders the GIF:
   - **left–right:** pinned to the centre of the robot's main body block (the thickest
     part of the silhouette), so the wings can swing without the robot jumping about
   - **height:** pinned to the robot's feet, so it sits on a fixed floor line
   - **colour:** evens out brightness and white balance per frame using two reference
     points (backdrop + white plastic)
   - **backdrop:** reduces the lighting gradient and smooths the backdrop texture,
     without replacing any pixels of the robot
3. `contact_sheet.py DIR OUT.jpg` – quick overview of a folder of photos.

The frame numbers (IMG_2903–2916 for the 360° spin) and backdrop thresholds are
set for the December 2026 blue-backdrop shoot; adjust them for new photo sets.
Requires Python 3, numpy, scipy, OpenCV and Pillow. A better-quality GIF palette
can be made from the PNG frames with ffmpeg (`palettegen` / `paletteuse`).

Written with Claude (Anthropic).
