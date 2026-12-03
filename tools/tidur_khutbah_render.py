"""Carousel: ketiduran saat khutbah Jumat (desain Tanya Santri).
Pakai: python3 tools/tidur_khutbah_render.py OUT_DIR   (slide 10 = tools/haidku_cta.py)
"""
import sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from carousel_lib import Deck, render, HANDLE

TOTAL = 10
LABEL = "Tanya Santri · Fikih Thaharah"
D = Deck(LABEL, TOTAL, theme="tanya")
K = D.kitab

EXTRA = """
.hd{position:absolute;top:108px;left:84px;right:84px}
.wrap{top:262px}
"""
D.css += EXTRA

EXTRA2 = """
.cream{background:linear-gradient(160deg,#F5EDE0 0%,#EADFCB 100%);color:#2A1A10}
.cream::before{background:radial-gradient(circle at 18% 8%,rgba(255,255,255,.20),transparent 55%)}
.cream::after{border:4px double rgba(90,31,36,.75);opacity:1}
.top{color:#6B4A26}.top .no{color:#5A1F24;opacity:.8}
.foot{color:#3A1217;opacity:1}.foot .next{color:#6B4A26}
.ahead{color:#4A1A1F}.asub{color:#6B4A26}.rule{background:rgba(90,31,36,.4)}
b.m{color:#3A1217}
.tegas{color:#3A1217}.tegas span{background:linear-gradient(180deg,transparent 58%,rgba(212,168,75,.5) 58%,rgba(212,168,75,.5) 92%,transparent 92%)}
.tegas-sub{color:#3F2A1C}
.tr .lab{color:#6B4A26}
.src{color:#6B5430}.ref{color:#6B5430}
.small{color:#3F2A1C}
"""
D.css += EXTRA2


def chrome(n, ar, sub, nxt=None):
    nx = f"<span class='next'>{nxt} &rarr;</span>" if nxt else ""
    return (f"<div class='top'><span>{LABEL}</span><span class='no'>{n:02d}/{TOTAL:02d}</span></div>"
            f"<div class='hd'><div class='headrow'><div class='asub'>{sub}</div><div class='ahead'>{ar}</div></div><div class='rule'></div></div>"
            f"<div class='foot'><span>{HANDLE}</span>{nx}</div>")


# 1 SAMPUL
D.add(f"""
<style>.cover{{background:linear-gradient(160deg,#E08A3C 0%,#C2652A 100%)!important}}.cover::after{{border-color:rgba(255,240,200,.65)!important}}.bub.q1{{background:#FBF5EA;box-shadow:0 26px 50px -24px rgba(40,15,8,.45)}}.bub.q1 .tx{{color:#2A2420}}.bub.a1{{background:#5A1F24;box-shadow:0 26px 50px -24px rgba(40,15,8,.45)}}</style>
<div style='position:absolute;top:84px;left:84px;right:84px;display:flex;justify-content:space-between;align-items:center'>
  <div style='font-size:21px;letter-spacing:.16em;font-weight:700;color:#FFF0C8;text-transform:uppercase'>{LABEL}</div>
  <div class='ar' style='font-size:30px;color:#FBE9CF'>بَابُ نَوَاقِضِ الْوُضُوءِ</div>
</div>
<div class='bub q1' style='top:196px'>
  <div class='who'>Santri bertanya</div>
  <div class='tx'>Ustadz, Jumat kemarin saya <span style="background:linear-gradient(180deg,transparent 58%,rgba(212,168,75,.5) 58%,rgba(212,168,75,.5) 92%,transparent 92%);padding:0 4px">ketiduran</span> waktu khatib lagi khutbah. Sampai mimpi malah. <span style="color:#5A1F24">Wudhu saya batal, nggak?</span></div>
</div>
<div class='bub a1' style='top:610px'>
  <div class='who'>Ustadz menjawab</div>
  <div class='tx'>Sebelum saya jawab, coba ingat-ingat dulu: waktu tertidur itu, kamu <span style="color:#E7C77F;font-weight:700;text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:6px">duduknya seperti apa?</span></div>
</div>
<div class='bub' style='top:900px;left:84px;background:#FBF5EA;padding:22px 30px;border-bottom-left-radius:8px;display:flex;gap:12px;align-items:center'>
  <span style='width:16px;height:16px;border-radius:50%;background:#C9B79F'></span>
  <span style='width:16px;height:16px;border-radius:50%;background:#B39E82'></span>
  <span style='width:16px;height:16px;border-radius:50%;background:#9C8668'></span>
</div>
<div style="position:absolute;top:916px;left:248px;font-family:'Lora',serif;font-style:italic;font-size:24px;color:#FBE9CF">santri sedang mengingat-ingat&hellip;</div>
<div style='position:absolute;left:84px;right:84px;bottom:92px;display:flex;justify-content:space-between;align-items:flex-end'>
  <div>
    <div style='font-size:21px;color:#FBE9CF;font-weight:500'>Merujuk kitab Al-Majmu&lsquo;, Tuhfatul Muhtaj, dan Al-Mughni</div>
    <div style="font-family:'Lora',serif;font-weight:700;font-size:32px;color:#FFFaf0;margin-top:10px">Ukkaasyah Abdurrahman</div>
    <div style='font-size:20px;color:#FBE9CF;margin-top:4px'>{HANDLE}</div>
  </div>
  <div style="font-family:'Lora',serif;font-style:italic;font-size:30px;color:#FFF0C8">geser, ya &rarr;</div>
</div>""", "cover")

