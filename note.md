
## verif et update

tutorial folllowed : https://www.youtube.com/watch?v=dvzszajF5-k

at the root (inside overlay folder)

nb : for now only one route is created home(calling it test would be more suitable), object in models is generic and not adapted to our project.
nb : want to setup a psql db (so we can push a little further on db management (trigger...))

fr follow!!
note : uv a de nombreux avantages mais est contraignant concernant l'utilisation de commande python qui necessite uv run <script_name>.py au lieu de simplement lancer via le bouton exec (run) de l'editeur.


cd backend
uv --version 0.5...

X => uv self update (doesn't work because installed via pip)

V => pip install --upgrade uv (show that pip is not up to date)

python3 -m pip install --upgrade pip

uv --version 0.9.12 !

python3 -v != python3 --version  (verbose!= version)

=> 3.10

## config uv

uv init --python 3.10

uv venv

source .venv/bin/activate

uv run main.py => hello,, from overlay


uv add django requests django-rest-framework django-cors-headers
uv add --group dev django-debug-toolbar

uv sync

## django project 

uv run django-admin startproject overlay_backend 

cd overlay back_end
uv run django-admin stratapp api


### config files

/!\ overlay_backend duplicated ?!

setting et creation de la premiere route

dans overlay_backend/

- overlay_backend/ :

    - edit : settings.py :
        - installed app add api

    - edit : urls.py:
        - import include 
        - urlspattern add path('api/',include(api.urls))

- api/ :
    - create : urls.py
    - edit : views.py : import django.http.jsonResponse, create home() => creation du endpoint par defaut

### ajout d'une base de données

- api/ :
    - edit : models.py => add TestObject => {name varchar100 ,created_at now()}

uv run manage.py makemigrations
uv run manage.py migrate

test via create_test.py :

note : should auth and attribute a csrf token !
error : csrf cookie not set ! => from dj.view.decorators.csrf import csrf_exempt
pass !

json=data != data=data

data = json.loads(data) in home() if json


import of models !

if request.method == POST:

    create object => Model_Object.objects.create(**kwargs)

else (more cases in the real code):
    get all objects => 
        objects = Model_Object.objects.all()
        objects = [{"id":o.id...} for o in objects ]

return JsonResponse({}) args is a dict except if safe = False  

/!\ be carefull with serialisable object to return 

## django rest framework

stopped here for now 47 min of tutorial.



## test endpoint

from another terminal (outside venv)
python3 /client/test.py => object and status code



## run

launching server :

uv run manage.py runserver






