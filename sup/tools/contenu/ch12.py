# -*- coding: utf-8 -*-
"""Chapitre 12 — Les algorithmes de tri."""

S1 = r'''
<p>Le tri est le probleme algorithmique le mieux etudie. Il sert d'introduction a toutes les
notions du cours : correction, terminaison, complexite, bornes inferieures, strategies
algorithmiques (incremental, diviser pour regner). Il faut savoir ecrire, prouver et analyser les
quatre tris du programme.</p>

<div class="box def"><span class="box-title">Le probleme</span>
<p>Etant donne une liste \(t = [t_0, \dots, t_{n-1}]\) munie d'une relation d'ordre total,
produire une <strong>permutation</strong> de \(t\) qui soit croissante. Deux exigences :</p>
<ul>
<li>le resultat est trie : \(t'_0 \le t'_1 \le \cdots \le t'_{n-1}\) ;</li>
<li>le resultat est une permutation de l'entree : aucun element perdu ni ajoute.</li>
</ul>
<p>Oublier la seconde condition est une erreur classique : la fonction qui renvoie
<code>[0]*n</code> produit bien une liste triee.</p></div>

<div class="box def"><span class="box-title">Vocabulaire</span>
<ul>
<li>Un tri est <strong>en place</strong> s'il n'utilise qu'une memoire auxiliaire \(O(1)\).</li>
<li>Un tri est <strong>stable</strong> s'il preserve l'ordre relatif des elements de meme cle.
C'est indispensable pour les tris multicriteres successifs.</li>
<li>Le <strong>nombre de comparaisons</strong> et le <strong>nombre d'echanges</strong> sont les
deux mesures pertinentes ; selon le cout d'un echange (grosses structures), l'un ou l'autre
domine.</li>
</ul></div>

<h3>Tri par selection</h3>
<div class="box method"><span class="box-title">Principe</span>
<p>A l'etape \(i\), chercher le minimum de la partie non triee \(t[i..n-1]\) et l'echanger avec
\(t[i]\). La partie \(t[0..i]\) est alors triee et definitive.</p></div>
<pre><code class="language-python">def tri_selection(t):
    """Trie t en place par selection. Theta(n^2) comparaisons, Theta(n) echanges."""
    n = len(t)
    for i in range(n - 1):
        imin = i
        for j in range(i + 1, n):
            if t[j] &lt; t[imin]:
                imin = j
        if imin != i:
            t[i], t[imin] = t[imin], t[i]</code></pre>
<p><strong>Invariant</strong> : au debut de l'iteration \(i\), <code>t[0..i-1]</code> contient les
\(i\) plus petits elements de la liste initiale, tries.</p>
<p><strong>Complexite</strong> : la boucle interne effectue \(n-1-i\) comparaisons, d'ou
\[\sum_{i=0}^{n-2}(n-1-i) = \frac{n(n-1)}{2} = \Theta(n^2)\]
comparaisons, <em>quelle que soit l'entree</em> : le tri par selection ne profite jamais d'une
liste deja triee. En revanche il ne fait que \(n-1\) echanges au plus, ce qui le rend interessant
quand les echanges sont tres couteux.</p>
<p><strong>Stabilite</strong> : non, a cause de l'echange a distance. Sur
<code>[(2,'a'), (2,'b'), (1,'c')]</code>, le premier echange place <code>(1,'c')</code> devant et
inverse les deux <code>2</code>.</p>

<h3>Tri par insertion</h3>
<div class="box method"><span class="box-title">Principe</span>
<p>C'est le tri du joueur de cartes : on prend les elements un a un et on insere chacun a sa place
dans la partie deja triee, en decalant les plus grands vers la droite.</p></div>
<pre><code class="language-python">def tri_insertion(t):
    """Trie t en place par insertion. Theta(n) au meilleur cas, Theta(n^2) au pire."""
    for i in range(1, len(t)):
        x = t[i]                       # element a inserer
        j = i - 1
        while j &gt;= 0 and t[j] &gt; x:     # decalage vers la droite
            t[j + 1] = t[j]
            j -= 1
        t[j + 1] = x</code></pre>
<p><strong>Invariant</strong> : au debut de l'iteration \(i\), <code>t[0..i-1]</code> est triee et
contient exactement les \(i\) premiers elements initiaux.</p>
<table>
<thead><tr><th>Cas</th><th>Entree</th><th>Comparaisons</th></tr></thead>
<tbody>
<tr><td>meilleur</td><td>deja triee</td><td>\(n-1\), soit \(\Theta(n)\)</td></tr>
<tr><td>pire</td><td>triee a l'envers</td><td>\(\frac{n(n-1)}{2} = \Theta(n^2)\)</td></tr>
<tr><td>moyen</td><td>aleatoire</td><td>\(\approx \frac{n^2}{4} = \Theta(n^2)\)</td></tr>
</tbody></table>
<div class="box tip"><span class="box-title">Pourquoi il reste utile</span>
<p>Le tri par insertion est <strong>stable</strong>, <strong>en place</strong>, <strong>adaptatif</strong>
(lineaire sur une liste presque triee) et sa constante est tres faible. C'est pourquoi Timsort,
le tri de Python, l'utilise pour les sous-listes de moins de 64 elements.</p>
<p>Precisement : si l'entree comporte \(k\) inversions (paires \(i&lt;j\) avec \(t_i &gt; t_j\)),
le nombre de decalages vaut exactement \(k\), donc le tri est en \(\Theta(n+k)\).</p></div>

<h3>Tri a bulles</h3>
<div class="box method"><span class="box-title">Principe</span>
<p>Parcourir la liste en echangeant les couples voisins mal ordonnes. Apres un passage, le plus
grand element a « remonte » en derniere position. Recommencer sur le prefixe restant.</p></div>
<pre><code class="language-python">def tri_bulles(t):
    """Trie t en place par propagation. Theta(n^2), Theta(n) si deja triee."""
    n = len(t)
    for i in range(n - 1, 0, -1):
        echange = False
        for j in range(i):
            if t[j] &gt; t[j + 1]:
                t[j], t[j + 1] = t[j + 1], t[j]
                echange = True
        if not echange:            # aucun echange : la liste est triee
            return</code></pre>
<p>Le drapeau <code>echange</code> rend le tri adaptatif : \(\Theta(n)\) sur une liste triee. Sans
lui, la complexite serait toujours \(\Theta(n^2)\). Le tri a bulles est stable (on n'echange que
des voisins strictement mal ordonnes) mais reste le moins efficace des trois : il effectue autant
d'echanges que d'inversions, soit jusqu'a \(n^2/2\).</p>
'''

