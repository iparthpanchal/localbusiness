from django.shortcuts import render, redirect
import requests
from .models import *
# Create your views here.

headers = {
	"x-rapidapi-key": "d0c1c14552msh74d28ec82cb3087p13b099jsnd8be11e46ecd",
	"x-rapidapi-host": "local-business-data.p.rapidapi.com"
}

import requests
def get_current_location():
    try:
        response = requests.get("http://ip-api.com/json/")
        data = response.json()

        if data['status'] == 'success':
            latitude = data.get('lat')
            longitude = data.get('lon')
            return latitude, longitude, data
    except Exception as e:
        print(f"Location fetch error: {e}")

    return None, None
def aboutus(request):
    return render(request, 'aboutus.html')

def contact_detail(request):
    if request.method == "POST":
        name1 = request.POST.get("name")
        email1 = request.POST.get("email")
        message1 = request.POST.get("message")

        insertdata = contactus(name=name1, email=email1, message=message1)
        insertdata.save()
        return redirect('/contact_detail')
    return render(request, 'contact.html')

def index2(request):
    url = "https://local-business-data.p.rapidapi.com/search-nearby"

    lat, lon, data = get_current_location()

    querystring = {"query": "restaurants", "lat": lat, "lng": lon, "limit": "10", "language": "en",
                   "region": "IN"}

    response = requests.get(url, headers=headers, params=querystring)
    print(response)
    apidata = response.json()
    print(apidata)
    context = {
        'searchdata': apidata["data"]
    }
    return render(request, 'index2.html', context)

def search(request):
    if request.method == "POST":
        lat, lon, data = get_current_location()

        search = request.POST.get('search')
        url = "https://local-business-data.p.rapidapi.com/search-in-area"

        querystring = {"query": f"{search}", "lat": f"{lat}", "lng": f"{lon}", "zoom": "13", "limit": "20",
                       "language": "en", "region": "IN"}

        response = requests.get(url, headers=headers, params=querystring)
        apidata = response.json()
        context = {
            'jobdata': apidata["data"]
        }
        return render(request, "joblist.html", context)
    return render(request, "joblist.html")

def joblist(request):
    url = "https://local-business-data.p.rapidapi.com/search-nearby"
    lat, lan, data = get_current_location()

    querystring = {"query": "restaurants", "lat": lat, "lng":lan, "limit": "20", "language": "en",
                   "region": "IN"}

    response = requests.get(url, headers=headers, params=querystring)
    apidata = response.json()
    context = {
        'jobdata': apidata['data']
    }
    return render(request, 'joblist.html', context)

def jobsingle(request, businessid):
    url = "https://local-business-data.p.rapidapi.com/business-details"
    querystring = {
        "business_id": f"{businessid}",
        "extract_emails_and_contacts": "true",
        "extract_share_link": "false",
        "region": "IN",
        "language": "en"
    }

    response = requests.get(url, headers=headers, params=querystring)
    apidata = response.json()

    # Get latitude and longitude from the API data
    latitude = apidata['data'][0].get('latitude', '')
    longitude = apidata['data'][0].get('longitude', '')

    context = {
        'job': apidata['data'],
        'hours': apidata['data'][0]['working_hours'],
        'place': apidata["data"][0]["place_link"],
        'latitude': latitude,
        'longitude': longitude
    }

    return render(request, 'jobsingle.html', context)



def store(request):
    if request.method == "POST":
        email = request.POST.get("email")
        user = request.POST.get("user")
        password = request.POST.get("password")
        confirm = request.POST.get("confirm")
        if signup.objects.filter(email=email).exists():
            redirect(index2)
        else:
            if password == confirm:
                insertsighup = signup(email=email, user=user, password=password)
                insertsighup.save()
                return redirect(index2)
            else:
                return redirect(index2)
    return render(request, "index2.html")

def verify(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")
        try:
            userdata = signup.objects.get(email=email, password=password)
            request.session["login_id"] = userdata.id
            request.session["login_email"] = userdata.email
            request.session["login_user"] = userdata.user
            request.session.save()
            return redirect(index2)
        except:
            return redirect(index2)
    return render(request, "index2.html")

def logout(request):
    try:
        del request.session["login_id"]
        del request.session["login_email"]
        del request.session["login_user"]
        return redirect(index2)
    except:
        pass
    return render(request, "index2.html")
