<table>
  <tr>
    <td valign="middle">
      <img src="https://raw.githubusercontent.com/wispsy/parse-mw/main/docs/assets/parse-mw-avatar.png" width="75" alt="parse-mw mark" />
    </td>
    <td valign="middle">
      <h1>parse-mw</h1>
      <a href="https://github.com/wispsy/parse-mw/actions/workflows/checks.yaml"><img src="https://img.shields.io/badge/CI%20%F0%9F%8D%91-private-blue" alt="CI 🍑 | private" /></a>
      <a href="https://pypi.org/project/parse-mw/"><img src="https://img.shields.io/pypi/v/parse-mw" alt="pypi | version" /></a>
      <a href="#quickstart"><img src="https://img.shields.io/badge/python-3.14%2B-blue" alt="python | 3.14+" /></a>
    </td>
  </tr>
</table>

Bounded, source-preserving MediaWiki parsing and safe typed HTML rendering.
Python 3.14+, with no runtime dependencies.

## Quickstart

```sh
python -m pip install parse-mw
```

Or in a compatible [Evok](https://github.com/wispsy/evok) project:

```sh
ev add parse-mw
ev install
```

```python
from parse_mw import parse, render

document = parse("== Heading ==\n\nHello '''bold''' [[Target|label]].")
assert document.to_mediawiki().startswith("== Heading ==")
assert "<strong>bold</strong>" in document.to_html()

result = render("{{Infobox|name=Example}}\n\n{| class=\"wikitable\"\n|-\n! A !! B\n|-\n| 1 || 2\n|}")
assert "<table>" in result.html
```

The parser preserves original source text and half-open code-point spans.
Documents and fragments expose immutable dataclass nodes for text, sections,
headings, lists, templates, tables, links, references, categories and MediaWiki
literal constructs. Unknown syntax remains source-preserving text.

HTML is escaped by default. `RendererContext(trust="trusted")` permits explicit
raw tags, but it is not sanitization. Links, file URLs and custom node output
are handled through caller-owned callbacks.

See [the API contract](https://github.com/wispsy/parse-mw/blob/main/docs/api.md). Defaults are 2,000,000 characters,
100,000 nodes and 64 nesting levels; limits fail explicitly with diagnostics
and never return partial documents.

See [verification and release setup](https://github.com/wispsy/parse-mw/blob/main/docs/native-toolchain.md).
