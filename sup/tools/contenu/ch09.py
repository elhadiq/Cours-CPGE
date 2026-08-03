# -*- coding: utf-8 -*-
"""Chapitre 9 — Tuples, dictionnaires et ensembles."""

S1 = r'''
<div class="box def"><span class="box-title">Definition</span>
<p>Un <strong>tuple</strong> (ou \(n\)-uplet) est une sequence <strong>ordonnee</strong> et
<strong>immuable</strong>. Il se note entre parentheses, mais ce sont en realite les
<em>virgules</em> qui le creent.</p></div>

<pre><code class="language-python">t = (1, 2, 3)
t = 1, 2, 3            # les parentheses sont facultatives
t = ()                 # tuple vide
t = (5,)               # tuple a UN element : la virgule est obligatoire
t = (5)                # ce n'est PAS un tuple, c'est l'entier 5
len((5,)), len((5))    # TypeError sur le second : un int n'a pas de longueur</code></pre>

<pre><code class="language-python">t = (10, 20, 30)
t[0]           # 10        indexation comme une liste
t[1:]          # (20, 30)  tranche
len(t)         # 3
20 in t        # True
t[0] = 99      # TypeError : les tuples sont immuables
t = t + (40,)  # on construit un NOUVEAU tuple</code></pre>

<h3>Pourquoi des tuples ?</h3>
<table>
<thead><tr><th>Raison</th><th>Explication</th></tr></thead>
<tbody>
<tr><td><strong>Hachabilite</strong></td><td>un tuple d'objets immuables peut servir de cle de
dictionnaire ou d'element d'ensemble ; une liste ne le peut pas</td></tr>
<tr><td><strong>Securite</strong></td><td>l'immuabilite garantit qu'aucune fonction ne modifiera
la donnee par effet de bord</td></tr>
<tr><td><strong>Semantique</strong></td><td>on l'utilise pour un enregistrement heterogene
(<code>(nom, age, ville)</code>) plutot que pour une collection homogene</td></tr>
<tr><td><strong>Retours multiples</strong></td><td><code>return a, b</code> construit un tuple
implicite</td></tr>
</tbody></table>

<pre><code class="language-python">grille = {}
grille[(0, 0)] = "depart"            # cle-tuple : coordonnees
grille[(3, 4)] = "arrivee"
grille[[0, 0]]                       # TypeError: unhashable type: 'list'</code></pre>

<h3>Deballage (unpacking)</h3>
<pre><code class="language-python">a, b = (1, 2)                  # deballage
a, b = b, a                    # echange (le membre droit est un tuple)
q, r = divmod(17, 5)           # une fonction renvoyant deux valeurs
x, *reste = (1, 2, 3, 4)       # x = 1, reste = [2, 3, 4]
*debut, z = (1, 2, 3)          # debut = [1, 2], z = 3
(a, b), c = (1, 2), 3          # deballage imbrique

for i, (nom, note) in enumerate([("Sara", 18), ("Amine", 15)]):
    print(i, nom, note)</code></pre>

<div class="box warn"><span class="box-title">Immuable ne veut pas dire constant</span>
<pre><code class="language-python">t = (1, [2, 3])
t[1].append(4)         # AUTORISE : on modifie la LISTE, pas le tuple
print(t)               # (1, [2, 3, 4])
hash(t)                # TypeError : le tuple n'est pas hachable</code></pre>
<p>Un tuple garantit que ses <em>references</em> ne changent pas. Il n'est hachable que si tous
ses elements le sont.</p></div>
'''

