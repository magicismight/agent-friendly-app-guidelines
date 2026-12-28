# Examples

## File handoff

You moved the launch meeting from Tuesday to Thursday. Ask the agent to add an agenda. The [example app](event) works on a [local file](planning.json) and has no calendar connection.

From this directory, run the following with Python 3. The first two calls illustrate [progressive discovery](../DISCOVERY.md).

```sh
./event --help
./event agenda --help
./event agenda planning.json --rev 2 --text "Pick a launch date" -o review.json
./event show review.json
```

Compare the plain-text [receipt](../RECEIPTS.md) with the output of `show` in a fresh process. Both should show the new agenda, the Thursday meeting and revision 3. The source points to revision 2 of `planning.json`. Its path is relative to the copy. Keep the files together and leave earlier revisions unchanged.

This example stores events in JSON files. Output is a separate choice. Append `--json` to any of these commands if you want to parse the response in a script. Try `./event show review.json --json` to read the same event.

To hand it back, save a copy of `review.json` as `final.json`. Add `"room": "Room 4"`, set `revision` to `4` and set `source` to `{"file": "review.json", "revision": 3}`. Give the agent the new file. Running `./event show final.json` should reveal the room, agenda and Thursday time.

Try the original edit with `--rev 1`. The app rejects a revision that differs from the selected file. Two edits from revision 2 can each produce a revision 3. Their paths distinguish the copies and their source references identify the common input. A shared calendar would need an atomic revision check at commit time.

Run `python3 -m unittest test_event` from this directory to check the example in temporary folders.

## Object handoff

The [synthetic trace](trace.json) describes a different editor. A person draws an arrow and an agent labels it. The person moves the tip. An agent editing the older revision gets a conflict, reads the new position and changes the color. A retry leaves the revision unchanged. The person restores the previous color and approves an export.

The checker replays this example in memory. It leaves the filesystem unchanged. Run from the repository root with Python 3.10 or later.

```sh
python3 check.py
python3 check.py --self-test
```

The first command checks a sequence of 14 events ending at revision 5. The second checks the same sequence and eight invalid variants. The checker assumes a single target and linear history. It cannot assess interface discovery, alternative branches or the behavior of a running application. For those, use the [interaction tests](../SPEC.md#interaction-tests).
