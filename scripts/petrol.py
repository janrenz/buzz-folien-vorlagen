#!/usr/bin/env python3
"""Erzeugt petrol/template.json: ruhiges Petrol-Design als Presenton-Template-V2 (1280x720).

Gestaltung: Source Sans 3 (SIL OFL), Dunkelpetrol #13262D/#142A30, Teal #1B6467, Fließtext #364F56, Mint #EDF4F2/#C6DCD9.
Kleine Überzeile in Versalien über einem großen Titel, Logo-Feld oben rechts, Seitenzahl unten rechts.
Das Logo ist ein Bildfeld (logo): Jeder Foliensatz setzt sein eigenes Logo per Adresse, die Vorlage enthält keins.
Aufruf: python3 scripts/petrol.py  (schreibt petrol/template.json)
"""
import json
from pathlib import Path

INK, BODY, TEAL, DARK = "#13262D", "#364F56", "#1B6467", "#142A30"
MINT, MINT_BG, LINE, AQUA, OFFWHITE, WHITE = "#C6DCD9", "#EDF4F2", "#D1DFDB", "#A1D7D1", "#FFFDFC", "#FFFFFF"
FONT = "Source Sans 3"
W, H = 1280, 720
X, CW = 80, 1120  # linker Rand, Inhaltsbreite
BLANK = "/static/blank.png"  # transparentes Platzhalterbild für das Logo-Feld


def font(size, color=INK, bold=False, lh=1.2):
    return {"size": size, "family": FONT, "color": color, "bold": bold, "italic": False, "line_height": lh}


def text(x, y, w, h, value, size, color=INK, bold=False, name=None, align="left", lh=1.2, max_length=None, min_length=None):
    f = font(size, color, bold, lh)
    el = {"type": "text", "position": {"x": x, "y": y}, "size": {"width": w, "height": h}, "font": f,
          "alignment": {"horizontal": align, "vertical": "top"}, "runs": [{"text": value, "font": dict(f)}], "decorative": False}
    if name:
        el["name"] = name
    if max_length:
        el["max_length"] = max_length
    if min_length:
        el["min_length"] = min_length
    return el


def bullets(x, y, w, h, items, size=23, color=BODY, name="punkte", gap=12, max_items=5):
    f = font(size, color, lh=1.25)
    return {"type": "text-list", "position": {"x": x, "y": y}, "size": {"width": w, "height": h}, "font": f,
            "marker": "bullet", "gap": gap, "marker_gap": 14, "items": [[{"text": t, "font": dict(f)}] for t in items],
            "max_items": max_items, "min_items": 1, "max_item_length": 80, "decorative": False, "name": name}


def rect(x, y, w, h, color):
    return {"type": "vector", "shape": "polygon", "fill": {"color": color},
            "points": [{"x": x, "y": y}, {"x": x + w, "y": y}, {"x": x + w, "y": y + h}, {"x": x, "y": y + h}], "closed": True}


def image(x, y, w, h, data, name):
    return {"type": "image", "position": {"x": x, "y": y}, "size": {"width": w, "height": h}, "rotation": 0, "data": data,
            "fit": "contain", "decorative": False, "is_icon": False, "name": name}


def comp(cid, description, elements):
    return {"id": cid, "description": description, "position": {"x": 0, "y": 0}, "elements": elements}


def frame(bg=WHITE, dark=False):
    """Hintergrund, Logo-Feld oben rechts, Seitenzahl unten rechts. Auf dunklem Grund gehört eine Negativ-Version des Logos ins Feld."""
    els = [rect(0, 0, W, H, bg)]
    els.append(image(1048, 36, 152, 47, BLANK, "logo"))
    return [comp("rahmen", "Hintergrund und Logo-Feld oben rechts (Bildadresse des Logos).", els),
            comp("seite", "Seitenzahl unten rechts.", [text(1150, 660, 52, 22, "02", 17, MINT if dark else BODY, False, "seitenzahl", "right", max_length=3)])]


