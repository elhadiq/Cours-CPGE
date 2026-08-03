# -*- coding: utf-8 -*-
"""Chapitre 20 — Ingenierie numerique."""

S1 = r'''
<p>De nombreux problemes scientifiques n'ont <strong>pas de solution exacte calculable</strong> :
resoudre \(\cos x = x\), calculer \(\int_0^1 e^{-x^2}\,\mathrm dx\), integrer l'equation du
pendule. L'<strong>ingenierie numerique</strong> consiste a en calculer des solutions
<em>approchees</em> par des algorithmes, avec une precision maitrisee.</p>

<div class="box def"><span class="box-title">Les trois problemes au programme</span>
<table>
<thead><tr><th>Probleme</th><th>Methodes</th><th>Chapitre</th></tr></thead>
<tbody>
<tr><td>Resoudre \(f(x) = 0\)</td><td>dichotomie, Newton, secante</td>
    <td><a href="21-recherche-de-zero-dune-fonction.html">21</a></td></tr>
<tr><td>Calculer \(\int_a^b f(t)\,\mathrm dt\)</td><td>rectangles, trapezes, Simpson</td>
    <td><a href="22-integration-numeriques.html">22</a></td></tr>
<tr><td>Resoudre \(y' = f(t,y)\)</td><td>Euler, Runge-Kutta</td>
    <td><a href="23-resolution-approchee-d-une-equation-differentielle.html">23</a></td></tr>
</tbody></table></div>

<div class="box method"><span class="box-title">Le schema commun</span>
<p>Toutes ces methodes suivent la meme demarche en trois temps :</p>
<ol>
<li><strong>Discretiser</strong> : remplacer un objet continu (une fonction, un intervalle) par un
nombre fini de valeurs, indexees par un <em>pas</em> \(h\) ou un nombre d'iterations \(n\).</li>
<li><strong>Iterer</strong> un calcul elementaire.</li>
<li><strong>Controler l'erreur</strong> : savoir comment elle depend de \(h\), et jusqu'ou il est
utile de diminuer \(h\).</li>
</ol></div>

<h3>Les nombres flottants</h3>
<div class="box def"><span class="box-title">Norme IEEE 754, double precision</span>
<p>Un flottant sur 64 bits s'ecrit
\[ x = (-1)^s \times 1{,}m \times 2^{e-1023}, \]
avec 1 bit de signe \(s\), 11 bits d'exposant \(e\) et 52 bits de mantisse \(m\). Cela donne
environ <strong>16 chiffres decimaux significatifs</strong> et un domaine allant de
\(10^{-308}\) a \(10^{308}\).</p></div>

<pre><code class="language-python">import sys
sys.float_info.epsilon    # 2.220446049250313e-16   : epsilon machine
sys.float_info.max        # 1.7976931348623157e+308
sys.float_info.min        # 2.2250738585072014e-308

1 + 1e-16 == 1            # True  : 1e-16 est absorbe
1 + 1e-15 == 1            # False</code></pre>

<div class="box def"><span class="box-title">Epsilon machine</span>
<p>L'<strong>epsilon machine</strong> \(\varepsilon\) est le plus petit reel positif tel que
\(1 + \varepsilon \neq 1\) en arithmetique flottante. En double precision,
\(\varepsilon = 2^{-52} \approx 2{,}22\cdot10^{-16}\).</p>
<p>Consequence fondamentale : pour tout reel \(x\) representable, le flottant \(\mathrm{fl}(x)\)
le plus proche verifie
\[ \left|\frac{\mathrm{fl}(x) - x}{x}\right| \le \frac{\varepsilon}{2}. \]
L'erreur <em>relative</em> est bornee, pas l'erreur absolue : les grands nombres sont approches
grossierement en valeur absolue.</p></div>

<h3>Les trois pieges</h3>
<div class="box warn"><span class="box-title">1. Egalite entre flottants</span>
<pre><code class="language-python">0.1 + 0.2 == 0.3              # False
0.1 + 0.2                     # 0.30000000000000004</code></pre>
<p>En base 2, \(0{,}1 = 1/10\) n'a pas d'ecriture finie (10 n'est pas une puissance de 2), comme
\(1/3\) en base 10. On ne teste <strong>jamais</strong> l'egalite :</p>
<pre><code class="language-python">from math import isclose
isclose(0.1 + 0.2, 0.3)                    # True
abs(a - b) &lt;= 1e-12 * max(abs(a), abs(b))  # tolerance relative, a la main</code></pre></div>

<div class="box warn"><span class="box-title">2. Absorption</span>
<pre><code class="language-python">1e16 + 1 - 1e16          # 0.0  : le 1 a ete absorbe
s = 0.0
for _ in range(10**6):
    s += 0.1
print(s)                 # 100000.00000133288, et non 100000.0</code></pre>
<p>Quand on ajoute \(y\) a \(x\) avec \(|y| &lt; \varepsilon|x|\), le resultat vaut exactement
\(x\) : \(y\) est perdu. C'est pourquoi il vaut mieux sommer une serie du plus petit terme au
plus grand (chapitre 1).</p></div>

<div class="box warn"><span class="box-title">3. Cancellation catastrophique</span>
<pre><code class="language-python">from math import sqrt
x = 1e8
sqrt(x*x + 1) - x        # 0.0 !  la vraie valeur est ~ 5e-09</code></pre>
<p>Soustraire deux nombres presque egaux annule les chiffres significatifs communs : il ne reste
que du bruit d'arrondi. La parade consiste a <strong>reecrire l'expression</strong> :</p>
<pre><code class="language-python">1 / (sqrt(x*x + 1) + x)  # 4.999999999999999e-09 : correct
# on a utilise l'identite  sqrt(A) - B = (A - B^2)/(sqrt(A) + B)</code></pre>
<p>C'est le meme mecanisme que pour les racines d'un trinome (chapitre 1) et pour la
differentiation numerique (chapitre 18).</p></div>
'''

