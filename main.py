import sqlite3
from pathlib import Path

import streamlit as st


DATABASE = Path(__file__).with_name("cantina.db")


def conectar():
    conexao = sqlite3.connect(DATABASE)
    conexao.row_factory = sqlite3.Row
    return conexao


def criar_tabela():
    with conectar() as conexao:
        conexao.execute(
            """
            CREATE TABLE IF NOT EXISTS produtos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                categoria TEXT NOT NULL,
                quantidade INTEGER NOT NULL CHECK (quantidade >= 0),
                valor_unitario REAL NOT NULL CHECK (valor_unitario > 0)
            )
            """
        )


def listar_produtos(categoria=None):
    with conectar() as conexao:
        if categoria:
            produtos = conexao.execute(
                """
                SELECT id, nome, categoria, quantidade, valor_unitario
                FROM produtos
                WHERE categoria = ?
                ORDER BY nome
                """,
                (categoria,),
            ).fetchall()
        else:
            produtos = conexao.execute(
                """
                SELECT id, nome, categoria, quantidade, valor_unitario
                FROM produtos
                ORDER BY nome
                """
            ).fetchall()
    return [dict(produto) for produto in produtos]


def obter_produto(id_produto):
    with conectar() as conexao:
        produto = conexao.execute(
            "SELECT * FROM produtos WHERE id = ?",
            (id_produto,),
        ).fetchone()
    return dict(produto) if produto else None


def formatar_moeda(valor):
    valor_formatado = f"{valor:,.2f}".translate(str.maketrans({".": ",", ",": "."}))
    return f"R$ {valor_formatado}"


