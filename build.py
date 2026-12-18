from pathlib import Path
import markdown
import argparse
import shutil
from jinja2 import Environment, FileSystemLoader

path = Path.cwd()
env = Environment(loader=FileSystemLoader(path / 'templates'))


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
    tpl_article = env.get_template("article.html")

    article = {**meta, "html": html}

    return tpl_article.render(article=article)

#    return f"""<!DOCTYPE html>
#    <html lang="pt-br">
#    <head>
#        <meta charset="utf-8">
#        <title>{meta.get("title", "Sem título")}</title>
#    </head>
#    <body>
#        {html}
#    </body>
#    </html>"""

def build_all(dev=False):
    path_public = path / 'public'
    path_content = path / 'content'

    if not dev and path_public.exists():
        shutil.rmtree(path_public)

    articles = []
    for path_md in path_content.rglob('*.md'):
        meta, body = load_article(path_md)
        html = markdown.markdown(body, extensions=['fenced_code', 'tables'])
        html_final = render_article(meta, html)
        write_file(path_md,html_final)

        articles.append({**meta, 'url': f'/{path_md.parent.name}/{path_md.stem}.html'})

    tpl_index = env.get_template('index.html')
    index_html = tpl_index.render(articles=articles)
    (path_public / 'index.html').write_text(index_html, encoding='utf-8')
    
    shutil.copy(path / 'static' / 'style.css', path_public / 'style.css')

def write_file(path_md, html_final):
    path_public = path / 'public' / path_md.parent.name / f'{path_md.stem}.html'
    path_public.parent.mkdir(parents=True, exist_ok=True)
    path_public.write_text(html_final, encoding='utf-8')

def development_mode():
    parser = argparse.ArgumentParser(description='Modo de desenvolvimento.')
    parser.add_argument('-d', '--dev-mode', action='store_true', help='Programa em modo de desenvolvimento')
    args = parser.parse_args()

    return args.dev_mode

def main(dev=False):
    build_all(dev=dev)


if __name__ == '__main__':
    dev = development_mode()
    main(dev=dev)
