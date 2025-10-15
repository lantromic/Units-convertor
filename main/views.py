from django.shortcuts import render
from django.http import request, HttpResponse

def length(request):
    category = 'length'
    if request.method == 'POST':
        try:
            value = float(request.POST.get('value'))
        except:
            return HttpResponse('enter a number')
        cat1 = request.POST.get('length1')
        cat2 = request.POST.get('length2')
        
        conversion_to_meter = {
        'millimeter': 0.001,
        'centimeter': 0.01,
        'meter': 1,
        'kilometer': 1000,
        'inch': 0.0254,
        'foot': 0.3048,
        'yard': 0.9144,
        'mile': 1609.34,
        }

        val_in_meter = value * conversion_to_meter[cat1]
        result = val_in_meter / conversion_to_meter[cat2]
        result = f'{value} {cat1} = {result} {cat2}'
        return render(request,'main/index.html',{'result':result})

    return render(request,'main/index.html',{'category':category})

def weight(request):
    category = 'weight'

    if request.method == 'POST':
        try:
            value = float(request.POST.get('value'))
        except:
            return HttpResponse('enter a number')
        cat1 = request.POST.get('weight1')
        cat2 = request.POST.get('weight2')
        
        conversion_to_gram = {
        'milligram': 0.001,
        'gram': 1,
        'kilogram': 1000,
        'ounce': 28.3495,
        'pound': 453.592,
        }

        val_in_gram = value * conversion_to_gram[cat1]
        result = val_in_gram / conversion_to_gram[cat2]
        result = f'{value} {cat1} = {result} {cat2}'
        return render(request,'main/index.html',{'result':result})

    return render(request,'main/index.html',{'category':category})

def temp(request):
    category = 'temp'

    if request.method == 'POST':
        value = float(request.POST.get('value'))
        from_unit = request.POST.get('temp1')
        to_unit = request.POST.get('temp2')

        # Convert to Celsius first
        if from_unit == 'fahrenheit':
            value_c = (value - 32) * 5/9
        elif from_unit == 'kelvin':
            value_c = value - 273.15
        else:
            value_c = value

        # Convert from Celsius to target
        if to_unit == 'fahrenheit':
            result = (value_c * 9/5) + 32
        elif to_unit == 'kelvin':
            result = value_c + 273.15
        else:
            result = value_c
        
        result = f'{value} {from_unit} = {result} {to_unit}'
        return render(request,'main/index.html',{'result':result})

    return render(request,'main/index.html',{'category':category})