S2 = r'''
<div class="box def"><span class="box-title">Definition — Dictionnaire</span>
<p>Un <strong>dictionnaire</strong> associe a des <em>cles</em> (hachables, donc immuables et
distinctes) des <em>valeurs</em> quelconques. C'est une <strong>table de hachage</strong> :
l'acces, l'ajout et la suppression coutent \(\Theta(1)\) en moyenne, quelle que soit la
taille.</p></div>

<pre><code class="language-python">d = {}                                    # vide
d = {"a": 1, "b": 2}                      # en extension
d = dict(a=1, b=2)                        # par mots-cles
d = dict([("a", 1), ("b", 2)])            # depuis une liste de couples
d = {c: ord(c) for c in "abc"}            # en comprehension</code></pre>

<h3>Operations</h3>
<pre><code class="language-python">d = {"a": 1, "b": 2}

d["a"]              # 1
d["z"]              # KeyError !
d.get("z")          # None       : pas d'exception
d.get("z", 0)       # 0          : valeur par defaut
d["c"] = 3          # ajout
d["a"] = 10         # modification
del d["b"]          # suppression   (KeyError si absente)
d.pop("b", None)    # suppression sans risque
"a" in d            # True        : le test porte sur les CLES
len(d)              # nombre de couples</code></pre>

<h3>Parcours</h3>
<pre><code class="language-python">d = {"a": 1, "b": 2, "c": 3}

for cle in d:                       # par defaut : les CLES
    print(cle, d[cle])

for cle in d.keys():                # explicite
    ...
for valeur in d.values():
    ...
for cle, valeur in d.items():       # la forme la plus utile
    print(f"{cle} -&gt; {valeur}")

sorted(d)                           # ['a', 'b', 'c'] : les cles triees
sorted(d.items(), key=lambda c: -c[1])   # par valeur decroissante</code></pre>
<p>Depuis Python 3.7, un dictionnaire conserve l'<strong>ordre d'insertion</strong> des cles.
C'est une garantie du langage, mais il ne faut pas confondre cela avec un ordre <em>trie</em>.</p>

<h3>Motifs indispensables</h3>
<div class="box method"><span class="box-title">Comptage</span>
<pre><code class="language-python">def frequences(sequence):
    """Dictionnaire element -&gt; nombre d'occurrences. Theta(n)."""
    f = {}
    for x in sequence:
        f[x] = f.get(x, 0) + 1      # get evite le KeyError au premier passage
    return f

assert frequences("abracadabra")["a"] == 5</code></pre></div>

<div class="box method"><span class="box-title">Regroupement</span>
<pre><code class="language-python">def regroupe(couples):
    """[(cle, val), ...] -&gt; {cle: [val, ...]}"""
    d = {}
    for cle, val in couples:
        d.setdefault(cle, []).append(val)
    return d

assert regroupe([("a", 1), ("b", 2), ("a", 3)]) == {"a": [1, 3], "b": [2]}</code></pre>
<p><code>d.setdefault(k, v)</code> renvoie <code>d[k]</code> si la cle existe, sinon l'insere avec
la valeur <code>v</code> et la renvoie. C'est l'idiome standard pour construire un dictionnaire de
listes.</p></div>

<div class="box method"><span class="box-title">Memoisation</span>
<pre><code class="language-python">cache = {}
def fib(n):
    """Fibonacci memoise : Theta(n) au lieu de Theta(phi^n)."""
    if n &lt; 2:
        return n
    if n not in cache:
        cache[n] = fib(n-1) + fib(n-2)
    return cache[n]

assert fib(100) == 354224848179261915075</code></pre></div>

<h3>Inversion et indexation</h3>
<pre><code class="language-python">d = {"a": 1, "b": 2}
inverse = {v: k for k, v in d.items()}        # {1: 'a', 2: 'b'}</code></pre>
<div class="box warn"><span class="box-title">Attention</span>
<p>L'inversion n'est correcte que si les valeurs sont deux a deux distinctes ; sinon des cles
sont ecrasees silencieusement. Pour le cas general, il faut inverser vers un dictionnaire de
listes.</p></div>
'''

