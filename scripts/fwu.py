#!/usr/bin/env python3
"""Erzeugt fwu/template.json: FWU-Corporate-Design als Presenton-Template-V2 (1280x720).

Gestaltung nach dem FWU-Master (FWU-DE/claude-skills, fwu-design/assets/template.pptx):
Rethink Sans, Orange #FE7235, Peach #FEF3E9/#FFDCBD, Magenta #96375C, gepunktetes Raster,
Kapitelnummer oben links, FWU-Marke oben rechts, Fußzeile mit Foliennummer.
Aufruf: python3 scripts/fwu.py  (schreibt fwu/template.json)
"""
import json
from pathlib import Path

ORANGE, PEACH, PEACH2, MAGENTA, MAGENTA2 = "#FE7235", "#FEF3E9", "#FFDCBD", "#96375C", "#ECB9CE"
YELLOW, GOLD, INK, GREY, WHITE = "#F7B335", "#FBD022", "#000000", "#4A4A4A", "#FFFFFF"
FONT = "Rethink Sans"
W, H = 1280, 720


def font(size, color=INK, bold=False, italic=False, lh=1.2):
    return {"size": size, "family": FONT, "color": color, "bold": bold, "italic": italic, "line_height": lh}


def text(x, y, w, h, value, size, color=INK, bold=False, name=None, align="left", valign="top", lh=1.2,
         italic=False, max_length=None, min_length=None):
    f = font(size, color, bold, italic, lh)
    el = {"type": "text", "position": {"x": x, "y": y}, "size": {"width": w, "height": h}, "font": f,
          "alignment": {"horizontal": align, "vertical": valign}, "runs": [{"text": value, "font": dict(f)}],
          "decorative": False}
    if name:
        el["name"] = name
    if max_length:
        el["max_length"] = max_length
    if min_length:
        el["min_length"] = min_length
    return el


def bullets(x, y, w, h, items, size=22, color=INK, name="punkte", gap=14, max_items=6):
    f = font(size, color, lh=1.25)
    return {"type": "text-list", "position": {"x": x, "y": y}, "size": {"width": w, "height": h}, "font": f,
            "marker": "bullet", "gap": gap, "marker_gap": 14,
            "items": [[{"text": t, "font": dict(f)}] for t in items], "max_items": max_items, "min_items": 1,
            "max_item_length": 90, "decorative": False, "name": name}


def rect(x, y, w, h, color, radius=0, stroke=None, opacity=None):
    el = {"type": "vector", "shape": "polygon", "fill": {"color": color, **({"opacity": opacity} if opacity is not None else {})},
          "points": [{"x": x, "y": y}, {"x": x + w, "y": y}, {"x": x + w, "y": y + h}, {"x": x, "y": y + h}], "closed": True}
    if radius:
        el["corner_radii"] = [radius] * 4
    if stroke:
        el["stroke"] = stroke
    return el


def ellipse(x, y, d, color):
    r = d / 2
    return {"type": "vector", "shape": "ellipse", "fill": {"color": color},
            "points": [{"x": x + r, "y": y}, {"x": x + d, "y": y + r}, {"x": x + r, "y": y + d}, {"x": x, "y": y + r}], "closed": True}


def dotted(x1, y1, x2, y2, color, width=1.5):
    return {"type": "vector", "shape": "polygon", "points": [{"x": x1, "y": y1}, {"x": x2, "y": y2}], "closed": False,
            "stroke": {"color": color, "width": width, "dash": [2, 4], "line_cap": "round"}}


def image(x, y, w, h, data, name=None, fit="contain", decorative=True, radius=0):
    el = {"type": "image", "position": {"x": x, "y": y}, "size": {"width": w, "height": h}, "rotation": 0, "data": data,
          "fit": fit, "decorative": decorative, "is_icon": False}
    if name:
        el["name"] = name
    if radius:
        el["border_radius"] = {"tl": radius, "tr": radius, "bl": radius, "br": radius}
    return el


def icon(x, y, size, color=WHITE, name="icon"):
    return {"type": "image", "position": {"x": x, "y": y}, "size": {"width": size, "height": size}, "rotation": 0,
            "data": "/static/icons/placeholder.svg", "fit": "fill", "color": color, "decorative": False, "name": name,
            "is_icon": True}


