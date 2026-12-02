import sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from carousel_lib import Deck, render, HANDLE

D = Deck("Fikih muamalah · Amanah kerja", 11)
K = D.kitab

# 1 SAMPUL
D.add(f"""
<div class='frame'></div>
<div style='position:absolute;top:120px;left:110px;right:110px'>
  <div style='font-size:22px;letter-spacing:.24em;font-weight:700;color:#D4A84B'>FIKIH MUAMALAH · AMANAH KERJA</div>
  <div style='width:70px;height:3px;background:#D4A84B;margin:26px 0 0'></div>
</div>
<div style='position:absolute;top:300px;left:110px;right:110px'>
  <div class='ar' style='text-align:left;font-size:64px;color:#D4A84B;line-height:1.25;margin-bottom:22px'>مَطْلُ الْغَنِيِّ ظُلْمٌ</div>
  <div style="font-family:'Lora',serif;font-weight:700;font-size:80px;line-height:1.1;letter-spacing:-.01em">Dosen Digaji untuk Membimbing, tapi Mempersulit: Halalkah Gajinya?</div>
  <div style='font-size:31px;line-height:1.45;color:rgba(243,235,221,.8);margin-top:34px;max-width:860px'>Patokannya menurut Asnal Mathalib, Al-Asybah wan Nazha&rsquo;ir, dan Fatwa Lajnah Da&rsquo;imah.</div>
</div>
<div style='position:absolute;bottom:104px;left:110px;right:110px;display:flex;justify-content:space-between;align-items:flex-end'>
  <div><div style="font-family:'Lora',serif;font-weight:700;font-size:30px">Ukkaasyah Abdurrahman</div>
  <div style='font-size:22px;color:rgba(243,235,221,.65);margin-top:6px'>{HANDLE}</div></div>
  <div style='font-size:22px;font-weight:600;color:#D4A84B'>geser &rarr;</div>
</div>""", "cover")

# 2 KASUS
D.add(D.chrome(2) + """
<div class='wrap'>
  <h2>Keluhan yang sering terdengar</h2>
  <div class='rule'></div>
  <ul class='dot'>
    <li>&ldquo;Berbulan-bulan ke kampus, dosennya selalu bilang &lsquo;besok saja&rsquo;.&rdquo;</li>
    <li>&ldquo;Draf dikembalikan tanpa catatan, hanya &lsquo;perbaiki lagi&rsquo;.&rdquo;</li>
    <li>&ldquo;Pesan tidak dibalas berminggu-minggu, padahal batas studi tinggal sebentar.&rdquo;</li>
    <li>&ldquo;Sudah direvisi sesuai arahan, lalu diminta mengulang dari awal.&rdquo;</li>
  </ul>
  <div class='box' style='margin-top:auto'><div style='font-size:26px;line-height:1.5'>Padahal dosen itu <b class='g'>sudah digaji</b> untuk membimbing. Bagaimana hukumnya, dan <b class='g'>kapan</b> sebuah bimbingan disebut mempersulit?</div></div>
</div>""")

