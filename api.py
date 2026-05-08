import time
import random
from flask import Flask, request, jsonify

app = Flask(__name__)

def calcular_custo(estado):
    conflitos = 0
    tamanho = len(estado)
    for i in range(tamanho):
        for j in range(i + 1, tamanho):
            if estado[i] == estado[j]:
                conflitos += 1
            elif abs(i - j) == abs(estado[i] - estado[j]):
                conflitos += 1
    return conflitos

def gerar_vizinhos(estado):
    vizinhos = []
    tamanho = len(estado)
    for coluna in range(tamanho):
        for nova_linha in range(tamanho):
            if estado[coluna] != nova_linha:
                novo_estado = list(estado)
                novo_estado[coluna] = nova_linha
                vizinhos.append(novo_estado)
    return vizinhos

def hill_climbing_steepest_ascent(estado_inicial, limite_iteracoes):
    estado_atual = estado_inicial
    custo_atual = calcular_custo(estado_atual)
    iteracoes = 0

    while iteracoes < limite_iteracoes:
        vizinhos = gerar_vizinhos(estado_atual)
        melhor_vizinho = None
        menor_custo_vizinho = float('inf')

        for vizinho in vizinhos:
            custo_vizinho = calcular_custo(vizinho)
            if custo_vizinho < menor_custo_vizinho:
                menor_custo_vizinho = custo_vizinho
                melhor_vizinho = vizinho

        if menor_custo_vizinho >= custo_atual:
            break

        estado_atual = melhor_vizinho
        custo_atual = menor_custo_vizinho
        iteracoes += 1

    return estado_atual, custo_atual, iteracoes

def hill_climbing_random_restart(limite_reinicios, limite_iteracoes):
    iteracoes_totais = 0
    reinicios = 0
    tempo_inicio = time.time()
    
    primeiro_estado = [random.randint(0, 7) for _ in range(8)]
    estado_atual = primeiro_estado
    
    while reinicios < limite_reinicios:
        estado_final, custo_final, iteracoes = hill_climbing_steepest_ascent(estado_atual, limite_iteracoes)
        iteracoes_totais += iteracoes
        
        if custo_final == 0:
            break
            
        reinicios += 1
        estado_atual = [random.randint(0, 7) for _ in range(8)]

    tempo_execucao = time.time() - tempo_inicio

    return {
        "Configuração Inicial": str(primeiro_estado),
        "Configuração Final (Solução)": str(estado_final),
        "Iterações até parada": iteracoes_totais,
        "Reinícios (Ótimos Locais)": reinicios,
        "Tempo de Execução (s)": round(tempo_execucao, 4),
        "Valor Final da Função Objetivo (h)": custo_final,
        "Sucesso ou Falha": "Sucesso" if custo_final == 0 else "Falha"
    }

# --- ROTA HTTP (AGORA RODA SÓ 1 VEZ POR CHAMADA) ---
@app.route('/executar', methods=['POST'])
def executar():
    dados = request.get_json() or {}
    
    # O n8n vai mandar qual é o número dessa execução específica
    execucao_atual = dados.get('execucao_id', 1) 
    variante = dados.get('variante', 'Steepest Ascent com Random Restart')
    limite_reinicios = dados.get('limite_reinicios', 100)
    limite_iteracoes = dados.get('limite_iteracoes', 1000)

    # Roda o algoritmo apenas 1 vez
    resultado = hill_climbing_random_restart(limite_reinicios, limite_iteracoes)
    
    # Adiciona os parâmetros ao resultado final para ficar bonito na tabela
    resultado["Execução"] = execucao_atual
    resultado["Variante"] = variante

    return jsonify(resultado)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)