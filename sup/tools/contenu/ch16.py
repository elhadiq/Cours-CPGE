# -*- coding: utf-8 -*-
"""Chapitre 16 — Bibliotheques mathematiques."""

S1 = r'''
<p>Reecrire une racine carree ou un generateur aleatoire serait a la fois inutile et moins fiable
que d'utiliser la bibliotheque standard. Savoir <em>quel</em> module contient <em>quelle</em>
fonction, et connaitre leurs pieges, fait partie du bagage de base.</p>

<div class="box def"><span class="box-title">Definition — Module</span>
<p>Un <strong>module</strong> est un fichier Python contenant des definitions reutilisables. Un
<strong>paquet</strong> est un ensemble de modules. La <em>bibliotheque standard</em> est
l'ensemble des modules livres avec Python.</p></div>

<h3>Les quatre formes d'importation</h3>
<pre><code class="language-python">import math                       # 1. le module entier
math.sqrt(2)                      #    acces qualifie : math.sqrt

from math import sqrt, pi         # 2. quelques noms
sqrt(2)                           #    acces direct

import numpy as np                # 3. avec un alias
np.array([1, 2])

from math import *                # 4. TOUT : A EVITER
sqrt(2)</code></pre>
<div class="box warn"><span class="box-title">Pourquoi eviter <code>from ... import *</code></span>
<pre><code class="language-python">from math import *
from numpy import *
sqrt([1, 4, 9])      # laquelle des deux sqrt ? La derniere importee ecrase la premiere.</code></pre>
<p>Cette forme pollue l'espace de noms, masque silencieusement des fonctions et rend le code
illisible : on ne sait plus d'ou vient un nom. Les formes 1 a 3 sont les seules acceptables.</p></div>

<div class="box tip"><span class="box-title">Ou placer les imports</span>
<p>Toujours en <strong>tete de fichier</strong>, jamais dans une fonction (sauf cas
particuliers). Un import est peu couteux apres le premier appel — Python conserve les modules
charges dans <code>sys.modules</code> — mais le placer en tete documente les dependances.</p></div>

<h3>Le module <code>math</code></h3>
<table>
<thead><tr><th>Categorie</th><th>Fonctions</th></tr></thead>
<tbody>
<tr><td>Constantes</td><td><code>pi</code>, <code>e</code>, <code>tau</code>,
    <code>inf</code>, <code>nan</code></td></tr>
<tr><td>Puissances</td><td><code>sqrt</code>, <code>pow</code>, <code>exp</code>,
    <code>log</code>, <code>log2</code>, <code>log10</code></td></tr>
<tr><td>Trigonometrie</td><td><code>sin</code>, <code>cos</code>, <code>tan</code>,
    <code>asin</code>, <code>acos</code>, <code>atan</code>, <code>atan2</code></td></tr>
<tr><td>Hyperboliques</td><td><code>sinh</code>, <code>cosh</code>, <code>tanh</code></td></tr>
<tr><td>Arrondis</td><td><code>floor</code>, <code>ceil</code>, <code>trunc</code>,
    <code>fabs</code></td></tr>
<tr><td>Arithmetique</td><td><code>factorial</code>, <code>gcd</code>, <code>lcm</code>,
    <code>comb</code>, <code>perm</code>, <code>isqrt</code></td></tr>
<tr><td>Angles</td><td><code>degrees</code>, <code>radians</code>, <code>hypot</code></td></tr>
<tr><td>Tests</td><td><code>isclose</code>, <code>isnan</code>, <code>isinf</code>,
    <code>isfinite</code></td></tr>
</tbody></table>

<pre><code class="language-python">from math import *

sqrt(16)              # 4.0     (toujours un flottant)
16 ** 0.5             # 4.0     (equivalent)
isqrt(17)             # 4       racine ENTIERE, exacte meme sur de grands entiers
log(100, 10)          # 2.0     logarithme en base 10
log(e)                # 1.0     logarithme NEPERIEN par defaut
factorial(20)         # 2432902008176640000  (exact, entier)
gcd(12, 18)           # 6
comb(10, 3)           # 120     coefficient binomial exact
hypot(3, 4)           # 5.0     sqrt(x^2 + y^2), sans debordement</code></pre>

<div class="box warn"><span class="box-title">Les angles sont en RADIANS</span>
<pre><code class="language-python">sin(30)               # -0.988...  : 30 RADIANS, pas 30 degres !
sin(radians(30))      # 0.4999999999999999  ~ 1/2
degrees(pi)           # 180.0</code></pre>
<p>Et noter que \(\sin(\pi/6)\) ne donne pas exactement 0,5 : les flottants approchent \(\pi\).
Ne jamais tester <code>sin(radians(30)) == 0.5</code>, mais
<code>isclose(sin(radians(30)), 0.5)</code>.</p></div>

<div class="box prop"><span class="box-title">Domaines de definition</span>
<pre><code class="language-python">sqrt(-1)              # ValueError: math domain error
log(0)                # ValueError: math domain error
1 / 0                 # ZeroDivisionError
1.0 / 0.0             # ZeroDivisionError  (Python, contrairement a IEEE 754 pur)
float("inf")          # inf : la valeur infinie existe et se manipule
inf - inf             # nan : "not a number"
nan == nan            # False !  nan n'est egal a rien, pas meme a lui-meme
isnan(nan)            # True : la SEULE facon de tester</code></pre>
<p>Le module <code>cmath</code> fournit les memes fonctions sur les complexes :
<code>cmath.sqrt(-1)</code> vaut <code>1j</code>.</p></div>

<h3>Precision et fonctions robustes</h3>
<pre><code class="language-python">from math import expm1, log1p, fsum, isclose

exp(1e-10) - 1        # 1.000000082740371e-10   : perte de precision
expm1(1e-10)          # 1.00000000005e-10       : exact

log(1 + 1e-15)        # 1.1102230246251565e-15  : imprecis
log1p(1e-15)          # 9.999999999999995e-16   : exact

sum([0.1] * 10)       # 0.9999999999999999
fsum([0.1] * 10)      # 1.0  : sommation compensee exacte

isclose(0.1 + 0.2, 0.3)                    # True
isclose(1e10, 1e10 + 1, rel_tol=1e-9)      # True
0.1 + 0.2 == 0.3                           # False</code></pre>
<p><code>expm1(x)</code> calcule \(e^x - 1\) et <code>log1p(x)</code> calcule \(\ln(1+x)\) sans
la cancellation catastrophique qui survient quand \(x\) est petit. Ces fonctions existent
precisement pour cela.</p>
'''

