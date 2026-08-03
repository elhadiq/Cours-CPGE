# -*- coding: utf-8 -*-
"""Chapitre 13 — Algorithmes de recherche."""

S1 = r'''
<p>Rechercher un element dans une collection est l'operation la plus courante en informatique.
Selon que les donnees sont ou non ordonnees, le cout passe de \(\Theta(n)\) a
\(\Theta(\log n)\) — un ecart qui, sur un million d'elements, separe un million d'operations
de vingt.</p>

<div class="box def"><span class="box-title">Le probleme</span>
<p>Etant donne une liste \(t\) de \(n\) elements et une valeur \(v\), determiner si \(v\)
appartient a \(t\), et le cas echeant renvoyer un indice \(i\) tel que \(t_i = v\).</p></div>

<h3>Recherche sequentielle</h3>
<pre><code class="language-python">def recherche_sequentielle(t, v):
    """Indice de la premiere occurrence de v dans t, ou -1. Theta(n)."""
    for i in range(len(t)):
        if t[i] == v:
            return i
    return -1

def appartient(t, v):
    """Version booleenne."""
    for x in t:
        if x == v:
            return True
    return False</code></pre>
<div class="box prop"><span class="box-title">Complexite</span>
<table>
<thead><tr><th>Cas</th><th>Situation</th><th>Comparaisons</th></tr></thead>
<tbody>
<tr><td>meilleur</td><td>\(v = t_0\)</td><td>1</td></tr>
<tr><td>pire</td><td>\(v\) absent, ou en derniere position</td><td>\(n\)</td></tr>
<tr><td>moyen (presence equiprobable)</td><td>\(v\) present</td>
    <td>\(\frac{1}{n}\sum_{i=1}^{n} i = \frac{n+1}{2}\)</td></tr>
</tbody></table>
<p>Dans tous les cas \(\Theta(n)\) : diviser le temps moyen par deux ne change pas l'ordre de
grandeur.</p></div>

<div class="box tip"><span class="box-title">Variante — la sentinelle</span>
<p>La boucle teste deux conditions a chaque tour : « suis-je dans les bornes ? » et « ai-je
trouve ? ». En ajoutant \(v\) a la fin de la liste, on garantit de le trouver et l'on supprime le
test de bornes.</p>
<pre><code class="language-python">def recherche_sentinelle(t, v):
    """Un seul test par tour. Modifie temporairement t."""
    t.append(v)                     # sentinelle
    i = 0
    while t[i] != v:
        i += 1
    t.pop()
    return i if i &lt; len(t) else -1</code></pre>
<p>Le gain est d'environ 30 a 40 % en pratique, mais la complexite reste \(\Theta(n)\). C'est une
optimisation de <em>constante</em>, pas d'ordre de grandeur : elle ne remplace jamais un meilleur
algorithme.</p></div>

<h3>Recherche dichotomique</h3>
<div class="box def"><span class="box-title">Principe</span>
<p>Sur une liste <strong>triee</strong>, comparer \(v\) a l'element median : si \(v\) est plus
petit, il ne peut se trouver que dans la moitie gauche ; s'il est plus grand, dans la moitie
droite. Chaque comparaison <strong>divise l'espace de recherche par deux</strong>.</p></div>

<pre><code class="language-python">def dichotomie(t, v):
    """Indice de v dans la liste TRIEE t, ou -1. Theta(log n).

    Precondition : t est triee par ordre croissant.
    """
    g, d = 0, len(t) - 1
    while g &lt;= d:
        m = (g + d) // 2             # indice median
        if t[m] == v:
            return m
        if t[m] &lt; v:
            g = m + 1                # v est dans la moitie droite
        else:
            d = m - 1                # v est dans la moitie gauche
    return -1</code></pre>

<div class="box warn"><span class="box-title">Les quatre erreurs classiques</span>
<ol>
<li><code>while g &lt; d</code> au lieu de <code>&lt;=</code> : l'intervalle a un seul element
n'est jamais teste, la fonction echoue quand \(v\) s'y trouve.</li>
<li><code>g = m</code> au lieu de <code>g = m + 1</code> : si \(d = g+1\), alors \(m = g\) et
l'intervalle ne diminue plus : <strong>boucle infinie</strong>.</li>
<li>Oublier que la liste doit etre <strong>triee</strong> : le resultat est alors arbitraire, sans
message d'erreur.</li>
<li>En C ou Java, <code>(g + d) / 2</code> peut deborder pour de grands indices ; on ecrit
<code>g + (d - g) // 2</code>. En Python les entiers sont non bornes, le probleme ne se pose
pas.</li>
</ol></div>

<div class="box prop"><span class="box-title">Complexite</span>
<p>Notons \(n_k\) la taille de l'intervalle apres \(k\) tours. On a \(n_0 = n\) et
\(n_{k+1} \le \lfloor n_k/2 \rfloor\), d'ou \(n_k \le n/2^k\). La boucle s'arrete des que
\(n_k &lt; 1\), soit \(2^k &gt; n\), c'est-a-dire \(k &gt; \log_2 n\). Le nombre de tours est donc
au plus \(\lfloor\log_2 n\rfloor + 1 = \Theta(\log n)\).</p>
<table>
<thead><tr><th>\(n\)</th><th>Sequentielle (pire cas)</th><th>Dichotomie (pire cas)</th></tr></thead>
<tbody>
<tr><td>\(10^3\)</td><td>1 000</td><td>10</td></tr>
<tr><td>\(10^6\)</td><td>1 000 000</td><td>20</td></tr>
<tr><td>\(10^9\)</td><td>1 000 000 000</td><td>30</td></tr>
</tbody></table>
<p>Doubler la taille des donnees n'ajoute <strong>qu'une seule</strong> comparaison.</p></div>

<div class="box method"><span class="box-title">Quand trier d'abord ?</span>
<p>Trier coute \(\Theta(n\log n)\). Pour \(q\) recherches :</p>
<ul>
<li>sans tri : \(\Theta(qn)\) ;</li>
<li>avec tri prealable : \(\Theta(n\log n + q\log n)\).</li>
</ul>
<p>Le tri devient rentable des que \(q \gtrsim \log n\), soit une vingtaine de recherches pour
\(n = 10^6\). Si la liste change constamment, on prefere une table de hachage
(\(\Theta(1)\) par operation, mais sans ordre).</p></div>
'''

