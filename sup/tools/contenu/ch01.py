# -*- coding: utf-8 -*-
"""Chapitre 1 — Notions de base."""

KEEP = "@@KEEP@@"

S1 = r'''
<p>Un <strong>programme</strong> est une suite finie d'instructions non ambigues, ecrite dans
un langage formel, et destinee a etre executee par une machine. La difference avec une recette
de cuisine est essentielle : la machine n'interprete rien, ne devine rien et ne corrige aucune
imprecision. Tout ce qui n'est pas dit explicitement n'existe pas.</p>

<div class="box def"><span class="box-title">Definition — Algorithme et programme</span>
<p>Un <strong>algorithme</strong> est une methode de resolution : une suite finie d'operations
elementaires qui, a partir de donnees d'entree, produit un resultat en un nombre fini d'etapes.
Un <strong>programme</strong> est la traduction d'un algorithme dans un langage de programmation
donne. Un meme algorithme admet donc une infinite de programmes.</p></div>

<h3>Interprete, compilateur, et le cas de Python</h3>
<p>Le processeur n'execute que du <em>langage machine</em> (des suites d'octets). Pour passer du
texte source a ce langage, deux strategies existent :</p>
<table>
<thead><tr><th></th><th>Compilation</th><th>Interpretation</th></tr></thead>
<tbody>
<tr><td>Principe</td><td>tout le source est traduit une fois, en un executable</td>
    <td>chaque instruction est lue puis executee a la volee</td></tr>
<tr><td>Vitesse d'execution</td><td>elevee</td><td>plus faible (facteur 10 a 100)</td></tr>
<tr><td>Detection des erreurs</td><td>a la compilation, avant toute execution</td>
    <td>a l'execution, seulement si la ligne est atteinte</td></tr>
<tr><td>Exemples</td><td>C, C++, Fortran, Rust</td><td>Python, Ruby, JavaScript</td></tr>
</tbody></table>
<p>Python est un langage <strong>interprete</strong> : le fichier <code>.py</code> est lu ligne
apres ligne par l'interpreteur (CPython, en pratique). Consequence pratique et importante en
CPGE : <em>une erreur de syntaxe dans une fonction jamais appelee ne sera signalee qu'a la
lecture du fichier, mais une erreur de type ne le sera qu'au moment ou la ligne fautive
s'execute</em>.</p>

<pre><code class="language-python">def f(x):
    return x + "a"      # incoherent, mais Python ne dit rien...

print("le programme demarre")
f(3)                     # ... jusqu'ici : TypeError</code></pre>

<h3>Les deux modes de travail</h3>
<ul>
<li><strong>Mode interactif</strong> (la console, invite <code>&gt;&gt;&gt;</code>) : on tape une
expression, elle est evaluee et sa valeur est affichee immediatement. Ideal pour explorer,
tester une fonction, verifier un type.</li>
<li><strong>Mode script</strong> : on ecrit un fichier <code>.py</code> execute d'un bloc. Rien
ne s'affiche sauf si on le demande par <code>print</code>. C'est le mode des devoirs et des
concours.</li>
</ul>

<div class="box warn"><span class="box-title">Piege classique</span>
<p>En mode interactif, <code>2 + 3</code> affiche <code>5</code>. Dans un script, la meme ligne
n'affiche <strong>rien</strong> : la valeur est calculee puis jetee. Il faut ecrire
<code>print(2 + 3)</code>. De meme, une fonction qui se termine par <code>print(r)</code> au
lieu de <code>return r</code> ne renvoie rien (elle renvoie <code>None</code>) et devient
inutilisable dans un calcul.</p></div>

<h3>Anatomie d'un premier programme</h3>
<pre><code class="language-python"># perimetre.py — calcule le perimetre et l'aire d'un rectangle
longueur = 6.0          # instruction d'affectation
largeur  = 4.0
perimetre = 2 * (longueur + largeur)
aire      = longueur * largeur
print("Perimetre :", perimetre)
print("Aire      :", aire)</code></pre>
<pre><code>Perimetre : 20.0
Aire      : 24.0</code></pre>
<p>Quatre elements y figurent deja : des <strong>commentaires</strong> (apres <code>#</code>),
des <strong>variables</strong>, des <strong>expressions</strong> arithmetiques et des
<strong>appels de fonction</strong>. Le reste du chapitre precise chacun d'eux.</p>
'''

