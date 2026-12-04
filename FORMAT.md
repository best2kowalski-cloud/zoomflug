# Zoomflug mit KI erstellen

Zoomflug versteht ein einfaches JSON-Format. ChatGPT, Claude oder eine andere KI kann damit eine komplette Präsentation entwerfen – mit Ansichten, Texten, Formen, Pfeilen, Mindmaps, Zeitleisten und Diagrammen. Mindmaps und Zeitleisten ordnet Zoomflug selbst an; die KI liefert nur die Inhalte.

## So geht’s

1. In Zoomflug nichts auswählen und rechts auf **✨ Mit KI erstellen** klicken. Die Anleitung unten liegt jetzt in der Zwischenablage.
2. In ChatGPT, Claude & Co. einfügen und hinter „Thema und Wünsche:“ ergänzen, worum es gehen soll – zum Beispiel: *„Die Weimarer Republik für Klasse 9, mit Mindmap der Probleme und Zeitleiste 1918–1933, Ereignisse nacheinander einblenden“*.
3. Die Antwort der KI kopieren (der ganze Text darf mit, Zoomflug sucht sich das JSON heraus) und in Zoomflug mit **Strg+V** einfügen.
   - Auf einer leeren Leinwand übernimmt Zoomflug auch Titel und Hintergrund.
   - Ist schon etwas da, landet der neue Teil rechts daneben, und seine Ansichten werden hinten an den Pfad gehängt.
   - **Strg+Z** macht das Einfügen rückgängig.
4. Alternativ die Antwort als `.json`-Datei speichern und über **Öffnen** laden.

Danach ist alles ganz normal bearbeitbar.

## Die Anleitung für die KI

Diesen Text kopiert der Knopf in die Zwischenablage (in der englischen Oberfläche die englische Fassung):

```text
Erstelle eine Präsentation für „Zoomflug“ (Zoom-Präsentationen wie Prezi: eine große Leinwand, die Kamera fliegt nacheinander Ansichten an).
Antworte ausschließlich mit JSON in einem Codeblock, ohne Erklärung.

Aufbau:
{"title":"…","bg":"#ffffff","elements":[…],"path":["v1","v2","v1"]}

Koordinaten in Pixeln, x nach rechts, y nach unten. Großzügig auslegen; Elemente dürfen sich nicht überlappen (außer Text auf Formen).

Elemente (immer "type"; "id" nur, wenn darauf verwiesen wird):
1. Ansicht (Kamera-Ausschnitt): {"type":"view","id":"v1","x":0,"y":0,"w":1600,"format":"16:9"}
   Höhe folgt aus dem Format (16:9: w × 0,5625; 4:3: w × 0,75). Alles, was eine Ansicht zeigen soll, muss vollständig in ihr liegen. Typisch: eine große Übersicht über allem, darin kleinere Detail-Ansichten. "path" legt die Reihenfolge fest (Übersicht zuerst und am Ende). Optional "style":"line" oder "fill" mit "color" für einen sichtbaren Rahmen.
2. Text: {"type":"text","x":100,"y":80,"w":1400,"text":"Titel","size":72,"bold":true,"align":"center"}
3. Form: {"type":"rect"|"ellipse"|"triangle"|"arrow","x":0,"y":0,"w":300,"h":160,"fill":"#ffd666","text":"Beschriftung","size":28}
4. Linie oder Pfeil zwischen Formen: {"type":"line","from":"idA","to":"idB","arrow":"end"} – oder frei mit "x1","y1","x2","y2". Mit "points":[{"x":…,"y":…}] läuft der Pfeil in Kurven durch diese Punkte.
5. Mindmap, wird automatisch angeordnet: {"type":"mindmap","x":800,"y":450,"text":"Thema","children":[{"text":"Ast","children":[{"text":"Punkt"}]}]}
   x/y ist die Mitte. Platzbedarf: etwa 1700 breit bei drei Ebenen, Höhe etwa 95 je Punkt der untersten Ebene pro Seite.
6. Zeitleiste, wird automatisch angeordnet: {"type":"timeline","x":100,"y":450,"w":1400,"events":[{"date":"1914","text":"Ereignis"}]}
   x/y ist der Anfang der Achse; Karten stehen abwechselnd darüber und darunter (je etwa 170 Platz). Mindestens 175 Breite je Ereignis.
7. Diagramm: {"type":"chart","kind":"column"|"bar"|"pie"|"donut"|"progress","x":0,"y":0,"w":600,"h":380,"data":[{"label":"2023","value":40}],"unit":" %"}
   "progress" zeigt nur den ersten Wert als Ring im Verhältnis zu "max" (Standard 100). Bei "pie"/"donut" zeigt "percent":true Anteile in Prozent.

Erscheinen per Klick: bei Text und Formen "appear":"fade", "up" oder "zoom" (Reihenfolge wie in der Liste), bei Mindmaps "appear":"fade" (Ast für Ast), bei Zeitleisten "reveal":true (Ereignis für Ereignis).
Präsentationsstil (optional; oben neben "title" für alle Ansichten, in einer Ansicht nur für diese): "present":"fly" (Kamera fliegt), "lift" (ganzes Board bleibt stehen, jede Ansicht wird wie eine Karte hochgehoben), "lay" (Ansichten erscheinen groß und werden nacheinander auf das Board gelegt) oder "focus" (Board bleibt stehen, aktuelle Ansicht wird hervorgehoben). Für "lift"/"lay"/"focus" Ansichten nebeneinander statt ineinander anlegen, plus eine Übersicht über alles. Eine einzelne Ansicht kann mit "present" einen eigenen Stil bekommen. "board":true (oben oder in einer Ansicht) zeigt bei "fly"/"lift"/"lay" nach der Ansicht kurz das ganze Board, dann kommt die nächste Ansicht von selbst.
Farben: Pastelltöne wie #ffd666, #7cc4ff, #ff8a7a, #8fe3b0, #c9a7ff; Schrift #1b1c20. Hintergrund z. B. #ffffff, #f3ecdd oder #d8e7f6. Schriftgrößen: Titel 60–90, Text 24–36.

Thema und Wünsche: 
```

