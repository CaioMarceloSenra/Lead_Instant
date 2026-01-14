import pandas as pd
import os
import tkinter as tk
from tkinter import filedialog

# --- 1. Definição da Função (A "Ferramenta") ---
def ler_planilha(caminho_arquivo):
    """
    Lê um arquivo de planilha e retorna um DataFrame do Pandas.
    Suporta: CSV, XLSX, XLS, ODS.
    """
    # Verificar se o arquivo existe
    if not os.path.exists(caminho_arquivo):
        return f"Erro: O arquivo '{caminho_arquivo}' não foi encontrado."

    # Obter a extensão do arquivo
    _, extensao = os.path.splitext(caminho_arquivo)
    extensao = extensao.lower()

    try:
        # Lógica de seleção baseada na extensão
        if extensao == '.csv':
            try:
                # Tenta utf-8 (padrão moderno)
                df = pd.read_csv(caminho_arquivo, encoding='utf-8', sep=',')
            except UnicodeDecodeError:
                # Tenta latin-1 (comum no Excel em português)
                df = pd.read_csv(caminho_arquivo, encoding='latin-1', sep=';')
                
        elif extensao == '.xlsx':
            df = pd.read_excel(caminho_arquivo, engine='openpyxl')
            
        elif extensao == '.xls':
            df = pd.read_excel(caminho_arquivo, engine='xlrd')
            
        elif extensao == '.ods':
            df = pd.read_excel(caminho_arquivo, engine='odfpy')
            
        else:
            return f"Erro: Formato '{extensao}' não suportado."

        return df

    except Exception as e:
        return f"Ocorreu um erro ao ler o arquivo: {str(e)}"

# --- 2. O Programa Principal (A Execução) ---

# Configuração da janela (esconde a janela principal cinza do Tkinter)
root = tk.Tk()
root.withdraw()

print("Abrindo janela de seleção de arquivo...")

# Abre a janela pop-up para escolher o arquivo
caminho_arquivo = filedialog.askopenfilename(
    title="Selecione a planilha",
    filetypes=[("Planilhas", "*.xlsx *.xls *.csv *.ods")]
)

# Verifica se o usuário selecionou algo (ou se cancelou)
if caminho_arquivo:
    print(f"Arquivo selecionado: {caminho_arquivo}")
    
    # Chama a função que definimos lá em cima
    resultado = ler_planilha(caminho_arquivo)

    # Verifica se o resultado é uma tabela (sucesso) ou texto (erro)
    if isinstance(resultado, pd.DataFrame):
        print("\n--- SUCESSO! ---")
        print(f"Total de linhas: {len(resultado)}")
        print("Primeiras 5 linhas:")
        print(resultado.head())
    else:
        print("\n--- ERRO ---")
        print(resultado)
else:
    print("Nenhum arquivo foi selecionado.")

# (Opcional) Isso impede que a janela feche sozinha se você rodar clicando duas vezes no arquivo
input("\nPressione Enter para sair...")