S2 = r'''
<div class="box def"><span class="box-title">Definition — Variable</span>
<p>En Python, une <strong>variable</strong> est un <em>nom</em> qui refere a un objet en memoire.
Elle n'est ni une case memoire de taille fixe, ni un type declare : c'est une etiquette que l'on
colle sur une valeur, et que l'on peut recoller ailleurs a tout moment.</p></div>

<h3>L'affectation</h3>
<p>L'instruction <code>nom = expression</code> se lit de droite a gauche :</p>
<ol>
<li>l'<strong>expression</strong> de droite est evaluee, ce qui produit un objet ;</li>
<li>le <strong>nom</strong> de gauche est attache a cet objet.</li>
</ol>
<p>Le symbole <code>=</code> n'est donc <em>pas</em> l'egalite mathematique. L'instruction
<code>n = n + 1</code>, absurde en mathematiques, est parfaitement licite : elle signifie
« calculer <code>n+1</code>, puis faire pointer <code>n</code> sur ce resultat ».</p>

<pre><code class="language-python">n = 5
n = n + 1        # n vaut maintenant 6
x, y = 3, 7      # affectation multiple : x vaut 3, y vaut 7
x, y = y, x      # echange, sans variable temporaire : x=7, y=3</code></pre>

<div class="box tip"><span class="box-title">A retenir — l'echange en une ligne</span>
<p><code>x, y = y, x</code> fonctionne parce que le membre de droite est <strong>entierement
evalue</strong> (Python construit le tuple <code>(y, x)</code>) <em>avant</em> toute affectation.
C'est une ecriture idiomatique attendue dans les algorithmes de tri.</p></div>

<h3>Regles de nommage</h3>
<ul>
<li>lettres, chiffres et <code>_</code> ; jamais de chiffre en premiere position ;</li>
<li>sensible a la casse : <code>Vitesse</code> et <code>vitesse</code> sont deux variables ;</li>
<li>les 35 mots-cles du langage sont interdits (<code>if</code>, <code>for</code>,
<code>lambda</code>, <code>class</code>...) ;</li>
<li>convention : <code>minuscules_avec_underscores</code> pour les variables et fonctions,
<code>MAJUSCULES</code> pour les constantes.</li>
</ul>
<div class="box warn"><span class="box-title">Piege</span>
<p>Nommer une variable <code>list</code>, <code>sum</code>, <code>max</code> ou <code>str</code>
est autorise mais <strong>masque la fonction native</strong> pour toute la suite du programme.
Apres <code>max = 12</code>, l'appel <code>max(a, b)</code> declenche
<code>TypeError: 'int' object is not callable</code>.</p></div>

<h3>Les types de base</h3>
<table>
<thead><tr><th>Type</th><th>Nom Python</th><th>Exemples</th><th>Remarque</th></tr></thead>
<tbody>
<tr><td>Entier</td><td><code>int</code></td><td><code>0</code>, <code>-17</code>,
    <code>2**100</code></td><td>precision <strong>illimitee</strong> en Python</td></tr>
<tr><td>Flottant</td><td><code>float</code></td><td><code>3.14</code>, <code>1e-9</code>,
    <code>-0.5</code></td><td>norme IEEE 754 sur 64 bits, environ 16 chiffres significatifs</td></tr>
<tr><td>Booleen</td><td><code>bool</code></td><td><code>True</code>, <code>False</code></td>
    <td>sous-type de <code>int</code> : <code>True + True</code> vaut <code>2</code></td></tr>
<tr><td>Chaine</td><td><code>str</code></td><td><code>"MPSI"</code>, <code>''</code></td>
    <td>sequence <strong>immuable</strong> de caracteres</td></tr>
<tr><td>Rien</td><td><code>NoneType</code></td><td><code>None</code></td>
    <td>valeur renvoyee par une fonction sans <code>return</code></td></tr>
</tbody></table>

<p>La fonction <code>type</code> renseigne sur le type d'un objet ; c'est le premier reflexe de
debogage.</p>
<pre><code class="language-python">type(7)        # &lt;class 'int'&gt;
type(7.0)      # &lt;class 'float'&gt;
type(7 / 1)    # &lt;class 'float'&gt;  : / produit TOUJOURS un flottant
type(7 // 1)   # &lt;class 'int'&gt;</code></pre>

<div class="box example"><span class="box-title">Entiers exacts, flottants approches</span>
<pre><code class="language-python">2**200          # 1606938044258990275541962092341162602522202993782792835301376 (exact)
0.1 + 0.2       # 0.30000000000000004 (approche)
0.1 + 0.2 == 0.3    # False !</code></pre>
<p>Un entier Python n'est jamais tronque : il grandit tant que la memoire le permet. Un flottant,
lui, est un rationnel dyadique approchant le reel voulu. On ne teste donc <strong>jamais</strong>
l'egalite de deux flottants : on ecrit <code>abs(a - b) &lt; 1e-12</code>.</p></div>

<div class="viz" id="viz-var">
<div class="viz-title">Variables et objets : ce que fait vraiment l'affectation</div>
<div class="viz-controls" style="border-top:none;padding-top:0;margin-top:0">
  <select id="vr-p" style="font-family:var(--font-mono);font-size:.88rem;padding:6px 10px;border:1px solid var(--color-rule);border-radius:6px">
    <option value="base">a = 5 ; b = a ; a = a + 1</option>
    <option value="ech">x = 3 ; y = 7 ; x, y = y, x</option>
    <option value="liste">t = [1,2] ; u = t ; u.append(3)</option>
    <option value="copie">t = [1,2] ; u = t[:] ; u.append(3)</option>
  </select>
  <button class="primary" id="vr-init">Initialiser</button>
  <button id="vr-step">Instruction suivante</button>
  <span class="viz-step-counter" id="vr-c"></span>
</div>
<div class="viz-stage" id="vr-stage" style="min-height:170px;align-items:flex-start;gap:34px"></div>
<div class="viz-status" id="vr-msg">Choisir un programme puis derouler instruction par instruction.</div>
</div>

<script>
(function () {
  var stage = document.getElementById("vr-stage");
  var msg = document.getElementById("vr-msg");
  var cnt = document.getElementById("vr-c");
  var prog = null, k = 0;

  // chaque etape : {code, noms:{nom:idObjet}, objets:{id:{val,type}}, msg}
  var P = {
    base: {
      titre: "a = 5 ; b = a ; a = a + 1",
      etapes: [
        {code: "(avant execution)", noms: {}, objets: {},
         msg: "Aucune variable n'existe encore."},
        {code: "a = 5", noms: {a: "o1"}, objets: {o1: {v: "5", t: "int"}},
         msg: "L'objet entier 5 est cree, et le nom a lui est attache."},
        {code: "b = a", noms: {a: "o1", b: "o1"}, objets: {o1: {v: "5", t: "int"}},
         msg: "AUCUN nouvel objet : b devient une seconde etiquette sur le MEME objet 5."},
        {code: "a = a + 1", noms: {a: "o2", b: "o1"},
         objets: {o1: {v: "5", t: "int"}, o2: {v: "6", t: "int"}},
         msg: "a + 1 cree un NOUVEL objet 6, sur lequel a est recolle. b reste sur le 5 : b vaut toujours 5."}
      ]
    },
    ech: {
      titre: "x = 3 ; y = 7 ; x, y = y, x",
      etapes: [
        {code: "(avant execution)", noms: {}, objets: {}, msg: "Etat initial."},
        {code: "x = 3", noms: {x: "o1"}, objets: {o1: {v: "3", t: "int"}}, msg: "x pointe sur 3."},
        {code: "y = 7", noms: {x: "o1", y: "o2"},
         objets: {o1: {v: "3", t: "int"}, o2: {v: "7", t: "int"}}, msg: "y pointe sur 7."},
        {code: "x, y = y, x   (evaluation)", noms: {x: "o1", y: "o2"},
         objets: {o1: {v: "3", t: "int"}, o2: {v: "7", t: "int"}, o3: {v: "(7, 3)", t: "tuple"}},
         msg: "Le membre de DROITE est evalue en entier : Python construit le tuple (7, 3)."},
        {code: "x, y = y, x   (affectation)", noms: {x: "o2", y: "o1"},
         objets: {o1: {v: "3", t: "int"}, o2: {v: "7", t: "int"}},
         msg: "Puis le tuple est deballe : x recoit 7, y recoit 3. Aucune variable temporaire n'a ete necessaire."}
      ]
    },
    liste: {
      titre: "t = [1,2] ; u = t ; u.append(3)",
      etapes: [
        {code: "(avant execution)", noms: {}, objets: {}, msg: "Etat initial."},
        {code: "t = [1, 2]", noms: {t: "o1"}, objets: {o1: {v: "[1, 2]", t: "list"}},
         msg: "Une liste est creee ; t lui est attache."},
        {code: "u = t", noms: {t: "o1", u: "o1"}, objets: {o1: {v: "[1, 2]", t: "list"}},
         msg: "u est un ALIAS : les deux noms designent la meme liste. Ce n'est PAS une copie."},
        {code: "u.append(3)", noms: {t: "o1", u: "o1"}, objets: {o1: {v: "[1, 2, 3]", t: "list"}},
         msg: "append MODIFIE l'objet lui-meme. Comme t et u pointent dessus, t vaut aussi [1,2,3] !"}
      ]
    },
    copie: {
      titre: "t = [1,2] ; u = t[:] ; u.append(3)",
      etapes: [
        {code: "(avant execution)", noms: {}, objets: {}, msg: "Etat initial."},
        {code: "t = [1, 2]", noms: {t: "o1"}, objets: {o1: {v: "[1, 2]", t: "list"}},
         msg: "Une liste est creee."},
        {code: "u = t[:]", noms: {t: "o1", u: "o2"},
         objets: {o1: {v: "[1, 2]", t: "list"}, o2: {v: "[1, 2]", t: "list"}},
         msg: "La tranche construit une NOUVELLE liste, de meme contenu mais distincte."},
        {code: "u.append(3)", noms: {t: "o1", u: "o2"},
         objets: {o1: {v: "[1, 2]", t: "list"}, o2: {v: "[1, 2, 3]", t: "list"}},
         msg: "Seule la liste de u est modifiee : t est protegee. C'est la difference entre alias et copie."}
      ]
    }
  };

  function render() {
    var e = prog.etapes[k];
    var ids = Object.keys(e.objets);
    var h = '<div style="text-align:center;min-width:170px">' +
            '<div style="font-size:.72rem;color:var(--color-muted);letter-spacing:.07em;' +
            'margin-bottom:8px">NOMS (variables)</div>';
    var noms = Object.keys(e.noms);
    if (!noms.length) {
      h += '<div style="color:var(--color-muted);font-size:.82rem">(aucun)</div>';
    }
    noms.forEach(function (n) {
      h += '<div style="display:flex;align-items:center;gap:6px;justify-content:center;' +
           'margin-bottom:6px"><div class="cell bound" style="min-width:34px">' + n +
           '</div><span style="color:var(--primary);font-size:1.1rem">&rarr;</span>' +
           '<span style="font-family:var(--font-mono);font-size:.75rem;color:var(--color-muted)">' +
           e.noms[n] + "</span></div>";
    });
    h += "</div>";

    h += '<div style="text-align:center;min-width:210px">' +
         '<div style="font-size:.72rem;color:var(--color-muted);letter-spacing:.07em;' +
         'margin-bottom:8px">OBJETS (en memoire)</div>';
    if (!ids.length) {
      h += '<div style="color:var(--color-muted);font-size:.82rem">(aucun)</div>';
    }
    ids.forEach(function (id) {
      var o = e.objets[id];
      var refs = noms.filter(function (n) { return e.noms[n] === id; });
      var cls = refs.length ? "cell found" : "cell excluded";
      h += '<div style="display:flex;align-items:center;gap:8px;justify-content:center;' +
           'margin-bottom:6px">' +
           '<span style="font-family:var(--font-mono);font-size:.72rem;color:var(--color-muted);' +
           'min-width:22px">' + id + "</span>" +
           '<div class="' + cls + '" style="min-width:96px;padding:0 10px">' + o.v + "</div>" +
           '<span style="font-size:.72rem;color:var(--color-muted)">' + o.t +
           (refs.length ? "" : " (inaccessible)") + "</span></div>";
    });
    h += "</div>";
    stage.innerHTML = h;

    msg.textContent = e.code + "  —  " + e.msg;
    cnt.textContent = "etape " + k + " / " + (prog.etapes.length - 1);
  }

  function init() {
    prog = P[document.getElementById("vr-p").value];
    k = 0; render();
  }
  document.getElementById("vr-init").onclick = init;
  document.getElementById("vr-p").onchange = init;
  document.getElementById("vr-step").onclick = function () {
    if (k < prog.etapes.length - 1) k++;
    render();
  };
  init();
})();
</script>

<h3>Conversions explicites</h3>
<pre><code class="language-python">int("42")       # 42        (chaine -&gt; entier)
int(3.99)       # 3         (troncature vers 0, PAS un arrondi)
int(-3.99)      # -3
round(3.99)     # 4         (arrondi, renvoie un int)
float(7)        # 7.0
str(3.5)        # '3.5'
bool(0), bool(""), bool([])     # (False, False, False)
bool(-2), bool("0")             # (True, True)</code></pre>
<p>Retenir la derniere ligne : est « faux » ce qui est nul ou vide ; <strong>tout le reste est
vrai</strong>, y compris la chaine <code>"0"</code> et le flottant <code>-0.5</code>.</p>
'''

