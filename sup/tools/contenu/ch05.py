# -*- coding: utf-8 -*-
"""Chapitre 5 — Structures de donnees."""

S1 = r'''
<p>Jusqu'ici, une variable contenait une seule valeur. Des qu'il s'agit de manipuler des
collections — les notes d'une classe, les sommets d'un graphe, les pixels d'une image — il faut
des <strong>structures de donnees</strong>. Le choix de la structure determine directement
l'efficacite des algorithmes qui l'utilisent : c'est souvent la decision la plus importante d'un
programme.</p>

<div class="box def"><span class="box-title">Definition — Type abstrait / implementation</span>
<p>Un <strong>type abstrait de donnees</strong> (TAD) decrit un ensemble de valeurs et les
<em>operations</em> qu'on peut effectuer dessus, sans dire comment elles sont realisees. Une
<strong>implementation</strong> (ou structure de donnees) est une realisation concrete en
memoire. Un meme TAD admet plusieurs implementations, de couts differents.</p>
<p>Exemple : le TAD « pile » offre <code>empiler</code>, <code>depiler</code>,
<code>est_vide</code>. Il peut etre implemente par un tableau dynamique ou par une liste
chainee.</p></div>

<h3>Les quatre criteres de classification</h3>
<table>
<thead><tr><th>Critere</th><th>Question</th><th>Exemples</th></tr></thead>
<tbody>
<tr><td><strong>Mutabilite</strong></td><td>peut-on modifier la structure apres creation ?</td>
    <td>mutable : <code>list</code>, <code>dict</code>, <code>set</code><br>
        immuable : <code>str</code>, <code>tuple</code>, <code>frozenset</code></td></tr>
<tr><td><strong>Ordre</strong></td><td>les elements ont-ils une position ?</td>
    <td>ordonne : <code>list</code>, <code>tuple</code>, <code>str</code><br>
        non ordonne : <code>set</code></td></tr>
<tr><td><strong>Doublons</strong></td><td>un element peut-il apparaitre deux fois ?</td>
    <td>oui : <code>list</code> ; non : <code>set</code>, cles d'un <code>dict</code></td></tr>
<tr><td><strong>Acces</strong></td><td>comment atteint-on un element ?</td>
    <td>par indice : <code>list</code> ; par cle : <code>dict</code> ;
        par appartenance : <code>set</code></td></tr>
</tbody></table>

<h3>Panorama des structures Python</h3>
<pre><code class="language-python">t = [3, 1, 4, 1, 5]              # list  : ordonnee, mutable, doublons
u = (3, 1, 4)                    # tuple : ordonnee, IMMUABLE, doublons
s = "MPSI"                       # str   : ordonnee, immuable, caracteres
e = {3, 1, 4, 1, 5}              # set   : NON ordonne, mutable, sans doublon -&gt; {1,3,4,5}
d = {"a": 1, "b": 2}             # dict  : association cle -&gt; valeur</code></pre>

<div class="box def"><span class="box-title">Definition — Hachabilite</span>
<p>Un objet est <strong>hachable</strong> si l'on peut lui associer un entier stable pendant
toute sa vie (sa valeur de hachage). Seuls les objets hachables peuvent etre elements d'un
ensemble ou cles d'un dictionnaire. En pratique : <strong>les objets immuables sont hachables,
les objets mutables ne le sont pas</strong>.</p>
<pre><code class="language-python">{(1, 2), (3, 4)}         # OK : les tuples sont hachables
{[1, 2]}                 # TypeError: unhashable type: 'list'
d = {(0, 0): "origine"}  # une cle peut etre un tuple (utile pour une grille)</code></pre></div>

<h3>Operations communes aux sequences</h3>
<table>
<thead><tr><th>Operation</th><th>Sens</th><th>Vaut pour</th></tr></thead>
<tbody>
<tr><td><code>len(x)</code></td><td>nombre d'elements</td><td>tous</td></tr>
<tr><td><code>x[i]</code></td><td>element d'indice <code>i</code></td><td>list, tuple, str</td></tr>
<tr><td><code>x[a:b:p]</code></td><td>tranche</td><td>list, tuple, str</td></tr>
<tr><td><code>v in x</code></td><td>appartenance</td><td>tous</td></tr>
<tr><td><code>x + y</code></td><td>concatenation</td><td>list, tuple, str</td></tr>
<tr><td><code>x * n</code></td><td>repetition</td><td>list, tuple, str</td></tr>
<tr><td><code>for v in x</code></td><td>parcours</td><td>tous</td></tr>
</tbody></table>

<h3>Indexation et tranches</h3>
<pre><code class="language-python">t = [10, 20, 30, 40, 50]
#     0    1    2    3    4      indices positifs
#    -5   -4   -3   -2   -1      indices negatifs

t[0]        # 10   premier
t[-1]       # 50   dernier (idiome a connaitre)
t[1:4]      # [20, 30, 40]   de 1 inclus a 4 EXCLU
t[:3]       # [10, 20, 30]   depuis le debut
t[2:]       # [30, 40, 50]   jusqu'a la fin
t[::2]      # [10, 30, 50]   un sur deux
t[::-1]     # [50, 40, 30, 20, 10]   renversee (copie)
t[:]        # copie superficielle complete</code></pre>

<div class="box warn"><span class="box-title">Indice vs tranche</span>
<p><code>t[10]</code> leve <code>IndexError</code> si la liste est trop courte, mais
<code>t[5:10]</code> renvoie tranquillement <code>[]</code>. Une tranche ne provoque
<strong>jamais</strong> d'erreur de bornes : c'est pratique, mais cela masque parfois un bug.</p></div>
'''

