# -*- coding: utf-8 -*-
"""Chapitre 6 — Les listes."""

S1 = r'''
<p>La liste est la structure de donnees centrale de Python. Presque tous les algorithmes du
programme la manipulent : il faut en connaitre le comportement exact, y compris ses pieges.</p>

<div class="box def"><span class="box-title">Definition</span>
<p>Une <strong>liste</strong> est une sequence <strong>ordonnee</strong>, <strong>mutable</strong>
et <strong>heterogene</strong> d'objets, accessible par indice en temps constant. En memoire,
c'est un <em>tableau dynamique</em> de references : les cases sont contigues, ce qui explique le
cout des differentes operations.</p></div>

<h3>Creation</h3>
<pre><code class="language-python">t = []                            # liste vide
t = [3, 1, 4, 1, 5]               # en extension
t = [0] * 10                      # dix zeros
t = list(range(5))                # [0, 1, 2, 3, 4]
t = list("MPSI")                  # ['M', 'P', 'S', 'I']
t = [k*k for k in range(5)]       # comprehension
t = [1, "deux", 3.0, [4]]         # heterogene : possible, mais rarement souhaitable</code></pre>

<h3>Acces et modification</h3>
<pre><code class="language-python">t = [10, 20, 30, 40, 50]
t[0]           # 10
t[-1]          # 50      dernier element
t[2] = 99      # modification en place : [10, 20, 99, 40, 50]
t[1:3] = [0]   # affectation par tranche : [10, 0, 40, 50]
len(t)         # 4</code></pre>

<div class="box prop"><span class="box-title">Cout des operations</span>
<table>
<thead><tr><th>Operation</th><th>Effet</th><th>Cout</th></tr></thead>
<tbody>
<tr><td><code>t[i]</code>, <code>t[i] = v</code></td><td>acces direct</td><td>\(\Theta(1)\)</td></tr>
<tr><td><code>t.append(v)</code></td><td>ajoute a la fin</td><td>\(\Theta(1)\) amorti</td></tr>
<tr><td><code>t.pop()</code></td><td>retire et renvoie le dernier</td><td>\(\Theta(1)\)</td></tr>
<tr><td><code>t.insert(i, v)</code></td><td>insere en position \(i\)</td><td>\(\Theta(n-i)\)</td></tr>
<tr><td><code>t.pop(i)</code>, <code>del t[i]</code></td><td>supprime en position \(i\)</td>
    <td>\(\Theta(n-i)\)</td></tr>
<tr><td><code>t.remove(v)</code></td><td>supprime la 1re occurrence de \(v\)</td><td>\(\Theta(n)\)</td></tr>
<tr><td><code>v in t</code>, <code>t.index(v)</code>, <code>t.count(v)</code></td>
    <td>recherche</td><td>\(\Theta(n)\)</td></tr>
<tr><td><code>t + u</code>, <code>t[a:b]</code></td><td>construit une nouvelle liste</td>
    <td>\(\Theta(n)\)</td></tr>
<tr><td><code>t.sort()</code>, <code>sorted(t)</code></td><td>tri</td><td>\(\Theta(n\log n)\)</td></tr>
<tr><td><code>t.reverse()</code></td><td>renverse en place</td><td>\(\Theta(n)\)</td></tr>
</tbody></table></div>

<div class="box tip"><span class="box-title">Pourquoi <code>append</code> est-il en \(\Theta(1)\) « amorti » ?</span>
<p>Le tableau sous-jacent a une capacite superieure a sa taille. Tant qu'il reste de la place,
<code>append</code> coute \(\Theta(1)\). Quand il est plein, Python en alloue un nouveau, environ
1,125 fois plus grand, et recopie : \(\Theta(n)\). Mais comme cela n'arrive qu'une fois sur
\(\Theta(n)\) ajouts, le cout <strong>moyen par operation</strong> reste constant. C'est le
principe de l'<em>analyse amortie</em>.</p></div>

<h3>Methodes qui modifient / qui renvoient</h3>
<table>
<thead><tr><th>Modifient en place (renvoient <code>None</code>)</th>
<th>Renvoient un nouvel objet</th></tr></thead>
<tbody>
<tr><td><code>append</code>, <code>extend</code>, <code>insert</code></td>
    <td><code>t + u</code>, <code>t * n</code></td></tr>
<tr><td><code>remove</code>, <code>clear</code></td><td><code>t[a:b]</code></td></tr>
<tr><td><code>sort</code>, <code>reverse</code></td><td><code>sorted(t)</code>, <code>reversed(t)</code></td></tr>
</tbody></table>
<div class="box warn"><span class="box-title">Erreur classique</span>
<pre><code class="language-python">t = [3, 1, 2]
t = t.sort()      # t vaut None !  sort ne renvoie rien
t = sorted(t)     # correct si l'on veut une nouvelle liste
t.sort()          # correct si l'on veut trier sur place</code></pre></div>

<h3>Parcours et modification simultanes : danger</h3>
<pre><code class="language-python">t = [1, 2, 2, 3, 2]
for x in t:
    if x == 2:
        t.remove(x)       # NE JAMAIS FAIRE : le parcours saute des elements
print(t)                  # [1, 3, 2]  : resultat faux</code></pre>
<p>Supprimer pendant le parcours decale les indices. Trois solutions correctes :</p>
<pre><code class="language-python">t = [x for x in t if x != 2]        # 1. reconstruction (la plus claire)
for i in range(len(t)-1, -1, -1):   # 2. parcours a l'envers
    if t[i] == 2:
        del t[i]
t[:] = [x for x in t if x != 2]     # 3. modification en place par tranche</code></pre>
<p>La forme <code>t[:] = ...</code> est utile quand la liste est partagee avec l'appelant : elle
modifie l'objet, alors que <code>t = ...</code> ne ferait que rattacher le nom local.</p>
'''

