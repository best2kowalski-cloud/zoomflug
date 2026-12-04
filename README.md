# Zoomflug

Zoom-Präsentationen im Stil von Prezi – kostenlos, quelloffen, offline und ohne Konto.

Statt Folien gibt es eine große Leinwand. Du verteilst Texte, Formen und Bilder darauf, legst Ansichten fest, und beim Präsentieren fliegt die Kamera von Ansicht zu Ansicht.

**Starten:** [best2kowalski-cloud.github.io/zoomflug](https://best2kowalski-cloud.github.io/zoomflug/) – oder `index.html` herunterladen und per Doppelklick im Browser öffnen.

> **English:** Zoomflug is a free, open-source Prezi-style presentation tool that runs offline in your browser. The interface is available in German and English – it follows your browser language, and you can switch under *Language · Sprache* in the right sidebar (with nothing selected). To install it as an app, open the link above in Edge or Chrome and click “Install app” in the address bar. With nothing selected, *✨ Create with AI* copies instructions for ChatGPT or Claude; paste their answer back with Ctrl+V (see [FORMAT.md](FORMAT.md)).

## Als App installieren

1. Zoomflug über GitHub Pages in Edge oder Chrome öffnen.
2. In der Adressleiste auf das Symbol „App installieren“ klicken (Edge: Menü → Apps → Diese Website als App installieren).
3. Zoomflug erscheint im Startmenü und funktioniert danach auch ohne Internet.

## Mit KI erstellen

Rechts auf **✨ Mit KI erstellen** klicken (nichts ausgewählt): Das kopiert eine Anleitung für ChatGPT, Claude & Co. Thema ergänzen, die Antwort kopieren und in Zoomflug mit **Strg+V** einfügen – fertig ist der Entwurf mit Ansichten, Mindmaps, Zeitleisten und Diagrammen. Details und Format: [FORMAT.md](FORMAT.md).

## Funktionen

- **Unendliche Leinwand** mit Zoom (Mausrad) und Verschieben (leere Fläche ziehen oder Leertaste halten)
- **Text, Rechteck, Ellipse, Dreieck, Pfeil, Linie und Bilder** (PNG, JPG, GIF, WebP, SVG) – Bilder auch per Drag & Drop oder Strg+V
- **Verbindungen wie in draw.io:** Linie oder Verbindungspfeil von Form zu Form ziehen; die Verbindung bleibt hängen, wenn du die Formen verschiebst. Pfeilspitzen (Ende, Anfang, beide) und gestrichelte Linien wählbar
- **Drehen:** Formen, Texte und Bilder über den runden Griff über der Auswahl drehen (Umschalt: 15°-Schritte, bei 0°/90°/180°/270° rastet es ein) oder den Winkel eintippen. Verbindungen setzen auch an gedrehten Formen sauber an
- **Pfeile in Kurven:** Auf einer ausgewählten Linie oder Verbindung sitzen helle Punkte. Zieht man daran, entsteht ein Knickpunkt; mit mehreren Knickpunkten läuft der Pfeil weich durch alle hindurch und ändert unterwegs beliebig oft die Richtung, die Spitze folgt der Kurve. Doppelklick entfernt einen Knickpunkt, „Geschwungen“ abwählen macht Ecken statt Kurven. Knickpunkte rasten waagerecht/senkrecht zu ihren Nachbarn ein
- **Mindmaps:** Form auswählen, Tab legt einen Unterpunkt an, Enter den nächsten Punkt – getippt wird sofort. Hauptäste bekommen eigene Farben, Verbindungen sind geschwungen, und beim Verschieben wandert der ganze Ast mit
- **Zeitleisten:** Werkzeug Z wählen, klicken oder eine Breite aufziehen, dann Datum tippen, Enter, Ereignis tippen, Enter – und weiter zum nächsten Ereignis. Ereignisse stehen abwechselnd über und unter der Achse, jedes in eigener Farbe. Tab fügt ein Ereignis dazwischen ein, die späteren rücken nach. Per Knopf: gleichmäßig anordnen, Ereignisse nacheinander per Klick zeigen, eine Ansicht pro Ereignis anlegen
- **Diagramme:** Werkzeug C wählen und aufziehen – Säulen, Balken, Kreis, Ring oder Fortschritt (Ring mit großer Zahl, z. B. 72 von 100). Werte, Beschriftungen und Farben rechts im Panel eintippen, „+ Wert“ fügt eine Zeile hinzu. Eine Tabelle aus Excel (Beschriftung und Wert) lässt sich direkt in ein Beschriftungsfeld einfügen. Wahlweise mit Einheit (%, €, Mio. …), bei Kreis und Ring auch als Prozentanteile
- **Gruppieren wie in PowerPoint:** Mehrere Elemente auswählen, Strg+G. Ein Klick wählt dann die ganze Gruppe, ein zweiter Klick ein einzelnes Element (Doppelklick bearbeitet dessen Text). Strg+Umschalt+G hebt die Gruppierung auf
- **Ausrichten und Verteilen:** Bei mehreren ausgewählten Elementen links, mittig, rechts, oben, mittig oder unten ausrichten und ab drei Elementen mit gleichen Abständen waagerecht oder senkrecht verteilen. Gruppen zählen dabei als ein Block
- **Exportieren als PNG oder PDF:** Knopf „Exportieren“ oben. Eine Ansicht, die Auswahl oder alles als Bild (Bildschirm, Druck A4 oder Poster, wahlweise mit transparentem Hintergrund) oder als PDF – auch alle Ansichten des Pfads als mehrseitiges PDF, eine Seite je Ansicht. Ideal für Infografiken und Handouts
- **Größe ändern wie in PowerPoint:** An einer Kante des Auswahlrahmens ziehen ändert nur Breite oder nur Höhe, an den Eckgriffen beides. Bei Texten ändern die seitlichen Kanten die Zeilenbreite, die Schrift bleibt gleich groß
- **Mehrfachauswahl:** Strg+A wählt alles aus, Umschalt+Klick nimmt einzelne Elemente dazu oder heraus. Die Auswahl lässt sich gemeinsam verschieben (Maus oder Pfeiltasten), löschen und duplizieren – Verbindungen, Mindmaps und Zeitleisten in der Kopie bleiben verbunden
- **Schwebemenü wie in Canva:** Über der Auswahl erscheint eine kleine Leiste mit Füllfarbe, Textfarbe, Schrift kleiner/größer, Fett, den Ebenen-Knöpfen, Duplizieren und Löschen – bei Mindmaps und Zeitleisten auch Unterpunkt bzw. Ereignis. Farben und Schrift wirken auch auf mehrere ausgewählte Elemente. Beim Ziehen und Tippen verschwindet sie
- **Seitenleisten einklappbar:** Links oben blendet ein Knopf die linke Leiste (Pfad und Ebenen) aus, links neben „Öffnen“ einer die rechte – dann gehört die ganze Breite der Leinwand; die Einstellung bleibt gespeichert. Auf dem Handy und kleinen Tablets gleiten beide Leisten als Schubladen über die Leinwand, Antippen der Leinwand schließt sie wieder
- **Handy-Bedienung mit Menüs:** Auf schmalen Bildschirmen stecken die Werkzeuge im Menü **＋ Einfügen** (Kacheln mit Beschriftung), Öffnen/Speichern/Exportieren/Wiederholen im Menü **⋯ Mehr**. Im Schwebemenü fassen **Aa** (größer, kleiner, fett) und **Anordnen** (Ebenen) mehrere Knöpfe zusammen, damit alles in eine Zeile passt
- **Ebenen wie in PowerPoint:** Ganz nach vorne, eine Ebene nach vorne/hinten (springt am nächsten überlappenden Element vorbei), ganz nach hinten – per Knopf oder Strg+↑/↓ (mit Umschalt: ganz). Links im Reiter „Ebenen“ stehen alle Elemente von vorne nach hinten: anklicken wählt aus, Ziehen ändert die Reihenfolge, das Auge blendet ein Element aus (auch in der Präsentation). Auch Ansichten lassen sich so nach vorne holen, damit ihre Beschriftung greifbar bleibt
- **Maße:** Breite, Höhe und Position (in Pixeln bei 100 % Zoom) direkt in der Seitenleiste eintippen, mit Schloss für das Seitenverhältnis; bei Linien Länge und Winkel. Beim Ziehen zeigt eine kleine Anzeige die aktuelle Größe
- **Einrasten & Hilfslinien wie in PowerPoint:** Beim Verschieben, Aufziehen und Größe-Ändern rasten Kanten und Mitten an anderen Formen und Ansichten ein; rote Hilfslinien zeigen die Ausrichtung. Strg beim Ziehen schaltet es kurz ab, der Magnet-Knopf unten links dauerhaft
- **Bearbeiten:** Doppelklick auf einen Text, Farben, Rand, Ecken, Schriftgröße, Fett, Ausrichtung, Schriftart. Randbreite, Ecken und Linienbreite haben neben dem Regler ein Zahlenfeld, damit sich Werte genau eintippen und auf andere Formen übertragen lassen
- **Ruhige Hintergründe mit Auto-Kontrast:** Weiß, Papier, Hellgrau, Pastelltöne und Schwarz. Schwarz, Grau und Weiß bei Schrift, Linien und Rändern passen sich automatisch dem an, was dahinter liegt – auf schwarzem Hintergrund werden sie hell, auf einer gelben Karte bleiben sie dunkel. Bunte Farben bleiben unverändert
- **Rückgängig und Wiederholen** auch per Knopf in der Kopfzeile
- **Ansichten:** Rahmen aufziehen (mit Alt verschoben wandert alles mit, was ganz darin liegt), Reihenfolge im Pfad per Ziehen festlegen (mit der Maus sofort, mit dem Finger nach kurzem Halten, per Tastatur Alt+↑/↓); „Aus dem Pfad nehmen“ steht im Menü hinter dem Symbol rechts, eine Ansicht darf mehrmals vorkommen (z. B. am Ende zurück zur Übersicht). Format 16:9 oder 4:3 wählbar; Ziehen an Ecken oder Kanten ändert nur die Größe, nie das Format – an einer Kante wächst die Ansicht in diese Richtung. Standardmäßig sind sie in der Präsentation unsichtbar; wahlweise zeigen sie eine Rahmenlinie oder eine farbige Fläche
- **Erscheinen per Klick:** einblenden, von unten oder heranzoomen – auch in hochgehobenen Karten
- **Touch-Bedienung** (z. B. Surface, Tablet): zwei Finger zoomen und verschieben, antippen wählt aus, doppelt tippen bearbeitet Text, lange drücken nimmt Elemente zur Auswahl dazu. Das Schwebemenü hat Knöpfe für Mindmap-Unterpunkte und Zeitleisten-Ereignisse (statt Tab/Enter). In der Präsentation tippen = weiter, wischen = vor/zurück
- **Präsentieren** im Vollbild mit flüssiger Kamerafahrt
- **Schwebeleiste für Ansichten:** Ansicht auswählen – über ihr erscheint eine Leiste mit Stil-Dropdown, Format (16:9/4:3), Rahmen (unsichtbar/Linie/Fläche), Hinfliegen, nochmal in den Pfad, Duplizieren und Löschen
- **Passende Farben:** Farben kommen aus Farbfamilien (hell, kräftig, dunkel). Bei der Schriftfarbe stehen die passenden Töne zur Füllung vorne; wechselt die Füllung einer Form, zieht die Schrift mit (z. B. Gelb → dunkles Gelbbraun, Blau → Weiß), solange sie nicht eigens gewählt wurde
- **Bibelstellen-Leiste (B):** eine Achse von 1. Mose bis Offenbarung. Stellen eintippen („jes 9,1“, „Joh 3,16-18“, „1. Kor 13“) – sie werden erkannt, einheitlich geschrieben und an ihren Platz gesetzt (Altes Testament lila, Neues grün). „Verbinden“ zieht einen Bogen mit Brückenwort von der früheren zur späteren Stelle. Bögen sind rund oder eckig – für die ganze Leiste oder einzeln umschaltbar. Die Achse zeigt wahlweise die ganze Bibel maßstabsgetreu oder (Standard) nur die Abschnitte mit Stellen, dazwischen eine Lücke ⋯ – so liegen auch Verse im selben Kapitel deutlich auseinander. Die Abschnitte sind kompakt, unter jeder Lücke steht klein, was sie überspringt. Lücken automatisch (Schieberegler „Lücke ab … Kapiteln“, neue Bücher immer) oder von Hand („Lücke nach dieser Stelle“ bzw. |⋯| in der Schwebeleiste). Zu einer gewählten Stelle schlägt Zoomflug passende Querverweise vor (OpenBible.info, CC BY; Verszählung an Luther angepasst) – ein Klick fügt sie hinzu und verbindet sie. Unter „Bibeltext“ kannst du zu jeder Karte den Vers einfügen (kleiner Punkt auf der Karte) – beim Präsentieren tippst du die Karte an und daneben klappt der Text auf; ein weiterer Tipp schließt ihn. „Verbindungen nacheinander zeigen“ lässt die Bögen per Klick erscheinen
- **Kreise und Quadrate ohne Umschalttaste:** Antippen mit dem Kreis-Werkzeug ergibt einen Kreis; beim Aufziehen oder Vergrößern rastet eine Form ein, sobald sie fast gleich breit wie hoch ist
- **Zwei Bearbeitungsmodi:** oben links auf der Leinwand „Inhalt | Ansichten“. Im Modus *Inhalt* lassen sich Ansichten nicht versehentlich verschieben, im Modus *Ansichten* bleibt der Inhalt unberührt (er wird blass dargestellt, und ein Rahmen lässt sich überall in seiner Fläche greifen). Das Ansicht-Werkzeug, ein Klick auf eine Ansicht im Pfad oder auf ihr Schild wechselt automatisch zu *Ansichten*, ein Inhalts-Werkzeug zu *Inhalt*
- **Präsentationsstile ohne Zoom-Übelkeit:** Standard ist *Fliegen* (die Kamera fliegt). Im Pfad links hat jede Ansicht rechts ein kleines Symbol; ein Klick darauf öffnet ein Menü mit *Hochheben* (das ganze Board bleibt stehen, die Ansicht hebt sich wie eine Karte heraus und wird wieder abgelegt), *Ablegen* (die Ansicht wird groß eingeblendet und danach an ihren Platz gelegt – das Board füllt sich Stück für Stück) und *Fokus* (nichts bewegt sich, der Rest wird blass). Ein Klick legt die Karte ab und holt gleich die nächste. Bei Fliegen, Hochheben und Ablegen zeigt „Danach kurz das Board zeigen“ nach der Ansicht für einen Moment das ganze Board, dann kommt die nächste Ansicht von selbst – ohne zusätzlichen Klick (ein Klick in der Pause springt sofort weiter). „Für alle Ansichten übernehmen“ setzt die Einstellung für den ganzen Pfad. Blaue Symbole zeigen, wo etwas eingestellt ist. Stile lassen sich mischen; Ansichten, die andere Ansichten enthalten (z. B. die Übersicht), zeigen das ganze Board. Jede Ansicht zeigt dabei genau ihren Ausschnitt – wie beim Fliegen. Ragt etwas über den Rand, wird der Rahmen im Editor orange; „Ansicht an Inhalt anpassen“ in der Schwebeleiste vergrößert die Ansicht (samt ganzer Mindmap/Zeitleiste) oder verkleinert sie auf den Inhalt. Ist im System „Bewegung reduzieren“ eingestellt, werden Hochheben und Ablegen zu Fokus
- **Speichern als eine einzige HTML-Datei**, die Editor und Präsentation enthält – zum Weitergeben, Weiterbearbeiten und Vorführen auf jedem Rechner
- **Als App installierbar** (Edge/Chrome: „App installieren“) und offline nutzbar
- **Deutsch und Englisch:** Die Oberfläche richtet sich nach der Browsersprache und lässt sich rechts unter „Sprache · Language“ umschalten (nichts ausgewählt)

## Tastenkürzel

| Taste | Funktion |
|---|---|
| V, T, R, E, D, P, L, K, Z, C, I, A | Auswählen, Text, Rechteck, Ellipse, Dreieck, Pfeil, Linie, Verbindung, Zeitleiste, Diagramm, Bild, Ansicht |
| Umschalt beim Aufziehen einer Form | Symmetrisch: Quadrat, Kreis, gleichmäßiges Dreieck/Pfeil |
| Umschalt beim Zeichnen einer Linie oder Ziehen eines Endpunkts | In 45°-Schritten einrasten |
| Pos1 / Haus-Knopf | Übersicht: alles zeigen |
| Strg beim Ziehen | Einrasten kurz ausschalten |
| Umschalt beim Ziehen an einem Griff | Seitenverhältnis beibehalten (bei Bildern, Texten und Ansichten: freigeben) |
| Doppelklick / Enter (F2 in Mindmaps) | Text bearbeiten |
| Tab | Mindmap: Unterpunkt anlegen · Zeitleiste: Ereignis danach einfügen |
| Enter | Mindmap: nächsten Punkt anlegen · Zeitleiste: vom Datum zum Text, dann nächstes Ereignis (leer lassen und nochmal Enter beendet) |
| Umschalt+Enter | Zeilenumbruch beim Tippen in Mindmaps |
| Alt beim Verschieben | Mindmap: nur diesen Punkt verschieben, ohne seinen Ast · Ansicht: Rahmen samt Inhalt verschieben |
| Entf | Löschen |
| Strg+Z / Strg+Y | Rückgängig / Wiederholen |
| Strg+D | Duplizieren |
| Strg+G / Strg+Umschalt+G | Gruppieren / Gruppierung aufheben |
| Strg+A | Alles auswählen (beim Tippen: den ganzen Text) |
| Strg+↑ / Strg+↓ | Eine Ebene nach vorne / hinten |
| Strg+Umschalt+↑ / Strg+Umschalt+↓ | In den Vordergrund / Hintergrund |
| Umschalt+Klick | Element zur Auswahl hinzufügen oder herausnehmen |
| Strg+C / Strg+V | Kopieren / Einfügen |
| Strg+S / Strg+Umschalt+S | Speichern / Speichern unter |
| Strg+O | Öffnen |
| 0 | Alles zeigen |
| F5 | Präsentieren |
| Leertaste, Pfeiltasten, Klick | In der Präsentation weiter / zurück |
| Esc | Präsentation beenden |

## Geplant

- Drehen von Ansichten (Kamera dreht mit)

## Ideen für Infografiken

- Transparenz: halbdurchsichtige Flächen hinter Text oder über Bildern
- Mehr Textformatierung: kursiv, Aufzählungspunkte, Zeilenabstand
- Weitere Formen: Stern, Sprechblase, Sechseck, Kreisabschnitt
- Gleiche Abstände anzeigen und einrasten (wie PowerPoint)
- Mindmap automatisch anordnen und Ansichten aus der Mindmap erzeugen
- Auswahlrechteck (mehrere Elemente mit der Maus umrahmen)
- Vorlagen
- Desktop-Programm mit Installer (Tauri), auch für Windows on ARM

## Technik

Reines HTML, CSS und JavaScript in einer Datei, ohne Abhängigkeiten und ohne Build-Schritt. `manifest.webmanifest` und `sw.js` machen die Seite installierbar und offline nutzbar.

## Lizenz

[MIT](LICENSE)
