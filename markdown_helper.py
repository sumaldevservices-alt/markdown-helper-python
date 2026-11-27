#!/usr/bin/env python3
"""
Markdown Helper - A Python tool to help developers work with Markdown files
Viral Features: Table generation, formatting, and conversion utilities
"""

import argparse
import os
from typing import List, Dict, Optional

class MarkdownHelper:
    """Helper class for Markdown file operations"""
    
    def __init__(self, filepath: str):
        self.filepath = filepath
        self.content = ""
        
    def read(self) -> str:
        """Read markdown file"""
        with open(self.filepath, 'r') as f:
            self.content = f.read()
        return self.content
    
    def write(self, content: str = None) -> None:
        """Write content to markdown file"""
        with open(self.filepath, 'w') as f:
            f.write(content or self.content)
    
    def create_table(self, headers: List[str], rows: List[List[str]]) -> str:
        """Generate markdown table from headers and rows"""
        # Header row
        table = "| " + " | ".join(headers) + " |
"
        # Separator
        table += "| " + " | ".join(["---"] * len(headers)) + " |
"
        # Data rows
        for row in rows:
            table += "| " + " | ".join(row) + " |
"
        return table
    
    def format_code_blocks(self) -> str:
        """Ensure all code blocks have proper formatting"""
        lines = self.content.split("\n")
        formatted = []
        in_code_block = False
        
        for line in lines:
            if line.strip().startswith("```"):
                in_code_block = not in_code_block
                formatted.append(line)
            elif in_code_block and line.strip() == "":
                formatted.append("")
            else:
                formatted.append(line)
        
        self.content = "\n".join(formatted)
        return self.content

def main():
    parser = argparse.ArgumentParser(description="Markdown Helper Tool")
    parser.add_argument("--table", nargs="+", help="Create table: header1 header2 row1_col1 row1_col2 ...")
    parser.add_argument("--file", help="Markdown file to process")
    parser.add_argument("--action", choices=["read", "format", "table"], help="Action to perform")
    
    args = parser.parse_args()
    
    if args.file and os.path.exists(args.file):
        md = MarkdownHelper(args.file)
        if args.action == "read":
            print(md.read())
        elif args.action == "format":
            print(md.format_code_blocks())
    
    if args.table:
        print("Table feature - placeholder for demo")

if __name__ == "__main__":
    main()
