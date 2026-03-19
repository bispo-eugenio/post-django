"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import include, path

# from django.http import HttpResponse

# HTTP Request <-> HTTP Response (Conexão stateless)
# MVC (Model View Template) — MVC

# def my_blog(request) -> HttpResponse:
#     #tudo que pode acontecer antes do return
#     return HttpResponse("Blog")

# def my_home(request) -> HttpResponse:
#     #tudo que pode acontecer antes do return
#     return HttpResponse("Home")

# http://127.0.0.1:8000/
# http://127.0.0.1:8000
# As duas urls acima da match no mesmo local
# http://127.0.0.1:8000/blog/articles/comments
# http://127.0.0.1:8000/blog/articles/categories
# http://127.0.0.1:8000/blog/articles/authors

urlpatterns = [
    # path("", my_home),
    # path("", home),
    path("admin/", admin.site.urls),
    # path("blog/", my_blog),
    # path("blog/", blog),
    path("blog/", include("blog.urls")),
    path("", include("home.urls")),
]
