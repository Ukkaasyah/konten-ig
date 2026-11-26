import sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from carousel_lib import Deck, render, HANDLE

D = Deck("Fikih wanita · Thaharah", 10)
K = D.kitab

# 1 SAMPUL
D.add(f"""
<div class='frame'></div>
<div style='position:absolute;top:120px;left:110px;right:110px'>
  <div style='font-size:22px;letter-spacing:.24em;font-weight:700;color:#D4A84B'>FIKIH WANITA · THAHARAH</div>
  <div style='width:70px;height:3px;background:#D4A84B;margin:26px 0 0'></div>
</div>
<div style='position:absolute;top:330px;left:110px;right:110px'>
  <div class='ar' style='text-align:left;font-size:64px;color:#D4A84B;line-height:1.25;margin-bottom:22px'>الرِّيحُ مِنَ الْقُبُلِ</div>
  <div style="font-family:'Lora',serif;font-weight:700;font-size:86px;line-height:1.08;letter-spacing:-.01em">Angin dari Kemaluan Wanita, Batalkah Wudhunya?</div>
  <div style='font-size:31px;line-height:1.45;color:rgba(243,235,221,.8);margin-top:34px;max-width:860px'>Patokannya menurut Al-Majmu&lsquo;, Tuhfatul Muhtaj, Nihayatul Muhtaj, dan Mughni Al-Muhtaj.</div>
</div>
<div style='position:absolute;bottom:104px;left:110px;right:110px;display:flex;justify-content:space-between;align-items:flex-end'>
  <div><div style="font-family:'Lora',serif;font-weight:700;font-size:30px">Ukkaasyah Abdurrahman</div>
  <div style='font-size:22px;color:rgba(243,235,221,.65);margin-top:6px'>{HANDLE}</div></div>
  <div style='font-size:22px;font-weight:600;color:#D4A84B'>geser &rarr;</div>
</div>""", "cover")

# 2 KASUS
D.add(D.chrome(2) + """
<div class='wrap'>
  <h2>Kasus yang sering malu ditanyakan</h2>
  <div class='rule'></div>
  <ul class='dot'>
    <li>&ldquo;Waktu sujud atau bangun dari sujud, ada udara keluar dari kemaluan depan. Kadang sampai berbunyi.&rdquo;</li>
    <li>&ldquo;Itu bukan kentut, tidak bau juga. Apa tetap membatalkan wudhu?&rdquo;</li>
    <li>&ldquo;Kalau terjadinya di tengah shalat, shalatnya harus diulang?&rdquo;</li>
    <li>&ldquo;Kadang cuma terasa ada yang bergerak di dalam. Saya jadi ragu, keluar atau tidak.&rdquo;</li>
  </ul>
  <div class='box' style='margin-top:auto'><div style='font-size:26px;line-height:1.5'>Para ulama Syafi'iyyah sudah membahas ini dengan jelas, lengkap dengan <b class='g'>patokan kapan batal dan kapan tidak</b>.</div></div>
</div>""")

# 3 KESIMPULAN
D.add(D.chrome(3, "Jawaban singkat") + """
<div class='wrap'>
  <h2>Jawabannya: batal</h2>
  <div class='rule'></div>
  <ol class='syarat'>
    <li><b class='g'>Hukumnya sama dengan kentut.</b> Angin yang keluar dari kemaluan depan membatalkan wudhu.</li>
    <li><b class='g'>Tidak dibedakan.</b> Berbunyi atau tidak, bau atau tidak, sedikit atau banyak, disengaja atau tidak, semuanya membatalkan.</li>
    <li><b class='g'>Patokannya yakin keluar.</b> Bukan harus terdengar atau tercium. Kalau hanya terasa ada gerakan di dalam dan ragu apakah keluar, wudhu tetap sah.</li>
    <li><b class='g'>Cukup wudhu lagi.</b> Tidak perlu cebok, karena angin tidak meninggalkan kotoran.</li>
  </ol>
</div>""")