S2 = r'''
<p>Le choix d'une structure se fait sur le cout des operations qu'on va effectuer le plus
souvent. Voici les couts a connaitre par coeur : ils justifient toutes les decisions de
conception du reste du programme.</p>

<div class="box prop"><span class="box-title">Couts des operations (complexite en temps)</span>
<table>
<thead><tr><th>Operation</th><th><code>list</code></th><th><code>dict</code></th>
<th><code>set</code></th></tr></thead>
<tbody>
<tr><td>acces <code>t[i]</code> / <code>d[k]</code></td><td>\(\Theta(1)\)</td>
    <td>\(\Theta(1)\) en moyenne</td><td>&mdash;</td></tr>
<tr><td>test <code>v in x</code></td><td><strong>\(\Theta(n)\)</strong></td>
    <td>\(\Theta(1)\) en moyenne</td><td>\(\Theta(1)\) en moyenne</td></tr>
<tr><td>ajout en fin (<code>append</code> / <code>add</code>)</td>
    <td>\(\Theta(1)\) amorti</td><td>\(\Theta(1)\)</td><td>\(\Theta(1)\)</td></tr>
<tr><td>insertion / suppression en tete</td><td><strong>\(\Theta(n)\)</strong></td>
    <td>&mdash;</td><td>&mdash;</td></tr>
<tr><td>suppression d'une valeur</td><td>\(\Theta(n)\)</td><td>\(\Theta(1)\)</td>
    <td>\(\Theta(1)\)</td></tr>
<tr><td>parcours complet</td><td>\(\Theta(n)\)</td><td>\(\Theta(n)\)</td><td>\(\Theta(n)\)</td></tr>
<tr><td>tri</td><td>\(\Theta(n\log n)\)</td><td>&mdash;</td><td>&mdash;</td></tr>
</tbody></table></div>

<div class="box example"><span class="box-title">La difference n'est pas theorique</span>
<pre><code class="language-python">import time

n = 200000
liste = list(range(n))
ensemble = set(liste)

t0 = time.perf_counter()
for k in range(2000):
    k in liste           # Theta(n) a chaque fois
t1 = time.perf_counter()
for k in range(2000):
    k in ensemble        # Theta(1) a chaque fois
t2 = time.perf_counter()

print(f"liste    : {t1-t0:.3f} s")     # ~ 2 s
print(f"ensemble : {t2-t1:.6f} s")     # ~ 0.0004 s</code></pre>
<p>Facteur 5000 sur une operation d'apparence identique. Ecrire <code>if x in ma_liste</code>
dans une boucle est l'erreur de performance la plus courante en Python.</p></div>

<div class="box method"><span class="box-title">Methode — choisir sa structure</span>
<table>
<thead><tr><th>Le besoin</th><th>La structure</th></tr></thead>
<tbody>
<tr><td>l'ordre compte, on ajoute a la fin, on accede par indice</td><td><code>list</code></td></tr>
<tr><td>on teste souvent l'appartenance, l'ordre est indifferent</td><td><code>set</code></td></tr>
<tr><td>on associe une information a une cle</td><td><code>dict</code></td></tr>
<tr><td>la donnee ne doit pas changer, ou doit servir de cle</td><td><code>tuple</code></td></tr>
<tr><td>dernier entre, premier sorti</td><td>pile = <code>list</code> + <code>append</code>/<code>pop</code></td></tr>
<tr><td>premier entre, premier sorti</td><td>file = <code>collections.deque</code></td></tr>
</tbody></table></div>

<h3>Copie superficielle et copie profonde</h3>
<pre><code class="language-python">a = [1, 2, 3]
b = a              # PAS une copie : deux noms pour le MEME objet
b.append(4)
print(a)           # [1, 2, 3, 4]  : a a change !

c = a[:]           # copie superficielle (ou list(a), ou a.copy())
c.append(5)
print(a)           # [1, 2, 3, 4]  : a est protegee</code></pre>

<div class="box warn"><span class="box-title">Copie superficielle : la limite</span>
<pre><code class="language-python">m = [[0, 0], [0, 0]]
n = m[:]              # copie SUPERFICIELLE
n[0][0] = 9
print(m)              # [[9, 0], [0, 0]]  : les sous-listes sont PARTAGEES</code></pre>
<p>Une copie superficielle duplique le contenant, pas les objets contenus. Pour une structure
imbriquee, il faut une <strong>copie profonde</strong> :</p>
<pre><code class="language-python">import copy
n = copy.deepcopy(m)      # tout est duplique, recursivement
# ou, pour une matrice, l'idiome explicite :
n = [ligne[:] for ligne in m]</code></pre></div>

<div class="box warn"><span class="box-title">Le piege de <code>* n</code></span>
<pre><code class="language-python">m = [[0] * 3] * 2         # PIEGE
m[0][0] = 9
print(m)                  # [[9, 0, 0], [9, 0, 0]]  : une seule ligne, dupliquee !

m = [[0] * 3 for _ in range(2)]    # CORRECT : deux listes distinctes
m[0][0] = 9
print(m)                  # [[9, 0, 0], [0, 0, 0]]</code></pre>
<p><code>liste * n</code> repete la <em>reference</em>, pas l'objet. C'est sans consequence pour
des entiers (immuables), catastrophique pour des listes.</p></div>

<h3>Structures lineaires classiques</h3>
<table>
<thead><tr><th>TAD</th><th>Discipline</th><th>Operations</th><th>Usage typique</th></tr></thead>
<tbody>
<tr><td><strong>Pile</strong> (LIFO)</td><td>dernier entre, premier sorti</td>
    <td><code>empiler</code>, <code>depiler</code>, <code>sommet</code></td>
    <td>appels de fonctions, parcours en profondeur, expressions parenthesees</td></tr>
<tr><td><strong>File</strong> (FIFO)</td><td>premier entre, premier sorti</td>
    <td><code>enfiler</code>, <code>defiler</code></td>
    <td>parcours en largeur, files d'attente, tampons</td></tr>
<tr><td><strong>Tableau</strong></td><td>acces direct par indice</td>
    <td><code>t[i]</code>, <code>len</code></td>
    <td>tout ce qui se numerote</td></tr>
</tbody></table>
<p>Ces structures sont detaillees au chapitre 10. Retenir des maintenant que pile et file ne
different que par <em>l'ordre de sortie</em>, et que ce simple choix change completement
l'algorithme de parcours qui les utilise.</p>
'''

