# Documentação do app.py - AI API Demo HTML Dev

## Descrição Geral

O arquivo `app.py` é a aplicação principal que implementa uma API Chalice (framework serverless da AWS) para servir arquivos HTML dinamicamente a partir de repositórios remotos.

## Imports

```python
import requests              # Para fazer requisições HTTP
from chalice import Chalice, Response  # Framework AWS Chalice
from bs4 import BeautifulSoup    # Parser HTML
```

## Inicialização da Aplicação

```python
app = Chalice(app_name='myproject')
```

Cria instância da aplicação Chalice chamada 'myproject'.

## Endpoints

### 1. `/html` - Endpoint de Produção

```python
@app.route('/html')
def serve_html():
```

**Funcionalidade**:
- Recupera arquivo HTML da branch `master` do repositório
- URL: `https://raw.githubusercontent.com/Radio-Memory/radiomemory-ai-api-demo/master/main.html`
- Processa com BeautifulSoup
- Retorna com header `Content-Type: text/html`

**Fluxo**:
1. Faz requisição GET para URL remota
2. Parse com BeautifulSoup
3. Converte para string
4. Define headers HTTP apropriados
5. Retorna Response com HTML

### 2. `/dev-html` - Endpoint de Desenvolvimento

```python
@app.route('/dev-html')
def serve_dev_html():
```

**Funcionalidade**:
- Recupera arquivo HTML da branch `dev` do repositório
- URL: `https://raw.githubusercontent.com/Radio-Memory/radiomemory-ai-api-demo/dev/vis/main.html`
- Segue mesmo processo do endpoint de produção

**Diferenças**:
- Branch diferente (`dev` vs `master`)
- Caminho diferente (`dev/vis/main.html`)
- Ideal para testar mudanças antes do merge para produção

## Padrão de Implementação

Ambos endpoints seguem o mesmo padrão:

```
Requisição HTTP (GET)
         ↓
requests.get(url)
         ↓
BeautifulSoup.parse()
         ↓
Converte para String
         ↓
Define Headers HTML
         ↓
Response com corpo HTML
```

## Response

Todos os endpoints retornam:

```python
Response(
    body=rendered_html,           # Conteúdo HTML renderizado
    headers={'Content-Type': 'text/html'}  # Header de conteúdo
)
```

## Exemplo de Uso

### Via cURL

```bash
# Produção
curl http://localhost:8000/html

# Desenvolvimento
curl http://localhost:8000/dev-html
```

### Via Python

```python
import requests

# Produção
response = requests.get('http://localhost:8000/html')
print(response.text)

# Desenvolvimento
response = requests.get('http://localhost:8000/dev-html')
print(response.text)
```

### Via JavaScript

```javascript
// Fetch produção
fetch('/html')
  .then(response => response.text())
  .then(html => document.body.innerHTML = html);

// Fetch desenvolvimento
fetch('/dev-html')
  .then(response => response.text())
  .then(html => document.body.innerHTML = html);
```

## Tratamento de Erros

**Situações não tratadas explicitamente**:
- Conexão falha com GitHub
- Arquivo não encontrado (404)
- Erro de parsing HTML
- Timeout de requisição

**Recomendação**: Adicione try-except para produção

```python
@app.route('/html')
def serve_html():
    try:
        r = requests.get(url, timeout=5)
        r.raise_for_status()  # Lança exceção para status codes 4xx/5xx
        soup = BeautifulSoup(r.content, 'html.parser')
        rendered_html = str(soup)
        headers = {'Content-Type': 'text/html'}
        return Response(body=rendered_html, headers=headers)
    except requests.RequestException as e:
        return Response(body=f'Erro: {str(e)}', headers={'Content-Type': 'text/plain'}, 
                       status_code=503)
```

## Melhorias Sugeridas

1. **Adicionar Cache**
   - Cache de resposta por tempo (ex: 5 minutos)
   - Reduce requisições ao GitHub

2. **Tratamento de Erros Robusto**
   - Try-except com mensagens amigáveis
   - Status codes HTTP apropriados

3. **Validação**
   - Validar URLs antes de requisições
   - Verificar tamanho do HTML retornado

4. **Logging**
   - Registrar requisições
   - Monitorar falhas

5. **Autenticação**
   - API Key para endpoints
   - Proteção contra abuso

## Deployment

### Local
```bash
chalice local
```

### AWS Lambda
```bash
chalice deploy
```

## Dependências

- `requests`: Requisições HTTP
- `chalice`: Framework serverless AWS
- `beautifulsoup4`: Parsing HTML

---

**Versão**: 1.0  
**Última atualização**: Maio de 2026
