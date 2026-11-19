# Avaliação Final DS1 — Catálogo de Produtos (Flask)

Sistema web para cadastro e gerenciamento de produtos, com categorias, imagens e persistência em banco SQLite.

## Tecnologias
- Python 3
- Flask
- Flask-SQLAlchemy / SQLAlchemy
- SQLite
- HTML, CSS e Jinja2

## Estrutura
```text
prova_flask_ds1_pronto/
├── app.py
├── models.py
├── routes.py
├── requirements.txt
├── README.md
├── .gitignore
├── produtos.db              # criado automaticamente ao executar
├── templates/
│   ├── base.html
│   ├── index.html
│   └── editar.html
└── static/
    └── uploads/
        └── padrao.png
```

## Como executar localmente
1. Instale Python 3.10 ou superior.
2. Abra a pasta do projeto no VS Code e abra o terminal.
3. (Recomendado) Crie e ative um ambiente virtual:
   - Windows: `py -m venv .venv` e `.venv\Scripts\activate`
   - Linux/macOS: `python3 -m venv .venv` e `source .venv/bin/activate`
4. Instale as dependências: `pip install -r requirements.txt`.
5. Execute: `python app.py` (Windows também aceita `py app.py`).
6. Acesse `http://127.0.0.1:5000` no navegador.

O banco `produtos.db` e as três categorias iniciais (Eletrônicos, Roupas e Acessórios) são criados automaticamente na primeira execução.

## Funcionalidades
- Cadastro, listagem, edição e exclusão de produtos.
- Relacionamento 1:N: uma categoria pode possuir vários produtos; cada produto pertence a uma categoria.
- Pesquisa por nome e ordenação alfabética.
- Upload opcional de imagens PNG, JPG, JPEG, GIF e WEBP, com limite de 5 MB.
- Imagem padrão `static/uploads/padrao.png` quando não há foto.
- Validação de nome (mínimo 3 caracteres), preço numérico maior que zero e categoria válida.
- Ao substituir ou excluir um produto, a imagem anterior é removida (a imagem padrão é preservada).

## Comandos Git utilizados
Execute na raiz do projeto, substituindo a URL pela URL do seu repositório público:

```bash
git init                         # inicia o repositório local
git status                       # verifica os arquivos modificados
git add .                        # prepara os arquivos para o commit
git commit -m "Versao inicial"   # registra as alterações
git branch -M main               # define o nome da branch principal
git remote add origin https://github.com/SEU-USUARIO/SEU-REPOSITORIO.git  # conecta ao GitHub
git push -u origin main          # envia os arquivos ao GitHub
```

Crie antes um repositório **público** no GitHub. Não envie o ambiente virtual, arquivos de banco local ou segredos. Depois do `push`, copie o link do repositório e entregue no Teams.