S2 = r'''
<div class="viz" id="viz-dicho">
<div class="viz-title">Recherche dichotomique : chaque etape divise l'intervalle par deux</div>
<div class="viz-controls" style="border-top:none;padding-top:0;margin-top:0">
  <label style="font-size:.9rem">chercher v =
    <input type="number" id="dc-v" value="23" style="width:80px"></label>
  <button class="primary" id="dc-init">Initialiser</button>
  <button id="dc-step">Etape suivante</button>
  <button id="dc-new">Nouvelle liste</button>
  <span class="viz-step-counter" id="dc-count"></span>
</div>
<div class="viz-stage" id="dc-stage" style="min-height:110px;align-items:center"></div>
<div class="viz-status" id="dc-msg">Choisir une valeur puis « Initialiser ».</div>
</div>

<script>
(function () {
  var t = [], g = 0, d = -1, v = 0, etapes = 0, fini = true;
  var stage = document.getElementById("dc-stage");
  var msg = document.getElementById("dc-msg");
  var cnt = document.getElementById("dc-count");

  function nouvelle() {
    t = [];
    var x = Math.floor(Math.random() * 5);
    for (var i = 0; i < 16; i++) { t.push(x); x += 1 + Math.floor(Math.random() * 5); }
  }

  function render(m, trouve) {
    var h = '<div style="display:flex;gap:4px;flex-wrap:wrap;justify-content:center">';
    t.forEach(function (val, i) {
      var c = "cell";
      if (fini && trouve === i) c += " found";
      else if (i === m) c += " active";
      else if (i < g || i > d) c += " excluded";
      else c += " bound";
      h += '<div style="text-align:center"><div class="' + c + '">' + val +
           '</div><div class="cell-idx">' + i + "</div></div>";
    });
    stage.innerHTML = h + "</div>";
    cnt.textContent = etapes + " comparaison(s) — intervalle de " +
                      Math.max(0, d - g + 1) + " element(s)";
  }

  function init() {
    v = parseInt(document.getElementById("dc-v").value, 10);
    g = 0; d = t.length - 1; etapes = 0; fini = false;
    render(-1, -1);
    msg.textContent = "Intervalle de recherche initial : t[0..15], soit 16 elements. " +
                      "On cherche v = " + v + ".";
  }

  function step() {
    if (fini) { msg.textContent = "Recherche terminee. Relancer avec « Initialiser »."; return; }
    if (g > d) {
      fini = true; render(-1, -1);
      msg.textContent = "L'intervalle est vide : " + v + " est ABSENT. " +
                        etapes + " comparaisons ont suffi pour l'affirmer.";
      return;
    }
    var m = Math.floor((g + d) / 2);
    etapes++;
    if (t[m] === v) {
      fini = true; render(m, m);
      msg.textContent = "t[" + m + "] = " + v + " : TROUVE en " + etapes +
                        " comparaison(s). Une recherche sequentielle en aurait demande " +
                        (m + 1) + ".";
      return;
    }
    var avant = d - g + 1;
    if (t[m] < v) {
      msg.textContent = "t[" + m + "] = " + t[m] + " < " + v +
        " : v ne peut etre qu'a DROITE. On pose g = " + (m + 1) +
        ". L'intervalle passe de " + avant + " a " + (d - m) + " elements.";
      g = m + 1;
    } else {
      msg.textContent = "t[" + m + "] = " + t[m] + " > " + v +
        " : v ne peut etre qu'a GAUCHE. On pose d = " + (m - 1) +
        ". L'intervalle passe de " + avant + " a " + (m - g) + " elements.";
      d = m - 1;
    }
    render(m, -1);
  }

  document.getElementById("dc-init").onclick = init;
  document.getElementById("dc-step").onclick = step;
  document.getElementById("dc-new").onclick = function () {
    nouvelle();
    document.getElementById("dc-v").value = t[Math.floor(Math.random() * t.length)];
    init();
  };
  nouvelle();
  document.getElementById("dc-v").value = t[10];
  init();
})();
</script>

<h3>Preuve de la dichotomie</h3>
<div class="box prop"><span class="box-title">Terminaison</span>
<p>Variant : \(v_k = d - g + 1\), la taille de l'intervalle. C'est un entier, positif tant que la
condition \(g \le d\) est vraie. Montrons qu'il decroit strictement. Avec
\(m = \lfloor (g+d)/2 \rfloor\), on a \(g \le m \le d\). Deux cas :</p>
<ul>
<li>si \(g\) devient \(m+1\), le nouveau variant vaut \(d - m \le d - g &lt; d-g+1\) ;</li>
<li>si \(d\) devient \(m-1\), il vaut \(m - g \le d - g &lt; d-g+1\).</li>
</ul>
<p>Dans les deux cas la decroissance est stricte. Une suite d'entiers naturels strictement
decroissante etant finie, la boucle termine.</p></div>

<div class="box prop"><span class="box-title">Correction</span>
<p>Invariant : <em>si \(v\) figure dans \(t\), alors il figure dans \(t[g..d]\)</em>.</p>
<ul>
<li><em>Initialisation</em> : \(t[0..n-1]\) est toute la liste. Vrai.</li>
<li><em>Conservation</em> : supposons \(t[m] &lt; v\). Comme \(t\) est <strong>triee</strong>, on
a \(t[i] \le t[m] &lt; v\) pour tout \(i \le m\) : aucun indice de \(g\) a \(m\) ne peut convenir.
Si \(v\) est present dans \(t[g..d]\), il l'est donc dans \(t[m+1..d]\) : l'invariant est preserve
par <code>g = m + 1</code>. Le cas \(t[m] &gt; v\) est symetrique.</li>
<li><em>Conclusion</em> : deux sorties possibles. Soit \(t[m] = v\) et l'on renvoie \(m\), ce qui
est correct. Soit \(g &gt; d\) : l'intervalle est vide, et l'invariant garantit alors que \(v\)
n'est pas dans \(t\) ; renvoyer \(-1\) est correct.</li>
</ul>
<p><strong>C'est la propriete « \(t\) est triee » qui fait fonctionner la conservation.</strong>
Sans elle, l'invariant est faux et l'algorithme donne n'importe quoi.</p></div>

<h3>Version recursive</h3>
<pre><code class="language-python">def dichotomie_rec(t, v, g=0, d=None):
    """Version recursive. Recursivite TERMINALE : la profondeur est Theta(log n)."""
    if d is None:
        d = len(t) - 1
    if g &gt; d:
        return -1
    m = (g + d) // 2
    if t[m] == v:
        return m
    if t[m] &lt; v:
        return dichotomie_rec(t, v, m + 1, d)
    return dichotomie_rec(t, v, g, m - 1)</code></pre>
<p>Attention : passer des tranches <code>t[:m]</code> plutot que des indices couterait
\(\Theta(n)\) par appel (copie), detruisant l'interet de la methode. On passe donc
<strong>toujours</strong> des indices.</p>

<h3>Recherche de bornes</h3>
<p>Deux variantes essentielles quand la liste comporte des doublons ou que l'on veut inserer :</p>
<pre><code class="language-python">def borne_inf(t, v):
    """Plus petit indice i tel que t[i] &gt;= v (len(t) si aucun). Theta(log n)."""
    g, d = 0, len(t)
    while g &lt; d:
        m = (g + d) // 2
        if t[m] &lt; v:
            g = m + 1
        else:
            d = m
    return g

def borne_sup(t, v):
    """Plus petit indice i tel que t[i] &gt; v."""
    g, d = 0, len(t)
    while g &lt; d:
        m = (g + d) // 2
        if t[m] &lt;= v:
            g = m + 1
        else:
            d = m
    return g

t = [1, 3, 3, 3, 7, 9]
assert borne_inf(t, 3) == 1
assert borne_sup(t, 3) == 4
assert borne_sup(t, 3) - borne_inf(t, 3) == 3      # nombre d'occurrences
assert borne_inf(t, 5) == 4                        # position d'insertion</code></pre>
<p>Le module standard fournit ces deux fonctions sous les noms
<code>bisect.bisect_left</code> et <code>bisect.bisect_right</code>.</p>
'''

