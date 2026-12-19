from django.db import models


class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=120)
    isbn = models.CharField(max_length=20, unique=True)
    copies = models.PositiveIntegerField(default=1)

    def __str__(self):
        return self.title

    @property
    def available(self):
        return self.copies - self.loans.filter(returned_on__isnull=True).count()


class Member(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.name


class Loan(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="loans")
    member = models.ForeignKey(Member, on_delete=models.CASCADE, related_name="loans")
    borrowed_on = models.DateField(auto_now_add=True)
    returned_on = models.DateField(null=True, blank=True)
