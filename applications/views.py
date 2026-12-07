from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import JobApplicationSerializer
from .models import JobApplication
from django.shortcuts import get_object_or_404


# @api_view(['POST'])
# def create_job(request):
#     serializer = JobApplicationSerializer(data=request.data)
#     if serializer.is_valid():
#         serializer.save()
#         return Response(serializer.data,status=201)
#     return Response(serializer.errors, status=400)


# @api_view(['GET'])
# def list_jobs(request):
#     data = JobApplication.objects.all()
#     serializer = JobApplicationSerializer(data,many = True)
#     return Response(serializer.data,status = 200)

# @api_view(['GET'])
# def get_job(request, job_id):
#     data = get_object_or_404(JobApplication,id=job_id)
#     serializer = JobApplicationSerializer(data)
#     return Response(serializer.data, status=200)

# @api_view(['PUT','PATCH'])
# def update_job(request,job_id):
#     data = get_object_or_404(JobApplication,id=job_id)
#     partial = request.method == "PATCH"
#     serializer = JobApplicationSerializer(data,data=request.data,partial=partial)
#     if serializer.is_valid():
#         serializer.save()
#         return Response(serializer.data,status=200)
#     return Response(serializer.errors,status=400)


# @api_view(['DELETE'])
# def delete_job(request,job_id):
#     data = get_object_or_404(JobApplication,id=job_id)
#     data.delete()
#     return Response(status = 204)



# version 2 - sorting all of the above views into two restful apis 

from django.db.models import Q

@api_view(['GET','POST'])
def job_list(request):

    if request.method == 'GET':
        data = JobApplication.objects.all()
        status = request.query_params.get('status')
        search = request.query_params.get('search')

        if status :
            data= data.filter(status=status)
        if search:
            data= data.filter(
                Q(company_name__icontains=search)|
                Q(job_role__icontains=search)|
                Q(job_location__icontains = search)|
                Q(notes__icontains=search)
            )
        serializer= JobApplicationSerializer(data,many=True)
        return Response(serializer.data, status=200)

    elif request.method == 'POST':
        serializer = JobApplicationSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = 201)
        return Response(serializer.errors, status = 400)


@api_view(['GET','PUT','PATCH','DELETE'])
def job_detail(request, job_id):
    data = get_object_or_404(JobApplication, id=job_id)
    if request.method == 'GET':
        serializer= JobApplicationSerializer(data)
        return Response(serializer.data,status = 200)

    elif request.method in ['PUT','PATCH']:
        partial = request.method == 'PATCH'
        serializer= JobApplicationSerializer(data,data = request.data,partial=partial)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=200)
        return Response(serializer.errors,status=400)

    elif request.method == 'DELETE':
       
        data.delete()
        return Response(status=204)