# 2 KASUS
D.add(chrome(2, "صُورَةُ الْمَسْأَلَةِ", "Kasusnya", "lalu, mana yang batal?") + """
<div class='wrap'>
  <p class='body' style='margin-bottom:22px;font-size:27px;line-height:1.5'>Jumat siang. Khatib baru mulai, kipas berputar pelan, perut sudah terisi. Mata mulai berat. Di satu masjid saja, kita bisa melihat macam-macam &ldquo;gaya&rdquo; tertidur:</p>
  <div class='gaya'><div class='g ga'><span class='n'>1</span><div><b>Duduk bersila</b>, kepala mengangguk-angguk, suara khatib masih terdengar samar.</div></div><div class='g gb'><span class='n'>2</span><div><b>Bersandar ke tiang</b>, tidur pulas sampai bermimpi.</div></div><div class='g gc'><span class='n'>3</span><div><b>Duduk memeluk lutut</b>, lalu tertidur di posisi itu.</div></div><div class='g ga'><span class='n'>4</span><div><b>Badan pelan-pelan miring</b>, lalu kaget terbangun.</div></div><div class='g gb'><span class='n'>5</span><div><b>Rebahan</b>, di shaf belakang sambil menunggu iqamah.</div></div><div class='g gc'><span class='n'>6</span><div><b>Bangun-bangun bingung</b>, <i>tadi itu tidur, atau cuma ngantuk?</i></div></div></div>
</div>""")

# 3 KESIMPULAN (versi berwarna)
D.add(chrome(3, "الْجَوَابُ", "Jawaban singkatnya", "Dalil dan nukilan kitab di slide berikutnya") + """
<div class='wrap'>
  <div class='tegas'>Yang dilihat <span style='color:#3A1217'>posisi duduknya</span>, bukan <span style='background:none;color:#6E2229;text-decoration:line-through;text-decoration-thickness:3px;text-decoration-color:rgba(110,34,41,.65)'>nyenyaknya</span>.</div>
  <div class='tegas-sub'>Begitu dalam madzhab Syafi'i. Lama atau sebentar, mimpi atau tidak, hukumnya sama.</div>
  <div class='cols'>
    <div class='card c-ok'>
      <div class='hdr'><div class='ic'>&#10003;</div><div class='ttl'>Tidak batal</div></div>
      <ul>
        <li>Duduk dengan pantat menempel rapat di lantai atau kursi, walau tidur pulas.</li>
        <li>Duduk rapat sambil bersandar ke tiang atau dinding.</li>
        <li>Cuma ngantuk: suara di sekitar masih terdengar.</li>
      </ul>
    </div>
    <div class='card c-no'>
      <div class='hdr'><div class='ic'>&#10005;</div><div class='ttl'>Batal</div></div>
      <ul>
        <li>Tidur sambil rebahan atau telentang.</li>
        <li>Pantat terangkat sebelum terbangun, misalnya karena badan miring.</li>
        <li>Duduk renggang, ada celah antara pantat dan lantai.</li>
      </ul>
    </div>
  </div>
  <div class='ragu'>
    <div class='ic'>?</div>
    <div style='font-size:22px;line-height:1.5'><b class='m'>Kalau ragu</b> (tidur atau ngantuk, duduk rapat atau tidak), wudhunya tetap sah. Berwudhu lagi hukumnya sunnah, untuk keluar dari khilaf.</div>
  </div>
</div>""")