def head(kicker="ÜBERZEILE", title="Folientitel als Aussage", dark=False):
    return [text(X, 54, CW, 25, kicker, 17, AQUA if dark else TEAL, True, "ueberzeile", max_length=40),
            text(X, 91, CW, 70, title, 53, OFFWHITE if dark else INK, True, "titel", lh=1.1, max_length=45, min_length=4)]


def note(value, color=TEAL, bold=True, size=23):
    return text(X, 615, 1060, 34, value, size, color, bold, "fusszeile", max_length=95)


L = []

# 1 Titelfolie: weißer Kopf mit Überzeile und Logo, dunkle Fläche mit Titel, Untertitel, Datum.
L.append({"id": "titel", "description": "Titelfolie: weißer Kopfstreifen mit Überzeile und Logo, darunter dunkle Petrol-Fläche mit großem Titel, Untertitel und Datum.", "components": [
    comp("rahmen", "Weißer Kopf, dunkle Fläche, Logo-Feld oben rechts.", [rect(0, 0, W, H, WHITE), rect(0, 120, W, 600, DARK), image(1048, 36, 152, 47, BLANK, "logo")]),
    comp("titelblock", "Überzeile im Kopf, Titel, Untertitel und Datum auf der dunklen Fläche.", [
        text(82, 51, 885, 28, "ÜBERZEILE IN VERSALIEN", 18, TEAL, True, "ueberzeile", max_length=50),
        text(76, 260, 1130, 115, "Präsentationstitel", 92, OFFWHITE, True, "titel", lh=1.05, max_length=24, min_length=4),
        text(82, 389, 1118, 46, "Untertitel in einer Zeile", 30, MINT, False, "untertitel", max_length=80),
        text(82, 647, 430, 27, "Monat Jahr", 17, MINT, False, "datum", max_length=30)])]})

# 2 Profil: Mint-Grund, große Aussage links mit Text, drei Punkte rechts.
L.append({"id": "aussage_drei_punkte", "description": "Mint-Hintergrund: große Aussage links mit kurzem Text darunter, rechts drei Punkte mit Überschrift und Text.", "components": frame(MINT_BG) + [
    comp("inhalt", "Überzeile, Titel, Aussage, Text und drei Punkte.", head("PROFIL", "Folientitel") + [
        text(76, 216, 560, 220, "Große Aussage\nin drei\nZeilen", 53, INK, True, "aussage", lh=1.1, max_length=50),
        text(X, 476, 560, 154, "Ein kurzer Absatz, der die Aussage einordnet, in drei bis vier Zeilen.", 28, BODY, False, "text", lh=1.2, max_length=150)] +
        sum([[text(665, 206 + i * 139, 535, 40, h, 27, INK, True, f"punkt_{i + 1}_titel", max_length=30),
              text(665, 249 + i * 139, 535, 66, "Ein Satz dazu, höchstens zwei Zeilen.", 23, BODY, False, f"punkt_{i + 1}_text", lh=1.2, max_length=85)]
             for i, h in enumerate(["Erster Punkt", "Zweiter Punkt", "Dritter Punkt"])], []))]})

# 3 Tabelle mit drei Zeilen: Name links, Beschreibung rechts, Trennlinien, Fazit.
rows = []
for i in range(3):
    y = 245 + i * 114
    rows += [text(X, y, 590, 77, f"Eintrag {i + 1}", 31, INK, True, f"zeile_{i + 1}_name", lh=1.15, max_length=40),
             text(691, y - 7, 511, 66, "Beschreibung in ein, zwei Zeilen", 24, BODY, False, f"zeile_{i + 1}_text", lh=1.2, max_length=80)]
    if i < 2:
        rows.append(rect(X, y + 88, CW, 1, LINE))