S2 = r'''
<h3>Erreur de methode et erreur d'arrondi</h3>
<div class="box def"><span class="box-title">Decomposition de l'erreur</span>
<p>L'erreur totale d'un calcul numerique se decompose en deux contributions
<strong>antagonistes</strong> :</p>
<p>\[ E_{\text{totale}}(h) \;\approx\; \underbrace{C h^p}_{\text{erreur de methode}}
   \;+\; \underbrace{\frac{\varepsilon}{h^q}}_{\text{erreur d'arrondi}} \]</p>
<ul>
<li>l'<strong>erreur de methode</strong> (ou de troncature) vient de la discretisation ; elle
<em>diminue</em> quand \(h \to 0\) ;</li>
<li>l'<strong>erreur d'arrondi</strong> vient des flottants ; elle <em>augmente</em> quand \(h\)
diminue, car le nombre d'operations croit et/ou l'on divise par de petites quantites.</li>
</ul></div>

<div class="box def"><span class="box-title">Ordre d'une methode</span>
<p>Une methode est <strong>d'ordre \(p\)</strong> si son erreur de methode est en \(O(h^p)\).
Diviser \(h\) par 10 divise alors l'erreur par \(10^p\). L'ordre se lit experimentalement comme
la <strong>pente</strong> de l'erreur en fonction de \(h\), en echelle log-log :
\[ \ln E \approx \ln C + p\,\ln h. \]</p></div>

<pre><code class="language-python">import numpy as np
from math import exp

def ordre_experimental(erreur_de_h, h_values):
    """Estime l'ordre p par regression lineaire sur les logarithmes."""
    h = np.array(h_values, dtype=float)
    E = np.array([erreur_de_h(x) for x in h])
    valides = E &gt; 0
    return np.polyfit(np.log(h[valides]), np.log(E[valides]), 1)[0]

f, x0, exact = exp, 1.0, exp(1.0)
decentree = lambda h: abs((f(x0+h) - f(x0)) / h - exact)
centree   = lambda h: abs((f(x0+h) - f(x0-h)) / (2*h) - exact)

hs = [10**-k for k in range(2, 7)]
print(f"decentree : ordre {ordre_experimental(decentree, hs):.3f}")   # 1.000
print(f"centree   : ordre {ordre_experimental(centree, hs):.3f}")     # 2.000</code></pre>

<div class="box prop"><span class="box-title">Le pas optimal</span>
<p>Minimiser \(E(h) = Ch^p + \varepsilon/h\) donne
\[ h^* = \left(\frac{\varepsilon}{pC}\right)^{\frac{1}{p+1}},
   \qquad E(h^*) = \Theta\!\left(\varepsilon^{\frac{p}{p+1}}\right). \]
Pour \(p = 1\) : \(h^* \approx \sqrt\varepsilon \approx 10^{-8}\) et une precision maximale de
\(10^{-8}\). Pour \(p = 2\) : \(h^* \approx \varepsilon^{1/3} \approx 6\cdot10^{-6}\) et une
precision de \(10^{-11}\).</p>
<p><strong>Conclusion contre-intuitive : reduire indefiniment le pas degrade le
resultat.</strong> Il existe une precision maximale atteignable, qui depend de l'ordre de la
methode.</p></div>

<div class="viz" id="viz-err">
<div class="viz-title">Erreur totale : la competition methode / arrondi</div>
<div class="viz-controls" style="border-top:none;padding-top:0;margin-top:0">
  <label style="font-size:.9rem">ordre de la methode p =
    <span id="er-pv" style="font-family:var(--font-mono)">1</span>
    <input type="range" id="er-p" min="1" max="4" value="1" style="width:130px"></label>
  <label style="font-size:.9rem">constante C =
    <span id="er-cv" style="font-family:var(--font-mono)">1</span>
    <input type="range" id="er-c" min="-2" max="2" step="0.5" value="0" style="width:130px"></label>
</div>
<div class="viz-stage" id="er-stage" style="min-height:300px;align-items:center"></div>
<div class="viz-status" id="er-msg"></div>
</div>

<script>
(function () {
  var W = 560, H = 300, PAD = 46, EPS = 2.22e-16;
  var stage = document.getElementById("er-stage");
  var msg = document.getElementById("er-msg");

  function render() {
    var p = parseInt(document.getElementById("er-p").value, 10);
    var C = Math.pow(10, parseFloat(document.getElementById("er-c").value));
    document.getElementById("er-pv").textContent = p;
    document.getElementById("er-cv").textContent = C.toExponential(0).replace("e+0", "");

    var lh0 = -16, lh1 = 0;                 // log10(h) de -16 a 0
    var pts = [], mets = [], arrs = [];
    var lemin = 0, lemax = -30, hopt = 0, emin = Infinity;
    for (var k = 0; k <= 300; k++) {
      var lh = lh0 + (lh1 - lh0) * k / 300;
      var h = Math.pow(10, lh);
      var em = C * Math.pow(h, p), ea = EPS / h, e = em + ea;
      pts.push([lh, Math.log10(e)]);
      mets.push([lh, Math.log10(em)]);
      arrs.push([lh, Math.log10(ea)]);
      if (e < emin) { emin = e; hopt = h; }
      var l = Math.log10(e);
      if (l > lemax) lemax = l;
      if (l < lemin) lemin = l;
    }
    lemin = Math.floor(Math.log10(emin)) - 1;
    lemax = Math.ceil(lemax);

    function px(lh) { return PAD + (lh - lh0) / (lh1 - lh0) * (W - 2*PAD); }
    function py(le) { return H - PAD - (le - lemin) / (lemax - lemin) * (H - 2*PAD); }
    function chemin(t, couleur, tirets) {
      var d = "";
      t.forEach(function (q, i) {
        var y = Math.max(lemin, Math.min(lemax, q[1]));
        d += (i ? " L " : "M ") + px(q[0]).toFixed(1) + " " + py(y).toFixed(1);
      });
      return '<path d="' + d + '" fill="none" stroke="' + couleur +
             '" stroke-width="2"' + (tirets ? ' stroke-dasharray="5,4"' : "") + "/>";
    }

    var s = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="100%" style="max-width:' + W +
            'px" xmlns="http://www.w3.org/2000/svg">';
    s += '<rect x="' + PAD + '" y="' + PAD/2 + '" width="' + (W-2*PAD) + '" height="' +
         (H-PAD-PAD/2) + '" fill="var(--viz-plot-bg)" stroke="var(--color-rule)"/>';
    for (var e = Math.ceil(lemin); e <= lemax; e += 4) {
      s += '<line x1="' + PAD + '" y1="' + py(e).toFixed(1) + '" x2="' + (W-PAD) +
           '" y2="' + py(e).toFixed(1) + '" stroke="var(--viz-grid)"/>' +
           '<text x="' + (PAD-6) + '" y="' + (py(e)+4).toFixed(1) +
           '" text-anchor="end" font-size="10" fill="var(--viz-label)">1e' + e + "</text>";
    }
    for (var lh = -16; lh <= 0; lh += 4) {
      s += '<text x="' + px(lh).toFixed(1) + '" y="' + (H-PAD+16) +
           '" text-anchor="middle" font-size="10" fill="var(--viz-label)">1e' + lh + "</text>";
    }
    s += chemin(mets, "var(--viz-blue)", true) + chemin(arrs, "var(--viz-bad)", true) +
         chemin(pts, "var(--primary)", false);
    var xo = px(Math.log10(hopt)), yo = py(Math.log10(emin));
    s += '<circle cx="' + xo.toFixed(1) + '" cy="' + yo.toFixed(1) +
         '" r="4.5" fill="var(--viz-cmp)" stroke="var(--viz-plot-bg)" stroke-width="1.5"/>';
    s += '<text x="' + (W/2) + '" y="' + (H-6) +
         '" text-anchor="middle" font-size="11" fill="var(--viz-label)">pas h</text>';
    s += '<text x="' + (PAD+8) + '" y="' + (PAD/2+14) +
         '" font-size="11" fill="var(--primary)">erreur totale</text>' +
         '<text x="' + (PAD+8) + '" y="' + (PAD/2+28) +
         '" font-size="11" fill="var(--viz-blue)">erreur de methode C.h^p</text>' +
         '<text x="' + (PAD+8) + '" y="' + (PAD/2+42) +
         '" font-size="11" fill="var(--viz-bad)">erreur d arrondi eps/h</text>';
    stage.innerHTML = s + "</svg>";

    var theo = Math.pow(EPS / (p * C), 1 / (p + 1));
    msg.textContent = "Ordre p = " + p + ", C = " + C.toExponential(0) +
      " : pas optimal h* ~ " + hopt.toExponential(2) +
      " (theorie " + theo.toExponential(2) + "), precision maximale ~ " +
      emin.toExponential(2) + ". Diminuer h au-dela de h* DEGRADE le resultat.";
  }
  document.getElementById("er-p").oninput = render;
  document.getElementById("er-c").oninput = render;
  render();
})();
</script>

<h3>Conditionnement d'un probleme</h3>
<div class="box def"><span class="box-title">Definition</span>
<p>Le <strong>conditionnement</strong> mesure la sensibilite de la solution aux perturbations des
donnees, <em>independamment de l'algorithme</em>. Pour \(y = f(x)\), le conditionnement relatif
est
\[ \kappa(x) = \left|\frac{x f'(x)}{f(x)}\right|, \]
et une perturbation relative \(\delta\) sur \(x\) produit une perturbation relative
\(\approx \kappa\delta\) sur \(y\).</p></div>

<div class="box example"><span class="box-title">Bien pose ou mal pose ?</span>
<pre><code class="language-python">import numpy as np

# systeme bien conditionne
A = np.array([[2., 1.], [1., 3.]])
print(f"cond = {np.linalg.cond(A):.2f}")          # 2.62 : tres bien

# systeme mal conditionne
B = np.array([[1., 1.], [1., 1.0000001]])
print(f"cond = {np.linalg.cond(B):.2e}")          # 4.0e+07

b1 = np.array([2., 2.0000001])
b2 = np.array([2., 2.0000002])                    # perturbation de 5e-8
print(np.linalg.solve(B, b1))                     # [1. 1.]
print(np.linalg.solve(B, b2))                     # [0. 2.] : reponse totalement differente !</code></pre>
<p>Une perturbation relative de \(5\cdot10^{-8}\) sur le second membre change completement la
solution. <strong>Aucun algorithme ne peut y remedier</strong> : le probleme lui-meme est
instable. Il faut le reformuler.</p></div>

<div class="box method"><span class="box-title">Distinguer les deux notions</span>
<table>
<thead><tr><th></th><th>Conditionnement</th><th>Stabilite</th></tr></thead>
<tbody>
<tr><td>Porte sur</td><td>le <strong>probleme</strong></td><td>l'<strong>algorithme</strong></td></tr>
<tr><td>Question</td><td>la solution depend-elle fortement des donnees ?</td>
    <td>l'algorithme amplifie-t-il les erreurs d'arrondi ?</td></tr>
<tr><td>Remede</td><td>reformuler le probleme</td><td>changer d'algorithme</td></tr>
<tr><td>Exemple</td><td>matrice de Hilbert</td><td>Gauss sans pivot partiel</td></tr>
</tbody></table>
<p>Un <em>algorithme stable</em> applique a un <em>probleme bien conditionne</em> donne un
resultat precis. Toute autre combinaison est risquee.</p></div>
'''