def aplicar_estilos(modo_escuro):
    if modo_escuro:
        fundo = "#17231d"
        superficie = "#223229"
        texto = "#edf4ef"
        texto_secundario = "#bdcbbf"
        borda = "#3b4e41"
        acao = "#347b56"
        destaque = "#f2b84b"
    else:
        fundo = "#f4f7f1"
        superficie = "#ffffff"
        texto = "#20352a"
        texto_secundario = "#617267"
        borda = "#dfe8df"
        acao = "#28734e"
        destaque = "#e9a93a"

    st.markdown(
        f"""
        <style>
        :root {{
            color-scheme: {"dark" if modo_escuro else "light"};
        }}
        .stApp, [data-testid="stAppViewContainer"] {{
            background: {fundo};
            color: {texto};
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
        }}
        [data-testid="stHeader"] {{
            background: transparent;
        }}
        .block-container {{
            max-width: 1440px;
            padding: 5rem 2rem 3rem;
        }}
        h1, h2, h3 {{
            color: {texto};
            letter-spacing: -0.025em;
        }}
        h1 {{
            font-weight: 750;
        }}
        p, label, [data-testid="stCaptionContainer"] {{
            color: {texto_secundario};
            line-height: 1.55;
        }}
        [data-testid="stMetric"] {{
            position: relative;
            overflow: hidden;
            min-height: 118px;
            background: {superficie};
            border: 1px solid {borda};
            border-radius: 18px;
            padding: 1.1rem 1.2rem;
            box-shadow: 0 5px 18px rgba(20, 45, 28, 0.06);
            animation: appear 350ms ease-out both;
        }}
        [data-testid="stMetric"]::before {{
            position: absolute;
            top: 0;
            bottom: 0;
            left: 0;
            width: 4px;
            background: {destaque};
            content: "";
        }}
        [data-testid="stMetricLabel"] p {{
            color: {texto_secundario};
        }}
        [data-testid="stMetricValue"] {{
            color: {texto};
            font-weight: 750;
        }}
        div.stButton > button, div[data-testid="stFormSubmitButton"] > button {{
            min-height: 2.8rem;
            border: 0;
            border-radius: 12px;
            background: {acao};
            color: #ffffff;
            font-weight: 650;
            transition: transform 140ms ease, filter 140ms ease, box-shadow 140ms ease;
        }}
        div.stButton > button p,
        div[data-testid="stFormSubmitButton"] > button p {{
            color: #ffffff !important;
        }}
        div.stButton > button:disabled,
        div[data-testid="stFormSubmitButton"] > button:disabled {{
            border: 1px solid {borda};
            background: {superficie};
            color: {texto_secundario};
            box-shadow: none;
            opacity: 1;
            cursor: not-allowed;
        }}
        div.stButton > button:disabled p,
        div[data-testid="stFormSubmitButton"] > button:disabled p {{
            color: {texto_secundario} !important;
        }}
        div.stButton > button:hover, div[data-testid="stFormSubmitButton"] > button:hover {{
            filter: brightness(1.08);
            box-shadow: 0 5px 14px rgba(20, 45, 28, 0.16);
            transform: translateY(-1px);
        }}
        div.stButton > button:active, div[data-testid="stFormSubmitButton"] > button:active {{
            transform: scale(0.97);
        }}
        button:focus-visible, input:focus-visible, [role="radio"]:focus-visible {{
            outline: 3px solid {destaque} !important;
            outline-offset: 3px;
        }}
        [data-testid="stTextInput"] input,
        [data-testid="stNumberInput"] input,
        [data-testid="stSelectbox"] [data-baseweb="select"] > div {{
            background: {superficie};
            border-color: {borda};
            border-radius: 11px;
            color: {texto};
        }}
        [data-testid="stTable"] {{
            border: 1px solid {borda};
            border-radius: 14px;
            overflow-x: auto;
        }}
        [data-testid="stTable"] table {{
            min-width: 520px;
            color: {texto};
            background: {superficie};
        }}
        [data-testid="stTable"] th {{
            color: {texto};
            background: {superficie};
            border-bottom: 1px solid {borda};
        }}
        [data-testid="stTable"] td {{
            color: {texto};
            background: {superficie};
            border-bottom: 1px solid {borda};
        }}
        [data-testid="stForm"] {{
            padding: 1.5rem;
            border: 1px solid {borda};
            border-radius: 18px;
            background: {superficie};
            box-shadow: 0 8px 26px rgba(20, 45, 28, 0.06);
        }}
        [data-testid="stAlert"] {{
            border-radius: 12px;
        }}
        [data-testid="stAlertContainer"] {{
            border: 1px solid {borda};
            border-left: 4px solid {destaque};
            border-radius: 14px;
            background: {superficie} !important;
            box-shadow: 0 5px 16px rgba(20, 45, 28, 0.05);
        }}
        [data-testid="stAlertContentInfo"] {{
            color: {texto} !important;
        }}
        [data-testid="stRadio"] [role="radiogroup"] {{
            gap: 0.35rem;
        }}
        [data-testid="stRadio"] label {{
            border-radius: 10px;
        }}
        [data-testid="stRadio"] input[type="radio"] {{
            accent-color: {acao};
        }}
        @media (min-width: 901px) {{
            .block-container {{
                padding-right: 3rem;
                padding-left: 3rem;
            }}
            [data-testid="stRadio"] {{
                width: fit-content;
                max-width: 100%;
                margin: 0 0 1.5rem;
                padding: 0.35rem;
                border: 1px solid {borda};
                border-radius: 16px;
                background: {superficie};
                box-shadow: 0 5px 16px rgba(20, 45, 28, 0.05);
            }}
            [data-testid="stRadioGroup"] {{
                gap: 0.3rem;
            }}
            [data-testid="stRadioOption"] {{
                padding: 0.7rem 1rem;
                border-radius: 11px;
                color: {texto};
                transition: background 140ms ease, color 140ms ease, transform 140ms ease;
            }}
            [data-testid="stRadioOption"]:hover {{
                background: {fundo};
                transform: translateY(-1px);
            }}
            [data-testid="stRadioOption"][data-selected="true"] {{
                background: {acao};
                color: #ffffff;
                box-shadow: 0 4px 10px rgba(20, 45, 28, 0.14);
            }}
            [data-testid="stRadioOption"] [data-testid="stMarkdownContainer"] p {{
                color: inherit;
                font-weight: 650;
            }}
            [data-testid="stRadioOption"] > div > div:first-child {{
                display: none;
            }}
            .desktop-hero {{
                position: relative;
                display: flex;
                min-height: 220px;
                align-items: center;
                justify-content: space-between;
                gap: 2rem;
                overflow: hidden;
                margin: 0.5rem 0 1.5rem;
                padding: 2.2rem 3rem;
                border: 1px solid rgba(255, 255, 255, 0.12);
                border-radius: 26px;
                background: linear-gradient(118deg, #194b34 0%, #28734e 72%, #32805a 100%);
                box-shadow: 0 18px 42px rgba(22, 75, 49, 0.2);
                color: #ffffff;
            }}
            .desktop-hero::before {{
                position: absolute;
                top: -105px;
                right: 105px;
                width: 310px;
                height: 310px;
                border: 1px solid rgba(255, 255, 255, 0.16);
                border-radius: 50%;
                content: "";
            }}
            .desktop-hero-copy {{
                position: relative;
                z-index: 1;
                max-width: 740px;
            }}
            .desktop-hero-kicker {{
                color: #f2c56a;
                font-size: 0.78rem;
                font-weight: 750;
                letter-spacing: 0.14em;
                text-transform: uppercase;
            }}
            .desktop-hero h2 {{
                margin: 0.65rem 0 0.45rem;
                color: #ffffff;
                font-size: clamp(2rem, 3.2vw, 3rem);
                font-weight: 780;
                letter-spacing: -0.04em;
                line-height: 1.08;
            }}
            .desktop-hero p {{
                max-width: 580px;
                margin: 0;
                color: rgba(255, 255, 255, 0.82);
                font-size: 1.05rem;
            }}
            .desktop-hero-art {{
                position: relative;
                z-index: 1;
                display: grid;
                width: 190px;
                height: 165px;
                flex: 0 0 190px;
                place-items: center;
                border: 1px solid rgba(255, 255, 255, 0.18);
                border-radius: 34px;
                background: rgba(255, 255, 255, 0.1);
                font-size: 6rem;
                transform: rotate(4deg);
            }}
            .desktop-hero-art::after {{
                position: absolute;
                right: 12px;
                bottom: 10px;
                content: "🥕";
                font-size: 2.5rem;
                transform: rotate(-15deg);
            }}
            .desktop-hero-title-compact {{
                display: none;
            }}
            [data-testid="stMetric"] {{
                padding: 1.4rem 1.5rem;
            }}
            [data-testid="stForm"] {{
                padding: 2rem;
            }}
        }}
        @keyframes appear {{
            from {{ opacity: 0; transform: translateY(5px); }}
            to {{ opacity: 1; transform: translateY(0); }}
        }}
        @media (max-width: 900px) {{
            .desktop-hero {{
                position: relative;
                display: flex;
                min-height: 0;
                align-items: center;
                gap: 0.8rem;
                margin: 0.5rem 0 1rem;
                padding: 1.1rem 1rem;
                border-radius: 18px;
                background: linear-gradient(118deg, #194b34 0%, #28734e 72%, #32805a 100%);
                box-shadow: 0 10px 24px rgba(22, 75, 49, 0.17);
            }}
            .desktop-hero::before {{
                position: absolute;
                top: -75px;
                right: 20px;
                width: 170px;
                height: 170px;
                border: 1px solid rgba(255, 255, 255, 0.16);
                border-radius: 50%;
                content: "";
            }}
            .desktop-hero-copy {{
                position: relative;
                z-index: 1;
                min-width: 0;
                flex: 1 1 auto;
            }}
            .desktop-hero-kicker {{
                color: #f2c56a;
                font-size: 0.58rem;
                letter-spacing: 0.1em;
            }}
            .desktop-hero h2 {{
                margin: 0.4rem 0;
                color: #ffffff;
                font-size: clamp(1.2rem, 4.8vw, 1.55rem);
                letter-spacing: -0.035em;
                line-height: 1.08;
            }}
            .desktop-hero p {{
                color: rgba(255, 255, 255, 0.82);
                font-size: 0.78rem;
                line-height: 1.35;
            }}
            .desktop-hero-art {{
                position: relative;
                z-index: 1;
                display: grid;
                width: 58px;
                height: 58px;
                flex: 0 0 58px;
                place-items: center;
                border: 1px solid rgba(255, 255, 255, 0.18);
                border-radius: 16px;
                background: rgba(255, 255, 255, 0.1);
                font-size: 2.2rem;
                transform: rotate(3deg);
            }}
            .desktop-hero-art::after {{
                right: -3px;
                bottom: 0;
                font-size: 1.1rem;
            }}
            .desktop-hero-title-wide {{
                display: none;
            }}
            .desktop-hero-title-compact {{
                display: inline;
            }}
            .block-container {{
                padding: 5rem 1rem 6.5rem;
            }}
            [data-testid="stRadio"] {{
                position: fixed;
                z-index: 999;
                right: 0;
                bottom: 0;
                left: 0;
                padding: 0.5rem 0.45rem calc(0.5rem + env(safe-area-inset-bottom));
                border-top: 1px solid {borda};
                background: {superficie};
                box-shadow: 0 -5px 18px rgba(20, 45, 28, 0.1);
            }}
            [data-testid="stRadio"] [role="radiogroup"] {{
                display: grid;
                grid-template-columns: repeat(5, minmax(0, 1fr));
                gap: 0.15rem;
                overflow: hidden;
                scrollbar-width: none;
            }}
            [data-testid="stRadioOption"] {{
                display: flex;
                width: 100%;
                min-width: 0;
                justify-content: center;
                padding: 0.48rem 0.15rem;
                border-radius: 11px;
                color: {texto};
                transition: background 140ms ease, color 140ms ease;
            }}
            [data-testid="stRadioOption"] > div > div:first-child {{
                display: none;
            }}
            [data-testid="stRadioOption"][data-selected="true"] {{
                background: {acao};
                color: #ffffff;
            }}
            [data-testid="stRadioOption"] [data-testid="stMarkdownContainer"] p {{
                overflow: hidden;
                color: inherit;
                font-size: clamp(0.65rem, 3vw, 0.76rem);
                font-weight: 650;
                text-overflow: ellipsis;
                white-space: nowrap;
            }}
            [data-testid="stForm"] {{
                padding: 1rem;
            }}
            [data-testid="stHorizontalBlock"] {{
                gap: 0.65rem;
            }}
        }}
        @media (prefers-reduced-motion: reduce) {{
            *, *::before, *::after {{
                animation-duration: 0.01ms !important;
                animation-iteration-count: 1 !important;
                scroll-behavior: auto !important;
                transition-duration: 0.01ms !important;
            }}
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def mostrar_produtos(tabela):
    linhas = [
        {
            "ID": produto["id"],
            "Produto": produto["nome"],
            "Categoria": produto["categoria"],
            "Unidades": produto["quantidade"],
            "Preço unitário": formatar_moeda(produto["valor_unitario"]),
        }
        for produto in tabela
    ]
    st.table(linhas)


def main():
    st.set_page_config(page_title="Estoque da Cantina", page_icon="🥬", layout="wide")
    criar_tabela()

    coluna_titulo, coluna_tema = st.columns([5, 2])
    coluna_titulo.title("🥬 Estoque da Cantina")
    coluna_titulo.caption("Produtos fresquinhos, estoque em dia.")
    modo_escuro = coluna_tema.toggle(
        "Modo escuro",
        help="Alterne entre o tema claro e o escuro.",
    )
    aplicar_estilos(modo_escuro)

    st.markdown(
        """
        <section class="desktop-hero" aria-label="Apresentação do estoque">
            <div class="desktop-hero-copy">
                <span class="desktop-hero-kicker">Organização fresquinha</span>
                <h2>
                    <span class="desktop-hero-title-wide">Da despensa ao balcão,<br>tudo sob controle.</span>
                    <span class="desktop-hero-title-compact">Seu estoque,<br>sempre em dia.</span>
                </h2>
                <p>Acompanhe os alimentos e produtos da cantina em um só lugar.</p>
            </div>
            <div class="desktop-hero-art" aria-hidden="true">🥬</div>
        </section>
        """,
        unsafe_allow_html=True,
    )

    paginas = {
        "🏠 Início": "Visão geral",
        "🥫 Estoque": "Produtos",
        "➕ Novo": "Cadastrar produto",
        "✏️ Editar": "Atualizar produto",
        "🗑️ Excluir": "Excluir produto",
    }
    navegacao = st.radio(
        "Navegação",
        list(paginas),
        horizontal=True,
        label_visibility="collapsed",
        key="navegacao",
    )
    pagina = paginas[navegacao]

    produtos = listar_produtos()

    if pagina == "Visão geral":
        st.subheader("Visão geral")
        quantidade_itens = sum(produto["quantidade"] for produto in produtos)
        valor_estoque = sum(
            produto["quantidade"] * produto["valor_unitario"] for produto in produtos
        )
        coluna1, coluna2, coluna3 = st.columns(3)
        coluna1.metric("🧺 Produtos cadastrados", len(produtos))
        coluna2.metric("📦 Unidades em estoque", quantidade_itens)
        coluna3.metric("💰 Valor total do estoque", formatar_moeda(valor_estoque))

        if produtos:
            st.subheader("🥕 Produtos em estoque")
            mostrar_produtos(produtos)
        else:
            st.info("Sua despensa está vazia por enquanto. Adicione o primeiro produto!")

    elif pagina == "Produtos":
        st.subheader("🥫 Produtos cadastrados")
        categorias = sorted({produto["categoria"] for produto in produtos})
        categoria = st.selectbox("Filtrar por categoria", ["Todas"] + categorias)
        filtrados = (
            produtos
            if categoria == "Todas"
            else listar_produtos(categoria)
        )
        if filtrados:
            mostrar_produtos(filtrados)
        else:
            st.info("Não encontramos produtos nessa categoria. Tente outro filtro.")

    elif pagina == "Cadastrar produto":
        st.subheader("➕ Adicionar à despensa")
        with st.form("form_cadastro", clear_on_submit=True):
            coluna_nome, coluna_categoria = st.columns(2)
            nome = coluna_nome.text_input("Nome do produto")
            categoria = coluna_categoria.text_input("Categoria")
            coluna_quantidade, coluna_valor = st.columns(2)
            quantidade = coluna_quantidade.number_input("Quantidade", min_value=0, step=1)
            valor = coluna_valor.number_input(
                "Valor unitário (R$)", min_value=0.01, step=0.01
            )
            enviar = st.form_submit_button("Cadastrar")

        if enviar:
            if not nome.strip() or not categoria.strip():
                st.error("Preencha o nome e a categoria.")
            else:
                with conectar() as conexao:
                    conexao.execute(
                        """
                        INSERT INTO produtos (nome, categoria, quantidade, valor_unitario)
                        VALUES (?, ?, ?, ?)
                        """,
                        (nome.strip(), categoria.strip(), quantidade, valor),
                    )
                st.toast("Produto adicionado à despensa!", icon="✅")
                st.rerun()

    elif pagina == "Atualizar produto":
        st.subheader("✏️ Atualizar produto")
        if not produtos:
            st.info("Adicione um produto à despensa antes de atualizá-lo.")
        else:
            id_produto = st.selectbox(
                "Produto",
                [produto["id"] for produto in produtos],
                format_func=lambda id_produto: next(
                    produto["nome"] + f" (ID {id_produto})"
                    for produto in produtos
                    if produto["id"] == id_produto
                ),
            )
            produto = obter_produto(id_produto)
            with st.form("form_atualizacao"):
                coluna_nome, coluna_categoria = st.columns(2)
                nome = coluna_nome.text_input("Nome", value=produto["nome"])
                categoria = coluna_categoria.text_input(
                    "Categoria", value=produto["categoria"]
                )
                coluna_quantidade, coluna_valor = st.columns(2)
                quantidade = coluna_quantidade.number_input(
                    "Quantidade", min_value=0, step=1, value=produto["quantidade"]
                )
                valor = coluna_valor.number_input(
                    "Valor unitário (R$)",
                    min_value=0.01,
                    step=0.01,
                    value=float(produto["valor_unitario"]),
                )
                atualizar = st.form_submit_button("Salvar alterações")

            if atualizar:
                if not nome.strip() or not categoria.strip():
                    st.error("Preencha o nome e a categoria.")
                else:
                    with conectar() as conexao:
                        conexao.execute(
                            """
                            UPDATE produtos
                            SET nome = ?, categoria = ?, quantidade = ?, valor_unitario = ?
                            WHERE id = ?
                            """,
                            (nome.strip(), categoria.strip(), quantidade, valor, id_produto),
                        )
                    st.toast("Estoque atualizado!", icon="✅")
                    st.rerun()

    elif pagina == "Excluir produto":
        st.subheader("🗑️ Remover produto")
        if not produtos:
            st.info("A despensa já está vazia.")
        else:
            id_produto = st.selectbox(
                "Produto",
                [produto["id"] for produto in produtos],
                format_func=lambda id_produto: next(
                    produto["nome"] + f" (ID {id_produto})"
                    for produto in produtos
                    if produto["id"] == id_produto
                ),
            )
            produto = obter_produto(id_produto)
            st.warning(
                f"Você está prestes a excluir **{produto['nome']}**. "
                "Esta ação não pode ser desfeita."
            )
            confirmar = st.checkbox("Confirmo que quero excluir este produto")
            if st.button("Excluir produto", type="primary", disabled=not confirmar):
                with conectar() as conexao:
                    conexao.execute(
                        "DELETE FROM produtos WHERE id = ?",
                        (id_produto,),
                    )
                st.toast("Produto removido da despensa.", icon="✅")
                st.rerun()


if __name__ == "__main__":
    main()
