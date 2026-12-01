"""CLI for listing, displaying, and running AISE Practicals 1-10."""

import argparse
import os
import subprocess
import sys

PRACTICALS = [
    ("1", "Practical-01-Intelligent-Agents", "Simple Reflex Vacuum Cleaner Agent"),
    ("2", "Practical-02-BFS-DFS", "Breadth-First Search & Depth-First Search"),
    ("3", "Practical-03-Uniform-Cost-Search", "Uniform Cost Search using heapq"),
    ("4", "Practical-04-Greedy-and-A-Star", "Greedy Best-First Search & A* Search"),
    ("5", "Practical-05-Hill-Climbing", "Hill Climbing (8-Queens Problem)"),
    ("6", "Practical-06-Constraint-Satisfaction", "Constraint Satisfaction (Map Coloring)"),
    ("7", "Practical-07-AI-Requirements-Generator", "AI-Based Requirements Generator"),
    ("8", "Practical-08-AI-Code-Generator-and-Reviewer", "AI Code Generator and Reviewer"),
    ("9", "Practical-09-AI-Testing-and-Bug-Detection", "AI Unit Testing and Bug Detection"),
    ("10", "Practical-10-AI-Software-Engineering-Tool", "Mini Project - Streamlit AI SE Tool"),
]


def find_code_file(folder_name):
    """Locate code.py either in installed package data or in the local repo root."""
    pkg_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(pkg_dir)

    candidates = [
        os.path.join(parent_dir, "aise_practicals_files", folder_name, "code.py"),
        os.path.join(parent_dir, folder_name, "code.py"),
    ]
    for path in candidates:
        if os.path.isfile(path):
            return path
    return None


def resolve_practical(query):
    """Match user query like '1', '01', '3', or folder name to a practical entry."""
    cleaned = query.strip().lower()
    # Allow inputs like '01' -> '1'
    if cleaned.isdigit():
        cleaned = str(int(cleaned))

    for num, folder, title in PRACTICALS:
        if cleaned == num or cleaned == folder.lower() or folder.lower().startswith(f"practical-{cleaned.zfill(2)}"):
            return num, folder, title
    return None


def cmd_list():
    """Print all available practicals."""
    print("Available AISE Practicals:")
    for num, folder, title in PRACTICALS:
        print(f"  {num:>2}. {folder} - {title}")


def cmd_show(target):
    """Print the full code and algorithm comments for the chosen practical."""
    match = resolve_practical(target)
    if not match:
        print(f"Practical '{target}' not found. Run 'aise list' to see valid numbers (1-10).")
        sys.exit(1)

    num, folder, title = match
    code_path = find_code_file(folder)
    if not code_path:
        print(f"Could not locate code.py for {folder}.")
        sys.exit(1)

    with open(code_path, "r", encoding="utf-8") as f:
        print(f.read())


def cmd_run(target):
    """Execute the chosen practical directly."""
    match = resolve_practical(target)
    if not match:
        print(f"Practical '{target}' not found. Run 'aise list' to see valid numbers (1-10).")
        sys.exit(1)

    num, folder, _ = match
    code_path = find_code_file(folder)
    if not code_path:
        print(f"Could not locate code.py for {folder}.")
        sys.exit(1)

    if num == "10":
        subprocess.run([sys.executable, "-m", "streamlit", "run", code_path], check=False)
    else:
        subprocess.run([sys.executable, code_path], check=False)


def main():
    parser = argparse.ArgumentParser(
        prog="aise",
        description="List, view, and run AISE Practicals (1-10) from the terminal.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("list", help="List all 10 practicals")

    show_parser = subparsers.add_parser("show", help="Print code and algorithm for a practical")
    show_parser.add_argument("practical", help="Practical number (1-10) or folder name")

    run_parser = subparsers.add_parser("run", help="Run a practical")
    run_parser.add_argument("practical", help="Practical number (1-10) or folder name")

    args = parser.parse_args()

    if args.command == "list":
        cmd_list()
    elif args.command == "show":
        cmd_show(args.practical)
    elif args.command == "run":
        cmd_run(args.practical)
