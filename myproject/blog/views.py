from django.shortcuts import render


def index(request):
    context = {
        'post': {
            'title': 'Post Titel',
            'body': 'Das ist mein Post',
        }
    }
    return render(request, "blog/index.html", context)