S3 = r'''
<h3>Operateurs numeriques</h3>
<table>
<thead><tr><th>Operateur</th><th>Operation</th><th>Exemple</th><th>Type du resultat</th></tr></thead>
<tbody>
<tr><td><code>+ - *</code></td><td>somme, difference, produit</td><td><code>3 * 4</code> &rarr; 12</td>
    <td><code>int</code> si les deux operandes le sont</td></tr>
<tr><td><code>/</code></td><td>division « vraie »</td><td><code>7 / 2</code> &rarr; 3.5</td>
    <td>toujours <code>float</code></td></tr>
<tr><td><code>//</code></td><td>quotient euclidien</td><td><code>7 // 2</code> &rarr; 3</td>
    <td><code>int</code></td></tr>
<tr><td><code>%</code></td><td>reste euclidien</td><td><code>7 % 2</code> &rarr; 1</td>
    <td><code>int</code></td></tr>
<tr><td><code>**</code></td><td>puissance</td><td><code>2 ** 10</code> &rarr; 1024</td>
    <td><code>int</code> ou <code>float</code></td></tr>
</tbody></table>

<div class="box prop"><span class="box-title">Propriete — division euclidienne en Python</span>
<p>Pour tout <code>a</code> entier et <code>b</code> entier non nul, Python garantit
\[ a = b \times (a \mathbin{/\!/} b) + (a \bmod b), \qquad
   0 \le |a \bmod b| < |b|, \]
avec la convention que <strong>le reste a le signe du diviseur</strong>. Le quotient est arrondi
vers \(-\infty\), et non vers zero.</p></div>

<pre><code class="language-python">-7 // 2      # -4   (et non -3 : arrondi vers moins l'infini)
-7 % 2       #  1   (le reste a le signe de 2, donc positif)
 7 % -2      # -1</code></pre>

<div class="box tip"><span class="box-title">Consequence utile</span>
<p>Comme <code>n % 2</code> vaut toujours 0 ou 1 meme pour <code>n</code> negatif, le test de
parite <code>n % 2 == 0</code> est correct sur tout \(\mathbb{Z}\) — ce qui serait faux en C.
De meme <code>k % n</code> donne toujours un representant dans \(\{0, \dots, n-1\}\), ce qui
rend l'arithmetique modulaire agreable.</p></div>

<h3>Priorites des operateurs</h3>
<p>De la plus forte a la plus faible :</p>
<ol>
<li><code>**</code> (associatif <strong>a droite</strong>)</li>
<li><code>+x</code>, <code>-x</code> unaires</li>
<li><code>*</code>, <code>/</code>, <code>//</code>, <code>%</code></li>
<li><code>+</code>, <code>-</code> binaires</li>
<li>comparaisons <code>&lt; &lt;= &gt; &gt;= == !=</code></li>
<li><code>not</code>, puis <code>and</code>, puis <code>or</code></li>
</ol>
<pre><code class="language-python">2 ** 3 ** 2     # 512  = 2**(3**2), et non (2**3)**2 = 64
-2 ** 2         # -4   = -(2**2)
(-2) ** 2       # 4
10 - 3 - 2      # 5    (les - sont associatifs a gauche)</code></pre>

<h3>Affectations augmentees</h3>
<pre><code class="language-python">s = 0
s += 5      # equivaut a s = s + 5
s *= 2      # s = s * 2
s //= 3     # s = s // 3
s **= 2     # s = s ** 2</code></pre>
<p>Elles evitent de repeter le nom de la variable, ce qui reduit les fautes de frappe dans les
accumulateurs, tres frequents en algorithmique (<code>somme += t[i]</code>).</p>

<h3>Comparaisons chainees et operateurs logiques</h3>
<pre><code class="language-python">a = 5
0 &lt;= a &lt; 10          # True : notation mathematique valide en Python
0 &lt;= a and a &lt; 10    # equivalent, plus verbeux</code></pre>
<div class="box prop"><span class="box-title">Evaluation paresseuse</span>
<p><code>and</code> et <code>or</code> sont <strong>court-circuitants</strong> : dans
<code>A and B</code>, si <code>A</code> est faux, <code>B</code> n'est jamais evalue. Cela permet
d'ecrire des gardes sures :</p>
<pre><code class="language-python">if n != 0 and 100 / n &gt; 5:   # jamais de division par zero
    ...</code></pre>
<p>L'ordre des conditions n'est donc <strong>pas</strong> commutatif en pratique : inverser les
deux tests ci-dessus provoquerait une <code>ZeroDivisionError</code>.</p></div>
'''

