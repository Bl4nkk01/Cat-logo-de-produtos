# Avaliação Final DS1 — Catálogo de Produtos com Controle de Estoque (Flask)

Sistema web para cadastro e gerenciamento de produtos, com categorias, imagens, controle de estoque por movimentações de **Entrada** e **Saída** e persistência em banco SQLite.

## Tecnologias
- Python 3
- Flask
- Flask-SQLAlchemy / SQLAlchemy
- SQLite
- HTML, CSS e Jinja2

## Estrutura
```text
Cat-logo-de-produtos/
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
│   ├── editar.html
│   ├── movimentar.html
│   └── historico.html
└── static/
    └── uploads/
        └── padrao.png
```

## Estrutura do banco de dados (3 tabelas)

```text
Categoria (1) ────< (N) Produto (1) ────< (N) Movimentacao
```

| Tabela | Colunas | Relacionamento |
|---|---|---|
| `categorias` | `id`, `nome` | 1 categoria possui N produtos |
| `produtos` | `id`, `nome`, `preco`, `imagem`, **`estoque`**, `categoria_id` (FK) | 1 produto pertence a 1 categoria e possui N movimentações |
| `movimentacoes` | `id`, `produto_id` (FK), `tipo` (`Entrada`/`Saída`), `quantidade`, `data_hora` | cada movimentação pertence a 1 produto |

Os relacionamentos são feitos com `db.relationship` e `back_populates`, o que permite acessar `produto.categoria.nome` e `movimentacao.produto.nome` diretamente nas rotas e nos templates. A coluna `estoque` começa em 0 e só é alterada por movimentações.

## Regra de movimentação de estoque (rota `/movimentar`)

O usuário escolhe o **Produto**, o **Tipo** (Entrada ou Saída) e a **Quantidade**:

- **Entrada:** `produto.estoque += quantidade`
- **Saída:** `produto.estoque -= quantidade`

**Travas de segurança.** Nos casos abaixo é exibida uma Flash Message `danger` e a operação é bloqueada **antes do `commit()`**, sem alterar nenhuma tabela:
1. quantidade menor ou igual a zero;
2. saída com quantidade maior que o estoque disponível.

Quando a movimentação é válida, o estoque do produto é atualizado e o registro em `Movimentacao` é criado no **mesmo `commit()`**, mantendo as duas tabelas consistentes.

## Rotas

| Rota | Descrição |
|---|---|
| `/` | Cadastro de categoria e de produto, listagem com coluna **Estoque Atual** (vermelho quando `== 0`), busca |
| `/categoria/salvar` | Cadastra uma nova categoria (POST) |
| `/editar/<id>` | Edita um produto |
| `/excluir/<id>` | Exclui um produto (e seu histórico de movimentações) |
| `/movimentar` | Formulário de Entrada/Saída de estoque |
| `/historico` | Lista todas as movimentações, da mais recente para a mais antiga |

## Como executar localmente
1. Instale Python 3.10 ou superior.
2. Abra a pasta do projeto no VS Code e abra o terminal.
3. (Recomendado) Crie e ative um ambiente virtual:
   - Windows: `py -m venv .venv` e `.venv\Scripts\activate`
   - Linux/macOS: `python3 -m venv .venv` e `source .venv/bin/activate`
4. Instale as dependências: `pip install -r requirements.txt`.
5. Execute: `python app.py` (Windows também aceita `py app.py`).
6. Acesse `http://127.0.0.1:5000` no navegador.

O banco `produtos.db`, as tabelas e as três categorias iniciais (Eletrônicos, Roupas e Acessórios) são criados automaticamente na primeira execução. Se você já tinha um `produtos.db` da versão anterior, a coluna `estoque` é adicionada automaticamente.

## Funcionalidades
- Cadastro de categorias, e cadastro, listagem, edição e exclusão de produtos.
- Controle de estoque com Entrada e Saída, cálculo automático e travas de segurança.
- Histórico de movimentações com nome do produto, tipo, quantidade e data/hora.
- Pesquisa por nome e ordenação alfabética.
- Upload opcional de imagens PNG, JPG, JPEG, GIF e WEBP, com limite de 5 MB.
- Imagem padrão `static/uploads/padrao.png` quando não há foto.
- Validação de nome (mínimo 3 caracteres), preço numérico maior que zero e categoria válida.
- Ao substituir ou excluir um produto, a imagem anterior é removida (a imagem padrão é preservada).

## Controle de versão
O `.gitignore` não versiona `.venv/`, `__pycache__/`, `*.db` nem as fotos enviadas durante os testes (`static/uploads/*`); somente `padrao.png` é mantida.

## Comandos Git utilizados
Execute na raiz do projeto:

```bash
git status                                   # verifica os arquivos modificados
git add .                                    # prepara os arquivos para o commit
git commit -m "Adiciona estoque, movimentacoes e historico"
git push                                     # envia as alterações ao GitHub
```

Se o repositório ainda não estiver conectado: `git init`, `git branch -M main`, `git remote add origin https://github.com/SEU-USUARIO/SEU-REPOSITORIO.git` e `git push -u origin main`. O repositório deve ser **público**.
