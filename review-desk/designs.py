"""Reads the final designs in decisions/reference/: one folder each, with a README.md and its pictures."""
import re

import md


def designs(root):
    """Every final design: its pictures, in the order and with the names that its README gives them, and its words."""
    base = root / 'decisions' / 'reference'
    return [d for folder in sorted(base.iterdir()) if folder.is_dir() and (d := design(folder, root))] if base.is_dir() else []


def design(folder, root):
    where = folder.relative_to(root).as_posix()
    files = sorted(f.name for f in folder.iterdir() if f.suffix.lower() in md.IMAGE_TYPES)
    if not files:
        return None
    readme = folder / 'README.md'
    lines = readme.read_text('utf-8').splitlines() if readme.is_file() else []
    title, names, top, spec = folder.name.replace('-', ' ').capitalize(), {}, [], []
    for line in lines:
        heading = md.HEADING.match(line)
        if heading and len(heading.group(1)) == 1:
            title = md.plain(heading.group(2))
        elif spec or heading:
            spec.append(line)
        elif line.lstrip().startswith('|'):             # the table of pictures: | Front | [turn-front.jpg](turn-front.jpg) |
            link = md.LINK.search(line)
            if link and link.group(2) in files:
                names.setdefault(link.group(2), md.plain(md.cells(line)[0]))
        else:
            top.append(line)
    # A picture that the table doesn't mention still shows, last.
    for name in files:
        names.setdefault(name, re.sub(r'[-_]+', ' ', name.rsplit('.', 1)[0]).capitalize())
    return dict(id=folder.name, title=title, name=title.split(':')[0], html=md.render(top, where), spec=md.render(spec, where),
                file=f'{where}/README.md' if lines else None,
                images=[dict(src=f'/img/{where}/{name}', name=label) for name, label in names.items()])
