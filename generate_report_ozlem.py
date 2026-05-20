#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from fpdf import FPDF

FONT_BOLD    = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
FONT_REGULAR = "/System/Library/Fonts/Supplemental/Arial.ttf"
OUTPUT = "/Users/tugbakiymaz/Desktop/Literatur/OzlemKurkcu_Lab_Raporu_15052026.pdf"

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


class ReportPDF(FPDF):
    def __init__(self):
        super().__init__(orientation='P', unit='mm', format='A4')
        self.set_auto_page_break(auto=True, margin=18)
        self.add_font("Arial",  "",  FONT_REGULAR, uni=True)
        self.add_font("Arial",  "B", FONT_BOLD,    uni=True)
        self.set_margins(16, 20, 16)

    def header(self):
        if self.page_no() == 1:
            return
        self.set_font("Arial", "B", 7)
        self.set_text_color(*C_MED_BLUE)
        self.cell(0, 5, "Özlem Kürkçü | Fonksiyonel Lab Analiz Raporu | 15.05.2026", align="C")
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
            "normal": "",
            "low":    "v DUSUK",
            "high":   "^ YUKSEK",
            "warn":   "! DIKKAT",
            "good":   "(*) OPTIMAL",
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
            note_w = 178 - 3
            self.multi_cell(note_w, 4.5, f"  >> {note}")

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
    pdf.cell(0, 7, "Bütüncül Değerlendirme · Metabolik Tip Perspektifi", ln=True)
    pdf.set_x(16)
    pdf.set_font("Arial", "", 9)
    pdf.set_text_color(200, 220, 245)
    pdf.cell(0, 7, "TC Saglik Bakanligi Göztepe Prof. Dr. Süleyman Yalcin Sehir Hastanesi — 15.05.2026", ln=True)
    pdf.set_text_color(*C_TEXT)

    # hasta bilgi kutusu
    pdf.set_xy(16, 60)
    pdf.set_fill_color(*C_LIGHT_BLUE)
    pdf.rect(16, 60, 178, 38, "F")
    pdf.set_xy(20, 63)
    pdf.set_font("Arial", "B", 13)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(0, 8, "Özlem Kürkçü", ln=True)
    pdf.set_x(20)
    fields = [
        ("Dogum Tarihi / Yas", "23.02.1982  ·  44 Yasinda"),
        ("Cinsiyet",           "Kadin"),
        ("Numune Tarihi",      "15.05.2026"),
        ("Kurum",              "TC Saglik Bakanligi — Göztepe Sehir Hastanesi"),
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
        ("(!) DIKKAT / IZLEME\n    GEREKEN", "4", C_ORANGE, (255, 245, 225)),
        ("(v) DUSUK / SINIR\n    DEGER", "3", C_RED,    C_RED_BG),
        ("(*) MÜKEMMEL\n    DEGERLER", "8+", C_GREEN,  C_GREEN_BG),
        ("EKSİK TESTLER\n    ONERILIR", "7", C_PURPLE, (245, 240, 255)),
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
        "1.  Tam İdrar Tahlili",
        "2.  Biyokimya Paneli (Glukoz, HbA1c, Lipid, Karaciger, Böbrek, Elektrolit, Mineral)",
        "3.  Tiroid Fonksiyonlari (TSH, FT4)",
        "4.  Hematoloji (Tam Kan Sayimi, Demir Paneli)",
        "5.  Genel Degerlendirme, Patern Analizi ve Eylem Plani",
        "6.  Eksik / Önerilen Testler",
    ]
    for c in contents:
        pdf.set_x(20)
        pdf.set_font("Arial", "", 8.5)
        pdf.cell(0, 5.5, c, ln=True)

    # ══════════════════════════════════════════════════════════════════════════
    # SAYFA 2 — İDRAR + GLİKOZ/HbA1c + LİPİD
    # ══════════════════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title("1. TAM İDRAR TAHLİLİ")

    cols = ["Test", "Sonuç", "Birim", "Referans", "Durum"]
    w    = [76, 22, 14, 32, 34]
    pdf.table_header(cols, w)
    pdf.result_row("Bakteri", "0", "adet/hpf", "0 – 2", "good")
    pdf.result_row("Bilirubin", "Negatif", "", "Negatif", "good")
    pdf.result_row("Bulaniklik", "Berrak", "", "Berrak", "good")
    pdf.result_row("Dansite", "1,007", "", "1,005 – 1,030",
                   "warn",
                   "Alt tarafta. Cok seyreltik idrar → yetersiz hidrasyon veya asiri su tuketimi. "
                   "Idrar rengini izle; açik sari veya renksiz idrar hidrasyonu degerlendirmede yardimci.")
    pdf.result_row("Eritrosit", "1", "hücre/HPF", "0 – 3", "good")
    pdf.result_row("Glukoz (İdrar)", "Negatif", "", "Negatif", "good")
    pdf.result_row("Keton", "Negatif", "", "Negatif", "good")
    pdf.result_row("Lökosit", "2", "hücre/HPF", "0 – 4", "good")
    pdf.result_row("Lökosit Esteraz", "Negatif", "", "Negatif", "good")
    pdf.result_row("Nitrit", "Negatif", "", "Negatif", "good")
    pdf.result_row("pH (İdrar)", "6", "", "5 – 8", "good")
    pdf.result_row("Protein", "Negatif", "", "Negatif", "good")
    pdf.result_row("Ürobilinojen", "Normal", "", "Normal", "good")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Not — İdrar",
        ["İdrar tamamen temiz; enfeksiyon, kan veya protein kaybi yok — olumlu.",
         "Dansite 1,007: İdrar seyreltik. Optimal dansite 1,010-1,025 araligindadir.",
         "Yeterli hidrasyon için günde 2-2,5 lt su (sakin, mineralli su tercih edilebilir).",
         "Yassı epitel hücresi 4: Genellikle önemsiz; kadin anatomiyle iliskili normal bulgu."],
        bg=C_GREEN_BG, title_color=C_GREEN)

    pdf.section_title("2. GLİKOZ METABOLİZMASI ve HbA1c")
    pdf.table_header(cols, w)
    pdf.result_row("Glukoz (Açlik)", "82", "mg/dL", "74 – 106",
                   "good", "Mükemmel. Fonksiyonel optimal <90 mg/dL — bu deger tam hedefte.")
    pdf.result_row("HbA1c (NGSP)", "4,59", "%", "4,0 – 6,00",
                   "good",
                   "Mükemmel glisemik kontrol. Fonksiyonel tıpta ideal HbA1c <5,0. Bu deger kusursuz.")
    pdf.result_row("HbA1c (IFCC)", "27", "mmol/mol", "20,2 – 42,1", "good")
    pdf.result_row("C Peptid", "1,51", "ng/mL", "1,1 – 4,4",
                   "warn",
                   "Normal ama alt ucta. C peptid, pankreasın insülin sekresyon kapasitesini gösterir. "
                   "1,51 alt sinira yakin — beta hücre rezervi yeterli ama tam optimal degil.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Not — Glukoz / C Peptid",
        ["HbA1c 4,59 ve Glukoz 82: Bu ikilinin bir arada mükemmel olmasi son derece olumlu.",
         "C Peptid 1,51: İnsülin sekresyonu yeterli ama alt sinirda. Düsük C peptid → erken beta",
         "hücre yorgunlugu veya düsük karbonhidrat alimi ile uyumlu olabilir.",
         "HOMA-IR (aclik insülini) bu raporda yok — insülin direnci kesin olarak degerlendirilemiyor.",
         "Öneri: Bir sonraki kanda aclik insülini + HOMA-IR eklensin."],
        bg=(240, 248, 255))

    pdf.section_title("3. LİPİD PROFİLİ")
    pdf.table_header(cols, w)
    pdf.result_row("Total Kolesterol", "188", "mg/dL", "< 200", "good")
    pdf.result_row("HDL Kolesterol", "52", "mg/dL", "50 – 85 (Lab)",
                   "warn",
                   "Lab siniri içinde ama alt tarafta. Fonksiyonel tıpta optimal >65 mg/dL. "
                   "Kardiyoprotektif etki icin artis hedeflenebilir.")
    pdf.result_row("LDL Kolesterol", "118", "mg/dL", "0 – 130", "good")
    pdf.result_row("Trigliserit", "88", "mg/dL", "0 – 150", "good", "İyi seviye.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Not — Lipid",
        ["Trigliserit/HDL orani = 88/52 = 1,69 → <2 hedefi sağlandi. İnsülin direncinin",
         "olmadığina dair iyi gösterge (HbA1c ile de uyumlu).",
         "Total Kolesterol/HDL = 188/52 = 3,61 → Fonksiyonel hedef <3,5. Sinir aşılmış.",
         "HDL artirmak icin: Düzenli aerobik egzersiz (haftada 3-4x 30 dk), omega-3 takviyesi,",
         "zeytinyagi, avokado, kuruyemis. Trans yag ve rafine karbonhidrat azaltmak da önemli.",
         "NOT: Bu raporda LDL alt gruplari (small dense LDL) ölçülmemiş — gerekliyse eklenebilir."],
        bg=C_YELLOW_BG)

    # ══════════════════════════════════════════════════════════════════════════
    # SAYFA 3 — KARACİĞER / BÖBREK / ELEKTROLİT / MİNERAL
    # ══════════════════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title("4. KARACİĞER ENZİMLERİ VE PANKREATİK ENZIMLER")

    cols = ["Test", "Sonuç", "Birim", "Referans", "Durum"]
    w    = [76, 22, 14, 32, 34]
    pdf.table_header(cols, w)
    pdf.result_row("ALT (SGPT)", "10", "U/L", "5 – 33",
                   "good", "Mükemmel. Karaciger parankimi saglikli.")
    pdf.result_row("AST (SGOT)", "12", "U/L", "5 – 32",
                   "good", "Mükemmel. Hepatosellüler stres yok.")
    pdf.result_row("GGT", "8", "U/L", "5 – 40",
                   "good", "Mükemmel. Oksidatif stres ve alkol indikatörü olarak da kullanilir.")
    pdf.result_row("Amilaz", "52", "U/L", "28 – 100", "good")
    pdf.result_row("Lipaz", "42", "U/L", "13 – 60", "good")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Not — Karaciger",
        ["ALT 10, AST 12, GGT 8: Karaciger enzimleri son derece sağlikli.",
         "Fonksiyonel tıpta ideal: ALT <25, AST <20, GGT <20 — bu degerler o hedeflerin içinde.",
         "Karaciger detoks kapasitesi güclü görünüyor. Bu sonuçlar koruyucu saglik açisindan cok degerlı."],
        bg=C_GREEN_BG, title_color=C_GREEN)

    pdf.section_title("5. BÖBREK FONKSİYON TESTLERİ")
    pdf.table_header(cols, w)
    pdf.result_row("Kreatinin", "0,7", "mg/dL", "0,5 – 0,9", "good")
    pdf.result_row("eGFR", "105,71", "mL/dk/1.73m²", ">90 (G1 Normal)",
                   "good", "G1 kategorisi — böbrek fonksiyonu mükemmel.")
    pdf.result_row("Mikroalbümin (Spot İdrar)", "2,6", "mg/L", "< 30 (norm.)",
                   "good", "Normal. Böbrek glomerüler bütünlügü saglikli.")
    pdf.result_row("Mikroalbümin/Kreatinin Oranı", "6,29", "mg/g kreatinin", "0 – 20",
                   "good", "Normal aralik içinde — erken böbrek hasari belirteci yok.")
    pdf.result_row("Ürik Asit", "3,3", "mg/dL", "2,4 – 5,7", "good")
    pdf.ln(2)

    pdf.section_title("6. ELEKTROLİTLER VE MİNERALLER")
    pdf.table_header(cols, w)
    pdf.result_row("Kalsiyum (Ca)", "9,5", "mg/dL", "8,6 – 10", "good")
    pdf.result_row("Düzeltilmiş Kalsiyum", "9,38", "mg/dL", "8,4 – 10,2", "good")
    pdf.result_row("Fosfor", "3,5", "mg/dL", "2,5 – 4,5", "good")
    pdf.result_row("Magnezyum (Serum)", "2,01", "mg/dL", "1,6 – 2,6", "good")
    pdf.result_row("Potasyum", "4,5", "mmol/L", "3,5 – 5,1", "good")
    pdf.result_row("Sodyum", "140,6", "mmol/L", "136 – 145", "good")
    pdf.result_row("PTH (Parathormon)", "28,3", "ng/L", "15 – 65",
                   "good", "Normal. Kalsiyum-fosfat dengesi saglikli.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Not — Elektrolit / Mineral",
        ["Tüm elektrolitler ve mineraller optimal aralikta — metabolik denge mükemmel.",
         "NOT: Serum magnezyum kandaki toplam Mg'u yansitir; hücre içi depo (eritrosit Mg)",
         "daha hassas bir göstergedir. Bu testte yapılmamis — eksik test bölümünde belirtildi."],
        bg=C_GREEN_BG, title_color=C_GREEN)

    pdf.section_title("7. VİTAMİN D ve İNFLAMASYON BELİRTEÇLERİ")
    pdf.table_header(cols, w)
    pdf.result_row("25-OH Vitamin D", "59,7", "µg/L", "30 – 100 (Lab) / 60-80 (Opt.)",
                   "warn",
                   "Lab normali içinde ama fonksiyonel optimal 60-80 µg/L araliginin tam sinirinda. "
                   "Doz ayarlamasiyla optimal araliga tasinmasi önerilir.")
    pdf.result_row("Albümin", "41,5", "g/L", "35 – 52", "good")
    pdf.result_row("CRP (Türbidimetrik)", "1,15", "mg/L", "0 – 5 (Lab) / <1,0 (Opt.)",
                   "warn",
                   "Lab normali ama fonksiyonel optimal <1,0 mg/L. Düsük gradli inflamasyon sinyali. "
                   "Sedimantasyon 3 ile uyumlu — ciddi degil ama optimize edilmeli.")
    pdf.result_row("Sedimantasyon", "3", "mm/saat", "2 – 20",
                   "good", "Mükemmel düsük inflamasyon. Akut enfeksiyon veya sistemik inflamasyon yok.")
    pdf.result_row("CA 19.9", "19,9", "U/mL", "0 – 34",
                   "good", "Normal. Pankreas ve GIS kaynakli tümör markeri temiz.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Not — Vitamin D ve İnflamasyon",
        ["Vitamin D 59,7: Lab normali içinde ama tüm immün, kemik, kardiyovasküler faydalar için",
         "optimal 60-80 µg/L araliği hedeflenmeli. Mevcut doz hafifçe arttirilabilir (1000-2000 IU/gün ekle).",
         "CRP 1,15: Düsük gradli inflamasyon. Anti-inflamatuvar beslenme, omega-3 ve",
         "uyku kalitesi bu degeri <1,0'a indirebilir.",
         "İki belirteç birlikte degerlendirince optimize edilebilir bir profil görünüyor."],
        bg=C_YELLOW_BG)

    # ══════════════════════════════════════════════════════════════════════════
    # SAYFA 4 — TİROİD + HEMATOLOJİ
    # ══════════════════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title("8. TİROİD FONKSİYONLARI", color=C_TEAL)

    cols = ["Test", "Sonuç", "Birim", "Referans", "Durum"]
    w    = [76, 22, 14, 32, 34]
    pdf.table_header(cols, w)
    pdf.result_row("TSH", "0,671", "mIU/L", "0,54 – 4,31 (Lab)",
                   "warn",
                   "Lab siniri içinde ama dikkat! Fonksiyonel optimal TSH 1,0-2,5 mIU/L. "
                   "0,671 alt sinira çok yakin — hafif artmis tiroid aktivitesi veya subklinik "
                   "hipertiroidi olasiliği degerlendirilmeli.")
    pdf.result_row("Serbest T4 (FT4)", "1,26", "ng/dL", "0,75 – 1,70",
                   "good", "FT4 normal. TSH ile uyumsuzluk FT3'ün ölçülmemis olmasiyla baglidir.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Degerlendirme — Tiroid (ÖNEMLİ)",
        ["TSH 0,671: Bu deger lab referansinin içinde olmakla birlikte ciddi dikkat gerektirir.",
         "  Düsük TSH → Hipofiz tiroid bezine 'yeterince T4/T3 var, daha az üret' sinyali veriyor.",
         "  Bu tablonun olasi nedenleri:",
         "  - Subklinik hipertiroidi (TSH düsük, T3-T4 yüksek/normal)",
         "  - Dis kaynakli tiroid hormonu alimi (levotiroksin vb. ilaç kullanimi)",
         "  - Hashimoto tiroiditi atagi (hastaligi baslangicta TSH düsürür)",
         "  - Adenom / nodül (özerk tiroid dokusu)",
         "  FT3 BU RAPORDA ÖLÇÜLMEMIS — eksik bilgi nedeniyle kesin yorum yapilamaz.",
         "  Öneri: Anti-TPO + Anti-TG + FT3 + Tiroid USG ile tam tiroid panel degerlendirmesi YAPILMALI."],
        bg=C_RED_BG, title_color=C_RED)

    pdf.missing_box("EKSİK TİROİD TESTLERİ — Öncelikli Eklenmesi Gerekenler",
        ["FT3 (Serbest T3): TSH düsükken T3 seviyesi bilinmeden tiroid durumu degerlendirilemez.",
         "Anti-TPO (Tiroid Peroksidaz Antikoru): Hashimoto otoimmünitesi ekarte etmek için.",
         "Anti-TG (Tiroglobulin Antikoru): Otoimmün tiroid hastaligi paneli.",
         "Tiroid USG: Nodül, heterojen yapı, otoimmün tiroidit morfolojisi için.",
         "Reverse T3 (rT3): Tiroid hormonunun inaktif forma dönüsümü — stres ve metabolizma."])

    pdf.section_title("9. HEMATOLOJİ (TAM KAN SAYIMI)", color=C_PURPLE)
    pdf.sub_title("9.1  Eritrosit Serisi")
    pdf.table_header(cols, w)
    pdf.result_row("RBC (Eritrosit)", "4,01", "10^6/µL", "3,50 – 5,00",
                   "warn", "Alt tarafta. Fonksiyonel optimal 4,2-4,8.")
    pdf.result_row("HGB (Hemoglobin)", "12,1", "g/dL", "12 – 16",
                   "low",
                   "Tam alt sinirda! Fonksiyonel tıpta kadinlar icin optimal >13,0 g/dL. "
                   "Hafif anemi egilimi. Ferritin ile birlikte degerlendirilmeli.")
    pdf.result_row("HCT (Hematokrit)", "38", "%", "36 – 47", "warn",
                   "Alt tarafta (38). Fonksiyonel optimal 39-44.")
    pdf.result_row("MCV", "94,5", "fL", "80 – 100", "good",
                   "Normal. Makrositoz yok, mikrositoz yok — demir eksikligi anemisi ile uyumlu degil.")
    pdf.result_row("MCH", "30,2", "pg", "27 – 34", "good")
    pdf.result_row("MCHC", "31,9", "g/dL", "30 – 36",
                   "warn", "Alt tarafta (31,9). Optimal 33+. Hafif hipokromi.")
    pdf.result_row("RDW-SD", "42", "fL", "35 – 56", "good")
    pdf.result_row("RDW-CV", "12,4", "%", "11 – 16", "good")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Not — Eritrosit Serisi",
        ["Hgb 12,1 + Hct 38 + MCHC 31,9: Hafif anemi egilimi paterni.",
         "MCV 94,5 normal → demir eksikligi anemisi klasik paterni yok (küçük hücre olmaz).",
         "Ferritin 61 (optimal aralikta) ancak 'depolar dolu ama kullanim etkin degil' durumu olabilir.",
         "Olasi nedenler: Kronik düsük gradli inflamasyon (CRP 1,15), B12/Folat eksikligi",
         "(bu raporda ölçülmemis!), subklinik hipotiroidi/hipertiroidi.",
         "Öneri: Vitamin B12 + Folat + Retikülosit sayimi + Periferik yayma degerlendir."],
        bg=C_YELLOW_BG)

    pdf.sub_title("9.2  Lökosit Serisi")
    pdf.table_header(cols, w)
    pdf.result_row("WBC (Lökosit)", "5,9", "10^3/µL", "4,00 – 10,00", "good")
    pdf.result_row("NEUT (Nötrofil)", "3,02", "10^3/µL", "2,00 – 7,00", "good")
    pdf.result_row("NEUT%", "51", "%", "40 – 80", "good")
    pdf.result_row("LYM (Lenfosit)", "2,5", "10^3/µL", "0,80 – 4,00", "good")
    pdf.result_row("LYM%", "41,4", "%", "10 – 50",
                   "good", "Lenfosit orani iyi — immün sistem aktif ve dengeli.")
    pdf.result_row("MON (Monosit)", "0,32", "10^3/µL", "0,12 – 1,20", "good")
    pdf.result_row("EOS (Eozinofil)", "0,08", "10^3/µL", "0,02 – 0,50", "good")
    pdf.result_row("BASO (Bazofil)", "0,05", "10^3/µL", "0,00 – 0,20", "good")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Not — Lenfosit / İmmün Sistem",
        ["Nötrofil/Lenfosit Orani (NLR) = 3,02/2,5 = 1,21 → Mükemmel! (<3,0 optimal)",
         "Düsük NLR → kronik inflamasyon yok, stres yaniti normal.",
         "Bu profil önceki hasta (TK tahlili) ile karsilastirildiginda cok daha saglikli lökosit dagilimi.",
         "İmmün sistem dengeli ve iyi durumda."],
        bg=C_GREEN_BG, title_color=C_GREEN)

    pdf.sub_title("9.3  Trombosit Parametreleri")
    pdf.table_header(cols, w)
    pdf.result_row("PLT (Trombosit)", "277", "10^3/µL", "100 – 400", "good")
    pdf.result_row("MPV", "10", "fL", "6 – 12",
                   "good", "Normal aralik içinde. Trombosit aktivasyonu normal.")
    pdf.result_row("PCT", "0,28", "%", "0,108 – 0,4", "good")
    pdf.result_row("PDW", "15,6", "%", "15 – 17", "good")

    # ══════════════════════════════════════════════════════════════════════════
    # SAYFA 5 — DEMİR PANELİ + GENEL DEĞERLENDİRME
    # ══════════════════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title("10. DEMİR PANELİ", color=C_TEAL)

    cols = ["Test", "Sonuç", "Birim", "Referans", "Durum"]
    w    = [76, 22, 14, 32, 34]
    pdf.table_header(cols, w)
    pdf.result_row("Demir (Fe)", "91", "µg/dL", "33 – 193", "good")
    pdf.result_row("TIBC (Total Demir Baglama)", "294", "µg/dL", "120 – 530", "good")
    pdf.result_row("UIBC", "203", "µg/dL", "135 – 392", "good")
    pdf.result_row("Ferritin", "61", "mg/dL", "13 – 150",
                   "good",
                   "Fonksiyonel optimal 50-100 araliginda. Demir deposu yeterli ve güvenli seviyede.")
    pdf.result_row("Transferrin Saturasyonu",
                   "91/294 = %31", "", "15 – 45% (Fonk.)",
                   "good", "Hesaplanan deger: Normal.")
    pdf.ln(2)
    pdf.callout_box("Fonksiyonel Not — Demir Paneli",
        ["Demir paneli genel olarak normal. Ferritin 61 fonksiyonel optimal aralikta.",
         "Bununla birlikte Hgb 12,1 ve MCHC 31,9'un düsüklügü demir disinda baska nedenlere",
         "isaret ediyor olabilir: B12, folat, tiroid veya kronik inflamasyon.",
         "Bu nedenle B12 ve folat ölçümü yapilmasi özellikle önerilir."],
        bg=(240, 248, 255))

    # ══════════════════════════════════════════════════════════════════════════
    # GENEL DEĞERLENDİRME
    # ══════════════════════════════════════════════════════════════════════════
    pdf.section_title("11. GENEL DEĞERLENDİRME VE PATERN ANALİZİ", color=C_DARK_BLUE)

    pdf.sub_title("11.1  Güçlü / Mükemmel Bulgular")
    positives = [
        "HbA1c 4,59% + Glukoz 82 — Olagan üstü glisemik kontrol",
        "ALT 10, AST 12, GGT 8 — Karaciger enzimleri son derece saglikli",
        "eGFR 105,71 — Böbrek fonksiyonu mükemmel",
        "Sedimantasyon 3 — Sistemik inflamasyon yok",
        "NLR 1,21 — İmmün sistem dengeli ve saglikli",
        "İdrar tahlili tamamen temiz — idrar yolu, protein kaybı, glikozüri yok",
        "Ferritin 61 — Optimal demir deposu araliginda",
        "Elektrolit dengesi (Na, K, Ca, Mg, P) — Hepsi optimal",
        "CA 19.9 normal — Pankreas tümör markeri temiz",
    ]
    for item in positives:
        pdf.set_x(20)
        pdf.set_font("Arial", "", 8.5)
        pdf.set_text_color(*C_GREEN)
        pdf.cell(5, 5.5, "(+)")
        pdf.set_text_color(*C_TEXT)
        pdf.cell(0, 5.5, item, ln=True)

    pdf.ln(3)
    pdf.sub_title("11.2  Dikkat Gerektiren ve İyilestirilmesi Önerilen Alanlar")
    concerns = [
        ("TSH 0,671 — Düsük Normal",
         "Alt sinira cok yakin. FT3 ölçülmemis. Tiroid otoimmünitesi veya subklinik hipertiroidi "
         "ekarte edilmeden yorum yapilamaz. ÖNCE FT3 + Anti-TPO + Anti-TG."),
        ("HGB 12,1 — Alt Sinirda",
         "Fonksiyonel tıpta kadinlar icin optimal >13. B12/Folat ölçülmemis "
         "(bu raporda eksik). Kök neden ayirt etmek icin ek testler gerekli."),
        ("HDL 52 — Gelismeye Açik",
         "Fonksiyonel optimal >65 mg/dL. Kardiyoprotektif lipit arttirilabilir."),
        ("Vitamin D 59,7 — Sinirda Optimal",
         "Fonksiyonel optimal 60-80. Çok yakin ama hafif artis icin küçük doz ekleme."),
        ("CRP 1,15 — Düsük Gradli İnflamasyon",
         "Lab normali ama fonksiyonel optimal <1,0. Anti-inflamatuvar yasam tarzi protokolü."),
        ("C Peptid 1,51 — Alt Ucta",
         "İnsülin sekresyon kapasitesi yeterli ama optimal degil. Aclik insülini ile birlikte degerlendir."),
    ]
    for title, detail in concerns:
        pdf.set_x(20)
        pdf.set_font("Arial", "B", 8.5)
        pdf.set_text_color(*C_ORANGE)
        pdf.cell(8, 5.5, "(!)")
        pdf.set_font("Arial", "B", 8.5)
        pdf.cell(60, 5.5, title)
        pdf.set_font("Arial", "", 8.2)
        pdf.set_text_color(*C_TEXT)
        pdf.multi_cell(0, 5.2, detail)

    pdf.ln(3)
    pdf.sub_title("11.3  Bütüncül Patern Analizi")
    patterns = [
        ("Tiroid Belirsizlik Paterni",
         "TSH 0,671 + FT3 ölçülmemis + Hgb alt sinirda: Bu üclü birlikte subklinik tiroid\n"
         "    disfonksiyonuna isaret edebilir. Düsük TSH hem hipertiroidiyi hem de\n"
         "    Hashimoto 'atakli' dönemini taklit edebilir. FT3 ve antikorlar olmadan yorum\n"
         "    eksik kalir. ÖNCELIKLI EYLEM: Tiroid tam paneli."),
        ("Hafif Anemi Egilimi",
         "Hgb 12,1 + MCHC 31,9 + RBC 4,01: Klasik demir eksikligi paternini tasimiyor\n"
         "    (ferritin iyi, MCV normal). Olasi nedenler: B12/Folat eksikligi, tiroid\n"
         "    disfonksiyonu, kronik düsük gradli inflamasyon. B12 ve folat ölçümü öncelikli."),
        ("Genel Metabolik Saglik Profili Güçlü",
         "HbA1c 4,59 + karaciger enzimleri mükemmel + NLR düsük + böbrek temiz:\n"
         "    Bu profil metabolik sağlik açisindan üst çeyrekte yer alan bir tablo.\n"
         "    Temel müdahale alan: TSH + anemi nedeni araştirmak + HDL ve Vitamin D optimize etmek."),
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
    # SAYFA 6 — EYLEM PLANI
    # ══════════════════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title("12. ÖNCELİKLİ EYLEM PLANI", color=(70, 0, 100))

    pdf.set_font("Arial", "B", 9)
    pdf.set_text_color(*C_RED)
    pdf.cell(0, 6, "ÖNCE YAPI LMASI GEREKEN — Tiroid Tamamlama Paneli", ln=True)
    urgents = [
        "FT3 (Serbest T3): TSH düsük iken en kritik test — T3 olmadan tiroid degerlendirmesi yarim kalir",
        "Anti-TPO ve Anti-TG: Hashimoto veya Graves hastaligi olasiliği ekarte edilmeli",
        "Tiroid Ultrasonografisi: Nodül, volüm, ekostrüktür degerlendirmesi",
        "Reverse T3 (rT3): T4'ün aktif (T3) yerine inaktif forma dönüsümü araştirmak icin",
    ]
    for u in urgents:
        pdf.set_x(20)
        pdf.set_font("Arial", "B", 8.5)
        pdf.set_text_color(*C_RED)
        pdf.cell(5, 5.5, "!")
        pdf.set_font("Arial", "", 8.5)
        pdf.set_text_color(*C_TEXT)
        pdf.cell(0, 5.5, u, ln=True)

    pdf.ln(4)
    pdf.set_font("Arial", "B", 9)
    pdf.set_text_color(*C_ORANGE)
    pdf.cell(0, 6, "KI SA VADE (1-4 hafta) — Anemi Nedeni Araştirmasi", ln=True)
    short = [
        "Vitamin B12: Megaloblastik anemi veya B12 eksikligi ile iliskili anemi olasiliği",
        "Folik Asit (Folat): Hücre büyümesi ve DNA sentezi için kritik — anemiyle iliskili",
        "Retikülosit sayimi: Kemik iliginin üretim kapasitesini degerlendirmek icin",
        "Periferik yayma: Eritrosit morfolojisini görmek icin",
        "Homosistein: B12/Folat durumunun hassas fonksiyonel göstergesi",
    ]
    for s in short:
        pdf.set_x(20)
        pdf.set_font("Arial", "", 8.5)
        pdf.set_text_color(*C_ORANGE)
        pdf.cell(5, 5.5, "->")
        pdf.set_text_color(*C_TEXT)
        pdf.cell(0, 5.5, s, ln=True)

    pdf.ln(4)
    pdf.set_font("Arial", "B", 9)
    pdf.set_text_color(*C_MED_BLUE)
    pdf.cell(0, 6, "ORTA VADE (1-3 ay) — Optimizasyon", ln=True)
    medium = [
        "HDL artirmak: Haftada 3-4x aerobik egzersiz, omega-3 (2-3 g/gün EPA+DHA)",
        "Vitamin D: Mevcut doza +1000 IU/gün ekle, 3 ayda tekrar ölç (hedef 65-75)",
        "CRP düsürmek: Anti-inflamatuvar beslenme, düzenli uyku (7-9 saat), zerdeçal",
        "HOMA-IR ölc: Aclik insülini ile insülin direnci durumunu belirle",
        "İdrar hidrasyon takibi: Günlük su alimini artir (hedef 2-2,5 lt), dansite iyilesmesini izle",
    ]
    for m in medium:
        pdf.set_x(20)
        pdf.set_font("Arial", "", 8.5)
        pdf.set_text_color(*C_MED_BLUE)
        pdf.cell(5, 5.5, "->")
        pdf.set_text_color(*C_TEXT)
        pdf.cell(0, 5.5, m, ln=True)

    pdf.ln(4)
    pdf.set_font("Arial", "B", 9)
    pdf.set_text_color(*C_GREEN)
    pdf.cell(0, 6, "UZUN VADE (3-6 ay) — İzleme ve Sürdürme", ln=True)
    long_term = [
        "Tiroid paneli tekrar (TSH, FT3, FT4, antikorlar): Müdahale sonrasi tiroid durumu",
        "HbA1c ve glukoz takibi: Bu kusursuz profili korumak için 6 aylik izleme",
        "Hemoglobin ve ferritin: Anemi müdahalesinin sonucunu degerlendir",
        "Lipid profili + HDL: Egzersiz ve omega-3 etkisini ölc",
        "Genel metabolik panel + Vitamin D: Yil basi kapsamli tarama",
    ]
    for lt in long_term:
        pdf.set_x(20)
        pdf.set_font("Arial", "", 8.5)
        pdf.set_text_color(*C_GREEN)
        pdf.cell(5, 5.5, "->")
        pdf.set_text_color(*C_TEXT)
        pdf.cell(0, 5.5, lt, ln=True)

    pdf.ln(5)
    pdf.section_title("13. EKSİK / ÖNERİLEN TEST PANELİ", color=C_PURPLE)
    missing = [
        ("FT3 (Serbest T3)",                   "TSH 0,671 — Tiroid degerl. tamamlamak için ZORUNLU"),
        ("Anti-TPO + Anti-TG",                  "Otoimmün tiroid (Hashimoto/Graves) ekarte etmek için"),
        ("Vitamin B12 (Kobalamin)",              "Hgb alt sinirda — megaloblastik anemi ekarte etmek için"),
        ("Folik Asit (Folat)",                  "Hgb + MCHC düsüklügü nedeniyle gerekli"),
        ("Homosistein",                         "B12/Folat durumu + kardiyovasküler risk degerlendirmesi"),
        ("Aclik İnsülini + HOMA-IR",            "C peptid alt ucta — insülin direnci kesin tanimlamak için"),
        ("Eritrosit içi Magnezyum",             "Serum Mg normal; hücre içi daha hassas gösterge"),
        ("Selenyum",                             "Tiroid T4-T3 dönüsümü için kritik kofaktör"),
        ("25-OH Vitamin D (3 ay sonra)",        "Doz artisi sonrasi tekrar ölc"),
        ("Kortizol (sabah serumu veya tükrük)", "Kronik stres ve HPA ekseni degerlendirmesi"),
        ("DHEA-SO4",                            "Adrenal fonksiyon + anti-aging profili"),
        ("Ferritin takibi",                     "Mevcut 61 — B12/Folat müdahalesinden sonra Hgb ile birlikte izle"),
    ]
    pdf.set_fill_color(*C_LIGHT_BLUE)
    pdf.set_font("Arial", "B", 8)
    pdf.set_text_color(*C_DARK_BLUE)
    pdf.cell(70, 6, " Test", fill=True)
    pdf.cell(108, 6, " Neden Gerekli", fill=True)
    pdf.ln()
    for i, (test, reason) in enumerate(missing):
        bg = C_GRAY_BG if i % 2 == 0 else C_WHITE
        pdf.set_fill_color(*bg)
        pdf.set_font("Arial", "B", 7.8)
        pdf.set_text_color(*C_PURPLE)
        pdf.cell(70, 5.5, f" {test}", fill=True)
        pdf.set_font("Arial", "", 7.8)
        pdf.set_text_color(*C_TEXT)
        pdf.cell(108, 5.5, f" {reason}", fill=True)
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
