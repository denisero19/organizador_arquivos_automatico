# 📁 Organizador de Arquivos Automático

Bem-vindo ao **Organizador de Arquivos Automático**! 🚀 Este é um script Python simples e eficiente para organizar arquivos em um diretório com base em suas extensões. Ele cria pastas automaticamente e move os arquivos para os locais apropriados, facilitando a manutenção e a organização do seu espaço de trabalho. 🗂️

## ✨ Funcionalidades

- **Organização Inteligente**: Classifica arquivos por tipo (PDFs, Imagens, Documentos) com base em suas extensões. 📄🖼️
- **Criação Automática de Pastas**: Gera pastas necessárias se elas não existirem. 📂
- **Movimentação Segura**: Move arquivos para as pastas correspondentes sem sobrescrever. 🔄
- **Feedback Visual**: Exibe mensagens no console para cada arquivo movido. 💬
- **Compatibilidade**: Funciona em qualquer diretório especificado. 🌍

## 🛠️ Requisitos

- **Python 3.x** instalado no seu sistema. 🐍
- Módulos padrão: `os` e `shutil` (já incluídos no Python). ✅

## 📦 Instalação

1. Clone ou baixe o repositório. 📥
2. Certifique-se de que o arquivo `app.py` está no seu diretório de trabalho. 📍

## 🚀 Como Usar

1. Execute o script Python diretamente:  
   ```bash
   python app.py
   ```
   Isso organizará os arquivos no diretório atual (`os.getcwd()`). 🏠

2. Para organizar um diretório específico, modifique a última linha do código:  
   ```python
   diretorio = "/caminho/para/seu/diretorio"  # Substitua pelo caminho desejado
   organizar_arquivos(diretorio)
   ```
   Em seguida, execute novamente. 🔧

## 📋 Exemplo de Uso

Suponha que você tenha os seguintes arquivos no diretório:  
- `documento.pdf`  
- `foto.jpg`  
- `planilha.xlsx`  
- `nota.txt`  

Após executar o script, eles serão organizados assim:  
- 📁 **PDFs/**: `documento.pdf`  
- 📁 **Imagens/**: `foto.jpg`  
- 📁 **Documentos/**: `planilha.xlsx`, `nota.txt`  

Saída no console:  
```
Arquivo 'documento.pdf' movido para a pasta 'PDFs'.
Arquivo 'foto.jpg' movido para a pasta 'Imagens'.
Arquivo 'planilha.xlsx' movido para a pasta 'Documentos'.
Arquivo 'nota.txt' movido para a pasta 'Documentos'.
```

## 🏗️ Estrutura do Código

O script é composto por uma função principal:  

- **`organizar_arquivos(caminho)`**:  
  - Define um dicionário de extensões e pastas. 📚  
  - Cria pastas se necessário. 🛠️  
  - Itera pelos arquivos, obtém a extensão e move para a pasta correta. 🔄  

## ⚠️ Avisos

- O script ignora subdiretórios (não os move). 🚫  
- Certifique-se de ter permissões de escrita no diretório. 🔑  
- Faça backup dos arquivos antes de executar, caso haja dúvidas. 💾  

## 🤝 Contribuição

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues ou pull requests. 💡  
- Adicione mais extensões ao dicionário. ➕  
- Melhore a lógica de organização. 🔍  

## 📄 Licença

Este projeto é de código aberto. Use e modifique à vontade! 🌟  

---

Feito com ❤️ por um programador Python sênior. Se tiver dúvidas, abra uma issue! 😊
