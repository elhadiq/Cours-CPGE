# -*- coding: utf-8 -*-
"""Chapitre 4 — Les fonctions."""

S1 = r'''
<p>Une fonction est l'outil d'abstraction fondamental de la programmation : elle permet de
nommer un traitement, de le tester isolement et de le reutiliser sans le reecrire. Tout
programme d'une certaine taille est un assemblage de fonctions courtes.</p>

<div class="box def"><span class="box-title">Definition — Fonction</span>
<p>Une <strong>fonction</strong> associe a des <em>parametres</em> un traitement et,
eventuellement, une <em>valeur de retour</em>. En Python :</p>
<pre><code class="language-python">def nom(param1, param2, ...):
    """Docstring : ce que fait la fonction, ses preconditions."""
    corps
    return valeur</code></pre></div>

<h3>Definition et appel</h3>
<pre><code class="language-python">def aire_disque(r):
    """Aire d'un disque de rayon r &gt;= 0."""
    from math import pi
    return pi * r * r

a = aire_disque(2)        # APPEL : 2 est l'argument, r est le parametre
print(a)                  # 12.566370614359172</code></pre>
<p>La definition (<code>def</code>) ne fait qu'associer un nom a un bloc de code : rien n'est
execute. Seul l'<strong>appel</strong> declenche l'execution.</p>

<div class="box def"><span class="box-title">Vocabulaire</span>
<ul>
<li><strong>Parametre</strong> (ou parametre formel) : le nom qui figure dans la definition.</li>
<li><strong>Argument</strong> (ou parametre effectif) : la valeur passee lors de l'appel.</li>
<li><strong>Signature</strong> : le nom de la fonction et la liste de ses parametres.</li>
<li><strong>Specification</strong> : ce que la fonction promet de faire (docstring), par
opposition a son <strong>implementation</strong> (le corps).</li>
</ul></div>

<h3><code>return</code> : valeur de retour</h3>
<pre><code class="language-python">def carre(x):
    return x * x           # renvoie une valeur, utilisable dans un calcul

def affiche_carre(x):
    print(x * x)           # affiche, mais ne renvoie RIEN

y = carre(5)               # y vaut 25
z = affiche_carre(5)       # affiche 25, et z vaut None
print(2 * carre(3))        # 18
print(2 * affiche_carre(3))  # TypeError : None n'est pas multipliable</code></pre>

<div class="box warn"><span class="box-title">La confusion la plus couteuse</span>
<p><code>print</code> <strong>affiche</strong>, <code>return</code> <strong>renvoie</strong>. Une
fonction qui se contente d'afficher est inutilisable dans un autre calcul. Dans un devoir, sauf
mention explicite, une fonction doit <strong>toujours</strong> renvoyer son resultat.</p></div>

<p>Points de detail sur <code>return</code> :</p>
<ul>
<li>il termine immediatement la fonction : le code qui suit n'est pas execute ;</li>
<li>une fonction sans <code>return</code> (ou avec un <code>return</code> nu) renvoie
<code>None</code> ;</li>
<li>on peut renvoyer plusieurs valeurs : c'est en realite un tuple.</li>
</ul>
<pre><code class="language-python">def div_euclide(a, b):
    """Renvoie le couple (quotient, reste)."""
    return a // b, a % b       # tuple implicite

q, r = div_euclide(17, 5)      # depaquetage : q vaut 3, r vaut 2
t = div_euclide(17, 5)         # t vaut (3, 2)</code></pre>

<h3>Parametres par defaut et arguments nommes</h3>
<pre><code class="language-python">def puissance(x, n=2):
    """x^n ; n vaut 2 par defaut."""
    return x ** n

puissance(5)           # 25   : n prend sa valeur par defaut
puissance(5, 3)        # 125  : argument positionnel
puissance(n=3, x=5)    # 125  : arguments nommes, l'ordre est libre</code></pre>
<p>Les parametres a valeur par defaut doivent figurer <strong>apres</strong> ceux qui n'en ont
pas.</p>

<div class="box warn"><span class="box-title">Piege majeur — valeur par defaut mutable</span>
<pre><code class="language-python">def ajoute(x, t=[]):        # NE JAMAIS FAIRE CELA
    t.append(x)
    return t

ajoute(1)      # [1]
ajoute(2)      # [1, 2] !!! la meme liste est reutilisee</code></pre>
<p>La valeur par defaut est evaluee <strong>une seule fois</strong>, a la definition. Si elle est
mutable, elle est partagee par tous les appels. La forme correcte :</p>
<pre><code class="language-python">def ajoute(x, t=None):
    if t is None:
        t = []
    t.append(x)
    return t</code></pre></div>
'''