S2 = r'''
<h3>Le module <code>random</code></h3>
<div class="box def"><span class="box-title">Generateur pseudo-aleatoire</span>
<p>Un ordinateur deterministe ne produit pas de hasard : il calcule une suite
<strong>pseudo-aleatoire</strong>, entierement determinee par un etat initial appele
<em>graine</em> (seed). Python utilise le <em>Mersenne Twister</em>, de periode
\(2^{19937}-1\), dont les proprietes statistiques sont excellentes.</p></div>

<pre><code class="language-python">import random

random.random()                  # flottant uniforme dans [0, 1[
random.uniform(2, 5)             # flottant uniforme dans [2, 5]
random.randint(1, 6)             # entier dans [1, 6]  : les DEUX bornes incluses
random.randrange(6)              # entier dans [0, 5]  : borne haute EXCLUE
random.choice([1, 2, 3])         # un element au hasard
random.choices([1,2,3], k=5)     # 5 tirages AVEC remise
random.sample([1,2,3,4], 2)      # 2 tirages SANS remise
random.shuffle(t)                # melange t EN PLACE, renvoie None
random.gauss(0, 1)               # loi normale N(0, 1)
random.expovariate(2)            # loi exponentielle de parametre 2</code></pre>

<div class="box warn"><span class="box-title">Deux pieges d'intervalle</span>
<p><code>randint(a, b)</code> inclut \(b\), <code>randrange(a, b)</code> l'exclut. C'est une
incoherence historique de l'API : <code>randint</code> suit la convention mathematique,
<code>randrange</code> celle de <code>range</code>. Verifier a chaque usage.</p>
<p><code>shuffle</code> modifie en place et renvoie <code>None</code> : ecrire
<code>t = random.shuffle(t)</code> detruit la liste.</p></div>

<div class="box tip"><span class="box-title">La graine : reproductibilite</span>
<pre><code class="language-python">random.seed(42)
print([random.randint(1, 100) for _ in range(5)])   # [82, 15, 4, 95, 36]
random.seed(42)
print([random.randint(1, 100) for _ in range(5)])   # [82, 15, 4, 95, 36] : IDENTIQUE</code></pre>
<p>Fixer la graine rend une simulation <strong>reproductible</strong> : indispensable pour
deboguer, comparer deux algorithmes sur les memes donnees, ou publier un resultat verifiable.
Sans <code>seed</code>, Python initialise a partir de l'horloge et de l'entropie systeme.</p></div>

<div class="box warn"><span class="box-title">Ne jamais utiliser <code>random</code> pour la securite</span>
<p>Le Mersenne Twister n'est pas cryptographiquement sur : observer 624 sorties consecutives
suffit a reconstituer l'etat interne et a predire toute la suite. Pour des mots de passe, des
jetons ou des cles, utiliser le module <code>secrets</code>.</p></div>

<h3>Simulation et methode de Monte-Carlo</h3>
<div class="box method"><span class="box-title">Principe</span>
<p>Estimer une quantite deterministe (une aire, une probabilite, une integrale) en simulant un
grand nombre d'experiences aleatoires et en utilisant la <strong>loi des grands nombres</strong>.
L'erreur decroit en \(O(1/\sqrt N)\) : gagner une decimale demande 100 fois plus de tirages.</p></div>

<pre><code class="language-python">import random
from math import sqrt, pi

def estime_pi(n):
    """Estime pi par tirages uniformes dans le carre [0,1]^2."""
    dedans = 0
    for _ in range(n):
        x, y = random.random(), random.random()
        if x*x + y*y &lt;= 1:
            dedans += 1
    return 4 * dedans / n

random.seed(0)
for n in (10**3, 10**4, 10**5, 10**6):
    e = estime_pi(n)
    print(f"n = {n:&gt;8} : pi ~ {e:.5f}, erreur {abs(e - pi):.5f}, "
          f"1/sqrt(n) = {1/sqrt(n):.5f}")</code></pre>
<pre><code>n =     1000 : pi ~ 3.16800, erreur 0.02641, 1/sqrt(n) = 0.03162
n =    10000 : pi ~ 3.14840, erreur 0.00681, 1/sqrt(n) = 0.01000
n =   100000 : pi ~ 3.14172, erreur 0.00013, 1/sqrt(n) = 0.00316
n =  1000000 : pi ~ 3.14117, erreur 0.00042, 1/sqrt(n) = 0.00100</code></pre>
<p><strong>Justification.</strong> Le quart de disque a pour aire \(\pi/4\) et le carre unite pour
aire 1. La probabilite qu'un point uniforme tombe dans le quart de disque vaut donc \(\pi/4\). Si
\(X_i\) vaut 1 quand le \(i\)-ieme point est dedans, la loi des grands nombres donne
\(\frac1n\sum X_i \to \pi/4\) presque surement. Le theoreme central limite precise l'erreur :
\(\sqrt n\bigl(\frac{4}{n}\sum X_i - \pi\bigr)\) converge en loi vers une gaussienne, d'ou une
erreur typique en \(\Theta(1/\sqrt n)\).</p>

<div class="viz" id="viz-mc">
<div class="viz-title">Monte-Carlo : estimation de \(\pi\)</div>
<div class="viz-controls" style="border-top:none;padding-top:0;margin-top:0">
  <button class="primary" id="mc-100">+100 points</button>
  <button id="mc-1000">+1000 points</button>
  <button id="mc-reset">Reinitialiser</button>
  <span class="viz-step-counter" id="mc-count">0 point</span>
</div>
<div class="viz-stage" id="mc-stage" style="min-height:280px;align-items:center"></div>
<div class="viz-status" id="mc-msg">Ajouter des points pour voir l'estimation converger.</div>
</div>

<script>
(function () {
  var T = 260, pts = [], dedans = 0;
  var stage = document.getElementById("mc-stage");
  var msg = document.getElementById("mc-msg");
  var cnt = document.getElementById("mc-count");

  function render() {
    var s = '<svg viewBox="0 0 ' + T + ' ' + T + '" width="' + T + '" height="' + T +
            '" xmlns="http://www.w3.org/2000/svg">';
    s += '<rect x="0" y="0" width="' + T + '" height="' + T +
         '" fill="none" stroke="var(--color-rule)" stroke-width="2"/>';
    s += '<path d="M 0 ' + T + ' A ' + T + ' ' + T + ' 0 0 1 ' + T +
         ' 0" fill="none" stroke="var(--primary)" stroke-width="2"/>';
    pts.forEach(function (p) {
      s += '<circle cx="' + (p[0] * T).toFixed(1) + '" cy="' + ((1 - p[1]) * T).toFixed(1) +
           '" r="1.7" fill="' + (p[2] ? "var(--viz-ok)" : "var(--viz-bad)") + '" opacity="0.75"/>';
    });
    stage.innerHTML = s + "</svg>";
  }

  function ajoute(n) {
    for (var i = 0; i < n; i++) {
      var x = Math.random(), y = Math.random();
      var d = (x * x + y * y <= 1);
      if (d) dedans++;
      if (pts.length < 4000) pts.push([x, y, d]);
      else pts[Math.floor(Math.random() * pts.length)] = [x, y, d];
    }
    total += n;
    var est = 4 * dedans / total;
    render();
    cnt.textContent = total + " point(s)";
    msg.textContent = dedans + " points dans le quart de disque sur " + total +
      ".  pi ~ 4 x " + dedans + "/" + total + " = " + est.toFixed(5) +
      "   (erreur " + Math.abs(est - Math.PI).toFixed(5) +
      ", ordre de grandeur attendu " + (1 / Math.sqrt(total)).toFixed(5) + ")";
  }

  var total = 0;
  document.getElementById("mc-100").onclick = function () { ajoute(100); };
  document.getElementById("mc-1000").onclick = function () { ajoute(1000); };
  document.getElementById("mc-reset").onclick = function () {
    pts = []; dedans = 0; total = 0; render();
    cnt.textContent = "0 point";
    msg.textContent = "Reinitialise.";
  };
  render();
})();
</script>
'''