S2 = r'''
<h3>Les algorithmes fondamentaux sur les listes</h3>
<p>Ces quelques fonctions sont a savoir reecrire sans hesiter : elles reviennent dans presque
tous les sujets.</p>

<pre><code class="language-python">def somme(t):
    """Somme des elements de t."""
    s = 0
    for x in t:
        s += x
    return s

def maximum(t):
    """Plus grand element de la liste non vide t."""
    m = t[0]
    for x in t:
        if x &gt; m:
            m = x
    return m

def indice_min(t, debut=0):
    """Indice du plus petit element de t[debut:]. Precondition : debut &lt; len(t)."""
    imin = debut
    for i in range(debut + 1, len(t)):
        if t[i] &lt; t[imin]:
            imin = i
    return imin

def renverse(t):
    """Renverse t EN PLACE, en Theta(n) et sans memoire auxiliaire."""
    g, d = 0, len(t) - 1
    while g &lt; d:
        t[g], t[d] = t[d], t[g]
        g += 1
        d -= 1

def occurrences(t, v):
    """Nombre d'occurrences de v dans t."""
    c = 0
    for x in t:
        if x == v:
            c += 1
    return c

def aplatir(m):
    """[[1,2],[3],[4,5]] -&gt; [1,2,3,4,5]."""
    res = []
    for ligne in m:
        for x in ligne:
            res.append(x)
    return res</code></pre>

<div class="box method"><span class="box-title">Methode — l'echange en place</span>
<p>L'echange <code>t[i], t[j] = t[j], t[i]</code> est le geste elementaire de tous les tris. Il
fonctionne parce que le membre de droite est evalue en entier avant l'affectation. Ecrire
<code>t[i] = t[j]</code> puis <code>t[j] = t[i]</code> detruirait une valeur.</p></div>

<h3>Insertion dans une liste triee</h3>
<pre><code class="language-python">def insere_trie(t, x):
    """Insere x dans la liste t supposee triee, en preservant le tri. Theta(n)."""
    i = len(t)
    t.append(x)                 # on agrandit d'une case
    while i &gt; 0 and t[i-1] &gt; x:
        t[i] = t[i-1]           # decalage vers la droite
        i -= 1
    t[i] = x

t = [1, 3, 7, 9]
insere_trie(t, 5)
assert t == [1, 3, 5, 7, 9]</code></pre>
<p>C'est exactement le coeur du tri par insertion (chapitre 12) : trier, c'est inserer chaque
element a sa place dans la partie deja triee.</p>

<h3>Le tri : <code>sort</code> et <code>sorted</code></h3>
<pre><code class="language-python">t = [3, 1, 4, 1, 5]
t.sort()                     # trie t EN PLACE, renvoie None
u = sorted(t)                # renvoie une NOUVELLE liste, t inchangee
t.sort(reverse=True)         # ordre decroissant</code></pre>

<h3>Le parametre <code>key</code></h3>
<pre><code class="language-python">mots = ["banane", "kiwi", "pomme", "abricot"]

sorted(mots)                          # alphabetique
sorted(mots, key=len)                 # par longueur croissante
sorted(mots, key=str.lower)           # insensible a la casse
sorted(mots, key=lambda m: m[-1])     # par derniere lettre

eleves = [("Sara", 18, 2), ("Amine", 15, 1), ("Ines", 18, 1)]
sorted(eleves, key=lambda e: (-e[1], e[0]))   # note decroissante, puis nom</code></pre>
<p><code>key</code> est appliquee <em>une seule fois</em> a chaque element (decoration), ce qui
est bien plus efficace qu'une fonction de comparaison appelee \(\Theta(n\log n)\) fois.</p>

<div class="box prop"><span class="box-title">Proprietes du tri de Python</span>
<ul>
<li>L'algorithme est <strong>Timsort</strong> : complexite \(\Theta(n\log n)\) dans le pire des
cas, \(\Theta(n)\) sur une liste deja triee ou presque.</li>
<li>Il est <strong>stable</strong> : deux elements de meme cle conservent leur ordre relatif
initial. Cela permet de trier successivement selon plusieurs criteres, du moins important au
plus important.</li>
</ul>
<pre><code class="language-python">eleves.sort(key=lambda e: e[0])        # d'abord par nom
eleves.sort(key=lambda e: -e[1])       # puis par note : les ex aequo restent
                                        # classes par nom grace a la stabilite</code></pre></div>

<h3>Comparaison de listes</h3>
<pre><code class="language-python">[1, 2, 3] == [1, 2, 3]      # True  : element par element
[1, 2] &lt; [1, 3]             # True  : ordre lexicographique
[1, 2] &lt; [1, 2, 0]          # True  : un prefixe est plus petit
[2] &lt; [1, 9, 9]             # False : on compare 2 et 1 d'abord</code></pre>
<p>L'ordre lexicographique est celui du dictionnaire : on compare les premiers elements ; en cas
d'egalite, on passe aux suivants ; si l'une des listes s'epuise, elle est la plus petite.</p>
'''

