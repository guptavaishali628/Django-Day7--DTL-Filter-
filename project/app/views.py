from django.shortcuts import render

# Create your views here.
def landing(req):
    # data={'name':'vaishali', 'age':20, 'city':'bhopal'}
    # return render(req, 'landing.html', data)

    #---------for 'for loop'---------------------->
    l={"Neeraj","vaishali","jai"}
    return render(req, 'landing.html', {'data':l,'name':'vaishali'}) # yha se data ni bhejenge to button flip ho jayegi or default k liye name bhej rhe hai:
    
