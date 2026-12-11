# Reykjavik Robotics

Reviving discarded toy robots with salvaged parts, simple electronics and
self-exploring software.

<img src="media/robot-motions/eyestalk-crawler-flow.gif" width="100%" alt="A scrap toy robot running its motion, shown as the original clip and as optical flow">

<img src="media/robot-motions/robot-motions.gif" width="65%" alt="Scrap toy robots, each running its motion: 48 short clips"> <img src="media/blue-robot-spin/robot-blue-360.gif" width="31%" alt="A salvaged toy robot turning through 360°">

**Early experiments in measuring motion from video (preliminary, still under development).** Eight robots, each shown as the original clip, a chronophotograph and optical flow (colour is direction, brightness is speed; white arrows show the same flow as vectors). Methods, references and limits are in [`media/motion-experiments/`](media/motion-experiments/).

<img src="media/motion-experiments/original-chrono-flow.gif" width="100%" alt="Eight robots, each as original clip, chronophotograph and optical flow">

*Space-time:* the same clips in a 3D scene. Each clip rises as a slice through time and leaves its tracked paths behind (purple at the start, yellow at the end). The height is time, not the robots' real third dimension. [Try the interactive version](https://samtreesandbushes.github.io/Reykjavik-Robotics/space-time/): pause and drag to look around a frozen moment.

<a href="https://samtreesandbushes.github.io/Reykjavik-Robotics/space-time/"><img src="media/motion-experiments/space-time.gif" width="100%" alt="Eight robot clips in a 3D scene, each rising as a slice through time and leaving coloured tracked paths below it"></a>

*Virtual pen:* points on the moving parts tracked frame by frame and drawn as lines, a flat, camera's-eye trace of each robot's movement. It relates to drawing, but what a robot actually draws depends on where and how a pen is attached.

<img src="media/motion-experiments/virtual-pen.jpg" width="100%" alt="Tracked paths of moving parts for eight robots, drawn on black">

*Motion signatures:* the optical flow summed into a few candidate behaviour descriptors per robot.

<img src="media/motion-experiments/motion-signatures.png" width="100%" alt="Motion signature cards for eight robots">

## In this repository

| | |
|---|---|
| [`space-time/`](space-time/) | The interactive space-time scene, [live on GitHub Pages](https://samtreesandbushes.github.io/Reykjavik-Robotics/space-time/) |
| [`media/motion-experiments/`](media/motion-experiments/) | Early experiments in measuring motion from video (preliminary): optical flow, chronophotographs, a space-time scene, virtual pen and motion signatures, with methods and references |
| [`media/robot-motions/`](media/robot-motions/) | A contact sheet of 48 short clips of scrap toy robots, each running its motion, and a larger clip of one of them |
| [`media/blue-robot-spin/`](media/blue-robot-spin/) | First turnaround tests: a salvaged toy robot photographed through a full 360° spin, aligned and colour-matched into a loop (GIF, plus an MP4 with music) |
| [`media/example-robotic-motions/`](media/example-robotic-motions/) | Six scrap toy robots, each running one motion: GIFs and stills from the [Example Robotic Motions](https://vimeo.com/1134643804) video |
| [`line-breaks/`](line-breaks/) | Line Breaks, a drawing-machine workshop at Aalto University (October 2026): robot loops, drawings and machines, [live on GitHub Pages](https://samtreesandbushes.github.io/Reykjavik-Robotics/line-breaks/) |
| [`music/`](music/) | An elevator-muzak generator, synthesised entirely in code and timed to one bar per robot spin |
| [`tools/photo-turnaround/`](tools/photo-turnaround/) | Scripts that turn hand-turned photos of a robot into a steady, looping GIF |

---

## Line Breaks: Dancing Robots, Drawing Machines

<a href="https://samtreesandbushes.github.io/Reykjavik-Robotics/line-breaks/"><img src="line-breaks/wall.gif" width="60%" alt="Nine drawing machines made from toy robots, all running at once"></a>

A workshop at Aalto University, Finland, 12 to 16 October 2026, taught by Samuel Rees and Tarja Nieminen with workshop master Janne Ojala. Eleven students turned thrift-store toy robots into drawing machines. [See them all running](https://samtreesandbushes.github.io/Reykjavik-Robotics/line-breaks/): hover over a robot to set it going, or run them all at once. Files are in [`line-breaks/`](line-breaks/).

---

<img src="origins/elin-edda-drawing-robot-1.jpg" width="48%"> <img src="origins/elin-edda-drawing-robot-3.jpg" width="48%">

*A drawing robot made from a scrap toy by student Elin Edda. More drawing machines and videos made with students are in [`origins/`](origins).*

## More on request

This repository shows a selection of the project. Most of the research and development work is kept in a private repository. Access and further details are available on request.

## Support

Supported by Tækniþróunarsjóður (the Technology Development Fund), administered by
RANNÍS, the Icelandic Centre for Research, in collaboration with SORPA.

## Licence and credits

Code (the scripts and web pages): [MIT](LICENSE) © 2026 Sam.T.Rees, free to use, change and share for any purpose.

Media and results: the photos, GIFs, video, the space-time scene's images and data, and the motion analyses are © 2026 Sam.T.Rees, all rights reserved. They are shown here to document the project; please ask before reusing them.

The drawing robot shown above is by student Elin Edda. Robots and drawing machines made by students, including those in [`origins/`](origins) and [`line-breaks/`](line-breaks/), are their makers' own work and remain theirs.

The music generator and photo-turnaround scripts were written in collaboration with Claude (Anthropic).