S4 = r'''
<h3>Sortie : <code>print</code></h3>
<pre><code class="language-python">print("a =", 3, "b =", 4)          # a = 3 b = 4
print("a", "b", sep="-")           # a-b
print("sans retour a la ligne", end="")
print(1, 2, 3, sep="\n")           # un entier par ligne</code></pre>
<p>Par defaut <code>print</code> insere une espace entre ses arguments (<code>sep=" "</code>) et
termine par un retour a la ligne (<code>end="\n"</code>).</p>

<h3>Entree : <code>input</code></h3>
<div class="box warn"><span class="box-title">Point crucial</span>
<p><code>input()</code> renvoie <strong>toujours une chaine de caracteres</strong>, meme si
l'utilisateur tape des chiffres. Il faut convertir explicitement.</p></div>
<pre><code class="language-python">n = input("Entrez un entier : ")     # n est une CHAINE
n = int(n)                           # maintenant c'est un entier
# ou, en une ligne :
x = float(input("Entrez un reel : "))</code></pre>
<pre><code class="language-python">n = input("n ? ")     # l'utilisateur tape 3
n * 2                 # '33'  et non 6 : concatenation de chaines !</code></pre>

<h3>Formatage : les f-strings</h3>
<p>Depuis Python 3.6, on prefixe la chaine par <code>f</code> et l'on place les expressions
entre accolades. C'est la methode a privilegier.</p>
<pre><code class="language-python">nom, note = "Amine", 17.5
print(f"{nom} a obtenu {note}/20")
print(f"Moyenne : {note/2:.2f}")        # 2 decimales   -> 8.75
print(f"{3.14159:8.3f}|")               # largeur 8     ->    3.142|
print(f"{42:05d}")                      # zeros a gauche-> 00042
print(f"{0.0000123:.3e}")               # notation sci. -> 1.230e-05
print(f"{255:b} {255:o} {255:x}")       # bases 2, 8, 16-> 11111111 377 ff
print(f"{'MPSI':&gt;10}|")                 # aligne a droite</code></pre>

<table>
<thead><tr><th>Mini-langage</th><th>Effet</th></tr></thead>
<tbody>
<tr><td><code>:.nf</code></td><td>flottant, <code>n</code> chiffres apres la virgule</td></tr>
<tr><td><code>:.ne</code></td><td>notation scientifique</td></tr>
<tr><td><code>:d</code></td><td>entier decimal</td></tr>
<tr><td><code>:&lt;</code> <code>:^</code> <code>:&gt;</code></td>
    <td>aligne a gauche / centre / a droite</td></tr>
<tr><td><code>:,</code></td><td>separateur de milliers</td></tr>
<tr><td><code>{{</code> <code>}}</code></td><td>accolade litterale</td></tr>
</tbody></table>

<div class="box example"><span class="box-title">Application — une table de valeurs propre</span>
<pre><code class="language-python">for k in range(1, 6):
    print(f"{k:&gt;3} | {k**2:&gt;5} | {1/k:&gt;8.4f}")</code></pre>
<pre><code>  1 |     1 |   1.0000
  2 |     4 |   0.5000
  3 |     9 |   0.3333
  4 |    16 |   0.2500
  5 |    25 |   0.2000</code></pre></div>

<h3>Commentaires et docstrings</h3>
<pre><code class="language-python">def moyenne(t):
    """Renvoie la moyenne arithmetique de la liste non vide t.

    Precondition : t est une liste non vide de nombres.
    """
    return sum(t) / len(t)      # somme / effectif

help(moyenne)      # affiche la docstring</code></pre>
<p>Un commentaire (<code>#</code>) explique le <em>pourquoi</em>, jamais le <em>quoi</em> : la
ligne <code>i = i + 1  # on ajoute 1 a i</code> est inutile. Une <strong>docstring</strong>
(chaine placee en premiere instruction d'une fonction) documente le contrat de la fonction :
c'est la forme attendue dans les copies de concours pour enoncer la specification.</p>
'''