S3 = r'''
<h3>Autres modules utiles</h3>
<table>
<thead><tr><th>Module</th><th>Usage</th><th>Exemple</th></tr></thead>
<tbody>
<tr><td><code>statistics</code></td><td>statistiques descriptives</td>
    <td><code>mean</code>, <code>median</code>, <code>stdev</code>, <code>mode</code></td></tr>
<tr><td><code>fractions</code></td><td>rationnels exacts</td>
    <td><code>Fraction(1,3) + Fraction(1,6)</code></td></tr>
<tr><td><code>decimal</code></td><td>decimaux a precision arbitraire</td>
    <td>calculs financiers</td></tr>
<tr><td><code>itertools</code></td><td>combinatoire</td>
    <td><code>permutations</code>, <code>combinations</code>, <code>product</code></td></tr>
<tr><td><code>functools</code></td><td>outils fonctionnels</td>
    <td><code>reduce</code>, <code>lru_cache</code></td></tr>
<tr><td><code>collections</code></td><td>structures</td>
    <td><code>Counter</code>, <code>deque</code>, <code>defaultdict</code></td></tr>
<tr><td><code>time</code></td><td>mesure de temps</td><td><code>perf_counter</code></td></tr>
<tr><td><code>cmath</code></td><td>fonctions complexes</td><td><code>cmath.sqrt(-1)</code></td></tr>
</tbody></table>

<pre><code class="language-python">import statistics as st
notes = [12, 15, 9, 18, 11, 15]
st.mean(notes)         # 13.333333333333334
st.median(notes)       # 13.5
st.mode(notes)         # 15
st.stdev(notes)        # 3.2659863237109041   (ecart-type d'ECHANTILLON, n-1)
st.pstdev(notes)       # 2.9814426348136544   (ecart-type de POPULATION, n)</code></pre>
<div class="box warn"><span class="box-title">Echantillon ou population ?</span>
<p><code>stdev</code> divise par \(n-1\) (estimateur sans biais de la variance d'une population a
partir d'un echantillon), <code>pstdev</code> divise par \(n\) (ecart-type de la population
complete). Choisir selon que les donnees sont un echantillon ou la population entiere.</p></div>

<pre><code class="language-python">from fractions import Fraction

Fraction(1, 3) + Fraction(1, 6)      # Fraction(1, 2)  : EXACT
1/3 + 1/6                            # 0.49999999999999994  : approche
Fraction(0.1)                        # Fraction(3602879701896397, 36028797018963968)
Fraction("0.1")                      # Fraction(1, 10)  : depuis une CHAINE, exact
sum(Fraction(1, k) for k in range(1, 11))   # Fraction(7381, 2520) : H_10 exact</code></pre>

<pre><code class="language-python">from itertools import permutations, combinations, product, accumulate

list(permutations([1,2,3]))           # les 6 permutations
list(combinations([1,2,3,4], 2))      # les 6 paires
list(product([0,1], repeat=3))        # les 8 triplets binaires
list(accumulate([1,2,3,4]))           # [1, 3, 6, 10] : sommes prefixes</code></pre>

<h3>Ecrire son propre module</h3>
<pre><code class="language-python"># fichier geometrie.py
"""Fonctions de geometrie plane."""
from math import pi, hypot

def aire_disque(r):
    """Aire d'un disque de rayon r &gt;= 0."""
    return pi * r * r

def distance(a, b):
    """Distance euclidienne entre deux points (x, y)."""
    return hypot(a[0] - b[0], a[1] - b[1])

if __name__ == "__main__":
    # ce bloc n'est execute QUE si le fichier est lance directement,
    # pas s'il est importe. Ideal pour les tests.
    assert abs(aire_disque(1) - pi) &lt; 1e-12
    assert distance((0, 0), (3, 4)) == 5.0
    print("tests de geometrie : ok")</code></pre>
<pre><code class="language-python"># dans un autre fichier
import geometrie
geometrie.aire_disque(2)

from geometrie import distance
distance((0,0), (1,1))</code></pre>
<div class="box tip"><span class="box-title">Le bloc <code>if __name__ == "__main__":</code></span>
<p>Quand un fichier est execute directement, la variable <code>__name__</code> vaut
<code>"__main__"</code> ; quand il est importe, elle vaut le nom du module. Ce test permet de
placer les tests et le programme principal dans le meme fichier que les fonctions, sans qu'ils
s'executent a l'import. C'est une convention universelle en Python.</p></div>

<div class="keypoints">
<h3>L'essentiel du chapitre</h3>
<ul>
<li>Importer avec <code>import m</code>, <code>from m import f</code> ou
<code>import m as alias</code> ; jamais <code>from m import *</code>.</li>
<li>Les fonctions trigonometriques travaillent en <strong>radians</strong>.</li>
<li><code>math.isclose</code> pour comparer des flottants, <code>math.isnan</code> pour tester
<code>nan</code>.</li>
<li><code>randint(a,b)</code> inclut \(b\), <code>randrange(a,b)</code> l'exclut ;
<code>shuffle</code> modifie en place.</li>
<li><code>random.seed(k)</code> rend une simulation reproductible.</li>
<li>Monte-Carlo : erreur en \(O(1/\sqrt N)\), donc convergence lente mais insensible a la
dimension.</li>
<li><code>if __name__ == "__main__":</code> pour separer bibliotheque et programme
principal.</li>
</ul>
</div>
'''

