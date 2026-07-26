import streamlit as st
import streamlit.components.v1 as components
import datetime

# Sayfa Yapılandırması
st.set_page_config(
    page_title="Ajandanı kontrol eder misin, hangi gün boşsun?",
    page_icon="💌",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Arayüzü Temizleme ve Genel Buton Tasarımı
st.markdown("""
    <style>
    #MainMenu {visibility: hidden;}
    header {visibility: hidden;}
    footer {visibility: hidden;}
    
    .stButton > button {
        width: 100%;
        height: 60px;
        border-radius: 30px;
        font-size: 20px !important;
        font-weight: bold;
    }

    h1 {
        text-align: center;
        font-size: 32px !important;
        padding-bottom: 20px;
    }
    </style>
""", unsafe_allow_html=True)

# Sayfa Geçişlerini Yönetmek İçin Session State
if 'adim' not in st.session_state:
    st.session_state.adim = 1

# --- ADIM 1: KARŞILAMA EKRANI ---
if st.session_state.adim == 1:
    st.title("Benimle date'e çıkar mısın sayın İrem Yaman Hanımefendi Hazretleri?")
    
    st.write("")
    st.write("")
    
    st.markdown("<h4 style='text-align: center; color: #a3a8b8; font-weight: normal; margin-bottom: 30px;'>Benimle buluşmak zaten harika bir plan, detayları içeride sen halledersin... 😎</h4>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("Eveeeeet! 💖", type="primary"):
            st.session_state.adim = 2
            st.session_state.balon_goster = True 
            st.rerun() 
            
    with col2:
        hayir_tiklandi = st.button("Hayır 💔")
        
        if hayir_tiklandi:
            st.toast("Çabuk git diğer seçeneği seç!!!", icon="🚫")

    components.html("""
        <script>
        const doc = window.parent.document;
        const buttons = Array.from(doc.querySelectorAll('button'));
        const hayirBtn = buttons.find(b => b.innerText.includes("Hayır"));
        
        if (hayirBtn) {
            hayirBtn.addEventListener('mouseover', function() {
                const x = Math.floor(Math.random() * 150); 
                const y = Math.floor(Math.random() * 300) - 150; 
                this.style.transform = `translate(${x}px, ${y}px)`;
                this.style.transition = "transform 0.15s ease-out";
            });
        }
        </script>
    """, height=0, width=0)


# --- ADIM 2: TAKVİM VE ZAMAN SEÇİMİ ---
elif st.session_state.adim == 2:
    
    if st.session_state.get('balon_goster', False):
        st.balloons()
        st.session_state.balon_goster = False

    st.title("Harika! Ne zaman olsun pekii? ")
    st.success("Doğru seçimi yaptın kız, Aferin! Şimdi sıra planlamada.")
    
    st.write("Lütfen uygun olduğun tarihi ve süreyi seç:")
    
    bugun = datetime.date.today()
    secilen_tarih = st.date_input("Hangi gün?", min_value=bugun)
    
    musaitlik_durumu = st.selectbox(
        "Zaman planı yapalım:",
        ["Seçim yapınız...", "Belirli bir süre ayırabilirim", "Tüm Gün Boşum,Sana ömrüm feda! <3"]
    )
    
    if musaitlik_durumu == "Tüm Gün Boşum,Sana ömrüm feda! <3":
        st.error("Sen hep meşgulsündür saçmalama, doğru düzgün bir saat seç! 😒")
        
    elif musaitlik_durumu == "Belirli bir süre ayırabilirim":
        secilen_sure = st.slider("Kaç saat ayırabilirsin?", min_value=1.0, max_value=8.0, value=2.0, step=0.5)
        
        saat_secenekleri = [
            "16:00", "16:30", "17:00", "17:30", "18:00", 
            "18:30", "19:00", "19:30", "20:00", "20:30", "21:00"
        ]
        
        secilen_saat_str = st.selectbox("Başlangıç saatini seç:", saat_secenekleri, index=4) 
        
        saat_int, dakika_int = map(int, secilen_saat_str.split(':'))
        baslangic_saati = datetime.time(saat_int, dakika_int)
        
        baslangic_dt = datetime.datetime.combine(bugun, baslangic_saati)
        bitis_dt = baslangic_dt + datetime.timedelta(hours=secilen_sure)
        
        st.info(f"Yani planımız **{baslangic_saati.strftime('%H:%M')}** ile **{bitis_dt.strftime('%H:%M')}** arasında olacak. Ona göre en az bir saat öncesinden hazır olmanı öneririm İremcim.")
        
        st.write("")
        if st.button("Devam Et ➡️", type="primary"):
            st.session_state.tarih = secilen_tarih
            st.session_state.sure = secilen_sure
            st.session_state.baslangic_saati = baslangic_saati.strftime('%H:%M')
            st.session_state.bitis_saati = bitis_dt.strftime('%H:%M')
            st.session_state.adim = 3
            st.rerun()


# --- ADIM 3: ETKİNLİK VE MEKAN SEÇİMİ ---
elif st.session_state.adim == 3:
    st.title("Geldik en önemli kısıma!")
    st.write("Planı netleştiriyoruz. Ne yapmak istersiniz İrem Hanım?")
    
    etkinlik = st.radio(
        "Aktivite Seçimi:",
        ["Seçimini yap...", "🍔 Yemek Yiyelim", "☕ Kahve İçelim", "🍰 Tatlı Yiyelim", "🎬 Sinemaya Gidelim", "🎳 Bowling / Oyun", "🤷‍♀️ Sana Bırakıyorum!"]
    )
    
    mekan_secimi = None
    yemek_turu = None 
    
    # 1. YEMEK SEÇİMİ VE ALT MENÜLERİ
    if etkinlik == "🍔 Yemek Yiyelim":
        st.write("Aç ayı oynamaz diye boşuna dememişler, aferin aslkfjaslkjflak. Ne yiyelim? 😋​")
        yemek_turu = st.selectbox(
            "Yemek Tercihi:", 
            ["Seçimini yap...", "Burger 🍔", "Pizza 🍕", "Döner 🥙", "Tantuni 🌯", "Makarna 🍝", "Fark Etmez, Sen Seç 🤷‍♀️"]
        )
        
        if yemek_turu == "Burger 🍔":
            mekan_secimi = st.selectbox("Mekan:", ["Seçimini yap...", "Mama's Burger", "Fel's Burger", "Burger King", "Popeyes", "Fark Etmez, Sana Bırakıyorum 😎"])
        elif yemek_turu == "Pizza 🍕":
            mekan_secimi = st.selectbox("Mekan:", ["Seçimini yap...", "Terra Pizza", "Evreka Pizza", "Express Lounge", "Fark Etmez, Sana Bırakıyorum 😎"])
        elif yemek_turu == "Döner 🥙":
            mekan_secimi = st.selectbox("Mekan:", ["Seçimini yap...", "Hatay Döner", "Öncü Döner", "Maydanoz Döner", "Fark Etmez, Sana Bırakıyorum 😎"])
        elif yemek_turu == "Tantuni 🌯":
            mekan_secimi = st.selectbox("Mekan:", ["Seçimini yap...", "Güler Tantuni", "Asel Tantuni", "Er Tantuni", "Hatıra Tantuni", "Mersin Tantuni", "Fark Etmez, Sana Bırakıyorum 😎"])
        elif yemek_turu == "Makarna 🍝":
            mekan_secimi = st.selectbox("Mekan:", ["Seçimini yap...", "Govala", "Chubby", "Le Monte", "Fark Etmez, Sana Bırakıyorum 😎"])
        elif yemek_turu == "Fark Etmez, Sen Seç 🤷‍♀️":
            mekan_secimi = "Sana Bırakıldı"

    # 2. KAHVE SEÇİMİ VE MEKANLARI
    elif etkinlik == "☕ Kahve İçelim":
        st.write("Ice Caramel Macchiato içmek istediğiniz yeri seçiniz lütfen!")
        mekan_secimi = st.selectbox(
            "Mekan Tercihi:", 
            ["Seçimini yap...", "Heffalump", "Belize", "Wise", "Milklaç", "Starbucks", "Fark Etmez, Sana Bırakıyorum 😎"]
        )
        
    # 3. TATLI SEÇİMİ VE MEKANLARI
    elif etkinlik == "🍰 Tatlı Yiyelim":
        st.write("Tatlı yiyelim, tatlı konuşalım! 😋​")
        mekan_secimi = st.selectbox(
            "Tatlıcı Tercihi:", 
            ["Seçimini yap...", "Şebnem Pastanesi", "Milklaç", "Hb Waffle", "Lora", "Fark Etmez, Sana Bırakıyorum 😎"]
        )
        
    # 4. SİNEMA
    elif etkinlik == "🎬 Sinemaya Gidelim":
        st.success("Güzel fikir, Spider-Man'in yeni filmi çıkmış önerimi buraya yazdım bak direkt ya o ya da Oddysey olsun bence. Sen ne istiyosan not kısmına yaz ya da direkt bana da yazabilirsin sdjfdskljgslk aynısı sonuçta")
        mekan_secimi = "Sinenas"

    # 5. BOWLING
    elif etkinlik == "🎳 Bowling / Oyun": # İŞTE BURAYI DÜZELTTİK
        st.success("Harika, yenilmeye hazır ol askjfhjkashfjka")
        mekan_secimi = "AVM (Park Karaman)"
        
    # 6. SANA BIRAKILDI
    elif etkinlik == "🤷‍♀️ Sana Bırakıyorum!":
        st.success("Bunu seçersen ki hiç sanmıyorum, şaşırırım valla şaşırttın beni.")
        mekan_secimi = "Sana Bırakıldı"

    # --- EKSTRA SEÇENEKLER VE NOT ALANI ---
    if mekan_secimi and mekan_secimi != "Seçimini yap...":
        st.write("---") 
        st.write("### Planı biraz daha tatlandıralım mı?")
        
        ekstralar = st.multiselect(
            "Ana plandan sonra ne yapalım? (İsteğe bağlı, birden fazla seçebilirsin)",
            [
                "☕ Birer kahve alalım",
                "🚶‍♀️ Sakin bir yürüyüş yapalım",
                "🌳 Parkta/Açık havada oturalım", 
                "🍦 Dondurma yiyelim", 
                "🎬 Filme girelim",
                "🏍️ Biraz motorla turlayalım",
                "🗣️ Bol bol sohbet edelim ama bol bol"
            ]
        )
        
        ekstra_not = st.text_area("Bana iletmek istediğiniz özel bir notunuz var mı İrem Hanım? 📝", placeholder="Örn= Yusuf çok komiksin,harikasın,mükemmelsin, bayılıyorum sana gibi notlar güzel olurdu askjfhasjk")
        
        st.write("")
        if st.button("Seçimleri Onayla 🚀", type="primary"):
            st.session_state.etkinlik = etkinlik
            st.session_state.yemek_turu = yemek_turu
            st.session_state.mekan = mekan_secimi
            st.session_state.ekstralar = ekstralar
            st.session_state.ekstra_not = ekstra_not
            st.session_state.adim = 4
            st.rerun()


# --- ADIM 4: SONUÇ VE BİLDİRİM EKRANI ---
elif st.session_state.adim == 4:
    st.balloons() 
    st.title("Plan Hazır! 🎉")
    st.write("Mükemmel seçimler! İşte Date Planımız:")
    
    st.success(f"**📅 Tarih:** {st.session_state.tarih.strftime('%d.%m.%Y')}")
    st.success(f"**⏰ Saat:** {st.session_state.baslangic_saati} - {st.session_state.bitis_saati}")
    
    if st.session_state.yemek_turu and st.session_state.yemek_turu != "Seçimini yap...":
        st.success(f"**🎯 Ne Yapıyoruz:** {st.session_state.etkinlik.split(' ', 1)[1]} ({st.session_state.yemek_turu.split(' ')[0]})")
    else:
        st.success(f"**🎯 Ne Yapıyoruz:** {st.session_state.etkinlik.split(' ', 1)[1]}")
        
    st.success(f"**📍 Mekan:** {st.session_state.mekan}")
    
    if st.session_state.ekstralar:
        ekstra_metin = ", ".join(st.session_state.ekstralar)
        st.info(f"**✨ Ekstra Planlar:** {ekstra_metin}")
        
    if st.session_state.ekstra_not:
        st.warning(f"**💌 Senin Notun:** {st.session_state.ekstra_not}")
    
    st.write("")
    st.error("Şimdi tek yapman gereken bu ekranı bana SS (Ekran Görüntüsü) atman çünkü bu site için database kurmadım ss atıverirsin canım uğraştırma beni skdljgsdklj o kadar site hazırladım sırf senle görüşebilmek için bak nasıl inanılmaz bi çocuğum ya maşallah di mi? Maşallah de çabuk nazar değmesin ve burada seçip sonra buluşmayı falan iptal edersen engel atarım sana haberin olsun tşk bb <3")
