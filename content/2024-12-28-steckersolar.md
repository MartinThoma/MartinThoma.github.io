---
layout: post
title: Steckersolargeräte (Balkonkraftwerke)
slug: steckersolar
lang: de
author: Martin Thoma
date: 2024-12-28 20:00
category: German posts
tags: House, Money
featured_image: logos/house.png
---
Seit diesem Jahr bin ich stolzer Besitzer eines Steckersolargerätes 🎉🥳
Seit diesem Jahr ist die Anmeldung auch vereinfacht und ein Schuko-Stecker
ist genug.

Es besteht aus:

* **Micro-Wechselrichter mit WiFi DTU**: [Hoymiles HMS-800W-2T](https://www.hoymiles.com/wp-content/uploads/2022/06/User-manual_HMS-6007008009001000-2T_EU_DE_V202302.pdf).
  Die DTU (Data Transmission Unit) dient als Kommunikationsschnittstelle
  zwischen den Wechselrichtern und einer zentralen Überwachungs- oder
  Managementplattform.
* **Module**: 2x 500 Wp (Watt-peak)
* **Montageset**: Entweder zur Aufständerung oder zur Montage an der
  Balkonbrüstung.

Interessant ist hier, dass ich 1 kWp habe, aber der Micro-Wechselrichter maximal
800 W liefert. Das ist bewusst so gewählt, weil die Panels in der Regel nicht
die volle Leistung bringen.

Ich habe es über [epp-solar.de](https://epp-solar.de/product/) gekauft
(sonst habe ich mit denen nichts zu tun).

## Anmeldung

Ich habe es im [Marktstammdatenregister](https://www.marktstammdatenregister.de/MaStR/)
angemeldet. Ein paar Monate später hat der Netzbetreiber sich gemeldet, wollte
ein paar Informationen, und hat dann meinen Ferraris-Zähler gegen einen
digitalen Zähler ausgetauscht.

Seit 2024 muss man das nur noch im Marktstammdatenregister anmelden.

## Ertrag

Ich habe die Anlage seit Juni 2025 in Betrieb. Das Frühjahr war ab März dieses
Jahr allerdings super hell und sonnig, daher gehe ich hier mal recht
optimistisch an die geschätzten Werte für März-Mai ran:

<figure>
    <a href="../images/2024/12/steckersolar-ertrag.png"><img src="../images/2024/12/steckersolar-ertrag.png" alt="Ertrag und Sonnenstunden" width="975" height="512"></a>
    <figcaption>Ertrag und Sonnenstunden</figcaption>
</figure>

* Januar (geschätzt): 21 kWh
* Februar (geschätzt): 26 kWh
* März (geschätzt): 60 kWh
* April (geschätzt): 80 kWh
* Mai (geschätzt): 80 kWh
* Juni 2025: 84,17 kWh
* Juli 2025: 74,52 kWh
* August 2025: 86,64 kWh
* September 2025: 60,85 kWh
* Oktober 2025: 34,61 kWh
* November 2025: 15,79 kWh
* Dezember 2025: 10,27 kWh

Das Diagramm habe ich mit Python erstellt. Die Anzahl der Sonnenstunden findet
man in [Klimatabellen](https://de.climate-data.org/europa/deutschland/bayern/muenchen-6426/).
Konkret variiert das natürlich von Jahr zu Jahr.

```python
# pip install seaborn matplotlib pandas
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

# Daten definieren
monate = [
    "Jan",
    "Feb",
    "Mär",
    "Apr",
    "Mai",
    "Jun",
    "Jul",
    "Aug",
    "Sep",
    "Okt",
    "Nov",
    "Dez",
]
ertraege = [
    21,
    26,
    60,
    80,
    80,
    84.17,
    74.52,
    86.64,
    60.85,
    34.61,
    15.79,
    10.27,
]
sonnenstunden = [
    108.5,
    134.4,
    192.2,
    267,
    310,
    339,
    347.2,
    316.2,
    222,
    167.4,
    117,
    105.4,
]

# Daten in einen DataFrame umwandeln
data = pd.DataFrame(
    {"Monat": monate, "Ertrag (kWh)": ertraege, "Sonnenstunden": sonnenstunden}
)
sns.set_theme(style="whitegrid")
fig, ax1 = plt.subplots(figsize=(10, 6))

# Erste y-Achse: Erträge
sns.barplot(x="Monat", y="Ertrag (kWh)", data=data, ax=ax1)
ax1.set_ylabel("Ertrag (kWh)", fontsize=12)
ax1.set_xlabel("Monate", fontsize=12)
ax1.set_title(
    "Monatliche Erträge und Sonnenstunden der Solaranlage", fontsize=16
)

# Zweite y-Achse: Sonnenstunden
ax2 = ax1.twinx()
sns.lineplot(
    x="Monat",
    y="Sonnenstunden",
    data=data,
    ax=ax2,
    color="orange",
    marker="o",
    label="Sonnenstunden",
)
ax2.set_ylabel("Sonnenstunden", fontsize=12)

# Legende und Layout
ax2.legend(loc="upper left")
plt.tight_layout()
plt.show()
```

Ganz grob würde ich von $0.24 \cdot \text{kWp} \cdot \text{Sonnenstunden}$
bei meinem Standort und meiner Panel-Neigung ausgehen.

In Summe: 630 kWh pro Jahr bei 2626.3 Sonnenstunden mit 1 kWp.

## Wirtschaftlichkeit

* Strompreis (Arbeitspreis): 0,26 €/kWh
* Jahresertrag (geschätzt): 630 kWh, also 163,80 €

Das Gerät kostet inzwischen nur noch [370€](https://web.archive.org/web/20241214204306/https://epp.solar/product/1000w-balkonkraftwerk-mit-hoymiles-hms-800w-2t-upgradefahiger-wifi-wechselrichter-5/),
die Aufständerung vielleicht nochmals 80€. In Summe also 450€. Das hätte man nach
drei Jahren wieder drin (Amortisation).

Geht man von 20 Jahren Lebensdauer aus, hätte man damit 20 · 163,80€ = 3276€ eingenommen (nach Abzug der 450€ Anschaffung also 2826€ Gewinn).


$$
\begin{align}
450\text{€} \cdot p^{20} &= 3276\text{€}\\
\Leftrightarrow p^{20} &= 7.28\\
\Leftrightarrow \log p &= \frac{\log 7.28}{20} \approx 0.0993\\
\Leftrightarrow p &\approx 1.104
\end{align}
$$

Wir hätten das Geld also zu einem Zins von 10,4% anlegen müssen, um denselben
Gewinn zu machen. Allerdings ist das noch konservativ gerechnet. Man könnte das
gesparte Geld ja auch tatsächlich anlegen. Bei 5% pro Jahr wäre man dann nicht
bei 3276€ nach 20 Jahren, sondern bei 5416,20€. Das wäre ein Zinssatz von 13,2%.

Selbst hier sind wir noch konservativ:

* Die Strompreise steigen, was die Anlage profitabler macht
* Die Anlage hält ziemlich sicher mehr als 20 Jahre

## Weiteres

* Akkudoktor:
    * [PVTool Rechner](https://www.akkudoktor.net/pvtool-rechner/)
    * [Mikrowechselrichter-Liste](https://akkudoktor.net/pub/mikrowechselrichter-liste)
* [Wechselrichter: Test und Vergleich 2024](https://gruenes.haus/wechselrichter-test-vergleich/)
* Lidl und Netto besser nicht: [youtube.com/watch?v=2fDy71J2E\_M](https://www.youtube.com/watch?v=2fDy71J2E_M)
* [Anker Solix](https://web.archive.org/web/20230602212314/https://www.anker.com/eu-de/ankerpower/balkonkraftwerk-produkteinfuehrung) klang auch interessant. Einfach nur deshalb, weil Anker eine bekannte Marke ist.
