---
layout: post
title: Wie führe ich einen Induktionsbeweis?
slug: wie-fuhre-ich-einen-induktionsbeweis
lang: de
author: Martin Thoma
date: 2011-11-01 01:29:35.000000000 +01:00
category: German posts
tags: Mathematics, Lecture Notes, Mathematical Induction, University, Proof
featured_image: 2011/10/eulers-formula.png
---
Der Induktionsbeweis eignet sich häufig, wenn es um Aussagen über die Natürlichen Zahlen $\mathbb{N}$ geht, allerdings kann er auch für die ganzen Zahlen $\mathbb{Z}$ verwendet werden.

<figure class="ai-generated">
    <a href="../images/2011/11/induktionsbeweis-dominosteine.jpg"><img src="../images/2011/11/induktionsbeweis-dominosteine.jpg" alt="Eine Reihe Dominosteine, der erste fällt um und reißt die folgenden mit" width="1376" height="768"></a>
    <figcaption>Induktion wie bei Dominosteinen: Fällt der erste und reißt jeder den nächsten mit, fallen alle.</figcaption>
</figure>

<h2>Prinzip</h2>
Der Gedanke hinter dem Induktionsbeweis ist, dass man sehr leicht für ein einzelnes Element zeigen kann, dass eine Aussage gilt. Diese Aussage ist die Behauptung. Dann zeigt man allgemein, wenn die Aussage für eine Zahl gilt muss sie auch für die nächste Zahl gelten.

Wenn man also für n = 1 zeigt dass die Aussage A(n) korrekt ist, dann gilt sie für alle positiven Zahlen.

<h2>Aufbau</h2>
<ul>
  <li><strong>Induktionsanfang</strong> (I.A.):
Zeige, dass die Aussage für ein bestimmtes $n_0$ (also z.B. $n_0 = 0$) gilt. Dafür muss man einfach nur einsetzen.</li>
  <li><strong>Induktionsvoraussetzung</strong> (I.V.):
"Sei $n \in \mathbb{N}$ beliebig, aber fest und es gelte: <Aussage>"</li>
  <li><strong>Induktionsschluss</strong> (I.S.):
Ausgehend von I.V. ist zu zeigen, dass die Aussage für $n_0 + 1$ gilt.</li>
</ul>

<h2>Beispiele</h2>
<h3>Identitäten</h3>
Es gibt viele Identitäten, die sich gut mit einem Induktionsbeweis zeigen lassen:
Bei den folgenden Identitäten sei $n \in \mathbb{N}$.

<h4>Gaußsche Summenformel</h4>
<strong>Behauptung</strong>: $\sum_{k=1}^n k = \frac{1}{2} \cdot n \cdot (n+1)$<br/>
<strong>Beweis</strong>: durch vollständige Induktion<br/>
<strong>I.A.</strong>: Sei n = 1. Dann: $\sum_{k=1}^1 k = 1 = \frac{1}{2} \cdot 1 \cdot (1+1)$<br/>
<strong>I.V.</strong>: Sei $n \in \mathbb{N}$ beliebig, aber fest und es gelte:
$\sum_{k=1}^n k = \frac{1}{2} \cdot n \cdot (n+1)$<br/>
<strong>I.S.</strong>:
$\sum_{k=1}^{n+1} k = \sum_{k=1}^{n} k + (n+1) \stackrel{I.V.}{=} \frac{1}{2} \cdot n \cdot (n+1) + (n+1) =$
$= \frac{1}{2} \cdot (n^2 + n) + (n+1) = \frac{1}{2} \cdot (n^2 + 3n + 2) = \frac{1}{2} \cdot (n+1)(n+2) \blacksquare$

<h4>Weitere</h4>

<ol type="i" style="list-style-type:lower-roman">
  <li>$\sum_{k=1}^n k^3 = \frac{1}{4}n^2 (n+1)^2$</li>
  <li>Fibonacci: $f(m+n) = f(n+1) \cdot f(m) + f(n) \cdot f(m-1)$</li>
</ol>

<h3>Binomischer Satz</h3>
Das folgende habe ich als Mitschrift der Vorlesung "Analysis I" am KIT gemacht:

<div style="background-color:#FFFF66;border:2px solid #FF0000;padding:5px;">
Seien $a, b \in \mathbb{R}.$ Dann gilt für alle $n \in \mathbb{N}$:
$(a+b)^{n+1} = (a+b)(a+b)^n = (a+b) \underbrace{\sum_{k=0}^{n} \binom{n}{k} a^{n-k} b^k}_\text{Binomischer Lehrsatz}$
</div>


