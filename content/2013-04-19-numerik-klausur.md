---
layout: post
title: Numerik-Klausur
slug: numerik-klausur
lang: de
author: Martin Thoma
date: 2013-04-19 20:05:19.000000000 +02:00
category: German posts
tags: Klausur, University, KIT, Mathematics
featured_image: 2012/02/klausur-test-thumbnail.jpg
---
<figure class="ai-generated">
    <a href="../images/2013/04/numerik-klausur.jpg"><img src="../images/2013/04/numerik-klausur.jpg" alt="Große Matrix, die durch Gaußsches Eliminationsverfahren in Dreiecksform gebracht wird, daneben Taschenrechner und Bleistift" width="1376" height="768"></a>
    <figcaption>Numerik: Gaußsches Eliminationsverfahren.</figcaption>
</figure>

<div class="info">Dieser Artikel beschäftigt sich mit der Vorlesung &bdquo;Numerische Mathematik für die Fachrichtungen Informatik und Ingenieurwesen&ldquo; des Moduls &bdquo;Praktische Mathematik&ldquo; am KIT. Er dient als Prüfungsvorbereitung. Ich habe die Vorlesungen bei Herrn Dr. Weiß im Sommersemester 2013 gehört.</div>

<h2>Behandelter Stoff</h2>
<strong>Vorlesung</strong>:
<table>
<tr>
<td>17.04.2013</td>
<td><a href="http://www.math.kit.edu/ianm3/lehre/numainfing2013s/media/kapitel1.pdf">Kapitel 1.1</a></td>
<td>Wiederholung LGS, <a href="../solving-linear-equations-with-gaussian-elimination/" title="Solving linear equations with Gaussian elimination">Gauß'sches Eliminationsverfahren</a>, <a href="https://www.youtube.com/watch?v=MTKkiSCBo74">LR-Zerlegung</a>, Frobeniusmatrix</td>
</tr>
<tr>
<td>24.04.2013</td>
<td>&nbsp;</td>
<td>&nbsp;</td>
</tr>
<tr>
<td>01.05.2013</td>
<td>&nbsp;</td>
<td>&nbsp;</td>
</tr>
<tr>
<td>08.05.2013</td>
<td>&nbsp;</td>
<td>&nbsp;</td>
</tr>
<tr>
<td>15.05.2013</td>
<td><a href="http://www.math.kit.edu/ianm3/lehre/numainfing2013s/media/kapitel1.pdf#page=19">Kapitel 1.4</a></td>
<td>Vorwärts- und Rückwärtsanalyse</td>
</tr>
<tr>
<td>22.05.2013</td>
<td><a href="http://www.math.kit.edu/ianm3/lehre/numainfing2013s/media/kapitel1.pdf#page=29">Kapitel 1.7</a></td>
<td>Lineare Ausgleichsprobleme; QR-Zerlegung</td>
</tr>
<tr>
<td>29.05.2013</td>
<td><a href="http://www.math.kit.edu/ianm3/lehre/numainfing2013s/media/kapitel1.pdf#page=29">Kapitel 1.7</a>-2.1</td>
<td>Fixpunktiteration</td>
</tr>
<tr>
<td>05.06.2013</td>
<td><a href="http://www.math.kit.edu/ianm3/lehre/numainfing2013s/media/kapitel2.pdf#page=4">Kapitel 2</a></td>
<td>Banachscher Fixpunktsatz; Newton-Verfahren; Vereinfachtes Newton-Verfahren</td>
</tr>
<tr>
<td>12.06.2013</td>
<td><a href="http://www.math.kit.edu/ianm3/lehre/numainfing2013s/media/kapitel3a.pdf">Kapitel 3</a> - 3.1.2</td>
<td>Interpolation von Funktionen mittels Polynomen (&rarr; <a href="../polynomial-interpolation/" title="Polynomial interpolation">Artikel</a>); Monomdarstellung; Lagrange-Polynome; Newton-Polynome; Dividierende Differenzen</td>
</tr>
<tr>
<td>26.06.2013</td>
<td><a href="http://www.math.kit.edu/ianm3/lehre/numainfing2013s/media/kapitel3.pdf#page=15">Kapitel 3.2</a> - S. 54, unten</td>
<td><a href="../spline-interpolation/" title="Spline interpolation">Kubische Spline-Interpolation</a> &rarr; <a href="../html5/polynom-interpolation.htm">Visualisierung</a></td>
</tr>
</table>

<h3>Skript</h3>
Kapitel 1:
<ul>
  <li>Wann ist ein LGS eindeutig lösbar? Wann gibt es unendlich viele Lösungen?</li>
  <li>Gaußsches Eliminationsverfahren</li>
  <li>Was versteht man unter <a href="../solving-equations-of-unipotent-lower-triangular-matrices/">Vorwärts</a> / <a href="../solving-equations-of-upper-triangular-matrices/">Rückwärtssubstitution</a>?</li>
  <li>Beim Gauß'schen Eliminationsverfahren mit Spaltenpivotwahl tauscht man eine Zeile nach oben. Ist es die Zeile mit dem betragsmäßig größten oder mit dem kleinsten Element? Warum?</li>
  <li>Was ist eine Permutationsmatrix? Was eine Frobeniusmatrix?</li>
  <li>LR-Zerlegung</li>
  <li>Was ist eine unipotente Dreiecksmatrix? Was ist eine obere Dreiecksmatrix, was eine untere?</li>
  <li>Was ist Stellenauslöschung? Nenne ein Beispiel!</li>
</ul>

<h3>Übungsblätter</h3>
Die Aufgabenblätter stehen <a href="http://www.math.kit.edu/ianm3/lehre/numainfing2013s/seite/uebnuminfing#%C3%9Cbungsbl%C3%A4tter">hier</a>.

