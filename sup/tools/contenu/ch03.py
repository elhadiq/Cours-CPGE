# -*- coding: utf-8 -*-
"""Chapitre 3 — Structures repetitives."""

S1 = r'''
<p>Repeter un traitement est le second mecanisme de controle. Python offre deux boucles de
natures differentes, et savoir laquelle choisir est deja la moitie du travail.</p>

<div class="box def"><span class="box-title">Definition — Boucle bornee / non bornee</span>
<ul>
<li>La boucle <strong><code>for</code></strong> parcourt les elements d'un objet iterable. Le
nombre d'iterations est <em>connu avant d'entrer dans la boucle</em> : on parle de boucle
<strong>bornee</strong>.</li>
<li>La boucle <strong><code>while</code></strong> repete tant qu'une condition reste vraie. Le
nombre d'iterations depend des calculs effectues : boucle <strong>non bornee</strong>. Elle peut
ne jamais s'arreter.</li>
</ul></div>

<div class="box method"><span class="box-title">Methode — laquelle choisir ?</span>
<p>Si l'on peut repondre a la question « combien de tours ? » <em>avant</em> de commencer, on
ecrit un <code>for</code>. Sinon (recherche d'un seuil, convergence, saisie utilisateur,
dichotomie), on ecrit un <code>while</code>. Utiliser un <code>while</code> la ou un
<code>for</code> convient est une faute de style ; l'inverse est souvent un bug.</p></div>

<h3>La fonction <code>range</code></h3>
<pre><code class="language-python">range(n)            # 0, 1, ..., n-1          (n valeurs)
range(a, b)         # a, a+1, ..., b-1        (b-a valeurs si b &gt; a)
range(a, b, p)      # a, a+p, a+2p, ...       tant que l'on reste avant b</code></pre>
<p>La borne superieure est toujours <strong>exclue</strong>. Le pas <code>p</code> peut etre
negatif.</p>
<pre><code class="language-python">list(range(5))            # [0, 1, 2, 3, 4]
list(range(2, 9, 3))      # [2, 5, 8]
list(range(10, 0, -2))    # [10, 8, 6, 4, 2]
list(range(5, 5))         # []          borne atteinte : aucun tour
list(range(5, 0))         # []          pas de tour, et surtout pas d'erreur</code></pre>

<div class="box prop"><span class="box-title">Nombre de termes</span>
<p>\(\texttt{range}(a, b, p)\) avec \(p &gt; 0\) contient
\(\max\!\left(0, \left\lceil \dfrac{b-a}{p} \right\rceil\right)\) valeurs. En particulier
<code>range(a, b)</code> en contient \(b - a\) si \(b \ge a\). C'est le calcul a faire pour
determiner le nombre d'iterations d'une boucle <code>for</code>.</p></div>

<div class="box warn"><span class="box-title">Piege</span>
<p><code>range</code> ne construit pas une liste : c'est un objet paresseux qui produit les
valeurs a la demande. <code>range(10**12)</code> est instantane et ne consomme aucune memoire,
alors que <code>list(range(10**12))</code> saturerait la machine. Ne convertir en liste que si
l'on a vraiment besoin de la liste.</p></div>

<h3>La boucle <code>for</code></h3>
<pre><code class="language-python">for i in range(1, 6):
    print(i, i*i)

for c in "MPSI":            # une chaine est iterable
    print(c)

for x in [3, 1, 4, 1, 5]:   # une liste aussi
    print(x)</code></pre>

<p>Trois motifs de parcours a connaitre par coeur :</p>
<pre><code class="language-python">t = [10, 20, 30]

for x in t:                      # par ELEMENT : quand l'indice est inutile
    print(x)

for i in range(len(t)):          # par INDICE : quand on doit modifier t
    t[i] = t[i] * 2

for i, x in enumerate(t):        # les DEUX a la fois
    print(f"t[{i}] = {x}")</code></pre>

<div class="box tip"><span class="box-title">A retenir</span>
<p>Parcourir par element quand on ne fait que lire, par indice quand on doit ecrire dans la
sequence. <code>for i in range(len(t))</code> alors qu'on ne se sert que de <code>t[i]</code>
est maladroit ; <code>enumerate</code> evite d'avoir a choisir.</p></div>

<h3>La boucle <code>while</code></h3>
<pre><code class="language-python">n = 100
compteur = 0
while n &gt; 1:                 # condition testee AVANT chaque tour
    n = n // 2
    compteur += 1
print(compteur)              # 6 : nombre de divisions par 2 pour atteindre 1</code></pre>
<p>Le squelette d'une boucle <code>while</code> correcte comporte toujours trois elements :</p>
<ol>
<li>une <strong>initialisation</strong> avant la boucle ;</li>
<li>une <strong>condition</strong> portant sur les variables initialisees ;</li>
<li>une <strong>progression</strong> dans le corps, qui fait avancer vers l'arret.</li>
</ol>

<div class="box warn"><span class="box-title">Boucle infinie</span>
<p>Oublier la progression donne une boucle qui ne s'arrete jamais. Le programme semble fige ;
<kbd>Ctrl</kbd>+<kbd>C</kbd> l'interrompt.</p>
<pre><code class="language-python">i = 0
while i &lt; 10:
    print(i)        # i n'est jamais modifie : boucle infinie</code></pre>
<p>Un <code>while</code> dont le corps ne modifie <em>aucune</em> variable de la condition est
toujours un bug.</p></div>
'''