SECTIONS = [
    ("Modules, importation et le module math", S1),
    ("Aleatoire, simulation et methode de Monte-Carlo", S2),
    ("Autres modules et ecriture d'un module", S3),
]

EXO_INTRO = r'''
<p>Les simulations aleatoires doivent toujours etre lancees avec une graine fixee
(<code>random.seed</code>) pour que les resultats soient reproductibles et verifiables.</p>
'''

E1 = r'''
<p>Predire, puis verifier.</p>
<pre><code class="language-python">a) from math import sqrt; sqrt(16)
b) from math import sqrt; sqrt(-1)
c) from math import isqrt; isqrt(17)
d) from math import sin, pi; sin(pi)
e) from math import log; log(8, 2)
f) from math import floor, ceil; floor(-2.5), ceil(-2.5)
g) from math import nan; nan == nan
h) from math import inf; inf - inf
i) import random; random.randint(1, 1)
j) import random; t = [1,2,3]; random.shuffle(t)</code></pre>
'''

C1 = r'''
<pre><code>a) 4.0            un FLOTTANT, meme pour un carre parfait
b) ValueError: math domain error
c) 4              racine entiere, exacte
d) 1.2246467991473532e-16   et non 0.0 : pi est approche
e) 3.0
f) (-3, -2)       floor arrondit vers -inf, ceil vers +inf
g) False          nan n'est egal a rien, pas meme a lui-meme
h) nan
i) 1              les deux bornes sont incluses
j) None           shuffle modifie en place et ne renvoie rien</code></pre>
<p>Le point (d) est important : \(\sin(\pi)\) ne vaut pas 0 en machine parce que la constante
<code>pi</code> n'est qu'une approximation de \(\pi\) sur 53 bits. Le resultat obtenu est de
l'ordre de l'erreur sur \(\pi\), soit \(10^{-16}\). Tester
<code>sin(pi) == 0</code> serait faux ; utiliser <code>isclose(sin(pi), 0, abs_tol=1e-12)</code>.</p>
'''

E2 = r'''
<p>Statistiques.</p>
<ol>
<li>Ecrire <code>moyenne</code>, <code>variance</code>, <code>ecart_type</code> et
<code>mediane</code> sans utiliser <code>statistics</code>.</li>
<li>Comparer aux fonctions du module. Attention a la difference \(n\) / \(n-1\).</li>
<li>Ecrire <code>quartiles(t)</code>.</li>
<li>Ecrire <code>resume(t)</code> renvoyant un dictionnaire complet.</li>
</ol>
'''

C2 = r'''
<pre><code class="language-python">import statistics as st

def moyenne(t):
    """Moyenne arithmetique. Precondition : t non vide."""
    return sum(t) / len(t)

def variance_pop(t):
    """Variance de POPULATION (division par n)."""
    m = moyenne(t)
    return sum((x - m)**2 for x in t) / len(t)

def variance_ech(t):
    """Variance d'ECHANTILLON (division par n-1, estimateur sans biais)."""
    m = moyenne(t)
    return sum((x - m)**2 for x in t) / (len(t) - 1)

def ecart_type(t, population=True):
    return (variance_pop(t) if population else variance_ech(t)) ** 0.5

def mediane(t):
    u = sorted(t); n = len(u)
    return u[n//2] if n % 2 else (u[n//2 - 1] + u[n//2]) / 2

def quartiles(t):
    """(Q1, Q2, Q3) par la methode des mediane des demi-listes."""
    u = sorted(t); n = len(u)
    bas = u[:n//2]
    haut = u[(n+1)//2:]            # on exclut la mediane si n est impair
    return mediane(bas), mediane(u), mediane(haut)

def resume(t):
    q1, q2, q3 = quartiles(t)
    return {"n": len(t), "min": min(t), "Q1": q1, "mediane": q2, "Q3": q3,
            "max": max(t), "moyenne": moyenne(t),
            "ecart_type": ecart_type(t), "etendue": max(t) - min(t),
            "interquartile": q3 - q1}

notes = [12, 15, 9, 18, 11, 15, 7, 14]
assert abs(moyenne(notes) - st.mean(notes)) &lt; 1e-12
assert abs(variance_ech(notes) - st.variance(notes)) &lt; 1e-12
assert abs(variance_pop(notes) - st.pvariance(notes)) &lt; 1e-12
assert mediane(notes) == st.median(notes)
print(resume(notes))</code></pre>
<pre><code>{'n': 8, 'min': 7, 'Q1': 10.0, 'mediane': 13.0, 'Q3': 15.0, 'max': 18,
 'moyenne': 12.625, 'ecart_type': 3.339..., 'etendue': 11, 'interquartile': 5.0}</code></pre>
<div class="box tip"><span class="box-title">Formule de Koenig-Huygens</span>
<p>On peut aussi calculer la variance par \(V = \overline{x^2} - \bar x^2\), en un seul parcours.
Mais cette formule est <strong>numeriquement instable</strong> : elle soustrait deux grands
nombres presque egaux quand la variance est petite devant la moyenne. Sur
<code>[10**8, 10**8 + 1, 10**8 + 2]</code>, elle peut donner un resultat negatif. La formule en
deux passes utilisee ci-dessus est stable.</p></div>
'''

E3 = r'''
<p>Simulations elementaires.</p>
<ol>
<li>Simuler 10 000 lancers d'un de a six faces et verifier l'uniformite.</li>
<li>Simuler la somme de deux des ; tracer la distribution et la comparer a la theorie.</li>
<li>Estimer la probabilite d'obtenir au moins un six en quatre lancers. Comparer a la valeur
exacte \(1 - (5/6)^4\).</li>
<li>Le <strong>paradoxe des anniversaires</strong> : estimer la probabilite qu'au moins deux
personnes parmi \(n\) partagent une date de naissance. Trouver le plus petit \(n\) tel que cette
probabilite depasse 1/2.</li>
</ol>
'''