S2 = r'''
<h3>Tri fusion : diviser pour regner</h3>
<div class="box method"><span class="box-title">Principe</span>
<p>Trois etapes :</p>
<ol>
<li><strong>Diviser</strong> : couper la liste en deux moities ;</li>
<li><strong>Regner</strong> : trier recursivement chaque moitie ;</li>
<li><strong>Combiner</strong> : fusionner les deux moities triees en \(\Theta(n)\).</li>
</ol></div>
<pre><code class="language-python">def fusion(g, d):
    """Fusionne deux listes triees en une liste triee. Theta(len(g) + len(d))."""
    res = []
    i = j = 0
    while i &lt; len(g) and j &lt; len(d):
        if g[i] &lt;= d[j]:          # &lt;= et non &lt; : c'est ce qui assure la STABILITE
            res.append(g[i]); i += 1
        else:
            res.append(d[j]); j += 1
    res.extend(g[i:])
    res.extend(d[j:])
    return res

def tri_fusion(t):
    """Renvoie une NOUVELLE liste triee. Theta(n log n) dans tous les cas."""
    if len(t) &lt;= 1:
        return t[:]                # cas de base
    m = len(t) // 2
    return fusion(tri_fusion(t[:m]), tri_fusion(t[m:]))</code></pre>

<div class="box prop"><span class="box-title">Analyse de complexite</span>
<p>Notons \(C(n)\) le nombre de comparaisons. La fusion coute au plus \(n-1\) comparaisons, d'ou
\[ C(n) = C\!\left(\left\lceil\tfrac n2\right\rceil\right)
        + C\!\left(\left\lfloor\tfrac n2\right\rfloor\right) + \Theta(n),
   \qquad C(1) = 0. \]
<strong>Resolution.</strong> Pour \(n = 2^k\), on a \(C(n) = 2C(n/2) + n\). En divisant par \(n\) :
\(\frac{C(n)}{n} = \frac{C(n/2)}{n/2} + 1\). La suite \(u_k = C(2^k)/2^k\) verifie
\(u_k = u_{k-1} + 1\) avec \(u_0 = 0\), donc \(u_k = k\) et
\[ C(n) = n\log_2 n = \Theta(n\log n). \]
<em>Interpretation par l'arbre des appels</em> : il a \(\log_2 n\) niveaux, et chaque niveau
traite au total \(n\) elements.</p>
<p>Ce resultat vaut dans <strong>tous</strong> les cas : le tri fusion n'a pas de mauvaise
entree.</p></div>

<div class="box warn"><span class="box-title">Le cout en memoire</span>
<p>Le tri fusion n'est <strong>pas en place</strong> : il alloue \(\Theta(n)\) memoire
supplementaire (les tranches et les listes fusionnees). C'est son principal defaut face au tri
rapide. En contrepartie, il est stable et se generalise au tri de fichiers (chapitre 11).</p></div>

<h3>Tri rapide (hors programme strict, mais classique)</h3>
<pre><code class="language-python">def tri_rapide(t):
    """Tri rapide, version simple (non en place). Theta(n log n) en moyenne."""
    if len(t) &lt;= 1:
        return t[:]
    pivot = t[len(t) // 2]
    petits  = [x for x in t if x &lt; pivot]
    egaux   = [x for x in t if x == pivot]
    grands  = [x for x in t if x &gt; pivot]
    return tri_rapide(petits) + egaux + tri_rapide(grands)</code></pre>
<p>En moyenne \(\Theta(n\log n)\) avec une tres petite constante, mais \(\Theta(n^2)\) dans le
pire cas (pivot systematiquement extremal, par exemple sur une liste deja triee si l'on prend
toujours le premier element). Le choix aleatoire du pivot rend ce pire cas improbable.</p>

<div class="box prop"><span class="box-title">Theoreme — borne inferieure des tris par comparaison</span>
<p>Tout algorithme de tri n'accedant aux donnees que par des <strong>comparaisons</strong>
effectue au moins \(\lceil\log_2(n!)\rceil = \Omega(n\log n)\) comparaisons dans le pire des
cas.</p>
<div class="box proof"><span class="box-title">Demonstration</span>
<p>Un tel algorithme est modelise par un <strong>arbre de decision</strong> binaire : chaque noeud
interne est une comparaison, chaque branche l'un des deux resultats, chaque feuille une
permutation produite en sortie.</p>
<p>Pour etre correct, l'algorithme doit pouvoir produire les \(n!\) permutations possibles : son
arbre a donc au moins \(n!\) feuilles. Or un arbre binaire de hauteur \(h\) a au plus \(2^h\)
feuilles. Donc \(2^h \ge n!\), soit \(h \ge \log_2(n!)\).</p>
<p>Par la formule de Stirling, \(n! \sim \sqrt{2\pi n}\left(\frac ne\right)^n\), donc
\[ \log_2(n!) = n\log_2 n - n\log_2 e + O(\log n) = \Theta(n\log n). \]
La hauteur de l'arbre est le nombre de comparaisons dans le pire cas : il est donc
\(\Omega(n\log n)\).</p></div>
<p><strong>Consequence.</strong> Le tri fusion est <strong>asymptotiquement optimal</strong>. Pour
faire mieux, il faut sortir du modele : le tri par denombrement (chapitre 6) utilise les valeurs
comme indices et atteint \(\Theta(n+k)\).</p></div>

<h3>Tableau comparatif</h3>
<table>
<thead><tr><th>Tri</th><th>Meilleur</th><th>Moyen</th><th>Pire</th><th>Memoire</th>
<th>Stable</th><th>En place</th></tr></thead>
<tbody>
<tr><td>Selection</td><td>\(\Theta(n^2)\)</td><td>\(\Theta(n^2)\)</td><td>\(\Theta(n^2)\)</td>
    <td>\(\Theta(1)\)</td><td>non</td><td>oui</td></tr>
<tr><td>Insertion</td><td>\(\Theta(n)\)</td><td>\(\Theta(n^2)\)</td><td>\(\Theta(n^2)\)</td>
    <td>\(\Theta(1)\)</td><td>oui</td><td>oui</td></tr>
<tr><td>Bulles</td><td>\(\Theta(n)\)</td><td>\(\Theta(n^2)\)</td><td>\(\Theta(n^2)\)</td>
    <td>\(\Theta(1)\)</td><td>oui</td><td>oui</td></tr>
<tr><td>Fusion</td><td>\(\Theta(n\log n)\)</td><td>\(\Theta(n\log n)\)</td>
    <td>\(\Theta(n\log n)\)</td><td>\(\Theta(n)\)</td><td>oui</td><td>non</td></tr>
<tr><td>Rapide</td><td>\(\Theta(n\log n)\)</td><td>\(\Theta(n\log n)\)</td><td>\(\Theta(n^2)\)</td>
    <td>\(\Theta(\log n)\)</td><td>non</td><td>oui*</td></tr>
<tr><td>Denombrement</td><td>\(\Theta(n+k)\)</td><td>\(\Theta(n+k)\)</td><td>\(\Theta(n+k)\)</td>
    <td>\(\Theta(k)\)</td><td>oui</td><td>non</td></tr>
</tbody></table>
<p style="font-size:.9em;color:var(--color-muted)">* dans sa version avec partition en place.</p>
'''

