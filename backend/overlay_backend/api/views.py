from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import requests
import json

from .models import Test_Object

# Create your views here.

@csrf_exempt
def home(request):
    header = request.headers
    params = request.GET
    data_from_post = request.POST
    body = request.body
    
    #print(f"HEADER : {header}\nGET DATA :{params}\nPOST DATA:{data_from_post}")
    print("header : ",header)
    print("params : ",params)
    print("data from post : ",data_from_post)
    print("body : ",body)
    received_data = json.loads(body)
    print("body after json.loads : ",received_data)
    received_data["message"] = None
    # return an object (ts)
    infos = {'name':'home','params':params,"header":header,"received_data":received_data}
    if request.method == 'POST':
        name = received_data.get('name')
        test_object = Test_Object.objects.create(
            name=name,
        )
        #return JsonResponse({"object_created":{"id":test_object.id,"name":test_object.name,"created_at":test_object.created_at},"infos":infos})
        return  JsonResponse({"id":test_object.id,"name":test_object.name,"created_at":test_object.created_at})
    
    elif request.method == 'GET':
        if received_data.get("wait_for") == 'all':
    
        # if received_data["wait_for"] == 'all':
            test_objects = Test_Object.objects.all()
            data = [{'id':t.id,'name':t.name,"created_at":t.created_at} for t in test_objects]
            #return JsonResponse({'objects':data,'infos':infos},safe=False)
            return JsonResponse(data,safe=False)


    
    #return JsonResponse({'infos':infos})
    #return {"message":"can't send back infos ! header not serializable..."}
    return JsonResponse({"message":"can't send back infos ! header not serializable..."})