# 4 DALIL
D.add(chrome(4, "الدَّلِيلُ", "Dalilnya", "nukilan kitab") + """
<div class='wrap'>
  <div class='dalil blk b-no'>
    <div class='tag'>Tidur membatalkan wudhu</div>
    <div class='ar'>وِكَاءُ السَّهِ الْعَيْنَانِ، فَمَنْ نَامَ فَلْيَتَوَضَّأْ</div>
    <p>&ldquo;Pengikat dubur itu kedua mata. Maka siapa yang tidur, hendaklah ia berwudhu.&rdquo;</p>
    <div class='src'>&lsquo;Ali bin Abi Thalib &middot; HR. Abu Dawud no. 203, Ibnu Majah no. 477; dihasankan An-Nawawi dan Al-Albani</div>
  </div>
  <div class='dalil blk b-ok'>
    <div class='tag'>Tidur duduk tidak membatalkan</div>
    <div class='ar'>كَانَ أَصْحَابُ رَسُولِ اللَّهِ ﷺ يَنْتَظِرُونَ الْعِشَاءَ الْآخِرَةَ حَتَّى تَخْفِقَ رُءُوسُهُمْ، ثُمَّ يُصَلُّونَ وَلَا يَتَوَضَّئُونَ</div>
    <p>&ldquo;Para sahabat Rasulullah &#xFDFA; menunggu shalat Isya sampai kepala mereka terangguk-angguk, lalu mereka shalat tanpa berwudhu lagi.&rdquo;</p>
    <div class='src'>Anas bin Malik &middot; HR. Abu Dawud no. 200 (shahih); asalnya di Shahih Muslim no. 376</div>
  </div>
  <div class='dalil blk b-nt'>
    <div class='tag'>Anjuran di hari Jumat</div>
    <div class='ar'>إِذَا نَعَسَ أَحَدُكُمْ يَوْمَ الْجُمُعَةِ فَلْيَتَحَوَّلْ مِنْ مَجْلِسِهِ ذَلِكَ</div>
    <p>&ldquo;Jika salah seorang dari kalian mengantuk pada hari Jumat, hendaklah ia pindah dari tempat duduknya itu.&rdquo;</p>
    <div class='src'>Ibnu &lsquo;Umar &middot; HR. Abu Dawud no. 1119, At-Tirmidzi no. 526; kata At-Tirmidzi: hasan shahih</div>
  </div>
  <p style='font-size:22px;line-height:1.45;margin-top:14px'>Ulama Syafi'iyyah memadukan keduanya: hadits &lsquo;Ali berlaku untuk tidur secara umum, sedangkan hadits Anas dibawa pada tidur dalam keadaan <b class='m'>duduk rapat</b>.</p>
</div>""")

# 5 TUHFAH 1/135
t_tuhfah = ("(إلَّا نَوْمَ) قَاعِدٍ (مُمَكِّنِ مَقْعَدِهِ) ⟦أَيْ أَلْيَيْهِ مِنْ مَقَرِّهِ⟧ وَلَوْ دَابَّةً سَائِرَةً، "
            "⟦وَإِنْ اسْتَنَدَ لِمَا لَوْ زَالَ عَنْهُ لَسَقَطَ أَوْ احْتَبَى⟧ وَلَيْسَ بَيْنَ بَعْضِ مَقْعَدِهِ وَمَقَرِّهِ تَجَافٍ "
            "لِلْأَمْنِ مِنْ خُرُوجِ شَيْءٍ حِينَئِذٍ، وَعَلَيْهِ حَمَلْنَا خَبَرَ مُسْلِمٍ أَنَّ الصَّحَابَةَ كَانُوا يَنَامُونَ ثُمَّ يُصَلُّونَ وَلَا يَتَوَضَّئُونَ … "
            "— حَاشِيَةُ الشَّرْوَانِيِّ — ⟦وَيُسْتَحَبُّ الْوُضُوءُ لِمَنْ نَامَ مُتَمَكِّنًا خُرُوجًا مِنْ الْخِلَافِ⟧ مُغْنِي وَأَسْنَى … "
            "(قَوْلُهُ: وَلَيْسَ إلَخْ) وَلَا فَرْقَ بَيْنَ النَّحِيفِ وَغَيْرِهِ، وَهُوَ مَا صَرَّحَ بِهِ فِي الرَّوْضَةِ وَغَيْرِهَا "
            "نَعَمْ ⟦إنْ كَانَ بَيْنَ مَقْعَدِهِ وَمَقَرِّهِ تَجَافٍ نُقِضَ⟧ كَمَا نَقَلَهُ فِي الشَّرْحِ الصَّغِيرِ عَنْ الرُّويَانِيِّ وَأَقَرَّهُ خَطِيبٌ وَنِهَايَةٌ")
