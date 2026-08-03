# -*- coding: utf-8 -*-
"""Chapitre 14 — La recursivite."""

S1 = r'''
<div class="box def"><span class="box-title">Definition</span>
<p>Une fonction est <strong>recursive</strong> si elle s'appelle elle-meme, directement ou
indirectement. C'est la traduction algorithmique du raisonnement par recurrence : on resout un
probleme en le ramenant a une ou plusieurs instances <em>plus petites</em> du meme probleme.</p></div>

<div class="box method"><span class="box-title">Les deux ingredients obligatoires</span>
<ol>
<li>Un ou plusieurs <strong>cas de base</strong>, resolus directement, sans appel recursif.</li>
<li>Un <strong>cas recursif</strong> qui se ramene a des instances <em>strictement plus
petites</em>, et qui progresse necessairement vers un cas de base.</li>
</ol>
<p>Oublier le cas de base, ou ne pas decroitre, produit une recursion infinie :
<code>RecursionError: maximum recursion depth exceeded</code>.</p></div>

<pre><code class="language-python">def factorielle(n):
    """n! pour n &gt;= 0."""
    if n &lt;= 1:              # CAS DE BASE
        return 1
    return n * factorielle(n - 1)      # CAS RECURSIF : n-1 &lt; n

assert factorielle(0) == 1
assert factorielle(5) == 120</code></pre>

<h3>Le deroulement d'un appel</h3>
<pre><code>factorielle(4)
= 4 * factorielle(3)
= 4 * (3 * factorielle(2))
= 4 * (3 * (2 * factorielle(1)))
= 4 * (3 * (2 * 1))            &lt;- cas de base atteint : la remontee commence
= 4 * (3 * 2)
= 4 * 6
= 24</code></pre>
<p>Deux phases : la <strong>descente</strong> (les appels s'empilent) puis la
<strong>remontee</strong> (les resultats se combinent). Tant que la descente n'a pas atteint un
cas de base, aucun calcul de la multiplication n'est effectue : les 4 multiplications attendent
sur la pile.</p>

<div class="viz" id="viz-rec">
<div class="viz-title">Pile d'appels recursifs : deroulement pas a pas</div>
<div class="viz-controls" style="border-top:none;padding-top:0;margin-top:0">
  <select id="rc-f" style="font-family:var(--font-mono);font-size:.88rem;padding:6px 10px;border:1px solid var(--color-rule);border-radius:6px">
    <option value="fact">factorielle(n)</option>
    <option value="fib">fibonacci(n) — recursion double</option>
    <option value="som">somme_liste(t, i)</option>
  </select>
  <label style="font-size:.9rem">n = <input type="number" id="rc-n" value="4" min="0" max="7" style="width:70px"></label>
  <button class="primary" id="rc-init">Initialiser</button>
  <button id="rc-step">Etape</button>
  <button id="rc-all">Tout derouler</button>
  <span class="viz-step-counter" id="rc-count"></span>
</div>
<div class="viz-stage" id="rc-stage" style="flex-direction:column;align-items:stretch;justify-content:flex-end;min-height:180px"></div>
<div class="viz-status" id="rc-msg">Choisir une fonction et cliquer sur « Initialiser ».</div>
</div>

<script>
(function () {
  var etapes = [], k = 0;
  var stage = document.getElementById("rc-stage");
  var msg = document.getElementById("rc-msg");
  var cnt = document.getElementById("rc-count");

  function trace(nom, n) {
    var E = [], pile = [], appels = 0;
    function push(txt, m) {
      pile.push(txt); appels++;
      E.push({p: pile.slice(), msg: m, ret: -1, na: appels});
    }
    function pop(txt, val, m) {
      E.push({p: pile.slice(), msg: m, ret: pile.length - 1, val: val, na: appels});
      pile.pop();
      E.push({p: pile.slice(), msg: "Le bloc est depile, la valeur " + val +
                                    " est renvoyee a l'appelant.", ret: -1, na: appels});
    }
    function fact(x) {
      push("factorielle(" + x + ")",
           "Appel de factorielle(" + x + ") : un bloc est empile.");
      if (x <= 1) { pop("", 1, "Cas de base : x <= 1, on renvoie 1 sans nouvel appel."); return 1; }
      var r = fact(x - 1);
      pop("", x * r, "Remontee : " + x + " * " + r + " = " + (x * r) + ".");
      return x * r;
    }
    function fib(x) {
      push("fib(" + x + ")", "Appel de fib(" + x + ").");
      if (x < 2) { pop("", x, "Cas de base : fib(" + x + ") = " + x + "."); return x; }
      var a = fib(x - 1), b = fib(x - 2);
      pop("", a + b, "Remontee : fib(" + (x-1) + ") + fib(" + (x-2) + ") = " +
                     a + " + " + b + " = " + (a + b) + ".");
      return a + b;
    }
    var t = [];
    for (var i = 0; i < n; i++) t.push((i + 1) * 3);
    function som(i) {
      push("somme(t, " + i + ")", "Appel sur le suffixe commencant a l'indice " + i + ".");
      if (i >= t.length) { pop("", 0, "Suffixe vide : la somme vaut 0."); return 0; }
      var r = som(i + 1);
      pop("", t[i] + r, "Remontee : t[" + i + "] + " + r + " = " + (t[i] + r) + ".");
      return t[i] + r;
    }
    E.push({p: [], msg: "Pile vide, avant le premier appel.", ret: -1, na: 0});
    if (nom === "fact") fact(n);
    else if (nom === "fib") fib(n);
    else som(0);
    E.push({p: [], msg: "Termine : " + appels + " appel(s) au total. La pile est vide.",
            ret: -1, na: appels});
    return E;
  }

  function render() {
    var e = etapes[k];
    if (!e) return;
    if (!e.p.length) {
      stage.innerHTML = '<div style="color:var(--color-muted);font-family:var(--font-mono);' +
                        'font-size:.85rem;text-align:center">(pile vide)</div>';
    } else {
      var h = "";
      for (var i = e.p.length - 1; i >= 0; i--) {
        var r = (i === e.ret);
        h += '<div class="frame' + (r ? " returning" : "") + '">' + e.p[i] +
             (r ? "  &rarr; return " + e.val : "") + "</div>";
      }
      stage.innerHTML = h;
    }
    msg.textContent = e.msg;
    cnt.textContent = "profondeur " + e.p.length + " — " + e.na + " appel(s) — etape " +
                      k + "/" + (etapes.length - 1);
  }

  function init() {
    var n = parseInt(document.getElementById("rc-n").value, 10);
    if (isNaN(n) || n < 0) n = 0;
    if (n > 7) n = 7;
    etapes = trace(document.getElementById("rc-f").value, n);
    k = 0; render();
  }
  document.getElementById("rc-init").onclick = init;
  document.getElementById("rc-step").onclick = function () {
    if (k < etapes.length - 1) k++;
    render();
  };
  document.getElementById("rc-all").onclick = function () {
    k = etapes.length - 1; render();
  };
  document.getElementById("rc-f").onchange = init;
  init();
})();
</script>

<h3>Recursivite et pile d'execution</h3>
<div class="box prop"><span class="box-title">Cout en memoire</span>
<p>Chaque appel en attente occupe un bloc sur la pile d'execution. La memoire consommee est donc
proportionnelle a la <strong>profondeur maximale</strong> de recursion, et non au nombre total
d'appels. Pour <code>factorielle(n)</code> : profondeur \(n\), donc \(\Theta(n)\) memoire, la ou
la version iterative n'utilise que \(\Theta(1)\).</p>
<pre><code class="language-python">import sys
sys.getrecursionlimit()          # 1000 par defaut
factorielle(3000)                # RecursionError</code></pre>
<p>La limite protege contre le debordement de la pile systeme, qui provoquerait un plantage brutal
du processus.</p></div>

<h3>Recursivite terminale</h3>
<div class="box def"><span class="box-title">Definition</span>
<p>Un appel recursif est <strong>terminal</strong> si sa valeur est renvoyee telle quelle, sans
aucun calcul apres le retour. Le bloc d'activation de l'appelant devient alors inutile : certains
langages (OCaml, Scheme) l'eliminent automatiquement, ramenant la memoire a \(\Theta(1)\).</p></div>
<pre><code class="language-python">def factorielle(n):
    """NON terminale : il reste une multiplication apres l'appel."""
    if n &lt;= 1:
        return 1
    return n * factorielle(n - 1)

def factorielle_terminale(n, acc=1):
    """TERMINALE : l'appel recursif est la derniere operation."""
    if n &lt;= 1:
        return acc
    return factorielle_terminale(n - 1, acc * n)      # rien apres l'appel</code></pre>
<div class="box warn"><span class="box-title">Python n'optimise pas la recursion terminale</span>
<p>Contrairement a OCaml, CPython ne realise <em>pas</em> l'elimination des appels terminaux :
<code>factorielle_terminale(3000)</code> leve toujours <code>RecursionError</code>. Guido van
Rossum a explicitement refuse cette optimisation, qui rendrait les traces d'erreur illisibles.
En Python, une recursion terminale se transforme donc mecaniquement en boucle
<code>while</code> :</p>
<pre><code class="language-python">def factorielle_iterative(n):
    acc = 1
    while n &gt; 1:
        acc *= n
        n -= 1
    return acc</code></pre></div>
'''

