from pyramid.view import view_config

from greeting_gateway import fetch_greeting


@view_config(render="json")
def hello_world(request):
    tenant = request.params.get("tenant")
    greeting = fetch_greeting(tenant)
    return {"message": greeting}

