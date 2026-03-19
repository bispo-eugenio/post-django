import requests as req
from django.http import HttpResponse
from django.shortcuts import render

from constants import URL

# Create your views here.


def blog(request) -> HttpResponse:
    api_json = req.get(URL + "/posts").json()
    context = {"title": "Blog", "page_title": "Blog", "data": api_json}
    return render(request, "blog/index.html", context)


def post(request, post_id: int) -> HttpResponse:
    api_json = req.get(URL + f"/posts/{post_id}").json()
    if len(api_json) == 0:
        return render(request, "partials/notfound.html", status=404)
    context = {"title": api_json["title"], "page_title": "post", "post": api_json}
    return render(request, "blog/post.html", context)


# def example(request) -> HttpResponse:
#     item_list = ["azul", "blue", "vermelho", "red", "verde", "green", "preto", "black"]
#     context = {
#         "title": "Exemplo",
#         "page_title": "Exemplo",
#         "data": item_list,
#         "flag": item_list[2] == "vermelho" if True else False,
#     }
#     return render(request, "example/example.html", context)
