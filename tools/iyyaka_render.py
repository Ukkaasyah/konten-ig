import sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from carousel_lib import Deck, render, HANDLE

D = Deck("Fikih shalat · Al-Fatihah", 10)
K = D.kitab

# 1 SAMPUL
D.add(f"""
<div class='frame'></div>
<div style='position:absolute;top:120px;left:110px;right:110px'>
  <div style='font-size:22px;letter-spacing:.24em;font-weight:700;color:#D4A84B'>FIKIH SHALAT · BACAAN AL-FATIHAH</div>
  <div style='width:70px;height:3px;background:#D4A84B;margin:26px 0 0'></div>
</div>
<div style='position:absolute;top:300px;left:110px;right:110px'>
  <div style='display:flex;align-items:center;gap:34px;margin-bottom:30px'>
    <div style='text-align:center'><div class='ar' style='text-align:center;font-size:84px;color:#D4A84B;line-height:1.2'>إِيَّاكَ</div>
      <div style='font-size:21px;color:rgba(243,235,221,.75);margin-top:2px'>hanya kepada-Mu</div></div>
    <div style="font-family:'Lora',serif;font-size:64px;color:rgba(243,235,221,.5)">&ne;</div>
    <div style='text-align:center'><div class='ar' style='text-align:center;font-size:84px;color:#F3EBDD;line-height:1.2'>إِيَاكَ</div>
      <div style='font-size:21px;color:rgba(243,235,221,.75);margin-top:2px'>cahaya matahari</div></div>
  </div>
  <div style="font-family:'Lora',serif;font-weight:700;font-size:84px;line-height:1.08;letter-spacing:-.01em">Iyy&#257;ka Tanpa Tasydid, Maknanya Berubah Jauh</div>
  <div style='font-size:31px;line-height:1.45;color:rgba(243,235,221,.8);margin-top:34px;max-width:860px'>Penjelasan Hasyiyah Al-Jamal, Tuhfatul Muhtaj, Nihayatul Muhtaj, dan Mughni Al-Muhtaj.</div>
</div>
<div style='position:absolute;bottom:104px;left:110px;right:110px;display:flex;justify-content:space-between;align-items:flex-end'>
  <div><div style="font-family:'Lora',serif;font-weight:700;font-size:30px">Ukkaasyah Abdurrahman</div>
  <div style='font-size:22px;color:rgba(243,235,221,.65);margin-top:6px'>{HANDLE}</div></div>
  <div style='font-size:22px;font-weight:600;color:#D4A84B'>geser &rarr;</div>
</div>""", "cover")

# 2 KASUS
D.add(D.chrome(2) + """
<div class='wrap'>
  <h2>Satu tanda kecil yang sering &ldquo;tertelan&rdquo;</h2>
  <div class='rule'></div>
  <ul class='dot'>
    <li>Membaca Al-Fatihah terburu-buru, sampai <i>iyy&#257;ka na&lsquo;budu</i> terdengar <i>iy&#257;ka na&lsquo;budu</i>.</li>
    <li>Imam yang bacaannya kilat, tasydidnya hampir tidak terdengar.</li>
    <li>&ldquo;Memangnya apa bedanya? Kan cuma tasydid.&rdquo;</li>
    <li>&ldquo;Katanya bisa sampai kufur. Benarkah? Lalu bagaimana kalau saya tidak sengaja?&rdquo;</li>
  </ul>
  <div class='box' style='margin-top:auto'><div style='font-size:26px;line-height:1.5'>Ulama Syafi'iyyah membahasnya cukup rinci: dari <b class='g'>berapa jumlah tasydid Al-Fatihah</b> sampai <b class='g'>hukum orang yang sengaja membuangnya</b>.</div></div>
</div>""")

# 3 KESIMPULAN
D.add(D.chrome(3, "Jawaban singkat") + """
<div class='wrap'>
  <h2>Jawaban singkatnya</h2>
  <div class='rule'></div>
  <ol class='syarat'>
    <li><b class='g'>Al-Fatihah punya 14 tasydid</b>, tiga di antaranya di basmalah. Semuanya wajib dibaca.</li>
    <li><b class='g'>Lupa atau tidak tahu:</b> kata itu tidak sah dan diulang dengan benar sebelum rukuk, lalu sujud sahwi. Kalau langsung rukuk tanpa mengulang, shalatnya batal.</li>
    <li><b class='g'>Sengaja membuang tasydid <i>iyy&#257;ka</i>:</b> berdosa dan shalatnya batal, karena maknanya berubah. <i>Iy&#257;</i> tanpa tasydid artinya cahaya matahari, jadi kalimatnya menjadi &ldquo;kami menyembah cahaya matahari&rdquo;.</li>
    <li><b class='g'>Sengaja dan tahu maknanya:</b> ulama Syafi'iyyah menyebutnya kufur. Sebagian pensyarah menambah syarat: ia meyakini makna itu. Ini bukan untuk yang keseleo lidah atau belum tahu.</li>
  </ol>
  <div style='margin-top:auto;font-size:23px;font-weight:600;color:#9A7A33'>Dalil dan nukilan kitab di slide berikutnya &rarr;</div>
</div>""")