L.append({"id": "drei_zeilen", "description": "Drei Zeilen wie eine Tabelle: Name links, Beschreibung rechts, mit Spaltenköpfen, Trennlinien und Fazit in Teal.", "components": frame() + [
    comp("inhalt", "Überzeile, Titel, Spaltenköpfe, drei Zeilen und Fazit.", head("ÜBERZEILE", "Folientitel") + [
        text(X, 194, 595, 22, "SPALTE LINKS", 16, TEAL, True, "kopf_links", max_length=30),
        text(691, 194, 510, 22, "SPALTE RECHTS", 16, TEAL, True, "kopf_rechts", max_length=30)] + rows + [note("Fazit oder Hinweis in einer Zeile.")])]})

# 4 Zwei Spalten mit Label, Überschrift, Text und Zielgruppe.
cols = []
for i, xx in enumerate([X, 661]):
    cols += [text(xx, 210, 535, 24, "LABEL", 16, TEAL, True, f"spalte_{i + 1}_label", max_length=30),
             text(xx, 245, 550, 93, "Überschrift über\nzwei Zeilen", 31, INK, True, f"spalte_{i + 1}_titel", lh=1.15, max_length=45),
             text(xx, 361, 544, 105, "Beschreibung in zwei bis drei Zeilen.", 25, BODY, False, f"spalte_{i + 1}_text", lh=1.2, max_length=120),
             text(xx, 492, 550, 66, "Für wen oder wozu, in zwei Zeilen.", 23, INK, False, f"spalte_{i + 1}_zusatz", lh=1.2, max_length=80)]
L.append({"id": "zwei_spalten", "description": "Zwei gleich breite Spalten mit Label, Überschrift, Beschreibung und Zusatz (z. B. Zielgruppe), Fazit in Teal.", "components": frame() + [
    comp("inhalt", "Überzeile, Titel, zwei Spalten, Fazit.", head("ÜBERZEILE", "Folientitel") + cols + [note("Fazit oder Hinweis in einer Zeile.")])]})

# 5 Vier Schritte mit großer Nummer und Hinweisbox.
steps = []
for i in range(4):
    xx = X + i * 287
    steps += [text(xx, 267, 260, 61, f"0{i + 1}", 49, TEAL, True, f"schritt_{i + 1}_nummer", lh=1.0, max_length=4),
              text(xx, 341, 264, 40, f"Schritt {i + 1}", 29, INK, True, f"schritt_{i + 1}_titel", max_length=18),
              text(xx, 394, 266, 108, "Kurze Beschreibung in drei Zeilen", 24, BODY, False, f"schritt_{i + 1}_text", lh=1.2, max_length=70)]
L.append({"id": "vier_schritte", "description": "Vier Schritte nebeneinander mit großer Teal-Nummer, Überschrift und Text; darunter eine Mint-Hinweisbox mit fetter Zeile und Zusatz.", "components": frame() + [
    comp("inhalt", "Überzeile, Titel, Einleitung, vier Schritte, Hinweisbox.", head("ÜBERZEILE", "Folientitel") + [
        text(X, 170, CW, 38, "Ein Satz Einleitung.", 25, BODY, False, "einleitung", max_length=100)] + steps + [
        rect(X, 540, CW, 93, MINT_BG),
        text(102, 557, 1081, 31, "Die wichtigste Aussage dazu in einer Zeile.", 23, INK, True, "hinweis", max_length=95),
        text(102, 592, 1060, 25, "Ergänzung in einer Zeile.", 20, BODY, False, "hinweis_zusatz", max_length=110)])]})


# 6 Vier Felder (2x2), dunkel und hell.
def four(dark):
    hc, tc = (OFFWHITE, MINT) if dark else (INK, BODY)
    els = []
    for i, (xx, yy) in enumerate([(X, 222), (667, 222), (X, 394), (667, 394)]):
        els += [text(xx, yy, 545, 44, f"Feld {i + 1}", 26, hc, True, f"feld_{i + 1}_titel", max_length=38),
                text(xx, yy + 52, 545, 76, "Ein, zwei Zeilen zu diesem Feld.", 23, tc, False, f"feld_{i + 1}_text", lh=1.2, max_length=85)]
    return els