S3 = r'''
<div class="box def"><span class="box-title">Definition — Ensemble</span>
<p>Un <strong>ensemble</strong> (<code>set</code>) est une collection <strong>non ordonnee</strong>,
<strong>sans doublon</strong>, d'objets hachables. C'est un dictionnaire sans les valeurs : le
test d'appartenance coute \(\Theta(1)\) en moyenne.</p></div>

<pre><code class="language-python">e = set()                    # ensemble VIDE ({} donnerait un dictionnaire !)
e = {1, 2, 3}
e = set([1, 2, 2, 3])        # {1, 2, 3} : les doublons disparaissent
e = {c for c in "abracadabra"}   # {'a', 'b', 'r', 'c', 'd'}

e.add(4)                     # ajout
e.discard(9)                 # suppression sans erreur si absent
e.remove(9)                  # KeyError si absent
3 in e                       # Theta(1)
len(e)</code></pre>

<h3>Operations ensemblistes</h3>
<table>
<thead><tr><th>Notation</th><th>Methode</th><th>Sens</th></tr></thead>
<tbody>
<tr><td><code>A | B</code></td><td><code>union</code></td><td>\(A \cup B\)</td></tr>
<tr><td><code>A &amp; B</code></td><td><code>intersection</code></td><td>\(A \cap B\)</td></tr>
<tr><td><code>A - B</code></td><td><code>difference</code></td><td>\(A \setminus B\)</td></tr>
<tr><td><code>A ^ B</code></td><td><code>symmetric_difference</code></td><td>\(A \Delta B\)</td></tr>
<tr><td><code>A &lt;= B</code></td><td><code>issubset</code></td><td>\(A \subset B\)</td></tr>
<tr><td><code>A &gt;= B</code></td><td><code>issuperset</code></td><td>\(A \supset B\)</td></tr>
</tbody></table>
<pre><code class="language-python">A = {1, 2, 3, 4}
B = {3, 4, 5}
A | B      # {1, 2, 3, 4, 5}
A &amp; B      # {3, 4}
A - B      # {1, 2}
A ^ B      # {1, 2, 5}
{1, 2} &lt;= A    # True</code></pre>
<p>Ces operations coutent \(\Theta(|A| + |B|)\) : elles sont bien plus rapides que les boucles
imbriquees equivalentes, en \(\Theta(|A|\cdot|B|)\).</p>

<div class="viz" id="viz-ens">
<div class="viz-title">Operations ensemblistes : diagramme interactif</div>
<div class="viz-controls" style="border-top:none;padding-top:0;margin-top:0">
  <label style="font-size:.9rem">A = <input type="text" id="es-a" value="1,2,3,4" size="14"></label>
  <label style="font-size:.9rem">B = <input type="text" id="es-b" value="3,4,5" size="14"></label>
  <button id="es-u">A | B</button>
  <button id="es-i">A &amp; B</button>
  <button id="es-d">A - B</button>
  <button id="es-s">A ^ B</button>
</div>
<div class="viz-stage" id="es-stage" style="min-height:150px;align-items:center"></div>
<div class="viz-status" id="es-msg">Choisir une operation.</div>
</div>

<script>
(function () {
  var stage = document.getElementById("es-stage");
  var msg = document.getElementById("es-msg");

  function lire(id) {
    var v = document.getElementById(id).value.split(",")
              .map(function (s) { return s.trim(); })
              .filter(function (s) { return s.length; });
    return v.filter(function (x, i) { return v.indexOf(x) === i; });
  }

  function dessine(A, B, res, nom, formule) {
    var dedans = function (x) { return res.indexOf(x) >= 0; };
    var seulA = A.filter(function (x) { return B.indexOf(x) < 0; });
    var inter = A.filter(function (x) { return B.indexOf(x) >= 0; });
    var seulB = B.filter(function (x) { return A.indexOf(x) < 0; });

    function zone(titre, elems, couleur) {
      var h = '<div style="text-align:center;min-width:110px"><div style="font-size:.72rem;' +
              'color:var(--color-muted);letter-spacing:.06em;margin-bottom:6px">' + titre +
              '</div><div style="display:flex;gap:4px;flex-wrap:wrap;justify-content:center;' +
              'min-height:44px;padding:8px;border-radius:10px;background:' + couleur + '">';
      if (!elems.length) h += '<span style="color:var(--color-muted);font-size:.8rem">&empty;</span>';
      elems.forEach(function (x) {
        h += '<div class="cell' + (dedans(x) ? " found" : " excluded") + '">' + x + "</div>";
      });
      return h + "</div></div>";
    }

    stage.innerHTML =
      '<div style="display:flex;gap:14px;align-items:center;flex-wrap:wrap;justify-content:center">' +
      zone("A seul", seulA, "var(--prop-bg)") +
      zone("A &cap; B", inter, "var(--method-bg)") +
      zone("B seul", seulB, "var(--d2-bg)") + "</div>";
    msg.textContent = nom + " = {" + res.join(", ") + "}   (" + res.length +
      " element(s)).  " + formule;
  }

  function op(f, nom, formule) {
    return function () {
      var A = lire("es-a"), B = lire("es-b");
      dessine(A, B, f(A, B), nom, formule);
    };
  }
  document.getElementById("es-u").onclick = op(
    function (A, B) { return A.concat(B.filter(function (x) { return A.indexOf(x) < 0; })); },
    "A | B", "L'union contient les elements d'au moins un des deux ensembles.");
  document.getElementById("es-i").onclick = op(
    function (A, B) { return A.filter(function (x) { return B.indexOf(x) >= 0; }); },
    "A & B", "L'intersection contient les elements communs aux deux.");
  document.getElementById("es-d").onclick = op(
    function (A, B) { return A.filter(function (x) { return B.indexOf(x) < 0; }); },
    "A - B", "La difference contient les elements de A qui ne sont pas dans B.");
  document.getElementById("es-s").onclick = op(
    function (A, B) {
      return A.filter(function (x) { return B.indexOf(x) < 0; })
        .concat(B.filter(function (x) { return A.indexOf(x) < 0; }));
    },
    "A ^ B", "La difference symetrique : les elements d'exactement un des deux ensembles.");
})();
</script>

<h3>Tableau de synthese</h3>
<table>
<thead><tr><th></th><th><code>list</code></th><th><code>tuple</code></th>
<th><code>dict</code></th><th><code>set</code></th></tr></thead>
<tbody>
<tr><td>Ordonne</td><td>oui</td><td>oui</td><td>ordre d'insertion</td><td>non</td></tr>
<tr><td>Mutable</td><td>oui</td><td>non</td><td>oui</td><td>oui</td></tr>
<tr><td>Doublons</td><td>oui</td><td>oui</td><td>cles distinctes</td><td>non</td></tr>
<tr><td>Hachable</td><td>non</td><td>oui*</td><td>non</td><td>non**</td></tr>
<tr><td>Acces</td><td>indice</td><td>indice</td><td>cle</td><td>appartenance</td></tr>
<tr><td>Cout de <code>in</code></td><td>\(\Theta(n)\)</td><td>\(\Theta(n)\)</td>
    <td>\(\Theta(1)\)</td><td>\(\Theta(1)\)</td></tr>
</tbody></table>
<p style="font-size:.9em;color:var(--color-muted)">* si tous ses elements le sont &mdash;
** un <code>frozenset</code>, lui, est hachable.</p>

<div class="keypoints">
<h3>L'essentiel du chapitre</h3>
<ul>
<li>Un tuple a un element s'ecrit <code>(x,)</code> : c'est la virgule qui compte.</li>
<li>Seuls les objets hachables (donc immuables) peuvent etre cles ou elements d'ensemble.</li>
<li><code>d.get(k, defaut)</code> evite les <code>KeyError</code> ;
<code>d.setdefault(k, [])</code> construit un dictionnaire de listes.</li>
<li><code>set()</code> cree un ensemble vide ; <code>{}</code> cree un dictionnaire vide.</li>
<li>Les operations <code>|</code>, <code>&amp;</code>, <code>-</code>, <code>^</code> remplacent
des boucles imbriquees et font gagner un ordre de grandeur.</li>
<li>Comptage, regroupement, memoisation : les trois motifs a maitriser.</li>
</ul>
</div>
'''