<table>
<tr>
  <th>#</th>
  <th>Stoff</th>
</tr>
<tr>
  <td>1</td>
  <td>LR-Zerlegung, Normen</td>
</tr>
<tr>
  <td>2</td>
  <td>Konditionszahl einer Matrix, Stellenauslöschung, relativer Fehler</td>
</tr>
<tr>
  <td>3</td>
  <td>-</td>
</tr>
<tr>
  <td>4</td>
  <td>LR-Zerlegung, Gauß-Elimination mit Spaltenpivotwahl</td>
</tr>
<tr>
  <td>5</td>
  <td><a href="../wie-berechnet-man-die-cholesky-zerlegung/">Cholesky-Zerlegung</a></td>
</tr>
<tr>
  <td>6</td>
  <td>Nichtlineare Gleichungssysteme, Newton-Verfahren</td>
</tr>
<tr>
  <td>7</td>
  <td>Fixpunktiteration, Polynomauswertung, Interpolation</td>
</tr>
<tr>
  <td>8</td>
  <td>Tschebyscheff-Polynom, Interpolation</td>
</tr>
<tr>
  <td>9</td>
  <td>Splines</td>
</tr>
<tr>
  <td>10</td>
  <td>Bernstein-Polynom, Bézier-Kurven</td>
</tr>
<tr>
  <td>11</td>
  <td>Quadraturformeln</td>
</tr>
</table>

<h2>Material</h2>
<ul>
  <li><a href="http://www.math.kit.edu/ianm3/lehre/numainfing2013s/de">Vorlesungswebsite</a></li>
  <li><a href="../anki/Numerik.apkg">Mein Anki-Deck</a> (nur 12 Karten)</li>
  <li><a href="../polynomial-interpolation/">Polynom- und Spline-Interpolation</a>: Ein interaktives Beispiel</li>
  <li><a href="https://github.com/schickling/algorithms">github.com/schickling/algorithms</a>: Viele Implementierungen</li>
  <li>Pseudocode
    <ul>
      <li><a href="https://github.com/MartinThoma/LaTeX-examples/tree/master/source-code/Pseudocode/Cholesky-Zerlegung">Cholesky-Zerlegung</a>, siehe <a href="../wie-berechnet-man-die-cholesky-zerlegung/">Artikel</a></li>
    </ul>
  </li>
  <li>StackExchange:
    <ul>
      <li><a href="http://math.stackexchange.com/q/430141/6876">How do the different ancillary conditions for splines differ?</a></li>
    </ul>
  </li>
</ul>

<h2>Aufbau der Klausur</h2>
<ul>
  <li>Aufgabe 1: LR-Zerlegung oder Cholesky-Zerlegung; Gauß-Elimination mit Spaltenpivotwahl; Lösen eines LGS</li>
  <li>Aufgabe 2: Nicht-lineare Gleichungssysteme, Fixpunktiteration, Newton-Verfahren</li>
  <li>Aufgabe 3:
    <ul>
      <li>a) Polynominterpolation mit Lagrange-Polynomen</li>
      <li>b) Newton-Darstellung des Polynoms bestimmen</li>
    </ul>
  </li>
  <li>Aufgabe 4: Quadraturformel herleiten und Integral näherungsweise berechnen</li>
  <li>Aufgabe 5: Ordnungsbedingungen, Sätze 27 - 31</li>
</ul>

<h2>Übungsbetrieb</h2>
<ul>
<li>Wo sind die Übungsblätter: <a href="http://www.math.kit.edu/ianm3/lehre/numainfing2013s/seite/uebnuminfing">Link</a></li>
<li>Abgabeform: nur handschriftlich</li>
<li>Abgabe: Mittwochs, in der Vorlesung</li>
<li>Rücknahme: Freitags, in der Übung</li>
<li>Turnus: wöchentlich</li>
<li>Übungsschein verpflichtend: Ja</li>
<li>Bonus durch Übungsschein: Nein</li>
</ul>

<h2>Termine und Klausurablauf</h2>
<strong>Datum</strong>: Dienstag, den 24. September 2013 von 11:00 bis 13:00 Uhr<br/>
<strong>Ort</strong>: steht seit dem 11.09.2013 fest:
Klausureinteilung entsprechend dem Anfangsbuchstaben des Nachnamens:
<table>
  <tr>
    <td>Benz-Hörsaal (10.21)</td><td>A-C</td>
  </tr>
  <tr>
    <td>Daimler-Hörsaal (10.21)</td><td>D-G und <strong>I</strong></td>
  </tr>
  <tr>
    <td>Neue Chem. (30.46)</td><td>J-L</td>
  </tr>
  <tr>
    <td>Gerthsen-Hörsaal (30.21)</td><td><strong>H</strong> und M-R</td>
  </tr>
  <tr>
    <td>HS. a. F. (50.35)</td><td>S-Z</td>
  </tr>
</table>

<strong>Punkte</strong>: ?<br/>
<strong>Bestehensgrenze</strong>: ?<br/>
<strong>Übungsschein</strong>: Verpflichtend (ist inzwischen auch eingetragen)<br/>
<strong>Bonuspunkte</strong>: Gibt es nicht<br/>
<strong>Einsicht</strong>: Termin noch nicht bekannt (Stand: 22.09.2013)<br/>

<h2>Nicht vergessen</h2>
<ul>
  <li>Studentenausweis</li>
  <li>Kugelschreiber</li>
</ul>

<h2>Ergebnisse</h2>
Sind noch nicht draußen (Stand: 22.09.2013)