S2 = r'''
<p>Comprendre <em>ou</em> vit une variable est indispensable pour ecrire des fonctions correctes.
C'est la source d'erreur numero un chez les debutants.</p>

<div class="box def"><span class="box-title">Definition — Portee (scope)</span>
<p>La <strong>portee</strong> d'une variable est la region du programme ou son nom est visible.
Une variable creee dans une fonction est <strong>locale</strong> : elle nait a l'appel, meurt au
retour, et est invisible de l'exterieur. Une variable creee au niveau du module est
<strong>globale</strong>.</p></div>

<pre><code class="language-python">def f():
    a = 10          # a est LOCALE a f
    print(a)

f()                 # 10
print(a)            # NameError : a n'existe pas ici</code></pre>

<h3>La regle LEGB</h3>
<p>Pour resoudre un nom, Python cherche dans l'ordre :</p>
<ol>
<li><strong>L</strong>ocal : le corps de la fonction courante ;</li>
<li><strong>E</strong>nclosing : les fonctions englobantes ;</li>
<li><strong>G</strong>lobal : le niveau du module ;</li>
<li><strong>B</strong>uilt-in : les fonctions natives (<code>len</code>, <code>max</code>...).</li>
</ol>
<p>La premiere trouvee gagne. C'est pourquoi definir <code>max = 3</code> au niveau global masque
la fonction native.</p>

<pre><code class="language-python">x = "global"

def g():
    print(x)          # lecture : Python remonte au niveau global -&gt; "global"

def h():
    x = "local"       # AFFECTATION : x devient local a h
    print(x)          # "local"

g(); h(); print(x)    # global / local / global</code></pre>

<div class="box warn"><span class="box-title">L'erreur qui surprend</span>
<pre><code class="language-python">c = 0
def incremente():
    c = c + 1      # UnboundLocalError
incremente()</code></pre>
<p>Des qu'un nom est <em>affecte</em> quelque part dans une fonction, Python le considere comme
local <strong>dans toute la fonction</strong>, y compris avant l'affectation. La lecture
<code>c + 1</code> porte donc sur un <code>c</code> local pas encore initialise.</p></div>

<h3><code>global</code> : a fuir</h3>
<pre><code class="language-python">c = 0
def incremente():
    global c        # techniquement correct...
    c = c + 1</code></pre>
<p>Cela fonctionne, mais rend la fonction dependante d'un etat exterieur : elle n'est plus
testable isolement, son comportement depend de l'ordre des appels. <strong>La bonne
solution</strong> est de passer la valeur en parametre et de renvoyer le resultat :</p>
<pre><code class="language-python">def incremente(c):
    return c + 1

c = incremente(c)</code></pre>

<div class="box def"><span class="box-title">Definition — Fonction pure</span>
<p>Une fonction est <strong>pure</strong> si (i) sa valeur de retour ne depend que de ses
arguments et (ii) elle ne modifie rien en dehors d'elle-meme (pas d'<em>effet de bord</em>). Les
fonctions pures sont plus faciles a tester, a prouver et a reutiliser. C'est le style a viser en
CPGE.</p></div>

<h3>Passage des arguments : le point delicat</h3>
<p>Python passe les arguments <strong>par reference d'objet</strong>. La fonction recoit une
nouvelle etiquette collee sur le <em>meme</em> objet. Les consequences dependent de la
mutabilite.</p>
<pre><code class="language-python">def modifie_entier(n):
    n = n + 1          # rattache le nom LOCAL n a un nouvel objet
    return n

a = 5
modifie_entier(a)
print(a)               # 5 : inchange, un int est IMMUABLE</code></pre>
<pre><code class="language-python">def modifie_liste(t):
    t.append(99)       # MODIFIE l'objet lui-meme

u = [1, 2]
modifie_liste(u)
print(u)               # [1, 2, 99] : la liste appelante est modifiee !</code></pre>
<pre><code class="language-python">def remplace_liste(t):
    t = [0, 0]         # rattache le nom LOCAL a une nouvelle liste

u = [1, 2]
remplace_liste(u)
print(u)               # [1, 2] : inchange</code></pre>

<table>
<thead><tr><th>Type</th><th>Mutable ?</th><th>Une modification dans la fonction est-elle visible ?</th></tr></thead>
<tbody>
<tr><td><code>int</code>, <code>float</code>, <code>bool</code>, <code>str</code>,
    <code>tuple</code></td><td>non</td><td>non</td></tr>
<tr><td><code>list</code>, <code>dict</code>, <code>set</code></td><td>oui</td>
    <td>oui, si l'on modifie l'objet (<code>append</code>, <code>t[i] = ...</code>)</td></tr>
</tbody></table>

<div class="box method"><span class="box-title">Methode — deux styles a distinguer</span>
<pre><code class="language-python">def trie_en_place(t):
    """Modifie t. Renvoie None. (Effet de bord assume.)"""
    t.sort()

def trie_copie(t):
    """Renvoie une NOUVELLE liste triee. t est inchangee."""
    return sorted(t)</code></pre>
<p>Choisir l'un ou l'autre, jamais les deux : une fonction qui modifie <em>et</em> renvoie induit
en erreur. La convention Python est qu'une fonction modifiant en place renvoie
<code>None</code>.</p></div>
'''

