# -*- coding: utf-8 -*-
"""Chapitre 2 — Structures alternatives."""

S1 = r'''
<p>Un programme purement sequentiel execute toujours les memes instructions dans le meme ordre :
il calcule, mais ne <em>decide</em> pas. L'instruction conditionnelle introduit le premier
mecanisme de controle : choisir une branche selon la valeur de verite d'une expression.</p>

<div class="box def"><span class="box-title">Definition — Expression booleenne</span>
<p>Une <strong>expression booleenne</strong> est une expression dont l'evaluation produit
<code>True</code> ou <code>False</code>. Elle est construite a partir de comparaisons combinees
par les connecteurs <code>not</code>, <code>and</code>, <code>or</code>.</p></div>

<h3>Operateurs de comparaison</h3>
<table>
<thead><tr><th>Operateur</th><th>Sens</th><th>Exemple vrai</th></tr></thead>
<tbody>
<tr><td><code>==</code></td><td>egalite des <em>valeurs</em></td><td><code>3 == 3.0</code></td></tr>
<tr><td><code>!=</code></td><td>difference</td><td><code>"a" != "A"</code></td></tr>
<tr><td><code>&lt;</code> <code>&lt;=</code> <code>&gt;</code> <code>&gt;=</code></td>
    <td>ordre</td><td><code>2 &lt;= 2</code></td></tr>
<tr><td><code>in</code></td><td>appartenance</td><td><code>"y" in "Python"</code></td></tr>
<tr><td><code>is</code></td><td>identite des <em>objets</em></td><td><code>x is None</code></td></tr>
</tbody></table>

<div class="box warn"><span class="box-title">Ne pas confondre <code>=</code>, <code>==</code> et <code>is</code></span>
<ul>
<li><code>=</code> affecte. <code>if x = 3:</code> est une <code>SyntaxError</code>.</li>
<li><code>==</code> compare les valeurs : <code>[1,2] == [1,2]</code> vaut <code>True</code>.</li>
<li><code>is</code> compare les identites (meme objet en memoire) :
<code>[1,2] is [1,2]</code> vaut <code>False</code>, ce sont deux listes distinctes.</li>
</ul>
<p>On reserve <code>is</code> aux singletons : <code>if x is None:</code>,
<code>if b is True:</code>. Partout ailleurs, on utilise <code>==</code>.</p></div>

<h3>Les connecteurs logiques</h3>
<p>Tables de verite, avec \(P\) et \(Q\) booleens :</p>
<table>
<thead><tr><th>\(P\)</th><th>\(Q\)</th><th><code>not P</code></th><th><code>P and Q</code></th>
<th><code>P or Q</code></th></tr></thead>
<tbody>
<tr><td>V</td><td>V</td><td>F</td><td>V</td><td>V</td></tr>
<tr><td>V</td><td>F</td><td>F</td><td>F</td><td>V</td></tr>
<tr><td>F</td><td>V</td><td>V</td><td>F</td><td>V</td></tr>
<tr><td>F</td><td>F</td><td>V</td><td>F</td><td>F</td></tr>
</tbody></table>
<p>Le <code>or</code> de Python est le <strong>ou inclusif</strong> : il est vrai des que l'un des
deux operandes l'est. Le ou exclusif s'ecrit <code>P != Q</code> (ou <code>P ^ Q</code>).</p>

<div class="box prop"><span class="box-title">Lois de De Morgan</span>
<p>\[ \neg(P \wedge Q) \equiv (\neg P) \vee (\neg Q), \qquad
     \neg(P \vee Q) \equiv (\neg P) \wedge (\neg Q). \]
Elles servent constamment a simplifier une condition negative :</p>
<pre><code class="language-python">not (a &gt; 0 and b &gt; 0)      # equivaut a
a &lt;= 0 or b &lt;= 0           # forme plus lisible</code></pre></div>

<h3>Priorites</h3>
<p>Des plus fortes aux plus faibles : <em>arithmetique</em> &gt; <em>comparaisons</em> &gt;
<code>not</code> &gt; <code>and</code> &gt; <code>or</code>. Ainsi</p>
<pre><code class="language-python">a &lt; b and c &gt; d or e == f
# se lit  ((a &lt; b) and (c &gt; d)) or (e == f)</code></pre>
<p>En cas de doute, parentheser : le correcteur ne penalise jamais des parentheses explicites.</p>

<h3>Valeur de verite des objets</h3>
<p>Toute valeur peut servir de condition. Sont <strong>faux</strong> : <code>False</code>,
<code>None</code>, <code>0</code>, <code>0.0</code>, <code>""</code>, <code>[]</code>,
<code>()</code>, <code>{}</code>, <code>set()</code>. Tout le reste est <strong>vrai</strong>.</p>
<pre><code class="language-python">t = []
if t:                    # equivaut a  if len(t) &gt; 0
    print("liste non vide")
else:
    print("liste vide")   # c'est cette branche</code></pre>

<div class="box tip"><span class="box-title">Style</span>
<p>Ecrire <code>if trouve:</code> et non <code>if trouve == True:</code> ; ecrire
<code>if not t:</code> et non <code>if len(t) == 0:</code>. Ces formes sont celles attendues et
lues instantanement.</p></div>
'''

