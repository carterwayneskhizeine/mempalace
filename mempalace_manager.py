#!/usr/bin/env python3
"""MemPalace Manager - interactive menu for managing your memory palace."""

import os
import sys
import subprocess

PYTHON = r"C:\Users\gotmo\.conda\envs\mempalace\python.exe"


def run(args):
    """Run a mempalace CLI command. args is a list of strings."""
    print(f"\n  > mempalace {' '.join(args)}\n")
    result = subprocess.run(
        [PYTHON, "-m", "mempalace.cli"] + args,
        encoding="utf-8",
        errors="replace",
    )
    return result.returncode


def run_python(code):
    """Run a Python one-liner."""
    print()
    result = subprocess.run(
        [PYTHON, "-c", code],
        encoding="utf-8",
        errors="replace",
    )
    return result.returncode


def prompt(label, default=""):
    """Prompt for input with a label."""
    if default:
        val = input(f"  {label} [{default}]: ").strip()
        return val if val else default
    return input(f"  {label}: ").strip()


def confirm(msg):
    """Require YES to confirm."""
    return input(f"  {msg} (type YES to confirm): ").strip() == "YES"


def pause():
    input("\n  Press Enter to continue...")


def menu_status():
    os.system("cls" if os.name == "nt" else "clear")
    print("=" * 60)
    print("  MemPalace Status")
    print("=" * 60)
    run(["status"])
    pause()


def menu_search():
    os.system("cls" if os.name == "nt" else "clear")
    print("=" * 60)
    print("  Search Memories")
    print("=" * 60)
    query = prompt("Search query")
    if not query:
        print("  No query entered")
        pause()
        return

    print("\n  Scope:")
    print("  [1] All")
    print("  [2] Filter by wing")
    print("  [3] Filter by room")
    scope = prompt("Choose", "1")

    wing = ""
    room = ""
    if scope == "2":
        wing = prompt("Wing name")
    elif scope == "3":
        room = prompt("Room name")

    limit = prompt("Number of results", "5")

    args = ["search", query, "--results", limit]
    if wing:
        args += ["--wing", wing]
    if room:
        args += ["--room", room]
    run(args)
    pause()


def menu_list_wings():
    os.system("cls" if os.name == "nt" else "clear")
    print("=" * 60)
    print("  All Wings")
    print("=" * 60)
    run(["status"])
    pause()


def menu_list_rooms():
    os.system("cls" if os.name == "nt" else "clear")
    print("=" * 60)
    print("  List Rooms")
    print("=" * 60)
    wing = prompt("Wing name (leave empty to list all)")

    if wing:
        run_python(
            f"from mempalace.backends.chroma import ChromaBackend; "
            f"from mempalace.config import MempalaceConfig; "
            f"b=ChromaBackend(); "
            f"col=b.get_collection(MempalaceConfig().palace_path,'mempalace_drawers'); "
            f"metas=col.get(where={{'wing':'{wing}'}},include=['metadatas']).get('metadatas',[]); "
            f"rooms={{}}; "
            f"[rooms.update({{m.get('room','?'): rooms.get(m.get('room','?'),0)+1}}) for m in metas]; "
            f"print(f'\\n  Wing: {wing}\\n'); "
            f"[print(f'    {r:30s} {c} drawers') for r,c in sorted(rooms.items(), key=lambda x:-x[1])]; "
            f"print(f'\\n  Total: {{sum(rooms.values())}} drawers in {{len(rooms)}} rooms') "
            f"if rooms else print('  No drawers found')"
        )
    else:
        run(["status"])
    pause()