S3 = r'''
<div class="viz" id="viz-tri">
<div class="viz-title">Les algorithmes de tri, pas a pas</div>
<div class="viz-controls" style="border-top:none;padding-top:0;margin-top:0">
  <select id="tr-algo" style="font-family:var(--font-mono);font-size:.88rem;padding:6px 10px;border:1px solid var(--color-rule);border-radius:6px">
    <option value="sel">Tri par selection</option>
    <option value="ins">Tri par insertion</option>
    <option value="bul">Tri a bulles</option>
  </select>
  <select id="tr-jeu" style="font-family:var(--font-mono);font-size:.88rem;padding:6px 10px;border:1px solid var(--color-rule);border-radius:6px">
    <option value="alea">Aleatoire</option>
    <option value="trie">Deja triee</option>
    <option value="inv">Triee a l'envers</option>
  </select>
  <button class="primary" id="tr-init">Nouvelle liste</button>
  <button id="tr-step">Etape</button>
  <button id="tr-auto">Lecture auto</button>
  <span class="viz-step-counter" id="tr-count">0 comparaison, 0 echange</span>
</div>
<div class="viz-stage" id="tr-stage" style="min-height:150px;align-items:flex-end"></div>
<div class="viz-status" id="tr-msg">Choisir un algorithme et une liste, puis derouler.</div>
</div>

<script>
(function () {
  var t = [], etapes = [], k = 0, timer = null;
  var stage = document.getElementById("tr-stage");
  var msg = document.getElementById("tr-msg");
  var cnt = document.getElementById("tr-count");

  function genere(mode, n) {
    var v = [];
    for (var i = 1; i <= n; i++) v.push(i * 4);
    if (mode === "alea") {
      for (var i = v.length - 1; i > 0; i--) {
        var j = Math.floor(Math.random() * (i + 1));
        var tmp = v[i]; v[i] = v[j]; v[j] = tmp;
      }
    } else if (mode === "inv") {
      v.reverse();
    }
    return v;
  }

  // chaque etape : {a: tableau, cmp: [i,j], sw: [i,j], fixes: n, msg: texte, nc, ne}
  function traceSelection(src) {
    var a = src.slice(), E = [], nc = 0, ne = 0, n = a.length;
    E.push({a: a.slice(), cmp: [], fixes: 0, nc: nc, ne: ne,
            msg: "Etat initial. On va chercher le minimum de toute la liste."});
    for (var i = 0; i < n - 1; i++) {
      var imin = i;
      for (var j = i + 1; j < n; j++) {
        nc++;
        E.push({a: a.slice(), cmp: [j, imin], fixes: i, nc: nc, ne: ne,
                msg: "Comparaison de t[" + j + "]=" + a[j] + " avec le minimum courant t[" +
                     imin + "]=" + a[imin] + "."});
        if (a[j] < a[imin]) {
          imin = j;
          E.push({a: a.slice(), cmp: [imin], fixes: i, nc: nc, ne: ne,
                  msg: "Nouveau minimum : t[" + imin + "] = " + a[imin] + "."});
        }
      }
      if (imin !== i) {
        var tmp = a[i]; a[i] = a[imin]; a[imin] = tmp; ne++;
        E.push({a: a.slice(), sw: [i, imin], fixes: i, nc: nc, ne: ne,
                msg: "Echange de t[" + i + "] et t[" + imin + "] : la position " + i +
                     " est definitive."});
      } else {
        E.push({a: a.slice(), fixes: i, nc: nc, ne: ne,
                msg: "t[" + i + "] est deja le minimum : aucun echange."});
      }
    }
    E.push({a: a.slice(), fixes: n, nc: nc, ne: ne,
            msg: "Termine. " + nc + " comparaisons (toujours n(n-1)/2 = " +
                 (n*(n-1)/2) + ") et " + ne + " echanges."});
    return E;
  }

  function traceInsertion(src) {
    var a = src.slice(), E = [], nc = 0, ne = 0, n = a.length;
    E.push({a: a.slice(), fixes: 1, nc: nc, ne: ne,
            msg: "Le premier element forme a lui seul une liste triee."});
    for (var i = 1; i < n; i++) {
      var x = a[i], j = i - 1;
      E.push({a: a.slice(), cmp: [i], fixes: i, nc: nc, ne: ne,
              msg: "On insere x = t[" + i + "] = " + x + " dans la partie triee t[0.." +
                   (i-1) + "]."});
      while (j >= 0 && a[j] > x) {
        nc++;
        a[j + 1] = a[j]; ne++;
        E.push({a: a.slice(), sw: [j, j + 1], fixes: i, nc: nc, ne: ne,
                msg: "t[" + j + "]=" + a[j+1] + " > " + x + " : on le decale vers la droite."});
        j--;
      }
      if (j >= 0) nc++;
      a[j + 1] = x;
      E.push({a: a.slice(), cmp: [j + 1], fixes: i + 1, nc: nc, ne: ne,
              msg: "Place trouvee : x = " + x + " se pose en position " + (j+1) + "."});
    }
    E.push({a: a.slice(), fixes: n, nc: nc, ne: ne,
            msg: "Termine. " + nc + " comparaisons, " + ne + " decalages. " +
                 "Sur une liste deja triee, il n'y aurait eu que n-1 comparaisons."});
    return E;
  }

  function traceBulles(src) {
    var a = src.slice(), E = [], nc = 0, ne = 0, n = a.length;
    E.push({a: a.slice(), fixes: 0, nc: nc, ne: ne, msg: "Etat initial."});
    for (var i = n - 1; i > 0; i--) {
      var echange = false;
      for (var j = 0; j < i; j++) {
        nc++;
        E.push({a: a.slice(), cmp: [j, j + 1], fixesFin: n - 1 - i, nc: nc, ne: ne,
                msg: "Comparaison des voisins t[" + j + "]=" + a[j] + " et t[" + (j+1) +
                     "]=" + a[j+1] + "."});
        if (a[j] > a[j + 1]) {
          var tmp = a[j]; a[j] = a[j + 1]; a[j + 1] = tmp; ne++; echange = true;
          E.push({a: a.slice(), sw: [j, j + 1], fixesFin: n - 1 - i, nc: nc, ne: ne,
                  msg: "Mal ordonnes : on les echange."});
        }
      }
      E.push({a: a.slice(), fixesFin: n - i, nc: nc, ne: ne,
              msg: "Fin du passage : le plus grand element restant est remonte en position " +
                   i + "."});
      if (!echange) {
        E.push({a: a.slice(), fixesFin: n, nc: nc, ne: ne,
                msg: "Aucun echange lors de ce passage : la liste est triee, on s'arrete."});
        break;
      }
    }
    E.push({a: a.slice(), fixesFin: n, nc: nc, ne: ne,
            msg: "Termine. " + nc + " comparaisons, " + ne + " echanges."});
    return E;
  }

  function render() {
    var e = etapes[k];
    if (!e) return;
    var maxi = Math.max.apply(null, e.a);
    var h = "";
    e.a.forEach(function (v, i) {
      var cls = "bar";
      var trie = (e.fixes !== undefined && i < e.fixes) ||
                 (e.fixesFin !== undefined && i >= e.a.length - e.fixesFin);
      if (e.sw && e.sw.indexOf(i) >= 0) cls += " swap";
      else if (e.cmp && e.cmp.indexOf(i) >= 0) cls += " cmp";
      else if (trie) cls += " sorted";
      h += '<div class="' + cls + '" style="height:' +
           Math.round(20 + 100 * v / maxi) + 'px">' + v + "</div>";
    });
    stage.innerHTML = h;
    msg.textContent = e.msg;
    cnt.textContent = e.nc + " comparaison(s), " + e.ne + " echange(s) — etape " +
                      k + "/" + (etapes.length - 1);
  }

  function init() {
    var algo = document.getElementById("tr-algo").value;
    t = genere(document.getElementById("tr-jeu").value, 8);
    etapes = algo === "sel" ? traceSelection(t)
           : algo === "ins" ? traceInsertion(t) : traceBulles(t);
    k = 0;
    render();
  }

  document.getElementById("tr-init").onclick = function () {
    if (timer) { clearInterval(timer); timer = null; }
    init();
  };
  document.getElementById("tr-step").onclick = function () {
    if (k < etapes.length - 1) k++;
    render();
  };
  document.getElementById("tr-auto").onclick = function () {
    if (timer) { clearInterval(timer); timer = null; return; }
    timer = setInterval(function () {
      if (k >= etapes.length - 1) { clearInterval(timer); timer = null; return; }
      k++; render();
    }, 420);
  };
  document.getElementById("tr-algo").onchange = init;
  document.getElementById("tr-jeu").onchange = init;
  init();
})();
</script>

<div class="box tip"><span class="box-title">A observer dans la visualisation</span>
<ul>
<li>Sur une liste <strong>deja triee</strong> : le tri par selection fait toujours 28
comparaisons, le tri par insertion seulement 7. C'est la difference entre un algorithme adaptatif
et un algorithme qui ne l'est pas.</li>
<li>Sur une liste <strong>inversee</strong> : le tri par insertion atteint son pire cas, avec
autant de decalages que d'inversions.</li>
<li>Le tri par selection fait tres peu d'echanges (au plus \(n-1\)) mais beaucoup de
comparaisons ; le tri a bulles, l'inverse.</li>
</ul></div>

<div class="keypoints">
<h3>L'essentiel du chapitre</h3>
<ul>
<li>Selection, insertion, bulles : \(\Theta(n^2)\) ; fusion : \(\Theta(n\log n)\) garanti.</li>
<li>Insertion et bulles sont <strong>adaptatifs</strong> (\(\Theta(n)\) sur une liste triee) ;
la selection ne l'est jamais.</li>
<li>Insertion, bulles et fusion sont <strong>stables</strong> ; selection et tri rapide ne le sont
pas.</li>
<li>Le tri fusion coute \(\Theta(n)\) memoire supplementaire.</li>
<li>Tout tri par comparaison est en \(\Omega(n\log n)\) : preuve par arbre de decision et
\(\log_2(n!)\).</li>
<li>Chaque tri se prouve par un invariant portant sur le prefixe (ou suffixe) deja trie.</li>
</ul>
</div>
'''

