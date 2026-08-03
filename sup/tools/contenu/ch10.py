# -*- coding: utf-8 -*-
"""Chapitre 10 — Piles et files."""

S1 = r'''
<p>Piles et files sont deux types abstraits qui ne different que par <strong>l'ordre de
sortie</strong> des elements. Ce detail apparemment mineur change radicalement le comportement
des algorithmes qui les utilisent : le meme parcours de graphe devient un parcours en profondeur
avec une pile, en largeur avec une file.</p>

<div class="box def"><span class="box-title">Definition — Pile (stack), LIFO</span>
<p>Une <strong>pile</strong> est une structure ou le dernier element insere est le premier
retire : <em>Last In, First Out</em>. Operations :</p>
<ul>
<li><code>empiler(p, x)</code> (<em>push</em>) : ajoute \(x\) au sommet ;</li>
<li><code>depiler(p)</code> (<em>pop</em>) : retire et renvoie le sommet ;</li>
<li><code>sommet(p)</code> (<em>peek</em>) : consulte sans retirer ;</li>
<li><code>est_vide(p)</code>, <code>taille(p)</code>.</li>
</ul>
<p>Image mentale : une pile d'assiettes. On ne peut prendre que celle du dessus.</p></div>

<div class="box def"><span class="box-title">Definition — File (queue), FIFO</span>
<p>Une <strong>file</strong> est une structure ou le premier element insere est le premier
retire : <em>First In, First Out</em>. Operations :</p>
<ul>
<li><code>enfiler(f, x)</code> : ajoute \(x\) en queue ;</li>
<li><code>defiler(f)</code> : retire et renvoie l'element de tete ;</li>
<li><code>tete(f)</code>, <code>est_vide(f)</code>, <code>taille(f)</code>.</li>
</ul>
<p>Image mentale : une file d'attente a un guichet.</p></div>

<h3>Implementation d'une pile par une liste</h3>
<p>La liste Python offre exactement les operations d'une pile en \(\Theta(1)\), a condition de
travailler <strong>par la fin</strong>.</p>
<pre><code class="language-python">def pile_vide():
    """Cree une pile vide."""
    return []

def empiler(p, x):
    """Ajoute x au sommet. Theta(1) amorti."""
    p.append(x)

def depiler(p):
    """Retire et renvoie le sommet. Theta(1). Precondition : pile non vide."""
    return p.pop()

def sommet(p):
    """Consulte le sommet sans le retirer."""
    return p[-1]

def est_vide(p):
    return len(p) == 0

p = pile_vide()
for x in [1, 2, 3]:
    empiler(p, x)
assert depiler(p) == 3        # dernier entre, premier sorti
assert sommet(p) == 2</code></pre>

<div class="box warn"><span class="box-title">Ne jamais travailler par le debut</span>
<p><code>p.insert(0, x)</code> et <code>p.pop(0)</code> coutent \(\Theta(n)\) car ils decalent
toute la liste. Une pile implementee ainsi ferait passer un algorithme lineaire en quadratique.
Le sommet de la pile doit etre la <strong>fin</strong> de la liste.</p></div>

<h3>Implementation d'une file</h3>
<p>Ici la liste ne convient pas : <code>pop(0)</code> est en \(\Theta(n)\). Deux solutions.</p>

<div class="box method"><span class="box-title">Solution 1 — <code>collections.deque</code></span>
<pre><code class="language-python">from collections import deque

f = deque()
f.append(1)          # enfiler en queue     Theta(1)
f.append(2)
x = f.popleft()      # defiler en tete      Theta(1)
assert x == 1</code></pre>
<p>Une <code>deque</code> (<em>double-ended queue</em>) est une liste doublement chainee par
blocs : les deux extremites sont accessibles en \(\Theta(1)\). C'est l'implementation a utiliser
en pratique.</p></div>

<div class="box method"><span class="box-title">Solution 2 — deux piles</span>
<p>Si l'on ne dispose que de piles, on simule une file par deux piles : une pile
<em>entree</em> et une pile <em>sortie</em>.</p>
<pre><code class="language-python">def file_vide():
    return ([], [])          # (entree, sortie)

def enfiler(f, x):
    """Theta(1)."""
    f[0].append(x)

def defiler(f):
    """Theta(1) amorti."""
    entree, sortie = f
    if not sortie:                    # la pile de sortie est vide : on transvase
        while entree:
            sortie.append(entree.pop())
    return sortie.pop()

f = file_vide()
for x in [1, 2, 3]:
    enfiler(f, x)
assert defiler(f) == 1 and defiler(f) == 2</code></pre>
<p><strong>Analyse amortie</strong> : chaque element est empile dans <em>entree</em>, transvase
une fois, puis depile de <em>sortie</em>. Il subit donc au plus 4 operations elementaires au
total, quel que soit le nombre de <code>defiler</code> : le cout amorti par operation est
\(\Theta(1)\), meme si un <code>defiler</code> isole peut couter \(\Theta(n)\).</p></div>

<h3>Recapitulatif des couts</h3>
<table>
<thead><tr><th>Structure</th><th>Implementation</th><th>Insertion</th><th>Suppression</th></tr></thead>
<tbody>
<tr><td>Pile</td><td><code>list</code> + <code>append</code>/<code>pop</code></td>
    <td>\(\Theta(1)\) amorti</td><td>\(\Theta(1)\)</td></tr>
<tr><td>File</td><td><code>deque</code></td><td>\(\Theta(1)\)</td><td>\(\Theta(1)\)</td></tr>
<tr><td>File</td><td><code>list</code> + <code>pop(0)</code></td><td>\(\Theta(1)\)</td>
    <td><strong>\(\Theta(n)\)</strong> &mdash; a proscrire</td></tr>
<tr><td>File</td><td>deux piles</td><td>\(\Theta(1)\)</td><td>\(\Theta(1)\) amorti</td></tr>
</tbody></table>
'''

