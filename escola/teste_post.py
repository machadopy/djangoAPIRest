import requests

headers = {'Authorization': 'Token 90a9cac6d7bb5c917f1d747ba9c4e3355ec39eb5'} 

url_base_cursos ='http://127.0.0.1:8000/api/v2/cursos/'
url_base_avaliacoes ='http://127.0.0.1:8000/api/v2/avaliacoes/'

novo_curso = {
        "titulo": "Apis com pypython",
        "url": "http://127.0.0.1:8000/admin/cursos/apis_com_pypython",
}


resultado = requests.post(url=url_base_cursos, headers=headers, data=novo_curso)

print(resultado.status_code)
assert resultado.status_code == 201

assert resultado.json()['titulo']== novo_curso['titulo']