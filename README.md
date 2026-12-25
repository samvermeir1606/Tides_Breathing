# Tide

**Open the app: https://samvermeir1606.github.io/Tides_Breathing/**

A calm breathing exercise you can follow with your eyes closed: **3 seconds in, 2 seconds hold, 6 seconds out**.
Lie down, press Start, and follow the voice, the tones or the vibrations.
On screen, the sun rises over the sea as you breathe in and sets as you breathe out.

## Put it on your phone

Open the link above on your phone, then:

- **iPhone (Safari):** Share → **Add to Home Screen**.
- **Android (Chrome):** ⋮ menu → **Install app** (or *Add to Home screen*).

After the first visit it also opens without internet.

## How to use it

1. Choose a number of **breaths** or **minutes**, or tap a step of the plan: 5 breaths, 10 breaths, 5 minutes. It remembers your choice.
2. Press **Start** and lie down. You get 10 seconds, and three ticks count you in.
3. Follow the rhythm until you hear "All done".

- **Pausing:** press and hold the button. A short touch does nothing, so your thumb can rest on the screen.
- **Three times a day:** the dots at the top count the sessions you finished today.
- **Minutes** round up to whole breaths, so it always ends on a full breath out (5 minutes is 28 breaths, 5 min 8 s).

## What you hear and feel

| Stage | Voice | Tone | Vibration (Android) |
|---|---|---|---|
| Breathe in, 3 s | "Breathe in" | rises | quick pulses that grow |
| Hold, 2 s | "Hold" | steady and quiet | stillness |
| Breathe out, 6 s | "Breathe out" | falls | slow pulses that fade |
| Finished | "All done" | three chimes | three long buzzes |

The settings button (top right) lets you try each stage, choose the sound (off, tones, or voice and tones),
set the vibration strength, and change how long you get to lie down.

## Good to know

- **iPhones can't vibrate from a web app.** Tide guides you by sound there.
- **Android:** use Chrome. If you feel nothing, check that vibration is on in the phone's settings.
- Keep the app on screen. It asks the phone to stay awake, and pauses if you lock the phone or switch apps.
- Your settings and daily count are saved on your device only. Nothing is sent anywhere.

## For developers

Plain HTML, CSS and JavaScript, with nothing to build or install.

| File | What it is |
|---|---|
| `index.html` | the whole app |
| `sw.js` | makes it work offline |
| `manifest.webmanifest`, `icons/` | name and icon on the home screen |
| `serve.js` | small web server for trying it on a computer |
| `tools/make-shortcut.py`, `shortcut/` | experiment, see below |

- **Try it locally:** run `node serve.js` and open http://localhost:5173.
- **Change the rhythm:** edit `PHASES` (length of each stage) and `TIMES_A_DAY` at the top of the script in `index.html`.
- **Publish a change:** push to `main`. GitHub Pages updates the site within a few minutes.

### Experiment: vibration on iPhone

`tools/make-shortcut.py` builds a "Breathe" shortcut for Apple's Shortcuts app that vibrates in the same rhythm.
iPhones only open signed shortcuts, and `shortcut/Breathe-unsigned.shortcut` **isn't signed yet, so it won't open on an iPhone**.
On a Mac it can be signed with `shortcuts sign -m anyone -i <in> -o <out>`.
