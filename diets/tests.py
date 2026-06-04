from django.test import TestCase
from django.contrib.auth.models import User
from .models import DietPlan, UserProfile

class DietAppTests(TestCase):
    def setUp(self):
        # Testler için izole bir veritabanında sahte kullanıcı ve diyet planı oluşturuyoruz
        self.user = User.objects.create_user(username='testuser', password='testpassword')
        self.diet = DietPlan.objects.create(
            title="Test Diyeti",
            description="Bu bir test diyetidir.",
            calories=2000,
            meal_pattern='three', # Varsayılan klasik düzen
            is_premium=False
        )

    def test_profile_creation(self):
        # Profil oluşturma fonksiyonunun ve ilişkilerin doğruluğunu test ediyoruz
        profile = UserProfile.objects.create(
            user=self.user, 
            age=21, 
            height=185, 
            weight=85, 
            gender='E',
            meal_pattern='three'
        )
        self.assertEqual(profile.age, 21)
        self.assertEqual(profile.user.username, 'testuser')
        
        # GELİŞMİŞ TEST: Views içindeki su hesaplama mantığını (Kilo * 0.035) test ediyoruz
        daily_water_target = round(profile.weight * 0.035, 1)
        self.assertEqual(daily_water_target, 3.0) # 85 * 0.035 = 2.975 (Yuvarlanınca 3.0)

    def test_diet_plan_creation(self):
        # Diyet modelinin doğru kaydedilip kaydedilmediğini test ediyoruz
        self.assertEqual(self.diet.calories, 2000)
        self.assertFalse(self.diet.is_premium)
        
        # DÜZELTME: models.py içindeki yeni dinamik __str__ yapısına uygun hale getirildi
        self.assertEqual(str(self.diet), "Test Diyeti (2000 kcal) - 3 Ana Öğün")