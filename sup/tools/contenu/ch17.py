# -*- coding: utf-8 -*-
"""Chapitre 17 — La bibliotheque NumPy."""

S1 = r'''
<p>Les listes Python sont souples mais lentes pour le calcul numerique : chaque element est un
objet independant, et chaque operation passe par l'interpreteur. NumPy fournit un type
<code>ndarray</code> homogene, stocke de facon contigue, sur lequel les operations sont
executees en C : le gain est d'un facteur 10 a 100.</p>

<div class="box def"><span class="box-title">Definition — <code>ndarray</code></span>
<p>Un <strong>tableau NumPy</strong> est une grille multidimensionnelle d'elements
<strong>tous de meme type</strong> (le <em>dtype</em>), stockes dans un bloc memoire
<strong>contigu</strong>. Sa forme (<em>shape</em>) est le tuple de ses dimensions.</p></div>

<pre><code class="language-python">import numpy as np

a = np.array([1, 2, 3])              # tableau 1D depuis une liste
b = np.array([[1, 2], [3, 4]])       # 2D
a.shape      # (3,)          forme
b.shape      # (2, 2)
b.ndim       # 2             nombre de dimensions
b.size       # 4             nombre total d'elements
b.dtype      # dtype('int64')  type des elements</code></pre>

<h3>Creation de tableaux</h3>
<pre><code class="language-python">np.zeros(5)                    # [0. 0. 0. 0. 0.]        flottants
np.zeros((2, 3))               # matrice 2x3 de zeros
np.ones((2, 2))
np.full((2, 2), 7)             # rempli de 7
np.eye(3)                      # matrice identite 3x3
np.arange(0, 10, 2)            # [0 2 4 6 8]   comme range, mais tableau
np.linspace(0, 1, 5)           # [0. 0.25 0.5 0.75 1.]  n points, bornes INCLUSES
np.random.random((2, 2))       # uniformes dans [0,1[
np.random.randn(3)             # loi normale centree reduite
np.array([1, 2], dtype=float)  # type impose</code></pre>

<div class="box warn"><span class="box-title"><code>arange</code> ou <code>linspace</code> ?</span>
<pre><code class="language-python">np.arange(0, 1, 0.1)      # 10 valeurs, borne 1 EXCLUE, pas fixe
np.linspace(0, 1, 11)     # 11 valeurs, borne 1 INCLUSE, nombre de points fixe</code></pre>
<p>Pour un pas flottant, <strong>toujours preferer <code>linspace</code></strong> :
<code>arange</code> avec un pas non entier accumule les erreurs d'arrondi et peut produire un
element de trop ou de moins. <code>np.arange(0, 0.3, 0.1)</code> donne parfois 3, parfois 4
valeurs selon la plateforme.</p></div>

<h3>Le type des elements</h3>
<pre><code class="language-python">np.array([1, 2, 3]).dtype           # int64
np.array([1.0, 2, 3]).dtype         # float64  : un seul flottant suffit
np.array([1, "a"]).dtype            # &lt;U21     : tout devient chaine !
np.zeros(3, dtype=int)              # [0 0 0]  entiers

t = np.array([1, 2, 3])
t[0] = 3.7                          # 3 : TRONQUE, car le dtype est entier
print(t)                            # [3 2 3]</code></pre>
<div class="box warn"><span class="box-title">Debordement silencieux</span>
<pre><code class="language-python">t = np.array([2**62, 2**62], dtype=np.int64)
print(t.sum())      # -4611686018427387904 : DEBORDEMENT, aucun avertissement

n = 2**62 + 2**62   # 9223372036854775808 : correct, les int Python sont exacts</code></pre>
<p>C'est le prix de la performance : NumPy utilise des entiers machine de taille fixe, comme le
langage C. Les entiers Python natifs, eux, sont de precision illimitee. Sur un calcul entier
susceptible de deborder, verifier le <code>dtype</code> ou utiliser
<code>dtype=object</code>.</p></div>

<h3>Indexation et tranches</h3>
<pre><code class="language-python">A = np.arange(12).reshape(3, 4)
# [[ 0  1  2  3]
#  [ 4  5  6  7]
#  [ 8  9 10 11]]

A[1, 2]        # 6         ligne 1, colonne 2 (et non A[1][2], moins efficace)
A[0]           # [0 1 2 3]     premiere ligne
A[:, 1]        # [1 5 9]       deuxieme COLONNE : impossible aussi simplement en liste
A[0:2, 1:3]    # [[1 2], [5 6]]  sous-bloc
A[::2, ::2]    # une ligne sur deux, une colonne sur deux
A[-1, -1]      # 11
A.T            # transposee (sans copie !)</code></pre>

<div class="box warn"><span class="box-title">Les tranches sont des VUES, pas des copies</span>
<pre><code class="language-python">A = np.arange(5)
B = A[1:4]           # VUE sur la memoire de A
B[0] = 99
print(A)             # [ 0 99  2  3  4]  : A est modifiee !

C = A[1:4].copy()    # copie explicite
C[0] = -1
print(A)             # inchangee</code></pre>
<p>C'est l'inverse du comportement des listes Python, ou <code>t[1:4]</code> cree une copie. La
vue evite des allocations couteuses, mais surprend : en cas de doute, utiliser
<code>.copy()</code>.</p></div>

<h3>Indexation booleenne et avancee</h3>
<pre><code class="language-python">t = np.array([3, -1, 4, -5, 9])

t &gt; 0                     # [True False True False True]  : tableau de booleens
t[t &gt; 0]                  # [3 4 9]        selection
t[t &lt; 0] = 0              # remplacement conditionnel
np.where(t &gt; 2, t, 0)     # [3 0 4 0 9]    "si ... alors ... sinon"
np.nonzero(t)             # indices des elements non nuls

t[[0, 2, 4]]              # [3 4 9]  indexation par liste d'indices
t[np.array([4, 0])]       # [9 3]    dans l'ordre demande</code></pre>
<p>Ces formes remplacent des boucles entieres : <code>t[t &gt; 0]</code> tient en une expression
la ou une liste demanderait une comprehension, et s'execute cent fois plus vite.</p>
'''

