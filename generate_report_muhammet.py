#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Hasta: MUHAMMET KARASU — Numune: 12.06.2026 (e-Nabız)
# Fonksiyonel Laboratuvar Analiz Raporu (önceki veri yok → trend analizi yapılmadı)

from fpdf import FPDF

FONT_PATH    = "/Library/Fonts/Arial Unicode.ttf"
FONT_BOLD    = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
FONT_REGULAR = "/System/Library/Fonts/Supplemental/Arial.ttf"
OUTPUT = "/Users/tugbakiymaz/Desktop/Literatur/HASTA ANALİZ RAPORLARI/MuhammetKarasu_Lab_Raporu_12062026.pdf"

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
        self.cell(0, 5, "Nevriye Tuğba Kıymaz | Fonksiyonel Lab Analiz Raporu | Muhammet Karasu · 12.06.2026", align="C")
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
    pdf.cell(0, 7, "Kaynak: e-Nabız / T.C. Sağlık Bakanlığı — Örnek Alım: 12.06.2026", ln=True)
    pdf.set_text_color(*C_TEXT)

    pdf.set_fill_color(*C_LIGHT_BLUE)
    pdf.rect(16, 60, 178, 44, "F")
    pdf.set_xy(20, 63)
    pdf.set_font("Arial", "B", 13)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 8, "Muhammet Karasu", ln=True)
    fields = [
        ("Doğum Tarihi / Yaş", "05.04.2001  ·  25 Yaşında"),
        ("Cinsiyet", "Erkek"),
        ("Numune Tarihi", "12.06.2026  ·  11:43"),
        ("Sağlık Tesisi", "İstanbul Prof. Dr. Cemil Taşcıoğlu Şehir Hastanesi"),
        ("Rapor Tarihi", "15.06.2026"),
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
        ("(!) DİKKAT GEREKEN\n    (fonksiyonel)", "9", C_ORANGE, (255, 245, 225)),
        ("(^) YÜKSEK / REF\n    ÜSTÜ", "7", C_RED,    C_RED_BG),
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
        "Baskın örüntü BÖBREK/ÜRİNER DİKKAT tablosu: kreatinin 1.24↑, üre 44↑, eGFR 80↓ + idrarda eritrosit 4 ve "
        "Blood (++) → mikroskopik hematüri, idrar dansitesi 1.032 (konsantre/kehribar). Yüksek-normal RBC/HCT ile "
        "birlikte en olası ortak payda DEHİDRATASYON/hemokonsantrasyon olsa da, hematüri tek başına dehidratasyonla "
        "açıklanamaz → böbrek taşı / glomerüler kaynak ekarte edilmeli. Buna yüksek-normal kalsiyum (10.3) + DÜŞÜK "
        "D vitamini (17.8) eşlik ediyor → PTH + iyonize Ca ile paratiroid/taş zemini değerlendirilmeli. İkinci dikkat: "
        "TSH 4.12 fonksiyonel üst (anti-TPO/FT4 önerilir). METABOLİK TABLO İYİ: HOMA-IR 1.14, TG/HDL 1.15, CRP 0.4.")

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
        "1.  Biyokimya Paneli (Glukoz/İnsülin, Lipid, Karaciğer, Böbrek, Mineral, Demir, Vitamin)",
        "2.  Tam İdrar Tetkiki (Mikroskopi ve Strip Analizi)",
        "3.  Hematoloji (Tam Kan Sayımı ve Diferansiyel)",
        "4.  Genel Değerlendirme, Patern Analizi ve Öncelikli Eylem Planı",
    ]
    for c in contents:
        pdf.set_x(20)
        pdf.set_font("Arial", "", 8.2)
        pdf.set_text_color(*C_TEXT)
        pdf.multi_cell(174, 5.2, c)

    # ── SAYFA 2 – BİYOKİMYA ──
    pdf.add_page()
    pdf.section_title("1. BİYOKİMYA PANELİ")

    pdf.sub_title("1.1  Glukoz Metabolizması ve İnsülin Direnci")
    pdf.table_header(cols, widths)
    pdf.result_row("Glukoz (Açlık)", "92", "mg/dL", "74 – 100", "warn", "—",
                   "Lab normal ama fonksiyonel optimalin (75–86) hafif üstünde — izole önemli değil, izlem.")
    pdf.result_row("İnsülin (Açlık)", "5", "mU/L", "1.9 – 23", "normal", "—",
                   "Fonksiyonel optimal (3–8) içinde — insülin duyarlılığı iyi.")
    pdf.result_row("C-Peptid", "1.17", "µg/L", "0.73 – 4.37", "normal", "—",
                   "Optimal (0.8–1.5) — pankreas beta hücre fonksiyonu dengeli.")
    pdf.result_row("HOMA-IR (hesaplanan)", "1.14", "—", "< 2.5", "normal", "—",
                   "(5 × 92)/405 = 1.14 → fonksiyonel optimal (< 1.5) içinde; insülin direnci YOK.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – Glukoz/İnsülin (GÜÇLÜ)",
        ["İnsülin 5, C-peptid 1.17 ve HOMA-IR 1.14 mükemmel: insülin direnci yok, beta hücre fonksiyonu dengeli.",
         "Açlık glukozu 92 fonksiyonel optimalin (75–86) hafif üstünde; ancak insülin ve TG/HDL düşük olduğundan",
         "metabolik açıdan endişe yaratmıyor — beslenme/sirkadiyen ritimle kolayca optimize edilebilir."],
        bg=C_GREEN_BG, title_color=C_GREEN)

    pdf.sub_title("1.2  Lipid Profili")
    pdf.table_header(cols, widths)
    pdf.result_row("Total Kolesterol", "174", "mg/dL", "< 200", "normal", "—",
                   "Fonksiyonel optimal (160–200) içinde.")
    pdf.result_row("LDL Kolesterol", "108", "mg/dL", "< 130", "warn", "—",
                   "Lab normal; fonksiyonel optimal < 100'ün hafif üstünde — kardiyovasküler risk yoksa kabul.")
    pdf.result_row("HDL Kolesterol", "54", "mg/dL", "> 40", "warn", "—",
                   "Lab iyi; erkek için fonksiyonel hedef > 60 — egzersiz/omega-3 ile yükseltilebilir.")
    pdf.result_row("Trigliserit", "62", "mg/dL", "< 150", "normal", "—",
                   "Mükemmel (fonksiyonel < 80). TG/HDL = 62/54 = 1.15 (hedef < 2) → insülin direnci yok.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – Lipid (GÜÇLÜ)",
        ["Trigliserit 62 ve TG/HDL 1.15 mükemmel — küçük-yoğun LDL (sdLDL) riski düşük, partikül kalitesi iyi.",
         "Total Kol/HDL = 174/54 = 3.2 (hedef < 3.5) kabul edilebilir. LDL ve HDL hafif fonksiyonel iyileştirme",
         "alanı: düzenli aerobik + direnç egzersizi ve omega-3 ile HDL > 60, LDL < 100 hedeflenebilir."],
        bg=C_GREEN_BG, title_color=C_GREEN)

    pdf.sub_title("1.3  Karaciğer Enzimleri ve Protein")
    pdf.table_header(cols, widths)
    pdf.result_row("ALT", "19", "U/L", "< 50", "normal", "—",
                   "Optimal (< 25) — karaciğer hücre sağlığı iyi, NAFLD bulgusu yok.")
    pdf.result_row("AST", "21", "U/L", "< 50", "normal", "—", "Optimal.")
    pdf.result_row("Albümin", "49.4", "g/L", "35 – 52", "normal", "—",
                   "4.94 g/dL — üst bantta, protein sentezi ve beslenme durumu iyi.")
    pdf.ln(2)

    pdf.sub_title("1.4  Böbrek Fonksiyon Testleri  (DİKKAT)")
    pdf.table_header(cols, widths)
    pdf.result_row("Kreatinin", "1.24", "mg/dL", "0.67 – 1.17", "high", "—",
                   "Referans ÜSTÜ. Kas kütlesi yüksek genç erkekte kısmen normal olabilir ama eGFR ve üre ile birlikte izlenmeli.")
    pdf.result_row("Üre", "44", "mg/dL", "17 – 43", "high", "—",
                   "Hafif yüksek (BUN ~20.5). Konsantre idrar (dansite 1.032) ile birlikte → prerenal/dehidratasyon lehine.")
    pdf.result_row("eGFR (CKD-EPI)", "80", "mL/dk/1.73", ">= 90", "low", "—",
                   "Referans ALTI. Yükselmiş kreatinin ile uyumlu; hidrasyon sonrası tekrarlanmalı.")
    pdf.result_row("Ürik Asit", "5.4", "mg/dL", "3.5 – 7.2", "normal", "—",
                   "Fonksiyonel optimal (erkek 4–6) içinde.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – Böbrek (ÖNCELİKLİ İZLEM)",
        ["Kreatinin 1.24 (yüksek) + üre 44 (yüksek) + eGFR 80 (düşük) üçlüsü; idrar dansitesi 1.032 ve kehribar",
         "renk ile birlikte en olası açıklama DEHİDRATASYON/hemokonsantrasyondur (yüksek-normal RBC/HGB/HCT destekler).",
         "ANCAK idrarda Blood (++) ve eritrosit 4 (mikroskopik hematüri) tek başına dehidratasyonla açıklanamaz.",
         "Öneri: bol sıvı alımı sonrası kreatinin + eGFR + tam idrar TEKRARI; idrar mikroskopisi ve spot idrar",
         "protein/kreatinin; hematüri devam ederse böbrek taşı/glomerüler kaynak için üroloji/nefroloji."],
        bg=C_RED_BG, title_color=C_RED)

    pdf.sub_title("1.5  Elektrolit ve Mineraller")
    pdf.table_header(cols, widths)
    pdf.result_row("Sodyum (Na)", "142", "mmol/L", "136 – 146", "normal", "—")
    pdf.result_row("Potasyum (K)", "4.5", "mmol/L", "3.5 – 5.1", "normal", "—")
    pdf.result_row("Klor (Cl)", "105", "mmol/L", "99 – 109", "normal", "—")
    pdf.result_row("Kalsiyum (Ca)", "10.3", "mg/dL", "8.8 – 10.6", "warn", "—",
                   "Üst-normal / fonksiyonel hedef (9.2–10.0) üstünde. Düşük D vitamini ile BİRLİKTE → PTH + iyonize Ca istenmeli.")
    pdf.result_row("Magnezyum", "2.2", "mg/dL", "1.6 – 2.6", "normal", "—",
                   "Fonksiyonel optimal (2.0–2.5) içinde (serum Mg hücre içini tam yansıtmaz).")
    pdf.ln(2)

    pdf.sub_title("1.6  Demir Metabolizması")
    pdf.table_header(cols, widths)
    pdf.result_row("Demir (serum)", "100", "µg/dL", "70 – 180", "normal", "—",
                   "Fonksiyonel optimal (80–130) içinde.")
    pdf.result_row("Ferritin", "147.1", "µg/L", "30 – 220", "normal", "—",
                   "Erkek için yeterli (75–150 bandı) — demir deposu iyi.")
    pdf.result_row("TDBK (Total)", "367", "µg/dL", "225 – 535", "normal", "—")
    pdf.result_row("UIBC", "267", "µg/dL", "155 – 355", "normal", "—")
    pdf.result_row("Transferrin Sat. (hesaplanan)", "%27", "—", "%20 – 45", "normal", "—",
                   "100/367 = %27 → fonksiyonel optimal (%25–35) içinde; demir dengesi sağlıklı, takviye gereksiz.")
    pdf.ln(2)

    pdf.sub_title("1.7  Vitamin Durumu  (DİKKAT)")
    pdf.table_header(cols, widths)
    pdf.result_row("25-OH Vitamin D", "17.8", "µg/L", "20 – 100", "low", "—",
                   "Referans ALTI — D vitamini YETERSİZLİĞİ (12–20 bandı). Fonksiyonel hedef 50–80. Replasman değerlendirilmeli.")
    pdf.result_row("Vitamin B12", "376", "ng/L", "178 – 1195", "warn", "—",
                   "Lab normal; fonksiyonel optimal (400–700) alt sınırının hafif altında — hayvansal protein ile yükseltilebilir.")
    pdf.result_row("Folat", "7.7", "µg/L", "3.1 – 19.9", "warn", "—",
                   "Lab normal; fonksiyonel optimal (> 10) altında — yeşil yapraklı sebze artırılmalı.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – Vitamin D / B Grubu",
        ["D vitamini 17.8 net yetersizlik bandında: kemik, bağışıklık, tiroid otoimmünitesi ve kas-iskelet için",
         "öncelikli. Yüksek-normal kalsiyum (10.3) ile birlikte olması, PTH + iyonize kalsiyum ölçümünü gerektirir",
         "(düşük D'de Ca genelde düşük olur; burada üst-normal olması paratiroid/taş zeminini düşündürür).",
         "B12 (376) ve folat (7.7) fonksiyonel banda yakın; MCV düşük-normal (makrositoz yok). Beslenme ile düzeltilir;",
         "istenirse homosistein ile metilasyon kapasitesi değerlendirilebilir."],
        bg=C_YELLOW_BG)

    # ── SAYFA 3 – İDRAR + HEMATOLOJİ ──
    pdf.add_page()
    pdf.section_title("2. TAM İDRAR TETKİKİ", color=(60, 90, 60))

    pdf.sub_title("2.1  Mikroskopi ve Strip Analizi")
    pdf.table_header(cols, widths)
    pdf.result_row("Eritrosit (mikroskopi)", "4", "/saha", "0 – 3", "high", "—",
                   "Referans ÜSTÜ — mikroskopik hematüri. Blood (++) ile birlikte değerlendirilmeli.")
    pdf.result_row("Blood (strip)", "Pozitif (++)", "", "Negatif", "high", "—",
                   "POZİTİF. Ağır egzersiz, konsantre idrar veya gerçek hematüri kaynaklı olabilir — tekrar şart.")
    pdf.result_row("Dansite", "1.032", "", "1.005 – 1.030", "high", "—",
                   "Hafif yüksek — konsantre idrar/dehidratasyon (kehribar renk ve yüksek üre ile uyumlu).")
    pdf.result_row("Lökosit (mikroskopi)", "0", "/saha", "0 – 4", "normal", "—")
    pdf.result_row("Lökosit Esteraz", "Negatif", "", "Negatif", "normal", "—", "Aktif idrar yolu enfeksiyonu bulgusu yok.")
    pdf.result_row("Nitrit", "Negatif", "", "Negatif", "normal", "—")
    pdf.result_row("Protein", "Negatif", "", "Negatif", "normal", "—", "Protein yok — glomerüler hasar lehine güçlü bulgu yok (yine de spot oran önerilir).")
    pdf.result_row("Glukoz / Keton", "Negatif", "", "Negatif", "normal", "—")
    pdf.result_row("pH", "6", "", "4 – 7", "normal", "—")
    pdf.result_row("Bilirubin / Urobilinojen", "Neg / Normal", "", "Neg / Normal", "normal", "—")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – İdrar (ÖNCELİKLİ)",
        ["Mikroskopik hematüri (eritrosit 4, Blood ++) + konsantre idrar (dansite 1.032, kehribar) tablosu.",
         "Protein, nitrit ve lökosit esteraz NEGATİF → aktif enfeksiyon/aşikar glomerüler hasar lehine güçlü kanıt yok.",
         "Genç erkekte ağır egzersiz strip kanını yanlış pozitif yapabilir; ancak böbrek taşı da düşünülmeli",
         "(üst-normal kalsiyum ve düşük D ile bağ kurulabilir). Bol sıvı + 1–2 hafta sonra TEKRAR idrar mikroskopisi;",
         "hematüri sürerse üroloji/nefroloji ve gerekirse görüntüleme (USG/BT) değerlendirmesi."],
        bg=C_RED_BG, title_color=C_RED)

    pdf.section_title("3. HEMATOLOJİ (TAM KAN SAYIMI)", color=(80, 30, 100))

    pdf.sub_title("3.1  Eritrosit Serisi")
    pdf.table_header(cols, widths)
    pdf.result_row("Eritrosit (RBC)", "5.8", "10^12/L", "4.3 – 5.7", "high", "—",
                   "Hafif referans üstü. Yüksek HCT/HGB ile birlikte → hemokonsantrasyon (dehidratasyon) olası.")
    pdf.result_row("Hemoglobin (HGB)", "16.0", "g/dL", "13.2 – 17.3", "normal", "—", "Üst-normal — anemi yok.")
    pdf.result_row("Hematokrit (HCT)", "48.5", "%", "40 – 52", "normal", "—", "Üst bantta; sıvı durumuyla ilişkili olabilir.")
    pdf.result_row("MCV", "83.7", "fL", "80 – 95", "warn", "—",
                   "Düşük-normal (fonksiyonel 85–92). Yüksek RBC + düşük-normal MCV → demir iyi olduğundan hafif talasemi taşıyıcılığı akılda tutulur.")
    pdf.result_row("MCH", "27.6", "pg", "25 – 34", "warn", "—", "Alt bantta (fonksiyonel 28–32) — MCV ile uyumlu.")
    pdf.result_row("MCHC", "33.0", "g/dL", "31 – 37", "normal", "—")
    pdf.result_row("RDW-CV", "12.6", "%", "11.2 – 15", "normal", "—", "Normal (anizositoz yok) → karışık eksiklik lehine değil.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Not – Eritrosit",
        ["Yüksek RBC (5.8) + yüksek-normal HGB/HCT + konsantre idrar → büyük olasılıkla DEHİDRATASYON kaynaklı",
         "hemokonsantrasyon; hidrasyon sonrası hemogram tekrarı ile netleşir.",
         "Düşük-normal MCV/MCH + normal RDW + iyi ferritin (147): demir eksikliği DEĞİL. İndeksler düşük seyrederse",
         "hafif talasemi taşıyıcılığı için Hb elektroforezi düşünülebilir (klinik olarak anemi yok, iyi huylu)."],
        bg=C_YELLOW_BG)

    pdf.sub_title("3.2  Lökosit ve Trombosit Serisi")
    pdf.table_header(cols, widths)
    pdf.result_row("Lökosit (WBC)", "6.24", "10^9/L", "3.8 – 10", "normal", "—", "Optimal (5–7.5) içinde.")
    pdf.result_row("Nötrofil # / %", "3.74 / 60", "", "1.78–5.38 / 45–78", "normal", "—")
    pdf.result_row("Lenfosit # / %", "1.79 / 28.7", "", "1.32–3.57 / 10–48", "normal", "—",
                   "NLR = 3.74/1.79 = 2.1 → fonksiyonel optimal (< 3) — sistemik inflamasyon yok.")
    pdf.result_row("Monosit # / %", "0.56 / 8.9", "", "0.3–0.82 / 3–12", "normal", "—")
    pdf.result_row("Eozinofil # / %", "0.12 / 1.9", "", "0.04–0.54 / 0.8–7", "normal", "—")
    pdf.result_row("Bazofil # / %", "0.03 / 0.5", "", "0.01–0.08 / 0.2–1.2", "normal", "—")
    pdf.result_row("Trombosit (PLT)", "324", "10^9/L", "150 – 400", "normal", "—")
    pdf.result_row("MPV", "11.7", "fL", "7.8 – 13", "warn", "—",
                   "Fonksiyonel üst (8–11). P-LCR yüksekliği ile birlikte büyük trombosit baskınlığı — CRP düşük olduğundan inflamatuvar değil.")
    pdf.result_row("P-LCR", "38.1", "%", "15 – 35", "high", "—",
                   "Referans üstü — büyük trombosit oranı yüksek; izole klinik anlamı sınırlı, izlem.")
    pdf.result_row("PCT", "0.38", "%", "0.15 – 0.4", "normal", "—", "Üst-normal.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Not – Lökosit / Trombosit",
        ["WBC ve diferansiyel dengeli; NLR 2.1 ve CRP 0.4 → aktif inflamasyon/enfeksiyon bulgusu yok.",
         "MPV ve P-LCR yüksekliği büyük trombosit baskınlığını gösterir; CRP düşük olduğundan inflamatuvar değil,",
         "izole önemi sınırlıdır — kontrol hemogramında izlem yeterlidir."],
        bg=(240, 248, 255))

    # ── SAYFA 4 – GENEL DEĞERLENDİRME ──
    pdf.add_page()
    pdf.section_title("4. GENEL DEĞERLENDİRME VE ÖNCELİKLİ EYLEM PLANI", color=C_DARK_BLUE)

    pdf.sub_title("4.1  Güçlü / Optimal Değerler")
    strengths = [
        "Mükemmel metabolik tablo: glukoz 92, insülin 5, HOMA-IR 1.14 → insülin direnci YOK",
        "İdeal lipid: trigliserit 62, TG/HDL 1.15, total kolesterol 174 — sdLDL riski düşük",
        "Düşük inflamasyon: CRP 0.4 ve NLR 2.1 — sistemik inflamasyon yok",
        "Karaciğer enzimleri optimal (ALT 19, AST 21); albümin üst bantta (sentez iyi)",
        "Demir durumu sağlıklı: ferritin 147, transferrin satürasyonu %27 — takviye gereksiz",
        "Anemi yok (HGB 16, RDW 12.6); lökosit serisi sakin; FT3 (3.63) iyi",
    ]
    for item in strengths:
        pdf.set_x(18)
        pdf.set_font("Arial", "", 8.5)
        pdf.set_text_color(*C_GREEN)
        pdf.cell(5, 5.5, "(+)")
        pdf.set_text_color(*C_TEXT)
        pdf.multi_cell(0, 5.5, item)
    pdf.ln(2)

    pdf.sub_title("4.2  Dikkat Gerektiren Alanlar (öncelik sırasıyla)")
    concerns = [
        ("Böbrek/üriner: kreatinin 1.24↑, üre 44↑, eGFR 80↓ + hematüri", "En yüksek öncelik; dehidratasyon mu gerçek patoloji mi → hidrasyon sonrası tekrar"),
        ("İdrarda Blood (++) + eritrosit 4 (mikroskopik hematüri)", "Böbrek taşı/glomerüler kaynak ekarte edilmeli; üroloji/nefroloji"),
        ("D vitamini yetersizliği (17.8)", "Replasman + güneş; kemik/bağışıklık/tiroid için öncelikli"),
        ("Yüksek-normal kalsiyum (10.3) + düşük D", "PTH + iyonize Ca → paratiroid/taş zemini değerlendirmesi"),
        ("TSH 4.12 (fonksiyonel üst)", "Anti-TPO + Anti-TG + FT4 ile erken Hashimoto/subklinik ekartasyonu"),
        ("Düşük-normal MCV/MCH + yüksek RBC", "Demir iyi → hidrasyon sonrası tekrar; sürerse Hb elektroforezi"),
        ("B12 376 + Folat 7.7 (fonksiyonel düşük)", "Beslenme ile yükselt; istenirse homosistein"),
    ]
    for title, detail in concerns:
        pdf.set_x(18)
        pdf.set_font("Arial", "B", 8.5)
        pdf.set_text_color(*C_ORANGE)
        pdf.cell(5, 5.5, "(!)")
        pdf.set_font("Arial", "B", 7.6)
        pdf.cell(82, 5.5, title)
        pdf.set_font("Arial", "", 7.6)
        pdf.set_text_color(*C_TEXT)
        pdf.multi_cell(0, 5.5, detail)

    pdf.section_title("4.3  Bütüncül Patern Analizi", color=C_DARK_BLUE)
    patterns = [
        ("Böbrek/Üriner Dikkat + Olası Dehidratasyon (ANA PATERN)",
         "Kreatinin 1.24 + üre 44 + eGFR 80 + idrar dansitesi 1.032 (kehribar) + yüksek-normal RBC/HGB/HCT:\n"
         "    tablo büyük olasılıkla DEHİDRATASYON/hemokonsantrasyon (prerenal) ile uyumludur. Ancak idrarda\n"
         "    Blood (++) ve eritrosit 4 (mikroskopik hematüri) tek başına bununla açıklanamaz → hidrasyon sonrası\n"
         "    kreatinin/eGFR/idrar TEKRARI; hematüri sürerse böbrek taşı/glomerüler kaynak araştırılmalı."),
        ("Yüksek-normal Kalsiyum + Düşük D Vitamini → Paratiroid/Taş Zemini",
         "Düşük D vitamininde (17.8) kalsiyum genelde düşük beklenirken burada üst-normal (10.3) olması dikkat\n"
         "    çekicidir. Primer hiperparatiroidi hem yüksek kalsiyum hem böbrek taşı/hematüri yapabilir; bu da\n"
         "    renal bulgularla bağlantılı olabilir. PTH + iyonize kalsiyum + 24 saatlik idrar kalsiyumu önerilir."),
        ("Erken Tiroid Yavaşlama Eğilimi",
         "TSH 4.12 fonksiyonel optimalin (1–2) belirgin üstünde, subklinik hipotiroidi sınırına yakın; FT3 (3.63)\n"
         "    iyi ama FT4 ve antikorlar bilinmiyor. Düşük D vitamini otoimmün tiroidite zemin hazırlayabilir →\n"
         "    Anti-TPO, Anti-TG ve FT4 ile erken Hashimoto/konversiyon durumu netleştirilmeli."),
        ("Hemokonsantrasyon + Düşük-normal Eritrosit İndeksleri",
         "Yüksek RBC (5.8) + düşük-normal MCV (83.7)/MCH (27.6) + normal RDW (12.6): demir deposu iyi (ferritin 147)\n"
         "    olduğundan demir eksikliği değil. En olası neden hemokonsantrasyon; indeksler hidrasyon sonrası da düşükse\n"
         "    hafif talasemi taşıyıcılığı için Hb elektroforezi düşünülebilir (klinik anemi yok, iyi huylu)."),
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

    pdf.section_title("4.4  ÖNCELİKLİ EYLEM PLANI", color=(80, 0, 80))
    pdf.set_font("Arial", "B", 9)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 6, "ACİL / KISA VADE (1-4 hafta)", ln=True)
    urgent = [
        "Hidrasyonu artır (yeterli günlük su); konsantre idrar + yüksek üre/kreatinin büyük olasılıkla bununla ilişkili",
        "1-2 hafta bol sıvı sonrası: kreatinin + eGFR + üre + TAM İDRAR tekrarı; idrar mikroskopisi + spot idrar protein/kreatinin",
        "Hematüri (Blood ++ / eritrosit 4) tekrarda sürerse: üroloji/nefroloji + gerekirse görüntüleme (USG)",
        "Yüksek-normal Ca (10.3) + düşük D için: PTH + iyonize kalsiyum istenmeli (paratiroid/taş ekartasyonu)",
        "D vitamini eksikliği (17.8): hekim önerisiyle D3 replasmanı + güneş ışığı",
    ]
    for u in urgent:
        pdf.set_x(20); pdf.set_font("Arial", "", 8.3); pdf.set_text_color(*C_RED)
        pdf.cell(5, 5.5, "→"); pdf.set_text_color(*C_TEXT); pdf.multi_cell(0, 5.5, u)
    pdf.ln(2)
    pdf.set_font("Arial", "B", 9); pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 6, "ORTA VADE (1-3 ay)", ln=True)
    medium = [
        "Tiroid: FT4 + Anti-TPO + Anti-TG (TSH 4.12 fonksiyonel yüksek); selenyum içeren beslenme",
        "Hemogram: hidrasyon sonrası tekrar; RBC/MCV düşük-normal sürerse Hb elektroforezi düşün",
        "B12/folat: hayvansal protein + yeşil yapraklı sebze; gerekirse homosistein ile metilasyon",
        "Lipid ince ayarı: düzenli aerobik + direnç egzersizi ve omega-3 ile HDL > 60, LDL < 100 hedefi",
        "Böbrek taşı riski: idrar pH/sitrat/oksalat ve yeterli sıvı + magnezyum/sitrat odaklı beslenme",
    ]
    for m in medium:
        pdf.set_x(20); pdf.set_font("Arial", "", 8.3); pdf.set_text_color(*C_ORANGE)
        pdf.cell(5, 5.5, "→"); pdf.set_text_color(*C_TEXT); pdf.multi_cell(0, 5.5, m)
    pdf.ln(2)
    pdf.set_font("Arial", "B", 9); pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 6, "UZUN VADE (3-6 ay)", ln=True)
    long_term = [
        "Renal panel tekrar (hedef: eGFR > 90, kreatinin < 1.1, üre normal, hematüri kaybolması)",
        "D vitamini hedef 50-80 µg/L; kalsiyum-PTH dengesi kontrolü",
        "TSH hedef 1-2; B12 > 400, folat > 10; metabolik kazanımların korunması (TG/HDL < 2)",
    ]
    for lt in long_term:
        pdf.set_x(20); pdf.set_font("Arial", "", 8.3); pdf.set_text_color(*C_GREEN)
        pdf.cell(5, 5.5, "→"); pdf.set_text_color(*C_TEXT); pdf.multi_cell(0, 5.5, lt)

    pdf.section_title("4.5  TAKVİYE / BESLENME ÖNERİLERİ ÖZET (kök-neden odaklı)", color=(50, 70, 100))
    supps = [
        ("Su / Hidrasyon", "Düzenli yeterli günlük sıvı", "Üre/kreatinin/dansite normalizasyonu, taş önleme"),
        ("D3 Vitamini", "Hekim önerisiyle replasman + güneş", "D hedefi 50–80; kemik, bağışıklık, tiroid"),
        ("Vitamin K2", "D vitamini ile birlikte", "Kalsiyumu kemiğe yönlendirme (damar değil)"),
        ("Magnezyum", "Yeşil yaprak, kuruyemiş, tohum", "D kofaktörü, idrar sitratı (taş), kas-tiroid"),
        ("B12 + Folat", "Hayvansal protein, yeşil yapraklı", "Fonksiyonel banda çıkarma (B12 > 400, folat > 10)"),
        ("Omega-3 (EPA+DHA)", "Yağlı balık / balık yağı", "HDL, genel kardiyo-koruma, inflamasyon"),
        ("Selenyum", "Brezilya cevizi, deniz ürünü", "Tiroid T4→T3 dönüşümü, antioksidan"),
        ("Demir takviyesi", "GEREKMEZ (ferritin/satürasyon yeterli)", "Gereksiz demir yükünden kaçınma"),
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
        "  Böbrek/üriner bulgular (kreatinin/eGFR + hematüri) hekim gözetiminde önceliklidir; öncelikle hidrasyon\n"
        "  sonrası tekrar testleri ile değerlendirilmeli. Önceki tahlil verisi bulunmadığından trend (iyileşme)\n"
        "  analizi yapılmamıştır; kontrol testleriyle izlenmelidir.")

    pdf.output(OUTPUT)
    print(f"PDF oluşturuldu: {OUTPUT}")


if __name__ == "__main__":
    build_report()