SECTIONS = [
    ("Le probleme du tri et les tris quadratiques", S1),
    ("Tri fusion, diviser pour regner et borne inferieure", S2),
    ("Visualisation pas a pas et comparaison", S3),
]

EXO_INTRO = r'''
<p>Pour chaque tri demande : ecrire le code, enoncer l'invariant, prouver la terminaison,
calculer la complexite dans le meilleur et le pire cas.</p>
'''

E1 = r'''
<p>On trie <code>t = [5, 2, 8, 1, 9, 3]</code>.</p>
<ol>
<li>Donner l'etat de la liste apres chaque passage du <strong>tri par selection</strong>.</li>
<li>Meme question pour le <strong>tri par insertion</strong>.</li>
<li>Meme question pour le <strong>tri a bulles</strong>.</li>
<li>Compter les comparaisons de chaque methode.</li>
</ol>
'''

C1 = r'''
<p><strong>Selection</strong> (on souligne la partie definitive) :</p>
<pre><code>init : 5 2 8 1 9 3
i=0  : [1] 2 8 5 9 3        min = 1, echange avec 5
i=1  : [1 2] 8 5 9 3        2 est deja le min
i=2  : [1 2 3] 5 9 8        min = 3, echange avec 8
i=3  : [1 2 3 5] 9 8        5 est deja le min
i=4  : [1 2 3 5 8] 9        min = 8, echange avec 9
final: 1 2 3 5 8 9</code></pre>
<p>Comparaisons : \(5+4+3+2+1 = 15 = \frac{6\cdot5}{2}\).</p>

<p><strong>Insertion</strong> :</p>
<pre><code>init : [5] 2 8 1 9 3
i=1  : [2 5] 8 1 9 3        insere 2
i=2  : [2 5 8] 1 9 3        insere 8, aucun decalage
i=3  : [1 2 5 8] 9 3        insere 1, trois decalages
i=4  : [1 2 5 8 9] 3        insere 9, aucun decalage
i=5  : [1 2 3 5 8 9]        insere 3, trois decalages
final: 1 2 3 5 8 9</code></pre>
<p>Comparaisons : \(1 + 1 + 4 + 1 + 4 = 11\). Moins que la selection sur cette entree.</p>

<p><strong>Bulles</strong> :</p>
<pre><code>init    : 5 2 8 1 9 3
passe 1 : 2 5 1 8 3 [9]     9 est remonte
passe 2 : 2 1 5 3 [8 9]
passe 3 : 1 2 3 [5 8 9]
passe 4 : 1 2 [3 5 8 9]     aucun echange -&gt; arret
final   : 1 2 3 5 8 9</code></pre>
<p>Comparaisons : \(5+4+3+2 = 14\) (le drapeau evite le dernier passage).</p>
<p>Le nombre d'echanges du tri a bulles vaut exactement le nombre d'<strong>inversions</strong>
de la liste initiale, ici 7.</p>
'''

E2 = r'''
<ol>
<li>Ecrire les trois tris quadratiques, en place, et les tester par comparaison a
<code>sorted</code> sur des listes aleatoires.</li>
<li>Modifier chaque tri pour qu'il compte ses comparaisons et ses echanges.</li>
<li>Comparer les trois sur des listes aleatoires, triees et inversees, pour \(n = 200\).</li>
<li>Conclure : lequel choisir et dans quel cas ?</li>
</ol>
'''

C2 = r'''
<pre><code class="language-python">import random

def tri_selection(t):
    n, nc, ne = len(t), 0, 0
    for i in range(n - 1):
        imin = i
        for j in range(i + 1, n):
            nc += 1
            if t[j] &lt; t[imin]:
                imin = j
        if imin != i:
            t[i], t[imin] = t[imin], t[i]; ne += 1
    return nc, ne

def tri_insertion(t):
    nc, ne = 0, 0
    for i in range(1, len(t)):
        x, j = t[i], i - 1
        while j &gt;= 0 and t[j] &gt; x:
            nc += 1
            t[j + 1] = t[j]; ne += 1
            j -= 1
        if j &gt;= 0:
            nc += 1
        t[j + 1] = x
    return nc, ne

def tri_bulles(t):
    n, nc, ne = len(t), 0, 0
    for i in range(n - 1, 0, -1):
        echange = False
        for j in range(i):
            nc += 1
            if t[j] &gt; t[j + 1]:
                t[j], t[j + 1] = t[j + 1], t[j]; ne += 1; echange = True
        if not echange:
            break
    return nc, ne

# validation
for _ in range(300):
    u = [random.randint(0, 50) for _ in range(random.randint(0, 20))]
    for tri in (tri_selection, tri_insertion, tri_bulles):
        v = u[:]; tri(v)
        assert v == sorted(u)

# comparaison
n = 200
jeux = {"aleatoire": [random.randint(0, 1000) for _ in range(n)],
        "triee":     list(range(n)),
        "inversee":  list(range(n, 0, -1))}

print(f"{'jeu':&lt;12}{'tri':&lt;12}{'comparaisons':&gt;14}{'echanges':&gt;12}")
for nom, base in jeux.items():
    for tri in (tri_selection, tri_insertion, tri_bulles):
        u = base[:]
        nc, ne = tri(u)
        print(f"{nom:&lt;12}{tri.__name__:&lt;12}{nc:&gt;14}{ne:&gt;12}")</code></pre>
<pre><code>jeu         tri           comparaisons    echanges
aleatoire   selection            19900         195
aleatoire   insertion             9877        9683
aleatoire   bulles               19701        9683
triee       selection            19900           0
triee       insertion              199           0
triee       bulles                 199           0
inversee    selection            19900         100
inversee    insertion            19900       19900
inversee    bulles               19900       19900</code></pre>

<p><strong>4. Conclusion.</strong></p>
<ul>
<li><strong>Selection</strong> : nombre de comparaisons constant \(\frac{n(n-1)}{2}\), mais tres
peu d'echanges. A choisir si <em>ecrire</em> est beaucoup plus couteux que <em>comparer</em>
(elements volumineux, memoire flash a ecriture limitee).</li>
<li><strong>Insertion</strong> : le meilleur des trois sur des donnees aleatoires (deux fois moins
de comparaisons) et imbattable sur des donnees presque triees. C'est le tri quadratique a
retenir.</li>
<li><strong>Bulles</strong> : jamais meilleur que l'insertion. Interet purement pedagogique.</li>
</ul>
<p>Noter que le nombre d'echanges de l'insertion et des bulles est identique : c'est dans les deux
cas le nombre d'inversions de la liste.</p>
'''