S3 = r'''
<h3>Ce qui se passe a l'appel : la pile d'execution</h3>
<p>A chaque appel, Python empile un <strong>bloc d'activation</strong> contenant les parametres
et les variables locales. Au <code>return</code>, ce bloc est depile et sa memoire liberee.</p>

<pre><code class="language-python">def cube(x):
    return x * carre(x)

def carre(x):
    return x * x

print(cube(3))</code></pre>

<div class="viz" id="viz-stack">
<div class="viz-title">Pile d'appels : execution pas a pas de <code>cube(3)</code></div>
<div class="viz-stage" id="st-stage" style="flex-direction:column;align-items:stretch;justify-content:flex-end;min-height:170px"></div>
<div class="viz-controls">
  <button class="primary" id="st-next">Etape suivante</button>
  <button id="st-reset">Recommencer</button>
  <span class="viz-step-counter" id="st-count">etape 0 / 8</span>
</div>
<div class="viz-status" id="st-msg">Cliquer sur « Etape suivante » pour derouler l'appel.</div>
</div>

<script>
(function () {
  var ETAPES = [
    { frames: [], msg: "Etat initial : la pile est vide, on va evaluer cube(3)." },
    { frames: ["cube(x=3)"], msg: "Appel de cube(3) : un bloc d'activation est empile, le parametre x y vaut 3." },
    { frames: ["cube(x=3)"], msg: "Le corps de cube evalue x * carre(x) : il faut d'abord calculer carre(3)." },
    { frames: ["cube(x=3)", "carre(x=3)"], msg: "Appel de carre(3) : un second bloc est empile. Les deux x coexistent sans se confondre : ils sont dans des blocs differents." },
    { frames: ["cube(x=3)", "carre(x=3)*"], msg: "carre calcule 3*3 = 9 et execute return 9." },
    { frames: ["cube(x=3)"], msg: "Le bloc de carre est depile : ses variables locales disparaissent. La valeur 9 remonte a l'appelant." },
    { frames: ["cube(x=3)*"], msg: "cube calcule 3 * 9 = 27 et execute return 27." },
    { frames: [], msg: "Le bloc de cube est depile a son tour. La pile est vide, print affiche 27." }
  ];
  var i = 0;
  var stage = document.getElementById("st-stage");
  var msg = document.getElementById("st-msg");
  var cnt = document.getElementById("st-count");

  function render() {
    var e = ETAPES[i];
    if (e.frames.length === 0) {
      stage.innerHTML = '<div style="color:var(--color-muted);font-family:var(--font-mono);' +
                        'font-size:0.85rem;text-align:center">(pile vide)</div>';
    } else {
      var h = "";
      for (var k = e.frames.length - 1; k >= 0; k--) {
        var f = e.frames[k], ret = f.slice(-1) === "*";
        h += '<div class="frame' + (ret ? " returning" : "") + '">' +
             (ret ? f.slice(0, -1) + "  &rarr; return" : f) + "</div>";
      }
      stage.innerHTML = h;
    }
    msg.textContent = e.msg;
    cnt.textContent = "etape " + i + " / " + (ETAPES.length - 1);
  }
  document.getElementById("st-next").onclick = function () {
    if (i < ETAPES.length - 1) i++;
    render();
  };
  document.getElementById("st-reset").onclick = function () { i = 0; render(); };
  render();
})();
</script>

<div class="box prop"><span class="box-title">Consequence</span>
<p>Deux blocs distincts peuvent contenir une variable de meme nom sans interference : les
variables locales sont <em>vraiment</em> locales. C'est ce mecanisme qui rend la recursivite
possible (chapitre 14) : chaque appel recursif possede son propre jeu de variables.</p></div>

<h3>Fonctions natives utiles</h3>
<table>
<thead><tr><th>Fonction</th><th>Role</th><th>Exemple</th></tr></thead>
<tbody>
<tr><td><code>len(s)</code></td><td>longueur</td><td><code>len([1,2,3])</code> &rarr; 3</td></tr>
<tr><td><code>abs(x)</code></td><td>valeur absolue</td><td><code>abs(-3)</code> &rarr; 3</td></tr>
<tr><td><code>min</code>, <code>max</code></td><td>extremums</td><td><code>max(3, 7)</code>, <code>max(t)</code></td></tr>
<tr><td><code>sum(t)</code></td><td>somme</td><td><code>sum([1,2,3])</code> &rarr; 6</td></tr>
<tr><td><code>round(x, n)</code></td><td>arrondi</td><td><code>round(3.14159, 2)</code> &rarr; 3.14</td></tr>
<tr><td><code>divmod(a,b)</code></td><td>(quotient, reste)</td><td><code>divmod(17,5)</code> &rarr; (3,2)</td></tr>
<tr><td><code>sorted(t)</code></td><td>copie triee</td><td><code>sorted([3,1,2])</code> &rarr; [1,2,3]</td></tr>
<tr><td><code>enumerate(t)</code></td><td>couples (indice, valeur)</td><td>voir chapitre 3</td></tr>
<tr><td><code>zip(t, u)</code></td><td>appariement</td><td><code>list(zip([1,2],"ab"))</code></td></tr>
</tbody></table>

<h3>Fonctions anonymes</h3>
<pre><code class="language-python">f = lambda x: x**2 + 1        # equivaut a def f(x): return x**2 + 1
f(3)                          # 10

points = [(1, 5), (2, 3), (3, 9)]
points.sort(key=lambda p: p[1])      # tri selon la 2e coordonnee</code></pre>
<p>Une <code>lambda</code> ne contient qu'une <em>expression</em>, pas d'instruction. On ne
l'utilise que comme argument (cle de tri, filtre) ; l'affecter a un nom est un contresens : autant
ecrire un <code>def</code>.</p>

<h3>Modularite : concevoir avec des fonctions</h3>
<div class="box method"><span class="box-title">Methode — decomposer un probleme</span>
<ol>
<li>Identifier les <strong>sous-problemes independants</strong> : chacun devient une fonction.</li>
<li>Ecrire pour chacun sa <strong>specification</strong> avant son code.</li>
<li>Ecrire les <strong>tests</strong> (<code>assert</code>) juste apres la fonction.</li>
<li>Assembler dans une fonction principale qui n'orchestre que les appels.</li>
</ol>
<p>Regle empirique : si une fonction depasse une vingtaine de lignes ou comporte plus de trois
niveaux d'indentation, elle en cache probablement deux.</p></div>

<div class="box example"><span class="box-title">Application — statistiques d'une serie</span>
<pre><code class="language-python">def moyenne(t):
    """Moyenne arithmetique de la liste non vide t."""
    return sum(t) / len(t)

def variance(t):
    """Variance (population) de la liste non vide t."""
    m = moyenne(t)
    return sum((x - m)**2 for x in t) / len(t)

def ecart_type(t):
    """Ecart-type de la liste non vide t."""
    return variance(t) ** 0.5

def mediane(t):
    """Mediane de la liste non vide t (t n'est pas modifiee)."""
    u = sorted(t)
    n = len(u)
    if n % 2 == 1:
        return u[n // 2]
    return (u[n//2 - 1] + u[n//2]) / 2

def resume(t):
    """Renvoie un dictionnaire de statistiques descriptives."""
    return {"n": len(t), "moyenne": moyenne(t), "mediane": mediane(t),
            "ecart_type": ecart_type(t), "min": min(t), "max": max(t)}

s = [12, 15, 9, 18, 11]
assert moyenne(s) == 13.0
assert mediane(s) == 12
assert abs(ecart_type(s) - 3.1622776601683795) &lt; 1e-12</code></pre>
<p>Chaque fonction est courte, testable, et <code>ecart_type</code> reutilise
<code>variance</code> qui reutilise <code>moyenne</code> : c'est la composition qui fait la
puissance de la decomposition.</p></div>

<div class="keypoints">
<h3>L'essentiel du chapitre</h3>
<ul>
<li><code>return</code> renvoie, <code>print</code> affiche : ne jamais confondre.</li>
<li>Une variable affectee dans une fonction est locale ; <code>global</code> est a proscrire.</li>
<li>Les objets immuables (<code>int</code>, <code>str</code>, <code>tuple</code>) ne peuvent pas
etre modifies par une fonction ; les listes et dictionnaires, si.</li>
<li>Ne jamais utiliser une valeur par defaut mutable (<code>def f(t=[])</code>).</li>
<li>Une fonction pure ne depend que de ses arguments et ne produit aucun effet de bord.</li>
<li>Chaque appel possede son propre bloc d'activation dans la pile.</li>
<li>Specifier, puis coder, puis tester avec des <code>assert</code>.</li>
</ul>
</div>
'''

