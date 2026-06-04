from django.db import models
from django.contrib.auth.models import User

class Allergy(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class DietPlan(models.Model):
    GOAL_CHOICES = [('zayiflama', 'Kilo Verme'), ('koruma', 'Kilo Koruma'), ('hacim', 'Kilo Alma (Hacim)')]
    BUDGET_CHOICES = [('dusuk', 'Öğrenci/Düşük Bütçe'), ('orta', 'Standart Bütçe'), ('yuksek', 'Premium/Yüksek Bütçe')]
    DIET_TYPE_CHOICES = [('standart', 'Standart (Hepçil)'), ('vejetaryen', 'Vejetaryen'), ('vegan', 'Vegan'), ('keto', 'Ketojenik')]
    # YENİ: Diyetin öğün yapısı kategorisi
    MEAL_PATTERN_CHOICES = [('two', '2 Ana Öğün (Aralıklı Oruç)'), ('three', '3 Ana Öğün'), ('snack', '3 Ana + 1 Ara Öğün')]

    title = models.CharField(max_length=100)
    description = models.TextField()
    calories = models.IntegerField()
    meals_content = models.TextField(blank=True, null=True, verbose_name="7 Günlük Öğün İçeriği")
    
    goal_type = models.CharField(max_length=20, choices=GOAL_CHOICES, default='koruma')
    budget_level = models.CharField(max_length=20, choices=BUDGET_CHOICES, default='orta')
    diet_type = models.CharField(max_length=20, choices=DIET_TYPE_CHOICES, default='standart')
    meal_pattern = models.CharField(max_length=20, choices=MEAL_PATTERN_CHOICES, default='three') # Yeni alan
    
    is_premium = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.calories} kcal) - {self.get_meal_pattern_display()}"

class UserProfile(models.Model):
    GENDER_CHOICES = [('E', 'Erkek'), ('K', 'Kadın')]
    ACTIVITY_CHOICES = [
        ('1.2', 'Masa Başı / Hareketsiz'),
        ('1.375', 'Hafif Egzersiz (Haftada 1-3 gün)'),
        ('1.55', 'Orta Egzersiz (Haftada 3-5 gün)'),
        ('1.725', 'Ağır Egzersiz (Haftada 6-7 gün)')
    ]
    GOAL_CHOICES = [('zayiflama', 'Kilo Vermek'), ('koruma', 'Kilo Korumak'), ('hacim', 'Kilo Almak')]
    BUDGET_CHOICES = [('dusuk', 'Düşük Bütçeli (Ekonomik)'), ('orta', 'Standart Bütçe'), ('yuksek', 'Geniş Bütçe')]
    DIET_TYPE_CHOICES = [('standart', 'Farketmez (Standart)'), ('vejetaryen', 'Vejetaryen'), ('vegan', 'Vegan'), ('keto', 'Ketojenik')]
    
    MEDICAL_CHOICES = [
        ('none', 'Yok (Sağlıklıyım)'),
        ('insulin', 'İnsülin Direnci / Diyabet Eğilimi'),
        ('pcos', 'Polikistik Over Sendromu (PCOS)'),
        ('tansiyon', 'Tansiyon / Kalp Hassasiyeti (DASH)'),
        ('ibs', 'Hassas Bağırsak (Şişkinlik / IBS)')
    ]
    ATHLETE_CHOICES = [
        ('none', 'Standart Egzersiz'),
        ('strength', 'Kuvvet Odaklı (Örn: Direnç bantları, ağırlık)'),
        ('endurance', 'Dayanıklılık Odaklı (Örn: Futbol, voleybol, oryantiring)')
    ]
    # YENİ: Kullanıcının tercih edeceği öğün düzeni
    MEAL_PATTERN_CHOICES = [('two', '2 Ana Öğün (Aralıklı Oruç / IF)'), ('three', '3 Ana Öğün (Klasik Düzen)'), ('snack', '3 Ana + 1 Ara Öğün (Sık Beslenme)')]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    age = models.IntegerField(null=True, blank=True)
    height = models.FloatField(null=True, blank=True)
    weight = models.FloatField(null=True, blank=True)
    target_weight = models.FloatField(null=True, blank=True, verbose_name="Hedef Kilonuz")
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, null=True, blank=True)
    
    activity_level = models.CharField(max_length=10, choices=ACTIVITY_CHOICES, default='1.2')
    goal = models.CharField(max_length=20, choices=GOAL_CHOICES, default='zayiflama')
    budget_preference = models.CharField(max_length=20, choices=BUDGET_CHOICES, default='orta')
    diet_preference = models.CharField(max_length=20, choices=DIET_TYPE_CHOICES, default='standart')
    
    medical_condition = models.CharField(max_length=20, choices=MEDICAL_CHOICES, default='none')
    athlete_type = models.CharField(max_length=20, choices=ATHLETE_CHOICES, default='none')
    meal_pattern = models.CharField(max_length=20, choices=MEAL_PATTERN_CHOICES, default='three') # Yeni alan
    
    water_drank_today = models.FloatField(default=0.0)
    last_water_update = models.DateField(auto_now_add=True, null=True, blank=True)
    needs_detox = models.BooleanField(default=False)

    allergies = models.ManyToManyField(Allergy, blank=True)
    current_diet = models.ForeignKey(DietPlan, on_delete=models.SET_NULL, null=True, blank=True)
    diet_start_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.user.username} Profili"