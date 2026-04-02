from django.urls import path 
from .views import CustomerLoginView , ProviderLoginView , logout_view 

urlpatterns = [
    
    path('customer/login/', CustomerLoginView.as_view(), name='customer_login'),
    path('provider/login/', ProviderLoginView.as_view(), name='provider_login'),
    path('logout/', logout_view, name='logout'),
]