---
layout: post
title: Neuronale Netze - Klausur
slug: neuronale-netze-vorlesung
lang: de
author: Martin Thoma
date: 2015-04-27 21:15
category: German posts
tags: Klausur, Machine Learning, Neural Networks, Reinforcement Learning, University, AI, KIT
featured_image: logos/klausur.png
---
<div class="info">Dieser Artikel beschäftigt sich mit der Vorlesung &bdquo;Neuronale Netze&ldquo; am KIT. Er dient als Prüfungsvorbereitung. Ich habe die Vorlesungen bei <a href="https://web.archive.org/web/20150404000229/http://isl.anthropomatik.kit.edu/english/21_74.php">Herrn Prof. Dr. Alexander Waibel</a> im Sommersemester 2015 gehört.</div>

## Behandelter Stoff

### Vorlesung

<table>
<tr>
    <th>Datum</th>
    <th>Kapitel</th>
    <th>Inhalt</th>
</tr>
<tr>
    <td>15.04.2015</td>
    <td><a href="#intro">Einleitung</a></td>
    <td>-</td>
</tr>
<tr>
    <td>21.04.2015</td>
    <td>LVQ and related Techniques</td>
    <td>k-Means, OLVQ1, kompetitives Lernen, Mode Seeker, PCA</td>
</tr>
<tr>
    <td>22.04.2015</td>
    <td>-</td>
    <td>Übung</td>
</tr>
<tr>
    <td>28.04.2015</td>
    <td>Perceptron</td>
    <td>-</td>
</tr>
<tr>
    <td>12.05.2015</td>
    <td>Auto-Encoder</td>
    <td>Denoising- und Sparse Autoencoder, Bottleneck-Features, <a href="https://de.wikipedia.org/wiki/Kullback-Leibler-Divergenz">Kullback-Leibler-Divergenz</a>; <a href="https://de.wikipedia.org/wiki/Kettenregel#Mathematische_Formulierung">Kettenregel</a></td>
</tr>
<tr>
    <td>13.05.2015</td>
    <td>Deep Learning</td>
    <td>Momentum, Rprop, Newbob, L1/L2-Regularisierung ($|w|$, $w^2$), weight decay</td>
</tr>
<tr>
    <td>19.05.2015</td>
    <td>Übung</td>
    <td>-</td>
</tr>
<tr>
    <td>20.05.2015</td>
    <td>Übung</td>
    <td>-</td>
</tr>
<tr>
    <td>26.05.2015</td>
    <td><abbr title="Self Organizing Map">SOM</abbr></td>
    <td>Hebbian Learning, "<abbr title="Vector Quantization">VQ</abbr>" mit SOM</td>
</tr>
<tr>
    <td>09.06.2015</td>
    <td>Effizientes Lernen</td>
    <td>Paralleles Lernen; Quickprop; Alternative Fehlerfunktion (cross entropy, <abbr title="Classification Figure of Merit">CFM</abbr>);
        weight elimination / regularization</td>
</tr>
<tr>
    <td>15.07.2015</td>
    <td>Summary</td>
    <td>When to use which objective function (cross entropy, MSE); Backpropagation; Weight initialization; Regularization (L2 weight decay, dropout); Time Delay NN; Recurrent Networks; Applications (Speech Recognition, Computer Vision)</td>
</tr>
</table>

### <a name="intro"></a> NN01-Intro.pdf