# 4 RINCIAN PRAKTIS
D.add(D.chrome(4, "Jawaban singkat") + """
<div class='wrap'>
  <h2>Beberapa keadaan khusus</h2>
  <div class='rule'></div>
  <div class='kh'><div class='who'>Terjadi di tengah shalat</div>
    <div class='what'>Shalatnya batal. Wudhu lagi, lalu ulangi shalatnya dari awal.</div></div>
  <div class='kh'><div class='who'>Keluar terus-menerus</div>
    <div class='what'>Kalau hampir tidak ada jeda yang cukup untuk wudhu dan shalat, hukumnya seperti orang beser: wudhu setelah masuk waktu, langsung shalat, satu wudhu untuk satu shalat fardhu.</div></div>
  <div class='kh'><div class='who'>Tertidur sambil duduk mantap</div>
    <div class='what'>Wudhu tidak batal hanya karena &ldquo;mungkin ada angin dari depan&rdquo;. Tapi dianjurkan wudhu lagi, apalagi bagi yang sering mengalaminya.</div></div>
  <div class='kh'><div class='who'>Rasa was-was</div>
    <div class='what'>Jangan ulang wudhu karena perasaan saja. Wudhu baru batal kalau yakin ada yang keluar.</div></div>
  <div style='margin-top:auto;font-size:23px;font-weight:600;color:#9A7A33'>Dalil dan nukilan kitab di slide berikutnya &rarr;</div>
</div>""")

# 5 DALIL
D.add(D.chrome(5, "Dalil") + """
<div class='wrap'>
  <h2>Dalilnya</h2>
  <div class='rule'></div>
  <div class='box'>
    <div class='ar' style='font-size:34px;line-height:1.8;color:#1E3A2B'>﴿أَوْ جَاءَ أَحَدٌ مِنْكُمْ مِنَ الْغَائِطِ﴾</div>
    <p style='font-size:23px;line-height:1.5;margin-top:6px'>&ldquo;&hellip; atau salah seorang dari kalian datang dari tempat buang hajat &hellip;&rdquo;</p>
    <div class='src'>QS. Al-Ma'idah: 6</div>
  </div>
  <div class='box' style='margin-top:18px'>
    <div class='ar' style='font-size:32px;line-height:1.8;color:#1E3A2B'>لَا يَنْصَرِفْ حَتَّى يَسْمَعَ صَوْتًا أَوْ يَجِدَ رِيحًا</div>
    <p style='font-size:23px;line-height:1.5;margin-top:6px'>&ldquo;Janganlah ia meninggalkan shalatnya sampai ia mendengar suara atau mendapati angin.&rdquo;</p>
    <div class='src'>Abdullah bin Zaid &middot; HR. Al-Bukhari no. 137, Muslim no. 361</div>
  </div>
  <div class='box' style='margin-top:18px'>
    <div class='ar' style='font-size:32px;line-height:1.8;color:#1E3A2B'>لَا وُضُوءَ إِلَّا مِنْ صَوْتٍ أَوْ رِيحٍ</div>
    <p style='font-size:23px;line-height:1.5;margin-top:6px'>&ldquo;Tidak ada kewajiban wudhu kecuali karena suara atau angin.&rdquo;</p>
    <div class='src'>Abu Hurairah &middot; HR. At-Tirmidzi no. 74 (hasan shahih). Lafaz ringkas; yang lengkap ada di Muslim no. 362</div>
  </div>
  <p class='body' style='margin-top:22px;font-size:25px'>Kata <b class='g'>&ldquo;angin&rdquo;</b> dalam hadits ini umum, tidak dibatasi dari dubur saja. Dan <b class='g'>&ldquo;mendapati angin&rdquo;</b> maksudnya yakin, bukan harus menciumnya.</p>
</div>""")

