# Examples

## File handoff

You moved the launch meeting from Tuesday to Thursday. Ask the agent to add an agenda. The [example app](event) works on a [local file](planning.json) and has no calendar connection.

From this directory, run the following with Python 3. The first two calls illustrate [progressive discovery](../DISCOVERY.md).

```sh
./event --help --json
./event agenda --help --json
./event agenda planning.json --rev 2 --text "Pick a launch date" -o review.json
./event show review.json
```

The new file has the agenda, revision 3 and your Thursday time. Open it in a text editor, add `"room": "Room 4"` and change the revision to 4. Save a new copy as `final.json` and pass it back to the agent. Running `./event show final.json` should reveal both changes.

Try the edit on `planning.json` with `--rev 1`. The example rejects stale requests. Keeping each copy lets either participant return to an earlier version. The file check illustrates the principle on a local snapshot. Concurrent edits to a shared service require an atomic check at commit time.

## Object handoff

The [synthetic trace](trace.json) describes a different editor. A person draws an arrow and an agent labels it. The person moves the tip. An agent editing the older revision gets a conflict, reads the new position and changes the color. A retry leaves the revision unchanged. The person restores the previous color and approves an export.

The checker replays this example in memory. It leaves the filesystem unchanged. Run from the repository root with Python 3.10 or later.

```sh
python3 check.py
python3 check.py --self-test
```

The first command checks a sequence of 14 events ending at revision 5. The second checks the same sequence and eight invalid variants. The checker assumes a single target and linear history. It cannot assess interface discovery, alternative branches or the behavior of a running application. For those, use the [interaction tests](../SPEC.md#interaction-tests).