S3 = r'''
<h3>Construire une structure : les comprehensions</h3>
<pre><code class="language-python">carres  = [k*k for k in range(6)]                   # [0, 1, 4, 9, 16, 25]
pairs   = [k for k in range(20) if k % 2 == 0]      # filtrage
couples = [(i, j) for i in range(3) for j in range(2)]   # produit cartesien
ens     = {k % 5 for k in range(20)}                # comprehension d'ensemble
dic     = {k: k*k for k in range(5)}                # comprehension de dictionnaire</code></pre>
<p>Une comprehension se lit « <em>l'expression</em>, pour <em>chaque element</em>, tel que
<em>condition</em> ». Elle remplace avantageusement une boucle avec <code>append</code>, mais on
ne l'utilise que si elle tient lisiblement sur une ligne ou deux.</p>

<div class="box example"><span class="box-title">Equivalence</span>
<pre><code class="language-python"># les deux fragments sont equivalents
t = []
for k in range(6):
    if k % 2 == 0:
        t.append(k*k)

t = [k*k for k in range(6) if k % 2 == 0]</code></pre></div>

<h3>Deballage et parcours simultane</h3>
<pre><code class="language-python">a, b, c = [1, 2, 3]                 # deballage
premier, *reste = [1, 2, 3, 4]      # premier = 1, reste = [2, 3, 4]

noms  = ["Amine", "Sara", "Youssef"]
notes = [15, 18, 12]
for nom, note in zip(noms, notes):
    print(f"{nom} : {note}")

for i, nom in enumerate(noms, start=1):
    print(i, nom)</code></pre>

<h3>Etude de cas — analyse d'un texte</h3>
<p>Le meme probleme, resolu avec trois structures differentes, illustre l'impact du choix.</p>
<pre><code class="language-python">texte = "le chat dort le chien dort le chat mange"
mots = texte.split()

# 1. Combien de mots distincts ? -&gt; un ensemble
distincts = set(mots)
print(len(distincts))                 # 6

# 2. Combien de fois chaque mot ? -&gt; un dictionnaire
freq = {}
for m in mots:
    freq[m] = freq.get(m, 0) + 1
print(freq)      # {'le': 3, 'chat': 2, 'dort': 2, 'chien': 1, 'mange': 1}

# 3. Les mots par frequence decroissante ? -&gt; une liste triee de couples
classement = sorted(freq.items(), key=lambda c: (-c[1], c[0]))
print(classement[:3])       # [('le', 3), ('chat', 2), ('dort', 2)]</code></pre>
<p>Chaque question appelle sa structure : ensemble pour l'unicite, dictionnaire pour
l'association, liste pour l'ordre. Vouloir tout faire avec des listes conduirait a un code
quadratique et illisible.</p>

<div class="viz" id="viz-struct">
<div class="viz-title">Comparateur de structures : cout d'une recherche</div>
<p style="margin-top:0;font-size:0.95em">On cherche une valeur absente dans une collection de
\(n\) elements. Faire varier \(n\) et observer le nombre de comparaisons effectuees.</p>
<div class="viz-controls" style="border-top:none;padding-top:0;margin-top:0">
  <label style="font-size:0.9rem">n = <span id="cs-n" style="font-family:var(--font-mono)">16</span>
    <input type="range" id="cs-range" min="1" max="20" value="4" style="width:200px"></label>
  <button class="primary" id="cs-go">Comparer</button>
</div>
<div id="cs-out" style="margin-top:14px"></div>
<div class="viz-status" id="cs-msg">Deplacer le curseur puis cliquer sur « Comparer ».</div>
</div>

<script>
(function () {
  var rng = document.getElementById("cs-range");
  var lbl = document.getElementById("cs-n");
  var out = document.getElementById("cs-out");
  var msg = document.getElementById("cs-msg");

  function n() { return Math.pow(2, parseInt(rng.value, 10)); }
  function fmt(x) {
    if (x < 1000) return String(x);
    if (x < 1e6) return (x / 1e3).toFixed(1) + " x10^3";
    return (x / 1e6).toFixed(2) + " x10^6";
  }
  function maj() { lbl.textContent = fmt(n()); }
  rng.oninput = maj; maj();

  document.getElementById("cs-go").onclick = function () {
    var N = n();
    var lin = N;
    var dic = Math.max(1, Math.round(Math.log2(N)));
    var lignes = [
      ["liste, <code>v in t</code>", "\\(\\Theta(n)\\)", lin, "var(--viz-bad)"],
      ["liste TRIEE, dichotomie", "\\(\\Theta(\\log n)\\)", dic, "var(--viz-cmp)"],
      ["ensemble / dictionnaire", "\\(\\Theta(1)\\)", 1, "var(--viz-ok)"]
    ];
    var h = "<table><thead><tr><th>Structure</th><th>Complexite</th>" +
            "<th>Comparaisons</th><th></th></tr></thead><tbody>";
    lignes.forEach(function (L) {
      var w = Math.max(2, Math.round(100 * Math.log2(L[2] + 1) / Math.log2(lin + 1)));
      var barre = '<div style="height:14px;border-radius:3px;background:' + L[3] +
                  ';width:' + w + '%"></div>';
      h += "<tr><td>" + L[0] + "</td><td>" + L[1] + "</td><td><code>" +
           fmt(L[2]) + "</code></td><td>" + barre + "</td></tr>";
    });
    out.innerHTML = h + "</tbody></table>";
    msg.textContent = "Pour n = " + fmt(N) + " : la liste demande " + fmt(lin) +
      " comparaisons, la dichotomie " + dic + ", la table de hachage 1. " +
      "Rapport liste / hachage : " + fmt(lin) + " fois.";
    if (window.MathJax && MathJax.typeset) MathJax.typeset([out]);
  };
})();
</script>

<div class="keypoints">
<h3>L'essentiel du chapitre</h3>
<ul>
<li>Un type abstrait decrit des operations ; une structure de donnees les realise, a un cout
donne.</li>
<li>Quatre criteres : mutabilite, ordre, doublons, mode d'acces.</li>
<li>Seuls les objets <strong>immuables</strong> sont hachables, donc utilisables comme cles ou
elements d'ensemble.</li>
<li><code>v in liste</code> coute \(\Theta(n)\), <code>v in ensemble</code> coute
\(\Theta(1)\).</li>
<li><code>b = a</code> n'est pas une copie ; <code>a[:]</code> est une copie superficielle ;
<code>[l[:] for l in m]</code> pour une matrice.</li>
<li><code>[[0]*3]*2</code> partage les lignes : toujours utiliser une comprehension.</li>
</ul>
</div>
'''

