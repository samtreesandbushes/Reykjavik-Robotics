# Motion experiments

Early experiments in measuring the robots' motions from video, made on eight short clips (one per robot). They show methods being tried out, not findings: the clips are 10 fps GIFs filmed without a fixed set-up, so the measurements still need a controlled reshoot.

![Eight robots: original, chronophotograph and optical flow](original-chrono-flow.gif)

## Optical flow

![Optical flow on eight robots](optical-flow.gif)

Dense optical flow estimates, for every pixel, how far and in which direction it moved since the previous frame. The method is Farnebäck's algorithm (Farnebäck, 2003), as implemented in OpenCV.

**Colours:** colour is the direction of movement and brightness is speed. Dark is still, bright is fast. Roughly, red is rightward, yellow-green is up, cyan and blue are left, and purple is down. This is the standard colour coding for optical flow, from the Middlebury benchmark (Baker et al., 2011). The white arrows show the same flow as vectors.

## Chronophotographs

![Chronophotographs of eight robots](chronophotographs.jpg)

Each clip collapsed into one still, with the moving parts from every frame layered over the background and older moments fainter. This follows the chronophotography of Étienne-Jules Marey in the 1880s.

## Limits

The measurements pick up anything that changes on screen, including loose wires, shadows and motion blur, and they depend on camera distance and frame rate. The next step is a controlled reshoot: fixed camera, full frame rate, repeated takes, and comparing the camera measurements against the marks each robot draws with a pen.

## References

- Farnebäck, G. (2003). Two-frame motion estimation based on polynomial expansion. *Scandinavian Conference on Image Analysis (SCIA)*.
- Baker, S., Scharstein, D., Lewis, J. P., Roth, S., Black, M. J. and Szeliski, R. (2011). A database and evaluation methodology for optical flow. *International Journal of Computer Vision* 92.
- Marey, É.-J. (1880s). Chronophotographic motion studies.

Video and robots: Sam Rees. Analysis made with the help of Claude (Anthropic).