S3 = r'''
<h3>Dichotomie sur une fonction : recherche de seuil</h3>
<p>La dichotomie ne s'applique pas qu'aux listes. Des qu'une propriete est
<strong>monotone</strong> (fausse puis vraie), on peut chercher le seuil par dichotomie.</p>

<div class="box method"><span class="box-title">Schema general</span>
<pre><code class="language-python">def premier_vrai(predicat, g, d):
    """Plus petit entier k de [g, d] tel que predicat(k) soit vrai.

    Precondition : predicat est croissant (faux ... faux vrai ... vrai).
    Theta(log(d - g)) appels au predicat.
    """
    while g &lt; d:
        m = (g + d) // 2
        if predicat(m):
            d = m
        else:
            g = m + 1
    return g</code></pre></div>

<pre><code class="language-python"># racine carree entiere sans utiliser sqrt
def racine_entiere(n):
    """Plus grand k tel que k*k &lt;= n. Theta(log n)."""
    return premier_vrai(lambda k: k*k &gt; n, 0, n + 1) - 1

assert racine_entiere(0) == 0
assert racine_entiere(15) == 3 and racine_entiere(16) == 4
for n in range(10000):
    r = racine_entiere(n)
    assert r*r &lt;= n &lt; (r+1)*(r+1)</code></pre>

<pre><code class="language-python"># zero d'une fonction continue : dichotomie sur les reels
def zero(f, a, b, eps=1e-12):
    """Un zero de f dans [a, b], avec f(a) et f(b) de signes opposes.

    Theta(log((b-a)/eps)) evaluations de f.
    """
    fa = f(a)
    if fa == 0:
        return a
    while b - a &gt; eps:
        m = (a + b) / 2
        fm = f(m)
        if fm == 0:
            return m
        if fa * fm &lt; 0:          # le zero est dans [a, m]
            b = m
        else:
            a, fa = m, fm
    return (a + b) / 2

from math import cos
r = zero(lambda x: cos(x) - x, 0, 1)
print(r)                      # 0.7390851332151607
assert abs(cos(r) - r) &lt; 1e-10</code></pre>
<p>Le nombre d'iterations pour atteindre une precision \(\varepsilon\) sur un intervalle de
longueur \(L\) est \(\lceil \log_2(L/\varepsilon)\rceil\) : environ 40 iterations pour
\(L = 1\) et \(\varepsilon = 10^{-12}\). Cette methode est reprise et comparee a celle de Newton
au chapitre 21.</p>

<h3>Recherche dans un espace de solutions</h3>
<div class="box example"><span class="box-title">Application — repartir une charge</span>
<p>On doit repartir \(n\) taches de durees \(d_i\) sur \(k\) machines, en respectant l'ordre, de
facon a minimiser la duree du travail le plus long. La reponse n'est pas directement calculable,
mais on sait <em>verifier</em> une reponse candidate.</p>
<pre><code class="language-python">def realisable(durees, k, capacite):
    """Peut-on repartir les taches en k groupes consecutifs de somme &lt;= capacite ?"""
    if capacite &lt; max(durees):
        return False
    groupes, courant = 1, 0
    for d in durees:
        if courant + d &gt; capacite:
            groupes += 1                  # on ouvre un nouveau groupe
            courant = d
        else:
            courant += d
    return groupes &lt;= k

def charge_minimale(durees, k):
    """Plus petite capacite realisable. Theta(n log(somme)) ."""
    g, d = max(durees), sum(durees)
    while g &lt; d:
        m = (g + d) // 2
        if realisable(durees, k, m):
            d = m
        else:
            g = m + 1
    return g

assert charge_minimale([10, 20, 30, 40], 2) == 60      # [10,20,30] et [40]
assert charge_minimale([1, 1, 1, 1], 4) == 1
assert charge_minimale([7], 3) == 7</code></pre>
<p>La cle : <code>realisable</code> est <strong>monotone</strong> en la capacite (si une capacite
convient, toute capacite superieure convient aussi). On peut donc dichotomiser sur la
<em>reponse</em> elle-meme. C'est une technique standard en concours, souvent appelee
« dichotomie sur le resultat ».</p></div>

<h3>Comparaison des methodes de recherche</h3>
<table>
<thead><tr><th>Methode</th><th>Prerequis</th><th>Recherche</th><th>Insertion</th>
<th>Parcours ordonne</th></tr></thead>
<tbody>
<tr><td>Liste non triee</td><td>aucun</td><td>\(\Theta(n)\)</td><td>\(\Theta(1)\)</td>
    <td>non</td></tr>
<tr><td>Liste triee + dichotomie</td><td>tri</td><td>\(\Theta(\log n)\)</td>
    <td>\(\Theta(n)\)</td><td>oui</td></tr>
<tr><td>Table de hachage</td><td>cles hachables</td><td>\(\Theta(1)\) moyen</td>
    <td>\(\Theta(1)\) moyen</td><td>non</td></tr>
<tr><td>Arbre binaire de recherche equilibre</td><td>ordre total</td>
    <td>\(\Theta(\log n)\)</td><td>\(\Theta(\log n)\)</td><td>oui</td></tr>
</tbody></table>
<p>Le choix depend du profil d'utilisation : beaucoup de recherches et peu de modifications
(liste triee), beaucoup des deux sans besoin d'ordre (hachage), les deux avec besoin d'ordre
(arbre equilibre, hors programme de premiere annee).</p>

<div class="keypoints">
<h3>L'essentiel du chapitre</h3>
<ul>
<li>Recherche sequentielle : \(\Theta(n)\), aucun prerequis. Dichotomie : \(\Theta(\log n)\),
mais la liste doit etre <strong>triee</strong>.</li>
<li>La dichotomie se prouve par le variant \(d-g+1\) et l'invariant « si \(v\) est present, il est
dans \(t[g..d]\) ».</li>
<li>Pieges : <code>while g &lt;= d</code>, <code>g = m+1</code> (jamais <code>g = m</code>),
passer des indices et non des tranches.</li>
<li><code>borne_inf</code> / <code>borne_sup</code> donnent la position d'insertion et le nombre
d'occurrences.</li>
<li>Toute propriete <strong>monotone</strong> se dichotomise : racine entiere, zero d'une
fonction, dichotomie sur le resultat.</li>
<li>Trier pour dichotomiser devient rentable des \(q \gtrsim \log n\) recherches.</li>
</ul>
</div>
'''