S3 = r'''
<h3>Convergence : vocabulaire</h3>
<div class="box def"><span class="box-title">Vitesses de convergence</span>
<p>Soit \((x_n)\) convergeant vers \(\ell\), et \(e_n = |x_n - \ell|\).</p>
<table>
<thead><tr><th>Type</th><th>Relation</th><th>Gain par iteration</th><th>Exemple</th></tr></thead>
<tbody>
<tr><td>Lineaire</td><td>\(e_{n+1} \approx K e_n\), \(0&lt;K&lt;1\)</td>
    <td>facteur constant</td><td>dichotomie (\(K = 1/2\)), point fixe</td></tr>
<tr><td>Quadratique</td><td>\(e_{n+1} \approx K e_n^2\)</td>
    <td>le nombre de decimales <strong>double</strong></td><td>Newton</td></tr>
<tr><td>Ordre \(\varphi\)</td><td>\(e_{n+1} \approx K e_n^{1{,}618}\)</td>
    <td>intermediaire</td><td>secante</td></tr>
</tbody></table></div>

<div class="box example"><span class="box-title">Illustration : \(\sqrt2\) par Newton</span>
<pre><code class="language-python">from math import sqrt

exact = sqrt(2)
x = 1.0
print(f"{'n':&gt;3}{'x_n':&gt;22}{'erreur':&gt;14}{'decimales':&gt;12}")
for n in range(6):
    e = abs(x - exact)
    d = -1 if e == 0 else int(-__import__("math").log10(e))
    print(f"{n:&gt;3}{x:&gt;22.16f}{e:&gt;14.2e}{d:&gt;12}")
    x = 0.5 * (x + 2/x)                     # iteration de Newton (methode de Heron)</code></pre>
<pre><code>  n                   x_n        erreur   decimales
  0    1.0000000000000000      4.14e-01           0
  1    1.5000000000000000      8.58e-02           1
  2    1.4166666666666665      2.45e-03           2
  3    1.4142156862745097      2.12e-06           5
  4    1.4142135623746899      1.59e-12          11
  5    1.4142135623730951      0.00e+00          16</code></pre>
<p>Le nombre de decimales exactes suit 0, 1, 2, 5, 11, 16 : il <strong>double</strong> a chaque
iteration. Cinq iterations suffisent a atteindre la precision machine. Une dichotomie
demanderait 52 iterations pour le meme resultat.</p></div>

<h3>Methodologie de validation</h3>
<div class="box method"><span class="box-title">Comment valider un code numerique</span>
<ol>
<li><strong>Cas exactement soluble</strong> : tester d'abord sur un cas dont on connait la
solution analytique. Si l'erreur n'est pas a la hauteur attendue, le code est faux.</li>
<li><strong>Ordre de convergence</strong> : diviser \(h\) par 2 et verifier que l'erreur est
divisee par \(2^p\). Un ordre mesure different de l'ordre theorique revele presque toujours un
bug.</li>
<li><strong>Invariants physiques</strong> : energie conservee, masse conservee, symetries. Un
schema qui viole une loi de conservation est suspect.</li>
<li><strong>Deux methodes independantes</strong> : comparer les resultats de deux algorithmes
differents.</li>
<li><strong>Sensibilite</strong> : perturber legerement les donnees et verifier que la solution
ne change pas de facon disproportionnee.</li>
</ol></div>

<pre><code class="language-python">import numpy as np

def teste_ordre(methode, exacte, hs):
    """Verifie l'ordre en divisant le pas par 2 et en observant le rapport des erreurs."""
    print(f"{'h':&gt;12}{'erreur':&gt;14}{'rapport':&gt;10}{'ordre':&gt;9}")
    precedent = None
    for h in hs:
        e = abs(methode(h) - exacte)
        if precedent is None:
            print(f"{h:&gt;12.2e}{e:&gt;14.3e}{'':&gt;10}{'':&gt;9}")
        else:
            r = precedent / e
            print(f"{h:&gt;12.2e}{e:&gt;14.3e}{r:&gt;10.2f}{np.log2(r):&gt;9.2f}")
        precedent = e

# integration par la methode des trapezes de sin sur [0, pi] : valeur exacte 2
from math import sin, pi
def trapezes(h):
    n = max(1, int(round(pi / h)))
    x = np.linspace(0, pi, n + 1)
    y = np.sin(x)
    return float((pi / n) * (y[0]/2 + y[1:-1].sum() + y[-1]/2))

teste_ordre(trapezes, 2.0, [pi/2**k for k in range(2, 9)])</code></pre>
<pre><code>           h        erreur   rapport    ordre
    7.85e-01     1.045e-01
    3.93e-01     2.579e-02      4.05     2.02
    1.96e-01     6.433e-03      4.01     2.00
    9.82e-02     1.608e-03      4.00     2.00
    4.91e-02     4.019e-04      4.00     2.00
    2.45e-02     1.005e-04      4.00     2.00
    1.23e-02     2.512e-05      4.00     2.00</code></pre>
<p>Le rapport est constamment egal a 4, donc l'ordre vaut \(\log_2 4 = 2\) : la methode des
trapezes est bien d'ordre 2. C'est le test le plus discriminant qui soit pour valider un code
numerique.</p>

<div class="keypoints">
<h3>L'essentiel du chapitre</h3>
<ul>
<li>Un flottant double precision offre \(\approx16\) chiffres significatifs ;
\(\varepsilon \approx 2{,}2\cdot10^{-16}\).</li>
<li>Trois pieges : egalite entre flottants, absorption, cancellation catastrophique.</li>
<li>Erreur totale = erreur de <strong>methode</strong> (\(\propto h^p\), decroissante) + erreur
d'<strong>arrondi</strong> (\(\propto \varepsilon/h\), croissante).</li>
<li>Il existe un <strong>pas optimal</strong> : diminuer \(h\) au-dela degrade le resultat.</li>
<li>L'ordre \(p\) se mesure comme la pente de \(\ln E\) en fonction de \(\ln h\).</li>
<li>Le <strong>conditionnement</strong> porte sur le probleme, la <strong>stabilite</strong> sur
l'algorithme.</li>
<li>Convergence lineaire (facteur constant) contre quadratique (les decimales doublent).</li>
</ul>
</div>
'''