L.append({"id": "vier_felder_dunkel", "description": "Dunkle Petrol-Folie mit vier Feldern im 2x2-Raster (Überschrift und Text), Fazit in Aqua. Gut als Akzent oder Kapitelauftakt.", "components": frame(DARK, dark=True) + [
    comp("inhalt", "Überzeile, Titel, vier Felder, Fazit.", head("ÜBERZEILE", "Folientitel", dark=True) + four(True) + [note("Fazit oder Hinweis in einer Zeile.", AQUA)])]})
L.append({"id": "vier_felder", "description": "Helle Folie mit vier Feldern im 2x2-Raster (Überschrift und Text) und Fazit in Teal.", "components": frame() + [
    comp("inhalt", "Überzeile, Titel, vier Felder, Fazit.", head() + four(False) + [note("Fazit oder Hinweis in einer Zeile.")])]})


# 7/8 Drei Punkte links, Mint-Box rechts mit Wort oder Zahl.
def points_box(big, size, maxlen):
    els = []
    for i in range(3):
        y = 213 + i * 130
        els += [text(X, y, 630, 35, f"Punkt {i + 1}", 26, INK, True, f"punkt_{i + 1}_titel", max_length=38),
                text(X, y + 40, 635, 65, "Ein, zwei Zeilen zu diesem Punkt.", 23, BODY, False, f"punkt_{i + 1}_text", lh=1.2, max_length=90)]
    vy, vh = (238, 118) if size > 70 else (249, 85)
    els += [rect(752, 213, 448, 364, MINT_BG),
            text(782, vy, 391, vh, big, size, TEAL, True, "box_wert", lh=1.0, max_length=maxlen),
            text(786, 360, 388, 45, "Box-Überschrift", 29, INK, True, "box_titel", max_length=24),
            text(786, 428, 382, 110, "Zwei, drei Zeilen zur Einordnung.", 24, BODY, False, "box_text", lh=1.2, max_length=90),
            note("Hinweis in einer Zeile.", BODY, False, 22)]
    return els


L.append({"id": "punkte_mit_zahl", "description": "Drei Punkte links, rechts eine Mint-Box mit großer Kennzahl (z. B. 2–3), Überschrift und Text; Hinweis darunter.", "components": frame() + [
    comp("inhalt", "Überzeile, Titel, drei Punkte, Box mit Zahl, Hinweis.", head() + points_box("2–3", 98, 6))]})
L.append({"id": "punkte_mit_box", "description": "Drei Punkte links, rechts eine Mint-Box mit einem Schlagwort in Teal, Überschrift und Text; Hinweis darunter.", "components": frame() + [
    comp("inhalt", "Überzeile, Titel, drei Punkte, Box mit Schlagwort, Hinweis.", head() + points_box("Schlagwort", 58, 13))]})

# Vergleich: zwei Spalten mit Überschrift und Aufzählung, rechte Spalte als Mint-Box.
L.append({"id": "vergleich", "description": "Vergleich in zwei Spalten: links weiß (bisher), rechts Mint-Box (neu), je Überschrift und bis zu vier Punkte; Fazit in Teal.", "components": frame() + [
    comp("inhalt", "Überzeile, Titel, zwei Spalten mit Punkten, Fazit.", head("ÜBERZEILE", "Folientitel") + [
        text(X, 213, 520, 40, "Bisher", 29, INK, True, "links_titel", max_length=28),
        bullets(X, 268, 520, 310, ["Erster Punkt", "Zweiter Punkt", "Dritter Punkt"], name="links_punkte", max_items=4),
        rect(640, 195, 560, 400, MINT_BG),
        text(670, 213, 500, 40, "Neu", 29, TEAL, True, "rechts_titel", max_length=28),
        bullets(670, 268, 500, 310, ["Erster Punkt", "Zweiter Punkt", "Dritter Punkt"], color=INK, name="rechts_punkte", max_items=4),
        note("Fazit oder Hinweis in einer Zeile.")])]})

