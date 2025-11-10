from django.shortcuts import render
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Student

# Create your views here.
@csrf_exempt
def student(req):
    data = json.loads(req.body) if req.body else{}

    if req.method =='GET':
        if 'id' in data:
            pk = data['id']
            stu = Student.objects.get(id=pk)
            res = {
                'id':stu.id,
                'name':stu.name,
                'email':stu.email,
                'contact':stu.contact
            }
            return JsonResponse(res)
        else:
            students = list(Student.objects.values())
            return JsonResponse(students, safe=False)
        
    elif req.method == 'POST':
        name = data.get('name')
        email = data.get('email')
        contact = data.get('contact')

        stu = Student.objects.create(name=name, email=email, contact=contact)
        return JsonResponse({'msg':"Student created data successfully!"})
    
    elif req.method == 'PUT':
        pk = data.get('id')
        stu = Student.objects.get(id=pk)
        stu.name = data.get('name', stu.name)
        stu.email = data.get('email', stu.email)
        stu.contact = data.get('contact', stu.contact)
        stu.save()
        return JsonResponse({'msg':"Student updated successfully!"})
    
    elif req.method == 'PATCH':
        pk = data.get('id')
        stu = Student.objects.get(id=pk)
        if 'name' in data:
            stu.name = data['name']

        if 'email' in data:
            stu.name = data['email']

        if 'contact' in data:
            stu.contact = data['contact']
        stu.save()
        return JsonResponse({'msg':"Partial data successfully!"}) 

    elif req.method == 'DELETE':
        pk = data.get('id')
        stu = Student.objects.get(id=pk)
        stu.delete()
        return JsonResponse({'msg':f"Student with id {id} deletessd  successfull!"})
    else:
        return JsonResponse({'msg':"Invalid request method"}, status=405)
               