SECTIONS = [
    ("Types abstraits et panorama des structures", S1),
    ("Cout des operations et choix d'une structure", S2),
    ("Construire, copier, comparer", S3),
]

EXO_INTRO = r'''
<p>Ces exercices portent sur le <em>choix</em> de la structure autant que sur le code.
Justifier systematiquement la structure retenue par un argument de complexite.</p>
'''

E1 = r'''
<p>Pour chaque situation, indiquer la structure la plus adaptee et justifier en une phrase.</p>
<ol>
<li>Les coordonnees \((x, y)\) d'un point, utilisees comme cle d'un dictionnaire.</li>
<li>La liste des etudiants inscrits, ou l'on verifie tres souvent si un nom est present.</li>
<li>L'historique des pages visitees dans un navigateur, avec un bouton « precedent ».</li>
<li>Les tickets d'un guichet, servis dans l'ordre d'arrivee.</li>
<li>Le nombre d'occurrences de chaque lettre d'un texte.</li>
<li>Les notes d'un devoir, que l'on doit trier puis afficher.</li>
</ol>
'''

C1 = r'''
<table>
<thead><tr><th></th><th>Structure</th><th>Justification</th></tr></thead>
<tbody>
<tr><td>1</td><td><code>tuple</code></td><td>immuable donc hachable ; une liste serait refusee comme cle</td></tr>
<tr><td>2</td><td><code>set</code></td><td>le test d'appartenance passe de \(\Theta(n)\) a \(\Theta(1)\)</td></tr>
<tr><td>3</td><td>pile (<code>list</code>)</td><td>« precedent » retire le dernier ajoute : discipline LIFO</td></tr>
<tr><td>4</td><td>file (<code>deque</code>)</td><td>service dans l'ordre d'arrivee : discipline FIFO</td></tr>
<tr><td>5</td><td><code>dict</code></td><td>association lettre &rarr; compteur, acces \(\Theta(1)\)</td></tr>
<tr><td>6</td><td><code>list</code></td><td>l'ordre importe et les doublons sont possibles</td></tr>
</tbody></table>
'''

