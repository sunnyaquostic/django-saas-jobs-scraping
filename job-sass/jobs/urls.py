from django.urls import path
from .views import search_jobs_view, results_list_view

app_name = 'jobs'

urlpatterns = [
    path('search/', search_jobs_view, name='search_jobs'),
    path('results/', results_list_view, name='results'), 
]
