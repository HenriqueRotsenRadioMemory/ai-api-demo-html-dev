# Índice de Documentação - AI API Demo HTML Dev

## 📚 Documentação Disponível

### Para Começar Rápido
- **[GUIA_RAPIDO.md](GUIA_RAPIDO.md)** - Iniciar em 5 minutos
  - Instalação rápida
  - Comandos essenciais
  - Troubleshooting básico

### Documentação Principal
- **[README.md](README.md)** - Documentação Completa
  - Descrição do projeto
  - Estrutura do projeto
  - Como executar e fazer deploy
  - Observações importantes

### Documentação de Código
- **[DOCUMENTACAO_APP.md](DOCUMENTACAO_APP.md)** - Análise Detalhada do `app.py`
  - Entender cada função
  - Fluxo de execução
  - Exemplos de uso
  - Sugestões de melhorias

## 🎯 Fluxo de Aprendizado Recomendado

1. **Se você é iniciante**: Leia [GUIA_RAPIDO.md](GUIA_RAPIDO.md)
2. **Se você quer entender o projeto**: Leia [README.md](README.md)
3. **Se você quer modificar o código**: Leia [DOCUMENTACAO_APP.md](DOCUMENTACAO_APP.md)

## 📋 Recursos Rápidos

### Dependências
```bash
pip install -r requirements.txt
```

### Executar Localmente
```bash
chalice local
```

### Deploy
```bash
# Docker
docker build -t ai-api-demo .
docker run -p 8000:8000 ai-api-demo

# AWS
chalice deploy
```

## 🔗 Endpoints

| Path | Descrição |
|------|-----------|
| `/html` | Interface HTML de produção |
| `/dev-html` | Interface HTML de desenvolvimento |

## 💡 Dicas Importantes

- ✅ Sempre instale dependências primeiro
- ✅ Use `chalice local` para testar antes de fazer deploy
- ✅ Verifique conectividade com GitHub
- ⚠️ Tratamento de erros é limitado - adicione validações para produção

## ❓ Perguntas Frequentes

**P: Como testar a API?**  
R: Use `chalice local` e acesse `http://localhost:8000/html` no navegador

**P: Posso customizar as URLs?**  
R: Sim, edite `app.py` e altere as URLs remotas

**P: Como fazer deploy?**  
R: Use `chalice deploy` para AWS Lambda ou `docker build` para Docker

## 📞 Suporte

Para dúvidas sobre Chalice: https://aws.github.io/chalice/

---

**Última atualização**: Maio de 2026
