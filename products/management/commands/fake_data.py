from django.core.management.base import BaseCommand
from faker import Faker
from products.models import Category, Book
import random


class Command(BaseCommand):
    help = 'Generates fake book data for SimpleBooks'

    def handle(self, *args, **options):
        faker = Faker('en_US')

        # Create 6 book genres
        genres = []
        genre_names = [
            'Fiction',
            'Non-Fiction',
            'Science & Technology',
            'History & Politics',
            "Children's Books",
            'Biography & Memoir',
        ]
        for genre_name in genre_names:
            slug = genre_name.lower().replace(' ', '-').replace('&', 'and').replace("'", '')
            genre, created = Category.objects.get_or_create(
                name=genre_name,
                defaults={'slug': slug}
            )
            genres.append(genre)
            if created:
                self.stdout.write(f'Genre created: {genre_name}')

        # Book data: (title, author, pages)
        books_data = [
            ("The Midnight Library", "Matt Haig", 304),
            ("Atomic Habits", "James Clear", 320),
            ("Sapiens: A Brief History of Humankind", "Yuval Noah Harari", 443),
            ("The Great Gatsby", "F. Scott Fitzgerald", 180),
            ("A Brief History of Time", "Stephen Hawking", 212),
            ("Becoming", "Michelle Obama", 448),
            ("The Alchemist", "Paulo Coelho", 197),
            ("Educated", "Tara Westover", 352),
            ("Dune", "Frank Herbert", 688),
            ("The Diary of a Young Girl", "Anne Frank", 283),
            ("1984", "George Orwell", 328),
            ("The Hitchhiker's Guide to the Galaxy", "Douglas Adams", 193),
            ("Where the Crawdads Sing", "Delia Owens", 384),
            ("The Power of Now", "Eckhart Tolle", 236),
            ("Harry Potter and the Philosopher's Stone", "J.K. Rowling", 309),
            ("Clean Code", "Robert C. Martin", 464),
            ("Thinking, Fast and Slow", "Daniel Kahneman", 499),
            ("The Subtle Art of Not Giving a F*ck", "Mark Manson", 224),
            ("To Kill a Mockingbird", "Harper Lee", 336),
            ("The Lean Startup", "Eric Ries", 336),
        ]

        for i, (title, author, pages) in enumerate(books_data):
            isbn = faker.isbn13()
            book, created = Book.objects.get_or_create(
                name=title,
                defaults={
                    'author': author,
                    'isbn': isbn,
                    'description': faker.paragraph(nb_sentences=6),
                    'price': round(random.uniform(8.99, 49.99), 2),
                    'stock': random.randint(0, 150),
                    'pages': pages,
                    'category': random.choice(genres),
                }
            )
            if created:
                self.stdout.write(f'Book {i+1} created: {title}')

        self.stdout.write(self.style.SUCCESS('✅ Fake book data generated successfully!'))