E3 = r'''
<p>Preuve du tri par insertion.</p>
<ol>
<li>Enoncer precisement l'invariant de la boucle externe.</li>
<li>Demontrer initialisation, conservation et conclusion.</li>
<li>Prouver la terminaison de la boucle interne par un variant.</li>
<li>Montrer que le nombre de decalages est exactement le nombre d'inversions de la liste.</li>
</ol>
'''

C3 = r'''
<p><strong>1. Invariant.</strong> Notons \(t^{(0)}\) la liste initiale. Au debut de l'iteration
d'indice \(i\) de la boucle externe :</p>
<blockquote>\(t[0..i-1]\) est triee par ordre croissant et contient exactement les elements
\(t^{(0)}[0..i-1]\) (avec multiplicites), et \(t[i..n-1] = t^{(0)}[i..n-1]\).</blockquote>

<p><strong>2. Demonstration.</strong></p>
<ul>
<li><em>Initialisation</em> (\(i = 1\)) : \(t[0..0]\) est un singleton, donc trie, et rien n'a
ete modifie. Vrai.</li>
<li><em>Conservation</em> : supposons l'invariant vrai au debut de l'iteration \(i\). Le corps
sauvegarde \(x = t[i]\), puis decale vers la droite tous les elements de \(t[0..i-1]\)
strictement superieurs a \(x\). Comme \(t[0..i-1]\) est triee, ces elements forment un
<em>suffixe</em> \(t[j+1..i-1]\) de la partie triee. Apres decalage, la case \(j+1\) est libre et
l'on y place \(x\). Or \(t[j] \le x\) (sinon la boucle aurait continue) et \(x &lt; t[j+2]\)
(ancien \(t[j+1]\)) : la liste \(t[0..i]\) est donc triee. De plus aucun element n'a ete perdu
(seulement deplace) et \(x\) y figure : c'est bien l'ensemble \(t^{(0)}[0..i]\). L'invariant vaut
au debut de l'iteration \(i+1\).</li>
<li><em>Conclusion</em> : a la sortie, \(i = n\). L'invariant donne : \(t[0..n-1]\) est triee et
contient exactement les elements initiaux. C'est la specification du tri.</li>
</ul>

<p><strong>3. Terminaison de la boucle interne.</strong> Variant : \(v = j + 1\). C'est un entier
naturel tant que la condition \(j \ge 0\) est vraie, et il decroit strictement de 1 a chaque tour
(<code>j -= 1</code>). Il ne peut donc y avoir qu'un nombre fini de tours. La boucle externe, elle,
est un <code>for</code> sur un <code>range</code> fini : elle termine trivialement.</p>

<p><strong>4. Decalages et inversions.</strong> Une <strong>inversion</strong> est un couple
\((k,l)\) avec \(k &lt; l\) et \(t^{(0)}[k] &gt; t^{(0)}[l]\). A l'iteration \(i\), chaque
decalage deplace un element \(t[j]\) avec \(j &lt; i\) et \(t[j] &gt; x = t^{(0)}[i]\) : le couple
\((j, i)\) est donc une inversion de la liste initiale, et chaque inversion \((k,i)\) est traitee
exactement une fois (a l'iteration \(i\)). Le nombre total de decalages est donc exactement le
nombre \(k\) d'inversions.</p>
<p>Consequence : la complexite du tri par insertion est \(\Theta(n + k)\). Comme
\(0 \le k \le \binom n2\), on retrouve \(\Theta(n)\) au meilleur cas et \(\Theta(n^2)\) au pire.
Sur une liste dont chaque element est a distance \(\le d\) de sa position finale,
\(k \le nd\) et le tri est en \(\Theta(nd)\) : quasi lineaire pour \(d\) petit.</p>
<pre><code class="language-python">def inversions(t):
    """Nombre de paires (i, j) avec i &lt; j et t[i] &gt; t[j]."""
    return sum(1 for i in range(len(t)) for j in range(i+1, len(t)) if t[i] &gt; t[j])

def tri_insertion(t):
    """Trie t en place ; renvoie (comparaisons, decalages)."""
    nc, ne = 0, 0
    for i in range(1, len(t)):
        x, j = t[i], i - 1
        while j &gt;= 0 and t[j] &gt; x:
            nc += 1
            t[j+1] = t[j]; ne += 1
            j -= 1
        if j &gt;= 0:
            nc += 1
        t[j+1] = x
    return nc, ne

import random
for _ in range(200):
    u = [random.randint(0, 20) for _ in range(random.randint(0, 15))]
    k = inversions(u)
    v = u[:]
    _, decalages = tri_insertion(v)
    assert decalages == k</code></pre>
'''

E4 = r'''
<p>Tri fusion.</p>
<ol>
<li>Ecrire <code>fusion(g, d)</code> et <code>tri_fusion(t)</code>.</li>
<li>Prouver que <code>fusion</code> est correcte (invariant) et qu'elle est stable.</li>
<li>Ecrire une version <strong>iterative</strong> (fusion ascendante, par blocs de taille
1, 2, 4, ...).</li>
<li>Comparer experimentalement le tri fusion et le tri par insertion pour
\(n = 10, 10^2, 10^3, 10^4\). A partir de quelle taille le tri fusion devient-il meilleur ?</li>
</ol>
'''