# 6 AL-MAJMU' 2/4-5
t_majmu = ("وَمَعْنَى يَجِدَ رِيحًا ⟦يَعْلَمُهُ وَيَتَحَقَّقُ خُرُوجَهُ وَلَيْسَ الْمُرَادُ يَشُمُّهُ⟧ وَالْأَحَادِيثُ فِي الدَّلَالَةِ عَلَى الَّذِي ذَكَرَهُ كَثِيرَةٌ مَشْهُورَةٌ "
           "* أَمَّا حُكْمُ الْمَسْأَلَةِ فَالْخَارِجُ مِنْ قُبُلِ الرَّجُلِ أَوْ الْمَرْأَةِ أَوْ دُبُرِهِمَا يَنْقُضُ الْوُضُوءَ سَوَاءٌ كَانَ غَائِطًا أَوْ بَوْلًا أَوْ رِيحًا أَوْ دُودًا أَوْ قَيْحًا أَوْ دَمًا أَوْ حَصَاةً أَوْ غَيْرَ ذَلِكَ وَلَا فَرْقَ فِي ذَلِكَ بَيْنَ النَّادِرِ وَالْمُعْتَادِ "
           "⟦وَلَا فَرْقَ فِي خُرُوجِ الرِّيحِ بَيْنَ قُبُلِ الْمَرْأَةِ وَالرَّجُلِ وَدُبُرِهِمَا نَصَّ عَلَيْهِ الشَّافِعِيُّ رَحِمَهُ اللَّهُ فِي الْأُمِّ وَاتَّفَقَ عَلَيْهِ الْأَصْحَابُ⟧ "
           "… وَكُلُّ هَذَا مُتَّفَقٌ عَلَيْهِ فِي مَذْهَبِنَا … وَأَمَّا الرِّيحُ فَبِالْأَحَادِيثِ الصَّحِيحَةِ الَّتِي قَدَّمْنَاهَا ⟦وَهِيَ عَامَّةٌ تَتَنَاوَلُ الرِّيحَ مِنْ قُبُلَيْ الرَّجُلِ وَالْمَرْأَةِ وَدُبُرِهِمَا⟧")
D.add(D.chrome(6, "Nukilan kitab · 1") + f"""
<div class='wrap' style='top:118px'>
  {K("المجموع شرح المهذب — النووي", "ج ٢ · ص ٤–٥", t_majmu, "app.turath.io/book/2186?page=532")}
  <div class='tr'>
    <div class='lab'>Terjemah bagian yang ditandai</div>
    <p>&ldquo;Makna <i>mendapati angin</i> adalah <b class='g'>ia mengetahui dan memastikan keluarnya, bukan maksudnya harus mencium baunya</b> &hellip;</p>
    <p style='margin-top:10px'><b class='g'>Tidak ada beda dalam keluarnya angin, baik dari qubul wanita, qubul laki-laki, maupun dubur keduanya.</b> Ini dinyatakan Asy-Syafi'i dalam Al-Umm dan disepakati para ulama madzhab &hellip; Hadits-hadits tentang angin itu <b class='g'>umum, mencakup angin dari qubul</b>.&rdquo;</p>
  </div>
</div>""")

# 7 TUHFAH 1/129 + SYARWANI
t_tuhfah = ("(أَحَدُهَا خُرُوجُ شَيْءٍ) وَلَوْ عُودًا أَوْ رَأْسَ دُودَةٍ، وَإِنْ عَادَتْ … (مِنْ قُبُلِهِ) أَيْ الْمُتَوَضِّئِ الْحَيِّ الْوَاضِحِ ⟦وَلَوْ رِيحًا مِنْ ذَكَرِهِ أَوْ قُبُلِهَا⟧ "
            "— حَاشِيَةُ الشَّرْوَانِيِّ — قَوْلُ الْمَتْنِ (خُرُوجُ شَيْءٍ) أَيْ ⟦عَيْنًا أَوْ رِيحًا طَاهِرًا أَوْ نَجِسًا⟧ جَافًّا أَوْ رَطْبًا مُعْتَادًا كَبَوْلٍ أَوْ نَادِرًا كَدَمٍ انْفَصَلَ أَوْ لَا ⟦قَلِيلًا أَوْ كَثِيرًا⟧ نِهَايَةٌ زَادَ الْمُغْنِي ⟦طَوْعًا أَوْ كَرْهًا⟧ اهـ")