SECTIONS = [
    ("Definir et appeler une fonction", S1),
    ("Portee des variables et passage des arguments", S2),
    ("Pile d'appels, fonctions natives et modularite", S3),
]

EXO_INTRO = r'''
<p>Toutes les fonctions demandees doivent etre accompagnees d'une docstring precisant leur
specification et de tests par <code>assert</code>.</p>
'''

E1 = r'''
<p>Que vaut <code>x</code> apres chaque fragment ? Justifier.</p>
<pre><code class="language-python">a) def f(n): n = n * 2
   x = 3; f(x)

b) def f(t): t.append(0)
   x = [1]; f(x)

c) def f(t): t = t + [0]
   x = [1]; f(x)

d) def f(t): t[0] = 99
   x = [1, 2]; f(x)

e) def f(s): s = s.upper()
   x = "ab"; f(x)

f) def f(t): return t.sort()
   x = [3, 1]; y = f(x)</code></pre>
'''

C1 = r'''
<table>
<thead><tr><th></th><th>Valeur de <code>x</code></th><th>Explication</th></tr></thead>
<tbody>
<tr><td>a</td><td><code>3</code></td><td><code>int</code> immuable ; <code>n</code> est un nom local reaffecte</td></tr>
<tr><td>b</td><td><code>[1, 0]</code></td><td><code>append</code> modifie l'objet lui-meme</td></tr>
<tr><td>c</td><td><code>[1]</code></td><td><code>t + [0]</code> cree une <em>nouvelle</em> liste, affectee au nom local</td></tr>
<tr><td>d</td><td><code>[99, 2]</code></td><td>affectation d'une case : modification en place</td></tr>
<tr><td>e</td><td><code>"ab"</code></td><td>les chaines sont immuables ; <code>upper</code> renvoie une copie</td></tr>
<tr><td>f</td><td><code>[1, 3]</code>, et <code>y</code> vaut <code>None</code></td>
    <td><code>sort</code> trie en place et renvoie <code>None</code></td></tr>
</tbody></table>
<div class="box tip"><span class="box-title">Regle mnemotechnique</span>
<p>Une <em>affectation</em> <code>t = ...</code> dans la fonction ne sort jamais. Une
<em>mutation</em> <code>t.append(...)</code>, <code>t[i] = ...</code>, <code>t.sort()</code>
sort toujours (si l'objet est mutable).</p></div>
'''

