# 🎵 Android YT Downloader

Aplicação desenvolvida em Python para download e gerenciamento de músicas e vídeos do YouTube, utilizando uma interface web simples e intuitiva.

O projeto permite realizar downloads de conteúdos individuais e playlists, além de organizar os arquivos baixados em diretórios locais.

## ✨ Funcionalidades

- 🎧 Download de músicas do YouTube.
- 📹 Download de vídeos.
- 📃 Download de playlists completas.
- 📁 Organização dos arquivos baixados.
- 🌐 Interface web para interação com a aplicação.
- 🎨 Interface personalizada com HTML e CSS.

## 🛠️ Tecnologias utilizadas

- **Python** – Linguagem principal.
- **Flask** – Desenvolvimento da aplicação web.
- **HTML5** – Estrutura das páginas.
- **CSS3** – Estilização da interface.

## 📂 Estrutura do projeto

```text
Android YT Downloader/
│
├── build/                  # Arquivos temporários de compilação
│
├── musicas/                # Diretório de músicas
│
├── static/
│   ├── musicas/            # Arquivos estáticos relacionados às músicas
│   ├── ICONDOWNLOAD.ico    # Ícone da aplicação
│   └── styles.css          # Estilos da interface
│
├── templates/
│   ├── index.html          # Página principal
│   └── lista_de_musicas.html # Listagem de músicas
│
├── app1.py                 # Arquivo principal da aplicação
├── requirements.txt        # Dependências do projeto
├── YouTubeDown.spec        # Configuração do PyInstaller
└── .gitignore
```

## 🚀 Como executar

### 1. Clonar o repositório

```bash
git clone https://github.com/Gilson2/Gilson2-YT-Download-MP.git
```

### 2. Acessar o diretório

```bash
cd "Android YT Downloader"
```

### 3. Instalar as dependências

Certifique-se de possuir o Python instalado e execute:

```bash
pip install -r requirements.txt
```

### 4. Executar a aplicação

```bash
python app1.py
```

Após iniciar a aplicação, acesse o endereço local disponibilizado pelo Flask no terminal ou aguarde a inicialização da interface na tela.



## 📌 Observações

- Os arquivos baixados são armazenados localmente.
- A disponibilidade dos downloads depende do acesso ao YouTube e das condições da conexão com a internet.
- Mantenha as dependências atualizadas para evitar problemas de compatibilidade.

## 👨‍💻 Desenvolvimento

Projeto desenvolvido com o objetivo de praticar desenvolvimento Python, automação de tarefas e integração entre aplicações desktop e interfaces web.

---

**Android YT Downloader** – Download e organização de músicas e vídeos de forma simples e prática. 🎶
