import random

import requests
from pyramid.httpexceptions import HTTPInternalServerError
from pyramid.view import view_config

from greeting_gateway import fetch_greeting


@view_config(render="json")
def hello_world(request):
    res = requests.get('http://localhost:8080/greeting')
    return {"message": fetch_greeting()}


def get_greeting(request):
    if random.random() < 0.2:
        raise HTTPInternalServerError()
    return {"message": "Hello, World!"}