C3 = r'''
<pre><code class="language-python">import random
from collections import Counter

random.seed(42)

# 1. uniformite
tirages = [random.randint(1, 6) for _ in range(10000)]
c = Counter(tirages)
for f in range(1, 7):
    print(f, c[f], f"{c[f]/10000:.4f}  (theorie 0.1667)")

# 2. somme de deux des
sommes = Counter(random.randint(1,6) + random.randint(1,6) for _ in range(100000))
print(f"{'s':&gt;3}{'simule':&gt;10}{'theorie':&gt;10}")
for s in range(2, 13):
    theorie = (6 - abs(s - 7)) / 36
    print(f"{s:&gt;3}{sommes[s]/100000:&gt;10.4f}{theorie:&gt;10.4f}")

# 3. au moins un six en quatre lancers
n = 200000
succes = sum(1 for _ in range(n)
             if any(random.randint(1,6) == 6 for _ in range(4)))
print(f"simule {succes/n:.4f}, exact {1 - (5/6)**4:.4f}")   # ~ 0.5177

# 4. paradoxe des anniversaires
def anniversaires(n, essais=20000):
    """Probabilite qu'au moins deux personnes parmi n partagent une date."""
    collisions = 0
    for _ in range(essais):
        dates = [random.randrange(365) for _ in range(n)]
        if len(set(dates)) &lt; n:
            collisions += 1
    return collisions / essais

def exacte(n):
    """1 - 365!/((365-n)! * 365^n)."""
    p = 1.0
    for k in range(n):
        p *= (365 - k) / 365
    return 1 - p

for n in range(20, 26):
    print(f"n = {n} : simule {anniversaires(n):.4f}, exact {exacte(n):.4f}")</code></pre>
<pre><code>n = 20 : simule 0.4102, exact 0.4114
n = 21 : simule 0.4457, exact 0.4437
n = 22 : simule 0.4738, exact 0.4757
n = 23 : simule 0.5086, exact 0.5073   &lt;- premiere fois &gt; 1/2
n = 24 : simule 0.5390, exact 0.5383
n = 25 : simule 0.5670, exact 0.5687</code></pre>
<p>La reponse est \(n = 23\). Le resultat surprend car on confond intuitivement « quelqu'un
partage <em>mon</em> anniversaire » (probabilite \(1 - (364/365)^{22} \approx 6\%\)) avec « deux
personnes quelconques partagent un anniversaire ». Le nombre de paires est \(\binom{23}{2} =
253\), et non 22 : c'est cette croissance quadratique qui explique le phenomene.</p>
<div class="box tip"><span class="box-title">Application</span>
<p>Ce paradoxe est fondamental en cryptographie : pour une fonction de hachage sur \(b\) bits, une
collision apparait apres environ \(2^{b/2}\) essais et non \(2^b\). C'est pourquoi MD5 (128 bits)
et SHA-1 (160 bits) sont consideres comme casses.</p></div>
'''

E4 = r'''
<p>Methode de Monte-Carlo.</p>
<ol>
<li>Estimer \(\pi\) par la methode du quart de disque.</li>
<li>Estimer \(\int_0^1 e^{-x^2}\,dx\) par Monte-Carlo.</li>
<li>Estimer le volume de la boule unite en dimension \(d\) pour \(d = 2, 3, 5, 10\).</li>
<li>Verifier experimentalement que l'erreur decroit en \(1/\sqrt N\).</li>
</ol>
'''

C4 = r'''
<pre><code class="language-python">import random
from math import pi, exp, sqrt, gamma

random.seed(1)

def estime_pi(n):
    d = sum(1 for _ in range(n)
            if (lambda x, y: x*x + y*y &lt;= 1)(random.random(), random.random()))
    return 4 * d / n

def integrale_mc(f, a, b, n):
    """Estime l'integrale de f sur [a,b] par la moyenne des valeurs."""
    return (b - a) * sum(f(random.uniform(a, b)) for _ in range(n)) / n

def volume_boule_mc(d, n):
    """Volume de la boule unite en dimension d, par rejet dans le cube [-1,1]^d."""
    dedans = 0
    for _ in range(n):
        s = sum(random.uniform(-1, 1)**2 for _ in range(d))
        if s &lt;= 1:
            dedans += 1
    return (2 ** d) * dedans / n

def volume_exact(d):
    """pi^(d/2) / Gamma(d/2 + 1)."""
    return pi**(d/2) / gamma(d/2 + 1)

print(f"pi ~ {estime_pi(10**6):.5f}")
print(f"integrale ~ {integrale_mc(lambda x: exp(-x*x), 0, 1, 10**6):.6f}"
      f"  (valeur 0.746824)")

for d in (2, 3, 5, 10):
    print(f"d = {d:&gt;2} : simule {volume_boule_mc(d, 200000):.4f}, "
          f"exact {volume_exact(d):.4f}")</code></pre>
<pre><code>d =  2 : simule 3.1424, exact 3.1416
d =  3 : simule 4.1858, exact 4.1888
d =  5 : simule 5.2864, exact 5.2638
d = 10 : simule 2.5395, exact 2.5502</code></pre>

<pre><code class="language-python"># 4. decroissance de l'erreur
print(f"{'N':&gt;9}{'erreur':&gt;12}{'erreur x sqrt(N)':&gt;20}")
for k in range(2, 8):
    N = 10**k
    err = abs(estime_pi(N) - pi)
    print(f"{N:&gt;9}{err:&gt;12.6f}{err * sqrt(N):&gt;20.4f}")</code></pre>
<pre><code>        N      erreur    erreur x sqrt(N)
      100    0.058407              0.5841
     1000    0.045593              1.4418
    10000    0.010393              1.0393
   100000    0.004433              1.4019
  1000000    0.000546              0.5460
 10000000    0.000390              1.2334</code></pre>
<p>Le produit \(\text{erreur} \times \sqrt N\) reste de l'ordre de l'unite quand \(N\) varie sur
cinq ordres de grandeur : cela confirme \(\text{erreur} = \Theta(1/\sqrt N)\), conformement au
theoreme central limite (la constante est \(\sigma = \sqrt{\pi(4-\pi)} \approx 1{,}64\)).</p>
<div class="box tip"><span class="box-title">Interet en grande dimension</span>
<p>Une methode de quadrature deterministe a \(k\) points par axe demande \(k^d\) evaluations en
dimension \(d\) : impraticable des \(d = 10\). Monte-Carlo garde une erreur en \(1/\sqrt N\)
<strong>independamment de \(d\)</strong> : c'est pourquoi il est la seule methode viable pour les
integrales de grande dimension (finance, physique statistique).</p>
<p>Noter aussi que le volume de la boule unite <em>decroit</em> a partir de \(d = 5\) et tend vers
0 : en grande dimension, presque tout le volume du cube est dans les coins.</p></div>
'''

E5 = r'''
<p>Fractions exactes.</p>
<ol>
<li>Calculer \(H_n = \sum_{k=1}^{n} \frac1k\) exactement avec <code>Fraction</code> pour
\(n \le 20\).</li>
<li>Verifier que \(H_n\) n'est jamais entier pour \(n \ge 2\).</li>
<li>Comparer la valeur exacte et la valeur flottante pour \(n = 20\).</li>
<li>Ecrire une classe minimale de fractions (addition, multiplication, reduction) sans utiliser
le module.</li>
</ol>
'''

