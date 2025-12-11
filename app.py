from flask import Flask, render_template, request, redirect, url_for, session, flash

# Criar a aplicação Flask
app = Flask(__name__)

# Chave secreta para sessões (em produção, use uma chave mais segura)
app.secret_key = 'vininao_topsecret'

# Configuração dos produtos (simulando um banco de dados)
app.config['PRODUTOS'] = {
    1: {
        'id': 1, 
        'nome': 'Desodorante', 
        'preco': 10.00, 
        'quantidade': 1,
        'categoria': 'utilitarios',
        'imagem_url': 'https://assets.unileversolutions.com/v1/100417488.png'
    },
    2: {
        'id': 2, 
        'nome': 'Copo Stanley', 
        'preco': 200.00,
        'quantidade': 1, 
        'categoria': 'utilitarios',
        'imagem_url': 'https://m.media-amazon.com/images/I/71xcfKCdnpL._AC_SX466_.jpg'
    },
    3: {
        'id': 3, 
        'nome': 'O discord inteiro', 
        'preco': 30000000.00,
        'quantidade': 1, 
        'categoria': 'memes',
        'imagem_url': 'https://tse4.mm.bing.net/th/id/OIP.9nwXELfjBBfqAOul0grZnAHaHa?cb=ucfimg2&ucfimg=1&rs=1&pid=ImgDetMain&o=7&rm=3'
    },
    4: {
        'id': 4, 
        'nome': 'Cubone', 
        'preco': 25000.00,
        'quantidade': 1, 
        'categoria': 'memes',
        'imagem_url': 'https://www.pokemon.com/static-assets/content-assets/cms2/img/pokedex/full/104.png'
    },
}

# Rota principal - Lista de produtos
@app.route('/')
def index():
    produtos = app.config['PRODUTOS']
    filtro_usuario = request.args.get('filtro', 'todos')

    match filtro_usuario:
        case 'memes':
            produtos = app.config['PRODUTOS']
            novos_produtos = {}
            for index in produtos:
                if produtos[index]['categoria'] == filtro_usuario:
                    novos_produtos[index] = produtos[index] 
            return render_template('index.html', produtos=novos_produtos, filtro_usuario=filtro_usuario)
        case 'utilitarios':
            produtos = app.config['PRODUTOS']
            novos_produtos = {}
            for index in produtos:
                if produtos[index]['categoria'] == filtro_usuario:
                    novos_produtos[index] = produtos[index] 
            return render_template('index.html', produtos=novos_produtos, filtro_usuario=filtro_usuario)
        case _:
            return render_template('index.html', produtos=produtos, filtro_usuario=filtro_usuario)

# Rota para adicionar produto ao carrinho
@app.route('/adicionar/<int:produto_id>', methods=['POST'])
def adicionar_ao_carrinho(produto_id):
    produtos = app.config['PRODUTOS']
    quantidade = int(request.form.get('quantidade'))

    # Recuperar carrinho da sessão (ou criar lista vazia)
    carrinho = session.get('carrinho', [])

    produtos_info = produtos.get(produto_id)
    
    novo_item = produtos_info.copy()

    repetido = False
    for produto in carrinho:
        if produto['id'] == novo_item['id']:
            repetido = True
            produto['quantidade'] += quantidade

    if not repetido: 
        novo_item['quantidade'] = quantidade
        carrinho.append(novo_item)

    # Salvar carrinho na sessão
    session['carrinho'] = carrinho
    
    # Mensagem de feedback
    flash('Produto adicionado ao carrinho!')
    
    return redirect(url_for('index'))

# Rota para visualizar o carrinho
@app.route('/carrinho')
def carrinho():
    carrinho = session.get('carrinho', [])
    
    # Calcular total
    total = sum(item['preco'] for item in carrinho)
    
    return render_template('carrinho.html', carrinho=carrinho, total=total)

# Rota para remover produto do carrinho
@app.route('/remover/<int:produto_id>', methods=['POST'])
def remover_do_carrinho(produto_id):
    carrinho = session.get('carrinho', [])
    
    # Procurar e remover produto
    for produto in carrinho:
        if produto['id'] == produto_id:
            carrinho.remove(produto)
            session['carrinho'] = carrinho
            flash('Produto removido do carrinho!')
            break
    else:
        flash('Produto não encontrado no carrinho.')
    
    return redirect(url_for('carrinho'))

@app.route('/limpar_carrinho', methods=['POST'])
def limpar_carrinho():
    if 'carrinho' in session:
        session.pop('carrinho')
    return redirect(url_for('carrinho'))

@app.route('/sobre')
def sobre():
    return render_template('sobre.html')

# Executar aplicação
if __name__ == '__main__':
    app.run(debug=True)