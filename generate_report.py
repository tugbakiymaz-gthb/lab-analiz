#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from fpdf import FPDF
FONT_PATH = "/Library/Fonts/Arial Unicode.ttf"
FONT_BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
FONT_REGULAR = "/System/Library/Fonts/Supplemental/Arial.ttf"
OUTPUT = "/Users/tugbakiymaz/Desktop/Literatur/TK_Lab_Raporu_15042026.pdf"

# ── renk paleti ──────────────────────────────────────────────────────────────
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
        self.add_font("ArialUni", "", FONT_PATH, uni=True)
        self.set_margins(16, 20, 16)

    # ── sayfa başlığı ────────────────────────────────────────────────────────
    def header(self):
        if self.page_no() == 1:
            return
        self.set_font("Arial", "B", 7)
        self.set_text_color(*C_MED_BLUE)
        self.cell(0, 5, "Nevriye Tuğba Kıymaz | Fonksiyonel Lab Analiz Raporu | 15.04.2026", align="C")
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

    # ── yardımcı metodlar ────────────────────────────────────────────────────
    def colored_rect(self, x, y, w, h, fill_color, radius=0):
        self.set_fill_color(*fill_color)
        self.rect(x, y, w, h, "F")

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

    def info_line(self, label, value, bold_value=False):
        self.set_font("Arial", "B", 8.5)
        self.set_text_color(*C_DARK_BLUE)
        self.cell(55, 5.5, label + ":", ln=False)
        self.set_font("Arial", "B" if bold_value else "", 8.5)
        self.set_text_color(*C_TEXT)
        self.cell(0, 5.5, value, ln=True)

    def result_row(self, test, result, unit, ref, status, note="", prev=""):
        """
        status: 'normal' | 'low' | 'high' | 'warn' | 'improve'
        """
        color_map = {
            "normal":  (C_WHITE,    C_TEXT),
            "low":     (C_RED_BG,   C_RED),
            "high":    (C_RED_BG,   C_RED),
            "warn":    (C_YELLOW_BG, C_ORANGE),
            "improve": (C_GREEN_BG, C_GREEN),
        }
        bg, fg = color_map.get(status, (C_WHITE, C_TEXT))

        row_h = 6
        x0 = self.get_x()
        y0 = self.get_y()
        self.set_fill_color(*bg)
        self.rect(x0, y0, 178, row_h, "F")

        col_widths = [72, 20, 14, 30, 18, 24]
        data = [test, result, unit, ref, prev, ""]
        fonts = ["", "B", "", "", "", ""]
        colors = [C_TEXT, fg, C_TEXT, C_TEXT, C_TEXT, C_TEXT]

        self.set_y(y0)
        self.set_x(x0)
        for i, (w, d, f, c) in enumerate(zip(col_widths, data, fonts, colors)):
            self.set_font("Arial", f, 7.8)
            self.set_text_color(*c)
            self.cell(w, row_h, f" {d}", border=0)

        # durum etiketi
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
            self.cell(0, 4.5, f"  >> {note}", ln=True)

        # ince ayırıcı çizgi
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
        self.set_fill_color(*bg)
        x0, y0 = self.get_x(), self.get_y()
        # Alan hesabı için önce yüksekliği bul
        h = 7 + len(lines) * 5.5 + 4
        self.rect(x0, y0, 178, h, "F")
        self.set_font("Arial", "B", 9)
        self.set_text_color(*title_color)
        self.cell(0, 7, f"  {title}", ln=True)
        self.set_font("Arial", "", 8.2)
        self.set_text_color(*C_TEXT)
        for line in lines:
            self.cell(0, 5.5, f"    {line}", ln=True)
        self.ln(3)

    def bullet(self, text, color=C_TEXT, indent=5, bold=False):
        self.set_x(self.get_x() + indent)
        self.set_font("Arial", "B" if bold else "", 8.5)
        self.set_text_color(*color)
        self.multi_cell(0, 5, f"• {text}")
        self.set_text_color(*C_TEXT)


