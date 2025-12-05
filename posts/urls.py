from django.urls import path
from .views import PostListView, PostDetailView, PostSearchView
from .feeds import LatestPostsFeed  # если файла feeds.py ещё нет — временно убери эту строку

urlpatterns = [
    path('', PostListView.as_view(), name='post-list'),
    path('post/<int:pk>/', PostDetailView.as_view(), name='post-detail'),
    path('search/', PostSearchView.as_view(), name='post-search'),
    path('rss/', LatestPostsFeed(), name='post-rss'),  # можно пока убрать, если нет RSS
]

