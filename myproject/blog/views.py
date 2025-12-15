from django.shortcuts import render


def index(request):
    context = {
        'posts': [
            {
                'title': 'Mein erster Post',
                'body': 'Mein Body',
            },
            {
                'title': 'Mein zweiter Post',
                'body': 'Mein Body',
            },
            {
                'title': 'Mein dritter Post',
                'body': 'Mein Body',
            }
        ]
    }
    return render(request, "blog/index.html", context)