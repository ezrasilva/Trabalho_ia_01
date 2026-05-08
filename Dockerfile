FROM python:3.10-slim

WORKDIR /app

# Copia os arquivos da sua pasta para dentro do contêiner
COPY requirements.txt .
COPY api.py .
COPY entrypoint.sh .

# Instala o Flask
RUN pip install --no-cache-dir -r requirements.txt

# Torna o script executável
RUN chmod +x entrypoint.sh

# Expõe a porta 5000 (onde a API vai rodar)
EXPOSE 5000

# Comando para iniciar o servidor
CMD ["./entrypoint.sh"]