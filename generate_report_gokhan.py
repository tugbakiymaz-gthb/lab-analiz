#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Hasta: GÖKHAN KIYMAZ — Numune: 13.05.2026 (Ahenk Laboratuvarı)
# Önceki sonuç karşılaştırması: 11.09.2025
# Fonksiyonel Laboratuvar Analiz Raporu

from fpdf import FPDF

FONT_PATH    = "/Library/Fonts/Arial Unicode.ttf"
FONT_BOLD    = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
FONT_REGULAR = "/System/Library/Fonts/Supplemental/Arial.ttf"
OUTPUT = "/Users/tugbakiymaz/Desktop/Literatur/HASTA ANALİZ RAPORLARI/GokhanKiymaz_Lab_Raporu_13052026.pdf"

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

    def header(self):
        if self.page_no() == 1:
            return
        self.set_font("Arial", "B", 7)
        self.set_text_color(*C_MED_BLUE)
        self.cell(0, 5, "Nevriye Tuğba Kıymaz | Fonksiyonel Lab Analiz Raporu | Gökhan Kıymaz · 13.05.2026", align="C")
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
    def _ensure(self, h):
        """Kalan alan h mm'den azsa yeni sayfa aç — kutu/başlık bölünmesini önler."""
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
        """status: 'normal' | 'low' | 'high' | 'warn' | 'improve'"""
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
            # multi_cell varsayılanı new_x=RIGHT → imleci satır başına geri al,
            # aksi halde sonraki result_row sağ kenardan başlayıp sayfa dışına taşar.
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