S2 = r'''
<h3>Accumulation</h3>
<p>Le motif le plus frequent : une variable est initialisee a l'element neutre, puis enrichie a
chaque tour.</p>
<pre><code class="language-python">def somme_carres(n):
    """Somme des carres des entiers de 1 a n."""
    s = 0                      # element neutre de l'addition
    for k in range(1, n+1):
        s += k*k
    return s

def factorielle(n):
    """n! pour n &gt;= 0."""
    p = 1                      # element neutre de la multiplication
    for k in range(2, n+1):
        p *= k
    return p

assert somme_carres(3) == 14
assert factorielle(0) == 1 and factorielle(5) == 120</code></pre>
<p>Verification : \(\sum_{k=1}^{n} k^2 = \frac{n(n+1)(2n+1)}{6}\), soit 14 pour \(n=3\).</p>

<h3>Recherche d'un extremum</h3>
<pre><code class="language-python">def maximum(t):
    """Plus grand element de la liste non vide t, sans utiliser max."""
    m = t[0]                   # initialiser avec un element de la liste !
    for x in t[1:]:
        if x &gt; m:
            m = x
    return m

def indice_du_max(t):
    """Indice du premier maximum de la liste non vide t."""
    imax = 0
    for i in range(1, len(t)):
        if t[i] &gt; t[imax]:
            imax = i
    return imax</code></pre>
<div class="box warn"><span class="box-title">Piege classique</span>
<p>Initialiser <code>m = 0</code> est faux si tous les elements sont negatifs. On initialise
toujours avec <code>t[0]</code> (et l'on documente la precondition « liste non vide »), ou avec
<code>float('-inf')</code>.</p></div>

<h3>Comptage et test d'existence</h3>
<pre><code class="language-python">def compte(t, v):
    """Nombre d'occurrences de v dans t."""
    c = 0
    for x in t:
        if x == v:
            c += 1
    return c

def appartient(t, v):
    """v figure-t-il dans t ? Sortie anticipee."""
    for x in t:
        if x == v:
            return True        # inutile de continuer
    return False               # atteint seulement si la boucle est finie</code></pre>
<div class="box tip"><span class="box-title">Sortie anticipee</span>
<p>Le <code>return</code> dans la boucle est la facon la plus lisible de s'arreter des que la
reponse est connue. Le <code>return False</code> final <strong>doit etre hors de la boucle</strong> :
place a l'interieur, il ferait echouer la fonction des le premier element different.</p></div>

<h3><code>break</code>, <code>continue</code> et la clause <code>else</code></h3>
<table>
<thead><tr><th>Mot-cle</th><th>Effet</th></tr></thead>
<tbody>
<tr><td><code>break</code></td><td>quitte immediatement la boucle <em>la plus interne</em></td></tr>
<tr><td><code>continue</code></td><td>abandonne le tour courant et passe au suivant</td></tr>
<tr><td><code>pass</code></td><td>ne fait rien (bloc syntaxiquement necessaire)</td></tr>
</tbody></table>
<pre><code class="language-python">for k in range(2, 20):
    if k % 3 == 0:
        continue          # on saute les multiples de 3
    if k &gt; 10:
        break             # on arrete completement
    print(k, end=" ")     # 2 4 5 7 8 10</code></pre>

<div class="box prop"><span class="box-title">La clause <code>else</code> d'une boucle</span>
<p>Le bloc <code>else</code> d'une boucle s'execute <strong>si et seulement si la boucle s'est
terminee normalement</strong>, c'est-a-dire sans <code>break</code>. C'est exactement ce qu'il
faut pour un test de primalite.</p>
<pre><code class="language-python">def est_premier(n):
    """n &gt;= 2 est-il premier ?"""
    if n &lt; 2:
        return False
    for d in range(2, int(n**0.5) + 1):
        if n % d == 0:
            return False       # diviseur trouve
    return True                # aucun diviseur : n est premier</code></pre>
<p>On s'arrete a \(\lfloor\sqrt n\rfloor\) car si \(n = ab\) avec \(1 &lt; a \le b\), alors
\(a^2 \le ab = n\) donc \(a \le \sqrt n\) : le plus petit diviseur non trivial est toujours
\(\le \sqrt n\). Cela fait passer la complexite de \(\Theta(n)\) a \(\Theta(\sqrt n)\).</p></div>

<h3>Boucles imbriquees</h3>
<pre><code class="language-python">for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i*j:3}", end="")
    print()                # retour a la ligne apres chaque ligne du tableau</code></pre>
<pre><code>  1  2  3
  2  4  6
  3  6  9</code></pre>
<p>Le corps interne est execute \(3 \times 3 = 9\) fois. En general, deux boucles imbriquees de
\(n\) tours chacune donnent \(n^2\) executions : c'est l'origine des complexites quadratiques
des tris elementaires (chapitre 12).</p>

<pre><code class="language-python"># triangle de Pascal, motif de boucle "triangulaire"
n = 5
for i in range(n):
    for j in range(i + 1):        # borne dependant de i
        print("*", end="")
    print()</code></pre>
<p>Ici le nombre total d'executions vaut \(1+2+\cdots+n = \frac{n(n+1)}{2}\), toujours
quadratique en \(n\), mais avec une constante deux fois plus petite.</p>
'''