S2 = r'''
<div class="viz" id="viz-pf">
<div class="viz-title">Pile et file : meme suite d'operations, ordres de sortie differents</div>
<div class="viz-controls" style="border-top:none;padding-top:0;margin-top:0">
  <input type="number" id="pf-v" value="1" style="width:70px">
  <button class="primary" id="pf-in">Inserer</button>
  <button id="pf-out">Retirer</button>
  <button id="pf-demo">Demonstration 1,2,3 puis 3 retraits</button>
  <button id="pf-reset">Vider</button>
</div>
<div class="viz-stage" id="pf-stage" style="min-height:170px;align-items:flex-start;gap:40px"></div>
<div class="viz-status" id="pf-msg">Inserer quelques valeurs, puis les retirer et comparer.</div>
</div>

<script>
(function () {
  var pile = [], file = [], sortiP = [], sortiF = [], n = 1;
  var stage = document.getElementById("pf-stage");
  var msg = document.getElementById("pf-msg");

  function colonne(titre, contenu, sortis, sens) {
    var h = '<div style="text-align:center;min-width:190px">' +
            '<div style="font-size:.75rem;color:var(--color-muted);letter-spacing:.08em;' +
            'margin-bottom:8px">' + titre + "</div>";
    h += '<div style="display:flex;flex-direction:column-reverse;gap:4px;align-items:center;' +
         'min-height:100px;justify-content:flex-start;padding:8px;border:1px dashed ' +
         'var(--color-rule);border-radius:8px">';
    if (!contenu.length) {
      h += '<span style="color:var(--color-muted);font-size:.8rem">(vide)</span>';
    }
    contenu.forEach(function (v, i) {
      var actif = (sens === "lifo") ? (i === contenu.length - 1) : (i === 0);
      h += '<div class="cell' + (actif ? " active" : "") + '">' + v + "</div>";
    });
    h += "</div>";
    h += '<div style="font-size:.72rem;color:var(--color-muted);margin-top:6px">' +
         (sens === "lifo" ? "&uarr; sommet (sortie)" : "&darr; tete (sortie) en bas") + "</div>";
    h += '<div style="margin-top:10px;font-size:.8rem">sorties : <code>' +
         (sortis.length ? sortis.join(", ") : "&mdash;") + "</code></div>";
    return h + "</div>";
  }

  function render() {
    stage.innerHTML =
      colonne("PILE (LIFO)", pile, sortiP, "lifo") +
      colonne("FILE (FIFO)", file, sortiF, "fifo");
  }

  function inserer(v) {
    pile.push(v); file.push(v);
    msg.textContent = "Insertion de " + v + " : au sommet de la pile, en queue de la file.";
    render();
  }
  function retirer() {
    if (!pile.length) { msg.textContent = "Les deux structures sont vides."; return; }
    var a = pile.pop();            // dernier entre
    var b = file.shift();          // premier entre
    sortiP.push(a); sortiF.push(b);
    msg.textContent = "Retrait : la pile rend " + a + " (le dernier entre), la file rend " +
                      b + " (le premier entre)." +
                      (a !== b ? "  Les deux different !" : "");
    render();
  }

  document.getElementById("pf-in").onclick = function () {
    var v = parseInt(document.getElementById("pf-v").value, 10);
    if (isNaN(v)) return;
    inserer(v);
    document.getElementById("pf-v").value = v + 1;
  };
  document.getElementById("pf-out").onclick = retirer;
  document.getElementById("pf-reset").onclick = function () {
    pile = []; file = []; sortiP = []; sortiF = []; n = 1;
    document.getElementById("pf-v").value = 1;
    msg.textContent = "Structures videes.";
    render();
  };
  document.getElementById("pf-demo").onclick = function () {
    pile = []; file = []; sortiP = []; sortiF = [];
    [1, 2, 3].forEach(inserer);
    retirer(); retirer(); retirer();
    msg.textContent = "Apres 1,2,3 : la pile a rendu 3,2,1 (ordre inverse), " +
                      "la file a rendu 1,2,3 (ordre d'arrivee).";
  };
  render();
})();
</script>

<h3>Application 1 — expressions bien parenthesees</h3>
<pre><code class="language-python">def bien_parenthesee(s):
    """L'expression est-elle correctement parenthesee ? Theta(n)."""
    correspond = {")": "(", "]": "[", "}": "{"}
    pile = []
    for c in s:
        if c in "([{":
            pile.append(c)
        elif c in correspond:
            if not pile or pile.pop() != correspond[c]:
                return False
    return not pile

assert bien_parenthesee("{[()]}")
assert not bien_parenthesee("([)]")</code></pre>
<p>La pile memorise les delimiteurs ouverts non encore fermes ; sa discipline LIFO correspond
exactement a la regle d'imbrication.</p>

<h3>Application 2 — notation polonaise inverse</h3>
<div class="box def"><span class="box-title">Definition</span>
<p>En <strong>notation postfixee</strong> (ou polonaise inverse), l'operateur suit ses operandes :
<code>3 4 +</code> vaut 7, et <code>3 4 + 2 *</code> vaut 14. Cette notation ne necessite
<em>aucune parenthese</em> et aucune regle de priorite.</p></div>
<pre><code class="language-python">def evalue_postfixe(expression):
    """Evalue une expression postfixee donnee sous forme de chaine. Theta(n)."""
    pile = []
    for jeton in expression.split():
        if jeton in "+-*/":
            b = pile.pop()          # ATTENTION a l'ordre : b est depile en premier
            a = pile.pop()
            if jeton == "+": pile.append(a + b)
            elif jeton == "-": pile.append(a - b)
            elif jeton == "*": pile.append(a * b)
            else: pile.append(a / b)
        else:
            pile.append(float(jeton))
    if len(pile) != 1:
        raise ValueError("expression mal formee")
    return pile.pop()

assert evalue_postfixe("3 4 +") == 7
assert evalue_postfixe("3 4 + 2 *") == 14
assert evalue_postfixe("5 1 2 + 4 * + 3 -") == 14</code></pre>
<div class="box warn"><span class="box-title">L'ordre de depilement</span>
<p>Pour <code>a - b</code>, c'est <code>b</code> qui sort en premier de la pile. Inverser les deux
lignes donnerait \(b - a\) : erreur invisible sur l'addition, fatale sur la soustraction et la
division.</p></div>

<h3>Application 3 — parcours de graphe</h3>
<p>Le meme algorithme, au conteneur pres, donne deux parcours de natures tres differentes.</p>
<pre><code class="language-python">from collections import deque

def parcours_profondeur(G, depart):
    """Parcours en profondeur (DFS) avec une PILE."""
    vus, ordre, a_traiter = {depart}, [], [depart]
    while a_traiter:
        s = a_traiter.pop()               # LIFO : on repart du dernier decouvert
        ordre.append(s)
        for v in sorted(G[s], reverse=True):
            if v not in vus:
                vus.add(v)
                a_traiter.append(v)
    return ordre

def parcours_largeur(G, depart):
    """Parcours en largeur (BFS) avec une FILE."""
    vus, ordre, a_traiter = {depart}, [], deque([depart])
    while a_traiter:
        s = a_traiter.popleft()           # FIFO : on explore par couches
        ordre.append(s)
        for v in sorted(G[s]):
            if v not in vus:
                vus.add(v)
                a_traiter.append(v)
    return ordre

G = {"A": ["B", "C"], "B": ["D", "E"], "C": ["F"],
     "D": [], "E": ["F"], "F": []}
print(parcours_profondeur(G, "A"))    # ['A', 'B', 'D', 'E', 'F', 'C']
print(parcours_largeur(G, "A"))       # ['A', 'B', 'C', 'D', 'E', 'F']</code></pre>
<div class="box prop"><span class="box-title">Propriete fondamentale du BFS</span>
<p>Le parcours en largeur visite les sommets par distance croissante au depart : il calcule donc
le <strong>plus court chemin en nombre d'aretes</strong>. Le parcours en profondeur, lui, ne le
garantit pas, mais il detecte naturellement les cycles et sert au tri topologique.</p></div>
'''

