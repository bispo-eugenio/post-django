from django.http import HttpResponse
from django.shortcuts import render


# Create your views here.
def index(request) -> HttpResponse:
    #  return HttpResponse("<h1 style='color:black; font-size:3rem; font-weight: 700; font-family: Arial; text-align: center; text-transform: uppercase; user-select: none'>Home</h1>")
    item_list = ["maça", "banana", "melão", "abacate", "uva"]
    context: dict = {
        "title": "Home",
        "page_title": "Home",
        "data": item_list,
        "flag": len(item_list) >= 4,
    }
    return render(request, "home/index.html", context)


# def about(request) -> HttpResponse:
#     context: dict = {
#         "title": "About",
#         "page_title": "About",
#         }
#     return render(request, "home/about.html", context)

# def contact(request) -> HttpResponse:
#     context: dict = {
#         "title": "Contact",
#         "page_title": "Contact"
#     }
#     return render(request, "home/contact.html", context)