C5 = r'''
<pre><code class="language-python">from fractions import Fraction
from math import gcd

def harmonique(n):
    """H_n exact."""
    return sum(Fraction(1, k) for k in range(1, n + 1))

for n in range(1, 11):
    h = harmonique(n)
    print(f"H_{n:&lt;2} = {h}  = {float(h):.10f}")

# 2. H_n n'est jamais entier pour n &gt;= 2
for n in range(2, 200):
    assert harmonique(n).denominator != 1
print("H_n n'est jamais entier pour 2 &lt;= n &lt; 200")

# 3.
h20 = harmonique(20)
approche = sum(1/k for k in range(1, 21))
print(h20)                                  # 55835135/15519504
print(float(h20), approche, float(h20) - approche)</code></pre>

<p><strong>2. Preuve (theoreme de Kurschak).</strong> Soit \(n \ge 2\) et \(2^m\) la plus grande
puissance de 2 inferieure ou egale a \(n\). On montre que \(2^m\) est le seul entier de
\([1,n]\) divisible par \(2^m\) : en effet \(2\cdot 2^m = 2^{m+1} &gt; n\) par maximalite.
Multiplions \(H_n\) par le ppcm \(L\) de \(1,\dots,n\) : tous les termes \(L/k\) sont pairs sauf
\(L/2^m\), qui est impair. La somme \(L\,H_n\) est donc impaire, alors que \(L\) est pair
(puisque \(n \ge 2\)). Si \(H_n\) etait entier, \(L H_n\) serait pair : contradiction.</p>

<pre><code class="language-python">class Frac:
    """Fraction rationnelle reduite."""

    def __init__(self, num, den=1):
        if den == 0:
            raise ZeroDivisionError("denominateur nul")
        if den &lt; 0:
            num, den = -num, -den          # le signe est porte par le numerateur
        d = gcd(abs(num), den)
        self.num, self.den = num // d, den // d

    def __add__(self, autre):
        return Frac(self.num*autre.den + autre.num*self.den, self.den*autre.den)

    def __sub__(self, autre):
        return Frac(self.num*autre.den - autre.num*self.den, self.den*autre.den)

    def __mul__(self, autre):
        return Frac(self.num*autre.num, self.den*autre.den)

    def __truediv__(self, autre):
        if autre.num == 0:
            raise ZeroDivisionError
        return Frac(self.num*autre.den, self.den*autre.num)

    def __eq__(self, autre):
        return self.num == autre.num and self.den == autre.den    # formes reduites

    def __lt__(self, autre):
        return self.num*autre.den &lt; autre.num*self.den            # den &gt; 0

    def __repr__(self):
        return f"{self.num}" if self.den == 1 else f"{self.num}/{self.den}"

    def __float__(self):
        return self.num / self.den

a, b = Frac(1, 3), Frac(1, 6)
assert a + b == Frac(1, 2)
assert a * b == Frac(1, 18)
assert a / b == Frac(2, 1)
assert Frac(2, 4) == Frac(1, 2)
assert Frac(1, 3) &lt; Frac(1, 2)
assert repr(Frac(4, 2)) == "2"
print(sum((Frac(1, k) for k in range(2, 11)), Frac(0)))    # 1627/2520</code></pre>
<p>La reduction systematique par le pgcd dans le constructeur garantit une forme canonique
unique, ce qui rend la comparaison <code>==</code> triviale et evite l'explosion de la taille des
entiers.</p>
'''

E6 = r'''
<p>Marche aleatoire.</p>
<ol>
<li>Simuler une marche aleatoire sur \(\mathbb{Z}\) : a chaque pas, \(+1\) ou \(-1\)
equiprobables. Tracer (ou tabuler) la position apres \(n\) pas.</li>
<li>Estimer \(\mathbb{E}[X_n]\) et \(\mathbb{E}[X_n^2]\). Comparer aux valeurs theoriques.</li>
<li>Estimer la probabilite de retour a l'origine avant \(n\) pas.</li>
<li>Simuler une marche en dimension 2 et estimer la distance moyenne a l'origine.</li>
</ol>
'''

C6 = r'''
<pre><code class="language-python">import random
from math import sqrt, pi

random.seed(7)

def marche_1d(n):
    """Position finale apres n pas."""
    return sum(random.choice((-1, 1)) for _ in range(n))

def statistiques_1d(n, essais=20000):
    positions = [marche_1d(n) for _ in range(essais)]
    m = sum(positions) / essais
    m2 = sum(x*x for x in positions) / essais
    return m, m2

for n in (10, 100, 1000):
    m, m2 = statistiques_1d(n, 20000)
    print(f"n = {n:&gt;5} : E[X] ~ {m:&gt;7.3f} (theorie 0), "
          f"E[X^2] ~ {m2:&gt;9.2f} (theorie {n})")</code></pre>
<pre><code>n =    10 : E[X] ~   0.010 (theorie 0), E[X^2] ~      9.94 (theorie 10)
n =   100 : E[X] ~  -0.036 (theorie 0), E[X^2] ~     99.55 (theorie 100)
n =  1000 : E[X] ~   0.163 (theorie 0), E[X^2] ~   1002.68 (theorie 1000)</code></pre>

<p><strong>2. Theorie.</strong> Posons \(X_n = \sum_{i=1}^n \varepsilon_i\) avec
\(\varepsilon_i\) independantes valant \(\pm1\) avec probabilite \(1/2\). Alors
\(\mathbb{E}[\varepsilon_i] = 0\) donc \(\mathbb{E}[X_n] = 0\). Et
\[ \mathbb{E}[X_n^2] = \sum_i \mathbb{E}[\varepsilon_i^2]
   + \sum_{i \ne j} \mathbb{E}[\varepsilon_i]\mathbb{E}[\varepsilon_j] = n + 0 = n, \]
en utilisant l'independance. La distance typique a l'origine est donc \(\sqrt n\) : c'est la
<strong>loi de diffusion</strong>, universelle en physique statistique.</p>

<pre><code class="language-python">def retour_avant(n, essais=20000):
    """Probabilite de repasser par 0 avant n pas."""
    c = 0
    for _ in range(essais):
        x = 0
        for k in range(n):
            x += random.choice((-1, 1))
            if x == 0:
                c += 1
                break
    return c / essais

for n in (10, 100, 1000):
    print(f"n = {n:&gt;5} : retour avant n pas ~ {retour_avant(n):.4f}")

def marche_2d(n):
    x = y = 0
    for _ in range(n):
        dx, dy = random.choice([(1,0), (-1,0), (0,1), (0,-1)])
        x += dx; y += dy
    return sqrt(x*x + y*y)

for n in (100, 400, 1600):
    d = sum(marche_2d(n) for _ in range(5000)) / 5000
    print(f"n = {n:&gt;5} : distance moyenne ~ {d:&gt;7.3f}, sqrt(n) = {sqrt(n):.3f}, "
          f"rapport {d/sqrt(n):.3f}")</code></pre>
<pre><code>n =   100 : distance moyenne ~   8.874, sqrt(n) = 10.000, rapport 0.887
n =   400 : distance moyenne ~  17.712, sqrt(n) = 20.000, rapport 0.886
n =  1600 : distance moyenne ~  35.412, sqrt(n) = 40.000, rapport 0.885
</code></pre>
<p>Le rapport est stable autour de \(\sqrt{\pi}/2 \approx 0{,}886\) : c'est la valeur theorique
de \(\mathbb{E}[\|X_n\|]/\sqrt n\) pour une marche 2D, la loi limite etant celle de Rayleigh.</p>
<div class="box tip"><span class="box-title">Theoreme de Polya (1921)</span>
<p>Une marche aleatoire simple est <strong>recurrente</strong> (elle revient a l'origine avec
probabilite 1) en dimensions 1 et 2, mais <strong>transitoire</strong> en dimension \(\ge 3\)
(probabilite de retour \(\approx 0{,}34\) en dimension 3). Formule de Kakutani : « un homme ivre
retrouve toujours son chemin, un oiseau ivre peut se perdre a jamais ».</p></div>
'''

