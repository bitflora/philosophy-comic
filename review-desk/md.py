"""Turns the Markdown that contributors write into safe HTML.

Only what the idea files use: headings, paragraphs, lists, tables, quotes, bold, italic, code,
links and pictures. All HTML in the source is escaped, except <sub>, which marks small print.
"""
import html
import posixpath
import re

AUTHOR = re.compile(r'^\s*(?:[-*>]\s+)?\**AUTHOR:\**\s*(.*)$')
IMAGE = re.compile(r'!\[([^\]]*)\]\(([^)\s]+)\)')
LINK = re.compile(r'\[([^\]]+)\]\(([^)\s]+)\)')
HEADING = re.compile(r'^(#{1,6})\s+(.*?)\s*#*$')
LIST_ITEM = re.compile(r'^\s*(?:[-*+]|(\d+)[.)])\s+(.*)$')
PICTURE_NOTE = re.compile(r'^\s*(?:<sub>|\**(?:Model|Prompt)\b[^:]*:)', re.I)
DOC_TYPES = ('.md', '.txt', '.json')
IMAGE_TYPES = ('.jpg', '.jpeg', '.png', '.webp')


def resolve(link, folder):
    """A relative link in a file in `folder`, as a path from the top of the repo. None if it leaves it."""
    path = posixpath.normpath(posixpath.join(folder, link.split('#')[0]))
    return None if path.startswith('..') or path.startswith('/') else path


def cells(line):
    """The cells of one table row."""
    row = line.strip()
    row = row[1:] if row.startswith('|') else row
    row = row[:-1] if row.endswith('|') and not row.endswith('\\|') else row
    return [c.strip().replace('\\|', '|') for c in re.split(r'(?<!\\)\|', row)]


def is_table(lines, i):
    return (lines[i].lstrip().startswith('|') and i + 1 < len(lines)
            and re.match(r'^\s*\|?\s*:?-{2,}', lines[i + 1]) is not None)


def inline(text, folder):
    kept = []

    def keep(value):
        kept.append(value)
        return f'\x00{len(kept) - 1}\x00'

    def link(m):
        label, href = m.group(1), m.group(2)
        if re.match(r'https?://', href):
            url = href
        else:
            path = resolve(href, folder)
            if not path or not path.lower().endswith(DOC_TYPES + IMAGE_TYPES):
                return label
            url = ('/img/' if path.lower().endswith(IMAGE_TYPES) else '/doc/') + path
        return keep(f'<a href="{html.escape(url)}" target="_blank" rel="noopener noreferrer">') + label + keep('</a>')

    text = text.replace('\x00', '')
    text = re.sub(r'`([^`]+)`', lambda m: keep(f'<code>{html.escape(m.group(1))}</code>'), text)
    text = IMAGE.sub(lambda m: m.group(1), text)
    text = LINK.sub(link, text)
    text = html.escape(text, quote=False)
    text = re.sub(r'&lt;(/?)sub&gt;', r'<\1small>', text)
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    text = re.sub(r'(?<![\w*])\*(?!\s)([^*]+?)(?<!\s)\*(?![\w*])', r'<em>\1</em>', text)
    # Twice, because a link's label may hold code that was put away first.
    for _ in range(2):
        text = re.sub(r'\x00(\d+)\x00', lambda m: kept[int(m.group(1))], text)
    return text


def plain(text):
    """Text with the Markdown taken off, for summaries."""
    text = IMAGE.sub('', text)
    text = LINK.sub(r'\1', text)
    text = re.sub(r'</?sub>', '', text)
    return re.sub(r'\s+', ' ', re.sub(r'\*+|`', '', text)).strip()


def render(lines, folder, pictures=False):
    """HTML for some lines. Pictures are left out unless asked for: the desk shows them on their own."""
    out, i, n = [], 0, len(lines)
    while i < n:
        line = lines[i]
        if not line.strip():
            i += 1
        elif line.lstrip().startswith('```'):
            i += 1
            code = []
            while i < n and not lines[i].lstrip().startswith('```'):
                code.append(lines[i])
                i += 1
            i += 1
            out.append(f'<pre>{html.escape(chr(10).join(code))}</pre>')
        elif m := HEADING.match(line):
            level = min(len(m.group(1)) + 1, 6)
            out.append(f'<h{level}>{inline(m.group(2), folder)}</h{level}>')
            i += 1
        elif m := AUTHOR.match(line):
            out.append(f'<p class="author">{inline(m.group(1), folder)}</p>')
            i += 1
        elif is_table(lines, i):
            head = ''.join(f'<th>{inline(c, folder)}</th>' for c in cells(line))
            i += 2
            body = []
            while i < n and lines[i].lstrip().startswith('|'):
                body.append('<tr>' + ''.join(f'<td>{inline(c, folder)}</td>' for c in cells(lines[i])) + '</tr>')
                i += 1
            out.append(f'<div class="table"><table><thead><tr>{head}</tr></thead><tbody>{"".join(body)}</tbody></table></div>')
        elif m := LIST_ITEM.match(line):
            kind = 'ol' if m.group(1) else 'ul'
            entries = []
            while i < n and lines[i].strip() and not HEADING.match(lines[i]) and not AUTHOR.match(lines[i]):
                m = LIST_ITEM.match(lines[i])
                if m:
                    entries.append(m.group(2))
                else:
                    entries[-1] += ' ' + lines[i].strip()
                i += 1
            out.append(f'<{kind}>' + ''.join(f'<li>{inline(e, folder)}</li>' for e in entries) + f'</{kind}>')
        else:
            quote = line.lstrip().startswith('>')
            para = []
            while i < n and lines[i].strip() and not HEADING.match(lines[i]) and not AUTHOR.match(lines[i]) \
                    and not (para and (LIST_ITEM.match(lines[i]) or is_table(lines, i))):
                para.append(re.sub(r'^\s*>\s?', '', lines[i]) if quote else lines[i])
                i += 1
            if pictures:
                for alt, src in (m.groups() for p in para for m in IMAGE.finditer(p)):
                    path = resolve(src, folder)
                    if path:
                        out.append(f'<img src="/img/{html.escape(path)}" alt="{html.escape(alt)}">')
            para = [p for p in (IMAGE.sub('', p).strip() for p in para) if p]
            if not para:
                continue
            text = inline(' '.join(para), folder)
            if PICTURE_NOTE.match(para[0]):
                out.append(f'<details class="note"><summary>How the picture was made</summary><p>{text}</p></details>')
            elif quote:
                out.append(f'<blockquote><p>{text}</p></blockquote>')
            else:
                out.append(f'<p>{text}</p>')
    return '\n'.join(out)
