from tastypie.resources import ModelResource
from tastypie.authorization import Authorization
from tastypie import fields
from tasks.models import Task

class TaskResource(ModelResource):
    matrix_action=fields.CharField(attribute='matrix_action', readonly=True)

    class Meta:
        queryset=Task.objects.all()
        resource_name='task'
        authorization=Authorization()
        always_return_data = True