# 4 PETA 14 TASYDID
def m(w, hot=False):
    bg = "rgba(30,58,43,.16);border-bottom:3px solid #1E3A2B" if hot else "rgba(212,168,75,.38)"
    return f"<span style='background:{bg};border-radius:8px;padding:0 6px'>{w}</span>"
ayat = [
    f"بِسْمِ {m('اللَّهِ')} {m('الرَّحْمَٰنِ')} {m('الرَّحِيمِ')}",
    f"الْحَمْدُ {m('لِلَّهِ')} {m('رَبِّ')} الْعَالَمِينَ ۝ {m('الرَّحْمَٰنِ')} {m('الرَّحِيمِ')}",
    f"مَالِكِ يَوْمِ {m('الدِّينِ')} ۝ {m('إِيَّاكَ', True)} نَعْبُدُ وَ{m('إِيَّاكَ', True)} نَسْتَعِينُ",
    f"اهْدِنَا {m('الصِّرَاطَ')} الْمُسْتَقِيمَ ۝ صِرَاطَ {m('الَّذِينَ')} أَنْعَمْتَ عَلَيْهِمْ",
    f"غَيْرِ الْمَغْضُوبِ عَلَيْهِمْ وَلَا {m('الضَّالِّينَ')}",
]
D.add(D.chrome(4, "Peta tasydid") + f"""
<div class='wrap'>
  <h2>Di mana saja 14 tasydid itu?</h2>
  <div class='rule'></div>
  <div class='box' style='padding:26px 30px'>
    {''.join(f"<div class='ar' style='text-align:center;font-size:37px;line-height:2.05;color:#2A2723'>{a}</div>" for a in ayat)}
  </div>
  <ul class='dot' style='margin-top:26px'>
    <li><b class='g'>3 di basmalah</b> + <b class='g'>11 sesudahnya</b> = 14. Kata <span class='ar' style='font-size:30px'>الضَّالِّينَ</span> punya dua: pada huruf dhad dan lam.</li>
    <li>Dua kata <span class='ar' style='font-size:30px'>إِيَّاكَ</span> (tanda hijau) yang paling berat akibatnya kalau tasydidnya hilang, karena maknanya berubah total.</li>
    <li>Tasydid itu <b class='g'>dua huruf</b>, yang pertama mati. Jadi membuang tasydid sama dengan membuang satu huruf Al-Fatihah.</li>
  </ul>
</div>""")

# 5 DALIL
D.add(D.chrome(5, "Dalil") + """
<div class='wrap'>
  <h2>Dalilnya</h2>
  <div class='rule'></div>
  <div class='box'>
    <div class='ar' style='font-size:34px;line-height:1.8;color:#1E3A2B'>﴿إِيَّاكَ نَعْبُدُ وَإِيَّاكَ نَسْتَعِينُ﴾</div>
    <p style='font-size:23px;line-height:1.5;margin-top:6px'>&ldquo;Hanya kepada-Mu kami menyembah, dan hanya kepada-Mu kami memohon pertolongan.&rdquo;</p>
    <div class='src'>QS. Al-Fatihah: 5</div>
  </div>
  <div class='box' style='margin-top:18px'>
    <div class='ar' style='font-size:32px;line-height:1.8;color:#1E3A2B'>لَا صَلَاةَ لِمَنْ لَمْ يَقْرَأْ بِفَاتِحَةِ الْكِتَابِ</div>
    <p style='font-size:23px;line-height:1.5;margin-top:6px'>&ldquo;Tidak ada shalat bagi orang yang tidak membaca Al-Fatihah.&rdquo;</p>
    <div class='src'>&lsquo;Ubadah bin Ash-Shamit &middot; HR. Al-Bukhari no. 756, Muslim no. 394</div>
  </div>
  <div class='box' style='margin-top:18px'>
    <div class='ar' style='font-size:30px;line-height:1.8;color:#1E3A2B'>إِذَا قَرَأْتُمُ الْحَمْدُ لِلَّهِ فَاقْرَءُوا بِسْمِ اللَّهِ الرَّحْمَنِ الرَّحِيمِ &hellip; وَبِسْمِ اللَّهِ الرَّحْمَنِ الرَّحِيمِ إِحْدَى آيَاتِهَا</div>
    <p style='font-size:23px;line-height:1.5;margin-top:6px'>&ldquo;Jika kalian membaca Alhamdulillah, bacalah bismillahirrahmanirrahim &hellip; Bismillahirrahmanirrahim adalah salah satu ayatnya.&rdquo;</p>
    <div class='src'>Abu Hurairah &middot; HR. Ad-Daruquthni 1/312, Al-Baihaqi 2/45; dishahihkan Al-Albani (Ash-Shahihah no. 1183). Sebagian imam menguatkan riwayat mauqufnya.</div>
  </div>
  <p class='body' style='margin-top:22px;font-size:25px'>Karena Al-Fatihah wajib dibaca utuh, <b class='g'>huruf dan tasydidnya ikut wajib</b>. Itu sebabnya tiga tasydid basmalah ikut dihitung.</p>
</div>""")

