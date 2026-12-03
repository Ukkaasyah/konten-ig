CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1350px;font-family:'Inter',sans-serif;-webkit-font-smoothing:antialiased}
.slide{width:1080px;height:1350px;position:relative;overflow:hidden}
.cream{background:#F3EBDD;color:#2A2420}
.cream::after{content:"";position:absolute;inset:34px;border:4px double #5A1F24;border-radius:4px;pointer-events:none;opacity:.85}
.cream::before{content:"";position:absolute;inset:0;background:radial-gradient(circle at 18% 8%,rgba(255,255,255,.55),transparent 55%),radial-gradient(circle at 92% 96%,rgba(212,168,75,.10),transparent 50%);pointer-events:none}
.top{position:absolute;top:66px;left:84px;right:84px;display:flex;justify-content:space-between;align-items:center;font-size:19px;letter-spacing:.14em;font-weight:600;color:#8A5A3C;text-transform:uppercase}
.top .no{letter-spacing:.06em;color:#5A1F24;opacity:.6}
.foot{position:absolute;bottom:62px;left:84px;right:84px;display:flex;justify-content:space-between;align-items:baseline;font-size:20px;color:#5A1F24;opacity:.85;font-weight:500}
.foot .next{font-family:'Lora',serif;font-style:italic;font-weight:400;font-size:23px;color:#8A5A3C}
.wrap{position:absolute;top:116px;left:84px;right:84px;bottom:118px;display:flex;flex-direction:column}
.ahead{font-family:'Amiri',serif;direction:rtl;text-align:right;font-weight:700;font-size:54px;line-height:1.25;color:#5A1F24}
.asub{font-family:'Lora',serif;font-style:italic;font-size:24px;color:#8A5A3C;margin-top:2px}
.headrow{display:flex;justify-content:space-between;align-items:flex-end;gap:24px}
.rule{height:1.5px;background:#D4A84B;margin:16px 0 26px}
h2{font-family:'Lora',serif;font-weight:700;color:#5A1F24;font-size:44px;line-height:1.15}
p.body{font-size:27px;line-height:1.55}
.ar{font-family:'Amiri',serif;direction:rtl;text-align:right}
b.m{color:#5A1F24}
.small{font-size:21px;color:#6B5E52;line-height:1.45}
.src{font-size:19px;color:#8B7A5C;margin-top:6px;font-weight:500}
/* kitab page */
.kitab{background:#FFFEFA;border:1.5px solid #E2D5BB;border-radius:12px;box-shadow:0 18px 40px -20px rgba(90,31,36,.38),0 2px 0 rgba(0,0,0,.03);overflow:hidden}
.khead{display:flex;justify-content:space-between;align-items:center;padding:14px 26px;border-bottom:1.5px solid #ECE3D1;background:#FBF7EE}
.khead .t{font-family:'Amiri',serif;font-weight:700;font-size:25px;color:#5A1F24;direction:rtl}
.khead .p{font-family:'Amiri',serif;font-size:22px;color:#7C6E57;direction:rtl}
.kbody{font-family:'Amiri',serif;direction:rtl;text-align:justify;font-size:25px;line-height:1.95;color:#262420;padding:18px 28px 20px}
.kbody b{font-weight:700;color:#111}
.kbody mark{background:linear-gradient(180deg,transparent 12%,rgba(255,214,58,.78) 12%,rgba(255,214,58,.78) 90%,transparent 90%);color:inherit;padding:0 3px;border-radius:3px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.kfoot{display:flex;justify-content:space-between;padding:8px 26px 11px;font-size:16px;color:#A0937B;border-top:1px dashed #ECE3D1}
.tr{margin-top:22px}
.tr .lab{font-size:17px;letter-spacing:.14em;font-weight:700;color:#8A5A3C;text-transform:uppercase;margin-bottom:8px}
.tr p{font-size:24px;line-height:1.5}
.tr p + p{margin-top:10px}
/* dalil tanpa kotak */
.dalil{padding:4px 0 22px;border-bottom:1px solid rgba(212,168,75,.55);margin-bottom:22px}
.dalil:last-of-type{border-bottom:none;margin-bottom:0}
.dalil .ar{font-size:36px;line-height:1.75;color:#5A1F24}
.dalil p{font-size:24px;line-height:1.5;margin-top:4px}
/* daftar */
ul.dot{list-style:none}
ul.dot li{position:relative;padding-left:32px;font-size:25px;line-height:1.45;margin-bottom:16px}
ul.dot li::before{content:"";position:absolute;left:4px;top:14px;width:11px;height:11px;border-radius:50%;background:#D4A84B}
.kh{border-left:4px solid #D4A84B;padding:4px 0 4px 22px;margin-bottom:22px}
.who{font-family:'Lora',serif;font-weight:700;font-size:27px;color:#5A1F24}
.what{font-size:23px;line-height:1.45;margin-top:4px}
.q{font-family:'Amiri',serif;direction:rtl;text-align:right;font-size:26px;color:#5A1F24;margin-top:6px;line-height:1.7}
.ref{font-size:18px;color:#8B7A5C;margin-top:2px}
.note{background:#FBF6EC;border:1.5px solid #E4D7BE;border-radius:18px;padding:22px 28px}
/* cover */
.cover{background:#EFE6D6;color:#2A2420}
.cover::after{content:"";position:absolute;inset:34px;border:1.5px solid rgba(90,31,36,.35);border-radius:4px}
.bub{position:absolute;border-radius:36px;padding:34px 40px;box-shadow:0 22px 44px -26px rgba(60,30,20,.45)}
.bub .who{font-family:'Inter';font-size:19px;letter-spacing:.14em;font-weight:700;text-transform:uppercase;margin-bottom:12px}
.bub.q1{left:84px;width:780px;background:#fff;border-bottom-left-radius:8px}
.bub.q1 .who{color:#8A5A3C}
.bub.q1 .tx{font-family:'Lora',serif;font-weight:700;font-size:47px;line-height:1.22;color:#2A2420}
.bub.a1{right:84px;width:700px;background:#5A1F24;color:#F6EEE2;border-bottom-right-radius:8px}
.bub.a1 .who{color:#E7C77F}
.bub.a1 .tx{font-family:'Lora',serif;font-size:35px;line-height:1.32}
/* slide jawaban berwarna */
.tegas{font-family:'Lora',serif;font-weight:700;font-size:44px;line-height:1.2;color:#5A1F24}
.tegas span{background:linear-gradient(180deg,transparent 58%,rgba(212,168,75,.45) 58%,rgba(212,168,75,.45) 92%,transparent 92%);padding:0 4px}
.tegas-sub{font-size:22px;color:#6B5E52;margin-top:10px}
.cols{display:flex;gap:22px;margin-top:28px}
.card{flex:1;border-radius:22px;padding:24px 24px 10px}
.card .hdr{display:flex;align-items:center;gap:14px;margin-bottom:16px}
.card .ic{width:48px;height:48px;border-radius:50%;display:flex;align-items:center;justify-content:center;flex:none;color:#fff;font-size:28px;font-weight:700}
.card .ttl{font-family:'Lora',serif;font-weight:700;font-size:32px}
.card ul{list-style:none}
.card li{font-size:23px;line-height:1.42;margin-bottom:14px;padding-left:22px;position:relative}
.card li::before{content:"";position:absolute;left:2px;top:13px;width:9px;height:9px;border-radius:50%}
.c-ok{background:#F8EED3;border:2px solid #D4A84B}
.c-ok .ic{background:#B8892E}.c-ok .ttl{color:#7A5714}.c-ok li::before{background:#B8892E}
.c-no{background:#F4E1DF;border:2px solid #9C4A50}
.c-no .ic{background:#5A1F24}.c-no .ttl{color:#5A1F24}.c-no li::before{background:#5A1F24}
.ragu{display:flex;gap:18px;align-items:flex-start;margin-top:22px;background:#FFFDF8;border:1.5px dashed #B9A88C;border-radius:20px;padding:20px 24px}
.ragu .ic{width:44px;height:44px;border-radius:50%;background:#EFE6D6;border:2px solid #8A5A3C;color:#8A5A3C;font-family:'Lora',serif;font-weight:700;font-size:26px;display:flex;align-items:center;justify-content:center;flex:none}
/* blok warna pembeda (slide dalil & khilaf) */
.dalil.blk{border-bottom:none;border-radius:16px;padding:12px 24px 14px;margin-bottom:12px}
.dalil.blk .ar{font-size:32px;line-height:1.7}
.dalil.blk p{font-size:22px;line-height:1.45;margin-top:2px}
.dalil.blk .tag{font-size:17px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;margin-bottom:8px}
.b-no{background:#F4E1DF;border-left:6px solid #9C4A50}.b-no .tag{color:#9C4A50}
.b-ok{background:#F8EED3;border-left:6px solid #D4A84B}.b-ok .tag{color:#8A5F10}
.b-nt{background:#ECE4D4;border-left:6px solid #8A7A5C}.b-nt .tag{color:#6B5E52}
.kh.blk{border-left:6px solid #D4A84B;border-radius:16px;padding:16px 24px;margin-bottom:16px}
.kh.k1{background:#F7E8D8;border-left-color:#C0773F}
.kh.k2{background:#ECE4D4;border-left-color:#8A7A5C}
.duo{display:flex;gap:14px;margin:10px 0 18px}
.duo div{flex:1;border-radius:12px;padding:10px 16px;font-size:22px;line-height:1.4}
.duo .h{background:#F4E1DF;border:2px solid #9C4A50}
.duo .r{background:#F8EED3;border:2px solid #D4A84B}
.duo b{display:block;font-family:'Lora',serif;font-size:24px;color:#5A1F24}

/* slide kasus: daftar gaya tertidur */
.gaya{display:flex;flex-direction:column;gap:12px}
.g{display:flex;gap:18px;align-items:center;border-radius:16px;padding:16px 22px;font-size:25px;line-height:1.4}
.g b{color:#5A1F24;font-weight:700}
.g .n{flex:none;width:44px;height:44px;border-radius:50%;background:#5A1F24;color:#F6EEE2;font-family:'Lora',serif;font-weight:700;font-size:24px;display:flex;align-items:center;justify-content:center}
.ga{background:#F8EED3;border-left:6px solid #D4A84B}
.gb{background:#F7E8D8;border-left:6px solid #C0773F}
.gc{background:#ECE4D4;border-left:6px solid #8A7A5C}
"""
