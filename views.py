from django.utils import timezone
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Book, Loan, Member
from .serializers import BookSerializer, LoanSerializer, MemberSerializer


class BookViewSet(viewsets.ModelViewSet):
    """CRUD for books. Search with /books/?search=text."""

    serializer_class = BookSerializer

    def get_queryset(self):
        books = Book.objects.all().order_by("title")
        term = self.request.query_params.get("search")
        if term:
            books = books.filter(title__icontains=term) | books.filter(author__icontains=term)
        return books


class MemberViewSet(viewsets.ModelViewSet):
    queryset = Member.objects.all().order_by("name")
    serializer_class = MemberSerializer


class LoanViewSet(viewsets.ModelViewSet):
    queryset = Loan.objects.select_related("book", "member").order_by("-borrowed_on")
    serializer_class = LoanSerializer
    http_method_names = ["get", "post", "head", "options"]

    @action(detail=True, methods=["post"])
    def giveback(self, request, pk=None):
        """POST /loans/<id>/giveback/ marks the loan as returned."""
        loan = self.get_object()
        if loan.returned_on is None:
            loan.returned_on = timezone.localdate()
            loan.save(update_fields=["returned_on"])
        return Response(LoanSerializer(loan).data)