S3 = r'''
<p>Une boucle <code>while</code> n'est pas evidemment correcte : il faut prouver qu'elle
<em>s'arrete</em> et qu'elle calcule <em>ce qu'on veut</em>. Ces deux notions, developpees au
chapitre 15, s'introduisent naturellement ici.</p>

<div class="box def"><span class="box-title">Definition — Variant de boucle</span>
<p>Un <strong>variant</strong> est une quantite a valeurs dans \(\mathbb{N}\), calculee a partir
des variables du programme, qui <strong>decroit strictement</strong> a chaque tour. Comme il
n'existe pas de suite d'entiers naturels infinie strictement decroissante, son existence prouve
la <strong>terminaison</strong>.</p></div>

<div class="box def"><span class="box-title">Definition — Invariant de boucle</span>
<p>Un <strong>invariant</strong> est une propriete vraie avant l'entree dans la boucle et
preservee par chaque tour. A la sortie, invariant <em>et</em> negation de la condition sont
vrais simultanement : c'est ce qui donne la <strong>correction</strong>.</p></div>

<div class="box example"><span class="box-title">Exemple complet — division euclidienne</span>
<pre><code class="language-python">def division(a, b):
    """Quotient et reste de la division euclidienne de a &gt;= 0 par b &gt; 0."""
    q, r = 0, a
    while r &gt;= b:
        r = r - b
        q = q + 1
    return q, r</code></pre>
<p><strong>Terminaison.</strong> On prend \(v = r\). C'est un entier, positif tant que la boucle
tourne (puisque \(r \ge b &gt; 0\) a l'entree du tour). Il decroit strictement car
\(r_{\text{nouveau}} = r - b \le r - 1 &lt; r\). Donc la boucle termine.</p>
<p><strong>Correction.</strong> Invariant : \(a = bq + r \ \wedge\ r \ge 0\).</p>
<ul>
<li><em>Initialisation</em> : \(q=0\), \(r=a\) donne \(a = b\cdot 0 + a\) et \(a \ge 0\). Vrai.</li>
<li><em>Conservation</em> : si \(a = bq+r\), alors apres le tour
\(bq' + r' = b(q+1) + (r-b) = bq + r = a\), et \(r' = r-b \ge 0\) car la condition
\(r \ge b\) etait vraie. L'invariant est preserve.</li>
<li><em>Terminaison de la preuve</em> : a la sortie, l'invariant donne \(a = bq+r\) avec
\(r \ge 0\), et la negation de la condition donne \(r &lt; b\). C'est exactement la
caracterisation du couple (quotient, reste). La fonction est correcte.</li>
</ul></div>

<div class="viz" id="viz-loop">
<div class="viz-title">Trace pas a pas d'une boucle</div>
<p style="margin-top:0;font-size:0.95em">Choisir un algorithme, puis derouler les iterations une
par une. L'etat des variables est affiche a chaque etape.</p>
<div class="viz-controls" style="border-top:none;padding-top:0;margin-top:0">
  <select id="lp-algo" style="font-family:var(--font-mono);font-size:0.88rem;padding:6px 10px;border:1px solid var(--color-rule);border-radius:6px">
    <option value="fact">factorielle(n)</option>
    <option value="div">division euclidienne a / b</option>
    <option value="syr">suite de Syracuse depuis n</option>
    <option value="pgcd">pgcd(a, b) par soustractions</option>
  </select>
  <label style="font-size:0.9rem">a / n <input type="number" id="lp-a" value="5" style="width:80px"></label>
  <label style="font-size:0.9rem">b <input type="number" id="lp-b" value="3" style="width:80px"></label>
  <button class="primary" id="lp-init">Initialiser</button>
  <button id="lp-step">Iteration suivante</button>
  <button id="lp-all">Tout derouler</button>
  <span class="viz-step-counter" id="lp-count">tour 0</span>
</div>
<div id="lp-table" style="margin-top:14px"></div>
<div class="viz-status" id="lp-msg">Choisir un algorithme puis cliquer sur « Initialiser ».</div>
</div>

<script>
(function () {
  var st = null, tours = 0, done = false;
  var tab = document.getElementById("lp-table");
  var msg = document.getElementById("lp-msg");
  var cnt = document.getElementById("lp-count");
  var hist = [];

  var ALGOS = {
    fact: {
      cols: ["k", "p"],
      init: function (a) { return { n: a, k: 2, p: 1 }; },
      cond: function (s) { return s.k <= s.n; },
      step: function (s) { s.p *= s.k; s.k += 1; },
      row: function (s) { return [s.k, s.p]; },
      goal: function (s) { return "p = " + s.n + "! = " + s.p; },
      inv: "invariant : p = (k-1)!"
    },
    div: {
      cols: ["q", "r"],
      init: function (a, b) { return { a: a, b: b, q: 0, r: a }; },
      cond: function (s) { return s.r >= s.b; },
      step: function (s) { s.r -= s.b; s.q += 1; },
      row: function (s) { return [s.q, s.r]; },
      goal: function (s) { return s.a + " = " + s.b + "x" + s.q + " + " + s.r; },
      inv: "invariant : a = b.q + r et r >= 0   |   variant : r"
    },
    syr: {
      cols: ["n"],
      init: function (a) { return { n: a }; },
      cond: function (s) { return s.n !== 1; },
      step: function (s) { s.n = (s.n % 2 === 0) ? s.n / 2 : 3 * s.n + 1; },
      row: function (s) { return [s.n]; },
      goal: function () { return "la suite a atteint 1"; },
      inv: "aucun variant connu : la terminaison est une conjecture ouverte !"
    },
    pgcd: {
      cols: ["a", "b"],
      init: function (a, b) { return { a: a, b: b }; },
      cond: function (s) { return s.a !== s.b; },
      step: function (s) { if (s.a > s.b) s.a -= s.b; else s.b -= s.a; },
      row: function (s) { return [s.a, s.b]; },
      goal: function (s) { return "pgcd = " + s.a; },
      inv: "invariant : pgcd(a,b) constant   |   variant : a + b"
    }
  };

  function algo() { return ALGOS[document.getElementById("lp-algo").value]; }

  function render() {
    var A = algo();
    var h = "<table><thead><tr><th>tour</th>";
    A.cols.forEach(function (c) { h += "<th>" + c + "</th>"; });
    h += "</tr></thead><tbody>";
    hist.forEach(function (r, k) {
      h += "<tr><td>" + k + "</td>";
      r.forEach(function (v) { h += "<td><code>" + v + "</code></td>"; });
      h += "</tr>";
    });
    tab.innerHTML = h + "</tbody></table>";
    cnt.textContent = "tour " + tours;
  }

  function init() {
    var A = algo();
    var a = parseInt(document.getElementById("lp-a").value, 10);
    var b = parseInt(document.getElementById("lp-b").value, 10);
    if (isNaN(a) || a < 0) { msg.textContent = "Entrer un entier positif."; return; }
    if (isNaN(b) || b <= 0) b = 1;
    st = A.init(a, b); tours = 0; done = false; hist = [A.row(st)];
    render();
    msg.textContent = A.inv;
  }

  function step() {
    if (!st) { msg.textContent = "Initialiser d'abord."; return; }
    var A = algo();
    if (done) return;
    if (!A.cond(st)) {
      done = true;
      msg.textContent = "Condition fausse : sortie de boucle. " + A.goal(st);
      return;
    }
    A.step(st); tours++; hist.push(A.row(st)); render();
    msg.textContent = A.inv;
    if (tours > 400) { done = true; msg.textContent = "Arret de securite (400 tours)."; }
  }

  document.getElementById("lp-init").onclick = init;
  document.getElementById("lp-step").onclick = step;
  document.getElementById("lp-all").onclick = function () {
    if (!st) init();
    var g = 0;
    while (!done && g++ < 400) step();
  };
})();
</script>

<div class="keypoints">
<h3>L'essentiel du chapitre</h3>
<ul>
<li><code>for</code> quand le nombre de tours est connu d'avance, <code>while</code> sinon.</li>
<li>La borne superieure de <code>range</code> est exclue ; <code>range</code> est paresseux.</li>
<li>Trois motifs a maitriser : accumulation, recherche d'extremum, sortie anticipee.</li>
<li>La clause <code>else</code> d'une boucle s'execute si aucun <code>break</code> n'a eu
lieu.</li>
<li>Un test de primalite s'arrete a \(\sqrt n\) : complexite \(\Theta(\sqrt n)\).</li>
<li>Une boucle <code>while</code> se justifie par un <strong>variant</strong> (terminaison) et un
<strong>invariant</strong> (correction).</li>
</ul>
</div>
'''

