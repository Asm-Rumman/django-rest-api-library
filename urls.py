from django.urls import include, path
from rest_framework.routers import DefaultRouter

from . import views

router = DefaultRouter()
router.register("books", views.BookViewSet, basename="book")
router.register("members", views.MemberViewSet, basename="member")
router.register("loans", views.LoanViewSet, basename="loan")

urlpatterns = [path("", include(router.urls))]
