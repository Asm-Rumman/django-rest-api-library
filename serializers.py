from rest_framework import serializers

from .models import Book, Loan, Member


class BookSerializer(serializers.ModelSerializer):
    available = serializers.IntegerField(read_only=True)

    class Meta:
        model = Book
        fields = ["id", "title", "author", "isbn", "copies", "available"]


class MemberSerializer(serializers.ModelSerializer):
    class Meta:
        model = Member
        fields = ["id", "name", "email"]


class LoanSerializer(serializers.ModelSerializer):
    class Meta:
        model = Loan
        fields = ["id", "book", "member", "borrowed_on", "returned_on"]
        read_only_fields = ["borrowed_on", "returned_on"]

    def validate_book(self, book):
        if book.available < 1:
            raise serializers.ValidationError("No copies available.")
        return book