D.add(D.chrome(7, "Nukilan kitab · 2") + f"""
<div class='wrap' style='top:118px'>
  {K("تحفة المحتاج — ابن حجر الهيتمي، مع حاشية الشرواني", "ج ١ · ص ١٢٩", t_tuhfah, "app.turath.io/book/9059?page=130")}
  <div class='tr'>
    <div class='lab'>Terjemah bagian yang ditandai</div>
    <p>Ibnu Hajar: &ldquo;(Pembatal pertama: keluarnya sesuatu dari qubul) &hellip; <b class='g'>walaupun berupa angin dari dzakar laki-laki atau dari qubul wanita</b>.&rdquo;</p>
    <p style='margin-top:10px'>Asy-Syarwani menukil Ar-Ramli (Nihayah) dan Asy-Syirbini (Mughni): <b class='g'>benda atau angin, suci atau najis, sedikit atau banyak, dengan sengaja atau tanpa sengaja</b>.</p>
  </div>
  <div class='box' style='margin-top:20px;padding:22px 30px'>
    <div class='ar' style='font-size:28px;line-height:1.7;color:#1E3A2B'>إِذْ لِلْمَرْأَةِ ثَلَاثَةُ مَخَارِجَ: اثْنَانِ مِنْ قُبُلِهَا وَوَاحِدٌ مِنْ دُبُرِهَا</div>
    <p style='font-size:22px;line-height:1.45;margin-top:4px'>&ldquo;Wanita punya tiga jalan keluar: dua dari qubulnya, satu dari duburnya.&rdquo; Jadi dari lubang mana pun di kemaluan depan, hukumnya sama.</p>
    <div class='src'>Mughni Al-Muhtaj, Asy-Syirbini, 1/141</div>
  </div>
</div>""")

# 8 NIHAYAH 1/114: TIDUR
t_nih = ("… نَاقِضًا؛ لِأَنَّهُ مَظِنَّةٌ لِخُرُوجِهِ، فَأُقِيمَ مَقَامَ الْيَقِينِ … ⟦وَلِهَذَا لَمْ يُعَوِّلُوا عَلَى احْتِمَالِ رِيحٍ يَخْرُجُ مِنْ الْقُبُلِ؛ لِأَنَّهُ نَادِرٌ⟧ … (إلَّا نَوْمَ مُمَكِّنٍ مَقْعَدَهُ) "
         "— حَاشِيَةُ الشَّبْرَامَلِّسِيِّ — (قَوْلُهُ: رِيحٌ يَخْرُجُ مِنْ الْقُبُلِ) ⟦وَنُقِلَ بِالدَّرْسِ عَنْ الدَّمِيرِيِّ أَنَّهُ يُسْتَحَبُّ الْوُضُوءُ لِاحْتِمَالِ خُرُوجِ شَيْءٍ مِنْهُ⟧ اهـ. وَمِثْلُهُ فِي شَرْحِ الرَّوْضِ "
         "(قَوْلُهُ: لِأَنَّهُ نَادِرٌ) ⟦قَضِيَّتُهُ أَنَّ مَنْ يَكْثُرُ خُرُوجُ الرِّيحِ مِنْ قُبُلِهِ يَنْتَقِضُ وُضُوءُهُ بِنَوْمِهِ غَيْرَ مُمَكَّنٍ قُبُلُهُ⟧ فَلْيُتَأَمَّلْ اهـ سم عَلَى مَنْهَجٍ")
D.add(D.chrome(8, "Nukilan kitab · 3") + f"""
<div class='wrap' style='top:118px'>
  {K("نهاية المحتاج — الرملي، مع حاشية الشبراملسي", "ج ١ · ص ١١٤", t_nih, "app.turath.io/book/3565?page=112")}
  <div class='tr'>
    <div class='lab'>Soal tidur sambil duduk</div>
    <p>Ar-Ramli: &ldquo;Karena itu (tidur dengan duduk mantap tidak membatalkan), <b class='g'>para ulama tidak memperhitungkan kemungkinan keluarnya angin dari qubul, karena hal itu jarang</b>.&rdquo;</p>
    <ul class='dot' style='margin-top:14px'>
      <li><b class='g'>Ad-Damiri:</b> tetap <b class='g'>dianjurkan wudhu</b>, karena ada kemungkinan sesuatu keluar. Hal serupa ada dalam Syarh Ar-Raudh.</li>
      <li><b class='g'>Ibnu Qasim Al-&lsquo;Abbadi:</b> konsekuensinya, orang yang <b class='g'>sering</b> keluar angin dari qubul batal wudhunya bila tidur tanpa qubulnya tertutup rapat oleh tempat duduk. Beliau sendiri menutupnya dengan &ldquo;perlu ditelaah lagi&rdquo;.</li>
    </ul>
  </div>
</div>""")