# Kennzahlen: drei große Zahlen in Teal mit Bezeichnung und Text.
stats = []
for i in range(3):
    xx = X + i * 380
    stats += [text(xx, 230, 350, 110, "00", 88, TEAL, True, f"zahl_{i + 1}", lh=1.0, max_length=6),
              text(xx, 350, 350, 40, "Bezeichnung", 29, INK, True, f"zahl_{i + 1}_titel", max_length=24),
              text(xx, 400, 350, 130, "Ein, zwei Sätze zur Zahl.", 23, BODY, False, f"zahl_{i + 1}_text", lh=1.2, max_length=110)]
L.append({"id": "kennzahlen", "description": "Drei Kennzahlen nebeneinander: große Teal-Zahl, Überschrift, kurzer Text; Quelle oder Hinweis darunter.", "components": frame() + [
    comp("inhalt", "Überzeile, Titel, drei Kennzahlen, Hinweis.", head() + stats + [note("Quelle oder Hinweis in einer Zeile.", BODY, False, 20)])]})

# Abschluss: Mint-Grund, großer Titel, Frage, zwei Spalten.
L.append({"id": "abschluss", "description": "Abschluss auf Mint: großer Titel, Leitfrage, zwei Spalten mit Teal-Überschrift und Text, Hinweis unten.", "components": frame(MINT_BG) + [
    comp("inhalt", "Titel, Leitfrage, zwei Spalten, Hinweis.", [
        text(76, 113, 1134, 82, "Abschlusstitel", 66, INK, True, "titel", lh=1.1, max_length=40, min_length=4),
        text(X, 219, 1118, 46, "Leitfrage an das Publikum in einer Zeile?", 30, BODY, False, "frage", max_length=80),
        text(X, 355, 532, 45, "Für Gruppe A", 30, TEAL, True, "links_titel", max_length=30),
        text(X, 417, 530, 115, "Zwei, drei Zeilen Frage oder Angebot.", 25, INK, False, "links_text", lh=1.2, max_length=110),
        text(662, 355, 535, 45, "Für Gruppe B", 30, TEAL, True, "rechts_titel", max_length=30),
        text(662, 417, 540, 115, "Zwei, drei Zeilen Frage oder Angebot.", 25, INK, False, "rechts_text", lh=1.2, max_length=110),
        note("Hinweis in einer Zeile.", BODY, False, 20)])]})

# Verbundene Felder: vier überlappende Kreise rechts, Erläuterungen links, dunkel.
def circle(cx, cy, d, color, opacity):
    r = d / 2
    return {"type": "vector", "shape": "ellipse", "fill": {"color": color, "opacity": opacity},
            "points": [{"x": cx, "y": cy - r}, {"x": cx + r, "y": cy}, {"x": cx, "y": cy + r}, {"x": cx - r, "y": cy}], "closed": True}


CIRC = [(820, 290, TEAL), (990, 290, "#2E8A8C"), (820, 460, "#2E8A8C"), (990, 460, TEAL)]
venn = [circle(cx, cy, 250, c, 0.55) for cx, cy, c in CIRC] + [circle(905, 375, 124, DARK, 0.9)]
labels = []
for i, (cx, cy, _) in enumerate(CIRC):
    lx = cx + (-52 if cx < 900 else 52) - 70
    ly = cy + (-52 if cy < 400 else 52) - 24
    labels.append(text(lx, ly, 140, 48, f"Feld {i + 1}", 19, OFFWHITE, True, f"kreis_{i + 1}", "center", lh=1.1, max_length=26))
labels.append(text(845, 355, 120, 42, "Kern", 16, AQUA, True, "mitte", "center", lh=1.15, max_length=24))
left = []
for i in range(4):
    y = 200 + i * 100
    left += [text(X, y, 520, 30, f"Feld {i + 1}", 23, OFFWHITE, True, f"feld_{i + 1}_titel", max_length=38),
             text(X, y + 34, 520, 56, "Ein Satz zu diesem Feld.", 19, MINT, False, f"feld_{i + 1}_text", lh=1.2, max_length=80)]
