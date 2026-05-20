#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from fpdf import FPDF

FONT_BOLD    = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
FONT_REGULAR = "/System/Library/Fonts/Supplemental/Arial.ttf"
OUTPUT = "/Users/tugbakiymaz/Desktop/Literatur/AysegulOzden_Lab_Raporu_10042026.pdf"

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
C_PURPLE      = (90, 30, 120)
C_TEAL        = (20, 100, 100)
C_DARK_RED    = (140, 0, 0)


class ReportPDF(FPDF):
    def __init__(self):
        super().__init__(orientation='P', unit='mm', format='A4')
        self.set_auto_page_break(auto=True, margin=18)
        self.add_font("Arial", "",  FONT_REGULAR, uni=True)
        self.add_font("Arial", "B", FONT_BOLD,    uni=True)
        self.set_margins(16, 20, 16)

    def header(self):
        if self.page_no() == 1:
            return
        self.set_font("Arial", "B", 7)
        self.set_text_color(*C_MED_BLUE)
        self.cell(0, 5, "Aysegül Özden | Fonksiyonel Lab Analiz Raporu | 10.04.2026", align="C")
        self.set_draw_color(*C_GRAY_LINE)
        self.set_line_width(0.2)
        self.line(16, self.get_y() + 1.5, 194, self.get_y() + 1.5)
        self.ln(5)
        self.set_text_color(*C_TEXT)

    def footer(self):
        self.set_y(-14)
        self.set_font("Arial", "", 7)
        self.set_text_color(*C_GRAY_LINE)
        self.cell(0, 5, f"Sayfa {self.page_no()}", align="C")

    def section_title(self, text, color=C_DARK_BLUE):
        self.ln(3)
        self.set_fill_color(*color)
        self.set_text_color(*C_WHITE)
        self.set_font("Arial", "B", 10)
        self.cell(0, 8, f"  {text}", fill=True, ln=True)
        self.set_text_color(*C_TEXT)
        self.ln(1)

    def sub_title(self, text):
        self.set_font("Arial", "B", 9)
        self.set_text_color(*C_MED_BLUE)
        self.cell(0, 6, text, ln=True)
        self.set_text_color(*C_TEXT)

    def table_header(self, cols, widths):
        self.set_fill_color(*C_LIGHT_BLUE)
        self.set_font("Arial", "B", 8)
        self.set_text_color(*C_DARK_BLUE)
        for c, w in zip(cols, widths):
            self.cell(w, 6, f" {c}", fill=True)
        self.ln()
        self.set_text_color(*C_TEXT)

    def result_row(self, test, result, unit, ref, status, note=""):
        color_map = {
            "normal":  (C_WHITE,     C_TEXT),
            "low":     (C_RED_BG,    C_RED),
            "high":    (C_RED_BG,    C_RED),
            "warn":    (C_YELLOW_BG, C_ORANGE),
            "good":    (C_GREEN_BG,  C_GREEN),
            "critical":(C_RED_BG,    C_DARK_RED),
        }
        bg, fg = color_map.get(status, (C_WHITE, C_TEXT))
        row_h = 6
        x0 = self.get_x()
        y0 = self.get_y()
        self.set_fill_color(*bg)
        self.rect(x0, y0, 178, row_h, "F")

        col_widths = [76, 22, 14, 32, 34]
        data = [test, result, unit, ref, ""]
        fonts = ["", "B", "", "", "B"]
        colors = [C_TEXT, fg, C_TEXT, C_TEXT, fg]

        self.set_y(y0)
        self.set_x(x0)
        for i, (w, d, f, c) in enumerate(zip(col_widths, data, fonts, colors)):
            self.set_font("Arial", f, 7.8)
            self.set_text_color(*c)
            self.cell(w, row_h, f" {d}", border=0)

        label_map = {
            "normal":   "",
            "low":      "v DUSUK",
            "high":     "^ YUKSEK",
            "warn":     "! DIKKAT",
            "good":     "(*) OPTIMAL",
            "critical": "!! KRITIK",
        }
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
            self.set_text_color(110, 70, 0)
            self.multi_cell(175, 4.5, f"  >> {note}")

        self.set_draw_color(*C_GRAY_LINE)
        self.set_line_width(0.1)
        self.line(x0, self.get_y(), x0 + 178, self.get_y())
        self.set_text_color(*C_TEXT)

    def callout_box(self, title, lines, bg=C_LIGHT_BLUE, title_color=C_DARK_BLUE):
        h = 7 + len(lines) * 5.5 + 4
        x0, y0 = self.get_x(), self.get_y()
        self.set_fill_color(*bg)
        self.rect(x0, y0, 178, h, "F")
        self.set_font("Arial", "B", 9)
        self.set_text_color(*title_color)
        self.cell(0, 7, f"  {title}", ln=True)
        self.set_font("Arial", "", 8.2)
        self.set_text_color(*C_TEXT)
        for line in lines:
            self.cell(0, 5.5, f"    {line}", ln=True)
        self.ln(3)

    def alert_box(self, title, lines):
        h = 7 + len(lines) * 5.5 + 4
        x0, y0 = self.get_x(), self.get_y()
        self.set_fill_color(*C_RED_BG)
        self.rect(x0, y0, 178, h, "F")
        self.set_draw_color(*C_DARK_RED)
        self.set_line_width(0.5)
        self.rect(x0, y0, 178, h, "D")
        self.set_line_width(0.1)
        self.set_font("Arial", "B", 9)
        self.set_text_color(*C_DARK_RED)
        self.cell(0, 7, f"  (!) {title}", ln=True)
        self.set_font("Arial", "", 8.2)
        self.set_text_color(*C_TEXT)
        for line in lines:
            self.cell(0, 5.5, f"    {line}", ln=True)
        self.ln(3)

    def missing_box(self, title, lines):
        h = 7 + len(lines) * 5.5 + 4
        x0, y0 = self.get_x(), self.get_y()
        self.set_fill_color(245, 240, 255)
        self.rect(x0, y0, 178, h, "F")
        self.set_font("Arial", "B", 9)
        self.set_text_color(*C_PURPLE)
        self.cell(0, 7, f"  {title}", ln=True)
        self.set_font("Arial", "", 8.2)
        self.set_text_color(*C_TEXT)
        for line in lines:
            self.cell(0, 5.5, f"    {line}", ln=True)
        self.ln(3)