S3 = r'''
<p>La visualisation ci-dessous montre ce qui se passe reellement en memoire lors des operations
usuelles : elle rend concret le cout des decalages.</p>

<div class="viz" id="viz-list">
<div class="viz-title">Operations sur une liste : cout reel</div>
<div class="viz-stage" id="ls-stage" style="align-items:center;min-height:110px"></div>
<div class="viz-controls">
  <button id="ls-append">append(9)</button>
  <button id="ls-insert">insert(0, 9)</button>
  <button id="ls-pop">pop()</button>
  <button id="ls-pop0">pop(0)</button>
  <button id="ls-rev">reverse()</button>
  <button id="ls-reset">Reinitialiser</button>
</div>
<div class="viz-status" id="ls-msg">Cliquer sur une operation pour voir les cases affectees.</div>
</div>

<script>
(function () {
  var base = [10, 20, 30, 40, 50];
  var t = base.slice(), touche = [], total = 0;
  var stage = document.getElementById("ls-stage");
  var msg = document.getElementById("ls-msg");

  function render() {
    var h = '<div style="display:flex;gap:6px;flex-wrap:wrap;justify-content:center">';
    if (t.length === 0) {
      h += '<span style="color:var(--color-muted);font-family:var(--font-mono)">(liste vide)</span>';
    }
    t.forEach(function (v, i) {
      var cls = "cell" + (touche.indexOf(i) >= 0 ? " active" : "");
      h += '<div style="text-align:center"><div class="' + cls + '">' + v +
           '</div><div class="cell-idx">' + i + "</div></div>";
    });
    stage.innerHTML = h + "</div>";
  }

  function dire(op, cout, explication) {
    total += cout;
    msg.textContent = op + " : " + cout + " case(s) touchee(s). " + explication +
                      "  [total depuis le debut : " + total + "]";
    render();
  }

  document.getElementById("ls-append").onclick = function () {
    t.push(9); touche = [t.length - 1];
    dire("append(9)", 1, "On ecrit dans la premiere case libre : Theta(1) amorti.");
  };
  document.getElementById("ls-insert").onclick = function () {
    t.unshift(9); touche = t.map(function (_, i) { return i; });
    dire("insert(0, 9)", t.length, "Tous les elements sont decales d'un cran : Theta(n).");
  };
  document.getElementById("ls-pop").onclick = function () {
    if (!t.length) { msg.textContent = "Liste vide : IndexError."; return; }
    t.pop(); touche = [];
    dire("pop()", 1, "On retire la derniere case : Theta(1).");
  };
  document.getElementById("ls-pop0").onclick = function () {
    if (!t.length) { msg.textContent = "Liste vide : IndexError."; return; }
    var n = t.length; t.shift(); touche = t.map(function (_, i) { return i; });
    dire("pop(0)", n, "Tous les elements suivants remontent d'un cran : Theta(n).");
  };
  document.getElementById("ls-rev").onclick = function () {
    t.reverse(); touche = t.map(function (_, i) { return i; });
    dire("reverse()", t.length, "n/2 echanges, soit Theta(n), sans memoire auxiliaire.");
  };
  document.getElementById("ls-reset").onclick = function () {
    t = base.slice(); touche = []; total = 0;
    msg.textContent = "Liste reinitialisee.";
    render();
  };
  render();
})();
</script>

<h3>Etude de cas — le triangle de Pascal</h3>
<p>Les coefficients binomiaux verifient \(\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}\).
Chaque ligne se deduit de la precedente.</p>
<pre><code class="language-python">def pascal(n):
    """Les n+1 premieres lignes du triangle de Pascal."""
    tri = [[1]]
    for i in range(1, n + 1):
        prec = tri[-1]
        ligne = [1]
        for k in range(1, i):
            ligne.append(prec[k-1] + prec[k])
        ligne.append(1)
        tri.append(ligne)
    return tri

for ligne in pascal(5):
    print(" ".join(f"{x:3}" for x in ligne).center(30))</code></pre>
<pre><code>              1
            1   1
          1   2   1
        1   3   3   1
      1   4   6   4   1
    1   5  10  10   5   1</code></pre>
<p>Complexite : \(\sum_{i=0}^{n} (i+1) = \Theta(n^2)\) additions, ce qui est optimal puisqu'il y
a \(\Theta(n^2)\) coefficients a produire.</p>

<div class="box example"><span class="box-title">Variante en place, une seule ligne en memoire</span>
<pre><code class="language-python">def ligne_pascal(n):
    """n-ieme ligne du triangle, en Theta(n) memoire."""
    ligne = [1] * (n + 1)
    for i in range(1, n + 1):
        for k in range(i - 1, 0, -1):     # PARCOURS A L'ENVERS : indispensable
            ligne[k] += ligne[k-1]
    return ligne

assert ligne_pascal(5) == [1, 5, 10, 10, 5, 1]
from math import comb
assert ligne_pascal(20) == [comb(20, k) for k in range(21)]</code></pre>
<p>Le parcours a l'envers est essentiel : en parcourant a l'endroit, <code>ligne[k-1]</code>
aurait deja ete ecrase par la valeur de la ligne courante. Ce type de subtilite se retrouve dans
tous les algorithmes de programmation dynamique « en place ».</p></div>

<div class="keypoints">
<h3>L'essentiel du chapitre</h3>
<ul>
<li>Une liste est un tableau dynamique : acces en \(\Theta(1)\), insertion en tete en
\(\Theta(n)\).</li>
<li><code>append</code>/<code>pop()</code> sont peu couteux, <code>insert(0,·)</code>/<code>pop(0)</code>
ne le sont pas.</li>
<li><code>sort</code> modifie et renvoie <code>None</code> ; <code>sorted</code> renvoie une
copie.</li>
<li>Le tri de Python est stable et en \(\Theta(n\log n)\) ; <code>key</code> permet les tris
multicriteres.</li>
<li>Ne jamais supprimer d'elements pendant un parcours : reconstruire la liste.</li>
<li>L'echange <code>t[i], t[j] = t[j], t[i]</code> est la brique de tous les tris.</li>
</ul>
</div>
'''