S3 = r'''
<h3>Pile d'execution et recursivite</h3>
<p>La pile n'est pas seulement une structure de donnees : c'est le mecanisme meme de l'appel de
fonction. A chaque appel, un <em>bloc d'activation</em> (parametres, variables locales, adresse
de retour) est empile ; au <code>return</code>, il est depile.</p>

<pre><code class="language-python">import sys
print(sys.getrecursionlimit())     # 1000 par defaut

def profondeur(n):
    if n == 0:
        return 0
    return 1 + profondeur(n - 1)

profondeur(10000)      # RecursionError: maximum recursion depth exceeded</code></pre>
<p>La limite protege contre le debordement de la pile systeme. On peut la relever
(<code>sys.setrecursionlimit</code>), mais c'est generalement le signe qu'il faut
<strong>derecursiver</strong>.</p>

<div class="box method"><span class="box-title">Methode — derecursiver avec une pile explicite</span>
<p>Tout algorithme recursif se transforme en algorithme iteratif en gerant soi-meme la pile des
appels en attente.</p>
<pre><code class="language-python">def somme_recursive(t, i=0):
    if i == len(t):
        return 0
    return t[i] + somme_recursive(t, i + 1)

def parcours_arbre_recursif(a):
    """a = None ou (valeur, gauche, droite)."""
    if a is None:
        return []
    v, g, d = a
    return parcours_arbre_recursif(g) + [v] + parcours_arbre_recursif(d)

def parcours_arbre_iteratif(a):
    """Meme parcours infixe, avec une pile explicite. Pas de RecursionError."""
    resultat, pile, courant = [], [], a
    while pile or courant is not None:
        while courant is not None:        # descendre a gauche en empilant
            pile.append(courant)
            courant = courant[1]
        courant = pile.pop()              # remonter
        resultat.append(courant[0])
        courant = courant[2]              # partir a droite
    return resultat

arbre = (2, (1, None, None), (3, None, None))
assert parcours_arbre_recursif(arbre) == [1, 2, 3]
assert parcours_arbre_iteratif(arbre) == [1, 2, 3]</code></pre></div>

<h3>File de priorite (tas)</h3>
<div class="box def"><span class="box-title">Definition</span>
<p>Une <strong>file de priorite</strong> sert l'element de plus petite (ou plus grande) priorite,
et non le plus ancien. Implementee par un <strong>tas binaire</strong>, elle offre
l'insertion et l'extraction du minimum en \(\Theta(\log n)\).</p></div>
<pre><code class="language-python">import heapq

tas = []
heapq.heappush(tas, (3, "reparer"))
heapq.heappush(tas, (1, "urgent"))
heapq.heappush(tas, (2, "important"))
assert heapq.heappop(tas) == (1, "urgent")     # priorite minimale d'abord

# transformer une liste en tas sur place, en Theta(n)
t = [5, 3, 8, 1]
heapq.heapify(t)
assert heapq.heappop(t) == 1</code></pre>
<table>
<thead><tr><th>Structure</th><th>Insertion</th><th>Extraction</th><th>Element servi</th></tr></thead>
<tbody>
<tr><td>Pile</td><td>\(\Theta(1)\)</td><td>\(\Theta(1)\)</td><td>le plus recent</td></tr>
<tr><td>File</td><td>\(\Theta(1)\)</td><td>\(\Theta(1)\)</td><td>le plus ancien</td></tr>
<tr><td>File de priorite</td><td>\(\Theta(\log n)\)</td><td>\(\Theta(\log n)\)</td>
    <td>le plus prioritaire</td></tr>
</tbody></table>
<p>Cette structure est au coeur de l'algorithme de Dijkstra (plus court chemin pondere) et du
tri par tas.</p>

<div class="keypoints">
<h3>L'essentiel du chapitre</h3>
<ul>
<li>Pile = LIFO, file = FIFO ; elles ne different que par l'ordre de sortie.</li>
<li>Une pile s'implemente par <code>append</code>/<code>pop</code> sur une liste :
\(\Theta(1)\).</li>
<li>Une file s'implemente par <code>collections.deque</code> ; jamais par <code>pop(0)</code>
sur une liste.</li>
<li>Deux piles simulent une file avec un cout amorti \(\Theta(1)\).</li>
<li>Parenthesage, notation postfixee, DFS : applications directes de la pile.</li>
<li>BFS (file) donne le plus court chemin en nombre d'aretes ; DFS (pile) ne le garantit
pas.</li>
<li>La recursivite utilise la pile d'execution ; la derecursivation consiste a la gerer
explicitement.</li>
</ul>
</div>
'''

