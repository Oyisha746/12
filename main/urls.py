from django.urls import path
from .views import *
urlpatterns=[
    path('fcare/', Index),
    path('bcare/', Bcare),
    path('aromas/', Aromas),
    path('mkup/', Mkup),
    path('sets/', Sets)
]