SECTIONS = [
    ("Recherche sequentielle et recherche dichotomique", S1),
    ("Dichotomie interactive, preuve et variantes", S2),
    ("Dichotomier une propriete monotone", S3),
]

EXO_INTRO = r'''
<p>Toute fonction dichotomique demandee devra etre accompagnee de son variant, de son invariant,
et testee contre une version naive sur des donnees aleatoires.</p>
'''

E1 = r'''
<p>Soit <code>t = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]</code> (10 elements, triee).</p>
<ol>
<li>Derouler la recherche dichotomique de 23 : donner \((g, d, m)\) a chaque etape.</li>
<li>Meme chose pour 4 (absent).</li>
<li>Combien de comparaisons au maximum pour cette liste ? Justifier.</li>
<li>Quelles valeurs sont trouvees en une seule comparaison ? En deux ?</li>
</ol>
'''

C1 = r'''
<p><strong>1. Recherche de 23.</strong></p>
<table>
<thead><tr><th>Etape</th><th>g</th><th>d</th><th>m</th><th>t[m]</th><th>Decision</th></tr></thead>
<tbody>
<tr><td>1</td><td>0</td><td>9</td><td>4</td><td>16</td><td>16 &lt; 23 : g = 5</td></tr>
<tr><td>2</td><td>5</td><td>9</td><td>7</td><td>56</td><td>56 &gt; 23 : d = 6</td></tr>
<tr><td>3</td><td>5</td><td>6</td><td>5</td><td>23</td><td><strong>trouve</strong></td></tr>
</tbody></table>
<p>3 comparaisons, contre 6 pour une recherche sequentielle.</p>

<p><strong>2. Recherche de 4.</strong></p>
<table>
<thead><tr><th>Etape</th><th>g</th><th>d</th><th>m</th><th>t[m]</th><th>Decision</th></tr></thead>
<tbody>
<tr><td>1</td><td>0</td><td>9</td><td>4</td><td>16</td><td>16 &gt; 4 : d = 3</td></tr>
<tr><td>2</td><td>0</td><td>3</td><td>1</td><td>5</td><td>5 &gt; 4 : d = 0</td></tr>
<tr><td>3</td><td>0</td><td>0</td><td>0</td><td>2</td><td>2 &lt; 4 : g = 1</td></tr>
<tr><td>4</td><td>1</td><td>0</td><td>&mdash;</td><td>&mdash;</td>
    <td>g &gt; d : <strong>absent</strong>, on renvoie \(-1\)</td></tr>
</tbody></table>

<p><strong>3.</strong> Au plus \(\lfloor\log_2 10\rfloor + 1 = 4\) comparaisons. L'arbre de
decision de la dichotomie sur 10 elements a une hauteur de 3, donc au plus 4 noeuds sur un
chemin.</p>

<p><strong>4.</strong> Une seule comparaison : \(t[4] = 16\), l'element median. Deux
comparaisons : \(t[1] = 5\) et \(t[7] = 56\), les medians des deux moities. Trois :
\(t[0], t[2], t[5], t[8]\). Quatre : \(t[3], t[6], t[9]\). On reconnait les niveaux de l'arbre de
decision.</p>
'''

E2 = r'''
<ol>
<li>Ecrire <code>dichotomie(t, v)</code> renvoyant l'indice ou \(-1\).</li>
<li>La tester exhaustivement contre la recherche sequentielle sur des listes triees
aleatoires, valeurs presentes et absentes.</li>
<li>Ecrire une version qui compte les comparaisons ; verifier experimentalement la borne
\(\lfloor\log_2 n\rfloor + 1\).</li>
<li>Que se passe-t-il si l'on applique la dichotomie a une liste non triee ? Donner un
contre-exemple explicite.</li>
</ol>
'''

C2 = r'''
<pre><code class="language-python">import random
from math import log2, floor

def dichotomie(t, v):
    """Indice de v dans la liste triee t, ou -1."""
    g, d = 0, len(t) - 1
    while g &lt;= d:
        m = (g + d) // 2
        if t[m] == v:
            return m
        if t[m] &lt; v:
            g = m + 1
        else:
            d = m - 1
    return -1

def dichotomie_comptee(t, v):
    g, d, n = 0, len(t) - 1, 0
    while g &lt;= d:
        m = (g + d) // 2
        n += 1
        if t[m] == v:
            return m, n
        if t[m] &lt; v:
            g = m + 1
        else:
            d = m - 1
    return -1, n

# 2. validation exhaustive
for _ in range(500):
    n = random.randint(0, 30)
    t = sorted(random.sample(range(100), n))
    for v in range(100):
        i = dichotomie(t, v)
        if v in t:
            assert i &gt;= 0 and t[i] == v
        else:
            assert i == -1
print("dichotomie validee")

# 3. borne sur le nombre de comparaisons
for n in (10, 100, 1000, 10**5):
    t = list(range(0, 2*n, 2))
    pire = max(dichotomie_comptee(t, v)[1] for v in range(0, 2*n))
    print(f"n = {n:&gt;7} : pire cas = {pire}, borne = {floor(log2(n)) + 1}")</code></pre>
<pre><code>n =      10 : pire cas = 4, borne = 4
n =     100 : pire cas = 7, borne = 7
n =    1000 : pire cas = 10, borne = 10
n =  100000 : pire cas = 17, borne = 17</code></pre>

<p><strong>4.</strong> Sur une liste non triee, l'invariant « si \(v\) est present, il est dans
\(t[g..d]\) » est faux : rien ne garantit que les elements a gauche de \(m\) soient inferieurs a
\(t[m]\).</p>
<pre><code class="language-python">t = [5, 1, 9, 3, 7]        # non triee
print(dichotomie(t, 1))    # -1 : pourtant 1 est present a l'indice 1 !
# etape 1 : m = 2, t[2] = 9 &gt; 1 donc d = 1
# etape 2 : m = 0, t[0] = 5 &gt; 1 donc d = -1
# g &gt; d : la fonction conclut a tort que 1 est absent</code></pre>
<p>L'algorithme ne <em>detecte pas</em> l'erreur : il renvoie une reponse fausse silencieusement.
C'est pourquoi la precondition doit etre documentee, et eventuellement verifiee par un
<code>assert</code> en phase de mise au point (au prix d'un cout \(\Theta(n)\), qui annule
l'interet de la dichotomie — donc a retirer en production).</p>
'''

