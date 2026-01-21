import pytest
from main import BooksCollector


@pytest.fixture
def collector_genre():
    collector_genre = BooksCollector()
    books = [
        ["Властелин колец", "Фантастика"],
        ["Отряд", "Ужасы"],
        ["Слишком много поваров", "Детективы"],
        ["Некий магический индекс", "Мультфильмы"],
        ["Золотой телёнок", "Комедии"],
    ]
    for book in books:
        collector_genre.add_new_book(book[0])
        collector_genre.set_book_genre(book[0], book[1])
    return collector_genre


@pytest.fixture
def collector_favorites():
    collector_favorites = BooksCollector()
    books = [
        ["Девять жизней", "Фантастика"],
        ["Оно", "Ужасы"],
        ["Десять негритят", "Детективы"],
        ["Алёша Попович и Тугарин Змей", "Мультфильмы"],
        ["Божественная комедия", "Комедии"],
    ]
    for book in books:
        collector_favorites.add_new_book(book[0])
        collector_favorites.set_book_genre(book[0], book[1])
        collector_favorites.add_book_in_favorites("Девять жизней")
    return collector_favorites
