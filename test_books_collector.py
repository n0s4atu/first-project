
class BooksCollector:

    def __init__(self):
        self.books_rating = {}
        self.favorites = []

    # добавляем новую книгу и выставляем ей рейтинг 1
    def add_new_book(self, name):
        if not self.books_rating.get(name):
            self.books_rating[name] = 1

    # устанавливаем рейтинг книге (от 1 до 10)
    def set_book_rating(self, name, rating):
        if self.books_rating.get(name) and rating in range(1, 11):
            self.books_rating[name] = rating

    # получаем рейтинг книги
    def get_book_rating(self, name):
        return self.books_rating.get(name)

    # получаем список книг с указанным рейтингом
    def get_books_with_specific_rating(self, rating):
        books_with_specific_rating = []

        if self.books_rating and rating in range(1, 11):
            for name, book_rating in self.books_rating.items():
                if book_rating == rating:
                    books_with_specific_rating.append(name)

        return books_with_specific_rating

    # получаем словарь книг
    def get_books_rating(self):
        return self.books_rating

    # добавляем книгу в избранное
    def add_book_in_favorites(self, name):
        if self.books_rating.get(name):
            if name not in self.favorites:
                self.favorites.append(name)

    # удаляем книгу из избранного
    def delete_book_from_favorites(self, name):
        if name in self.favorites:
            self.favorites.remove(name)

    # получаем список избранных книг
    def get_list_of_favorites_books(self):
        return self.favorites


def test_add_new_book():
    collector = BooksCollector()

    collector.add_new_book("Гарри Поттер")

    assert collector.get_book_rating("Гарри Поттер") == 1


def test_add_new_book_twice():
    collector = BooksCollector()

    collector.add_new_book("Гарри Поттер")
    collector.add_new_book("Гарри Поттер")

    assert collector.get_books_rating() == {
        "Гарри Поттер": 1
    }


def test_set_book_rating():
    collector = BooksCollector()

    collector.add_new_book("Гарри Поттер")
    collector.set_book_rating("Гарри Поттер", 8)

    assert collector.get_book_rating("Гарри Поттер") == 8


def test_set_book_rating_not_added_book():
    collector = BooksCollector()

    collector.set_book_rating("Гарри Поттер", 8)

    assert collector.get_book_rating("Гарри Поттер") is None


def test_set_book_rating_less_than_one():
    collector = BooksCollector()

    collector.add_new_book("Гарри Поттер")
    collector.set_book_rating("Гарри Поттер", 0)

    assert collector.get_book_rating("Гарри Поттер") == 1


def test_set_book_rating_more_than_ten():
    collector = BooksCollector()

    collector.add_new_book("Гарри Поттер")
    collector.set_book_rating("Гарри Поттер", 11)

    assert collector.get_book_rating("Гарри Поттер") == 1


def test_get_book_rating_not_added_book():
    collector = BooksCollector()

    assert collector.get_book_rating("Гарри Поттер") is None


def test_get_books_with_specific_rating():
    collector = BooksCollector()

    collector.add_new_book("Гарри Поттер")
    collector.add_new_book("Война и мир")

    collector.set_book_rating("Гарри Поттер", 5)

    assert collector.get_books_with_specific_rating(5) == [
        "Гарри Поттер"
    ]


def test_add_book_in_favorites():
    collector = BooksCollector()

    collector.add_new_book("Гарри Поттер")
    collector.add_book_in_favorites("Гарри Поттер")

    assert collector.get_list_of_favorites_books() == [
        "Гарри Поттер"
    ]


def test_add_book_in_favorites_not_added_book():
    collector = BooksCollector()

    collector.add_book_in_favorites("Гарри Поттер")

    assert collector.get_list_of_favorites_books() == []


def test_delete_book_from_favorites():
    collector = BooksCollector()

    collector.add_new_book("Гарри Поттер")
    collector.add_book_in_favorites("Гарри Поттер")
    collector.delete_book_from_favorites("Гарри Поттер")

    assert collector.get_list_of_favorites_books() == []