# ─────────────────────────────────────────────────────────────────────────────
def build_report():
    pdf = ReportPDF()

    # ══════════════════════════════════════════════════════════════════════════
    # SAYFA 1 — KAPAK
    # ══════════════════════════════════════════════════════════════════════════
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
    pdf.cell(0, 7, "Bütüncül Degerlendirme · Metabolik Tip Perspektifi", ln=True)
    pdf.set_x(16)
    pdf.set_font("Arial", "", 9)
    pdf.set_text_color(200, 220, 245)
    pdf.cell(0, 7, "Istanbul Atasehir 077 Nolu Aile Hekimligi Birimi — 10.04.2026", ln=True)
    pdf.set_text_color(*C_TEXT)

    # hasta bilgi kutusu
    pdf.set_xy(16, 60)
    pdf.set_fill_color(*C_LIGHT_BLUE)
    pdf.rect(16, 60, 178, 38, "F")
    pdf.set_xy(20, 63)
    pdf.set_font("Arial", "B", 13)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 8, "Aysegül Özden", ln=True)
    pdf.set_x(20)
    fields = [
        ("Dogum Tarihi / Yas", "02.07.1975  ·  50 Yasinda"),
        ("Cinsiyet",           "Kadin"),
        ("Numune Tarihi",      "10.04.2026"),
        ("Kurum",              "Istanbul Atasehir 077 Nolu Aile Hekimligi Birimi"),
        ("Önemli Bağlam",      "50 yas kadin — Perimenopoz / Menopoz gecis dönemi"),
    ]
    for label, val in fields:
        pdf.set_x(20)
        pdf.set_font("Arial", "B", 8.5)
        pdf.set_text_color(*C_DARK_BLUE)
        pdf.cell(52, 5, label + ":", ln=False)
        pdf.set_font("Arial", "", 8.5)
        pdf.set_text_color(*C_TEXT)
        pdf.cell(0, 5, val, ln=True)

    # özet sayaçlar
    pdf.set_xy(16, 106)
    pdf.set_font("Arial", "B", 9)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 6, "RAPOR ÖZETİ", ln=True)

    boxes = [
        ("(!) LAB UYARI\n    İSARETLİ", "4", C_DARK_RED, C_RED_BG),
        ("(!) DİKKAT /\n    FNK. BAĞLAM", "5", C_ORANGE, (255, 245, 225)),
        ("(*) MÜKEMMEL\n    DEGERLER", "6+", C_GREEN,  C_GREEN_BG),
        ("EKSİK TEST\n    ONERILIR", "8", C_PURPLE, (245, 240, 255)),
    ]
    x_start = 16
    for title, count, fg, bg in boxes:
        pdf.set_xy(x_start, 113)
        pdf.set_fill_color(*bg)
        pdf.rect(x_start, 113, 42, 28, "F")
        pdf.set_xy(x_start + 2, 115)
        pdf.set_font("Arial", "B", 18)
        pdf.set_text_color(*fg)
        pdf.cell(38, 10, count, align="C", ln=True)
        pdf.set_x(x_start + 2)
        pdf.set_font("Arial", "B", 7)
        pdf.multi_cell(38, 4, title, align="C")
        x_start += 45
    pdf.set_text_color(*C_TEXT)

    # uyarı
    pdf.set_xy(16, 148)
    pdf.set_fill_color(255, 248, 220)
    pdf.rect(16, 148, 178, 14, "F")
    pdf.set_xy(19, 150)
    pdf.set_font("Arial", "B", 8)
    pdf.set_text_color(*C_ORANGE)
    pdf.cell(0, 5, "YASAL UYARI", ln=True)
    pdf.set_x(19)
    pdf.set_font("Arial", "", 7.5)
    pdf.set_text_color(*C_TEXT)
    pdf.multi_cell(172, 4.5,
        "Bu rapor fonksiyonel tip/metabolik tip perspektifinden hazirlanmis bir bilgi dokümanidir. "
        "Tibbi teshis, tedavi veya ilac recetesi niteligini tasimaiz. Tüm kararlar için hekiminize basvurunuz.")

    # içindekiler
    pdf.set_xy(16, 170)
    pdf.set_font("Arial", "B", 9)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 6, "İÇİNDEKİLER", ln=True)
    contents = [
        "1.  Glukoz Metabolizması — Kritik Bulgular (Glukoz, HbA1c)",
        "2.  Lipid Profili (Total Kolesterol, LDL, HDL, Trigliserit, Oran Analizi)",
        "3.  Karaciger, Böbrek ve Kas Enzimleri (ALT, AST, GGT, CK, LDH, Kreatinin)",
        "4.  Tiroid Fonksiyonlari (TSH, FT4)",
        "5.  Vitamin, Mineral ve Demir Paneli (B12, Folat, Ferritin, Demir)",
        "6.  Hematoloji (Tam Kan Sayimi)",
        "7.  Genel Degerlendirme, Patern Analizi ve Eylem Plani",
        "8.  Eksik / Önerilen Test Paneli",
    ]
    for c in contents:
        pdf.set_x(20)
        pdf.set_font("Arial", "", 8.5)
        pdf.cell(0, 5.5, c, ln=True)

    # ══════════════════════════════════════════════════════════════════════════
    # SAYFA 2 — GLUKOZ + LİPİD
    # ══════════════════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title("1. GLUKOZ METABOLİZMASI — KRİTİK BULGULAR", color=C_DARK_RED)

    cols = ["Test", "Sonuç", "Birim", "Referans", "Durum"]
    w    = [76, 22, 14, 32, 34]
    pdf.table_header(cols, w)
    pdf.result_row("Glukoz (Aclik Kan Sekeri)", "71", "mg/dL", "74 – 106 (Lab)",
                   "critical",
                   "LAB REFERANS ALTINDA! 71 < 74 alt sinir. Hipoglisemi esigi <70. "
                   "HbA1c 5.54 ile birlikte: Yüksek HbA1c + Düsük Aclik Glukozu = "
                   "Reaktif hipoglisemi veya degisken glisemi paterni olabilir.")
    pdf.result_row("HbA1c (NGSP / Hb A1c)", "5.54", "%", "< 5.7 Normal  |  5.7-6.4 Prediyabet",
                   "warn",
                   "Prediyabet sinirina cok yakin (5.7). 50 yas perimenopozu bağlaminda "
                   "östrojen kaybinin insülin duyarliligini azaltmasi HbA1c'yi arttirir. "
                   "Fonksiyonel optimal <5.0 — bu deger belirgin sekilde üzerinde.")
    pdf.ln(2)
    pdf.alert_box("ÖNEMLİ — Glukoz + HbA1c Çeliskisi",
        ["Aclik glukozu 71 (düsük) iken HbA1c 5.54 (oldukca yüksek): Bu kombinasyon önemli.",
         "Olasi senaryolar:",
         "  1) Reaktif hipoglisemi: Sabah aclik glukozu düsük, gün içinde ani yükselmeler var.",
         "     HbA1c bu yükselmelerin ortalama izini yansitir.",
         "  2) Perimenopoz / Menopoz: Östrojen kaybı = glisemik variabilite artar.",
         "     Aclik glukozu ayni anda düsük bile olsa ortalama degerler yükselir.",
         "  3) Aşiri kısıtlayici diyet: Uzun aclik = düsük aclik glukozu, fakat",
         "     postprandiyal ani artislar HbA1c'yi etkiler.",
         "Öneri: 75 gr OGTT veya sürekli glikoz monitörü (CGM) ile glisemik ritim takibi."])

    pdf.section_title("2. LİPİD PROFİLİ VE KARDİYOVASKÜLER RİSK ANALİZİ")

    pdf.table_header(cols, w)
    pdf.result_row("Total Kolesterol", "225", "mg/dL", "< 200 (Lab Karar Siniri)",
                   "high",
                   "Lab uyari isaretli. 225 > 200 esigi. Ancak oran analizi çok önemli (asagiya bkz.).")
    pdf.result_row("HDL Kolesterol", "76", "mg/dL", "50 – 85 / Optimal >65",
                   "good",
                   "Mükemmel. Fonksiyonel optimal >65 saglanmis. Yüksek HDL kardiyoprotektif.")
    pdf.result_row("LDL Kolesterol (hesaplanmis)", "133", "mg/dL", "< 130 (Karar Siniri)",
                   "warn",
                   "Sinir degerini hafifce asiyor (133 > 130). Hesaplamali LDL — direkt LDL "
                   "ölcümü daha hassastir. LDL alt gruplari (small dense LDL) bilinmiyor.")
    pdf.result_row("Trigliserit", "80", "mg/dL", "< 150", "good", "Mükemmel.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Oran Analizi — Gercek Kardiyovasküler Risk",
        ["TOTAL KOLESTEROL / HDL = 225 / 76 = 2.96  -->  Hedef < 3.5  -->  MÜKEMMEL",
         "TRİGLİSERİT / HDL      = 80  / 76 = 1.05  -->  Hedef < 2.0  -->  MÜKEMMEL (insülin direnci yok)",
         "LDL / HDL              = 133 / 76 = 1.75  -->  Hedef < 2.5  -->  İYİ",
         "---",
         "Sonuç: Lab 'yüksek kolesterol' uyarisi vermis ancak oran analizi kardiyovasküler riski",
         "çok düsük göstermektedir. Yüksek HDL koruyucu bir faktördür.",
         "NOT: LDL hesaplanmali (Friedewald) — direkt LDL veya LDL alt gruplari ile dogrulama önerilir.",
         "Perimenopoz döneminde LDL dogal olarak artar; bu yasin fizyolojik özelligidir."],
        bg=C_GREEN_BG, title_color=C_GREEN)

    # ══════════════════════════════════════════════════════════════════════════
    # SAYFA 3 — KAS / KARACİĞER / BÖBREK ENZİMLERİ
    # ══════════════════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title("3. KAS ENZİMLERİ — KRİTİK BULGU", color=C_DARK_RED)

    cols = ["Test", "Sonuç", "Birim", "Referans", "Durum"]
    w    = [76, 22, 14, 32, 34]
    pdf.table_header(cols, w)
    pdf.result_row("CK (Kreatin Kinaz)", "205", "U/L", "0 – 170",
                   "high",
                   "LAB REFERANS ÜSTÜ! 205 > 170. Kas hasari veya inflamasyon belirteci. "
                   "Bu rapordaki en önemli anormal degerlerden biri.")
    pdf.result_row("LDH (Laktat Dehidrogenaz)", "184", "U/L", "135 – 214", "normal",
                   "Normal aralik içinde. Ancak CK ile birlikte kas metabolizmasini gözet.")
    pdf.ln(2)
    pdf.alert_box("KRİTİK — CK 205: Olasi Nedenler ve Öncelikli Sorular",
        ["CK yüksekligi su durumlarla iliskilendirilebilir:",
         "  1) STATİN KULLANIYOR MU? — Kolesterol yüksek (225) nedeniyle statin başlanmis olabilir.",
         "     Statinler CK'yi yükseltir, rhabdomyoliz riski tasidir. MUTLAKA sorgulanmali.",
         "  2) Yogun Egzersiz — Son 48 saatte agir fiziksel aktivite CK'yi 200+ yapabilir.",
         "  3) Subklinik hipotiroid — TSH normal ama FT3 ölcülmemis. T3 eksikligi CK arttirir.",
         "  4) Miyopati — Kalitsal veya edinsel kas hastaligi.",
         "  5) Kardiyak köken? — CK-MB fraksiyonu ayrimi için izokenzim bakimali.",
         "Önerilen: CK-MB + Troponin (kardiyak ekarte etmek), TSH + FT3, ilaç sorgulama.",
         "Egzersiz sonrasi ise 48 saat sonra tekrar olculebilir."])

    pdf.section_title("4. KARACİĞER ENZİMLERİ VE PANKREATİK ENZİMLER")
    pdf.table_header(cols, w)
    pdf.result_row("ALT (SGPT)", "20", "U/L", "5 – 33", "good", "Mükemmel.")
    pdf.result_row("AST (SGOT)", "25", "U/L", "5 – 32", "good",
                   "Normal. Ancak CK yüksek oldugunda AST de etkilenebilir — bagimsiz degerlendir.")
    pdf.result_row("ALP (Alkalen Fosfataz)", "48", "U/L", "35 – 104", "good")
    pdf.result_row("GGT", "8", "U/L", "5 – 40", "good",
                   "Mükemmel. Karaciger detoks kapasitesi ve oksidatif stres belirteci çok iyi.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Not — Karaciger",
        ["Karaciger enzimleri tümüyle saglikli. Fonksiyonel optimal degerler saglanmis:",
         "ALT <25, AST <20, GGT <20 — bu hasta bu hedeflere çok yakin.",
         "CRP 0.5 ile birlikte: Sistemik inflamasyon yok, karaciger stresi yok."],
        bg=C_GREEN_BG, title_color=C_GREEN)

    pdf.section_title("5. BÖBREK FONKSİYON TESTLERİ VE ELEKTROLİTLER")
    pdf.table_header(cols, w)
    pdf.result_row("Kreatinin", "0.86", "mg/dL", "0.5 – 0.9", "good")
    pdf.result_row("Üre", "34", "mg/dL", "12.8 – 42.8", "good")
    pdf.result_row("Ürik Asit", "3.2", "mg/dL", "2.4 – 5.7", "good")
    pdf.result_row("Albumin", "45.4", "g/L", "35 – 52",
                   "good", "Mükemmel. Beslenme durumu ve karaciger protein sentezi optimal.")
    pdf.result_row("Kalsiyum", "9.7", "mg/dL", "8.6 – 10", "good")
    pdf.result_row("Magnezyum", "2.15", "mg/dL", "1.6 – 2.6", "good")
    pdf.result_row("Potasyum", "5.0", "mmol/L", "3.5 – 5.1",
                   "warn", "Üst sinira yakin. İzlemek gerekir.")
    pdf.result_row("Sodyum", "143.4", "mmol/L", "136 – 145", "good")
    pdf.ln(2)

    # ══════════════════════════════════════════════════════════════════════════
    # SAYFA 4 — TİROİD + VİTAMİN/MİNERAL
    # ══════════════════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title("6. TİROİD FONKSİYONLARI", color=C_TEAL)

    cols = ["Test", "Sonuç", "Birim", "Referans", "Durum"]
    w    = [76, 22, 14, 32, 34]
    pdf.table_header(cols, w)
    pdf.result_row("TSH", "2.16", "mIU/L", "0.54 – 4.31 / Fon. Opt. 1.0-2.5",
                   "good", "Fonksiyonel tıpta optimal aralik 1.0-2.5 — bu deger tam ortada. Mükemmel.")
    pdf.result_row("Serbest T4 (FT4)", "1.19", "ng/dL", "0.75 – 1.70", "good",
                   "Normal aralik içinde. Tiroid T4 üretimi yeterli.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Not — Tiroid",
        ["TSH 2.16 + FT4 1.19: İkisi birlikte normal ve optimal aralikta.",
         "Bununla birlikte FT3 ÖLÇÜLMEMIS. T4'ün aktif forma (T3) dönüsümü bilinmiyor.",
         "CK yüksekligi + hipotiroid iliskisi: TSH normal olsa da FT3 düsüklügü CK artisina",
         "yol açabilir. Bu nedenle FT3 ölcümü özellikle bu hastada önemli.",
         "Anti-TPO + Anti-TG da eklenmeli (otoimmün tarama)."],
        bg=C_YELLOW_BG)

    pdf.section_title("7. VİTAMİN B12, FOLAT ve CRP")
    pdf.table_header(cols, w)
    pdf.result_row("Vitamin B12", "801", "ng/L", "197 – 771",
                   "high",
                   "Lab referans ÜSTÜ (801 > 771). B12 takviyesi kullanimini düsündürür. "
                   "Serum B12 yüksekligi tek basina toksik degil; aktif B12 (Holo-TC) "
                   "daha degerli bir gösterge. Takviye dozu gözden geçirilmeli.")
    pdf.result_row("Folat", "6.8", "µg/L", "4.8 – 37.3 (Lab) / >10 (Fonk. Opt.)",
                   "warn",
                   "Lab normali içinde ama alt tarafta. Fonksiyonel optimal >10 µg/L. "
                   "B12 yüksek + Folat düsük: Metilasyon dengesizligi ve homosistein artisi riski.")
    pdf.result_row("CRP", "0.5", "mg/L", "0 – 5 (Lab) / < 1.0 (Opt.)",
                   "good",
                   "Mükemmel! Fonksiyonel optimal <1.0 saglanmis. Sistemik inflamasyon yok.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Not — B12 + Folat + Metilasyon",
        ["B12 801 (yüksek) + Folat 6.8 (düsük-normal): Bu kombinasyon metilasyon açisindan önemli.",
         "Folat yetersizligi + yüksek B12 birlikteligi: Homosistein yükselme riskini arttirir.",
         "Homosistein bu raporda ÖLCÜLMEMIS — öncelikli eklenmesi gereken test.",
         "MCV 96.9 yüksek-normal: Düsük folat ile uyumlu (erken megaloblastik egilim).",
         "Öneri: Aktif B12 (Holo-Transkobalamin) + Homosistein + Metil-Folat testi."],
        bg=C_YELLOW_BG)

    pdf.section_title("8. DEMİR PANELİ")
    pdf.table_header(cols, w)
    pdf.result_row("Demir (Serum)", "129", "µg/dL", "33 – 193", "good")
    pdf.result_row("TIBC (Demir Baglama Kap.)", "204", "µg/dL", "135 – 392",
                   "warn",
                   "Alt tarafta (204). Düsük TIBC + Yüksek Demir = Transferrin satürasyonu artisi.")
    pdf.result_row("Ferritin", "66", "µg/L", "13 – 150 / Opt. 50-100",
                   "good", "Fonksiyonel optimal aralik içinde.")
    pdf.result_row("Transferrin Saturasyonu (hesaplanmis)", "~63%", "", "15 – 45% (Optimal)",
                   "high",
                   "129/204 x 100 = %63 — YÜKSEK! Optimal 15-45%. "
                   "Yüksek transferrin satürasyonu → asiri demir takviyesi veya hemokromatozis riski. "
                   "Diger hemokromatozis belirteci (demir+ferritin+saturasyon) ile birlikte degerlendir.")
    pdf.ln(2)
    pdf.alert_box("Transferrin Saturasyonu %63 — Hemokromatozis Riski?",
        ["Hesaplanan transferrin saturasyonu %63: Klinisyenler >45% degerini hemokromatozis",
         "taramas icin esik olarak kullanir.",
         "Olasi nedenler:",
         "  - Asiri demir takviyesi (en sik neden)",
         "  - Alkol kullaniml (karaciger ferritin salimini arttirir)",
         "  - Herediter hemokromatozis (HFE gen mutasyonu — özellikle Kuzey Avrupa kökeni)",
         "  - Akut hepatit veya karaciger hasari (bu hastada enzimler normal — uzak olasilik)",
         "Önerilen: Demir takviyesini sorgula. Daha önce yapilmamissa HFE gen testi degerlendir.",
         "Karaciger enzimleri normal oldugu için akut hasar düsük ihtimal."])

    # ══════════════════════════════════════════════════════════════════════════
    # SAYFA 5 — HEMATOLOJİ
    # ══════════════════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title("9. HEMATOLOJİ (TAM KAN SAYIMI)", color=C_PURPLE)

    cols = ["Test", "Sonuç", "Birim", "Referans", "Durum"]
    w    = [76, 22, 14, 32, 34]

    pdf.sub_title("9.1  Eritrosit Serisi")
    pdf.table_header(cols, w)
    pdf.result_row("RBC (Eritrosit)", "4.40", "10^6/µL", "3.50 – 5.00", "good")
    pdf.result_row("HGB (Hemoglobin)", "13.4", "g/dL", "12 – 16",
                   "good", "Yeterli. Fonksiyonel optimal >13 — bu deger hedefte.")
    pdf.result_row("HCT (Hematokrit)", "43", "%", "36 – 47", "good")
    pdf.result_row("MCV", "96.9", "fL", "80 – 100",
                   "warn",
                   "Yüksek tarafta (96.9). Makrositoz egiminde. Olasi nedenler: "
                   "B12/Folat eksikligi (bu raporda Folat düsük!), hipotiroid, alkol, ilaç etkisi.")
    pdf.result_row("MCH", "30.4", "pg", "27 – 34", "good")
    pdf.result_row("MCHC", "31.5", "g/dL", "30 – 36",
                   "warn", "Alt tarafta. Fonksiyonel optimal >33. Hafif hipokromi.")
    pdf.result_row("RDW", "14.2", "%", "11 – 16",
                   "warn",
                   "Yüksek tarafta (14.2). Eritrosit boyut heterojenitesi: Farkli büyüklükte "
                   "eritrositler var. Karma anemi (demir + B12/Folat eksikligi) ile uyumlu.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Not — Eritrosit: Karma Anemi Paterni?",
        ["MCV 96.9 (büyümekte) + MCHC 31.5 (düsük) + RDW 14.2 (yüksek): Bu üclü;",
         "hemoglobin normalde bile olsa karma anemi (hem demir hem B12/Folat bozuklugu) ile uyumlu.",
         "Ferritin 66 iyi, demir 129 iyi — ama folat 6.8 düsük-normal ve aktif B12 bilinmiyor.",
         "Öneri: Retikülosit + periferik yayma + aktif B12 (Holo-TC) + homosistein ile dogrula."],
        bg=C_YELLOW_BG)

    pdf.sub_title("9.2  Lökosit Serisi")
    pdf.table_header(cols, w)
    pdf.result_row("WBC (Lökosit)", "6.5", "10^3/µL", "4.00 – 10.00", "good")
    pdf.result_row("NEU# (Nötrofil)", "2.96", "10^3/µL", "2.00 – 7.00", "good")
    pdf.result_row("NEU%", "45.60", "%", "40 – 80", "good")
    pdf.result_row("LYM# (Lenfosit)", "2.7", "10^3/µL", "0.80 – 4.00", "good")
    pdf.result_row("LYM%", "41.7", "%", "10 – 50",
                   "good", "İyi lenfosit orani — immün sistem dengeli.")
    pdf.result_row("MONO# (Monosit)", "0.55", "10^3/µL", "0.12 – 1.20", "good")
    pdf.result_row("EOS# (Eozinofil)", "0.17", "10^3/µL", "0.02 – 0.50", "good")
    pdf.result_row("BASO# (Bazofil)", "0.10", "10^3/µL", "0.00 – 0.20", "good")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Not — NLR (Nötrofil/Lenfosit Orani)",
        ["NLR = 2.96 / 2.7 = 1.10  -->  Mükemmel! Hedef < 3.0.",
         "Bu deger inflamasyon ve stres yaniti açisindan cok iyi.",
         "CRP 0.5 ile birlikte: Kronik inflamasyon yok, immün sistem dengeli."],
        bg=C_GREEN_BG, title_color=C_GREEN)

    pdf.sub_title("9.3  Trombosit Parametreleri")
    pdf.table_header(cols, w)
    pdf.result_row("PLT (Trombosit)", "254", "10^3/µL", "100 – 400", "good")
    pdf.result_row("MPV", "9.4", "fL", "6 – 12", "good",
                   "Normal. Trombosit aktivasyonu normal — inflamasyon yok isareti.")
    pdf.result_row("PCT", "0.24", "%", "0.108 – 0.4", "good")
    pdf.result_row("PDW", "16.2", "%", "15 – 17", "good")

    # ══════════════════════════════════════════════════════════════════════════
    # SAYFA 6 — GENEL DEĞERLENDİRME
    # ══════════════════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title("10. GENEL DEĞERLENDİRME VE PATERN ANALİZİ", color=C_DARK_BLUE)

    pdf.sub_title("10.1  Güçlü / Mükemmel Bulgular")
    positives = [
        "CRP 0.5 mg/L — Sistemik inflamasyon yok; fonksiyonel optimal sağlanmis",
        "NLR 1.10 — İmmün sistem dengeli ve saglikli",
        "TSH 2.16 — Fonksiyonel tıpta tam optimal aralikta (1.0-2.5)",
        "ALT 20, AST 25, GGT 8 — Karaciger enzimleri mükemmel",
        "HDL 76 — Kardiyoprotektif; lipid oran analizi çok iyi (TC/HDL 2.96)",
        "Ferritin 66 — Demir deposu fonksiyonel optimal aralikta",
        "Albumin 45.4 — Beslenme durumu ve protein sentezi mükemmel",
        "Trigliserit 80 + NLR düsük — İnsülin direnci göstergesi yok",
    ]
    for item in positives:
        pdf.set_x(20)
        pdf.set_font("Arial", "", 8.5)
        pdf.set_text_color(*C_GREEN)
        pdf.cell(8, 5.5, "(+)")
        pdf.set_text_color(*C_TEXT)
        pdf.cell(0, 5.5, item, ln=True)

    pdf.ln(3)
    pdf.sub_title("10.2  Dikkat Gerektiren Alanlar")
    concerns = [
        ("CK 205 U/L — LAB ÜSTÜ",
         "En kritik anormal bulgu. Statin kullanimi, yogun egzersiz veya subklinik hipotiroid "
         "(FT3 ölcülmemis). CK-MB + ilaç sorgusu + FT3 öncelikli."),
        ("Transferrin Saturasyonu ~%63 — YÜKSEK",
         "Hesaplanan deger optimal sinirin (%45) belirgin üzerinde. Hemokromatozis veya asiri "
         "demir takviyesi sorgulanmali. HFE gen testi degerlendir."),
        ("Glukoz 71 — LAB REF ALTI",
         "74 mg/dL alt sinirin altinda. HbA1c 5.54 ile birlikte reaktif hipoglisemi veya "
         "glisemik variabilite paterni. OGTT veya CGM önerilir."),
        ("HbA1c 5.54% — Prediyabet Sinirina Yakin",
         "5.7% esigi 0.16 puan uzakta. 50 yas perimenopoz döneminde östrojen kaybinin etkisi. "
         "6 ayda bir izleme önerilir."),
        ("Vitamin B12 801 — LAB ÜSTÜ",
         "Referans üstü (>771). Takviye dozu gözden geçirilmeli. Aktif B12 bilinmiyor."),
        ("Folat 6.8 — Düsük-Normal",
         "Fonksiyonel optimal <10 µg/L. B12 yüksek + Folat düsük = homosistein artisi riski."),
        ("MCV 96.9 + RDW 14.2 + MCHC 31.5",
         "Karma anemi paterni (büyük hücre + hipokromi + heterojenite). B12/Folat ile iliskili."),
        ("LDL 133 — Sinir Degerinde",
         "Hesaplanmali LDL; direkt ölcüm ile dogrulama ve LDL alt gruplari önerilir."),
    ]
    for title, detail in concerns:
        pdf.set_x(20)
        pdf.set_font("Arial", "B", 8.5)
        pdf.set_text_color(*C_ORANGE)
        pdf.cell(8, 5.5, "(!)")
        pdf.set_font("Arial", "B", 8.5)
        pdf.cell(68, 5.5, title)
        pdf.set_font("Arial", "", 8.2)
        pdf.set_text_color(*C_TEXT)
        pdf.multi_cell(0, 5.2, detail)

    pdf.ln(3)
    pdf.sub_title("10.3  Bütüncül Patern Analizi")
    patterns = [
        ("Perimenopoz / Menopoz Fizyolojisi",
         "50 yas kadin: Östrojen kaybinin etkisi çok boyutlu.\n"
         "    LDL artisi (225/133): Östrojen LDL reseptör aktivitesini arttirir;\n"
         "    menopozda bu etki kaybolur. Bu nedenle LDL artisi bu yasta beklenen bir durumdur.\n"
         "    HbA1c artisi (5.54): Glisemik variabilite ve insülin duyarliliginin azalmasi.\n"
         "    Östradiol / FSH / LH bu raporda yok — hormonal durum belirsiz."),
        ("CK Yüksekligi ve Statin Uyarisi",
         "Kolesterol 225 — hekimin statin baslamis olmasi ihtimali yüksek.\n"
         "    Statin + CK yüksekligi = miyopati / rhabdomyoliz riski. Bu kombinasyon\n"
         "    mutlaka sorgulanmali. Subklinik hipotiroid da CK'yi yükseltir (FT3 eksik)."),
        ("B12 Yüksek + Folat Düsük + MCV Yüksek Normal",
         "Bu üçlü 'fonksiyonel B12 eksikligi' veya metilasyon bozukluğunu düsündürür.\n"
         "    Serum B12 yüksek olsa bile aktif B12 (Holo-TC) düsük olabilir.\n"
         "    Homosistein yüksek risk: Kardiyovasküler + nörolojik etki.\n"
         "    Metil-folat (5-MTHF) ve aktif B12 degerlendirilmeli."),
        ("İnflamasyon Profili Mükemmel",
         "CRP 0.5 + NLR 1.10 + MPV 9.4 + GGT 8: Dört belirteç birlikte degerlendirince\n"
         "    bu hasta sistemik inflamasyon açisindan üst çeyrek profilde yer aliyor.\n"
         "    Bu durum özellikle CK ve kolesterol yönetiminde avantaj saglar."),
    ]
    for pt_title, pt_text in patterns:
        pdf.set_font("Arial", "B", 9)
        pdf.set_text_color(*C_DARK_BLUE)
        pdf.cell(0, 6, f">>  {pt_title}", ln=True)
        pdf.set_font("Arial", "", 8.5)
        pdf.set_text_color(*C_TEXT)
        pdf.set_x(22)
        pdf.multi_cell(0, 5, pt_text)
        pdf.ln(1)

    # ══════════════════════════════════════════════════════════════════════════
    # SAYFA 7 — EYLEM PLANI
    # ══════════════════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title("11. ÖNCELİKLİ EYLEM PLANI", color=C_DARK_RED)

    pdf.set_font("Arial", "B", 9)
    pdf.set_text_color(*C_DARK_RED)
    pdf.cell(0, 6, "ACİL — Statin Kullaniyor mu? CK Takibi", ln=True)
    urgents = [
        "Statin ilaci kullanimi hekime sorulup sorgulanmali (Atorvastatin, Rosuvastatin vb.)",
        "CK-MB fraksiyonu: Kardiyak köken ekarte etmek için",
        "Troponin I/T: Akut kardiyak hasar ekarte (semptomsuzsa düsük risk ama dogrulanmali)",
        "Statin + CK>200: Miyopati protokolü — ilaç tatili veya doz azaltimi hekim karari",
        "FT3 ölçümü: Tiroid kaynakli CK artisi ekarte etmek için",
    ]
    for u in urgents:
        pdf.set_x(20)
        pdf.set_font("Arial", "B", 8.5)
        pdf.set_text_color(*C_DARK_RED)
        pdf.cell(6, 5.5, "!!")
        pdf.set_font("Arial", "", 8.5)
        pdf.set_text_color(*C_TEXT)
        pdf.cell(0, 5.5, u, ln=True)

    pdf.ln(4)
    pdf.set_font("Arial", "B", 9)
    pdf.set_text_color(*C_ORANGE)
    pdf.cell(0, 6, "KI SA VADE (1-4 hafta) — Eksik Test Tamamlama", ln=True)
    short = [
        "Homosistein: B12 yüksek + Folat düsük nedeniyle öncelikli",
        "Aktif B12 (Holo-Transkobalamin): Serum B12 yüksek ama aktif form bilinmiyor",
        "FT3 + Anti-TPO + Anti-TG: Tiroid tam paneli (CK yüksekligiyle iliskili)",
        "Vitamin D: Bu raporda yok — tümüyle eksik, degerlendirilmeli",
        "OGTT veya aclik insülini + HOMA-IR: Glukoz 71 + HbA1c 5.54 kombinasyonu için",
        "Östradiol + FSH + LH: Menopoz durumu belirlemek için (50 yas kadin)",
        "Direkt LDL veya LDL alt gruplari: Hesaplanmali LDL dogrulama",
    ]
    for s in short:
        pdf.set_x(20)
        pdf.set_font("Arial", "", 8.5)
        pdf.set_text_color(*C_ORANGE)
        pdf.cell(6, 5.5, "->")
        pdf.set_text_color(*C_TEXT)
        pdf.cell(0, 5.5, s, ln=True)

    pdf.ln(4)
    pdf.set_font("Arial", "B", 9)
    pdf.set_text_color(*C_MED_BLUE)
    pdf.cell(0, 6, "ORTA VADE (1-3 ay) — Optimizasyon ve İzleme", ln=True)
    medium = [
        "B12 takviyesi dozu gözden geçir (801 > ref üstü — doz azalt veya tatil planla)",
        "Folat artisi: Yesil yaprakli sebze, mercimek, kurubaklagil — metil-folat takviyesi",
        "Demir takviyesi kullaniyor mu sorgusu: Transferrin sat. %63 çok yüksek",
        "HFE gen testi (hemokromatozis): Transferrin sat >45% nedeniyle degerlendir",
        "Glisemik ritim takibi: CGM veya günde 2-3 ölcüm ile reaktif hipoglisemi izlemi",
        "Egzersiz programi: Aerobik + direnç (kardiyovasküler risk + HbA1c + HDL için)",
        "Anti-inflamatuvar beslenme: Omega-3, zerdeçal — LDL optimizasyonu",
    ]
    for m in medium:
        pdf.set_x(20)
        pdf.set_font("Arial", "", 8.5)
        pdf.set_text_color(*C_MED_BLUE)
        pdf.cell(6, 5.5, "->")
        pdf.set_text_color(*C_TEXT)
        pdf.cell(0, 5.5, m, ln=True)

    pdf.ln(4)
    pdf.set_font("Arial", "B", 9)
    pdf.set_text_color(*C_GREEN)
    pdf.cell(0, 6, "UZUN VADE (3-6 ay) — Kontrol ve Sürdürme", ln=True)
    long_term = [
        "CK tekrar ölcümü: Statin etkisi veya egzersiz protokolü sonrasi deger kontrolü",
        "HbA1c + Glukoz takibi: <5.0 hedefi için 6 ayda bir izleme",
        "Lipid profili: Direkt LDL + HDL + LDL alt gruplari — gerçek risk profili",
        "Vitamin D, Homosistein, aktif B12: 3 ay sonra müdahale sonuçlarini degerlendirme",
        "Kemik yogunlugu (DEXA): 50 yas kadin, menopoz dönemi — osteopeni/osteoporoz tarami",
        "Kortizol ritmi: Stres profili ve HPA ekseni — adrenal durumu degerlendirmesi",
    ]
    for lt in long_term:
        pdf.set_x(20)
        pdf.set_font("Arial", "", 8.5)
        pdf.set_text_color(*C_GREEN)
        pdf.cell(6, 5.5, "->")
        pdf.set_text_color(*C_TEXT)
        pdf.cell(0, 5.5, lt, ln=True)

    pdf.ln(5)
    pdf.section_title("12. EKSİK / ÖNERİLEN TEST PANELİ", color=C_PURPLE)
    missing = [
        ("FT3 (Serbest T3)",             "CK yüksekligi nedeniyle tiroid T3 bilinmeli (T4 normal ama T3?)"),
        ("Anti-TPO + Anti-TG",           "Otoimmün tiroid taramas"),
        ("Homosistein",                  "B12 yüksek + Folat düsük — metilasyon riski"),
        ("Aktif B12 (Holo-TC)",          "Serum B12 yüksek; fonksiyonel B12 durumu için"),
        ("Vitamin D (25-OH)",            "Bu raporda tamamen eksik"),
        ("HOMA-IR + Aclik Insülini",     "Glukoz 71 + HbA1c 5.54 — insülin direnci tarani"),
        ("Östradiol + FSH + LH",         "50 yas kadin — menopoz durumu belirle"),
        ("DHEA-SO4",                     "Adrenal rezerv + anti-aging profili"),
        ("CK-MB (izoenzim)",             "CK 205 — kardiyak ekarte"),
        ("HFE Gen Testi",                "Transferrin sat. %63 — herediter hemokromatozis riski"),
        ("Direkt LDL / LDL alt gruplari","Hesaplanmali LDL dogrulama + small dense LDL"),
        ("Vitamin B6",                   "Metilasyon döngüsü tamamlamak için B12/Folat ile birlikte"),
    ]
    pdf.set_fill_color(*C_LIGHT_BLUE)
    pdf.set_font("Arial", "B", 8)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(65, 6, " Test", fill=True)
    pdf.cell(113, 6, " Neden Gerekli", fill=True)
    pdf.ln()
    for i, (test, reason) in enumerate(missing):
        bg = C_GRAY_BG if i % 2 == 0 else C_WHITE
        pdf.set_fill_color(*bg)
        pdf.set_font("Arial", "B", 7.8)
        pdf.set_text_color(*C_PURPLE)
        pdf.cell(65, 5.5, f" {test}", fill=True)
        pdf.set_font("Arial", "", 7.8)
        pdf.set_text_color(*C_TEXT)
        pdf.cell(113, 5.5, f" {reason}", fill=True)
        pdf.ln()

    pdf.ln(5)
    pdf.set_fill_color(240, 240, 255)
    pdf.set_font("Arial", "B", 8)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 6, "  ÖNEMLİ NOT", fill=True, ln=True)
    pdf.set_font("Arial", "", 8)
    pdf.set_text_color(*C_TEXT)
    pdf.multi_cell(0, 5,
        "  Bu rapordaki tüm degerlendirmeler ve öneriler bilgi amaçlidir. Hiçbir takviye veya diyet\n"
        "  müdahalesi, yetkili bir saglik profesyoneli (hekim, eczaci, diyetisyen) tarafindan\n"
        "  onaylanmadan uygulanmamalidir. Laboratuvar verileri klinik bulgular, semptomlar ve\n"
        "  ayrintili hasta öyküsüyle birlikte degerlendirilmelidir.")

    pdf.output(OUTPUT)
    print(f"PDF olusturuldu: {OUTPUT}")


if __name__ == "__main__":
    build_report()
