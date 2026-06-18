#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Hasta: GÜVEN TERCAN — Numune: 05.05.2026 (e-Nabız)
# Fonksiyonel Laboratuvar Analiz Raporu (önceki veri yok → trend analizi yapılmadı)

from fpdf import FPDF

FONT_PATH    = "/Library/Fonts/Arial Unicode.ttf"
FONT_BOLD    = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
FONT_REGULAR = "/System/Library/Fonts/Supplemental/Arial.ttf"
OUTPUT = "/Users/tugbakiymaz/Desktop/Literatur/HASTA ANALİZ RAPORLARI/GuvenTercan_Lab_Raporu_05052026.pdf"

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
        self.cell(0, 5, "Nevriye Tuğba Kıymaz | Fonksiyonel Lab Analiz Raporu | Güven Tercan · 05.05.2026", align="C")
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
    pdf.cell(0, 7, "Kaynak: e-Nabız / T.C. Sağlık Bakanlığı — Örnek Alım: 05.05.2026", ln=True)
    pdf.set_text_color(*C_TEXT)

    pdf.set_fill_color(*C_LIGHT_BLUE)
    pdf.rect(16, 60, 178, 44, "F")
    pdf.set_xy(20, 63)
    pdf.set_font("Arial", "B", 13)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 8, "Güven Tercan", ln=True)
    fields = [
        ("Doğum Tarihi / Yaş", "04.06.1997  ·  28 Yaşında"),
        ("Cinsiyet", "Erkek"),
        ("Numune Tarihi", "05.05.2026  ·  08:32"),
        ("Sağlık Tesisi", "Eskişehir Odunpazarı 117 Nolu Aile Hekimliği Birimi"),
        ("Rapor Tarihi", "13.06.2026"),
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
        ("(!) DİKKAT GEREKEN\n    (fonksiyonel)", "6", C_ORANGE, (255, 245, 225)),
        ("(^) YÜKSEK / REF\n    ÜSTÜ", "6", C_RED,    C_RED_BG),
        ("(v) DÜŞÜK / REF\n    ALTI", "2", C_RED,   C_RED_BG),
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
    pdf.rect(16, 150, 178, 24, "F")
    pdf.set_xy(19, 152)
    pdf.set_font("Arial", "B", 8)
    pdf.set_text_color(*C_RED)
    pdf.cell(0, 5, "ÖNE ÇIKAN BULGU", ln=True)
    pdf.set_x(19)
    pdf.set_font("Arial", "", 7.8)
    pdf.set_text_color(*C_TEXT)
    pdf.multi_cell(172, 4.3,
        "Baskın örüntü ATEROJENİK DİSLİPİDEMİ + erken insülin direnci eğilimi: kolesterol 229, LDL 153, "
        "trigliserit 201, HDL 36 (TG/HDL 5.6), HbA1c 5.40 (üst-optimal). Buna BAŞLANGIÇ KARACİĞER YAĞLANMASI "
        "eşlik ediyor (ALT 45↑, GGT 40, bilirubin 1.29↑). İkinci dikkat: yüksek serum demiri (166) ve yaklaşık "
        "%88 transferrin satürasyonu + yüksek Hgb/RBC → demir yüklenme/hemokromatoz ekartasyonu gerekli. "
        "Ayrıca düşük HbA2 (1.9) + düşük-normal MCV → olası alfa-talasemi taşıyıcılığı değerlendirilmeli.")

    pdf.set_xy(16, 178)
    pdf.set_fill_color(255, 248, 220)
    pdf.rect(16, 178, 178, 16, "F")
    pdf.set_xy(19, 180)
    pdf.set_font("Arial", "B", 8)
    pdf.set_text_color(*C_ORANGE)
    pdf.cell(0, 5, "YASAL UYARI", ln=True)
    pdf.set_x(19)
    pdf.set_font("Arial", "", 7.5)
    pdf.set_text_color(*C_TEXT)
    pdf.multi_cell(172, 4.5,
        "Bu rapor fonksiyonel tıp/metabolik tıp perspektifinden hazırlanmış bir bilgi dokümanıdır. "
        "Tıbbi teşhis, tedavi veya ilaç reçetesi niteliği taşımaz. Tüm kararlar için hekiminize danışınız.")

    pdf.set_xy(16, 198)
    pdf.set_font("Arial", "B", 9)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 6, "İÇİNDEKİLER", ln=True)
    contents = [
        "1.  Biyokimya Paneli (Glukoz, Lipid, Karaciğer, Böbrek, Mineral, Demir, Vitamin, Enfeksiyon Serolojisi)",
        "2.  Hematoloji (Tam Kan Sayımı, Diferansiyel, Hemoglobin Elektroforezi)",
        "3.  Genel Değerlendirme, Patern Analizi ve Öncelikli Eylem Planı",
    ]
    for c in contents:
        pdf.set_x(20)
        pdf.set_font("Arial", "", 8.2)
        pdf.set_text_color(*C_TEXT)
        pdf.multi_cell(174, 5.2, c)

    # ── SAYFA 2 – BİYOKİMYA ──
    pdf.add_page()
    pdf.section_title("1. BİYOKİMYA PANELİ")

    pdf.sub_title("1.1  Glukoz Metabolizması")
    pdf.table_header(cols, widths)
    pdf.result_row("Glukoz (Açlık)", "82", "mg/dL", "74 – 109", "normal", "—",
                   "Optimal — açlık glisemisi iyi.")
    pdf.result_row("HbA1c (%Hba1C)", "5.40", "%", "4.50 – 5.70", "warn", "—",
                   "Lab normal ama fonksiyonel optimalin (< 5.4) tam sınırında — dislipidemi ile birlikte erken metabolik uyarı.")
    pdf.ln(2)

    pdf.sub_title("1.2  Lipid Profili")
    pdf.table_header(cols, widths)
    pdf.result_row("Total Kolesterol", "229", "mg/dL", "< 200", "high", "—", "Referans ÜSTÜ.")
    pdf.result_row("LDL Kolesterol", "153", "mg/dL", "< 130", "high", "—", "Referans ÜSTÜ — aterojenik yük artmış.")
    pdf.result_row("Trigliserit", "201", "mg/dL", "< 200", "high", "—",
                   "Referans üstü. TG/HDL = 201/36 = 5.6 → güçlü insülin direnci göstergesi.")
    pdf.result_row("HDL Kolesterol", "36", "mg/dL", "35 – 55", "warn", "—",
                   "Lab sınırda ama fonksiyonel olarak düşük (erkek hedef > 60) — kardiyoprotektif kapasite zayıf.")
    pdf.result_row("VLDL Kolesterol", "40", "mg/dL", "0 – 40", "warn", "—",
                   "Üst sınırda — yüksek trigliseritle uyumlu.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – Lipid (ANA SORUN)",
        ["Klasik aterojenik dislipidemi: yüksek LDL/kolesterol + yüksek trigliserit + düşük HDL.",
         "TG/HDL = 5.6 (hedef < 2) güçlü bir insülin direnci işaretidir; HbA1c'nin üst-optimal (5.40) olması",
         "bunu destekliyor. Bu üçlü genç yaşta metabolik sendrom başlangıcına işaret eder.",
         "Yüksek trigliserit küçük-yoğun LDL (sdLDL) üretimini artırır → ApoB ve lipoprotein alt-grup ile risk netleşir.",
         "İyi haber: TSH optimal (1.34) ve glukoz normal — kök neden tiroid değil, beslenme/insülin direnci."],
        bg=C_RED_BG, title_color=C_RED)

    pdf.sub_title("1.3  Karaciğer Enzimleri ve Pankreas")
    pdf.table_header(cols, widths)
    pdf.result_row("ALT", "45", "U/L", "0 – 41", "high", "—",
                   "Referans ÜSTÜ ve fonksiyonel optimal (< 25) çok üstünde. ALT > AST → karaciğer yağlanma (NAFLD) sinyali.")
    pdf.result_row("AST", "21", "U/L", "0 – 40", "normal", "—")
    pdf.result_row("GGT", "40", "U/L", "8 – 61", "warn", "—",
                   "Lab normal ama fonksiyonel optimal < 25 üstünde — oksidatif stres / alkol / detoks yükü.")
    pdf.result_row("Total Bilirubin", "1.29", "mg/dL", "0.10 – 1.20", "high", "—",
                   "Hafif yüksek. İndirekt baskınsa Gilbert sendromu (iyi huylu, antioksidan) olabilir — fraksiyon istenmeli.")
    pdf.result_row("ALP (Alkalen Fosfataz)", "68", "U/L", "55 – 149", "normal", "—")
    pdf.result_row("Amilaz", "62", "U/L", "28 – 100", "normal", "—")
    pdf.result_row("Albümin", "4.5", "g/dL", "3.50 – 5.20", "normal", "—")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – Karaciğer",
        ["ALT 45 (yüksek) + GGT 40 (fonksiyonel yüksek) + hafif yüksek bilirubin: başlangıç karaciğer",
         "yağlanması ve oksidatif stres tablosu, mevcut dislipidemi ile birebir uyumlu (NAFLD).",
         "GGT yüksekliği alkol ve yüksek demir (bkz. 1.6) ile de artar — bu üç faktör birlikte değerlendirilmeli.",
         "Bilirubin için direkt/indirekt fraksiyon istenmeli; indirekt baskınsa Gilbert (iyi huylu) lehinedir.",
         "İnsülin direnci + trigliserit + demir düzeldikçe ALT/GGT'nin gerilemesi beklenir."],
        bg=C_YELLOW_BG)

    pdf.sub_title("1.4  Böbrek Fonksiyon Testleri")
    pdf.table_header(cols, widths)
    pdf.result_row("BUN (Kan Üre Azotu)", "11", "mg/dL", "6 – 20", "normal", "—")
    pdf.result_row("Kreatinin", "0.79", "mg/dL", "0.70 – 1.20", "normal", "—")
    pdf.result_row("Ürik Asit", "5.4", "mg/dL", "3.40 – 7", "normal", "—",
                   "Fonksiyonel optimal (< 6) içinde; dislipidemi bağlamında izlenmeli.")
    pdf.result_row("Kreatin Kinaz (CK)", "186", "U/L", "0 – 190", "normal", "—",
                   "Üst-normal — yakın zamanda egzersiz/kas aktivitesi olası.")
    pdf.ln(2)

    pdf.sub_title("1.5  Elektrolit ve Mineraller")
    pdf.table_header(cols, widths)
    pdf.result_row("Sodyum (Na)", "141", "mmol/L", "136 – 145", "normal", "—")
    pdf.result_row("Potasyum (K)", "4.0", "mmol/L", "3.5 – 5.10", "normal", "—")
    pdf.result_row("Klor (Cl)", "104", "mmol/L", "98 – 107", "normal", "—")
    pdf.result_row("Kalsiyum (Ca)", "9.2", "mg/dL", "8.60 – 10.20", "normal", "—")
    pdf.result_row("Fosfor (P)", "4.0", "mg/dL", "2.50 – 4.50", "normal", "—")
    pdf.result_row("Total Protein (serum)", "6.4", "g/dL", "6.40 – 8.30", "normal", "—", "Alt sınırda.")
    pdf.ln(2)

    pdf.sub_title("1.6  Demir Metabolizması")
    pdf.table_header(cols, widths)
    pdf.result_row("Demir (serum)", "166", "µg/dL", "59 – 158", "high", "—",
                   "Referans ÜSTÜ. TIBC (188) ile transferrin satürasyonu ~ %88 (çok yüksek).")
    pdf.result_row("Demir Bağlama Kapasitesi (TIBC)", "188", "µg/dL", "112 – 347", "normal", "—",
                   "Alt-normal — yüksek demirle birlikte satürasyonu yükseltir.")
    pdf.result_row("Ferritin", "79", "µg/L", "30 – 400", "normal", "—",
                   "Şu an normal; ancak yüksek demir + satürasyon ile birlikte izlenmeli.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – Demir (DİKKAT: yüklenme eğilimi)",
        ["Serum demiri 166 (yüksek) ve transferrin satürasyonu ~ %88 (normal %20–45): demir fazlalığına",
         "işaret eder. Yüksek Hgb (16.5), RBC (5.8) ve HCT (47.5) ile birlikte bu tablo, demir yüklenmesi /",
         "kalıtsal hemokromatoz olasılığının EKARTE edilmesini gerektirir (transferrin satürasyonu + tekrar demir;",
         "gerekirse HFE gen analizi). Fazla demir oksidatif stresi, karaciğeri (ALT/GGT) ve damarları kötüleştirir.",
         "ÖNEMLİ: Bu hastaya demir takviyesi VERİLMEMELİ; kırmızı et/demir alımı gözden geçirilmeli."],
        bg=C_RED_BG, title_color=C_RED)

    pdf.sub_title("1.7  Vitamin Durumu")
    pdf.table_header(cols, widths)
    pdf.result_row("Vitamin B12", "420", "pg/mL", "232 – 1245", "normal", "—",
                   "Fonksiyonel optimal (400–700) alt bandında — yeterli.")
    pdf.result_row("Folat", "5.8", "ng/mL", "4.6 – 34.8", "warn", "—",
                   "Lab normal ama fonksiyonel optimal (> 10) altında — yeşil yapraklı sebze artırılmalı.")
    pdf.ln(2)

    pdf.sub_title("1.8  Enfeksiyon Serolojisi ve PSA")
    pdf.table_header(cols, widths)
    pdf.result_row("Anti-HBs", "1.62", "mIU/mL", "> 10 koruyucu", "warn", "—",
                   "NEGATİF/düşük — Hepatit B'ye karşı koruyucu bağışıklık YOK; aşılama değerlendirilebilir.")
    pdf.result_row("HBsAg", "0.46", "S/CO", "< 0.99 Negatif", "normal", "—", "Negatif.")
    pdf.result_row("Anti-HCV", "0.08", "S/CO", "< 0.99 Negatif", "normal", "—", "Negatif.")
    pdf.result_row("Anti-HIV", "0.05", "S/CO", "< 0.99 Negatif", "normal", "—", "Negatif.")
    pdf.result_row("VDRL (Sifiliz)", "0.04", "S/CO", "< 0.99 Negatif", "normal", "—", "Negatif.")
    pdf.result_row("PSA (Prostat Spesifik Antijen)", "1", "µg/L", "0 – 4.40", "normal", "—")
    pdf.ln(2)

    # ── SAYFA 3 – HEMATOLOJİ ──
    pdf.add_page()
    pdf.section_title("2. HEMATOLOJİ (TAM KAN SAYIMI)", color=(80, 30, 100))

    pdf.sub_title("2.1  Eritrosit Serisi ve Hemoglobin Elektroforezi")
    pdf.table_header(cols, widths)
    pdf.result_row("Eritrosit (RBC)", "5.8", "10^12/L", "4.5 – 5.90", "normal", "—", "Üst-normal.")
    pdf.result_row("Hemoglobin (HGB)", "16.5", "g/dL", "13.5 – 17.50", "normal", "—", "Üst-normal.")
    pdf.result_row("Hematokrit (HCT)", "47.5", "%", "40 – 53", "normal", "—")
    pdf.result_row("MCV", "81.6", "fL", "80 – 101", "warn", "—",
                   "Düşük-normal. Yüksek RBC + düşük-normal MCV → mikrositoz eğilimi (talasemi taşıyıcılığı düşün).")
    pdf.result_row("MCH", "28.4", "pg", "27 – 34", "normal", "—", "Alt-normal.")
    pdf.result_row("MCHC", "34.7", "g/dL", "31 – 37", "normal", "—")
    pdf.result_row("RDW-CV", "13.9", "%", "11 – 16", "normal", "—")
    pdf.result_row("HbA0 (Elektroforez)", "98.1", "%", "96.8 – 97.8", "high", "—",
                   "Referans üstü.")
    pdf.result_row("HbA2 (Elektroforez)", "1.9", "%", "2.2 – 3.3", "low", "—",
                   "Referans ALTI. Düşük HbA2 + düşük-normal MCV + yüksek RBC → alfa-talasemi taşıyıcılığı düşündürür.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Not – Eritrosit / Talasemi",
        ["Yüksek RBC (5.8) + düşük-normal MCV (81.6) + düşük HbA2 (1.9): bu kombinasyon klasik olarak",
         "ALFA-TALASEMİ taşıyıcılığını düşündürür (beta-talasemide HbA2 yükselir; burada düşük).",
         "Not: yüksek demir de HbA2'yi hafif düşürebilir — bu yüzden demir tablosu netleştikten sonra",
         "elektroforez yeniden yorumlanmalı. Kesin tanı için gerekirse alfa-globin gen analizi / aile taraması.",
         "Klinik olarak şu an anemi yok; taşıyıcılık genellikle iyi huyludur ama aile planlaması açısından önemlidir."],
        bg=C_YELLOW_BG)

    pdf.sub_title("2.2  Lökosit ve Trombosit Serisi")
    pdf.table_header(cols, widths)
    pdf.result_row("Lökosit (WBC)", "4.8", "10^9/L", "3.5 – 10.5", "normal", "—")
    pdf.result_row("Nötrofil # / %", "2.6 / 55.6", "", "1.7–7 / 45–70", "normal", "—")
    pdf.result_row("Lenfosit # / %", "1.6 / 33.6", "", "0.9–2.9 / 20–45", "normal", "—")
    pdf.result_row("Monosit # / %", "0.35 / 7.2", "", "0.3–0.9 / 0–8", "normal", "—")
    pdf.result_row("Eozinofil # / %", "0.17 / 3.5", "", "0.05–0.5 / 0–5", "normal", "—")
    pdf.result_row("Trombosit (PLT)", "170", "10^9/L", "130 – 400", "normal", "—")
    pdf.result_row("MPV", "9.5", "fL", "6.5 – 12", "normal", "—")
    pdf.result_row("PDW", "17.6", "fL", "9 – 17", "warn", "—",
                   "Hafif yüksek — trombosit boyut dağılımı geniş; izole önemi sınırlı, izlem.")
    pdf.result_row("PCT", "0.16", "%", "0.11 – 0.28", "normal", "—")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Not – Lökosit / Trombosit",
        ["WBC ve diferansiyel dengeli; aktif enfeksiyon/alerji yönünde belirgin bulgu yok.",
         "Trombosit sayısı normal; PDW hafif yüksekliği tek başına klinik anlam taşımaz, izlem yeterlidir."],
        bg=(240, 248, 255))

    # ── SAYFA 4 – GENEL DEĞERLENDİRME ──
    pdf.add_page()
    pdf.section_title("3. GENEL DEĞERLENDİRME VE ÖNCELİKLİ EYLEM PLANI", color=C_DARK_BLUE)

    pdf.sub_title("3.1  Güçlü / Optimal Değerler")
    strengths = [
        "Açlık glukozu optimal (82); tiroid optimal (TSH 1.34, FT4 1.25)",
        "Böbrek fonksiyonu sağlıklı (kreatinin 0.79); albümin ve protein yeterli",
        "Ferritin yeterli (79); B12 fonksiyonel banda yakın (420)",
        "Hemogram dengeli, anemi yok; lökosit/trombosit serisi sakin",
        "HBsAg/HCV/HIV/Sifiliz negatif; PSA normal",
        "Karaciğer sentez fonksiyonu (albümin) korunmuş — yağlanma erken/geri döndürülebilir aşamada",
    ]
    for item in strengths:
        pdf.set_x(18)
        pdf.set_font("Arial", "", 8.5)
        pdf.set_text_color(*C_GREEN)
        pdf.cell(5, 5.5, "(+)")
        pdf.set_text_color(*C_TEXT)
        pdf.multi_cell(0, 5.5, item)
    pdf.ln(2)

    pdf.sub_title("3.2  Dikkat Gerektiren Alanlar (öncelik sırasıyla)")
    concerns = [
        ("Aterojenik dislipidemi (Chol 229, LDL 153, TG 201, HDL 36)", "TG/HDL 5.6 → erken insülin direnci; en yüksek öncelik"),
        ("Yüksek serum demiri (166) + satürasyon ~%88", "Demir yüklenme/hemokromatoz EKARTE edilmeli; demir takviyesi verilmemeli"),
        ("Başlangıç karaciğer yağlanması (ALT 45, GGT 40, Bil 1.29)", "NAFLD + oksidatif stres; dislipidemi ile bağlantılı"),
        ("HbA1c 5.40 (üst-optimal)", "Erken metabolik uyarı — beslenme ile geri çevrilebilir"),
        ("Düşük HbA2 (1.9) + düşük-normal MCV", "Olası alfa-talasemi taşıyıcılığı — demir netleşince yeniden değerlendir"),
        ("Folat 5.8 + Anti-HBs negatif", "Folat fonksiyonel düşük; Hep B bağışıklığı yok (aşı değerlendir)"),
    ]
    for title, detail in concerns:
        pdf.set_x(18)
        pdf.set_font("Arial", "B", 8.5)
        pdf.set_text_color(*C_ORANGE)
        pdf.cell(5, 5.5, "(!)")
        pdf.set_font("Arial", "B", 7.6)
        pdf.cell(78, 5.5, title)
        pdf.set_font("Arial", "", 7.6)
        pdf.set_text_color(*C_TEXT)
        pdf.multi_cell(0, 5.5, detail)

    pdf.section_title("3.3  Bütüncül Patern Analizi", color=C_DARK_BLUE)
    patterns = [
        ("Aterojenik Dislipidemi + Erken İnsülin Direnci (ANA PATERN)",
         "Yüksek LDL/kolesterol + yüksek trigliserit + düşük HDL + TG/HDL 5.6 + HbA1c üst-optimal (5.40):\n"
         "    genç yaşta metabolik sendrom başlangıcı. Tiroid ve glukoz normal olduğundan kök neden beslenme/\n"
         "    insülin direncidir. Yüksek TG küçük-yoğun LDL üretir → ApoB/lipoprotein alt-grup ile risk netleşir."),
        ("Başlangıç Karaciğer Yağlanması (NAFLD)",
         "ALT 45 (yüksek, ALT > AST) + GGT 40 + hafif yüksek bilirubin: dislipidemiye eşlik eden hepatik\n"
         "    yağlanma ve oksidatif stres. Alkol ve yüksek demir bu tabloyu ağırlaştırır; üçü birlikte ele alınmalı."),
        ("Demir Yüklenme Eğilimi (ekarte edilmeli)",
         "Serum demir 166 + transferrin satürasyonu ~%88 + yüksek Hgb/RBC/HCT: demir fazlalığı/hemokromatoz\n"
         "    olasılığı. Fazla demir, karaciğer yağlanması ve damar oksidasyonunu kötüleştirir. Demir takviyesi YOK;\n"
         "    transferrin satürasyonu + tekrar demir, gerekirse HFE gen analizi ile değerlendirilmeli."),
        ("Olası Alfa-Talasemi Taşıyıcılığı",
         "Düşük HbA2 (1.9) + düşük-normal MCV (81.6) + yüksek RBC (5.8): alfa-talasemi taşıyıcılığını düşündürür.\n"
         "    Yüksek demir HbA2'yi düşürebileceğinden, demir tablosu netleştikten sonra elektroforez tekrar yorumlanmalı."),
    ]
    for pt_title, pt_text in patterns:
        pdf._ensure(22)
        pdf.set_font("Arial", "B", 9)
        pdf.set_text_color(*C_DARK_BLUE)
        pdf.cell(0, 6, f">>  {pt_title}", ln=True)
        pdf.set_font("Arial", "", 8.3)
        pdf.set_text_color(*C_TEXT)
        pdf.set_x(22)
        pdf.multi_cell(0, 5, pt_text)
        pdf.ln(1)

    pdf.section_title("3.4  ÖNCELİKLİ EYLEM PLANI", color=(80, 0, 80))
    pdf.set_font("Arial", "B", 9)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 6, "ACİL / KISA VADE (1-4 hafta)", ln=True)
    urgent = [
        "Lipid/trigliserit için: rafine şeker/un, şekerli içecek ve ALKOLÜ kes; omega-3 zengini balık artır",
        "Karaciğer için: aynı beslenme + kilo/bel çevresi değerlendirmesi; alkolden tam uzak durma",
        "Demir: kırmızı et/karaciğer ve demir takviyesini AZALT/durdur; demir takviyesi alınmamalı",
        "Demiri netleştir: transferrin satürasyonu + tekrar serum demir/ferritin (hekim ile)",
    ]
    for u in urgent:
        pdf.set_x(20); pdf.set_font("Arial", "", 8.3); pdf.set_text_color(*C_RED)
        pdf.cell(5, 5.5, "→"); pdf.set_text_color(*C_TEXT); pdf.multi_cell(0, 5.5, u)
    pdf.ln(2)
    pdf.set_font("Arial", "B", 9); pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 6, "ORTA VADE (1-3 ay)", ln=True)
    medium = [
        "İnsülin direnci: düşük glisemik + zaman-kısıtlı beslenme, haftada 2-3 direnç + aerobik egzersiz",
        "Lipid riskini netleştir: ApoB, Lp(a) ve lipoprotein alt-grup ile partikül/genetik risk değerlendirmesi",
        "Bilirubin için direkt/indirekt fraksiyon; indirekt baskınsa Gilbert (iyi huylu) olarak izlenir",
        "Folat için yeşil yapraklı sebze; Hepatit B aşısı değerlendirmesi (Anti-HBs negatif)",
    ]
    for m in medium:
        pdf.set_x(20); pdf.set_font("Arial", "", 8.3); pdf.set_text_color(*C_ORANGE)
        pdf.cell(5, 5.5, "→"); pdf.set_text_color(*C_TEXT); pdf.multi_cell(0, 5.5, m)
    pdf.ln(2)
    pdf.set_font("Arial", "B", 9); pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 6, "UZUN VADE (3-6 ay)", ln=True)
    long_term = [
        "Lipid + ALT/GGT + demir paneli tekrar (hedef TG < 150, HDL > 45, ALT < 25, satürasyon < %45)",
        "HbA1c < 5.4 hedef kontrolü; karaciğer yağlanması için gerekirse görüntüleme (USG)",
        "Alfa-talasemi için demir netleştikten sonra elektroforez tekrarı + aile/genetik değerlendirme",
    ]
    for lt in long_term:
        pdf.set_x(20); pdf.set_font("Arial", "", 8.3); pdf.set_text_color(*C_GREEN)
        pdf.cell(5, 5.5, "→"); pdf.set_text_color(*C_TEXT); pdf.multi_cell(0, 5.5, lt)

    pdf.section_title("3.5  TAKVİYE / BESLENME ÖNERİLERİ ÖZET (kök-neden odaklı)", color=(50, 70, 100))
    supps = [
        ("Omega-3 (EPA+DHA)", "Yağlı balık / balık yağı", "Trigliserit, HDL, karaciğer, inflamasyon"),
        ("Çözünür lif", "Yulaf, baklagil, keten tohumu", "LDL/kolesterol, glisemik kontrol"),
        ("Magnezyum", "Yeşil yaprak, kuruyemiş", "İnsülin duyarlılığı, kan basıncı"),
        ("Demir takviyesi", "VERİLMEMELİ (serum demir/satürasyon yüksek)", "Demir yüklenmesini önleme"),
        ("Alkol", "Tamamen bırak / minimuma indir", "GGT, demir, bilirubin, trigliserit"),
        ("NAC / glutatyon desteği", "Hekim önerisiyle", "Karaciğer antioksidan, oksidatif stres"),
        ("Folat", "Yeşil yapraklı sebze, baklagil", "Folat (> 10), metilasyon"),
        ("Zerdeçal (kurkumin)", "Gıdadan / standardize ekstre", "Anti-inflamatuvar, karaciğer"),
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
        "  Bu rapordaki tüm değerlendirmeler ve öneriler bilgi amaçlıdır. Hiçbir takviye veya diyet müdahalesi,\n"
        "  yetkili bir sağlık profesyoneli (hekim, eczacı, diyetisyen) tarafından onaylanmadan uygulanmamalıdır.\n"
        "  Yüksek serum demiri/satürasyonu hekim gözetiminde önceliklidir; bu hastaya demir takviyesi verilmemelidir.\n"
        "  Önceki tahlil verisi bulunmadığından trend (iyileşme) analizi yapılmamıştır; kontrol testleriyle izlenmelidir.")

    pdf.output(OUTPUT)
    print(f"PDF oluşturuldu: {OUTPUT}")


if __name__ == "__main__":
    build_report()