# 6 HASYIYAH AL-JAMAL 1/346
t_jamal = ("(وَ) رِعَايَةُ (تَشْدِيدَاتِهَا) الْأَرْبَعَ عَشْرَةَ؛ لِأَنَّهَا هَيْئَاتٌ لِحُرُوفِهَا الْمُشَدَّدَةِ فَوُجُوبُهَا شَامِلٌ لِهَيْئَاتِهَا … "
           "— حَاشِيَةُ الْجَمَلِ — (قَوْلُهُ بُدِّلَ حَرْفٌ مِنْهَا بِآخَرَ) أَيْ: كَضَادٍ بِظَاءٍ … وَتَخْفِيفِ إيَّاكَ وَكَسْرِ كَافِهَا "
           "⟦بَلْ لَوْ تَرَكَ التَّشْدِيدَ عَمْدًا وَهُوَ يَعْرِفُ مَعْنَاهُ كَفَرَ؛ لِأَنَّ إيَا بِالتَّخْفِيفِ ضَوْءُ الشَّمْسِ فَكَأَنَّهُ قَالَ نَعْبُدُ ضَوْءَهَا⟧ "
           "وَكَسْرِ تَاءِ أَنْعَمْت أَوْ ضَمِّهَا اهـ بِرْمَاوِيٌّ. (قَوْلُهُ لَمْ تَصِحَّ قِرَاءَتُهُ لِتِلْكَ الْكَلِمَةِ) "
           "⟦وَحَيْثُ بَطَلَتْ الْقِرَاءَةُ دُونَ الصَّلَاةِ فَمَتَى رَكَعَ عَمْدًا قَبْلَ إعَادَةِ الْقِرَاءَةِ عَلَى الصَّوَابِ بَطَلَتْ صَلَاتُهُ⟧ كَمَا هُوَ ظَاهِرٌ فَلْيُتَأَمَّلْ اهـ سم")
D.add(D.chrome(6, "Nukilan kitab · 1") + f"""
<div class='wrap' style='top:118px'>
  {K("حاشية الجمل على شرح المنهج", "ج ١ · ص ٣٤٦", t_jamal, "app.turath.io/book/21598?page=345")}
  <div class='tr'>
    <div class='lab'>Terjemah bagian yang ditandai</div>
    <p>Al-Jamal menukil Al-Birmawi: &ldquo;Bahkan <b class='g'>jika ia meninggalkan tasydid dengan sengaja, padahal ia tahu maknanya, ia kafir</b>. Sebab <i>iy&#257;</i> tanpa tasydid adalah <b class='g'>cahaya matahari</b>, seolah-olah ia berkata: kami menyembah cahayanya.&rdquo;</p>
    <p style='margin-top:10px'>Lalu menukil Ibnu Qasim: &ldquo;Selama yang batal baru bacaannya, bukan shalatnya, maka <b class='g'>kapan ia sengaja rukuk sebelum mengulang bacaan dengan benar, batal shalatnya</b>.&rdquo;</p>
  </div>
</div>""")