SECTIONS = [
    ("Types abstraits pile et file, et leurs implementations", S1),
    ("Comparaison interactive et applications", S2),
    ("Pile d'execution, derecursivation et files de priorite", S3),
]

EXO_INTRO = r'''
<p>On precisera pour chaque fonction la complexite en temps et en espace, ainsi que la structure
choisie et sa justification.</p>
'''

E1 = r'''
<p>On effectue la suite d'operations suivante sur une pile puis sur une file, initialement
vides :</p>
<pre><code>inserer 1, inserer 2, retirer, inserer 3, inserer 4, retirer, retirer, inserer 5, retirer</code></pre>
<ol>
<li>Donner la suite des valeurs retirees dans chaque cas.</li>
<li>Donner le contenu final de chaque structure.</li>
<li>Meme question avec une file de priorite servant le minimum.</li>
</ol>
'''

C1 = r'''
<table>
<thead><tr><th>Operation</th><th>Pile (contenu)</th><th>sortie</th><th>File (contenu)</th>
<th>sortie</th></tr></thead>
<tbody>
<tr><td>inserer 1</td><td>[1]</td><td></td><td>[1]</td><td></td></tr>
<tr><td>inserer 2</td><td>[1,2]</td><td></td><td>[1,2]</td><td></td></tr>
<tr><td>retirer</td><td>[1]</td><td><strong>2</strong></td><td>[2]</td><td><strong>1</strong></td></tr>
<tr><td>inserer 3</td><td>[1,3]</td><td></td><td>[2,3]</td><td></td></tr>
<tr><td>inserer 4</td><td>[1,3,4]</td><td></td><td>[2,3,4]</td><td></td></tr>
<tr><td>retirer</td><td>[1,3]</td><td><strong>4</strong></td><td>[3,4]</td><td><strong>2</strong></td></tr>
<tr><td>retirer</td><td>[1]</td><td><strong>3</strong></td><td>[4]</td><td><strong>3</strong></td></tr>
<tr><td>inserer 5</td><td>[1,5]</td><td></td><td>[4,5]</td><td></td></tr>
<tr><td>retirer</td><td>[1]</td><td><strong>5</strong></td><td>[5]</td><td><strong>4</strong></td></tr>
</tbody></table>
<p><strong>Pile</strong> : sorties 2, 4, 3, 5 ; contenu final <code>[1]</code>.<br>
<strong>File</strong> : sorties 1, 2, 3, 4 ; contenu final <code>[5]</code>.</p>
<p><strong>File de priorite (minimum)</strong> : sorties 1, 2, 3, 4 ; contenu final
<code>{5}</code>. Ici elle coincide avec la file parce que les valeurs arrivent dans l'ordre
croissant ; avec la suite d'insertions 3, 1, 2 les resultats differeraient.</p>
'''

E2 = r'''
<ol>
<li>Implementer une pile sous forme de fonctions <code>pile_vide</code>,
<code>empiler</code>, <code>depiler</code>, <code>sommet</code>, <code>est_vide</code>,
<code>taille</code>, en levant une exception explicite sur une pile vide.</li>
<li>Utiliser cette pile pour ecrire <code>renverse(t)</code>.</li>
<li>Ecrire <code>est_palindrome(mot)</code> en utilisant une pile.</li>
<li>Quelle est la complexite en espace de la question 3 ? Peut-on faire mieux ?</li>
</ol>
'''

