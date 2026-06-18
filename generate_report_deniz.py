#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Hasta: DENİZ KAYMAK — Numune: 09.06.2026
# Fonksiyonel Laboratuvar Analiz Raporu (e-Nabız verisi baz alınarak)

from fpdf import FPDF

FONT_PATH    = "/Library/Fonts/Arial Unicode.ttf"
FONT_BOLD    = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
FONT_REGULAR = "/System/Library/Fonts/Supplemental/Arial.ttf"
OUTPUT = "/Users/tugbakiymaz/Desktop/Literatur/HASTA ANALİZ RAPORLARI/DenizKaymak_Lab_Raporu_09062026.pdf"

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
        self.cell(0, 5, "Nevriye Tuğba Kıymaz | Fonksiyonel Lab Analiz Raporu | Deniz Kaymak · 09.06.2026", align="C")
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
    pdf.cell(0, 7, "Kaynak: e-Nabız / T.C. Sağlık Bakanlığı — Örnek Alım: 09.06.2026", ln=True)
    pdf.set_text_color(*C_TEXT)

    # Hasta bilgi kartı
    pdf.set_fill_color(*C_LIGHT_BLUE)
    pdf.rect(16, 60, 178, 44, "F")
    pdf.set_xy(20, 63)
    pdf.set_font("Arial", "B", 13)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 8, "Deniz Kaymak", ln=True)
    fields = [
        ("Doğum Tarihi / Yaş", "02.04.1992  ·  34 Yaşında"),
        ("Cinsiyet", "Kadın"),
        ("Numune Tarihi", "09.06.2026  ·  09:32"),
        ("Sağlık Tesisi", "İstanbul Şişli 071 Nolu Aile Hekimliği Birimi"),
        ("Rapor Tarihi", "10.06.2026"),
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
        ("(!) DİKKAT GEREKEN\n    DEĞERLER", "9", C_ORANGE, (255, 245, 225)),
        ("(^) YÜKSEK / REF\n    ÜSTÜ", "2", C_RED,    C_RED_BG),
        ("(v) DÜŞÜK / REF\n    ALTI", "3", C_RED,   C_RED_BG),
        ("(N) NORMAL SINIRDA\n    DEĞERLER", "Cogunluk", C_MED_BLUE, C_LIGHT_BLUE),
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
    pdf.rect(16, 150, 178, 18, "F")
    pdf.set_xy(19, 152)
    pdf.set_font("Arial", "B", 8)
    pdf.set_text_color(*C_RED)
    pdf.cell(0, 5, "ÖNE ÇIKAN BULGU", ln=True)
    pdf.set_x(19)
    pdf.set_font("Arial", "", 7.8)
    pdf.set_text_color(*C_TEXT)
    pdf.multi_cell(172, 4.3,
        "Düşük ferritin (19.7) + yüksek-normal TSH / düşük-normal FT4 + yüksek LDL/kolesterol birbirine "
        "bağlı tek bir zincir oluşturuyor: Demir deposu eksikliği → tiroid yavaşlaması → kolesterol artışı. "
        "Kök neden demir + tiroid optimizasyonudur.")

    # Yasal uyarı
    pdf.set_xy(16, 172)
    pdf.set_fill_color(255, 248, 220)
    pdf.rect(16, 172, 178, 16, "F")
    pdf.set_xy(19, 174)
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
    pdf.set_xy(16, 194)
    pdf.set_font("Arial", "B", 9)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 6, "İÇİNDEKİLER", ln=True)
    contents = [
        "1.  Biyokimya Paneli (Glukoz, Lipid, Karaciğer, Böbrek, Elektrolit/Mineral, Demir, İnflamasyon)",
        "2.  Tiroid ve Mikronütrient Paneli (TSH, Serbest T4, Vitamin B12, Ferritin)",
        "3.  Hematoloji (Tam Kan Sayımı, Diferansiyel, Trombosit Parametreleri)",
        "4.  Genel Değerlendirme, Patern Analizi ve Öncelikli Eylem Planı",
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

    # 1.1 Glukoz
    pdf.sub_title("1.1  Glukoz Metabolizması")
    pdf.table_header(cols, widths)
    pdf.result_row("Glukoz (Açlık Kan Şekeri)", "82", "mg/dL", "74 – 100", "normal", "—")
    pdf.result_row("HbA1c (Glike Hemoglobin)", "5.6", "%", "< 5.7", "warn", "—",
                   "Lab normal ama prediyabet eşiğine (5.7) çok yakın. Fonksiyonel optimal < 5.4.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – Glukoz",
        ["Açlık glukozu (82) optimal aralıkta; akut glisemik kontrol iyi.",
         "Ancak HbA1c 5.6 son 3 ayın ortalama glisemisinin sınıra yaklaştığını gösteriyor.",
         "Düşük glisemik indeksli beslenme ve öğün sonrası kısa yürüyüş ile HbA1c < 5.4'e",
         "çekilmesi hedeflenmeli — erken glikasyon trendini geri çevirmek kolaydır."],
        bg=(255, 250, 235))

    # 1.2 Lipid
    pdf.sub_title("1.2  Lipid Profili")
    pdf.table_header(cols, widths)
    pdf.result_row("Total Kolesterol", "234", "mg/dL", "< 200", "high", "—",
                   "Referans üstü. Tiroid yavaşlamasına ikincil olabilir (bkz. Tiroid bölümü).")
    pdf.result_row("LDL Kolesterol (hesaplamalı)", "157", "mg/dL", "< 130", "high", "—",
                   "Referans üstü. Trigliserid düşük + HDL yüksek olması partikül kalitesi lehine.")
    pdf.result_row("HDL Kolesterol", "68", "mg/dL", "> 50", "normal", "—",
                   "Kardiyoprotektif, güçlü değer (fonksiyonel hedef > 60).")
    pdf.result_row("Trigliserid", "45", "mg/dL", "< 150", "normal", "—")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – Lipid",
        ["TG/HDL = 45/68 = 0.66  →  < 2 hedefinin çok altında: insülin direnci göstergesi DÜŞÜK (olumlu).",
         "Total Kol/HDL = 234/68 = 3.44  →  < 3.5 sınırında kabul edilebilir.",
         "Yüksek LDL + düşük TG + yüksek HDL kombinasyonu 'büyük, yüzücü LDL' (Patern A) lehinedir;",
         "küçük-yoğun aterojenik LDL'den daha düşük riskli. Yine de mutlak LDL/kolesterol yüksek.",
         "ÖNEMLİ: Yüksek kolesterol sıklıkla hipotiroidiye ikincildir (LDL reseptör aktivitesi azalır).",
         "Tiroid ve demir optimize edilince lipidlerin gerilemesi beklenir. ApoB / Lp(a) ile risk netleşir."],
        bg=(255, 250, 235))

    # 1.3 Karaciğer
    pdf.sub_title("1.3  Karaciğer Enzimleri ve Protein")
    pdf.table_header(cols, widths)
    pdf.result_row("ALT (Alanin Aminotransferaz)", "15", "U/L", "< 35", "normal", "—",
                   "Fonksiyonel optimal < 20 — mükemmel, hepatosellüler stres yok.")
    pdf.result_row("AST (Aspartat Transaminaz)", "15", "U/L", "< 35", "normal", "—")
    pdf.result_row("Total Bilirubin", "0.49", "mg/dL", "0.3 – 1.2", "normal", "—")
    pdf.result_row("Direkt Bilirubin", "0.1", "mg/dL", "< 0.21", "normal", "—")
    pdf.result_row("Amilaz", "43.6", "U/L", "28 – 100", "normal", "—")
    pdf.result_row("Albümin", "42.7", "g/L", "35 – 52", "normal", "—",
                   "İyi protein durumu ve karaciğer sentez fonksiyonu.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – Karaciğer",
        ["Karaciğer enzimleri optimal sınırların içinde — detoks/sentez kapasitesi sağlıklı.",
         "Albümin 42.7 yeterli protein alımını ve onkotik basıncı destekler.",
         "Bu tablo, yüksek kolesterolün karaciğer hasarından DEĞİL, daha çok tiroid",
         "yavaşlamasından kaynaklandığı yorumunu güçlendirir."],
        bg=(230, 248, 236))

    # 1.4 Böbrek (önceki bölümün altından doğal akar)
    pdf.ln(2)
    pdf.sub_title("1.4  Böbrek Fonksiyon Testleri")
    pdf.table_header(cols, widths)
    pdf.result_row("Üre (Serum/Plazma)", "32", "mg/dL", "17 – 43", "normal", "—",
                   "BUN karşılığı ~15; BUN/kreatinin ~20 → hafif yüksek, hidrasyona dikkat.")
    pdf.result_row("Kreatinin", "0.75", "mg/dL", "0.51 – 0.95", "normal", "—")
    pdf.result_row("Ürik Asit", "5.2", "mg/dL", "2.6 – 6", "normal", "—",
                   "Lab normal; fonksiyonel optimal 3–5. Hafif üst — fruktoz/pürin ve insülin ile izle.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – Böbrek",
        ["Böbrek fonksiyonu sağlıklı. Kreatinin optimal aralıkta.",
         "Ürik asit 5.2 üst-optimal banttadır; HbA1c trendi ile birlikte düşünüldüğünde",
         "fruktoz/şeker ve alkol alımının gözden geçirilmesi metabolik korunma sağlar.",
         "Üre/kreatinin oranının hafif yüksekliği yetersiz sıvı alımına işaret edebilir."],
        bg=(255, 248, 235))

    # 1.5 Elektrolit & Mineral
    pdf.sub_title("1.5  Elektrolitler ve Mineraller")
    pdf.table_header(cols, widths)
    pdf.result_row("Sodyum (Na)", "140", "mmol/L", "136 – 146", "normal", "—", "")
    pdf.result_row("Potasyum (K)", "4.4", "mmol/L", "3.5 – 5.1", "normal", "—", "")
    pdf.result_row("Kalsiyum (Ca)", "9.2", "mg/dL", "8.8 – 10.6", "normal", "—", "")
    pdf.result_row("Magnezyum", "2.0", "mg/dL", "1.6 – 2.5", "normal", "—",
                   "Fonksiyonel optimalin (2.0–2.5) alt ucunda. Serum Mg hücre içini tam yansıtmaz.")
    pdf.ln(2)

    # 1.6 Demir
    pdf.sub_title("1.6  Demir Metabolizması")
    pdf.table_header(cols, widths)
    pdf.result_row("Demir (Serum)", "120", "µg/dL", "60 – 180", "normal", "—",
                   "Anlık değer iyi; ancak serum demiri günlük dalgalanır, depoyu yansıtmaz.")
    pdf.result_row("Demir Bağlama Kapasitesi (TDBK)", "192", "µg/dL", "155 – 355", "normal", "—",
                   "Alt sınıra yakın. Transferrin satürasyonu ~ %62 (anlık).")
    pdf.result_row("Ferritin", "19.7", "µg/L", "20 – 110", "low", "—",
                   "Referans ALTI ve fonksiyonel optimalin (50–100) çok altında — demir DEPOLARI tükenmiş.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – Demir (ÖNCELİKLİ)",
        ["Ferritin 19.7: Asıl demir deposu göstergesi ve düşük. Serum demiri (120) yalnızca anlık",
         "fotoğraftır; yakın zamanda alınan demir/öğün ile geçici yükselebilir. Öncelik ferritindir.",
         "Hemogram ipuçları (düşük-normal MCV, MCH, MCHC ve alt-normal Hgb) örtük (latent)",
         "demir eksikliğini destekliyor — aşikar anemi henüz yok ama yön o tarafta.",
         "Düşük ferritin tiroid T4→T3 dönüşümünü de bozar → tiroid bulgularıyla doğrudan bağlantılı.",
         "Üreme çağı kadın: menstrüel kayıp en olası neden; emilim (mide asidi, çay/kahve, çölyak,",
         "H. pylori) ve alım birlikte sorgulanmalı. Hedef ferritin: 50–100 µg/L."],
        bg=C_RED_BG, title_color=C_RED)

    # 1.7 İnflamasyon
    pdf.sub_title("1.7  İnflamasyon Belirteçleri")
    pdf.table_header(cols, widths)
    pdf.result_row("CRP (C-Reaktif Protein)", "1.6", "mg/L", "< 5", "warn", "—",
                   "Lab normal; fonksiyonel optimal < 1.0. Hafif düşük gradlı inflamasyon.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Not – CRP",
        ["CRP 1.6 mg/L lab referansına göre normal, fonksiyonel hedef < 1.0 mg/L.",
         "NLR (Nötrofil/Lenfosit) 1.40 ile birlikte değerlendirildiğinde sistemik inflamasyon hafif.",
         "Anti-inflamatuvar beslenme (omega-3, zerdeçal, renkli sebze) ile < 1.0'e çekilebilir."],
        bg=(255, 250, 235))

    # ══════════════════════════════════════════════════════════════════════════
    # SAYFA 4 – TİROİD & MİKRONÜTRİENT
    # ══════════════════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title("2. TİROİD VE MİKRONÜTRİENT PANELİ", color=C_MED_BLUE)

    pdf.sub_title("2.1  Tiroid Fonksiyonları")
    pdf.table_header(cols, widths)
    pdf.result_row("TSH", "3.82", "mIU/L", "0.38 – 5.33", "warn", "—",
                   "Lab normal ama yüksek-normal. Fonksiyonel optimal 0.5–2.0 mIU/L.")
    pdf.result_row("Serbest T4 (FT4)", "0.61", "ng/dL", "0.58 – 1.38", "warn", "—",
                   "Alt sınıra ÇOK yakın (0.58). Fonksiyonel optimal 1.1–1.5 ng/dL.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – Tiroid (ÖNEMLİ)",
        ["TSH yüksek-normal (3.82) + FT4 alt sınırda (0.61): Subklinik/erken hipotiroidi eğilimi.",
         "Hipofiz, düşük seyreden T4'ü dengelemek için daha fazla TSH salgılıyor.",
         "Bu tablo yüksek LDL/kolesterolü açıklayabilir — hipotiroidide LDL reseptörü azalır.",
         "Düşük ferritin (19.7) ve olası iyot/selenyum yetersizliği T4→T3 dönüşümünü zorlaştırır.",
         "ÖNERİ: Panel genişletilsin — Serbest T3, Anti-TPO ve Anti-Tg eklensin (Hashimoto",
         "ekartasyonu). Demir, selenyum ve iyot durumu tiroid tedavisinin kök-neden ayağıdır."],
        bg=C_YELLOW_BG)

    pdf.sub_title("2.2  Depo Vitamin ve Mineraller")
    pdf.table_header(cols, widths)
    pdf.result_row("Vitamin B12 (Kobalamin)", "332", "ng/L", "178 – 1195", "warn", "—",
                   "Lab normal ama fonksiyonel alt sınırda (optimal 400–700). Emilim sorgulanmalı.")
    pdf.result_row("Ferritin (demir deposu)", "19.7", "µg/L", "20 – 110", "low", "—",
                   "Bkz. 1.6 — fonksiyonel optimal 50–100, replesyon önceliklidir.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – B12 ve Depolar",
        ["B12 332 lab normal sınırda ama fonksiyonel olarak alt banttadır.",
         "Düşük-normal B12 + düşük ferritin birlikteliği bir EMİLİM sorununa işaret edebilir:",
         "düşük mide asidi, intrinsik faktör, çölyak veya H. pylori değerlendirilmeli.",
         "Fonksiyonel B12 yeterliliği MMA (metilmalonik asit) ve homosistein ile netleştirilebilir.",
         "B12 ve demir birlikte düzeltilirse hematolojik parametrelerin toparlanması beklenir."],
        bg=C_YELLOW_BG)

    # ══════════════════════════════════════════════════════════════════════════
    # SAYFA 5 – HEMATOLOJİ
    # ══════════════════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title("3. HEMATOLOJİ (TAM KAN SAYIMI)", color=(80, 30, 100))

    pdf.sub_title("3.1  Eritrosit Serisi")
    pdf.table_header(cols, widths)
    pdf.result_row("Eritrosit (RBC)", "4.72", "10^12/L", "3.8 – 5.1", "normal", "—", "")
    pdf.result_row("Hemoglobin (HGB)", "12.5", "g/dL", "11.7 – 15.5", "normal", "—",
                   "Alt-normal (125 g/L). Demir replesyonu ile yükselmesi beklenir.")
    pdf.result_row("Hematokrit (HCT)", "39", "%", "35 – 45", "normal", "—", "")
    pdf.result_row("MCV", "82.7", "fL", "80 – 95", "warn", "—",
                   "Alt-normal. Fonksiyonel olarak < 84 demir eksikliği şüphesini destekler.")
    pdf.result_row("MCH", "26.5", "pg", "25 – 34", "warn", "—",
                   "Alt sınır. < 28 hipokromiye/demir eksikliğine işaret eder.")
    pdf.result_row("MCHC", "32.1", "g/dL", "31 – 37", "normal", "—",
                   "Alt-normal (321 g/L) — hipokromiye doğru eğilim.")
    pdf.result_row("RDW-CV", "13.6", "%", "11.2 – 15", "normal", "—")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Not – Eritrosit (Örtük Demir Eksikliği)",
        ["Eritrositler sayıca normal, ANCAK hücreler küçük (düşük-normal MCV) ve hemoglobin",
         "içeriği düşük (düşük MCH/MCHC). Bu, aşikar anemi öncesi demir deposu tükenmesinin",
         "hematolojik ayak izidir — ferritin 19.7 ile birebir uyumlu.",
         "Demir deposu doldurulduğunda MCV, MCH ve Hgb'nin yukarı toparlanması beklenir."],
        bg=C_YELLOW_BG)

    pdf.sub_title("3.2  Lökosit Serisi (Diferansiyel)")
    pdf.table_header(cols, widths)
    pdf.result_row("Lökosit (WBC)", "5.73", "10^9/L", "3.8 – 10", "normal", "—", "")
    pdf.result_row("Nötrofil # (NEU#)", "3.15", "10^9/L", "1.56 – 6.13", "normal", "—", "")
    pdf.result_row("Nötrofil % (NEU%)", "54.8", "%", "45 – 78", "normal", "—", "")
    pdf.result_row("Lenfosit # (LYM#)", "2.25", "10^9/L", "1.18 – 3.74", "normal", "—", "")
    pdf.result_row("Lenfosit % (LYM%)", "39.3", "%", "10 – 48", "normal", "—", "")
    pdf.result_row("Monosit # (MONO#)", "0.28", "10^9/L", "0.26 – 0.81", "normal", "—", "")
    pdf.result_row("Monosit % (MONO%)", "4.9", "%", "3 – 12", "normal", "—", "")
    pdf.result_row("Eozinofil # (EOS#)", "0.03", "10^9/L", "0.04 – 0.36", "low", "—",
                   "Hafif düşük. Genelde akut stres/kortizol yüksekliği ile ilişkili, izole önemi sınırlı.")
    pdf.result_row("Eozinofil % (EOS%)", "0.6", "%", "0.7 – 5.8", "low", "—",
                   "Düşük eozinofil aktif alerjik/paraziter sürecin olmadığını da gösterir.")
    pdf.result_row("Bazofil # (BAS#)", "0.02", "10^9/L", "0.01 – 0.08", "normal", "—", "")
    pdf.result_row("Bazofil % (BAS%)", "0.4", "%", "0.1 – 1.2", "normal", "—", "")
    pdf.result_row("Nötrofil/Lenfosit Oranı (NLR)", "1.40", "", "< 3.0 optimal", "normal", "—",
                   "3.15/2.25 = 1.40 → düşük: sistemik inflamasyon/stres yükü düşük (olumlu).")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Değerlendirme – Lökosit / İmmün",
        ["WBC ve diferansiyel dengeli; NLR 1.40 ile sistemik inflamasyon düşük (olumlu işaret).",
         "Eozinofil düşüklüğü genellikle endojen kortizol/akut stres yanıtıyla açıklanır;",
         "tek başına patolojik kabul edilmez. Alerji/parazit aktif değil yorumu yapılabilir.",
         "İmmün tablo, CRP'nin hafif yüksekliğine rağmen ağır bir inflamasyon olmadığını gösterir."],
        bg=(240, 248, 255))

    pdf.sub_title("3.3  Trombosit Parametreleri")
    pdf.table_header(cols, widths)
    pdf.result_row("Trombosit (PLT)", "166", "10^9/L", "150 – 400", "normal", "—",
                   "Normalin alt ucunda — izlenmesi yeterli.")
    pdf.result_row("MPV (Ort. Trombosit Hacmi)", "11.7", "fL", "7.8 – 13", "warn", "—",
                   "Fonksiyonel olarak > 11 genç/aktif trombositlere ve hafif aktivasyona işaret eder.")
    pdf.result_row("PCT (Trombosit Kitlesi)", "0.19", "%", "0.15 – 0.4", "normal", "—", "")
    pdf.result_row("PDW", "16.9", "fL", "9 – 20", "normal", "—", "")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Not – Trombosit",
        ["PLT normalin alt ucunda + MPV hafif yüksek: kemik iliği daha büyük/genç trombositler",
         "üretiyor olabilir. Hafif trombosit aktivasyonu (inflamasyon/oksidatif stres) ile uyumlu",
         "olabilir; ancak değerler kritik dışıdır, kontrol hemogramı ile izlem yeterlidir."],
        bg=(240, 248, 255))

    # ══════════════════════════════════════════════════════════════════════════
    # SAYFA 6 – GENEL DEĞERLENDİRME
    # ══════════════════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title("4. GENEL DEĞERLENDİRME VE ÖNCELİKLİ EYLEM PLANI", color=C_DARK_BLUE)

    # 4.1 Güçlü değerler
    pdf.sub_title("4.1  Güçlü / Optimal Değerler")
    strengths = [
        "Karaciğer enzimleri optimal (ALT 15, AST 15) — hepatosellüler stres yok",
        "Trigliserid mükemmel (45) ve TG/HDL = 0.66 — insülin duyarlılığı iyi",
        "HDL yüksek (68 mg/dL) — kardiyoprotektif",
        "NLR 1.40 — sistemik inflamasyon/stres yükü düşük",
        "Açlık glukozu optimal (82 mg/dL)",
        "Böbrek fonksiyonu sağlıklı (kreatinin 0.75)",
        "Elektrolitler dengeli; albümin ve protein durumu iyi",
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
    pdf.sub_title("4.2  Dikkat Gerektiren Alanlar")
    concerns = [
        ("Ferritin 19.7 µg/L (ref altı)", "Demir depoları tükenmiş — en yüksek öncelik; tiroid ve enerjiyi doğrudan etkiler"),
        ("LDL 157 / Total Kol 234 (yüksek)", "Büyük olasılıkla tiroid yavaşlamasına ikincil; demir + tiroid düzelince gerilemesi beklenir"),
        ("TSH 3.82 + FT4 0.61", "Subklinik hipotiroidi eğilimi — FT3, Anti-TPO, Anti-Tg ile genişletilmeli"),
        ("HbA1c 5.6 %", "Prediyabet eşiğine (5.7) yakın — düşük glisemik beslenme ile geri çevrilebilir"),
        ("Vitamin B12 332 ng/L", "Fonksiyonel alt sınır — emilim ve MMA/homosistein değerlendirmesi"),
        ("MCV 82.7 / MCH 26.5 (düşük-normal)", "Örtük demir eksikliğinin hematolojik ayak izi"),
        ("CRP 1.6 mg/L", "Hafif düşük gradlı inflamasyon — anti-inflamatuvar beslenme"),
        ("MPV 11.7 fL", "Hafif trombosit aktivasyonu — kontrol hemogramı ile izlem"),
        ("Ürik asit 5.2 mg/dL", "Fonksiyonel üst sınır — fruktoz/şeker alımı gözden geçirilmeli"),
    ]
    for title, detail in concerns:
        pdf.set_x(18)
        pdf.set_font("Arial", "B", 8.5)
        pdf.set_text_color(*C_ORANGE)
        pdf.cell(5, 5.5, "(!)")
        pdf.set_font("Arial", "B", 8.2)
        pdf.cell(64, 5.5, title)
        pdf.set_font("Arial", "", 8.0)
        pdf.set_text_color(*C_TEXT)
        pdf.multi_cell(0, 5.5, detail)

    # ── Patern + Eylem (doğal akış) ──────────────────────────────────────────
    pdf.section_title("4.3  Bütüncül Patern Analizi", color=C_DARK_BLUE)
    patterns = [
        ("Demir – Tiroid – Lipid Zinciri (ana patern)",
         "Düşük ferritin (19.7) → T4→T3 dönüşümü ve tiroid fonksiyonu zayıflar (TSH 3.82↑, FT4 0.61↓)\n"
         "    → hipotiroidi LDL reseptörünü azaltır → kolesterol/LDL yükselir (234 / 157).\n"
         "    Üç bulgu tek bir kök nedende buluşuyor; demir + tiroid optimize edilirse lipid de düzelir."),
        ("Örtük (Latent) Demir Eksikliği",
         "Normal RBC/Hgb sınırı + düşük ferritin + düşük-normal MCV/MCH/MCHC + alt-normal Hgb:\n"
         "    aşikar anemi öncesi demir deposu tükenmesi. Üreme çağı kadın → menstrüel kayıp ve\n"
         "    emilim faktörleri (mide asidi, çay/kahve, çölyak, H. pylori) birlikte değerlendirilmeli."),
        ("Metabolik Sendrom YOK, ama Erken Glikasyon İzlemi",
         "HbA1c 5.6 + ürik asit üst sınır + yüksek LDL izlenmeli; ANCAK trigliserid düşük + HDL yüksek\n"
         "    + NLR düşük olduğu için klasik metabolik sendrom zemini YOK. Lipid yüksekliği daha çok\n"
         "    tiroid kaynaklı — bu ayrım tedavi yaklaşımını belirler (statin değil, kök neden önce)."),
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

    # Eylem planı
    pdf.section_title("4.4  ÖNCELİKLİ EYLEM PLANI", color=(80, 0, 80))

    pdf.set_font("Arial", "B", 9)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 6, "ACİL / KISA VADE (1-4 hafta)", ln=True)
    urgent = [
        "Demir deposunu doldur: C vitaminiyle birlikte demir zengini besinler (kırmızı et, ciğer, yeşil yapraklı); çay/kahveyi öğünden ayır",
        "Tiroid panelini genişlet: Serbest T3, Anti-TPO, Anti-Tg ekle (Hashimoto ekartasyonu)",
        "B12 ve demir emilimini sorgula: mide asidi, çölyak, H. pylori değerlendirmesi",
        "Lipid için ilk adım: doymuş/trans yağı azalt, çözünür lif (yulaf, baklagil, keten) artır",
    ]
    for u in urgent:
        pdf.set_x(20)
        pdf.set_font("Arial", "", 8.3)
        pdf.set_text_color(*C_RED)
        pdf.cell(5, 5.5, "→")
        pdf.set_text_color(*C_TEXT)
        pdf.multi_cell(0, 5.5, u)

    pdf.ln(3)
    pdf.set_font("Arial", "B", 9)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 6, "ORTA VADE (1-3 ay)", ln=True)
    medium = [
        "Tiroid kök-neden kofaktörleri: demir replesyonu + selenyum (Brezilya fındığı) + iyot kaynakları (deniz ürünleri, iyotlu tuz)",
        "HbA1c için düşük glisemik beslenme + günlük yürüyüş; ürik asit için fruktozu kıs",
        "Anti-inflamatuvar beslenme (omega-3, zerdeçal, renkli sebze) — CRP < 1.0 hedefi",
        "Lipid riskini netleştir: ApoB ve Lp(a) ile partikül/genetik risk değerlendirmesi",
    ]
    for m in medium:
        pdf.set_x(20)
        pdf.set_font("Arial", "", 8.3)
        pdf.set_text_color(*C_ORANGE)
        pdf.cell(5, 5.5, "→")
        pdf.set_text_color(*C_TEXT)
        pdf.multi_cell(0, 5.5, m)

    pdf.ln(3)
    pdf.set_font("Arial", "B", 9)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 6, "UZUN VADE (3-6 ay)", ln=True)
    long_term = [
        "Ferritin replesyonu sonrası hemogram + ferritin tekrar (hedef ferritin 50-100 µg/L)",
        "Tiroid tekrar: demir/tiroid optimize olunca lipid tekrar ölç — kolesterol-tiroid ilişkisini doğrula",
        "HbA1c < 5.4 hedef kontrolü; B12'yi (MMA/homosistein ile birlikte) yeniden değerlendir",
    ]
    for lt in long_term:
        pdf.set_x(20)
        pdf.set_font("Arial", "", 8.3)
        pdf.set_text_color(*C_GREEN)
        pdf.cell(5, 5.5, "→")
        pdf.set_text_color(*C_TEXT)
        pdf.multi_cell(0, 5.5, lt)

    # ── Takviye tablosu (doğal akış) ──────────────────────────────────────────
    pdf.section_title("4.5  TAKVİYE / BESLENME ÖNERİLERİ ÖZET (kök-neden odaklı)", color=(50, 70, 100))
    supps = [
        ("Demir (C vit ile)", "Besinsel öncelik; ferritin <20 ise hekim önerisiyle", "Ferritin 50-100, tiroid, enerji"),
        ("Selenyum", "Brezilya fındığı / hekim önerisi", "T4→T3 dönüşümü, tiroid antioksidanı"),
        ("İyot", "Deniz ürünleri, iyotlu tuz (kontrollü)", "Tiroid hormonu sentezi"),
        ("Vitamin B12", "Besinsel + emilim değerlendirmesi", "Fonksiyonel B12 (400-700), hematoloji"),
        ("Omega-3 (EPA+DHA)", "Yağlı balık / balık yağı", "Lipid, CRP, inflamasyon"),
        ("Çözünür lif", "Yulaf, baklagil, keten tohumu", "LDL düşürme, glisemik kontrol"),
        ("Magnezyum", "Glisinat/malat (yeşil yaprak, kuruyemiş)", "Kas, uyku, insülin duyarlılığı"),
        ("Zerdeçal (kurkumin)", "Gıdadan / standardize ekstre", "Anti-inflamatuvar, CRP"),
    ]
    pdf._ensure(6 + len(supps) * 5.5 + 4)
    pdf.set_fill_color(*C_LIGHT_BLUE)
    pdf.set_font("Arial", "B", 8)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(48, 6, " Takviye/Müdahale", fill=True)
    pdf.cell(72, 6, " Kaynak / Yaklaşım", fill=True)
    pdf.cell(58, 6, " Hedef", fill=True)
    pdf.ln()
    for i, (name, dose, target) in enumerate(supps):
        bg = C_GRAY_BG if i % 2 == 0 else C_WHITE
        pdf.set_fill_color(*bg)
        pdf.set_font("Arial", "B", 8)
        pdf.set_text_color(*C_DARK_BLUE)
        pdf.cell(48, 5.5, f" {name}", fill=True)
        pdf.set_font("Arial", "", 7.6)
        pdf.set_text_color(*C_TEXT)
        pdf.cell(72, 5.5, f" {dose}", fill=True)
        pdf.cell(58, 5.5, f" {target}", fill=True)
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
        "  Laboratuvar verileri klinik bulgular, semptomlar ve ayrıntılı hasta öyküsüyle birlikte değerlendirilmelidir.\n"
        "  Önceki tahlil verisi bulunmadığından trend (iyileşme) analizi yapılmamıştır; kontrol testleriyle izlenmelidir.")

    pdf.output(OUTPUT)
    print(f"PDF oluşturuldu: {OUTPUT}")


if __name__ == "__main__":
    build_report()