S5 = r'''
<p>Python n'utilise ni accolades ni <code>begin/end</code> : c'est l'<strong>indentation</strong>
qui delimite les blocs. Elle fait partie de la syntaxe.</p>

<div class="box def"><span class="box-title">Regle</span>
<p>Une ligne se terminant par <code>:</code> ouvre un bloc. Toutes les instructions de ce bloc
sont indentees du meme nombre d'espaces (convention : <strong>4 espaces</strong>). Le bloc se
termine des que l'indentation revient au niveau precedent.</p></div>

<pre><code class="language-python">temperature = 38.5

if temperature &gt; 37.5:
    print("Fievre")           # bloc du if
    print("Consulter")        # meme bloc
print("Fin")                  # hors du if : toujours execute</code></pre>

<div class="box warn"><span class="box-title">Erreurs les plus frequentes</span>
<ul>
<li><code>IndentationError: expected an indented block</code> : un <code>:</code> n'est pas suivi
d'un bloc indente.</li>
<li><code>TabError</code> : melange de tabulations et d'espaces. Ne jamais melanger ; configurer
l'editeur pour convertir la tabulation en 4 espaces.</li>
<li>Une instruction sortie du bloc par erreur : le programme s'execute sans message d'erreur mais
donne un resultat faux. C'est le plus dangereux.</li>
</ul></div>

<div class="box example"><span class="box-title">Une indentation change tout</span>
<pre><code class="language-python">s = 0
for k in range(1, 5):
    s += k
    print(s)      # affiche 1, 3, 6, 10 : DANS la boucle</code></pre>
<pre><code class="language-python">s = 0
for k in range(1, 5):
    s += k
print(s)          # affiche 10 : APRES la boucle</code></pre>
<p>Meme code a un espace pres, comportement radicalement different. Relire l'indentation est le
premier reflexe quand un resultat est inattendu.</p></div>

<h3>Instructions simples, instructions composees</h3>
<ul>
<li><strong>simple</strong> : tient sur une ligne (affectation, appel, <code>return</code>,
<code>pass</code>) ;</li>
<li><strong>composee</strong> : en-tete terminee par <code>:</code> puis un bloc
(<code>if</code>, <code>for</code>, <code>while</code>, <code>def</code>).</li>
</ul>
<p>Le mot-cle <code>pass</code> est l'instruction qui ne fait rien ; il sert a construire un bloc
syntaxiquement valide mais vide, le temps d'ecrire le reste.</p>

<h3>Lignes longues</h3>
<pre><code class="language-python"># continuation implicite (recommandee) : a l'interieur de ( ) [ ] { }
total = (prix_unitaire * quantite
         + frais_de_port
         - remise)

# continuation explicite : anti-slash en fin de ligne (a eviter)
total = prix_unitaire * quantite \
        + frais_de_port</code></pre>
'''

S6 = r'''
<p>Voici la structure type d'un programme complet, telle qu'attendue dans un devoir : une
specification claire, des fonctions courtes, un jeu de tests.</p>

<h3>Etude de cas — resolution d'une equation du second degre</h3>
<pre><code class="language-python">from math import sqrt

def discriminant(a, b, c):
    """Renvoie le discriminant de a x^2 + b x + c.
    Precondition : a, b, c sont des nombres."""
    return b*b - 4*a*c

def racines(a, b, c):
    """Renvoie le tuple des racines reelles de a x^2 + b x + c (a != 0).

    Renvoie () si aucune racine reelle, (r,) si racine double,
    (r1, r2) avec r1 &lt; r2 sinon.
    """
    d = discriminant(a, b, c)
    if d &lt; 0:
        return ()
    if d == 0:
        return (-b / (2*a),)
    r = sqrt(d)
    return ((-b - r) / (2*a), (-b + r) / (2*a))

# --- jeu de tests -------------------------------------------------
assert racines(1, -3, 2) == (1.0, 2.0)
assert racines(1, 2, 1) == (-1.0,)
assert racines(1, 0, 1) == ()
print("tests ok")</code></pre>

<div class="box method"><span class="box-title">Methode — ecrire un programme qui marche</span>
<ol>
<li><strong>Specifier</strong> : que recoit la fonction, que renvoie-t-elle, sous quelles
preconditions ? On l'ecrit en docstring <em>avant</em> de coder.</li>
<li><strong>Decouper</strong> : une fonction = une idee. Ici, le discriminant est isole car il a
un sens propre et se teste separement.</li>
<li><strong>Traiter les cas limites d'abord</strong> (<code>d &lt; 0</code>, <code>d == 0</code>)
puis le cas general : le code devient lineaire, sans <code>else</code> imbriques.</li>
<li><strong>Tester</strong> avec <code>assert</code>, y compris les cas degeneres. Un
<code>assert</code> qui echoue leve <code>AssertionError</code> et localise la faute.</li>
</ol></div>

<h3>Lire un message d'erreur</h3>
<table>
<thead><tr><th>Exception</th><th>Cause typique</th></tr></thead>
<tbody>
<tr><td><code>SyntaxError</code></td><td>parenthese non fermee, <code>:</code> oublie,
    <code>=</code> au lieu de <code>==</code></td></tr>
<tr><td><code>NameError</code></td><td>variable utilisee avant d'etre affectee, ou faute de
    frappe dans un nom</td></tr>
<tr><td><code>TypeError</code></td><td>operation entre types incompatibles
    (<code>"3" + 4</code>), mauvais nombre d'arguments</td></tr>
<tr><td><code>ValueError</code></td><td>bon type, valeur impossible : <code>int("abc")</code>,
    <code>sqrt(-1)</code></td></tr>
<tr><td><code>ZeroDivisionError</code></td><td>division ou modulo par zero</td></tr>
<tr><td><code>IndexError</code></td><td>indice hors des bornes d'une sequence</td></tr>
<tr><td><code>IndentationError</code></td><td>bloc mal aligne</td></tr>
</tbody></table>
<p>Le message se lit <strong>de bas en haut</strong> : la derniere ligne donne le type et la
raison, l'avant-derniere la ligne fautive.</p>

<div class="keypoints">
<h3>L'essentiel du chapitre</h3>
<ul>
<li>Une variable est un nom attache a un objet ; <code>=</code> est une affectation, pas une
egalite. <code>x, y = y, x</code> echange en une ligne.</li>
<li><code>int</code> est exact et non borne ; <code>float</code> est approche : on ne teste
jamais l'egalite de deux flottants.</li>
<li><code>/</code> donne un flottant, <code>//</code> et <code>%</code> donnent des entiers, avec
un reste du signe du diviseur.</li>
<li><code>**</code> est associatif a droite et plus prioritaire que le moins unaire.</li>
<li><code>input</code> renvoie une chaine : convertir systematiquement.</li>
<li>Les f-strings <code>f"{x:.3f}"</code> sont le moyen standard de formater une sortie.</li>
<li>L'indentation <em>est</em> la syntaxe des blocs ; <code>and</code>/<code>or</code> sont
court-circuitants.</li>
</ul>
</div>
'''