# ─────────────────────────────────────────────────────────────────────────────
def build_report():
    pdf = ReportPDF()
    cols   = ["Test", "Sonuç", "Birim", "Referans Aralığı", "Önceki", "Durum"]
    widths = [72, 20, 14, 30, 18, 24]

    # ══════════════════════════════════════════════════════════════════════════
    # SAYFA 1 – KAPAK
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
    pdf.cell(0, 7, "Bütüncül Değerlendirme · Metabolik Tıp Perspektifi", ln=True)
    pdf.set_x(16)
    pdf.set_font("Arial", "", 9)
    pdf.set_text_color(200, 220, 245)
    pdf.cell(0, 7, "Kaynak: Ahenk Laboratuvarı — Örnek Alım: 13.05.2026  |  Karşılaştırma: 11.09.2025", ln=True)
    pdf.set_text_color(*C_TEXT)

    # Hasta bilgi kartı
    pdf.set_fill_color(*C_LIGHT_BLUE)
    pdf.rect(16, 60, 178, 44, "F")
    pdf.set_xy(20, 63)
    pdf.set_font("Arial", "B", 13)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 8, "Gökhan Kıymaz", ln=True)
    fields = [
        ("Doğum Tarihi / Yaş", "20.04.1977  ·  49 Yaşında"),
        ("Cinsiyet", "Erkek"),
        ("Numune Tarihi", "13.05.2026  ·  11:46"),
        ("İsteyen Hekim", "Dr. Deniz Şimşek"),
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

    # Özet kutuları
    pdf.set_xy(16, 110)
    pdf.set_font("Arial", "B", 9)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 6, "RAPOR ÖZETİ", ln=True)

    boxes = [
        ("(!) DİKKAT GEREKEN\n    (fonksiyonel)", "11", C_ORANGE, (255, 245, 225)),
        ("(^) YÜKSEK / REF\n    ÜSTÜ", "6", C_RED,    C_RED_BG),
        ("(v) DÜŞÜK / REF\n    ALTI", "2", C_RED,   C_RED_BG),
        ("(+) İYİLEŞEN\n    DEĞERLER", "8", C_GREEN, C_GREEN_BG),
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

    # En kritik bulgu şeridi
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
        "Baskın örüntü İNSÜLİN DİRENCİ + ATEROJENİK DİSLİPİDEMİ (Tip B). HOMA-IR 4.3, açlık insülini "
        "yüksek-normal (19.1), HbA1c prediyabet bandında (5.74), trigliserit 320 ve HDL 35 → TG/HDL 9.1. "
        "Lipoprotein alt-grup analizi küçük-yoğun LDL baskın 'Tip B' paterni ve YÜKSEK kardiyovasküler risk "
        "gösteriyor. İkinci öncelik: D vitamini fazlalığı (139 µg/L, toksik banda yaklaşıyor) — takviye dozu "
        "geri çekilmeli. Kök neden insülin direncidir; düzeltilince lipid ve karaciğer tablosu da gerileyecektir.")

    # Yasal uyarı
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

    # İçindekiler
    pdf.set_xy(16, 198)
    pdf.set_font("Arial", "B", 9)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 6, "İÇİNDEKİLER", ln=True)
    contents = [
        "1.  Biyokimya Paneli (Glukoz/İnsülin, Lipid + Lipoprotein Alt-Grupları, Karaciğer, Böbrek, Mineral, Demir, İnflamasyon)",
        "2.  Hormon ve Mikronütrient Paneli (Tiroid, D Vitamini/PTH, Seks Hormonları, B12/Folat, Kortizol)",
        "3.  Hematoloji (Tam Kan Sayımı, Diferansiyel, Trombosit Parametreleri)",
        "4.  Genel Değerlendirme, Patern Analizi ve Öncelikli Eylem Planı",
    ]
    for c in contents:
        pdf.set_x(20)
        pdf.set_font("Arial", "", 8.2)
        pdf.set_text_color(*C_TEXT)
        pdf.multi_cell(174, 5.2, c)

    # ══════════════════════════════════════════════════════════════════════════
    # SAYFA 2 – BİYOKİMYA
    # ══════════════════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title("1. BİYOKİMYA PANELİ")

    # 1.1 Glukoz & İnsülin
    pdf.sub_title("1.1  Glukoz Metabolizması ve İnsülin Direnci")
    pdf.table_header(cols, widths)
    pdf.result_row("Glukoz (Açlık Kan Şekeri), Plazma", "91", "mg/dL", "70 – 100", "warn", "91",
                   "Lab normal; fonksiyonel optimal 75–86. İnsülin direnci tablosuyla birlikte değerlendirilmeli.")
    pdf.result_row("HbA1c (DCCT)", "5.74", "%", "3.5 – 5.7", "high", "5.50",
                   "Referans ÜSTÜ — PREDİYABET bandına (5.7–6.4) girdi. Önceki 5.50'den yükseldi. Hedef < 5.4.")
    pdf.result_row("HbA1c (IFCC)", "39.2", "mmol/mol", "22 – 39", "high", "36.6",
                   "Aynı paterni doğruluyor — prediyabet sınırı aşıldı.")
    pdf.result_row("HbA1c eAG (Tahmini Ort. Glukoz)", "118", "mg/dL", "< 100 (fonk.)", "high", "111",
                   "Son ~3 ayın ortalama glukozu 118 — açlık değerinden yüksek; tokluk yüklenmesi olası.")
    pdf.result_row("İnsülin (Açlık)", "19.1", "mU/L", "2.6 – 24.9", "warn", "18.0",
                   "Lab normal ama fonksiyonel optimal 3–8 mU/L'nin çok üstünde — hiperinsülinemi.")
    pdf.result_row("HOMA-IR", "4.3", "Indeks", "< 2.5", "high", "4.0",
                   "İnsülin direnci NET (19.1 x 91 / 405 = 4.3). Önceki 4.0'dan arttı. Fonksiyonel hedef < 1.5.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – İnsülin Direnci (ANA SORUN)",
        ["HOMA-IR 4.3 + açlık insülini 19.1: hücreler insüline direnç gösteriyor, pankreas telafi için",
         "fazla insülin salgılıyor. HbA1c'nin 5.50'den 5.74'e (prediyabet) çıkması bu sürecin",
         "ilerlediğini gösteriyor — açlık glukozu hâlâ 'normal' görünse de zemin bozuluyor.",
         "Hiperinsülinemi; yüksek trigliserit, düşük HDL, ürik asit ve ALT artışının ORTAK kök nedeni.",
         "Bu tek değişkeni düzeltmek (beslenme + egzersiz + uyku) zincirin tamamını gevşetir."],
        bg=C_RED_BG, title_color=C_RED)

    # 1.2 Lipid
    pdf.sub_title("1.2  Lipid Profili")
    pdf.table_header(cols, widths)
    pdf.result_row("Total Kolesterol", "251", "mg/dL", "< 200", "high", "227",
                   "Referans ÜSTÜ ve önceki 227'den yükseldi.")
    pdf.result_row("Trigliserit", "320", "mg/dL", "< 150", "high", "322",
                   "Belirgin yüksek. TG/HDL = 320/35 = 9.1 → güçlü insülin direnci ve sdLDL göstergesi.")
    pdf.result_row("HDL Kolesterol", "35", "mg/dL", "> 59", "low", "35",
                   "Referans ALTI ve sabit. Kardiyoprotektif kapasite düşük (fonk. hedef > 60).")
    pdf.result_row("LDL Kolesterol (Direkt)", "127", "mg/dL", "< 130", "warn", "127",
                   "Lab sınırda 'normal'; ANCAK partikül analizi Tip B (küçük-yoğun) — gerçek risk daha yüksek.")
    pdf.result_row("Apolipoprotein B (ApoB)", "0.86", "g/L", "0.45 – 1.39", "warn", "—",
                   "Aterojenik partikül yükü. Fonksiyonel hedef < 0.80 g/L — hafif üstünde.")
    pdf.result_row("Apolipoprotein A1 (ApoA1)", "1.38", "g/L", "0.9 – 1.7", "normal", "—")
    pdf.result_row("ApoB / ApoA1 Oranı", "0.6", "", "< 0.7 düşük risk", "normal", "—",
                   "Oran düşük risk bandında — olumlu tek lipid göstergesi.")
    pdf.result_row("Lipoprotein (a)", "0.06", "g/L", "< 0.5", "normal", "—",
                   "DÜŞÜK — genetik kardiyovasküler risk düşük (güçlü olumlu bulgu).")
    pdf.result_row("Lp-PLA2 (PLAC Test)", "126", "ng/mL", "< 250", "normal", "—",
                   "Vasküler inflamasyon belirteci normal — plak inflamasyonu aktif değil (olumlu).")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – Lipid",
        ["Klasik aterojenik dislipidemi: yüksek TG (320) + düşük HDL (35) + 'normal' görünen LDL-C.",
         "TG/HDL = 9.1 (hedef < 2) ve Total/HDL = 7.2 (hedef < 3.5) → her ikisi de insülin direncinin",
         "lipid ayak izi. LDL-C tek başına yanıltıcı; partikül kalitesi (alt-grup) belirleyici (bkz 1.3).",
         "Olumlu yan: Lp(a) çok düşük ve Lp-PLA2 normal — genetik ve inflamatuvar risk katmanı düşük.",
         "Yüksek lipid burada karaciğerden çok İNSÜLİN DİRENCİ kaynaklı; statin değil, kök neden önce."],
        bg=(255, 250, 235))

    # 1.3 Lipoprotein alt-grupları
    pdf.sub_title("1.3  Lipoprotein Alt-Grup Analizi (LDL Alt Grupları + Small Dense LDL)")
    pdf.table_header(cols, widths)
    pdf.result_row("VLDL", "77", "mg/dL", "0 – 22", "high", "—",
                   "Belirgin yüksek — trigliseritten zengin partiküller (insülin direnci ile uyumlu).")
    pdf.result_row("IDL-B", "36", "mg/dL", "0 – 15", "high", "—")
    pdf.result_row("IDL-C", "43", "mg/dL", "0 – 23", "high", "—",
                   "Ara yoğunluklu lipoproteinler yüksek — aterojenik kalıntı partiküller.")
    pdf.result_row("LDL-4 (Small Dense LDL)", "2", "mg/dL", "< 1", "high", "—",
                   "Küçük-yoğun, en aterojenik LDL alt-grubu referans üstünde.")
    pdf.result_row("HDL (Lipoprofil)", "36", "mg/dL", "> 40", "low", "—")
    pdf.result_row("Ortalama LDL Partikül Boyutu", "264.5", "Å", "> 265 (Tip A)", "warn", "—",
                   "264.5 Å = TİP B. Eşik altında — küçük-yoğun LDL baskın patern.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – Lipoprotein Tip B (KARDİYOVASKÜLER ÖNCELİK)",
        ["Laboratuvar sonucu: TİP B — kalp-damar hastalığı açısından risk düzeyi YÜKSEK.",
         "Toplam LDL-C 'normal' olsa da partiküller küçük, yoğun ve çok sayıda; bu partiküller damar",
         "duvarına daha kolay girer ve okside olur. Risk, standart LDL-C'nin gösterdiğinden fazladır.",
         "Tip B paterni neredeyse her zaman insülin direnci + yüksek trigliserit zemininde oluşur →",
         "TG düşürülünce (şeker/rafine karbonhidrat kısıtı + omega-3) partiküller büyür, Tip A'ya döner.",
         "Takip için ApoB en iyi tek belirteç; hedef ilerleyen kontrolde ApoB < 0.80 g/L."],
        bg=C_RED_BG, title_color=C_RED)

    # 1.4 Karaciğer
    pdf.sub_title("1.4  Karaciğer Enzimleri ve Pankreas")
    pdf.table_header(cols, widths)
    pdf.result_row("AST (SGOT)", "17", "U/L", "< 40", "normal", "16",
                   "Optimal (< 25) — hepatosellüler stres yok.")
    pdf.result_row("ALT (SGPT)", "29", "U/L", "< 41", "warn", "15",
                   "Lab normal ama fonksiyonel optimal < 25. Önceki 15'ten ~2 katına çıktı — başlangıç yağlanma.")
    pdf.result_row("GGT", "23", "U/L", "< 61", "warn", "22",
                   "Fonksiyonel optimal < 25 sınırında — oksidatif stres / detoks yükü izlemi.")
    pdf.result_row("ALP (Alkalen Fosfataz)", "82", "U/L", "40 – 129", "normal", "80")
    pdf.result_row("LDH", "215", "U/L", "0 – 250", "normal", "198")
    pdf.result_row("CK (Kreatin Kinaz)", "98", "U/L", "0 – 200", "normal", "113")
    pdf.result_row("Total Bilirubin", "0.46", "mg/dL", "< 1.4", "normal", "0.43")
    pdf.result_row("Amilaz", "90", "U/L", "28 – 100", "normal", "76")
    pdf.result_row("Lipaz", "32", "U/L", "13 – 60", "normal", "35")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – Karaciğer",
        ["ALT'nin 15'ten 29'a yükselmesi (AST sabitken) tek başına en anlamlı karaciğer sinyali:",
         "ALT > AST ve artan trend → hepatik yağlanma (NAFLD) başlangıcına işaret eder; insülin",
         "direnci ve yüksek trigliseritle birebir uyumlu. Henüz hafif ve geri döndürülebilir aşamada.",
         "GGT 23 üst-optimal — glutatyon/detoks yükü hafif artmış olabilir.",
         "İnsülin direnci ve trigliserit düzeldikçe ALT/GGT'nin de gerilemesi beklenir."],
        bg=(255, 250, 235))

    # ══════════════════════════════════════════════════════════════════════════
    # SAYFA 3 – BİYOKİMYA (devam)
    # ══════════════════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title("1. BİYOKİMYA PANELİ (devam)")

    # 1.5 Böbrek
    pdf.sub_title("1.5  Böbrek Fonksiyon Testleri")
    pdf.table_header(cols, widths)
    pdf.result_row("Üre", "22", "mg/dL", "17 – 49", "normal", "22")
    pdf.result_row("BUN (Kan Üre Azotu)", "10", "mg/dL", "6 – 20", "normal", "10")
    pdf.result_row("Kreatinin", "0.95", "mg/dL", "0.70 – 1.20", "normal", "1.00")
    pdf.result_row("eGFR (tahmini GFH)", "94", "mL/dk/1.73", "> 90", "improve", "88",
                   "Önceki 88'den 94'e yükseldi — böbrek filtrasyonu iyileşti.")
    pdf.result_row("Ürik Asit", "6.0", "mg/dL", "3.4 – 7.0", "warn", "7.0",
                   "Önceki 7.0'dan geriledi (iyileşme) ama fonksiyonel optimal 4–6 üst sınırında. Fruktoz/pürin izlemi.")
    pdf.result_row("Total Protein", "69.8", "g/L", "64 – 83", "normal", "68.5")
    pdf.result_row("Albumin", "44.8", "g/L", "35.0 – 52.0", "normal", "44.8",
                   "İyi protein durumu ve karaciğer sentez fonksiyonu.")
    pdf.ln(2)

    # 1.6 Elektrolit & Mineral
    pdf.sub_title("1.6  Elektrolitler, Mineraller ve Eser Elementler")
    pdf.table_header(cols, widths)
    pdf.result_row("Sodyum (Na)", "145", "mmol/L", "136 – 145", "warn", "143",
                   "Referansın tam üst sınırında — hidrasyon/tuz alımı gözden geçirilebilir.")
    pdf.result_row("Potasyum (K)", "3.7", "mmol/L", "3.5 – 5.1", "warn", "3.6",
                   "Lab normal ama fonksiyonel optimal 4.0–4.5'in altında — sebze/potasyum alımı artırılmalı.")
    pdf.result_row("Kalsiyum (Ca)", "9.3", "mg/dL", "8.6 – 10.0", "normal", "8.8",
                   "Üst-normal; yüksek D vitamini bağlamında izlenmeli (bkz. 2.2).")
    pdf.result_row("Magnezyum (Serum)", "2.3", "mg/dL", "1.6 – 2.6", "normal", "2.2")
    pdf.result_row("Magnezyum (Eritrosit içi)", "5.7", "mg/dL", "3.6 – 7.5", "improve", "4.3",
                   "Hücre içi Mg deposu 4.3'ten 5.7'ye yükseldi — gerçek doku durumu iyileşti (serumdan güvenilir).")
    pdf.result_row("Çinko (Tam Kan)", "652", "µg/dL", "450 – 750", "improve", "562",
                   "Önceki 562'den 652'ye yükseldi — çinko durumu güçlendi.")
    pdf.result_row("Çinko (Eritrosit içi)", "1344", "µg/dL", "1000 – 1800", "normal", "1092")
    pdf.result_row("Bakır (Cu)", "96", "µg/dL", "70 – 130", "normal", "92")
    pdf.result_row("Selenyum (Se)", "94", "µg/L", "70 – 150", "warn", "74",
                   "74'ten 94'e yükseldi (iyileşme) ama fonksiyonel optimal 100–130'un altında — T4→T3 için önemli.")
    pdf.result_row("İyot, İdrar (spot)", "51", "µg/L", "100 – 200", "low", "103",
                   "Referans ALTI — hafif iyot eksikliği (50–99). Önceki 103 normaldi; düştü. Tiroid için kritik.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – Mineraller",
        ["Eser element tablosunda belirgin iyileşme var: hücre içi magnezyum (4.3→5.7), çinko (562→652)",
         "ve selenyum (74→94) yükseldi. Bu, mineral desteğinin/diyetin işe yaradığını gösteriyor.",
         "İki istisna öne çıkıyor: İYOT idrar 51 (hafif eksiklik) ve selenyum hâlâ optimal altı —",
         "ikisi de tiroidde T4→T3 dönüşümünün kofaktörü; düşük FT3 ile birlikte anlamlı (bkz 2.1).",
         "Potasyum alt bantta — bol sebze/yeşillik ile çıkması metabolik ve tansiyon açısından yararlı."],
        bg=(255, 250, 235))

    # 1.7 Demir
    pdf.sub_title("1.7  Demir Metabolizması")
    pdf.table_header(cols, widths)
    pdf.result_row("Demir (Fe)", "91", "µg/dL", "59 – 158", "normal", "112")
    pdf.result_row("Total Demir Bağlama Kap. (TIBC)", "351", "µg/dL", "250 – 425", "normal", "332")
    pdf.result_row("Transferrin Satürasyonu", "26", "%", "15 – 45", "normal", "34",
                   "Optimal banda yakın (25–35). Anlık değer; ferritin depoyu daha iyi yansıtır.")
    pdf.result_row("Ferritin", "103", "µg/L", "30 – 400", "normal", "105",
                   "Sağlıklı depo (erkek için optimal 75–150). İnflamasyon yokken güvenilir.")
    pdf.result_row("Holo-Transkobalamin (Aktif B12)", "154", "pmol/L", "25 – 165", "improve", "74",
                   "74'ten 154'e yükseldi — aktif/biyoyararlı B12 belirgin iyileşti.")
    pdf.ln(2)

    # 1.8 İnflamasyon
    pdf.sub_title("1.8  İnflamasyon ve Metilasyon Belirteçleri")
    pdf.table_header(cols, widths)
    pdf.result_row("CRP (C-Reaktif Protein)", "2.3", "mg/L", "< 5", "warn", "2.2",
                   "Lab normal; fonksiyonel optimal < 1.0. Hafif düşük-gradlı inflamasyon (metabolik kaynaklı olası).")
    pdf.result_row("Homosistein", "6.7", "µmol/L", "5.1 – 19", "improve", "8.1",
                   "8.1'den 6.7'ye geriledi — metilasyon ve B vitamini durumu iyi (fonk. hedef < 8).")
    pdf.result_row("Seruloplazmin", "0.22", "g/L", "0.15 – 0.30", "normal", "0.20")
    pdf.result_row("G6PD", "12.1", "U/g Hb", "7 – 20.5", "normal", "11.4")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Not – İnflamasyon",
        ["CRP 2.3 lab normal ama fonksiyonel hedef < 1.0. NLR 1.9 (bkz. Hematoloji) ile birlikte",
         "değerlendirildiğinde sistemik inflamasyon hafif — büyük olasılıkla visseral yağ / insülin",
         "direnci kaynaklı. Homosisteinin düşmesi (8.1→6.7) metilasyon açısından olumlu bir gelişme.",
         "İnsülin direnci ve trigliserit düzeldikçe CRP'nin de < 1.0'e gerilemesi beklenir."],
        bg=(255, 250, 235))

    # ══════════════════════════════════════════════════════════════════════════
    # SAYFA 4 – HORMON & MİKRONÜTRİENT
    # ══════════════════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title("2. HORMON VE MİKRONÜTRİENT PANELİ", color=C_MED_BLUE)

    # 2.1 Tiroid
    pdf.sub_title("2.1  Tiroid Fonksiyonları")
    pdf.table_header(cols, widths)
    pdf.result_row("TSH", "0.91", "mU/L", "0.27 – 4.20", "normal", "1.31",
                   "Optimal banda yakın (fonk. 1.0–2.0). Hafif düşük-normal.")
    pdf.result_row("Serbest T4 (FT4)", "1.29", "ng/dL", "0.93 – 1.70", "normal", "1.32",
                   "Optimal aralıkta — hammadde hormonu yeterli.")
    pdf.result_row("Serbest T3 (FT3)", "2.49", "pg/mL", "2.00 – 4.40", "warn", "2.49",
                   "Düşük-normal ve sabit. Fonksiyonel optimal 3.0–4.0. Aktif hormon düşük → dönüşüm sorunu.")
    pdf.result_row("Anti-TPO", "0.30", "U/mL", "< 5.6", "normal", "0.29",
                   "Negatif — Hashimoto/otoimmün tiroidit yok.")
    pdf.result_row("Anti-Tg", "0.40", "IU/mL", "< 4.1", "normal", "0.37", "Negatif.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – Tiroid (Dönüşüm İzlemi)",
        ["FT4 (1.29) ve TSH (0.91) iyi olmasına rağmen FT3 (2.49) düşük-normal ve sabit:",
         "klasik T4→T3 dönüşüm zayıflığı tablosu (5'-deiyodinaz). Antikorlar negatif → otoimmün değil.",
         "Dönüşümün kofaktörleri burada yetersiz: İYOT idrar 51 (eksik) + selenyum 94 (optimal altı).",
         "Ek olarak yüksek kortizol ve insülin direnci de periferik T4→T3 dönüşümünü baskılar.",
         "Öneri: iyot (deniz ürünleri/kontrollü) + selenyum + stres yönetimi; FT3'ü 6–8 hafta sonra tekrarla."],
        bg=C_YELLOW_BG)

    # 2.2 D Vitamini & PTH
    pdf.sub_title("2.2  D Vitamini – PTH – Kalsiyum Aksı")
    pdf.table_header(cols, widths)
    pdf.result_row("25-OH Vitamin D", "139", "µg/L", "30 – 80", "high", "127",
                   "Referans ÜSTÜ (Yüksek bandı 80–150). Önceki 127'den yükseldi — toksik eşiğe (>150) yaklaşıyor.")
    pdf.result_row("Paratiroid Hormon (iPTH)", "28.4", "ng/L", "12 – 65", "normal", "40.8",
                   "40.8'den 28.4'e baskılandı — yüksek D vitamini ile uyumlu fizyolojik yanıt.")
    pdf.result_row("Kalsiyum (Ca)", "9.3", "mg/dL", "8.6 – 10.0", "normal", "8.8",
                   "Üst-normal; D vitamini fazlalığı bağlamında kalsiyum izlenmeli.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – D Vitamini Fazlalığı (DİKKAT)",
        ["D vitamini 139 µg/L: fonksiyonel optimal (50–80) ve laboratuvar referansının (30–80) çok üstünde.",
         "127'den 139'a yükselmesi + PTH'nin baskılanması (40.8→28.4) + kalsiyumun üst-normale kayması",
         "→ aşırı/yüksek doz D takviyesi tablosu. >150 toksik banttır; bu yöne gidiş istenmez.",
         "ÖNERİ: D vitamini takviyesi DURDURULMALI veya belirgin azaltılmalı; 6–8 hafta sonra tekrar",
         "bakılıp 50–80 bandına çekilmeli. Yüksek doz D + yüksek kalsiyum damar/böbrek açısından risklidir."],
        bg=C_RED_BG, title_color=C_RED)

    # 2.3 Seks Hormonları
    pdf.sub_title("2.3  Seks Hormonları (Erkek)")
    pdf.table_header(cols, widths)
    pdf.result_row("Total Testosteron", "3.49", "µg/L", "2.49 – 8.36", "warn", "2.81",
                   "= 349 ng/dL. Önceki 2.81'den arttı (iyileşme) ama fonksiyonel optimal 600–900 ng/dL altında.")
    pdf.result_row("Serbest Testosteron", "19.50", "ng/L", "6.6 – 30", "normal", "21.50",
                   "Aralık içinde — biyoyararlı testosteron makul.")
    pdf.result_row("SHBG", "25.7", "nmol/L", "20.6 – 76.7", "normal", "23.8",
                   "Alt-normal. İnsülin direncinde SHBG tipik olarak baskılanır.")
    pdf.result_row("Estradiol (E2)", "31.0", "ng/L", "11.3 – 43.2", "normal", "34.6")
    pdf.result_row("DHEA-SO4", "193.3", "µg/dL", "44.3 – 331.0", "normal", "185.4")
    pdf.result_row("Total PSA", "1.19", "µg/L", "0 – 2.50", "normal", "1.07",
                   "Prostat belirteci normal aralıkta.")
    pdf.result_row("IgE Total", "43.8", "IU/mL", "< 100", "normal", "49.4")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Not – Testosteron / İnsülin İlişkisi",
        ["Total testosteron 349 ng/dL düşük-normal; serbest testosteron makul ama SHBG baskılı (25.7).",
         "İnsülin direnci, visseral yağ ve yüksek estradiol/aromataz testosteronu düşürebilir →",
         "düşük testosteron da insülin direncini besler (kısır döngü). İyi haber: 2.81'den 3.49'a artış var.",
         "Kilo/visseral yağ azalması, çinko (zaten iyi) ve uyku düzeltmesi testosteronu doğal yükseltir."],
        bg=(240, 248, 255))

    # 2.4 B12/Folat
    pdf.sub_title("2.4  B12, Folat ve Aktif B12")
    pdf.table_header(cols, widths)
    pdf.result_row("Vitamin B12 (Kobalamin)", "556", "ng/L", "180 – 914", "improve", "306",
                   "306'dan 556'ya yükseldi — fonksiyonel optimal (400–700) banda girdi.")
    pdf.result_row("Folik Asit (Folat)", "24.27", "µg/L", "3.89 – 26.80", "normal", "21.00",
                   "Üst-optimal — folat durumu güçlü.")
    pdf.result_row("Holo-Transkobalamin (Aktif B12)", "154", "pmol/L", "25 – 165", "improve", "74",
                   "Biyoyararlı B12 belirgin iyileşti (bkz. 1.7).")
    pdf.ln(2)

    # 2.5 Kortizol
    pdf.sub_title("2.5  Kortizol (Adrenal/Stres)")
    pdf.table_header(cols, widths)
    pdf.result_row("Kortizol, Total (Serum)", "19.4", "µg/dL", "Sabah 6.02 – 18.4", "high", "16.5",
                   "Sabah referansının (18.4) ÜZERİNDE. Önceki 16.5'ten yükseldi — stres yükü artıyor.")
    pdf.result_row("Kortizol (Tükrük, 07–09)", "0.69", "µg/dL", "0.27 – 1.18", "normal", "0.55",
                   "Tükrük (serbest) kortizol aralık içinde — sabah uyanma yanıtı korunmuş.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Not – Kortizol",
        ["Serum total kortizol sabah üst sınırın hafif üzerinde (19.4) ve yükselen trendde (16.5→19.4).",
         "Tükrük kortizolün normal olması ağır bir adrenal disregülasyon olmadığını gösteriyor; tablo",
         "daha çok kronik düşük-orta düzey stres yüküyle uyumlu. Yüksek kortizol kan şekerini ve insülin",
         "direncini, ayrıca T4→T3 dönüşümünü olumsuz etkiler — stres yönetimi metabolik açıdan da önemli."],
        bg=(255, 250, 235))

    # ══════════════════════════════════════════════════════════════════════════
    # SAYFA 5 – HEMATOLOJİ
    # ══════════════════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title("3. HEMATOLOJİ (TAM KAN SAYIMI)", color=(80, 30, 100))

    pdf.sub_title("3.1  Eritrosit Serisi")
    pdf.table_header(cols, widths)
    pdf.result_row("Eritrosit (RBC)", "4.79", "milyon/µL", "4.2 – 5.6", "normal", "5.05")
    pdf.result_row("Hemoglobin (Hgb)", "14.6", "g/dL", "13.1 – 17.2", "normal", "14.3")
    pdf.result_row("Hematokrit (Hct)", "44.8", "%", "39 – 50", "normal", "46.1")
    pdf.result_row("MCV", "93.5", "fL", "81 – 101", "normal", "91.3",
                   "Optimal aralıkta — eritrosit boyutu normal, demir/B12 dengeli.")
    pdf.result_row("MCH", "30.5", "pg", "27 – 35", "normal", "28.3")
    pdf.result_row("MCHC", "32.6", "g/dL", "32 – 36", "normal", "31.0")
    pdf.result_row("RDW-CV", "13.8", "%", "0 – 15", "normal", "14.3")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Not – Eritrosit",
        ["Kırmızı seri tümüyle sağlıklı: Hgb, MCV, MCH, MCHC optimal aralıkta. Ferritin de yeterli (103).",
         "Demir/B12 eksikliği yok; aksine aktif B12 ve folat iyileşmiş durumda. Anemi yönünde bulgu yok."],
        bg=C_GREEN_BG, title_color=C_GREEN)

    pdf.sub_title("3.2  Lökosit Serisi (Diferansiyel)")
    pdf.table_header(cols, widths)
    pdf.result_row("Lökosit (WBC)", "8.58", "bin/µL", "4.5 – 11", "normal", "7.98")
    pdf.result_row("Nötrofil #", "5.13", "bin/µL", "1.4 – 6.4", "normal", "4.97")
    pdf.result_row("Nötrofil %", "59.8", "%", "36 – 66", "normal", "62.3")
    pdf.result_row("Lenfosit #", "2.72", "bin/µL", "1 – 4.8", "normal", "2.35")
    pdf.result_row("Lenfosit %", "31.7", "%", "22 – 40", "normal", "29.4")
    pdf.result_row("Monosit #", "0.65", "bin/µL", "0.2 – 0.8", "normal", "0.60")
    pdf.result_row("Monosit %", "7.6", "%", "4.0 – 8.0", "warn", "7.5",
                   "Üst-normal; kronik düşük-gradlı inflamasyon/gut zemini ile uyumlu olabilir (CRP ile birlikte).")
    pdf.result_row("Eozinofil #", "0.00", "bin/µL", "0 – 0.7", "normal", "0.00")
    pdf.result_row("Bazofil #", "0.08", "bin/µL", "0 – 0.5", "normal", "0.06")
    pdf.result_row("Nötrofil/Lenfosit Oranı (NLR)", "1.89", "", "< 2.0 optimal", "warn", "—",
                   "5.13/2.72 = 1.89 → sınırda. Sistemik inflamasyon hafif yükselme eğiliminde.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Not – Lökosit / İmmün",
        ["WBC ve diferansiyel dengeli. NLR 1.89 fonksiyonel sınırda (< 2.0) — hafif inflamatuvar eğilim;",
         "monosit % üst-normal ile birlikte düşünüldüğünde metabolik (visseral yağ) kaynaklı düşük-gradlı",
         "inflamasyon yorumu desteklenir. Akut enfeksiyon/alerji yönünde bulgu yok (eozinofil 0)."],
        bg=(240, 248, 255))

    pdf.sub_title("3.3  Trombosit Parametreleri")
    pdf.table_header(cols, widths)
    pdf.result_row("Trombosit (Plt)", "266", "bin/µL", "150 – 400", "normal", "246")
    pdf.result_row("MPV (Ort. Trombosit Hacmi)", "10.9", "fL", "7.8 – 11", "warn", "10.8",
                   "Üst sınırda — hafif trombosit aktivasyonu; inflamasyon/oksidatif stres ile uyumlu olabilir.")
    pdf.result_row("PDW", "12.6", "fL", "9 – 17", "normal", "13.0")
    pdf.result_row("PCT", "0.29", "%", "0.19 – 0.36", "normal", "0.27")
    pdf.result_row("P-LCR", "32", "%", "13 – 43", "normal", "32")
    pdf.ln(2)

    pdf.sub_title("3.4  Çölyak / Bağırsak Otoimmün Tarama")
    pdf.table_header(cols, widths)
    pdf.result_row("IgA (Total)", "2.56", "g/L", "0.70 – 4.00", "normal", "2.57",
                   "Yeterli — IgA eksikliği yok, çölyak testleri güvenilir.")
    pdf.result_row("Anti-Transglutaminaz IgA", "< 2.00", "RU/mL", "< 20 Negatif", "normal", "< 2.00",
                   "Negatif.")
    pdf.result_row("Anti-Gliadin (Deamide) IgG", "< 2.00", "GB/mL", "< 25 Negatif", "normal", "< 2.00",
                   "Negatif — aktif çölyak göstergesi yok.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Not – Çölyak Taraması",
        ["Çölyak antikorları negatif ve IgA yeterli → aktif çölyak hastalığı dışlanır.",
         "Bu, malabsorpsiyonun düşük olduğunu ve mineral/B12 iyileşmesinin emilimle uyumlu olduğunu destekler."],
        bg=C_GREEN_BG, title_color=C_GREEN)

    # ══════════════════════════════════════════════════════════════════════════
    # SAYFA 6 – GENEL DEĞERLENDİRME
    # ══════════════════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title("4. GENEL DEĞERLENDİRME VE ÖNCELİKLİ EYLEM PLANI", color=C_DARK_BLUE)

    # 4.1 Güçlü değerler / iyileşmeler
    pdf.sub_title("4.1  Güçlü Değerler ve Önceki Tahlile Göre İyileşmeler")
    strengths = [
        "B12 belirgin yükseldi (306 → 556) ve aktif B12 (74 → 154) — fonksiyonel banda girdi",
        "Hücre içi magnezyum (4.3 → 5.7) ve çinko (562 → 652) iyileşti — mineral durumu güçlendi",
        "Homosistein düştü (8.1 → 6.7) — metilasyon kapasitesi iyi",
        "Ürik asit geriledi (7.0 → 6.0); eGFR yükseldi (88 → 94) — böbrek metabolik açıdan iyiye gitti",
        "Ferritin yeterli (103), demir dengeli; kırmızı seri (Hgb, MCV, MCH) tümüyle optimal",
        "Lp(a) çok düşük (0.06) ve Lp-PLA2 normal — genetik ve vasküler inflamatuvar risk düşük",
        "Çölyak antikorları negatif; karaciğer sentez (albümin) ve böbrek fonksiyonu sağlıklı",
        "Anti-TPO/Anti-Tg negatif — tiroid otoimmünitesi yok",
    ]
    for item in strengths:
        pdf.set_x(18)
        pdf.set_font("Arial", "", 8.5)
        pdf.set_text_color(*C_GREEN)
        pdf.cell(5, 5.5, "(+)")
        pdf.set_text_color(*C_TEXT)
        pdf.multi_cell(0, 5.5, item)
    pdf.ln(2)

    # 4.2 Dikkat gerektiren
    pdf.sub_title("4.2  Dikkat Gerektiren Alanlar (öncelik sırasıyla)")
    concerns = [
        ("İnsülin direnci (HOMA-IR 4.3, insülin 19.1)", "EN YÜKSEK ÖNCELİK — tüm metabolik zincirin kök nedeni"),
        ("Trigliserit 320 / HDL 35 (TG/HDL 9.1)", "Aterojenik dislipidemi; insülin direncinin lipid ayak izi"),
        ("Lipoprotein Tip B (sdLDL baskın)", "KV risk YÜKSEK — LDL-C 'normal' olsa da partikül kalitesi kötü"),
        ("HbA1c 5.74 (prediyabet) ↑", "5.50'den yükseldi — glikasyon trendi ilerliyor"),
        ("D vitamini 139 µg/L (fazlalık) ↑", "Takviye dozu DURDUR/azalt; toksik eşiğe yaklaşıyor"),
        ("Total Kolesterol 251 ↑", "İnsülin direnci/dislipidemi bağlamında; kök nedenle gerileyecek"),
        ("Kortizol total 19.4 (ref üstü) ↑", "Stres yükü; kan şekeri ve T4→T3 dönüşümünü kötüleştirir"),
        ("FT3 2.49 + İyot 51 + Selenyum 94", "T4→T3 dönüşüm zayıflığı; iyot/selenyum kofaktör eksiği"),
        ("ALT 29 (15 → 29 artış)", "Başlangıç hepatik yağlanma (NAFLD) sinyali"),
        ("CRP 2.3 / NLR 1.9 / Monosit üst-normal", "Hafif düşük-gradlı inflamasyon (metabolik kaynaklı)"),
        ("Potasyum 3.7 (fonk. alt sınır)", "Sebze/potasyum alımı artırılmalı"),
    ]
    for title, detail in concerns:
        pdf.set_x(18)
        pdf.set_font("Arial", "B", 8.5)
        pdf.set_text_color(*C_ORANGE)
        pdf.cell(5, 5.5, "(!)")
        pdf.set_font("Arial", "B", 8.0)
        pdf.cell(70, 5.5, title)
        pdf.set_font("Arial", "", 7.8)
        pdf.set_text_color(*C_TEXT)
        pdf.multi_cell(0, 5.5, detail)

    # ── Patern analizi ────────────────────────────────────────────────────────
    pdf.section_title("4.3  Bütüncül Patern Analizi", color=C_DARK_BLUE)
    patterns = [
        ("İnsülin Direnci → Metabolik Sendrom (ANA PATERN)",
         "HOMA-IR 4.3 + insülin 19.1 + HbA1c 5.74 (prediyabet) + TG 320 + HDL 35 + ürik asit üst sınır\n"
         "    + ALT artışı = klasik metabolik sendrom tablosu. Hiperinsülinemi tüm bu değerlerin ORTAK\n"
         "    kök nedeni. Tek hedef bu zemini geri çevirmek; gerisi ardından düzelir."),
        ("Aterojenik Dislipidemi (Lipoprotein Tip B)",
         "İnsülin direnci → karaciğerde VLDL/trigliserit üretimi artar (VLDL 77, TG 320) → HDL düşer (35)\n"
         "    → LDL küçük-yoğun forma (Tip B, sdLDL) döner. LDL-C 'normal' görünse de KV risk YÜKSEK.\n"
         "    Lp(a) düşük olması tek koruyucu katman; takip ApoB ile yapılmalı (hedef < 0.80)."),
        ("D Vitamini Fazlalığı (iyatrojenik)",
         "D vitamini 127 → 139'a çıkmış, PTH baskılanmış (40.8 → 28.4), kalsiyum üst-normal: yüksek doz\n"
         "    takviyeye bağlı fazlalık. >150 toksiktir. Doz DURDUR/azalt; 50–80 bandı hedeflenmeli.\n"
         "    Bu, hastanın aktif olarak değiştirebileceği en hızlı düzeltme."),
        ("Tiroid Dönüşüm Zayıflığı (öforik, otoimmün değil)",
         "FT4 ve TSH iyi ama FT3 düşük-normal (2.49) ve sabit. Antikorlar negatif. Kofaktörler eksik:\n"
         "    iyot idrar 51 (düşük) + selenyum 94 (optimal altı) + yüksek kortizol + insülin direnci\n"
         "    → periferik T4→T3 dönüşümünü baskılıyor. İyot/selenyum + stres/metabolik düzeltme ile çözülür."),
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

    # ── Eylem planı ───────────────────────────────────────────────────────────
    pdf.section_title("4.4  ÖNCELİKLİ EYLEM PLANI", color=(80, 0, 80))

    pdf.set_font("Arial", "B", 9)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 6, "ACİL / KISA VADE (1-4 hafta)", ln=True)
    urgent = [
        "D vitamini takviyesini DURDUR (veya hekimle azalt) — 6-8 hafta sonra D + kalsiyum tekrar, hedef 50-80",
        "İnsülin direnci için: rafine şeker/un, şekerli içecek ve fruktozu kes; öğün düzeni + öğün sonrası 10-15 dk yürüyüş",
        "Trigliserit için: alkol ve sıvı şekeri tamamen bırak; omega-3 zengini balık artır",
        "Visseral yağ / bel çevresi / uyku apnesi (horlama) değerlendirmesi — IR'nin sürükleyicileri",
    ]
    for u in urgent:
        pdf.set_x(20)
        pdf.set_font("Arial", "", 8.3)
        pdf.set_text_color(*C_RED)
        pdf.cell(5, 5.5, "→")
        pdf.set_text_color(*C_TEXT)
        pdf.multi_cell(0, 5.5, u)

    pdf.ln(2)
    pdf.set_font("Arial", "B", 9)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 6, "ORTA VADE (1-3 ay)", ln=True)
    medium = [
        "İnsülin direncini tersine çevir: düşük glisemik + zaman-kısıtlı beslenme (12-14 saat), haftada 2-3 direnç egzersizi",
        "Lipoprotein Tip B için: çözünür lif (yulaf, baklagil, keten) + omega-3; rafine karbonhidratı kıs → partikül büyür",
        "Tiroid dönüşümü: iyot (deniz ürünleri/kontrollü) + selenyum (Brezilya fındığı) — FT3'ü destekle",
        "Kortizol/stres: uyku hijyeni, nefes/meditasyon, kafein kontrolü; potasyum için bol yeşil sebze",
    ]
    for m in medium:
        pdf.set_x(20)
        pdf.set_font("Arial", "", 8.3)
        pdf.set_text_color(*C_ORANGE)
        pdf.cell(5, 5.5, "→")
        pdf.set_text_color(*C_TEXT)
        pdf.multi_cell(0, 5.5, m)

    pdf.ln(2)
    pdf.set_font("Arial", "B", 9)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 6, "UZUN VADE (3-6 ay)", ln=True)
    long_term = [
        "Kontrol: HOMA-IR, insülin, HbA1c (hedef < 5.4), lipid + lipoprotein alt-grup (hedef TG < 150, HDL > 40, Tip A)",
        "ApoB ile KV riski yeniden değerlendir (hedef < 0.80); ALT/GGT ile karaciğer yağlanma takibi",
        "D vitamini 50-80 bandında mı doğrula; FT3 + iyot/selenyum tekrar; testosteron trendini izle",
    ]
    for lt in long_term:
        pdf.set_x(20)
        pdf.set_font("Arial", "", 8.3)
        pdf.set_text_color(*C_GREEN)
        pdf.cell(5, 5.5, "→")
        pdf.set_text_color(*C_TEXT)
        pdf.multi_cell(0, 5.5, lt)

    # ── Takviye / beslenme tablosu ────────────────────────────────────────────
    pdf.section_title("4.5  TAKVİYE / BESLENME ÖNERİLERİ ÖZET (kök-neden odaklı)", color=(50, 70, 100))
    supps = [
        ("D Vitamini", "DURDUR / azalt — 6-8 hafta sonra tekrar bak", "139 → 50-80 µg/L (fazlalık düzeltme)"),
        ("Omega-3 (EPA+DHA)", "Yağlı balık / balık yağı", "Trigliserit, sdLDL, CRP, inflamasyon"),
        ("Çözünür lif", "Yulaf, baklagil, keten tohumu", "LDL/partikül, glisemik kontrol"),
        ("Magnezyum", "Glisinat/malat (yeşil yaprak, kuruyemiş)", "İnsülin duyarlılığı, kortizol, uyku"),
        ("Selenyum", "Brezilya fındığı / hekim önerisi", "T4→T3 dönüşümü (94 → 100-130)"),
        ("İyot", "Deniz ürünleri, kontrollü iyotlu tuz", "Tiroid hormon sentezi (idrar 51 düşük)"),
        ("Berberin / inositol", "Hekim önerisiyle", "İnsülin direnci, trigliserit"),
        ("Zerdeçal (kurkumin)", "Gıdadan / standardize ekstre", "Anti-inflamatuvar, CRP, karaciğer"),
    ]
    pdf._ensure(6 + len(supps) * 5.5 + 4)
    pdf.set_fill_color(*C_LIGHT_BLUE)
    pdf.set_font("Arial", "B", 8)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(48, 6, " Takviye/Müdahale", fill=True)
    pdf.cell(70, 6, " Kaynak / Yaklaşım", fill=True)
    pdf.cell(60, 6, " Hedef", fill=True)
    pdf.ln()
    for i, (name, dose, target) in enumerate(supps):
        bg = C_GRAY_BG if i % 2 == 0 else C_WHITE
        pdf.set_fill_color(*bg)
        pdf.set_font("Arial", "B", 8)
        pdf.set_text_color(*C_DARK_BLUE)
        pdf.cell(48, 5.5, f" {name}", fill=True)
        pdf.set_font("Arial", "", 7.4)
        pdf.set_text_color(*C_TEXT)
        pdf.cell(70, 5.5, f" {dose}", fill=True)
        pdf.cell(60, 5.5, f" {target}", fill=True)
        pdf.ln()

    pdf.ln(5)
    pdf.set_fill_color(240, 240, 255)
    pdf.set_font("Arial", "B", 8)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 6, "  ÖNEMLİ NOT", fill=True, ln=True)
    pdf.set_font("Arial", "", 8)
    pdf.set_text_color(*C_TEXT)
    pdf.multi_cell(0, 5,
        "  Bu rapordaki tüm değerlendirmeler ve öneriler bilgi amaçlıdır. Hiçbir takviye veya diyet müdahalesi,\n"
        "  yetkili bir sağlık profesyoneli (hekim, eczacı, diyetisyen) tarafından onaylanmadan uygulanmamalıdır.\n"
        "  D vitamini fazlalığı ve insülin direnci öncelikli olup hekim gözetiminde ele alınmalıdır.\n"
        "  Değerler 11.09.2025 sonuçlarıyla karşılaştırılmıştır; trend (iyileşme) analizi bu temele dayanır.")

    pdf.output(OUTPUT)
    print(f"PDF oluşturuldu: {OUTPUT}")


if __name__ == "__main__":
    build_report()
