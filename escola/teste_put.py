import requests

headers = {'Authorization': 'Token 90a9cac6d7bb5c917f1d747ba9c4e3355ec39eb5'} 

url_base_cursos ='http://127.0.0.1:8000/api/v2/cursos/'
url_base_avaliacoes ='http://127.0.0.1:8000/api/v2/avaliacoes/'


curso_atualizado = {
    "titulo": "Programação para web com a lib Django FrameWork",
    "url": "http://127.0.0.1:8000/admin/cursos/programacao_para_web_com_a_lib_django_framework",
}

resultado = requests.put(url=f'{url_base_cursos}2/', headers=headers, data=curso_atualizado)

assert resultado.status_code==200
assert resultado.json()['titulo'] == curso_atualizado['titulo']

curso = requests.get(url=f'{url_base_cursos}2/', headers=headers)

print(curso.json())