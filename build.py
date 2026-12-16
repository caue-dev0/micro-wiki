from pathlib import Path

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


path = Path.cwd()
path_contents = path / 'content'

contents = path_contents.rglob('*.md')

for content in contents:
    text = content.read_text(encoding='utf-8')
    meta, body = split_text(text)
    print(f'--- {content.name} ---')
    print('Metadados: ', meta)
    print('Body: ', body)
