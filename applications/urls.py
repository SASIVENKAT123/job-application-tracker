from django.urls import path
from .views import job_detail,job_list
urlpatterns = [
    # path('api/jobs/', create_job,name='create_job'),
    # path('api/get_jobs/',list_jobs,name='list_jobs'),
    # path('api/jobs/<int:job_id>/', get_job, name= 'get_job'),
    # path('api/jobs/<int:job_id>/update/',update_job,name='update_job'),
    # path('api/jobs/<int:job_id>/delete/',delete_job,name='delete_job'),

    path('api/jobs/',job_list, name='job_list'),
    path('api/jobs/<int:job_id>/', job_detail,name='job_detail'),
]