import requests

'''avaliacoes = requests.get('http://localhost:8000/api/v2/avaliacoes/')
if avaliacoes.status_code == 200:
    print('Acessado com sucessso')

print(avaliacoes.json()['results'][0]['nome'])

avaliacao = requests.get('http://localhost:8000/api/v2/avaliacoes/2/')
print(avaliacao.json())
'''

headers = {'Authorization': 'Token 90a9cac6d7bb5c917f1d747ba9c4e3355ec39eb5'}

cursos = requests.get(url='http://localhost:8000/api/v2/cursos/', headers=headers)

print(cursos.status_code)
print(cursos.json()['results'])