C2 = r'''
<pre><code class="language-python">class PileVide(Exception):
    """Levee lors d'une operation sur une pile vide."""

def pile_vide():
    return []

def empiler(p, x):
    p.append(x)

def depiler(p):
    if not p:
        raise PileVide("depiler sur une pile vide")
    return p.pop()

def sommet(p):
    if not p:
        raise PileVide("sommet d'une pile vide")
    return p[-1]

def est_vide(p):
    return len(p) == 0

def taille(p):
    return len(p)

def renverse(t):
    """Nouvelle liste renversee, via une pile. Theta(n) temps et espace."""
    p = pile_vide()
    for x in t:
        empiler(p, x)
    return [depiler(p) for _ in range(taille(p))]

def est_palindrome(mot):
    """Utilise une pile pour comparer la premiere moitie a la seconde."""
    mot = [c for c in mot.lower() if c.isalpha()]
    n = len(mot)
    p = pile_vide()
    for i in range(n // 2):
        empiler(p, mot[i])
    debut = n - n // 2                # on saute le caractere central si n est impair
    for i in range(debut, n):
        if depiler(p) != mot[i]:
            return False
    return True

assert renverse([1, 2, 3]) == [3, 2, 1]
assert est_palindrome("kayak") and est_palindrome("Esope reste ici et se repose")
assert not est_palindrome("python")</code></pre>

<p><strong>4.</strong> La pile contient \(n/2\) caracteres : \(\Theta(n)\) en espace. On peut
faire mieux avec deux indices se rapprochant, en \(\Theta(1)\) :</p>
<pre><code class="language-python">def palindrome_deux_indices(mot):
    """Theta(n) temps, Theta(1) espace."""
    t = [c for c in mot.lower() if c.isalpha()]
    g, d = 0, len(t) - 1
    while g &lt; d:
        if t[g] != t[d]:
            return False
        g += 1; d -= 1
    return True</code></pre>
<p>La pile reste toutefois la bonne structure lorsque les donnees arrivent en <em>flux</em> et
qu'on ne peut pas revenir en arriere.</p>
'''

E3 = r'''
<p>Evaluation d'expressions.</p>
<ol>
<li>Ecrire <code>evalue_postfixe(expr)</code> gerant <code>+ - * /</code> et les erreurs
(pile vide, expression mal formee, division par zero).</li>
<li>Ecrire <code>infixe_vers_postfixe(expr)</code> par l'algorithme du <strong>wagon de
triage</strong> (shunting-yard) de Dijkstra.</li>
<li>Tester la chaine complete sur <code>"3 + 4 * 2 - ( 1 + 1 )"</code>.</li>
<li>Quelle est la complexite de la conversion ?</li>
</ol>
'''

C3 = r'''
<pre><code class="language-python">PRIORITE = {"+": 1, "-": 1, "*": 2, "/": 2}

def evalue_postfixe(expr):
    """Evalue une expression postfixee. Theta(n)."""
    pile = []
    for jeton in expr.split():
        if jeton in PRIORITE:
            if len(pile) &lt; 2:
                raise ValueError("expression mal formee : operandes manquants")
            b, a = pile.pop(), pile.pop()
            if jeton == "/" and b == 0:
                raise ZeroDivisionError("division par zero")
            pile.append({"+": a+b, "-": a-b, "*": a*b, "/": a/b if b else 0}[jeton])
        else:
            pile.append(float(jeton))
    if len(pile) != 1:
        raise ValueError("expression mal formee")
    return pile[0]

def infixe_vers_postfixe(expr):
    """Algorithme du wagon de triage (Dijkstra). Theta(n)."""
    sortie, operateurs = [], []
    for jeton in expr.split():
        if jeton in PRIORITE:
            # on sort les operateurs de priorite superieure ou egale (associativite gauche)
            while (operateurs and operateurs[-1] != "("
                   and PRIORITE[operateurs[-1]] &gt;= PRIORITE[jeton]):
                sortie.append(operateurs.pop())
            operateurs.append(jeton)
        elif jeton == "(":
            operateurs.append(jeton)
        elif jeton == ")":
            while operateurs and operateurs[-1] != "(":
                sortie.append(operateurs.pop())
            if not operateurs:
                raise ValueError("parenthese fermante orpheline")
            operateurs.pop()                      # retire la "("
        else:
            sortie.append(jeton)
    while operateurs:
        op = operateurs.pop()
        if op == "(":
            raise ValueError("parenthese ouvrante non fermee")
        sortie.append(op)
    return " ".join(sortie)

e = "3 + 4 * 2 - ( 1 + 1 )"
p = infixe_vers_postfixe(e)
print(p)                       # 3 4 2 * + 1 1 + -
assert evalue_postfixe(p) == 9.0
assert evalue_postfixe(infixe_vers_postfixe("( 1 + 2 ) * ( 3 + 4 )")) == 21.0</code></pre>

<p><strong>4.</strong> Chaque jeton est empile au plus une fois et depile au plus une fois : le
nombre total d'operations de pile est \(\le 2n\), donc la conversion est en \(\Theta(n)\), meme
si la boucle <code>while</code> interne peut etre longue a un tour donne. C'est de nouveau un
argument d'analyse amortie.</p>
<div class="box tip"><span class="box-title">Portee</span>
<p>Le wagon de triage est le coeur des analyseurs syntaxiques d'expressions : calculatrices,
tableurs, compilateurs. Il transforme une notation dependant de priorites et de parentheses en
une notation ou l'ordre d'evaluation est explicite — c'est-a-dire, en fait, en un parcours
postfixe de l'arbre syntaxique.</p></div>
'''

E4 = r'''
<p>Simulation d'une file d'attente a un guichet unique. Les clients arrivent aux instants
donnes et chacun necessite une duree de service.</p>
<pre><code class="language-python">clients = [(0, 5), (1, 3), (2, 4), (10, 2)]   # (arrivee, duree)</code></pre>
<ol>
<li>Simuler et calculer l'instant de fin de service de chaque client.</li>
<li>Calculer le temps d'attente moyen.</li>
<li>Que devient le resultat avec deux guichets ? Quelle structure utiliser ?</li>
</ol>
'''