# 3 DATA & KASUS (sumber terverifikasi)
D.add(D.chrome(3, "Kasus & data") + """
<div class='wrap'>
  <h2>Bukan hanya cerita</h2>
  <div class='rule' style='margin:20px 0 22px'></div>
  <div class='kh'><div class='who'>Di Indonesia</div>
    <div class='what'>Survei pada 82 mahasiswa keperawatan di Pontianak: keluhan paling menonjol adalah <b class='g'>dosen sulit ditemui</b> dan masukan yang terasa kurang berarti. Ombudsman NTT juga mencatat keluhan pembimbing skripsi yang <b class='g'>jarang hadir di kampus</b> (Undana, 2024), dan puluhan mahasiswa Unimor (2023) yang dipersulit tugas akhirnya. Yang terakhir ini keterangan mahasiswa; Ombudsman menyarankan mereka melapor ke dekan dan rektor.</div>
    <div class='ref'>Berita Kedokteran Masyarakat UGM 34(5), 2018 &middot; Ombudsman RI Perwakilan NTT</div></div>
  <div class='kh'><div class='who'>Di luar negeri</div>
    <div class='what'>Survei Nature 2019 pada lebih dari 6.300 mahasiswa doktoral dunia: <b class='g'>21% mengaku pernah dirundung</b>, pelaku yang paling sering disebut adalah pembimbing, lalu sesama mahasiswa dan staf.</div>
    <div class='ref'>Nature, 21 November 2019</div></div>
  <div class='kh'><div class='who'>Kasus yang berakhir duka</div>
    <div class='what'>Universitas Utah (2017): seorang mahasiswi doktoral wafat. Penyelidikan independen menemukan beban kerja lab yang kadang melebihi kewajaran dan penundaan tak lazim pada kemajuan studinya. Kepala jurusan kemudian diganti.</div>
    <div class='ref'>Rilis Universitas Utah, Maret 2018</div></div>
  <p class='small'>Sebab bunuh diri hampir selalu banyak, bukan satu. Tirto mencatat 20 kasus mahasiswa (2016&ndash;2018) yang diduga terkait tugas akhir; itu kompilasi berita, bukan bukti sebab-akibat. Bila kamu sedang tertekan, ceritakan ke orang yang kamu percaya atau hubungi 119 ext. 8.</p>
</div>""")

# 4 KESIMPULAN
D.add(D.chrome(4, "Jawaban singkat") + """
<div class='wrap'>
  <h2>Jawabannya: haram, dan gajinya bermasalah</h2>
  <div class='rule'></div>
  <ol class='syarat'>
    <li><b class='g'>Menunda atau mempersulit dengan sengaja, tanpa alasan yang benar, hukumnya haram.</b> Itu kezaliman kepada mahasiswa dan mengkhianati amanah.</li>
    <li><b class='g'>Gaji untuk bagian tugas yang sengaja ia telantarkan tidak halal.</b> Begitu fatwa Lajnah Da&rsquo;imah: pegawai yang lalai tanpa uzur syar&rsquo;i mengambil gaji tanpa imbalan.</li>
    <li><b class='g'>Tapi dosen berhak menolak skripsi yang memang belum layak.</b> Menjaga mutu bukan mempersulit.</li>
    <li><b class='g'>Kalau dosennya sudah siap melayani dan mahasiswanya yang tidak datang,</b> dosen tidak berdosa dan gajinya tetap halal.</li>
  </ol>
</div>""")

# 5 BATAS & PENANDA
D.add(D.chrome(5, "Jawaban singkat") + """
<div class='wrap'>
  <h2>Mana yang termasuk mempersulit?</h2>
  <div class='rule'></div>
  <div class='kh'><div class='who'>Termasuk</div>
    <div class='what'>Sengaja sulit ditemui tanpa uzur. Menahan berkas tanpa alasan. Meminta revisi berulang tanpa arahan yang jelas. Meminta mahasiswa mengerjakan urusan pribadi dosen atau bimbingan di luar jam kerja kampus.</div></div>
  <div class='kh'><div class='who'>Tidak termasuk</div>
    <div class='what'>Meminta revisi karena isinya memang kurang. Menunda karena sakit atau tugas dinas yang nyata. Mahasiswa yang jarang menghubungi atau tidak mengerjakan arahan.</div></div>
  <div class='kh'><div class='who'>Kalau ragu</div>
    <div class='what'>Jangan langsung berburuk sangka. Minta kejelasan tertulis, bagian mana yang harus diperbaiki dan kapan bisa bertemu.</div></div>
  <div style='margin-top:auto;font-size:23px;font-weight:600;color:#9A7A33'>Dalil dan nukilan kitab di slide berikutnya &rarr;</div>
</div>""")