S2 = r'''
<h3>Les trois formes</h3>
<pre><code class="language-python"># 1. alternative simple
if condition:
    bloc_si_vrai

# 2. alternative complete
if condition:
    bloc_si_vrai
else:
    bloc_si_faux

# 3. alternative multiple
if condition_1:
    bloc_1
elif condition_2:
    bloc_2
elif condition_3:
    bloc_3
else:
    bloc_par_defaut</code></pre>

<div class="box def"><span class="box-title">Semantique du <code>elif</code></span>
<p>Les conditions sont evaluees <strong>dans l'ordre</strong> et la premiere qui est vraie
declenche son bloc ; toutes les suivantes sont ignorees, meme si elles sont vraies.
Exactement <em>une</em> branche est executee (aucune s'il n'y a pas de <code>else</code> et
qu'aucune condition n'est verifiee).</p></div>

<h3>L'ordre des tests compte</h3>
<pre><code class="language-python">def mention(note):
    if note &gt;= 10:
        return "Passable"       # capte TOUT ce qui est &gt;= 10
    elif note &gt;= 12:
        return "Assez bien"     # JAMAIS atteint
    elif note &gt;= 14:
        return "Bien"           # JAMAIS atteint
    return "Insuffisant"</code></pre>
<p>Version correcte : tester du cas le plus restrictif au plus large.</p>
<pre><code class="language-python">def mention(note):
    """Renvoie la mention associee a une note sur 20."""
    if note &lt; 0 or note &gt; 20:
        return "Note invalide"
    if note &gt;= 16:
        return "Tres bien"
    if note &gt;= 14:
        return "Bien"
    if note &gt;= 12:
        return "Assez bien"
    if note &gt;= 10:
        return "Passable"
    return "Insuffisant"

assert mention(15.5) == "Bien"
assert mention(9.99) == "Insuffisant"
assert mention(20) == "Tres bien"</code></pre>

<div class="box method"><span class="box-title">Methode — <code>elif</code> ou <code>return</code> ?</span>
<p>Dans une fonction, chaque branche se terminant par <code>return</code>, les <code>elif</code>
deviennent superflus : la sortie anticipee rend le code plat et lisible. On parle de
<em>clauses de garde</em>. C'est la forme a privilegier.</p></div>

<h3>Conditions imbriquees et aplatissement</h3>
<pre><code class="language-python"># version imbriquee : difficile a relire
def acces(age, abonne, invite):
    if age &gt;= 18:
        if abonne:
            return "OK"
        else:
            if invite:
                return "OK"
            else:
                return "Refuse"
    else:
        return "Refuse"

# version aplatie : meme comportement
def acces(age, abonne, invite):
    if age &lt; 18:
        return "Refuse"
    if abonne or invite:
        return "OK"
    return "Refuse"</code></pre>

<h3>L'expression conditionnelle</h3>
<pre><code class="language-python">valeur_si_vrai if condition else valeur_si_faux</code></pre>
<pre><code class="language-python">signe = 1 if x &gt;= 0 else -1
maxi  = a if a &gt; b else b
parite = "pair" if n % 2 == 0 else "impair"</code></pre>
<p>C'est une <strong>expression</strong> (elle a une valeur), et non une instruction : on peut la
placer dans un calcul, un argument, une comprehension de liste. A reserver aux cas courts ;
au-dela, un vrai <code>if</code> est plus lisible.</p>

<div class="box warn"><span class="box-title">Erreurs frequentes</span>
<ul>
<li><code>:</code> oublie apres la condition &rarr; <code>SyntaxError</code>.</li>
<li><code>else</code> suivi d'une condition : ecrire <code>elif</code>, pas
<code>else if</code>.</li>
<li>Comparer un flottant a une valeur exacte : <code>if x == 0.1:</code> est presque toujours
faux. Ecrire <code>if abs(x - 0.1) &lt; 1e-12:</code>.</li>
<li>Tester <code>if 0 &lt; x &lt; 10</code> est correct en Python, mais
<code>if x == 1 or 2:</code> est un piege : <code>2</code> est toujours vrai, la condition
est donc toujours vraie. Ecrire <code>if x == 1 or x == 2:</code> ou
<code>if x in (1, 2):</code>.</li>
</ul></div>
'''