SECTIONS = [
    ("Boucles bornees et non bornees", S1),
    ("Motifs algorithmiques et controle de boucle", S2),
    ("Variant, invariant et trace interactive", S3),
]

EXO_INTRO = r'''
<p>Les exercices marques <em>Approfondissement</em> et <em>Concours</em> demandent une preuve
redigee (variant, invariant, complexite) et pas seulement du code.</p>
'''

E1 = r'''
<p>Donner, sans machine, ce qu'affiche chacun de ces fragments.</p>
<pre><code class="language-python">a) for i in range(3, 0, -1): print(i, end=" ")
b) for i in range(0, 10, 3): print(i, end=" ")
c) for i in range(5, 2): print(i, end=" ")
d) s = 0
   for k in range(1, 5):
       s += k
   print(s)
e) for i in range(3):
       for j in range(i):
           print(i, j, end=" | ")
f) n = 0
   for c in "abc":
       n += 1
   print(n)</code></pre>
'''

C1 = r'''
<pre><code>a) 3 2 1
b) 0 3 6 9
c) (rien : range vide, pas d'erreur)
d) 10
e) 1 0 | 2 0 | 2 1 |
f) 3</code></pre>
<p>Le cas (e) merite attention : pour <code>i = 0</code>, <code>range(0)</code> est vide, donc
aucun affichage ; le corps interne est execute \(0+1+2 = 3\) fois au total.</p>
'''

