import pandas as pd
import os
import tkinter as tk
from tkinter import filedialog
import webbrowser
import time
from urllib.parse import quote

# ==========================================
# PARTE 1: AS FUNÇÕES DO LEITOR (Estava no leitor.py)
# ==========================================

def selecionar_arquivo():
    """Abre a janela para o usuário escolher o arquivo"""
    root = tk.Tk()
    root.withdraw() # Esconde a janela principal cinza
    
    # Força a janela a aparecer no topo
    root.attributes('-topmost', True)
    
    caminho = filedialog.askopenfilename(
        title="Selecione a planilha de alunos",
        filetypes=[("Planilhas", "*.xlsx *.xls *.csv *.ods")]
    )
    root.destroy()
    return caminho

def carregar_dados(caminho_arquivo):
    """Lê o arquivo e devolve a tabela de dados"""
    if not caminho_arquivo:
        return None

    _, extensao = os.path.splitext(caminho_arquivo)
    extensao = extensao.lower()

    try:
        if extensao == '.csv':
            try:
                return pd.read_csv(caminho_arquivo, encoding='utf-8', sep=',')
            except UnicodeDecodeError:
                return pd.read_csv(caminho_arquivo, encoding='latin-1', sep=';')
        elif extensao == '.xlsx':
            return pd.read_excel(caminho_arquivo, engine='openpyxl')
        elif extensao == '.xls':
            return pd.read_excel(caminho_arquivo, engine='xlrd')
        elif extensao == '.ods':
            return pd.read_excel(caminho_arquivo, engine='odfpy')
    except Exception as e:
        print(f"Erro ao ler arquivo: {e}")
        return None

# ==========================================
# PARTE 2: O CÓDIGO DO WHATSAPP (Seu código principal)
# ==========================================

# --- Configurações ---
NOME_COLUNA_TELEFONE = "Telefone"  # Verifique se está igual na sua planilha
# NOME_COLUNA_NOME = "Nome"          # Opcional
LINK_GRUPO = "https://chat.whatsapp.com/SEU_COhttps://chat.whatsapp.com/LdmG4snNpaP6GhMw4iDwuODIGO_AQUI"

print("--- INICIANDO AUTOMAÇÃO ---")
print("Por favor, selecione a planilha na janela que vai abrir...")

# Chama a função que criamos ali em cima (sem precisar importar)
caminho_arquivo = selecionar_arquivo()

if not caminho_arquivo:
    print("Nenhum arquivo foi selecionado. Encerrando.")
    exit()

print(f"Arquivo selecionado: {caminho_arquivo}")
df = carregar_dados(caminho_arquivo)

if df is None:
    print("Erro ao ler a planilha.")
    exit()

# Verifica se a coluna existe
if NOME_COLUNA_TELEFONE not in df.columns:
    print(f"ERRO: A coluna '{NOME_COLUNA_TELEFONE}' não existe na planilha.")
    print(f"As colunas que eu achei foram: {list(df.columns)}")
    print("Corrija o nome na planilha ou mude a variável NOME_COLUNA_TELEFONE no código.")
    exit()

print(f"Sucesso! Encontrados {len(df)} contatos para processar.")

# Loop de envio
for index, linha in df.iterrows():
    celular_bruto = str(linha[NOME_COLUNA_TELEFONE])
    
    # Limpa o número (deixa só digitos)
    celular_limpo = "".join(filter(str.isdigit, celular_bruto))
    
    # Se o número for pequeno (ex: 11999999999), adiciona o 55 do Brasil
    if len(celular_limpo) >= 10 and len(celular_limpo) <= 11:
        celular_limpo = "55" + celular_limpo
    
    # Pega o nome para personalizar (se existir)
    if NOME_COLUNA_NOME in df.columns:
        nome = linha[None]
        msg = f"Olá {caro aluno}! Sou Tutor Pedagógico aqui na Unicesumar. Segue o link do grupo: {https://chat.whatsapp.com/LdmG4snNpaP6GhMw4iDwuO}"
    
    msg_codificada = quote(msg)
    link_api = f"https://web.whatsapp.com/send?phone={celular_limpo}&text={msg_codificada}"
    
    print(f"Abrindo conversa para: {celular_limpo}")
    webbrowser.open(link_api)
    
    # Pausa para carregar (ajuste se necessário)
    time.sleep(10)

print("Finalizado! Verifique as abas.")