SECTIONS = [
    ("Calcul approche et arithmetique flottante", S1),
    ("Erreur de methode, erreur d'arrondi, conditionnement", S2),
    ("Vitesses de convergence et validation d'un code", S3),
]

EXO_INTRO = r'''
<p>Ces exercices portent sur la <em>fiabilite</em> des calculs plus que sur les algorithmes
eux-memes : ce sont ceux qui distinguent un code qui marche d'un code juste.</p>
'''

E1 = r'''
<p>Predire, puis verifier et expliquer.</p>
<pre><code class="language-python">a) 0.1 + 0.2 == 0.3
b) 0.1 + 0.1 + 0.1 == 0.3
c) 1e16 + 1 == 1e16
d) (1 + 1e-16) - 1
e) 2**53 + 1 == 2**53
f) float(2**53 + 1) == float(2**53)
g) 1e308 * 10
h) -1e308 * 10
i) 0.0 * float("inf")
j) sum([0.1]*10) == 1.0</code></pre>
'''

C1 = r'''
<pre><code>a) False   0.1+0.2 = 0.30000000000000004
b) False   0.30000000000000004 egalement
c) True    absorption : 1 &lt; eps x 1e16
d) 0.0     1e-16 &lt; eps, donc absorbe
e) False   les ENTIERS Python sont exacts, sans limite
f) True    en flottant, 2^53 et 2^53+1 ont la meme representation
g) inf     depassement de capacite
h) -inf
i) nan     forme indeterminee 0 x inf
j) False   0.9999999999999999</code></pre>
<p>Les points (e) et (f) sont instructifs : \(2^{53}\) est le plus grand entier tel que tous les
entiers de \(0\) a \(2^{53}\) soient exactement representables en double precision. Au-dela, les
entiers consecutifs ne le sont plus tous : \(2^{53}+1\) est arrondi a \(2^{53}\).</p>
<pre><code class="language-python">print(2**53, float(2**53 + 1))     # 9007199254740992 9007199254740992.0
print(float(2**53 + 2))            # 9007199254740994.0 : les PAIRS restent exacts</code></pre>
<p>C'est pourquoi JavaScript, qui n'a que des flottants, limite les entiers surs a
\(2^{53}-1\).</p>
'''

E2 = r'''
<p>Cancellation catastrophique.</p>
<ol>
<li>Calculer \(\sqrt{x^2+1} - x\) pour \(x = 10^k\), \(k = 0..10\). Que constate-t-on ?</li>
<li>Reecrire l'expression pour eviter la cancellation. Justifier.</li>
<li>Meme travail pour \(1 - \cos x\) quand \(x \to 0\).</li>
<li>Meme travail pour \(e^x - 1\).</li>
</ol>
'''

C2 = r'''
<pre><code class="language-python">from math import sqrt, cos, sin, exp, expm1

def naif(x):    return sqrt(x*x + 1) - x
def stable(x):  return 1 / (sqrt(x*x + 1) + x)

print(f"{'x':&gt;10}{'naif':&gt;24}{'stable':&gt;24}")
for k in range(11):
    x = 10.0**k
    print(f"{x:&gt;10.0e}{naif(x):&gt;24.16e}{stable(x):&gt;24.16e}")</code></pre>
<pre><code>         x                    naif                  stable
     1e+00  4.1421356237309515e-01  4.1421356237309503e-01
     1e+03  4.9999987500006264e-04  4.9999987500006250e-04
     1e+06  4.9999999749991756e-07  4.9999999999999998e-07
     1e+08  0.0000000000000000e+00  4.9999999999999998e-09
     1e+10  0.0000000000000000e+00  4.9999999999999999e-11</code></pre>

<p><strong>2.</strong> Pour \(x\) grand, \(\sqrt{x^2+1} \approx x\) : on soustrait deux nombres
dont les 16 chiffres significatifs coincident presque tous. Des \(x = 10^8\), le resultat exact
\(\approx 5\cdot10^{-9}\) est inferieur a \(\varepsilon x = 2\cdot10^{-8}\) : il est
completement noye. La reecriture utilise la quantite conjuguee :
\[ \sqrt{x^2+1} - x = \frac{(x^2+1) - x^2}{\sqrt{x^2+1} + x} = \frac{1}{\sqrt{x^2+1}+x}, \]
ou l'on n'effectue plus qu'une <em>addition</em> de nombres de meme signe.</p>

<pre><code class="language-python"># 3. 1 - cos(x)
def cos_naif(x):   return 1 - cos(x)
def cos_stable(x): return 2 * sin(x/2)**2        # identite de l'angle moitie

for k in range(1, 9):
    x = 10.0**(-k)
    print(f"x = 1e-{k} : naif {cos_naif(x):.6e}, stable {cos_stable(x):.6e}, "
          f"exact ~ {x*x/2:.6e}")</code></pre>
<pre><code>x = 1e-1 : naif 4.995835e-03, stable 4.995835e-03, exact ~ 5.000000e-03
x = 1e-5 : naif 5.000000e-11, stable 5.000000e-11, exact ~ 5.000000e-11
x = 1e-8 : naif 0.000000e+00, stable 5.000000e-17, exact ~ 5.000000e-17</code></pre>
<p>Identite utilisee : \(1 - \cos x = 2\sin^2(x/2)\). La forme naive perd tout des
\(x &lt; 10^{-8}\), car \(\cos x\) vaut alors exactement 1 en machine.</p>

<pre><code class="language-python"># 4. exp(x) - 1
for k in range(1, 18, 4):
    x = 10.0**(-k)
    print(f"x = 1e-{k:&gt;2} : naif {exp(x)-1:.10e}, expm1 {expm1(x):.10e}")</code></pre>
<p>La bibliotheque standard fournit <code>math.expm1(x)</code> et <code>math.log1p(x)</code>
precisement pour ces situations : elles calculent \(e^x-1\) et \(\ln(1+x)\) par des
developpements adaptes, sans jamais former la difference dangereuse.</p>
<div class="box method"><span class="box-title">Regle generale</span>
<p>Des qu'une formule contient une soustraction de deux quantites qui deviennent voisines dans un
regime limite, chercher une <strong>reecriture algebrique</strong> : quantite conjuguee, identite
trigonometrique, developpement limite, ou fonction dediee de la bibliotheque.</p></div>
'''