def comp(cid, description, elements, x=0, y=0):
    return {"id": cid, "description": description, "position": {"x": x, "y": y}, "elements": elements}


# ---------- Rahmen ----------
LEFT, FOOT, RIGHT, CONTENT_X = 158, 652, 1210, 215


def content_frame(chapter=True):
    """Weiße Inhaltsfolie: Raster, Kapitelnummer, Marke, Fußzeile, Foliennummer."""
    els = [rect(0, 0, W, H, WHITE),
           dotted(LEFT, 0, LEFT, H, PEACH2), dotted(0, FOOT, W, FOOT, PEACH2), dotted(RIGHT, FOOT, RIGHT, H, PEACH2),
           image(1191, 28, 54, 54, "/static/fwu-logo-orange.svg", name="fwu_marke")]
    out = [comp("fwu_rahmen", "FWU-Raster mit gepunkteten Linien und FWU-Marke oben rechts.", els)]
    meta = []
    if chapter:
        meta += [text(18, 18, 120, 70, "01", 56, ORANGE, True, "kapitel_nummer", lh=1.0, max_length=3),
                 text(22, 96, 120, 60, "Kapitel", 11, ORANGE, False, "kapitel_text", lh=1.3, max_length=40)]
    meta += [text(CONTENT_X, 674, 700, 22, "FWU · Das Medieninstitut der Länder", 11, ORANGE, False, "fusszeile", max_length=80),
             text(1220, 674, 48, 22, "1", 11, ORANGE, False, "foliennummer", align="right", max_length=3)]
    out.append(comp("kopf_und_fuss", "Kapitelnummer und Kapiteltext links oben, Fußzeile und Foliennummer unten.", meta))
    return out


def title(value="Folientitel", w=940):
    return text(CONTENT_X, 64, w, 64, value, 44, INK, True, "titel", lh=1.1, max_length=60, min_length=4)


def cover(bg, fg, logo, badge, value, overhead, tid, desc):
    grid = PEACH if bg == ORANGE else PEACH2
    return {"id": tid, "description": desc, "components": [
        comp("hintergrund", "Vollflächiger Hintergrund mit gepunktetem Raster.", [
            rect(0, 0, W, H, bg), dotted(229, 0, 229, H, grid), dotted(0, 202, W, 202, grid)]),
        comp("marken", "Absender oben links, FWU-Marke oben rechts, 75-Jahre-Zeichen unten links.", [
            text(50, 56, 170, 90, "Das\nMedieninstitut\nder Länder", 18, fg, False, "absender", lh=1.25, max_length=60),
            image(1125, 37, 113, 113, logo, name="fwu_logo"),
            image(52, 600, 110, 82, badge, name="jubilaeum")]),
        comp("titelblock", "Optionale Überzeile und großer Präsentationstitel (max. drei Zeilen).", [
            text(293, 270, 700, 36, overhead, 22, fg, False, "ueberzeile", max_length=60),
            text(293, 318, 900, 220, value, 59, fg, True, "praesentationstitel", lh=1.05, max_length=80, min_length=4),
            text(1000, 668, 238, 24, "Datum", 15, fg, False, "datum", align="right", max_length=30)]),
    ]}


