from django.urls import path,include
from .views import BlogView,CommentView,BlogDetailsView,CommentDetailsView
urlpatterns = [
    path("blogs/",BlogView.as_view()),
    path("comments/",CommentView.as_view()),
    path("blogs/<int:pk>/",BlogDetailsView.as_view()),
    path("comments/<int:pk>/",CommentDetailsView.as_view())
]