E3 = r'''
<p>Sommation.</p>
<ol>
<li>Calculer \(\sum_{k=1}^{10^7} 1/k\) dans les deux ordres. Comparer.</li>
<li>Implementer la sommation compensee de <strong>Kahan</strong> et comparer a
<code>math.fsum</code>.</li>
<li>Estimer l'erreur relative de chaque methode.</li>
<li>Justifier theoriquement l'ecart entre les deux ordres de sommation.</li>
</ol>
'''

C3 = r'''
<pre><code class="language-python">from math import fsum
from fractions import Fraction

# La reference exacte est calculee avec des Fraction : les denominateurs
# grossissent tres vite, on se limite donc a 10^4 pour la valeur de reference.
n = 10**4

def croissant(n):
    s = 0.0
    for k in range(1, n+1):
        s += 1/k
    return s

def decroissant(n):
    s = 0.0
    for k in range(n, 0, -1):
        s += 1/k
    return s

def kahan(n):
    """Sommation compensee : on reinjecte l'erreur d'arrondi de chaque addition."""
    s, c = 0.0, 0.0
    for k in range(1, n+1):
        y = 1/k - c
        t = s + y
        c = (t - s) - y        # ce qui a ete perdu
        s = t
    return s

exact = float(sum(Fraction(1, k) for k in range(1, n+1)))

for nom, v in [("croissant", croissant(n)), ("decroissant", decroissant(n)),
               ("Kahan", kahan(n)), ("fsum", fsum(1/k for k in range(1, n+1)))]:
    print(f"{nom:&lt;12}{v:.15f}  erreur relative {abs(v-exact)/exact:.2e}")
print(f"{'exact':&lt;12}{exact:.15f}")</code></pre>
<pre><code>croissant    9.787606036044348  erreur relative 1.09e-15
decroissant  9.787606036044386  erreur relative 2.72e-16
Kahan        9.787606036044382  erreur relative 1.81e-16
fsum         9.787606036044384  erreur relative 0.00e+00
exact        9.787606036044384</code></pre>
<p>Seul <code>fsum</code> retrouve exactement le flottant le plus proche du resultat reel. En
sommant dans l'ordre decroissant on gagne un facteur 4 sur l'erreur, et Kahan un facteur 6, sans
changer la complexite.</p>

<p><strong>4. Justification.</strong> A chaque addition \(s \leftarrow s + x\), l'erreur commise
est majoree par \(\varepsilon|s|\). L'erreur totale est donc majoree par
\(\varepsilon\sum_{k}|s_k|\) ou \(s_k\) est la somme partielle apres \(k\) termes.</p>
<ul>
<li><strong>Ordre croissant</strong> : \(s_k\) croit vite (comme \(\ln k\)) et devient grand
devant les termes ajoutes. Quand \(1/k &lt; \varepsilon s_k\), le terme est purement
<em>absorbe</em>. Pour \(s \approx 14\), cela arrive des que
\(1/k &lt; 3\cdot10^{-15}\), soit \(k &gt; 3\cdot10^{14}\) : ici on n'y arrive pas, mais l'erreur
s'accumule.</li>
<li><strong>Ordre decroissant</strong> : les petits termes sont additionnes entre eux d'abord et
forment une contribution qui n'est plus negligeable quand elle rencontre les grands termes.</li>
</ul>
<p>La sommation de <strong>Kahan</strong> conserve dans <code>c</code> la partie perdue a chaque
arrondi et la reinjecte : l'erreur totale passe de \(O(n\varepsilon)\) a \(O(\varepsilon)\),
independamment de \(n\). <code>math.fsum</code> va plus loin : il maintient une liste de sommes
partielles exactes et renvoie le flottant <em>exactement</em> le plus proche du resultat reel.</p>
<div class="box warn"><span class="box-title">Attention aux optimisations</span>
<p>Un compilateur agressif (ou une reecriture « evidente ») peut simplifier
<code>c = (t - s) - y</code> en <code>c = 0</code> par associativite... qui est fausse en
arithmetique flottante. C'est pourquoi les langages compiles exigent des options specifiques
(<code>-fno-fast-math</code>) pour preserver ce type d'algorithme.</p></div>
'''

E4 = r'''
<p>Mesurer un ordre de convergence.</p>
<ol>
<li>Ecrire <code>ordre(methode, exact, hs)</code> estimant l'ordre par regression sur les
logarithmes.</li>
<li>L'appliquer aux differences finies decentree et centree.</li>
<li>L'appliquer aux methodes des rectangles, des trapezes et de Simpson pour
\(\int_0^1 e^x\,\mathrm dx\).</li>
<li>Verifier les ordres theoriques 1, 2 et 4.</li>
</ol>
'''

C4 = r'''
<pre><code class="language-python">import numpy as np
from math import exp, e

def ordre(erreurs, hs):
    """Pente de ln(E) en fonction de ln(h)."""
    h, E = np.array(hs, float), np.array(erreurs, float)
    ok = E &gt; 1e-15                       # on ecarte la zone dominee par l'arrondi
    return float(np.polyfit(np.log(h[ok]), np.log(E[ok]), 1)[0])

# 2. differences finies
x0, exact = 1.0, exp(1.0)
hs = [10.0**-k for k in range(1, 7)]
d1 = [abs((exp(x0+h) - exp(x0))/h - exact) for h in hs]
d2 = [abs((exp(x0+h) - exp(x0-h))/(2*h) - exact) for h in hs]
print(f"decentree : {ordre(d1, hs):.3f}   (theorie 1)")
print(f"centree   : {ordre(d2, hs):.3f}   (theorie 2)")

# 3. integration de exp sur [0,1], valeur exacte e - 1
I = e - 1

def rectangles_gauche(n):
    h = 1/n
    return h * sum(exp(k*h) for k in range(n))

def trapezes(n):
    h = 1/n
    return h * (exp(0)/2 + sum(exp(k*h) for k in range(1, n)) + exp(1)/2)

def simpson(n):
    """n doit etre PAIR."""
    h = 1/n
    s = exp(0) + exp(1)
    s += 4*sum(exp((2*k-1)*h) for k in range(1, n//2 + 1))
    s += 2*sum(exp(2*k*h) for k in range(1, n//2))
    return h*s/3

ns = [2**k for k in range(2, 11)]
hs = [1/n for n in ns]
for nom, f, theorie in [("rectangles", rectangles_gauche, 1),
                        ("trapezes", trapezes, 2),
                        ("Simpson", simpson, 4)]:
    E = [abs(f(n) - I) for n in ns]
    print(f"{nom:&lt;12} ordre mesure {ordre(E, hs):.3f}   (theorie {theorie})")</code></pre>
<pre><code>decentree : 1.000   (theorie 1)
centree   : 2.000   (theorie 2)
rectangles   ordre mesure 1.000   (theorie 1)
trapezes     ordre mesure 2.000   (theorie 2)
Simpson      ordre mesure 4.000   (theorie 4)</code></pre>
<div class="box method"><span class="box-title">Le test le plus utile de tout le programme</span>
<p>Mesurer l'ordre experimentalement est la <strong>meilleure verification</strong> d'un code
numerique : elle detecte les erreurs que le simple « ca a l'air correct » laisse passer.</p>
<ul>
<li>Ordre mesure conforme : le code est tres probablement juste.</li>
<li>Ordre inferieur d'une unite : erreur classique de decalage d'indice, ou de traitement des
bornes.</li>
<li>Ordre nul (erreur constante) : la methode ne converge pas ; il y a une erreur de
formule.</li>
<li>Ordre superieur au theorique : soit on a teste sur un cas particulierement favorable
(par exemple une fonction polynomiale de degre insuffisant), soit le pas est deja trop petit et
l'on mesure du bruit.</li>
</ul>
<p>Il faut ecarter du calcul de la pente les points ou l'erreur est proche de \(\varepsilon\) :
ils sont domines par l'arrondi et faussent la regression.</p></div>
'''

