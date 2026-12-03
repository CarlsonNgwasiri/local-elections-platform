from django.urls import path
from . import views

urlpatterns = [
    path("", views.election_list, name="election_list"),
    path("elections/<int:pk>/", views.election_detail, name="election_detail"),
    path("elections/<int:election_pk>/units/<int:unit_pk>/", views.unit_detail, name="unit_detail"),
]