SECTIONS = [
    ("La liste : structure, operations et couts", S1),
    ("Algorithmes fondamentaux et tri", S2),
    ("Visualisation interactive et etudes de cas", S3),
]

EXO_INTRO = r'''
<p>Sauf mention contraire, les fonctions demandees ne doivent pas modifier leur argument, et
l'on precisera pour chacune sa complexite.</p>
'''

E1 = r'''
<p>Sans machine, donner la valeur finale de <code>t</code>.</p>
<pre><code class="language-python">a) t = [1,2,3]; t.append([4,5])
b) t = [1,2,3]; t.extend([4,5])
c) t = [1,2,3]; t.insert(1, 9)
d) t = [1,2,3]; t += [4]
e) t = [1,2,3]; t = t.reverse()
f) t = [3,1,2]; u = t; u.sort()
g) t = [1,2,3]; t[1:2] = [7,8]
h) t = [1,2,3]; del t[::2]</code></pre>
'''

C1 = r'''
<pre><code>a) [1, 2, 3, [4, 5]]     append ajoute UN element (ici une liste)
b) [1, 2, 3, 4, 5]       extend ajoute chaque element
c) [1, 9, 2, 3]
d) [1, 2, 3, 4]          += equivaut a extend sur une liste
e) None                  reverse renvoie None
f) [1, 2, 3]             u et t designent le MEME objet
g) [1, 7, 8, 3]          une tranche peut etre remplacee par un nombre different d'elements
h) [2]                   on supprime les indices 0 et 2</code></pre>
'''

E2 = r'''
<p>Ecrire, sans utiliser les fonctions natives correspondantes ni de tranche :</p>
<ol>
<li><code>miroir(t)</code> : nouvelle liste renversee.</li>
<li><code>renverse_en_place(t)</code> : renverse <code>t</code> sans creer de nouvelle liste.</li>
<li><code>est_palindrome(t)</code> : en \(\Theta(n)\) et sans memoire auxiliaire.</li>
<li><code>rotation(t, k)</code> : decale circulairement de \(k\) crans vers la gauche.</li>
</ol>
'''

C2 = r'''
<pre><code class="language-python">def miroir(t):
    """Nouvelle liste contenant les elements de t en ordre inverse. Theta(n)."""
    res = []
    for i in range(len(t) - 1, -1, -1):
        res.append(t[i])
    return res

def renverse_en_place(t):
    """Renverse t en place. Theta(n) temps, Theta(1) espace."""
    g, d = 0, len(t) - 1
    while g &lt; d:
        t[g], t[d] = t[d], t[g]
        g += 1
        d -= 1

def est_palindrome(t):
    """t se lit-elle de la meme facon dans les deux sens ?"""
    g, d = 0, len(t) - 1
    while g &lt; d:
        if t[g] != t[d]:
            return False
        g += 1
        d -= 1
    return True

def rotation(t, k):
    """Nouvelle liste decalee de k crans vers la gauche (k quelconque dans Z)."""
    n = len(t)
    if n == 0:
        return []
    k %= n                       # gere k negatif ou k &gt; n
    return [t[(i + k) % n] for i in range(n)]

assert miroir([1, 2, 3]) == [3, 2, 1]
t = [1, 2, 3]; renverse_en_place(t); assert t == [3, 2, 1]
assert est_palindrome([1, 2, 1]) and not est_palindrome([1, 2])
assert rotation([1, 2, 3, 4], 1) == [2, 3, 4, 1]
assert rotation([1, 2, 3, 4], -1) == [4, 1, 2, 3]
assert rotation([1, 2, 3, 4], 6) == [3, 4, 1, 2]</code></pre>
<p>Le <code>k %= n</code> est essentiel : il ramene tout decalage a un decalage equivalent dans
\(\{0,\dots,n-1\}\), y compris pour \(k\) negatif grace a la convention de signe du modulo
Python.</p>
'''