S2 = r'''
<h3>Vectorisation : le coeur de NumPy</h3>
<div class="box def"><span class="box-title">Definition</span>
<p><strong>Vectoriser</strong>, c'est remplacer une boucle Python par une operation portant sur le
tableau entier. L'operation est alors executee par une boucle compilee en C, sans passer par
l'interpreteur a chaque element.</p></div>

<pre><code class="language-python">t = np.array([1, 2, 3, 4])

t + 10          # [11 12 13 14]   element par element
t * 2           # [2 4 6 8]
t ** 2          # [1 4 9 16]
t + t           # [2 4 6 8]
t * t           # [1 4 9 16]      produit TERME A TERME, pas matriciel
np.sqrt(t)      # [1. 1.414 1.732 2.]
np.exp(t)       # exponentielle de chaque element
np.sin(t)</code></pre>

<div class="box example"><span class="box-title">Le gain de performance</span>
<pre><code class="language-python">import numpy as np, time

n = 10**7
liste = list(range(n))
tableau = np.arange(n)

t0 = time.perf_counter()
r1 = [x*x for x in liste]
t1 = time.perf_counter()
r2 = tableau ** 2
t2 = time.perf_counter()

print(f"liste  : {t1-t0:.3f} s")     # ~ 1.2 s
print(f"numpy  : {t2-t1:.3f} s")     # ~ 0.02 s
print(f"gain   : {(t1-t0)/(t2-t1):.0f}x")</code></pre>
<p>Facteur 50 a 100. La raison : dans la liste, chaque <code>x*x</code> declenche une recherche de
methode, une allocation d'objet et un increment de compteur de references. Dans le tableau, une
seule boucle C parcourt un bloc memoire contigu, en profitant du cache processeur et des
instructions vectorielles du CPU.</p></div>

<div class="box method"><span class="box-title">Methode — vectoriser une boucle</span>
<pre><code class="language-python"># AVANT : boucle Python
resultat = []
for x in donnees:
    if x &gt; 0:
        resultat.append(sqrt(x))

# APRES : vectorise
donnees = np.array(donnees)
resultat = np.sqrt(donnees[donnees &gt; 0])</code></pre>
<p>Regle : <strong>si une boucle ne fait qu'appliquer la meme operation a chaque element, elle
doit disparaitre</strong>. Les seules boucles legitimes sur un tableau NumPy sont celles dont
chaque tour depend du precedent (recurrences, methodes iteratives).</p></div>

<h3>Fonctions d'agregation</h3>
<pre><code class="language-python">A = np.array([[1, 2, 3], [4, 5, 6]])

A.sum()              # 21       tout le tableau
A.sum(axis=0)        # [5 7 9]        somme des COLONNES (on ecrase les lignes)
A.sum(axis=1)        # [6 15]         somme des LIGNES
A.mean(), A.std()    # moyenne, ecart-type
A.min(), A.max()     # extremums
A.argmin(), A.argmax()   # INDICE de l'extremum (dans le tableau aplati)
A.cumsum()           # [1 3 6 10 15 21]   sommes cumulees
np.median(A)         # 3.5
(A &gt; 3).sum()        # 3   nombre d'elements &gt; 3 (True vaut 1)
(A &gt; 3).any(), (A &gt; 3).all()      # (True, False)</code></pre>
<div class="box tip"><span class="box-title">Retenir l'axe</span>
<p><code>axis=0</code> parcourt les lignes, donc <em>agrege verticalement</em> : le resultat a une
valeur par colonne. <code>axis=1</code> agrege horizontalement : une valeur par ligne. Moyen
mnemotechnique : l'axe indique la dimension qui <strong>disparait</strong>.</p></div>

<h3>Algebre lineaire</h3>
<pre><code class="language-python">A = np.array([[1, 2], [3, 4]])
B = np.array([[0, 1], [1, 0]])
v = np.array([1, 1])

A * B            # produit TERME A TERME : [[0 2], [3 0]]
A @ B            # produit MATRICIEL     : [[2 1], [4 3]]
A.dot(B)         # equivalent
A @ v            # produit matrice-vecteur : [3 7]

np.linalg.det(A)          # -2.0000000000000004
np.linalg.inv(A)          # matrice inverse
np.linalg.solve(A, v)     # resout A x = v  (JAMAIS via inv : moins precis et plus lent)
np.linalg.eig(A)          # valeurs et vecteurs propres
np.linalg.matrix_rank(A)  # rang
np.linalg.norm(v)         # norme euclidienne
A.T                       # transposee
np.trace(A)               # trace</code></pre>
<div class="box warn"><span class="box-title">Ne jamais inverser pour resoudre</span>
<pre><code class="language-python">x = np.linalg.inv(A) @ b       # MAUVAIS : plus lent et moins precis
x = np.linalg.solve(A, b)      # BON : factorisation LU avec pivot</code></pre>
<p>Le calcul de l'inverse coute environ trois fois plus cher qu'une resolution directe, et
amplifie les erreurs d'arrondi. On n'inverse une matrice que si l'on a vraiment besoin de
l'inverse elle-meme, ce qui est rare.</p></div>

<h3>Diffusion (broadcasting)</h3>
<div class="box def"><span class="box-title">Regle</span>
<p>Deux tableaux de formes differentes peuvent etre combines si, en comparant leurs dimensions
<strong>de droite a gauche</strong>, chaque paire est soit egale, soit contient un 1. La
dimension 1 est alors « etiree » sans copie memoire.</p></div>
<pre><code class="language-python">A = np.ones((3, 4))
A + 5                       # (3,4) + scalaire   -&gt; (3,4)
A + np.array([1, 2, 3, 4])  # (3,4) + (4,)       -&gt; ajoute a chaque LIGNE
A + np.array([[1], [2], [3]])   # (3,4) + (3,1)  -&gt; ajoute a chaque COLONNE

x = np.linspace(0, 1, 3)          # (3,)
y = np.linspace(0, 2, 4)          # (4,)
D = x[:, None] - y[None, :]       # (3,1) - (1,4) -&gt; (3,4) : toutes les differences</code></pre>
<pre><code class="language-python"># application : matrice des distances entre n points, sans aucune boucle
P = np.random.random((5, 2))
diff = P[:, None, :] - P[None, :, :]        # (5,5,2)
D = np.sqrt((diff**2).sum(axis=2))          # (5,5) : toutes les distances
assert np.allclose(D, D.T) and np.allclose(np.diag(D), 0)</code></pre>
<p>Le broadcasting evite des boucles imbriquees et l'allocation de tableaux intermediaires : c'est
l'outil qui rend NumPy reellement expressif.</p>
'''