E2 = r'''
<ol>
<li>Ecrire <code>somme_diviseurs(n)</code> renvoyant la somme des diviseurs stricts de
\(n \ge 1\) (diviseurs de \(n\) autres que \(n\)).</li>
<li>Un entier est <strong>parfait</strong> s'il est egal a la somme de ses diviseurs stricts.
Afficher tous les nombres parfaits inferieurs a 10000.</li>
<li>Ameliorer la complexite de <code>somme_diviseurs</code> de \(\Theta(n)\) a
\(\Theta(\sqrt n)\).</li>
</ol>
'''

C2 = r'''
<pre><code class="language-python">def somme_diviseurs(n):
    """Version naive, en Theta(n)."""
    s = 0
    for d in range(1, n):
        if n % d == 0:
            s += d
    return s

for n in range(2, 10000):
    if somme_diviseurs(n) == n:
        print(n, end=" ")        # 6 28 496 8128</code></pre>

<p><strong>3.</strong> Les diviseurs vont par paires \((d, n/d)\) et l'un des deux est toujours
\(\le \sqrt n\). Il suffit donc de parcourir \(d\) jusqu'a \(\lfloor\sqrt n\rfloor\) en ajoutant
les deux membres de chaque paire, en prenant garde a ne pas compter deux fois \(\sqrt n\) quand
\(n\) est un carre parfait, ni \(n\) lui-meme.</p>
<pre><code class="language-python">def somme_diviseurs(n):
    """Somme des diviseurs stricts de n &gt;= 1, en Theta(sqrt(n))."""
    if n == 1:
        return 0
    s = 1                        # 1 divise n, et n/1 = n est exclu
    d = 2
    while d * d &lt;= n:
        if n % d == 0:
            s += d
            q = n // d
            if q != d:           # eviter le double comptage si n = d^2
                s += q
        d += 1
    return s

for n in range(1, 10000):
    assert somme_diviseurs(n) == sum(d for d in range(1, n) if n % d == 0)</code></pre>
<p>Le gain est spectaculaire : la recherche jusqu'a \(10^6\) passe de plusieurs minutes a moins
d'une seconde.</p>
<div class="box tip"><span class="box-title">Culture</span>
<p>Euclide a montre que si \(2^p - 1\) est premier (nombre de Mersenne), alors
\(2^{p-1}(2^p-1)\) est parfait ; Euler a montre la reciproque pour les parfaits pairs. On ignore
encore s'il existe un nombre parfait impair.</p></div>
'''

E3 = r'''
<p>La <strong>suite de Syracuse</strong> de terme initial \(u_0 = n \ge 1\) est definie par
\[ u_{k+1} = \begin{cases} u_k/2 & \text{si } u_k \text{ est pair},\\
                           3u_k+1 & \text{sinon.}\end{cases} \]</p>
<ol>
<li>Ecrire <code>temps_de_vol(n)</code> : nombre d'etapes pour atteindre 1.</li>
<li>Ecrire <code>altitude_max(n)</code> : plus grande valeur atteinte.</li>
<li>Trouver, pour \(n \le 10000\), l'entier de temps de vol maximal.</li>
<li>Peut-on prouver la terminaison de cette boucle ? Commenter.</li>
</ol>
'''

C3 = r'''
<pre><code class="language-python">def temps_de_vol(n):
    """Nombre d'etapes de la suite de Syracuse pour passer de n a 1."""
    t = 0
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3*n + 1
        t += 1
    return t

def altitude_max(n):
    m = n
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3*n + 1
        if n &gt; m:
            m = n
    return m

meilleur, tmax = 1, 0
for n in range(1, 10001):
    t = temps_de_vol(n)
    if t &gt; tmax:
        meilleur, tmax = n, t
print(meilleur, tmax)          # 6171 261
print(altitude_max(27))        # 9232, alors que 27 a un temps de vol de 111</code></pre>

<p><strong>4.</strong> <strong>Non.</strong> C'est la <em>conjecture de Collatz</em> : on ignore
encore aujourd'hui si la suite atteint 1 pour tout \(n\), et aucun variant n'est connu. La
verification a ete menee par ordinateur jusqu'a environ \(2^{68}\) sans contre-exemple, mais
aucune preuve n'existe. Cet exemple montre qu'une boucle <code>while</code> parfaitement anodine
peut cacher un probleme ouvert : la terminaison n'est jamais gratuite.</p>
<div class="box warn"><span class="box-title">A savoir</span>
<p>Plus generalement, le <em>probleme de l'arret</em> (decider si un programme quelconque
s'arrete) est <strong>indecidable</strong> : aucun algorithme ne peut le resoudre pour tous les
programmes. Ce resultat de Turing (1936) est au programme de deuxieme annee.</p></div>
'''

E4 = r'''
<p>On veut afficher un « sablier » de hauteur \(2n-1\) fait d'etoiles. Pour \(n = 4\) :</p>
<pre><code>*******
 *****
  ***
   *
  ***
 *****
*******</code></pre>
<ol>
<li>Ecrire le programme avec des boucles imbriquees, sans utiliser la multiplication de
chaines.</li>
<li>Le reecrire en une dizaine de lignes en utilisant <code>"*" * k</code>.</li>
<li>Combien d'etoiles compte le sablier en fonction de \(n\) ?</li>
</ol>
'''