E3 = r'''
<ol>
<li>Ecrire <code>fusion(t, u)</code> qui, a partir de deux listes <strong>triees</strong>,
renvoie une liste triee contenant tous leurs elements. Complexite ?</li>
<li>En deduire une fonction calculant l'intersection de deux listes triees en \(\Theta(n+m)\).</li>
<li>Comparer avec l'approche <code>sorted(set(t) &amp; set(u))</code> : avantages et
inconvenients.</li>
</ol>
'''

C3 = r'''
<pre><code class="language-python">def fusion(t, u):
    """Fusionne deux listes triees. Theta(n + m)."""
    res = []
    i = j = 0
    while i &lt; len(t) and j &lt; len(u):
        if t[i] &lt;= u[j]:
            res.append(t[i]); i += 1
        else:
            res.append(u[j]); j += 1
    res.extend(t[i:])            # au plus une des deux est non vide
    res.extend(u[j:])
    return res

def intersection_triee(t, u):
    """Elements communs a deux listes triees, sans repetition. Theta(n + m)."""
    res = []
    i = j = 0
    while i &lt; len(t) and j &lt; len(u):
        if t[i] &lt; u[j]:
            i += 1
        elif t[i] &gt; u[j]:
            j += 1
        else:
            if not res or res[-1] != t[i]:    # eviter les doublons
                res.append(t[i])
            i += 1; j += 1
    return res

assert fusion([1, 3, 5], [2, 3, 8]) == [1, 2, 3, 3, 5, 8]
assert intersection_triee([1, 2, 2, 5], [2, 3, 5, 5]) == [2, 5]</code></pre>

<p><strong>1.</strong> Chaque tour de boucle consomme exactement un element de \(t\) ou de \(u\) :
il y a donc au plus \(n+m\) tours, soit \(\Theta(n+m)\). C'est optimal (il faut lire toutes les
donnees). Cette fonction est le coeur du <strong>tri fusion</strong> (chapitre 12).</p>

<p><strong>3.</strong> L'approche par ensembles coute \(\Theta(n+m)\) <em>en moyenne</em> mais ne
suppose pas les listes triees, ce qui est plus general. En revanche elle exige des elements
hachables, consomme \(\Theta(n+m)\) memoire supplementaire, et son cout est \(\Theta(nm)\) dans
le pire cas theorique (collisions). La fusion, elle, est deterministe, n'exige qu'une relation
d'ordre, et se generalise a des donnees trop volumineuses pour tenir en memoire (tri
externe).</p>
'''

E4 = r'''
<p>Une liste <code>t</code> d'entiers etant donnee :</p>
<ol>
<li>Ecrire <code>deuxieme_max(t)</code> renvoyant la deuxieme plus grande <em>valeur distincte</em>,
ou <code>None</code> si elle n'existe pas. Un seul parcours.</li>
<li>Ecrire <code>k_plus_grands(t, k)</code>, la liste des \(k\) plus grandes valeurs, triee
decroissante.</li>
<li>Comparer la complexite d'une solution par tri complet et d'une solution par \(k\) parcours.
Pour quelles valeurs de \(k\) chacune est-elle preferable ?</li>
</ol>
'''

C4 = r'''
<pre><code class="language-python">def deuxieme_max(t):
    """Deuxieme plus grande valeur distincte de t, ou None. Un seul parcours."""
    m1 = m2 = None
    for x in t:
        if m1 is None or x &gt; m1:
            m1, m2 = x, m1
        elif x != m1 and (m2 is None or x &gt; m2):
            m2 = x
    return m2

def k_plus_grands(t, k):
    """Les k plus grandes valeurs de t, en ordre decroissant."""
    return sorted(t, reverse=True)[:k]

assert deuxieme_max([3, 7, 7, 1]) == 3
assert deuxieme_max([5, 5, 5]) is None
assert deuxieme_max([]) is None
assert k_plus_grands([3, 1, 4, 1, 5], 2) == [5, 4]</code></pre>

<p><strong>3.</strong> Trois strategies :</p>
<table>
<thead><tr><th>Methode</th><th>Complexite</th><th>Quand ?</th></tr></thead>
<tbody>
<tr><td>tri complet puis \(k\) premiers</td><td>\(\Theta(n\log n)\)</td>
    <td>\(k\) proche de \(n\), ou code le plus simple</td></tr>
<tr><td>\(k\) recherches successives du maximum</td><td>\(\Theta(kn)\)</td>
    <td>\(k\) tres petit devant \(\log n\)</td></tr>
<tr><td>tas de taille \(k\) (<code>heapq.nlargest</code>)</td><td>\(\Theta(n\log k)\)</td>
    <td>cas general, notamment \(k \ll n\)</td></tr>
</tbody></table>
<p>Le seuil entre les deux premieres est \(k \approx \log_2 n\) : pour \(n = 10^6\),
\(\log_2 n \approx 20\). Au-dela d'une vingtaine de valeurs cherchees, mieux vaut trier.</p>
<pre><code class="language-python">import heapq
assert heapq.nlargest(2, [3, 1, 4, 1, 5]) == [5, 4]</code></pre>
'''