S2 = r'''
<h3>Prouver une fonction recursive</h3>
<div class="box method"><span class="box-title">Methode</span>
<p><strong>Terminaison</strong> : exhiber une quantite entiere positive (un <em>variant</em>) qui
decroit strictement a chaque appel recursif. Les cas de base doivent etre atteints pour les
valeurs minimales de ce variant.</p>
<p><strong>Correction</strong> : par <strong>recurrence</strong> sur le variant. On suppose la
fonction correcte pour toutes les valeurs strictement plus petites (hypothese de recurrence
forte) et on montre qu'elle l'est pour la valeur courante.</p></div>

<div class="box example"><span class="box-title">Exemple redige — puissance rapide</span>
<pre><code class="language-python">def puissance(x, n):
    """x^n pour n entier &gt;= 0. Theta(log n) multiplications."""
    if n == 0:
        return 1
    if n % 2 == 0:
        y = puissance(x, n // 2)
        return y * y
    return x * puissance(x, n - 1)</code></pre>
<p><strong>Terminaison.</strong> Variant : \(n\), entier naturel. Dans le cas pair, l'appel porte
sur \(n/2 &lt; n\) (car \(n \ge 2\) puisque \(n \ne 0\) et \(n\) pair). Dans le cas impair, il
porte sur \(n-1 &lt; n\). Le variant decroit strictement et le cas de base \(n=0\) est atteint :
la fonction termine.</p>
<p><strong>Correction.</strong> Par recurrence forte sur \(n\).</p>
<ul>
<li><em>Base</em> : \(n=0\), la fonction renvoie 1 \(= x^0\). Correct.</li>
<li><em>Heredite</em> : soit \(n \ge 1\), supposons le resultat vrai pour tout \(k &lt; n\).
<ul>
<li>Si \(n\) est pair, \(n = 2p\) avec \(p = n/2 &lt; n\). Par hypothese,
<code>puissance(x, p)</code> vaut \(x^p\), donc la fonction renvoie
\((x^p)^2 = x^{2p} = x^n\).</li>
<li>Si \(n\) est impair, \(n-1 &lt; n\), donc <code>puissance(x, n-1)</code> vaut \(x^{n-1}\) et la
fonction renvoie \(x \cdot x^{n-1} = x^n\).</li>
</ul></li>
</ul>
<p><strong>Complexite.</strong> Notons \(M(n)\) le nombre de multiplications. Un cas impair est
toujours suivi d'un cas pair, donc deux appels consecutifs au plus divisent \(n\) par 2 :
\(M(n) \le 2\log_2 n + 1 = \Theta(\log n)\). Pour \(n = 10^6\) : une quarantaine de
multiplications au lieu d'un million.</p></div>

<h3>Recursivite multiple et explosion combinatoire</h3>
<pre><code class="language-python">def fib(n):
    """Fibonacci naif. ATTENTION : exponentiel."""
    if n &lt; 2:
        return n
    return fib(n - 1) + fib(n - 2)</code></pre>
<div class="box prop"><span class="box-title">Nombre d'appels</span>
<p>Notons \(A(n)\) le nombre total d'appels. On a \(A(0)=A(1)=1\) et
\(A(n) = 1 + A(n-1) + A(n-2)\). On montre par recurrence que \(A(n) = 2F_{n+1} - 1\), ou \(F\) est
la suite de Fibonacci. Comme \(F_n \sim \frac{\varphi^n}{\sqrt5}\) avec
\(\varphi = \frac{1+\sqrt5}{2} \approx 1{,}618\), on obtient
\[ A(n) = \Theta(\varphi^n) : \text{croissance EXPONENTIELLE}. \]</p>
<table>
<thead><tr><th>\(n\)</th><th>Appels</th><th>Temps</th></tr></thead>
<tbody>
<tr><td>20</td><td>21 891</td><td>&lt; 0,01 s</td></tr>
<tr><td>30</td><td>2 692 537</td><td>0,4 s</td></tr>
<tr><td>40</td><td>331 160 281</td><td>50 s</td></tr>
<tr><td>50</td><td>4 x 10<sup>10</sup></td><td>&gt; 1 heure</td></tr>
</tbody></table>
<p>La cause : <code>fib(n-2)</code> est recalcule des milliards de fois. L'arbre des appels
contient d'enormes redondances.</p></div>

<div class="box method"><span class="box-title">La solution : memoisation</span>
<pre><code class="language-python">def fib_memo(n, cache=None):
    """Fibonacci memoise : Theta(n) appels, Theta(n) memoire."""
    if cache is None:
        cache = {}
    if n &lt; 2:
        return n
    if n not in cache:
        cache[n] = fib_memo(n-1, cache) + fib_memo(n-2, cache)
    return cache[n]

from functools import lru_cache
@lru_cache(maxsize=None)
def fib_cache(n):
    return n if n &lt; 2 else fib_cache(n-1) + fib_cache(n-2)

def fib_iteratif(n):
    """Theta(n) temps, Theta(1) memoire : la meilleure version."""
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

assert fib_memo(100) == fib_iteratif(100) == 354224848179261915075</code></pre>
<p>Chaque valeur n'est calculee qu'une fois : on passe de \(\Theta(\varphi^n)\) a
\(\Theta(n)\). C'est le principe de la <strong>programmation dynamique</strong>.</p></div>

<h3>Diviser pour regner</h3>
<div class="box def"><span class="box-title">Le schema</span>
<p>Trois etapes : <em>diviser</em> le probleme en sous-problemes independants,
<em>regner</em> (les resoudre recursivement), <em>combiner</em> les solutions.</p>
<p>La complexite verifie alors une recurrence \(T(n) = a\,T(n/b) + f(n)\), ou \(a\) est le nombre
de sous-problemes et \(n/b\) leur taille.</p></div>
<table>
<thead><tr><th>Algorithme</th><th>Recurrence</th><th>Complexite</th></tr></thead>
<tbody>
<tr><td>Recherche dichotomique</td><td>\(T(n) = T(n/2) + \Theta(1)\)</td><td>\(\Theta(\log n)\)</td></tr>
<tr><td>Tri fusion</td><td>\(T(n) = 2T(n/2) + \Theta(n)\)</td><td>\(\Theta(n\log n)\)</td></tr>
<tr><td>Puissance rapide</td><td>\(T(n) = T(n/2) + \Theta(1)\)</td><td>\(\Theta(\log n)\)</td></tr>
<tr><td>Fibonacci naif</td><td>\(T(n) = T(n-1) + T(n-2) + \Theta(1)\)</td>
    <td>\(\Theta(\varphi^n)\)</td></tr>
<tr><td>Tours de Hanoi</td><td>\(T(n) = 2T(n-1) + \Theta(1)\)</td><td>\(\Theta(2^n)\)</td></tr>
</tbody></table>
<p>Retenir la difference cruciale : diviser la taille (\(n/2\)) donne des logarithmes ; la
<em>decrementer</em> (\(n-1\)) avec deux appels donne des exponentielles.</p>
'''

