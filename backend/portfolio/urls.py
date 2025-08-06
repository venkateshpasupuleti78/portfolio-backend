from django.urls import path
from .views import holdings, allocation, performance, summary
urlpatterns = [
    path('holdings', holdings),
    path('allocation', allocation),
    path('performance', performance),
    path('summary', summary),
]