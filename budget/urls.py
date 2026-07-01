from django.urls import path 
from . import views 
urlpatterns=[
    path('',views.index,name="login"),
    path('home_page/',views.budget_view,name="home_page")
]