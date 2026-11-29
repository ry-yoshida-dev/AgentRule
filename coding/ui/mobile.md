# Mobile UI Rules

## Controls

- Use platform-standard components and icons (e.g., SF Symbols on iOS) before building custom ones.
- Keep touch targets at least 44 points, and do not depend on hover.

## Layout

- Respect safe areas and the software keyboard.
- Support every targeted device, including iPad when targeted.
- Keep frequent actions within thumb reach, and use sheets for secondary tasks.
- Support Dynamic Type unless the design intentionally does not.

## States

- Handle offline use and interruption by the app moving to the background.
- Request a permission only when its feature is used, and handle refusal.

## Verification

- Build for the simulator and open the changed screen.