S3 = r'''
<div class="viz" id="viz-np">
<div class="viz-title">Vectorisation : ce que fait NumPy element par element</div>
<div class="viz-controls" style="border-top:none;padding-top:0;margin-top:0">
  <select id="np-op" style="font-family:var(--font-mono);font-size:.88rem;padding:6px 10px;border:1px solid var(--color-rule);border-radius:6px">
    <option value="add">t + 10</option>
    <option value="mul">t * 2</option>
    <option value="sq">t ** 2</option>
    <option value="filt">t[t &gt; 0]</option>
    <option value="where">np.where(t &gt; 0, t, 0)</option>
    <option value="sum">t.sum() (accumulation)</option>
  </select>
  <button class="primary" id="np-init">Initialiser</button>
  <button id="np-step">Element suivant</button>
  <button id="np-all">Tout appliquer</button>
  <span class="viz-step-counter" id="np-count"></span>
</div>
<div class="viz-stage" id="np-stage" style="flex-direction:column;gap:16px;align-items:center;min-height:150px"></div>
<div class="viz-status" id="np-msg">Choisir une operation puis derouler.</div>
</div>

<script>
(function () {
  var t = [3, -1, 4, -5, 9, 2], res = [], i = 0, acc = 0;
  var stage = document.getElementById("np-stage");
  var msg = document.getElementById("np-msg");
  var cnt = document.getElementById("np-count");

  function ligne(vals, actif, titre, classe) {
    var h = '<div style="text-align:center"><div style="font-size:.72rem;color:var(--color-muted);' +
            'letter-spacing:.07em;margin-bottom:6px">' + titre + "</div>" +
            '<div style="display:flex;gap:4px;justify-content:center;flex-wrap:wrap">';
    if (!vals.length) h += '<span style="color:var(--color-muted);font-size:.82rem">(vide)</span>';
    vals.forEach(function (v, k) {
      var c = "cell" + (k === actif ? " active" : (classe || ""));
      h += '<div class="' + c + '">' + v + "</div>";
    });
    return h + "</div></div>";
  }

  function render() {
    var op = document.getElementById("np-op").value;
    stage.innerHTML = ligne(t, i < t.length ? i : -1, "t") +
                      ligne(res, -1, op === "sum" ? "accumulateur" : "resultat", " found");
    cnt.textContent = Math.min(i, t.length) + " / " + t.length + " element(s)";
  }

  function init() {
    res = []; i = 0; acc = 0; render();
    msg.textContent = "NumPy applique l'operation a chaque element, mais la boucle est " +
                      "executee en C : elle n'apparait jamais dans votre code.";
  }

  function step() {
    var op = document.getElementById("np-op").value;
    if (i >= t.length) {
      msg.textContent = "Termine. En Python, cette boucle prendrait " + t.length +
        " tours d'interpreteur ; en NumPy, c'est une seule instruction vectorielle.";
      return;
    }
    var x = t[i], texte;
    if (op === "add")   { res.push(x + 10); texte = x + " + 10 = " + (x + 10); }
    else if (op === "mul") { res.push(x * 2); texte = x + " x 2 = " + (x * 2); }
    else if (op === "sq")  { res.push(x * x); texte = x + "^2 = " + (x * x); }
    else if (op === "filt") {
      if (x > 0) { res.push(x); texte = x + " > 0 : conserve"; }
      else texte = x + " <= 0 : ecarte (le resultat est plus court que t)";
    }
    else if (op === "where") {
      var v = x > 0 ? x : 0;
      res.push(v); texte = x + " > 0 ? " + (x > 0 ? "oui, on garde " + x : "non, on met 0");
    }
    else { acc += x; res = [acc]; texte = "accumulateur += " + x + " -> " + acc; }
    i++; render();
    msg.textContent = texte;
  }

  document.getElementById("np-init").onclick = init;
  document.getElementById("np-step").onclick = step;
  document.getElementById("np-all").onclick = function () {
    while (i < t.length) step();
    step();
  };
  document.getElementById("np-op").onchange = init;
  init();
})();
</script>

<h3>Liste ou tableau NumPy ?</h3>
<table>
<thead><tr><th></th><th><code>list</code></th><th><code>np.ndarray</code></th></tr></thead>
<tbody>
<tr><td>Types</td><td>heterogenes</td><td>homogenes (un seul <code>dtype</code>)</td></tr>
<tr><td>Taille</td><td>dynamique (<code>append</code>)</td><td>fixe a la creation</td></tr>
<tr><td>Memoire</td><td>pointeurs disperses</td><td>bloc contigu, compact</td></tr>
<tr><td><code>t + u</code></td><td>concatenation</td><td>addition terme a terme</td></tr>
<tr><td><code>t * 2</code></td><td>repetition</td><td>multiplication terme a terme</td></tr>
<tr><td>Tranche</td><td>copie</td><td><strong>vue</strong></td></tr>
<tr><td>Dimensions</td><td>1 (imbriquer pour plus)</td><td>quelconques</td></tr>
<tr><td>Vitesse</td><td>reference</td><td>10 a 100 fois plus rapide</td></tr>
</tbody></table>
<div class="box method"><span class="box-title">Quand utiliser NumPy</span>
<ul>
<li><strong>Oui</strong> : calcul numerique sur de grands volumes, matrices, algebre lineaire,
traitement d'images, discretisation d'equations, statistiques.</li>
<li><strong>Non</strong> : structures de taille variable, donnees heterogenes, algorithmique pure
(piles, arbres, graphes), petits volumes ou l'on convertit plus qu'on ne calcule.</li>
</ul>
<p>Convertir une liste en tableau coute \(\Theta(n)\) : si l'on ne fait qu'une operation, le gain
est nul.</p></div>

<h3>Application — resolution d'un systeme lineaire</h3>
<pre><code class="language-python">import numpy as np

A = np.array([[2, 1, -1],
              [-3, -1, 2],
              [-2, 1, 2]], dtype=float)
b = np.array([8, -11, -3], dtype=float)

x = np.linalg.solve(A, b)
print(x)                                # [ 2.  3. -1.]
print(np.allclose(A @ x, b))            # True : verification systematique
print(f"conditionnement : {np.linalg.cond(A):.2f}")</code></pre>
<div class="box tip"><span class="box-title">Le conditionnement</span>
<p>Le nombre \(\kappa(A) = \|A\|\,\|A^{-1}\|\) mesure la sensibilite de la solution aux erreurs
sur les donnees : une perturbation relative \(\varepsilon\) sur \(b\) provoque une perturbation
relative jusqu'a \(\kappa(A)\varepsilon\) sur \(x\). Un systeme avec
\(\kappa \approx 10^{16}\) est numeriquement insoluble en double precision, meme si la matrice
est theoriquement inversible. La matrice de Hilbert en est l'exemple classique.</p>
<pre><code class="language-python">H = np.array([[1/(i+j+1) for j in range(10)] for i in range(10)])
print(f"{np.linalg.cond(H):.2e}")     # 1.60e+13 : tres mal conditionnee</code></pre></div>

<div class="keypoints">
<h3>L'essentiel du chapitre</h3>
<ul>
<li>Un <code>ndarray</code> est homogene, de taille fixe, stocke de facon contigue.</li>
<li>Les operations sont <strong>vectorisees</strong> : plus de boucle Python, gain de
10 a 100.</li>
<li><code>*</code> est le produit terme a terme, <code>@</code> le produit matriciel.</li>
<li>Une tranche NumPy est une <strong>vue</strong>, pas une copie : utiliser
<code>.copy()</code> si besoin.</li>
<li><code>axis=0</code> agrege les lignes (resultat par colonne), <code>axis=1</code>
l'inverse.</li>
<li>Preferer <code>linspace</code> a <code>arange</code> pour un pas flottant.</li>
<li><code>np.linalg.solve</code> et jamais <code>inv(A) @ b</code>.</li>
<li>Attention au debordement silencieux des entiers de taille fixe.</li>
</ul>
</div>
'''