# 6 DALIL
D.add(D.chrome(6, "Dalil") + """
<div class='wrap'>
  <h2>Dalilnya</h2>
  <div class='rule'></div>
  <div class='box'>
    <div class='ar' style='font-size:34px;line-height:1.8;color:#1E3A2B'>﴿إِنَّ اللَّهَ يَأْمُرُكُمْ أَنْ تُؤَدُّوا الْأَمَانَاتِ إِلَى أَهْلِهَا﴾</div>
    <p style='font-size:23px;line-height:1.5;margin-top:6px'>&ldquo;Sesungguhnya Allah menyuruh kalian menunaikan amanat kepada yang berhak menerimanya.&rdquo;</p>
    <div class='src'>QS. An-Nisa&rsquo;: 58</div>
  </div>
  <div class='box' style='margin-top:18px'>
    <div class='ar' style='font-size:34px;line-height:1.8;color:#1E3A2B'>﴿لَا تَأْكُلُوا أَمْوَالَكُمْ بَيْنَكُمْ بِالْبَاطِلِ﴾</div>
    <p style='font-size:23px;line-height:1.5;margin-top:6px'>&ldquo;Janganlah kalian saling memakan harta dengan cara yang batil.&rdquo;</p>
    <div class='src'>QS. An-Nisa&rsquo;: 29</div>
  </div>
  <div class='box' style='margin-top:18px'>
    <div class='ar' style='font-size:32px;line-height:1.8;color:#1E3A2B'>مَطْلُ الْغَنِيِّ ظُلْمٌ</div>
    <p style='font-size:23px;line-height:1.5;margin-top:6px'>&ldquo;Menunda-nunda (menunaikan hak) oleh orang yang mampu adalah kezaliman.&rdquo;</p>
    <div class='src'>Abu Hurairah &middot; HR. Al-Bukhari no. 2400, Muslim no. 1564</div>
  </div>
  <div class='box' style='margin-top:18px'>
    <div class='ar' style='font-size:32px;line-height:1.8;color:#1E3A2B'>لَا ضَرَرَ وَلَا ضِرَارَ</div>
    <p style='font-size:23px;line-height:1.5;margin-top:6px'>&ldquo;Tidak boleh membahayakan diri sendiri maupun orang lain.&rdquo;</p>
    <div class='src'>HR. Ibnu Majah no. 2341, Ahmad; dihasankan An-Nawawi (Al-Arba&rsquo;in, hadits ke-32)</div>
  </div>
</div>""")

# 7 ASNA AL-MATHALIB 4/462
t_asna = ("بِخِلَافِ مَنْ لَمْ يَثْبُتْ إعْسَارُهُ يَجُوزُ حَبْسُهُ وَمُلَازَمَتُهُ إلَى أَنْ يَثْبُتَ إعْسَارُهُ * "
          "⟦وَعَلَى الْمُوسِرِ الْأَدَاءُ لِلدَّيْنِ الْحَالِّ فَوْرًا بِقَدْرِ الْإِمْكَانِ إنْ طُولِبَ بِهِ لِخَبَرِ الصَّحِيحَيْنِ «مَطْلُ الْغَنِيِّ ظُلْمٌ»⟧ "
          "إذْ لَا يُقَالُ مَطْلُهُ إلَّا إذَا طَالَبَهُ فَدَافَعَهُ، ⟦فَإِنْ امْتَنَعَ مِنْ أَدَائِهِ أَمَرَهُ الْحَاكِمُ بِهِ⟧ فَإِنْ امْتَنَعَ … بَاعَ الْحَاكِمُ عَلَيْهِ مَالَهُ "
          "⟦أَوْ أَكْرَهَهُ بِالتَّعْزِيرِ⟧ أَيْ مَعَ التَّعْزِيرِ بِحَبْسٍ أَوْ غَيْرِهِ عَلَى الْبَيْعِ وَوَفَّى الدَّيْنَ")
