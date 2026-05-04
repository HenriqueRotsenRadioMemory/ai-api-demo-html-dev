# Usar a imagem base oficial do AWS Lambda para Python
FROM public.ecr.aws/lambda/python:3.10

# Copiar o arquivo de dependências
COPY requirements.txt .

# Instalar as dependências
RUN pip install -r requirements.txt

# Copiar o código da aplicação (app.py) para o diretório de trabalho do Lambda
COPY app.py ${LAMBDA_TASK_ROOT}

# Configurar o Handler do Chalice
# No Chalice, o objeto 'app' dentro de 'app.py' contém o handler do Lambda
CMD [ "app.app" ]