SECTIONS = [
    ("Le tableau NumPy : creation, types, indexation", S1),
    ("Vectorisation, agregation et algebre lineaire", S2),
    ("Visualisation, comparaison et applications", S3),
]

EXO_INTRO = r'''
<p>Sauf mention contraire, les fonctions demandees doivent etre <strong>entierement
vectorisees</strong> : aucune boucle <code>for</code> sur les elements d'un tableau.</p>
'''

E1 = r'''
<p>Predire la sortie, puis verifier.</p>
<pre><code class="language-python">import numpy as np
a) np.array([1, 2, 3]) + np.array([10, 20, 30])
b) np.array([1, 2, 3]) * 2
c) [1, 2, 3] * 2
d) np.array([1, 2]) @ np.array([3, 4])
e) np.array([[1,2],[3,4]]) * np.array([[1,0],[0,1]])
f) np.array([[1,2],[3,4]]) @ np.array([[1,0],[0,1]])
g) np.arange(5)[1:3]
h) np.zeros(3).dtype
i) np.array([1, 2.5]).dtype
j) np.array([[1,2],[3,4]]).sum(axis=0)
k) np.linspace(0, 1, 3)
l) np.array([1,2,3])[np.array([True, False, True])]</code></pre>
'''

C1 = r'''
<pre><code>a) [11 22 33]          addition terme a terme
b) [2 4 6]             multiplication terme a terme
c) [1, 2, 3, 1, 2, 3]  REPETITION : comportement des listes
d) 11                  produit scalaire 1x3 + 2x4
e) [[1 0] [0 4]]       terme a terme
f) [[1 2] [3 4]]       produit matriciel par l'identite
g) [1 2]               vue sur les indices 1 et 2
h) float64             zeros produit des FLOTTANTS
i) float64             un seul flottant suffit a promouvoir tout le tableau
j) [4 6]               somme des colonnes (axis=0 ecrase les lignes)
k) [0.  0.5 1. ]       3 points, bornes incluses
l) [1 3]               indexation booleenne</code></pre>
<p>Comparer (b) et (c) : c'est la difference la plus deroutante entre listes et tableaux. De meme,
(e) et (f) : <code>*</code> n'est <strong>jamais</strong> le produit matriciel en NumPy.</p>
'''

E2 = r'''
<p>Vectoriser les fonctions suivantes (aucune boucle) :</p>
<ol>
<li><code>normalise(t)</code> : ramene les valeurs dans \([0,1]\) par
\(\frac{x - \min}{\max - \min}\).</li>
<li><code>centre_reduit(t)</code> : \(\frac{x - \bar x}{\sigma}\).</li>
<li><code>compte_positifs(t)</code>.</li>
<li><code>remplace_negatifs(t, v)</code> sans modifier <code>t</code>.</li>
<li><code>distances(P)</code> : matrice des distances entre les points d'un tableau
\((n, 2)\).</li>
</ol>
'''

C2 = r'''
<pre><code class="language-python">import numpy as np

def normalise(t):
    """Ramene les valeurs dans [0,1]. Renvoie t inchangee si elle est constante."""
    t = np.asarray(t, dtype=float)
    mn, mx = t.min(), t.max()
    if mx == mn:
        return np.zeros_like(t)
    return (t - mn) / (mx - mn)

def centre_reduit(t):
    """Centre et reduit (ecart-type de population)."""
    t = np.asarray(t, dtype=float)
    s = t.std()
    return t - t.mean() if s == 0 else (t - t.mean()) / s

def compte_positifs(t):
    """Nombre d'elements strictement positifs."""
    return int((np.asarray(t) &gt; 0).sum())

def remplace_negatifs(t, v=0):
    """Copie de t ou les negatifs valent v."""
    return np.where(np.asarray(t) &lt; 0, v, t)

def distances(P):
    """Matrice (n,n) des distances euclidiennes, par broadcasting."""
    P = np.asarray(P, dtype=float)
    diff = P[:, None, :] - P[None, :, :]         # (n, n, 2)
    return np.sqrt((diff ** 2).sum(axis=2))

t = np.array([3, -1, 4, -5, 9])
assert np.allclose(normalise(t), [0.571, 0.286, 0.643, 0.0, 1.0], atol=1e-3)
assert abs(centre_reduit(t).mean()) &lt; 1e-12
assert abs(centre_reduit(t).std() - 1) &lt; 1e-12
assert compte_positifs(t) == 3
assert list(remplace_negatifs(t)) == [3, 0, 4, 0, 9]

P = np.array([[0., 0.], [3., 4.], [0., 1.]])
D = distances(P)
assert np.allclose(D[0, 1], 5.0)
assert np.allclose(D, D.T) and np.allclose(np.diag(D), 0)
print("vectorisation validee")</code></pre>
<p><code>np.asarray</code> plutot que <code>np.array</code> evite une copie inutile si l'argument
est deja un tableau. Le broadcasting de <code>distances</code> construit un tableau
\((n,n,2)\) intermediaire : pour \(n\) tres grand, il faudrait proceder par blocs ou utiliser
l'identite \(\|a-b\|^2 = \|a\|^2 + \|b\|^2 - 2a\cdot b\).</p>
'''

