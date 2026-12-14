from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import inspect, text
import os

if __name__ == '__main__':
    # Ao rodar "python app.py" este arquivo vira o módulo "__main__" e o import
    # circular (app <-> models) quebra. Por isso importamos o módulo "app" normalmente.
    from app import app as flask_app
    flask_app.run(debug=True)
    raise SystemExit

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'chave-dev-troque-em-producao')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(BASE_DIR, 'produtos.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = os.path.join(BASE_DIR, 'static', 'uploads')
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024  # 5 MB

db = SQLAlchemy(app)

from models import Categoria, Produto, Movimentacao  # noqa: E402,F401
import routes  # noqa: E402,F401  (registra as rotas)

with app.app_context():
    db.create_all()
    # Bancos criados antes da coluna "estoque" ganham a coluna sem perder dados
    colunas = [c['name'] for c in inspect(db.engine).get_columns('produtos')]
    if 'estoque' not in colunas:
        db.session.execute(text('ALTER TABLE produtos ADD COLUMN estoque INTEGER NOT NULL DEFAULT 0'))
        db.session.commit()
    categorias_iniciais = ['Eletrônicos', 'Roupas', 'Acessórios']
    for nome in categorias_iniciais:
        if not Categoria.query.filter_by(nome=nome).first():
            db.session.add(Categoria(nome=nome))
    db.session.commit()

if __name__ == '__main__':
    app.run(debug=True)