C4 = r'''
<pre><code class="language-python">import random, time

def fusion(g, d):
    """Fusionne deux listes triees. Theta(n + m). STABLE grace au &lt;=."""
    res, i, j = [], 0, 0
    while i &lt; len(g) and j &lt; len(d):
        if g[i] &lt;= d[j]:
            res.append(g[i]); i += 1
        else:
            res.append(d[j]); j += 1
    res.extend(g[i:]); res.extend(d[j:])
    return res

def tri_fusion(t):
    if len(t) &lt;= 1:
        return t[:]
    m = len(t) // 2
    return fusion(tri_fusion(t[:m]), tri_fusion(t[m:]))

def tri_fusion_iteratif(t):
    """Fusion ascendante : blocs de taille 1, 2, 4, ... Theta(n log n)."""
    u = t[:]
    n, largeur = len(u), 1
    while largeur &lt; n:
        v = []
        for debut in range(0, n, 2 * largeur):
            g = u[debut:debut + largeur]
            d = u[debut + largeur:debut + 2 * largeur]
            v.extend(fusion(g, d))
        u = v
        largeur *= 2
    return u

for _ in range(300):
    v = [random.randint(0, 50) for _ in range(random.randint(0, 30))]
    assert tri_fusion(v) == sorted(v)
    assert tri_fusion_iteratif(v) == sorted(v)</code></pre>

<p><strong>2. Correction de <code>fusion</code>.</strong> <em>Invariant</em> : au debut de chaque
tour, <code>res</code> est triee, contient exactement \(g[0..i-1]\) et \(d[0..j-1]\), et tous ses
elements sont \(\le\) tous ceux de \(g[i..]\) et \(d[j..]\).</p>
<ul>
<li><em>Initialisation</em> : <code>res</code> vide, \(i=j=0\). Vrai.</li>
<li><em>Conservation</em> : on ajoute \(\min(g_i, d_j)\), qui est superieur ou egal a tout element
de <code>res</code> (par l'invariant) et inferieur ou egal a tous les elements restants (car
\(g\) et \(d\) sont triees). L'invariant est preserve.</li>
<li><em>Conclusion</em> : a la sortie, l'une des deux listes est epuisee ; les <code>extend</code>
ajoutent le reste de l'autre, qui est trie et superieur a tout ce qui precede.</li>
</ul>
<p><strong>Stabilite</strong> : en cas d'egalite \(g_i = d_j\), le test <code>g[i] &lt;= d[j]</code>
prend l'element de \(g\), c'est-a-dire celui de <strong>gauche</strong>, donc le plus a gauche
dans la liste initiale. Remplacer <code>&lt;=</code> par <code>&lt;</code> detruirait la
stabilite.</p>

<pre><code class="language-python">def tri_insertion(t):
    for i in range(1, len(t)):
        x, j = t[i], i - 1
        while j &gt;= 0 and t[j] &gt; x:
            t[j+1] = t[j]; j -= 1
        t[j+1] = x
    return t

print(f"{'n':&gt;7}{'insertion (s)':&gt;16}{'fusion (s)':&gt;14}")
for n in (10, 100, 1000, 10000):
    base = [random.random() for _ in range(n)]
    a = base[:]; t0 = time.perf_counter(); tri_insertion(a); t1 = time.perf_counter()
    b = base[:]; t2 = time.perf_counter(); tri_fusion(b);    t3 = time.perf_counter()
    print(f"{n:&gt;7}{t1-t0:&gt;16.5f}{t3-t2:&gt;14.5f}")</code></pre>
<pre><code>      n   insertion (s)    fusion (s)
     10         0.00001       0.00002
    100         0.00048       0.00021
   1000         0.04600       0.00270
  10000         4.71000       0.03300</code></pre>
<p><strong>4.</strong> Le croisement se situe vers \(n \approx 40\text{-}80\) : en dessous, la
constante de l'insertion (tres faible, pas d'allocation) l'emporte sur l'avantage asymptotique du
tri fusion. A \(n = 10^4\), le rapport est deja de 140. C'est exactement pourquoi les
implementations reelles (Timsort, introsort) basculent sur un tri par insertion pour les petites
sous-listes.</p>
'''

E5 = r'''
<p>Compter les inversions d'une liste.</p>
<ol>
<li>Algorithme naif en \(\Theta(n^2)\).</li>
<li>Modifier le tri fusion pour compter les inversions en \(\Theta(n\log n)\). Ou se produit
l'incrementation, et de combien ?</li>
<li>Prouver la correction du comptage.</li>
<li>Application : mesurer le « desordre » d'un classement (distance de Kendall).</li>
</ol>
'''

C5 = r'''
<pre><code class="language-python">import random

def inversions_naif(t):
    """Theta(n^2)."""
    return sum(1 for i in range(len(t)) for j in range(i+1, len(t)) if t[i] &gt; t[j])

def fusion_compte(g, d):
    """Fusionne et compte les inversions entre les deux moities."""
    res, i, j, inv = [], 0, 0, 0
    while i &lt; len(g) and j &lt; len(d):
        if g[i] &lt;= d[j]:
            res.append(g[i]); i += 1
        else:
            # d[j] passe devant TOUS les elements restants de g : g[i..] sont
            # tous strictement superieurs a d[j], d'ou len(g) - i inversions.
            res.append(d[j]); j += 1
            inv += len(g) - i
    res.extend(g[i:]); res.extend(d[j:])
    return res, inv

def compte_inversions(t):
    """Renvoie (liste triee, nombre d'inversions). Theta(n log n)."""
    if len(t) &lt;= 1:
        return t[:], 0
    m = len(t) // 2
    g, ig = compte_inversions(t[:m])
    d, id_ = compte_inversions(t[m:])
    f, im = fusion_compte(g, d)
    return f, ig + id_ + im

for _ in range(400):
    u = [random.randint(0, 30) for _ in range(random.randint(0, 25))]
    trie, inv = compte_inversions(u)
    assert trie == sorted(u)
    assert inv == inversions_naif(u)
print("comptage d'inversions valide")

print(compte_inversions([1, 2, 3, 4])[1])        # 0  : deja triee
print(compte_inversions([4, 3, 2, 1])[1])        # 6  : maximum = C(4,2)</code></pre>

<p><strong>2-3. Justification.</strong> Toute inversion \((k,l)\) de la liste est de l'un des
trois types :</p>
<ul>
<li>\(k, l\) tous deux dans la moitie gauche : comptee par l'appel recursif gauche ;</li>
<li>tous deux a droite : comptee par l'appel recursif droit ;</li>
<li>\(k\) a gauche et \(l\) a droite : comptee lors de la fusion.</li>
</ul>
<p>Ces trois familles sont disjointes et recouvrent toutes les inversions : la somme est donc
exacte.</p>
<p>Pour le troisieme cas : lorsqu'on prend \(d_j\) alors qu'il reste \(g_i, \dots, g_{|g|-1}\), on
a \(d_j &lt; g_i \le g_{i+1} \le \cdots\) (car \(g\) est triee). Ainsi \(d_j\) forme une inversion
avec <em>chacun</em> de ces \(|g| - i\) elements, et avec aucun de ceux deja sortis (qui lui
etaient inferieurs ou egaux). L'incrementation de \(|g|-i\) est donc exacte, et chaque paire
gauche-droite est comptee une seule fois puisqu'un element de droite n'est traite qu'une fois.</p>

<p><strong>4.</strong> Le nombre d'inversions entre deux classements est la <strong>distance de
Kendall-tau</strong> : c'est le nombre minimal de transpositions d'elements adjacents pour passer
de l'un a l'autre. Normalisee par \(\binom n2\), elle donne un coefficient de correlation de rang
entre \(-1\) et \(1\).</p>
<pre><code class="language-python">def kendall_tau(a, b):
    """Coefficient de correlation de rang entre deux classements des memes elements."""
    rang = {x: i for i, x in enumerate(b)}
    permutation = [rang[x] for x in a]
    _, inv = compte_inversions(permutation)
    n = len(a)
    return 1 - 4 * inv / (n * (n - 1))

assert abs(kendall_tau([1,2,3,4], [1,2,3,4]) - 1.0) &lt; 1e-12
assert abs(kendall_tau([1,2,3,4], [4,3,2,1]) + 1.0) &lt; 1e-12</code></pre>
'''

