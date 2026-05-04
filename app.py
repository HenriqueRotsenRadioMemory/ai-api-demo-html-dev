import requests
from chalice import Chalice, Response
from bs4 import BeautifulSoup

app = Chalice(app_name='myproject')

@app.route('/html')
def serve_html():
    url = "https://raw.githubusercontent.com/Radio-Memory/radiomemory-ai-api-demo/master/main.html"
    r = requests.get(url)
    soup = BeautifulSoup(r.content, 'html.parser')
    rendered_html = str(soup)
    headers = {'Content-Type': 'text/html'}
    return Response(body=rendered_html, headers=headers)
    
@app.route('/dev-html')
def serve_dev_html():
    url = "https://raw.githubusercontent.com/Radio-Memory/radiomemory-ai-api-demo/dev/vis/main.html"
    r = requests.get(url)
    soup = BeautifulSoup(r.content, 'html.parser')
    rendered_html = str(soup)
    headers = {'Content-Type': 'text/html'}
    return Response(body=rendered_html, headers=headers)