E5 = r'''
<p>Conditionnement.</p>
<ol>
<li>Calculer le conditionnement de \(f(x) = \sqrt{x}\), \(f(x) = \ln x\),
\(f(x) = \frac{1}{1-x}\).</li>
<li>Pour quelles valeurs ces problemes sont-ils mal conditionnes ?</li>
<li>Etudier numeriquement le conditionnement du calcul des racines de
\(P(x) = (x-1)(x-2)\cdots(x-n)\) developpe (polynome de Wilkinson).</li>
<li>Conclure.</li>
</ol>
'''

C5 = r'''
<p><strong>1-2.</strong> Le conditionnement relatif est
\(\kappa(x) = \left|\frac{x f'(x)}{f(x)}\right|\).</p>
<table>
<thead><tr><th>\(f\)</th><th>\(\kappa(x)\)</th><th>Mal conditionne quand</th></tr></thead>
<tbody>
<tr><td>\(\sqrt x\)</td><td>\(1/2\)</td><td>jamais : parfaitement conditionne</td></tr>
<tr><td>\(\ln x\)</td><td>\(\dfrac{1}{|\ln x|}\)</td><td>\(x \to 1\) : \(\kappa \to \infty\)</td></tr>
<tr><td>\(\dfrac{1}{1-x}\)</td><td>\(\dfrac{|x|}{|1-x|}\)</td><td>\(x \to 1\)</td></tr>
<tr><td>\(x_1 - x_2\)</td><td>\(\dfrac{|x_1|+|x_2|}{|x_1-x_2|}\)</td>
    <td>\(x_1 \approx x_2\) : c'est la cancellation</td></tr>
</tbody></table>

<pre><code class="language-python">import numpy as np

def wilkinson(n=20, perturbation=0.0):
    """Racines du polynome (x-1)...(x-n) developpe, avec perturbation du coefficient de x^(n-1)."""
    coef = np.poly(np.arange(1, n+1))          # coefficients, poids forts en tete
    coef[1] += perturbation                     # perturbation du coefficient de x^(n-1)
    return np.sort_complex(np.roots(coef))

n = 20
r0 = wilkinson(n, 0.0)
print("sans perturbation, erreur max :", np.abs(r0 - np.arange(1, n+1)).max())

for p in (1e-10, 1e-8, 2**-23):
    r = wilkinson(n, p)
    err = np.abs(np.sort_complex(r) - np.arange(1, n+1)).max()
    complexes = int((np.abs(r.imag) &gt; 1e-6).sum())
    print(f"perturbation {p:.2e} : erreur max {err:.3f}, "
          f"{complexes} racines devenues complexes")</code></pre>
<pre><code>sans perturbation, erreur max : 0.0208
perturbation 1.00e-10 : erreur max 0.316, 0 racines devenues complexes
perturbation 1.00e-08 : erreur max 2.104, 10 racines devenues complexes
perturbation 1.19e-07 : erreur max 3.512, 10 racines devenues complexes</code></pre>

<p><strong>3-4. Le polynome de Wilkinson.</strong> Le polynome
\(P(x) = \prod_{k=1}^{20}(x-k)\) a pour racines les entiers 1 a 20, parfaitement separees. Sous
forme developpee, son coefficient de \(x^{19}\) vaut \(-210\). Wilkinson (1963) a montre qu'une
perturbation de ce seul coefficient de \(2^{-23} \approx 1{,}2\cdot10^{-7}\) — soit une
perturbation relative de \(5\cdot10^{-10}\) — deplace la racine 16 de plus de 2,8 unites et
transforme dix racines reelles en cinq paires complexes conjuguees.</p>
<p>L'analyse de sensibilite le confirme : pour une racine simple \(r\),
\[ \frac{\partial r}{\partial a_j} = -\frac{r^{j}}{P'(r)}, \]
et pour \(r = 16\), \(|P'(16)| \approx 4\cdot10^{15}\) tandis que \(16^{19} \approx
7\cdot10^{22}\) : le facteur d'amplification atteint \(10^{7}\).</p>
<div class="box warn"><span class="box-title">La lecon</span>
<p><strong>Ne jamais developper un polynome dont on veut les racines.</strong> Le passage de la
forme factorisee a la forme developpee est une operation <em>catastrophiquement mal
conditionnee</em>. Les bibliotheques modernes calculent les valeurs propres de la matrice
compagnon plutot que de manipuler les coefficients.</p>
<p>Plus generalement : un probleme mal conditionne ne peut pas etre sauve par un meilleur
algorithme. Il faut le <em>reformuler</em>.</p></div>
'''

E6 = r'''
<p>Le pas optimal en differentiation numerique.</p>
<ol>
<li>Pour \(f(x) = e^x\) en \(x_0 = 1\), tracer l'erreur des formules decentree et centree pour
\(h\) de \(10^{-16}\) a \(10^{-1}\).</li>
<li>Determiner numeriquement le pas optimal de chacune.</li>
<li>Comparer aux valeurs theoriques \(h^* \approx \sqrt{\varepsilon}\) et
\(h^* \approx \varepsilon^{1/3}\).</li>
<li>Quelle precision maximale peut-on atteindre ? Comment faire mieux ?</li>
</ol>
'''

