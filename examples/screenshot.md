# Screenshot annotation

The two workflows below differ in what the recipient can edit.

## File handoff

Download [original.png](../site/original.png) into an empty folder. Ask an agent to highlight **Open Image…** in the saved menu. With [Kiri](https://github.com/magicismight/Kiri) the agent can [inspect the action](../DISCOVERY.md) and run this command. The coordinates are measured in pixels from the top left of the 300 × 240 image.

```sh
kiri annotate original.png --marks '[{"type":"rect","rect":[80,90,140,44]}]' -o review.png
```

Choose **Open Image…** in Kiri, open the returned PNG and add the shortcut with the text tool. Save it as a new file. The next agent can use that file without access to the original window or conversation.

| Input | Result | Edit |
| --- | --- | --- |
| [original.png](../site/original.png) | [review.png](../site/review.png) | Agent highlights the command |
| [review.png](../site/review.png) | [noted.png](../site/noted.png) | Person adds ⌘O |

Each PNG is a separate revision. Earlier marks are part of the image. Keep the input if you need to redraw the rectangle or compare alternatives.

## Object handoff

The [synthetic trace](trace.json) describes a different editor. A person draws an arrow and an agent labels it. The person moves the tip. An agent editing the older revision gets a conflict, reads the new position and changes the color. A retry leaves the revision unchanged. The person restores the previous color and approves an export.

The checker replays this example in memory. It does not call Kiri or export a file. Run from the repository root with Python 3.10 or later.

```sh
python3 check.py
python3 check.py --self-test
```

The first command checks a sequence of 14 events ending at revision 5. The second checks the same sequence and eight invalid variants. The checker assumes a single target and linear history. It cannot assess interface discovery, alternative branches or the behavior of a running application. For those, use the [interaction tests](../SPEC.md#interaction-tests).
