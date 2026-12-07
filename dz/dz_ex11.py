import requests

class TestCookie:
    def test_cookie(self):
        url = 'https://playground.learnqa.ru/api/homework_cookie'
        response = requests.get(url)
        print(response.cookies)

        assert response.status_code == 200, "Неверный статус-код"
        assert 'HomeWork' in response.cookies, "Нет такого куки"
        assert response.cookies['HomeWork'] == "hw_value", "Неверное значение куки"