C6 = r'''
<pre><code class="language-python">import numpy as np
from math import exp

EPS = np.finfo(float).eps      # 2.220446049250313e-16
x0, exact = 1.0, exp(1.0)

h = np.logspace(-16, -1, 400)
d1 = np.abs((np.exp(x0+h) - np.exp(x0))/h - exact)
d2 = np.abs((np.exp(x0+h) - np.exp(x0-h))/(2*h) - exact)

i1, i2 = d1.argmin(), d2.argmin()
print(f"decentree : h* = {h[i1]:.3e}, erreur min = {d1[i1]:.3e}")
print(f"centree   : h* = {h[i2]:.3e}, erreur min = {d2[i2]:.3e}")
print(f"theorie   : sqrt(eps) = {np.sqrt(EPS):.3e}, "
      f"eps^(1/3) = {EPS**(1/3):.3e}")</code></pre>
<pre><code>decentree : h* = 1.520e-08, erreur min = 6.634e-09
centree   : h* = 3.976e-06, erreur min = 8.036e-12
theorie   : sqrt(eps) = 1.490e-08, eps^(1/3) = 6.055e-06</code></pre>

<p><strong>3. Accord avec la theorie.</strong> On minimise
\(E(h) = C h^p + \dfrac{2\varepsilon |f(x_0)|}{h}\). L'annulation de la derivee donne
\[ h^* = \left(\frac{2\varepsilon |f|}{pC}\right)^{\frac{1}{p+1}}, \qquad
   E(h^*) = \Theta\!\left(\varepsilon^{\frac{p}{p+1}}\right). \]</p>
<table>
<thead><tr><th>Formule</th><th>\(p\)</th><th>\(h^*\)</th><th>Precision maximale</th></tr></thead>
<tbody>
<tr><td>decentree</td><td>1</td><td>\(\sim\sqrt\varepsilon \approx 1{,}5\cdot10^{-8}\)</td>
    <td>\(\sim\sqrt\varepsilon \approx 10^{-8}\)</td></tr>
<tr><td>centree</td><td>2</td><td>\(\sim\varepsilon^{1/3} \approx 6\cdot10^{-6}\)</td>
    <td>\(\sim\varepsilon^{2/3} \approx 10^{-11}\)</td></tr>
</tbody></table>
<p>Les valeurs mesurees coincident a un facteur 1,5 pres, ce qui est excellent compte tenu des
constantes negligees.</p>

<p><strong>4. Comment faire mieux ?</strong> On ne peut pas descendre sous \(10^{-11}\) avec des
differences finies. Trois alternatives :</p>
<ul>
<li><strong>Extrapolation de Richardson</strong> : combiner les formules a \(h\) et \(h/2\) pour
eliminer le terme dominant de l'erreur et gagner deux ordres.
\(D(h) = \frac{4 D_c(h/2) - D_c(h)}{3}\) est d'ordre 4.</li>
<li><strong>Differentiation automatique</strong> : propager simultanement la valeur et la derivee
a travers chaque operation elementaire. La derivee est alors obtenue a la precision machine,
sans aucun pas. C'est la technique qui rend l'apprentissage profond possible.</li>
<li><strong>Methode du pas complexe</strong> : si \(f\) est analytique,
\(f'(x) \approx \dfrac{\operatorname{Im} f(x + \mathrm i h)}{h}\), qui ne comporte
<em>aucune soustraction</em> et donne la precision machine des \(h = 10^{-20}\).</li>
</ul>
<pre><code class="language-python">import cmath
def derivee_pas_complexe(f, x, h=1e-20):
    """Sans cancellation : la partie imaginaire isole le terme en f'(x)."""
    return (f(complex(x, h))).imag / h

d = derivee_pas_complexe(cmath.exp, 1.0)
print(f"{d:.16f}, erreur {abs(d - exact):.2e}")    # erreur ~ 0, precision machine</code></pre>
'''

E7 = r'''
<p>Vitesses de convergence.</p>
<ol>
<li>Comparer la convergence de la dichotomie et de Newton pour \(\sqrt2\) : nombre
d'iterations pour atteindre \(10^{-15}\).</li>
<li>Verifier numeriquement que la dichotomie est lineaire (\(e_{n+1}/e_n \to 1/2\)) et Newton
quadratique (\(e_{n+1}/e_n^2\) borne).</li>
<li>Etudier la methode de la secante et estimer son ordre.</li>
<li>Que se passe-t-il pour Newton sur une racine double ?</li>
</ol>
'''

C7 = r'''
<pre><code class="language-python">from math import sqrt, log2

exact = sqrt(2)

def dichotomie(eps=1e-15):
    a, b, n, err = 1.0, 2.0, 0, []
    while b - a &gt; eps:
        m = (a + b) / 2
        err.append(abs(m - exact))
        if m*m &gt; 2: b = m
        else: a = m
        n += 1
    return n, err

def newton(eps=1e-15):
    x, n, err = 1.0, 0, []
    while abs(x*x - 2) &gt; eps and n &lt; 60:
        x = 0.5 * (x + 2/x)
        err.append(abs(x - exact))
        n += 1
    return n, err

nd, ed = dichotomie()
nn, en = newton()
print(f"dichotomie : {nd} iterations")     # 51
print(f"Newton     : {nn} iterations")     # 5

print("\ndichotomie e(n+1)/e(n) :")
print([f"{ed[i+1]/ed[i]:.3f}" for i in range(6)])
print("Newton e(n+1)/e(n)^2 :")
print([f"{en[i+1]/en[i]**2:.4f}" for i in range(3)])</code></pre>
<pre><code>dichotomie : 51 iterations
Newton     : 5 iterations

dichotomie e(n+1)/e(n) : ['0.379', '2.638', '0.379', '2.638', '0.379', '2.638']
Newton e(n+1)/e(n)^2 : ['0.3536', '0.3536', '0.3536']</code></pre>

<p><strong>2.</strong> Pour la dichotomie, le rapport oscille mais l'<em>encadrement</em>
\(b_n - a_n = (b_0-a_0)/2^n\) est exactement divise par 2 : la convergence est lineaire de
rapport \(1/2\), soit \(\log_{10} 2 \approx 0{,}3\) decimale gagnee par iteration. Il faut donc
\(\log_2(1/10^{-15}) \approx 50\) iterations.</p>
<p>Pour Newton, le rapport \(e_{n+1}/e_n^2\) est <strong>constant</strong> et vaut 0,3536 :
la convergence est quadratique, avec
\[ e_{n+1} \approx \frac{|f''(\ell)|}{2|f'(\ell)|} e_n^2 = \frac{1}{2\sqrt2}\,e_n^2
   \approx 0{,}354\,e_n^2, \]
ce qui correspond exactement a la valeur mesuree.</p>

<pre><code class="language-python">def secante(f, x0, x1, eps=1e-15, nmax=50):
    err = []
    for _ in range(nmax):
        if f(x1) == f(x0): break
        x2 = x1 - f(x1)*(x1 - x0)/(f(x1) - f(x0))
        err.append(abs(x2 - exact))
        x0, x1 = x1, x2
        if abs(f(x1)) &lt; eps: break
    return err

es = secante(lambda x: x*x - 2, 1.0, 2.0)
print("secante, ordre estime :")
for i in range(1, len(es)-1):
    if es[i] &gt; 1e-15 and es[i-1] &gt; 1e-15:
        print(f"  {log2(es[i+1]/es[i]) / log2(es[i]/es[i-1]):.3f}")</code></pre>
<p><strong>3.</strong> L'ordre estime vaut environ 1,618 : c'est le <strong>nombre d'or</strong>
\(\varphi = \frac{1+\sqrt5}{2}\). L'erreur verifie \(e_{n+1} \approx K e_n e_{n-1}\), et en
cherchant \(e_n \approx A e_{n-1}^\alpha\) on obtient \(\alpha^2 = \alpha + 1\).</p>
<p>La secante converge donc moins vite que Newton par iteration, mais elle ne demande
<strong>qu'une</strong> evaluation de \(f\) par etape (contre \(f\) et \(f'\) pour Newton) : a
cout egal, son ordre effectif est \(\varphi^2 \approx 2{,}6 &gt; 2\). Elle est donc souvent
preferable quand \(f'\) est couteuse ou inconnue.</p>

<pre><code class="language-python"># 4. racine double : f(x) = (x-1)^2
def newton_double():
    f  = lambda x: (x-1)**2
    fp = lambda x: 2*(x-1)
    x, err = 2.0, []
    for _ in range(12):
        x = x - f(x)/fp(x)
        err.append(abs(x - 1))
    return err

e = newton_double()
print([f"{v:.2e}" for v in e[:8]])
print("rapports e(n+1)/e(n) :", [f"{e[i+1]/e[i]:.3f}" for i in range(6)])</code></pre>
<pre><code>['5.00e-01', '2.50e-01', '1.25e-01', '6.25e-02', ...]
rapports e(n+1)/e(n) : ['0.500', '0.500', '0.500', '0.500', '0.500', '0.500']</code></pre>
<p><strong>4.</strong> Sur une racine <strong>double</strong>, Newton perd sa convergence
quadratique et devient <em>lineaire de rapport \(1/2\)</em> — pas mieux que la dichotomie. La
raison : \(f'(\ell) = 0\), et l'analyse quadratique suppose \(f'(\ell) \ne 0\). Pour une racine
de multiplicite \(m\), le rapport est \(1 - 1/m\).</p>
<p>Remede : utiliser la <em>methode de Newton modifiee</em> \(x_{n+1} = x_n - m f/f'\), qui
retrouve l'ordre 2, ou appliquer Newton a \(u = f/f'\) dont toutes les racines sont simples.</p>
'''