S3 = r'''
<h3>Exemples fondamentaux</h3>

<div class="box example"><span class="box-title">Tours de Hanoi</span>
<p>Deplacer \(n\) disques de la tige \(A\) vers \(C\) en utilisant \(B\), sans jamais poser un
disque sur un plus petit.</p>
<pre><code class="language-python">def hanoi(n, depart="A", arrivee="C", intermediaire="B", mouvements=None):
    """Deplace n disques. Renvoie la liste des mouvements."""
    if mouvements is None:
        mouvements = []
    if n == 0:
        return mouvements
    hanoi(n-1, depart, intermediaire, arrivee, mouvements)   # 1. les n-1 du dessus
    mouvements.append((depart, arrivee))                     # 2. le plus grand
    hanoi(n-1, intermediaire, arrivee, depart, mouvements)   # 3. on les remet dessus
    return mouvements

m = hanoi(3)
print(len(m), m)      # 7 mouvements
assert len(hanoi(10)) == 2**10 - 1</code></pre>
<p><strong>Complexite.</strong> \(T(n) = 2T(n-1) + 1\) avec \(T(0)=0\). En posant
\(u_n = T(n)+1\), il vient \(u_n = 2u_{n-1}\), donc \(u_n = 2^n\) et
\[ T(n) = 2^n - 1. \]
C'est <strong>optimal</strong> : on montre par recurrence que tout deplacement du plus grand
disque exige d'avoir prealablement deplace les \(n-1\) autres. Pour \(n = 64\) (la legende), a
raison d'un disque par seconde, il faudrait environ 585 milliards d'annees.</p></div>

<div class="box example"><span class="box-title">Parcours d'arbre</span>
<p>Un arbre binaire est <code>None</code> (vide) ou un triplet
<code>(valeur, gauche, droite)</code> : la definition est elle-meme recursive, les algorithmes le
sont donc naturellement.</p>
<pre><code class="language-python">def taille(a):
    """Nombre de noeuds."""
    return 0 if a is None else 1 + taille(a[1]) + taille(a[2])

def hauteur(a):
    """Hauteur : -1 pour l'arbre vide, 0 pour une feuille."""
    return -1 if a is None else 1 + max(hauteur(a[1]), hauteur(a[2]))

def infixe(a):
    """Parcours gauche - racine - droite."""
    return [] if a is None else infixe(a[1]) + [a[0]] + infixe(a[2])

def prefixe(a):
    return [] if a is None else [a[0]] + prefixe(a[1]) + prefixe(a[2])

def miroir(a):
    """Arbre symetrique."""
    return None if a is None else (a[0], miroir(a[2]), miroir(a[1]))

A = (1, (2, (4, None, None), (5, None, None)), (3, None, None))
assert taille(A) == 5 and hauteur(A) == 2
assert infixe(A) == [4, 2, 5, 1, 3]
assert prefixe(A) == [1, 2, 4, 5, 3]
assert infixe(miroir(A)) == [3, 1, 5, 2, 4]</code></pre>
<p>Chaque fonction suit le meme moule : cas de base pour l'arbre vide, puis combinaison des
resultats des deux sous-arbres. La complexite est \(\Theta(n)\) pour <code>taille</code> et
<code>hauteur</code>, mais \(\Theta(n^2)\) au pire pour <code>infixe</code> a cause des
concatenations de listes (a corriger en accumulant dans une liste passee en parametre).</p></div>

<div class="box example"><span class="box-title">Backtracking : les \(n\) reines</span>
<p>Placer \(n\) reines sur un echiquier \(n\times n\) sans qu'aucune n'en menace une autre.</p>
<pre><code class="language-python">def n_reines(n):
    """Nombre de solutions au probleme des n reines."""
    def compatible(colonnes, c):
        """La reine en (ligne len(colonnes), colonne c) est-elle sure ?"""
        ligne = len(colonnes)
        for l, col in enumerate(colonnes):
            if col == c or abs(col - c) == abs(l - ligne):    # colonne ou diagonale
                return False
        return True

    def place(colonnes):
        if len(colonnes) == n:
            return 1                          # une solution complete
        total = 0
        for c in range(n):
            if compatible(colonnes, c):
                total += place(colonnes + [c])   # on essaie, on explore
        return total                             # ... puis on revient (backtrack)

    return place([])

assert [n_reines(k) for k in range(1, 9)] == [1, 0, 0, 2, 10, 4, 40, 92]</code></pre>
<p>Le <strong>retour sur trace</strong> (backtracking) explore un arbre de choix, en elaguant des
qu'une contrainte est violee. Sans elagage, il faudrait examiner \(n^n\) placements ; l'elagage
reduit considerablement l'exploration, meme si le probleme reste exponentiel.</p></div>

<h3>Recursivite ou iteration ?</h3>
<table>
<thead><tr><th></th><th>Recursivite</th><th>Iteration</th></tr></thead>
<tbody>
<tr><td>Lisibilite</td><td>proche de la definition mathematique</td><td>plus verbeuse sur les
structures arborescentes</td></tr>
<tr><td>Memoire</td><td>\(\Theta(\text{profondeur})\) sur la pile</td><td>\(\Theta(1)\)
souvent</td></tr>
<tr><td>Vitesse</td><td>surcout d'appel (environ 1 &micro;s par appel en Python)</td>
    <td>plus rapide</td></tr>
<tr><td>Limite</td><td>1000 appels par defaut</td><td>aucune</td></tr>
<tr><td>Naturelle pour</td><td>arbres, diviser pour regner, backtracking</td>
    <td>parcours lineaires, accumulations</td></tr>
</tbody></table>
<div class="box method"><span class="box-title">Regle pratique</span>
<p>Utiliser la recursivite quand la <em>structure du probleme</em> est recursive (arbre, division
en sous-problemes). Preferer l'iteration pour les parcours lineaires. Toujours memoiser des qu'un
meme sous-probleme peut etre rencontre plusieurs fois.</p></div>

<div class="keypoints">
<h3>L'essentiel du chapitre</h3>
<ul>
<li>Toute fonction recursive doit avoir un <strong>cas de base</strong> et progresser vers
lui.</li>
<li>La memoire consommee est proportionnelle a la <strong>profondeur</strong>, pas au nombre
d'appels.</li>
<li>Terminaison : un variant entier positif strictement decroissant. Correction : recurrence forte
sur ce variant.</li>
<li>Python n'optimise pas la recursion terminale : la transformer en boucle.</li>
<li>La recursivite multiple sans memoisation est exponentielle
(<code>fib</code> : \(\Theta(\varphi^n)\)).</li>
<li>Diviser la taille donne des logarithmes ; la decrementer avec deux appels donne des
exponentielles.</li>
<li>Diviser pour regner et backtracking sont les deux grands schemas recursifs.</li>
</ul>
</div>
'''