S3 = r'''
<h3>Etude de cas 1 — position d'un point par rapport a un cercle</h3>
<pre><code class="language-python">from math import sqrt

def position(x, y, r):
    """Position du point (x, y) par rapport au cercle de centre O et rayon r &gt; 0.

    Renvoie 'interieur', 'sur le cercle' ou 'exterieur'.
    """
    d2 = x*x + y*y            # on compare les CARRES : pas de racine, pas d'arrondi
    r2 = r*r
    if d2 &lt; r2:
        return "interieur"
    if d2 == r2:
        return "sur le cercle"
    return "exterieur"

assert position(0, 0, 1) == "interieur"
assert position(3, 4, 5) == "sur le cercle"
assert position(2, 2, 1) == "exterieur"</code></pre>
<div class="box tip"><span class="box-title">Astuce</span>
<p>Comparer \(x^2+y^2\) a \(r^2\) plutot que \(\sqrt{x^2+y^2}\) a \(r\) evite un calcul de racine
carree (couteux) <em>et</em> une source d'erreur d'arrondi. Sur des entiers, le test devient
meme exact. Ce reflexe sert en geometrie algorithmique.</p></div>

<h3>Etude de cas 2 — classification d'un triangle</h3>
<pre><code class="language-python">def triangle(a, b, c):
    """Nature du triangle de cotes a, b, c (reels strictement positifs)."""
    if a &lt;= 0 or b &lt;= 0 or c &lt;= 0:
        return "cotes invalides"
    # inegalite triangulaire : on ordonne pour n'avoir qu'un test
    x, y, z = sorted([a, b, c])          # x &lt;= y &lt;= z
    if x + y &lt;= z:
        return "triangle impossible"
    if x == y == z:
        return "equilateral"
    if abs(x*x + y*y - z*z) &lt; 1e-12:
        return "rectangle"
    if x == y or y == z:
        return "isocele"
    return "quelconque"

assert triangle(3, 4, 5) == "rectangle"
assert triangle(2, 2, 2) == "equilateral"
assert triangle(1, 1, 5) == "triangle impossible"</code></pre>
<p>Deux idees reutilisables : <strong>trier les donnees</strong> pour reduire le nombre de cas
(sans tri, l'inegalite triangulaire demanderait trois tests), et <strong>valider les entrees en
premier</strong> pour que le corps de la fonction travaille sur des donnees saines.</p>

<h3>Etude de cas 3 — annee bissextile</h3>
<div class="box def"><span class="box-title">Regle gregorienne</span>
<p>Une annee est bissextile si elle est divisible par 4, <em>sauf</em> si elle est divisible par
100 sans l'etre par 400. Ainsi 2024 et 2000 sont bissextiles, 1900 ne l'est pas.</p></div>
<pre><code class="language-python">def bissextile(a):
    """Teste si l'annee a est bissextile (calendrier gregorien)."""
    return a % 4 == 0 and (a % 100 != 0 or a % 400 == 0)

for a, attendu in [(2024, True), (2000, True), (1900, False), (2023, False)]:
    assert bissextile(a) == attendu</code></pre>
<p>Noter qu'une fonction booleenne s'ecrit <strong>en renvoyant directement l'expression</strong>,
jamais sous la forme <code>if cond: return True else: return False</code>.</p>

<div class="viz" id="viz-truth">
<div class="viz-title">Table de verite interactive</div>
<p style="margin-top:0;font-size:0.95em">Saisir une expression booleenne en \(P\) et \(Q\)
(operateurs <code>and</code>, <code>or</code>, <code>not</code>, <code>==</code>,
<code>!=</code>) et construire sa table ligne par ligne.</p>
<div class="viz-controls" style="border-top:none;padding-top:0;margin-top:0">
  <input type="text" id="tv-expr" value="not (P and Q)" size="28">
  <button class="primary" id="tv-go">Construire</button>
  <button id="tv-step">Ligne suivante</button>
  <button id="tv-reset">Reinitialiser</button>
</div>
<div id="tv-out" style="margin-top:14px"></div>
<div class="viz-status" id="tv-msg">Cliquer sur « Construire ».</div>
</div>

<script>
(function () {
  var rows = [[true,true],[true,false],[false,true],[false,false]];
  var i = 0, expr = "";
  var out = document.getElementById("tv-out");
  var msg = document.getElementById("tv-msg");

  function evalExpr(P, Q) {
    var js = expr
      .replace(/\bnot\b/g, "!")
      .replace(/\band\b/g, "&&")
      .replace(/\bor\b/g, "||");
    if (!/^[PQ()!&|=<>\s]*$/.test(js)) throw new Error("caractere non autorise");
    return Function("P", "Q", "return (" + js + ");")(P, Q);
  }

  function render() {
    var h = '<table><thead><tr><th>P</th><th>Q</th><th><code>' +
            expr.replace(/</g, "&lt;") + '</code></th></tr></thead><tbody>';
    for (var k = 0; k < i; k++) {
      var P = rows[k][0], Q = rows[k][1], v;
      try { v = evalExpr(P, Q); } catch (e) { v = "?"; }
      h += "<tr><td>" + (P ? "V" : "F") + "</td><td>" + (Q ? "V" : "F") +
           "</td><td><strong>" + (v === true ? "V" : v === false ? "F" : v) +
           "</strong></td></tr>";
    }
    out.innerHTML = h + "</tbody></table>";
  }

  document.getElementById("tv-go").onclick = function () {
    expr = document.getElementById("tv-expr").value.trim();
    i = 0;
    try { evalExpr(true, true); } catch (e) {
      msg.textContent = "Expression invalide : " + e.message; out.innerHTML = ""; return;
    }
    msg.textContent = "Expression acceptee. Cliquer sur « Ligne suivante ».";
    render();
  };
  document.getElementById("tv-step").onclick = function () {
    if (!expr) { msg.textContent = "Construire d'abord l'expression."; return; }
    if (i >= 4) {
      var vals = rows.map(function (r) { return evalExpr(r[0], r[1]); });
      var t = vals.every(Boolean), f = vals.every(function (v) { return !v; });
      msg.textContent = t ? "Table complete : l'expression est une TAUTOLOGIE."
                : f ? "Table complete : l'expression est une ANTILOGIE (toujours fausse)."
                    : "Table complete : l'expression est contingente.";
      return;
    }
    i++; render();
    msg.textContent = "Ligne " + i + " sur 4.";
  };
  document.getElementById("tv-reset").onclick = function () {
    i = 0; expr = ""; out.innerHTML = ""; msg.textContent = "Cliquer sur « Construire ».";
  };
})();
</script>

<div class="keypoints">
<h3>L'essentiel du chapitre</h3>
<ul>
<li><code>==</code> compare des valeurs, <code>is</code> des objets, <code>=</code> affecte.</li>
<li>Dans une cascade <code>if / elif / else</code>, la <strong>premiere</strong> condition vraie
gagne : l'ordre des tests fait partie de l'algorithme.</li>
<li>Une fonction booleenne renvoie directement son expression, sans
<code>if ... return True</code>.</li>
<li><code>and</code> et <code>or</code> sont court-circuitants : on place a gauche la condition
qui protege la droite.</li>
<li>Les lois de De Morgan permettent d'eliminer un <code>not</code> englobant.</li>
<li>Valider les entrees en premier, trier les donnees pour reduire le nombre de cas.</li>
</ul>
</div>
'''