def menu_drop_wing():
    os.system("cls" if os.name == "nt" else "clear")
    print("=" * 60)
    print("  Delete Wing")
    print("=" * 60)
    run(["status"])
    print("\n  WARNING: This cannot be undone!\n")
    wing = prompt("Wing name to delete")
    if not wing:
        print("  No wing name entered")
        pause()
        return
    if not confirm(f"Delete ALL memories in wing [{wing}]?"):
        print("  Cancelled")
        pause()
        return
    print("\n  Deleting...")
    run_python(
        f"from mempalace.backends.chroma import ChromaBackend; "
        f"from mempalace.config import MempalaceConfig; "
        f"b=ChromaBackend(); "
        f"col=b.get_collection(MempalaceConfig().palace_path,'mempalace_drawers'); "
        f"ids=col.get(where={{'wing':'{wing}'}},include=[]).get('ids',[]); "
        f"col.delete(ids=ids) if ids else None; "
        f"print(f'Deleted {{len(ids)}} drawers from wing {wing}') "
        f"if ids else print('No drawers found for wing {wing}')"
    )
    pause()


def menu_drop_room():
    os.system("cls" if os.name == "nt" else "clear")
    print("=" * 60)
    print("  Delete Room")
    print("=" * 60)
    run(["status"])
    wing = prompt("Wing name")
    if not wing:
        print("  No wing name entered")
        pause()
        return

    print()
    run_python(
        f"from mempalace.backends.chroma import ChromaBackend; "
        f"from mempalace.config import MempalaceConfig; "
        f"b=ChromaBackend(); "
        f"col=b.get_collection(MempalaceConfig().palace_path,'mempalace_drawers'); "
        f"metas=col.get(where={{'wing':'{wing}'}},include=['metadatas']).get('metadatas',[]); "
        f"rooms={{}}; "
        f"[rooms.update({{m.get('room','?'): rooms.get(m.get('room','?'),0)+1}}) for m in metas]; "
        f"[print(f'    {{r:30s}} {{c}} drawers') for r,c in sorted(rooms.items(), key=lambda x:-x[1])]; "
        f"print(f'  (Total: {{sum(rooms.values())}} drawers)') "
        f"if rooms else print('  No drawers found')"
    )

    room = prompt("Room name to delete")
    if not room:
        print("  No room name entered")
        pause()
        return
    if not confirm(f"Delete ALL memories in [{wing}/{room}]?"):
        print("  Cancelled")
        pause()
        return
    print("\n  Deleting...")
    run_python(
        f"from mempalace.backends.chroma import ChromaBackend; "
        f"from mempalace.config import MempalaceConfig; "
        f"b=ChromaBackend(); "
        f"col=b.get_collection(MempalaceConfig().palace_path,'mempalace_drawers'); "
        f"ids=col.get(where={{'$and':[{{'wing':'{wing}'}},{{'room':'{room}'}}]}},include=[]).get('ids',[]); "
        f"col.delete(ids=ids) if ids else None; "
        f"print(f'Deleted {{len(ids)}} drawers from {wing}/{room}') "
        f"if ids else print('No drawers found for {wing}/{room}')"
    )
    pause()


