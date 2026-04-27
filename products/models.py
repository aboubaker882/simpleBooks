from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=250, unique=True, verbose_name="Genre")
    slug = models.SlugField(max_length=250, unique=True)

    class Meta:
        verbose_name = "Genre"
        verbose_name_plural = "Genres"

    def __str__(self):
        return self.name


class Book(models.Model):
    name = models.CharField(max_length=250, verbose_name="Title")
    author = models.CharField(max_length=250, verbose_name="Author", default="Unknown")
    isbn = models.CharField(max_length=20, verbose_name="ISBN", blank=True)
    description = models.TextField(verbose_name="Description")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Price")
    stock = models.PositiveIntegerField(default=0, verbose_name="Stock")
    pages = models.PositiveIntegerField(default=0, verbose_name="Number of Pages")
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        related_name='books',
        verbose_name="Genre"
    )
    image = models.ImageField(null=True, blank=True, upload_to='books/')

    class Meta:
        verbose_name = "Book"
        verbose_name_plural = "Books"

    def __str__(self):
        return f"{self.name} — {self.author}"


# Keep a 'Product' alias so the cart/orders apps can import 'Product' generically
Product = Book