SECTIONS = [
    ("Principe, pile d'appels et recursivite terminale", S1),
    ("Prouver, analyser, memoiser", S2),
    ("Grands schemas recursifs", S3),
]

EXO_INTRO = r'''
<p>Pour chaque fonction recursive : identifier le cas de base, exhiber le variant, prouver la
correction par recurrence, et donner la complexite en temps et en profondeur de pile.</p>
'''

E1 = r'''
<p>Pour chacune de ces fonctions, dire si elle termine ; si oui donner sa valeur pour
\(n = 5\) ; si non expliquer pourquoi.</p>
<pre><code class="language-python">a) def f(n):                b) def g(n):
       if n == 0: return 0         if n == 0: return 0
       return n + f(n - 1)         return n + g(n + 1)

c) def h(n):                d) def k(n):
       if n &lt;= 1: return 1          if n == 1: return 1
       return h(n // 2) + 1         if n % 2 == 0: return k(n // 2)
                                    return k(3*n + 1)

e) def m(n):                f) def p(n):
       return 0 if n == 0 else m(n - 2)    if n &lt; 0: return 0
                                            return p(n - 1) + p(n - 2)</code></pre>
'''

C1 = r'''
<table>
<thead><tr><th></th><th>Termine ?</th><th>Valeur en 5</th><th>Justification</th></tr></thead>
<tbody>
<tr><td>a</td><td>oui</td><td>15</td><td>variant \(n\), decroissance stricte, base atteinte.
    \(f(n) = \frac{n(n+1)}{2}\)</td></tr>
<tr><td>b</td><td><strong>non</strong></td><td>&mdash;</td><td>\(n\) croit : le cas de base
    \(n=0\) s'eloigne. <code>RecursionError</code></td></tr>
<tr><td>c</td><td>oui</td><td>3</td><td>variant \(n\), divise par 2. \(h(n) = \lfloor\log_2
    n\rfloor + 1\)</td></tr>
<tr><td>d</td><td>inconnu</td><td>1 (verifie)</td><td>c'est Syracuse : la terminaison pour tout
    \(n\) est une <strong>conjecture ouverte</strong></td></tr>
<tr><td>e</td><td>oui pour \(n\) pair, <strong>non</strong> sinon</td><td>0</td>
    <td>pour \(n\) impair on passe de 1 a \(-1\), \(-3\), ... sans jamais atteindre 0</td></tr>
<tr><td>f</td><td>oui</td><td>13</td><td>variant \(n\), base \(n &lt; 0\).
    Attention : \(p(0) = p(-1)+p(-2) = 0\), donc \(p\) n'est pas Fibonacci mais
    \(p(n) = F_{n+1}\) decale</td></tr>
</tbody></table>
<p>Le cas (e) illustre l'importance du cas de base : <code>if n == 0</code> ne suffit pas, il
faudrait <code>if n &lt;= 0</code>. Une base « atteignable par une seule valeur » est toujours
suspecte.</p>
'''

E2 = r'''
<p>Ecrire en version recursive, en precisant cas de base et variant :</p>
<ol>
<li><code>somme(t, i=0)</code> : somme des elements de <code>t[i:]</code>.</li>
<li><code>maximum(t, i=0)</code>.</li>
<li><code>renverse(s)</code> pour une chaine.</li>
<li><code>est_palindrome(s)</code>.</li>
<li><code>pgcd(a, b)</code>.</li>
<li>Pour chacune, donner la profondeur de pile.</li>
</ol>
'''

C2 = r'''
<pre><code class="language-python">def somme(t, i=0):
    """Somme de t[i:]. Cas de base : suffixe vide. Variant : len(t) - i."""
    if i &gt;= len(t):
        return 0
    return t[i] + somme(t, i + 1)

def maximum(t, i=0):
    """Maximum de t[i:]. Precondition : t non vide."""
    if i == len(t) - 1:
        return t[i]
    return max(t[i], maximum(t, i + 1))

def renverse(s):
    """Chaine renversee. Variant : len(s)."""
    if len(s) &lt;= 1:
        return s
    return renverse(s[1:]) + s[0]

def est_palindrome(s):
    """Variant : len(s). Deux caracteres consommes par appel."""
    if len(s) &lt;= 1:
        return True
    if s[0] != s[-1]:
        return False
    return est_palindrome(s[1:-1])

def pgcd(a, b):
    """Euclide recursif. Variant : b. Recursivite TERMINALE."""
    return a if b == 0 else pgcd(b, a % b)

assert somme([1, 2, 3]) == 6 and somme([]) == 0
assert maximum([3, 9, 2]) == 9
assert renverse("MPSI") == "ISPM"
assert est_palindrome("kayak") and not est_palindrome("python")
assert pgcd(1071, 462) == 21</code></pre>

<table>
<thead><tr><th>Fonction</th><th>Profondeur</th><th>Remarque</th></tr></thead>
<tbody>
<tr><td><code>somme</code>, <code>maximum</code></td><td>\(\Theta(n)\)</td>
    <td>echoue au-dela de 1000 elements</td></tr>
<tr><td><code>renverse</code></td><td>\(\Theta(n)\)</td>
    <td>et \(\Theta(n^2)\) en temps a cause des tranches et concatenations</td></tr>
<tr><td><code>est_palindrome</code></td><td>\(\Theta(n/2)\)</td>
    <td>deux caracteres consommes par appel</td></tr>
<tr><td><code>pgcd</code></td><td>\(\Theta(\log \min(a,b))\)</td>
    <td>voir chapitre 3 ; tres peu profonde</td></tr>
</tbody></table>
<div class="box warn"><span class="box-title">Le cout cache des tranches</span>
<p><code>renverse(s[1:])</code> cree une <em>copie</em> de longueur \(n-1\) : le cout total est
\(n + (n-1) + \cdots = \Theta(n^2)\). Passer un indice au lieu d'une tranche ramene le cout a
\(\Theta(n)\). C'est le meme piege qu'en dichotomie recursive.</p></div>
'''