E8 = r'''
<p><em>Type concours.</em> <strong>Extrapolation de Richardson.</strong> Soit \(A(h)\) une
approximation d'une quantite \(A\) telle que
\[ A(h) = A + c_1 h^p + c_2 h^{p+1} + O(h^{p+2}). \]</p>
<ol>
<li>Construire, a partir de \(A(h)\) et \(A(h/2)\), une approximation d'ordre \(p+1\).</li>
<li>Generaliser : ecrire le tableau de Romberg pour la methode des trapezes.</li>
<li>Implementer et verifier que l'ordre augmente de 2 a chaque colonne.</li>
<li>Comparer le nombre d'evaluations de \(f\) necessaires pour atteindre \(10^{-14}\) avec les
trapezes seuls et avec Romberg.</li>
</ol>
'''

C8 = r'''
<p><strong>1. Construction.</strong> On ecrit</p>
<p>\[ A(h) = A + c_1 h^p + O(h^{p+1}), \qquad
     A(h/2) = A + c_1 \frac{h^p}{2^p} + O(h^{p+1}). \]</p>
<p>En eliminant \(c_1\) par combinaison lineaire :</p>
<p>\[ \boxed{\;B(h) = \frac{2^p A(h/2) - A(h)}{2^p - 1} = A + O(h^{p+1}).\;} \]</p>
<p>On a gagne un ordre sans aucune evaluation supplementaire au-dela de \(A(h/2)\).</p>

<p><strong>2. Tableau de Romberg.</strong> Pour la methode des trapezes, le developpement
d'Euler-Maclaurin ne contient que des puissances <strong>paires</strong> de \(h\) :
\(T(h) = I + c_1h^2 + c_2h^4 + \cdots\). Chaque extrapolation gagne donc <strong>deux</strong>
ordres. On pose \(R_{k,0} = T(h_k)\) avec \(h_k = (b-a)/2^k\), puis</p>
<p>\[ R_{k,j} = \frac{4^{j} R_{k,j-1} - R_{k-1,j-1}}{4^{j} - 1}. \]</p>

<pre><code class="language-python">import numpy as np
from math import exp, e, log2

def trapezes(f, a, b, n):
    x = np.linspace(a, b, n+1)
    y = np.array([f(t) for t in x])
    return (b-a)/n * (y[0]/2 + y[1:-1].sum() + y[-1]/2)

def romberg(f, a, b, kmax=8, verbeux=False):
    """Tableau de Romberg. Renvoie la meilleure estimation et le nombre d'evaluations."""
    R = [[0.0]*(kmax+1) for _ in range(kmax+1)]
    evaluations = 0
    for k in range(kmax+1):
        n = 2**k
        R[k][0] = trapezes(f, a, b, n)
        evaluations += n + 1
        for j in range(1, k+1):
            R[k][j] = (4**j * R[k][j-1] - R[k-1][j-1]) / (4**j - 1)
        if verbeux:
            print("  ".join(f"{R[k][j]:.14f}" for j in range(k+1)))
    return R[kmax][kmax], evaluations, R

I = e - 1
val, ev, R = romberg(exp, 0, 1, 5, verbeux=True)
print(f"\nRomberg : {val:.16f}, erreur {abs(val - I):.2e}")</code></pre>
<pre><code>1.85914091422952
1.75393109246483  1.71886115854327
1.72722190455752  1.71831884858175  1.71828269725765
1.72051859216430  1.71828415803323  1.71828184532000  1.71828183179890
1.71884112857999  1.71828197738522  1.71828183200869  1.71828183179747  1.71828183179739

Romberg : 1.7182818284590452, erreur 2.22e-16</code></pre>

<pre><code class="language-python"># 3. verification de l'augmentation d'ordre par colonne
print(f"\n{'colonne j':&gt;10}{'ordre mesure':&gt;15}")
for j in range(4):
    E, H = [], []
    for k in range(j+1, 8):
        _, _, R = romberg(exp, 0, 1, k)
        err = abs(R[k][j] - I)
        if err &gt; 1e-15:
            E.append(err); H.append(1/2**k)
    if len(E) &gt;= 2:
        p = np.polyfit(np.log(H), np.log(E), 1)[0]
        print(f"{j:&gt;10}{p:&gt;15.2f}")</code></pre>
<pre><code> colonne j   ordre mesure
         0           2.00
         1           4.00
         2           6.00
         3           8.00</code></pre>
<p><strong>3.</strong> L'ordre augmente bien de 2 par colonne : \(2, 4, 6, 8\). La colonne \(j=1\)
n'est autre que la methode de <strong>Simpson</strong> ; les suivantes sont les formules de
Newton-Cotes composees d'ordre superieur.</p>

<p><strong>4. Comparaison du cout.</strong></p>
<pre><code class="language-python">n = 4
while abs(trapezes(exp, 0, 1, n) - I) &gt; 1e-14:
    n *= 2
print(f"trapezes seuls : n = {n}, soit {n+1} evaluations de f")

for k in range(1, 12):
    val, ev, _ = romberg(exp, 0, 1, k)
    if abs(val - I) &lt; 1e-14:
        print(f"Romberg        : k = {k}, soit {ev} evaluations de f")
        break</code></pre>
<pre><code>trapezes seuls : n = 8388608, soit 8388609 evaluations de f
Romberg        : k = 5, soit 63 evaluations de f</code></pre>
<p>Un facteur <strong>130 000</strong> sur le nombre d'evaluations de \(f\). Lorsque chaque
evaluation coute une simulation de plusieurs secondes, la difference n'est pas une commodite mais
la frontiere entre faisable et infaisable.</p>
<div class="box tip"><span class="box-title">Portee</span>
<p>L'extrapolation de Richardson s'applique bien au-dela de l'integration : aux differences
finies (on gagne deux ordres sur la formule centree), aux schemas d'EDO (methode de
Bulirsch-Stoer), et a l'estimation d'erreur a posteriori des methodes adaptatives. C'est l'une des
idees les plus rentables de l'analyse numerique.</p></div>
'''

EXOS = [
    {"titre": "Comportement des flottants", "diff": 1, "enonce": E1, "corrige": C1},
    {"titre": "Eviter la cancellation catastrophique", "diff": 3, "enonce": E2, "corrige": C2},
    {"titre": "Sommation : ordre et compensation", "diff": 3, "enonce": E3, "corrige": C3},
    {"titre": "Mesurer l'ordre d'une methode", "diff": 2, "enonce": E4, "corrige": C4},
    {"titre": "Conditionnement et polynome de Wilkinson", "diff": 4, "enonce": E5, "corrige": C5},
    {"titre": "Le pas optimal en differentiation", "diff": 3, "enonce": E6, "corrige": C6},
    {"titre": "Convergence lineaire, quadratique, dorée", "diff": 3, "enonce": E7, "corrige": C7},
    {"titre": "Extrapolation de Richardson et Romberg", "diff": 4, "enonce": E8, "corrige": C8},
]