E2 = r'''
<ol>
<li>Ecrire <code>est_premier(n)</code> renvoyant un booleen.</li>
<li>Ecrire <code>premiers_jusqua(n)</code> renvoyant la liste des nombres premiers \(\le n\), en
reutilisant la fonction precedente.</li>
<li>Ecrire <code>nieme_premier(k)</code> renvoyant le \(k\)-ieme nombre premier
(<code>nieme_premier(1)</code> vaut 2).</li>
<li>Ecrire <code>decomposition(n)</code> renvoyant la liste des facteurs premiers de \(n\) avec
repetition : <code>decomposition(360)</code> vaut <code>[2, 2, 2, 3, 3, 5]</code>.</li>
</ol>
'''

C2 = r'''
<pre><code class="language-python">def est_premier(n):
    """n est-il un nombre premier ? n entier quelconque."""
    if n &lt; 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d &lt;= n:
        if n % d == 0:
            return False
        d += 2                    # seuls les diviseurs impairs restent a tester
    return True

def premiers_jusqua(n):
    """Liste croissante des nombres premiers &lt;= n."""
    return [k for k in range(2, n + 1) if est_premier(k)]

def nieme_premier(k):
    """k-ieme nombre premier, k &gt;= 1."""
    compte, n = 0, 1
    while compte &lt; k:
        n += 1
        if est_premier(n):
            compte += 1
    return n

def decomposition(n):
    """Facteurs premiers de n &gt;= 2, avec multiplicite, en ordre croissant."""
    facteurs = []
    d = 2
    while d * d &lt;= n:
        while n % d == 0:         # on epuise le facteur d
            facteurs.append(d)
            n //= d
        d += 1
    if n &gt; 1:                     # reste un facteur premier &gt; sqrt(n initial)
        facteurs.append(n)
    return facteurs

assert premiers_jusqua(20) == [2, 3, 5, 7, 11, 13, 17, 19]
assert nieme_premier(1) == 2 and nieme_premier(100) == 541
assert decomposition(360) == [2, 2, 2, 3, 3, 5]
assert decomposition(97) == [97]
from math import prod
for n in range(2, 2000):
    assert prod(decomposition(n)) == n</code></pre>
<p>Dans <code>decomposition</code>, le test final <code>if n &gt; 1</code> est indispensable :
apres la boucle, ce qui reste de <code>n</code> est soit 1, soit un facteur premier superieur a
la racine de la valeur courante (par exemple pour \(n = 2\cdot 97\)).</p>
'''

E3 = r'''
<p>Ecrire, sans utiliser les fonctions natives correspondantes :</p>
<ol>
<li><code>mon_max(t)</code> : maximum d'une liste non vide.</li>
<li><code>mon_sum(t)</code> : somme des elements.</li>
<li><code>mon_abs(x)</code>, <code>mon_min(a, b)</code>.</li>
<li><code>moyenne_ponderee(valeurs, poids)</code> : \(\frac{\sum v_i p_i}{\sum p_i}\), avec
verification que les deux listes ont meme longueur et que la somme des poids est non nulle.</li>
</ol>
'''

C3 = r'''
<pre><code class="language-python">def mon_max(t):
    """Plus grand element de la liste non vide t."""
    m = t[0]
    for x in t:
        if x &gt; m:
            m = x
    return m

def mon_sum(t):
    """Somme des elements de t (0 si t est vide)."""
    s = 0
    for x in t:
        s += x
    return s

def mon_abs(x):
    return x if x &gt;= 0 else -x

def mon_min(a, b):
    return a if a &lt; b else b

def moyenne_ponderee(valeurs, poids):
    """Moyenne de valeurs ponderee par poids.

    Preconditions : meme longueur, somme des poids non nulle.
    Renvoie None si elles ne sont pas verifiees.
    """
    if len(valeurs) != len(poids) or len(valeurs) == 0:
        return None
    total = mon_sum(poids)
    if total == 0:
        return None
    s = 0
    for i in range(len(valeurs)):
        s += valeurs[i] * poids[i]
    return s / total

assert mon_max([-5, -2, -9]) == -2
assert mon_sum([]) == 0
assert moyenne_ponderee([12, 16], [1, 3]) == 15.0
assert moyenne_ponderee([1], [0]) is None</code></pre>
<p>Noter que <code>mon_sum([])</code> vaut 0 (element neutre) alors que <code>mon_max([])</code>
n'a pas de sens : d'ou la precondition « liste non vide », qu'il faut expliciter.</p>
'''

E4 = r'''
<p>On considere :</p>
<pre><code class="language-python">def mystere(t, x=[]):
    x.append(t)
    return x

print(mystere(1))
print(mystere(2))
print(mystere(3, []))
print(mystere(4))</code></pre>
<ol>
<li>Predire l'affichage, puis verifier.</li>
<li>Expliquer precisement le mecanisme.</li>
<li>Corriger la fonction.</li>
<li>Existe-t-il des cas ou une valeur par defaut mutable est acceptable ?</li>
</ol>
'''