SECTIONS = [
    ("Expressions booleennes et logique", S1),
    ("Instructions conditionnelles", S2),
    ("Etudes de cas et table de verite interactive", S3),
]

EXO_INTRO = r'''
<p>Difficulte croissante. Chercher au brouillon avant d'ouvrir le corrige.</p>
'''

E1 = r'''
<p>Simplifier chacune des conditions suivantes, en supposant <code>a</code>, <code>b</code>
numeriques et <code>t</code> une liste.</p>
<pre><code class="language-python">a) if x == True:
b) if len(t) == 0:
c) if not (a &gt;= 0):
d) if not (a &gt; 0 or b &gt; 0):
e) if (a &gt; b) == True and not False:
f) if cond: return True
   else: return False</code></pre>
'''

C1 = r'''
<pre><code class="language-python">a) if x:                       # une condition est deja booleenne
b) if not t:                   # une liste vide est fausse
c) if a &lt; 0:                   # negation d'une inegalite large
d) if a &lt;= 0 and b &lt;= 0:       # De Morgan
e) if a &gt; b:                   # les comparaisons a True sont toujours superflues
f) return cond                 # on renvoie directement l'expression</code></pre>
<p>Le point (f) est le plus penalise en devoir : ecrire
<code>if cond: return True else: return False</code> revient a ecrire <code>x = x</code>.</p>
'''

