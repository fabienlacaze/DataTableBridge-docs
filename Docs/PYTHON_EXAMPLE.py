import json, os, time, uuid

SAVED = r"C:/Path/To/YourProject/Saved/DataTableBridge"   # change this to your project

def send(command, timeout=60, **args):
    """Write a request, wait for the plugin's answer, return its data."""
    request, answer = (os.path.join(SAVED, "dt_%s.json" % n) for n in ("request", "response"))
    rid = uuid.uuid4().hex
    with open(request + ".tmp", "w", encoding="utf-8") as f:
        json.dump({"id": rid, "command": command, "args": args}, f)
    os.replace(request + ".tmp", request)
    end = time.time() + timeout
    while time.time() < end:
        time.sleep(0.2)
        try:
            with open(answer, encoding="utf-8-sig") as f:
                r = json.load(f)
        except (OSError, ValueError):
            continue
        if r.get("id") == rid:
            if r.get("status") != "ok":
                raise RuntimeError(r.get("message"))
            return r.get("data")
    raise TimeoutError("No answer: is the editor open with the plugin enabled?")


if __name__ == "__main__":
    send("create_datatable", path="/Game/Data/DT_Weapons", row_struct_name="WeaponRow")
    send("add_row", path="/Game/Data/DT_Weapons", row_name="Sword", values={"Damage": 10.0, "Name": "Iron Sword"})
    send("save_datatable", path="/Game/Data/DT_Weapons")