C4 = r'''
<p><strong>1.</strong></p>
<pre><code>[1]
[1, 2]
[3]
[1, 2, 4]</code></pre>

<p><strong>2.</strong> L'expression <code>[]</code> qui sert de valeur par defaut est evaluee
<strong>une seule fois</strong>, au moment ou l'instruction <code>def</code> est executee. La
liste ainsi creee est stockee dans l'attribut <code>mystere.__defaults__</code> et
<em>reutilisee</em> a chaque appel omettant l'argument. Les appels 1, 2 et 4 partagent donc la
meme liste, qui s'allonge. Le troisieme appel fournit explicitement une nouvelle liste, sans
effet sur celle par defaut.</p>
<pre><code class="language-python">print(mystere.__defaults__)     # ([1, 2, 4],)  : la liste partagee</code></pre>

<p><strong>3.</strong></p>
<pre><code class="language-python">def correcte(t, x=None):
    """x=None signifie 'liste vide neuve a chaque appel'."""
    if x is None:
        x = []
    x.append(t)
    return x</code></pre>

<p><strong>4.</strong> Oui, si la valeur par defaut n'est jamais modifiee, ou si le partage est
precisement l'effet recherche (memoisation par cache partage, compteur d'appels). Mais il faut
alors le documenter explicitement, car c'est contre-intuitif :</p>
<pre><code class="language-python">def fib(n, cache={0: 0, 1: 1}):
    """Le cache partage entre les appels est ici volontaire (memoisation)."""
    if n not in cache:
        cache[n] = fib(n-1, cache) + fib(n-2, cache)
    return cache[n]</code></pre>
'''

E5 = r'''
<p>Une fonction \(f\) etant donnee, ecrire les fonctions suivantes qui prennent
<code>f</code> en parametre :</p>
<ol>
<li><code>tabule(f, a, b, n)</code> : liste des \(f(a + k h)\) pour \(k = 0..n\), \(h=(b-a)/n\).</li>
<li><code>compose(f, g)</code> : renvoie la fonction \(x \mapsto f(g(x))\).</li>
<li><code>iterer(f, n)</code> : renvoie \(f^{\circ n}\), c'est-a-dire \(f\) composee \(n\) fois
avec elle-meme (\(f^{\circ 0} = \mathrm{id}\)).</li>
<li><code>point_fixe(f, x0, eps, nmax)</code> : itere \(x_{k+1} = f(x_k)\) jusqu'a
\(|x_{k+1}-x_k| &lt; \varepsilon\) ou \(n_{\max}\) iterations. Tester sur
\(f(x)=\cos x\).</li>
</ol>
'''

C5 = r'''
<pre><code class="language-python">def tabule(f, a, b, n):
    """Valeurs de f en n+1 points equirepartis de [a, b]."""
    h = (b - a) / n
    return [f(a + k*h) for k in range(n + 1)]

def compose(f, g):
    """Renvoie la fonction x -&gt; f(g(x))."""
    def h(x):
        return f(g(x))
    return h

def iterer(f, n):
    """Renvoie f o f o ... o f (n fois). n = 0 donne l'identite."""
    def h(x):
        for _ in range(n):
            x = f(x)
        return x
    return h

def point_fixe(f, x0, eps=1e-12, nmax=1000):
    """Iteration de point fixe. Renvoie (x, nb_iterations, convergence)."""
    x = x0
    for k in range(1, nmax + 1):
        y = f(x)
        if abs(y - x) &lt; eps:
            return y, k, True
        x = y
    return x, nmax, False

from math import cos, sqrt
carre = lambda x: x*x
assert compose(carre, lambda x: x + 1)(3) == 16      # (3+1)^2
assert iterer(lambda x: 2*x, 5)(1) == 32             # 2^5
assert iterer(carre, 0)(7) == 7                      # identite

x, k, ok = point_fixe(cos, 1.0)
print(x, k, ok)      # 0.7390851332151607  (le "nombre de Dottie"), ~90 iterations</code></pre>

<div class="box tip"><span class="box-title">Notion — fonction d'ordre superieur</span>
<p>Une fonction qui prend une fonction en argument ou en renvoie une est dite <strong>d'ordre
superieur</strong>. C'est possible parce qu'en Python les fonctions sont des objets de premiere
classe : on peut les affecter, les stocker dans une liste, les passer en parametre. Cette idee
est reutilisee pour les cles de tri (<code>key=</code>) et pour les methodes numeriques des
chapitres 21 a 23, ou l'on passe la fonction a integrer ou a annuler.</p></div>

<p>La convergence de \(x_{k+1} = \cos(x_k)\) est garantie par le theoreme du point fixe :
\(\cos\) est \(k\)-lipschitzienne de rapport \(|\sin| \le \sin(1) \approx 0{,}84 &lt; 1\) sur
\([0,1]\), qui est stable par \(\cos\). La convergence est <em>lineaire</em>, d'ou le nombre
eleve d'iterations ; la methode de Newton (chapitre 21) fera bien mieux.</p>
'''

E6 = r'''
<p>Ecrire un module de gestion de polynomes representes par la liste de leurs coefficients,
\(P = \sum a_i X^i\) etant code par <code>[a0, a1, ..., an]</code>.</p>
<ol>
<li><code>evalue(P, x)</code> par le schema de Horner.</li>
<li><code>somme(P, Q)</code> et <code>produit(P, Q)</code>.</li>
<li><code>derive(P)</code>.</li>
<li>Verifier sur des exemples que \((PQ)' = P'Q + PQ'\).</li>
<li>Quelle est la complexite de <code>produit</code> ?</li>
</ol>
'''