D.add(chrome(5, "النَّقْلُ مِنَ الْكُتُبِ", "Nukilan kitab · 1", "berikutnya: nyenyak atau tidak?") + f"""
<div class='wrap'>
  {K("تحفة المحتاج — ابن حجر الهيتمي، مع حاشية الشرواني", "ج ١ · ص ١٣٥", t_tuhfah, "app.turath.io/book/9059?page=136")}
  <div class='tr'>
    <div class='lab'>Terjemah bagian yang ditandai</div>
    <p>Ibnu Hajar: tidak batal tidurnya orang yang duduk <b class='m'>merapatkan kedua pantatnya</b> ke tempat duduknya, <b class='m'>walaupun ia bersandar</b> pada sesuatu yang kalau disingkirkan ia akan jatuh, atau duduk memeluk lutut.</p>
    <p>Asy-Syarwani: <b class='m'>disunnahkan berwudhu</b> bagi yang tidur dalam keadaan duduk rapat, untuk keluar dari khilaf. Tetapi <b class='m'>jika ada celah</b> antara pantat dan tempat duduknya, wudhunya batal.</p>
  </div>
</div>""")

# 6 MAJMU' 2/17
t_majmu17 = ("(الْخَامِسَةُ) ⟦نَامَ مُمَكِّنًا مَقْعَدَهُ مِنْ الْأَرْضِ مُسْتَنِدًا إلَى حَائِطٍ أَوْ غَيْرِهِ لَا يَنْتَقِضُ وُضُوءُهُ⟧ "
             "سَوَاءٌ كَانَ بِحَيْثُ لَوْ وَقَعَ الْحَائِطُ لَسَقَطَ أَمْ لَا وَهَذَا لَا خِلَافَ فِيهِ بَيْنَ أَصْحَابِنَا … "
             "(السَّادِسَةُ) ⟦قَلِيلُ النَّوْمِ وَكَثِيرُهُ عِنْدَنَا سَوَاءٌ⟧ نَصَّ عَلَيْهِ الشَّافِعِيُّ وَالْأَصْحَابُ ⟦فَنَوْمُ لَحْظَةٍ وَيَوْمَيْنِ سَوَاءٌ⟧ "
             "فِي جَمِيعِ التَّفْصِيلِ وَالْخِلَافِ (السَّابِعَةُ) قَالَ أَصْحَابُنَا لَا فَرْقَ فِي نَوْمِ الْقَاعِدِ الْمُمَكِّنِ "
             "⟦بَيْنَ قُعُودِهِ مُتَرَبِّعًا أَوْ مُفْتَرِشًا أَوْ مُتَوَرِّكًا⟧ أَوْ غَيْرَهُ مِنْ الْحَالَاتِ بِحَيْثُ يَكُونُ مَقْعَدُهُ لَاصِقًا بِالْأَرْضِ … "
             "(الثَّامِنَةُ) إذَا نَامَ مُسْتَلْقِيًا عَلَى قَفَاهُ وَأَلْصَقَ أَلْيَيْهِ بِالْأَرْضِ فَإِنَّهُ يَبْعُدُ خُرُوجُ الْحَدَثِ مِنْهُ "
             "⟦وَلَكِنْ اتَّفَقَ الْأَصْحَابُ عَلَى أَنَّهُ يَنْتَقِضُ وُضُوءُهُ⟧ لِأَنَّهُ لَيْسَ كَالْجَالِسِ الْمُمَكِّنِ")