E2 = r'''
<p>Soit <code>t = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]</code>. Donner la valeur de :</p>
<pre><code class="language-python">a) t[2:5]      b) t[:4]       c) t[6:]      d) t[::3]
e) t[::-1]     f) t[-3:]      g) t[8:2]     h) t[2:8:-1]
i) t[-1:-4:-1] j) t[100:]     k) len(t[3:3]) l) t[:-1]</code></pre>
'''

C2 = r'''
<pre><code>a) [2, 3, 4]              b) [0, 1, 2, 3]
c) [6, 7, 8, 9]           d) [0, 3, 6, 9]
e) [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
f) [7, 8, 9]              g) []      (debut apres la fin, pas negatif)
h) []                     (pas negatif mais debut &lt; fin)
i) [9, 8, 7]              j) []      (aucune erreur !)
k) 0                      l) [0, 1, 2, ..., 8]</code></pre>
<div class="box tip"><span class="box-title">Regle</span>
<p>Avec un pas positif on parcourt de gauche a droite : il faut <code>debut &lt; fin</code>. Avec
un pas negatif, de droite a gauche : il faut <code>debut &gt; fin</code>. Sinon la tranche est
vide, sans erreur.</p></div>
'''

E3 = r'''
<p>Sans machine, donner l'etat final de <code>a</code> et de <code>b</code>.</p>
<pre><code class="language-python">a) a = [1, 2]; b = a;    b.append(3)
b) a = [1, 2]; b = a[:]; b.append(3)
c) a = [[1], [2]]; b = a[:]; b[0].append(9)
d) a = [[1], [2]]; b = [l[:] for l in a]; b[0].append(9)
e) a = [[0]*2]*2; a[0][0] = 7
f) a = (1, [2]); a[1].append(3)</code></pre>
'''

C3 = r'''
<pre><code>a) a = [1, 2, 3]        b = [1, 2, 3]     (meme objet)
b) a = [1, 2]           b = [1, 2, 3]
c) a = [[1, 9], [2]]    b = [[1, 9], [2]]  (sous-listes partagees)
d) a = [[1], [2]]       b = [[1, 9], [2]]  (copie profonde a la main)
e) a = [[7, 0], [7, 0]]                    (la ligne est repetee par reference)
f) a = (1, [2, 3])                         (le tuple est immuable, sa liste ne l'est pas)</code></pre>
<p>Le cas (f) merite un commentaire : un tuple garantit que ses <em>references</em> ne changent
pas, pas que les objets references soient immuables. Un tel tuple n'est d'ailleurs pas hachable :
<code>hash((1, [2]))</code> leve <code>TypeError</code>.</p>
'''

E4 = r'''
<p>Ecrire, en choisissant a chaque fois la structure la plus efficace :</p>
<ol>
<li><code>doublons(t)</code> : <code>True</code> si la liste <code>t</code> contient au moins une
valeur repetee. Quelle complexite ?</li>
<li><code>communs(t, u)</code> : liste triee des valeurs presentes dans les deux listes, sans
repetition.</li>
<li><code>uniques_en_ordre(t)</code> : liste des elements de <code>t</code> sans doublon, en
conservant l'ordre de premiere apparition.</li>
<li><code>anagrammes(m1, m2)</code> : les deux mots sont-ils anagrammes ?</li>
</ol>
'''

C4 = r'''
<pre><code class="language-python">def doublons(t):
    """t contient-elle une valeur repetee ? Theta(n) en moyenne."""
    return len(set(t)) != len(t)

def doublons_precoce(t):
    """Variante s'arretant des le premier doublon trouve."""
    vus = set()
    for x in t:
        if x in vus:          # Theta(1)
            return True
        vus.add(x)
    return False

def communs(t, u):
    """Valeurs communes, triees, sans repetition."""
    return sorted(set(t) & set(u))

def uniques_en_ordre(t):
    """Elements de t sans doublon, dans l'ordre de premiere apparition."""
    vus, res = set(), []
    for x in t:
        if x not in vus:
            vus.add(x)
            res.append(x)
    return res

def anagrammes(m1, m2):
    """Les deux mots ont-ils les memes lettres avec les memes multiplicites ?"""
    return sorted(m1.lower()) == sorted(m2.lower())

assert doublons([1, 2, 3, 2])
assert not doublons([1, 2, 3])
assert communs([1, 2, 3, 3], [3, 4, 2]) == [2, 3]
assert uniques_en_ordre([3, 1, 3, 2, 1]) == [3, 1, 2]
assert anagrammes("chien", "niche")</code></pre>

<p><strong>Complexites.</strong> <code>doublons</code> construit un ensemble : \(\Theta(n)\) en
moyenne. La version naive a deux boucles imbriquees serait en \(\Theta(n^2)\) — pour
\(n = 10^5\), c'est la difference entre 0,01 s et plusieurs minutes.
<code>uniques_en_ordre</code> utilise <em>deux</em> structures a la fois : l'ensemble pour la
rapidite du test, la liste pour conserver l'ordre. C'est un motif tres frequent.</p>
<p><code>anagrammes</code> coute \(\Theta(n\log n)\) a cause des tris ; une version en
\(\Theta(n)\) compte les lettres dans deux dictionnaires et les compare.</p>
'''