C6 = r'''
<pre><code class="language-python">def evalue(P, x):
    """Valeur en x du polynome P = [a0, a1, ..., an], par Horner. n multiplications."""
    v = 0
    for a in reversed(P):
        v = v * x + a
    return v

def somme(P, Q):
    """Somme de deux polynomes."""
    n = max(len(P), len(Q))
    R = [0] * n
    for i, a in enumerate(P):
        R[i] += a
    for i, a in enumerate(Q):
        R[i] += a
    return R

def produit(P, Q):
    """Produit de deux polynomes (algorithme naif)."""
    if not P or not Q:
        return []
    R = [0] * (len(P) + len(Q) - 1)
    for i, a in enumerate(P):
        for j, b in enumerate(Q):
            R[i + j] += a * b
    return R

def derive(P):
    """Polynome derive."""
    return [i * P[i] for i in range(1, len(P))]

P = [1, 2, 3]        # 1 + 2X + 3X^2
Q = [0, 1]           # X
assert evalue(P, 2) == 1 + 4 + 12
assert somme(P, Q) == [1, 3, 3]
assert produit(P, Q) == [0, 1, 2, 3]
assert derive(P) == [2, 6]

# (PQ)' = P'Q + PQ'
import random
for _ in range(200):
    A = [random.randint(-5, 5) for _ in range(random.randint(1, 6))]
    B = [random.randint(-5, 5) for _ in range(random.randint(1, 6))]
    g = derive(produit(A, B))
    d = somme(produit(derive(A), B), produit(A, derive(B)))
    g += [0] * (len(d) - len(g))
    d += [0] * (len(g) - len(d))
    assert g == d
print("formule de Leibniz verifiee")</code></pre>

<p><strong>5.</strong> La double boucle de <code>produit</code> effectue exactement
\(\deg P \cdot \deg Q\) multiplications, soit \(\Theta(nm)\) et \(\Theta(n^2)\) pour deux
polynomes de meme degre. L'algorithme de Karatsuba abaisse ce cout a
\(\Theta(n^{\log_2 3}) \approx \Theta(n^{1{,}585})\), et la transformee de Fourier rapide a
\(\Theta(n\log n)\).</p>
<p>Le schema de Horner, lui, n'utilise que \(n\) multiplications et \(n\) additions pour evaluer
un polynome de degre \(n\), contre \(\Theta(n^2)\) pour la methode naive qui recalcule chaque
\(x^i\). On peut montrer que \(n\) multiplications sont necessaires : Horner est optimal.</p>
'''

E7 = r'''
<p>On veut ecrire un mini-systeme de test.</p>
<ol>
<li>Ecrire <code>verifie(nom, obtenu, attendu)</code> qui affiche <code>OK</code> ou un message
d'erreur detaille, et renvoie un booleen.</li>
<li>Ecrire <code>lance_tests(f, cas)</code> ou <code>cas</code> est une liste de couples
<code>(arguments, resultat_attendu)</code>, qui applique <code>f</code> et compte les
reussites.</li>
<li>L'appliquer a une fonction <code>fibonacci(n)</code>.</li>
<li>Que se passe-t-il si <code>f</code> leve une exception ? Rendre <code>lance_tests</code>
robuste.</li>
</ol>
'''

C7 = r'''
<pre><code class="language-python">def verifie(nom, obtenu, attendu):
    """Compare obtenu et attendu, affiche le resultat, renvoie un booleen."""
    if obtenu == attendu:
        print(f"  OK   {nom}")
        return True
    print(f"  ECHEC {nom} : obtenu {obtenu!r}, attendu {attendu!r}")
    return False

def lance_tests(f, cas):
    """cas : liste de (tuple_arguments, resultat_attendu). Renvoie (reussis, total)."""
    reussis = 0
    print(f"Tests de {f.__name__} :")
    for args, attendu in cas:
        nom = f"{f.__name__}{args}"
        try:
            obtenu = f(*args)
        except Exception as e:
            print(f"  ERREUR {nom} : {type(e).__name__} : {e}")
            continue
        if verifie(nom, obtenu, attendu):
            reussis += 1
    print(f"=&gt; {reussis}/{len(cas)} tests reussis\n")
    return reussis, len(cas)

def fibonacci(n):
    """n-ieme terme de la suite de Fibonacci, F(0)=0, F(1)=1."""
    if n &lt; 0:
        raise ValueError("n doit etre positif")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

lance_tests(fibonacci, [
    ((0,), 0), ((1,), 1), ((10,), 55), ((30,), 832040),
    ((-1,), None),          # provoque volontairement une exception
    ((5,), 999),            # echec volontaire
])</code></pre>
<pre><code>Tests de fibonacci :
  OK   fibonacci(0,)
  OK   fibonacci(1,)
  OK   fibonacci(10,)
  OK   fibonacci(30,)
  ERREUR fibonacci(-1,) : ValueError : n doit etre positif
  ECHEC fibonacci(5,) : obtenu 5, attendu 999
=&gt; 4/6 tests reussis</code></pre>

<p><strong>4.</strong> Sans le bloc <code>try / except</code>, la premiere exception
interromprait toute la campagne de tests. Le capturer permet de signaler l'anomalie et de
poursuivre. Noter <code>f.__name__</code> qui donne le nom de la fonction, et
<code>f(*args)</code> qui <em>deballe</em> le tuple d'arguments.</p>
<div class="box tip"><span class="box-title">Bonne pratique</span>
<p>En Python, on utilise en pratique le module <code>unittest</code> ou
<code>pytest</code>. En CPGE, un simple <code>assert</code> suffit : il est concis et leve
<code>AssertionError</code> en pointant la ligne fautive.</p></div>
'''