# 7 MUGHNI AL-MUHTAJ 1/355
t_mughni = ("وَتَشْدِيدَاتُهَا مِنْهَا لِأَنَّهَا هَيْئَاتٌ لِحُرُوفِهَا الْمُشَدَّدَةِ وَوُجُوبُهَا شَامِلٌ لِهَيْئَاتِهَا … "
            "⟦وَهِيَ أَرْبَعَ عَشْرَةَ شَدَّةً مِنْهَا ثَلَاثٌ فِي الْبَسْمَلَةِ⟧ فَلَوْ خَفَّفَ مِنْهَا تَشْدِيدَةً بَطَلَتْ قِرَاءَةُ تِلْكَ الْكَلِمَةِ لِتَغْيِيرِهِ النَّظْمَ "
            "بَلْ قَالَ فِي الْحَاوِي وَالْبَحْرِ ⟦لَوْ تَرَكَ الشَّدَّةَ مِنْ قَوْلِهِ إيَّاكَ مُتَعَمِّدًا وَعَرَفَ مَعْنَاهُ أَنَّهُ يُكَفِّرُ لِأَنَّ الْإِيَا ضَوْءُ الشَّمْسِ⟧ "
            "فَكَأَنَّهُ قَالَ نَعْبُدُ ضَوْءَ الشَّمْسِ ⟦وَإِنْ كَانَ نَاسِيًا أَوْ جَاهِلًا سَجَدَ لِلسَّهْوِ⟧ "
            "وَلَوْ شَدَّدَ الْمُخَفَّفَ أَسَاءَ وَأَجْزَأَهُ كَمَا قَالَ الْمَاوَرْدِيُّ وَالرُّويَانِيُّ")
D.add(D.chrome(7, "Nukilan kitab · 2") + f"""
<div class='wrap' style='top:118px'>
  {K("مغني المحتاج — الخطيب الشربيني", "ج ١ · ص ٣٥٥", t_mughni, "app.turath.io/book/11444?page=271")}
  <div class='tr'>
    <div class='lab'>Terjemah bagian yang ditandai</div>
    <p>&ldquo;Tasydidnya ada <b class='g'>empat belas, tiga di antaranya di basmalah</b> &hellip; Bahkan dikatakan dalam Al-Hawi (Al-Mawardi) dan Al-Bahr (Ar-Ruyani): <b class='g'>jika ia meninggalkan tasydid pada <i>iyy&#257;ka</i> dengan sengaja dan tahu maknanya, ia kafir</b>, karena <i>iy&#257;</i> adalah cahaya matahari &hellip;</p>
    <p style='margin-top:10px'><b class='g'>Jika karena lupa atau tidak tahu, ia sujud sahwi.</b>&rdquo;</p>
    <p style='margin-top:10px;font-size:20px;color:#6B6257'>Catatan: di teks Turath tertulis <span class='ar' style='font-size:24px'>يُكَفِّرُ</span>, kemungkinan salah harakat; maksudnya <span class='ar' style='font-size:24px'>يَكْفُرُ</span>.</p>
  </div>
  <div class='box' style='margin-top:20px;padding:20px 28px'>
    <div style='font-size:22px;line-height:1.45'>Sebaliknya, <b class='g'>men-tasydid huruf yang tidak bertasydid</b>: bacaannya buruk, tetapi tetap sah (Al-Mawardi dan Ar-Ruyani), <b class='g'>selama maknanya tidak berubah</b> (Hasyiyah Al-Jamal 1/346).</div>
  </div>
</div>""")

# 8 TUHFAH 2/36 + SYARWANI
t_tuhfah = ("(وَتَشْدِيدَاتُهَا) مِنْهَا وَهِيَ أَرْبَعَ عَشْرَةَ فَتَخْفِيفُ مُشَدَّدٍ … يُبْطِلُ قِرَاءَتَهُ لِأَنَّهُ حَرْفَانِ أَوَّلُهُمَا سَاكِنٌ لَا عَكْسُهُ "
            "⟦وَلَوْ عَلِمَ مَعْنَى إيَّاكَ الْمُخَفَّفَ وَتَعَمَّدَهُ كَفَرَ⟧ "
            "— حَاشِيَةُ الشَّرْوَانِيِّ — (قَوْلُهُ كَفَرَ) ⟦يَنْبَغِي إنْ اعْتَقَدَ الْمَعْنَى حِينَئِذٍ⟧ بِخِلَافِ مَنْ اعْتَقَدَ خِلَافَهُ وَقَصَدَ الْكَذِبَ فَلْيُرَاجَعْ سم "
            "عِبَارَةُ الْكُرْدِيِّ عَنْ الْإِيعَابِ هَذَا أَيْ الْكُفْرُ إنْ قَصَدَهُ ⟦بِخِلَافِ مَا إذَا قَصَدَ الْقِرَاءَةَ الشَّاذَّةَ⟧ "
            "وَأَنَّ إيَّا إنَّمَا خُفِّفَتْ لِكَرَاهَةِ ثِقَلِ تَشْدِيدِهَا بَعْدَ كَسْرَةٍ ⟦فَإِنَّهُ يَحْرُمُ ثُمَّ يَحْتَمِلُ عَدَمَ بُطْلَانِ صَلَاتِهِ⟧")