# ─────────────────────────────────────────────────────────────────────────────
def build_report():
    pdf = ReportPDF()

    # ══════════════════════════════════════════════════════════════════════════
    # SAYFA 1 – KAPAK
    # ══════════════════════════════════════════════════════════════════════════
    pdf.add_page()

    # Başlık banner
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
    pdf.cell(0, 7, "Ahenk Laboratuvarı — Örnek Alım: 15.04.2026", ln=True)
    pdf.set_text_color(*C_TEXT)

    # Hasta bilgi kartı
    pdf.set_xy(16, 60)
    pdf.set_fill_color(*C_LIGHT_BLUE)
    pdf.rect(16, 60, 178, 38, "F")
    pdf.set_xy(20, 63)
    pdf.set_font("Arial", "B", 13)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 8, "Nevriye Tuğba Kıymaz", ln=True)
    pdf.set_x(20)
    pdf.set_font("Arial", "", 9)
    pdf.set_text_color(*C_TEXT)
    fields = [
        ("Doğum Tarihi / Yaş", "09.05.1983  ·  42 Yaşında"),
        ("Cinsiyet", "Kadın"),
        ("Numune Tarihi", "15.04.2026"),
        ("İstemi Yapan Doktor", "Dr. Deniz Şimşek"),
        ("Rapor Baskı Tarihi", "24.04.2026"),
    ]
    for label, val in fields:
        pdf.set_x(20)
        pdf.set_font("Arial", "B", 8.5)
        pdf.set_text_color(*C_DARK_BLUE)
        pdf.cell(52, 5, label + ":", ln=False)
        pdf.set_font("Arial", "", 8.5)
        pdf.set_text_color(*C_TEXT)
        pdf.cell(0, 5, val, ln=True)

    # Özet kutuları
    pdf.set_xy(16, 106)
    pdf.set_font("Arial", "B", 9)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 6, "RAPOR ÖZETİ", ln=True)

    boxes = [
        ("(!) DİKKAT GEREKEN\n    DEĞERLER", "8", C_ORANGE, (255, 245, 225)),
        ("(v) DÜŞÜK / REF ALTI\n    DEĞERLER", "3", C_RED,    C_RED_BG),
        ("(+) ÖNCEKİYE GÖRE\n    İYİLEŞME", "7", C_GREEN,   C_GREEN_BG),
        ("(N) NORMAL SINIRDA\n    DEĞERLER", "Cogunluk", C_MED_BLUE, C_LIGHT_BLUE),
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
        pdf.set_text_color(*fg)
        pdf.multi_cell(38, 4, title, align="C")
        x_start += 45
    pdf.set_text_color(*C_TEXT)

    # Kapak uyarısı
    pdf.set_xy(16, 148)
    pdf.set_fill_color(255, 248, 220)
    pdf.rect(16, 148, 178, 16, "F")
    pdf.set_xy(19, 150)
    pdf.set_font("Arial", "B", 8)
    pdf.set_text_color(*C_ORANGE)
    pdf.cell(0, 5, "YASAL UYARI", ln=True)
    pdf.set_x(19)
    pdf.set_font("Arial", "", 7.5)
    pdf.set_text_color(*C_TEXT)
    pdf.multi_cell(172, 4.5,
        "Bu rapor fonksiyonel tıp/metabolik tıp perspektifinden hazırlanmış bir bilgi dokümanıdır. "
        "Tıbbi teşhis, tedavi veya ilaç reçetesi niteliği taşımaz. Tüm kararlar için "
        "hekiminize danışınız.")

    # İçindekiler
    pdf.set_xy(16, 172)
    pdf.set_font("Arial", "B", 9)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 6, "İÇİNDEKİLER", ln=True)
    contents = [
        "1.  Biyokimya Paneli (Glukoz Metabolizması, Lipidler, Karaciğer, Böbrek, Elektrolitler, Mineraller)",
        "2.  Hormon Paneli (İnsülin Direnci, Tiroid, Kortizon, Vitamin D, B12, Ferritin)",
        "3.  Hematoloji (Tam Kan Sayımı, Diferansiyel, Trombosit Parametreleri)",
        "4.  Eser Element, Toksik Metal ve İdrar Analizi",
        "5.  İmmünoloji (IgA, Anti-Transglutaminaz, Anti-Gliadin)",
        "6.  Genel Değerlendirme, Patern Analizi ve Öncelikli Eylem Planı",
    ]
    for c in contents:
        pdf.set_x(20)
        pdf.set_font("Arial", "", 8.5)
        pdf.set_text_color(*C_TEXT)
        pdf.cell(0, 5.5, c, ln=True)

    # ══════════════════════════════════════════════════════════════════════════
    # SAYFA 2 – BİYOKİMYA
    # ══════════════════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title("1. BİYOKİMYA PANELİ")

    # --- Glukoz Metabolizması ---
    pdf.sub_title("1.1  Glukoz Metabolizması ve HbA1c")
    cols = ["Test", "Sonuç", "Birim", "Referans Aralığı", "Önceki", "Durum"]
    widths = [72, 20, 14, 30, 18, 24]
    pdf.table_header(cols, widths)
    pdf.result_row("Glukoz (Açlık)", "89", "mg/dL", "70 – 100", "normal", "84", "")
    pdf.result_row("HbA1c (DCCT)", "5.30", "%", "3.5 – 5.7", "normal", "5.09", "")
    pdf.result_row("HbA1c eAG (ADAG)", "105", "mg/dL", "—", "normal", "100", "")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – Glukoz",
        ["Glukoz ve HbA1c referans sınırları içinde olmakla birlikte HbA1c 5.30 ile hafif artış trendinde",
         "(önceki 5.09). Fonksiyonel tıpta HbA1c için optimal hedef <5.0'dır.",
         "HOMA-IR 2.7 ile insülin direnci varlığı (bkz. Hormon bölümü) birlikte düşünüldüğünde",
         "glikemik yük kontrolüne devam edilmesi önerilir."],
        bg=(240, 248, 255))

    # --- Lipid Profili ---
    pdf.sub_title("1.2  Lipid Profili")
    pdf.table_header(cols, widths)
    pdf.result_row("Total Kolesterol", "170", "mg/dL", "< 200", "normal", "186", "")
    pdf.result_row("HDL Kolesterol", "49", "mg/dL", "> 59 (optimal)",
                   "warn",
                   "50",
                   "Fonksiyonel optimal >65. Düşük HDL → ters kolesterol transportu azalmış, kardiyovasküler risk artar.")
    pdf.result_row("LDL Kolesterol (Direkt)", "120", "mg/dL", "< 130", "normal", "125", "")
    pdf.result_row("Trigliserit", "79", "mg/dL", "< 150", "normal", "84", "")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – Lipid",
        ["HDL 49: Lab referansının altında (<50 eşiğinde), fonksiyonel optimal (~65+) için uzak.",
         "Trigliserit/HDL oranı = 79/49 = 1.6 → <2 hedefi sağlanmış, iyi işaret.",
         "Total Kolesterol/HDL = 170/49 = 3.47 → <3.5 optimal, sınırda.",
         "HDL artırma stratejileri: Düzenli aerobik egzersiz, omega-3, niasin, trans yağ azaltımı."],
        bg=(255, 250, 235))

    # --- Karaciğer Enzimleri ---
    pdf.sub_title("1.3  Karaciğer Enzimleri")
    pdf.table_header(cols, widths)
    pdf.result_row("AST (SGOT)", "20", "U/L", "< 32",
                   "improve", "58",
                   "Önceki değer 58 iken 20'ye dramatik normalizasyon — karaciğer iyileşmesi.")
    pdf.result_row("ALT (SGPT)", "32", "U/L", "< 33",
                   "improve", "109",
                   "Önceki değer 109 iken 32'ye çarpıcı düşüş — çok olumlu gelişme.")
    pdf.result_row("ALP (Alkalen Fosfataz)", "47", "U/L", "35 – 104", "normal", "46", "")
    pdf.result_row("GGT", "13", "U/L", "< 36", "normal", "13", "")
    pdf.result_row("LDH", "207", "U/L", "0 – 250", "normal", "201", "")
    pdf.result_row("CK (Kreatin Kinaz)", "87", "U/L", "0 – 180", "normal", "77", "")
    pdf.result_row("Total Bilirubin", "0.32", "mg/dL", "< 1", "normal", "0.24", "")
    pdf.result_row("Direkt Bilirubin", "0.16", "mg/dL", "< 0.4", "normal", "0.12", "")
    pdf.result_row("Amilaz", "68", "U/L", "28 – 100", "normal", "82", "")
    pdf.result_row("Lipaz", "38", "U/L", "13 – 60", "normal", "41", "")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – Karaciğer",
        ["AST 58→20 ve ALT 109→32: Önceki dönemde hepatosellüler stres mevcut, şimdi tam normalizasyon.",
         "Bu düzelme uygulanan beslenme/yaşam tarzı değişikliğinin en güçlü kanıtı.",
         "CRP 1.2 ile düşük gradlı inflamasyon devam etmekte; karaciğer yükü azalırsa CRP de düşer.",
         "Fonksiyonel tıpta ALT için optimal <25 U/L hedeflenir — hafif izleme önerilir."],
        bg=(230, 248, 236))

    # ══════════════════════════════════════════════════════════════════════════
    # SAYFA 3 – BİYOKİMYA devam
    # ══════════════════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title("1. BİYOKİMYA PANELİ — devam")

    # --- Böbrek Fonksiyon ---
    pdf.sub_title("1.4  Böbrek Fonksiyon Testleri")
    cols = ["Test", "Sonuç", "Birim", "Referans Aralığı", "Önceki", "Durum"]
    widths = [72, 20, 14, 30, 18, 24]
    pdf.table_header(cols, widths)
    pdf.result_row("BUN (Kan Üre Azotu)", "7", "mg/dL", "6 – 20", "normal", "9", "")
    pdf.result_row("Üre", "16", "mg/dL", "17 – 49",
                   "low", "20",
                   "Sınır altı. Düşük protein alımı veya karaciğer üre sentezi azalması düşünülmeli.")
    pdf.result_row("Kreatinin", "0.81", "mg/dL", "0.50 – 0.90", "normal", "0.74", "")
    pdf.result_row("tGFH (eGFR)", "89", "mL/dk/1.73m²", "≥90 (G1 Normal)",
                   "warn", "100",
                   "G2 kategorisi: Hafif azalmış (60-89). Önceki 100 (G1 normal) idi — düşüş trendi.")
    pdf.result_row("Ürik Asit", "5.3", "mg/dL", "2.4 – 5.7", "normal", "5.0", "")
    pdf.result_row("Total Protein", "71.9", "g/L", "64 – 83", "normal", "69.2", "")
    pdf.result_row("Albumin", "42.3", "g/L", "35.0 – 52.0", "normal", "44.0", "")
    pdf.result_row("Kreatinin, İdrar (Spot)", "130", "mg/dL", "15 – 278", "normal", "57",
                   "Önceki 57'den 130'a yükselmiş — hidrasyon durumu veya kas dönüşümündeki değişim.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – Böbrek",
        ["eGFR 100→89: G1'den G2'ye geçiş. Tek ölçümde kesin karar verilmez; 3 aylık kontrolde",
         "tekrar değerlendirilmesi önerilir. Yeterli hidrasyon ve tuz kısıtlaması koruyucudur.",
         "Düşük üre (16): Protein alımının yeterliliği sorgulanmalı — HOMA-IR ile birlikte",
         "düşündüğünde besin kalitesi protokolü gözden geçirilmeli."],
        bg=(255, 248, 235))

    # --- Elektrolitler ---
    pdf.sub_title("1.5  Elektrolitler")
    pdf.table_header(cols, widths)
    pdf.result_row("Kalsiyum (Ca)", "9.2", "mg/dL", "8.6 – 10.0", "normal", "9.1", "")
    pdf.result_row("Magnezyum (Mg) — Serum", "1.9", "mg/dL", "1.6 – 2.6", "normal", "2.0", "")
    pdf.result_row("Sodyum (Na)", "140", "mmol/L", "136 – 145", "normal", "139", "")
    pdf.result_row("Potasyum (K)", "4.8", "mmol/L", "3.5 – 5.1", "normal", "4.5", "")
    pdf.ln(2)

    # --- Demir Metabolizması ---
    pdf.sub_title("1.6  Demir Metabolizması")
    pdf.table_header(cols, widths)
    pdf.result_row("Demir (Fe)", "100", "µg/dL", "37 – 145",
                   "improve", "56",
                   "Demir 56→100: Belirgin artış. Takviye veya beslenme düzenlemesi etkisi.")
    pdf.result_row("TIBC (Total Demir Bağlama)", "316", "µg/dL", "250 – 425", "normal", "274", "")
    pdf.result_row("Transferrin Satürasyon", "32", "%", "15 – 45",
                   "improve", "20",
                   "Transferrin satürasyonu 20→32: Demir depolarının dolduğunun işareti.")
    pdf.result_row("UIBC", "216", "", "—", "normal", "218", "")
    pdf.ln(2)

    # --- İnflamasyon ---
    pdf.sub_title("1.7  İnflamasyon ve Oksidatif Stres Belirteçleri")
    pdf.table_header(cols, widths)
    pdf.result_row("CRP (C-Reaktif Protein)", "1.2", "mg/L", "< 5",
                   "warn", "1.2",
                   "Lab referansı normal. Fonksiyonel optimal <1.0 mg/L. Düşük gradlı inflamasyon.")
    pdf.result_row("Seruloplazmin", "0.23", "g/L", "0.16 – 0.45", "normal", "0.20", "")
    pdf.result_row("Bakır (Cu)", "96", "µg/dL", "77 – 206", "normal", "89", "")
    pdf.result_row("G6PD", "10.6", "U/g Hb", "7 – 20.5", "normal", "13.2", "")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Not – CRP ve İnflamasyon",
        ["CRP 1.2 mg/L: Lab referansına göre normal, ancak fonksiyonel tıp perspektifinde",
         "optimal <1.0 mg/L'dir. Karaciğer enzimleri normalizasyonu ile birlikte inflamasyonun",
         "azaldığı söylense de tam optimale ulaşmak için anti-inflamatuvar beslenmeye devam.",
         "Omega-3, zerdeçal (kurkumin) ve antioksidan yük artırılabilir."],
        bg=(255, 250, 235))

    # ══════════════════════════════════════════════════════════════════════════
    # SAYFA 4 – HORMON
    # ══════════════════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title("2. HORMON PANELİ", color=C_MED_BLUE)

    cols = ["Test", "Sonuç", "Birim", "Referans Aralığı", "Önceki", "Durum"]
    widths = [72, 20, 14, 30, 18, 24]

    # --- İnsülin Direnci ---
    pdf.sub_title("2.1  İnsülin Direnci (HOMA-IR)")
    pdf.table_header(cols, widths)
    pdf.result_row("İnsülin Açlık", "12.5", "mU/L", "2.6 – 24.9", "normal", "12.9", "")
    pdf.result_row("HOMA-IR", "2.7", "İndeks", "< 2.5",
                   "high",
                   "2.7",
                   "İnsülin direnci eşiğinin üzerinde. Önceki değerle aynı — düzelme yok.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – İnsülin Direnci",
        ["HOMA-IR 2.7: Klinisyenler genellikle >2.5 değeri insülin direnci başlangıcı olarak kabul eder.",
         "İki ölçümde (Eylül 2025 ve Nisan 2026) aynı = değişim yok. Müdahale gerekli.",
         "Öneriler: Düşük glisemik indeksli beslenme, aralıklı oruç protokolü, dirençli nişasta artırımı,",
         "Magnezyum takviyesi (insülin reseptör aktivitesi için), düzenli yürüyüş/egzersiz.",
         "HbA1c 5.30 ile birlikte değerlendirildiğinde erken metabolik sendrom riski söz konusu."],
        bg=C_RED_BG, title_color=C_RED)

    # --- Tiroid ---
    pdf.sub_title("2.2  Tiroid Fonksiyonları")
    pdf.table_header(cols, widths)
    pdf.result_row("TSH", "2.12", "mU/L", "0.27 – 4.20", "normal", "2.21", "")
    pdf.result_row("Serbest T3 (FT3)", "2.23", "ng/L", "2.00 – 4.40",
                   "warn", "2.58",
                   "Alt sınıra çok yakın. Fonksiyonel tıpta optimal FT3 >3.0 ng/L. Önceki 2.58'den düştü.")
    pdf.result_row("Serbest T4 (FT4)", "1.24", "ng/dL", "0.93 – 1.70", "normal", "1.08", "")
    pdf.result_row("Anti-Tg", "0.99", "IU/mL", "< 4.1", "normal", "0.81", "")
    pdf.result_row("Anti-TPO", "1.12", "U/mL", "< 5.6", "normal", "0.47", "")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – Tiroid",
        ["FT3 2.23: Otoimmün tiroid antikoru negatif (otoimmün tiroidit yok — olumlu).",
         "Bununla birlikte FT3'ün alt sınıra yakınlığı ve önceki değer olan 2.58'den düşmesi dikkat çekici.",
         "Düşük FT3 nedenleri: İyot eksikliği (bu tahlilde saptandı), selenyo yetersizliği,",
         "kronik stres (kortizol baskısı), kısıtlayıcı diyet, karaciğer dönüşüm azalması.",
         "İyot ve selenyum takviyesinin FT3'ü pozitif etkilemesi beklenir (bkz. Eser Elementler)."],
        bg=C_YELLOW_BG)

    # --- Adrenal ---
    pdf.sub_title("2.3  Adrenal Fonksiyon (Kortizol)")
    pdf.table_header(cols, widths)
    pdf.result_row("Kortizol Total (Serum)", "12.9", "µg/dL",
                   "Sabah: 6.02–18.4", "normal", "16.6", "")
    pdf.result_row("Kortizol (Tükrük) 07:00-09:00", "0.25", "µg/dL", "0.27 – 1.18",
                   "low", "0.31",
                   "Ref aralığı altında. Sabah kortizol uyandırma cevabı (CAR) azalmış.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – Adrenal / HPA Ekseni",
        ["Serum kortizol normal, tükrük kortizol sabahı düşük: Bu farklılık anlamlı.",
         "Tükrük kortizol, 'kortizol uyandırma cevabı' (CAR) açısından daha hassas bir gösterge.",
         "Düşük sabah CAR → HPA ekseni yorgunluğu (kronik stres sonrası adrenalin tükenmesi) işareti.",
         "Öneriler: Yoğun egzersizi sabah yerine öğleden sonraya kaydır, adaptogen bitkiler",
         "(Ashwagandha, Rhodiola), uyku hijyeni, stres yönetimi protokolü."],
        bg=C_RED_BG, title_color=C_RED)

    # --- Depo Vitamin/Mineral ---
    pdf.sub_title("2.4  Depo Vitaminler ve Demir Depoları")
    pdf.table_header(cols, widths)
    pdf.result_row("Ferritin", "32", "µg/L", "13 – 150 (Lab)",
                   "warn", "53",
                   "Lab normal; fonksiyonel optimal 50–100 µg/L. Önceki 53'ten düştü — dikkat.")
    pdf.result_row("Vitamin B12 (Kobalamin)", "666", "ng/L", "180 – 914", "normal", "925", "")
    pdf.result_row("Holo-Transkobalamin (Aktif B12)", "170", "pmol/L", "25 – 165",
                   "warn", "251",
                   "Ref üstü (170>165). Önceki 251'den düştü. Aktif B12 fazlası — takviye dozu gözden geçir.")
    pdf.result_row("Folik Asit (Folat)", "12.25", "µg/L", "3.89 – 26.80",
                   "improve", "9.18", "Artış trendi — olumlu.")
    pdf.result_row("25-OH Vitamin D", "80", "µg/L", "30 – 80 (Normal)",
                   "warn", "52",
                   "Üst sınırda (tam eşikte). Önceki 52'den 80'e güzel artış. Doz ayarı düşünülmeli.")
    pdf.result_row("iPTH (İntakt PTH)", "34.3", "ng/L", "12 – 65",
                   "improve", "52.8",
                   "PTH 52.8→34.3: Vitamin D'nin artmasıyla PTH düzelmesi — beklenen fizyolojik yanıt.")
    pdf.result_row("Homosistein", "8.6", "µmol/L", "5.1 – 19",
                   "normal", "8.8",
                   "Normal. Fonksiyonel optimal <9 µmol/L. Gayet iyi seviye.")
    pdf.result_row("DHEA-SO4", "293.1", "µg/dL", "60.9 – 337.0", "normal", "319.7", "")
    pdf.result_row("IgE Total", "40.3", "IU/mL", "< 100", "normal", "52.1", "")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – Vitamin D ve Ferritin",
        ["Vitamin D 80: Üst sınıra ulaşmış. Devam eden takviyede doz azaltımı (idame doz 2000-3000 IU/gün)",
         "veya test aralığını uzatmak mantıklı olabilir. >100 µg/L toksik eşiğe dikkat.",
         "Ferritin 32: Optimal altı. Düşük ferritin → enerji azlığı, tiroit dönüşüm bozukluğu (T4→T3),",
         "saç dökülmesi. Demir değeri artmış (100 µg/dL) ama demir depoları henüz dolmamış.",
         "Heliobacter pylori ve bağırsak absorbsiyon bozukluğu ekarte edilmeli."],
        bg=C_YELLOW_BG)

    # ══════════════════════════════════════════════════════════════════════════
    # SAYFA 5 – HEMATOLOJİ
    # ══════════════════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title("3. HEMATOLOJİ (TAM KAN SAYIMI)", color=(80, 30, 100))

    cols = ["Test", "Sonuç", "Birim", "Referans Aralığı", "Önceki", "Durum"]
    widths = [72, 20, 14, 30, 18, 24]

    pdf.sub_title("3.1  Eritrosit Serisi")
    pdf.table_header(cols, widths)
    pdf.result_row("Eritrosit (RBC)", "4.61", "milyon/µL", "3.8 – 5.1",
                   "improve", "4.56", "")
    pdf.result_row("Hemoglobin (Hgb)", "14.4", "g/dL", "11.7 – 15.5",
                   "improve", "13.0",
                   "Hemoglobin 13.0→14.4: Belirgin artış. Demir ve folat takviyesinin olumlu etkisi.")
    pdf.result_row("Hematokrit (Hct)", "43.0", "%", "35 – 45", "normal", "41.5", "")
    pdf.result_row("MCV", "93.3", "fL", "81 – 100", "normal", "91.0", "")
    pdf.result_row("MCH", "31.2", "pg", "27 – 34", "normal", "28.5", "")
    pdf.result_row("MCHC", "33.5", "g/dL", "32 – 36",
                   "improve", "31.3", "MCHC 31.3→33.5: Normokromik iyileşme.")
    pdf.result_row("RDW-CV", "13.1", "%", "0 – 15", "normal", "12.9", "")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Not – Eritrosit",
        ["Eritrosit serisi genel olarak güçlü bir iyileşme gösteriyor.",
         "Hemoglobin ve MCHC'nin normale dönmesi demir + B12 + folat takviyesinin başarısı.",
         "MCV 93.3 — makrositoz yok, demir eksikliği anemisi yok. Olumlu."],
        bg=C_GREEN_BG, title_color=C_GREEN)

    pdf.sub_title("3.2  Lökosit Serisi (Diferansiyel)")
    pdf.table_header(cols, widths)
    pdf.result_row("Lökosit (WBC)", "6.38", "bin/µL", "4.5 – 11", "normal", "4.95", "")
    pdf.result_row("% Nötrofil", "69.5", "%", "36 – 66",
                   "high", "63.2",
                   "Referans üstü. Akut enfeksiyon, stres yanıtı veya inflamasyon.")
    pdf.result_row("% Lenfosit", "20.7", "%", "22 – 40",
                   "low", "25.3",
                   "Referans altı. Relatif lenfopeni — immün sistem baskılanması ile uyumlu.")
    pdf.result_row("% Monosit", "6.6", "%", "4.0 – 8.0", "normal", "6.5", "")
    pdf.result_row("% Eozinofil", "2.7", "%", "0 – 6", "normal", "4.4", "")
    pdf.result_row("# Nötrofil", "4.44", "bin/µL", "1.4 – 6.4", "normal", "3.13", "")
    pdf.result_row("# Lenfosit", "1.32", "bin/µL", "1 – 4.8", "normal", "1.25", "")
    pdf.result_row("# IG (Immatür Granülosit)", "0.10", "bin/µL", "0.00 – 0.09",
                   "high", "0.04",
                   "Hafif artmış immatür granülosit — kemik iliği uyarısı veya enfeksiyonla uyumlu.")
    pdf.result_row("% IG", "1.60", "%", "0 – 0.6",
                   "high", "0.80",
                   "İki ölçümde de yüksek (%0.80→%1.60): Subklinik inflamasyon sürecine işaret.")
    pdf.result_row("Nötrofil/Lenfosit Oranı (NLR)", "4.44/1.32 = 3.36", "", "< 3.0 optimal",
                   "warn", "3.13/1.25=2.5", "NLR artışı kronik inflamasyon/stres ile uyumlu.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – Lökosit / İmmün Sistem",
        ["Nötrofil artışı + Lenfosit azalması + IG yüksekliği: Kronik düşük gradlı inflamasyon paterni.",
         "Bu patern HPA ekseni baskılanması (düşük tükrük kortizol ile uyumlu) ile tutarlı.",
         "Öneriler: Bağırsak permeabilitesini (leaky gut) değerlendir (glutamin, probiyotik),",
         "vitamin D optimizasyonu (immünomodülatör etki), uyku kalitesini artır.",
         "Enfeksiyon bulgusu yoksa aşırı egzersiz veya kronik stres sorgulanmalı."],
        bg=C_YELLOW_BG)

    pdf.sub_title("3.3  Trombosit Parametreleri")
    pdf.table_header(cols, widths)
    pdf.result_row("Trombosit (Plt)", "359", "bin/µL", "150 – 400", "normal", "319", "")
    pdf.result_row("MPV (Ortalama Trombosit Hacmi)", "11.4", "fL", "7.8 – 11",
                   "high", "11.5",
                   "Hafif yüksek. Yüksek MPV → trombosit aktivasyonu artmış, inflamasyon/oksidatif stres.")
    pdf.result_row("PCT (Trombosit Kitlesi)", "0.41", "%", "0.19 – 0.36",
                   "high", "0.37",
                   "Yüksek PCT: Trombosit toplamı artmış. Akut faz reaksiyonu ile uyumlu.")
    pdf.result_row("PDW", "15.0", "fL", "9 – 17", "normal", "14.6", "")

    # ══════════════════════════════════════════════════════════════════════════
    # SAYFA 6 – ESER ELEMENT / TOKSİK METAL / İMMÜNOLOJİ
    # ══════════════════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title("4. ESER ELEMENT VE TOKSİK METAL PANELİ", color=(70, 40, 110))

    cols = ["Test", "Sonuç", "Birim", "Referans Aralığı", "Önceki", "Durum"]
    widths = [72, 20, 14, 30, 18, 24]
    pdf.table_header(cols, widths)
    pdf.result_row("Selenyum (Se)", "79", "µg/L", "70 – 150",
                   "warn", "114",
                   "Alt sınıra yakın. 114→79: Belirgin düşüş. Tiroid T4→T3 dönüşümü için kritik kofaktör.")
    pdf.result_row("İyot, İdrar (Spot)", "70", "µg/L", "100 – 200",
                   "low", "109",
                   "Hafif eksiklik kategorisi (50-99). 109→70: Düşüş. Tiroid hormonu sentezi için gerekli.")
    pdf.result_row("İyot/Kreatinin Oranı", "54", "µg/g krea", "34 – 420", "normal", "190",
                   "Oran normal; ancak 190→54 dramatik düşüş — iyot alımı azalmış.")
    pdf.result_row("Magnezyum (Mg), Eritrosit içi", "4.9", "mg/dL", "3.6 – 7.5", "normal", "4.8", "")
    pdf.result_row("Çinko (Zn), Eritrosit içi", "1271", "µg/dL", "1000 – 1800", "normal", "1120", "")
    pdf.result_row("Çinko (Tam Kan)", "590", "µg/dL", "450 – 750", "normal", "530", "")
    pdf.result_row("Kurşun (Pb), Tam Kan", "0.7", "µg/dL", "0 – 4.9", "normal", "—", "")
    pdf.result_row("Cıva (Hg), Tam Kan", "0.2", "µg/L", "0 – 10.0", "normal", "—", "")
    pdf.result_row("Arsenik (As), Tam Kan", "1.2", "µg/L", "0 – 12.0", "normal", "—", "")
    pdf.result_row("Kadmiyum (Cd), Tam Kan", "0.5", "µg/L", "0 – 5.0", "normal", "—", "")
    pdf.result_row("Alüminyum (Al), Serum", "6.6", "µg/L", "0 – 15.0", "normal", "—", "")
    pdf.result_row("Bakır (Cu)", "96", "µg/dL", "77 – 206", "normal", "89", "")
    pdf.result_row("Nikel (Ni), İdrar", "2.97", "µg/L", "0 – 5.2", "normal", "—", "")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – İyot ve Selenyum",
        ["İyot + Selenyum birlikte düşük: Bu ikili tiroid fonksiyonu için vazgeçilmez.",
         "İyot: Tiroksin (T4) sentezi için gerekli. Selenyum: Deiyodinaz enzimi ile T4→T3 dönüşümü için.",
         "FT3'ün düşük-normal olmasının temel nedeni bu ikili eksiklik olabilir.",
         "Öneriler: Kelp, deniz yosunu, iyotlu tuz (kontrollü); Brezilya fındığı veya Se takviyesi",
         "(200 µg/gün Se, dikkatli — yüksek doz toksik). Hekim gözetiminde verilmesi önerilir."],
        bg=C_RED_BG, title_color=C_RED)

    # --- İmmünoloji ---
    pdf.section_title("5. İMMÜNOLOJİ", color=(30, 90, 60))
    pdf.table_header(cols, widths)
    pdf.result_row("IgA (Total)", "1.37", "g/L", "0.70 – 4.00", "normal", "1.38", "")
    pdf.result_row("Anti-Transglutaminaz IgA", "<2.00 Neg", "RU/mL", "< 20 Negatif",
                   "normal", "<2.00 Neg", "Çölyak hastalığı ekarte.")
    pdf.result_row("Anti-Gliadin (Deamidated) IgG", "<2.00 Neg", "GB/mL", "< 25 Negatif",
                   "normal", "<2.00 Neg", "Gluten duyarlılığı ekarte (immünolojik düzeyde).")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Not – İmmünoloji",
        ["Anti-transglutaminaz ve Anti-gliadin negatif: Kalsik çölyak hastalığı yoktur.",
         "Bununla birlikte non-çölyak gluten duyarlılığı (NCGS) bu testlerle ekarte edilemez.",
         "Semptomatoloji gerektirirse gluten eliminasyon diyeti denenebilir (4-6 hafta)."],
        bg=C_GREEN_BG, title_color=C_GREEN)

    # ══════════════════════════════════════════════════════════════════════════
    # SAYFA 7 – GENEL DEĞERLENDİRME VE EYLEM PLANI
    # ══════════════════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title("6. GENEL DEĞERLENDİRME VE ÖNCELİKLİ EYLEM PLANI", color=C_DARK_BLUE)

    # --- Olumlu Gelişmeler ---
    pdf.sub_title("6.1  Önceki Sonuçlara Göre Olumlu Gelişmeler (Eylül 2025 → Nisan 2026)")
    improvements = [
        "AST: 58 → 20 U/L  — Karaciğer enzimi dramatik normalizasyon",
        "ALT: 109 → 32 U/L — En dikkat çekici iyileşme, hepatosellüler stres geride kaldı",
        "Hemoglobin: 13.0 → 14.4 g/dL — Oksijen taşıma kapasitesi arttı",
        "Demir: 56 → 100 µg/dL — Demir alımı iyileşmiş",
        "Transferrin Satürasyonu: 20% → 32% — Demir kullanımı artmış",
        "Folik Asit: 9.18 → 12.25 µg/L — Metilasyon kapasitesi güçlenmiş",
        "Vitamin D: 52 → 80 µg/L — Önerilen normale ulaşmış",
        "iPTH: 52.8 → 34.3 ng/L — Vitamin D'ye fizyolojik yanıt gelişmiş",
    ]
    for item in improvements:
        pdf.set_x(18)
        pdf.set_font("Arial", "", 8.5)
        pdf.set_text_color(*C_GREEN)
        pdf.cell(5, 5.5, "(+)")
        pdf.set_text_color(*C_TEXT)
        pdf.cell(0, 5.5, item, ln=True)

    pdf.ln(3)

    # --- Dikkat Gerektiren ---
    pdf.sub_title("6.2  Devam Eden / Yeni Dikkat Gerektiren Alanlar")
    concerns = [
        ("HOMA-IR 2.7 (değişmedi)", "İnsülin direnci devam ediyor — beslenme + egzersiz müdahalesi yeterli olmayabilir"),
        ("HDL 49 mg/dL", "Kardiyoprotektif lipit düşük, optimal >65 hedefi için egzersiz ve omega-3 artırımı"),
        ("FT3 2.23 ng/L (düştü)", "Alt sınırda, iyot ve selenyum eksikliği ile bağlantılı olabilir"),
        ("Sabah tükrük kortizol 0.25 (düştü)", "HPA ekseni yorgunluğu — stres yönetimi ve uyku hijyeni öncelik"),
        ("İyot idrar 70 µg/L (düştü)", "Hafif eksiklik — tiroid için kritik, iyot kaynakları artırılmalı"),
        ("Selenyum 79 µg/L (düştü 114'ten)", "Alt sınıra yakın, T4→T3 dönüşümü için kritik"),
        ("Ferritin 32 µg/L (düştü 53'ten)", "Fonksiyonel optimal (50-100) altında, tiroid ve enerji açısından önemli"),
        ("eGFR 89 mL/dk (düştü 100'den)", "G2 hafif azalmış — 3 ayda tekrar test, hidrasyon ve tuz kısıtlaması"),
        ("Aktif B12 (Holo-TC) 170 (ref üstü)", "B12 takviyesi dozu gözden geçirilmeli, mevcut doz fazla olabilir"),
        ("Vitamin D 80 µg/L (üst sınırda)", "İdame doza geçiş düşünülmeli, 3 ay sonra tekrar ölç"),
    ]
    for title, detail in concerns:
        pdf.set_x(18)
        pdf.set_font("Arial", "B", 8.5)
        pdf.set_text_color(*C_ORANGE)
        pdf.cell(5, 5.5, "(!)")
        pdf.set_font("Arial", "B", 8.5)
        pdf.cell(62, 5.5, title)
        pdf.set_font("Arial", "", 8.2)
        pdf.set_text_color(*C_TEXT)
        pdf.multi_cell(0, 5.5, detail)

    pdf.ln(3)

    # --- Patern Analizi ---
    pdf.sub_title("6.3  Bütüncül Patern Analizi")
    pdf.set_font("Arial", "", 9)
    pdf.set_text_color(*C_TEXT)
    patterns = [
        ("Tiroid-Adrenal-Demir Üçgeni",
         "FT3 düşük-normal + Sabah kortizol düşük + Ferritin düşük: Bu üç bulgu birbirini etkiler.\n"
         "    Düşük ferritin → tiroid hormon sentezi bozulur. Düşük kortizol → enerji azalır,\n"
         "    inflamasyon artar. Düşük FT3 → metabolik hız düşer, kilo alımı kolaylaşır."),
        ("Subklinik İnflamasyon ve İnsülin Direnci",
         "HOMA-IR 2.7 + CRP 1.2 + Nötrofil artışı + IG yüksekliği: Sessiz inflamasyon paterni.\n"
         "    Bu patern metabolik sendrom öncüsüdür. Bağırsak geçirgenliği (leaky gut) ve\n"
         "    disbiyozis ile bağlantılı olabilir — GIS değerlendirmesi önerilir."),
        ("Karaciğer Enzimleri Normalizasyonu",
         "ALT 109→32, AST 58→20: Bu iyileşme son 7 ayda yapılan en büyük başarı.\n"
         "    Karaciğer detoks kapasitesi güçlenmiştir. Bu iyileşmenin sürdürülmesi kritik."),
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

    # --- Eylem Planı ---
    pdf.add_page()
    pdf.section_title("6.4  ÖNCELİKLİ EYLEM PLANI", color=(80, 0, 80))

    pdf.set_font("Arial", "B", 9)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 6, "ACİL / KI SA VADE (1-4 hafta)", ln=True)
    urgent = [
        "İyot alımını artır: Günde 1 tatlı kaşığı iyotlu tuz, haftada 2-3 kez deniz ürünleri",
        "Selenyum takviyesi: Brezilya fındığı (günde 2-3 adet) veya hekim önerisiyle Se takviyesi",
        "B12 takviyesi dozunu gözden geçir: Aktif B12 (170 pmol/L) ref üstünde — doz azalt",
        "Ferritin için demir emilimini artır: C vitaminiyle birlikte alım, çay/kahveyi yemekten 1 saat uzak tut",
        "Sabah kortizol için: Aşırı egzersizi kısıtla, uyku saatini düzenle (22-23'te yatış)",
    ]
    for u in urgent:
        pdf.set_x(20)
        pdf.set_font("Arial", "", 8.5)
        pdf.set_text_color(*C_RED)
        pdf.cell(5, 5.5, "→")
        pdf.set_text_color(*C_TEXT)
        pdf.cell(0, 5.5, u, ln=True)

    pdf.ln(4)
    pdf.set_font("Arial", "B", 9)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 6, "ORTA VADE (1-3 ay)", ln=True)
    medium = [
        "İnsülin direnci protokolü: Aralıklı oruç (16:8), düşük GI beslenme, yürüyüş günde 30-45 dk",
        "HDL artırma: Haftada 3-4 kez orta-yoğun aerobik egzersiz, omega-3 (EPA+DHA 2-3 g/gün)",
        "Bağırsak protokolü: Fermente gıdalar, prebiyotik lif artırımı, gerekirse probiyotik",
        "Vitamin D dozu düzenle: 80 µg/L üst sınırda — doktorla idame doza geçişi planla",
        "eGFR takibi: 3 ay sonra böbrek fonksiyon testi tekrar et",
        "Stres adaptasyonu: Ashwagandha (300-600 mg/gün), meditasyon veya nefes egzersizi",
    ]
    for m in medium:
        pdf.set_x(20)
        pdf.set_font("Arial", "", 8.5)
        pdf.set_text_color(*C_ORANGE)
        pdf.cell(5, 5.5, "→")
        pdf.set_text_color(*C_TEXT)
        pdf.cell(0, 5.5, m, ln=True)

    pdf.ln(4)
    pdf.set_font("Arial", "B", 9)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 6, "UZUN VADE (3-6 ay)", ln=True)
    long_term = [
        "3-6 ayda kapsamlı panel tekrar (aynı testler + gerekirse insülin eğrisi, kortizol ritmi testi)",
        "HOMA-IR <2.0 hedefi: Beslenme ve egzersiz protokolünün sonuçlarını değerlendir",
        "Tiroid tam paneli: T3/T4/rT3/DHEA oranı ile tiroid-adrenal aksı bütünüyle değerlendir",
        "Karaciğer enzimlerini koruma: ALT <25 U/L hedefi için karaciğer detoks destekleri sürdür",
        "HDL >60 mg/dL hedefini kontrol et",
    ]
    for lt in long_term:
        pdf.set_x(20)
        pdf.set_font("Arial", "", 8.5)
        pdf.set_text_color(*C_GREEN)
        pdf.cell(5, 5.5, "→")
        pdf.set_text_color(*C_TEXT)
        pdf.cell(0, 5.5, lt, ln=True)

    pdf.ln(6)

    # --- Öneri Özet Tablosu ---
    pdf.section_title("6.5  TAKVİYE / BESLENME ÖNERİLERİ ÖZET", color=(50, 70, 100))
    supps = [
        ("Selenyum", "200 µg/gün (Brezilya fındığı veya ysl)", "FT3, immün sistem"),
        ("İyot", "Gıdadan (deniz yosunu, iyotlu tuz)", "Tiroid hormonu sentezi"),
        ("Demir (C vit ile)", "Besinsel — ıspanak, kırmızı et, yeşil yapraklı", "Ferritin artırımı"),
        ("Omega-3 (EPA+DHA)", "2-3 g/gün balık yağı", "HDL, inflamasyon"),
        ("Vitamin D", "İdame doza geçiş — hekim kararı", "Seviye 80'de, doz azalt"),
        ("B12", "Doz gözden geçir (aktif B12 ref üstü)", "Toksisite riski yok ama gereksiz"),
        ("Magnezyum", "200-400 mg/gün (glisinat veya malat)", "İnsülin direnci, uyku, kas"),
        ("Ashwagandha", "300-600 mg/gün (KSM-66)", "HPA ekseni, kortizol, stres"),
        ("Probiyotik", "Lactobacillus + Bifidobacterium karışık", "İmmün sistem, GIS bariyer"),
    ]
    pdf.set_fill_color(*C_LIGHT_BLUE)
    pdf.set_font("Arial", "B", 8)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(50, 6, " Takviye/Müdahale", fill=True)
    pdf.cell(70, 6, " Doz/Kaynak", fill=True)
    pdf.cell(58, 6, " Hedef", fill=True)
    pdf.ln()
    for i, (name, dose, target) in enumerate(supps):
        bg = C_GRAY_BG if i % 2 == 0 else C_WHITE
        pdf.set_fill_color(*bg)
        pdf.set_font("Arial", "B", 8)
        pdf.set_text_color(*C_DARK_BLUE)
        pdf.cell(50, 5.5, f" {name}", fill=True)
        pdf.set_font("Arial", "", 8)
        pdf.set_text_color(*C_TEXT)
        pdf.cell(70, 5.5, f" {dose}", fill=True)
        pdf.cell(58, 5.5, f" {target}", fill=True)
        pdf.ln()

    pdf.ln(5)

    # Son uyarı
    pdf.set_fill_color(240, 240, 255)
    pdf.set_font("Arial", "B", 8)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 6, "  ÖNEMLİ NOT", fill=True, ln=True)
    pdf.set_font("Arial", "", 8)
    pdf.set_text_color(*C_TEXT)
    pdf.multi_cell(0, 5,
        "  Bu rapordaki tüm değerlendirmeler ve öneriler bilgi amaçlıdır. Hiçbir takviye veya diyet müdahalesi,\n"
        "  yetkili bir sağlık profesyoneli (hekim, eczacı, diyetisyen) tarafından onaylanmadan uygulanmamalıdır.\n"
        "  Laboratuvar verileri klinik bulgular, semptomlar ve ayrıntılı hasta öyküsüyle birlikte değerlendirilmelidir.")

    # ── Kaydet ───────────────────────────────────────────────────────────────
    pdf.output(OUTPUT)
    print(f"PDF oluşturuldu: {OUTPUT}")


if __name__ == "__main__":
    build_report()
