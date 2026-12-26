# One image, two participants

A designer captures a window. An agent highlights a button. The designer notices the arrow points to the wrong control and moves it. The agent gets the revised result.

## File handoff with Kiri

1. Capture with **⌃⌘A** and save the PNG, or call `kiri capture --window ID` for an explicitly chosen window.
2. Inspect that exact PNG. Its top-left pixel is `[0,0]`. Use native pixel dimensions even if the viewer scales the image.
3. Have the agent create a separate annotated PNG. For a 400 × 220 fixture with a Save button at the indicated location, use the following command.

```sh
kiri annotate original.png --marks '[{"type":"rect","rect":[180,86,86,34]},{"type":"arrow","from":[90,155],"to":[180,103],"text":"Save"}]' -o review.png
```

4. The designer can inspect the returned file and keep the source. To revise the arrow, change its coordinates and render a new file from the same original. An existing output path produces an error.

This workflow preserves the original and shares a visual result. The PNG is flat. It does not expose an editable arrow, a revision history or an approval token. A claim of object-level handoff needs additional evidence.

## Object handoff in the reference trace

[The synthetic trace](trace.json) illustrates an editor that does track individual shapes. The person creates an arrow. The agent labels it. The person repositions it. An agent using an old revision receives a conflict, reads again and continues. A repeated request returns the original result. The person then undoes only the last edit. Export to a shared destination requires approval in this example.

Run `python3 check.py examples/trace.json` from the repo root. The trace format is an example for tests. An implementation can produce equivalent observations through another protocol.
