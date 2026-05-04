# AI API Demo HTML Dev

## Descrição

API serverless para servir interfaces HTML de demonstração da API de IA do projeto Radio Memory. Esta aplicação utiliza **AWS Chalice** para criar endpoints que recuperam e servem arquivos HTML de um repositório remoto no GitHub.

## Propósito

A aplicação foi desenvolvida para fornecer uma interface web interativa para demonstração e visualização de resultados da API de IA, permitindo testes e validação de funcionalidades em ambiente de desenvolvimento.

## Estrutura do Projeto

```
ai-api-demo-html-dev/
├── app.py              # Arquivo principal da aplicação Chalice
├── requirements.txt    # Dependências do projeto
├── dockerfile          # Configuração para containerização Docker
└── out.json           # Arquivo de saída/configuração
```

## Dependências

As dependências necessárias estão listadas em `requirements.txt`:

- **requests**: Biblioteca para fazer requisições HTTP
- **chalice**: Framework para construir aplicações serverless na AWS
- **beautifulsoup4**: Parser HTML para manipulação e renderização de documentos HTML

## Endpoints da API

### 1. `/html` (GET)
**Descrição**: Retorna a interface HTML de produção

- **URL remota**: `https://raw.githubusercontent.com/Radio-Memory/radiomemory-ai-api-demo/master/main.html`
- **Tipo de resposta**: `text/html`
- **Método**: GET

**Exemplo de uso**:
```bash
curl http://localhost:8000/html
```

### 2. `/dev-html` (GET)
**Descrição**: Retorna a interface HTML de desenvolvimento

- **URL remota**: `https://raw.githubusercontent.com/Radio-Memory/radiomemory-ai-api-demo/dev/vis/main.html`
- **Tipo de resposta**: `text/html`
- **Método**: GET

**Exemplo de uso**:
```bash
curl http://localhost:8000/dev-html
```

## Funcionamento

1. O cliente faz uma requisição GET para um dos endpoints
2. A aplicação recupera o arquivo HTML da URL remota no GitHub
3. O HTML é processado com BeautifulSoup para garantir integridade
4. A resposta é retornada com o header `Content-Type: text/html`
5. O navegador renderiza a interface

## Como Executar

### Localmente com Chalice

1. **Instale as dependências**:
```bash
pip install -r requirements.txt
```

2. **Inicie o servidor de desenvolvimento**:
```bash
chalice local
```

O servidor estará disponível em `http://localhost:8000`

3. **Acesse os endpoints**:
- Produção: `http://localhost:8000/html`
- Desenvolvimento: `http://localhost:8000/dev-html`

### Com Docker

1. **Construa a imagem Docker**:
```bash
docker build -t ai-api-demo-html-dev -f dockerfile .
```

2. **Execute o container**:
```bash
docker run -p 8000:8000 ai-api-demo-html-dev
```

## Deployment na AWS

Para fazer deploy na AWS Lambda:

```bash
chalice deploy
```

A aplicação será hospedada no API Gateway da AWS e poderá ser acessada através de uma URL pública.

## Configuração

A aplicação utiliza a configuração padrão do Chalice. Para modificações avançadas, edite o arquivo `app.py` conforme necessário.

## Observações Importantes

- A aplicação depende de conectividade com o GitHub para recuperar os arquivos HTML
- O HTML é renderizado como-está, sem validações adicionais
- Ideal para ambiente de desenvolvimento e testes
- Em produção, considere adicionar cache e tratamento de erros mais robusto

## Licença

Conforme definido nos arquivos da aplicação.

## Contato

Para dúvidas sobre a configuração ou funcionamento, consulte a documentação do Chalice: https://aws.github.io/chalice/