<strong>I.A.</strong>: $n=1: \sum_{k=0}^{1}\binom{1}{k} a^{1-k} b^k = (a+b)^n$

<strong>I.V.</strong>: Sei $n \in \mathbb{N}$ und es gelte $(a+b)^{n+1} = (a+b)(a+b)^n = (a+b) \sum_{k=0}^{n} \binom{n}{k} a^{n-k} b^k$

<strong>I.S.</strong>:

\begin{align}
(a+b)^{k+1} &= (a+b)(a+b)^n \\
&= (a+b) \sum_{k=0}^{n} \binom{n}{k} a^{n-k} b^k \\
&= \sum_{k=0}^{n} \binom{n}{k} a^{n+1-k} b^k + \sum_{k=0}^n \binom{n}{k} a^{n-k} b^{k+1} \\
&= \underbrace{\binom{n}{0}}_{\binom{n+1}{0}} a^{n+1} + \sum_{k=1}^n \binom{n}{k} a^{n+1-k} b^k + \underbrace{\sum_{k=0}^{n-1} \binom{n}{k} a^{n-k} b^{k+1}}_\text{Vorbemerkung} + \binom{n}{n} b^{n+1} \\
&= \binom{n+1}{0} a^{n+1} + \sum_{k=1}^{n} [\binom{n}{k} + \binom{n}{k-1}] a^{n+1} b^k + \binom{n+1}{n+1} b^{n+1} \\
&= \sum_{k=0}^{n+1} \binom{n+1}{k} a^{n+1-k} b^k
\end{align}

<h3>Rekursive Folgen</h3>
Der Grenzwert rekursiv definierter Folgen lässt sich häufig sehr schön mit mehreren Induktionsbeweisen beweisen.

<ol>
  <li>Finde für dich heraus: Ist die Folge monoton steigend oder fallend? ist 0 oder 1 eine untere / obere Schranke? gibt es andere untere oder obere Schranken?</li>
  <li>Beweise, dass du eine obere / untere Schranke gefunden hast</li>
  <li>Beweise, dass die Folge monoton steigt / fällt</li>
  <li>Mache den Ansatz: Sei $a$ der Grenzwert der Folge $(a_n)_{n \in \mathbb{N}}$ mit $a_n = f(a_{n-1})$. Dann gilt: $a = f(a)$. Löse dann nach $a$ auf.</li>
</ol>

Eine Folge in der das wunderbar klappt ist folgende:

Sei $(a_n)_{n \in \mathbb{N}}$ eine Folge und definiert durch:
$a_0 = 2,~~~~~ a_n = \sqrt[3]{a_n^2+a_n-1}$.

<h2>Strukturelle Induktion</h2>
Bei der vollständigen Induktion iteriert man über eine natürliche Zahl und gelangt so, ab einer festen natürlichen Zahl $n_0$ zu jeder beliebigen größeren natürlichen Zahl.

Die strukturelle Induktion nutzt allerdings nicht direkt Zahlen, sondern strukturen. Man hat eine sog. "Atomare Struktur" bzw. "Atomares Element", also in einem gewissen Sinn das oder die kleinsten Teilchen, gegeben. Diese Teilchen erfüllen die Aussage. Nun zeigt man, dass aus den Atomaren Elementen alle Strukturen gebildet werden können, über die in der Behauptung die Aussage getroffen wird und dass die Aussage bei jeder neuen Struktur richtig ist.

Insbesondere bietet sich die strukturelle Induktion bei komplexen Graphen, aussagelogischen Formeln und Wörtern an.

<h3>Beispiele</h3>
<h4>Voller, vollständiger Binärbaum</h4>
Sei G(V, E) ein Binärbaum.

G ist ein voller Binärbaum $: \Leftrightarrow$ alle inneren Knoten von G haben den Verzweigungsgrad 2
G ist ein voller, vollständiger Binärbaum $: \Leftrightarrow$ G ist ein voller Binärbaum und alle Blätter haben die gleiche Höhe

