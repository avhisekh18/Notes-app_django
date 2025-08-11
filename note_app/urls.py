from django.urls import path
from .views import index ,delete_task ,edit_task
urlpatterns = [
   path('',index,name="index"),
   path('delete/<int:id>/' ,delete_task,name="delete_task"),
    path('edit/<int:id>/' ,edit_task,name="edit_task")

]
