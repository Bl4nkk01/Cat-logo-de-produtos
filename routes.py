import os
import math
from uuid import uuid4
from flask import render_template, request, redirect, url_for, flash, current_app
from werkzeug.utils import secure_filename
from app import app, db
from models import Produto, Categoria

EXTENSOES_PERMITIDAS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}


def extensao_permitida(nome_arquivo):
    return '.' in nome_arquivo and nome_arquivo.rsplit('.', 1)[1].lower() in EXTENSOES_PERMITIDAS


def salvar_imagem(arquivo):
    if not arquivo or not arquivo.filename:
        return None
    if not extensao_permitida(arquivo.filename):
        raise ValueError('Formato de imagem inválido. Use PNG, JPG, JPEG, GIF ou WEBP.')
    nome_seguro = secure_filename(arquivo.filename)
    extensao = nome_seguro.rsplit('.', 1)[1].lower()
    nome_final = f'{uuid4().hex}.{extensao}'
    caminho = os.path.join(current_app.config['UPLOAD_FOLDER'], nome_final)
    arquivo.save(caminho)
    return nome_final


def remover_imagem(nome):
    if nome and nome != 'padrao.png':
        caminho = os.path.join(current_app.config['UPLOAD_FOLDER'], nome)
        if os.path.isfile(caminho):
            os.remove(caminho)


@app.route('/')
def index():
    busca = request.args.get('busca', '').strip()
    consulta = Produto.query
    if busca:
        consulta = consulta.filter(Produto.nome.ilike(f'%{busca}%'))
    produtos = consulta.join(Categoria).order_by(Produto.nome.asc()).all()
    categorias = Categoria.query.order_by(Categoria.nome.asc()).all()
    return render_template('index.html', produtos=produtos, categorias=categorias, busca=busca)


@app.route('/salvar', methods=['POST'])
def salvar():
    nome = request.form.get('nome', '').strip()
    preco_texto = request.form.get('preco', '').strip().replace(',', '.')
    categoria_id = request.form.get('categoria_id', '').strip()
    try:
        preco = float(preco_texto)
        categoria = db.session.get(Categoria, int(categoria_id))
        if len(nome) < 3:
            raise ValueError('O nome do produto deve ter pelo menos 3 caracteres.')
        if not math.isfinite(preco) or preco <= 0:
            raise ValueError('O preço deve ser um número válido maior que zero.')
        if not categoria:
            raise ValueError('Selecione uma categoria válida.')
        imagem = salvar_imagem(request.files.get('foto')) or 'padrao.png'
        produto = Produto(nome=nome, preco=preco, categoria=categoria, imagem=imagem)
        db.session.add(produto)
        db.session.commit()
        flash('Produto cadastrado com sucesso!', 'success')
    except (ValueError, TypeError, OverflowError) as erro:
        db.session.rollback()
        flash(str(erro) or 'Preço inválido. Informe um valor numérico.', 'danger')
    return redirect(url_for('index'))


@app.route('/editar/<int:produto_id>', methods=['GET', 'POST'])
def editar(produto_id):
    produto = db.get_or_404(Produto, produto_id)
    categorias = Categoria.query.order_by(Categoria.nome.asc()).all()
    if request.method == 'POST':
        nome = request.form.get('nome', '').strip()
        preco_texto = request.form.get('preco', '').strip().replace(',', '.')
        categoria_id = request.form.get('categoria_id', '').strip()
        nova_imagem = None
        try:
            preco = float(preco_texto)
            categoria = db.session.get(Categoria, int(categoria_id))
            if len(nome) < 3:
                raise ValueError('O nome do produto deve ter pelo menos 3 caracteres.')
            if preco <= 0:
                raise ValueError('O preço deve ser maior que zero.')
            if not categoria:
                raise ValueError('Selecione uma categoria válida.')
            if request.files.get('foto') and request.files['foto'].filename:
                nova_imagem = salvar_imagem(request.files['foto'])
            imagem_antiga = produto.imagem
            produto.nome, produto.preco, produto.categoria = nome, preco, categoria
            if nova_imagem:
                produto.imagem = nova_imagem
            db.session.commit()
            if nova_imagem:
                remover_imagem(imagem_antiga)
            flash('Produto atualizado com sucesso!', 'success')
            return redirect(url_for('index'))
        except (ValueError, TypeError, OverflowError) as erro:
            db.session.rollback()
            if nova_imagem:
                remover_imagem(nova_imagem)
            flash(str(erro) or 'Dados inválidos.', 'danger')
    return render_template('editar.html', produto=produto, categorias=categorias)


@app.route('/excluir/<int:produto_id>', methods=['POST'])
def excluir(produto_id):
    produto = db.get_or_404(Produto, produto_id)
    imagem = produto.imagem
    db.session.delete(produto)
    db.session.commit()
    remover_imagem(imagem)
    flash('Produto excluído com sucesso!', 'success')
    return redirect(url_for('index'))