SECTIONS = [
    ("Programme, algorithme et interpreteur", S1),
    ("Variables, objets et types de base", S2),
    ("Operateurs, priorites et arithmetique entiere", S3),
    ("Entrees, sorties et formatage", S4),
    ("Instructions, blocs et indentation", S5),
    ("Ecrire, structurer et deboguer un programme", S6),
]

EXO_INTRO = r'''
<p>Les exercices sont classes par difficulte croissante. Pour chacun, chercher au brouillon
<strong>avant</strong> d'ouvrir le corrige : c'est la seule facon de progresser. Les enonces
marques <em>Concours</em> sont d'un niveau CNC / e3a.</p>
'''

EXOS = [
    {
        "titre": "Types et valeurs : predire avant d'executer",
        "diff": 1,
        "enonce": r'''
<p>Donner, <strong>sans machine</strong>, la valeur et le type de chacune des expressions
suivantes, puis verifier.</p>
<pre><code class="language-python">a) 7 / 2          b) 7 // 2         c) -7 // 2        d) -7 % 2
e) 2 ** 3 ** 2    f) -3 ** 2        g) int(-3.7)      h) round(-3.5)
i) True + True    j) bool("False")  k) 10 % -3        l) 5 == 5.0</code></pre>''',
        "corrige": r'''
<table>
<thead><tr><th></th><th>Valeur</th><th>Type</th><th>Justification</th></tr></thead>
<tbody>
<tr><td>a</td><td>3.5</td><td><code>float</code></td><td><code>/</code> renvoie toujours un flottant</td></tr>
<tr><td>b</td><td>3</td><td><code>int</code></td><td>quotient euclidien</td></tr>
<tr><td>c</td><td>-4</td><td><code>int</code></td><td>arrondi vers \(-\infty\) : \(-7 = 2\times(-4)+1\)</td></tr>
<tr><td>d</td><td>1</td><td><code>int</code></td><td>le reste a le signe du diviseur (positif)</td></tr>
<tr><td>e</td><td>512</td><td><code>int</code></td><td><code>**</code> associatif a droite : \(2^{9}\)</td></tr>
<tr><td>f</td><td>-9</td><td><code>int</code></td><td><code>**</code> prioritaire sur le moins unaire</td></tr>
<tr><td>g</td><td>-3</td><td><code>int</code></td><td>troncature vers 0, pas d'arrondi</td></tr>
<tr><td>h</td><td>-4</td><td><code>int</code></td><td>arrondi au pair le plus proche (banker's rounding)</td></tr>
<tr><td>i</td><td>2</td><td><code>int</code></td><td><code>bool</code> est un sous-type de <code>int</code></td></tr>
<tr><td>j</td><td>True</td><td><code>bool</code></td><td>chaine non vide donc vraie</td></tr>
<tr><td>k</td><td>-2</td><td><code>int</code></td><td>\(10 = (-3)\times(-4) + (-2)\), reste du signe de \(-3\)</td></tr>
<tr><td>l</td><td>True</td><td><code>bool</code></td><td>comparaison numerique, les types different mais les valeurs non</td></tr>
</tbody></table>
<div class="box warn"><span class="box-title">A noter sur (h)</span>
<p><code>round</code> applique l'arrondi <em>au pair le plus proche</em> en cas d'egalite :
<code>round(0.5)</code> vaut 0, <code>round(1.5)</code> vaut 2, <code>round(2.5)</code> vaut 2.
C'est la convention IEEE 754, qui evite un biais statistique.</p></div>''',
    },
    {
        "titre": "Extraction de chiffres",
        "diff": 1,
        "enonce": r'''
<p>Soit <code>n</code> un entier a exactement 3 chiffres (100 &le; n &le; 999).</p>
<ol>
<li>Ecrire des expressions donnant le chiffre des unites, des dizaines, des centaines.</li>
<li>En deduire une fonction <code>somme_chiffres3(n)</code>.</li>
<li>Ecrire <code>renverse3(n)</code> qui renvoie l'entier obtenu en lisant <code>n</code>
a l'envers (<code>renverse3(123)</code> vaut 321).</li>
</ol>''',
        "corrige": r'''
<pre><code class="language-python">def somme_chiffres3(n):
    """Somme des chiffres d'un entier a 3 chiffres."""
    u = n % 10
    d = (n // 10) % 10
    c = n // 100
    return u + d + c

def renverse3(n):
    u = n % 10
    d = (n // 10) % 10
    c = n // 100
    return 100*u + 10*d + c

assert somme_chiffres3(123) == 6
assert renverse3(123) == 321
assert renverse3(100) == 1        # 001 = 1</code></pre>
<div class="box tip"><span class="box-title">A retenir</span>
<p><code>n % 10</code> donne le dernier chiffre, <code>n // 10</code> supprime le dernier
chiffre. Ce couple d'operations est la base de tous les algorithmes de manipulation de chiffres
(somme des chiffres, conversion de base, test de palindrome numerique).</p></div>''',
    },
    {
        "titre": "Conversions d'unites et formatage",
        "diff": 1,
        "enonce": r'''
<p>Ecrire un programme qui demande une duree en secondes (entier positif) et l'affiche sous la
forme <code>h:mm:ss</code>, par exemple <code>2:05:09</code> pour 7509 secondes.</p>''',
        "corrige": r'''
<pre><code class="language-python">total = int(input("Duree en secondes : "))

heures   = total // 3600
reste    = total % 3600
minutes  = reste // 60
secondes = reste % 60

print(f"{heures}:{minutes:02d}:{secondes:02d}")</code></pre>
<p>Le format <code>:02d</code> impose deux chiffres en completant par un zero a gauche. On peut
aussi obtenir les deux divisions d'un coup :</p>
<pre><code class="language-python">minutes, secondes = divmod(total, 60)
heures,  minutes  = divmod(minutes, 60)</code></pre>
<p><code>divmod(a, b)</code> renvoie le couple <code>(a // b, a % b)</code>.</p>''',
    },
    {
        "titre": "Le piege des flottants",
        "diff": 2,
        "enonce": r'''
<ol>
<li>Expliquer pourquoi <code>0.1 + 0.2 == 0.3</code> renvoie <code>False</code>.</li>
<li>Ecrire <code>presque_egal(a, b, eps=1e-9)</code> testant l'egalite a <code>eps</code> pres
<em>en valeur relative</em>.</li>
<li>Pourquoi une tolerance relative est-elle preferable a une tolerance absolue ?</li>
<li>Que renvoie votre fonction si <code>a = b = 0.0</code> ? Corriger si necessaire.</li>
</ol>''',
        "corrige": r'''
<p><strong>1.</strong> En base 2, \(0{,}1 = 1/10\) n'a pas d'ecriture finie (10 n'est pas une
puissance de 2), exactement comme \(1/3\) en base 10. Le flottant stocke est donc le plus proche
representable sur 53 bits de mantisse, soit une erreur de l'ordre de \(10^{-17}\). En sommant
deux tels arrondis on obtient <code>0.30000000000000004</code>, distinct du flottant le plus
proche de 0,3.</p>

<pre><code class="language-python">def presque_egal(a, b, eps=1e-9):
    """Test d'egalite relative de deux flottants."""
    m = max(abs(a), abs(b))
    if m == 0.0:            # a et b sont tous deux nuls
        return True
    return abs(a - b) &lt;= eps * m

assert presque_egal(0.1 + 0.2, 0.3)
assert presque_egal(0.0, 0.0)
assert not presque_egal(1.0, 1.1)</code></pre>

<p><strong>3.</strong> Une tolerance absolue <code>abs(a-b) &lt; 1e-9</code> est trop severe pour
de grands nombres (deux flottants voisins autour de \(10^{12}\) different deja de \(10^{-4}\) :
le test echouerait toujours) et trop laxiste pour de tres petits (autour de \(10^{-15}\), tous
les nombres seraient declares egaux). La tolerance relative mesure l'erreur en <em>nombre de
chiffres significatifs</em>, ce qui est la bonne notion pour des flottants.</p>

<p><strong>4.</strong> Sans le test <code>m == 0</code>, on obtiendrait <code>0 &lt;= 0</code>,
soit <code>True</code> : le resultat est heureusement correct ici, mais le cas merite d'etre
explicite. En pratique, la bibliotheque standard fournit
<code>math.isclose(a, b, rel_tol=1e-9, abs_tol=0.0)</code> qui combine les deux tolerances.</p>''',
    },
    {
        "titre": "Ordre d'evaluation et court-circuit",
        "diff": 2,
        "enonce": r'''
<ol>
<li>Que produisent ces deux lignes ? Justifier.
<pre><code class="language-python">n = 0
print(n != 0 and 10 / n &gt; 1)
print(10 / n &gt; 1 and n != 0)      # ZeroDivisionError attendue : pourquoi ?</code></pre></li>
<li>Soit <code>t</code> une liste. Expliquer pourquoi
<code>len(t) &gt; 0 and t[0] == 5</code> est sur alors que l'ordre inverse ne l'est pas.</li>
<li>Que vaut <code>0 or "" or [] or "dernier"</code> ? Et <code>3 and 0 and 7</code> ?</li>
</ol>''',
        "corrige": r'''
<p><strong>1.</strong> La premiere ligne affiche <code>False</code> : <code>n != 0</code> est
faux, donc <code>and</code> court-circuite et <code>10 / n</code> n'est <em>jamais</em> evalue.
La seconde leve <code>ZeroDivisionError</code> : l'operande gauche est evalue en premier. Les
connecteurs logiques ne sont donc pas commutatifs a l'execution, meme s'ils le sont
logiquement.</p>

<p><strong>2.</strong> Si <code>t</code> est vide, <code>len(t) &gt; 0</code> est faux et
<code>t[0]</code> n'est pas evalue. Dans l'ordre inverse, <code>t[0]</code> leverait
<code>IndexError</code>. C'est le motif standard de la <em>garde</em> : placer a gauche la
condition qui rend la droite licite.</p>

<p><strong>3.</strong> <code>or</code> renvoie le premier operande vrai, ou le dernier si tous
sont faux : ici <code>"dernier"</code>. <code>and</code> renvoie le premier operande faux, ou le
dernier si tous sont vrais : ici <code>0</code>. Attention, ces operateurs ne renvoient pas
necessairement un booleen mais l'un des operandes.</p>''',
    },
    {
        "titre": "Racines d'un trinome : robustesse numerique",
        "diff": 3,
        "enonce": r'''
<p>On veut resoudre \(ax^2+bx+c=0\) avec \(a \neq 0\).</p>
<ol>
<li>Ecrire <code>racines(a, b, c)</code> par la formule usuelle.</li>
<li>Tester avec \(a=1\), \(b=10^{8}\), \(c=1\). Comparer la racine calculee la plus proche de
zero a la valeur theorique \(\approx -10^{-8}\). Que constate-t-on ?</li>
<li>Expliquer le phenomene, puis proposer une formule numeriquement stable.</li>
</ol>''',
        "corrige": r'''
<p><strong>1-2.</strong> La formule usuelle donne pour la racine
\(r_+ = \frac{-b+\sqrt{\Delta}}{2a}\) le calcul <code>(-1e8 + sqrt(1e16 - 4)) / 2</code>. Or
\(\sqrt{10^{16}-4} \approx 10^{8} - 2\cdot 10^{-8}\) : on soustrait deux nombres presque egaux,
tous deux d'ordre \(10^8\). Les 8 premiers chiffres significatifs s'annulent, il ne reste que
du bruit d'arrondi. Python renvoie <code>0.0</code> au lieu de \(-10^{-8}\) : <strong>toute
precision est perdue</strong>. C'est le phenomene de <em>cancellation catastrophique</em>.</p>

<p><strong>3.</strong> L'autre racine, elle, est calculee sans soustraction et donc bien. On
calcule celle-ci en premier, puis on obtient la seconde par la relation produit
\(r_1 r_2 = c/a\). On pose \(q = -\tfrac12\bigl(b + \operatorname{sgn}(b)\sqrt{\Delta}\bigr)\),
de sorte que l'addition se fasse toujours entre nombres de meme signe :</p>
<pre><code class="language-python">from math import sqrt

def racines_stables(a, b, c):
    """Racines reelles de a x^2 + b x + c, sans cancellation."""
    d = b*b - 4*a*c
    if d &lt; 0:
        return ()
    if d == 0:
        return (-b / (2*a),)
    r = sqrt(d)
    signe = 1.0 if b &gt;= 0 else -1.0
    q = -0.5 * (b + signe * r)      # addition de deux nombres de meme signe
    r1, r2 = q / a, c / q           # produit des racines = c/a
    return (min(r1, r2), max(r1, r2))

print(racines_stables(1, 1e8, 1))
# (-1e+08, -1.0000000000000001e-08)  : les deux racines sont correctes</code></pre>
<div class="box method"><span class="box-title">Regle generale</span>
<p>Ne jamais soustraire deux quantites voisines lorsqu'on peut l'eviter. On reecrit l'expression
en utilisant une identite algebrique (ici la quantite conjuguee :
\(\frac{-b+\sqrt\Delta}{2a} = \frac{2c}{-b-\sqrt\Delta}\)). Ce reflexe est reutilise au
chapitre 20.</p></div>''',
    },
    {
        "titre": "Somme harmonique et ordre de sommation",
        "diff": 3,
        "enonce": r'''
<p>On souhaite calculer \(H_n = \sum_{k=1}^{n} \frac{1}{k}\) pour \(n = 10^7\).</p>
<ol>
<li>Ecrire deux fonctions sommant respectivement dans l'ordre croissant puis decroissant
des indices.</li>
<li>Les valeurs obtenues coincident-elles ? Laquelle est la plus precise ?</li>
<li>Justifier theoriquement.</li>
</ol>''',
        "corrige": r'''
<pre><code class="language-python">def h_croissant(n):
    s = 0.0
    for k in range(1, n+1):
        s += 1/k
    return s

def h_decroissant(n):
    s = 0.0
    for k in range(n, 0, -1):
        s += 1/k
    return s

n = 10**7
print(h_croissant(n))     # 16.695311365857272
print(h_decroissant(n))   # 16.695311365859965</code></pre>
<p>Les deux resultats different a partir du 12<sup>e</sup> chiffre significatif. La sommation
<strong>decroissante est plus precise</strong>.</p>
<p><strong>Justification.</strong> A chaque addition <code>s += x</code>, le resultat est arrondi
au flottant le plus proche : l'erreur commise est de l'ordre de \(\varepsilon |s|\) ou
\(\varepsilon \approx 2{,}2\cdot 10^{-16}\) est l'epsilon machine. Dans l'ordre croissant,
l'accumulateur \(s\) atteint vite une valeur grande devant les termes ajoutes : lorsque
\(1/k \ll \varepsilon\, s\), le terme est purement et simplement <em>absorbe</em> et n'apporte
rien. En sommant du plus petit au plus grand, les petits termes se cumulent d'abord entre eux et
forment une contribution qui, elle, n'est plus negligeable.</p>
<div class="box tip"><span class="box-title">Pour aller plus loin</span>
<p>L'algorithme de <strong>sommation compensee de Kahan</strong> conserve dans une variable
auxiliaire la partie perdue a chaque arrondi et la reinjecte, ramenant l'erreur totale de
\(O(n\varepsilon)\) a \(O(\varepsilon)\) :</p>
<pre><code class="language-python">def kahan(n):
    s, c = 0.0, 0.0
    for k in range(1, n+1):
        y = 1/k - c
        t = s + y
        c = (t - s) - y      # ce qui a ete perdu dans l'addition
        s = t
    return s</code></pre></div>''',
    },
    {
        "titre": "Chiffres d'un entier en base quelconque",
        "diff": 4,
        "enonce": r'''
<p>Soit \(b \ge 2\) un entier. Tout entier \(n \ge 0\) s'ecrit de maniere unique
\(n = \sum_{i=0}^{p} c_i b^i\) avec \(0 \le c_i &lt; b\).</p>
<ol>
<li>Ecrire <code>chiffres(n, b)</code> renvoyant la liste \([c_0, c_1, \dots, c_p]\)
(poids faibles en tete), <strong>sans</strong> utiliser <code>bin</code> ni <code>hex</code>.</li>
<li>Ecrire la fonction reciproque <code>valeur(c, b)</code>, en \(O(p)\) multiplications
(schema de Horner).</li>
<li>Montrer que le nombre de tours de boucle de <code>chiffres</code> est
\(\lfloor \log_b n \rfloor + 1\) ; en deduire sa complexite.</li>
<li>Prouver la terminaison de la boucle de <code>chiffres</code> a l'aide d'un variant.</li>
</ol>''',
        "corrige": r'''
<pre><code class="language-python">def chiffres(n, b):
    """Chiffres de n en base b, poids faibles en tete. n &gt;= 0, b &gt;= 2."""
    if n == 0:
        return [0]
    c = []
    while n &gt; 0:
        c.append(n % b)
        n = n // b
    return c

def valeur(c, b):
    """Reciproque de chiffres : evaluation par schema de Horner."""
    v = 0
    for x in reversed(c):        # des poids forts vers les poids faibles
        v = v * b + x
    return v

assert chiffres(13, 2) == [1, 0, 1, 1]      # 13 = 1101_2
assert valeur([1, 0, 1, 1], 2) == 13
assert chiffres(255, 16) == [15, 15]
for n in range(500):
    assert valeur(chiffres(n, 7), 7) == n</code></pre>

<p><strong>3. Nombre d'iterations.</strong> Notons \(n_0 = n\) et \(n_{j+1} = \lfloor n_j/b
\rfloor\). Une recurrence immediate donne \(n_j = \lfloor n/b^j \rfloor\). La boucle s'arrete au
premier \(j\) tel que \(n_j = 0\), c'est-a-dire au premier \(j\) tel que \(n &lt; b^j\), soit
\(j = \lfloor \log_b n\rfloor + 1\). Chaque tour effectue une division euclidienne et un
<code>append</code> en temps constant (sur des entiers machine), d'ou une complexite en
\(\Theta(\log_b n)\).</p>

<p><strong>4. Terminaison.</strong> On prend pour <strong>variant</strong> la quantite entiere
\(v_j = n_j\), qui est un entier naturel a chaque tour puisque \(n \ge 0\) et que la division
entiere d'un entier positif reste positive. Elle est <em>strictement decroissante</em> : tant que
la condition \(n_j &gt; 0\) est vraie et que \(b \ge 2\), on a
\(n_{j+1} = \lfloor n_j/b \rfloor \le n_j/2 &lt; n_j\). Une suite d'entiers naturels strictement
decroissante etant finie, la boucle effectue un nombre fini d'iterations : elle termine.</p>

<div class="box tip"><span class="box-title">Remarque — Horner</span>
<p>Evaluer \(\sum c_i b^i\) naivement coute \(O(p^2)\) multiplications si l'on recalcule
\(b^i\) a chaque fois. Le schema de Horner
\(((c_p b + c_{p-1})b + c_{p-2})b + \cdots\) n'en utilise que \(p\). Ce meme schema sert a
evaluer un polynome ; on le retrouvera au chapitre 10.</p></div>''',
    },
]
