#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Hasta: GÜLSER KORKMAZ — Numune: 08.06.2026 (İÜ-Cerrahpaşa Tıp Fak. Fikret Biyal Lab.)
# Fonksiyonel Laboratuvar Analiz Raporu (önceki veri yok → trend analizi yapılmadı)

from fpdf import FPDF

FONT_PATH    = "/Library/Fonts/Arial Unicode.ttf"
FONT_BOLD    = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
FONT_REGULAR = "/System/Library/Fonts/Supplemental/Arial.ttf"
OUTPUT = "/Users/tugbakiymaz/Desktop/Literatur/HASTA ANALİZ RAPORLARI/GulserKorkmaz_Lab_Raporu_08062026.pdf"

C_DARK_BLUE   = (26, 58, 100)
C_MED_BLUE    = (41, 98, 163)
C_LIGHT_BLUE  = (220, 234, 248)
C_RED         = (180, 30, 30)
C_GREEN       = (20, 120, 60)
C_ORANGE      = (200, 100, 0)
C_YELLOW_BG   = (255, 253, 230)
C_RED_BG      = (255, 235, 235)
C_GREEN_BG    = (230, 248, 236)
C_WHITE       = (255, 255, 255)
C_GRAY_BG     = (248, 249, 250)
C_GRAY_LINE   = (200, 205, 210)
C_TEXT        = (30, 30, 30)


class ReportPDF(FPDF):
    def __init__(self):
        super().__init__(orientation='P', unit='mm', format='A4')
        self.set_auto_page_break(auto=True, margin=18)
        self.add_font("Arial", "", FONT_REGULAR, uni=True)
        self.add_font("Arial", "B", FONT_BOLD, uni=True)
        self.set_margins(16, 20, 16)

    def header(self):
        if self.page_no() == 1:
            return
        self.set_font("Arial", "B", 7)
        self.set_text_color(*C_MED_BLUE)
        self.cell(0, 5, "Nevriye Tuğba Kıymaz | Fonksiyonel Lab Analiz Raporu | Gülser Korkmaz · 08.06.2026", align="C")
        self.set_text_color(*C_GRAY_LINE)
        self.set_draw_color(*C_GRAY_LINE)
        self.set_line_width(0.2)
        self.line(16, self.get_y() + 1.5, 194, self.get_y() + 1.5)
        self.ln(5)

    def footer(self):
        self.set_y(-14)
        self.set_font("Arial", "", 7)
        self.set_text_color(*C_GRAY_LINE)
        self.cell(0, 5, f"Sayfa {self.page_no()}", align="C")

    def _ensure(self, h):
        if self.get_y() + h > self.page_break_trigger:
            self.add_page()

    def section_title(self, text, color=C_DARK_BLUE):
        self.ln(3)
        self._ensure(16)
        self.set_fill_color(*color)
        self.set_text_color(*C_WHITE)
        self.set_font("Arial", "B", 10)
        self.cell(0, 8, f"  {text}", fill=True, ln=True)
        self.set_text_color(*C_TEXT)
        self.ln(1)

    def sub_title(self, text):
        self._ensure(20)
        self.set_font("Arial", "B", 9)
        self.set_text_color(*C_MED_BLUE)
        self.cell(0, 6, text, ln=True)
        self.set_text_color(*C_TEXT)

    def result_row(self, test, result, unit, ref, status, prev="—", note=""):
        color_map = {
            "normal":  (C_WHITE,     C_TEXT),
            "low":     (C_RED_BG,     C_RED),
            "high":    (C_RED_BG,     C_RED),
            "warn":    (C_YELLOW_BG,  C_ORANGE),
            "improve": (C_GREEN_BG,   C_GREEN),
        }
        bg, fg = color_map.get(status, (C_WHITE, C_TEXT))
        row_h = 6
        x0 = self.get_x()
        y0 = self.get_y()
        self.set_fill_color(*bg)
        self.rect(x0, y0, 178, row_h, "F")
        col_widths = [72, 20, 14, 30, 18, 24]
        data   = [test, result, unit, ref, prev, ""]
        fonts  = ["", "B", "", "", "", ""]
        colors = [C_TEXT, fg, C_TEXT, C_TEXT, C_TEXT, C_TEXT]
        self.set_y(y0)
        self.set_x(x0)
        for w, d, f, c in zip(col_widths, data, fonts, colors):
            self.set_font("Arial", f, 7.8)
            self.set_text_color(*c)
            self.cell(w, row_h, f" {d}", border=0)
        label_map = {"normal": "", "low": "v DUSUK", "high": "^ YUKSEK",
                     "warn": "! DIKKAT", "improve": "+ IYILESME"}
        tag = label_map.get(status, "")
        if tag:
            self.set_x(x0 + sum(col_widths[:-1]))
            self.set_font("Arial", "B", 7)
            self.set_text_color(*fg)
            self.cell(col_widths[-1], row_h, tag, border=0)
        self.ln(row_h)
        if note:
            self.set_x(x0 + 3)
            self.set_font("Arial", "", 7)
            self.set_text_color(120, 80, 0)
            self.multi_cell(172, 4.2, f"  >> {note}")
            self.set_x(self.l_margin)
        self.set_draw_color(*C_GRAY_LINE)
        self.set_line_width(0.1)
        self.line(x0, self.get_y(), x0 + 178, self.get_y())
        self.set_text_color(*C_TEXT)

    def table_header(self, cols, widths):
        self.set_fill_color(*C_LIGHT_BLUE)
        self.set_font("Arial", "B", 8)
        self.set_text_color(*C_DARK_BLUE)
        for c, w in zip(cols, widths):
            self.cell(w, 6, f" {c}", fill=True)
        self.ln()
        self.set_text_color(*C_TEXT)

    def callout_box(self, title, lines, bg=C_LIGHT_BLUE, title_color=C_DARK_BLUE):
        h = 7 + len(lines) * 5.5 + 4
        self._ensure(h + 2)
        self.set_fill_color(*bg)
        x0, y0 = self.get_x(), self.get_y()
        self.rect(x0, y0, 178, h, "F")
        self.set_font("Arial", "B", 9)
        self.set_text_color(*title_color)
        self.cell(0, 7, f"  {title}", ln=True)
        self.set_font("Arial", "", 8.2)
        self.set_text_color(*C_TEXT)
        for line in lines:
            self.cell(0, 5.5, f"    {line}", ln=True)
        self.ln(3)