SECTIONS = [
    ("Les tuples : sequences immuables", S1),
    ("Les dictionnaires : associer une valeur a une cle", S2),
    ("Les ensembles et synthese des structures", S3),
]

EXO_INTRO = r'''
<p>La bonne structure divise souvent la complexite par un facteur \(n\) : justifier chaque choix.</p>
'''

E1 = r'''
<p>Predire le resultat, ou l'erreur.</p>
<pre><code class="language-python">a) len((1))                 b) len((1,))
c) {1, 2} == {2, 1}         d) [1, 2] == [2, 1]
e) {"a": 1}["b"]            f) {"a": 1}.get("b", 0)
g) set()                    h) type({})
i) {[1]}                    j) {(1,): "x"}
k) len({1, 1.0, True})      l) {1, 2} | {2, 3}</code></pre>
'''

C1 = r'''
<pre><code>a) TypeError : (1) est l'entier 1
b) 1
c) True   : un ensemble n'est pas ordonne
d) False  : une liste l'est
e) KeyError: 'b'
f) 0
g) set()  : l'ensemble vide
h) &lt;class 'dict'&gt;   : {} est un DICTIONNAIRE vide
i) TypeError: unhashable type: 'list'
j) {(1,): 'x'}      : un tuple est une cle valide
k) 1      : 1 == 1.0 == True, un seul element est conserve
l) {1, 2, 3}</code></pre>
<p>Le point (k) est subtil : l'appartenance a un ensemble se decide par <code>==</code> apres
comparaison des hachages. Comme <code>hash(1) == hash(1.0) == hash(True)</code> et que ces trois
valeurs sont egales, l'ensemble n'en garde qu'une (la premiere inseree).</p>
'''

E2 = r'''
<p>A partir d'une chaine de texte :</p>
<ol>
<li>Compter les occurrences de chaque lettre.</li>
<li>Trouver la lettre la plus frequente.</li>
<li>Determiner les lettres de l'alphabet absentes du texte.</li>
<li>Le texte est-il un <strong>pangramme</strong> (contient les 26 lettres) ?</li>
</ol>
'''

C2 = r'''
<pre><code class="language-python">from string import ascii_lowercase as ALPHABET

def frequences(texte):
    """Dictionnaire lettre -&gt; occurrences. Theta(n)."""
    f = {}
    for c in texte.lower():
        if c in ALPHABET:
            f[c] = f.get(c, 0) + 1
    return f

def plus_frequente(texte):
    """Lettre la plus frequente (la plus petite en cas d'egalite)."""
    f = frequences(texte)
    if not f:
        return None
    return min(f, key=lambda c: (-f[c], c))

def absentes(texte):
    """Lettres de l'alphabet absentes, triees. Theta(n)."""
    return sorted(set(ALPHABET) - set(texte.lower()))

def est_pangramme(texte):
    """Le texte contient-il les 26 lettres ? Theta(n)."""
    return set(ALPHABET) &lt;= set(texte.lower())

t = "Portez ce vieux whisky au juge blond qui fume"
assert est_pangramme(t)
assert absentes("abc") == sorted(set(ALPHABET) - {"a", "b", "c"})
print(frequences("abracadabra"))     # {'a': 5, 'b': 2, 'r': 2, 'c': 1, 'd': 1}
print(plus_frequente("abracadabra")) # 'a'</code></pre>
<p>La cle <code>lambda c: (-f[c], c)</code> avec <code>min</code> realise : frequence maximale
d'abord, puis ordre alphabetique a egalite. Le test de pangramme en une ligne grace a
l'inclusion d'ensembles est bien plus lisible qu'une boucle sur 26 lettres.</p>
'''