E3 = r'''
<p>Recherche de bornes dans une liste triee avec doublons.</p>
<ol>
<li>Ecrire <code>premiere_occurrence(t, v)</code> et <code>derniere_occurrence(t, v)</code>, en
\(\Theta(\log n)\).</li>
<li>En deduire <code>compte(t, v)</code> en \(\Theta(\log n)\).</li>
<li>Ecrire <code>position_insertion(t, v)</code> : l'indice ou inserer \(v\) sans rompre le
tri.</li>
<li>Comparer avec le module <code>bisect</code>.</li>
</ol>
'''

C3 = r'''
<pre><code class="language-python">import bisect, random

def premiere_occurrence(t, v):
    """Plus petit indice i tel que t[i] == v, ou -1. Theta(log n)."""
    g, d, res = 0, len(t) - 1, -1
    while g &lt;= d:
        m = (g + d) // 2
        if t[m] == v:
            res = m                # candidat trouve, mais on continue A GAUCHE
            d = m - 1
        elif t[m] &lt; v:
            g = m + 1
        else:
            d = m - 1
    return res

def derniere_occurrence(t, v):
    """Plus grand indice i tel que t[i] == v, ou -1."""
    g, d, res = 0, len(t) - 1, -1
    while g &lt;= d:
        m = (g + d) // 2
        if t[m] == v:
            res = m
            g = m + 1              # on continue A DROITE
        elif t[m] &lt; v:
            g = m + 1
        else:
            d = m - 1
    return res

def compte(t, v):
    """Nombre d'occurrences de v. Theta(log n)."""
    p = premiere_occurrence(t, v)
    if p == -1:
        return 0
    return derniere_occurrence(t, v) - p + 1

def position_insertion(t, v):
    """Indice ou inserer v en preservant le tri (a gauche des egaux)."""
    g, d = 0, len(t)
    while g &lt; d:
        m = (g + d) // 2
        if t[m] &lt; v:
            g = m + 1
        else:
            d = m
    return g

t = [1, 3, 3, 3, 3, 7, 9, 9]
assert premiere_occurrence(t, 3) == 1
assert derniere_occurrence(t, 3) == 4
assert compte(t, 3) == 4 and compte(t, 5) == 0
assert position_insertion(t, 5) == 5

for _ in range(500):
    u = sorted(random.choices(range(10), k=random.randint(0, 25)))
    for v in range(11):
        assert compte(u, v) == u.count(v)
        assert position_insertion(u, v) == bisect.bisect_left(u, v)
print("recherche de bornes validee")</code></pre>

<p>L'astuce commune est de <strong>ne pas s'arreter</strong> a la premiere occurrence trouvee :
on memorise le candidat dans <code>res</code> et l'on poursuit la dichotomie du cote voulu. Le
nombre de tours reste \(\Theta(\log n)\).</p>

<p><strong>4.</strong> Le module standard offre :</p>
<ul>
<li><code>bisect.bisect_left(t, v)</code> : premier indice \(i\) avec \(t[i] \ge v\) — identique a
<code>position_insertion</code> ;</li>
<li><code>bisect.bisect_right(t, v)</code> : premier indice avec \(t[i] &gt; v\) ;</li>
<li><code>bisect.insort(t, v)</code> : insere en preservant le tri (\(\Theta(\log n)\) pour la
recherche, mais \(\Theta(n)\) pour le decalage).</li>
</ul>
<pre><code class="language-python">n = bisect.bisect_right(t, 3) - bisect.bisect_left(t, 3)     # 4 occurrences</code></pre>
'''

E4 = r'''
<p>Dichotomie sur une propriete monotone.</p>
<ol>
<li>Ecrire <code>racine_entiere(n)</code> : plus grand \(k\) tel que \(k^2 \le n\), sans
<code>sqrt</code>.</li>
<li>Ecrire <code>racine_pieme(n, p)</code>.</li>
<li>Ecrire <code>log_entier(n, b)</code> : plus grand \(k\) tel que \(b^k \le n\).</li>
<li>Pourquoi ne peut-on pas se contenter de <code>int(n ** 0.5)</code> pour la question 1 ?</li>
</ol>
'''

