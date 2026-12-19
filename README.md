<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=6,14,20,24,30&height=210&section=header&text=Markdown%20Helper&fontSize=62&fontColor=ffffff&fontAlignY=36&desc=tables%20%C2%B7%20formatting%20%C2%B7%20CLI%20%C2%B7%20zero%20dependencies&descAlignY=58&descAlign=50&animation=twinkling" width="100%" alt="Markdown Helper banner" />

<a href="https://github.com/sumaldevservices-alt/markdown-helper-python">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=22&duration=2800&pause=1000&color=3B82F6&center=true&vCenter=true&width=680&lines=Markdown+tables+in+one+command;Format+files+without+a+config+file;Zero+dependencies+%E2%80%94+stdlib+only;Works+with+Python+3.8%2B" alt="Typing SVG" />
</a>

<br/>

[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Dependencies](https://img.shields.io/badge/Dependencies-None-brightgreen?style=for-the-badge)](.)
[![CLI](https://img.shields.io/badge/Interface-CLI-8B5CF6?style=for-the-badge&logo=gnometerminal&logoColor=white)](.)
[![License](https://img.shields.io/badge/License-MIT-F5A623?style=for-the-badge&logo=open-source-initiative&logoColor=white)](LICENSE)

<img src="https://img.shields.io/github/stars/sumaldevservices-alt/markdown-helper-python?style=for-the-badge&logo=github&color=FFD700&labelColor=1a1a2e" alt="Stars" />
<img src="https://img.shields.io/github/forks/sumaldevservices-alt/markdown-helper-python?style=for-the-badge&logo=git&color=00D2FF&labelColor=1a1a2e" alt="Forks" />
<img src="https://img.shields.io/github/issues/sumaldevservices-alt/markdown-helper-python?style=for-the-badge&logo=github&color=ff4d6d&labelColor=1a1a2e" alt="Issues" />

<p><b>A tiny, dependency-free Python toolkit for developers who are tired of hand-writing Markdown tables and trimming stray whitespace.</b></p>

</div>

<img src="https://user-images.githubusercontent.com/74038190/212284100-561aa473-3905-4a80-b561-0d28506553ee.gif" width="100%" height="2" alt="Divider" />

## ✨ Features

| Feature | What it does |
| :--- | :--- |
| 📋 **Table generator** | Turns headers + rows into a clean, GitHub-flavoured Markdown table. |
| 🧹 **Format action** | Trims trailing whitespace from every line and guarantees a final newline. |
| 📖 **Read / preview** | Prints a Markdown file straight from the CLI. |
| 🐍 **Python API** | Import `MarkdownHelper` and call `create_table`, `read`, `write` or `format_code_blocks`. |
| 📦 **Zero dependencies** | Only the Python standard library — works on Python 3.8+. |
| 🧪 **Predictable exit codes** | Exits `0` on success and `2` on bad arguments, so it is CI-friendly. |

---

## ⚡ Quick Start

```bash
git clone https://github.com/sumaldevservices-alt/markdown-helper-python.git
cd markdown-helper-python
python3 markdown_helper.py --help
```

No virtual environment or `pip install` needed — it is a single standard-library script.

---

## 💻 Usage

### Create a table

```bash
python3 markdown_helper.py --table Name Age City \
  --row Alice 25 NYC \
  --row Bob 30 LA
```

Output:

```markdown
| Name | Age | City |
| --- | --- | --- |
| Alice | 25 | NYC |
| Bob | 30 | LA |
```

### Format a Markdown file

```bash
# Preview the formatted result in the terminal
python3 markdown_helper.py --file README.md --action format

# Write the formatted result back to the file
python3 markdown_helper.py --file README.md --action format --write
```

### Read a Markdown file

```bash
python3 markdown_helper.py --file README.md --action read
```

---

## 🐍 Python API

```python
from markdown_helper import MarkdownHelper

# Build a table in memory
table = MarkdownHelper.create_table(
    headers=["Service", "Status"],
    rows=[["API", "✅ up"], ["Webhook", "✅ up"]],
)
print(table)

# Work with a file on disk
md = MarkdownHelper("NOTES.md")
md.read()
md.content += "\n\n" + table + "\n"
md.format_code_blocks()
md.write()
print("NOTES.md updated")
```

---

## 📂 Project Structure

```text
markdown-helper-python/
├── markdown_helper.py    # The CLI + MarkdownHelper class
├── project_info.json     # Machine-readable project metadata
├── requirements.txt      # No third-party dependencies
├── LICENSE               # MIT
└── README.md             # You are here
```

---

## 🗺️ Roadmap

- [ ] `--heading` flag to auto-generate a table of contents
- [ ] Wrap plain URLs in Markdown links
- [ ] Lint mode for CI (fail on overly long lines or missing newline)
- [ ] `--in-place` alias for `--write`

---

## 🤝 Contributing

1. Fork the repository
2. Create a branch: `git checkout -b feat/my-feature`
3. Keep the script stdlib-only and update this README
4. Open a Pull Request

---

## 📄 License

MIT — free to use, modify and share. See [LICENSE](LICENSE).

<div align="center">

<a href="https://star-history.com/#sumaldevservices-alt/markdown-helper-python&Date">
  <img src="https://api.star-history.com/svg?repos=sumaldevservices-alt/markdown-helper-python&type=Date" alt="Star History Chart" width="600" />
</a>

<br/>

<sub>Built for developers who would rather write code than Markdown tables ✦</sub>

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=6,14,20,24,30&height=110&section=footer&animation=fadeIn" width="100%" alt="Footer" />

</div>
