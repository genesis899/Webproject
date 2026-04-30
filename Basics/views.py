from django.shortcuts import render

# Create your views here.
def Sum(request):
    if request.method=='POST':
        number1=int(request.POST.get('txt_num1'))
        number2=int(request.POST.get('txt_num2'))
        sum=number1+number2
        return render(request,'Basics/Sum.html',{'res':sum})
    else:
        return render(request,'Basics/Sum.html')

    


def Largest(request):
    if request.method=='POST':
        number1=int(request.POST.get('txt_num1'))
        number2=int(request.POST.get('txt_num2'))
        if (number1 > number2):
            Largest=number1
            return render(request,'Basics/Largest.html',{'res':Largest})
        else:
            Largest=number2
            return render(request,'Basics/Largest.html',{'res':Largest})
    else:
        return render(request,'Basics/Largest.html')

def Calculator(request):
    if request.method=='POST':
        number1=int(request.POST.get('txt_num1'))
        number2=int(request.POST.get('txt_num2'))
        op=request.POST.get('btn')
        if op=='+':
            result=number1+number2
        elif op=='-':
            result=number1-number2
        elif op=='*':
            result=number1*number2
        elif op=='/':
            result=number1/number2
        return render(request,'Basics/Calculator.html',{'res':result})
    else:
        return render(request,'Basics/Calculator.html')    