E2 = r'''
<p>Ecrire, sans utiliser <code>max</code>, <code>min</code> ni <code>sorted</code>, une fonction
<code>median3(a, b, c)</code> qui renvoie la valeur mediane de trois nombres deux a deux
distincts.</p>
<ol>
<li>Une premiere version par disjonction de cas.</li>
<li>Une version n'utilisant que trois comparaisons au maximum.</li>
<li>Combien de comparaisons sont necessaires dans le pire des cas ? Justifier.</li>
</ol>
'''

C2 = r'''
<pre><code class="language-python">def median3(a, b, c):
    """Mediane de trois nombres deux a deux distincts. Au plus 3 comparaisons."""
    if a &lt; b:
        if b &lt; c:
            return b          # a &lt; b &lt; c
        elif a &lt; c:
            return c          # a &lt; c &lt; b
        else:
            return a          # c &lt; a &lt; b
    else:                     # b &lt; a
        if a &lt; c:
            return a          # b &lt; a &lt; c
        elif b &lt; c:
            return c          # b &lt; c &lt; a
        else:
            return b          # c &lt; b &lt; a

import itertools
for p in itertools.permutations([1, 2, 3]):
    assert median3(*p) == 2</code></pre>

<p><strong>3.</strong> Il y a \(3! = 6\) ordres possibles, et une reponse a fournir parmi 3. Un
algorithme n'utilisant que des comparaisons est un arbre binaire de decision : avec \(k\)
comparaisons il a au plus \(2^k\) feuilles. Il faut distinguer les 6 permutations, donc
\(2^k \ge 6\), soit \(k \ge \lceil \log_2 6\rceil = 3\). L'algorithme ci-dessus atteignant 3
comparaisons dans le pire des cas, il est <strong>optimal</strong>.</p>
<div class="box tip"><span class="box-title">A retenir</span>
<p>Cet argument (arbre de decision, \(\log_2\) du nombre de cas) est exactement celui qui donne
la borne inferieure \(\Omega(n\log n)\) pour les tris par comparaison, au chapitre 12.</p></div>
'''

E3 = r'''
<p>Le prix d'une place de cinema depend de l'age et du jour :</p>
<ul>
<li>moins de 12 ans : 5 DH ;</li>
<li>de 12 a 25 ans : 8 DH, mais 6 DH le mercredi ;</li>
<li>plus de 25 ans : 12 DH, mais 9 DH le mercredi ;</li>
<li>a partir de 65 ans : 7 DH tous les jours.</li>
</ul>
<p>Ecrire <code>tarif(age, jour)</code> ou <code>jour</code> est une chaine. Traiter les ages
negatifs par une valeur d'erreur.</p>
'''

C3 = r'''
<pre><code class="language-python">def tarif(age, jour):
    """Prix d'une place en dirhams. Renvoie None si l'age est invalide."""
    if not isinstance(age, int) or age &lt; 0:
        return None
    mercredi = (jour.lower() == "mercredi")
    if age &gt;= 65:
        return 7                       # le plus restrictif d'abord
    if age &lt; 12:
        return 5
    if age &lt;= 25:
        return 6 if mercredi else 8
    return 9 if mercredi else 12

assert tarif(8,  "lundi")    == 5
assert tarif(20, "mercredi") == 6
assert tarif(40, "mercredi") == 9
assert tarif(70, "mercredi") == 7
assert tarif(-1, "lundi")    is None</code></pre>
<p>Le test <code>age &gt;= 65</code> doit venir <strong>avant</strong> le cas « plus de 25 ans »,
sinon il ne serait jamais atteint. C'est le meme piege que dans l'exemple des mentions.</p>
'''

E4 = r'''
<p>Soit \(P\), \(Q\), \(R\) trois booleens.</p>
<ol>
<li>Montrer par table de verite que
\((P \Rightarrow Q) \equiv (\neg P \vee Q)\).</li>
<li>Ecrire en Python une fonction <code>implique(P, Q)</code>.</li>
<li>Simplifier <code>not (P and (Q or not R))</code>.</li>
<li>L'expression <code>(P and Q) or (not P and not Q)</code> a-t-elle un nom usuel ?</li>
</ol>
'''

