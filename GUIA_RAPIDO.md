# Guia Rápido - AI API Demo HTML Dev

## O que é?

Uma API serverless que serve interfaces HTML de demonstração através de endpoints HTTP.

## Início Rápido

### 1. Instalação
```bash
cd ai-api-demo-html-dev
pip install -r requirements.txt
```

### 2. Executar Localmente
```bash
chalice local
```

### 3. Testar
```bash
# Interface de produção
curl http://localhost:8000/html

# Interface de desenvolvimento
curl http://localhost:8000/dev-html
```

## Arquivos Principais

| Arquivo | Descrição |
|---------|-----------|
| `app.py` | Aplicação Chalice com os endpoints da API |
| `requirements.txt` | Dependências: requests, chalice, beautifulsoup4 |
| `dockerfile` | Configuração para deploy em container Docker |

## Endpoints

```
GET  /html       → Interface HTML de produção
GET  /dev-html   → Interface HTML de desenvolvimento
```

## Deploy

```bash
# AWS Lambda
chalice deploy

# Docker
docker build -t api-demo .
docker run -p 8000:8000 api-demo
```

## Troubleshooting

| Problema | Solução |
|----------|---------|
| Porta 8000 em uso | Mude a porta: `chalice local --port 8001` |
| Erro de conexão | Verifique acesso à internet (GitHub) |
| HTML não renderiza | Valide URL remota no GitHub |

## Próximos Passos

1. Customizar a URL do repositório em `app.py`
2. Adicionar novos endpoints conforme necessário
3. Implementar cache para melhor performance
4. Adicionar autenticação e validações

---

Para documentação completa, veja [README.md](README.md)