C4 = r'''
<pre><code class="language-python">from collections import deque

def simulation_un_guichet(clients):
    """Renvoie la liste des (debut, fin, attente) pour chaque client."""
    horloge, resultats = 0, []
    for arrivee, duree in clients:        # clients supposes tries par arrivee
        debut = max(horloge, arrivee)     # le guichet attend si personne n'est la
        fin = debut + duree
        resultats.append((debut, fin, debut - arrivee))
        horloge = fin
    return resultats

clients = [(0, 5), (1, 3), (2, 4), (10, 2)]
r = simulation_un_guichet(clients)
for i, (d, f, a) in enumerate(r):
    print(f"client {i} : service de {d} a {f}, attente {a}")
attente_moyenne = sum(a for _, _, a in r) / len(r)
print(f"attente moyenne : {attente_moyenne:.2f}")</code></pre>
<pre><code>client 0 : service de 0 a 5, attente 0
client 1 : service de 5 a 8, attente 4
client 2 : service de 8 a 12, attente 6
client 3 : service de 12 a 14, attente 2
attente moyenne : 3.00</code></pre>

<pre><code class="language-python">import heapq

def simulation_k_guichets(clients, k):
    """k guichets. Le client est servi par le guichet libre le plus tot."""
    guichets = [0] * k                     # instant de liberation de chaque guichet
    heapq.heapify(guichets)
    resultats = []
    for arrivee, duree in clients:
        libre = heapq.heappop(guichets)    # guichet disponible le plus tot
        debut = max(libre, arrivee)
        fin = debut + duree
        resultats.append((debut, fin, debut - arrivee))
        heapq.heappush(guichets, fin)
    return resultats

r2 = simulation_k_guichets(clients, 2)
print(sum(a for _, _, a in r2) / len(r2))     # 0.75</code></pre>

<p><strong>3.</strong> Avec \(k\) guichets, il faut a chaque arrivee trouver le guichet qui se
libere le plus tot : c'est une extraction de minimum, donc une <strong>file de priorite</strong>
(<code>heapq</code>). Le cout devient \(\Theta(n\log k)\) au lieu de \(\Theta(nk)\) si l'on
parcourait tous les guichets. L'attente moyenne chute ici de 3,00 a 0,75.</p>
<p>Noter qu'une file simple ne suffit pas : les guichets ne se liberent pas dans l'ordre ou ils
ont ete occupes, puisque les durees de service different.</p>
'''

E5 = r'''
<p>Parcours de graphe.</p>
<ol>
<li>Implementer <code>bfs(G, depart)</code> renvoyant le dictionnaire des distances au
depart.</li>
<li>Implementer <code>chemin_le_plus_court(G, a, b)</code> en memorisant les predecesseurs.</li>
<li>Implementer <code>dfs(G, depart)</code> avec une pile explicite.</li>
<li>Sur un graphe donne, verifier que BFS trouve bien le chemin minimal en nombre d'aretes, et
que DFS n'en donne pas necessairement un.</li>
</ol>
'''

C5 = r'''
<pre><code class="language-python">from collections import deque

def bfs(G, depart):
    """Distances (en nombre d'aretes) de depart a tous les sommets atteignables. Theta(V + E)."""
    dist = {depart: 0}
    file = deque([depart])
    while file:
        s = file.popleft()
        for v in G[s]:
            if v not in dist:                # non encore decouvert
                dist[v] = dist[s] + 1
                file.append(v)
    return dist

def chemin_le_plus_court(G, a, b):
    """Un chemin de a a b de longueur minimale, ou None."""
    if a == b:
        return [a]
    pred = {a: None}
    file = deque([a])
    while file:
        s = file.popleft()
        for v in G[s]:
            if v not in pred:
                pred[v] = s
                if v == b:                   # arret des que la cible est atteinte
                    chemin = [b]
                    while pred[chemin[-1]] is not None:
                        chemin.append(pred[chemin[-1]])
                    return chemin[::-1]
                file.append(v)
    return None

def dfs(G, depart):
    """Parcours en profondeur iteratif, avec pile explicite."""
    vus, ordre, pile = set(), [], [depart]
    while pile:
        s = pile.pop()
        if s in vus:
            continue
        vus.add(s)
        ordre.append(s)
        for v in reversed(G[s]):
            if v not in vus:
                pile.append(v)
    return ordre

G = {"A": ["B", "C"], "B": ["A", "D"], "C": ["A", "D"],
     "D": ["B", "C", "E"], "E": ["D"]}

assert bfs(G, "A") == {"A": 0, "B": 1, "C": 1, "D": 2, "E": 3}
c = chemin_le_plus_court(G, "A", "E")
assert len(c) == 4                            # A - B - D - E (ou A - C - D - E)
print(dfs(G, "A"))                            # ['A', 'B', 'D', 'C', 'E']</code></pre>

<p><strong>4. Pourquoi BFS donne le plus court chemin.</strong> Invariant : la file contient, a
tout instant, des sommets dont les distances prennent au plus deux valeurs consecutives \(d\) et
\(d+1\), dans cet ordre. Les sommets sont donc decouverts par distance croissante, et la premiere
fois qu'un sommet est atteint, c'est par un chemin de longueur minimale.</p>
<p>DFS, lui, plonge le plus loin possible avant de revenir : sur le graphe ci-dessus, il atteint
\(E\) par \(A \to B \to D \to E\) (longueur 3, ici optimale), mais sur un graphe ou une longue
branche mene a la cible avant un raccourci, il donnerait un chemin arbitrairement plus long. DFS
repond a « existe-t-il un chemin ? », BFS a « quel est le plus court ? ».</p>
'''

E6 = r'''
<p>Une <strong>pile min</strong> supporte, en plus des operations usuelles, l'operation
<code>minimum()</code> renvoyant le plus petit element present, en \(\Theta(1)\).</p>
<ol>
<li>Pourquoi une simple variable « minimum courant » ne suffit-elle pas ?</li>
<li>Proposer une implementation utilisant deux piles. Justifier le \(\Theta(1)\).</li>
<li>Programmer et tester.</li>
<li>Peut-on faire la meme chose pour une file ?</li>
</ol>
'''