C4 = r'''
<pre><code class="language-python">def racine_entiere(n):
    """Plus grand k tel que k*k &lt;= n, pour n &gt;= 0. Theta(log n), exact."""
    if n &lt; 2:
        return n
    g, d = 0, n
    while g &lt; d:
        m = (g + d + 1) // 2         # arrondi SUPERIEUR : evite la boucle infinie
        if m * m &lt;= n:
            g = m
        else:
            d = m - 1
    return g

def racine_pieme(n, p):
    """Plus grand k tel que k**p &lt;= n, pour n &gt;= 0 et p &gt;= 1."""
    if n &lt; 2 or p == 1:
        return n
    g, d = 0, n
    while g &lt; d:
        m = (g + d + 1) // 2
        if m ** p &lt;= n:
            g = m
        else:
            d = m - 1
    return g

def log_entier(n, b):
    """Plus grand k tel que b**k &lt;= n. Precondition : n &gt;= 1, b &gt;= 2."""
    k, p = 0, 1
    while p * b &lt;= n:
        p *= b; k += 1
    return k

for n in range(0, 20000):
    r = racine_entiere(n)
    assert r*r &lt;= n &lt; (r+1)*(r+1)
assert racine_pieme(1000, 3) == 10
assert racine_pieme(999, 3) == 9
assert log_entier(1023, 2) == 9 and log_entier(1024, 2) == 10
print("racines entieres validees")</code></pre>

<div class="box warn"><span class="box-title">Le piege de l'arrondi</span>
<p>Ici on cherche le <em>dernier vrai</em> et non le <em>premier vrai</em> : la mise a jour est
<code>g = m</code> (et non <code>m+1</code>). Avec <code>m = (g+d)//2</code> et \(d = g+1\), on
aurait \(m = g\) puis \(g = m = g\) : <strong>boucle infinie</strong>. L'arrondi superieur
<code>(g+d+1)//2</code> corrige ce cas.</p>
<p>Regle : arrondi <em>inferieur</em> quand on ecrit <code>g = m+1</code> ; arrondi
<em>superieur</em> quand on ecrit <code>g = m</code>.</p></div>

<p><strong>4.</strong> <code>int(n ** 0.5)</code> passe par un flottant sur 53 bits de mantisse.
Pour \(n\) grand, l'arrondi peut donner un resultat faux :</p>
<pre><code class="language-python">n = 10**18
print(int(n ** 0.5))            # 1000000000
n = (10**9 + 1)**2 - 1
print(int(n ** 0.5))            # 1000000001  : FAUX, la vraie reponse est 1000000000
print(racine_entiere(n))        # 1000000000  : correct

import math
print(math.isqrt(n))            # 1000000000  : la fonction exacte de la bibliotheque</code></pre>
<p>La dichotomie ne manipule que des entiers : elle est <strong>exacte quelle que soit la
taille</strong> de \(n\). C'est la raison d'etre de <code>math.isqrt</code>, ajoutee a Python
3.8.</p>
'''

E5 = r'''
<p>Une liste triee a ete <strong>tournee</strong> d'un nombre inconnu de crans :
<code>[7, 9, 12, 1, 3, 5]</code> provient de <code>[1, 3, 5, 7, 9, 12]</code>.</p>
<ol>
<li>Ecrire <code>indice_rotation(t)</code> trouvant l'indice du minimum en
\(\Theta(\log n)\).</li>
<li>En deduire <code>recherche_tournee(t, v)</code> en \(\Theta(\log n)\).</li>
<li>Justifier que la dichotomie s'applique malgre l'absence de tri global.</li>
<li>Que se passe-t-il en presence de doublons ?</li>
</ol>
'''

C5 = r'''
<pre><code class="language-python">import random

def indice_rotation(t):
    """Indice du minimum d'une liste triee puis tournee (sans doublon). Theta(log n)."""
    g, d = 0, len(t) - 1
    while g &lt; d:
        m = (g + d) // 2
        if t[m] &gt; t[d]:
            g = m + 1          # le minimum est strictement a droite de m
        else:
            d = m              # m peut etre le minimum
    return g

def recherche_tournee(t, v):
    """Indice de v dans une liste triee tournee, ou -1. Theta(log n), un seul parcours."""
    g, d = 0, len(t) - 1
    while g &lt;= d:
        m = (g + d) // 2
        if t[m] == v:
            return m
        if t[g] &lt;= t[m]:                       # la moitie GAUCHE est triee
            if t[g] &lt;= v &lt; t[m]:
                d = m - 1
            else:
                g = m + 1
        else:                                  # la moitie DROITE est triee
            if t[m] &lt; v &lt;= t[d]:
                g = m + 1
            else:
                d = m - 1
    return -1

for _ in range(1000):
    n = random.randint(1, 20)
    base = sorted(random.sample(range(100), n))
    k = random.randrange(n)
    t = base[k:] + base[:k]
    assert t[indice_rotation(t)] == base[0]
    for v in range(100):
        i = recherche_tournee(t, v)
        assert (i == -1) if v not in t else (t[i] == v)
print("recherche dans une liste tournee validee")</code></pre>

<p><strong>3. Justification.</strong> Bien que la liste ne soit pas globalement triee, elle est la
concatenation de <strong>deux</strong> parties triees. En comparant \(t[g]\) et \(t[m]\), on
determine laquelle des deux moities \([g,m]\) et \([m,d]\) est entierement triee :</p>
<ul>
<li>si \(t[g] \le t[m]\), la moitie gauche ne contient pas le point de rupture, donc elle est
triee ; on peut y decider par un simple encadrement si \(v\) s'y trouve ;</li>
<li>sinon, c'est la moitie droite qui est triee.</li>
</ul>
<p>Dans les deux cas on elimine une moitie : l'invariant « si \(v\) est present, il est dans
\(t[g..d]\) » est preserve, et le variant \(d-g+1\) decroit strictement. La complexite reste
\(\Theta(\log n)\).</p>

<p><strong>4. Avec des doublons</strong>, la methode echoue : sur
<code>[2, 2, 2, 1, 2]</code> et <code>[2, 1, 2, 2, 2]</code>, on a \(t[g] = t[m] = t[d] = 2\) dans
les deux cas, sans pouvoir decider quelle moitie est triee. On est alors reduit a decrementer
\(d\) d'un cran, ce qui donne \(\Theta(n)\) dans le pire cas (liste constante sauf un
element). C'est une borne inferieure : aucun algorithme ne peut faire mieux, puisqu'il faut
potentiellement examiner tous les elements egaux.</p>
'''

E6 = r'''
<p>Dichotomie sur les reels.</p>
<ol>
<li>Ecrire <code>zero(f, a, b, eps)</code> par dichotomie. Quelle hypothese sur \(f\) ?</li>
<li>Combien d'iterations pour une precision \(\varepsilon\) ?</li>
<li>Appliquer a \(\cos x = x\), a \(x^3 - 2 = 0\), a \(\ln x = 1\).</li>
<li>Que se passe-t-il si \(f(a)\) et \(f(b)\) ont le meme signe ? Si \(f\) est discontinue ?</li>
</ol>
'''

