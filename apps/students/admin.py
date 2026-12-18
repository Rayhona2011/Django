from django.contrib import admin
from.models import Student , Message , Kurs , Davomat ,Tolov
# Register your models here.
class StudentAdmin(admin.ModelAdmin):
    list_display =('orin','name','kursi','davomat','imtihon_ball','umumiy_ball',)
    list_filter =('kurs',)
admin.site.register(Tolov)    
admin.site.register(Student)
admin.site.register(Message)
admin.site.register(Kurs)
admin.site.register(Davomat)