L.append({"id": "verbundene_felder", "description": "Dunkle Folie: vier Felder links erläutert, rechts als vier ineinandergreifende Kreise mit gemeinsamem Kern in der Mitte. Für Themen, die zusammenhängen statt getrennt zu stehen.", "components": frame(DARK, dark=True) + [
    comp("grafik", "Vier überlappende Kreise mit Kurzbezeichnungen und Mitte.", venn + labels),
    comp("inhalt", "Überzeile, Titel, vier Felder, Fazit.", head("ÜBERZEILE", "Folientitel", dark=True) + left + [note("Fazit oder Hinweis in einer Zeile.", AQUA)])]})

# Nabe: Kreis in der Mitte, vier Karten in den Ecken, mit Linien verbunden. Hell.
def line(x1, y1, x2, y2, color, width=2):
    return {"type": "vector", "shape": "polygon", "points": [{"x": x1, "y": y1}, {"x": x2, "y": y2}], "closed": False,
            "stroke": {"color": color, "width": width}}


HUB = (640, 385)
CARDS = [(80, 185), (800, 185), (80, 445), (800, 445)]
CWID, CHEI = 400, 140
hub = []
for x, y in CARDS:
    ex = x + CWID if x < 640 else x
    hub.append(line(HUB[0], HUB[1], ex, y + CHEI / 2, TEAL, 2))
hub += [circle(HUB[0], HUB[1], 196, MINT_BG, 1), circle(HUB[0], HUB[1], 170, TEAL, 1),
        text(HUB[0] - 80, HUB[1] - 30, 160, 64, "Kern", 23, OFFWHITE, True, "knoten", "center", lh=1.1, max_length=26)]
for i, (x, y) in enumerate(CARDS):
    hub += [rect(x, y, CWID, CHEI, MINT_BG), rect(x, y, 6, CHEI, TEAL),
            text(x + 26, y + 18, CWID - 46, 34, f"Feld {i + 1}", 27, INK, True, f"feld_{i + 1}_titel", max_length=30),
            text(x + 26, y + 58, CWID - 46, 70, "Ein, zwei Zeilen zu diesem Feld.", 21, BODY, False, f"feld_{i + 1}_text", lh=1.2, max_length=80)]
L.append({"id": "nabe", "description": "Helle Folie: ein Kern als Teal-Kreis in der Mitte, vier Karten in den Ecken, mit Linien zum Kern verbunden. Für Bausteine, die sich um eine Mitte gruppieren.", "components": frame() + [
    comp("inhalt", "Überzeile, Titel, Kern, vier Karten, Fazit.", head() + hub + [note("Fazit oder Hinweis in einer Zeile.")])]})

GRAPH = [TEAL, INK, AQUA, BODY, MINT, "#2E8A8C", "#5C7A80", LINE, DARK, "#8FB3AE"]
TEMPLATE = {
    "id": "petrol",
    "name": "Petrol",
    "description": "Ruhiges Hochschul-Design: Source Sans 3, Dunkelpetrol, Teal und Mint, Überzeile in Versalien, Logo-Feld oben rechts.",
    "layouts": L,
    "fonts": {FONT: "https://fonts.googleapis.com/css2?family=Source+Sans+3:ital,wght@0,200..900;1,200..900&display=swap"},
    "theme": {"colors": {"primary": TEAL, "background": WHITE, "card": MINT_BG, "stroke": LINE, "primary_text": INK,
                         "background_text": INK, **{f"graph_{i}": c for i, c in enumerate(GRAPH)}},
              "fonts": {"textFont": {"name": FONT, "url": "https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@200..900&display=swap"}}},
}

if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "petrol" / "template.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(TEMPLATE, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(out, len(L), "Layouts")