C4 = r'''
<pre><code class="language-python">def sablier(n):
    """Sablier d'etoiles de hauteur 2n-1."""
    for i in range(n):                 # partie haute, i = 0..n-1
        print(" " * i + "*" * (2*(n-i) - 1))
    for i in range(n - 2, -1, -1):     # partie basse, symetrique
        print(" " * i + "*" * (2*(n-i) - 1))

sablier(4)</code></pre>
<p>Version sans multiplication de chaines :</p>
<pre><code class="language-python">def sablier_boucles(n):
    for i in range(2*n - 1):
        d = i if i &lt; n else 2*n - 2 - i     # distance au sommet du sablier
        for _ in range(d):
            print(" ", end="")
        for _ in range(2*(n - d) - 1):
            print("*", end="")
        print()</code></pre>

<p><strong>3.</strong> La ligne de rang \(d\) (avec \(d = 0,\dots,n-1\)) contient \(2(n-d)-1\)
etoiles et apparait deux fois, sauf la ligne \(d = n-1\) (une seule etoile) qui n'apparait
qu'une fois. Le total vaut donc
\[ 2\sum_{d=0}^{n-1}\bigl(2(n-d)-1\bigr) - 1
 = 2\sum_{j=1}^{n}(2j-1) - 1 = 2n^2 - 1, \]
en utilisant \(\sum_{j=1}^{n}(2j-1) = n^2\). Pour \(n=4\) : \(2\cdot16-1 = 31\) etoiles.</p>
'''

E5 = r'''
<p>Le <strong>crible d'Eratosthene</strong> determine tous les nombres premiers jusqu'a \(N\).</p>
<ol>
<li>Implementer <code>crible(N)</code> renvoyant la liste des premiers \(\le N\).</li>
<li>Pourquoi peut-on demarrer le barrage des multiples de \(p\) a \(p^2\) ?</li>
<li>Pourquoi peut-on arreter la boucle exterieure a \(\sqrt N\) ?</li>
<li>Comparer experimentalement au test naif de primalite sur \(N = 10^6\).</li>
</ol>
'''

C5 = r'''
<pre><code class="language-python">def crible(N):
    """Liste des nombres premiers &lt;= N (crible d'Eratosthene)."""
    if N &lt; 2:
        return []
    est_premier = [True] * (N + 1)
    est_premier[0] = est_premier[1] = False
    p = 2
    while p * p &lt;= N:
        if est_premier[p]:
            for m in range(p*p, N + 1, p):     # on barre p^2, p^2+p, ...
                est_premier[m] = False
        p += 1
    return [k for k in range(N + 1) if est_premier[k]]

assert crible(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
assert len(crible(10**6)) == 78498</code></pre>

<p><strong>2.</strong> Soit \(m = kp\) un multiple de \(p\) avec \(k &lt; p\). Alors \(m\) admet
le facteur \(k &lt; p\), donc \(m\) a deja ete barre lors du traitement d'un nombre premier
inferieur a \(p\) (a savoir un facteur premier de \(k\)). Il est donc inutile de recommencer :
le premier multiple non encore barre est \(p \cdot p\).</p>

<p><strong>3.</strong> Si un entier \(m \le N\) est compose, il admet un facteur premier
\(p \le \sqrt m \le \sqrt N\). Il aura donc ete barre par un \(p \le \sqrt N\). Passe cette
valeur, tous les composes sont deja elimines.</p>

<p><strong>4.</strong> Le crible est en \(O(N \log\log N)\) operations, contre
\(O(N\sqrt N)\) pour le test naif applique a chaque entier. Sur \(N = 10^6\), le crible prend
moins d'une seconde, le test naif plusieurs dizaines de secondes.</p>
<pre><code class="language-python">import time
t0 = time.perf_counter(); crible(10**6); print(time.perf_counter() - t0)</code></pre>
'''

E6 = r'''
<p>L'algorithme d'Euclide calcule le pgcd de deux entiers positifs.</p>
<pre><code class="language-python">def pgcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a</code></pre>
<ol>
<li>Derouler l'algorithme sur \((1071, 462)\).</li>
<li>Prouver la terminaison a l'aide d'un variant.</li>
<li>Prouver la correction a l'aide d'un invariant.</li>
<li>Montrer qu'en deux tours consecutifs, \(a\) est au moins divise par 2. En deduire une
majoration du nombre de tours.</li>
</ol>
'''

