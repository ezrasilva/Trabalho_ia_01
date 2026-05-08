#!/bin/bash
echo "Iniciando API Python..."
echo "Python version: $(python --version)"
echo "Conteúdo do diretório:"
ls -la /app/
echo "Tentando importar flask..."
python -c "import flask; print('Flask OK')"
echo "Iniciando servidor Flask..."
python -u api.py
