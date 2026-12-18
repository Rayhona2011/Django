from django.shortcuts import render,redirect
from.models import Student,Message,Kurs,Davomat,Tolov
# Create your views here.
def index(request):
    if request.method == "POST":
        ism =request.POST.get('ism')
        phone_number =request.POST.get('telefon')
        birth_date =request.POST.get('tugilgan_kun')
        Message.objects.create(ism = ism , phone_number = phone_number , birth_date =birth_date)
        return redirect('/?yuborildi=1')
    
    tolovlar = Tolov.objects.all()
    tolaganlar = Tolov.objects.filter(toladi=True)
    tolamaganlar = Tolov.objects.filter(toladi=False)

    students =Student.objects.all()
    kurs =Kurs.objects.all()
    davomat = Davomat.objects.all()
    context ={
        'davomat' : davomat,
        'students' : students,
        'kurs' : kurs,
        'tolovlar' : tolovlar,
        'tolaganlar' : tolaganlar,
        'tolamaganlar' : tolamaganlar,
    }
    return render(request,'index.html', context)