C6 = r'''
<p><strong>1.</strong> Une variable unique est detruite par le depilement : si le minimum est
depile, il faut retrouver le minimum des elements restants, ce qui coute \(\Theta(n)\). Il faut
donc memoriser <em>l'historique</em> des minimums.</p>

<p><strong>2.</strong> On maintient une seconde pile <code>mins</code> ou <code>mins[-1]</code> est
toujours le minimum de la pile principale. A l'empilement de \(x\), on empile
\(\min(x, \text{mins}[-1])\) ; au depilement, on depile les deux. Les deux piles ont exactement
la meme hauteur, donc <code>mins[-1]</code> correspond toujours a l'etat courant.</p>

<pre><code class="language-python">class PileMin:
    """Pile avec acces au minimum en Theta(1). Espace Theta(n)."""

    def __init__(self):
        self.elements = []
        self.mins = []

    def empiler(self, x):
        self.elements.append(x)
        self.mins.append(x if not self.mins else min(x, self.mins[-1]))

    def depiler(self):
        if not self.elements:
            raise IndexError("pile vide")
        self.mins.pop()
        return self.elements.pop()

    def minimum(self):
        if not self.mins:
            raise IndexError("pile vide")
        return self.mins[-1]

    def __len__(self):
        return len(self.elements)

p = PileMin()
for x in [5, 3, 8, 3, 9]:
    p.empiler(x)
assert p.minimum() == 3
p.depiler(); p.depiler()          # retire 9 puis 3
assert p.minimum() == 3           # il reste un 3
p.depiler()                       # retire 8
assert p.minimum() == 3
p.depiler()                       # retire 3
assert p.minimum() == 5
print("pile min validee")</code></pre>
<p>Les trois operations sont en \(\Theta(1)\) : elles ne font qu'un nombre constant de
<code>append</code>/<code>pop</code> et une comparaison. Le cout est un doublement de l'espace,
soit \(\Theta(n)\).</p>

<p><strong>4.</strong> Oui, mais c'est plus delicat : la valeur minimale peut sortir par la tete,
alors que les nouvelles arrivent par la queue. Deux solutions :</p>
<ul>
<li>simuler la file par <strong>deux piles min</strong> (technique de la section 1) : le minimum
de la file est le minimum des minimums des deux piles, donc \(\Theta(1)\), et le cout amorti des
operations reste \(\Theta(1)\) ;</li>
<li>maintenir une <strong>deque monotone</strong> contenant les indices des candidats au minimum
en ordre croissant de valeur : c'est la technique du « minimum glissant », en \(\Theta(1)\)
amorti.</li>
</ul>
'''

E7 = r'''
<p>Un <strong>labyrinthe</strong> est une grille de caracteres : <code>'#'</code> pour un mur,
<code>'.'</code> pour un passage, <code>'D'</code> pour le depart, <code>'A'</code> pour
l'arrivee.</p>
<pre><code class="language-python">laby = ["#########",
        "#D..#...#",
        "#.#.#.#.#",
        "#.#...#.#",
        "#.#####.#",
        "#......A#",
        "#########"]</code></pre>
<ol>
<li>Ecrire <code>trouve(laby, c)</code> renvoyant les coordonnees du caractere <code>c</code>.</li>
<li>Ecrire <code>resout(laby)</code> renvoyant le chemin le plus court, ou <code>None</code>.</li>
<li>Afficher le labyrinthe avec le chemin marque.</li>
<li>Quelle est la complexite ? Que se passerait-il avec une pile a la place de la file ?</li>
</ol>
'''

C7 = r'''
<pre><code class="language-python">from collections import deque

def trouve(laby, c):
    """Coordonnees (i, j) du premier caractere c, ou None."""
    for i, ligne in enumerate(laby):
        j = ligne.find(c)
        if j &gt;= 0:
            return (i, j)
    return None

def resout(laby):
    """Chemin le plus court de D a A, sous forme de liste de coordonnees."""
    depart, arrivee = trouve(laby, "D"), trouve(laby, "A")
    if depart is None or arrivee is None:
        return None
    n, p = len(laby), len(laby[0])
    pred = {depart: None}
    file = deque([depart])
    while file:
        i, j = file.popleft()
        if (i, j) == arrivee:
            chemin = [(i, j)]
            while pred[chemin[-1]] is not None:
                chemin.append(pred[chemin[-1]])
            return chemin[::-1]
        for di, dj in ((-1,0), (1,0), (0,-1), (0,1)):
            i2, j2 = i + di, j + dj
            if (0 &lt;= i2 &lt; n and 0 &lt;= j2 &lt; p
                    and laby[i2][j2] != "#" and (i2, j2) not in pred):
                pred[(i2, j2)] = (i, j)
                file.append((i2, j2))
    return None

def affiche_solution(laby, chemin):
    grille = [list(l) for l in laby]
    for (i, j) in chemin:
        if grille[i][j] == ".":
            grille[i][j] = "*"
    for l in grille:
        print("".join(l))

laby = ["#########",
        "#D..#...#",
        "#.#.#.#.#",
        "#.#...#.#",
        "#.#####.#",
        "#......A#",
        "#########"]
chemin = resout(laby)
print(f"longueur : {len(chemin) - 1} pas")
affiche_solution(laby, chemin)</code></pre>
<pre><code>longueur : 9 pas
#########
#D..#...#
#*#.#.#.#
#*#...#.#
#*#####.#
#******A#
#########</code></pre>

<p><strong>4.</strong> Chaque case est enfilee au plus une fois (le test
<code>not in pred</code> le garantit) et l'on examine 4 voisins par case : la complexite est
\(\Theta(np)\) en temps et en espace, ou \(np\) est le nombre de cases. C'est optimal.</p>
<p>Avec une <strong>pile</strong> (donc un DFS), l'algorithme trouverait toujours <em>un</em>
chemin s'il en existe, mais pas necessairement le plus court : il plongerait dans le premier
couloir rencontre jusqu'a un cul-de-sac avant de revenir. En revanche, DFS consomme souvent moins
de memoire sur les labyrinthes tres longs et etroits.</p>
'''