E8 = r'''
<p><em>Type concours.</em> Une fonction \(f\) est dite <strong>memoisee</strong> si elle
conserve les resultats deja calcules pour ne pas les recalculer.</p>
<ol>
<li>Ecrire <code>memoise(f)</code> qui prend une fonction d'un argument entier et renvoie une
version memoisee.</li>
<li>L'appliquer a une fonction de comptage des chemins dans une grille : \(C(i,j)\) est le
nombre de chemins allant de \((0,0)\) a \((i,j)\) par pas unitaires vers la droite ou vers le
haut. Etablir la relation de recurrence.</li>
<li>Sans memoisation, montrer que le nombre d'appels pour calculer \(C(n,n)\) est au moins
\(\binom{2n}{n}\). Avec memoisation, quel est le cout ?</li>
<li>Verifier que \(C(i,j) = \binom{i+j}{i}\).</li>
</ol>
'''

C8 = r'''
<pre><code class="language-python">def memoise(f):
    """Renvoie une version memoisee de f (fonction d'un ou plusieurs arguments hachables)."""
    cache = {}
    def g(*args):
        if args not in cache:
            cache[args] = f(*args)
        return cache[args]
    g.cache = cache          # accessible pour l'inspection
    g.__name__ = "memo_" + f.__name__
    return g</code></pre>

<p><strong>2.</strong> Pour atteindre \((i,j)\), le dernier pas vient soit de \((i-1,j)\), soit
de \((i,j-1)\). Ces deux familles de chemins sont disjointes et les recouvrent toutes, d'ou
\[ C(i,j) = C(i-1,j) + C(i,j-1), \qquad C(i,0) = C(0,j) = 1. \]</p>
<pre><code class="language-python">appels = 0

def chemins(i, j):
    global appels
    appels += 1
    if i == 0 or j == 0:
        return 1
    return chemins(i-1, j) + chemins(i, j-1)

appels = 0; chemins(10, 10); print(appels)        # 369511 appels

chemins_memo = memoise(chemins)
appels = 0; print(chemins_memo(10, 10), appels)   # 184756, et bien moins d'appels</code></pre>

<p><strong>3.</strong> Sans memoisation, l'arbre des appels a exactement \(C(n,n)\) feuilles
(chaque feuille correspond a un chemin complet, puisque le calcul explore un a un tous les
chemins). Un arbre binaire a \(F\) feuilles ayant au moins \(F\) noeuds internes lorsque chaque
noeud interne a deux fils, le nombre total d'appels est \(\ge 2C(n,n) - 1\), avec
\(C(n,n) = \binom{2n}{n} \sim \frac{4^n}{\sqrt{\pi n}}\) : croissance <strong>exponentielle</strong>.</p>
<p>Avec memoisation, chaque couple \((i,j)\) de la grille n'est calcule qu'une fois, et son calcul
coute \(O(1)\) : le total est \(\Theta(n^2)\) operations et \(\Theta(n^2)\) memoire. On passe de
\(4^n\) a \(n^2\).</p>

<p><strong>4.</strong> Un chemin de \((0,0)\) a \((i,j)\) est une suite de \(i+j\) pas dont
exactement \(i\) sont horizontaux : il est entierement determine par le choix des positions de
ces \(i\) pas parmi \(i+j\). D'ou \(C(i,j) = \binom{i+j}{i}\).</p>
<pre><code class="language-python">from math import comb
for i in range(9):
    for j in range(9):
        assert chemins_memo(i, j) == comb(i + j, i)
print("formule verifiee")</code></pre>
<div class="box tip"><span class="box-title">A retenir</span>
<p>La memoisation transforme un algorithme recursif exponentiel en algorithme polynomial des que
le nombre de sous-problemes <em>distincts</em> est polynomial. C'est le principe de la
<strong>programmation dynamique descendante</strong>. Python fournit le decorateur
<code>functools.lru_cache</code> qui fait exactement cela.</p></div>
'''

EXOS = [
    {"titre": "Effets de bord : predire l'etat final", "diff": 1, "enonce": E1, "corrige": C1},
    {"titre": "Primalite et decomposition en facteurs premiers", "diff": 2, "enonce": E2, "corrige": C2},
    {"titre": "Reecrire les fonctions natives", "diff": 1, "enonce": E3, "corrige": C3},
    {"titre": "Le piege de la valeur par defaut mutable", "diff": 2, "enonce": E4, "corrige": C4},
    {"titre": "Fonctions d'ordre superieur et point fixe", "diff": 3, "enonce": E5, "corrige": C5},
    {"titre": "Un module de calcul polynomial", "diff": 3, "enonce": E6, "corrige": C6},
    {"titre": "Ecrire son propre banc de tests", "diff": 2, "enonce": E7, "corrige": C7},
    {"titre": "Memoisation et comptage de chemins", "diff": 4, "enonce": E8, "corrige": C8},
]