D.add(D.chrome(8, "Nukilan kitab · 3") + f"""
<div class='wrap' style='top:118px'>
  {K("تحفة المحتاج — ابن حجر الهيتمي، مع حاشية الشرواني", "ج ٢ · ص ٣٦", t_tuhfah, "app.turath.io/book/9059?page=541")}
  <div class='tr'>
    <div class='lab'>Terjemah bagian yang ditandai</div>
    <p>Ibnu Hajar: &ldquo;<b class='g'>Jika ia tahu makna <i>iy&#257;ka</i> tanpa tasydid lalu sengaja membacanya begitu, ia kafir</b>.&rdquo;</p>
    <ul class='dot' style='margin-top:14px'>
      <li><b class='g'>Ibnu Qasim Al-&lsquo;Abbadi:</b> semestinya itu berlaku <b class='g'>jika ia meyakini makna tersebut</b> saat membacanya. Beliau menutupnya dengan &ldquo;perlu ditinjau lagi&rdquo;.</li>
      <li><b class='g'>Ibnu Hajar dalam Al-I&lsquo;ab</b> (dinukil Al-Kurdi): lain halnya kalau yang ia maksud <b class='g'>qiraah syadzdzah</b> (bacaan menyimpang dari riwayat mutawatir). Itu <b class='g'>haram</b>, dan ada kemungkinan shalatnya tidak batal.</li>
    </ul>
  </div>
</div>""")

# 9 KHILAF + PENUTUP
D.add(D.chrome(9, "Ringkasan pendapat") + f"""
<div class='wrap'>
  <h2>Di mana mereka sepakat, di mana berbeda</h2>
  <div class='rule'></div>
  <div class='kh'><div class='who'>Sepakat: kata itu tidak sah, wajib diulang</div>
    <div class='what'>Ibnu Hajar, Ar-Ramli, Asy-Syirbini, dan Zakariya Al-Anshari sama-sama menghitung 14 tasydid dan menyatakan kata yang tasydidnya dibuang tidak sah.</div>
    <div class='ref'>Tuhfah 2/36 &middot; Nihayah 1/480 &middot; Mughni 1/355 &middot; Syarh Al-Manhaj (Zakariya) dalam Hasyiyah Al-Jamal 1/346</div></div>
  <div class='kh'><div class='who'>Sengaja dan tahu makna: kufur</div>
    <div class='what'>Ibnu Hajar, Ar-Ramli, dan Asy-Syirbini memegangnya; Ar-Ramli dan Asy-Syirbini menukilnya dari Al-Hawi dan Al-Bahr. Dalam Al-Minhaj Al-Qawim, Ibnu Hajar memakai ungkapan lebih hati-hati: <i>&ldquo;bisa jadi&rdquo;</i> kafir.</div>
    <div class='q'>بَلْ قَدْ يَكْفُرُ بِهِ فِي إِيَّاكَ إِنْ عَلِمَ وَتَعَمَّدَ</div>
    <div class='ref'>Minhaj Qawim hlm. 90 &middot; Nihayah 1/480&ndash;481 &middot; Bahr Al-Madzhab 2/259 &middot; Hasyiyah Ar-Ramli Al-Kabir &lsquo;ala Asna 1/150</div></div>
  <div class='kh'><div class='who'>Syarat tambahan dari para pensyarah</div>
    <div class='what'>Ibnu Qasim dan Al-Qalyubi mensyaratkan ia <b class='g'>meyakini</b> makna itu. Kalau sengaja tapi tidak meyakini: haram dan shalat batal, belum sampai kufur. Ibnu Hajar dalam Al-I&lsquo;ab: kalau yang dimaksud qiraah syadzdzah, hukumnya haram.</div>
    <div class='ref'>Syarwani 2/36 &middot; Qalyubi 1/169 &middot; Bujairimi &lsquo;ala Al-Khatib 2/25</div></div>
  <div class='box' style='margin-top:auto;padding:24px 32px'>
    <div style='font-size:24px;line-height:1.5'>Yang dibahas di atas adalah hukum perbuatannya. Jangan jadikan ini alasan untuk mudah memvonis orang yang salah baca. Kalau ada yang keliru dari tulisan ini, mohon diingatkan.</div>
    <div style="font-family:'Lora',serif;font-weight:700;font-size:23px;color:#1E3A2B;margin-top:10px">Ukkaasyah Abdurrahman</div>
  </div>
</div>""")

if __name__ == "__main__":
    render(D, sys.argv[1] if len(sys.argv) > 1 else "out")