E3 = r'''
<p>La suite de Fibonacci.</p>
<ol>
<li>Ecrire <code>fib_naif(n)</code> et compter les appels pour \(n = 10, 20, 30\).</li>
<li>Montrer que le nombre d'appels vaut \(2F_{n+1}-1\).</li>
<li>Ecrire les versions memoisee et iterative ; comparer les temps pour \(n = 35\).</li>
<li>Ecrire une version en \(\Theta(\log n)\) par puissance de matrice.</li>
</ol>
'''

C3 = r'''
<pre><code class="language-python">import time
from functools import lru_cache

appels = 0
def fib_naif(n):
    global appels
    appels += 1
    return n if n &lt; 2 else fib_naif(n-1) + fib_naif(n-2)

for n in (10, 20, 30):
    appels = 0; v = fib_naif(n)
    print(f"fib({n}) = {v:&gt;7}, {appels:&gt;10} appels")</code></pre>
<pre><code>fib(10) =      55,        177 appels
fib(20) =    6765,      21891 appels
fib(30) =  832040,    2692537 appels</code></pre>

<p><strong>2. Demonstration.</strong> Notons \(A(n)\) le nombre d'appels. On a \(A(0)=A(1)=1\)
et, pour \(n \ge 2\), \(A(n) = 1 + A(n-1) + A(n-2)\) (l'appel courant, plus les deux
sous-arbres). Posons \(B(n) = A(n) + 1\). Alors
\[ B(n) = A(n)+1 = A(n-1)+A(n-2)+2 = B(n-1) + B(n-2), \]
avec \(B(0) = B(1) = 2\). La suite \(B\) verifie donc la meme recurrence que Fibonacci, avec
\(B(n) = 2F_{n+1}\) (verification : \(B(0)=2=2F_1\), \(B(1)=2=2F_2\)). D'ou
\(A(n) = 2F_{n+1} - 1\). Verification : \(A(10) = 2F_{11}-1 = 2\cdot89-1 = 177\). Comme
\(F_n \sim \varphi^n/\sqrt5\), la croissance est exponentielle de raison
\(\varphi \approx 1{,}618\).</p>

<pre><code class="language-python">@lru_cache(maxsize=None)
def fib_memo(n):
    return n if n &lt; 2 else fib_memo(n-1) + fib_memo(n-2)

def fib_iter(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

n = 35
t0 = time.perf_counter(); fib_naif(n); t1 = time.perf_counter()
t2 = time.perf_counter(); fib_memo(n); t3 = time.perf_counter()
t4 = time.perf_counter(); fib_iter(n); t5 = time.perf_counter()
print(f"naif    : {t1-t0:.4f} s")     # ~ 3 s
print(f"memoise : {t3-t2:.6f} s")     # ~ 0.00002 s
print(f"iteratif: {t5-t4:.6f} s")     # ~ 0.000003 s</code></pre>

<pre><code class="language-python">def produit2(A, B):
    return [[A[0][0]*B[0][0] + A[0][1]*B[1][0], A[0][0]*B[0][1] + A[0][1]*B[1][1]],
            [A[1][0]*B[0][0] + A[1][1]*B[1][0], A[1][0]*B[0][1] + A[1][1]*B[1][1]]]

def fib_matrice(n):
    """Theta(log n) multiplications de matrices 2x2."""
    if n == 0:
        return 0
    R, P = [[1, 0], [0, 1]], [[1, 1], [1, 0]]
    k = n
    while k &gt; 0:
        if k &amp; 1:
            R = produit2(R, P)
        P = produit2(P, P)
        k &gt;&gt;= 1
    return R[0][1]

for n in range(50):
    assert fib_matrice(n) == fib_iter(n)
print(fib_matrice(1000) == fib_iter(1000))     # True, calcule en ~30 produits</code></pre>
<p>La relation utilisee est
\(\begin{pmatrix}1&1\\1&0\end{pmatrix}^n =
  \begin{pmatrix}F_{n+1}&F_n\\F_n&F_{n-1}\end{pmatrix}\), demontree par recurrence. Pour
\(n = 10^6\), la version matricielle fait 40 produits, l'iterative un million d'additions — mais
sur de tres grands entiers, l'iterative reste competitive car les additions sont moins couteuses
que les multiplications.</p>
'''

E4 = r'''
<p>Les tours de Hanoi.</p>
<ol>
<li>Ecrire <code>hanoi(n, a, b, c)</code> affichant les deplacements.</li>
<li>Etablir et resoudre la recurrence donnant le nombre de deplacements.</li>
<li>Prouver que \(2^n - 1\) deplacements sont <strong>necessaires</strong>.</li>
<li>Verifier par programme que la solution produite est valide (aucun grand disque sur un
petit).</li>
</ol>
'''