LAYOUTS = [
    cover(ORANGE, PEACH, "/static/fwu-logo-hell.svg", "/static/75-jahre-hell.svg", "Präsentationstitel", "Überzeile",
          "titel_orange", "Deckblatt vollflächig orange: Absender, FWU-Logo, 75 Jahre FWU, Überzeile, Titel, Datum."),
    cover(PEACH, ORANGE, "/static/fwu-logo-orange.svg", "/static/75-jahre-orange.svg", "Titel", "Überzeile",
          "titel_nude", "Deckblatt oder Trenner in Peach mit orangem Titel, z. B. für Unterthemen oder Produkte."),
    {"id": "kapitel", "description": "Kapiteltrenner vollflächig orange mit großer Kapitelnummer, Kapiteltitel und Beschreibung.", "components": [
        comp("hintergrund", "Orange Fläche mit Raster.", [rect(0, 0, W, H, ORANGE), dotted(229, 0, 229, H, PEACH), dotted(0, 202, W, 202, PEACH),
                                                          image(1125, 37, 113, 113, "/static/fwu-logo-hell.svg", name="fwu_logo")]),
        comp("kapitel", "Kapitelnummer oben links, Titel und Beschreibung unten.", [
            text(50, 40, 170, 140, "01", 96, PEACH, True, "kapitel_nummer", lh=1.0, max_length=3),
            text(293, 380, 560, 220, "Kapiteltitel", 56, PEACH, True, "kapitel_titel", lh=1.05, max_length=50),
            text(880, 388, 340, 200, "Worum es in diesem Kapitel geht, in zwei, drei Sätzen.", 20, PEACH, False, "beschreibung", lh=1.35, max_length=200)]),
    ]},
    {"id": "inhalt", "description": "Standard-Inhaltsfolie: Titel und Aufzählung (bis sechs Punkte).", "components": content_frame() + [
        comp("inhalt", "Titel und Aufzählung.", [title(), bullets(CONTENT_X, 170, 900, 440, [
            "Erster Punkt in einer Zeile", "Zweiter Punkt mit einer kurzen Ergänzung", "Dritter Punkt", "Vierter Punkt"])])]},
    {"id": "text_und_bild", "description": "Titel, Text links und großes Bild rechts.", "components": content_frame() + [
        comp("inhalt", "Titel, Fließtext und Bild.", [
            title(),
            text(CONTENT_X, 170, 470, 420, "Ein kurzer Absatz, der das Bild erklärt oder einordnet. Zwei bis vier Sätze reichen.", 22, INK, False, "text", lh=1.35, max_length=420),
            image(720, 170, 470, 440, "/static/images/replaceable_template_image.png", name="bild", fit="cover", decorative=False, radius=4)])]},
    {"id": "zweispaltig", "description": "Titel und zwei Textspalten mit Zwischenüberschrift.", "components": content_frame() + [
        comp("inhalt", "Zwei Spalten.", [
            title(),
            text(CONTENT_X, 170, 440, 36, "Erreicht", 24, ORANGE, True, "links_ueberschrift", max_length=40),
            bullets(CONTENT_X, 216, 440, 380, ["Punkt eins", "Punkt zwei", "Punkt drei"], 20, name="links_punkte"),
            text(700, 170, 440, 36, "Anstehend", 24, ORANGE, True, "rechts_ueberschrift", max_length=40),
            bullets(700, 216, 440, 380, ["Punkt eins", "Punkt zwei", "Punkt drei"], 20, name="rechts_punkte")])]},
    {"id": "plakativ", "description": "Eine Kernaussage groß gesetzt, mit kurzer Quelle oder Erläuterung.", "components": content_frame() + [
        comp("inhalt", "Große Aussage.", [
            title("Kernaussage"),
            text(CONTENT_X, 190, 920, 300, "Eine Aussage, die hängen bleiben soll – groß und in wenigen Worten.", 40, INK, True, "aussage", lh=1.2, max_length=160),
            rect(CONTENT_X, 520, 80, 5, ORANGE),
            text(CONTENT_X, 540, 920, 60, "Erläuterung oder Quelle", 18, GREY, False, "erlaeuterung", max_length=160)])]},
    {"id": "karten", "description": "Lagebild: eine breite Peach-Karte oben, zwei Karten darunter (z. B. Status, Risiken, Maßnahmen).", "components": content_frame() + [
        comp("inhalt", "Titel und drei Karten.", [
            title(),
            rect(CONTENT_X, 160, 960, 200, PEACH, 6),
            text(CONTENT_X + 20, 176, 920, 34, "Aktuelle Lage", 24, INK, False, "karte1_titel", max_length=60),
            bullets(CONTENT_X + 20, 218, 920, 130, ["Punkt eins", "Punkt zwei", "Punkt drei"], 17, name="karte1_punkte", gap=6, max_items=4),
            rect(CONTENT_X, 380, 470, 250, PEACH, 6),
            text(CONTENT_X + 20, 396, 430, 34, "Wichtige Risiken", 24, INK, False, "karte2_titel", max_length=40),
            text(CONTENT_X + 20, 438, 430, 180, "Was gerade schwierig ist.", 17, INK, False, "karte2_text", lh=1.35, max_length=240),
            rect(CONTENT_X + 490, 380, 470, 250, PEACH, 6),
            text(CONTENT_X + 510, 396, 430, 34, "Maßnahmen", 24, INK, False, "karte3_titel", max_length=40),
            text(CONTENT_X + 510, 438, 430, 180, "Was wir dagegen tun.", 17, INK, False, "karte3_text", lh=1.35, max_length=240)])]},
]

