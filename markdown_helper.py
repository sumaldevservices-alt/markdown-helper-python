#!/usr/bin/env python3
"""
Markdown Helper — a tiny, dependency-free toolkit for working with Markdown files.

Features
--------
- Read Markdown files from the CLI
- Format files: trim trailing whitespace and guarantee a final newline
- Generate GitHub-flavoured Markdown tables, from the CLI or the Python API
"""

import argparse
import os
import sys
from typing import List

__version__ = "1.1.0"


class MarkdownHelper:
    """Helper class for Markdown file operations."""

    def __init__(self, filepath: str):
        self.filepath = filepath
        self.content = ""

    def read(self) -> str:
        """Read the Markdown file and return its contents."""
        with open(self.filepath, "r", encoding="utf-8") as f:
            self.content = f.read()
        return self.content

    def write(self, content: str = None) -> None:
        """Write content to the Markdown file (defaults to the current buffer)."""
        with open(self.filepath, "w", encoding="utf-8") as f:
            f.write(content if content is not None else self.content)

    @staticmethod
    def create_table(headers: List[str], rows: List[List[str]]) -> str:
        """Generate a GitHub-flavoured Markdown table from headers and rows."""
        lines = [
            "| " + " | ".join(str(h) for h in headers) + " |",
            "| " + " | ".join(["---"] * len(headers)) + " |",
        ]
        for row in rows:
            cells = list(row) + [""] * max(0, len(headers) - len(row))
            lines.append("| " + " | ".join(str(c) for c in cells[: len(headers)]) + " |")
        return "\n".join(lines)

    def format_code_blocks(self) -> str:
        """Format the buffer: trim trailing whitespace, end with a single newline."""
        lines = self.content.split("\n")
        formatted = [line.rstrip() for line in lines]
        self.content = "\n".join(formatted).rstrip("\n") + "\n"
        return self.content


def main() -> int:
    parser = argparse.ArgumentParser(description="Markdown Helper Tool")
    parser.add_argument("--table", nargs="+", metavar="HEADER",
                        help="Headers for a new Markdown table")
    parser.add_argument("--row", nargs="+", action="append", metavar="CELL", default=None,
                        help="A row for the table; repeat --row for each row")
    parser.add_argument("--file", help="Markdown file to process")
    parser.add_argument("--action", choices=["read", "format"],
                        help="Action to perform on --file")
    parser.add_argument("--write", action="store_true",
                        help="Write the formatted result back to --file")
    args = parser.parse_args()

    if args.file:
        if not os.path.exists(args.file):
            parser.error(f"file not found: {args.file}")
        md = MarkdownHelper(args.file)
        if args.action == "read":
            print(md.read(), end="")
        elif args.action == "format":
            formatted = md.format_code_blocks()
            if args.write:
                md.write(formatted)
                print(f"Formatted {args.file}")
            else:
                print(formatted, end="")
        elif not (args.table or args.row):
            parser.error("--file requires --action read|format")

    if args.table:
        print(MarkdownHelper.create_table(args.table, args.row or []))
    elif args.row:
        parser.error("--row requires --table")

    return 0


if __name__ == "__main__":
    sys.exit(main())
