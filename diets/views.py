from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import CustomRegisterForm, UserProfileForm
from .models import UserProfile, DietPlan
from datetime import date, timedelta

def home(request):
    if request.user.is_authenticated:
        try:
            profile = request.user.profile
            if profile.current_diet:
                if profile.last_water_update != date.today():
                    profile.water_drank_today = 0.0
                    profile.last_water_update = date.today()
                    profile.needs_detox = False
                    profile.save()

                daily_water_target = round(profile.weight * 0.035, 1)

                if request.method == 'POST':
                    if 'new_weight' in request.POST:
                        try:
                            new_w = float(request.POST.get('new_weight'))
                            profile.weight = new_w
                            profile.save()
                            messages.success(request, f"Kilonuz {new_w} kg olarak güncellendi. Gelişiminizi takip ediyoruz!")
                        except ValueError:
                            pass
                    elif 'add_water' in request.POST:
                        profile.water_drank_today += 0.25
                        profile.save()
                        messages.success(request, "Harika! Bir bardak su içimi kaydedildi. 💧")
                    
                    # OTOMATİK DETOKS DİYETİNE GEÇİŞ ALGORİTMASI
                    elif 'sos_detox' in request.POST:
                        profile.needs_detox = True
                        
                        if profile.current_diet:
                            current_cal = profile.current_diet.calories
                            target_detox_cal = int(current_cal * 0.90) # Kaloriyi anında %10 düşür
                            
                            detox_diet = DietPlan.objects.filter(
                                goal_type=profile.goal,
                                budget_level=profile.budget_preference,
                                diet_type=profile.diet_preference,
                                meal_pattern=profile.meal_pattern,
                                calories__gte=target_detox_cal - 75,
                                calories__lte=target_detox_cal + 75
                            ).order_by('calories').first()
                            
                            if detox_diet:
                                profile.current_diet = detox_diet
                                messages.warning(request, f"🚨 SOS Modu Aktif! Diyetiniz otomatik olarak %10 daha düşük kalorili olan '{detox_diet.title}' detoks planı ile değiştirildi. Lütfen bol su tüketin!")
                            else:
                                messages.warning(request, "🚨 SOS Modu Aktif! Ancak sistemde daha düşük kalorili bir plan bulunamadı. Lütfen mevcut porsiyonlarınızı bugünlük biraz azaltın.")
                        
                        profile.save()

                    # YENİ: SOS İPTAL ETME VE OTOMATİK DÜZELTME ALGORİTMASI
                    elif 'cancel_sos' in request.POST:
                        profile.needs_detox = False
                        
                        # Eski (Normal) diyetini otomatik bulup geri yükleme işlemi
                        if profile.weight and profile.height and profile.age and profile.gender:
                            if profile.gender == 'E':
                                bmr = (10 * profile.weight) + (6.25 * profile.height) - (5 * profile.age) + 5
                            else:
                                bmr = (10 * profile.weight) + (6.25 * profile.height) - (5 * profile.age) - 161
                            
                            daily_cal = bmr * float(profile.activity_level)
                            
                            if profile.goal == 'zayiflama':
                                target_cal = int(daily_cal * 0.80)
                                min_limit = 1200 if profile.gender == 'K' else 1500
                                if target_cal < min_limit:
                                    target_cal = min_limit
                            elif profile.goal == 'hacim':
                                target_cal = int(daily_cal * 1.15)
                            else:
                                target_cal = int(daily_cal)
                                
                            normal_diet = DietPlan.objects.filter(
                                goal_type=profile.goal,
                                budget_level=profile.budget_preference,
                                diet_type=profile.diet_preference,
                                meal_pattern=profile.meal_pattern,
                                calories__gte=target_cal - 75,
                                calories__lte=target_cal + 75
                            ).order_by('calories').first()
                            
                            if normal_diet:
                                profile.current_diet = normal_diet
                                messages.success(request, "✅ SOS Modu başarıyla kapatıldı! Diyetiniz otomatik olarak eski normal kalori planınıza döndürüldü.")
                            else:
                                messages.success(request, "✅ SOS Modu kapatıldı! Lütfen 'Diyetimi Değiştir' butonuna tıklayarak menünüzü yenileyin.")
                                
                        profile.save()

                    return redirect('home')

                days_passed = 0
                if profile.diet_start_date:
                    days_passed = (date.today() - profile.diet_start_date).days
                
                weight_diff = 0
                if profile.target_weight and profile.weight:
                    weight_diff = round(abs(profile.weight - profile.target_weight), 1)

                context = {
                    'profile': profile,
                    'days_passed': days_passed,
                    'weight_diff': weight_diff,
                    'daily_water_target': daily_water_target,
                }
                return render(request, 'diets/dashboard.html', context)
        except UserProfile.DoesNotExist:
            pass
            
    return render(request, 'diets/home.html')

def register(request):
    if request.method == 'POST':
        form = CustomRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Hesabınız başarıyla oluşturuldu! Şimdi giriş yapabilirsiniz.')
            return redirect('login')
    else:
        form = CustomRegisterForm()
    return render(request, 'diets/register.html', {'form': form})