E3 = r'''
<p>Deux listes de nombres <code>t</code> et <code>u</code> etant donnees, ecrire des fonctions
renvoyant, avec la meilleure complexite possible :</p>
<ol>
<li>les elements communs, sans doublon ;</li>
<li>les elements de <code>t</code> absents de <code>u</code> ;</li>
<li>les elements presents dans exactement une des deux listes ;</li>
<li>un booleen indiquant si les deux listes ont les memes elements (independamment de l'ordre et
des repetitions) ;</li>
<li>un booleen indiquant si elles sont permutation l'une de l'autre (memes elements <em>avec les
memes multiplicites</em>).</li>
</ol>
'''

C3 = r'''
<pre><code class="language-python">def communs(t, u):
    """Theta(n + m)."""
    return sorted(set(t) &amp; set(u))

def dans_t_pas_u(t, u):
    return sorted(set(t) - set(u))

def exclusifs(t, u):
    return sorted(set(t) ^ set(u))

def memes_elements(t, u):
    return set(t) == set(u)

def est_permutation(t, u):
    """Memes elements avec memes multiplicites. Theta(n + m)."""
    if len(t) != len(u):
        return False
    f = {}
    for x in t:
        f[x] = f.get(x, 0) + 1
    for x in u:
        if x not in f:
            return False
        f[x] -= 1
        if f[x] == 0:
            del f[x]
    return not f

assert communs([1, 2, 2, 3], [2, 3, 4]) == [2, 3]
assert memes_elements([1, 1, 2], [2, 1])
assert not est_permutation([1, 1, 2], [2, 1])
assert est_permutation([1, 1, 2], [1, 2, 1])</code></pre>
<p>Les quatre premieres fonctions coutent \(\Theta(n+m)\) en moyenne. Sans ensembles, il faudrait
des boucles imbriquees en \(\Theta(nm)\). La cinquieme se resout aussi par
<code>sorted(t) == sorted(u)</code>, mais en \(\Theta(n\log n)\) au lieu de \(\Theta(n)\).</p>
'''

E4 = r'''
<p>On represente un <strong>graphe non oriente</strong> par un dictionnaire d'adjacence :
<code>{sommet: ensemble des voisins}</code>.</p>
<pre><code class="language-python">G = {"A": {"B", "C"}, "B": {"A", "D"}, "C": {"A"}, "D": {"B"}}</code></pre>
<ol>
<li>Ecrire <code>degre(G, s)</code> et <code>aretes(G)</code> (chaque arete comptee une fois).</li>
<li>Verifier le lemme des poignees de main :
\(\sum_s \deg(s) = 2\,|E|\).</li>
<li>Ecrire <code>est_coherent(G)</code> verifiant la symetrie de la relation d'adjacence.</li>
<li>Ecrire <code>voisins_a_distance_2(G, s)</code>.</li>
</ol>
'''

C4 = r'''
<pre><code class="language-python">def degre(G, s):
    """Nombre de voisins de s. Theta(1)."""
    return len(G[s])

def aretes(G):
    """Ensemble des aretes, chacune representee par un frozenset. Theta(|V| + |E|)."""
    E = set()
    for s, vs in G.items():
        for v in vs:
            E.add(frozenset((s, v)))       # frozenset : non oriente et hachable
    return E

def est_coherent(G):
    """Tout voisin declare declare-t-il en retour ?"""
    for s, vs in G.items():
        for v in vs:
            if v not in G or s not in G[v]:
                return False
    return True

def voisins_a_distance_2(G, s):
    """Sommets a distance exactement 2 de s."""
    d1 = G[s]
    d2 = set()
    for v in d1:
        d2 |= G[v]
    return d2 - d1 - {s}

G = {"A": {"B", "C"}, "B": {"A", "D"}, "C": {"A"}, "D": {"B"}}
assert est_coherent(G)
assert len(aretes(G)) == 3
assert sum(degre(G, s) for s in G) == 2 * len(aretes(G))     # poignees de main
assert voisins_a_distance_2(G, "A") == {"D"}</code></pre>
<p><strong>Lemme des poignees de main.</strong> Chaque arete \(\{u,v\}\) contribue exactement 1 au
degre de \(u\) et 1 a celui de \(v\), donc 2 a la somme totale. D'ou
\(\sum_s \deg(s) = 2|E|\). Corollaire immediat : dans tout graphe, le nombre de sommets de degre
impair est <strong>pair</strong>.</p>
<p>L'usage de <code>frozenset</code> pour une arete non orientee est un idiome utile :
<code>frozenset({"A","B"}) == frozenset({"B","A"})</code>, et c'est hachable donc stockable dans
un <code>set</code>.</p>
'''

