import pytest
from main import BooksCollector

class TestBooksCollector:

    @pytest.mark.parametrize('name', ['A', 'A' * 40])
    def test_add_new_book_valid_name_added(self, name):
        collector = BooksCollector()
        collector.add_new_book(name)
        assert name in collector.get_books_genre()

    def test_add_new_book_invalid_name_length_not_added(self):
        collector = BooksCollector()
        collector.add_new_book('A' * 41)
        assert len(collector.get_books_genre()) == 0

    def test_set_book_genre_valid_genre_set(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.set_book_genre('Дюна', 'Фантастика')
        assert collector.get_book_genre('Дюна') == 'Фантастика'

    def test_get_book_genre_returns_correct_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Оно')
        collector.set_book_genre('Оно', 'Ужасы')
        assert collector.get_book_genre('Оно') == 'Ужасы'

    def test_get_books_with_specific_genre_returns_list(self):
        collector = BooksCollector()
        collector.add_new_book('Оно')
        collector.set_book_genre('Оно', 'Ужасы')
        collector.add_new_book('Сияние')
        collector.set_book_genre('Сияние', 'Ужасы')
        assert len(collector.get_books_with_specific_genre('Ужасы')) == 2

    def test_get_books_genre_returns_dict(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        assert isinstance(collector.get_books_genre(), dict)
        assert 'Дюна' in collector.get_books_genre()

    def test_get_books_for_children_excludes_age_rating(self):
        collector = BooksCollector()
        collector.add_new_book('Оно')
        collector.set_book_genre('Оно', 'Ужасы')
        collector.add_new_book('Шрек')
        collector.set_book_genre('Шрек', 'Мультфильмы')
        
        children_books = collector.get_books_for_children()
        assert 'Шрек' in children_books
        assert 'Оно' not in children_books

    def test_add_book_in_favorites_book_added(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.add_book_in_favorites('Дюна')
        assert 'Дюна' in collector.get_list_of_favorites_books()

    def test_delete_book_from_favorites_book_deleted(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.add_book_in_favorites('Дюна')
        collector.delete_book_from_favorites('Дюна')
        assert 'Дюна' not in collector.get_list_of_favorites_books()

    def test_get_list_of_favorites_books_returns_list(self):
        collector = BooksCollector()
        collector.add_new_book('1984')
        collector.add_book_in_favorites('1984')
        favorites = collector.get_list_of_favorites_books()
        assert isinstance(favorites, list)
        assert len(favorites) == 1