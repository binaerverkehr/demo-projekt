from django.shortcuts import render

posts = [
            {
                'id': 1,
                'title': 'Mein erster Post',
                'body': 'Eu non nostrud nostrud deserunt officia culpa duis quis ex culpa occaecat est. Laboris commodo deserunt ad incididunt eiusmod excepteur aliquip sunt magna. Pariatur velit proident pariatur quis sunt nulla fugiat. Sint laborum deserunt culpa do non nulla quis culpa aliquip anim aliqua amet. Duis anim eiusmod ea nulla proident in tempor officia eiusmod magna. Ipsum commodo velit in ullamco ad. Deserunt excepteur do aliqua dolore Lorem proident culpa.',
            },
            {
                'id': 2,
                'title': 'Mein zweiter Post',
                'body': 'Ad amet cillum eiusmod do velit tempor elit esse in anim exercitation. Adipisicing commodo voluptate velit Lorem voluptate pariatur ad non ullamco. Mollit nostrud aute tempor irure. Anim dolore aliqua labore qui labore nulla ipsum proident Lorem. Minim sint magna aute nulla adipisicing non duis quis tempor aliquip mollit enim dolore.',
            },
            {
                'id': 3,
                'title': 'Mein dritter Post',
                'body': 'Esse minim in aliqua incididunt sunt excepteur sit. Deserunt ad dolor nulla laboris ad ex culpa eiusmod eiusmod eu consequat. Voluptate enim commodo aliqua est consequat reprehenderit mollit eiusmod sit voluptate. Deserunt sit qui dolore aliquip. Anim non deserunt esse occaecat in velit sit deserunt velit elit ea proident ea sint.',
            }
        ]

def index(request):
    context = {
        'posts': posts
    }
    return render(request, "blog/index.html", context)


def detail(request, id):
    context = {
        'post': [post for post in posts if post['id'] == id][0]
    }
    return render(request, "blog/detail.html", context)