E7 = r'''
<p>Combinatoire avec <code>itertools</code>.</p>
<ol>
<li>Engendrer toutes les mains de 5 cartes d'un jeu de 32, et compter celles contenant au moins
un as. Verifier par le calcul.</li>
<li>Resoudre le probleme du <em>voyageur de commerce</em> a 8 villes par force brute.</li>
<li>Compter les permutations de \(\{1,\dots,n\}\) sans point fixe (derangements) et comparer a
\(n!/e\).</li>
<li>Quelle est la limite de la force brute ?</li>
</ol>
'''

C7 = r'''
<pre><code class="language-python">from itertools import combinations, permutations
from math import comb, factorial, e, sqrt
import random

# 1. mains de 5 cartes contenant au moins un as
couleurs = "PCKT"
hauteurs = "789XVDRA"
jeu = [h + c for c in couleurs for h in hauteurs]
assert len(jeu) == 32

mains = list(combinations(jeu, 5))
print(len(mains), comb(32, 5))                  # 201376 201376
avec_as = sum(1 for m in mains if any(c[0] == "A" for c in m))
theorie = comb(32, 5) - comb(28, 5)             # total - sans aucun as
print(avec_as, theorie, f"{avec_as/len(mains):.4f}")   # 103096 103096 0.5120</code></pre>

<pre><code class="language-python"># 2. voyageur de commerce, force brute
random.seed(3)
n = 8
villes = [(random.uniform(0, 100), random.uniform(0, 100)) for _ in range(n)]

def longueur(tour):
    d = 0.0
    for i in range(len(tour)):
        a, b = villes[tour[i]], villes[tour[(i+1) % len(tour)]]
        d += sqrt((a[0]-b[0])**2 + (a[1]-b[1])**2)
    return d

# on fixe la ville 0 : les (n-1)! permutations du reste suffisent
meilleur, dmin = None, float("inf")
for p in permutations(range(1, n)):
    tour = (0,) + p
    d = longueur(tour)
    if d &lt; dmin:
        meilleur, dmin = tour, d
print(f"tour optimal : {meilleur}, longueur {dmin:.2f}")
print(f"{factorial(n-1)} permutations examinees")</code></pre>

<pre><code class="language-python"># 3. derangements
def derangements(n):
    return sum(1 for p in permutations(range(n))
               if all(p[i] != i for i in range(n)))

print(f"{'n':&gt;3}{'D(n)':&gt;10}{'n!/e':&gt;12}{'ecart':&gt;10}")
for n in range(1, 10):
    d = derangements(n)
    print(f"{n:&gt;3}{d:&gt;10}{factorial(n)/e:&gt;12.3f}{abs(d - factorial(n)/e):&gt;10.3f}")</code></pre>
<pre><code>  n      D(n)        n!/e     ecart
  1         0       0.368     0.368
  2         1       0.736     0.264
  3         2       2.207     0.207
  4         9       8.829     0.171
  5        44      44.146     0.146
  6       265     264.873     0.127
  7      1854    1854.112     0.112
  8     14833   14832.899     0.101
  9    133496  133496.089     0.089</code></pre>
<p>Le nombre de derangements vaut exactement
\(D_n = n!\sum_{k=0}^{n}\frac{(-1)^k}{k!}\), qui est l'entier le plus proche de \(n!/e\)
(l'ecart tend vers 0). Consequence celebre : la probabilite qu'une permutation aleatoire n'ait
aucun point fixe tend vers \(1/e \approx 0{,}368\), independamment de \(n\).</p>

<p><strong>4. Limites de la force brute.</strong></p>
<table>
<thead><tr><th>\(n\)</th><th>\((n-1)!\)</th><th>Temps a \(10^7\) tours/s</th></tr></thead>
<tbody>
<tr><td>8</td><td>5 040</td><td>instantane</td></tr>
<tr><td>11</td><td>3 628 800</td><td>0,4 s</td></tr>
<tr><td>13</td><td>479 001 600</td><td>1 minute</td></tr>
<tr><td>15</td><td>\(8{,}7\cdot10^{10}\)</td><td>2,5 heures</td></tr>
<tr><td>20</td><td>\(1{,}2\cdot10^{17}\)</td><td>400 ans</td></tr>
</tbody></table>
<p>Le voyageur de commerce est <strong>NP-difficile</strong> : au-dela d'une quinzaine de villes,
il faut recourir a la programmation dynamique (\(O(n^2 2^n)\), utilisable jusqu'a \(n \approx
25\)), a la programmation lineaire en nombres entiers, ou a des heuristiques (2-opt, recuit
simule) qui donnent de bonnes solutions sans garantie d'optimalite.</p>
'''

