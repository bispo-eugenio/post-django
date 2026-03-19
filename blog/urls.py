from django.urls import path

from . import views

app_name = "blog"

urlpatterns = [
    path("<int:post_id>/", views.post, name="post_id"),
    path("", views.blog, name="index"),
]
