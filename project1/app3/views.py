from django.shortcuts import render

# Create your views here.
def dm(request):
    return render(request,"dm.html")
def coa(request):
    return render(request,"coa.html")