# Kennzahlen: vier Karten mit großen Zahlen.
stats = [title("Kennzahlen")]
for i, (num, label) in enumerate([("75.577", "Nutzende"), ("30.572", "geteilte Inhalte"), ("9.250", "Schulen"), ("16", "Länder")]):
    x = CONTENT_X + i * 245
    stats += [rect(x, 200, 225, 210, PEACH, 6),
              text(x + 18, 230, 190, 70, num, 46, ORANGE, True, f"zahl_{i + 1}", lh=1.0, max_length=8),
              text(x + 18, 310, 190, 80, label, 18, INK, False, f"bezeichnung_{i + 1}", lh=1.25, max_length=40)]
stats.append(text(CONTENT_X, 450, 940, 140, "Was die Zahlen zeigen, in einem oder zwei Sätzen.", 20, INK, False, "einordnung", lh=1.35, max_length=240))
LAYOUTS.append({"id": "kennzahlen", "description": "Bis zu vier Kennzahlen in Peach-Karten mit großer orangefarbener Zahl und Einordnung.",
                "components": content_frame() + [comp("inhalt", "Kennzahlen.", stats)]})

# Drei Punkte mit Icons.
three = [title("Drei Erfolge")]
for i, (head, body) in enumerate([("Erstes Thema", "Ein, zwei Sätze dazu."), ("Zweites Thema", "Ein, zwei Sätze dazu."), ("Drittes Thema", "Ein, zwei Sätze dazu.")]):
    x = CONTENT_X + i * 320
    three += [ellipse(x, 190, 72, ORANGE), icon(x + 18, 208, 36, WHITE, f"icon_{i + 1}"),
              text(x, 290, 290, 70, head, 24, INK, True, f"ueberschrift_{i + 1}", lh=1.15, max_length=40),
              text(x, 370, 290, 220, body, 18, GREY, False, f"text_{i + 1}", lh=1.4, max_length=200)]
LAYOUTS.append({"id": "drei_punkte", "description": "Drei Spalten mit Icon im orangen Kreis, Überschrift und kurzem Text.",
                "components": content_frame() + [comp("inhalt", "Drei Punkte.", three)]})