D.add(chrome(6, "النَّقْلُ مِنَ الْكُتُبِ", "Nukilan kitab · 2", "berikutnya: ngantuk, ragu, dan miring") + f"""
<div class='wrap'>
  {K("المجموع شرح المهذب — النووي", "ج ٢ · ص ١٧", t_majmu17, "app.turath.io/book/2186?page=545")}
  <div class='tr'>
    <div class='lab'>Terjemah bagian yang ditandai</div>
    <p>An-Nawawi: tidur dengan duduk rapat sambil <b class='m'>bersandar ke dinding</b> tidak membatalkan wudhu. <b class='m'>Tidur sebentar dan tidur lama sama saja</b> menurut kami; tidur sekejap dan tidur dua hari hukumnya sama.</p>
    <p>Tidak ada beda antara duduk <b class='m'>bersila, iftirasy, atau tawarruk</b>. Adapun tidur <b class='m'>telentang</b> walaupun pantat menempel ke lantai, ulama madzhab sepakat wudhunya batal.</p>
  </div>
</div>""")

# 7 MAJMU' 2/16
t_majmu16 = ("قَالَ أَصْحَابُنَا ⟦وَمِنْ عَلَامَاتِ النُّعَاسِ أَنْ يَسْمَعَ كَلَامَ مَنْ عِنْدَهُ وَإِنْ لَمْ يَفْهَمْ مَعْنَاهُ⟧ قَالُوا ⟦وَالرُّؤْيَا مِنْ عَلَامَاتِ النَّوْمِ⟧ … "
             "وَلَوْ شَكَّ أَنَامَ أَمْ نَعَسَ وَقَدْ وُجِدَ أَحَدُهُمَا لَمْ يَنْتَقِضْ قَالَ الشَّافِعِيُّ فِي الْأُمِّ وَالِاحْتِيَاطُ أَنْ يَتَوَضَّأَ: "
             "(الثَّالِثَةُ) ⟦لَوْ تَيَقَّنَ النَّوْمَ وَشَكَّ هَلْ كَانَ مُمَكِّنًا أَمْ لَا فَلَا وُضُوءَ عَلَيْهِ⟧ … "
             "(الرَّابِعَةُ) نَامَ جَالِسًا فَزَالَتْ أَلْيَاهُ أَوْ إحْدَاهُمَا عَنْ الْأَرْضِ ⟦فَإِنْ زَالَتْ قَبْلَ الِانْتِبَاهِ انْتَقَضَ⟧ "
             "لِأَنَّهُ مَضَى لَحْظَةٌ وَهُوَ نَائِمٌ غَيْرَ مُمَكِّنٍ ⟦وَإِنْ زَالَتْ بَعْدَ الِانْتِبَاهِ أَوْ مَعَهُ أَوْ لَمْ يَدْرِ أَيُّهُمَا سَبَقَ لَمْ يَنْتَقِضْ⟧ "
             "لِأَنَّ الْأَصْلَ الطَّهَارَةُ")
D.add(chrome(7, "النَّقْلُ مِنَ الْكُتُبِ", "Nukilan kitab · 3", "khilaf di internal madzhab") + f"""
<div class='wrap'>
  {K("المجموع شرح المهذب — النووي", "ج ٢ · ص ١٦", t_majmu16, "app.turath.io/book/2186?page=544")}
  <div class='tr'>
    <div class='lab'>Terjemah bagian yang ditandai</div>
    <p>Tanda <b class='m'>ngantuk</b>: masih mendengar ucapan orang di dekatnya walau tidak paham maknanya. <b class='m'>Mimpi</b> termasuk tanda tidur.</p>
    <p>Yakin tertidur tapi <b class='m'>ragu apakah duduknya rapat</b>: tidak wajib wudhu. Duduk tertidur lalu pantatnya terangkat: <b class='m'>sebelum terbangun, batal</b>; <b class='m'>bersamaan, sesudahnya, atau tidak tahu</b> mana yang duluan, tidak batal.</p>
  </div>
</div>""")

