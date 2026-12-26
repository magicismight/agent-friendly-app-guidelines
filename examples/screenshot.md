# Screenshot annotation

The two workflows below differ in what the recipient can edit.

## File handoff

In [Kiri](https://github.com/magicismight/Kiri), capture a window with **⌃⌘A** and save it as `original.png`. Give the agent the path to that file. The coordinates below assume a 400 × 220 image with a Save button near the right edge. Positions are measured in pixels from the top left, with x increasing to the right and y increasing downwards.

```sh
kiri annotate original.png --marks '[{"type":"rect","rect":[180,86,86,34]},{"type":"arrow","from":[90,155],"to":[180,103],"text":"Save"}]' -o review.png
```

Open `review.png` in Kiri with **Open Image…**, add a note and save a new file. To continue, give the agent that latest file. The previous windows can all be closed.

Each saved PNG is a separate revision. Keep the input and record which file each result came from, especially when comparing alternatives.

| Input | Result | Edit |
| --- | --- | --- |
| `original.png` | `review.png` | Agent marks the button |
| `review.png` | `review annotated.png` | Person adds a note |
| `original.png` | `alternative.png` | Agent suggests a different arrow |

Reopening `original.png` preserves both alternatives. Moving a previously saved arrow requires drawing it again from the input. This example illustrates file handoff and makes no conformance claim about editable shapes.

## Object handoff

The [synthetic trace](trace.json) describes a different editor. A person draws an arrow and an agent labels it. The person moves the tip. An agent editing the older revision gets a conflict, reads the new position and changes the color. A retry leaves the revision unchanged. The person restores the previous color and approves an export.

The checker replays this example in memory. It does not call Kiri or export a file. Run from the repository root with Python 3.10 or later.

```sh
python3 check.py
python3 check.py --self-test
```

The first command checks a sequence of 14 events ending at revision 5. The second checks the same sequence and eight invalid variants. The checker assumes a single target and linear history. It cannot assess interface discovery, alternative branches or the behavior of a running application. For those, use the [interaction tests](../SPEC.md#interaction-tests).