C4 = r'''
<pre><code class="language-python">def hanoi(n, depart="A", arrivee="C", inter="B", mvts=None):
    """Liste des deplacements pour transferer n disques de depart vers arrivee."""
    if mvts is None:
        mvts = []
    if n == 0:
        return mvts
    hanoi(n-1, depart, inter, arrivee, mvts)
    mvts.append((depart, arrivee))
    hanoi(n-1, inter, arrivee, depart, mvts)
    return mvts

for n in range(1, 15):
    assert len(hanoi(n)) == 2**n - 1
print(hanoi(3))
# [('A','C'), ('A','B'), ('C','B'), ('A','C'), ('B','A'), ('B','C'), ('A','C')]</code></pre>

<p><strong>2.</strong> \(T(n) = 2T(n-1) + 1\) avec \(T(0) = 0\). Posons \(u_n = T(n)+1\) : alors
\(u_n = 2T(n-1)+2 = 2u_{n-1}\), suite geometrique de raison 2 et de premier terme \(u_0 = 1\).
Donc \(u_n = 2^n\) et \(T(n) = 2^n - 1\).</p>

<p><strong>3. Optimalite.</strong> Par recurrence forte sur \(n\). Pour \(n=0\), 0 deplacement
suffit et est necessaire. Soit \(n \ge 1\). Dans toute solution, considerons le
<strong>dernier</strong> deplacement du plus grand disque : a cet instant, il doit aller de la
tige de depart a la tige d'arrivee, donc la troisieme tige porte les \(n-1\) autres disques
empiles. Il a donc fallu, auparavant, transferer ces \(n-1\) disques de la tige de depart vers la
tige intermediaire : par hypothese de recurrence, cela exige au moins \(2^{n-1}-1\) deplacements.
Apres ce deplacement du grand disque, il faut les ramener sur la tige d'arrivee : encore au moins
\(2^{n-1}-1\). Total :
\[ (2^{n-1}-1) + 1 + (2^{n-1}-1) = 2^n - 1. \]
L'algorithme atteignant cette borne, il est optimal.</p>

<pre><code class="language-python">def verifie(n):
    """Simule les deplacements et verifie qu'aucune regle n'est violee."""
    tiges = {"A": list(range(n, 0, -1)), "B": [], "C": []}
    for depart, arrivee in hanoi(n):
        assert tiges[depart], f"tige {depart} vide"
        d = tiges[depart].pop()
        assert not tiges[arrivee] or tiges[arrivee][-1] &gt; d, \
               f"disque {d} pose sur un plus petit"
        tiges[arrivee].append(d)
    assert tiges["C"] == list(range(n, 0, -1))
    assert not tiges["A"] and not tiges["B"]
    return True

for n in range(1, 13):
    assert verifie(n)
print("solutions de Hanoi validees jusqu'a n = 12")</code></pre>
'''

E5 = r'''
<p>Recursivite sur les arbres binaires, representes par <code>None</code> ou
<code>(valeur, gauche, droite)</code>.</p>
<ol>
<li>Ecrire <code>taille</code>, <code>hauteur</code>, <code>somme</code>,
<code>nb_feuilles</code>.</li>
<li>Ecrire les trois parcours (prefixe, infixe, suffixe).</li>
<li>Ecrire <code>est_abr(a)</code> testant si l'arbre est un arbre binaire de recherche.</li>
<li>Ecrire <code>insere_abr(a, v)</code> et construire un ABR a partir d'une liste.</li>
</ol>
'''

C5 = r'''
<pre><code class="language-python">from math import inf

def taille(a):
    return 0 if a is None else 1 + taille(a[1]) + taille(a[2])

def hauteur(a):
    """-1 pour l'arbre vide, 0 pour une feuille."""
    return -1 if a is None else 1 + max(hauteur(a[1]), hauteur(a[2]))

def somme(a):
    return 0 if a is None else a[0] + somme(a[1]) + somme(a[2])

def nb_feuilles(a):
    if a is None:
        return 0
    if a[1] is None and a[2] is None:
        return 1
    return nb_feuilles(a[1]) + nb_feuilles(a[2])

def prefixe(a):
    return [] if a is None else [a[0]] + prefixe(a[1]) + prefixe(a[2])

def infixe(a):
    return [] if a is None else infixe(a[1]) + [a[0]] + infixe(a[2])

def suffixe(a):
    return [] if a is None else suffixe(a[1]) + suffixe(a[2]) + [a[0]]

def est_abr(a, mini=-inf, maxi=inf):
    """Un ABR : tout noeud est &gt; tous ceux de gauche et &lt; tous ceux de droite.

    L'encadrement (mini, maxi) est INDISPENSABLE : comparer seulement aux fils
    directs est insuffisant.
    """
    if a is None:
        return True
    v, g, d = a
    if not (mini &lt; v &lt; maxi):
        return False
    return est_abr(g, mini, v) and est_abr(d, v, maxi)

def insere_abr(a, v):
    """Insere v dans l'ABR a. Renvoie le nouvel arbre."""
    if a is None:
        return (v, None, None)
    x, g, d = a
    if v &lt; x:
        return (x, insere_abr(g, v), d)
    if v &gt; x:
        return (x, g, insere_abr(d, v))
    return a                       # deja present

def construit_abr(t):
    a = None
    for v in t:
        a = insere_abr(a, v)
    return a

A = (5, (3, (1, None, None), (4, None, None)), (8, (7, None, None), None))
assert taille(A) == 6 and hauteur(A) == 2 and nb_feuilles(A) == 3
assert infixe(A) == [1, 3, 4, 5, 7, 8]
assert est_abr(A)

# contre-exemple : les fils directs sont corrects mais l'arbre n'est PAS un ABR
faux = (5, (3, None, (6, None, None)), (8, None, None))
assert not est_abr(faux)          # 6 est a gauche de 5 !

B = construit_abr([5, 3, 8, 1, 4, 7])
assert infixe(B) == sorted([5, 3, 8, 1, 4, 7])
print("arbres binaires valides")</code></pre>

<div class="box tip"><span class="box-title">Deux proprietes a retenir</span>
<ul>
<li>Le parcours <strong>infixe</strong> d'un ABR donne les valeurs <strong>triees</strong>. C'est
d'ailleurs un test alternatif : <code>est_abr(a)</code> equivaut a « <code>infixe(a)</code> est
strictement croissante ».</li>
<li>Le test naif « chaque noeud est superieur a son fils gauche et inferieur a son fils droit » est
<strong>faux</strong>, comme le montre le contre-exemple : il faut propager un encadrement.</li>
</ul></div>
<p>Complexites : \(\Theta(n)\) pour toutes ces fonctions (chaque noeud est visite une fois), sauf
les parcours qui, ecrits avec des concatenations, peuvent atteindre \(\Theta(n^2)\) sur un arbre
degenere. L'insertion coute \(\Theta(h)\) ou \(h\) est la hauteur : \(\Theta(\log n)\) si l'arbre
est equilibre, \(\Theta(n)\) s'il est degenere (liste triee inseree dans l'ordre).</p>
'''

E6 = r'''
<p>Retour sur trace (backtracking).</p>
<ol>
<li>Ecrire <code>permutations(t)</code> engendrant toutes les permutations d'une liste.</li>
<li>Ecrire <code>parties(t)</code> engendrant toutes les parties.</li>
<li>Ecrire <code>somme_cible(t, c)</code> : existe-t-il une sous-liste de somme \(c\) ?</li>
<li>Complexites ? Pourquoi sont-elles necessairement exponentielles ?</li>
</ol>
'''