C6 = r'''
<pre><code class="language-python">from math import cos, log, sqrt, ceil, log2

def zero(f, a, b, eps=1e-12):
    """Zero de f dans [a, b]. Precondition : f continue et f(a)*f(b) &lt; 0."""
    fa, fb = f(a), f(b)
    if fa == 0:
        return a
    if fb == 0:
        return b
    if fa * fb &gt; 0:
        raise ValueError("f(a) et f(b) doivent etre de signes opposes")
    n = 0
    while b - a &gt; eps:
        m = (a + b) / 2
        fm = f(m)
        if fm == 0:
            return m
        if fa * fm &lt; 0:
            b = m
        else:
            a, fa = m, fm
        n += 1
    return (a + b) / 2

r1 = zero(lambda x: cos(x) - x, 0, 1)
r2 = zero(lambda x: x**3 - 2, 0, 2)
r3 = zero(lambda x: log(x) - 1, 1, 4)
print(r1, r2, r3)
assert abs(cos(r1) - r1) &lt; 1e-10
assert abs(r2 - 2**(1/3)) &lt; 1e-10
assert abs(r3 - 2.718281828459045) &lt; 1e-10</code></pre>

<p><strong>1.</strong> Hypotheses : \(f\) <strong>continue</strong> sur \([a,b]\) et
\(f(a)f(b) &lt; 0\). Le theoreme des valeurs intermediaires garantit alors l'existence d'un zero
dans \(]a,b[\), et l'invariant « \(f(a)f(b) &lt; 0\), donc \([a,b]\) contient un zero » est
preserve a chaque etape.</p>

<p><strong>2.</strong> La longueur de l'intervalle est divisee par 2 a chaque tour :
\(b_n - a_n = \frac{b_0-a_0}{2^n}\). Pour atteindre \(\varepsilon\), il faut
\[ n \ge \log_2\!\left(\frac{b_0-a_0}{\varepsilon}\right). \]
Pour \(b_0-a_0 = 1\) et \(\varepsilon = 10^{-12}\) : \(n \ge 40\). La convergence est
<strong>lineaire</strong> : chaque iteration gagne exactement un bit de precision, soit environ
0,3 decimale.</p>
<pre><code class="language-python">for eps in (1e-3, 1e-6, 1e-12):
    print(eps, ceil(log2(1/eps)))     # 10, 20, 40 iterations</code></pre>

<p><strong>4.</strong> Si \(f(a)\) et \(f(b)\) sont de meme signe, on leve une exception : il peut
y avoir zero, deux, ou un nombre pair de racines, et la dichotomie ne saurait laquelle
poursuivre. Sur \(f(x) = x^2 - 1\) et \([-2, 2]\), \(f(-2) = f(2) = 3 &gt; 0\) alors qu'il y a
deux racines.</p>
<p>Si \(f\) est <strong>discontinue</strong>, la methode converge toujours, mais vers un point de
discontinuite avec changement de signe, et non vers un zero. Par exemple \(f(x) = 1/x\) sur
\([-1, 1]\) verifie \(f(-1)f(1) &lt; 0\) : la dichotomie converge vers 0, ou \(f\) n'est meme pas
definie. La continuite est donc essentielle, et il faut toujours verifier a posteriori que
\(|f(r)|\) est effectivement petit.</p>
<div class="box tip"><span class="box-title">Robustesse</span>
<p>La dichotomie est <strong>lente mais infaillible</strong> : elle converge toujours sous ses
hypotheses. La methode de Newton (chapitre 21) converge quadratiquement, mais peut diverger. Les
solveurs professionnels combinent les deux (methode de Brent).</p></div>
'''

E7 = r'''
<p><strong>Dichotomie sur le resultat.</strong> On dispose de \(n\) barres de bois de longueurs
entieres \(\ell_i\). On veut en decouper \(k\) morceaux de meme longueur entiere \(L\), la plus
grande possible.</p>
<ol>
<li>Ecrire <code>morceaux(longueurs, L)</code> : nombre de morceaux de longueur \(L\)
obtenables.</li>
<li>Montrer que cette fonction est decroissante en \(L\).</li>
<li>En deduire <code>longueur_max(longueurs, k)</code> par dichotomie.</li>
<li>Complexite ?</li>
</ol>
'''

C7 = r'''
<pre><code class="language-python">def morceaux(longueurs, L):
    """Nombre de morceaux de longueur L decoupables. Theta(n)."""
    if L &lt;= 0:
        return float("inf")
    return sum(l // L for l in longueurs)

def longueur_max(longueurs, k):
    """Plus grande longueur L telle qu'on obtienne au moins k morceaux. 0 si impossible."""
    g, d = 1, max(longueurs)
    reponse = 0
    while g &lt;= d:
        m = (g + d) // 2
        if morceaux(longueurs, m) &gt;= k:
            reponse = m              # m convient, essayons plus grand
            g = m + 1
        else:
            d = m - 1                # m est trop grand
    return reponse

barres = [802, 743, 457, 539]
assert longueur_max(barres, 11) == 200
assert morceaux(barres, 200) == 4 + 3 + 2 + 2      # 11 morceaux
assert morceaux(barres, 201) == 10                 # un de moins : 200 est optimal

import random
def naif(longueurs, k):
    for L in range(max(longueurs), 0, -1):
        if morceaux(longueurs, L) &gt;= k:
            return L
    return 0
for _ in range(200):
    b = [random.randint(1, 200) for _ in range(random.randint(1, 8))]
    k = random.randint(1, 20)
    assert longueur_max(b, k) == naif(b, k)
print("dichotomie sur le resultat validee")</code></pre>

<p><strong>2. Decroissance.</strong> Pour \(L \le L'\) et tout \(i\), on a
\(\lfloor \ell_i/L' \rfloor \le \lfloor \ell_i/L \rfloor\) (la fonction \(x \mapsto
\lfloor \ell/x\rfloor\) est decroissante sur \(\mathbb{N}^*\)). En sommant,
\(\texttt{morceaux}(\ell, L') \le \texttt{morceaux}(\ell, L)\).</p>
<p>Par consequent le predicat « \(\texttt{morceaux}(\ell, L) \ge k\) » est <strong>vrai puis
faux</strong> quand \(L\) croit : il est monotone, donc dichotomisable. On cherche le
<em>dernier vrai</em>, d'ou la memorisation dans <code>reponse</code>.</p>

<p><strong>4. Complexite.</strong> \(\Theta(\log(\max \ell_i))\) iterations, chacune coutant
\(\Theta(n)\) : total \(\Theta(n\log(\max \ell_i))\). Ici \(4 \times 10 = 40\) operations, contre
\(802 \times 4 = 3208\) pour la recherche lineaire descendante. Sur des longueurs de l'ordre de
\(10^9\), le gain est decisif : 30 iterations au lieu d'un milliard.</p>
<div class="box tip"><span class="box-title">Le schema general</span>
<p>« Dichotomie sur le resultat » s'applique des que : (i) l'ensemble des reponses candidates est
un intervalle d'entiers, (ii) on sait <em>verifier</em> une candidate en temps raisonnable, et
(iii) la verification est monotone. On transforme ainsi un probleme d'optimisation en une suite
de problemes de decision, bien plus simples.</p></div>
'''

