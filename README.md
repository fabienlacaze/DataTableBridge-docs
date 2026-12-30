# DataTable Bridge

**Create, read and edit Unreal DataTables from a script or an AI assistant, while the editor is open.**

```mermaid
flowchart LR
    A[Script or AI assistant] -- "request (JSON file)" --> B[DataTableBridge in the Unreal Editor]
    B --> C[DataTable assets]
    B -- "answer (JSON file)" --> A
```

## What it does

- Create, duplicate, save and delete DataTables from any row struct
- Add, change, rename, duplicate and delete rows
- Read or change one field, or the same field on many rows with a filter
- Import and export JSON and CSV, replacing the table or merging into it
- Find the rows that hold a value

## What you can ask your AI assistant

- *"Add ten swords to DT_Weapons with damage from 10 to 55."*
- *"Raise the price of every Melee weapon to 200."*
- *"Export DT_Items to CSV, then merge my corrected file."*

The plugin does not include an assistant. It works with any tool that can read and write files on your computer, and with your own scripts.

## Example

```python
send("create_datatable", path="/Game/Data/DT_Weapons", row_struct_name="WeaponRow")
send("add_row", path="/Game/Data/DT_Weapons", row_name="Sword", values={"Damage": 10.0, "Name": "Iron Sword"})
send("save_datatable", path="/Game/Data/DT_Weapons")
```

`send` is a function of 25 lines, given in [Getting started](Docs/Getting-Started.md).

## Documentation

| Page | Content |
|---|---|
| [Getting started](Docs/Getting-Started.md) | install, first request, Python client, use with an AI assistant |
| [API reference](Docs/Commands.md) | the 24 commands, with their arguments, answers and an example |
| [How it works](Docs/How-It-Works.md) | diagrams: parts, exchange, errors |
| [Protocol](Docs/Protocol.md) | files, request and answer formats |
| [Troubleshooting](Docs/Troubleshooting.md) | common problems and questions |

## Requirements

Unreal Engine 5.7, Windows 64-bit. Editor only: nothing is added to a packaged game. No network port is opened. Works without any other plugin.

## Support

Questions and problems: [open an issue](https://github.com/fabienlacaze/DataTableBridge-docs/issues).

This repository holds the documentation only. The plugin itself is distributed on Fab, under the Fab Standard License (release in preparation).
