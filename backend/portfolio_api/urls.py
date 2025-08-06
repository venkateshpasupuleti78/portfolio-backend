from django.urls import path, include
urlpatterns = [path('api/portfolio/', include('portfolio.urls'))]