E8 = r'''
<p><em>Type concours.</em> Le <strong>minimum glissant</strong> : etant donne une liste \(t\) de
\(n\) nombres et un entier \(k\), calculer pour chaque fenetre de \(k\) elements consecutifs son
minimum.</p>
<ol>
<li>Solution naive : complexite ?</li>
<li>Solution par tas : complexite ?</li>
<li>Solution en \(\Theta(n)\) utilisant une <strong>deque monotone</strong> : decrire l'invariant
puis programmer.</li>
<li>Prouver la correction et la complexite lineaire.</li>
</ol>
'''

C8 = r'''
<p><strong>1.</strong> Recalculer le minimum de chaque fenetre : \(\Theta(nk)\).</p>
<p><strong>2.</strong> Avec un tas contenant les couples \((valeur, indice)\), on extrait le
minimum en ignorant les indices sortis de la fenetre : \(\Theta(n\log n)\).</p>

<p><strong>3. Invariant.</strong> On maintient une <code>deque</code> \(D\) d'indices telle que,
apres traitement de l'indice \(i\) :</p>
<ul>
<li>tous les indices de \(D\) sont dans la fenetre courante \([i-k+1,\; i]\) ;</li>
<li>les valeurs \(t[j]\) pour \(j \in D\) sont <strong>strictement croissantes</strong> de la tete
vers la queue.</li>
</ul>
<p>Sous cet invariant, la tete de \(D\) est l'indice du minimum de la fenetre.</p>

<pre><code class="language-python">from collections import deque

def minimum_glissant(t, k):
    """Minimum de chaque fenetre de k elements consecutifs. Theta(n)."""
    if k &lt;= 0 or k &gt; len(t):
        return []
    D, res = deque(), []
    for i, x in enumerate(t):
        # 1. retirer en tete les indices sortis de la fenetre
        if D and D[0] &lt;= i - k:
            D.popleft()
        # 2. retirer en queue les candidats devenus inutiles
        while D and t[D[-1]] &gt;= x:
            D.pop()
        D.append(i)
        # 3. des que la fenetre est complete, lire le minimum en tete
        if i &gt;= k - 1:
            res.append(t[D[0]])
    return res

t = [1, 3, -1, -3, 5, 3, 6, 7]
assert minimum_glissant(t, 3) == [-1, -3, -3, -3, 3, 3]

import random
for _ in range(400):
    n = random.randint(1, 25)
    u = [random.randint(-9, 9) for _ in range(n)]
    k = random.randint(1, n)
    naif = [min(u[i:i+k]) for i in range(n - k + 1)]
    assert minimum_glissant(u, k) == naif
print("minimum glissant valide")</code></pre>

<p><strong>4. Correction.</strong> Montrons que l'invariant est preserve.</p>
<ul>
<li>L'etape 1 elimine exactement l'indice qui vient de quitter la fenetre (il ne peut y en avoir
qu'un a chaque pas, et s'il est present il est en tete puisque \(D\) est croissante en
indices).</li>
<li>L'etape 2 elimine tout indice \(j\) tel que \(t[j] \ge x = t[i]\). Un tel \(j\) ne peut plus
jamais etre minimum d'une fenetre future : toute fenetre contenant \(j\) (avec \(j &lt; i\))
contient aussi \(i\), dont la valeur est inferieure ou egale et qui sortira plus tard. Sa
suppression ne fait donc perdre aucune reponse.</li>
<li>Apres l'ajout de \(i\) en queue, les valeurs restent strictement croissantes puisque tous les
elements \(\ge x\) ont ete retires.</li>
</ul>
<p>La tete de \(D\) est donc l'indice de valeur minimale parmi les candidats encore valides,
c'est-a-dire le minimum de la fenetre.</p>
<p><strong>Complexite.</strong> Chaque indice est ajoute a \(D\) exactement une fois et en est
retire au plus une fois. Le nombre total d'operations sur la deque est donc \(\le 2n\), et le
cout global est \(\Theta(n)\), bien que la boucle <code>while</code> interne puisse effectuer
\(\Theta(n)\) retraits a une iteration donnee. L'espace est \(\Theta(k)\).</p>
<div class="box tip"><span class="box-title">Portee</span>
<p>Cette technique de « pile/deque monotone » resout toute une famille de problemes : plus grand
rectangle sous un histogramme (chapitre 6), prochain element plus grand, enveloppe convexe par
balayage de Graham. Le point commun est toujours le meme : un candidat domine par un arrivant
peut etre elimine definitivement.</p></div>
'''

EXOS = [
    {"titre": "Derouler pile, file et file de priorite", "diff": 1, "enonce": E1, "corrige": C1},
    {"titre": "Implementer une pile et l'utiliser", "diff": 1, "enonce": E2, "corrige": C2},
    {"titre": "Notation postfixee et wagon de triage", "diff": 3, "enonce": E3, "corrige": C3},
    {"titre": "Simulation d'une file d'attente", "diff": 2, "enonce": E4, "corrige": C4},
    {"titre": "Parcours en largeur et en profondeur", "diff": 3, "enonce": E5, "corrige": C5},
    {"titre": "Pile avec minimum en temps constant", "diff": 3, "enonce": E6, "corrige": C6},
    {"titre": "Resolution d'un labyrinthe", "diff": 3, "enonce": E7, "corrige": C7},
    {"titre": "Minimum glissant et deque monotone", "diff": 4, "enonce": E8, "corrige": C8},
]