## Hinweise zum Format

- Unbekannte Felder werden ignoriert, fehlende Werte bekommen sinnvolle Standards. Auch deutsche Typnamen (`ansicht`, `rechteck`, `kreis`, `zeitleiste` …) werden verstanden.
- `id` braucht ein Element nur, wenn eine Linie (`from`/`to`) oder der Pfad (`path`) darauf verweist. Die IDs werden beim Einfügen neu vergeben.
- Fehlt `path`, fliegt die Kamera die Ansichten in der Reihenfolge der Liste an.
- Farben als `#rrggbb` oder `#rgb`. Schwarz, Grau und Weiß passen sich automatisch dem Hintergrund an.
- Kleine Fehler wie ein überzähliges Komma am Ende repariert Zoomflug beim Einfügen.

## English

The same instructions in English (copied by the button when the interface is set to English):

```text
Create a presentation for “Zoomflug” (zoom presentations like Prezi: one large canvas, the camera flies from view to view).
Reply with JSON only, in a code block, without explanation.

Structure:
{"title":"…","bg":"#ffffff","elements":[…],"path":["v1","v2","v1"]}

Coordinates in pixels, x to the right, y downwards. Lay things out generously; elements must not overlap (except text on shapes).

Elements (always "type"; "id" only if something refers to it):
1. View (camera frame): {"type":"view","id":"v1","x":0,"y":0,"w":1600,"format":"16:9"}
   Height follows from the format (16:9: w × 0.5625; 4:3: w × 0.75). Everything a view should show must lie completely inside it. Typical: one large overview around everything, with smaller detail views inside. "path" sets the order (overview first and last). Optional "style":"line" or "fill" with "color" for a visible frame.
2. Text: {"type":"text","x":100,"y":80,"w":1400,"text":"Title","size":72,"bold":true,"align":"center"}
3. Shape: {"type":"rect"|"ellipse"|"triangle"|"arrow","x":0,"y":0,"w":300,"h":160,"fill":"#ffd666","text":"Label","size":28}
4. Line or arrow between shapes: {"type":"line","from":"idA","to":"idB","arrow":"end"} – or free with "x1","y1","x2","y2". With "points":[{"x":…,"y":…}] the arrow curves through these points.
5. Mind map, laid out automatically: {"type":"mindmap","x":800,"y":450,"text":"Topic","children":[{"text":"Branch","children":[{"text":"Point"}]}]}
   x/y is the centre. Space needed: about 1700 wide for three levels, height about 95 per point of the lowest level per side.
6. Timeline, laid out automatically: {"type":"timeline","x":100,"y":450,"w":1400,"events":[{"date":"1914","text":"Event"}]}
   x/y is the start of the axis; cards alternate above and below (about 170 each). At least 175 width per event.
7. Chart: {"type":"chart","kind":"column"|"bar"|"pie"|"donut"|"progress","x":0,"y":0,"w":600,"h":380,"data":[{"label":"2023","value":40}],"unit":" %"}
   "progress" shows only the first value as a ring relative to "max" (default 100). For "pie"/"donut", "percent":true shows shares in percent.

Appear on click: for text and shapes "appear":"fade", "up" or "zoom" (order as in the list), for mind maps "appear":"fade" (branch by branch), for timelines "reveal":true (event by event).
Presentation style (optional; next to "title" for all views, inside a view for that view only): "present":"fly" (camera flies), "lift" (whole board stays, each view is lifted like a card), "lay" (views appear large and are laid onto the board one by one) or "focus" (board stays, current view is highlighted). For "lift"/"lay"/"focus" place views side by side rather than nested, plus one overview around everything. A single view can get its own style with "present". "board":true (at the top or in a view) briefly shows the whole board after the view with "fly"/"lift"/"lay", then the next view comes by itself.
Colours: pastels such as #ffd666, #7cc4ff, #ff8a7a, #8fe3b0, #c9a7ff; text #1b1c20. Background e.g. #ffffff, #f3ecdd or #d8e7f6. Font sizes: titles 60–90, text 24–36.

Topic and wishes: 
```