C6 = r'''
<pre><code class="language-python">def permutations(t):
    """Toutes les permutations de t. n! resultats."""
    if len(t) &lt;= 1:
        return [list(t)]
    res = []
    for i in range(len(t)):
        reste = t[:i] + t[i+1:]
        for p in permutations(reste):
            res.append([t[i]] + p)
    return res

def parties(t):
    """Toutes les parties de t. 2^n resultats."""
    if not t:
        return [[]]
    sans = parties(t[1:])
    return sans + [[t[0]] + p for p in sans]

def somme_cible(t, c, i=0):
    """Existe-t-il une sous-liste de t[i:] de somme c ? Backtracking avec elagage."""
    if c == 0:
        return True
    if i &gt;= len(t):
        return False
    # on prend t[i], ou on ne le prend pas
    return somme_cible(t, c - t[i], i + 1) or somme_cible(t, c, i + 1)

def somme_cible_liste(t, c, i=0, courant=None):
    """Renvoie une sous-liste de somme c, ou None."""
    if courant is None:
        courant = []
    if c == 0:
        return list(courant)
    if i &gt;= len(t) or c &lt; 0 and all(x &gt; 0 for x in t):
        return None
    courant.append(t[i])
    r = somme_cible_liste(t, c - t[i], i + 1, courant)
    if r is not None:
        return r
    courant.pop()                       # BACKTRACK : on defait le choix
    return somme_cible_liste(t, c, i + 1, courant)

assert len(permutations([1, 2, 3])) == 6
assert sorted(permutations([1,2,3])) == [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]
assert len(parties([1, 2, 3])) == 8
assert somme_cible([3, 34, 4, 12, 5, 2], 9)          # 4 + 5
assert not somme_cible([3, 34, 4, 12, 5, 2], 30)
print(somme_cible_liste([3, 34, 4, 12, 5, 2], 9))    # [3, 4, 2] ou [4, 5]</code></pre>

<p><strong>4. Complexites.</strong></p>
<table>
<thead><tr><th>Fonction</th><th>Nombre de resultats</th><th>Complexite</th></tr></thead>
<tbody>
<tr><td><code>permutations</code></td><td>\(n!\)</td><td>\(\Theta(n \cdot n!)\)</td></tr>
<tr><td><code>parties</code></td><td>\(2^n\)</td><td>\(\Theta(n \cdot 2^n)\)</td></tr>
<tr><td><code>somme_cible</code></td><td>booleen</td><td>\(O(2^n)\) au pire</td></tr>
</tbody></table>
<p>Pour les deux premieres, la complexite est <strong>necessairement</strong> exponentielle :
il faut au minimum ecrire la sortie, qui comporte \(n!\) ou \(2^n\) elements. On dit que
l'algorithme est <em>optimal a la taille de la sortie pres</em>.</p>
<p>Pour <code>somme_cible</code>, c'est different : la sortie est un simple booleen. Le probleme
est <strong>NP-complet</strong> (probleme de la somme de sous-ensembles) : on ne connait pas
d'algorithme polynomial, et il est conjecture qu'il n'en existe pas. On peut toutefois faire
mieux que \(2^n\) dans certains cas :</p>
<pre><code class="language-python">def somme_cible_dp(t, c):
    """Programmation dynamique : Theta(n * c) si les valeurs sont des entiers positifs."""
    possible = {0}
    for x in t:
        possible |= {s + x for s in possible if s + x &lt;= c}
        if c in possible:
            return True
    return c in possible

assert somme_cible_dp([3, 34, 4, 12, 5, 2], 9)
assert not somme_cible_dp([3, 34, 4, 12, 5, 2], 30)</code></pre>
<p>Cette complexite \(\Theta(nc)\) est dite <strong>pseudo-polynomiale</strong> : elle est
polynomiale en la <em>valeur</em> de \(c\), mais exponentielle en sa <em>taille d'ecriture</em>
(\(\log c\) bits). Elle est utilisable quand \(c\) est petit.</p>
'''

E7 = r'''
<p>Derecursivation.</p>
<ol>
<li>Transformer <code>factorielle</code> et <code>pgcd</code> en versions iteratives. Pourquoi
est-ce immediat ?</li>
<li>Transformer le parcours infixe d'un arbre en version iterative avec pile explicite.</li>
<li>Transformer <code>hanoi</code> en version iterative.</li>
<li>Quelles fonctions recursives se derecursivent facilement ?</li>
</ol>
'''

C7 = r'''
<pre><code class="language-python">def factorielle_iter(n):
    acc = 1
    while n &gt; 1:
        acc *= n; n -= 1
    return acc

def pgcd_iter(a, b):
    while b:
        a, b = b, a % b
    return a

def infixe_iter(a):
    """Parcours infixe iteratif : pile explicite, pas de RecursionError."""
    res, pile, courant = [], [], a
    while pile or courant is not None:
        while courant is not None:
            pile.append(courant)
            courant = courant[1]        # descente a gauche
        courant = pile.pop()
        res.append(courant[0])          # traitement de la racine
        courant = courant[2]            # puis a droite
    return res

def hanoi_iter(n, depart="A", arrivee="C", inter="B"):
    """Version iterative : on simule la pile des appels en attente."""
    mvts = []
    pile = [(n, depart, arrivee, inter, False)]
    while pile:
        k, a, c, b, traite = pile.pop()
        if k == 0:
            continue
        if traite:
            mvts.append((a, c))
        else:
            # on empile dans l'ORDRE INVERSE de l'execution voulue
            pile.append((k-1, b, c, a, False))
            pile.append((k, a, c, b, True))
            pile.append((k-1, a, b, c, False))
    return mvts

A = (5, (3, (1, None, None), (4, None, None)), (8, (7, None, None), None))
assert infixe_iter(A) == [1, 3, 4, 5, 7, 8]
for n in range(1, 12):
    assert hanoi_iter(n) == hanoi(n)
print("derecursivations validees")</code></pre>

<p><strong>1.</strong> <code>factorielle_terminale</code> et <code>pgcd</code> sont
<strong>recursives terminales</strong> : l'appel recursif est la derniere operation. Il suffit
alors de remplacer l'appel par une mise a jour des parametres et de boucler. Aucune pile n'est
necessaire, et la memoire passe de \(\Theta(n)\) a \(\Theta(1)\).</p>

<p><strong>4.</strong> Trois categories :</p>
<ul>
<li><strong>Recursivite terminale</strong> : derecursivation immediate en boucle
<code>while</code>, memoire \(\Theta(1)\).</li>
<li><strong>Recursivite lineaire non terminale</strong> (factorielle, somme d'une liste) : on
inverse l'ordre de traitement (accumulateur) ou l'on utilise une pile explicite.</li>
<li><strong>Recursivite multiple</strong> (Hanoi, parcours d'arbre, backtracking) : il faut
<em>necessairement</em> une pile explicite, car il y a plusieurs appels en attente. La
derecursivation ne fait alors que remplacer la pile systeme par une pile geree a la main : le
gain est de contourner la limite de recursion, pas d'economiser de la memoire.</li>
</ul>
<div class="box tip"><span class="box-title">A retenir</span>
<p>Toute fonction recursive peut etre derecursivee (theoreme : les machines a pile simulent les
appels recursifs), mais le code obtenu est souvent bien moins lisible. On ne derecursive que si
la profondeur risque de depasser la limite, ou si la performance l'exige.</p></div>
'''