E5 = r'''
<p>Un <strong>compteur multi-ensemble</strong> associe a chaque element sa multiplicite.</p>
<ol>
<li>Ecrire <code>union_multi(c1, c2)</code> : multiplicite = maximum des deux.</li>
<li>Ecrire <code>somme_multi(c1, c2)</code> : multiplicite = somme.</li>
<li>Ecrire <code>inclus_multi(c1, c2)</code> : \(c_1 \subseteq c_2\) au sens des multiplicites.</li>
<li>Application : peut-on ecrire le mot <code>m</code> avec les lettres du sac
<code>s</code> ?</li>
</ol>
'''

C5 = r'''
<pre><code class="language-python">def compteur(sequence):
    c = {}
    for x in sequence:
        c[x] = c.get(x, 0) + 1
    return c

def union_multi(c1, c2):
    """Multiplicite = max des deux (union de multi-ensembles)."""
    return {k: max(c1.get(k, 0), c2.get(k, 0)) for k in c1.keys() | c2.keys()}

def somme_multi(c1, c2):
    """Multiplicite = somme."""
    return {k: c1.get(k, 0) + c2.get(k, 0) for k in c1.keys() | c2.keys()}

def inclus_multi(c1, c2):
    """c1 est-il inclus dans c2 au sens des multiplicites ?"""
    return all(v &lt;= c2.get(k, 0) for k, v in c1.items())

def peut_ecrire(mot, sac):
    """Le mot peut-il etre forme avec les lettres disponibles ?"""
    return inclus_multi(compteur(mot.lower()), compteur(sac.lower()))

assert union_multi({"a": 2}, {"a": 3, "b": 1}) == {"a": 3, "b": 1}
assert somme_multi({"a": 2}, {"a": 3}) == {"a": 5}
assert peut_ecrire("chat", "atchoum")
assert not peut_ecrire("chatte", "atchoum")     # un seul t disponible</code></pre>
<p><code>c1.keys() | c2.keys()</code> exploite le fait que les vues de cles se comportent comme
des ensembles : c'est plus concis et plus rapide que <code>set(c1) | set(c2)</code>.</p>
<p>La bibliotheque standard fournit <code>collections.Counter</code>, qui implemente exactement
ces operations avec les operateurs <code>|</code>, <code>+</code>, <code>-</code>.</p>
'''

E6 = r'''
<p>Une <strong>base de donnees</strong> simplifiee est une liste de dictionnaires.</p>
<pre><code class="language-python">eleves = [
    {"nom": "Amine",   "classe": "MPSI", "note": 15},
    {"nom": "Sara",    "classe": "PCSI", "note": 18},
    {"nom": "Youssef", "classe": "MPSI", "note": 12},
    {"nom": "Ines",    "classe": "PCSI", "note": 16},
]</code></pre>
<ol>
<li>Ecrire <code>selection(base, champ, valeur)</code> (equivalent d'un <code>WHERE</code>).</li>
<li>Ecrire <code>projection(base, champs)</code> (equivalent d'un <code>SELECT</code>).</li>
<li>Ecrire <code>groupe_par(base, champ)</code> puis calculer la moyenne par classe
(<code>GROUP BY</code>).</li>
<li>Ecrire <code>tri(base, champ, decroissant=False)</code>.</li>
<li>Quel lien avec le modele relationnel du chapitre 16 ?</li>
</ol>
'''

C6 = r'''
<pre><code class="language-python">def selection(base, champ, valeur):
    """Lignes dont base[champ] vaut valeur. Equivalent de WHERE."""
    return [l for l in base if l.get(champ) == valeur]

def projection(base, champs):
    """Ne conserve que certaines colonnes. Equivalent de SELECT."""
    return [{c: l[c] for c in champs if c in l} for l in base]

def groupe_par(base, champ):
    """Dictionnaire valeur -&gt; liste des lignes. Equivalent de GROUP BY."""
    g = {}
    for l in base:
        g.setdefault(l[champ], []).append(l)
    return g

def tri(base, champ, decroissant=False):
    """Equivalent de ORDER BY."""
    return sorted(base, key=lambda l: l[champ], reverse=decroissant)

def moyenne_par(base, champ_groupe, champ_valeur):
    """Equivalent de SELECT AVG(...) GROUP BY ..."""
    return {cle: sum(l[champ_valeur] for l in lignes) / len(lignes)
            for cle, lignes in groupe_par(base, champ_groupe).items()}

eleves = [
    {"nom": "Amine",   "classe": "MPSI", "note": 15},
    {"nom": "Sara",    "classe": "PCSI", "note": 18},
    {"nom": "Youssef", "classe": "MPSI", "note": 12},
    {"nom": "Ines",    "classe": "PCSI", "note": 16},
]

assert len(selection(eleves, "classe", "MPSI")) == 2
assert projection(eleves, ["nom"])[0] == {"nom": "Amine"}
assert moyenne_par(eleves, "classe", "note") == {"MPSI": 13.5, "PCSI": 17.0}
print(tri(eleves, "note", decroissant=True)[0]["nom"])     # Sara</code></pre>

<p><strong>5.</strong> Ces quatre fonctions sont exactement les operateurs fondamentaux de
l'<strong>algebre relationnelle</strong> : selection \(\sigma\), projection \(\pi\), tri, et
agregation. Une requete SQL</p>
<pre><code class="language-sql">SELECT classe, AVG(note) FROM eleves WHERE note &gt;= 12 GROUP BY classe;</code></pre>
<p>se traduit par la composition <code>moyenne_par([l for l in eleves if l["note"] &gt;= 12],
"classe", "note")</code>. Le chapitre 16 formalise ce modele et le chapitre 17 en donne la syntaxe
SQL. Un SGBD ajoute a cela l'optimisation des requetes, les index (des tables de hachage ou des
arbres) et la gestion de la concurrence.</p>
'''