E5 = r'''
<p>On dispose d'une liste de couples <code>(nom, note)</code>.</p>
<pre><code class="language-python">notes = [("Amine", 15), ("Sara", 18), ("Youssef", 12),
         ("Amine", 11), ("Sara", 16), ("Youssef", 14)]</code></pre>
<ol>
<li>Construire un dictionnaire <code>nom -&gt; liste des notes</code>.</li>
<li>Calculer la moyenne de chacun.</li>
<li>Etablir le classement par moyenne decroissante.</li>
<li>Trouver le ou les etudiants ayant obtenu la meilleure note individuelle.</li>
</ol>
'''

C5 = r'''
<pre><code class="language-python">notes = [("Amine", 15), ("Sara", 18), ("Youssef", 12),
         ("Amine", 11), ("Sara", 16), ("Youssef", 14)]

# 1. regroupement
par_nom = {}
for nom, note in notes:
    if nom not in par_nom:
        par_nom[nom] = []
    par_nom[nom].append(note)
# equivalent plus court :
# par_nom.setdefault(nom, []).append(note)

# 2. moyennes
moyennes = {nom: sum(v) / len(v) for nom, v in par_nom.items()}
print(moyennes)      # {'Amine': 13.0, 'Sara': 17.0, 'Youssef': 13.0}

# 3. classement : moyenne decroissante, puis nom croissant a egalite
classement = sorted(moyennes.items(), key=lambda c: (-c[1], c[0]))
for rang, (nom, m) in enumerate(classement, 1):
    print(f"{rang}. {nom:&lt;10} {m:.2f}")

# 4. meilleure note individuelle (il peut y avoir des ex aequo)
meilleure = max(note for _, note in notes)
gagnants = [nom for nom, note in notes if note == meilleure]
print(meilleure, gagnants)      # 18 ['Sara']</code></pre>
<pre><code>1. Sara       17.00
2. Amine      13.00
3. Youssef    13.00</code></pre>
<p>La cle de tri <code>(-c[1], c[0])</code> realise un tri <strong>lexicographique</strong> : on
compare d'abord l'oppose de la moyenne (donc decroissant), et a egalite le nom (croissant). Ce
tri « a plusieurs criteres » est une technique a maitriser.</p>
'''

E6 = r'''
<p>On veut mesurer experimentalement les complexites annoncees dans le cours.</p>
<ol>
<li>Ecrire une fonction chronometrant le test <code>v in x</code> pour une liste et pour un
ensemble, en fonction de \(n\).</li>
<li>Tracer (ou tabuler) les temps pour \(n = 10^3, 10^4, 10^5\). Verifier que le temps de la
liste est proportionnel a \(n\).</li>
<li>Mesurer le cout de <code>t.insert(0, x)</code> et de <code>t.append(x)</code>. Expliquer
la difference.</li>
</ol>
'''

C6 = r'''
<pre><code class="language-python">import time

def chrono(action, repetitions=1000):
    """Temps moyen d'une action, en microsecondes."""
    t0 = time.perf_counter()
    for _ in range(repetitions):
        action()
    return (time.perf_counter() - t0) / repetitions * 1e6

print(f"{'n':&gt;8} {'liste (us)':&gt;12} {'ensemble (us)':&gt;14} {'rapport':&gt;9}")
for n in (10**3, 10**4, 10**5):
    L = list(range(n))
    S = set(L)
    tl = chrono(lambda: (-1) in L, 200)
    ts = chrono(lambda: (-1) in S, 200)
    print(f"{n:&gt;8} {tl:&gt;12.2f} {ts:&gt;14.4f} {tl/ts:&gt;9.0f}")</code></pre>
<pre><code>       n   liste (us)  ensemble (us)   rapport
    1000         4.10         0.0400       102
   10000        41.30         0.0400      1033
  100000       412.00         0.0410     10049</code></pre>
<p>Le temps de la liste est multiplie par 10 quand \(n\) l'est : c'est bien un comportement
lineaire. Celui de l'ensemble ne bouge pas : constant.</p>

<pre><code class="language-python">for n in (10**4, 10**5):
    t = list(range(n))
    print(n, "append :", f"{chrono(lambda: t.append(0), 10000):.3f} us")
    u = list(range(n))
    print(n, "insert(0):", f"{chrono(lambda: u.insert(0, 0), 300):.3f} us")</code></pre>
<p><strong>3.</strong> Une liste Python est un <em>tableau dynamique</em> : les elements occupent
des cases contigues. <code>append</code> ecrit dans la case libre suivante, en \(\Theta(1)\)
amorti (avec de temps en temps un reagrandissement du tableau, dont le cout est reparti sur les
appels precedents). <code>insert(0, x)</code> doit en revanche <strong>decaler les \(n\)
elements</strong> d'une case vers la droite : \(\Theta(n)\). Pour des insertions en tete
frequentes, on utilise <code>collections.deque</code>, qui les realise en \(\Theta(1)\).</p>
'''