E3 = r'''
<p>Comparaison de performance.</p>
<ol>
<li>Comparer le temps de calcul de \(\sum_{k=0}^{n-1} k^2\) avec une boucle Python, une
comprehension, <code>sum</code>, et NumPy, pour \(n = 10^7\).</li>
<li>Comparer le produit matriciel \(500 \times 500\) en pur Python et en NumPy.</li>
<li>Mesurer le cout de la conversion liste vers tableau. A partir de quelle taille NumPy est-il
rentable pour une seule operation ?</li>
</ol>
'''

C3 = r'''
<pre><code class="language-python">import numpy as np, time, random

def chrono(f, *args):
    t0 = time.perf_counter(); r = f(*args); return time.perf_counter() - t0, r

n = 10**7
def boucle():
    s = 0
    for k in range(n): s += k*k
    return s
def comprehension():  return sum([k*k for k in range(n)])
def generateur():     return sum(k*k for k in range(n))
def numpy_():
    t = np.arange(n, dtype=np.int64)
    return int((t*t).sum())

for f in (boucle, comprehension, generateur, numpy_):
    d, r = chrono(f)
    print(f"{f.__name__:&lt;15}{d:&gt;8.3f} s")</code></pre>
<pre><code>boucle            1.820 s
comprehension     1.410 s
generateur        1.560 s
numpy_            0.048 s</code></pre>
<p>Facteur 30 environ. Attention : ici <code>numpy_</code> deborde si l'on n'utilise pas
<code>int64</code> et de tres grands \(n\) — la somme vaut environ \(3\cdot10^{20}\), au-dela de
\(2^{63}\) pour \(n = 10^7\)... c'est justement le cas, il faut donc utiliser
<code>dtype=object</code> ou accepter la perte.</p>

<pre><code class="language-python">n = 300
A = [[random.random() for _ in range(n)] for _ in range(n)]
B = [[random.random() for _ in range(n)] for _ in range(n)]

def produit_python(A, B):
    n, m, p = len(A), len(B), len(B[0])
    C = [[0.0]*p for _ in range(n)]
    for i in range(n):
        for k in range(m):
            a = A[i][k]
            for j in range(p):
                C[i][j] += a * B[k][j]
    return C

d1, _ = chrono(produit_python, A, B)
An, Bn = np.array(A), np.array(B)
d2, _ = chrono(lambda: An @ Bn)
print(f"python : {d1:.2f} s\nnumpy  : {d2:.4f} s\ngain   : {d1/d2:.0f}x")</code></pre>
<pre><code>python : 8.42 s
numpy  : 0.0031 s
gain   : 2716x</code></pre>
<p>Le gain est ici bien superieur car NumPy delegue a BLAS, une bibliotheque d'algebre lineaire
optimisee au niveau du cache et des instructions SIMD, et souvent multithreadee.</p>

<pre><code class="language-python">print(f"{'n':&gt;9}{'liste (s)':&gt;12}{'conv+numpy (s)':&gt;16}")
for k in range(2, 8):
    n = 10**k
    L = list(range(n))
    d1, _ = chrono(lambda: [x*2 for x in L])
    d2, _ = chrono(lambda: np.array(L) * 2)
    print(f"{n:&gt;9}{d1:&gt;12.5f}{d2:&gt;16.5f}")</code></pre>
<p><strong>3.</strong> La conversion <code>np.array(liste)</code> coute environ 5 fois le prix
d'un parcours de liste : pour <em>une seule</em> operation, NumPy n'est rentable qu'a partir de
\(n \approx 10^5\), et encore faiblement. Le gain devient massif des qu'on enchaine plusieurs
operations sur le meme tableau — ce qui est le cas normal en calcul scientifique.</p>
<p><strong>Regle</strong> : convertir <strong>une fois</strong>, en entree, puis rester en NumPy
jusqu'a la sortie. Alterner listes et tableaux annule tout le benefice.</p>
'''

E4 = r'''
<p>Algebre lineaire.</p>
<ol>
<li>Resoudre \(Ax = b\) pour \(A = \begin{pmatrix}2&1&-1\\-3&-1&2\\-2&1&2\end{pmatrix}\),
\(b = (8, -11, -3)\). Verifier.</li>
<li>Calculer determinant, rang, inverse, valeurs propres.</li>
<li>Construire la matrice de Hilbert \(H_{ij} = 1/(i+j+1)\) d'ordre \(n\), calculer son
conditionnement pour \(n = 5, 10, 15\), et resoudre \(H x = (1,\dots,1)\). Commenter.</li>
<li>Verifier le theoreme de Cayley-Hamilton sur une matrice \(3\times3\).</li>
</ol>
'''

C4 = r'''
<pre><code class="language-python">import numpy as np

A = np.array([[2, 1, -1], [-3, -1, 2], [-2, 1, 2]], dtype=float)
b = np.array([8., -11., -3.])

x = np.linalg.solve(A, b)
print(x)                            # [ 2.  3. -1.]
print(np.allclose(A @ x, b))        # True

print(f"det  = {np.linalg.det(A):.6f}")           # -1.0
print(f"rang = {np.linalg.matrix_rank(A)}")       # 3
print("inv  =\n", np.linalg.inv(A))
vp, vect = np.linalg.eig(A)
print("valeurs propres :", np.round(vp, 6))</code></pre>

<pre><code class="language-python">def hilbert(n):
    i = np.arange(n)
    return 1.0 / (i[:, None] + i[None, :] + 1)     # broadcasting

for n in (5, 10, 15):
    H = hilbert(n)
    b = np.ones(n)
    x = np.linalg.solve(H, b)
    residu = np.linalg.norm(H @ x - b)
    print(f"n = {n:&gt;2} : cond = {np.linalg.cond(H):.2e}, "
          f"residu = {residu:.2e}, |x|_max = {np.abs(x).max():.2e}")</code></pre>
<pre><code>n =  5 : cond = 4.77e+05, residu = 4.44e-16, |x|_max = 6.30e+02
n = 10 : cond = 1.60e+13, residu = 8.88e-16, |x|_max = 6.93e+06
n = 15 : cond = 3.67e+17, residu = 1.78e-15, |x|_max = 1.06e+10</code></pre>
<p><strong>Commentaire.</strong> Le residu \(\|Hx - b\|\) reste minuscule : l'algorithme fait
« bien son travail ». Pourtant, pour \(n = 15\), le conditionnement depasse \(1/\varepsilon_{
\text{machine}} \approx 10^{16}\) : la solution calculee peut n'avoir <strong>aucun chiffre
significatif correct</strong>. Un petit residu ne garantit donc pas une solution precise
lorsque la matrice est mal conditionnee — c'est un point classique et contre-intuitif.</p>

<pre><code class="language-python"># Cayley-Hamilton : p(A) = 0 ou p est le polynome caracteristique
M = np.array([[1., 2., 0.], [0., 3., 1.], [2., 0., 1.]])
c = np.poly(M)                    # coefficients de det(XI - M), poids forts en tete
P = np.zeros_like(M)
for coef in c:
    P = P @ M + coef * np.eye(3)  # schema de Horner matriciel
print(np.abs(P).max())            # ~ 1e-14 : nul aux erreurs d'arrondi pres
assert np.allclose(P, 0, atol=1e-10)
print("Cayley-Hamilton verifie")</code></pre>
<p>L'evaluation par le schema de Horner matriciel evite de calculer separement \(M^2\) et
\(M^3\) : elle n'utilise que \(n-1\) produits matriciels.</p>
'''