C6 = r'''
<p><strong>1.</strong> \((1071,462) \to (462,147) \to (147,21) \to (21,0)\). Le pgcd vaut
21.</p>

<p><strong>2. Terminaison.</strong> Variant : \(v = b\). C'est un entier naturel (un reste est
toujours \(\ge 0\)). A chaque tour, \(b_{\text{nouveau}} = a \bmod b &lt; b\) car \(b \neq 0\) :
le variant decroit strictement. Donc la boucle termine.</p>

<p><strong>3. Correction.</strong> Invariant : \(\operatorname{pgcd}(a,b) = \operatorname{pgcd}(a_0, b_0)\), ou
\((a_0,b_0)\) sont les valeurs initiales. Il est vrai a l'initialisation. Il est conserve car,
pour \(b \neq 0\), en ecrivant \(a = bq + r\), tout diviseur commun de \(a\) et \(b\) divise
\(r = a - bq\), et reciproquement tout diviseur commun de \(b\) et \(r\) divise \(a = bq+r\) :
les deux couples ont donc <em>les memes</em> diviseurs communs, donc le meme pgcd. A la sortie,
\(b = 0\) et l'invariant donne \(\operatorname{pgcd}(a_0,b_0) = \operatorname{pgcd}(a,0) = a\), qui est bien la valeur
renvoyee.</p>

<p><strong>4.</strong> Soient \((a,b)\) puis \((b, r)\) puis \((r, r')\) trois etats
consecutifs, avec \(r = a \bmod b\) et \(r' = b \bmod r\). Deux cas :</p>
<ul>
<li>si \(r \le a/2\), c'est termine ;</li>
<li>si \(r &gt; a/2\), alors comme \(r &lt; b \le a\), la division \(a = bq + r\) impose
\(q = 1\) et \(r = a - b\); or \(r &gt; a/2\) donne \(b &lt; a/2\), et \(r' &lt; r\) avec
\(r' = b \bmod r &lt; b &lt; a/2\).</li>
</ul>
<p>Dans tous les cas, le premier terme est divise au moins par 2 toutes les deux iterations. Le
nombre de tours est donc majore par \(2\log_2 a = O(\log a)\) : l'algorithme d'Euclide est
<strong>logarithmique</strong>, ce qui explique son efficacite meme sur de tres grands
entiers.</p>
<div class="box tip"><span class="box-title">Pour aller plus loin</span>
<p>Le pire cas est atteint par deux termes consecutifs de la suite de Fibonacci (theoreme de
Lame, 1844) : le nombre de divisions est alors exactement l'indice de Fibonacci, et l'on
retrouve la croissance en \(\log_\varphi a\) ou \(\varphi\) est le nombre d'or.</p></div>
'''

E7 = r'''
<p>On approche \(\pi\) par la formule de Leibniz
\(\displaystyle \frac{\pi}{4} = \sum_{k=0}^{+\infty} \frac{(-1)^k}{2k+1}\).</p>
<ol>
<li>Ecrire <code>leibniz(n)</code> calculant la somme partielle d'ordre \(n\).</li>
<li>Combien de termes faut-il pour obtenir 3 decimales exactes ? Justifier theoriquement, puis
verifier.</li>
<li>Ecrire <code>leibniz_seuil(eps)</code> qui somme jusqu'a ce que le terme ajoute soit
inferieur a <code>eps</code>. Quelle boucle utiliser ?</li>
<li>Comparer avec la formule de Machin
\(\frac{\pi}{4} = 4\arctan\frac15 - \arctan\frac1{239}\).</li>
</ol>
'''

C7 = r'''
<pre><code class="language-python">def leibniz(n):
    """Somme partielle d'ordre n de la serie de Leibniz, multipliee par 4."""
    s = 0.0
    for k in range(n + 1):
        s += (-1)**k / (2*k + 1)
    return 4 * s

print(leibniz(1000))      # 3.1425916543395442</code></pre>

<p><strong>2.</strong> La serie est alternee a termes decroissants en valeur absolue vers 0 : le
critere des series alternees donne
\(\bigl|\frac\pi4 - S_n\bigr| \le \frac{1}{2n+3}\), donc pour \(\pi\) l'erreur est majoree par
\(\frac{4}{2n+3}\). Pour obtenir 3 decimales, il faut \(\frac{4}{2n+3} &lt; 5\cdot10^{-4}\),
soit \(n &gt; 3999\). C'est une convergence <strong>tres lente</strong> : chaque decimale
supplementaire coute un facteur 10 sur le nombre de termes.</p>

<pre><code class="language-python">def leibniz_seuil(eps):
    """Somme jusqu'a ce que le terme soit &lt; eps. Boucle non bornee : while."""
    s, k, terme = 0.0, 0, 1.0
    while terme &gt;= eps:
        s += (-1)**k * terme
        k += 1
        terme = 1 / (2*k + 1)
    return 4*s, k

print(leibniz_seuil(1e-6))    # (3.1415946..., 500000)</code></pre>
<p>On utilise un <code>while</code> car le nombre de termes n'est pas connu a l'avance : c'est
precisement le critere de choix entre les deux boucles.</p>

<pre><code class="language-python">from math import atan, pi
def machin(n):
    """arctan(x) = somme (-1)^k x^(2k+1)/(2k+1)."""
    def arctan(x, n):
        s = 0.0
        for k in range(n + 1):
            s += (-1)**k * x**(2*k+1) / (2*k + 1)
        return s
    return 4 * (4*arctan(1/5, n) - arctan(1/239, n))

print(machin(10) - pi)     # de l'ordre de 1e-16 avec seulement 11 termes !</code></pre>
<p>La formule de Machin converge geometriquement (raison \(1/25\)) : 11 termes suffisent la ou
Leibniz en demande des millions. Le choix de la <em>formule</em> compte plus que le choix du
langage.</p>
'''

