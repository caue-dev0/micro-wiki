from pathlib import Path
import markdown
import argparse
import shutil

path = Path.cwd()


def load_article(path_md):
    metadata = {}
    content = path_md

    text = content.read_text(encoding='utf-8')

    if text.startswith('---'):
        blocks = text.split('---', 2)
        frontmatter = blocks[1].strip()

        for line in frontmatter.splitlines():
            key, _, value = line.partition(':')
            metadata[key.strip()] = value.strip()

        return metadata, blocks[2].strip()
    else:
        return {}, text

def render_article(meta, html):
    return f"""<!DOCTYPE html>
    <html lang="pt-br">
    <head>
        <meta charset="utf-8">
        <title>{meta.get("title", "Sem título")}</title>
    </head>
    <body>
        {html}
    </body>
    </html>"""

def build_all():
    path_content = path / 'content'

    for path_md in path_content.rglob('*.md'):
        meta, body = load_article(path_md)
        html = markdown.markdown(body, extensions=['fenced_code', 'tables'])
        html_final = render_article(meta, html)
        write_file(path_md,html_final)

def write_file(path_md, html_final):
        path_public = path / 'public' / path_md.parent.name / f"{path_md.stem}.html"
        path_public.parent.mkdir(parents=True, exist_ok=True)
        path_public.write_text(html_final, encoding='utf-8')

def main():
    build_all()


if __name__ == '__main__':
    main()
