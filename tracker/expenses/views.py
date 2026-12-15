from django.shortcuts import render
from django.views import View
# Create your views here.
from django.http import HttpResponse
# SSfrom django.shortcuts import render

# These three are function based views(FBV)


def expenses_list(request):
    return render(request, "expenses/expenses_list.html")


def expenses_detail(request, pk):
    return render(request, "expenses/expenses_detail.html", {'pk': pk})


def expenses_category(request, pk):
    return HttpResponse(f"Expense details of {pk}")

# class based views(CBV)


class expenseListView(View):
    def get(self, request):
        return HttpResponse("My responses (class view)")


class expenseDetailView(View):
    def get(self, request, pk):
        return HttpResponse(f"Response number{pk} details (class view)")