C4 = r'''
<p><strong>1.</strong></p>
<table>
<thead><tr><th>\(P\)</th><th>\(Q\)</th><th>\(P \Rightarrow Q\)</th><th>\(\neg P \vee Q\)</th></tr></thead>
<tbody>
<tr><td>V</td><td>V</td><td>V</td><td>V</td></tr>
<tr><td>V</td><td>F</td><td>F</td><td>F</td></tr>
<tr><td>F</td><td>V</td><td>V</td><td>V</td></tr>
<tr><td>F</td><td>F</td><td>V</td><td>V</td></tr>
</tbody></table>
<p>Les deux colonnes coincident : les formules sont equivalentes. On retient qu'une implication
de premisse fausse est vraie (« le faux implique n'importe quoi »).</p>

<pre><code class="language-python">def implique(P, Q):
    """P =&gt; Q."""
    return (not P) or Q

def equivaut(P, Q):
    """P &lt;=&gt; Q."""
    return P == Q</code></pre>

<p><strong>3.</strong> Par De Morgan puis distribution :</p>
<p>\[\neg\bigl(P \wedge (Q \vee \neg R)\bigr)
   \equiv \neg P \vee \neg(Q \vee \neg R)
   \equiv \neg P \vee (\neg Q \wedge R).\]</p>
<pre><code class="language-python">not P or (not Q and R)</code></pre>

<p><strong>4.</strong> C'est l'<strong>equivalence</strong> \(P \Leftrightarrow Q\), qui s'ecrit
plus simplement <code>P == Q</code> en Python. Sa negation <code>P != Q</code> est le
<em>ou exclusif</em>.</p>
'''

E5 = r'''
<p>Les tests de divisibilite « scolaires » se demontrent par arithmetique modulaire.</p>
<ol>
<li>Ecrire <code>divisible_par_3(n)</code> testant si la somme des chiffres de \(n\) (entier
positif) est divisible par 3, sans utiliser <code>n % 3</code>.</li>
<li>Demontrer la validite du critere.</li>
<li>Adapter au critere de divisibilite par 11 (somme alternee des chiffres).</li>
</ol>
'''

C5 = r'''
<pre><code class="language-python">def somme_chiffres(n):
    s = 0
    while n &gt; 0:
        s += n % 10
        n //= 10
    return s

def divisible_par_3(n):
    """Critere de la somme des chiffres. n &gt;= 0."""
    if n == 0:
        return True
    s = somme_chiffres(n)
    while s &gt;= 10:              # on itere jusqu'a obtenir un chiffre
        s = somme_chiffres(s)
    return s in (0, 3, 6, 9)

for n in range(1000):
    assert divisible_par_3(n) == (n % 3 == 0)</code></pre>

<p><strong>2. Demonstration.</strong> Ecrivons \(n = \sum_{i=0}^{p} c_i 10^i\). Comme
\(10 \equiv 1 \pmod 3\), on a \(10^i \equiv 1^i = 1 \pmod 3\) pour tout \(i\), donc
\[ n \equiv \sum_{i=0}^{p} c_i \pmod 3. \]
Ainsi \(3 \mid n\) si et seulement si 3 divise la somme des chiffres. Le meme argument vaut
pour 9, puisque \(10 \equiv 1 \pmod 9\).</p>

<p><strong>3.</strong> Cette fois \(10 \equiv -1 \pmod{11}\), donc
\(10^i \equiv (-1)^i \pmod{11}\) et
\[ n \equiv \sum_{i=0}^{p} (-1)^i c_i \pmod{11}. \]</p>
<pre><code class="language-python">def divisible_par_11(n):
    """Critere de la somme alternee des chiffres."""
    s, signe = 0, 1
    while n &gt; 0:
        s += signe * (n % 10)
        signe = -signe
        n //= 10
    return s % 11 == 0

for n in range(2000):
    assert divisible_par_11(n) == (n % 11 == 0)</code></pre>
'''

E6 = r'''
<p>Deux segments \([a_1, b_1]\) et \([a_2, b_2]\) de \(\mathbb{R}\) (avec \(a_i \le b_i\)).</p>
<ol>
<li>Ecrire <code>se_croisent(a1, b1, a2, b2)</code> testant si leur intersection est non vide,
avec <strong>une seule</strong> expression booleenne.</li>
<li>Ecrire <code>intersection(...)</code> renvoyant le segment intersection, ou
<code>None</code>.</li>
<li>Generaliser au cas de deux rectangles a cotes paralleles aux axes.</li>
</ol>
'''

