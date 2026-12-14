# Estoque da Cantina

Aplicativo Streamlit para cadastrar e acompanhar os produtos da cantina.

## Executar localmente

```bash
python -m pip install -r requirements.txt
python -m streamlit run main.py
```

O SQLite `cantina.db` é criado automaticamente ao iniciar o aplicativo.
Esse arquivo contém os dados locais e é ignorado pelo Git.

## Publicar no Streamlit Community Cloud

1. Envie `main.py`, `requirements.txt`, `.gitignore` e `README.md` para um repositório no GitHub.
2. Entre em [share.streamlit.io](https://share.streamlit.io/) e escolha **Create app**.
3. Selecione o repositório e a branch, informe `main.py` como arquivo principal e faça o deploy.
4. Compartilhe o endereço gerado pelo Streamlit.

O Community Cloud instala as dependências listadas em `requirements.txt`.

## Aviso sobre o banco temporário

Na versão online, o banco SQLite fica no disco temporário do aplicativo. Os dados
podem ser perdidos quando o app reiniciar, for reconstruído ou redeployado.
Como o arquivo do banco não é enviado ao Git, a versão online começa com o
estoque vazio. Todos os visitantes do mesmo app compartilham esse estoque e
podem cadastrar, alterar ou excluir produtos. Use esta configuração como
protótipo; não guarde informações sensíveis nela.