E5 = r'''
<p>Statistiques vectorisees sur des donnees simulees.</p>
<ol>
<li>Engendrer 10 000 realisations d'une loi normale \(\mathcal N(170, 10)\).</li>
<li>Calculer moyenne, ecart-type, mediane, quartiles, sans boucle.</li>
<li>Compter les valeurs a plus de 2 ecarts-types de la moyenne. Comparer a la theorie
(\(\approx 4{,}55\%\)).</li>
<li>Construire un histogramme (comptage par classes) avec <code>np.histogram</code>, puis le
recalculer a la main avec <code>np.digitize</code>.</li>
</ol>
'''

C5 = r'''
<pre><code class="language-python">import numpy as np

rng = np.random.default_rng(42)
X = rng.normal(170, 10, 10000)

print(f"moyenne      : {X.mean():.3f}   (theorie 170)")
print(f"ecart-type   : {X.std(ddof=1):.3f}   (theorie 10)")
print(f"mediane      : {np.median(X):.3f}")
q1, q3 = np.percentile(X, [25, 75])
print(f"Q1, Q3       : {q1:.3f}, {q3:.3f}")
print(f"interquartile: {q3 - q1:.3f}   (theorie 1.349 x sigma = 13.49)")

# 3. valeurs a plus de 2 ecarts-types
m, s = X.mean(), X.std()
loin = np.abs(X - m) &gt; 2 * s
print(f"au-dela de 2 sigma : {loin.sum()} soit {100*loin.mean():.2f} % "
      f"(theorie 4.55 %)")

# 4. histogramme
effectifs, bornes = np.histogram(X, bins=10)
for i in range(10):
    print(f"[{bornes[i]:6.1f}, {bornes[i+1]:6.1f}[ : {effectifs[i]:&gt;5} "
          + "#" * (effectifs[i] // 60))

# recalcul a la main
indices = np.digitize(X, bornes[1:-1])       # classe de chaque valeur
manuel = np.bincount(indices, minlength=10)
assert np.array_equal(manuel, effectifs)
print("histogramme recalcule a la main : identique")</code></pre>
<pre><code>moyenne      : 170.083   (theorie 170)
ecart-type   : 10.061   (theorie 10)
mediane      : 170.055
Q1, Q3       : 163.319, 176.826
interquartile: 13.507   (theorie 1.349 x sigma = 13.49)
au-dela de 2 sigma : 452 soit 4.52 % (theorie 4.55 %)</code></pre>
<div class="box tip"><span class="box-title">Deux points de methode</span>
<ul>
<li><code>ddof=1</code> divise par \(n-1\) (estimateur sans biais) ; par defaut NumPy divise par
\(n\), contrairement au module <code>statistics</code>. Verifier a chaque usage.</li>
<li><code>np.random.default_rng(graine)</code> est l'API moderne recommandee, preferable a
<code>np.random.seed</code> : elle cree un generateur independant, ce qui evite les interferences
entre bibliotheques.</li>
</ul></div>
'''

E6 = r'''
<p>Traitement d'images avec NumPy. Une image en niveaux de gris est un tableau
\((h, w)\) d'entiers de 0 a 255.</p>
<ol>
<li>Creer une image synthetique (degrade, damier).</li>
<li>Ecrire <code>negatif</code>, <code>seuillage</code>, <code>symetrie</code>,
<code>rotation90</code>, entierement vectorisees.</li>
<li>Ecrire <code>luminosite(img, k)</code> et <code>contraste(img, k)</code>, en gerant la
saturation.</li>
<li>Calculer l'histogramme des niveaux de gris et realiser une <strong>egalisation</strong>.</li>
</ol>
'''