C6 = r'''
<p><strong>1.</strong> Il est bien plus simple de nier la condition de <em>non</em>-intersection :
les segments sont disjoints si et seulement si l'un est entierement a gauche de l'autre, soit
\(b_1 &lt; a_2\) ou \(b_2 &lt; a_1\). Par negation (De Morgan) :</p>
<pre><code class="language-python">def se_croisent(a1, b1, a2, b2):
    """Les segments [a1,b1] et [a2,b2] ont-ils un point commun ?"""
    return a1 &lt;= b2 and a2 &lt;= b1

assert se_croisent(0, 5, 3, 8)
assert se_croisent(0, 5, 5, 9)      # contact en un point
assert not se_croisent(0, 5, 6, 9)</code></pre>

<pre><code class="language-python">def intersection(a1, b1, a2, b2):
    """Segment intersection, ou None s'il est vide."""
    a, b = max(a1, a2), min(b1, b2)
    return (a, b) if a &lt;= b else None

assert intersection(0, 5, 3, 8) == (3, 5)
assert intersection(0, 2, 7, 9) is None</code></pre>

<p><strong>3.</strong> Deux rectangles s'intersectent si et seulement si leurs projections sur
\(Ox\) <em>et</em> sur \(Oy\) s'intersectent : le probleme se decouple en deux problemes 1D
independants.</p>
<pre><code class="language-python">def rect_croisent(r1, r2):
    """r = (x_min, y_min, x_max, y_max)."""
    x1, y1, X1, Y1 = r1
    x2, y2, X2, Y2 = r2
    return (x1 &lt;= X2 and x2 &lt;= X1) and (y1 &lt;= Y2 and y2 &lt;= Y1)</code></pre>
<div class="box tip"><span class="box-title">Principe general</span>
<p>Quand la condition directe demande une longue disjonction de cas, chercher a exprimer sa
<strong>negation</strong> : elle est souvent bien plus courte. On applique ensuite De Morgan.</p></div>
'''

E7 = r'''
<p>On appelle <em>jour julien</em> le numero d'un jour dans l'annee (1 pour le 1<sup>er</sup>
janvier, 365 ou 366 pour le 31 decembre).</p>
<ol>
<li>Ecrire <code>jours_dans_mois(m, a)</code>.</li>
<li>Ecrire <code>date_valide(j, m, a)</code>.</li>
<li>Ecrire <code>jour_julien(j, m, a)</code> en supposant la date valide.</li>
<li>Verifier que le 31 decembre 2024 porte le numero 366 et le 1<sup>er</sup> mars 1900 le
numero 60.</li>
</ol>
'''

C7 = r'''
<pre><code class="language-python">def bissextile(a):
    return a % 4 == 0 and (a % 100 != 0 or a % 400 == 0)

DUREES = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

def jours_dans_mois(m, a):
    """Nombre de jours du mois m (1..12) de l'annee a."""
    if m == 2 and bissextile(a):
        return 29
    return DUREES[m - 1]

def date_valide(j, m, a):
    """La date j/m/a est-elle une date reelle ?"""
    if not (1 &lt;= m &lt;= 12):
        return False
    return 1 &lt;= j &lt;= jours_dans_mois(m, a)

def jour_julien(j, m, a):
    """Numero du jour dans l'annee. Precondition : date valide."""
    n = j
    for k in range(1, m):
        n += jours_dans_mois(k, a)
    return n

assert jour_julien(31, 12, 2024) == 366
assert jour_julien(31, 12, 2023) == 365
assert jour_julien(1, 3, 1900) == 60      # 1900 n'est PAS bissextile
assert jour_julien(1, 3, 2000) == 61      # 2000 l'est
assert not date_valide(29, 2, 1900)
assert date_valide(29, 2, 2000)</code></pre>
<p>Le test <code>date_valide(29, 2, 1900)</code> est le plus discriminant : il verifie a la fois
la regle des multiples de 100 et le chainage entre les trois fonctions.</p>
'''

E8 = r'''
<p><em>D'apres un sujet de concours.</em> Une <strong>fonction booleenne</strong> a \(n\)
variables est une application \(f : \{0,1\}^n \to \{0,1\}\).</p>
<ol>
<li>Combien existe-t-il de fonctions booleennes a \(n\) variables ? Application a \(n=2\)
et \(n=3\).</li>
<li>On dit que \(\{\text{non}, \text{et}\}\) est un <em>systeme complet</em> de connecteurs si
toute fonction booleenne s'exprime a l'aide de ces seuls connecteurs. Le demontrer.</li>
<li>Montrer que le connecteur unique <code>NAND</code>, defini par
\(P \barwedge Q = \neg(P \wedge Q)\), suffit a lui seul : exprimer \(\neg P\), \(P \wedge Q\)
et \(P \vee Q\) en n'utilisant que <code>NAND</code>.</li>
</ol>
'''

