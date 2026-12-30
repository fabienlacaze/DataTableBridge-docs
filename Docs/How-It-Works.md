# How it works

## The parts

```mermaid
flowchart LR
    subgraph Outside[Outside Unreal]
        S[Your script]
        A[AI assistant]
    end
    subgraph Folder["Saved/DataTableBridge"]
        Q[dt_request.json]
        R[dt_response.json]
    end
    subgraph Editor[Unreal Editor]
        W[DataTableBridge]
        C["Reads the row struct by reflection, edits the rows"]
        O["DataTable assets"]
    end
    S --> Q
    A --> Q
    Q --> W
    W --> C --> O
    W --> R
    R --> S
    R --> A
```

The plugin is an editor module in C++. It uses the functions of the Unreal Editor itself, and adds nothing to your game.

## One request

```mermaid
sequenceDiagram
    participant Y as Script or assistant
    participant F as Saved folder
    participant P as DataTableBridge
    participant E as Unreal Editor
    Y->>F: write dt_request.json
    P->>F: sees the request (checked every 1.5 s)
    P->>F: write dt_ack.json
    P->>E: run the command
    E-->>P: result or error
    P->>F: write dt_response.json
    P->>F: delete the request
    Y->>F: read the answer with the same id
```

## What can happen

```mermaid
flowchart TD
    A[Request] --> B{Valid JSON and known command?}
    B -- no --> X[status: error]
    B -- yes --> D{Arguments and asset found?}
    D -- no --> X
    D -- yes --> E[Command runs]
    E --> F{Success?}
    F -- no --> X
    F -- yes --> G[status: ok]
```

An error never changes the format of the answer: `message` always says what went wrong.

## Commands by family

```mermaid
mindmap
  root((DataTableBridge))
    Tables
      create_datatable
      delete_datatable
      list_datatables
      get_datatable_info
      save_datatable
      duplicate_datatable
    Rows
      list_rows
      get_row
      add_row
      set_row
      delete_row
      rename_row
      duplicate_row
    Fields
      set_field
      get_field
      list_fields
      search_rows
    Import and export
      export_json
      export_csv
      import_json
      import_csv
    Bulk
      bulk_set_field
      clear_all_rows
    Plugin
      get_version
```

## Good to know

- Row values are read and written by reflection: nested structs are JSON objects, arrays are JSON arrays, soft references are path strings.
- Edits stay in memory until `save_datatable`.
