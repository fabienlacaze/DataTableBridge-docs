# API reference

24 commands. Each request has the same form (see [Protocol](Protocol.md)); only `command` and `args` change.

In the tables, **required** arguments come first. When an argument is optional, its default value is given if it has one.

| Family | Commands |
|---|---|
| [Tables](#tables) | [`create_datatable`](#create_datatable), [`delete_datatable`](#delete_datatable), [`list_datatables`](#list_datatables), [`get_datatable_info`](#get_datatable_info), [`save_datatable`](#save_datatable), [`duplicate_datatable`](#duplicate_datatable) |
| [Rows](#rows) | [`list_rows`](#list_rows), [`get_row`](#get_row), [`add_row`](#add_row), [`set_row`](#set_row), [`delete_row`](#delete_row), [`rename_row`](#rename_row), [`duplicate_row`](#duplicate_row) |
| [Fields](#fields) | [`set_field`](#set_field), [`get_field`](#get_field), [`list_fields`](#list_fields), [`search_rows`](#search_rows) |
| [Import and export](#import-and-export) | [`export_json`](#export_json), [`export_csv`](#export_csv), [`import_json`](#import_json), [`import_csv`](#import_csv) |
| [Bulk](#bulk) | [`bulk_set_field`](#bulk_set_field), [`clear_all_rows`](#clear_all_rows) |
| [Plugin](#plugin) | [`get_version`](#get_version) |

## Good to know

- Row values are read and written by reflection: nested structs are JSON objects, arrays are JSON arrays, soft references are path strings.
- Edits stay in memory until `save_datatable`.

## Tables

### `create_datatable`

Creates a DataTable that uses a row struct.

| Argument | Type | Default | Meaning |
|---|---|---|---|
| `path` | string | **required** | Asset to create |
| `row_struct_name` | string | **required** | Struct name (`WeaponRow` or `FWeaponRow`) or full struct path |

```json
{"id": "1", "command": "create_datatable", "args": {"path": "/Game/Data/DT_Weapons", "row_struct_name": "WeaponRow"}}
```

Answer, in `data`: `path`, `rowStruct`.

### `delete_datatable`

Deletes the asset.

| Argument | Type | Default | Meaning |
|---|---|---|---|
| `path` | string | **required** | DataTable asset, e.g. `/Game/Data/DT_Weapons` |

```json
{"id": "1", "command": "delete_datatable", "args": {"path": "/Game/Data/DT_Weapons"}}
```

Answer: `status` and `message` only.

### `list_datatables`

Lists the DataTables of a folder.

| Argument | Type | Default | Meaning |
|---|---|---|---|
| `folder` | string | `/Game` | Content folder to search |

```json
{"id": "1", "command": "list_datatables", "args": {}}
```

Answer, in `data`: `paths`, `count`.

### `get_datatable_info`

Row struct, number of rows and row names.

| Argument | Type | Default | Meaning |
|---|---|---|---|
| `path` | string | **required** | DataTable asset, e.g. `/Game/Data/DT_Weapons` |

```json
{"id": "1", "command": "get_datatable_info", "args": {"path": "/Game/Data/DT_Weapons"}}
```

Answer, in `data`: `path`, `rowStruct`, `numRows`, `rowNames`.

### `save_datatable`

Writes the asset to the disk.

| Argument | Type | Default | Meaning |
|---|---|---|---|
| `path` | string | **required** | DataTable asset, e.g. `/Game/Data/DT_Weapons` |

```json
{"id": "1", "command": "save_datatable", "args": {"path": "/Game/Data/DT_Weapons"}}
```

Answer: `status` and `message` only.

### `duplicate_datatable`

Copies a DataTable to a new path.

| Argument | Type | Default | Meaning |
|---|---|---|---|
| `source_path` | string | **required** | Asset to copy |
| `dest_path` | string | **required** | Asset to create |

```json
{"id": "1", "command": "duplicate_datatable", "args": {"source_path": "/Game/Data/DT_Weapons", "dest_path": "/Game/Data/DT_Weapons2"}}
```

Answer, in `data`: `path`.

## Rows

### `list_rows`

Names of all the rows.

| Argument | Type | Default | Meaning |
|---|---|---|---|
| `path` | string | **required** | DataTable asset, e.g. `/Game/Data/DT_Weapons` |

```json
{"id": "1", "command": "list_rows", "args": {"path": "/Game/Data/DT_Weapons"}}
```

Answer, in `data`: `rows`, `count`.

### `get_row`

All the values of a row.

| Argument | Type | Default | Meaning |
|---|---|---|---|
| `path` | string | **required** | DataTable asset, e.g. `/Game/Data/DT_Weapons` |
| `row_name` | string | **required** | Name of the row |

```json
{"id": "1", "command": "get_row", "args": {"path": "/Game/Data/DT_Weapons", "row_name": "Sword"}}
```

Answer, in `data`: `rowName`, `values`.

### `add_row`

Adds a row. Fields you leave out keep the default of the struct.

| Argument | Type | Default | Meaning |
|---|---|---|---|
| `path` | string | **required** | DataTable asset, e.g. `/Game/Data/DT_Weapons` |
| `row_name` | string | **required** | Name of the row |
| `values` | object |  | Field name to value; fields you leave out are not changed |

```json
{"id": "1", "command": "add_row", "args": {"path": "/Game/Data/DT_Weapons", "row_name": "Sword", "values": {"Damage": 10.0}}}
```

Answer: `status` and `message` only.

### `set_row`

Changes the given fields of a row and leaves the others alone.

| Argument | Type | Default | Meaning |
|---|---|---|---|
| `values` | object | **required** | Field name to value; fields you leave out are not changed |
| `path` | string | **required** | DataTable asset, e.g. `/Game/Data/DT_Weapons` |
| `row_name` | string | **required** | Name of the row |

```json
{"id": "1", "command": "set_row", "args": {"values": {"Damage": 12.5}, "path": "/Game/Data/DT_Weapons", "row_name": "Sword"}}
```

Answer: `status` and `message` only.

### `delete_row`

Deletes a row.

| Argument | Type | Default | Meaning |
|---|---|---|---|
| `path` | string | **required** | DataTable asset, e.g. `/Game/Data/DT_Weapons` |
| `row_name` | string | **required** | Name of the row |

```json
{"id": "1", "command": "delete_row", "args": {"path": "/Game/Data/DT_Weapons", "row_name": "Sword"}}
```

Answer: `status` and `message` only.

### `rename_row`

Renames a row.

| Argument | Type | Default | Meaning |
|---|---|---|---|
| `old_name` | string | **required** | Current name |
| `new_name` | string | **required** | New name |
| `path` | string | **required** | DataTable asset, e.g. `/Game/Data/DT_Weapons` |

```json
{"id": "1", "command": "rename_row", "args": {"old_name": "Sword", "new_name": "LongSword", "path": "/Game/Data/DT_Weapons"}}
```

Answer: `status` and `message` only.

### `duplicate_row`

Copies a row under a new name, with optional changes.

| Argument | Type | Default | Meaning |
|---|---|---|---|
| `source_name` | string | **required** | Row to copy |
| `new_name` | string | **required** | Name of the copy |
| `path` | string | **required** | DataTable asset, e.g. `/Game/Data/DT_Weapons` |
| `values` | object |  | Fields to change in the copy |

```json
{"id": "1", "command": "duplicate_row", "args": {"source_name": "Sword", "new_name": "LongSword", "path": "/Game/Data/DT_Weapons"}}
```

Answer: `status` and `message` only.

## Fields

### `set_field`

Changes one field of one row.

| Argument | Type | Default | Meaning |
|---|---|---|---|
| `value` | any | **required** | New value, in the JSON form of the field (number, string, object, array) |
| `path` | string | **required** | DataTable asset, e.g. `/Game/Data/DT_Weapons` |
| `row_name` | string | **required** | Name of the row |
| `field` | string | **required** | Name of the property in the row struct |

```json
{"id": "1", "command": "set_field", "args": {"value": 1.0, "path": "/Game/Data/DT_Weapons", "row_name": "Sword", "field": "Damage"}}
```

Answer: `status` and `message` only.

### `get_field`

Reads one field of one row.

| Argument | Type | Default | Meaning |
|---|---|---|---|
| `path` | string | **required** | DataTable asset, e.g. `/Game/Data/DT_Weapons` |
| `row_name` | string | **required** | Name of the row |
| `field` | string | **required** | Name of the property in the row struct |

```json
{"id": "1", "command": "get_field", "args": {"path": "/Game/Data/DT_Weapons", "row_name": "Sword", "field": "Damage"}}
```

Answer, in `data`: `field`, `value`.

### `list_fields`

Name, type and class of each field of the row struct.

| Argument | Type | Default | Meaning |
|---|---|---|---|
| `path` | string | **required** | DataTable asset, e.g. `/Game/Data/DT_Weapons` |

```json
{"id": "1", "command": "list_fields", "args": {"path": "/Game/Data/DT_Weapons"}}
```

Answer, in `data`: `rowStruct`, `fields`. Inside them: `name`, `type`, `class`.

### `search_rows`

Finds the rows whose field equals or contains a text.

| Argument | Type | Default | Meaning |
|---|---|---|---|
| `value` | string | **required** | Text to look for in the exported value |
| `path` | string | **required** | DataTable asset, e.g. `/Game/Data/DT_Weapons` |
| `field` | string | **required** | Name of the property in the row struct |

```json
{"id": "1", "command": "search_rows", "args": {"value": "Sword", "path": "/Game/Data/DT_Weapons", "field": "Name"}}
```

Answer, in `data`: `matches`, `count`. Inside them: `row_name`, `field_value`.

## Import and export

### `export_json`

Writes the table to a JSON file.

| Argument | Type | Default | Meaning |
|---|---|---|---|
| `path` | string | **required** | DataTable asset, e.g. `/Game/Data/DT_Weapons` |
| `output_file` | string | **required** | Full path of the file to write |

```json
{"id": "1", "command": "export_json", "args": {"path": "/Game/Data/DT_Weapons", "output_file": "C:/Temp/table.json"}}
```

Answer, in `data`: `outputFile`, `bytes`.

### `export_csv`

Writes the table to a CSV file.

| Argument | Type | Default | Meaning |
|---|---|---|---|
| `path` | string | **required** | DataTable asset, e.g. `/Game/Data/DT_Weapons` |
| `output_file` | string | **required** | Full path of the file to write |

```json
{"id": "1", "command": "export_csv", "args": {"path": "/Game/Data/DT_Weapons", "output_file": "C:/Temp/table.json"}}
```

Answer, in `data`: `outputFile`, `bytes`.

### `import_json`

Reads rows from a JSON file (same format as the Unreal JSON export). `problems` lists the values that could not be read.

| Argument | Type | Default | Meaning |
|---|---|---|---|
| `path` | string | **required** | DataTable asset, e.g. `/Game/Data/DT_Weapons` |
| `json_file` | string | **required** | Full path of the file to read |
| `merge_mode` | string | `replace` | `replace` empties the table first; `merge` keeps the other rows and overwrites the ones with the same name |

```json
{"id": "1", "command": "import_json", "args": {"path": "/Game/Data/DT_Weapons", "json_file": "C:/Temp/table.json"}}
```

Answer, in `data`: `problems`, `numRows`.

### `import_csv`

Reads rows from a CSV file (same format as the Unreal CSV export). `problems` lists the values that could not be read.

| Argument | Type | Default | Meaning |
|---|---|---|---|
| `path` | string | **required** | DataTable asset, e.g. `/Game/Data/DT_Weapons` |
| `csv_file` | string | **required** | Full path of the file to read |
| `merge_mode` | string | `replace` | `replace` empties the table first; `merge` keeps the other rows and overwrites the ones with the same name |

```json
{"id": "1", "command": "import_csv", "args": {"path": "/Game/Data/DT_Weapons", "csv_file": "C:/Temp/table.csv"}}
```

Answer, in `data`: `problems`, `numRows`.

## Bulk

### `bulk_set_field`

Sets a field on every row, or on the rows that match a filter.

| Argument | Type | Default | Meaning |
|---|---|---|---|
| `value` | any | **required** | New value, in the JSON form of the field (number, string, object, array) |
| `path` | string | **required** | DataTable asset, e.g. `/Game/Data/DT_Weapons` |
| `field` | string | **required** | Name of the property in the row struct |
| `filter` | object |  | Field name to value; a row is changed when all of them are equal. Without it, every row is changed |

```json
{"id": "1", "command": "bulk_set_field", "args": {"value": 1.0, "path": "/Game/Data/DT_Weapons", "field": "Damage", "filter": {"Category": "Melee"}}}
```

Answer, in `data`: `modified`.

### `clear_all_rows`

Deletes every row and keeps the table.

| Argument | Type | Default | Meaning |
|---|---|---|---|
| `path` | string | **required** | DataTable asset, e.g. `/Game/Data/DT_Weapons` |

```json
{"id": "1", "command": "clear_all_rows", "args": {"path": "/Game/Data/DT_Weapons"}}
```

Answer: `status` and `message` only.

## Plugin

### `get_version`

Name, version and number of commands.

No arguments.

```json
{"id": "1", "command": "get_version", "args": {}}
```

Answer, in `data`: `plugin`, `version`, `commands`.