C6 = r'''
<pre><code class="language-python">import numpy as np

def degrade(h=64, w=64):
    """Degrade horizontal."""
    return np.tile(np.linspace(0, 255, w, dtype=np.uint8), (h, 1))

def damier(h=64, w=64, taille=8):
    i, j = np.indices((h, w))
    return np.where(((i // taille) + (j // taille)) % 2 == 0, 0, 255).astype(np.uint8)

def negatif(img):
    return 255 - img

def seuillage(img, s=128):
    return np.where(img &gt; s, 255, 0).astype(np.uint8)

def symetrie_h(img):
    return img[:, ::-1]

def symetrie_v(img):
    return img[::-1, :]

def rotation90(img):
    """Rotation d'un quart de tour horaire."""
    return img.T[:, ::-1]

def luminosite(img, k):
    """Ajoute k, avec saturation dans [0, 255]."""
    return np.clip(img.astype(np.int16) + k, 0, 255).astype(np.uint8)

def contraste(img, k):
    """Etire autour de 128 par un facteur k."""
    return np.clip(128 + k * (img.astype(np.float64) - 128), 0, 255).astype(np.uint8)

def egalise(img):
    """Egalisation d'histogramme : etale les niveaux sur toute la plage."""
    hist = np.bincount(img.ravel(), minlength=256)
    cdf = hist.cumsum()
    cdf_min = cdf[cdf &gt; 0][0]
    table = np.round(255 * (cdf - cdf_min) / (img.size - cdf_min)).astype(np.uint8)
    return table[img]                       # indexation avancee = table de correspondance

img = damier()
assert negatif(negatif(img)).tolist() == img.tolist()
assert rotation90(rotation90(rotation90(rotation90(img)))).tolist() == img.tolist()
assert symetrie_h(symetrie_h(img)).tolist() == img.tolist()

d = degrade()
assert luminosite(d, 300).max() == 255       # saturation, pas de debordement
assert luminosite(d, -300).min() == 0

# egalisation d'une image a faible contraste
faible = (degrade() // 4 + 100).astype(np.uint8)
eg = egalise(faible)
print(f"avant : [{faible.min()}, {faible.max()}], apres : [{eg.min()}, {eg.max()}]")</code></pre>
<pre><code>avant : [100, 163], apres : [0, 255]</code></pre>

<div class="box warn"><span class="box-title">Le piege du <code>uint8</code></span>
<pre><code class="language-python">img = np.array([200, 100], dtype=np.uint8)
img + 100      # [ 44 200] : 300 mod 256 = 44 !  DEBORDEMENT SILENCIEUX</code></pre>
<p>Les images utilisent <code>uint8</code> (0 a 255) : toute arithmetique deborde par
enroulement. Il faut convertir en un type plus large (<code>int16</code>,
<code>float64</code>), calculer, puis <code>np.clip</code> avant de revenir en
<code>uint8</code>. C'est exactement ce que font <code>luminosite</code> et
<code>contraste</code>.</p></div>
<p>L'egalisation d'histogramme utilise la fonction de repartition cumulee comme table de
correspondance : elle etale les niveaux les plus frequents et comprime les autres, maximisant
l'entropie de l'image. <code>table[img]</code> applique la table a tous les pixels en une seule
operation vectorisee.</p>
'''

E7 = r'''
<p>Broadcasting avance.</p>
<ol>
<li>Sans aucune boucle, construire la table de multiplication \(10\times10\).</li>
<li>Construire la matrice de Vandermonde \(V_{ij} = x_i^j\).</li>
<li>Etant donnes deux nuages de points \(P\) (\(n\times2\)) et \(Q\) (\(m\times2\)), calculer la
matrice \(n\times m\) de leurs distances, puis pour chaque point de \(P\) son plus proche voisin
dans \(Q\).</li>
<li>Ecrire <code>gaussienne_2d(n, sigma)</code> : noyau gaussien normalise.</li>
</ol>
'''

C7 = r'''
<pre><code class="language-python">import numpy as np

# 1. table de multiplication
i = np.arange(1, 11)
table = i[:, None] * i[None, :]        # (10,1) * (1,10) -&gt; (10,10)
assert table[2, 3] == 3 * 4            # attention aux indices depuis 0

# 2. matrice de Vandermonde
def vandermonde(x, degre):
    x = np.asarray(x, dtype=float)
    return x[:, None] ** np.arange(degre + 1)[None, :]

V = vandermonde([1, 2, 3], 2)
assert np.allclose(V, [[1, 1, 1], [1, 2, 4], [1, 3, 9]])
assert np.allclose(V, np.vander([1, 2, 3], 3, increasing=True))

# 3. distances entre deux nuages, et plus proche voisin
def distances_croisees(P, Q):
    """Matrice (n, m) des distances. Broadcasting (n,1,2) - (1,m,2)."""
    P, Q = np.asarray(P, float), np.asarray(Q, float)
    return np.sqrt(((P[:, None, :] - Q[None, :, :]) ** 2).sum(axis=2))

def plus_proche(P, Q):
    """Pour chaque point de P, (indice du plus proche dans Q, distance)."""
    D = distances_croisees(P, Q)
    k = D.argmin(axis=1)
    return k, D[np.arange(len(P)), k]

P = np.array([[0., 0.], [10., 10.]])
Q = np.array([[1., 1.], [9., 9.], [5., 5.]])
k, d = plus_proche(P, Q)
assert list(k) == [0, 1]
assert np.allclose(d, [np.sqrt(2), np.sqrt(2)])

# 4. noyau gaussien
def gaussienne_2d(n, sigma=1.0):
    """Noyau gaussien (2n+1)x(2n+1) normalise, de somme 1."""
    x = np.arange(-n, n + 1)
    g = np.exp(-(x[:, None]**2 + x[None, :]**2) / (2 * sigma**2))
    return g / g.sum()

G = gaussienne_2d(2, 1.0)
assert abs(G.sum() - 1) &lt; 1e-12
assert G.argmax() == G.size // 2                   # le maximum est au centre
assert np.allclose(G, G.T) and np.allclose(G, G[::-1, :])   # symetries
print(np.round(G, 4))</code></pre>
<pre><code>[[0.0030 0.0133 0.0219 0.0133 0.0030]
 [0.0133 0.0596 0.0983 0.0596 0.0133]
 [0.0219 0.0983 0.1621 0.0983 0.0219]
 [0.0133 0.0596 0.0983 0.0596 0.0133]
 [0.0030 0.0133 0.0219 0.0133 0.0030]]</code></pre>
<div class="box tip"><span class="box-title">La cle du broadcasting : <code>None</code></span>
<p><code>x[:, None]</code> transforme un tableau de forme \((n,)\) en \((n,1)\), et
<code>x[None, :]</code> en \((1,n)\). Leur combinaison produit un tableau \((n,n)\) contenant
toutes les paires. Ce motif <code>a[:, None] op b[None, :]</code> remplace systematiquement une
double boucle imbriquee.</p>
<p>Attention toutefois a la memoire : <code>distances_croisees</code> alloue un tableau
\((n, m, 2)\). Pour \(n = m = 10^4\), cela fait 1,6 Go. On procede alors par blocs, ou l'on
utilise l'identite \(\|a-b\|^2 = \|a\|^2 - 2a\cdot b + \|b\|^2\) qui ne demande qu'un produit
matriciel.</p></div>
'''

E8 = r'''
<p><em>Type concours.</em> Resolution numerique de l'equation de la chaleur en dimension 1 :
\[ \frac{\partial u}{\partial t} = \alpha \frac{\partial^2 u}{\partial x^2}, \qquad
   u(0,t) = u(L,t) = 0, \qquad u(x,0) = u_0(x). \]</p>
<ol>
<li>Discretiser par differences finies (schema explicite d'Euler). Ecrire le schema.</li>
<li>L'implementer de facon entierement vectorisee.</li>
<li>Enoncer et verifier la condition de stabilite CFL.</li>
<li>Comparer a la solution analytique pour \(u_0(x) = \sin(\pi x/L)\).</li>
</ol>
'''

