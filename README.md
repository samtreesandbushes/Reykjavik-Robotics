# Reykjavik Robotics

Reviving discarded toy robots with salvaged parts, simple electronics and
self-exploring software.

<img src="media/robot-motions/eyestalk-crawler.gif" width="100%" alt="A scrap toy robot running its motion">

The work has three distinct strands:

- **Origins.** The ideas developed over around ten years of teaching and research
  time in an academic post at the Iceland University of the Arts, building drawing
  machines from scrap toy robots with students.
- **Reykjavik Robotics (2026–27).** An independent research project supported by
  Tækniþróunarsjóður (the Technology Development Fund), administered by RANNÍS,
  the Icelandic Centre for Research, in collaboration with SORPA, the waste
  management company for the Reykjavík capital area. It is separate from the
  Iceland University of the Arts and is not run or administered by it.
- **MSc dissertation.** My dissertation for the MSc in Data Science, Technology and
  Innovation at the University of Edinburgh (following a BA in Interactive Arts)
  will build on this work, focusing on toy robots, LLMs and human feedback.

<img src="origins/elin-edda-drawing-robot-1.jpg" width="48%"> <img src="origins/elin-edda-drawing-robot-3.jpg" width="48%">

*A drawing robot made from a scrap toy by student Elin Edda. More drawing machines and videos made with students are in [`origins/`](origins).*

<img src="media/robot-motions/robot-motions.gif" width="65%" alt="Scrap toy robots, each running its motion: 48 short clips"> <img src="media/blue-robot-spin/robot-blue-360.gif" width="31%" alt="A salvaged toy robot turning through 360°">

**Early experiments in measuring motion from video.** Optical flow (colour is direction, brightness is speed) and chronophotographs of eight robots. Methods, references and limits are in [`media/motion-experiments/`](media/motion-experiments/).

<img src="media/motion-experiments/optical-flow.gif" width="100%" alt="Optical flow on eight robots">

<img src="media/motion-experiments/chronophotographs.jpg" width="100%" alt="Chronophotographs of eight robots">

## In this repository

| | |
|---|---|
| [`media/motion-experiments/`](media/motion-experiments/) | Early experiments in measuring motion from video: optical flow and chronophotographs, with methods and references |
| [`media/robot-motions/`](media/robot-motions/) | A contact sheet of 48 short clips of scrap toy robots, each running its motion, and a larger clip of one of them |
| [`media/blue-robot-spin/`](media/blue-robot-spin/) | First turnaround tests: a salvaged toy robot photographed through a full 360° spin, aligned and colour-matched into a loop (GIF, plus an MP4 with music) |
| [`media/example-robotic-motions/`](media/example-robotic-motions/) | Six scrap toy robots, each running one motion: GIFs and stills from the [Example Robotic Motions](https://vimeo.com/1134643804) video |
| [`music/`](music/) | An elevator-muzak generator, synthesised entirely in code and timed to one bar per robot spin |
| [`tools/photo-turnaround/`](tools/photo-turnaround/) | Scripts that turn hand-turned photos of a robot into a steady, looping GIF |

---

## Licence and credits

Code: [MIT](LICENSE) © 2026 Sam Rees. Photos, GIFs and video: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) © 2026 Sam Rees.

The music generator and photo-turnaround scripts were written in collaboration with Claude (Anthropic).
