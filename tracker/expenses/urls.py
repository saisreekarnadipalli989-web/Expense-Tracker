from django.urls import path
from . import views

urlpatterns = [
    path("", views.expenses_list),
    path("<int:pk>/", views.expenses_detail),
    path("class/", views.expenseListView.as_view()),
    path("class/<int:pk>/", views.expenseDetailView.as_view()),
    path("<str:name>/", views.expenses_category),

]
