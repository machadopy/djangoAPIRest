import requests

headers = {'Authorization': 'Token 90a9cac6d7bb5c917f1d747ba9c4e3355ec39eb5'} 

url_base_cursos ='http://127.0.0.1:8000/api/v2/cursos/'
url_base_avaliacoes ='http://127.0.0.1:8000/api/v2/avaliacoes/'

resultado = requests.delete(url=f'{url_base_cursos}9/',headers=headers)

assert resultado.status_code == 204

assert len(resultado.text)== 0