# 9 KHILAF MADZHAB + SALAS
D.add(D.chrome(9, "Khilaf ulama") + """
<div class='wrap'>
  <h2>Bagaimana madzhab lain?</h2>
  <div class='rule'></div>
  <div class='kh'><div class='who'>Syafi'iyyah &amp; Hanabilah: batal</div>
    <div class='what'>Imam Ahmad dan Muhammad bin Al-Hasan (murid Abu Hanifah) sependapat dengan Asy-Syafi'i. Ibnu Qudamah: bila benar-benar yakin keluar, wudhu batal.</div>
    <div class='ref'>Al-Majmu&lsquo; 2/8 &middot; Al-Mughni, Ibnu Qudamah 1/125</div></div>
  <div class='kh'><div class='who'>Hanafiyyah: tidak batal</div>
    <div class='what'>Alasannya, itu hanya getaran (<i>ikhtilaj</i>), bukan angin yang benar-benar keluar dari tempat najis.</div>
    <div class='q'>لِأَنَّهُ اخْتِلَاجٌ وَلَيْسَ بِرِيحٍ</div>
    <div class='ref'>Al-Bahr Ar-Ra'iq, Ibnu Nujaim 1/31</div></div>
  <div class='kh'><div class='who'>Malikiyyah: tidak batal</div>
    <div class='what'>Karena bukan sesuatu yang biasa keluar dari jalan itu, sehingga disamakan dengan sendawa.</div>
    <div class='ref'>Syarh Al-Kharasyi &lsquo;ala Mukhtashar Khalil 1/152</div></div>
  <div class='box' style='margin-top:auto;padding:24px 32px'>
    <div style="font-family:'Lora',serif;font-weight:700;font-size:25px;color:#1E3A2B">Kalau keluarnya terus-menerus</div>
    <div class='ar' style='font-size:29px;line-height:1.7;color:#1E3A2B;margin-top:6px'>أَمَّا مَنْ بِهِ سَلَسُ الرِّيحِ فَيَتَوَضَّأُ لِكُلِّ فَرِيضَةٍ</div>
    <p style='font-size:22px;line-height:1.45;margin-top:2px'>&ldquo;Adapun orang yang anginnya keluar terus-menerus, ia berwudhu untuk setiap shalat fardhu.&rdquo;</p>
    <div class='src'>An-Najm Al-Wahhaj, Ad-Damiri, 1/494</div>
  </div>
</div>""")

# 10 PENUTUP
D.add(D.chrome(10, "Penutup", last=True) + f"""
<div class='wrap'>
  <h2>Patokannya satu: yakin ada yang keluar.</h2>
  <div class='rule'></div>
  <p class='body'>Kalau yakin, wudhu batal, walaupun tanpa suara dan tanpa bau. Kalau hanya ragu, wudhu tetap sah. Jangan sampai urusan ini membuat kita terus-terusan was-was.</p>
  <p class='body'>Yang saya tulis ini pendapat madzhab Syafi'i. Kalau ada yang keliru, mohon diingatkan di kolom komentar.</p>
  <div style='margin-top:auto;background:#1E3A2B;color:#F3EBDD;border-radius:22px;padding:30px 36px;display:flex;justify-content:space-between;align-items:center'>
    <div><div style="font-family:'Lora',serif;font-weight:700;font-size:30px">Simpan, lalu kirim ke saudarimu.</div>
    <div style='font-size:22px;color:rgba(243,235,221,.75);margin-top:6px'>Banyak yang malu menanyakannya.</div></div>
    <div style='text-align:right;white-space:nowrap;margin-left:24px'><div style="font-family:'Lora',serif;font-weight:700;font-size:24px;color:#D4A84B">Ukkaasyah Abdurrahman</div>
    <div style='font-size:19px;color:rgba(243,235,221,.65);margin-top:4px'>{HANDLE}</div></div>
  </div>
</div>""")

if __name__ == "__main__":
    render(D, sys.argv[1] if len(sys.argv) > 1 else "out")