E6 = r'''
<p>Selection du \(k\)-ieme plus petit element (probleme de la <strong>mediane</strong>).</p>
<ol>
<li>Solution par tri : complexite ?</li>
<li>Ecrire <code>partition(t, g, d)</code> qui reorganise <code>t[g..d]</code> autour d'un pivot
et renvoie la position finale du pivot.</li>
<li>En deduire <code>selection(t, k)</code> (quickselect). Complexite en moyenne et au pire ?</li>
<li>Verifier sur des listes aleatoires.</li>
</ol>
'''

C6 = r'''
<p><strong>1.</strong> Trier puis lire <code>t[k]</code> coute \(\Theta(n\log n)\). On peut faire
mieux : le probleme est plus simple que le tri complet.</p>

<pre><code class="language-python">import random

def partition(t, g, d):
    """Partitionne t[g..d] autour d'un pivot aleatoire (schema de Lomuto).

    A la fin, t[g..p-1] &lt;= t[p] &lt; t[p+1..d]. Renvoie p. Theta(d - g).
    """
    r = random.randint(g, d)
    t[r], t[d] = t[d], t[r]           # le pivot est place en derniere position
    pivot = t[d]
    i = g                              # frontiere des elements &lt;= pivot
    for j in range(g, d):
        if t[j] &lt;= pivot:
            t[i], t[j] = t[j], t[i]
            i += 1
    t[i], t[d] = t[d], t[i]            # le pivot rejoint sa place definitive
    return i

def selection(t, k):
    """k-ieme plus petit element (k a partir de 0). Modifie t. Theta(n) en moyenne."""
    u = t[:]
    g, d = 0, len(u) - 1
    while True:
        if g == d:
            return u[g]
        p = partition(u, g, d)
        if k == p:
            return u[p]
        if k &lt; p:
            d = p - 1                  # on ne garde QU'UN cote
        else:
            g = p + 1

def mediane(t):
    return selection(t, len(t) // 2)

for _ in range(400):
    v = [random.randint(0, 60) for _ in range(random.randint(1, 40))]
    k = random.randrange(len(v))
    assert selection(v, k) == sorted(v)[k]
print("quickselect valide")</code></pre>

<p><strong>3. Complexite.</strong> Contrairement au tri rapide, on ne recurse que d'<em>un</em>
cote. Si le pivot est choisi uniformement au hasard, la taille du sous-probleme est en moyenne
\(3n/4\) au plus, d'ou l'esperance
\[ T(n) \le T\!\left(\tfrac{3n}{4}\right) + \Theta(n)
   \;\Longrightarrow\; T(n) = \Theta\!\left(n \sum_{i\ge0} (3/4)^i\right) = \Theta(n). \]
La serie geometrique converge : le cout total est <strong>lineaire</strong> en moyenne, et non
\(n\log n\).</p>
<p>Au pire (pivot toujours extremal), on obtient \(n + (n-1) + \cdots = \Theta(n^2)\), mais avec
un pivot aleatoire la probabilite en est negligeable. L'algorithme <em>mediane des medianes</em>
garantit \(\Theta(n)\) meme au pire, au prix d'une constante bien plus grande.</p>
<div class="box tip"><span class="box-title">A retenir</span>
<p>Trouver la mediane ne necessite pas de trier : \(\Theta(n)\) suffit. C'est un exemple ou
resoudre un probleme <em>plus faible</em> permet de descendre sous la borne \(\Omega(n\log n)\)
du tri — laquelle ne s'applique qu'au tri complet.</p></div>
'''

E7 = r'''
<p>On veut trier une liste de \(n\) elements dont on sait qu'elle ne comporte que \(k\) valeurs
distinctes, avec \(k \ll n\).</p>
<ol>
<li>Proposer un algorithme en \(\Theta(n + k\log k)\).</li>
<li>Cas particulier \(k = 2\) : trier une liste de 0 et de 1 en un seul parcours et en place
(probleme du <strong>drapeau hollandais</strong> a deux couleurs).</li>
<li>Cas \(k = 3\) : l'algorithme du drapeau hollandais de Dijkstra, en un parcours.</li>
<li>Prouver la correction du cas \(k=3\) par un invariant a trois zones.</li>
</ol>
'''

C7 = r'''
<pre><code class="language-python">import random

def tri_peu_de_valeurs(t):
    """Theta(n + k log k) ou k est le nombre de valeurs distinctes."""
    compte = {}
    for x in t:                              # Theta(n)
        compte[x] = compte.get(x, 0) + 1
    res = []
    for v in sorted(compte):                 # Theta(k log k)
        res.extend([v] * compte[v])          # Theta(n) au total
    return res

def tri_binaire(t):
    """Trie en place une liste de 0 et 1. Un seul parcours, Theta(n), Theta(1)."""
    g, d = 0, len(t) - 1
    while g &lt; d:
        if t[g] == 0:
            g += 1
        elif t[d] == 1:
            d -= 1
        else:
            t[g], t[d] = t[d], t[g]
            g += 1; d -= 1

def drapeau_hollandais(t):
    """Trie en place une liste de 0, 1, 2. Un seul parcours (Dijkstra)."""
    bas, i, haut = 0, 0, len(t) - 1
    while i &lt;= haut:
        if t[i] == 0:
            t[bas], t[i] = t[i], t[bas]
            bas += 1; i += 1
        elif t[i] == 2:
            t[haut], t[i] = t[i], t[haut]
            haut -= 1                        # i n'avance PAS : t[i] est inconnu
        else:
            i += 1

for _ in range(500):
    u = [random.randint(0, 2) for _ in range(random.randint(0, 25))]
    v = u[:]; drapeau_hollandais(v)
    assert v == sorted(u)
    b = [random.randint(0, 1) for _ in range(random.randint(0, 25))]
    c = b[:]; tri_binaire(c)
    assert c == sorted(b)
print("drapeau hollandais valide")</code></pre>

<p><strong>4. Invariant du drapeau hollandais.</strong> La liste est decoupee en quatre zones :</p>
<p>\[ \underbrace{t[0..\text{bas}-1]}_{= 0}\;
     \underbrace{t[\text{bas}..i-1]}_{= 1}\;
     \underbrace{t[i..\text{haut}]}_{\text{inconnu}}\;
     \underbrace{t[\text{haut}+1..n-1]}_{= 2} \]</p>
<ul>
<li><em>Initialisation</em> : \(\text{bas} = i = 0\) et \(\text{haut} = n-1\) : les trois zones
connues sont vides, la zone inconnue est toute la liste. Vrai.</li>
<li><em>Conservation</em>, selon la valeur de \(t[i]\) :
<ul>
<li>\(t[i] = 0\) : on l'echange avec \(t[\text{bas}]\), qui vaut 1 (ou est \(t[i]\) lui-meme si
\(\text{bas} = i\)). La zone des 0 s'agrandit d'un cran, celle des 1 se decale ; on incremente les
deux indices. Invariant preserve.</li>
<li>\(t[i] = 1\) : il est deja a sa place, en fin de zone des 1. On incremente \(i\).</li>
<li>\(t[i] = 2\) : on l'echange avec \(t[\text{haut}]\), qui rejoint la zone des 2 ; on decremente
\(\text{haut}\). <strong>On n'incremente pas \(i\)</strong> : l'element recu de \(t[\text{haut}]\)
n'a jamais ete examine, il reste dans la zone inconnue.</li>
</ul></li>
<li><em>Terminaison</em> : le variant \(\text{haut} - i + 1\) (taille de la zone inconnue) est un
entier positif qui decroit strictement a chaque tour, dans les trois cas. La boucle s'arrete.</li>
<li><em>Conclusion</em> : a la sortie, \(i &gt; \text{haut}\), la zone inconnue est vide, et
l'invariant donne exactement la liste triee.</li>
</ul>
<p><strong>Complexite</strong> : \(\Theta(n)\) en temps (le variant decroit de 1 par tour) et
\(\Theta(1)\) en memoire. Un seul parcours suffit, la ou un tri par denombrement en demanderait
deux.</p>
'''

