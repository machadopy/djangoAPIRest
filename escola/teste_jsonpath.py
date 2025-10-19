import requests
import jsonpath

avaliacoes = requests.get('http://localhost:8000/api/v2/avaliacoes/')

#resultados = jsonpath.jsonpath(avaliacoes.json(), 'results')

#print(resultados)

#primeira = jsonpath.jsonpath(avaliacoes.json(), 'results[0]')
#print(primeira)

#nome = jsonpath.jsonpath(avaliacoes.json(), 'results[0].nome')
#print(nome)


avaliacao = jsonpath.jsonpath(avaliacoes.json(), 'results[*].avaliacao')
nomes = jsonpath.jsonpath(avaliacoes.json(), 'results[*].nome')


i=0
while i < len(nomes):
    print(f'a {nomes[i]}, deu nota {avaliacao[i]}')
    i+=1