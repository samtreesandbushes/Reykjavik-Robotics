# Reykjavik Robotics

Reviving discarded toy robots with salvaged parts, simple electronics and
self-exploring software.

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

![A salvaged toy robot turning through 360°](media/blue-robot-spin/robot-blue-360.gif)

## In this repository

| | |
|---|---|
| [`index.html`](index.html) + [`ToyController/`](ToyController/) | **Electronic Ethograms**: a web page that lets an LLM drive a scrap toy through an Arduino (see below) |
| [`media/blue-robot-spin/`](media/blue-robot-spin/) | First turnaround tests: a salvaged toy robot photographed through a full 360° spin, aligned and colour-matched into a loop (GIF, plus an MP4 with music) |
| [`music/`](music/) | An elevator-muzak generator, synthesised entirely in code and timed to one bar per robot spin |
| [`tools/photo-turnaround/`](tools/photo-turnaround/) | Scripts that turn hand-turned photos of a robot into a steady, looping GIF |

### Coming next

A clip-on "backpack" controller (Arduino Uno + Adafruit Motor Shield V2 + MPU-6050
motion sensor) that plugs into a toy's own motors and explores what the robot can
do by itself, using quality-diversity search (MAP-Elites), LLMs and human feedback.

---

## Electronic Ethograms: embodied experiments / No. 001

***Toys gone wild**, and a careful record of what they get up to.*

A single web page that lets an LLM drive a scrap toy through an Arduino and an Adafruit Motor Shield V2. The model chooses short, bounded motor pulses; you watch what the toy actually does and type it in; the model decides what to try next. Everything is logged as an ethogram, a record of the toy's behaviour, that you can export.

It's a small workbench for asking what high-level intelligence does with a very limited body.

No Python, no terminal, no installs beyond the Arduino IDE.

**Try it in your browser:** [samtreesandbushes.github.io/Reykjavik-Robotics](https://samtreesandbushes.github.io/Reykjavik-Robotics/) (Simulation needs nothing; USB control needs Chrome or Edge).

### Files

- `index.html` – the whole app. Open it in **Chrome or Edge** (Firefox cannot use USB).
- `ToyController/ToyController.ino` – the Arduino sketch, uploaded once.

### Try it with no hardware

Double-click `index.html`. Choose Simulation and Scripted demo, then **Take one step**. Nothing is sent anywhere.

### Connect the Arduino (one-time setup)

1. Install the [Arduino IDE](https://www.arduino.cc/en/software).
2. In the IDE: Tools → Manage Libraries → search **Adafruit Motor Shield V2 Library** → Install (accept the dependencies).
3. File → Open → `ToyController/ToyController.ino`. Choose your board and port, click Upload.
4. **Close the Arduino IDE's Serial Monitor** if it is open.
5. In `index.html` (in Chrome or Edge) choose *Arduino + Adafruit Motor Shield V2*, click **Connect**, pick the port in the browser popup, and wait for `READY` in the log.

Start with one DC motor on M1 and 100–300 ms pulses. Make sure the motor supply suits the motor and the shield (see [Adafruit's guide to powering motors](https://learn.adafruit.com/adafruit-motor-shield-v2-for-arduino/powering-motors)). Keep the power switch within reach.

### Let an LLM decide

Choose **LLM — OpenAI or Claude API**, pick a provider, and paste that provider's API key (changing provider clears the key box). The key stays in the tab's memory and is never saved or exported, so you paste it again each time you open the page. Create a key with a low spending limit. API usage is billed separately from ChatGPT or Claude subscriptions. The page sends the toy profile, task, your observations and the last 40 log entries straight to the provider you chose. Test in Simulation first.

Default models are `gpt-6-luna` (OpenAI) and `claude-haiku-5-5` (Anthropic); you can type another model name. Each decision in the exported log records the provider and model, so you can compare them.

The model has no camera or sensor. It only knows what you type under **What actually happened?**, so leave "Wait for my observation after each action" ticked.

### Safety

- The firmware releases all motors at startup, after every pulse, on STOP and on bad commands. Maximum PWM 150/255, maximum pulse 1000 ms.
- STOP releases drive; it is not a brake.
- Closing the tab, unplugging USB or a browser crash can never extend a pulse beyond 1 second.
- Export JSON before closing the tab; notes are not saved automatically.

### Troubleshooting

- No USB option, or Connect greyed out: use Chrome or Edge.
- Port won't open: close the Arduino Serial Monitor and any other program using the board.
- `ERROR shield not detected`: check the shield's seating, headers and I²C address.
- AI error 401/403/429: check the key, model access, billing and limits. "Could not reach the API" means a network problem or a blocked request.

### Status

Prototype 1. The page's logic has been checked, but USB control, the sketch compilation and live API calls still need testing with a board and a key.

---

## Licence and credits

Code: [MIT](LICENSE) © 2026 Sam Rees. Photos, GIFs and video: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) © 2026 Sam Rees.

The Electronic Ethograms controller was written in collaboration with ChatGPT (OpenAI). The music generator and photo-turnaround scripts were written in collaboration with Claude (Anthropic). Motor control uses the [Adafruit Motor Shield V2 Library](https://github.com/adafruit/Adafruit_Motor_Shield_V2_Library) by Adafruit Industries; USB control uses the browser's Web Serial API.