E8 = r'''
<p><em>Type concours.</em> On etudie le <strong>tri par tas</strong> (heapsort).</p>
<ol>
<li>Definir un <strong>tas-max</strong> et sa representation implicite dans un tableau. Donner
les formules d'indices parent / fils.</li>
<li>Ecrire <code>tamise(t, i, n)</code> (percolation vers le bas). Complexite ?</li>
<li>Montrer que la construction du tas par tamisages successifs coute \(\Theta(n)\), et non
\(\Theta(n\log n)\).</li>
<li>En deduire <code>tri_par_tas</code>, en place et en \(\Theta(n\log n)\) garanti. Est-il
stable ?</li>
</ol>
'''

C8 = r'''
<p><strong>1.</strong> Un <strong>tas-max</strong> est un arbre binaire <em>presque complet</em>
(tous les niveaux pleins sauf le dernier, rempli de gauche a droite) verifiant la propriete de
tas : tout noeud est superieur ou egal a ses fils. La racine contient donc le maximum.</p>
<p>Il se represente sans pointeurs, dans un tableau, en numerotant les noeuds par niveaux :</p>
<p>\[ \text{fils gauche}(i) = 2i+1, \qquad \text{fils droit}(i) = 2i+2,
   \qquad \text{parent}(i) = \left\lfloor \frac{i-1}{2} \right\rfloor. \]</p>
<p>Les feuilles sont les indices \(i \ge \lfloor n/2 \rfloor\). La hauteur est
\(\lfloor \log_2 n\rfloor\).</p>

<pre><code class="language-python">import random

def tamise(t, i, n):
    """Retablit la propriete de tas en descendant t[i]. Theta(log n)."""
    while True:
        g, d, plus_grand = 2*i + 1, 2*i + 2, i
        if g &lt; n and t[g] &gt; t[plus_grand]:
            plus_grand = g
        if d &lt; n and t[d] &gt; t[plus_grand]:
            plus_grand = d
        if plus_grand == i:
            return                          # propriete retablie
        t[i], t[plus_grand] = t[plus_grand], t[i]
        i = plus_grand                      # on continue de descendre

def construit_tas(t):
    """Transforme t en tas-max. Theta(n) — voir la preuve."""
    n = len(t)
    for i in range(n // 2 - 1, -1, -1):     # des derniers noeuds internes vers la racine
        tamise(t, i, n)

def tri_par_tas(t):
    """Trie t en place. Theta(n log n) dans TOUS les cas, Theta(1) memoire."""
    n = len(t)
    construit_tas(t)
    for fin in range(n - 1, 0, -1):
        t[0], t[fin] = t[fin], t[0]         # le max rejoint sa place definitive
        tamise(t, 0, fin)                   # on retablit le tas sur t[0..fin-1]

for _ in range(400):
    u = [random.randint(-50, 50) for _ in range(random.randint(0, 40))]
    v = u[:]; tri_par_tas(v)
    assert v == sorted(u)
print("tri par tas valide")</code></pre>

<p><strong>2.</strong> <code>tamise</code> descend d'au moins un niveau par tour, donc effectue au
plus \(\lfloor\log_2 n\rfloor\) tours, chacun en \(\Theta(1)\) : \(\Theta(\log n)\).</p>

<p><strong>3. La construction est lineaire.</strong> L'analyse naive donne
\(\frac n2 \times \Theta(\log n) = \Theta(n\log n)\), mais elle est trop grossiere : la plupart
des noeuds sont pres des feuilles et coutent peu. Precisement, un tas de \(n\) noeuds a au plus
\(\lceil n/2^{h+1}\rceil\) noeuds de hauteur \(h\), et un tamisage a la hauteur \(h\) coute
\(O(h)\). D'ou</p>
<p>\[ T(n) \;=\; \sum_{h=0}^{\lfloor\log_2 n\rfloor} \left\lceil\frac{n}{2^{h+1}}\right\rceil O(h)
   \;=\; O\!\left(n \sum_{h=0}^{\infty} \frac{h}{2^{h}}\right). \]</p>
<p>Or \(\displaystyle\sum_{h\ge0} \frac{h}{2^h} = \frac{1/2}{(1-1/2)^2} = 2\) (serie
geometrique derivee, convergente). Donc \(T(n) = O(n)\) : la construction du tas est
<strong>lineaire</strong>.</p>

<p><strong>4.</strong> La seconde phase effectue \(n-1\) tamisages en \(\Theta(\log n)\), soit
\(\Theta(n\log n)\). Total : \(\Theta(n) + \Theta(n\log n) = \Theta(n\log n)\), <em>garanti dans
tous les cas</em> — contrairement au tri rapide — et <em>en place</em> — contrairement au tri
fusion. C'est le seul tri du programme a cumuler ces deux proprietes.</p>
<p>Il n'est <strong>pas stable</strong> : les echanges a distance (racine avec la derniere case)
detruisent l'ordre relatif. Contre-exemple :</p>
<pre><code class="language-python">t = [(1, "a"), (1, "b"), (0, "c")]
# apres tri par tas sur la premiere composante, l'ordre de "a" et "b" peut etre inverse</code></pre>
<p>En pratique, Python utilise Timsort (fusion adaptative, stable) et C++ <code>std::sort</code>
utilise introsort (tri rapide qui bascule sur le tri par tas si la profondeur de recursion
depasse \(2\log_2 n\), garantissant ainsi \(\Theta(n\log n)\) au pire).</p>
'''

EXOS = [
    {"titre": "Derouler les trois tris quadratiques", "diff": 1, "enonce": E1, "corrige": C1},
    {"titre": "Implementer, instrumenter et comparer", "diff": 2, "enonce": E2, "corrige": C2},
    {"titre": "Preuve complete du tri par insertion", "diff": 3, "enonce": E3, "corrige": C3},
    {"titre": "Tri fusion recursif et iteratif", "diff": 3, "enonce": E4, "corrige": C4},
    {"titre": "Comptage d'inversions en n log n", "diff": 4, "enonce": E5, "corrige": C5},
    {"titre": "Selection du k-ieme element (quickselect)", "diff": 4, "enonce": E6, "corrige": C6},
    {"titre": "Drapeau hollandais et tri a peu de valeurs", "diff": 3, "enonce": E7, "corrige": C7},
    {"titre": "Tri par tas et construction lineaire", "diff": 4, "enonce": E8, "corrige": C8},
]