D.add(D.chrome(7, "Nukilan kitab · 1") + f"""
<div class='wrap' style='top:118px'>
  {K("أسنى المطالب — زكريا الأنصاري", "ج ٤ · ص ٤٦٢", t_asna, "app.turath.io/book/30130?page=2231")}
  <div class='tr'>
    <div class='lab'>Terjemah bagian yang ditandai</div>
    <p><b class='g'>Orang yang mampu wajib segera menunaikan kewajibannya bila ditagih,</b> berdasarkan hadits Bukhari-Muslim &ldquo;menunda bagi yang mampu adalah zalim.&rdquo; <b class='g'>Bila menolak, hakim memerintahkannya,</b> dan bila tetap menolak, <b class='g'>ia dipaksa disertai ta&rsquo;zir.</b></p>
  </div>
  <div class='box' style='margin-top:18px;padding:20px 28px'><div style='font-size:23px;line-height:1.5'>Teks ini membahas <b class='g'>utang</b>. Menerapkannya pada dosen adalah <b class='g'>qiyas</b>: sama-sama kewajiban yang ditunda padahal mampu menunaikannya. Ini bukan nash khusus tentang dosen.</div></div>
</div>""")

# 8 AL-ASYBAH 1/7
t_asy = ("فَلَمَّا بَلَغَ الْقَاضِيَ حُسَيْنًا ذَلِكَ رَدَّ جَمِيعَ مَذْهَبِ الشَّافِعِيِّ إلَى أَرْبَعِ قَوَاعِدَ: "
         "الْأُولَى: الْيَقِينُ لَا يُزَالُ بِالشَّكِّ. وَأَصْلُ ذَلِكَ قَوْلُهُ ﷺ «إنَّ الشَّيْطَانَ لَيَأْتِي أَحَدَكُمْ وَهُوَ فِي صَلَاتِهِ، فَيَقُولُ لَهُ: أَحْدَثْتَ…» "
         "وَالثَّانِيَةُ: الْمَشَقَّةُ تَجْلِبُ التَّيْسِيرَ… "
         "⟦الثَّالِثَةُ: الضَّرَرُ يُزَالُ. وَأَصْلُهَا قَوْلُهُ ﷺ «لَا ضَرَرَ وَلَا ضِرَارَ»⟧ "
         "الرَّابِعَةُ: الْعَادَةُ مُحَكَّمَةٌ…")
D.add(D.chrome(8, "Nukilan kitab · 2") + f"""
<div class='wrap' style='top:118px'>
  {K("الأشباه والنظائر — السيوطي", "ج ١ · ص ٧", t_asy, "app.turath.io/book/21719?page=5")}
  <div class='tr'>
    <div class='lab'>Terjemah bagian yang ditandai</div>
    <p>Qadhi Husain meringkas seluruh madzhab Syafi&rsquo;i ke dalam empat kaidah. Yang ketiga: <b class='g'>&ldquo;Bahaya itu harus dihilangkan,&rdquo;</b> asalnya sabda Nabi ﷺ <b class='g'>&ldquo;tidak boleh membahayakan dan tidak boleh membalas bahaya dengan bahaya.&rdquo;</b></p>
  </div>
  <div class='box' style='margin-top:18px;padding:20px 28px'><div style='font-size:23px;line-height:1.5'>Menahan skripsi tanpa alasan menimbulkan bahaya nyata: <b class='g'>waktu, biaya kuliah yang terus berjalan, dan beban jiwa</b> mahasiswa. Bahaya semacam ini yang wajib dihilangkan.</div></div>
</div>""")

# 9 LAJNAH
t_laj = ("فَإِنْ قَصَّرَ فِي عَمَلِهِ، وَلَمْ يَقُمْ بِأَدَاءِ مَا طُلِبَ مِنْهُ: ⟦فَلَا يَسْتَحِقُّ الْأُجْرَةَ، وَلَا تَحِلُّ لَهُ⟧ * "
         "وَقَالَ عُلَمَاءُ اللَّجْنَةِ الدَّائِمَةِ: «الْوَاجِبُ عَلَى مَنْ وُكِلَ إلَيْهِ عَمَلٌ يَتَقَاضَى فِي مُقَابِلِهِ رَاتِبًا: أَنْ يُؤَدِّيَ الْعَمَلَ عَلَى الْوَجْهِ الْمَطْلُوبِ، "
         "⟦فَإِنْ أَخَلَّ بِذَلِكَ مِنْ غَيْرِ عُذْرٍ شَرْعِيٍّ: لَمْ يَحِلَّ لَهُ مَا يَتَقَاضَاهُ مِنْ الرَّاتِبِ؛ لِأَنَّهُ يَأْخُذُهُ فِي غَيْرِ مُقَابِلٍ⟧» "
         "(فتاوى اللجنة الدائمة ١٥/١٥٣) … "
         "وَيَكْفِي أَنَّكَ تَفَرَّغْتَ وَاسْتَعْدَدْتَ لِلْقِيَامِ بِالْعَمَلِ فِي أَيِّ وَقْتٍ يَطْلُبُونَكَ فِيهِ، ⟦وَمُقَابِلَ هَذَا الِاسْتِعْدَادِ تَسْتَحِقُّ الْأُجْرَةَ⟧")