E5 = r'''
<p>Le <strong>triangle de Pascal</strong> et les coefficients binomiaux.</p>
<ol>
<li>Ecrire <code>pascal(n)</code> renvoyant les \(n+1\) premieres lignes.</li>
<li>Verifier numeriquement que la somme de la ligne \(n\) vaut \(2^n\), et le demontrer.</li>
<li>Verifier la propriete de la « crosse de hockey » :
\(\sum_{i=k}^{n} \binom{i}{k} = \binom{n+1}{k+1}\).</li>
<li>Ecrire <code>binomial(n, k)</code> en \(\Theta(k)\) operations et sans depassement.</li>
</ol>
'''

C5 = r'''
<pre><code class="language-python">def pascal(n):
    """n+1 premieres lignes du triangle de Pascal."""
    tri = [[1]]
    for i in range(1, n + 1):
        prec = tri[-1]
        tri.append([1] + [prec[k-1] + prec[k] for k in range(1, i)] + [1])
    return tri

T = pascal(20)
for n, ligne in enumerate(T):
    assert sum(ligne) == 2**n</code></pre>

<p><strong>2. Demonstration.</strong> Par la formule du binome de Newton avec \(a = b = 1\) :
\[ 2^n = (1+1)^n = \sum_{k=0}^{n}\binom{n}{k}1^k1^{n-k} = \sum_{k=0}^{n}\binom{n}{k}. \]
Interpretation combinatoire : le nombre de parties d'un ensemble a \(n\) elements vaut \(2^n\),
et l'on peut les compter en classant selon leur cardinal \(k\).</p>

<pre><code class="language-python"># 3. crosse de hockey
from math import comb
for k in range(6):
    for n in range(k, 15):
        assert sum(comb(i, k) for i in range(k, n+1)) == comb(n+1, k+1)
print("crosse de hockey verifiee")</code></pre>
<p>Preuve : par recurrence sur \(n\), en utilisant la relation de Pascal
\(\binom{n+1}{k+1} = \binom{n}{k} + \binom{n}{k+1}\).</p>

<pre><code class="language-python">def binomial(n, k):
    """C(n,k) en Theta(min(k, n-k)) multiplications, en arithmetique exacte."""
    if k &lt; 0 or k &gt; n:
        return 0
    k = min(k, n - k)                 # symetrie : C(n,k) = C(n,n-k)
    res = 1
    for i in range(k):
        res = res * (n - i) // (i + 1)     # la division tombe TOUJOURS juste
    return res

for n in range(30):
    for k in range(n + 1):
        assert binomial(n, k) == comb(n, k)</code></pre>
<p>La division entiere est exacte a chaque etape car apres \(i+1\) tours,
<code>res</code> vaut \(\binom{n}{i+1}\), qui est entier. Calculer
<code>fact(n)//(fact(k)*fact(n-k))</code> donnerait le meme resultat mais manipulerait des
entiers enormes : pour \(n = 1000\), \(n!\) a plus de 2500 chiffres.</p>
'''

E6 = r'''
<p>Un <strong>histogramme</strong> est une liste de hauteurs de barres de largeur 1.</p>
<ol>
<li>Ecrire <code>affiche(h)</code> qui dessine l'histogramme en caracteres.</li>
<li>Ecrire <code>plus_grand_rectangle(h)</code> qui renvoie l'aire du plus grand rectangle
inscrit sous l'histogramme, par une methode en \(\Theta(n^2)\).</li>
<li>Tester sur <code>[2, 1, 5, 6, 2, 3]</code> (reponse : 10).</li>
<li>Esquisser une methode en \(\Theta(n)\) utilisant une pile.</li>
</ol>
'''