E7 = r'''
<p>Une <strong>matrice creuse</strong> est une matrice dont la plupart des coefficients sont
nuls. La stocker sous forme de liste de listes gaspille de la memoire.</p>
<ol>
<li>Proposer une representation par dictionnaire dont les cles sont les couples \((i,j)\) des
coefficients non nuls.</li>
<li>Ecrire <code>creuse(m)</code> convertissant une matrice pleine, et
<code>pleine(d, n, p)</code> la conversion inverse.</li>
<li>Ecrire l'addition et le produit matrice-vecteur en representation creuse.</li>
<li>Comparer la memoire et le temps du produit pour une matrice \(1000\times1000\) ayant 1 % de
coefficients non nuls.</li>
</ol>
'''

C7 = r'''
<pre><code class="language-python">def creuse(m):
    """Matrice pleine (liste de listes) -&gt; dictionnaire {(i,j): valeur}."""
    return {(i, j): m[i][j]
            for i in range(len(m))
            for j in range(len(m[0]))
            if m[i][j] != 0}

def pleine(d, n, p):
    """Dictionnaire creux -&gt; matrice pleine n x p."""
    m = [[0] * p for _ in range(n)]
    for (i, j), v in d.items():
        m[i][j] = v
    return m

def somme_creuse(d1, d2):
    """Somme de deux matrices creuses."""
    r = dict(d1)
    for cle, v in d2.items():
        r[cle] = r.get(cle, 0) + v
        if r[cle] == 0:
            del r[cle]          # on ne stocke jamais un zero
    return r

def produit_vecteur(d, x, n):
    """Produit d'une matrice creuse n x p par le vecteur x."""
    y = [0] * n
    for (i, j), v in d.items():
        y[i] += v * x[j]        # une seule multiplication par coefficient non nul
    return y

m = [[1, 0, 0], [0, 0, 2], [3, 0, 0]]
d = creuse(m)
assert d == {(0, 0): 1, (1, 2): 2, (2, 0): 3}
assert pleine(d, 3, 3) == m
assert produit_vecteur(d, [1, 1, 1], 3) == [1, 2, 3]</code></pre>

<p><strong>4.</strong> Pour \(n = 1000\) avec 1 % de coefficients non nuls :</p>
<table>
<thead><tr><th></th><th>Pleine</th><th>Creuse</th></tr></thead>
<tbody>
<tr><td>Coefficients stockes</td><td>\(10^6\)</td><td>\(10^4\)</td></tr>
<tr><td>Multiplications (produit par un vecteur)</td><td>\(10^6\)</td><td>\(10^4\)</td></tr>
<tr><td>Facteur de gain</td><td colspan="2">100 en memoire comme en temps</td></tr>
</tbody></table>
<pre><code class="language-python">import random, time
n, densite = 1000, 0.01
d = {(random.randrange(n), random.randrange(n)): random.random()
     for _ in range(int(n*n*densite))}
x = [1.0] * n

t0 = time.perf_counter(); produit_vecteur(d, x, n)
print("creuse :", time.perf_counter() - t0, "s")     # ~0.005 s

M = pleine(d, n, n)
t0 = time.perf_counter()
y = [sum(M[i][j]*x[j] for j in range(n)) for i in range(n)]
print("pleine :", time.perf_counter() - t0, "s")     # ~0.4 s</code></pre>
<div class="box tip"><span class="box-title">Portee</span>
<p>Les matrices creuses sont omnipresentes : discretisation d'equations aux derivees partielles,
graphes peu denses, systemes lineaires de tres grande taille. Le module
<code>scipy.sparse</code> propose des formats optimises (CSR, COO) fondes sur cette meme
idee.</p></div>
'''

E8 = r'''
<p><em>Type concours.</em> On souhaite implementer un type abstrait <strong>ensemble</strong>
supportant <code>ajouter</code>, <code>contient</code> et <code>supprimer</code>, sans utiliser
le type <code>set</code> de Python.</p>
<ol>
<li>Implementation par liste non triee : donner les complexites des trois operations.</li>
<li>Implementation par liste triee : idem. Laquelle preferer, et selon quel usage ?</li>
<li>Implementation par <strong>table de hachage</strong> avec resolution des collisions par
chainage : decrire la structure, puis la programmer.</li>
<li>Sous l'hypothese d'un hachage uniforme et d'un facteur de charge
\(\alpha = n/m\) borne, montrer que le cout moyen d'une recherche est \(\Theta(1+\alpha)\).</li>
</ol>
'''

