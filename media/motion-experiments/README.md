# Motion experiments

Early experiments in measuring the robots' motions from video, made on eight short clips (one per robot). This work is preliminary and still under development. It shows methods being tried out, not findings: the clips are 10 fps GIFs filmed without a fixed set-up, so the measurements still need a controlled reshoot.

![Eight robots: original, chronophotograph and optical flow](original-chrono-flow.gif)

## Optical flow

![Optical flow on eight robots](optical-flow.gif)

Dense optical flow estimates, for every pixel, how far and in which direction it moved since the previous frame. The method is Farnebäck's algorithm ([Farnebäck, 2003](https://doi.org/10.1007/3-540-45103-X_50)), as implemented in OpenCV.

**Colours:** colour is the direction of movement and brightness is speed. Dark is still, bright is fast. Roughly, red is rightward, yellow-green is up, cyan and blue are left, and purple is down. This is the standard colour coding for optical flow, from the [Middlebury benchmark](https://vision.middlebury.edu/flow/) ([Baker et al., 2011](https://doi.org/10.1007/s11263-010-0390-2)). The white arrows show the same flow as vectors.

## Chronophotographs

![Chronophotographs of eight robots](chronophotographs.jpg)

Each clip collapsed into one still, with the moving parts from every frame layered over the background and older moments fainter. This follows the chronophotography of [Étienne-Jules Marey](https://en.wikipedia.org/wiki/%C3%89tienne-Jules_Marey) in the 1880s.

## Space-time scene

![Eight robot clips in a 3D space-time scene](space-time.gif)

The clips placed in a 3D scene, one box per robot. Each clip is a slice that rises through its box as the clip plays, and the points tracked for the virtual pen are drawn below it as lines, coloured by time (purple at the start, yellow at the end). This is a space-time cube, a standard way of showing movement over time: a robot that stays still leaves straight vertical lines, and one that moves leaves lines that wander. The height is time, not the robots' real third dimension, since each clip is a single camera view. Made with [three.js](https://threejs.org/). [Interactive version](https://samtreesandbushes.github.io/Reykjavik-Robotics/space-time/), where you can pause and orbit around a frozen moment.

## Virtual pen

![Virtual pen paths on black](virtual-pen.jpg)

A flat, camera's-eye trace of each robot's three-dimensional movement. It relates to drawing, but is not a prediction of a drawing: what a robot actually draws depends on where and how a pen is attached. Corner points on the moving parts are picked out ([Shi and Tomasi, 1994](https://doi.org/10.1109/CVPR.1994.323794)) and followed frame by frame with Lucas–Kanade tracking ([Lucas and Kanade, 1981](https://www.ijcai.org/Proceedings/81-2/Papers/017.pdf)), both in OpenCV, and their paths are drawn on black. Yellow, pink, cyan and green are the four points that travelled furthest; grey is the rest. At 10 fps many fast parts lose tracking, so lines are short or broken; the aim is to compare traces like these with the marks each robot draws with a real pen.

## Motion signatures

![Motion signature cards](motion-signatures.png)

The optical flow summed into a few numbers per robot: where it moves (heat map), how much over time, in which directions (rose), and four values (energy, spread, how much the motion lies along one line, and how much it turns). These are candidate behaviour descriptors, the kind of axes a quality-diversity algorithm such as [MAP-Elites](https://arxiv.org/abs/1504.04909) ([Mouret and Clune, 2015](https://arxiv.org/abs/1504.04909)) uses to map distinct behaviours. They are the least reliable part so far: they also pick up wires, shadows and camera set-up.

## Limits

The measurements pick up anything that changes on screen, including loose wires, shadows and motion blur, and they depend on camera distance and frame rate. The next step is a controlled reshoot: fixed camera, full frame rate, repeated takes, and comparing the camera measurements against the marks each robot draws with a pen.

## References

- Farnebäck, G. (2003). [Two-frame motion estimation based on polynomial expansion](https://doi.org/10.1007/3-540-45103-X_50). *Scandinavian Conference on Image Analysis (SCIA)*.
- Baker, S., Scharstein, D., Lewis, J. P., Roth, S., Black, M. J. and Szeliski, R. (2011). [A database and evaluation methodology for optical flow](https://doi.org/10.1007/s11263-010-0390-2). *International Journal of Computer Vision* 92.
- Marey, É.-J. (1880s). Chronophotographic motion studies. [Background on chronophotography](https://en.wikipedia.org/wiki/Chronophotography).
- Lucas, B. D. and Kanade, T. (1981). [An iterative image registration technique with an application to stereo vision](https://www.ijcai.org/Proceedings/81-2/Papers/017.pdf). *IJCAI*.
- Shi, J. and Tomasi, C. (1994). [Good features to track](https://doi.org/10.1109/CVPR.1994.323794). *CVPR*.
- Mouret, J.-B. and Clune, J. (2015). [Illuminating search spaces by mapping elites](https://arxiv.org/abs/1504.04909). arXiv:1504.04909.

Video and robots: Sam Rees. Analysis made with the help of Claude (Anthropic).
