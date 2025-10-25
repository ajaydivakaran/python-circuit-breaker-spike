from pyramid.view import view_config

from greeting_gateway import fetch_greeting


@view_config(render="json")
def hello_world(request):
    greeting = fetch_greeting()
    return {"message": greeting}

