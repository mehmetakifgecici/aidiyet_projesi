from django.contrib import admin
from .models import Allergy, DietPlan, UserProfile

# Diyet planlarını admin panelinde daha düzenli görmek için
@admin.register(DietPlan)
class DietPlanAdmin(admin.ModelAdmin):
    list_display = ('title', 'calories', 'is_premium')
    list_filter = ('is_premium',)

# Kullanıcı profillerini daha detaylı listelemek için
@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'age', 'gender', 'weight', 'height', 'current_diet')

# Alerjileri standart şekilde ekliyoruz
admin.site.register(Allergy)