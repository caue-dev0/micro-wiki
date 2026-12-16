from pathlib import Path
import markdown

path = Path.cwd()

def split_text(text):
    metadatas = {}
    if text.startswith('---'):
        text_splited = text.split('---',2)
        frontmatter = text_splited[1].strip()

        for linha in frontmatter.splitlines():
            chave, _, valor = linha.partition(':')
            metadatas[chave.strip()] = valor.strip()
        return metadatas, text_splited[2].strip()
    else:
        return {}, text

def create_file(html_final, content):
    path_public = path / 'public' / content.parent.name / f"{content.stem}.html"
    path_public.parent.mkdir(parents=True, exist_ok=True)
    path_public.write_text(html_final, encoding='utf-8')


def main():
    path_contents = path / 'content'

    contents = path_contents.rglob('*.md')

    for content in contents:
        text = content.read_text(encoding='utf-8')
        meta, body = split_text(text)
        html = markdown.markdown(body, extensions=['fenced_code', 'tables'])

        html_final = f"""<!DOCTYPE html>
        <html lang='pt-br'>
        <head>
            <meta charset='utf-8'>
            <title>{meta.get('title', 'Sem título')}</title>
        </head>
        <body>
            {html}
        </body>
        </html>"""

        create_file(html_final, content)

if __name__ == '__main__':
    main()
