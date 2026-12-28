# Product: camera-studio

## Surface & Mode
- Platform: two browser pages on the local machine: Camera app (`app/web`, 127.0.0.1:8728) and Pixel camera panel (`obs/`, 127.0.0.1:8726, also inside an OBS Qt window or a hub iframe).
- Mode: Operate (record a take, stack loops, keep a phone camera on air in OBS).

## Users & Job
- Primary user: one person filming themselves on Linux, with webcams or an Android phone and one or two microphones.
- Core job: see the picture and the mic level, record a clean take or build a loop, and keep the phone camera connected to OBS.
- Day-1 experience: the Camera app says to pick a camera (or record sound only) with Record visible; the panel shows the camera off, with Vertical / Horizontal and a four-step setup wizard for settings.

## Mental Model (<= 4 objects)
1. Stage: live camera preview or the loop timeline ring, with mic level and gain underneath.
2. Camera take: format and layout, camera and microphone pickers, picture adjustments, recent takes, one Record action.
3. Loop station: output picker, free or tempo mode, layers with waveforms, loop volume, one Record a loop action, save and open.
4. Pixel camera panel: turn the camera on or off (vertical or horizontal), rotate/flip/mirror, connection states, sync measure; Settings for phone, camera, microphone and test.

## Real Volume & Constraints (measured 2026-12-28)
- Camera app: 2 tabs, at most 2 cameras and 2 microphones, last 5 takes shown by default (older takes expandable), up to 16 bars per loop, saved loops listed in a dialog.
- Pixel camera panel: 1 phone/camera/mic at a time, 4 first-run wizard steps, 4 settings sections, 3 connection rows.
- Preserved capabilities: every command, shortcut (Space, V, K, P, Enter, Backspace, Delete, 1-9, arrows), dialog, endpoint and CLI verb stays reachable.
- Cut or folded from primary view: advanced settings stay in the Settings dialog (app) or Settings view (panel); takes past 5 fold behind "Show N older takes"; picture adjustments only appear for the cameras in use.

## Surfaces
- Both pages follow the system theme; the app and the panel accept a theme from a framing hub (`{hub: "theme"}`).
- Touch 390 / 448: 44 px targets, inputs 16 px, no fixed control covering content; keyboard: tabs with arrow keys, dialogs close on Escape, pickers open and choose from the keyboard.