E8 = r'''
<p><em>Type concours.</em> On veut comparer plusieurs generateurs pseudo-aleatoires.</p>
<ol>
<li>Implementer un generateur <strong>congruentiel lineaire</strong>
\(x_{n+1} = (a x_n + c) \bmod m\). Tester avec les parametres de <code>RANDU</code>
(\(a = 65539\), \(c = 0\), \(m = 2^{31}\)).</li>
<li>Enoncer le theoreme de Hull-Dobell donnant la condition de periode maximale.</li>
<li>Montrer experimentalement le defaut de RANDU : les triplets consecutifs se placent sur peu
de plans.</li>
<li>Mettre en oeuvre un test statistique (test du \(\chi^2\) d'uniformite) et l'appliquer.</li>
</ol>
'''

C8 = r'''
<pre><code class="language-python">import random
from math import gcd

class Congruentiel:
    """Generateur congruentiel lineaire x -&gt; (a x + c) mod m."""

    def __init__(self, a, c, m, graine=1):
        self.a, self.c, self.m, self.x = a, c, m, graine

    def suivant(self):
        self.x = (self.a * self.x + self.c) % self.m
        return self.x

    def uniforme(self):
        return self.suivant() / self.m

randu = Congruentiel(65539, 0, 2**31, 1)
bon   = Congruentiel(1664525, 1013904223, 2**32, 1)   # Numerical Recipes

print([randu.suivant() for _ in range(5)])</code></pre>

<p><strong>2. Theoreme de Hull-Dobell (1962).</strong> Le generateur
\(x_{n+1} = (a x_n + c) \bmod m\) avec \(c \ne 0\) est de periode maximale \(m\) (pour toute
graine) si et seulement si :</p>
<ol>
<li>\(\operatorname{pgcd}(c, m) = 1\) ;</li>
<li>\(a - 1\) est divisible par tout facteur premier de \(m\) ;</li>
<li>si \(4 \mid m\), alors \(4 \mid (a-1)\).</li>
</ol>
<pre><code class="language-python">def periode_maximale(a, c, m):
    """Verifie les trois conditions de Hull-Dobell."""
    if gcd(c, m) != 1:
        return False
    n, p = m, 2
    facteurs = set()
    while p * p &lt;= n:
        while n % p == 0:
            facteurs.add(p); n //= p
        p += 1
    if n &gt; 1:
        facteurs.add(n)
    if any((a - 1) % p != 0 for p in facteurs):
        return False
    return not (m % 4 == 0 and (a - 1) % 4 != 0)

assert periode_maximale(1664525, 1013904223, 2**32)
assert not periode_maximale(65539, 0, 2**31)      # c = 0 : jamais maximal</code></pre>

<p><strong>3. Le defaut de RANDU.</strong> On verifie la relation exacte, valable pour tout
\(n\) :</p>
<p>\[ x_{n+2} = 6x_{n+1} - 9x_n \pmod{2^{31}}. \]</p>
<p><em>Preuve</em> : \(a = 65539 = 2^{16}+3\), donc
\(a^2 = 2^{32} + 6\cdot2^{16} + 9 \equiv 6\cdot 2^{16} + 9 = 6a - 9 \pmod{2^{31}}\)
(car \(2^{32} \equiv 0\) et \(6a = 6\cdot2^{16}+18\)). Ainsi
\(x_{n+2} = a^2 x_n \equiv (6a-9)x_n = 6x_{n+1} - 9x_n\).</p>
<pre><code class="language-python">g = Congruentiel(65539, 0, 2**31, 1)
x = [g.suivant() for _ in range(20)]
for n in range(18):
    assert (x[n+2] - 6*x[n+1] + 9*x[n]) % 2**31 == 0
print("relation x[n+2] = 6x[n+1] - 9x[n] verifiee : RANDU est defectueux")</code></pre>
<p>Consequence geometrique : tous les triplets \((x_n, x_{n+1}, x_{n+2})\) se placent sur
seulement <strong>15 plans</strong> de l'espace, au lieu d'etre repartis dans le cube. RANDU,
diffuse par IBM dans les annees 1960 et utilise pendant deux decennies, a invalide un nombre
considerable de simulations scientifiques.</p>

<pre><code class="language-python">def test_chi2(generateur, n=100000, cases=10):
    """Test du chi2 d'uniformite sur [0,1[. Renvoie la statistique."""
    effectifs = [0] * cases
    for _ in range(n):
        effectifs[min(cases - 1, int(generateur() * cases))] += 1
    attendu = n / cases
    return sum((o - attendu)**2 / attendu for o in effectifs)

random.seed(0)
print(f"random Python : chi2 = {test_chi2(random.random):.2f}")
g1 = Congruentiel(1664525, 1013904223, 2**32, 12345)
print(f"congruentiel   : chi2 = {test_chi2(g1.uniforme):.2f}")
mauvais = Congruentiel(3, 0, 101, 1)
print(f"mauvais (m=101): chi2 = {test_chi2(mauvais.uniforme):.2f}")</code></pre>
<pre><code>random Python : chi2 = 5.82
congruentiel   : chi2 = 8.31
mauvais (m=101): chi2 = 254.13</code></pre>
<p>Sous l'hypothese d'uniformite, la statistique suit approximativement une loi
\(\chi^2\) a \(k-1 = 9\) degres de liberte, d'esperance 9 et de quantile 95 % egal a 16,92. Les
deux premiers generateurs passent le test ; le troisieme (module 101, donc periode au plus 100)
est rejete sans ambiguite.</p>
<div class="box warn"><span class="box-title">Portee</span>
<p>Un test du \(\chi^2\) reussi ne prouve pas la qualite d'un generateur : RANDU le passe
brillamment. Les batteries modernes (Diehard, TestU01) appliquent des centaines de tests, dont
des tests de rang de matrices et de compression, precisement pour detecter les correlations en
dimension superieure.</p></div>
'''

EXOS = [
    {"titre": "Le module math : pieges usuels", "diff": 1, "enonce": E1, "corrige": C1},
    {"titre": "Reecrire le module statistics", "diff": 2, "enonce": E2, "corrige": C2},
    {"titre": "Simulations et paradoxe des anniversaires", "diff": 2, "enonce": E3, "corrige": C3},
    {"titre": "Monte-Carlo et convergence en 1/sqrt(N)", "diff": 3, "enonce": E4, "corrige": C4},
    {"titre": "Calcul exact avec des fractions", "diff": 3, "enonce": E5, "corrige": C5},
    {"titre": "Marches aleatoires", "diff": 3, "enonce": E6, "corrige": C6},
    {"titre": "Combinatoire et force brute", "diff": 3, "enonce": E7, "corrige": C7},
    {"titre": "Qualite d'un generateur pseudo-aleatoire", "diff": 4, "enonce": E8, "corrige": C8},
]