# 8 KHILAF INTERNAL SYAFI'IYYAH
D.add(chrome(8, "الْخِلَافُ فِي الْمَذْهَبِ", "Beda pendapat di dalam madzhab", "khilaf dengan Hanabilah") + """
<div class='wrap'>
  <div class='kh blk k1'>
    <div class='who'>1. Orang yang sangat kurus</div>
    <div class='what'>Ar-Rafi&lsquo;i menukil dari Ar-Ruyani: kalau ada celah antara pantat dan lantai, batal. Ini dipegang Zakariya Al-Anshari, Asy-Syirbini, Ar-Ramli, dan Ibnu Hajar. Sedangkan An-Nawawi dalam Ar-Raudhah dan Al-Majmu&lsquo; memilih tidak membedakan orang kurus dengan yang lain.</div>
    <div class='q'>نَعَمْ إنْ كَانَ بَيْنَ مَقْعَدِهِ وَمَقَرِّهِ تَجَافٍ نُقِضَ … وَأَقَرَّهُ خَطِيبٌ وَنِهَايَةٌ</div>
    <div class='ref'>Hasyiyah Asy-Syarwani &lsquo;ala At-Tuhfah 1/135 &middot; Al-Majmu&lsquo; 2/17 &middot; Syarh Al-Manhaj dalam Hasyiyah Al-Jamal 1/69</div>
  </div>
  <div class='kh blk k2'>
    <div class='who'>2. &ldquo;Tadi kamu kentut, lho&rdquo;</div>
    <div class='what'>Tidur dengan duduk rapat, lalu orang yang terpercaya di sebelahnya memberi tahu ada angin keluar.</div>
    <div class='duo'><div class='h'><b>Ibnu Hajar</b>Wajib menerima kabarnya, jadi wudhunya batal.</div><div class='r'><b>Ar-Ramli</b>Tidak wajib menerima, jadi tidak batal. Al-Bujairimi mengikuti beliau.</div></div>
    <div class='q'>اعْتَمَدَ الشَّارِحُ فِي الْإِيعَابِ وَغَيْرِهِ وُجُوبَ الْأَخْذِ بِقَوْلِهِ … الَّذِي اعْتَمَدَهُ شَيْخُنَا الْجَمَالُ الرَّمْلِيُّ أَنَّهُ لَا يَجِبُ عَلَيْهِ قَبُولُ خَبَرِهِ</div>
    <div class='ref'>Hasyiyah Asy-Syarwani &lsquo;ala At-Tuhfah 1/136, menukil Az-Ziyadi</div>
  </div>
</div>""")

# 9 HANABILAH + PENUTUP
t_mughni = ("فَصْلٌ: وَالنَّوْمُ يَنْقَسِمُ ثَلَاثَةَ أَقْسَامٍ: نَوْمُ الْمُضْطَجِعِ، فَيَنْقُضُ الْوُضُوءَ يَسِيرُهُ وَكَثِيرُهُ … "
            "⟦الثَّانِي نَوْمُ الْقَاعِدِ، إِنْ كَانَ كَثِيرًا نَقَضَ، رِوَايَةً وَاحِدَةً، وَإِنْ كَانَ يَسِيرًا لَمْ يَنْقُضْ⟧ … "
            "⟦وَقَالَ الشَّافِعِيُّ: لَا يَنْقُضُ وَإِنْ كَثُرَ، إِذَا كَانَ الْقَاعِدُ مُتَمَكِّنًا مُفْضِيًا بِمَحَلِّ الْحَدَثِ إِلَى الْأَرْضِ⟧")
D.add(chrome(9, "الْخِلَافُ مَعَ الْحَنَابِلَةِ", "Khilaf dengan madzhab Hanbali", "satu lagi") + f"""
<div class='wrap'>
  {K("المغني — ابن قدامة الحنبلي", "ج ١ · ص ٢٣٥", t_mughni, "app.turath.io/book/6910?page=291")}
  <div class='tr'>
    <div class='lab'>Terjemah bagian yang ditandai</div>
    <p>Ibnu Qudamah: tidur sambil duduk, <b class='m'>kalau lama (nyenyak), batal</b>; kalau sebentar, tidak batal. Sedangkan Asy-Syafi'i: tidak batal walaupun lama, selama duduknya rapat.</p>
    <p style='font-size:22px'>Al-Buhuti menambahkan: dalam madzhab Hanbali, tidur sebentar pun batal kalau sambil bersandar, bertelekan, atau memeluk lutut; dan tidur yang sampai mimpi terhitung tidur lama. <span style='color:#5A4220'>(Syarh Muntaha Al-Iradat 1/71)</span></p>
  </div>
  <div class='note' style='margin-top:auto;padding:20px 26px'>
    <div style='font-size:22px;line-height:1.5'>Yang kita pegang adalah madzhab Syafi'i: duduk rapat tidak batal, walau nyenyak. Tapi kalau ingin hati-hati, berwudhu lagi itu sunnah. Lebih baik lagi, ikuti sunnahnya: begitu mulai ngantuk, <b class='m'>pindah tempat duduk</b>.</div>
  </div>
</div>""")

if __name__ == "__main__":
    render(D, sys.argv[1] if len(sys.argv) > 1 else "out")