@login_required
def profile(request):
    try:
        user_profile = request.user.profile
    except UserProfile.DoesNotExist:
        user_profile = UserProfile(user=request.user)

    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=user_profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Fiziksel verileriniz ve sağlık profilleriniz başarıyla güncellendi!')
            return redirect('profile')
    else:
        form = UserProfileForm(instance=user_profile)

    return render(request, 'diets/profile.html', {'form': form})

@login_required
def generate_diet(request):
    try:
        profile = request.user.profile
    except UserProfile.DoesNotExist:
        return redirect('profile')

    if not profile.weight or not profile.height or not profile.age or not profile.gender:
        messages.warning(request, "Diyet hesaplanabilmesi için bilgilerinizi eksiksiz doldurun.")
        return redirect('profile')

    height_in_meters = profile.height / 100
    bmi = profile.weight / (height_in_meters ** 2)

    if bmi < 18.5 and profile.goal == 'zayiflama':
        messages.error(request, f"⛔ Tıbbi Uyarı: Vücut Kitle İndeksiniz {bmi:.1f} (Zayıf). Sağlık standartları gereği kilo verme diyeti uygulamanız risklidir.")
        return redirect('profile')

    if profile.gender == 'E':
        bmr = (10 * profile.weight) + (6.25 * profile.height) - (5 * profile.age) + 5
    else:
        bmr = (10 * profile.weight) + (6.25 * profile.height) - (5 * profile.age) - 161
    
    daily_calories = bmr * float(profile.activity_level)

    if profile.goal == 'zayiflama':
        target_calories = int(daily_calories * 0.80)
        min_limit = 1200 if profile.gender == 'K' else 1500
        if target_calories < min_limit:
            target_calories = min_limit
    elif profile.goal == 'hacim':
        target_calories = int(daily_calories * 1.15)
    else:
        target_calories = int(daily_calories)

    # MAKRORALIN BELİRLENMESİ
    p_ratio, c_ratio, f_ratio = 0.25, 0.50, 0.25

    if profile.diet_preference == 'keto':
        p_ratio, c_ratio, f_ratio = 0.25, 0.05, 0.70
    elif profile.diet_preference == 'vegan':
        p_ratio, c_ratio, f_ratio = 0.20, 0.55, 0.25
    
    if profile.diet_preference != 'keto':
        if profile.medical_condition in ['insulin', 'pcos']:
            p_ratio, c_ratio, f_ratio = 0.35, 0.30, 0.35
            
    if profile.athlete_type == 'strength':
        p_ratio, c_ratio, f_ratio = 0.35, 0.45, 0.20
    elif profile.athlete_type == 'endurance':
        p_ratio, c_ratio, f_ratio = 0.20, 0.60, 0.20

    if profile.needs_detox:
        target_calories = int(target_calories * 0.90)
        p_ratio, c_ratio, f_ratio = 0.35, 0.20, 0.45

    protein_grams = int((target_calories * p_ratio) / 4)
    carb_grams = int((target_calories * c_ratio) / 4)
    f_grams = int((target_calories * f_ratio) / 9)

    projected_date_str = None
    weeks_to_goal = 0

    if profile.target_weight and profile.target_weight != profile.weight:
        weight_diff = abs(profile.weight - profile.target_weight)
        daily_diff = abs(daily_calories - target_calories)

        if daily_diff > 0:
            days_to_goal = int((weight_diff * 7700) / daily_diff)
            weeks_to_goal = round(days_to_goal / 7)
            target_date = date.today() + timedelta(days=days_to_goal)
            months = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]
            projected_date_str = f"{target_date.day} {months[target_date.month - 1]} {target_date.year}"

    matching_diets = DietPlan.objects.filter(
        goal_type=profile.goal,
        budget_level=profile.budget_preference,
        diet_type=profile.diet_preference,
        meal_pattern=profile.meal_pattern,
        calories__gte=target_calories - 75,
        calories__lte=target_calories + 75,
        is_premium=False
    ).order_by('calories')[:6]

    context = {
        'bmr': int(bmr),
        'daily_calories': int(daily_calories),
        'target_calories': target_calories,
        'matching_diets': matching_diets,
        'protein_grams': protein_grams,
        'carb_grams': carb_grams,
        'fat_grams': f_grams,
        'projected_date_str': projected_date_str,
        'weeks_to_goal': weeks_to_goal,
        'target_weight': profile.target_weight,
        'current_weight': profile.weight,
    }
    return render(request, 'diets/my_diet.html', context)

@login_required
def select_diet(request, diet_id):
    selected_diet = get_object_or_404(DietPlan, id=diet_id)
    profile = request.user.profile
    profile.current_diet = selected_diet
    profile.diet_start_date = date.today()
    profile.save()
    messages.success(request, f"Tebrikler! '{selected_diet.title}' başarıyla seçildi.")
    return redirect('home')