def menu_drop_drawer():
    os.system("cls" if os.name == "nt" else "clear")
    print("=" * 60)
    print("  Delete Single Drawer")
    print("=" * 60)
    wing = prompt("Wing name")
    if not wing:
        print("  No wing name entered")
        pause()
        return

    room = prompt("Room name (leave empty to list all in wing)")

    where_clause = f"{{'wing':'{wing}'}}" if not room else (
        f"{{'$and':[{{'wing':'{wing}'}},{{'room':'{room}'}}]}}"
    )

    print("\n  Querying...")
    run_python(
        f"from mempalace.backends.chroma import ChromaBackend; "
        f"from mempalace.config import MempalaceConfig; "
        f"b=ChromaBackend(); "
        f"col=b.get_collection(MempalaceConfig().palace_path,'mempalace_drawers'); "
        f"result=col.get(where={where_clause},include=['documents','metadatas'],limit=50); "
        f"[(print(f'  [{{i+1}}] ID: {{result[\"ids\"][i]}}'),"
        f"print(f'      Room: {{result[\"metadatas\"][i].get(\"room\",\"?\")}}'),"
        f"print(f'      Source: {{result[\"metadatas\"][i].get(\"source_file\",\"\")}}'),"
        f"print(f'      Preview: {{(result[\"documents\"][i] or \"\")[:120].replace(chr(10),\" \")}}'),"
        f"print()) "
        f"for i in range(len(result['ids']))]; "
        f"print(f'  Showing {{len(result[\"ids\"])}} drawers (max 50)') "
        f"if result['ids'] else print('  No drawers found')"
    )

    print("  Copy an ID from above to delete it\n")
    drawer_id = prompt("Drawer ID to delete")
    if not drawer_id:
        print("  No ID entered")
        pause()
        return
    if not confirm("Delete this drawer?"):
        print("  Cancelled")
        pause()
        return
    print("\n  Deleting...")
    run_python(
        f"from mempalace.backends.chroma import ChromaBackend; "
        f"from mempalace.config import MempalaceConfig; "
        f"b=ChromaBackend(); "
        f"col=b.get_collection(MempalaceConfig().palace_path,'mempalace_drawers'); "
        f"col.delete(ids=['{drawer_id}']); "
        f"print(f'Deleted drawer: {drawer_id}')"
    )
    pause()


def menu_init():
    os.system("cls" if os.name == "nt" else "clear")
    print("=" * 60)
    print("  Init / Rescan Directory")
    print("=" * 60)
    print("\n  Common path: D:\\Doc\\link_md\n")
    directory = prompt("Directory path")
    if not directory:
        print("  No path entered")
        pause()
        return

    print("\n  Use LLM assistance? (requires Ollama etc.)")
    print("  [1] No LLM (recommended, faster)")
    print("  [2] Use LLM")
    opt = prompt("Choose", "1")

    if opt == "1":
        run(["init", directory, "--yes", "--no-llm", "--auto-mine"])
    else:
        run(["init", directory, "--yes", "--auto-mine"])
    pause()


def menu_mine():
    os.system("cls" if os.name == "nt" else "clear")
    print("=" * 60)
    print("  Mine / Update Memories")
    print("=" * 60)
    print("\n  Common path: D:\\Doc\\link_md\n")
    directory = prompt("Directory path")
    if not directory:
        print("  No path entered")
        pause()
        return

    print("\n  Dry run first?")
    print("  [1] Mine now")
    print("  [2] Dry run (preview only)")
    opt = prompt("Choose", "1")

    if opt == "1":
        run(["mine", directory])
    else:
        run(["mine", directory, "--dry-run"])
    pause()


MENU_ITEMS = [
    ("1", "Status", menu_status),
    ("2", "Search memories", menu_search),
    ("3", "List all wings", menu_list_wings),
    ("4", "List rooms in a wing", menu_list_rooms),
    ("5", "Delete an entire wing", menu_drop_wing),
    ("6", "Delete a room from a wing", menu_drop_room),
    ("7", "Delete a single drawer", menu_drop_drawer),
    ("8", "Init / rescan directory", menu_init),
    ("9", "Mine / update memories", menu_mine),
]


def main():
    dispatch = {item[0]: item[2] for item in MENU_ITEMS}

    while True:
        os.system("cls" if os.name == "nt" else "clear")
        print("=" * 60)
        print("  MemPalace Manager")
        print("=" * 60)
        print()
        for key, label, _ in MENU_ITEMS:
            print(f"  [{key}] {label}")
        print("  [0] Exit")
        print()

        choice = input("  Choose [0-9]: ").strip()
        if choice == "0":
            break
        if choice in dispatch:
            try:
                dispatch[choice]()
            except KeyboardInterrupt:
                print("\n  Interrupted")
                pause()
            except Exception as e:
                print(f"\n  Error: {e}")
                pause()
        else:
            pause()


if __name__ == "__main__":
    main()
