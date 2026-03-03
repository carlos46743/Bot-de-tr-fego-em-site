# 1. Instalar dependências
pkg update && pkg upgrade -y
pkg install python python-pip -y

# 2. Instalar bibliotecas Python
pip install requests beautifulsoup4 stem selenium

# 3. Baixar ou criar o script (já está no arquivo bot_humano.py)
# (copie o conteúdo do código para o arquivo)

# 4. Criar arquivo de URLs
nano urls.txt

# 5. Executar o bot
python bot_humano.py

# 6. No menu, escolher opção 2 (arquivo de texto)
# 7. Selecionar urls.txt
# 8. Escolher comportamento
# 9. Escolher timing