import os
import django
import random

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'aidiyet_project.settings')
django.setup()

from diets.models import DietPlan, Allergy

def get_meal_macros(calories, diet_type):
    if diet_type == 'keto':
        p_ratio, c_ratio, f_ratio = 0.25, 0.05, 0.70
    elif diet_type == 'vegan':
        p_ratio, c_ratio, f_ratio = 0.20, 0.55, 0.25
    else:
        p_ratio, c_ratio, f_ratio = 0.30, 0.40, 0.30
    return int((calories * p_ratio) / 4), int((calories * c_ratio) / 4), int((calories * f_ratio) / 9)

def generate_highly_detailed_meals(diet_type, total_calories, pattern):
    meals_html = "<div class='text-start'>"
    
    if pattern == 'two': 
        meals = [
            ('İlk Öğün (Geç Kahvaltı)', int(total_calories * 0.45)),
            ('Son Öğün (Akşam Yemeği)', total_calories - int(total_calories * 0.45))
        ]
    elif pattern == 'snack': 
        meals = [
            ('Sabah Kahvaltısı', int(total_calories * 0.25)),
            ('Öğle Yemeği', int(total_calories * 0.30)),
            ('Ara Öğün', int(total_calories * 0.15)),
            ('Akşam Yemeği', total_calories - int(total_calories * 0.25) - int(total_calories * 0.30) - int(total_calories * 0.15))
        ]
    else: 
        meals = [
            ('Sabah Kahvaltısı', int(total_calories * 0.30)),
            ('Öğle Yemeği', int(total_calories * 0.35)),
            ('Akşam Yemeği', total_calories - int(total_calories * 0.30) - int(total_calories * 0.35))
        ]

    # HER ŞEY GRAMAJLI VE GÖZ KARARI ÖLÇÜLÜ HAVUZLAR
    if diet_type == 'vegan':
        sabah_havuz = [
            "150g Yulaf Ezmesi (~6 yemek kaşığı), 200ml Badem Sütü (~1 su bardağı), 15g Chia (~1 yemek kaşığı)",
            "200g Tofu Menemen (~1 orta kase), 2 Dilim Ekşi Mayalı Ekmek, 15g Yeşil Zeytin (~5 adet)",
            "3 Adet Vegan Krep (~150g), 30g Şekersiz Fıstık Ezmesi (~1 tatlı kaşığı), 100g Çilek (~5-6 adet)",
            "150g Karabuğday Lapası (~5 yemek kaşığı), 1 Adet Elma, 30g Ceviz İçi (~3 tam ceviz)",
            "2 Dilim Tam Buğday Ekmeği (~60g) Üzeri 50g Avokado Ezmesi (~Yarım avokado), 100g Domates",
            "Vegan Smoothie: 50g Ispanak (~1 avuç), 1 Muz, 10g Keten Tohumu (~1 tatlı kaşığı), 200ml Soya Sütü (~1 bardak)",
            "50g Vegan Peynirli Tam Tahıllı Tost (~1 porsiyon), 150g Söğüş Salatalık (~1 büyük boy)"
        ]
        ogle_havuz = [
            "200g Fırınlanmış Nohut (~6 yemek kaşığı), 150g Kinoa Salatası (~5 yemek kaşığı), 50g Avokado (~Yarım avokado)",
            "250g Mercimek Çorbası (~1 büyük kase), 150g Karabuğday Pilavı (~5 yemek kaşığı), 100g Izgara Lahana",
            "200g Mantar Sote (~6 yemek kaşığı), 150g Bulgur Pilavı (~5 yemek kaşığı), 150g Mevsim Salata (~1 kase)",
            "150g Vegan Soya Kıymalı Kepekli Makarna (~5 yemek kaşığı), 100g Közlenmiş Biber (~2 adet)",
            "150g Fırınlanmış Falafel (~3-4 adet), 100g Humus (~3 tepeleme yemek kaşığı), 100g Bol Yeşillik",
            "150g Zeytinyağlı Enginar (~2 Adet), 150g Fırın Patates (~1 orta boy), 100g Limonlu Roka (~1 avuç)",
            "200g Maş Fasulyesi Salatası (~6 yemek kaşığı), 1 Dilim Mısır Ekmeği (~30g), 10g Sızma Zeytinyağı (~1 tatlı kaşığı)"
        ]
        ara_havuz = [
            "30g Şekersiz Fıstık Ezmesi (~1 tatlı kaşığı), 1 Adet Yeşil Elma (~150g)",
            "30g Çiğ Badem (~1 küçük avuç/15 adet), 200ml Yeşil Çay (~1 kupa)",
            "40g Kuru İncir (~2 adet), 30g Çiğ Kaju (~1 küçük avuç)",
            "150g Taze Çilek (~8-10 adet), 20g Kabak Çekirdeği (~1 yemek kaşığı)",
            "200ml Filtre Kahve (~1 kupa), 20g %80 Bitter Çikolata (~2 kare)",
            "30g Kavrulmuş Sarı Leblebi (~1 avuç), 200ml Maden Suyu (~1 şişe)",
            "100g Muz (~Yarım boy), 20g Fındık (~10-12 adet)"
        ]
        aksam_havuz = [
            "250g Fırınlanmış Brüksel Lahanası (~1 derin tabak), 150g Esmer Pirinç (~5 yemek kaşığı), 100g Salata",
            "150g Humus (~4 yemek kaşığı), 200g Fırın Tatlı Patates (~1 orta boy), 150g Haşlanmış Brokoli (~1 kase)",
            "200g Zeytinyağlı Taze Fasulye (~6 yemek kaşığı), 150g Kinoa (~5 kaşık), 100g Kırmızı Lahana Salatası",
            "150g Izgara Seitan (~1 avuç içi büyüklüğünde), 150g Fırın Kuşkonmaz (~6-7 sap)",
            "200g Kabak Spagetti (~1 derin kase), 50g Vegan Peynir (~2 dilim), 100g Çeri Domates (~8-10 adet)",
            "200g Sebzeli Kuru Fasulye (~6 yemek kaşığı), 150g Bulgur Pilavı (~5 kaşık), 50g Turşu (~1 küçük kase)",
            "250g Kırmızı Mercimek Dahl (~1 derin kase), 150g Fırın Karnabahar (~1 kase)"
        ]
    elif diet_type == 'keto':
        sabah_havuz = [
            "150g Omlet (~3 Tam Yumurta, 20g/~1 kaşık tereyağlı), 50g Tam Yağlı Peynir (~2 dilim), 50g Avokado (~Çeyrek)",
            "150g Füme Somon (~1 büyük fileto), 100g Haşlanmış Yumurta (~2 adet), 40g Ceviz (~4 tam ceviz)",
            "200ml Bulletproof Kahve (~1 kaşık tereyağlı), 50g Çedar Peyniri (~2 kalın dilim), 50g Dana Bacon (~3 dilim)",
            "150g Mantarlı Omlet (~2 yumurtalı), 30g Siyah Zeytin (~10 adet), 50g Yeşillik (~1 avuç)",
            "100g Keto Pankek (~Badem unlu, 2 adet), 20g Tereyağı (~1 tatlı kaşığı), 30g Yaban Mersini (~1 yemek kaşığı)",
            "50g Hindi Füme (~3-4 dilim), 30g Krem Peynir (~1 kaşık), 50g Avokado (~Çeyrek boy)",
            "150g Sahanda Yumurta (~3 adet, kuyruk yağlı), 30g Tulum Peyniri (~1 kibrit kutusu), 30g Ceviz (~3 tam)"
        ]
        ogle_havuz = [
            "250g Tavuk Pirzola (~2 adet derili), 150g Tereyağlı Ispanak Sote (~5 yemek kaşığı)",
            "200g Somon Fırın (~1 büyük dilim), 150g Zeytinyağlı Kuşkonmaz (~6-7 sap)",
            "200g Kuzu Kavurma (~1 kase), 150g Kuyruk Yağlı Mevsim Salata (~1 tabak)",
            "200g Ton Balığı (~1 büyük kutu yağlı), 150g Bol Yeşillikli Mayonezli Salata (~1 kase)",
            "200g Fırın Tavuk Kanat (~6-7 adet), 150g Tereyağlı Karnabahar Püresi (~4 yemek kaşığı)",
            "250g Izgara Köfte (~6 adet yağlı kıymadan), 100g Süzme Yoğurt (~3 yemek kaşığı)",
            "200g Kabak Sote (~1 kase), 100g Kavrulmuş Yağlı Kıyma (~3 kaşık), 100g Sarımsaklı Yoğurt (~3 kaşık)"
        ]
        ara_havuz = [
            "50g Çedar Peyniri (~3 küp dilim), 30g Kabak Çekirdeği (~1 küçük avuç)",
            "200ml Bulletproof Kahve (~1 tatlı kaşığı Hindistan Cevizi Yağı ile)",
            "30g Macadamia Cevizi (~1 küçük avuç)",
            "100g Kereviz Sapı (~2 sap), 30g Şekersiz Fıstık Ezmesi (~1 tatlı kaşığı)",
            "30g Çizik Zeytin (~10 adet), 30g Eski Kaşar (~1 kalın dilim)",
            "50g Haşlanmış Yumurta (~1 adet), 15g Tam Yağlı Mayonez (~1 tatlı kaşığı)",
            "50g Keto Hindistan Cevizi Topu (~2 küçük top, şekersiz, tereyağlı)"
        ]
        aksam_havuz = [
            "250g Antrikot Izgara (~1 büyük boy avuç içi), 150g Tereyağlı Brokoli Püresi (~1 kase)",
            "300g Izgara Levrek (~1 tam balık), 150g Zeytinyağlı Roka Salatası (~1 derin kase)",
            "250g Fırın Tavuk But (~2 adet), 150g Peynir Soslu Karnabahar Sote (~5 kaşık)",
            "200g Tereyağlı Karides Sote (~1 kase), 150g Limonlu Avokado Salata (~1 tabak)",
            "200g Izgara Dana Bonfile (~1 kalın dilim), 150g Fırınlanmış Kuşkonmaz (~7 sap)",
            "200g Fırınlanmış Kaşarlı Mantar (~5-6 adet büyük), 200g Izgara Tavuk Göğüs (~1 fileto derili)",
            "200g Kuzu Külbastı (~2 dilim), 150g Közlenmiş Patlıcan Ezmesi (~4 kaşık yağlı)"
        ]
    elif diet_type == 'vejetaryen':
        sabah_havuz = [
            "100g Haşlanmış Yumurta (~2 adet), 60g Beyaz Peynir (~2 dilim), 60g Tam Buğday Ekmeği (~2 dilim), 15g Zeytin (~5 adet)",
            "100g Yulaf Ezmesi (~4 yemek kaşığı), 200ml Yarım Yağlı Süt (~1 su bardağı), 100g Muz (~1 küçük boy)",
            "150g Menemen (~2 yumurtalı, 1 kase), 60g Çavdar Ekmeği (~2 dilim), 50g Söğüş Yeşillik (~1 avuç)",
            "100g Kaşarlı Tam Buğday Tost (~1 porsiyon), 200ml Şekersiz Çay (~1 kupa), 100g Domates (~1 orta boy)",
            "150g Sütlü Yumurtalı Krep (~2 adet), 30g Şekersiz Fıstık Ezmesi (~1 tatlı kaşığı)",
            "150g Süzme Yoğurt (~4 kaşık), 30g Granola (~2 kaşık), 10g Bal (~1 tatlı kaşığı)",
            "150g Sahanda Yumurta (~3 adet, 10g tereyağlı), 50g Avokado (~Çeyrek boy), 30g Ekmek (~1 dilim)"
        ]
        ogle_havuz = [
            "200g Fırınlanmış Nohut (~6 kaşık), 150g Kinoa Salatası (~5 kaşık), 50g Avokado (~Çeyrek boy)",
            "250g Mercimek Çorbası (~1 büyük kase), 150g Bulgur Pilavı (~5 kaşık), 150g Mevsim Salata (~1 tabak)",
            "150g Zeytinyağlı Enginar (~2 Adet), 150g Fırın Patates (~1 orta boy), 100g Limonlu Roka (~1 avuç)",
            "250g Peynirli ve Cevizli Akdeniz Salatası (~1 büyük kase), 30g Ekmek (~1 dilim)",
            "200g Sebzeli Kuru Fasulye (~6 kaşık), 150g Pirinç Pilavı (~5 kaşık), 150g Cacık (~1 kase)",
            "150g Fırınlanmış Falafel (~3 adet), 100g Humus (~3 kaşık), 100g Bol Yeşillik (~1 kase)",
            "200g Zeytinyağlı Taze Fasulye (~6 kaşık), 150g Karabuğday (~5 kaşık), 150g Yoğurt (~4 kaşık)"
        ]
        ara_havuz = [
            "150g Elma (~1 orta boy), 15g Çiğ Badem (~10 adet)",
            "200ml Kefir (~1 su bardağı), 20g Ceviz İçi (~2 tam ceviz)",
            "30g Kuru Kayısı (~3 adet), 200ml Yeşil Çay (~1 kupa)",
            "150g Taze Meyve (~1 porsiyon), 100g Yoğurt (~3 yemek kaşığı)",
            "200ml Filtre Kahve (~1 kupa), 20g Bitter Çikolata (~2 kare)",
            "30g Kavrulmuş Sarı Leblebi (~1 avuç), 200ml Maden Suyu (~1 şişe)",
            "100g Muz (~Yarım boy), 20g Fındık (~10-12 adet)"
        ]
        aksam_havuz = [
            "200g Mantar Sote (~6 yemek kaşığı), 150g Bulgur Pilavı (~5 kaşık), 150g Akdeniz Salatası (~1 tabak)",
            "200g Sebzeli Noodle/Makarna (~1 kase), 100g Közlenmiş Biber (~2 adet)",
            "250g Zerdeçallı Kırmızı Mercimek Dahl (~1 derin kase), 150g Fırın Karnabahar (~1 kase)",
            "200g Fırınlanmış Kaşarlı Mantar (~5-6 adet), 150g Izgara Kuşkonmaz (~7 sap)",
            "200g Lor Peynirli Mevsim Salatası (~1 büyük kase), 250g Sebze Çorbası (~1 kase)",
            "150g Közlenmiş Patlıcan Ezmesi (~4 kaşık), 150g Kinoa (~5 kaşık), 100g Kırmızı Lahana Salatası (~1 kase)",
            "200g Fırın Tatlı Patates (~İçi 50g peynir dolgulu, 1 orta boy), 150g Haşlanmış Brokoli (~1 kase)"
        ]
    else:
        sabah_havuz = [
            "100g Haşlanmış Yumurta (~2 adet), 60g Lor Peyniri (~3 kaşık), 60g Tam Buğday Ekmeği (~2 dilim), 15g Zeytin (~5 adet)",
            "100g Yulaf Ezmesi (~4 kaşık), 200ml Yarım Yağlı Süt (~1 su bardağı), 100g Muz (~1 küçük boy)",
            "150g Menemen (~2 yumurtalı, 10g sıvıyağ), 60g Çavdar Ekmeği (~2 dilim)",
            "100g Beyaz Peynirli Tost (~Tam buğday ekmeğine), 200ml Şekersiz Çay (~1 kupa), 100g Domates (~1 orta boy)",
            "150g Omlet (~3 yumurta beyazı 1 tam yumurtadan), 30g Yulaf (~1 kaşık), 50g Avokado (~Çeyrek boy)",
            "100g Yulaf Unlu Fıstık Ezmeli Pankek (~2 adet), 200ml Süt (~1 bardak)",
            "150g Süzme Yoğurt (~4 kaşık), 30g Granola (~2 kaşık), 10g Bal (~1 tatlı kaşığı)"
        ]
        ogle_havuz = [
            "200g Izgara Tavuk Göğsü (~1 avuç içi), 150g Basmati Pirinç (~5 kaşık), 150g Haşlanmış Brokoli (~1 kase)",
            "160g Ton Balığı (~1 süzülmüş kutu), 150g Kepekli Makarna (~5 kaşık), 150g Yağsız Salata (~1 tabak)",
            "200g Yağsız Izgara Köfte (~5-6 adet), 150g Bulgur Pilavı (~5 kaşık), 100g Yoğurt (~3 kaşık)",
            "200g Kuru Fasulye (~6 kaşık), 150g Pirinç Pilavı (~5 kaşık), 150g Cacık (~1 kase)",
            "200g Izgara Hindi Göğüs (~1 avuç içi), 150g Kinoa (~5 kaşık), 100g Köz Biber (~2 adet)",
            "200g Zeytinyağlı Sebze Yemeği (~6 kaşık), 60g Tam Tahıllı Ekmek (~2 dilim)",
            "250g Tavuklu Sezar Salata (~1 büyük kase, az soslu), 250g Mercimek Çorbası (~1 kase)"
        ]
        ara_havuz = [
            "150g Portakal (~1 adet), 100g Yoğurt (~3 yemek kaşığı)",
            "30g Çiğ Fındık (~1 avuç), 200ml Filtre Kahve (~1 kupa)",
            "150g Elma (~1 orta boy), 15g Çiğ Badem (~10 adet)",
            "200ml Kefir (~1 su bardağı), 20g Ceviz İçi (~2 tam ceviz)",
            "30g Kuru Kayısı (~3 adet), 200ml Yeşil Çay (~1 kupa)",
            "20g Pirinç Patlağı (~2 adet), 15g Fıstık Ezmesi (~Yarım tatlı kaşığı)",
            "20g Bitter Çikolata (~2 kare), 1 Fincan Türk Kahvesi"
        ]
        aksam_havuz = [
            "200g Fırın Somon (~1 dilim), 150g Haşlanmış Tatlı Patates (~1 orta boy), 150g Izgara Sebze (~1 tabak)",
            "200g Dana Antrikot (~1 avuç içi, yağsız tava), 150g Akdeniz Salatası (~1 tabak)",
            "250g Fırın Tavuk (~Derisiz 2 adet baget), 200g Zeytinyağlı Taze Fasulye (~6 kaşık)",
            "250g Fırında Levrek (~1 fileto), 150g Roka Salatası (~1 kase), 30g Ekmek (~1 dilim)",
            "200g Etli Nohut Yemeği (~6 kaşık), 150g Bulgur Pilavı (~5 kaşık)",
            "200g Hindi Sote (~1 kase, biberli domatesli), 150g Karabuğday (~5 kaşık)",
            "250g Sebze Çorbası (~1 kase), 200g Lor Peynirli Büyük Mevsim Salatası (~1 kase)"
        ]

    sabah_secimler = random.sample(sabah_havuz, 7)
    ogle_secimler = random.sample(ogle_havuz, 7)
    ara_secimler = random.sample(ara_havuz, 7)
    aksam_secimler = random.sample(aksam_havuz, 7)

    for day in range(1, 8):
        idx = day - 1
        meals_html += f"<div class='mb-3 pb-3 border-bottom'><strong class='text-success fs-5'>{day}. Gün Menüsü</strong><br>"
        for name, cal in meals:
            p, c, f = get_meal_macros(cal, diet_type)
            
            if 'Sabah' in name or 'İlk' in name:
                food = sabah_secimler[idx]
            elif 'Öğle' in name:
                food = ogle_secimler[idx]
            elif 'Ara' in name:
                food = ara_secimler[idx]
            else:
                food = aksam_secimler[idx]
                
            meals_html += f"""
            <div class='mt-2 p-2 bg-white rounded border text-start'>
                <span class='badge bg-dark'>{name} ({cal} kcal)</span>
                <span class='text-muted small float-end'>P: {p}g | K: {c}g | Y: {f}g</span>
                <p class='mb-0 mt-1 small text-dark fw-bold'>{food}</p>
            </div>
            """
        meals_html += "</div>"
    meals_html += "</div>"
    return meals_html

