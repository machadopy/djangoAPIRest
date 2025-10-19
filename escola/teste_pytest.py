import requests

class TesteCrusos:
    headers = {'Authorization': 'Token 90a9cac6d7bb5c917f1d747ba9c4e3355ec39eb5'}
    url_base_cursos ='http://127.0.0.1:8000/api/v2/cursos/'


    def test_get_cursos(self):
        cursos = requests.get(url=self.url_base_cursos, headers=self.headers)

        assert cursos.status_code == 200

        print('acessado')


    def test_get_curso(self):

        curso = requests.get(url=f'{self.url_base_cursos}2/', headers=self.headers)

        assert curso.status_code == 200

        print('acessado')

    def test_post_curso(self):
        novo = {
            "titulo": "Introdução ao Machine Learning com Scikit-learn78",
            "url": "http://127.0.0.1:8000/admin/cursos/intro_machine_learning78",
        }
        
        resultado = requests.post(url=self.url_base_cursos,headers=self.headers, json=novo)

        assert resultado.status_code == 201
        assert resultado.json()['titulo'] == novo["titulo"]
        print('postado')
        

    def test_put_curso(self):
        atualizacao = {
            "id": 2,
			"titulo": "Programação para web com a lib Django FrameWork",
			"url": "http://127.0.0.1:8000/admin/cursos/programacao_para_web_com_a_lib_django_framework",
			"ativo": 'true',
			"media_avaliacoes": 5.0
		}
        
        resultado = requests.put(url=f'{self.url_base_cursos}2/', headers=self.headers, data= atualizacao)

        assert resultado.status_code == 200
        assert resultado.json()['titulo'] == atualizacao["titulo"]
        



    def test_delete_curso(self):
        resultado = requests.delete(url=f'{self.url_base_cursos}18/', headers=self.headers)

        assert resultado.status_code==204 and len(resultado.text) == 0