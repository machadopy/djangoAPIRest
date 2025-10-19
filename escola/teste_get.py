import requests

headers = {'Authorization': 'Token 90a9cac6d7bb5c917f1d747ba9c4e3355ec39eb5'} 

url_base_cursos ='http://127.0.0.1:8000/api/v2/cursos/'
url_base_avaliacoes ='http://127.0.0.1:8000/api/v2/avaliacoes/'


resultado = requests.get(url=url_base_cursos, headers=headers)

assert resultado.status_code == 200

assert resultado.json()['count'] == 6


assert resultado.json()['results'][0]['titulo']=='Programação para web com Django FrameWork'

print('validado')