C8 = r'''
<p><strong>1.</strong> Une telle fonction est determinee par la donnee de son image sur chacun
des \(2^n\) elements de \(\{0,1\}^n\), et chaque image vaut 0 ou 1 : il y a donc
\(\boxed{2^{2^n}}\) fonctions. Pour \(n=2\) cela fait \(2^4 = 16\) fonctions (dont
\(\wedge\), \(\vee\), \(\oplus\), \(\Rightarrow\), les deux constantes...), et pour \(n=3\),
\(2^8 = 256\).</p>

<p><strong>2.</strong> Soit \(f\) une fonction booleenne a \(n\) variables. On note
\(A = f^{-1}(\{1\})\) l'ensemble des \(n\)-uplets ou \(f\) vaut 1. Pour
\(a = (a_1,\dots,a_n) \in A\), posons
\[ m_a(x_1,\dots,x_n) = \bigwedge_{i=1}^{n} \ell_i, \qquad
   \ell_i = \begin{cases} x_i & \text{si } a_i = 1\\ \neg x_i & \text{si } a_i = 0.\end{cases} \]
Le <em>monome</em> \(m_a\) vaut 1 exactement en \(x = a\). Donc
\(f = \bigvee_{a \in A} m_a\) : c'est la <strong>forme normale disjonctive</strong>. Elle
n'utilise que \(\neg\), \(\wedge\) et \(\vee\). Or par De Morgan
\(P \vee Q = \neg(\neg P \wedge \neg Q)\) : on elimine \(\vee\). Le systeme
\(\{\neg, \wedge\}\) est donc complet. (Si \(A = \emptyset\), \(f\) est la constante 0, egale a
\(x_1 \wedge \neg x_1\).)</p>

<p><strong>3.</strong></p>
<ul>
<li>\(\neg P = P \barwedge P\), car \(\neg(P \wedge P) = \neg P\) ;</li>
<li>\(P \wedge Q = \neg(P \barwedge Q) = (P \barwedge Q)\barwedge(P \barwedge Q)\) ;</li>
<li>\(P \vee Q = \neg(\neg P \wedge \neg Q) = (P \barwedge P)\barwedge(Q \barwedge Q)\).</li>
</ul>
<p>Comme \(\{\neg, \wedge\}\) est complet et que ces deux connecteurs s'expriment par
<code>NAND</code>, le connecteur <code>NAND</code> est a lui seul complet.</p>
<pre><code class="language-python">def nand(P, Q):
    return not (P and Q)

def non(P):        return nand(P, P)
def et(P, Q):      return nand(nand(P, Q), nand(P, Q))
def ou(P, Q):      return nand(nand(P, P), nand(Q, Q))

for P in (False, True):
    assert non(P) == (not P)
    for Q in (False, True):
        assert et(P, Q) == (P and Q)
        assert ou(P, Q) == (P or Q)
print("systeme complet verifie")</code></pre>
<div class="box tip"><span class="box-title">Portee</span>
<p>C'est la raison pour laquelle les circuits integres sont fabriques a partir d'un seul type de
porte logique (NAND ou NOR) : une seule brique suffit a realiser n'importe quelle fonction
combinatoire, ce qui simplifie enormement la fabrication.</p></div>
'''

EXOS = [
    {"titre": "Simplifier des conditions", "diff": 1, "enonce": E1, "corrige": C1},
    {"titre": "Mediane de trois nombres et borne optimale", "diff": 2, "enonce": E2, "corrige": C2},
    {"titre": "Grille tarifaire", "diff": 1, "enonce": E3, "corrige": C3},
    {"titre": "Implication, equivalence et De Morgan", "diff": 2, "enonce": E4, "corrige": C4},
    {"titre": "Criteres de divisibilite et preuve", "diff": 3, "enonce": E5, "corrige": C5},
    {"titre": "Intersection de segments et de rectangles", "diff": 3, "enonce": E6, "corrige": C6},
    {"titre": "Calendrier gregorien", "diff": 2, "enonce": E7, "corrige": C7},
    {"titre": "Fonctions booleennes et systemes complets", "diff": 4, "enonce": E8, "corrige": C8},
]