C6 = r'''
<pre><code class="language-python">def affiche(h):
    """Dessine l'histogramme, la plus haute barre en haut."""
    for niveau in range(max(h), 0, -1):
        print("".join("#" if x &gt;= niveau else " " for x in h))

def plus_grand_rectangle_n2(h):
    """Aire maximale d'un rectangle inscrit. Theta(n^2)."""
    n, meilleur = len(h), 0
    for i in range(n):
        hauteur = h[i]
        for j in range(i, n):
            hauteur = min(hauteur, h[j])       # hauteur du rectangle sur [i, j]
            meilleur = max(meilleur, hauteur * (j - i + 1))
    return meilleur

assert plus_grand_rectangle_n2([2, 1, 5, 6, 2, 3]) == 10
affiche([2, 1, 5, 6, 2, 3])</code></pre>
<pre><code>   #
  ##
  ##
  ##
# ## #
######</code></pre>

<p><strong>4. Version lineaire.</strong> Pour chaque barre \(i\), le plus grand rectangle dont
\(i\) est la barre la plus basse s'etend jusqu'a la premiere barre strictement plus basse a
gauche et a droite. On determine ces deux frontieres en un seul parcours a l'aide d'une
<strong>pile d'indices a hauteurs croissantes</strong> : quand une barre plus basse arrive, on
depile toutes les barres plus hautes, et pour chacune la frontiere droite est l'indice
courant.</p>
<pre><code class="language-python">def plus_grand_rectangle(h):
    """Aire maximale d'un rectangle inscrit. Theta(n) grace a une pile."""
    pile, meilleur = [], 0
    for i, x in enumerate(h + [0]):        # sentinelle 0 pour vider la pile
        while pile and h[pile[-1]] &gt;= x:
            hauteur = h[pile.pop()]
            gauche = pile[-1] + 1 if pile else 0
            meilleur = max(meilleur, hauteur * (i - gauche))
        pile.append(i)
    return meilleur

import random
for _ in range(500):
    t = [random.randint(0, 9) for _ in range(random.randint(1, 10))]
    assert plus_grand_rectangle(t) == plus_grand_rectangle_n2(t)
print("version lineaire validee")</code></pre>
<p>Chaque indice est empile et depile au plus une fois : le cout total est \(\Theta(n)\), bien
que la boucle interne puisse etre longue a un tour donne. C'est un raisonnement d'<em>analyse
amortie</em>.</p>
'''

E7 = r'''
<p>Ecrire une fonction <code>tri_par_denombrement(t)</code> triant une liste d'entiers dont on
sait qu'ils appartiennent a \(\{0, \dots, k\}\).</p>
<ol>
<li>Principe : compter les occurrences puis reconstruire.</li>
<li>Complexite en temps et en memoire ?</li>
<li>Cela contredit-il la borne \(\Omega(n\log n)\) des tris par comparaison ?</li>
<li>Adapter pour trier des couples <code>(cle, valeur)</code> de facon <strong>stable</strong>.</li>
</ol>
'''

C7 = r'''
<pre><code class="language-python">def tri_par_denombrement(t, k=None):
    """Trie une liste d'entiers de {0,...,k}. Theta(n + k)."""
    if not t:
        return []
    if k is None:
        k = max(t)
    compte = [0] * (k + 1)
    for x in t:                       # Theta(n)
        compte[x] += 1
    res = []
    for v in range(k + 1):            # Theta(k)
        res.extend([v] * compte[v])   # Theta(n) au total
    return res

import random
for _ in range(300):
    t = [random.randint(0, 20) for _ in range(random.randint(0, 30))]
    assert tri_par_denombrement(t) == sorted(t)</code></pre>

<p><strong>2.</strong> Temps \(\Theta(n+k)\), memoire \(\Theta(k)\). C'est <strong>lineaire</strong>
quand \(k = O(n)\), donc strictement meilleur que \(\Theta(n\log n)\).</p>

<p><strong>3. Non.</strong> La borne \(\Omega(n\log n)\) ne vaut que pour les algorithmes dont la
seule operation autorisee sur les donnees est la <em>comparaison</em> de deux elements. Ici on
utilise les valeurs comme des <strong>indices</strong> : c'est une information supplementaire sur
la nature des donnees, qui echappe au modele. Le cout est de supposer les cles entieres et
bornees, et de payer \(\Theta(k)\) memoire — pour \(k = 10^{12}\) la methode est inutilisable.</p>

<pre><code class="language-python">def tri_denombrement_stable(paires, k):
    """Trie une liste de (cle, valeur) sur la cle, de facon STABLE. Theta(n + k)."""
    compte = [0] * (k + 1)
    for cle, _ in paires:
        compte[cle] += 1
    # positions de depart de chaque cle (sommes prefixes)
    debut, s = [0] * (k + 1), 0
    for v in range(k + 1):
        debut[v] = s
        s += compte[v]
    res = [None] * len(paires)
    for p in paires:                  # parcours dans l'ordre : stabilite garantie
        res[debut[p[0]]] = p
        debut[p[0]] += 1
    return res

p = [(2, "a"), (1, "b"), (2, "c"), (0, "d"), (1, "e")]
assert tri_denombrement_stable(p, 2) == [(0,"d"), (1,"b"), (1,"e"), (2,"a"), (2,"c")]</code></pre>
<p>La stabilite vient du parcours final dans l'ordre initial, chaque element etant place a la
premiere position encore libre de sa cle. C'est cette stabilite qui permet de chainer plusieurs
tris par denombrement pour obtenir le <strong>tri par base</strong> (radix sort), en
\(\Theta(d(n+b))\) pour des cles a \(d\) chiffres en base \(b\).</p>
'''

E8 = r'''
<p><em>Type concours.</em> Soit \(t\) une liste de \(n\) entiers. On cherche s'il existe deux
indices distincts \(i \neq j\) tels que \(t_i + t_j = c\), pour une cible \(c\) donnee.</p>
<ol>
<li>Algorithme naif : complexite ?</li>
<li>Algorithme utilisant un ensemble : \(\Theta(n)\) en moyenne. Le programmer.</li>
<li>Algorithme sur liste triee, par la methode des <strong>deux pointeurs</strong> :
\(\Theta(n\log n)\), \(\Theta(1)\) memoire. Le programmer et prouver sa correction.</li>
<li>Generaliser au probleme des trois termes \(t_i + t_j + t_k = c\). Quelle complexite
atteint-on ?</li>
</ol>
'''

