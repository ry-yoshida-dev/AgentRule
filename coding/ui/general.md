# General UI Rules

## Proposals

- Before implementing a proposed screen change, present a mockup close to the actual screen (an HTML file, for example), and implement only after the user approves it.

## Appearance

- Build the UI to support only one of light mode or dark mode.

## Controls

- Give buttons icons so that they are intuitive. Icon-only buttons must have an accessibility label.
- Draw custom icons with only the marks needed to convey the meaning. Leave out decorative or contextual strokes, such as ground lines or frames, that add nothing to it.
- Use a slider for parameters with a known range, and show the current value next to it.

## States

- Every screen that loads data must handle loading, empty, and error states.

## Verification

- After any screen change, open the changed screen and check it. Report honestly when it could not be verified visually.
