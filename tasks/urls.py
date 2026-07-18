from django.urls import path, include
from tasks.resources import TaskResource

task_resource=TaskResource()

urlpatterns=[
    path('', include(task_resource.urls)),
]