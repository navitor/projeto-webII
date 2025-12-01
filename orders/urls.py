<<<<<<< HEAD
from django.urls import path
from . import views

app_name = 'orders'

urlpatterns = [
    path('<uuid:order_id>/', views.order_detail, name='detail'),
=======
from django.urls import path
from . import views

app_name = 'orders'

urlpatterns = [
    path('<uuid:order_id>/', views.order_detail, name='detail'),
>>>>>>> d14a300608998e26739299033485cc14190cc18f
]