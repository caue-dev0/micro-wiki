from pathlib import Path
import markdown
import argparse
import shutil
from jinja2 import Environment, FileSystemLoader

BASE_DIR = Path(__file__).resolve().parent

CONTENT_DIR = BASE_DIR / 'content'
TEMPLATES_DIR = BASE_DIR / 'templates'
STATIC_DIR = BASE_DIR / 'static'
OUTPUT_DIR = BASE_DIR / 'docs'

SITE_NAME = 'Micro-Wiki'
BASE_URL = '/micro-wiki'

env = Environment(loader=FileSystemLoader(TEMPLATES_DIR))
env.globals['base_url'] = BASE_URL
env.globals['site_name'] = SITE_NAME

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

def build_all(dev=False):
    if not dev and OUTPUT_DIR.exists():
        shutil.rmtree(OUTPUT_DIR)

    articles = []
    for path_md in CONTENT_DIR.rglob('*.md'):
        meta, body = load_article(path_md)
        html = markdown.markdown(body, extensions=['fenced_code', 'tables'])
        html_final = render_article(meta, html)
        write_file(path_md,html_final)

        articles.append({**meta, 'url': f'{BASE_URL}/{path_md.parent.name}/{path_md.stem}.html'})

    tpl_index = env.get_template('index.html')
    index_html = tpl_index.render(articles=articles)
    (OUTPUT_DIR / 'index.html').write_text(index_html, encoding='utf-8')
    
    shutil.copy(STATIC_DIR / 'style.css', OUTPUT_DIR / 'style.css')

def write_file(path_md, html_final):
    path_public = OUTPUT_DIR / path_md.parent.name / f'{path_md.stem}.html'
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
