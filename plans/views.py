from django.shortcuts import render, get_object_or_404
from .models import HostingPlan

def home(request):
    plans = HostingPlan.objects.all().order_by('provider_name') 
    return render(request, "plans/home.html", {"plans": plans})

def provider_detail(request, pk):
    plan = get_object_or_404(HostingPlan, pk=pk)
    return render(request, "plans/provider_detail.html", {"plan": plan})