<strong>Behauptung</strong> ${\cal B} (n)$: Jeder volle, vollständige Binärbaum der Höhe $n, n \in \mathbb{N}$ hat $2^{n-1} - 1$ innere Knoten.<br/>
<strong>Beweis</strong>: durch strukturelle Induktion<br/>
<strong>I.A.</strong>: zeige ${\cal B} (1)$.<br/>
Ein voller, vollständiger Binärbaum der Höhe n = 1 besteht nur aus einem Knoten. Er hat also $0 = 2^{n-1} - 1 = 2^{1-1} - 1 = 2^0 - 1 = 1 - 1 = 0$ innere Knoten.
<strong>I.V.</strong>: Für beliebige, aber feste volle, vollständige Binärbäume G der Höhe n gilt:
G hat $2^{n-1} - 1$ innere Knoten.<br/>
<strong>I.S.</strong>: zeige ${\cal B} (n+1)$<br/>
Für jeden vollen, vollständigen Binärbaum der Höhe $n+1$ gibt es einen Teilgraphen T, der ein voller, vollständiger Binärbaum der Höhe n ist. $\stackrel{I.V.}{\Rightarrow}$ T hat $2^{n-1} - 1$ innere Knoten. Das sind auch innere Knoten von G. Da die Höhe von G um eins höher ist als die von T und sowohl G als auch T volle, vollständige Binärbäume sind, kommen zu jedem der $2^{n-1}$ Blätter aus T noch 2 Blätter. Dadurch hat G genau $2^{n-1}$ innere Knoten mehr als T $\Rightarrow$ G hat $2^{n-1}-1+2^{n-1} = 2^n - 1$ innere Knoten $\blacksquare$

<h4>Aussagenlogische Ausdrücke</h4>
Die Idee habe ich aus dem <a href="http://www.matheboard.de/archive/470377/thread.html">Matheboard</a> von "MoeMoeson". Bei diesem Beweis bin ich mir aber nicht sicher, ob es tatsächlich strukturelle Induktion ist :-/

Definition: Aussagenlogischer Ausdruck
<ol type="i" style="list-style-type: lower-roman;">
  <li>Jede Variable $p_i, i \in \mathbb{N}$ ist ein aussagenlogischer Ausdruck über V.</li>
  <li>Sind A und B aussagenlogische Ausdrücke über V, so sind auch $\neg A, A \land B, A \lor B, A \Rightarrow B, A \Leftrightarrow B, (A)$.</li>
  <li>Ein Wort über V ist nur dann ein aussagenlogischer Ausdruck über V, falls dies aufgrund endlich oftmaliger Anwendung von (i) und (ii) der Fall ist.</li>
</ol>

<strong>Behauptung</strong> Jeder aussagenlogischer Ausdruck endet entweder auf eine Variable oder auf eine schließende Klammer.<br/>
<strong>Beweis</strong>: durch strukturelle Induktion<br/>
<strong>I.A.</strong>: Jeder aussagenlogischer Ausdruck aus (i) endet auf eine Variable.<br/>
<strong>I.V.</strong>: Für beliebige, aber feste aussagenlogische Ausdrücke A gilt:
A endet auf eine Variable oder eine schließende Klammer.<br/>
<strong>I.S.</strong>: Ein aussagenlogischer Ausdruck kann nur durch endlich häufige Anwendung von (i) und (ii) erzeugt werden (vgl. (iii)). (i) erfüllt die Bedingung laut I.V., (ii) auch. $\blacksquare$

<strong>Behauptung</strong> Für jeden aussagenlogischen Ausdruck A gibt es einen äquivalenten aussagenlogischen Ausdruck B, der nur $\neg$ und $\land$ als Operatoren verwendet.<br/>
<strong>Beweis</strong>: durch strukturelle Induktion<br/>
<strong>I.A.</strong>:
Seien $p_1, p_2$ aussagenlogische Variablen. Dann gilt:
$p_1 \lor p_2 = \neg (\neg p_1 \land \neg p_2)$
$p_1 \Leftrightarrow p_2 = \neg (p_1 \land \neg p_2) \land \neg (\neg p_1 \land p_2)$
$p_1 \Rightarrow p_2 = p_1 \land \neg p_2$
Für alle weiteren Ausdrücke aus (i) und (ii) gilt die Behauptung offensichtlich.

<strong>I.V.</strong>: Für beliebige, aber feste aussagenlogische Ausdrücke A gilt:
Es gibt einen äquivalenten aussagenlogischen Ausdruck B, der nur $\neg$ und $\land$ als Operatoren verwendet.<br/>
<strong>I.S.</strong>: Ein aussagenlogischer Ausdruck kann nur durch endlich häufige Anwendung von (i) und (ii) erzeugt werden (vgl. (iii)). (i) und (ii) erfüllen die Bedingung laut I.V.. $\blacksquare$<br/>

