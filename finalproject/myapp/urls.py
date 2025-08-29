from django.urls import path
from .views import *
urlpatterns = [
    path('about', aboutus),
    path('contact_detail', contact_detail),
    path('', index2),
    path('joblist', joblist),
    path('search', search),
    path('jobsingle/<str:businessid>', jobsingle),
    path('store', store),
    path('verify', verify),
    path('logout', logout),
]