E7 = r'''
<p>Un <strong>index inverse</strong> associe a chaque mot l'ensemble des documents qui le
contiennent. C'est la structure de base d'un moteur de recherche.</p>
<ol>
<li>Ecrire <code>construire_index(documents)</code> ou <code>documents</code> est un
dictionnaire <code>{identifiant: texte}</code>.</li>
<li>Ecrire <code>recherche_et(index, mots)</code> : documents contenant <em>tous</em> les
mots.</li>
<li>Ecrire <code>recherche_ou(index, mots)</code>.</li>
<li>Comparer la complexite avec une recherche naive parcourant tous les documents.</li>
</ol>
'''

C7 = r'''
<pre><code class="language-python">def normalise(texte):
    """Liste des mots en minuscules, ponctuation retiree."""
    propre = "".join(c if c.isalnum() else " " for c in texte.lower())
    return propre.split()

def construire_index(documents):
    """{mot: ensemble des identifiants de documents}. Theta(taille totale)."""
    index = {}
    for ident, texte in documents.items():
        for mot in normalise(texte):
            index.setdefault(mot, set()).add(ident)
    return index

def recherche_et(index, mots):
    """Documents contenant TOUS les mots. Theta(somme des tailles des postings)."""
    mots = [m.lower() for m in mots]
    if not mots:
        return set()
    if any(m not in index for m in mots):
        return set()
    # on commence par le mot le plus rare : l'intersection reste petite
    mots.sort(key=lambda m: len(index[m]))
    res = set(index[mots[0]])
    for m in mots[1:]:
        res &amp;= index[m]
        if not res:
            break
    return res

def recherche_ou(index, mots):
    res = set()
    for m in mots:
        res |= index.get(m.lower(), set())
    return res

docs = {
    1: "Le chat dort sur le tapis",
    2: "Le chien dort dans le jardin",
    3: "Le chat et le chien jouent dans le jardin",
}
idx = construire_index(docs)
assert idx["chat"] == {1, 3}
assert recherche_et(idx, ["chat", "jardin"]) == {3}
assert recherche_ou(idx, ["tapis", "jardin"]) == {1, 2, 3}
assert recherche_et(idx, ["licorne"]) == set()</code></pre>

<p><strong>4.</strong> La recherche naive parcourt les \(D\) documents et, pour chacun, le texte
entier : \(\Theta(N)\) ou \(N\) est la taille totale du corpus, <em>a chaque requete</em>. Avec
un index, la construction coute \(\Theta(N)\) une seule fois, puis chaque requete ne coute que la
somme des tailles des listes de documents (<em>postings</em>) des mots cherches, qui est
generalement minuscule devant \(N\).</p>
<p>L'optimisation consistant a trier les mots par frequence croissante est celle qu'emploient les
vrais moteurs : l'intersection se reduit des la premiere etape, et la boucle s'interrompt des que
le resultat est vide.</p>
'''

E8 = r'''
<p><em>Type concours.</em> On veut detecter les <strong>doublons approximatifs</strong> dans une
liste de \(n\) points du plan : deux points sont « proches » si leur distance est inferieure a un
seuil \(d\).</p>
<ol>
<li>Algorithme naif : complexite ?</li>
<li>Proposer une methode par <strong>partitionnement en cellules</strong> (grille de pas \(d\))
stockees dans un dictionnaire. Pourquoi suffit-il d'examiner les 9 cellules voisines ?</li>
<li>Implementer et prouver que l'algorithme trouve toutes les paires proches.</li>
<li>Sous quelle hypothese la complexite est-elle \(\Theta(n)\) en moyenne ? Quel est le pire
cas ?</li>
</ol>
'''

