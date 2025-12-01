<<<<<<< HEAD
from django.urls import path
from . import views

app_name = 'contacts'

urlpatterns = [
    path('sobre/', views.about, name='about'),
=======
from django.urls import path
from . import views

app_name = 'contacts'

urlpatterns = [
    path('sobre/', views.about, name='about'),
>>>>>>> d14a300608998e26739299033485cc14190cc18f
]