E8 = r'''
<p><em>Type concours.</em> Le <strong>tapis de Sierpinski</strong> et l'analyse d'algorithmes
recursifs.</p>
<ol>
<li>Ecrire une fonction recursive dessinant (en caracteres) le tapis de Sierpinski d'ordre
\(k\) : une grille \(3^k \times 3^k\) ou une case est vide si, dans l'ecriture en base 3 de ses
coordonnees, un meme rang vaut 1 pour les deux.</li>
<li>Etablir la recurrence donnant le nombre de cases pleines. En deduire la dimension fractale
\(\log 8 / \log 3\).</li>
<li>Enoncer le <strong>theoreme maitre</strong> pour \(T(n) = aT(n/b) + \Theta(n^d)\).</li>
<li>L'appliquer aux algorithmes du programme : dichotomie, tri fusion, Karatsuba, Strassen.</li>
</ol>
'''

C8 = r'''
<pre><code class="language-python">def sierpinski(k):
    """Tapis de Sierpinski d'ordre k, sous forme de liste de chaines."""
    if k == 0:
        return ["#"]
    petit = sierpinski(k - 1)
    n = len(petit)
    vide = " " * n
    res = []
    for ligne in petit:
        res.append(ligne * 3)                    # rangee du haut
    for ligne in petit:
        res.append(ligne + vide + ligne)         # rangee du milieu : trou central
    for ligne in petit:
        res.append(ligne * 3)                    # rangee du bas
    return res

for l in sierpinski(2):
    print(l)

def pleines(k):
    """Nombre de cases pleines."""
    return 8 ** k

for k in range(5):
    g = sierpinski(k)
    assert sum(l.count("#") for l in g) == pleines(k)
print("tapis de Sierpinski valide")</code></pre>
<pre><code>########
# ## ##
########
###  ###
# #  # #
###  ###
########
# ## ##
########</code></pre>

<p><strong>2.</strong> Le tapis d'ordre \(k\) est fait de 8 copies de celui d'ordre \(k-1\) (les
9 blocs sauf le central) : \(P(k) = 8P(k-1)\) avec \(P(0)=1\), donc \(P(k) = 8^k\). La grille
compte \(9^k\) cases : la proportion pleine est \((8/9)^k \to 0\), le tapis est d'aire nulle a la
limite.</p>
<p>La <strong>dimension fractale</strong> (dimension de similitude) est definie par : si l'objet
est constitue de \(N\) copies de lui-meme reduites d'un facteur \(r\), alors
\(d = \frac{\ln N}{\ln r}\). Ici \(N = 8\) et \(r = 3\), d'ou
\[ d = \frac{\ln 8}{\ln 3} \approx 1{,}8928. \]
Le tapis est « plus qu'une courbe, moins qu'une surface ».</p>

<p><strong>3. Theoreme maitre.</strong> Soit \(T(n) = a\,T(n/b) + \Theta(n^d)\), avec
\(a \ge 1\), \(b &gt; 1\), \(d \ge 0\). Alors</p>
<p>\[ T(n) = \begin{cases}
\Theta(n^d) & \text{si } d &gt; \log_b a \quad\text{(le cout de combinaison domine)},\\[2pt]
\Theta(n^d \log n) & \text{si } d = \log_b a \quad\text{(equilibre)},\\[2pt]
\Theta(n^{\log_b a}) & \text{si } d &lt; \log_b a \quad\text{(les feuilles dominent)}.
\end{cases} \]</p>
<p><em>Idee de preuve</em> : l'arbre des appels a \(\log_b n\) niveaux ; le niveau \(i\) comporte
\(a^i\) sous-problemes de taille \(n/b^i\), donc coute \(a^i (n/b^i)^d = n^d (a/b^d)^i\). La somme
est une serie geometrique de raison \(a/b^d\), dont le comportement depend du signe de
\(d - \log_b a\).</p>

<p><strong>4. Applications.</strong></p>
<table>
<thead><tr><th>Algorithme</th><th>\(a\)</th><th>\(b\)</th><th>\(d\)</th><th>\(\log_b a\)</th>
<th>Cas</th><th>Complexite</th></tr></thead>
<tbody>
<tr><td>Dichotomie</td><td>1</td><td>2</td><td>0</td><td>0</td><td>equilibre</td>
    <td>\(\Theta(\log n)\)</td></tr>
<tr><td>Tri fusion</td><td>2</td><td>2</td><td>1</td><td>1</td><td>equilibre</td>
    <td>\(\Theta(n\log n)\)</td></tr>
<tr><td>Produit naif de matrices</td><td>8</td><td>2</td><td>2</td><td>3</td><td>feuilles</td>
    <td>\(\Theta(n^3)\)</td></tr>
<tr><td>Strassen</td><td>7</td><td>2</td><td>2</td><td>\(\log_2 7 \approx 2{,}807\)</td>
    <td>feuilles</td><td>\(\Theta(n^{2{,}807})\)</td></tr>
<tr><td>Karatsuba</td><td>3</td><td>2</td><td>1</td><td>\(\log_2 3 \approx 1{,}585\)</td>
    <td>feuilles</td><td>\(\Theta(n^{1{,}585})\)</td></tr>
<tr><td>Recherche du max</td><td>2</td><td>2</td><td>0</td><td>1</td><td>feuilles</td>
    <td>\(\Theta(n)\)</td></tr>
</tbody></table>
<p>Le cas de <strong>Strassen</strong> est particulierement instructif : en remplacant 8
multiplications de blocs par 7 (au prix de 18 additions au lieu de 4), on fait passer \(a\) de 8
a 7, ce qui change l'exposant de 3 a 2,807. Une seule multiplication economisee suffit a
ameliorer l'ordre de grandeur — c'est toute la puissance du diviser pour regner.</p>
<div class="box warn"><span class="box-title">Limite du theoreme</span>
<p>Il ne s'applique pas a \(T(n) = T(n-1) + T(n-2) + \Theta(1)\) (Fibonacci naif) ni a
\(T(n) = 2T(n-1)+1\) (Hanoi) : ces recurrences <em>decrementent</em> la taille au lieu de la
diviser, et donnent des complexites exponentielles. Il faut alors resoudre a la main.</p></div>
'''

EXOS = [
    {"titre": "Terminaison de fonctions recursives", "diff": 1, "enonce": E1, "corrige": C1},
    {"titre": "Ecrire des fonctions recursives simples", "diff": 1, "enonce": E2, "corrige": C2},
    {"titre": "Fibonacci : de l'exponentiel au logarithmique", "diff": 3, "enonce": E3, "corrige": C3},
    {"titre": "Tours de Hanoi et preuve d'optimalite", "diff": 3, "enonce": E4, "corrige": C4},
    {"titre": "Arbres binaires et ABR", "diff": 3, "enonce": E5, "corrige": C5},
    {"titre": "Backtracking : permutations, parties, somme cible", "diff": 4, "enonce": E6, "corrige": C6},
    {"titre": "Derecursivation", "diff": 3, "enonce": E7, "corrige": C7},
    {"titre": "Sierpinski et theoreme maitre", "diff": 4, "enonce": E8, "corrige": C8},
]
