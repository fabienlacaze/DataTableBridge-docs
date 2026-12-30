# Protocol

## Files

All the files are in `<YourProject>/Saved/DataTableBridge/`.

| File | Written by | Content |
|---|---|---|
| `dt_request.json` | you | the command to run |
| `dt_ack.json` | plugin | the request was seen |
| `dt_response.json` | plugin | the result |

## Exchange

1. Write the request to a temporary file in the same folder, then rename it `dt_request.json`: it is never read half written.
2. The plugin reads it within 1.5 seconds and writes `dt_ack.json`.
3. The command runs in the editor, on the game thread.
4. The plugin writes `dt_response.json` and deletes the request.
5. Read the answer whose `id` is yours: an older answer can still be there.

Send one request at a time.

## Request

```json
{"id": "1", "command": "create_datatable", "args": {"path": "/Game/Data/DT_Weapons", "row_struct_name": "WeaponRow"}}
```

| Field | Meaning |
|---|---|
| `id` | any text; copied into the answer |
| `command` | name of the command, see the [API reference](Commands.md) |
| `args` | arguments; `{}` when there are none |

## Answer

```json
{"id": "1", "status": "ok", "message": "...", "data": {}}
```

| `status` | Meaning |
|---|---|
| `ok` | done; `data` holds the result, when there is one |
| `error` | failed; `message` says why |

An unknown command answers `error`.