C8 = r'''
<p><strong>1.</strong> Deux boucles imbriquees : \(\Theta(n^2)\) comparaisons.</p>

<pre><code class="language-python">def deux_termes_hachage(t, c):
    """Existe-t-il i != j avec t[i] + t[j] = c ? Theta(n) en moyenne."""
    vus = set()
    for x in t:
        if c - x in vus:          # le complement a deja ete rencontre
            return True
        vus.add(x)
    return False

def deux_termes_pointeurs(t, c):
    """Meme probleme, sur une COPIE triee. Theta(n log n) temps, Theta(1) espace en plus du tri."""
    u = sorted(t)
    g, d = 0, len(u) - 1
    while g &lt; d:
        s = u[g] + u[d]
        if s == c:
            return True
        if s &lt; c:
            g += 1                # la somme doit augmenter
        else:
            d -= 1                # la somme doit diminuer
    return False

assert deux_termes_hachage([2, 7, 11, 15], 9)
assert deux_termes_pointeurs([2, 7, 11, 15], 9)
assert not deux_termes_pointeurs([1, 2, 3], 100)
import random
for _ in range(500):
    t = [random.randint(-20, 20) for _ in range(random.randint(0, 12))]
    c = random.randint(-20, 20)
    naif = any(t[i] + t[j] == c for i in range(len(t)) for j in range(i+1, len(t)))
    assert deux_termes_hachage(t, c) == naif == deux_termes_pointeurs(t, c)</code></pre>

<p><strong>3. Correction des deux pointeurs.</strong> <em>Invariant</em> : « si une solution
existe dans \(u\), alors il en existe une avec les deux indices dans \([g, d]\) ».</p>
<ul>
<li><em>Initialisation</em> : \([g,d] = [0, n-1]\) contient tous les indices. Vrai.</li>
<li><em>Conservation</em> : supposons \(u_g + u_d &lt; c\). Pour tout \(j \le d\), on a
\(u_g + u_j \le u_g + u_d &lt; c\) : aucune paire contenant l'indice \(g\) ne peut convenir. On
peut donc eliminer \(g\) sans perdre de solution, ce que fait <code>g += 1</code>. Le cas
\(u_g + u_d &gt; c\) est symetrique (aucune paire contenant \(d\) ne convient).</li>
<li><em>Terminaison</em> : \(d - g\) est un entier naturel strictement decroissant : la boucle
s'arrete. A la sortie, \(g \ge d\) : l'intervalle est vide, donc par l'invariant il n'existe
aucune solution, et l'on renvoie bien <code>False</code>.</li>
</ul>
<p>Le cout est \(\Theta(n)\) apres le tri, donc \(\Theta(n\log n)\) au total.</p>

<pre><code class="language-python">def trois_termes(t, c):
    """Existe-t-il trois indices distincts de somme c ? Theta(n^2)."""
    u = sorted(t)
    n = len(u)
    for i in range(n - 2):
        g, d = i + 1, n - 1
        while g &lt; d:
            s = u[i] + u[g] + u[d]
            if s == c:
                return True
            if s &lt; c:
                g += 1
            else:
                d -= 1
    return False

assert trois_termes([-1, 0, 1, 2, -1, -4], 0)</code></pre>
<p><strong>4.</strong> On fixe le premier terme (\(n\) choix) et l'on applique les deux pointeurs
sur le reste : \(\Theta(n^2)\). Plus generalement, le probleme a \(k\) termes se resout en
\(\Theta(n^{k-1})\) par cette recurrence. On conjecture qu'on ne peut pas faire mieux que
\(\Theta(n^{\lceil k/2\rceil})\) ; pour \(k = 3\) la conjecture <em>3SUM</em> affirme
qu'aucun algorithme sub-quadratique n'existe, et elle sert de base a de nombreuses reductions en
geometrie algorithmique.</p>
'''

EXOS = [
    {"titre": "Methodes de liste : predire le resultat", "diff": 1, "enonce": E1, "corrige": C1},
    {"titre": "Miroir, palindrome, rotation", "diff": 1, "enonce": E2, "corrige": C2},
    {"titre": "Fusion de listes triees", "diff": 2, "enonce": E3, "corrige": C3},
    {"titre": "Deuxieme maximum et k plus grands", "diff": 2, "enonce": E4, "corrige": C4},
    {"titre": "Triangle de Pascal et coefficients binomiaux", "diff": 3, "enonce": E5, "corrige": C5},
    {"titre": "Plus grand rectangle sous un histogramme", "diff": 4, "enonce": E6, "corrige": C6},
    {"titre": "Tri par denombrement et borne des tris", "diff": 3, "enonce": E7, "corrige": C7},
    {"titre": "Somme de deux (puis trois) termes", "diff": 4, "enonce": E8, "corrige": C8},
]