C8 = r'''
<p><strong>1.</strong> Examiner toutes les paires : \(\binom{n}{2} = \Theta(n^2)\) distances. Pour
\(n = 10^5\), cela fait \(5\cdot10^9\) calculs : plusieurs heures.</p>

<p><strong>2.</strong> On decoupe le plan en cellules carrees de cote \(d\). Le point \((x,y)\)
appartient a la cellule \(\bigl(\lfloor x/d\rfloor, \lfloor y/d\rfloor\bigr)\). Si deux points
sont a distance \(\le d\), alors leurs coordonnees de cellule different d'au plus 1 en \(x\)
<em>et</em> en \(y\) : en effet \(|x_1 - x_2| \le d\) entraine
\(\bigl|\lfloor x_1/d\rfloor - \lfloor x_2/d\rfloor\bigr| \le 1\). Il suffit donc, pour chaque
point, d'examiner sa cellule et les 8 adjacentes.</p>

<pre><code class="language-python">from math import floor, hypot

def paires_proches(points, d):
    """Toutes les paires d'indices de points a distance &lt;= d. Theta(n) en moyenne."""
    grille = {}
    for i, (x, y) in enumerate(points):
        cle = (floor(x / d), floor(y / d))
        grille.setdefault(cle, []).append(i)

    res = set()
    for (cx, cy), indices in grille.items():
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                voisine = grille.get((cx + dx, cy + dy))
                if not voisine:
                    continue
                for i in indices:
                    for j in voisine:
                        if i &lt; j:                      # chaque paire une seule fois
                            xi, yi = points[i]
                            xj, yj = points[j]
                            if hypot(xi - xj, yi - yj) &lt;= d:
                                res.add((i, j))
    return res

import random
def naif(points, d):
    n = len(points)
    return {(i, j) for i in range(n) for j in range(i+1, n)
            if hypot(points[i][0]-points[j][0], points[i][1]-points[j][1]) &lt;= d}

for _ in range(60):
    P = [(random.uniform(0, 5), random.uniform(0, 5)) for _ in range(random.randint(0, 40))]
    assert paires_proches(P, 0.7) == naif(P, 0.7)
print("partitionnement en cellules valide")</code></pre>

<p><strong>3. Exhaustivite.</strong> Soit \((i,j)\) une paire a distance \(\le d\), de cellules
\(c_i\) et \(c_j\). D'apres le point 2, \(c_j\) est l'une des 9 cellules du voisinage de \(c_i\).
Lorsque la boucle externe traite la cellule \(c_i\), elle explore ce voisinage, rencontre donc
\(c_j\), et teste la paire \((i,j)\). Aucune paire proche n'est manquee. Reciproquement, toute
paire ajoutee a <code>res</code> a passe le test de distance : l'algorithme est exact.</p>

<p><strong>4.</strong> Notons \(m\) le nombre moyen de points par cellule non vide. Le travail
total est \(\Theta(9 n m)\). Si les points sont <strong>uniformement repartis</strong> sur un
domaine borne et si \(d\) est choisi de sorte que \(m = O(1)\) (c'est-a-dire que le nombre de
cellules est proportionnel a \(n\)), la complexite est \(\Theta(n)\) en moyenne.</p>
<p>Dans le pire cas, tous les points sont dans la meme cellule (par exemple tous confondus, ou
\(d\) trop grand) : on retombe a \(\Theta(n^2)\) — ce qui est inevitable puisqu'il y a alors
\(\Theta(n^2)\) paires a produire en sortie. La complexite est donc \(\Theta(n + k)\) ou \(k\) est
la taille du resultat : l'algorithme est <em>output-sensitive</em>, ce qui est optimal.</p>
<div class="box tip"><span class="box-title">Portee</span>
<p>Ce partitionnement (<em>spatial hashing</em>) est la technique standard en detection de
collisions dans les moteurs physiques et les jeux video, ainsi qu'en simulation de particules.</p></div>
'''

EXOS = [
    {"titre": "Tuples, dictionnaires, ensembles : pieges", "diff": 1, "enonce": E1, "corrige": C1},
    {"titre": "Analyse de texte par dictionnaire", "diff": 1, "enonce": E2, "corrige": C2},
    {"titre": "Operations ensemblistes sur des listes", "diff": 2, "enonce": E3, "corrige": C3},
    {"titre": "Graphes par dictionnaire d'adjacence", "diff": 3, "enonce": E4, "corrige": C4},
    {"titre": "Multi-ensembles", "diff": 2, "enonce": E5, "corrige": C5},
    {"titre": "Une mini base de donnees", "diff": 3, "enonce": E6, "corrige": C6},
    {"titre": "Index inverse et moteur de recherche", "diff": 4, "enonce": E7, "corrige": C7},
    {"titre": "Doublons approximatifs et partitionnement", "diff": 4, "enonce": E8, "corrige": C8},
]
