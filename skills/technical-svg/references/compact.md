# Narrow companions for fixed layouts

Preserve the original geometry when a reader needs the full topology. Pair it with a text view that wraps on a phone. The widths here use the bundled 12 px review trigger.

## Shared monitor

Use the [architecture](examples/architecture.svg) at 640 px. Below about 528 px its 13-unit port labels can fall under 12 px. At 360 px even its enlarged labels are under 10 px.

- **Inputs.** The Wooting UwU sends F16–F18 over USB to the Swift login agent. Both the agent and Terminal run `uwu-display.zsh` on the Mac.
- **Control.** The script sends local commands to the Mac output and runs Windows display tasks over SSH via `diy`. BetterDisplay DDC selects the Samsung G80HS input.
- **Video.** Mac output reaches HDMI 1. Windows output reaches HDMI 2.

## Ordered display test

Use the [walk](examples/verify.svg) at 650 px or wider for reliable badge sizing across breakpoints. At 360 px its 21-unit badges display at 8.2 px. The [overview](examples/display-states.svg) explains the rules at that width. Use this table to preserve the order and repetitions. Start at `mac:on`.

| Step | Command | Result |
| ---: | --- | --- |
| 1 | `mac` | `mac:on` |
| 2 | `power` | `mac:off` |
| 3 | `power` | `mac:on` |
| 4 | `power` | `mac:off` |
| 5 | `mac` | `mac:on` |
| 6 | `power` | `mac:off` |
| 7 | `pc` | `pc:on` |
| 8 | `pc` | `pc:on` |
| 9 | `power` | `pc:off` |
| 10 | `power` | `pc:on` |
| 11 | `power` | `pc:off` |
| 12 | `pc` | `pc:on` |
| 13 | `power` | `pc:off` |
| 14 | `mac` | `mac:on` |
| 15 | `pc` | `pc:on` |
| 16 | `mac` | `mac:on` |
