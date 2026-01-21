from main import BooksCollector
import pytest


# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:

    # пример теста:
    # обязательно указывать префикс test_
    # дальше идет название метода, который тестируем add_new_book_
    # затем, что тестируем add_two_books - добавление двух книг
    def test_add_new_book_add_two_books(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем две книги
        collector.add_new_book("Гордость и предубеждение и зомби")
        collector.add_new_book("Что делать, если ваш кот хочет вас убить")

        # проверяем, что добавилось именно две
        # словарь books_rating, который нам возвращает метод get_books_rating, имеет длину 2
        assert len(collector.get_books_genre()) == 2

    # напиши свои тесты ниже
    # чтобы тесты были независимыми в каждом из них создавай отдельный экземпляр класса BooksCollector()

    # проверка метода add_new_book для допустимых длин имени по граничным значениям
    names_positiv_board = [
        "Я",
        "Ты",
        "Девять принцев Янтаря",
        "А тут такое название длиной в 39 букв!!",
        "А тут такоое название длиной в 40 букв!!",
    ]

    @pytest.mark.parametrize("name", names_positiv_board)
    def test_add_new_book_length_name_positiv(self, name):
        collector = BooksCollector()
        collector.add_new_book(name)
        assert name in collector.get_books_genre()

    # проверка метода set_book_genre, позитивный
    def test_set_book_genre_true(self):
        collector = BooksCollector()
        collector.add_new_book("Книга джунглей")
        collector.set_book_genre("Книга джунглей", "Фантастика")
        assert collector.books_genre["Книга джунглей"] == "Фантастика"

    # проверка метода get_book_genre с остутствующим в books_genre именем
    def test_get_book_genre_name_is_absent(self):
        collector = BooksCollector()
        collector.add_new_book("Ночь живых мертвецов")
        collector.set_book_genre("Ночь живых мертвецов", "Ужасы")
        assert collector.get_book_genre("Куджо") == None

    # проверка метода get_books_with_specific_genre, что выводятся книги определённого жанра
    books_specific_genre = [
        ["Гарри Поттер и кубок огня", "Фантастика"],
        ["Хищник", "Ужасы"],
        ["Собака Баскервилей", "Детективы"],
        ["Кто подставил кролика Роджера", "Мультфильмы"],
        ["Декамерон", "Комедии"],
    ]

    @pytest.mark.parametrize("name, genre", books_specific_genre)
    def test_get_books_with_specific_genre_is_books(self, name, genre):
        collector = BooksCollector()
        collector.add_new_book(name)
        collector.set_book_genre(name, genre)
        assert collector.get_books_with_specific_genre(genre) == [name]

    # проверка метода get_books_genre
    def test_get_books_genre_is_books(self, collector_genre):
        assert collector_genre.get_books_genre() == {
            "Властелин колец": "Фантастика",
            "Отряд": "Ужасы",
            "Слишком много поваров": "Детективы",
            "Некий магический индекс": "Мультфильмы",
            "Золотой телёнок": "Комедии",
        }

    # проверка метода get_books_for_children
    def test_get_books_for_children(self, collector_genre):
        assert collector_genre.get_books_for_children() == [
            "Властелин колец",
            "Некий магический индекс",
            "Золотой телёнок",
        ]

    # проверка метода add_book_in_favorites с добавлением второй книги
    def test_add_book_in_favorites_with_added_book(self, collector_favorites):
        collector_favorites.add_book_in_favorites("Десять негритят")
        assert collector_favorites.favorites == ["Девять жизней", "Десять негритят"]

    # проверка метода delete_book_from_favorites с удалением одной из двух книг
    def test_delete_book_from_favorites__with_added_book(self, collector_favorites):
        collector_favorites.add_book_in_favorites("Алёша Попович и Тугарин Змей")
        collector_favorites.delete_book_from_favorites("Девять жизней")
        assert collector_favorites.favorites == ["Алёша Попович и Тугарин Змей"]

    # проверка метода get_list_of_favorites_books
    def test_get_list_of_favorites_books(self, collector_favorites):
        collector_favorites.add_book_in_favorites("Божественная комедия")
        assert collector_favorites.get_list_of_favorites_books() == [
            "Девять жизней",
            "Божественная комедия",
        ]