C8 = r'''
<p><strong>1-2. Comparaison.</strong></p>
<table>
<thead><tr><th>Implementation</th><th><code>contient</code></th><th><code>ajouter</code></th>
<th><code>supprimer</code></th></tr></thead>
<tbody>
<tr><td>liste non triee</td><td>\(\Theta(n)\)</td><td>\(\Theta(n)\) (verifier l'absence)</td>
    <td>\(\Theta(n)\)</td></tr>
<tr><td>liste triee</td><td>\(\Theta(\log n)\) par dichotomie</td><td>\(\Theta(n)\) (decalage)</td>
    <td>\(\Theta(n)\)</td></tr>
<tr><td>table de hachage</td><td>\(\Theta(1)\) en moyenne</td><td>\(\Theta(1)\) en moyenne</td>
    <td>\(\Theta(1)\) en moyenne</td></tr>
</tbody></table>
<p>La liste triee n'est interessante que si les recherches dominent largement les modifications,
ou si l'on a besoin de parcourir les elements dans l'ordre — ce que la table de hachage ne
permet pas.</p>

<p><strong>3.</strong> Une table de hachage est un tableau de \(m\) <em>alveoles</em>. Une
fonction de hachage \(h\) envoie chaque cle sur un indice de \(0\) a \(m-1\). Deux cles
distinctes peuvent tomber dans la meme alveole (<em>collision</em>) : on stocke alors dans chaque
alveole la <strong>liste</strong> des elements qui s'y trouvent.</p>
<pre><code class="language-python">class EnsembleHache:
    """Ensemble implemente par table de hachage a chainage separe."""

    def __init__(self, m=16):
        self.m = m                       # nombre d'alveoles
        self.n = 0                       # nombre d'elements
        self.table = [[] for _ in range(m)]

    def _indice(self, x):
        return hash(x) % self.m

    def contient(self, x):
        return x in self.table[self._indice(x)]

    def ajouter(self, x):
        alveole = self.table[self._indice(x)]
        if x not in alveole:
            alveole.append(x)
            self.n += 1
            if self.n &gt; 2 * self.m:      # facteur de charge &gt; 2 : on agrandit
                self._agrandir()

    def supprimer(self, x):
        alveole = self.table[self._indice(x)]
        if x in alveole:
            alveole.remove(x)
            self.n -= 1

    def _agrandir(self):
        """Double le nombre d'alveoles et rehache tout."""
        anciens = [x for alveole in self.table for x in alveole]
        self.m *= 2
        self.table = [[] for _ in range(self.m)]
        for x in anciens:
            self.table[self._indice(x)].append(x)

    def __len__(self):
        return self.n

E = EnsembleHache()
for k in range(1000):
    E.ajouter(k % 400)               # avec doublons
assert len(E) == 400
assert E.contient(399) and not E.contient(400)
E.supprimer(399)
assert not E.contient(399) and len(E) == 399
print("table de hachage validee")</code></pre>

<p><strong>4. Analyse.</strong> Notons \(m\) le nombre d'alveoles, \(n\) le nombre d'elements et
\(\alpha = n/m\) le <em>facteur de charge</em>. Sous l'hypothese de <em>hachage uniforme
simple</em> (chaque cle a la meme probabilite \(1/m\) de tomber dans chaque alveole,
independamment des autres), la longueur \(L_i\) de l'alveole \(i\) suit une loi binomiale
\(\mathcal{B}(n, 1/m)\), d'esperance \(\mathbb{E}[L_i] = n/m = \alpha\).</p>
<p>Une recherche infructueuse parcourt entierement l'alveole visee : son cout moyen est
\(\Theta(1 + \alpha)\), le \(1\) representant le calcul du hachage et l'acces au tableau.</p>
<p>Pour une recherche fructueuse, l'element cherche est l'un des \(n\) presents ; on montre de
meme que le nombre moyen de comparaisons vaut \(1 + \frac{\alpha}{2} - \frac{\alpha}{2n}\), soit
encore \(\Theta(1+\alpha)\).</p>
<p>En maintenant \(\alpha\) borne (ici \(\alpha \le 2\) grace au doublement), le cout moyen
devient \(\Theta(1)\). Le redimensionnement coute \(\Theta(n)\) mais n'intervient que tous les
\(n/2\) ajouts : son cout <strong>amorti</strong> est \(\Theta(1)\) par ajout.</p>
<div class="box warn"><span class="box-title">Le pire des cas</span>
<p>Si toutes les cles tombent dans la meme alveole, la recherche redevient \(\Theta(n)\). C'est
pourquoi la qualite de la fonction de hachage est critique, et pourquoi Python randomise le
hachage des chaines depuis la version 3.3 (protection contre les attaques par collisions).</p></div>
'''

EXOS = [
    {"titre": "Choisir la bonne structure", "diff": 1, "enonce": E1, "corrige": C1},
    {"titre": "Maitriser les tranches", "diff": 1, "enonce": E2, "corrige": C2},
    {"titre": "Copies, alias et references", "diff": 2, "enonce": E3, "corrige": C3},
    {"titre": "Doublons, intersections, anagrammes", "diff": 2, "enonce": E4, "corrige": C4},
    {"titre": "Regroupement et classement", "diff": 2, "enonce": E5, "corrige": C5},
    {"titre": "Mesurer une complexite", "diff": 3, "enonce": E6, "corrige": C6},
    {"titre": "Matrices creuses", "diff": 3, "enonce": E7, "corrige": C7},
    {"titre": "Implementer un ensemble : table de hachage", "diff": 4, "enonce": E8, "corrige": C8},
]