def build_report():
    pdf = ReportPDF()
    cols   = ["Test", "Sonuç", "Birim", "Referans Aralığı", "Önceki", "Durum"]
    widths = [72, 20, 14, 30, 18, 24]

    # ── SAYFA 1 – KAPAK ──
    pdf.add_page()
    pdf.set_fill_color(*C_DARK_BLUE)
    pdf.rect(0, 0, 210, 52, "F")
    pdf.set_xy(16, 10)
    pdf.set_font("Arial", "B", 20)
    pdf.set_text_color(*C_WHITE)
    pdf.cell(0, 10, "FONKSİYONEL LABORATUVAR ANALİZ RAPORU", ln=True)
    pdf.set_x(16)
    pdf.set_font("Arial", "", 11)
    pdf.set_text_color(180, 210, 255)
    pdf.cell(0, 7, "Bütüncül Değerlendirme · Metabolik Tıp Perspektifi", ln=True)
    pdf.set_x(16)
    pdf.set_font("Arial", "", 9)
    pdf.set_text_color(200, 220, 245)
    pdf.cell(0, 7, "Kaynak: İÜ-Cerrahpaşa Tıp Fak. · Fikret Biyal Merkez Lab. — Örnek Alım: 08.06.2026", ln=True)
    pdf.set_text_color(*C_TEXT)

    pdf.set_fill_color(*C_LIGHT_BLUE)
    pdf.rect(16, 60, 178, 44, "F")
    pdf.set_xy(20, 62)
    pdf.set_font("Arial", "B", 13)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 8, "Gülser Korkmaz", ln=True)
    fields = [
        ("Doğum Tarihi / Yaş", "01.03.1974  ·  52 Yaşında"),
        ("Cinsiyet", "Kadın"),
        ("Numune Tarihi", "08.06.2026  ·  10:48"),
        ("Sağlık Tesisi", "İÜ-Cerrahpaşa Tıp Fak. (İç Hast. Endokrin)"),
        ("Kullandığı İlaçlar", "Galvus Met · Levotiron · Norvasc · Jardiance · Alipza"),
        ("Rapor Tarihi", "16.06.2026"),
    ]
    for label, val in fields:
        pdf.set_x(20)
        pdf.set_font("Arial", "B", 8.5)
        pdf.set_text_color(*C_DARK_BLUE)
        pdf.cell(52, 5.5, label + ":", ln=False)
        pdf.set_font("Arial", "", 8.5)
        pdf.set_text_color(*C_TEXT)
        pdf.cell(0, 5.5, val, ln=True)

    pdf.set_xy(16, 110)
    pdf.set_font("Arial", "B", 9)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 6, "RAPOR ÖZETİ", ln=True)
    boxes = [
        ("(!) DİKKAT GEREKEN\n    (fonksiyonel)", "10", C_ORANGE, (255, 245, 225)),
        ("(^) YÜKSEK / REF\n    ÜSTÜ", "10", C_RED,    C_RED_BG),
        ("(v) DÜŞÜK / REF\n    ALTI", "4", C_RED,   C_RED_BG),
        ("(N) NORMAL / OPTİMAL\n    DEĞERLER", "Çoğunluk", C_MED_BLUE, C_LIGHT_BLUE),
    ]
    x_start = 16
    for title, count, fg, bg in boxes:
        pdf.set_xy(x_start, 117)
        pdf.set_fill_color(*bg)
        pdf.rect(x_start, 117, 42, 28, "F")
        pdf.set_xy(x_start + 2, 119)
        pdf.set_font("Arial", "B", 18)
        pdf.set_text_color(*fg)
        pdf.cell(38, 10, count, align="C", ln=True)
        pdf.set_x(x_start + 2)
        pdf.set_font("Arial", "B", 7)
        pdf.set_text_color(*fg)
        pdf.multi_cell(38, 4, title, align="C")
        x_start += 45
    pdf.set_text_color(*C_TEXT)

    pdf.set_xy(16, 150)
    pdf.set_fill_color(255, 240, 240)
    pdf.rect(16, 150, 178, 48, "F")
    pdf.set_xy(19, 152)
    pdf.set_font("Arial", "B", 8)
    pdf.set_text_color(*C_RED)
    pdf.cell(0, 5, "ÖNE ÇIKAN BULGU  (ilaç tedavisi zemininde yorumlandı)", ln=True)
    pdf.set_x(19)
    pdf.set_font("Arial", "", 7.5)
    pdf.set_text_color(*C_TEXT)
    pdf.multi_cell(172, 4.2,
        "Hasta DİYABET (Galvus Met + Jardiance), HİPOTİROİDİ (Levotiron), HİPERTANSİYON (Norvasc) ve DİSLİPİDEMİ "
        "(Alipza/statin) için 5 ilaç kullanıyor. 1) İdrarda ++++ GLUKOZÜRİ → JARDIANCE'ın (SGLT2-i) BEKLENEN etkisi, "
        "patolojik değil; ancak SGLT2-i'ye bağlı AKTİF İYE (nitrit+, lökosit+++, bol bakteri) hekim tedavisi + kültür "
        "gerektirir. 2) DİSLİPİDEMİ STATİNE RAĞMEN HEDEFTE DEĞİL: LDL 144.8↑ (diyabette hedef <70), TG 203↑, HDL 40↓ "
        "→ doz/uyum gözden geçirilmeli. 3) fT3 2.45↓: Levotiron (T4) monoterapisinde T4→T3 DÖNÜŞÜM SORUNU (demir/D "
        "eksikliği kötüleştirir). 4) B12 297↓ olasılıkla METFORMİN'e bağlı. 5) LATENT DEMİR EKSİKLİĞİ (ferritin 23.4↓, "
        "TDBK 432↑, sat. ~%15↓, MCH/MCHC↓). Açlık glukozu 112 üçlü tedavi altında kabul edilebilir kontrol (HbA1c teyit).")

    pdf.set_xy(16, 201)
    pdf.set_fill_color(255, 248, 220)
    pdf.rect(16, 201, 178, 16, "F")
    pdf.set_xy(19, 203)
    pdf.set_font("Arial", "B", 8)
    pdf.set_text_color(*C_ORANGE)
    pdf.cell(0, 5, "YASAL UYARI", ln=True)
    pdf.set_x(19)
    pdf.set_font("Arial", "", 7.5)
    pdf.set_text_color(*C_TEXT)
    pdf.multi_cell(172, 4.5,
        "Bu rapor fonksiyonel tıp/metabolik tıp perspektifinden hazırlanmış bir bilgi dokümanıdır. "
        "Tıbbi teşhis, tedavi veya ilaç reçetesi niteliği taşımaz. İlaç dozu/değişikliği yalnızca hekim kararıdır. "
        "Tüm kararlar için hekiminize danışınız.")

    pdf.set_xy(16, 221)
    pdf.set_font("Arial", "B", 9)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 6, "İÇİNDEKİLER", ln=True)
    contents = [
        "•   Kullanılan İlaçlar ve Laboratuvar Etkileşimi",
        "1.  Biyokimya Paneli (Glukoz/İnsülin, Lipid, Karaciğer, Böbrek, Elektrolit/Mineral)",
        "2.  Demir Metabolizması, Vitamin Durumu ve Hormon/Tiroid Paneli",
        "3.  Tam İdrar Tetkiki (Mikroskopi ve Strip Analizi)",
        "4.  Hematoloji (Tam Kan Sayımı ve Diferansiyel)",
        "5.  Genel Değerlendirme, Patern Analizi ve Öncelikli Eylem Planı",
    ]
    for c in contents:
        pdf.set_x(20)
        pdf.set_font("Arial", "", 8.2)
        pdf.set_text_color(*C_TEXT)
        pdf.multi_cell(174, 5.2, c)

    # ── SAYFA 2 – İLAÇLAR + BİYOKİMYA ──
    pdf.add_page()
    pdf.section_title("KULLANILAN İLAÇLAR VE LABORATUVAR ETKİLEŞİMİ", color=(90, 60, 100))
    pdf.set_font("Arial", "", 8)
    pdf.set_text_color(*C_TEXT)
    pdf.multi_cell(0, 4.6,
        "Hasta endokrin takipli; aşağıdaki ilaçlar laboratuvar sonuçlarının yorumunu doğrudan etkiler. "
        "Tüm değerlendirmeler bu tedavi zemini dikkate alınarak yapılmıştır.")
    pdf.ln(1)
    pdf.callout_box("İlaç – Lab İlişkisi",
        ["Galvus Met (vildagliptin + metformin) — Tip 2 diyabet. METFORMİN B12 emilimini azaltır (B12 297↓ uyumlu).",
         "Jardiance (empagliflozin, SGLT2-i) — diyabet. İdrar glukozürisi BEKLENİR; İYE/genital enfeksiyon riskini artırır.",
         "Levotiron (levotiroksin / T4) — hipotiroidi. fT4 üst-normal, TSH baskılı; fT3↓ ise T4→T3 dönüşüm sorunu.",
         "Norvasc (amlodipin, Ca-kanal blokeri) — hipertansiyon. Doğrudan lab etkisi sınırlı; periferik ödem yapabilir.",
         "Alipza (pitavastatin / statin) — dislipidemi. Lipidler hedefte DEĞİL → doz/uyum sorgulanmalı; CoQ10 düşebilir."],
        bg=(245, 240, 248), title_color=(90, 60, 100))

    pdf.section_title("1. BİYOKİMYA PANELİ")

    pdf.sub_title("1.1  Glukoz Metabolizması ve İnsülin Direnci  (TEDAVİ ALTINDA)")
    pdf.table_header(cols, widths)
    pdf.result_row("Glukoz (Açlık)", "112", "mg/dL", "74 – 109", "warn", "—",
                   "Bilinen Tip 2 diyabet; Galvus Met + Jardiance altında 112 → referansın hafif üstünde ama tedavi altında KABUL EDİLEBİLİR açlık kontrolü. Asıl gösterge HbA1c ile teyit edilmeli.")
    pdf.result_row("İnsülin (Açlık)", "4.28", "µU/mL", "2.6 – 24.9", "normal", "—",
                   "Metformin/DPP-4i tedavisi altında düşük-normal — beta hücre aşırı çalışması yok.")
    pdf.result_row("HOMA-IR", "1.18", "—", "< 2.5", "normal", "—",
                   "Tedavi (metformin = insülin duyarlılaştırıcı) altında düşük; çıplak insülin direncini yansıtmaz. TG/HDL 5.0 rezidüel metabolik riski gösterir.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – Glukoz/İnsülin (TEDAVİLİ DİYABET)",
        ["Hasta bilinen Tip 2 diyabetik; Galvus Met (vildagliptin+metformin) + Jardiance (SGLT2-i) kullanıyor.",
         "Açlık glukozu 112 tedavi altında makul; HOMA-IR 1.18 düşük (metformin etkisi) — bu yüzden 'IFG/prediyabet'",
         "olarak değil, TEDAVİLİ diyabet olarak yorumlanmalı. Gerçek glisemik yük için HbA1c (hedef bireysel, genelde",
         "< %7) bakılmalı. İdrardaki ++++ glukozüri Jardiance'a bağlıdır (aşağıda) — kan şekeri yüksekliğini yansıtmaz."],
        bg=C_YELLOW_BG)

    pdf.sub_title("1.2  Lipid Profili  (STATİNE RAĞMEN HEDEFTE DEĞİL)")
    pdf.table_header(cols, widths)
    pdf.result_row("Total Kolesterol", "209.1", "mg/dL", "50 – 200", "high", "—",
                   "Alipza (statin) altında olmasına rağmen referans üstü. Total Kol/HDL = 209/40 = 5.2 (hedef < 3.5).")
    pdf.result_row("LDL Kolesterol", "144.8", "mg/dL", "< 100", "high", "—",
                   "Statine RAĞMEN referans üstü. DİYABETTE LDL hedefi < 70 mg/dL (çok yüksek riskte < 55) → mevcut LDL hedefin ~2 katı; statin doz artışı/ezetimib eklenmesi veya uyum hekimle değerlendirilmeli.")
    pdf.result_row("HDL Kolesterol", "40.2", "mg/dL", "> 60", "low", "—",
                   "DÜŞÜK — kadın için koruyucu eşiğin (> 60) belirgin altında (statinler HDL'yi az etkiler). Egzersiz + omega-3.")
    pdf.result_row("Trigliserid", "203.3", "mg/dL", "< 200", "high", "—",
                   "Referans üstü (statinler TG'de zayıf etkili). TG/HDL = 203/40 = 5.0 → rezidüel risk + sdLDL baskınlığı; omega-3/yaşam tarzı, gerekirse hekim kararıyla fibrat.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – Lipid (STATİN YANITI YETERSİZ)",
        ["Hasta Alipza (pitavastatin) kullanmasına rağmen LDL 144.8, TG 203, HDL 40 ve Total Kol/HDL 5.2 → hedeflerin",
         "uzağında. Diyabetik hasta YÜKSEK/ÇOK YÜKSEK kardiyovasküler risk grubundadır; bu grupta LDL hedefi < 70 (hatta",
         "< 55) olduğundan mevcut tablo yetersiz yanıt/uyum sorununu düşündürür → statin doz/etkinlik ve ilaç uyumu hekimle",
         "gözden geçirilmeli. TG yüksekliği ve düşük HDL için rafine karbonhidrat/şeker kısıtı, egzersiz ve omega-3 destekleyici.",
         "Not: glisemik kontrol (diyabet) düzeldikçe TG ve HDL de iyileşir — lipid ve glukoz birlikte yönetilmeli."],
        bg=C_RED_BG, title_color=C_RED)

    pdf.sub_title("1.3  Karaciğer Enzimleri ve Protein")
    pdf.table_header(cols, widths)
    pdf.result_row("AST", "22.5", "IU/L", "< 32", "normal", "—",
                   "Fonksiyonel optimal (< 25) içinde — karaciğer hücre sağlığı iyi; statin (Alipza) hepatik toleransı iyi.")
    pdf.result_row("ALT", "20.8", "IU/L", "< 33", "normal", "—", "Optimal (kadın < 20'ye yakın) — statine rağmen transaminazlar normal, NAFLD bulgusu belirgin değil.")
    pdf.result_row("ALP", "115", "U/L", "35 – 105", "high", "—",
                   "Referans ÜSTÜ. Kemik (D vit. yetersizliği), safra yolu veya postmenopozal kemik döngüsü kaynaklı olabilir; GGT normal olduğundan kolestaz lehine değil.")
    pdf.result_row("GGT", "20", "IU/L", "< 40", "normal", "—", "Optimal (< 25) — oksidatif/detoks yükü düşük.")
    pdf.result_row("Total Bilirubin", "0.35", "mg/dL", "0.2 – 1.2", "warn", "—",
                   "Lab normal; fonksiyonel optimalin (0.5–1.0) altında — hafif düşük antioksidan (bilirubin) rezervi.")
    pdf.result_row("Direkt Bilirubin", "0.12", "mg/dL", "< 0.3", "normal", "—")
    pdf.result_row("Albümin", "4.84", "gr/dL", "3.5 – 5.2", "normal", "—", "Üst bantta — protein sentezi ve beslenme durumu iyi.")
    pdf.result_row("Total Protein", "7.5", "g/dL", "6.4 – 8.3", "normal", "—")
    pdf.result_row("LDH", "227", "U/L", "< 250", "normal", "—",
                   "Lab normal; numune HEMOLİZLİ (26↑) olduğundan hafif yalancı yükseklik olabilir.")
    pdf.ln(2)
    pdf.callout_box("Not – Numune Kalitesi (Hemoliz)",
        ["Hemoliz indeksi 26 (ref 0–15) YÜKSEK → numune kısmen hemolizli. Potasyum (4.45), LDH ve bazı enzimler",
         "yalancı yüksek ölçülebilir. Sınırda/yüksek değerler şüpheli ise hemolizsiz numune ile tekrar önerilir."],
        bg=(240, 248, 255))

    pdf.sub_title("1.4  Böbrek Fonksiyon Testleri")
    pdf.table_header(cols, widths)
    pdf.result_row("Kreatinin", "0.65", "mg/dL", "0.5 – 0.9", "normal", "—",
                   "Fonksiyonel optimal (kadın 0.7–1.0) alt sınırına yakın — düşük kas kütlesi ile ilişkili olabilir.")
    pdf.result_row("Üre", "32.2", "mg/dL", "17 – 49", "normal", "—", "Normal aralıkta.")
    pdf.result_row("Ürik Asit", "4.4", "mg/dL", "2.4 – 5.7", "normal", "—", "Fonksiyonel optimal (kadın 3.5–5.5) içinde.")
    pdf.ln(2)

    pdf.sub_title("1.5  Elektrolit ve Mineraller")
    pdf.table_header(cols, widths)
    pdf.result_row("Sodyum (Na)", "138", "mEq/L", "136 – 145", "normal", "—")
    pdf.result_row("Potasyum (K)", "4.45", "mEq/L", "3.5 – 5.1", "normal", "—",
                   "Optimal; ancak numune hemolizli olduğundan gerçek değer biraz daha düşük olabilir.")
    pdf.result_row("Klor (Cl)", "98", "mEq/L", "98 – 107", "normal", "—", "Alt sınırda.")
    pdf.result_row("Kalsiyum (Ca)", "9.76", "mg/dL", "8.4 – 10.2", "normal", "—", "Fonksiyonel optimal (9.2–10.0) içinde.")
    pdf.result_row("Fosfor", "3.83", "mg/dL", "2.5 – 4.5", "normal", "—")
    pdf.result_row("Magnezyum", "2.4", "mg/dL", "1.6 – 2.6", "normal", "—",
                   "Fonksiyonel optimal (2.0–2.5) üst bandında (serum Mg hücre içini tam yansıtmaz).")
    pdf.result_row("Parathormon (PTH)", "40.8", "pg/mL", "15 – 65", "normal", "—",
                   "Normal — kalsiyum-D vitamini-PTH aksı şu an dengeli (D vit. düşüklüğüne sekonder belirgin yükselme yok).")
    pdf.ln(2)

    # ── SAYFA 3 – DEMİR + VİTAMİN + HORMON ──
    pdf.add_page()
    pdf.section_title("2. DEMİR · VİTAMİN · HORMON PANELİ")

    pdf.sub_title("2.1  Demir Metabolizması  (ÖNCELİKLİ — LATENT EKSİKLİK)")
    pdf.table_header(cols, widths)
    pdf.result_row("Demir (serum)", "65.4", "µg/dL", "33 – 193", "warn", "—",
                   "Lab normal ama fonksiyonel optimalin (80–120) altında.")
    pdf.result_row("Ferritin", "23.4", "µg/L", "15 – 150", "warn", "—",
                   "Lab normal ama < 30 → DEPO DEMİRİ TÜKENMESİ. Fonksiyonel hedef kadın 50–100. Yorgunluk, saç dökülmesi, tiroid T4→T3 dönüşümü etkilenir.")
    pdf.result_row("TDBK (Total)", "432", "µg/dL", "225 – 425", "high", "—",
                   "Referans ÜSTÜ — demir eksikliğinde transferrin artışı (TDBK yükselir) tipiktir, depo tükenmesini destekler.")
    pdf.result_row("UIBC (Demir Bağ. Kap.)", "366.9", "µg/dL", "—", "normal", "—",
                   "Doymamış demir bağlama kapasitesi (66 + 367 ≈ 432 TDBK ile uyumlu).")
    pdf.result_row("Transferrin Sat. (hesaplanan)", "%15", "—", "%20 – 45", "low", "—",
                   "65.4/432 = %15 → DÜŞÜK (hedef %25–35). Düşük ferritin + yüksek TDBK ile birlikte demir eksikliğini doğrular.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – Demir (LATENT/ÖRTÜK DEMİR EKSİKLİĞİ)",
        ["Ferritin 23.4 (< 30) + TDBK 432 (yüksek) + transferrin satürasyonu %15 (düşük) + serum demir 65 (düşük-normal)",
         "→ DEMİR DEPOLARI TÜKENMİŞ. Hemoglobin (13.8) henüz normal olduğundan aşikar anemi yok, ancak hematoloji",
         "indeksleri zaten kaymaya başlamış (MCH 25.2↓, MCHC 31.4↓, RDW 15.2↑ — hipokrom mikrositer eğilim).",
         "Aktif İYE varlığında ferritin akut faz reaktanı olarak YALANCI YÜKSELEBİLİR; yani gerçek depo daha da düşük",
         "olabilir. Demir kaybı kaynağı (menometroraji / GİS) sorgulanmalı; oral demir + C vitamini değerlendirilmeli."],
        bg=C_RED_BG, title_color=C_RED)

    pdf.sub_title("2.2  Vitamin Durumu")
    pdf.table_header(cols, widths)
    pdf.result_row("25-OH Vitamin D (Total)", "32.8", "µg/L", ">= 30", "warn", "—",
                   "Lab 'yeterli' ama fonksiyonel optimalin (50–80) altında. ALP yüksekliği ve kemik sağlığı için 50+ hedeflenmeli.")
    pdf.result_row("Vitamin B12", "297", "pg/mL", "180 – 900", "warn", "—",
                   "Lab normal; fonksiyonel optimalin (400–700) altında. METFORMİN (Galvus Met) B12 emilimini azaltır → bu hastada düşüklük büyük olasılıkla ilaca bağlı; rutin takip + takviye önerilir, istenirse MMA/homosistein.")
    pdf.result_row("Folik Asit", "15.2", "ng/mL", "4.6 – 34.8", "normal", "—",
                   "Fonksiyonel optimal (10–25) içinde — folat durumu iyi.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – Vitamin (METFORMİN–B12 İLİŞKİSİ)",
        ["B12 297 fonksiyonel banda göre düşük. Uzun süreli METFORMİN kullanımı B12 emilimini bozar ve diyabetiklerde",
         "B12 eksikliği sıktır; bu hastada düşüklüğün en olası nedeni budur. Periyodik B12 takibi ve takviye önerilir",
         "(demir eksikliği ile birlikte yorgunluk/kognitif yavaşlamaya katkı yapabilir; nöropati açısından da önemli).",
         "D vitamini 32.8 'yeterli' ama optimal değil; postmenopozal kemik (ALP↑) ve bağışıklık (tekrarlayan İYE) için",
         "50–80 µg/L hedeflenmeli (K2 + magnezyum kofaktörleriyle). Folat (15.2) iyi."],
        bg=C_YELLOW_BG)

    pdf.sub_title("2.3  Tiroid Paneli  (LEVOTİRON / T4 REPLASMANI ALTINDA)")
    pdf.table_header(cols, widths)
    pdf.result_row("TSH", "0.909", "µIU/mL", "0.27 – 4.2", "normal", "—",
                   "Levotiron (T4) altında TSH 0.909 → replasman yeterli, baskılanmaya yakın düşük-normal. Doz açısından TSH iyi yerde (genelde 0.5–2 hedeflenir).")
    pdf.result_row("Serbest T3 (fT3)", "2.45", "pg/mL", "2 – 4.4", "warn", "—",
                   "Fonksiyonel optimalin (3–4) belirgin altında. T4 replasmanı altında fT4 üst-normal ama fT3 düşük → KLASİK T4→T3 DÖNÜŞÜM SORUNU; demir eksikliği (ferritin 23) ve düşük D bunu kötüleştirir.")
    pdf.result_row("Serbest T4 (fT4)", "1.54", "ng/dL", "0.82 – 1.7", "normal", "—",
                   "Levotiron etkisiyle üst bantta (1.1–1.5'in üst sınırı) — eksojen T4 yeterli, sorun T4'ün T3'e dönüşümünde.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – Tiroid (T4 MONOTERAPİSİNDE DÖNÜŞÜM SORUNU)",
        ["Hasta Levotiron (levotiroksin = sadece T4) kullanıyor. TSH (0.909) ve fT4 (1.54) replasmanın yeterli olduğunu",
         "gösteriyor; ANCAK fT3 (2.45) düşük → vücut T4'ü aktif T3'e yeterince çeviremiyor (T4 monoterapisinde sık görülür).",
         "Demir eksikliği (ferritin 23.4), düşük D vitamini ve aktif enfeksiyon T4→T3 dönüşümünü (deiyodinaz) baskılar.",
         "Bu nedenle hasta 'TSH normal' olmasına rağmen yorgunluk/üşüme/kabızlık gibi hipotiroidi semptomları yaşayabilir.",
         "Öncelik: DEMİR + D + selenyum optimizasyonu; semptom sürerse hekimle kombinasyon (T3 içeren) tedavi tartışılmalı.",
         "Enfeksiyon ve demir düzeldikten sonra fT3 ile panel TEKRARI; istenirse Anti-TPO (Hashimoto zemini) bakılabilir."],
        bg=C_YELLOW_BG)

    pdf.sub_title("2.4  İnflamasyon")
    pdf.table_header(cols, widths)
    pdf.result_row("CRP", "2.94", "mg/L", "< 5", "warn", "—",
                   "Lab normal ama fonksiyonel hedefin (< 1.0) üstünde — aktif İYE ile uyumlu hafif sistemik inflamasyon. Enfeksiyon sonrası tekrar.")
    pdf.ln(2)

    # ── SAYFA 4 – İDRAR + HEMATOLOJİ ──
    pdf.add_page()
    pdf.section_title("3. TAM İDRAR TETKİKİ  (AKTİF ENFEKSİYON)", color=(60, 90, 60))

    pdf.sub_title("3.1  Mikroskopi ve Strip Analizi")
    pdf.table_header(cols, widths)
    pdf.result_row("Lökosit (strip)", "Pozitif (+++)", "", "Negatif", "high", "—",
                   "POZİTİF (+++) → güçlü lökosit esteraz; piyüri/idrar yolu enfeksiyonu lehine.")
    pdf.result_row("Nitrit", "Pozitif (1+)", "", "Negatif", "high", "—",
                   "POZİTİF → idrarda bakteri (genelde Gram-negatif) varlığını gösterir. İYE için spesifik bulgu.")
    pdf.result_row("Sediment", "27 lökosit, bol bakteri", "/saha", "—", "high", "—",
                   "27 lökosit (piyüri) + BOL BAKTERİ + 9 yassı epitel → aktif İYE. İdrar kültürü + antibiyogram gerekir (hekim).")
    pdf.result_row("Glukoz (strip)", "Pozitif (++++)", "", "Negatif", "warn", "—",
                   "GLUKOZÜRİ → JARDIANCE'ın (SGLT2-i) BEKLENEN etkisi (idrarla şeker atılımı ilacın mekanizması). Kan glukozu 112 ile orantısız görünmesi normaldir; patolojik renal glukozüri DEĞİL, kan şekeri yüksekliğini de yansıtmaz.")
    pdf.result_row("Dansite", "1.030", "", "1.010 – 1.025", "high", "—",
                   "Hafif yüksek — konsantre idrar; glukozüri ve sıvı durumuyla ilişkili olabilir.")
    pdf.result_row("Eritrosit (mikroskopi)", "2", "/saha", "—", "normal", "—",
                   "Strip eritrosit NEGATİF; mikroskopide 2 → anlamlı hematüri yok.")
    pdf.result_row("Protein", "Negatif", "", "Negatif", "normal", "—", "Glukozüriye rağmen proteinüri yok — diyabetik nefropati lehine bulgu yok (yine de spot oran izlenebilir).")
    pdf.result_row("Keton", "Negatif", "", "Negatif", "normal", "—")
    pdf.result_row("Bilirubin / Ürobilinojen", "Neg / Normal", "", "Neg / Normal", "normal", "—")
    pdf.result_row("pH", "6", "", "4.5 – 8.0", "normal", "—")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – İdrar (SGLT2-i ZEMİNİNDE İYE)",
        ["Nitrit (+) + lökosit esteraz (+++) + sedimentte 27 lökosit + BOL BAKTERİ → AKTİF İDRAR YOLU ENFEKSİYONU.",
         "İdrar kültürü + antibiyogram ve hekim tarafından tedavi gereklidir (bu fonksiyonel rapor tedavi yerine geçmez).",
         "Glukozüri (++++) ise JARDIANCE'a (SGLT2-i) bağlı BEKLENEN bulgudur — patoloji değil. ANCAK SGLT2-i idrardaki",
         "şekerle bakteri üremesini kolaylaştırır ve İYE/genital enfeksiyon riskini artırır; yani enfeksiyon ile ilaç",
         "BAĞLANTILIDIR. Tekrarlayan İYE durumunda Jardiance'ın risk/yararı, hijyen, glisemik kontrol, D vitamini ve demir",
         "(bağışıklık) bütüncül olarak hekimle ele alınmalı; gerektiğinde ilaç gözden geçirilmelidir."],
        bg=C_RED_BG, title_color=C_RED)

    pdf.section_title("4. HEMATOLOJİ (TAM KAN SAYIMI)", color=(80, 30, 100))

    pdf.sub_title("4.1  Eritrosit Serisi  (DEMİR EKSİKLİĞİ İZLERİ)")
    pdf.table_header(cols, widths)
    pdf.result_row("Eritrosit (RBC)", "5.47", "10^6/µL", "4.2 – 5.4", "high", "—",
                   "Hafif referans üstü. Düşük MCV/MCH ile birlikte → demir eksikliğinde görülen mikrositik eritrositoz eğilimi.")
    pdf.result_row("Hemoglobin (HGB)", "13.8", "g/dL", "12 – 16", "normal", "—",
                   "Normal — aşikar anemi YOK; ancak demir depoları tükendiğinden zamanla düşebilir (izlem).")
    pdf.result_row("Hematokrit (HCT)", "43.9", "%", "36 – 48", "normal", "—")
    pdf.result_row("MCV", "80.3", "fL", "80 – 99", "warn", "—",
                   "Alt sınırda (fonksiyonel 85–92'nin altında) → demir eksikliği erken bulgusu.")
    pdf.result_row("MCH", "25.2", "pg", "27.2 – 33.5", "low", "—",
                   "Referans ALTI — hipokromi; demir eksikliğinin en erken hematolojik göstergelerinden.")
    pdf.result_row("MCHC", "31.4", "g/dL", "32 – 36", "low", "—",
                   "Referans ALTI — hipokromi; MCH ile birlikte demir eksikliğini destekler.")
    pdf.result_row("RDW", "15.2", "%", "12 – 15", "high", "—",
                   "Referans ÜSTÜ — anizositoz. Düşük MCH/MCHC ile birlikte demir eksikliği paterninin parçası.")
    pdf.result_row("RDW-SD", "44.1", "fL", "—", "normal", "—")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Not – Eritrosit (HGB normal ama indeksler kaymış)",
        ["Hemoglobin (13.8) ve hematokrit (43.9) normal sınırlarda, dolayısıyla AŞİKAR ANEMİ YOK.",
         "Ancak MCH (25.2↓), MCHC (31.4↓), MCV (80.3, alt sınır) ve RDW (15.2↑) klasik DEMİR EKSİKLİĞİ izlerini taşıyor;",
         "düşük ferritin (23.4) ve yüksek TDBK (432) ile tam uyumlu → latent demir eksikliği anemiye dönmeden müdahale fırsatı.",
         "Demir replasmanı + kayıp kaynağının (menometroraji/GİS) araştırılması ile aşikar anemi önlenebilir."],
        bg=C_YELLOW_BG)

    pdf.sub_title("4.2  Lökosit ve Trombosit Serisi")
    pdf.table_header(cols, widths)
    pdf.result_row("Lökosit (WBC)", "8.64", "10^3/µL", "4.3 – 10.3", "normal", "—",
                   "Fonksiyonel üst bantta (optimal 5–7.5) — aktif İYE ile uyumlu hafif yükselme eğilimi.")
    pdf.result_row("Nötrofil # / %", "3.80 / 44.0", "", "2.1–6.1 / 41–73", "normal", "—")
    pdf.result_row("Lenfosit # / %", "3.86 / 44.7", "", "1.3–3.5 / 19.4–44.9", "high", "—",
                   "Lenfosit sayısı hafif referans üstü; NLR = 3.80/3.86 = 0.98 → düşük (inflamasyon yerine viral/relatif lenfositoz paterni).")
    pdf.result_row("Monosit # / %", "0.71 / 8.2", "", "0.3–0.9 / 5.1–10.9", "normal", "—")
    pdf.result_row("Eozinofil # / %", "0.19 / 2.2", "", "0–0.5 / 0.9–6", "normal", "—")
    pdf.result_row("Bazofil # / %", "0.08 / 0.9", "", "0–0.2 / 0.3–1.5", "normal", "—")
    pdf.result_row("Trombosit (PLT)", "401", "10^3/µL", "156 – 373", "high", "—",
                   "Hafif referans üstü — demir eksikliği ve/veya aktif enfeksiyona REAKTİF trombositoz tipik; demir düzelince geriler.")
    pdf.result_row("MPV", "10.1", "fL", "6.9 – 10.8", "normal", "—")
    pdf.result_row("PDW / PCT", "12.3 / 0.41", "", "—", "normal", "—")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Not – Lökosit / Trombosit",
        ["WBC üst-normal ve PLT hafif yüksek (401): aktif İYE + demir eksikliğine reaktif tablo ile uyumlu.",
         "NLR ~1.0 düşük olduğundan bakteriyel ağır inflamasyondan çok lokalize İYE + relatif lenfositoz lehine.",
         "Enfeksiyon tedavisi ve demir replasmanı sonrası hemogram TEKRARI ile trombositoz ve WBC normalleşmesi izlenmeli."],
        bg=(240, 248, 255))

    # ── SAYFA 5 – GENEL DEĞERLENDİRME ──
    pdf.add_page()
    pdf.section_title("5. GENEL DEĞERLENDİRME VE ÖNCELİKLİ EYLEM PLANI", color=C_DARK_BLUE)

    pdf.sub_title("5.1  Güçlü / Optimal Değerler")
    strengths = [
        "Diyabet kontrolü tedaviyle makul: açlık glukozu 112, HOMA-IR 1.18 (Galvus Met + Jardiance etkili)",
        "Karaciğer enzimleri optimal (AST 22.5, ALT 20.8, GGT 20) — statine rağmen hepatik tolerans iyi, NAFLD yok",
        "Böbrek fonksiyonu iyi (kreatinin 0.65, üre 32.2); idrarda proteinüri yok → diyabetik nefropati bulgusu yok",
        "Tiroid replasmanı yeterli düzeyde: TSH 0.909 ve fT4 1.54 hedefte (sorun sadece T3 dönüşümünde)",
        "Albümin üst bantta (4.84); elektrolit-mineral dengesi normal (Na, K, Ca, Mg, fosfor); PTH normal",
        "Folat (15.2) ve ürik asit (4.4) fonksiyonel optimal içinde",
    ]
    for item in strengths:
        pdf.set_x(18)
        pdf.set_font("Arial", "", 8.5)
        pdf.set_text_color(*C_GREEN)
        pdf.cell(5, 5.5, "(+)")
        pdf.set_text_color(*C_TEXT)
        pdf.multi_cell(0, 5.5, item)
    pdf.ln(2)

    pdf.sub_title("5.2  Dikkat Gerektiren Alanlar (öncelik sırasıyla)")
    concerns = [
        ("Aktif idrar yolu enfeksiyonu (nitrit+, lökosit+++, bol bakteri)", "EN YÜKSEK öncelik; idrar kültürü + hekim tedavisi (SGLT2-i zemininde)"),
        ("Dislipidemi STATİNE (Alipza) RAĞMEN hedefte değil", "LDL 145 (diyabette hedef <70) → statin doz/uyum + ezetimib hekimle"),
        ("Latent demir eksikliği (ferritin 23↓, TDBK 432↑, sat %15↓)", "Demir replasmanı + kayıp kaynağı (menometroraji/GİS) araştır"),
        ("Düşük fT3 (2.45) — Levotiron/T4 dönüşüm sorunu", "Demir/D/selenyum optimize et; semptom sürerse kombinasyon tedavi"),
        ("B12 297↓ — büyük olasılıkla METFORMİN'e bağlı", "B12 takibi + takviye (diyabetiklerde rutin); istenirse MMA"),
        ("Tekrarlayan İYE riski (Jardiance/SGLT2-i)", "Glisemik kontrol + hijyen; tekrarlarsa ilaç risk/yararı gözden geçir"),
        ("D vitamini 32.8 (fonksiyonel düşük)", "Replasman; D hedef 50–80 (kemik/bağışıklık/tiroid)"),
        ("ALP 115↑ (GGT normal)", "Kemik kaynaklı olası (D vit. + postmenopoz); izlem"),
    ]
    for title, detail in concerns:
        pdf.set_x(18)
        pdf.set_font("Arial", "B", 8.5)
        pdf.set_text_color(*C_ORANGE)
        pdf.cell(5, 5.5, "(!)")
        pdf.set_font("Arial", "B", 7.4)
        pdf.cell(86, 5.5, title)
        pdf.set_font("Arial", "", 7.4)
        pdf.set_text_color(*C_TEXT)
        pdf.multi_cell(0, 5.5, detail)

    pdf.section_title("5.3  Bütüncül Patern Analizi", color=C_DARK_BLUE)
    patterns = [
        ("SGLT2-i (Jardiance) Zemininde Aktif İYE + Beklenen Glukozüri (ANA PATERN)",
         "Nitrit (+), lökosit esteraz (+++), 27 lökosit ve bol bakteri net bir AKTİF idrar yolu enfeksiyonu gösteriyor.\n"
         "    İdrardaki ++++ glukozüri ise Jardiance'ın (SGLT2-i) mekanizmasıdır — patolojik değil; kan şekeri 112 ile\n"
         "    'orantısız' görünmesi normaldir. SGLT2-i idrar şekeriyle bakteri üremesini kolaylaştırıp İYE riskini artırdığından\n"
         "    enfeksiyon ile ilaç BAĞLANTILIDIR. Öneri: idrar kültürü + hekim tedavisi; tekrarlayan İYE'de Jardiance'ın\n"
         "    risk/yararı, glisemik kontrol ve hijyen birlikte değerlendirilmeli (gerekirse ilaç gözden geçirilir)."),
        ("Statine (Alipza) Rağmen Hedefte Olmayan Dislipidemi — Diyabetik Risk",
         "LDL 144.8↑ + TG 203↑ + HDL 40↓ + TG/HDL 5.0 + Total Kol/HDL 5.2; hasta Alipza (pitavastatin) kullanıyor.\n"
         "    Diyabetik hasta YÜKSEK/ÇOK YÜKSEK kardiyovasküler risk grubundadır → LDL hedefi < 70 (hatta < 55). Mevcut\n"
         "    LDL hedefin ~2 katı olduğundan statin YANITI YETERSİZ ya da UYUM sorunu düşünülmeli → doz artışı/ezetimib\n"
         "    hekimle değerlendirilmeli. Glisemik kontrol iyileştikçe TG/HDL de düzelir; lipid ve glukoz birlikte yönetilmeli.\n"
         "    Yaşam tarzı (rafine karbonhidrat kısıtı, egzersiz, omega-3) ilaç tedavisini destekler ama tek başına yetmez."),
        ("Levotiron (T4) Monoterapisinde T4→T3 Dönüşüm Sorunu",
         "TSH (0.909) ve fT4 (1.54) Levotiron replasmanının yeterli olduğunu gösteriyor; ANCAK fT3 (2.45) düşük →\n"
         "    vücut eksojen T4'ü aktif T3'e yeterince çeviremiyor (T4 monoterapisinde sık). Demir eksikliği (ferritin 23),\n"
         "    düşük D vitamini ve aktif enfeksiyon deiyodinaz enzimini baskılayarak dönüşümü kötüleştirir. Hasta 'TSH normal'\n"
         "    olsa da hipotiroidi semptomları (yorgunluk, üşüme, kabızlık, saç dökülmesi) yaşayabilir. Öncelik demir+D+selenyum\n"
         "    optimizasyonu; semptom sürerse hekimle T3 içeren kombinasyon tartışılmalı. Demir düzelince fT3 ile panel tekrarı."),
        ("Latent (Aneminin Eşiğinde) Demir Eksikliği — Tiroidi de Etkiliyor",
         "Ferritin 23.4 (< 30, depo tükenmesi) + TDBK 432↑ + transferrin sat. %15↓ + serum demir 65↓; hematolojik\n"
         "    yansıması MCH 25.2↓ / MCHC 31.4↓ / MCV 80.3 (alt) / RDW 15.2↑. HGB (13.8) henüz normal → aşikar anemi öncesi.\n"
         "    Reaktif trombositoz (PLT 401) da uyumlu. Demir eksikliği aynı zamanda yukarıdaki T4→T3 dönüşümünü bozarak\n"
         "    Levotiron'un etkinliğini düşürür — yani demir düzeltmek tiroidi de iyileştirir. NOT: aktif enfeksiyonda ferritin\n"
         "    yalancı yükselebilir, gerçek depo daha düşük olabilir. Kayıp kaynağı (adet/GİS) araştırılmalı; oral demir + C vit."),
    ]
    for pt_title, pt_text in patterns:
        pdf._ensure(24)
        pdf.set_font("Arial", "B", 9)
        pdf.set_text_color(*C_DARK_BLUE)
        pdf.cell(0, 6, f">>  {pt_title}", ln=True)
        pdf.set_font("Arial", "", 8.3)
        pdf.set_text_color(*C_TEXT)
        pdf.set_x(22)
        pdf.multi_cell(0, 5, pt_text)
        pdf.ln(1)

    pdf.section_title("5.4  ÖNCELİKLİ EYLEM PLANI", color=(80, 0, 80))
    pdf.set_font("Arial", "B", 9)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 6, "ACİL / KISA VADE (1-2 hafta)", ln=True)
    urgent = [
        "İYE: idrar kültürü + antibiyogram ve HEKİM tarafından tedavi (bu rapor tedavi yerine geçmez)",
        "Lipid: Alipza (statin) altında LDL 145 → diyabetik hedef <70; hekimle doz artışı/ezetimib + ilaç uyumu",
        "HbA1c: gerçek glisemik kontrol için (açlık glukozu 112 + ++++ glukozüri Jardiance etkisi, kan şekerini yansıtmaz)",
        "Bol sıvı + idrar/genital hijyen; Jardiance'a bağlı tekrarlayan İYE'de hekimle ilaç risk/yararını gözden geçir",
        "Demir: ferritin 23 + düşük indeksler → hekimle oral demir replasmanı; kayıp kaynağı (adet/GİS) sorgula",
    ]
    for u in urgent:
        pdf.set_x(20); pdf.set_font("Arial", "", 8.3); pdf.set_text_color(*C_RED)
        pdf.cell(5, 5.5, "→"); pdf.set_text_color(*C_TEXT); pdf.multi_cell(0, 5.5, u)
    pdf.ln(2)
    pdf.set_font("Arial", "B", 9); pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 6, "ORTA VADE (1-3 ay)", ln=True)
    medium = [
        "Tiroid: T4→T3 dönüşümünü destekle (demir + D + selenyum); fT3 düşük + semptom varsa hekimle T3 kombinasyonu tartış",
        "B12: metformine (Galvus Met) bağlı düşüklük → B12 takviyesi + periyodik takip (diyabetiklerde rutin önerilir)",
        "Lipid yaşam tarzı: rafine karbonhidrat/şeker kısıtı, egzersiz, omega-3 (TG için) — statin tedavisini destekler",
        "D vitamini replasmanı (K2 + magnezyum ile) hedef 50–80 µg/L; demir replasmanı + 8–12 hafta sonra ferritin/hemogram",
        "İYE ve demir düzeldikten sonra fT3 dahil tiroid paneli TEKRARI; numune hemolizliydi → şüpheli K/LDH için tekrar",
    ]
    for m in medium:
        pdf.set_x(20); pdf.set_font("Arial", "", 8.3); pdf.set_text_color(*C_ORANGE)
        pdf.cell(5, 5.5, "→"); pdf.set_text_color(*C_TEXT); pdf.multi_cell(0, 5.5, m)
    pdf.ln(2)
    pdf.set_font("Arial", "B", 9); pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 6, "UZUN VADE (3-6 ay)", ln=True)
    long_term = [
        "Demir hedefi: ferritin 50–100, transferrin sat. %25–35, MCH/MCHC normalizasyonu, RDW < 14 (hemogram tekrarı)",
        "Diyabetik lipid hedefi: LDL < 70, TG < 150, HDL > 50; HbA1c hedefi hekimle bireysel (genelde < %7)",
        "Tiroid: fT3'ün üst yarıya taşınması (demir/D/selenyum + gerekiyorsa kombinasyon); D 50–80 ve B12 > 400 korunması",
    ]
    for lt in long_term:
        pdf.set_x(20); pdf.set_font("Arial", "", 8.3); pdf.set_text_color(*C_GREEN)
        pdf.cell(5, 5.5, "→"); pdf.set_text_color(*C_TEXT); pdf.multi_cell(0, 5.5, lt)

    pdf.section_title("5.5  TAKVİYE / BESLENME ÖNERİLERİ ÖZET (kök-neden odaklı)", color=(50, 70, 100))
    supps = [
        ("Demir (oral)", "Hekim onayıyla + C vitamini, aç karnına", "Ferritin 50–100; anemiye dönmeyi önle"),
        ("C Vitamini", "Demir ile birlikte / sebze-meyve", "Demir emilimini artırma"),
        ("D3 Vitamini", "Hekim önerisiyle replasman + güneş", "Hedef 50–80; kemik, bağışıklık (İYE), tiroid dönüşümü"),
        ("Vitamin K2", "D vitamini ile birlikte", "Kalsiyumu kemiğe yönlendirme (damar değil)"),
        ("Magnezyum", "Yeşil yaprak, kuruyemiş, tohum", "D kofaktörü, glukoz metabolizması, kas"),
        ("B12", "Hayvansal protein (et, yumurta, balık)", "Fonksiyonel banda çıkarma (> 400)"),
        ("Omega-3 (EPA+DHA)", "Yağlı balık / balık yağı", "TG düşürme, HDL, kardiyo-koruma, inflamasyon"),
        ("Selenyum", "Brezilya cevizi, deniz ürünü", "Tiroid T4→T3 dönüşümü (Levotiron etkinliği)"),
        ("CoQ10 (Koenzim Q10)", "Statin (Alipza) kullananlarda", "Statinin tükettiği CoQ10; kas/enerji desteği"),
        ("Lifli / düşük glisemik beslenme", "Tam tahıl, baklagil, sebze", "Glisemik kontrol, TG, İYE zeminini azaltma"),
    ]
    pdf._ensure(6 + len(supps) * 5.5 + 4)
    pdf.set_fill_color(*C_LIGHT_BLUE)
    pdf.set_font("Arial", "B", 8); pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(48, 6, " Takviye/Müdahale", fill=True)
    pdf.cell(70, 6, " Kaynak / Yaklaşım", fill=True)
    pdf.cell(60, 6, " Hedef", fill=True)
    pdf.ln()
    for i, (name, dose, target) in enumerate(supps):
        bg = C_GRAY_BG if i % 2 == 0 else C_WHITE
        pdf.set_fill_color(*bg)
        pdf.set_font("Arial", "B", 8); pdf.set_text_color(*C_DARK_BLUE)
        pdf.cell(48, 5.5, f" {name}", fill=True)
        pdf.set_font("Arial", "", 7.2); pdf.set_text_color(*C_TEXT)
        pdf.cell(70, 5.5, f" {dose}", fill=True)
        pdf.cell(60, 5.5, f" {target}", fill=True)
        pdf.ln()

    pdf.ln(5)
    pdf.set_fill_color(240, 240, 255)
    pdf.set_font("Arial", "B", 8); pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 6, "  ÖNEMLİ NOT", fill=True, ln=True)
    pdf.set_font("Arial", "", 8); pdf.set_text_color(*C_TEXT)
    pdf.multi_cell(0, 5,
        "  Bu rapor hastanın kullandığı ilaçlar (Galvus Met, Levotiron, Norvasc, Jardiance, Alipza) dikkate alınarak\n"
        "  hazırlanmıştır ve bilgi amaçlıdır. İLAÇ DOZU/DEĞİŞİKLİĞİ YALNIZCA HEKİM KARARIDIR; takviye veya diyet\n"
        "  müdahalesi de yetkili bir sağlık profesyoneli (hekim, eczacı, diyetisyen) onayı olmadan uygulanmamalıdır.\n"
        "  Aktif idrar yolu enfeksiyonu hekim gözetiminde önceliklidir (idrar kültürü). İdrardaki ++++ glukozüri\n"
        "  Jardiance'a (SGLT2-i) bağlı beklenen bir bulgudur, kan şekeri yüksekliğini yansıtmaz. Numune hemolizli\n"
        "  olduğundan bazı değerler (K, LDH) etkilenmiş olabilir. Önceki tahlil verisi bulunmadığından trend (iyileşme)\n"
        "  analizi yapılmamıştır; kontrol testleriyle izlenmelidir.")

    pdf.output(OUTPUT)
    print(f"PDF oluşturuldu: {OUTPUT}")


if __name__ == "__main__":
    build_report()
