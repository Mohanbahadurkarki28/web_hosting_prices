
from django.shortcuts import render
from .models import HostingPlan
from .utils import get_hosting_price



def home(request):
    plans = HostingPlan.objects.all()
    return render(request, "plans/home.html", {"plans": plans})



def hosting_price(request):
    plans = HostingPlan.objects.all()  # Make sure there’s data in DB
    return render(request, 'hosting/hosting_price.html', {'plans': plans})

def hosting_price_view(request):
    url = "https://www.godaddy.com/hosting/web-hosting"
    price = None

    if request.method == "POST":
        card_index = int(request.POST.get("card_index", 0))
        price = get_hosting_price(url, card_index)

    return render(request, "plans/hosting_price.html", {"price": price})