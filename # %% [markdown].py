# %% [markdown]
# Automação em Python

# %% [markdown]
# Organizador de Diretórios e Arquivos

# %%
import os
import shutil

# %% [markdown]
# Criar uma função que organiza os arquivos e diretórios

# %%
def organizar_arquivos(caminho):
    extensoes_pastas = {
        '.pdf': 'PDFs',
        '.jpg': 'Imagens',
        '.jpeg': 'Imagens',
        '.png': 'Imagens',
        '.doc': 'Documentos',
        '.docx': 'Documentos',
        '.txt': 'Documentos',
        '.xls': 'Documentos',
        '.xlsx': 'Documentos',
    }
      
    # Criar estruturas de pastas
    for pasta in set(extensoes_pastas.values()):
        caminho_pasta = os.path.join(caminho, pasta)
        if not os.path.exists(caminho_pasta):
            os.makedirs(caminho_pasta)
            
    # Organizar Arquivos e Diretorios
    for arquivo in os.listdir(caminho):
        if os.path.isdir(os.path.join(arquivo)):
            continue
        
    # Obter a Extensão do Arquivo
    nome, extensao = os.path.splitext(arquivo)
    extensao.lower()
    
    # Mover Arquivos para as Pastas Correspondentes
    if extensao in extensoes_pastas:  
        pasta_destino = extensoes_pastas[extensao]
        origem = os.path.join(caminho, arquivo)  
        destino = os.path.join(caminho, pasta_destino, arquivo) 
        shutil.move(origem, destino)
        print(f"Arquivo '{arquivo}' movido para a pasta '{pasta_destino}'.") 

# %% [markdown]
# Criar a parte main

# %%
diretorio = os.getcwd()
organizar_arquivos(diretorio)


