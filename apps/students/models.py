from django.db import models

# Create your models here.
class Kurs(models.Model):
    type =models.CharField(max_length=150)
    price =models.IntegerField()
    name =models.CharField(max_length=150)
    info =models.CharField(max_length=300)
    teacher =models.CharField(max_length=150)
    students_number = models.IntegerField()

    def __str__(self):
        return self.name


class Student(models.Model):
    kurs =models.ForeignKey(Kurs , on_delete=models.CASCADE )
    orin =models.IntegerField()
    name =models.CharField(max_length=150)
    kursi =models.CharField(max_length=150)
    davomat=models.IntegerField()
    imtihon_ball =models.IntegerField()
    umumiy_ball =models.IntegerField()

    def __str__(self):
        return self.name

    
class Message(models.Model):
    ism = models.CharField(max_length=250)
    phone_number = models.CharField(max_length=100)
    birth_date = models.DateField()

    def __str__(self):
        return self.ism    



class Davomat(models.Model):
    kurs =models.ForeignKey(Kurs , on_delete=models.CASCADE)
    talaba_fish =models.CharField(max_length=200)
    sana = models.DateField()
    holat =models.CharField(max_length=150)


    def __str__(self):
        return self.talaba_fish
    

class Tolov(models.Model):
    talaba_fish = models.CharField(max_length=150)
    kurs = models.CharField(max_length=150)
    sana = models.CharField(max_length=50)
    summa = models.IntegerField()
    toladi = models.BooleanField(default=False)

    def __str__(self):
        return self.talaba_fish