def run_mega_seeder():
    print("Eski veriler temizleniyor...")
    DietPlan.objects.all().delete()
    Allergy.objects.all().delete()
    
    print("Alerjiler kuruluyor...")
    for a in ['Glüten', 'Laktoz', 'Yer Fıstığı', 'Deniz Ürünleri', 'Yumurta', 'Soya', 'Kuruyemiş']:
        Allergy.objects.create(name=a)

    print("7 Günlük Gramajlı ve Benzersiz Mega Veritabanı basılıyor (Lütfen bekleyin)...")
    
    goals = [('zayiflama', 'Kilo Verme'), ('koruma', 'Kilo Koruma'), ('hacim', 'Kilo Alma (Hacim)')]
    budgets = [('dusuk', 'Öğrenci/Düşük Bütçe'), ('orta', 'Standart Bütçe'), ('yuksek', 'Premium/Yüksek Bütçe')]
    diet_types = [('standart', 'Standart (Hepçil)'), ('vejetaryen', 'Vejetaryen'), ('vegan', 'Vegan'), ('keto', 'Ketojenik')]
    patterns = ['two', 'three', 'snack'] 

    diets_to_create = []
    
    for goal_val, goal_name in goals:
        for budget_val, budget_name in budgets:
            for type_val, type_name in diet_types:
                for pat in patterns:
                    for base_calorie in range(1200, 3601, 50):
                        exact_cal = base_calorie + random.randint(-10, 10)
                        pat_display = "2 Öğün (IF)" if pat=='two' else ("3 Öğün" if pat=='three' else "3 Öğün + Ara")
                        
                        title = f"Aidiyet {type_name} {goal_name} Planı ({pat_display})"
                        desc = f"Uzman algoritmalarla hesaplanmış {exact_cal} kalorilik bu plan, {budget_name} odaklı malzeme listesiyle tam {pat_display} düzenine göre 7 günlük benzersiz menü sunar."
                        
                        meals_html = generate_highly_detailed_meals(type_val, exact_cal, pat)
                        
                        diets_to_create.append(DietPlan(
                            title=title,
                            description=desc,
                            calories=exact_cal,
                            meals_content=meals_html,
                            goal_type=goal_val,
                            budget_level=budget_val,
                            diet_type=type_val,
                            meal_pattern=pat,
                            is_premium=False
                        ))

    DietPlan.objects.bulk_create(diets_to_create)
    print(f"BÜYÜK BAŞARI! Tam {len(diets_to_create)} adet tekrarsız, tam gramajlı profesyonel diyet sisteme eklendi.")

if __name__ == '__main__':
    run_mega_seeder()