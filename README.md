# Reykjavik Robotics

*Embodied experiments / No. 001*

A single web page that lets an LLM drive a scrap toy through an Arduino and an Adafruit Motor Shield V2. The model chooses short, bounded motor pulses; you watch what the toy actually does and type it in; the model decides what to try next. Everything is logged as fieldnotes you can export.

It's a small workbench for asking what high-level intelligence does with a very limited body. It's part of Reykjavik Robotics and my MSc research on toy robots, LLMs and human feedback.

No Python, no terminal, no installs beyond the Arduino IDE.

**Try it in your browser:** [samtreesandbushes.github.io/toy-fieldnotes](https://samtreesandbushes.github.io/toy-fieldnotes/) (Simulation needs nothing; USB control needs Chrome or Edge).

## Files

- `index.html` – the whole app. Open it in **Chrome or Edge** (Firefox cannot use USB).
- `ToyController/ToyController.ino` – the Arduino sketch, uploaded once.

## Try it with no hardware

Double-click `index.html`. Choose Simulation and Scripted demo, then **Take one step**. Nothing is sent anywhere.

## Connect the Arduino (one-time setup)

1. Install the [Arduino IDE](https://www.arduino.cc/en/software).
2. In the IDE: Tools → Manage Libraries → search **Adafruit Motor Shield V2 Library** → Install (accept the dependencies).
3. File → Open → `ToyController/ToyController.ino`. Choose your board and port, click Upload.
4. **Close the Arduino IDE's Serial Monitor** if it is open.
5. In `index.html` (in Chrome or Edge) choose *Arduino + Adafruit Motor Shield V2*, click **Connect**, pick the port in the browser popup, and wait for `READY` in the log.

Start with one DC motor on M1 and 100–300 ms pulses. Make sure the motor supply suits the motor and the shield (see [Adafruit's guide to powering motors](https://learn.adafruit.com/adafruit-motor-shield-v2-for-arduino/powering-motors)). Keep the power switch within reach.

## Let an LLM decide

Choose **LLM — OpenAI or Claude API**, pick a provider, and paste that provider's API key (changing provider clears the key box). The key stays in the tab's memory and is never saved or exported, so you paste it again each time you open the page. Create a key with a low spending limit. API usage is billed separately from ChatGPT or Claude subscriptions. The page sends the toy profile, task, your observations and the last 40 log entries straight to the provider you chose. Test in Simulation first.

Default models are `gpt-6-luna` (OpenAI) and `claude-haiku-5-5` (Anthropic); you can type another model name. Each decision in the exported log records the provider and model, so you can compare them.

The model has no camera or sensor. It only knows what you type under **What actually happened?**, so leave "Wait for my observation after each action" ticked.

## Safety

- The firmware releases all motors at startup, after every pulse, on STOP and on bad commands. Maximum PWM 150/255, maximum pulse 1000 ms.
- STOP releases drive; it is not a brake.
- Closing the tab, unplugging USB or a browser crash can never extend a pulse beyond 1 second.
- Export JSON before closing the tab; notes are not saved automatically.

## Troubleshooting

- No USB option, or Connect greyed out: use Chrome or Edge.
- Port won't open: close the Arduino Serial Monitor and any other program using the board.
- `ERROR shield not detected`: check the shield's seating, headers and I²C address.
- AI error 401/403/429: check the key, model access, billing and limits. "Could not reach the API" means a network problem or a blocked request.

## Status

Prototype 1. The page's logic has been checked, but USB control, the sketch compilation and live API calls still need testing with a board and a key.

## Licence and credits

[MIT](LICENSE) © 2026 Sam Rees. The code was written in collaboration with ChatGPT (OpenAI). Motor control uses the [Adafruit Motor Shield V2 Library](https://github.com/adafruit/Adafruit_Motor_Shield_V2_Library) by Adafruit Industries; USB control uses the browser's Web Serial API.