<h2>Unendlich - Wann Induktion nicht funktioniert</h2>
Mit Induktion kann man Aussagen für beliebig große/kleine ganze Zahlen treffen. Allerdings eben nur für ganze Zahlen. Unendlich ist keine ganze Zahl. Also kann man auch keine Aussagen für "unendliche Aussagen" treffen.

Hier ein Beispiel:

Sei A eine Menge.
A heißt offen $:\Leftrightarrow \forall_{x \in A} : \exists_{\delta = \delta(x) > 0} : U_\delta(x) \subseteq A$
Es gilt: U und V  sind offene Mengen $\Rightarrow U \cap V$ ist offen.*

Nun könnte man den Trugschluss machen, dass der Schnitt unendlich vieler offener Mengen auch offen ist. Der <strong>falsche Induktionsbeweis</strong> würde in etwa so aussehen:

<strong>Voraussetzungen:</strong> Seien $M_i, i \in \mathbb{N}_0$ offene Mengen. Sei M eine Menge und definiert durch $M := \displaystyle \bigcap_{i=0}^\infty M_i$.<br/>
<strong>Behauptung</strong>: M ist offen.<br/>
<strong>Beweis</strong>: durch vollständige Induktion<br/>
<strong>I.A.</strong>: Sei n = 1. Dann: $\cap_{i=0}^1 M_i = M_0 \cap M_1$ ist laut * offen.<br/>
<strong>I.V.</strong>: Sei $n \in \mathbb{N}$ beliebig, aber fest und es gelte:
$\displaystyle \bigcap_{i=0}^n M_i$ ist offen.<br/>
<strong>I.S.</strong>:
$\displaystyle \bigcap_{i=0}^{n+1} M_i = \bigcap_{i=0}^{n} M_i \cap M_{n+1}$. Nun gilt:
$\displaystyle \bigcap_{i=0}^{n} M_i$ ist per I.V. offen.
$M_{n+1}$ ist per Vorraussetzung offen.
Der Schnitt von beiden ist wegen * offen. Da n beliebig groß werden kann, ist auch M offen $\blacksquare$

Allerdings gilt:
$\displaystyle \bigcap_{n=1}^\infty \left (1 - \frac{1}{n}, 2+\frac{1}{n} \right) = [1, 2]$, also ein Gegenbeispiel.

Der "Beweis" ist also offensichtlich falsch. Wo ist aber der Fehler?
Man hat gezeigt, dass beliebig viele Schnitte von offenen Mengen wieder offen sind. Die Behauptung sagt aber, dass unendlich viele Schnitte offener Mengen wieder offen sind. Es gibt also einen unterschied zwischen "beliebig viel" und "unendlich".

<h2>Weitere Übungen</h2>
<ul>
    <li>KIT, GBI: <a href="https://web.archive.org/web/20111110074415/http://gbi.ira.uka.de/archiv/2008/blatt-uebung2-aufgaben.pdf">Zusatzblatt 2</a>, Übungsaufgabe 16 - <a href="https://web.archive.org/web/20111110074415/http://gbi.ira.uka.de/archiv/2008/blatt-uebung2-aufgaben.pdf">Lösungen</a></li>
    <li>KIT, GBI: <a href="https://web.archive.org/web/20111110073813/http://gbi.ira.uka.de/archiv/2008/blatt-uebung3-aufgaben.pdf">Zusatzblatt 3</a>, Übungsaufgabe 26 d) und 38 d) - <a href="https://web.archive.org/web/20111110074422/http://gbi.ira.uka.de/archiv/2008/blatt-uebung3-loesungen.pdf">Lösungen</a></li>
    <li>Otto Forster: Übungsbuch zur Analysis I, 5. Auflage, S. 3 - 6. ISBN 978-3-8348-1252-0.</li>
</ul>

<h2>Quellen</h2>
<ul>
  <li>Otto Forster: Analysis I, 10. Auflage, S. 1 - 11. ISBN 978-3-8348-1251-3. (Sehr zu empfehlen!)</li>
  <li><a href="https://web.archive.org/web/20111111200608/http://gbi.ira.uka.de/uebungen/uebung-2.pdf">Folien zur GBI-Übung</a> am KIT</li>
  <li><a href="https://web.archive.org/web/20120127123329/http://gbi.ira.uka.de/vorlesungen/VL11.01.2012.pdf">Vorlesung vom 11.01.2012</a></li>
  <li><a href="http://mitschriebwiki.nomeata.de/WS07/Ana1.html">Analysis I Skript</a> (inoffiziell)</li>
</ul>