E8 = r'''
<p><em>Type concours.</em> Soit \(t\) une liste d'entiers relatifs de longueur \(n \ge 1\). On
appelle <strong>somme maximale d'un segment</strong> la quantite
\[ M = \max_{0 \le i \le j &lt; n} \sum_{k=i}^{j} t_k. \]</p>
<ol>
<li>Ecrire un algorithme naif en \(\Theta(n^3)\), puis en \(\Theta(n^2)\).</li>
<li>On pose \(m_j = \max_{i \le j} \sum_{k=i}^{j} t_k\) (meilleure somme d'un segment
<em>finissant</em> en \(j\)). Etablir une relation de recurrence entre \(m_j\) et
\(m_{j-1}\).</li>
<li>En deduire l'algorithme de Kadane en \(\Theta(n)\). Le programmer.</li>
<li>Enoncer et prouver l'invariant de la boucle.</li>
</ol>
'''

C8 = r'''
<p><strong>1.</strong> Version \(\Theta(n^2)\) (la version \(\Theta(n^3)\) recalcule la somme
interne a chaque fois) :</p>
<pre><code class="language-python">def max_segment_n2(t):
    n = len(t)
    M = t[0]
    for i in range(n):
        s = 0
        for j in range(i, n):
            s += t[j]              # somme du segment t[i..j], calculee de proche en proche
            if s &gt; M:
                M = s
    return M</code></pre>

<p><strong>2.</strong> Un segment finissant en \(j\) est soit le singleton \(\{j\}\), soit un
segment finissant en \(j-1\) prolonge par \(t_j\). D'ou
\[ m_j = \max\bigl(t_j,\ m_{j-1} + t_j\bigr) = t_j + \max(0, m_{j-1}), \qquad m_0 = t_0. \]
Et \(M = \max_{0 \le j &lt; n} m_j\).</p>

<pre><code class="language-python">def kadane(t):
    """Somme maximale d'un segment non vide de t. Theta(n), Theta(1) memoire."""
    m = M = t[0]
    for j in range(1, len(t)):
        m = t[j] + max(0, m)       # meilleur segment finissant en j
        if m &gt; M:
            M = m
    return M

assert kadane([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6      # segment [4,-1,2,1]
assert kadane([-5, -2, -9]) == -2                        # que des negatifs
import random
for _ in range(300):
    t = [random.randint(-9, 9) for _ in range(random.randint(1, 12))]
    assert kadane(t) == max_segment_n2(t)</code></pre>

<p><strong>4. Invariant.</strong> Avant chaque tour d'indice \(j\), on a :</p>
<p>\[ \texttt{m} = m_{j-1} = \max_{i \le j-1}\sum_{k=i}^{j-1} t_k
   \quad\text{et}\quad
   \texttt{M} = \max_{0 \le l \le j-1} m_l = \max_{i \le l \le j-1}\sum_{k=i}^{l} t_k. \]</p>
<ul>
<li><em>Initialisation</em> : pour \(j = 1\), <code>m = M = t[0]</code>, ce qui est bien
\(m_0\) et le maximum sur les segments inclus dans \([0,0]\).</li>
<li><em>Conservation</em> : le tour calcule \(m \leftarrow t_j + \max(0, m)\), ce qui vaut
\(m_j\) d'apres la question 2, puis \(M \leftarrow \max(M, m)\), ce qui etend le maximum aux
segments finissant en \(j\). L'invariant est retabli pour \(j+1\).</li>
<li><em>Conclusion</em> : a la sortie, \(j = n\) et l'invariant donne
\(\texttt{M} = \max_{0 \le i \le l &lt; n} \sum_{k=i}^{l} t_k = M\). L'algorithme est
correct.</li>
</ul>
<p><strong>Complexite.</strong> Un seul parcours, un nombre constant d'operations par tour :
\(\Theta(n)\) en temps et \(\Theta(1)\) en espace. C'est optimal, puisqu'il faut au minimum lire
toutes les cases.</p>
<div class="box tip"><span class="box-title">Remarque</span>
<p>C'est un exemple elementaire de <strong>programmation dynamique</strong> : on resout le
probleme global en exprimant une recurrence sur des sous-problemes bien choisis (« le meilleur
segment finissant en \(j\) »). Le theme est repris en deuxieme annee.</p></div>
'''

EXOS = [
    {"titre": "Lire une boucle", "diff": 1, "enonce": E1, "corrige": C1},
    {"titre": "Diviseurs et nombres parfaits", "diff": 2, "enonce": E2, "corrige": C2},
    {"titre": "Suite de Syracuse et terminaison", "diff": 2, "enonce": E3, "corrige": C3},
    {"titre": "Boucles imbriquees : le sablier", "diff": 2, "enonce": E4, "corrige": C4},
    {"titre": "Crible d'Eratosthene", "diff": 3, "enonce": E5, "corrige": C5},
    {"titre": "Algorithme d'Euclide : preuve complete", "diff": 3, "enonce": E6, "corrige": C6},
    {"titre": "Approximations de pi et vitesse de convergence", "diff": 3, "enonce": E7, "corrige": C7},
    {"titre": "Somme maximale d'un segment (Kadane)", "diff": 4, "enonce": E8, "corrige": C8},
]
