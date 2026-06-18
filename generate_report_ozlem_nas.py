#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Hasta: ÖZLEM SEVİM NAS — Numune: 05.05.2026 (e-Nabız)
# Fonksiyonel Laboratuvar Analiz Raporu (önceki veri yok → trend analizi yapılmadı)

from fpdf import FPDF

FONT_PATH    = "/Library/Fonts/Arial Unicode.ttf"
FONT_BOLD    = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
FONT_REGULAR = "/System/Library/Fonts/Supplemental/Arial.ttf"
OUTPUT = "/Users/tugbakiymaz/Desktop/Literatur/HASTA ANALİZ RAPORLARI/OzlemSevimNas_Lab_Raporu_05052026.pdf"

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
        self.cell(0, 5, "Nevriye Tuğba Kıymaz | Fonksiyonel Lab Analiz Raporu | Özlem Sevim Nas · 05.05.2026", align="C")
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
    pdf.cell(0, 8, "Özlem Sevim Nas", ln=True)
    fields = [
        ("Doğum Tarihi / Yaş", "08.09.1997  ·  28 Yaşında"),
        ("Cinsiyet", "Kadın"),
        ("Numune Tarihi", "05.05.2026  ·  08:35"),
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
        ("(!) DİKKAT GEREKEN\n    (fonksiyonel)", "7", C_ORANGE, (255, 245, 225)),
        ("(^) YÜKSEK / REF\n    ÜSTÜ", "0", C_RED,    C_RED_BG),
        ("(v) DÜŞÜK / REF\n    ALTI", "3", C_RED,   C_RED_BG),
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
        "Metabolik tablo MÜKEMMEL: glukoz 76, HbA1c 4.81, kolesterol 153, LDL 79, trigliserit 78, HDL 59 — "
        "hepsi optimal. Asıl örüntü beslenme/emilim tarafında: DÜŞÜK ALP (34) + düşük total protein (6.3) + "
        "düşük BUN (7) çinko eksikliği ve protein sindirimi/emilim sorununa işaret ediyor. Buna sınırda ferritin "
        "(43), düşük B12 (291) ve yüksek-normal TSH (3.64) + düşük-orta FT4 (1.06) eşlik ediyor → subklinik tiroid "
        "yavaşlama eğilimi. Kök hedef: protein + çinko + B12 ve tiroid kofaktörleri.")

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
        "1.  Biyokimya Paneli (Glukoz, Lipid, Karaciğer, Böbrek, Protein/Mineral, Demir, Enfeksiyon Serolojisi)",
        "2.  Tiroid ve Vitamin Paneli (TSH, Serbest T4, Vitamin B12, Ferritin)",
        "3.  Hematoloji (Tam Kan Sayımı, Diferansiyel, Hemoglobin Elektroforezi)",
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

    pdf.sub_title("1.1  Glukoz Metabolizması")
    pdf.table_header(cols, widths)
    pdf.result_row("Glukoz (Açlık)", "76", "mg/dL", "74 – 109", "normal", "—",
                   "Optimal aralıkta (75–86) — glisemik kontrol mükemmel.")
    pdf.result_row("HbA1c (%Hba1C)", "4.81", "%", "4.50 – 5.70", "normal", "—",
                   "Optimal (< 5.4) — son 3 ayın ortalama glisemisi düşük/sağlıklı.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – Glukoz",
        ["Açlık glukozu (76) ve HbA1c (4.81) tümüyle optimal. İnsülin direnci yönünde hiçbir işaret yok.",
         "Lipidlerin de mükemmel olması (bkz. 1.2) metabolik açıdan çok sağlıklı bir zemin gösteriyor."],
        bg=C_GREEN_BG, title_color=C_GREEN)

    pdf.sub_title("1.2  Lipid Profili")
    pdf.table_header(cols, widths)
    pdf.result_row("Total Kolesterol", "153", "mg/dL", "< 200", "normal", "—",
                   "Optimal — kardiyovasküler açıdan güçlü.")
    pdf.result_row("LDL Kolesterol", "79", "mg/dL", "< 130", "normal", "—",
                   "Optimal (< 100) — düşük aterojenik yük.")
    pdf.result_row("HDL Kolesterol", "59", "mg/dL", "45 – 65", "normal", "—",
                   "İyi — fonksiyonel hedef (> 60) sınırında, kardiyoprotektif.")
    pdf.result_row("Trigliserit", "78", "mg/dL", "< 200", "normal", "—",
                   "Optimal. TG/HDL = 78/59 = 1.3 → insülin direnci göstergesi DÜŞÜK (olumlu).")
    pdf.result_row("VLDL Kolesterol", "16", "mg/dL", "0 – 40", "normal", "—")
    pdf.ln(2)

    pdf.sub_title("1.3  Karaciğer Enzimleri ve Pankreas")
    pdf.table_header(cols, widths)
    pdf.result_row("ALT", "7", "U/L", "0 – 33", "normal", "—", "Çok düşük — hepatosellüler stres yok.")
    pdf.result_row("AST", "11", "U/L", "0 – 32", "normal", "—")
    pdf.result_row("ALP (Alkalen Fosfataz)", "34", "U/L", "35 – 105", "low", "—",
                   "Referans ALTI. Düşük ALP klasik olarak ÇİNKO eksikliği (ALP çinko-bağımlı enzim) ve/veya hipotiroidi ile ilişkilidir.")
    pdf.result_row("GGT", "9", "U/L", "5 – 36", "normal", "—", "Düşük — detoks/oksidatif yük yok (olumlu).")
    pdf.result_row("Total Bilirubin", "0.82", "mg/dL", "0.10 – 1.20", "normal", "—")
    pdf.result_row("Amilaz", "66", "U/L", "28 – 100", "normal", "—")
    pdf.result_row("Albümin", "4.2", "g/dL", "3.50 – 5.20", "normal", "—")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Not – Düşük ALP (önemli ipucu)",
        ["ALP 34 referansın altında. ALP çinko ve magnezyum bağımlı bir enzimdir; düşüklüğü sıklıkla",
         "ÇİNKO eksikliğine işaret eder. Düşük çinko; bağışıklık, T4→T3 tiroid dönüşümü, protein sindirimi",
         "(mide asidi) ve cilt/saç sağlığını etkiler. Düşük total protein ve düşük BUN ile birlikte değerlendirildiğinde",
         "tablo çinko + protein/sindirim ekseninde toplanıyor (bkz. 1.5 ve Patern Analizi)."],
        bg=C_YELLOW_BG)

    pdf.sub_title("1.4  Böbrek Fonksiyon Testleri")
    pdf.table_header(cols, widths)
    pdf.result_row("BUN (Kan Üre Azotu)", "7", "mg/dL", "6 – 20", "warn", "—",
                   "Alt sınırda. Fonksiyonel optimal 10–18; düşük BUN yetersiz protein alımına işaret edebilir.")
    pdf.result_row("Kreatinin", "0.61", "mg/dL", "0.50 – 0.90", "normal", "—")
    pdf.result_row("Ürik Asit", "4.5", "mg/dL", "2.40 – 5.70", "normal", "—")
    pdf.ln(2)

    pdf.sub_title("1.5  Protein, Elektrolit ve Mineraller")
    pdf.table_header(cols, widths)
    pdf.result_row("Total Protein (serum)", "6.3", "g/dL", "6.40 – 8.30", "low", "—",
                   "Referans ALTI. Yetersiz protein alımı veya sindirim/emilim (düşük mide asidi) düşünülmeli.")
    pdf.result_row("Kalsiyum (Ca)", "8.7", "mg/dL", "8.60 – 10.20", "normal", "—", "Alt-normal.")
    pdf.result_row("Fosfor (P)", "3.6", "mg/dL", "2.50 – 4.50", "normal", "—")
    pdf.result_row("Sodyum (Na)", "140", "mmol/L", "136 – 145", "normal", "—")
    pdf.result_row("Potasyum (K)", "3.9", "mmol/L", "3.5 – 5.10", "warn", "—",
                   "Fonksiyonel optimal 4.0–4.5'in hafif altında — sebze/potasyum alımı artırılabilir.")
    pdf.result_row("Klor (Cl)", "105", "mmol/L", "98 – 107", "normal", "—")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – Protein / Sindirim",
        ["Total protein 6.3 (düşük) + BUN 7 (düşük) + düşük ALP üçlüsü tutarlı bir tablo çiziyor:",
         "ya protein alımı yetersiz ya da protein sindirimi/emilimi zayıf (sık görülen neden: düşük mide asidi).",
         "Düşük mide asidi aynı zamanda B12, demir ve çinko emilimini de bozar — sınırda ferritin (43) ve",
         "düşük B12 (291) bu yorumu destekliyor. Her öğünde kaliteli protein + sindirim desteği öncelik."],
        bg=C_YELLOW_BG)

    pdf.sub_title("1.6  Demir Metabolizması")
    pdf.table_header(cols, widths)
    pdf.result_row("Demir (serum)", "101", "µg/dL", "37 – 145", "normal", "—",
                   "Anlık değer iyi; depoyu ferritin yansıtır.")
    pdf.result_row("Demir Bağlama Kapasitesi (TIBC)", "153", "µg/dL", "112 – 347", "normal", "—",
                   "Alt-normal.")
    pdf.result_row("Ferritin", "43", "µg/L", "13 – 150", "warn", "—",
                   "Lab normal ama kadın için fonksiyonel optimal 50–100'ün altında — depo sınırda; menstrüel kayıp + emilim izlenmeli.")
    pdf.ln(2)

    pdf.sub_title("1.7  Enfeksiyon Serolojisi")
    pdf.table_header(cols, widths)
    pdf.result_row("Anti-HBs", "77.18", "mIU/mL", "Pozitif (>10)", "normal", "—",
                   "POZİTİF — Hepatit B'ye karşı bağışık (aşı/geçirilmiş enfeksiyon). Koruyucu, olumlu.")
    pdf.result_row("HBsAg", "0.52", "S/CO", "< 0.99 Negatif", "normal", "—", "Negatif.")
    pdf.result_row("Anti-HCV", "0.08", "S/CO", "< 0.99 Negatif", "normal", "—", "Negatif.")
    pdf.result_row("Anti-HIV", "0.07", "S/CO", "< 0.99 Negatif", "normal", "—", "Negatif.")
    pdf.result_row("VDRL (Sifiliz)", "0.17", "S/CO", "< 0.99 Negatif", "normal", "—", "Negatif.")
    pdf.ln(2)

    # ── SAYFA 3 – TİROİD & VİTAMİN ──
    pdf.add_page()
    pdf.section_title("2. TİROİD VE VİTAMİN PANELİ", color=C_MED_BLUE)

    pdf.sub_title("2.1  Tiroid Fonksiyonları")
    pdf.table_header(cols, widths)
    pdf.result_row("TSH", "3.64", "mIU/L", "0.10 – 4.98", "warn", "—",
                   "Lab normal ama yüksek-normal. Fonksiyonel optimal 1.0–2.0 mIU/L.")
    pdf.result_row("Serbest T4 (FT4)", "1.06", "ng/dL", "0.89 – 1.75", "warn", "—",
                   "Alt-orta. Fonksiyonel optimal 1.1–1.5 ng/dL'nin hafif altında.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – Tiroid (subklinik yavaşlama eğilimi)",
        ["TSH yüksek-normal (3.64) + FT4 alt-orta (1.06) + düşük ALP + sınırda ferritin: tiroidin hafif",
         "yavaşlama eğiliminde olduğunu düşündürür (aşikâr hipotiroidi değil). Çinko, selenyum, iyot ve demir",
         "T4→T3 dönüşümünün kofaktörleridir; bu hastada çinko (düşük ALP) ve demir (sınırda ferritin) zayıf.",
         "ÖNERİ: Panel genişletilsin — Serbest T3, Anti-TPO, Anti-Tg + çinko, selenyum, iyot, D vitamini eklensin.",
         "Kofaktörler düzeltildiğinde TSH'nin 1–2 bandına gerilemesi beklenir."],
        bg=C_YELLOW_BG)

    pdf.sub_title("2.2  Vitamin ve Depolar")
    pdf.table_header(cols, widths)
    pdf.result_row("Vitamin B12 (Kobalamin)", "291", "pg/mL", "232 – 1245", "warn", "—",
                   "Lab normal ama fonksiyonel alt sınırda (optimal 400–700). Emilim (mide asidi) sorgulanmalı.")
    pdf.result_row("Ferritin (demir deposu)", "43", "µg/L", "13 – 150", "warn", "—",
                   "Bkz. 1.6 — fonksiyonel optimal 50–100; depo sınırda.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Not – B12 ve Depolar",
        ["B12 291 lab normal ama fonksiyonel alt bantta. Düşük-normal B12 + sınırda ferritin + düşük protein/BUN",
         "ortak bir EMİLİM teması çiziyor: düşük mide asidi B12, demir ve çinkonun emilimini birlikte bozar.",
         "Fonksiyonel B12 yeterliliği MMA (metilmalonik asit) ve homosistein ile netleştirilebilir.",
         "Protein + mide asidi/sindirim desteği bu üç eksiği aynı anda iyileştirebilir."],
        bg=C_YELLOW_BG)

    # ── SAYFA 4 – HEMATOLOJİ ──
    pdf.add_page()
    pdf.section_title("3. HEMATOLOJİ (TAM KAN SAYIMI)", color=(80, 30, 100))

    pdf.sub_title("3.1  Eritrosit Serisi")
    pdf.table_header(cols, widths)
    pdf.result_row("Eritrosit (RBC)", "4.4", "10^12/L", "4 – 5.5", "normal", "—")
    pdf.result_row("Hemoglobin (HGB)", "13.3", "g/dL", "12 – 16", "normal", "—",
                   "İyi — anemi yok; demir replesyonu ihtiyacı yalnızca depo (ferritin) düzeyinde.")
    pdf.result_row("Hematokrit (HCT)", "39.8", "%", "36 – 46", "normal", "—")
    pdf.result_row("MCV", "89.8", "fL", "80 – 101", "normal", "—", "Optimal — eritrosit boyutu normal.")
    pdf.result_row("MCH", "30.0", "pg", "27 – 34", "normal", "—")
    pdf.result_row("MCHC", "33.4", "g/dL", "31 – 37", "normal", "—")
    pdf.result_row("RDW-CV", "13.4", "%", "11 – 16", "normal", "—")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Not – Eritrosit ve Talasemi Taraması",
        ["Kırmızı seri sağlıklı (Hgb, MCV, MCH, MCHC normal) — aşikâr anemi yok.",
         "Hemoglobin elektroforezi A0 97.3 ve A2 2.7 normal aralıkta → beta-talasemi taşıyıcılığı saptanmadı.",
         "Ferritin sınırda olsa da hematolojik tablo henüz korunmuş; depo doldurulduğunda tam optimal olur."],
        bg=C_GREEN_BG, title_color=C_GREEN)

    pdf.sub_title("3.2  Lökosit ve Trombosit Serisi")
    pdf.table_header(cols, widths)
    pdf.result_row("Lökosit (WBC)", "4.8", "10^9/L", "3.5 – 10.5", "normal", "—", "Alt-normal — izlem yeterli.")
    pdf.result_row("Nötrofil # / %", "2.5 / 52.2", "", "1.7–7 / 45–70", "normal", "—")
    pdf.result_row("Lenfosit # / %", "1.8 / 39.2", "", "0.9–2.9 / 20–45", "normal", "—")
    pdf.result_row("Monosit # / %", "0.39 / 8.0", "", "0.3–0.9 / 0–8", "normal", "—", "Monosit % üst sınırda — izlem.")
    pdf.result_row("Eozinofil #", "0.005", "10^9/L", "0.05 – 0.5", "low", "—",
                   "Düşük — genellikle akut stres/kortizol ile ilişkili; izole önemi sınırlı, alerji/parazit aktif değil.")
    pdf.result_row("Bazofil #", "0.021", "10^9/L", "0 – 0.3", "normal", "—")
    pdf.result_row("Trombosit (PLT)", "193", "10^9/L", "130 – 400", "normal", "—")
    pdf.result_row("MPV", "7.6", "fL", "6.5 – 12", "normal", "—")
    pdf.result_row("PDW", "15.7", "fL", "9 – 17", "normal", "—")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Not – Lökosit / Trombosit",
        ["WBC alt-normal, diferansiyel dengeli; eozinofil düşüklüğü tek başına patolojik değildir.",
         "Trombosit parametreleri normal. Genel olarak hematolojik tablo sakin ve dengeli."],
        bg=(240, 248, 255))

    # ── SAYFA 5 – GENEL DEĞERLENDİRME ──
    pdf.add_page()
    pdf.section_title("4. GENEL DEĞERLENDİRME VE ÖNCELİKLİ EYLEM PLANI", color=C_DARK_BLUE)

    pdf.sub_title("4.1  Güçlü / Optimal Değerler")
    strengths = [
        "Glukoz 76 ve HbA1c 4.81 — metabolik/glisemik tablo mükemmel, insülin direnci yok",
        "Lipid profili çok iyi: kolesterol 153, LDL 79, trigliserit 78, HDL 59 (TG/HDL 1.3)",
        "Karaciğer enzimleri çok düşük (ALT 7, AST 11, GGT 9) — hepatik/oksidatif stres yok",
        "Böbrek fonksiyonu sağlıklı (kreatinin 0.61); ürik asit optimal",
        "Hemogram dengeli, anemi yok; beta-talasemi taşıyıcılığı saptanmadı",
        "Hepatit B'ye bağışık (Anti-HBs pozitif); HBsAg/HCV/HIV/Sifiliz negatif",
    ]
    for item in strengths:
        pdf.set_x(18)
        pdf.set_font("Arial", "", 8.5)
        pdf.set_text_color(*C_GREEN)
        pdf.cell(5, 5.5, "(+)")
        pdf.set_text_color(*C_TEXT)
        pdf.multi_cell(0, 5.5, item)
    pdf.ln(2)

    pdf.sub_title("4.2  Dikkat Gerektiren Alanlar")
    concerns = [
        ("Düşük ALP (34, ref altı)", "Çinko eksikliği zemini — bağışıklık, tiroid dönüşümü, sindirimi etkiler"),
        ("Düşük total protein (6.3) + BUN (7)", "Yetersiz protein alımı veya sindirim/emilim (düşük mide asidi)"),
        ("Sınırda ferritin (43)", "Demir deposu fonksiyonel optimal altı — emilim + menstrüel kayıp izlemi"),
        ("Düşük B12 (291)", "Fonksiyonel alt sınır — emilim ve MMA/homosistein değerlendirmesi"),
        ("TSH 3.64 + FT4 1.06", "Subklinik tiroid yavaşlama eğilimi — FT3, Anti-TPO/Tg ile genişletilmeli"),
        ("Potasyum 3.9 (fonk. alt)", "Sebze/potasyum alımı artırılabilir"),
        ("Eozinofil/WBC alt-normal", "İzole önemi sınırlı; stres/kortizol ile ilişkili olabilir"),
    ]
    for title, detail in concerns:
        pdf.set_x(18)
        pdf.set_font("Arial", "B", 8.5)
        pdf.set_text_color(*C_ORANGE)
        pdf.cell(5, 5.5, "(!)")
        pdf.set_font("Arial", "B", 8.0)
        pdf.cell(64, 5.5, title)
        pdf.set_font("Arial", "", 7.8)
        pdf.set_text_color(*C_TEXT)
        pdf.multi_cell(0, 5.5, detail)

    pdf.section_title("4.3  Bütüncül Patern Analizi", color=C_DARK_BLUE)
    patterns = [
        ("Çinko Eksikliği Zemini (ana ipucu)",
         "Düşük ALP (çinko-bağımlı enzim) → çinko yetersizliği olası. Çinko; bağışıklık, T4→T3 dönüşümü,\n"
         "    protein sindirimi ve mide asidi üretimi için gereklidir. Düşük WBC ve sınırda tiroid bununla uyumlu."),
        ("Protein/Sindirim Ekseni",
         "Total protein 6.3 + BUN 7 + düşük ALP: protein alımı yetersiz veya sindirim/emilim (düşük mide asidi)\n"
         "    zayıf. Düşük mide asidi B12, demir ve çinkoyu birlikte etkiler → sınırda ferritin ve düşük B12'yi açıklar."),
        ("Subklinik Tiroid Yavaşlama Eğilimi",
         "TSH 3.64 (yüksek-normal) + FT4 1.06 (alt-orta) + düşük çinko + sınırda demir → dönüşüm kofaktörleri\n"
         "    zayıf. Aşikâr hipotiroidi değil; kofaktör (çinko/demir/selenyum/iyot) optimizasyonu ile düzelmesi beklenir."),
        ("Emilim Üçgeni: Ferritin–B12–Çinko",
         "Üç eksik de ortak bir emilim temasında buluşuyor. Tek tek takviye yerine ÖNCE sindirim/protein/mide asidi\n"
         "    ele alınırsa üçü birden daha kalıcı düzelir. Metabolik zemin zaten mükemmel — bu güçlü bir avantaj."),
    ]
    for pt_title, pt_text in patterns:
        pdf._ensure(20)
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
        "Her öğünde kaliteli protein (yumurta, et, balık, baklagil) — total protein ve BUN'u yükseltmek için",
        "Çinko-zengin besinler: kabak çekirdeği, kırmızı et, deniz ürünleri, kaju; düşük ALP'yi hedefle",
        "B12 kaynakları (hayvansal protein) + emilim için sindirim desteği değerlendirmesi",
        "Demir deposu için C vitaminiyle birlikte demir-zengin besinler; çay/kahveyi öğünden ayır",
    ]
    for u in urgent:
        pdf.set_x(20); pdf.set_font("Arial", "", 8.3); pdf.set_text_color(*C_RED)
        pdf.cell(5, 5.5, "→"); pdf.set_text_color(*C_TEXT); pdf.multi_cell(0, 5.5, u)
    pdf.ln(2)
    pdf.set_font("Arial", "B", 9); pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 6, "ORTA VADE (1-3 ay)", ln=True)
    medium = [
        "Sindirim/mide asidi değerlendir (düşük protein+BUN+ALP); gerekirse hekim eşliğinde sindirim desteği",
        "Çinko + B12 + demir durumunu tekrar değerlendir; çinko/bakır dengesine dikkat",
        "Tiroid kofaktörleri: selenyum, iyot ve D vitamini ölçülsün; FT3 + Anti-TPO/Tg ile panel genişlet",
        "Potasyum için bol yeşil sebze; genel olarak besin yoğunluğu yüksek beslenme",
    ]
    for m in medium:
        pdf.set_x(20); pdf.set_font("Arial", "", 8.3); pdf.set_text_color(*C_ORANGE)
        pdf.cell(5, 5.5, "→"); pdf.set_text_color(*C_TEXT); pdf.multi_cell(0, 5.5, m)
    pdf.ln(2)
    pdf.set_font("Arial", "B", 9); pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 6, "UZUN VADE (3-6 ay)", ln=True)
    long_term = [
        "Ferritin (hedef 50–100), B12 (400–700) ve total protein tekrar kontrolü",
        "TSH + Serbest T4 + Serbest T3 tekrar — kofaktör optimizasyonu sonrası tiroidi yeniden değerlendir",
        "ALP/çinko durumunu izle; mükemmel metabolik zemini koru",
    ]
    for lt in long_term:
        pdf.set_x(20); pdf.set_font("Arial", "", 8.3); pdf.set_text_color(*C_GREEN)
        pdf.cell(5, 5.5, "→"); pdf.set_text_color(*C_TEXT); pdf.multi_cell(0, 5.5, lt)

    pdf.section_title("4.5  TAKVİYE / BESLENME ÖNERİLERİ ÖZET (kök-neden odaklı)", color=(50, 70, 100))
    supps = [
        ("Protein", "Her öğün kaliteli protein (1.2-1.6 g/kg)", "Total protein/BUN, kas, bağışıklık"),
        ("Çinko", "Kabak çekirdeği, kırmızı et, deniz ürünleri", "Düşük ALP, tiroid dönüşümü, bağışıklık"),
        ("Vitamin B12", "Hayvansal protein + emilim değerlendirmesi", "Fonksiyonel B12 (400-700)"),
        ("Demir (C vit ile)", "Besinsel öncelik; ferritin <50 izlem", "Ferritin 50-100, enerji"),
        ("Sindirim desteği", "Hekim eşliğinde (mide asidi/enzim)", "Protein, B12, demir, çinko emilimi"),
        ("Selenyum + İyot", "Brezilya fındığı, deniz ürünleri (ölçülsün)", "T4→T3 dönüşümü, tiroid"),
        ("D Vitamini", "Ölçülsün; güneş + besin", "Tiroid, bağışıklık, kemik"),
        ("Magnezyum", "Yeşil yaprak, kuruyemiş", "Enzim kofaktörü, kas, uyku"),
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
        pdf.set_font("Arial", "", 7.4); pdf.set_text_color(*C_TEXT)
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
        "  Metabolik tablo güçlü; öncelik protein/sindirim ve çinko-demir-B12-tiroid kofaktör eksenidir.\n"
        "  Önceki tahlil verisi bulunmadığından trend (iyileşme) analizi yapılmamıştır; kontrol testleriyle izlenmelidir.")

    pdf.output(OUTPUT)
    print(f"PDF oluşturuldu: {OUTPUT}")


if __name__ == "__main__":
    build_report()
