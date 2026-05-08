# Trabalho de IA - Hill Climbing com N8N

## 📋 Descrição

Este projeto implementa um algoritmo **Hill Climbing (Steepest Ascent com Random Restart)** para resolver o problema das 8 Rainhas, orquestrado através da plataforma **n8n**.

A solução usa:
- **API Python (Flask)**: Backend que executa o algoritmo de Hill Climbing
- **n8n**: Orquestrador para parameterizar e executar múltiplas rodadas do algoritmo
- **Docker Compose**: Para containerizar e gerenciar os serviços

---

## 🚀 Como Rodar

### Pré-requisitos

- **Docker** instalado ([Download](https://www.docker.com/products/docker-desktop))
- **Docker Compose** instalado (geralmente vem com Docker Desktop)
- **Git** (opcional, para clonar o repositório)

### Passo 1: Clone ou baixe o projeto

```bash
cd /caminho/do/projeto
```

### Passo 2: Inicie os containers

```bash
docker-compose up -d
```

Isso vai:
- ✅ Construir a imagem Docker da API Python
- ✅ Iniciar a API Python na porta **5000**
- ✅ Iniciar o n8n na porta **5678**

### Passo 3: Aguarde a inicialização

Aguarde ~10-15 segundos para os serviços ficarem prontos:

```bash
# Ver status dos containers
docker-compose ps

# Ver logs em tempo real (Ctrl+C para sair)
docker-compose logs -f
```

### Passo 4: Acesse o n8n

Abra seu navegador e vá para:

```
http://localhost:5678
```

---

## 🔧 Configuração no n8n

### Opção 1: Importar Workflow Pronto ⚡ (RECOMENDADO)

1. Vá para o n8n: `http://localhost:5678`
2. Clique em **"+"** para criar um novo workflow
3. Procure por **"Settings"** (engrenagem) no topo à direita
4. Clique em **"Import workflow"**
5. Selecione o arquivo **`Trabalho de ia.json`** deste projeto
6. Clique em **"Import"**
7. Agora é só executar! 🚀

O workflow já vem configurado com:
- ✅ HTTP Request apontando para a API
- ✅ Loop para executar N vezes
- ✅ Parâmetros corretos

---

### Opção 2: Configurar Manualmente

#### 1. Criar um novo Workflow

1. Clique em **"+ New Workflow"** no n8n
2. Nomeie seu workflow

#### 2. Adicionar o nó HTTP Request

3. Clique no ícone **"+"** para adicionar um nó
4. Procure por **"HTTP Request"**
5. Configure assim:

| Campo | Valor |
|-------|-------|
| **Method** | `POST` |
| **URL** | `http://ia_python_api:5000/executar` |
| **Body** | JSON com parâmetros (veja abaixo) |

### 3. Configurar o Body (Parâmetros)

```json
{
  "execucoes": 15,
  "limite_reinicios": 100,
  "limite_iteracoes": 1000,
  "variante": "Steepest Ascent com Random Restart"
}
```

**Parâmetros disponíveis:**

| Parâmetro | Tipo | Descrição | Padrão |
|-----------|------|-----------|--------|
| `execucoes` | número | Quantas vezes rodar o algoritmo | 15 |
| `limite_reinicios` | número | Máximo de reinícios para evitar ótimos locais | 100 |
| `limite_iteracoes` | número | Máximo de iterações por execução | 1000 |
| `variante` | texto | Nome da variante do algoritmo | "Steepest Ascent com Random Restart" |

### 4. Testar a Requisição

1. Clique em **"Test"** (ou execute o workflow)
2. Você verá a resposta JSON da API com os resultados

### 5. Salvar em arquivo CSV

Para exportar os resultados em CSV:

1. Adicione um nó **"Function"** após o HTTP Request
2. Converta a resposta JSON em CSV
3. Use um nó **"Write Binary File"** para salvar em `/arquivos` (pasta mapeada no Docker)

---

## 📊 Exemplo de Resposta da API

```json
[
  {
    "Execução": 1,
    "Configuração Inicial": "[4, 3, 7, 7, 0, 0, 3, 3]",
    "Configuração Final (Solução)": "[5, 2, 0, 7, 4, 1, 3, 6]",
    "Iterações até parada": 36,
    "Reinícios (Ótimos Locais)": 10,
    "Tempo de Execução (s)": 0.0535,
    "Valor Final da Função Objetivo (h)": 0,
    "Sucesso ou Falha": "Sucesso",
    "Variante": "Steepest Ascent com Random Restart"
  }
]
```

---

## 🗂️ Estrutura do Projeto

```
.
├── api.py                    # Implementação do algoritmo (Flask)
├── requirements.txt          # Dependências Python
├── Dockerfile               # Configuração do container da API
├── docker-compose.yml       # Orquestração dos containers
├── entrypoint.sh            # Script de inicialização da API
├── README.md                # Este arquivo
├── .gitignore               # Arquivos ignorados pelo Git
├── Trabalho de ia.json      # 📄 Workflow pronto para importar no n8n
├── n8n_dados/               # Dados persistentes do n8n (ignorado)
└── arquivos_saida/          # Pasta para outputs (ignorado)
```

### 📋 Arquivos Ignorados pelo .gitignore

- `n8n_dados/` - Dados persistentes do n8n (gerados automaticamente)
- `arquivos_saida/` - Resultados/CSVs gerados (outputs)
- `*.csv` - Arquivos CSV
- `__pycache__/` - Cache Python
- `.env` - Variáveis de ambiente
- `*.log` - Arquivos de log
- `.vscode/`, `.idea/` - Configurações de IDE
- Outros arquivos temporários

---

## 📤 Arquivo de Workflow (Trabalho de ia.json)

O arquivo **`Trabalho de ia.json`** é um workflow completo pronto para usar. Ele contém:

### Nós do Workflow:
1. **Manual Trigger** - Inicia o workflow manualmente
2. **Code (JavaScript)** - Gera lista com N execuções
3. **Loop Over Items** - Itera sobre cada execução
4. **HTTP Request** - Chama a API Python
5. **Results** - Coleta os resultados

### Como Usar:

**Opção A:** Importar direto no n8n (recomendado)
```bash
1. Abra http://localhost:5678
2. Menu (≡) → Import → Selecione "Trabalho de ia.json"
3. Clique em "Execute"
```

**Opção B:** Exportar seu próprio workflow
```bash
1. No n8n, após criar/editar um workflow
2. Clique em "..." (menu) → "Download"
3. Salve o arquivo .json
4. Compartilhe com outros!
```

---

## 🛑 Parar os Containers

```bash
# Parar sem remover
docker-compose stop

# Parar e remover
docker-compose down

# Remover tudo incluindo volumes
docker-compose down -v
```

---

## 📝 Troubleshooting

### ❌ "Connection refused" no n8n

**Solução:** Use `http://ia_python_api:5000` e não `localhost:5000`

Os nomes dos serviços Docker são:
- API Python: `ia_python_api`
- n8n: `n8n_orquestrador`

### ❌ "Permission denied" ao iniciar

```bash
# Dar permissões às pastas
sudo chmod -R 777 n8n_dados arquivos_saida
```

### ❌ Containers ficam em "Restarting"

```bash
# Ver logs de erro
docker-compose logs ia_api

# Reconstruir sem cache
docker build --no-cache -t trab1-ia_api .
docker-compose down
docker-compose up -d
```

### ❌ Porta 5000 ou 5678 já está em uso

Mude as portas no `docker-compose.yml`:

```yaml
ia_api:
  ports:
    - "5001:5000"  # 5001 no host, 5000 no container

n8n:
  ports:
    - "5679:5678"  # 5679 no host, 5678 no container
```

---

## 🧪 Testes Manuais

### Testar a API diretamente via cURL

```bash
curl -X POST http://localhost:5000/executar \
  -H "Content-Type: application/json" \
  -d '{"execucoes": 5}'
```

### Verificar se os containers estão rodando

```bash
docker-compose ps
```

### Ver logs de um container específico

```bash
docker-compose logs -f ia_api    # Logs da API
docker-compose logs -f n8n       # Logs do n8n
```

---

## 📚 Referências

- [Documentação n8n](https://docs.n8n.io/)
- [Docker Compose](https://docs.docker.com/compose/)
- [Flask](https://flask.palletsprojects.com/)
- [Problema das 8 Rainhas](https://en.wikipedia.org/wiki/Eight_queens_puzzle)

---

## 👤 Autor

Trabalho de IA - Hill Climbing e Orquestração com n8n

**Data:** Maio de 2026

---

## 📄 Licença

MIT