E8 = r'''
<p><em>Type concours.</em> On cherche la mediane de l'union de deux listes triees \(A\) et \(B\),
de longueurs \(m\) et \(n\).</p>
<ol>
<li>Solution par fusion : complexite ?</li>
<li>Proposer un algorithme en \(\Theta(\log(\min(m,n)))\) par dichotomie sur la coupure.</li>
<li>Enoncer et prouver l'invariant.</li>
<li>Verifier exhaustivement sur de petites listes.</li>
</ol>
'''

C8 = r'''
<p><strong>1.</strong> Fusionner les deux listes jusqu'a la position mediane :
\(\Theta(m+n)\) en temps, \(\Theta(1)\) en memoire si l'on ne stocke pas la fusion. Correct, mais
on peut faire bien mieux.</p>

<p><strong>2. Idee.</strong> Une <em>coupure</em> partage l'union en une partie gauche et une
partie droite de tailles fixees. Si l'on prend \(i\) elements de \(A\) et \(j = k - i\) elements
de \(B\) (avec \(k = \lceil (m+n)/2 \rceil\)), la coupure est <strong>valide</strong> lorsque</p>
<p>\[ A[i-1] \le B[j] \quad\text{et}\quad B[j-1] \le A[i], \]
avec les conventions \(A[-1] = -\infty\) et \(A[m] = +\infty\). La mediane se lit alors aux
frontieres. Il reste a trouver le bon \(i\) : par dichotomie, car la condition est monotone en
\(i\).</p>

<pre><code class="language-python">import random
from math import inf

def mediane_deux_listes(A, B):
    """Mediane de l'union de deux listes triees. Theta(log(min(m, n)))."""
    if len(A) &gt; len(B):
        A, B = B, A                      # on dichotomise sur la PLUS COURTE
    m, n = len(A), len(B)
    if m + n == 0:
        raise ValueError("listes vides")
    k = (m + n + 1) // 2                 # taille de la partie gauche
    g, d = 0, m
    while g &lt;= d:
        i = (g + d) // 2                 # elements pris dans A
        j = k - i                        # elements pris dans B
        Ag = A[i-1] if i &gt; 0 else -inf
        Ad = A[i]   if i &lt; m else  inf
        Bg = B[j-1] if j &gt; 0 else -inf
        Bd = B[j]   if j &lt; n else  inf
        if Ag &lt;= Bd and Bg &lt;= Ad:        # coupure valide
            maxg = max(Ag, Bg)
            if (m + n) % 2 == 1:
                return float(maxg)
            return (maxg + min(Ad, Bd)) / 2
        if Ag &gt; Bd:
            d = i - 1                    # on a pris trop d'elements dans A
        else:
            g = i + 1                    # pas assez

    raise RuntimeError("les listes ne sont pas triees")

# 4. verification exhaustive
def mediane_naive(t):
    u = sorted(t); n = len(u)
    return float(u[n//2]) if n % 2 else (u[n//2 - 1] + u[n//2]) / 2

for _ in range(3000):
    A = sorted(random.choices(range(20), k=random.randint(0, 7)))
    B = sorted(random.choices(range(20), k=random.randint(0, 7)))
    if A or B:
        assert mediane_deux_listes(A, B) == mediane_naive(A + B)
print("mediane de deux listes triees validee")</code></pre>

<p><strong>3. Invariant et correction.</strong> L'invariant est : <em>s'il existe une coupure
valide, alors elle correspond a un \(i \in [g, d]\)</em>.</p>
<ul>
<li><em>Initialisation</em> : \([g,d] = [0,m]\) contient toutes les valeurs possibles de \(i\).</li>
<li><em>Conservation</em> : supposons \(A[i-1] &gt; B[j]\). Pour tout \(i' \ge i\), on a
\(A[i'-1] \ge A[i-1] &gt; B[j] \ge B[k-i'-1+1]\)... plus simplement : augmenter \(i\) augmente
\(A[i-1]\) (croissance de \(A\)) et diminue \(j\), donc diminue \(B[j]\). La condition
\(A[i-1] \le B[j]\) ne peut donc que s'aggraver : aucun \(i' \ge i\) ne convient, et
<code>d = i - 1</code> preserve l'invariant. Le cas symetrique est analogue.</li>
<li><em>Terminaison</em> : le variant \(d-g+1\) decroit strictement.</li>
<li><em>Conclusion</em> : une coupure valide existe toujours (la coupure « vraie », celle du tri
fusionne, en est une), donc la boucle sort par le <code>return</code>. La mediane vaut
\(\max(A[i-1], B[j-1])\) si le total est impair — c'est le plus grand element de la moitie
gauche, qui contient \(\lceil (m+n)/2\rceil\) elements — et la moyenne avec
\(\min(A[i], B[j])\) sinon.</li>
</ul>

<p><strong>Complexite.</strong> La dichotomie porte sur \(i \in [0, m]\) avec
\(m = \min(|A|,|B|)\), et chaque tour coute \(\Theta(1)\) : total
\(\Theta(\log(\min(m,n)))\). Pour deux listes d'un milliard d'elements, c'est 30 operations
contre \(2\cdot10^9\) pour la fusion.</p>
<div class="box tip"><span class="box-title">Generalisation</span>
<p>Le meme schema donne le \(k\)-ieme element de l'union en \(\Theta(\log(\min(m,n)))\), et
s'etend a \(p\) listes triees en \(\Theta(p\log(\max))\). C'est un classique des entretiens
techniques et des sujets de concours.</p></div>
'''

EXOS = [
    {"titre": "Derouler la dichotomie", "diff": 1, "enonce": E1, "corrige": C1},
    {"titre": "Implementer et valider la dichotomie", "diff": 2, "enonce": E2, "corrige": C2},
    {"titre": "Premiere et derniere occurrence", "diff": 2, "enonce": E3, "corrige": C3},
    {"titre": "Racines entieres exactes", "diff": 3, "enonce": E4, "corrige": C4},
    {"titre": "Recherche dans une liste triee tournee", "diff": 4, "enonce": E5, "corrige": C5},
    {"titre": "Dichotomie sur les reels", "diff": 3, "enonce": E6, "corrige": C6},
    {"titre": "Dichotomie sur le resultat", "diff": 3, "enonce": E7, "corrige": C7},
    {"titre": "Mediane de deux listes triees", "diff": 4, "enonce": E8, "corrige": C8},
]