* Human Brain vs. Computer (Processing/Processors, Accuracy, Speed, Hardware, Design)
* Aufbau eines biologischen Neurons (vgl. [Wikipedia](https://de.wikipedia.org/wiki/Nervenzelle#.C3.9Cberblick_.C3.BCber_den_Aufbau_einer_Nervenzelle))


### NN02-Classification.pdf

<figure>
    <a href="../images/2015/12/perceptron-or.png"><img src="../images/2015/12/perceptron-or.png" alt="Rosenblatt-Perceptron which realizes logical or" width="500" height="326"></a>
    <figcaption>Rosenblatt-Perceptron which realizes logical or</figcaption>
</figure>

* McCulloch-Pitts Neuron (weights, bias, activation function is step function)
* Rosenblatt Perceptron Algorithmus
* [Backpropagation](../gradient-descent-delta-rule-backpropagation/)
* [Curse of Dimensionality](../curse-of-dimensionality/)
* [Parzen Window](https://de.wikipedia.org/wiki/Kerndichtesch%C3%A4tzer)
* Features: Nominal, Ordinal, Intervallskaliert, Verhältnisskaliert

<dl>
  <dt><a href="https://en.wikipedia.org/wiki/Bayes%27_rule"><dfn>Bayes-Rule</dfn></a></dt>
  <dd>Given events $A_1$, $A_2$ and $B$, Bayes' rule states that the conditional odds of $A_1:A_2$ given $B$ are equal to the marginal odds of $A_1:A_2$ multiplied by the Bayes factor or likelihood ratio $\Lambda$:

$$O(A_1:A_2|B) = \Lambda(A_1:A_2|B) \cdot O(A_1:A_2) ,$$

where

$$\Lambda(A_1:A_2|B) = \frac{P(B|A_1)}{P(B|A_2)}.$$</dd>
  <dt><dfn>Parametrischer Klassifizierer</dfn></dt>
  <dd>Ein Klassifizierer heißt <i>parametrisch</i>, wenn er eine Wahrscheinlichkeitsverteilungsannahme macht.</dd>
  <dt><dfn>Naiver Bayes-Klassifikator</dfn></dt>
  <dd>Ein Klassifizierer heißt naiver Bayes-Klassifikator, wenn er den
      Satz von Bayes unter der naiven Annahme der Unabhängigkeit der Features
      benutzt.</dd>
  <dt><dfn>Normalverteilung</dfn></dt>
  <dd>Eine stetige Zufallsvariable $X$ mit der Wahrscheinlichkeitsdichte
      $f\colon\mathbb{R}\to\mathbb{R}$, gegeben durch<br/>
      $f(x) = \frac {1}{\sigma\sqrt{2\pi}} e^{-\frac {1}{2} \left(\frac{x-\mu}{\sigma}\right)^2}$<br/>
      heißt $\mathcal N\left(\mu, \sigma^2\right)$-verteilt, normalverteilt
      mit dem Erwartungswert $\mu$ und Varianz $\sigma^2$.</dd>
  <dt><a href="https://de.wikipedia.org/wiki/Mehrdimensionale_Normalverteilung"><dfn>Multivariate Normalverteilung</dfn></a></dt>
  <dd>Eine $p$-dimensionale reelle Zufallsvariable $X$ ist normalverteilt
      mit Erwartungswertvektor $\mu$ und  (positiv definiter) Kovarianzmatrix
      $\Sigma$, wenn sie eine Dichtefunktion der Form
      $$f_X(x)=\frac{1}{ \sqrt{(2\pi)^p \det(\Sigma)} } \exp \left( -\frac{1}{2}(x-\mu)^{T}\Sigma^{-1}(x-\mu) \right)$$
besitzt. Man schreibt
$$X\sim \mathcal N_p(\mu, \Sigma).$$</dd>
  <dt><dfn>Gauß'scher Klassifizierer</dfn></dt>
  <dd>Ein (naiver) Bayes-Klassifikator, welcher von normalverteilten Daten
      ausgeht, heißt <i>Gauß'scher Klassifizierer</i>.</dd>
  <dt><a href="https://en.wikipedia.org/wiki/Principal_component_analysis" name="pca"><dfn>Principal Component Analysis</dfn></a> (<dfn>PCA</dfn>, <dfn>Hauptkomponentenanalyse</dfn>)</dt>
  <dd>Die Hauptkomponentenanalyse ist ein Verfahren zur
      Dimensionalitätsreduktion von ungelabelten Daten im $\mathbb{R}^n$.
      Sie projiziert die Daten auf denjenigen $d$-dimensionalen (affinen)
      Unterraum des $\mathbb{R}^n$, der den durch die Projektion
      stattfindenden Datenverlust minimal hält.
      Dabei ist $d \in \{1, \dots, n\}$ beliebig wählbar.

      Die Transformation der Daten $X$ findet durch eine Matrixmultiplikation
      $Y = P^T \cdot X$ statt. Die Matrix $P$ besteht aus den Eigenvektoren
      zu den $d$ größten Eigenwerten der Kovarianzmatrix der Features $X$:

      $P = (v_1, \dots, v_d)$ mit
      $\lambda_j v_j = C_X v_j$ für $j=1,\dots,d$

      Außerdem gilt: $C_X = \frac{1}{N-1} X X^T$ (für zentrierte Daten $X$ mit
      $N$ Datenpunkten als Spalten)</dd>
</dl>

### V03: LVQ

Slide name: `V03_2015-04-21_LVQ.pdf`

* k-Means
* Fuzzy k-Means
* Vector Quantization (VQ) is an unsupervised clustering algorithm
* Learning Vector Quantization is supervised.


### V04: Perceptron

Slide name: `V04_2015-04-28_Perceptron.pdf`

<dl>
  <dt><dfn>McCulloch–Pitts (MCP) Neuron</dfn></dt>
  <dd>Ein MCP-Neuron ist ein Algorithmus zur binären Klassifizierung. Er hat
      $m+1$ Inputs $x_i \in \{0, 1\}$ (mit $m \in \mathbb{N}_{> 0}$). Davon
      ist der erste (nullte) konstant gleich Eins und wird <i>Bias</i> genannt.
      Jeder Input wird mit einem Gewicht $w_i \in \mathbb{R}$ multipliziert,
      alle gewichteten Inputs werden addiert und schließlich wird die
      Stufenfunktion
      $\varphi(x) = \begin{cases}1 &\text{falls } x > 0\\0 &\text{sonst} \end{cases}$
      angewendet.

      Man lernt mit MCP Neuronen, indem man
      $$\Delta w = \eta \delta x$$
      $$w \gets w + \Delta w$$
      berechnet, wobei $\eta \in (0, 1)$ die Lernrate ist, $x$ ein Trainingsdatum
      und $\delta = y_{\text{target}} - y$ die Abweichung vom gewünschten
      Ergebnis ist. Diese Regel wird auch Perceptron Learning Rule genannt.
  </dd>
  <dt><dfn>Rosenblatt-Perzeptron</dfn></dt>
  <dd>Wie das McCulloch–Pitts (MCP) Neuron, nur ist $x_i \in \mathbb{R}$ und
      ein Lernalgorithmus ist gegeben. Dieser addiert den mit
      $\eta \in (0, 1)$ gewichteten, fehlklassifizierten Vektor auf die
      Gewichte $w_i$. $\eta$ heißt die <i>Lernrate</i>.

      Man lernt mit MCP Neuronen, indem man
      $$\Delta w = \eta \delta x$$
      $$w \gets w + \Delta w$$
      berechnet, wobei $\eta \in (0, 1)$ die Lernrate ist, $x$ ein Trainingsdatum
      und $\delta = - \frac{\partial E}{\partial w}$ der Gradient auf der
      Fehleroberfläche in Abhängigkeit von den Gewichten ist. Es wird also
      Gradient descent verwendet.
  </dd>
  <dt><dfn>Pocket Perceptron Algorithm</dfn></dt>
  <dd>Ein Lernalgorithmus für ein Rosenblatt-Perzeptron. Dieser konvergiert zu
      Gewichten, welche die wenigsten Beispiele falsch klassifizieren.
  </dd>
  <dt><dfn>Sigmoid-Funktion</dfn></dt>
  <dd>$\varphi(x) = \frac{1}{1+e^{-x}}$</dd>
  <dt><dfn>Softmax-Funktion</dfn></dt>
  <dd>$\varphi(a_i) = \frac{e^{a_i}}{\sum_{k} e^{a_k}}$ wobei $a_i$ die
      Aktivierung des $i$-ten Neurons derselben Schicht ist.</dd>
  <dt><dfn>Perzeptron</dfn> / <dfn>Logistic Neuron</dfn></dt>
  <dd><abbr title="Mean Squared Error">MSE</abbr> + Sigmoid activation function</dd>
</dl>

Fakten:

* Das Rosenblatt-Perzeptron findet eine lineare Trenngrenze, wenn sie
  existiert.
* Probleme des Rosenblatt-Perzeptrons:
  * Nicht-linear trennbare Daten wie z.B. das XOR-Problem
  * Nicht-trennbare Daten
  * Wahl der Lernrate und der Startgewichte
* Aufbau eines biologischen Neurons (Axon, Dendriten, Zellkörper, Ranviersche
  Schnürringe, Synapsen)
* Glia-Zellen


### V05: Features

Slide name: `V05_2015-04-29_Features.pdf`

<dl>
  <dt><dfn>Rectified Linear Unit</dfn> (<dfn>ReLU</dfn>)</dt>
  <dd>$\varphi(x) = \max(0, x)$</dd>
  <dt><dfn>Leaky ReLU</dfn></dt>
  <dd>$\varphi(x) = \max(0.01x, x)$</dd>
  <dt><dfn>Softplus</dfn></dt>
  <dd>$\varphi(x) = \log(1 + e^x)$</dd>
  <dt><dfn>Feed Forward Neural Network</dfn></dt>
  <dd>A Feed Forward Neural Network is a learning algorithm which takes
      a fixed-size input feature vector, applies various matrix multiplications
      and point-wise non-linear functions to obtain a fixed-size output
      vector.</dd>
  <dt><dfn>Multilayer Perceptron</dfn></dt>
  <dd>A Multilayer Perceptron is a special type of Feed Forward Neural Network.
      It consists of fully connected layers only.

      <figure>
          <a href="../images/2016/02/feed-forward-perceptron.png"><img src="../images/2016/02/feed-forward-perceptron.png" alt="Draft of a multilayer Perceptron (MLP)." width="512" height="246" loading="lazy"></a>
          <figcaption>Figure 1: Draft of a multilayer Perceptron (MLP). The bias units are grey, the input units are red, the hidden units are green and the output unit is blue. The edges are directed from input, to hidden, to output and from the bias to hidden / output.</figcaption>
      </figure>
  </dd>
  <dt><a href="https://de.wikipedia.org/wiki/Metrischer_Raum#Formale_Definition"><dfn>Metrik</dfn></a></dt>
  <dd>Sei $X$ eine Menge und $d:X \times X \rightarrow \mathbb{R}$ eine
      Abbildung. $d$ heißt Metrik auf $X$, wenn gilt:
      <ul>
          <li>$d(x, y) = 0 \Leftrightarrow x=y \;\;\; \forall x, y \in X$</li>
          <li>$d(x,y)=d(y,x)$</li>
          <li>$d(x,y) \leq d(x,z) + d(z,y)$</li>
      </ul>
  </dd>
  <dt><a href="https://de.wikipedia.org/wiki/Jaccard-Koeffizient#Jaccard-Metrik"><dfn>Jaccard-Metrik</dfn></a></dt>
  <dd>Es seien $A, B$ Mengen und $J(A, B) := \frac{|A \cup B| - |A \cap B|}{|A \cup B|}$.
      Dann heißt $J$ die Jaccard-Metrik.
  </dd>
  <dt><a href="https://de.wikipedia.org/wiki/Levenshtein-Distanz"><dfn>Levenshtein-Distanz</dfn></a></dt>
  <dd>Es seien $a, b$ Zeichenketten, $|a|$ die Länge der Zeichenkette $a$
      und $\delta_{a_i \neq b_j}$ genau dann 1, wenn das $i$-te Zeichen von
      $a$ und das $j$-te Zeichen von $b$ sich unterscheiden.

      Dann heißt $d_L(a, b)$ die Levenshtein-Distanz:
      $$d_L(a,b) := \text{lev}_{a,b}(|a|, |b|)$$
      $$\text{lev}_{a,b}(i, j) = \begin{cases}\max(i,j) &\text{falls } \min(i,j) = 0,\\
        \min \begin{cases}\text{lev}_{a,b}(i-1,j)+1\\
                          \text{lev}_{a,b}(i,j-1)+1\\
                          \text{lev}_{a,b}(i-1,j-1)+\delta_{(a_i \neq b_j)}\\\end{cases} &\text{sonst}\end{cases}$$
  </dd>
</dl>

Fragen:

* Welche Feed Forward Neuronalen Netze existieren, die keine Multilayer
  Perceptronen sind?<br/>
  → CNNs, TDNNs, SOMs.
* Welche Skalentypen gibt es für Merkmale (Features)?
    * Nominale Merkmale: Nur Gleichheit kann überprüft werden
    * Ordinale Merkmale: Es existiert eine "kleiner gleich"-Relation
    * Intervallskalierte Merkmale:
        * Die Differenz der Merkmale hat eine Semantik
        * Es existiert jedoch kein "wirklicher" Nullpunkt
    * Verhältnisskalierte Merkmale: Wie Intervallskaliert, aber mit absolutem
      Nullpunkt.


### V06: Backpropagation

Slide name: `V06_2015-05-05_Backpropagation.pdf`

<dl>
    <dt><a href="https://de.wikipedia.org/wiki/Kreuzentropie"><dfn>Kreuzentropie Fehlerfunktion</dfn></a>
        (<dfn>Cross-Entropy</dfn>)</dt>
    <dd>$$E_{-x} = - \sum_{k}[t_k^x \log(o_k^x) + (1-t_k^x) \log (1- o_k^x)]$$
        wobei $x$ der Feature-Vektor ist, $k$ ein Neuron des letzten
        Layers, $t$ der wahre Wert (d.h. der gewünschte Output),
        $o$ der tatsächliche Output ist.</dd>
</dl>

* Stochastic Gradient Descent
* Batch Gradient Descent


### V07: Feature Learning

Slide name: `V07_12-05-2015_Feature_Learning.pdf`

<dl>
    <dt><a href="https://en.wikipedia.org/wiki/Autoencoder"><dfn>Autoencoder</dfn></a></dt>
    <dd>Ein Autoencoder ist ein neuronales Netz, welches darauf trainiert wird,
        die Input-Daten am Output wieder zu replizieren.</dd>
    <dt><dfn>Bottleneck Features</dfn></dt>
    <dd>Unter Bottleneck-Features versteht man eine Schicht in einem
        neuronalen Netz, welche wesentlich kleiner ist als die vorhergehende
        und nachfolgende Schicht.</dd>
    <dt><a href="https://en.wikipedia.org/wiki/Kullback%E2%80%93Leibler_divergence"><dfn>Kullback-Leibler-Divergenz</dfn></a></dt>
    <dd>Die Kullback-Leibler-Divergenz ist ein Maß für die Unterschiedlichkeit
        zweier Wahrscheinlichkeitsverteilungen $P, Q$. Für
        diskrete Verteilungen ist sie definiert als:
        $$KL(P||Q) := \sum_{x \in X} P(x) \cdot \log \frac{P(x)}{Q(x)}$$</dd>
    <dt><dfn>Denoising Autoencoder</dfn></dt>
    <dd>Ein Autoencoder, welcher trainiert wird, Rauschen zu entfernen.</dd>
</dl>

Fakten:

* Eine lineare Aktivierungsfunktion wird in einer Repräsentation im
  Bottleneck-Feature resultieren, die PCA ähnelt.
* Fehlerfunktion:
  * <abbr title="Cross Entropy">CE</abbr> bei binären Ausgaben (d.h. Input-Features)
  * <abbr title="Mean squared error">MSE</abbr> bei reellen Ausgaben (d.h. Input-Features)

Fragen:

* Wie muss man die Grafik zu Stacked Denoising Autoencodern verstehen?


### V08: Deep Learning

Slide name: `V08_2015-05-13_Deep_Learning.pdf`

<dl>
    <dt><dfn>Deep Neural Networks</dfn></dt>
    <dd>Neural Networks with at least two hidden layers with nonlinear
        activation functions.</dd>
    <dt><dfn>Hyperparameter</dfn></dt>
    <dd>Hyperparameter $\theta$ eines neuronalen Netzes sind Parameter,
        welche nicht gelernt werden.</dd>
    <dt><a id="scheduling"></a><dfn>Learning Rate Scheduling</dfn></dt>
    <dd>Start with a learning rate $\eta$ and reduce it while training.</dd>
    <dt><dfn id="exponential-decay-lr">Exponential Decay Learning Rate</dfn></dt>
    <dd>$\eta_t = \eta_{t-1} \cdot \alpha = \eta_0 \cdot \alpha^t$ mit $\alpha \in (0, 1)$</dd>
    <dt><dfn id="performance-scheduling">Performance Scheduling</dfn></dt>
    <dd>Measure the error on the cross validation set and decrease the learning
        rate when the algorithm stops improving.</dd>
    <dt><a href="https://en.wikipedia.org/wiki/Rprop"><dfn id="rprop">RProp</dfn></a></dt>
    <dd>RProp is a learning rate scheduling method which is only based on the
        sign of the gradient. It increases the learning rate when the sign of
        the gradient doesn't change and decreases or resets it when the sign of the
        gradient changes. Rprop has its own learning rate for every single
        weight.</dd>
    <dt><a href="https://en.wikipedia.org/wiki/Stochastic_gradient_descent#AdaGrad"><dfn id="adagrad"><abbr title="adaptive gradient">AdaGrad</abbr></dfn></a> (vgl. Folie 34)</dt>
    <dd>$$\eta_{tij} = \frac{\eta_0}{\sqrt{1 + \sum_k {(\frac{\partial E^{t-k}}{\partial w_{ij}})}^2}}$$

    where $\eta_0$ is an initial learning rate, $t$ is the epoch, $i,j$ refer to neurons.</dd>
    <dt><dfn id="newbob">Newbob Scheduling</dfn></dt>
    <dd>Newbob scheduling is a combination of exponential decay learning rate
        scheduling and performance scheduling. It starts with a learning rate
        $\eta_0$. When the validation error stops decreasing, switch to
        exponentially decaying learning rate. Terminate when the validation
        error stops decreasing again.</dd>
    <dt><a name="dfn-cross-entropy"></a><dfn>Cross Entropy Error function</dfn> (CE)</dt>
    <dd>$$E_{CE}(w) = - \sum_{x \in X} \sum_{k} [t_k^x \log(o_k^x) + (1-t_k^x) \log(1-o_k^x)]$$
        where $w$ is the weight vector, $X$ is the set of training
        examples (feature vectors),
        $t_k^x = \begin{cases}1 &\text{if } x \text{ is of class }k\\0&\text{otherwise}\end{cases}$
        and $o_k^x$ is the output at neuron $k$ of the network for the
        feature vector $x$.</dd>
    <dt><dfn>Mean Squared Error function</dfn> (MSE)</dt>
    <dd>$$E_{MSE}(w) = \frac{1}{2}\sum_{x \in X} \sum_{k} (t_k^x - o_k^x)^2$$
        where $w$ is the weight vector, $X$ is the set of training
        examples (feature vectors), $k$ is the range of output neurons,
        $t_k^x = \begin{cases}1 &\text{if } x \text{ is of class }k\\0&\text{otherwise}\end{cases}$ and $o_k^x$ is the output
        at neuron $k$ of the network for the feature vector $x$.</dd>
    <dt><dfn>Convolutional Neural Networks</dfn> (<dfn>CNNs</dfn>)</dt>
    <dd>Feed-Forward Neuronale Netze, welche durch geteilte Gewichte (weight
        sharing) grafische Filter lernen. CNNs sind aktuell in der Computer
        Vision Stand der Technik.</dd>
    <dt><dfn>Time-Delay Neural Networks</dfn> (<dfn>TDNNs</dfn>)</dt>
    <dd>TDNNs wenden wie CNNs weight sharing an, um Filter zu lernen. Sie
        werden in der <abbr title="Automatic Speech Recognition">ASR</abbr>
        verwendet und lernen auch Filter. Allerdings wird hier über die Zeit
        hinweg gefaltet.</dd>
    <dt><dfn>Multi-State Time-Delay Neural Networks</dfn> (<dfn>MS-TDNNs</dfn>, siehe [<a href="#ref-haf92" name="ref-haf92-anchor">Haf92</a>])</dt>
    <dd>MS-TDNNs codieren die alignment-Suche im Netzwerk. Sie sind
        hybride Netze (so wie HMM-DeepNN Hybrids von Microsoft).</dd>
</dl>

<figure>
    <a href="../images/2016/02/visualizing-opt-algorithms-rprop-gradient-descent-momentum.png"><img src="../images/2016/02/visualizing-opt-algorithms-rprop-gradient-descent-momentum.png" alt="RProp by Ryan Harris" width="500" height="403" loading="lazy"></a>
    <figcaption>RProp by Ryan Harris (<a href='https://www.youtube.com/watch?v=Cy2g9_hR-5Y'>source</a>). Rot ist der Gradientenabstieg, blau ist mit momentum, rosa ist RProp</figcaption>
</figure>

* Pretraining
* Design choices (hyperparameters):
    * Topology (Width of layers, number of layers)
    * Activation functions
    * Error function
    * Mini-Batch size
    * Training function
    * Preprocessing
    * Initial Weights
* MSE vs <a href="#dfn-cross-entropy"><abbr title="Cross Entropy">CE</abbr></a>:
    * MSE penalizes large differences much more than small ones
    * MSE works well for function approximation
    * CE works well on classification tasks


### V09: Reinforcement Learning

Slide name: `V09_2015-05-26-Reinforcement-Learning.pdf`

<dl>
    <dt><dfn>Markov Decision Process</dfn> (<dfn>MDP</dfn>)</dt>
    <dd>Siehe <a href="../machine-learning-1-course/#mdp">ML 1</a>.</dd>
    <dt><dfn>Diskontierungsfaktor</dfn></dt>
    <dd>Siehe <a href="../probabilistische-planung/#discount-factor">Probabilistische Planung</a>.</dd>
    <dt><dfn>Strategie</dfn> (engl. <dfn>Policy</dfn>)</dt>
    <dd>Siehe <a href="../probabilistische-planung/#policy">Probabilistische Planung</a>.</dd>
    <dt><dfn>Q-Funktion</dfn> (Action-Value function)</dt>
    <dd>Siehe <a href="../probabilistische-planung/#q-function">Probabilistische Planung</a>.</dd>
    <dt><dfn>V-Funktion</dfn> (State-Value function)</dt>
    <dd>Siehe <a href="../machine-learning-1-course/#v-function">ML 1</a>.</dd>
    <dt><dfn>$\varepsilon$-Greedy Strategy</dfn></dt>
    <dd>Siehe <a href="../probabilistische-planung/#epsilon-greedy-exploration">Probabilistische Planung</a>.</dd>
    <dt><dfn>$\varepsilon$-decreasing Strategy</dfn></dt>
    <dd>Siehe <a href="../probabilistische-planung/#epsilon-decreasing-strategy">Probabilistische Planung</a>.</dd>
    <dt><dfn>$\varepsilon$-first Strategy</dfn></dt>
    <dd>Siehe <a href="../probabilistische-planung/#epsilon-first-strategy">Probabilistische Planung</a>.</dd>
    <dt><dfn>Adaptive $\varepsilon$-greedy Strategy</dfn></dt>
    <dd>Siehe <a href="../probabilistische-planung/#adaptive-epsilon-greedy-strategy">Probabilistische Planung</a>.</dd>
    <dt><dfn>Episode</dfn></dt>
    <dd>Siehe <a href="../probabilistische-planung/#episode">Probabilistische Planung</a>.</dd>
    <dt><dfn>Monte Carlo Policy Evaluation</dfn></dt>
    <dd>Initialize state values $V^\pi$ and iterate:
        <ol>
            <li>Generate an episode</li>
            <li>foreach state $s$ in episode:
            <ol>
                <li>Get the reward $\hat{R}$ from that state on</li>
                <li>$\hat{R} = \sum_{j=0}^\infty \gamma^j r_j$</li>
                <li>$V_{k+1}^\pi (s) \leftarrow V_k^\pi (s) (1-\alpha)+\alpha \hat{R}$</li>
            </ol>
            </li>
        </ol>
        where $\alpha$ is the learning rate.
    </dd>
    <dt><dfn>Temporal Difference Learning</dfn> (<dfn>TD-Learning</dfn>)</dt>
    <dd>Siehe <a href="../machine-learning-1-course/#td-learning">ML1</a></dd>
    <dt><dfn>Q-Learning</dfn></dt>
    <dd>Siehe <a href="../probabilistische-planung/#q-learning">Probabilistische Planung</a>.</dd>
    <dt><dfn>SARSA</dfn></dt>
    <dd>Siehe <a href="../probabilistische-planung/#sarsa">Probabilistische Planung</a>.</dd>
    <dt><dfn>Strategie-Iteration</dfn> (<dfn>Policy iteration</dfn>)</dt>
    <dd>Siehe <a href="../probabilistische-planung/#policy-iteration">Probabilistische Planung</a>.</dd>
</dl>

Konvention:

* Eine optimale Strategie wird mit <span markdown="0">$\pi^*$</span> bezeichnet.


Fragen:

* Was bedeutet es, wenn in einem MDP der Diskontierungsfaktor
  <span markdown="0">$\gamma = 0$</span>
  ist?<br/>
  → Nur der aktuelle Reward ist wichtig. Effektiv nimmt der Agent immer
  das nächste Feld, welches den höchsten Reward bietet (bzw. die Aktion, die
  den größten 1-Aktion Erwartungswert liefert).
* Was bedeutet es, wenn in einem MDP der Diskontierungsfaktor
  <span markdown="0">$\gamma = 1$</span>
  ist?<br/>
  → Der Agent versucht die Summe der Belohnungen insgesamt zu maximieren.

Siehe auch:

* [Demystifying Deep Reinforcement Learning](https://web.archive.org/web/20151227023823/http://www.nervanasys.com/demystifying-deep-reinforcement-learning/)


### V10: SOM

Slide name: `V10_2015-05-26_SOM.pdf`

<dl>
    <dt><dfn>Hebbsche Lernregel</dfn></dt>
    <dd>what fires together, wires together</dd>
    <dt><a href="https://de.wikipedia.org/wiki/Selbstorganisierende_Karte"><dfn>Selbstorganisierende Karten</dfn></a> (<dfn>SOM</dfn>, <dfn>Kohonennetze</dfn>)</dt>
    <dd>SOMs sind eine Art von Neuronalen Netzen. Die Neuronen von SOMs sind
    auf einem Gitter angeordnet. Es gibt nur zwei Schichten: Die Input-Neuronen
    und die Neuronen auf dem Gitter. Jedes Input-Neuron ist mit jedem Neuron
    auf dem Gitter verbunden.

    <figure>
        <a href="../images/2016/02/self-organizing-map.png"><img src="../images/2016/02/self-organizing-map.png" alt="Draft of a self-organizing map (SOM)." width="512" height="374" loading="lazy"></a>
        <figcaption>Figure 2: Draft of a self-organizing map (SOM).</figcaption>
    </figure>

    Training:
    <ol>
        <li><b>Initialisierung</b>: Die Gewichte
            <span markdown="0">$w_{ji}$</span> vom
            <span markdown="0">$i$</span>-ten Input-Neuron (<span markdown="0">$i = 1, \dots, n$</span>) zum Neuron
            <span markdown="0">$j$</span> auf dem Gitter werden zufällig
            initialisiert.</li>
        <li><b>Sampling</b>: Nimm ein zufälliges Beispiel
            <span markdown="0">$x$</span> der Trainingsdaten.</li>
        <li><b>Matching</b>: Finde das Neuron
            <span markdown="0">$j_{\text{min}}$</span>, für das die Gewichte
            dem Input am ähnlichsten sind:
            <div>$$j_{\text{min}} = \text{arg min}_j \sum_{i=1}^n (x_i - w_{ji})^2$$</div></li>
        <li><b>Update</b>: Passe die Gewichte des gewinnenden Neurons $i$ sowie der Nachbarschaft $j$ an: $w_j = w_j + \eta h(j, i(x))(x - w)$</li>
        <li><b>Repeat</b>: Und zurück zu Schritt 2.</li>
    </ol>

    Siehe auch:

    <ul>
        <li>Uwe Schneider: <a href="http://www2.htw-dresden.de/~iwe/Belege/Schneider/som.html">Self Organizing Map - ein Demonstrationsbeispiel</a>, 2001.</li>
        <li><a href="https://codesachin.wordpress.com/2015/11/28/self-organizing-maps-with-googles-tensorflow/">Self-Organizing Maps with Google’s TensorFlow</a></li>
        <li>J. A. Bullinaria: <a href="http://www.cs.bham.ac.uk/~jxb/NN/l16.pdf">Self Organizing Maps: Fundamentals</a>, 2004.</li>
        <li><a href="http://www.ai-junkie.com/ann/som/som1.html">Kohonen's Self Organizing Feature Maps</a> by ai-junkie</li>
    </ul>
    </dd>
</dl>


### <a name="rbm"></a> V11: RBMs

Slide name: `V11_2015-05-27_RBMs`

<dl>
    <dt><a href="https://de.wikipedia.org/wiki/Hopfield-Netz"><dfn id="hopfield-network">Hopfield-Netz</dfn></a> (siehe [<a href="#ref-hop82" name="ref-hop82-anchor">Hop82</a>], [<a href="#ref-kri05" name="ref-kri05-anchor">Kri05</a>])</dt>
    <dd>Ein Hopfield-Netz besteht nur aus einer Schicht von McCulloch-Pitts
        Neuronen. Jedes Neuron ist mit jedem anderen Neuron (also nicht sich
        selbst) und allen Inputs verbunden. Die Schicht funktioniert
        gleichzeitig als Ein- und Ausgabeschicht.

        Hopfield-Netze werden in einem einzigen Durchgang trainiert. Dabei wird
        auf das Gewicht von Neuron $i$ zu Neuron $j$ + 1 addiert, wenn
        die Bits $i$ und $j$ des Trainingsmusters gleich sind. Falls das nicht der Fall
        ist, wird von dem Gewicht 1 subtrahiert:

        $$w_{ij} = \sum_{p} (2 a^{(i)}_p - 1) \cdot (2 a^{(j)}_p - 1)$$

        Jedes Gewicht ist zum Start des Trainings 0. Das Training ist also
        einfach nur ein Zählen, wie häufig die Stellen übereinstimmen.

      <figure>
          <a href="../images/2016/02/hopfield-network.png"><img src="../images/2016/02/hopfield-network.png" alt="Draft of a Hopfield network." width="512" height="497" loading="lazy"></a>
          <figcaption>Figure 3: Draft of a Hopfield network. Every node is an input node. The McCulloch-Pitts nodes are updated asynchronously. When the state of the node doesn't change any more, they contain the output of the network. Learned are the weights between the nodes.</figcaption>
      </figure>

        </dd>
  <dt><a href="https://de.wikipedia.org/wiki/Boltzmann-Maschine"><dfn>Boltzmann-Maschine</dfn></a></dt>
     <dd>Boltzmann-Maschinen sind
        stochastische neuronale Netzwerke, welche durch beliebige ungerichtete
        Graphen repräsentiert werden können. Die Neuronen sind binär; sie
        feuern also entweder oder nicht. Es gibt insbesondere keine
        Unterschiede in der Stärke, mit der sie feuern.

        Siehe auch: <a href="http://www.scholarpedia.org/article/Boltzmann_machine">Scholarpedia</a>
        </dd>
  <dt><a href="https://en.wikipedia.org/wiki/Restricted_Boltzmann_machine"><dfn>Restricted Boltzmann machine</dfn></a> (<dfn>RBM</dfn>)</dt>
  <dd>Eine <i>RBM</i> ist ein neuronales Netz mit nur einem Hidden Layer.
      Es ist gleichzeitig ein Spezialfall von
      <abbr title="Markov Random Fields">MRFs</abbr>.

      Im Gegensatz zur Boltzmann-Maschine muss die Restricted Boltzmann-Machine
      (RBM) aus einem bipartiten Graphen bestehen. Dies erlaubt ein effizienteres
      Trainingsverfahren (Contrastive Divergence).

      Die Energie des Netzwerkes ist
      $$E = - \sum_{i < j} w_{ij} s_i s_j - \sum_i b_i s_i$$
      wobei $s_i, s_j$ die binären Zustände der Knoten $i, j$ sind. Der
      Name "Boltzmann" kommt von dieser Energie (man kann den Netzwerkzuständen
      Wahrscheinlichkeiten zuweisen, die direkt proportional zu $e^{-E}$
      sind).

      <figure>
          <a href="../images/2016/02/restricted-botzmann-machine.png"><img src="../images/2016/02/restricted-botzmann-machine.png" alt="Draft of an RBM." width="512" height="249" loading="lazy"></a>
          <figcaption>Figure 4: Draft of an RBM. The learned parameters are red.</figcaption>
      </figure>

      Es werden keine Verbindungen zwischen den Hidden Units erlaubt (daher das "restricted" - Quelle: Hinton, 2015).<br/>
      <br/>
      Siehe <a href="https://www.cs.toronto.edu/~hinton/absps/guideTR.pdf">A Practical Guide to Training Restricted Boltzmann Machines</a> von Hinton, 2010
      sowie <a href="https://www.youtube.com/watch?v=lekCh_i32iE">Inference in RBMs</a>.</dd>
  <dt><a name="contrastive-divergence"></a><dfn>Contrastive Divergence</dfn> (<dfn>CD</dfn>, <dfn>CD-$k$</dfn>, siehe <a href="https://www.youtube.com/watch?v=MD8qXWucJBY">YouTube Video</a>, <a href="https://www.youtube.com/watch?v=wMb7cads0go">2</a> von Hugo Larochelle)</dt>
  <dd>Contrastive Divergence ist ein Trainingsalgorithmus für RBMs.

      Ein Hyperparameter ist $k \in \mathbb{N}$.

      Er geht wie folgt vor:

      <ol>
          <li>Lege den Trainingsvektor $x^{(t)}$ an die Eingabeknoten an.</li>
          <li>Berechne die Wahrscheinlichkeit für jede Hidden Unit, dass diese gleich 1 ist. Setze sie mit dieser Wahrscheinlichkeit gleich 1.</li>
          <li>Berechne die Wahrscheinlichkeit für jeden Eingabeknoten, dass dieser gleich 1 ist. Setze ihn mit dieser Wahrscheinlichkeit gleich 1.</li>
          <li>Gehe zu Schritt 2. Wiederhole dies für $k$ Schritte (dies wird auch Gibbs-Sampling genannt).
              Das, was nach dem $k$-fachen Gibbs-Sampling in der Eingabeschicht
              steht, wird auch "negative sample $\tilde x$" genannt.</li>
          <li>Update der Parameter:
            \begin{align}
                W &\leftarrow W + \eta (h(x^{(t)}) {x^{(t)}}^T - h(\tilde x) {\tilde x}^T)\\
                b_h &\leftarrow b_h + \eta (h(x^{(t)}) - h(\tilde x))\\
                b_v &\leftarrow b_v + \eta (x^{(t)} - \tilde x)
              \end{align}
            wobei $\eta \in (0, 1)$ die Lernrate ist,
            $b_h \in \mathbb{R}^{n_h}$ der Bias-Vektor der Hidden Units und
            $b_v \in \mathbb{R}^{n_v}$ der Bias-Vektor der Eingabeknoten ist.
            $h = \text{sigmoid}(b_h + W x)$ ist ein Vektor, welcher für die
            einzelnen Hidden Units sagt, wie wahrscheinlich es ist, dass diese
            gleich 1 sind.
          </li>
      </ol>

      In der Praxis funktioniert es schon mit $k=1$ für Pre-Training. Wenn
      $k$ groß ist, konvergiert $\tilde x$ gegen den wahren Modellwert. Das
      wäre dann eine Monte-Carlo Estimation.
  </dd>
    <dt><a href="https://de.wikipedia.org/wiki/Simulated_annealing"><dfn id="simulated-annealing">Simulated annealing</dfn></a></dt>
    <dd>Simulated annealing ist ein heuristisches Optimierungsverfahren.

        Sei $D$ der Definitionsbereich einer Funktion $f: D \rightarrow \mathbb{R}$
        und $U: D \rightarrow \mathcal{P}(D)$ eine Funktion, welche die
        Umgebung eines Punktes angibt. Sei $T: \mathbb{N}_0 \rightarrow \mathbb{R}_{> 0}$
        die Temperatur zum Zeitpunkt $t \in \mathbb{N}_0$.

        Gesucht ist $\text{arg min}_{x \in D} f(x)$.

        Wähle zum Zeitpunkt $t=0$ einen zufälligen Startwert $x \in D$.

        Gehe nun iterativ vor und jeweils einen Zeitschritt weiter:

        Nimm einen Punkt aus der Umgebung $y \in U(x)$. Wenn
        $f(y) \leq f(x)$, dann überschreibe $x \leftarrow y$. Falls nicht,
        dann überschreibe es mit der Wahrscheinlichkeit $\exp \left (-\frac{f(y)-f(x)}{T(t)} \right )$.

        Speichere in jedem Schritt den bisher besten Wert.
        </dd>
</dl>

Anwendungen:

* Hopfield-Netze: Hopfield-Netze kann man für das <abbr title="Traveling Salesman Problem">TSP</abbr> einsetzen und auch als Assoziativspeicher nutzen. Allerdings haben sich Hopfield-Netze nie wirklich durchgesetzt.
* RBMs: [Collaborative Filtering](../collaborative-filtering/)

Siehe auch:

* Deeplearning.net: [Restricted Boltzmann Machines (RBM)](http://deeplearning.net/tutorial/rbm.html)
* A. Barra, A. Bernacchia, E. Santucci und P. Contucci: [On the equivalence of Hopfield networks and Boltzmann Machines](http://www.sciencedirect.com/science/article/pii/S0893608012001608) in *Neural Networks*, 2012.


### V12: RNNs
Slide name: `V12_2015-06-02_RNNs.pdf`

<dl>
    <dt><a href="https://de.wikipedia.org/wiki/Elman-Netz"><dfn>Elman-Netz</dfn></a></dt>
    <dd>Ein rekurrentes neuronales Netzwerk, bei dem die Ausgabe eines
        hidden layers im nächsten Zeitschritt als Eingabe verwendet wird.</dd>
    <dt><a href="https://de.wikipedia.org/wiki/Jordan-Netz"><dfn>Jordan-Netz</dfn></a></dt>
    <dd>Ein rekurrentes neuronales Netzwerk, bei dem die Ausgabe der
        Ausgabeschicht im nächsten Zeitschritt als Eingabe verwendet wird.</dd>
    <dt><dfn>Backpropagation through Time</dfn> (<dfn>BPTT</dfn>)</dt>
    <dd>Ein Trainingsalgorithmus für rekurrente neuronale Netze, bei dem
        das Netz über die Zeit "ausgerollt" wird. Das rekurrente Netz wird also
        als nicht-rekurrentes Netz mit einer Kopie der Schichten pro
        Zeitschritt behandelt.</dd>
    <dt><a href="https://en.wikipedia.org/wiki/Vanishing_gradient_problem"><dfn>Vanishing gradient problem</dfn></a></dt>
    <dd>Das Problem des verschwindenden Gradienten ist eine Herausforderung im
        Kontext neuronaler Netze, welche mit Backpropagation trainiert
        werden. Insbesondere bei sehr tiefen oder rekurrenten Netzen
        kann es passieren, dass der Gradient bei den ersten Schichten sehr
        niedrig ist, sodass das Netz sehr langsam lernt. Aufgrund numerischer
        Ungenauigkeit kann dies sogar dazu führen, dass das Netz in den
        ersten Schichten nicht lernen kann.</dd>
    <dt><a href="https://en.wikipedia.org/wiki/Long_short-term_memory"><dfn>Long short-term memory</dfn></a> (<dfn>LSTM</dfn>)</dt>
    <dd>Ein LSTM ist ein Typ eines neuronalen Netzwerks. Das Besondere an
        LSTM-Netzen sind "intelligente" Neuronen, welche über Gates bestimmen,
        ob ein Wert gespeichert wird und wie lange.</dd>
</dl>


Siehe auch:

* Andrej Karpathy: [The Unreasonable Effectiveness of Recurrent Neural Networks](http://karpathy.github.io/2015/05/21/rnn-effectiveness/), 21.&nbsp;May&nbsp;2015.
* Christopher Olah: [Understanding LSTM Networks](http://colah.github.io/posts/2015-08-Understanding-LSTMs/), 27. August 2015.
* [Char-Predictor online Demo](http://www.cs.toronto.edu/~ilya/fourth.cgi?prefix=E%3D&numChars=300)
* [Recurrent Neural Networks Tutorial, Part 1 – Introduction to RNNs](http://www.wildml.com/2015/09/recurrent-neural-networks-tutorial-part-1-introduction-to-rnns/)
* YouTube: [Vanishing Gradient](https://www.youtube.com/watch?v=SKMpmAOUa2Q) (5:24 min)
* [Where does the name 'LSTM' come from?](http://datascience.stackexchange.com/q/9510/8820)
* Greff, Srivastava, Koutník, Steunebrink, Schmidhuber: [LSTM: A Search Space Odyssey](http://arxiv.org/abs/1503.04069v1). arxiv, 2015.
* Reddit: [The Idea of LSTMs](https://www.reddit.com/r/MachineLearning/comments/44bxdj/scrn_vs_lstm/czp4hqr)


### V13: NN learning tricks
Slide name: `V13_2015-06-09_NNlearning-tricks.pdf`

<dl>
    <dt><dfn id="momentum">Momentum</dfn></dt>
    <dd>In der Update-Regel $\Delta w_{ij}^* (t+1) = \Delta w_{ij} (t+1) + \alpha \Delta w_{ij}(t)$ wird der Term $\Delta w_{ij}(t)$ als <i>Momentum</i> bezeichnet.
        Der Skalar $\alpha \in [0, 1]$ gewichtet diesen und ist ein
        Hyperparameter.<br/>
        <br/>
        Siehe auch:

        <a href="http://ufldl.stanford.edu/tutorial/supervised/OptimizationStochasticGradientDescent/#momentum">Optimization: Stochastic Gradient Descent</a>
        </dd>
    <dt><a href="https://en.wikipedia.org/wiki/Quickprop"><dfn>Quickprop</dfn></a></dt>
    <dd>Quickprop ist ein Trainingsverfahren für neuronale Netze. Der Lernalgorithmus
        nimmt an, dass die Fehlerfläche lokal durch eine Parabel approximiert
        werden kann. Das Gewichtsupdate im Schritt $k$ ist demnach vom
        Gradienten und dem Gewichtsupdate des vorherigen Schrittes abhängig:

        $$\Delta^{(k)} \, w_{ij} = \Delta^{(k-1)} \, w_{ij} \left ( \frac{\nabla_{ij} \, E^{(k)}}{\nabla_{ij} \, E^{(k-1)} - \nabla_{ij} \, E^{(k)}} \right)$$</dd>
    <dt><dfn>Weight Decay</dfn></dt>
    <dd>Passe die Fehlerfunktion an: $E = MSE + \lambda \sum_{i,j} w_{ij}^2$</dd>
    <dt><dfn>Weight Elimination</dfn></dt>
    <dd>Passe die Fehlerfunktion an: $E = MSE + \lambda \sum_{i,j} \frac{w_{ij}^2}{1+w_{ij}^2}$</dd>
    <dt><dfn>Optimal Brain Damage</dfn> (<dfn>OBD</dfn>)</dt>
    <dd>Optimal Brain Damage entfernt nach dem Training Verbindungen, die
        sehr kleine $|w_{ij}|$ haben.

        Besser: Entferne Verbindungen, die geringen Einfluss auf die
        Fehlerfunktion haben.</dd>
    <dt><dfn>Cascade Correlation</dfn> (siehe Fahlman und Lebiere: <a href="https://proceedings.neurips.cc/paper_files/paper/1989/hash/69adc1e107f7f7d035d7baf04342e1ca-Abstract.html">The Cascade-Correlation Learning Architecture</a>)</dt>
    <dd>Cascade Correlation ist ein konstruktiver Algorithmus zum Erzeugen
        von Feed-Forward Neuronalen Netzen. Diese haben eine andere Architektur
        als typische multilayer Perceptrons. Bei Netzen, welche durch
        Cascade Correlation aufgebaut werden, ist jede Hidden Unit mit
        den Input-Neuronen verbunden, mit den Output-Neuronen und mit allen
        Hidden Units in der Schicht zuvor.<br/>
        <br/>
        <iframe width="512" height="288" src="https://www.youtube-nocookie.com/embed/1E3XZr-bzZ4" frameborder="0" allowfullscreen></iframe>
        <br/>
        Siehe <a href="http://datascience.stackexchange.com/q/9672/8820">How exactly does adding a new unit work in Cascade Correlation?</a></dd>
    <dt><dfn>Meiosis Netzwerke</dfn> (siehe Stephen Jose Hanson: <a href="https://proceedings.neurips.cc/paper_files/paper/1989/hash/705f2172834666788607efbfca35afb3-Abstract.html">Meiosis Networks</a>)</dt>
    <dd>Meiosis Netzwerke bauen ein neuronales Netz auf. Sie beginnen mit einer
        einzelnen hidden Unit. Diese hidden Unit wird aufgespalten, wenn die
        "Unsicherheit" zu groß ist (vgl. Paper für Kriterium; vgl. <a href="http://www.shortscience.org/paper?bibtexKey=conf/nips/Hanson89#martinthoma">summary</a>).<br/>
        </dd>
    <dt><dfn>Automatic Structure Optimization</dfn> (<dfn>ASO</dfn>, siehe [<a href="#ref-bod93" name="ref-bod93-anchor">Bod93</a>])</dt>
    <dd>Der ASO-Algorithmus passt folgende Hyperparameter im Training
        automatisch an:

        <ul>
            <li>Anzahl der Hidden Units</li>
            <li>Größe des Input-Fensters (ASR-spezifisch)</li>
            <li>Anzahl der Zustände, welche "Acoustic Events" repräsentieren</li>
        </ul>
    </dd>
    <dt><dfn>Classification Figure of Merit</dfn> (<dfn>CFM</dfn>, siehe [<a href="#ref-ham90" name="ref-ham90-anchor">Ham90</a>])</dt>
    <dd>
        $$E_{CFM}(w) = \sum_k \frac{\alpha}{1 + e^{-\beta \Delta_k + \gamma}}$$
        wobei
        <ul>
            <li>$k$: Klasse</li>
            <li>$\alpha, \beta, \gamma$: Hyperparameter</li>
            <li>$\Delta_k = o_t - o_k$: Differenz des wahren (true) Knotens und des anderen Knotens.</li>
        </ul>
    </dd>
</dl>

Speed-ups des Trainings sind möglich durch:

* Momentum
* Überspringen von bereits gut gelernten Beispielen
* Dynamische Anpassung der Lernrate <span markdown="0">$\eta$</span>
* Quickprop
* Gute Initialisierung (z.B. <span markdown="0">$w \sim U(- 4 \cdot \sqrt{\frac{6}{n_j + n_{j+1}}}, 4 \cdot \sqrt{\frac{6}{n_j + n_{j+1}}})$</span>)

Lernen kann getweakt werden:

* Den Betrag des Gradienten um eine kleine Konstante vergrößern (Folie 19+20)
* Fehlerfunktion anpassen
    * <abbr title="Mean Squared Error">MSE</abbr>
    * <a href="#dfn-cross-entropy">Cross-Entropy</a>
    * <abbr title="Classification Figure of Merit">CFM</abbr>
* Overfitting verhindern
    * Weight decay
    * Weight elimination
    * Optimal Brain Damage
    * Optimal Brain Surgeon
* Schrittweise Netzkonstruktion
    * Cascade Correlation
    * Meiosis Netzwerke
    * <abbr title="Automatic Structure Optimization">ASO</abbr>


### V14: DNN CV
Slide name: `V14_2015-06-10_DNN_CV .pdf`

<dl>
    <dt><a href="https://en.wikipedia.org/wiki/Scale-invariant_feature_transform"><dfn>SIFT</dfn></a> (<dfn>Scale-invariant feature transform</dfn>)</dt>
    <dd>Unter SIFT versteht man bestimmte Features in der Bildverarbeitung,
        welche invariant unter Skalierung sind.</dd>
    <dt><a href="https://en.wikipedia.org/wiki/Texton"><dfn>Texton</dfn></a> (siehe <a href="https://web.archive.org/web/20150608015715/http://vcla.stat.ucla.edu/old/Chengen_Research/texton.htm">UCLA</a>)</dt>
    <dd>Unter einem Texton versteht man grundlegende, kleine Features eines
        Bildes. Diese bilden die kleinsten als unterschiedlich wahrnehmbaren
        Einheiten.</dd>
    <dt><a href="https://en.wikipedia.org/wiki/Convolutional_neural_network"><dfn>Convolutional Neural Network</dfn></a> (<dfn>CNN</dfn>)</dt>
    <dd>Ein CNN ist ein neuronales Netzwerk, welches mindestens eine Schicht
        hat, welche die Parameter eines Kernels für eine Faltung lernt.</dd>
    <dt><dfn>Feature Map</dfn></dt>
    <dd>Im Kontext von CNNs versteht man unter einer Feature-Map die Ausgabe
        eines Kernels in einem Convolutional Layer.</dd>
</dl>

Facts:

* Pooling: Max, Mean, Probabilistic


### V15: Speech-Independence

Slide name: `V15_2015-06-17_Speech-Independence.pdf`


## Visualisierung von Netzen

Häufig wird die Architektur neuronaler Netze grafisch dargestellt. Dabei ist
mir Folgendes aufgefallen:

* Im Inneren von Neuronen wird die Aktivierungsfunktion "geplottet". Das heißt
  bei der Sigmoidfunktion wird etwas S-förmiges dargestellt, bei der
  sign-Funktion etwas Eckiges, bei ReLU ein horizontaler Strich gefolgt von
  einem Strich im 45-Grad-Winkel.
* Typischerweise ist der Input links (oder alternativ unten) und der Output
  rechts (oder alternativ oben)


## Interpretation of errors

<figure>
    <a href="../images/2016/02/2d-epochs-overfitting.png"><img src="../images/2016/02/2d-epochs-overfitting.png" alt="Training and Testing error over epochs" width="512" height="420" loading="lazy"></a>
    <figcaption>Figure 5: Training and Testing error over epochs. At some point overfitting happens.</figcaption>
</figure>

<figure>
    <a href="../images/2016/02/variance-bias.png"><img src="../images/2016/02/variance-bias.png" alt="Training and Testing error over training data" width="512" height="278" loading="lazy"></a>
    <figcaption>Figure 6: Training and Testing error over training data. At some point overfitting happens.</figcaption>
</figure>

If you have a problem with high variance (overfitting), you can get more
data, use fewer features, regularize more strongly or stop training earlier.

If you have a problem with high bias (underfitting), you should get better
features or a more powerful classifier.

Please note that Figure&nbsp;6 also gives you a feeling for how much new
training data will help you with your problem.


## <a name="activations"></a> Aktivierungsfunktionen

<table class="table" style="width:800px;">
  <thead>
    <tr>
        <th>Name</th>
        <th>Function <span markdown="0">$\varphi(x)$</span></th>
        <th>Range of values</th>
        <th>Differentiable</th>
        <th><span markdown="0">$\varphi'(x)$</span></th>
        <th>Layer</th>
        <th>Comment</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <td>Signum</td>
        <td><span markdown="0">$\varphi(x) = \begin{cases}+1 &\text{if } x > 0\\-1 &\text{if } x < 0\end{cases}$</span></td>
        <td style="text-align: center;"><span markdown="0">$\{-1, 1\}$</span></td>
        <td style="text-align: center;">Yes<br/>(except 0)</td>
        <td><span markdown="0">$\varphi'(x) = 0$</span></td>
        <td style="text-align: center;">No</td>
        <td>&nbsp;</td>
    </tr>
    <tr>
        <td>Heaviside Step function</td>
        <td><span markdown="0">$\varphi(x) = \begin{cases}+1 &\text{if } x > 0\\0 &\text{if } x < 0\end{cases}$</span></td>
        <td style="text-align: center;"><span markdown="0">$\{0, 1\}$</span></td>
        <td style="text-align: center;">Yes<br/>(except 0)</td>
        <td><span markdown="0">$\varphi'(x) = 0$</span></td>
        <td style="text-align: center;">No</td>
        <td>McCulloch-Pitts; Rosenblatt</td>
    </tr>
    <tr>
        <td>Sigmoid</td>
        <td><span markdown="0">$\varphi(x) = \frac{1}{1+e^{-x}}$</span></td>
        <td style="text-align: center;"><span markdown="0">$[0, 1]$</span></td>
        <td style="text-align: center;">Yes</td>
        <td><span markdown="0">$\varphi'(x) = \frac{e^x}{(e^x +1)^2}$</span></td>
        <td style="text-align: center;">No</td>
        <td>Smoothed version of the heaviside step function</td>
    </tr>
    <tr>
        <td><abbr title="Tangens Hyperbolicus">tanh</abbr></td>
        <td><span markdown="0">$\varphi(x) = \frac{e^x - e^{-x}}{e^x + e^{-x}} = \tanh(x)$</span></td>
        <td style="text-align: center;"><span markdown="0">$[-1, 1]$</span></td>
        <td style="text-align: center;">Yes</td>
        <td><span markdown="0">$\varphi'(x) = \text{sech}^2(x)$</span></td>
        <td style="text-align: center;">No</td>
        <td>Smoothed version of the signum function</td>
    </tr>
    <tr>
        <td><abbr title="Rectified Linear Unit">ReLU</abbr></td>
        <td><span markdown="0">$\varphi(x) = \max(0, x)$</span></td>
        <td style="text-align: center;"><span markdown="0">$[0, \infty)$</span></td>
        <td style="text-align: center;">Yes<br/>(except 0)</td>
        <td><span markdown="0">$\varphi'(x) = \begin{cases}1 &\text{if } x > 0\\0 &\text{if } x < 0\end{cases}$</span></td>
        <td style="text-align: center;">No</td>
        <td>Standard in CNNs</td>
    </tr>
    <tr>
        <td>Leaky ReLU</td>
        <td><span markdown="0">$\varphi(x) = \max(\alpha x, x)$</span> mit typischerweise <span markdown="0">$\alpha = 0.01$</span></td>
        <td style="text-align: center;"><span markdown="0">$(-\infty, +\infty)$</span></td>
        <td style="text-align: center;">Yes<br/>(except 0)</td>
        <td><span markdown="0">$\varphi'(x) = \begin{cases}1 &\text{if } x > 0\\\alpha &\text{if } x < 0\end{cases}$</span></td>
        <td style="text-align: center;">No</td>
        <td>Fixes the dying ReLU problem<sup>[<a href="http://datascience.stackexchange.com/q/5706/8820">1</a>]</sup></td>
    </tr>
    <tr>
        <td>Softplus</td>
        <td><span markdown="0">$\varphi(x) = \log(e^x + 1)$</span></td>
        <td style="text-align: center;"><span markdown="0">$(0, \infty)$</span></td>
        <td style="text-align: center;">Yes</td>
        <td><span markdown="0">$\varphi'(x) = \frac{e^x}{e^x + 1}$</span></td>
        <td style="text-align: center;">No</td>
        <td>Smoothed ReLU</td>
    </tr>
    <tr>
        <td><abbr title="Exponential Linear Unit">ELU</abbr></td>
        <td><span markdown="0">$\varphi(\mathbf{x}) = \begin{cases}x &\text{if } x > 0\\\alpha (e^x - 1) &\text{otherwise}\end{cases}$</span></td>
        <td style="text-align: center;"><span markdown="0">$(-\infty, +\infty)$</span></td>
        <td style="text-align: center;">Yes</td>
        <td><span markdown="0">$\varphi'(x) = \begin{cases}1 &\text{if } x > 0\\\alpha e^x &\text{otherwise}\end{cases}$</span></td>
        <td style="text-align: center;">No</td>
        <td>&nbsp;</td>
    </tr>
    <tr>
        <td><a href="../softmax/">Softmax</a></td>
        <td><span markdown="0">$o(\mathbf{z})_j = \frac{e^{z_j}}{\sum_{k=1}^K e^{z_k}}$</span></td>
        <td style="text-align: center;"><span markdown="0">$[0, 1]^K$</span></td>
        <td style="text-align: center;">Yes</td>
        <td>differentiable</td>
        <td style="text-align: center;">Yes</td>
        <td>Standard for classification problems as the output can be interpreted as a probability distribution.</td>
    </tr>
    <tr>
        <td>Maxout</td>
        <td><span markdown="0">$o(\mathbf{z}) = \max_{z \in \mathbf{z}} z$</span></td>
        <td style="text-align: center;"><span markdown="0">$(-\infty, +\infty)$</span></td>
        <td style="text-align: center;">No</td>
        <td style="text-align: center;">-</td>
        <td style="text-align: center;">Yes</td>
        <td>&nbsp;</td>
    </tr>
  </tbody>
</table>

See also:

<ul>
    <li>Bing Xu, Naiyan Wang, Tianqi Chen, Mu Li: <a href="http://arxiv.org/abs/1505.00853">Empirical Evaluation of Rectified Activations in Convolutional Network</a>. arxiv, 2015</li>
    <li>Djork-Arné Clevert, Thomas Unterthiner, Sepp Hochreiter: <a href="http://arxiv.org/abs/1511.07289">Fast and Accurate Deep Network Learning by Exponential Linear Units (ELUs)</a>. arxiv, 2015.</li>
</ul>


## <a name="topology-learning"></a> Topology Learning

**Growing approaches**

* Fahlman, Lebiere: [The Cascade-Correlation Learning Architecture](https://proceedings.neurips.cc/paper_files/paper/1989/hash/69adc1e107f7f7d035d7baf04342e1ca-Abstract.html). 1989.
* Hanson: [Meiosis Networks](https://proceedings.neurips.cc/paper_files/paper/1989/hash/705f2172834666788607efbfca35afb3-Abstract.html). 1990.
* Côté, Larochelle: [An Infinite Restricted Boltzmann Machine](http://arxiv.org/abs/1502.02476). 2015

**Pruning approaches**

* Le Cun, Denker, Solla: [Optimal Brain Damage](http://yann.lecun.com/exdb/publis/pdf/lecun-90b.pdf). 1989.
* Hassibi, Stork: [Optimal Brain Surgeon and General Network Pruning](http://ee.caltech.edu/Babak/pubs/conferences/00298572.pdf). 1993.

**Genetic Approaches**

* [NEAT](https://www.cs.ucf.edu/~kstanley/neat.html)
* [HyperNEAT](https://web.archive.org/web/20150428225232/http://eplex.cs.ucf.edu/hyperNEATpage/)

See also:

* Reddit: [Interesting papers on learning automatically learning neural network topology](https://www.reddit.com/r/MachineLearning/comments/44ld5c/interesting_papers_on_learning_automatically/)




## <a name="einordnung"></a> Einordnung

Neuronale Netze kann man durch folgende Kriterien miteinander vergleichen:

* **Deterministisch / Stochastisch**: Ist die Aktivierung der Neuronen
  stochastisch oder deterministisch?
* **Inferenz**: Feed-Forward oder Rekurrent? Wie funktioniert die Auswertung?
* **Training**: Wie lernt man?
* **Verwendung**: Wo wird das Netzwerk typischerweise eingesetzt?

<table class="table" style="width:800px;">
  <thead>
    <tr>
        <th style="width: 180px;">Netzwerk</th>
        <th>Deterministisch</th>
        <th>Inferenz</th>
        <th>Training</th>
        <th>Verwendung</th>
    </tr>
  </thead>
  <tbody>
    <tr>
        <th>McCulloch-Pitts Neuron</th>
        <td style="text-align: center;">Yes</td>
        <td>Feed-Forward</td>
        <td>Supervised</td>
        <td>Classification of linearly separable data</td>
    </tr>
    <tr>
        <th>Rosenblatt Perceptron</th>
        <td style="text-align: center;">Yes</td>
        <td>Feed-Forward</td>
        <td>Supervised</td>
        <td>Classification of linearly separable data</td>
    </tr>
    <tr>
        <th>Multilayer Perceptron</th>
        <td style="text-align: center;">Yes</td>
        <td>Feed-Forward</td>
        <td>Supervised (Backpropagation)</td>
        <td>Classification</td>
    </tr>
    <tr>
        <th><abbr title="Convolutional Neural Networks">CNN</abbr></th>
        <td style="text-align: center;">Yes</td>
        <td>Feed-Forward</td>
        <td>Supervised (Backpropagation + weight sharing)</td>
        <td>Computer Vision</td>
    </tr>
    <tr>
        <th><abbr title="Time Delay Neural Networks">TDNNs</abbr></th>
        <td style="text-align: center;">Yes</td>
        <td>Feed-Forward</td>
        <td>Supervised (Backpropagation + weight sharing)</td>
        <td><abbr title="Automatic Speech Recognition">ASR</abbr></td>
    </tr>
    <tr>
        <th><abbr title="Long Short-Term Memory">LSTM</abbr></th>
        <td style="text-align: center;">Yes</td>
        <td>Recurrent</td>
        <td><abbr title="Backpropagation Through Time">BPTT</abbr></td>
        <td>Mapping sequences (Generating texts, machine translation)</td>
    </tr>
    <tr>
        <th><abbr title="Self-Organizing Maps">SOMs</abbr></th>
        <td style="text-align: center;">Yes</td>
        <td>Feed-Forward</td>
        <td>Unsupervised (competitive learning)</td>
        <td>Visualisierung / Dimensionalitätsreduktion: Mapping of high-dimensional data on 2D; <abbr title="Content-Based Image Retrieval">CBIR</abbr>; TSP</td>
    </tr>
    <tr>
        <th>Hopfield networks</th>
        <td style="text-align: center;">Yes</td>
        <td>Recurrent</td>
        <td>Unsupervised (Hebbsche Lernregel)</td>
        <td>Associative memories, <a href="http://perso.ens-lyon.fr/eric.thierry/Graphes2010/alice-julien-laferriere.pdf">travelling salesman</a></td>
    </tr>
    <tr>
        <th><a href="https://en.wikipedia.org/wiki/Helmholtz_machine">Helmholtz machines</a></th>
        <td>stochastic</td>
        <td>Feed-Forward: a bottom-up recognition network approximates the posterior, a top-down generative network generates data</td>
        <td><a href="https://en.wikipedia.org/wiki/Wake-sleep_algorithm">wake-sleep algorithm</a></td>
        <td>Unsupervised learning of generative models; precursor of variational autoencoders</td>
    </tr>
    <tr>
        <th>Boltzmann machines</th>
        <td>stochastic</td>
        <td>Simulated Annealing</td>
        <td><a href="http://www.cs.toronto.edu/~rsalakhu/papers/bm.pdf">Annealed Importance Sampling</a></td>
        <td>(not used)</td>
    </tr>
    <tr>
        <th><abbr title="Restricted Boltzmann Machines">RBMs</abbr></th>
        <td>stochastic</td>
        <td><span markdown="0">$p(h_j=1|x) = \text{sigmoid}(b_{v,j} + W_j x)$</span><br/>
            <span markdown="0">$p(x_k=1|h) = \text{sigmoid}(b_{h,k} + h^T W_k)$</span></td>
        <td><a href="#contrastive-divergence">Contrastive Divergence</a>&nbsp;(CD-$k$)</td>
        <td><a href="http://www.cs.toronto.edu/~rsalakhu/papers/rbmcf.pdf">Collaborative Filtering</a></td>
    </tr>
  </tbody>
</table>


## <a name="lr-scheduling"></a> Learning Rate Scheduling

* Fixed: The learning rate doesn't change. This is the standard stochastic
  gradient descent algorithm.
* <a href="#rprop">RProp</a>
* RMSProp (Root Mean Square Propagation): [Slides](http://www.cs.toronto.edu/~tijmen/csc321/slides/lecture_slides_lec6.pdf)
* <a href="#exponential-decay-lr">Exponential Decay Learning Rate</a>
* <a href="#newbob">Newbob</a>
* <a href="#performance-scheduling">Performance Scheduling</a>
* <a href="#adagrad">AdaGrad</a>

There are a couple of publications which deal with LR scheduling:

* [Note on Learning Rate Schedules for Stochastic Optimization ](https://proceedings.neurips.cc/paper_files/paper/1990/hash/18d8042386b79e2c279fd162df0205c8-Abstract.html)
* [No More Pesky Learning Rates](https://arxiv.org/pdf/1206.1106.pdf)
* [Optimizing Gradient Descent](https://web.archive.org/web/20160123013532/http://sebastianruder.com/optimizing-gradient-descent/)

I'm not too sure, but I think <a href="#momentum">momentum</a> is not a
learning rate scheduling algorithm.

See also:

* [What is `lr_policy` in Caffe?](http://stackoverflow.com/a/33711600/562769)
* [Visualizing Optimization Algos](http://imgur.com/a/Hqolp) [2](http://imgur.com/s25RsOr) on imgur.com by [Alec Radford](https://www.reddit.com/r/MachineLearning/comments/2gopfa/visualizing_gradient_optimization_techniques/cklhott)


## Prüfungsfragen

<details class="question">
<summary>Was ist der Unterschied zwischen Backpropagation und Gradient descent?</summary>
<div class="answer">
Backpropagation ist ein geschicktes Verfahren, um den Gradienten für den
Gradientenabstieg zu berechnen. Dabei wird vermieden, Berechnungen mehrfach
durchzuführen.
</div>
</details>

<details class="question">
<summary>Welche Typen von Neuronalen Netzen gibt es?</summary>
<div class="answer">
Siehe <a href="#einordnung">Einordnung</a>
</div>
</details>

<details class="question">
<summary>Welche Aktivierungsfunktionen gibt es?</summary>
<div class="answer">
Siehe <a href="#activations">Übersicht</a>
</div>
</details>

<details class="question">
<summary>Welche Aktivierungsfunktionen machen bei einem einzelnen Perzeptron keinen Sinn?</summary>
<div class="answer">
Softmax wegen der Normierung; Maxout
</div>
</details>

<details class="question">
<summary>Welche Aktivierungsfunktion macht in einem MLP keinen Sinn?</summary>
<div class="answer">
Nur lineare, da insgesamt eine lineare Funktion herauskommt.
</div>
</details>

<details class="question">
<summary>Wofür kann man neuronale Netze einsetzen?</summary>
<div class="answer">
Klassifikation, <a href="http://datascience.stackexchange.com/q/9495/8820">Funktionsapproximation</a>, Encoding, Dimensionalitätsreduktion,
Assoziativspeicher
</div>
</details>

<details class="question">
<summary>Welche Möglichkeiten zur Regularisierung gibt es?</summary>
<div class="answer">
L1, L2, Dropout, Weight Decay
</div>
</details>

<details class="question">
<summary>Wie kann der Standard Gradient descent Algorithmus angepasst werden, um den Lernvorgang zu beschleunigen?</summary>
<div class="answer">
Momentum, Exponential Decay Learning Rate, Performance Scheduling,
Newbob, AdaGrad, RProp
</div>
</details>

<details class="question">
<summary>Welche Alternativen zu standard Gradient Descent gibt es?</summary>
<div class="answer">
Quickprop, (L-)BFGS, Conjugate Gradient, Quasi-Newton-Verfahren (vgl. <a href="https://www.reddit.com/r/MachineLearning/comments/4582s0/overview_of_optimization_algorithms/">Reddit</a>, <a href="../optimization-basics/">Optimization Basics</a>).
</div>
</details>

<details class="question">
<summary>Wie kann man Netztopologien aufbauen?</summary>
<div class="answer">
Meiosis, Cascade Correlation, Optimal Brain Damage / Surgeon (vgl. <a href="https://www.reddit.com/r/MachineLearning/comments/44ld5c/interesting_papers_on_learning_automatically/">Reddit</a>).
</div>
</details>


## Material und Links

* StackExchange
  * ✓ [What is the difference in Bayesian estimate and maximum likelihood estimate?](http://stats.stackexchange.com/q/74082/25741)
  * ✓ [Can k-means clustering get shells as clusters?](http://datascience.stackexchange.com/q/9172/8820)
  * [How is the Schwarz Criterion defined?](http://datascience.stackexchange.com/q/9177/8820)
  * [Are there studies which examine dropout vs other regularizations?](http://datascience.stackexchange.com/q/9195/8820)
  * [How do subsequent convolution layers work?](http://datascience.stackexchange.com/q/9175/8820)
  * ✓ [Is Maxout the same as max pooling?](http://datascience.stackexchange.com/q/9212/8820)
  * [What is $\alpha \sin(\theta) + \beta \frac{d \theta}{d t}$ in the inverted pole problem?](http://robotics.stackexchange.com/q/8617/11257)
  * ✓ [(Why) do activation functions have to be monotonic?](http://datascience.stackexchange.com/q/9233/8820)
  * [The cross-entropy error function in neural networks](http://datascience.stackexchange.com/q/9302/8820)
  * [What is the “dying ReLU” problem in neural networks?](http://datascience.stackexchange.com/q/5706/8820) and [How does rectilinear activation function solve the vanishing gradient problem in neural networks?](http://stats.stackexchange.com/q/176794/25741)
* [Visualizing Optimization Algos](http://imgur.com/a/Hqolp) [2](http://imgur.com/s25RsOr) on imgur.com by [Alec Radford](https://www.reddit.com/r/MachineLearning/comments/2gopfa/visualizing_gradient_optimization_techniques/cklhott)
* [Skript von Marvin Ritter](https://web.archive.org/web/20180611145301/https://github.com/Marvin182/NeuralNets)
* [Machine Learning 1](../machine-learning-1-course/) und [Machine Learning 2](../machine-learning-2-course/) am KIT
* Coursera: [Neural Networks for Machine Learning](https://class.coursera.org/neuralnets-2012-001/lecture) by Geoffrey Hinton


## Literatur

* [<a name="ref-mit97">Mit97</a>] T. Mitchell.
  Machine Learning. McGraw-Hill, 1997.
* [<a href="#ref-hop82-anchor" name="ref-hop82">Hop82</a>] J. J. Hopfield.
  [Neural networks and physical systems with emergent collective computational abilities](http://www.pnas.org/content/79/8/2554.full.pdf) in Proceedings of the national academy of sciences, 1982.
* [<a href="#ref-kri05-anchor" name="ref-kri05">Kri05</a>] D. Kriesel.
  [Neuronale Netze](http://www.dkriesel.com/_media/science/neuronalenetze-de-zeta2-2col-dkrieselcom.pdf). 2005.
* [<a href="#ref-bod93-anchor" name="ref-bod93">Bod93</a>] U. Bodenhausen und A. Waibel.
  [Tuning by doing: Flexibility through automatic structure optimization](https://web.archive.org/web/20190810210602/http://isl.anthropomatik.kit.edu/cmu-kit/downloads/tuning_by_Doing_Flexibility_through_automatic_structure_optimization(1).pdf) in Third European Conference on Speech Communication and Technology, 1993.
* [<a href="#ref-haf92-anchor" name="ref-haf92">Haf92</a>] P. Haffner und A. Waibel.
  [Multi-state time delay networks for continuous speech recognition](https://web.archive.org/web/20190810210612/http://isl.anthropomatik.kit.edu/downloads/0135_Kopie_.pdf) in Advances in neural information processing systems, 1992.
* [<a href="#ref-ham90-anchor" name="ref-ham90">Ham90</a>] J. Hampshire and A. Waibel.
  A Novel Objective Function for Improved Phoneme Recognition Using Time Delay Neural Networks. IEEE Transactions on Neural Networks, 1990.


## Vorlesungsempfehlungen

Folgende Vorlesungen sind ähnlich:

* [Analysetechniken großer Datenbestände](../analysetechniken-grosser-datenbestaende/)
* [Informationsfusion](../informationsfusion/)
* [Machine Learning 1](../machine-learning-1-course/)
* [Machine Learning 2](../machine-learning-2-course/)
* [Mustererkennung](../mustererkennung-klausur/)
* **Neuronale Netze**
* [Lokalisierung Mobiler Agenten](../lma/)
* [Probabilistische Planung](../probabilistische-planung/)


## Übungsbetrieb

Übungsblätter sind freiwillig.


## Termine und Klausurablauf

**Datum**: nach Terminvereinbarung<br/>
**Ort**: <a href="https://www.kit.edu/campusplan/">Gebäude 50.20</a><br/>
**Übungsschein**: gibt es nicht<br/>
**Bonuspunkte**: gibt es nicht<br/>
**Erlaubte Hilfsmittel**: keine
