from django.shortcuts import render

# Create your views here.
def sum(request):
    return render(request,'sum.html')


def result(request):
    n1 = int(request.POST['num1'])
    n2 = int(request.POST['num2'])

    s = n1 + n2

    return render(request,'result.html',{'sum': s})