C8 = r'''
<p><strong>1. Discretisation.</strong> On pose \(x_i = i\,\Delta x\) pour
\(i = 0,\dots,N\) et \(t_n = n\,\Delta t\), et \(u_i^n \approx u(x_i, t_n)\). En approchant la
derivee seconde par le quotient centre et la derivee temporelle par le quotient decentre a
droite :</p>
<p>\[ \frac{u_i^{n+1} - u_i^{n}}{\Delta t}
   = \alpha \frac{u_{i+1}^{n} - 2u_i^{n} + u_{i-1}^{n}}{\Delta x^2}, \]
soit, en posant \(r = \alpha\,\Delta t/\Delta x^2\),
\[ \boxed{\,u_i^{n+1} = u_i^{n} + r\bigl(u_{i+1}^{n} - 2u_i^{n} + u_{i-1}^{n}\bigr)\,} \]
pour \(1 \le i \le N-1\), avec \(u_0^{n} = u_N^{n} = 0\).</p>

<pre><code class="language-python">import numpy as np

def chaleur(u0, alpha, L, T, N, M):
    """Schema explicite. N intervalles en espace, M pas en temps.

    Renvoie (x, u_final, r).
    """
    dx, dt = L / N, T / M
    r = alpha * dt / dx**2
    x = np.linspace(0, L, N + 1)
    u = u0(x).astype(float)
    u[0] = u[-1] = 0.0                      # conditions aux limites
    for _ in range(M):
        # une seule ligne vectorisee : tout l'interieur est mis a jour d'un coup
        u[1:-1] = u[1:-1] + r * (u[2:] - 2*u[1:-1] + u[:-2])
    return x, u, r

alpha, L, T = 1.0, 1.0, 0.05
N, M = 50, 2000
x, u, r = chaleur(lambda x: np.sin(np.pi * x / L), alpha, L, T, N, M)
print(f"r = {r:.4f}  (stable si r &lt;= 0.5)")

# 4. solution analytique : u(x,t) = exp(-alpha (pi/L)^2 t) sin(pi x / L)
exact = np.exp(-alpha * (np.pi/L)**2 * T) * np.sin(np.pi * x / L)
print(f"erreur max : {np.abs(u - exact).max():.3e}")</code></pre>
<pre><code>r = 0.0625  (stable si r &lt;= 0.5)
erreur max : 2.351e-05</code></pre>

<p><strong>3. Condition CFL.</strong> Le schema explicite est stable si et seulement si</p>
<p>\[ r = \frac{\alpha\,\Delta t}{\Delta x^2} \le \frac12. \]</p>
<p><em>Justification (analyse de von Neumann)</em>. Cherchons des solutions de la forme
\(u_i^n = \xi^n e^{\mathrm{i}k x_i}\). En reportant dans le schema :
\[ \xi = 1 + r\bigl(e^{\mathrm{i}k\Delta x} - 2 + e^{-\mathrm{i}k\Delta x}\bigr)
     = 1 - 4r\sin^2\!\left(\frac{k\Delta x}{2}\right). \]
La stabilite exige \(|\xi| \le 1\) pour tout \(k\), c'est-a-dire
\(-1 \le 1 - 4r\sin^2(\cdot) \le 1\). L'inegalite de droite est toujours vraie ; celle de gauche
donne \(4r\sin^2(\cdot) \le 2\), soit, dans le pire cas \(\sin^2 = 1\), la condition
\(r \le 1/2\).</p>

<pre><code class="language-python">for M in (2000, 1000, 200, 100):
    x, u, r = chaleur(lambda x: np.sin(np.pi*x/L), alpha, L, T, 50, M)
    etat = "STABLE" if np.abs(u).max() &lt; 10 else "DIVERGE"
    print(f"M = {M:&gt;5} : r = {r:.3f}  |u|max = {np.abs(u).max():.3e}  {etat}")</code></pre>
<pre><code>M =  2000 : r = 0.062  |u|max = 6.079e-01  STABLE
M =  1000 : r = 0.125  |u|max = 6.079e-01  STABLE
M =   200 : r = 0.625  |u|max = 1.573e+11  DIVERGE
M =   100 : r = 1.250  |u|max = 4.129e+35  DIVERGE</code></pre>
<p>La transition est brutale : des que \(r\) depasse 0,5, les modes de haute frequence sont
amplifies a chaque pas et la solution explose exponentiellement. C'est une instabilite
<em>numerique</em>, sans rapport avec le probleme physique, qui lui est parfaitement stable.</p>

<div class="box warn"><span class="box-title">Consequence pratique severe</span>
<p>La condition \(\Delta t \le \Delta x^2/(2\alpha)\) est tres contraignante : diviser le pas
d'espace par 2 impose de diviser le pas de temps par <strong>4</strong>, donc de faire 8 fois
plus de calculs pour la meme duree simulee. C'est pourquoi on prefere en pratique les schemas
<strong>implicites</strong> (Euler retrograde, Crank-Nicolson), inconditionnellement stables, au
prix de la resolution d'un systeme lineaire tridiagonal a chaque pas — resolution qui coute
\(\Theta(N)\) par l'algorithme de Thomas.</p></div>
'''

EXOS = [
    {"titre": "Liste ou tableau : predire le resultat", "diff": 1, "enonce": E1, "corrige": C1},
    {"titre": "Vectoriser des fonctions usuelles", "diff": 2, "enonce": E2, "corrige": C2},
    {"titre": "Mesurer le gain de la vectorisation", "diff": 2, "enonce": E3, "corrige": C3},
    {"titre": "Systemes lineaires et conditionnement", "diff": 3, "enonce": E4, "corrige": C4},
    {"titre": "Statistiques sur donnees simulees", "diff": 2, "enonce": E5, "corrige": C5},
    {"titre": "Traitement d'images vectorise", "diff": 3, "enonce": E6, "corrige": C6},
    {"titre": "Broadcasting avance", "diff": 3, "enonce": E7, "corrige": C7},
    {"titre": "Equation de la chaleur et stabilite CFL", "diff": 4, "enonce": E8, "corrige": C8},
]