LAYOUTS += [
    {"id": "hinweis", "description": "Titel, Aufzählung und orange Hinweisbox mit der wichtigsten Folgerung.", "components": content_frame() + [
        comp("inhalt", "Titel, Punkte und Hinweisbox.", [
            title(),
            bullets(CONTENT_X, 170, 900, 300, ["Erster Punkt", "Zweiter Punkt", "Dritter Punkt"], 22),
            rect(CONTENT_X, 500, 620, 120, ORANGE, 10),
            text(CONTENT_X + 22, 516, 576, 90, "Die wichtigste Folgerung in einem Satz – fett auf Orange.", 18, WHITE, True, "hinweis", lh=1.3, max_length=180)])]},
    {"id": "meilensteine", "description": "Tabelle für Meilensteine oder Termine: Datum, Meilenstein, Verantwortlich, Bemerkung.", "components": content_frame() + [
        comp("inhalt", "Titel und Tabelle.", [
            title("Meilensteine"),
            {"type": "table", "position": {"x": CONTENT_X, "y": 170}, "size": {"width": 960, "height": 420}, "font": font(15, INK, lh=1.25),
             "columns": [{"color": {"color": WHITE, "opacity": 1}, "font": font(15, ORANGE, True), "alignment": "left", "runs": [{"text": t, "font": font(15, ORANGE, True)}],
                          "borders": {"bottom": {"color": ORANGE, "width": 1.5, "dash": [2, 3]}}}
                         for t in ["Datum", "Meilenstein", "Verantwortlich", "Bemerkung"]],
             "rows": [[{"color": {"color": WHITE, "opacity": 1}, "font": font(15, INK, j == 0), "alignment": "left", "runs": [{"text": t, "font": font(15, INK, j == 0)}],
                        "borders": {"bottom": {"color": INK, "width": 1, "dash": [2, 3]}}}
                       for j, t in enumerate(row)]
                      for row in [["Ende März", "Erster Meilenstein erreicht", "FWU", ""], ["Mitte April", "Zweiter Meilenstein", "Team", "in Arbeit"],
                                  ["Ende Mai", "Pilot startet", "Länder", ""], ["Juni", "Auswertung", "FWU", ""]]],
             "max_rows": 8, "min_rows": 1, "max_columns": 5, "min_columns": 2, "decorative": False, "name": "tabelle"}])]},
    {"id": "diagramm", "description": "Titel, kurze Einordnung und Liniendiagramm in FWU-Farben.", "components": content_frame() + [
        comp("inhalt", "Diagramm mit Einordnung.", [
            title("Entwicklung"),
            text(CONTENT_X, 140, 940, 60, "Was das Diagramm zeigt, in einem Satz.", 18, INK, False, "einordnung", lh=1.3, max_length=200),
            {"type": "chart", "position": {"x": CONTENT_X, "y": 210}, "size": {"width": 960, "height": 420}, "chart_type": "line",
             "colors": [ORANGE, MAGENTA, YELLOW], "title_color": INK, "text_color": GREY, "axis_color": GREY, "grid_color": PEACH2,
             "x_axis": True, "y_axis": True, "x_axis_grid": False, "y_axis_grid": True, "legend": True, "legend_position": "bottom",
             "categories": ["Aug", "Sep", "Okt", "Nov", "Dez", "Jan", "Feb"],
             "series": [{"name": "Reihe A", "values": [2, 5, 9, 14, 20, 31, 24]}, {"name": "Reihe B", "values": [1, 3, 5, 6, 5, 8, 7]}],
             "decorative": False, "name": "diagramm"}])]},
    {"id": "abschluss", "description": "Abschlussfolie orange mit FWU-Logo, Dank, Rückfrage und Absenderadresse.", "components": [
        comp("hintergrund", "Orange Fläche mit Raster.", [rect(0, 0, W, H, ORANGE), dotted(0, 148, W, 148, PEACH), dotted(1000, 0, 1000, H, PEACH),
                                                          image(1095, 40, 113, 113, "/static/fwu-logo-hell.svg", name="fwu_logo")]),
        comp("dank", "Dank und Rückfrage.", [
            text(80, 300, 880, 90, "Vielen Dank", 72, PEACH, True, "dank", lh=1.0, max_length=30),
            text(80, 400, 880, 60, "Fragen?", 36, PEACH, False, "rueckfrage", max_length=60)]),
        comp("absender", "Absenderadresse unten rechts.", [
            text(1030, 540, 230, 140, "FWU Institut für Film und Bild\nin Wissenschaft und Unterricht\ngemeinnützige GmbH\nBavariafilmplatz 3 | 82031 Grünwald\n\nfwu.de", 11, PEACH, False, "adresse", lh=1.4, max_length=240)]),
    ]},
]

TEMPLATE = {
    "id": "fwu",
    "name": "FWU",
    "description": "Corporate Design des FWU (Das Medieninstitut der Länder): Rethink Sans, Orange und Peach, gepunktetes Raster, Kapitelnummern.",
    "layouts": LAYOUTS,
    "fonts": {FONT: "https://fonts.googleapis.com/css2?family=Rethink+Sans:ital,wght@0,400..800;1,400..800&display=swap"},
    "theme": {"colors": {"primary": ORANGE, "background": WHITE, "card": PEACH, "stroke": PEACH2, "primary_text": INK,
                         "background_text": INK, "graph_0": ORANGE, "graph_1": MAGENTA, "graph_2": YELLOW, "graph_3": MAGENTA2,
                         "graph_4": PEACH2, "graph_5": GOLD, "graph_6": INK, "graph_7": GREY, "graph_8": PEACH, "graph_9": "#C9C9C9"},
              "fonts": {"textFont": {"name": FONT, "url": "https://fonts.googleapis.com/css2?family=Rethink+Sans:wght@400..800&display=swap"}}},
}

if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "fwu" / "template.json"
    out.write_text(json.dumps(TEMPLATE, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(out, len(LAYOUTS), "Layouts")
