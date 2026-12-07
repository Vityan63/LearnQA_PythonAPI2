import requests

class TestHeader:
    def test_api_header(self):
        url = "https://playground.learnqa.ru/api/homework_header"
        response = requests.get(url)
        print(response.headers)

        assert response.status_code == 200, "Wrong response code"
        assert 'Content-Type' in response.headers, "Нет нужного заголовка"
        assert response.headers['Content-Type'] == 'application/json', "Неверное значение заголовка"