D.add(D.chrome(9, "Nukilan kitab · 3") + f"""
<div class='wrap' style='top:118px'>
  {K("فتاوى اللجنة الدائمة — نقلًا عن الإسلام سؤال وجواب", "ج ٥ · ص ٦٥٨٠ (ترقيم تراث)", t_laj, "app.turath.io/book/26332?page=8558")}
  <div class='tr'>
    <div class='lab'>Terjemah bagian yang ditandai</div>
    <p>Pegawai yang lalai tanpa uzur syar&rsquo;i <b class='g'>tidak berhak atas upahnya dan upah itu tidak halal baginya,</b> sebab <b class='g'>ia mengambilnya tanpa imbalan.</b> Namun yang sudah <b class='g'>siap dan menyediakan diri</b> untuk bekerja kapan pun diminta, <b class='g'>berhak atas upah</b> atas kesiapannya itu.</p>
  </div>
  <div class='box' style='margin-top:18px;padding:20px 28px'><div style='font-size:22px;line-height:1.5'>Ini fatwa ulama kontemporer, bukan nukilan Ibnu Hajar atau Ar-Ramli. Kami belum menemukan khilaf di antara mereka yang khusus membahas kasus ini.</div></div>
</div>""")

# 10 CATATAN & JALAN KELUAR
D.add(D.chrome(10, "Catatan & jalan keluar") + """
<div class='wrap'>
  <h2>Catatan dan jalan keluar</h2>
  <div class='rule' style='margin:20px 0 22px'></div>
  <div class='kh'><div class='who'>Catatan ilmiah</div>
    <div class='what'>Hukum di atas hasil <b class='g'>qiyas</b> dari kaidah-kaidah madzhab, bukan nash khusus. Ulama juga berbeda dalam menilai status gaji pengajar: <b class='g'>upah (ijarah)</b> atau <b class='g'>rizq dari Baitul Mal</b>.</div>
    <div class='ref'>Fatawa Syabakah Islamiyyah 12/3354</div></div>
  <div class='kh'><div class='who'>Bagi mahasiswa</div>
    <div class='what'>Tetap santun. Catat janji dan pesan bimbingan. Minta arahan tertulis. Bila macet, lapor berjenjang: ketua prodi, dekan, rektor. Untuk PTN, Ombudsman menerima laporan layanan publik.</div></div>
  <div class='kh'><div class='who'>Bagi dosen dan kampus</div>
    <div class='what'>Tunaikan sekarang, bertaubat, dan minta maaf kepada yang dirugikan. Dosen yang diangkat pemerintah dan tidak menjalankan kewajibannya dapat dikenai sanksi, mulai dari teguran hingga penurunan jabatan. Kampus perlu jalur pengaduan dan batas waktu respons yang jelas.</div>
    <div class='ref'>UU 14/2005 Pasal 60 &amp; 78</div></div>
  <div class='box' style='margin-top:auto;padding:22px 30px'>
    <div style='font-size:23px;line-height:1.5'>Ini tulisan penuntut ilmu, bukan fatwa. Bila ada yang keliru, mohon diingatkan. Wallahu a&rsquo;lam.</div>
    <div style="font-family:'Lora',serif;font-weight:700;font-size:23px;color:#1E3A2B;margin-top:8px">Ukkaasyah Abdurrahman</div>
  </div>
</div>""")

# 11 = ajakan Haidku (tools/haidku_cta.py)
if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    D.slides = D.slides  # 10 slide
    render(D, out)
