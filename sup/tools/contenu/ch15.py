# -*- coding: utf-8 -*-
"""Chapitre 15 — Correction et terminaison."""

S1 = r'''
<p>Tester un programme sur quelques exemples ne prouve rien : Dijkstra remarquait que « tester
peut reveler la presence de bugs, jamais leur absence ». Ce chapitre donne les outils permettant
de <strong>demontrer</strong> qu'un algorithme fait ce qu'on attend de lui.</p>

<div class="box def"><span class="box-title">Definition — Specification</span>
<p>La <strong>specification</strong> d'un algorithme est le contrat qu'il doit respecter :</p>
<ul>
<li>la <strong>precondition</strong> : ce que l'on suppose vrai sur les entrees ;</li>
<li>la <strong>postcondition</strong> : ce qui doit etre vrai sur la sortie, en supposant la
precondition satisfaite.</li>
</ul>
<p>Sans specification, la question « ce programme est-il correct ? » n'a aucun sens.</p></div>

<pre><code class="language-python">def indice_min(t, debut):
    """Indice du plus petit element de t[debut:].

    Precondition  : t est une liste non vide, 0 &lt;= debut &lt; len(t).
    Postcondition : renvoie i tel que debut &lt;= i &lt; len(t)
                    et t[i] &lt;= t[j] pour tout j dans [debut, len(t)[.
    """</code></pre>

<div class="box def"><span class="box-title">Definition — Les trois proprietes</span>
<table>
<thead><tr><th>Propriete</th><th>Enonce</th></tr></thead>
<tbody>
<tr><td><strong>Terminaison</strong></td>
    <td>pour toute entree verifiant la precondition, l'algorithme s'arrete apres un nombre fini
    d'operations</td></tr>
<tr><td><strong>Correction partielle</strong></td>
    <td><em>si</em> l'algorithme s'arrete, alors la postcondition est verifiee</td></tr>
<tr><td><strong>Correction totale</strong></td>
    <td>terminaison <em>et</em> correction partielle</td></tr>
</tbody></table>
<p>Les deux notions sont independantes : un programme qui boucle indefiniment est trivialement
partiellement correct (il ne s'arrete jamais, donc l'implication est vraie « a vide »), et un
programme qui s'arrete peut renvoyer n'importe quoi.</p></div>

<div class="box example"><span class="box-title">Les deux notions sont bien distinctes</span>
<pre><code class="language-python">def f(n):
    """Postcondition : renvoie n!"""
    while True:                # ne termine JAMAIS
        pass
    return 0
# partiellement correcte (vacuement), mais pas totalement correcte

def g(n):
    """Postcondition : renvoie n!"""
    return 0                   # termine toujours
# termine, mais n'est pas partiellement correcte pour n &gt;= 2</code></pre></div>

<h3>Prouver la terminaison : le variant</h3>
<div class="box def"><span class="box-title">Definition — Variant de boucle</span>
<p>Un <strong>variant</strong> d'une boucle est une expression \(V\) construite a partir des
variables du programme, telle que :</p>
<ol>
<li>\(V\) prend ses valeurs dans \(\mathbb{N}\) (ou plus generalement dans un ensemble bien
ordonne) a chaque passage en debut de boucle ;</li>
<li>\(V\) <strong>decroit strictement</strong> a chaque iteration.</li>
</ol></div>

<div class="box prop"><span class="box-title">Theoreme</span>
<p>Si une boucle admet un variant, elle effectue un nombre fini d'iterations.</p>
<div class="box proof"><span class="box-title">Demonstration</span>
<p>Supposons par l'absurde que la boucle s'execute indefiniment. Notons \(V_k\) la valeur du
variant au debut de la \(k\)-ieme iteration. Par hypothese, \((V_k)_{k\ge0}\) est une suite
d'entiers naturels, strictement decroissante. Alors, par recurrence immediate,
\(V_k \le V_0 - k\) pour tout \(k\). En prenant \(k = V_0 + 1\), on obtient \(V_k \le -1 &lt;
0\), ce qui contredit \(V_k \in \mathbb{N}\). La boucle effectue donc au plus \(V_0\)
iterations.</p></div>
<p><strong>Corollaire pratique</strong> : le variant initial fournit une <em>majoration du nombre
d'iterations</em>, donc souvent directement la complexite.</p></div>

<div class="box example"><span class="box-title">Trouver le variant : trois exemples</span>
<pre><code class="language-python">def somme(t):
    s, i = 0, 0
    while i &lt; len(t):
        s += t[i]; i += 1
    return s
# variant : len(t) - i.  Entier &gt;= 0 tant que i &lt; len(t), decroit de 1 par tour.

def division(a, b):
    q, r = 0, a
    while r &gt;= b:
        r -= b; q += 1
    return q, r
# variant : r.  Entier &gt;= 0 (car r &gt;= b &gt; 0 a l'entree), decroit de b &gt;= 1.

def euclide(a, b):
    while b != 0:
        a, b = b, a % b
    return a
# variant : b.  Entier &gt;= 0, et a % b &lt; b : decroissance stricte.</code></pre></div>

<div class="box warn"><span class="box-title">Un variant n'existe pas toujours</span>
<pre><code class="language-python">def syracuse(n):
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3*n + 1
    return True</code></pre>
<p>Aucun variant connu : \(n\) <em>augmente</em> a chaque etape impaire. La terminaison de cette
boucle pour tout \(n \ge 1\) est la <strong>conjecture de Collatz</strong>, ouverte depuis 1937.
Plus generalement, le <em>probleme de l'arret</em> est indecidable (Turing, 1936) : aucun
algorithme ne peut decider, pour tout programme, s'il s'arrete.</p></div>
'''

S2 = r'''
<div class="box def"><span class="box-title">Definition — Invariant de boucle</span>
<p>Un <strong>invariant</strong> d'une boucle est une propriete \(P\) portant sur les variables du
programme, telle que :</p>
<ol>
<li><strong>Initialisation</strong> : \(P\) est vraie juste avant la premiere iteration ;</li>
<li><strong>Conservation</strong> : si \(P\) est vraie au debut d'une iteration et que la
condition de boucle est vraie, alors \(P\) est encore vraie a la fin de cette iteration ;</li>
<li><strong>Terminaison (exploitation)</strong> : a la sortie, \(P\) est vraie <em>et</em> la
condition de boucle est fausse ; on en deduit la postcondition.</li>
</ol>
<p>C'est exactement un raisonnement par recurrence sur le nombre d'iterations.</p></div>

<div class="box method"><span class="box-title">Methode — trouver un bon invariant</span>
<ol>
<li>Se demander : <em>« qu'est-ce que je sais de sur les variables, a chaque tour ? »</em></li>
<li>Un bon invariant relie <strong>l'etat courant</strong> a <strong>ce qui reste a faire</strong>
et a <strong>ce qui est deja fait</strong>.</li>
<li>Verifier qu'il est assez <strong>fort</strong> : combine avec la negation de la condition, il
doit donner la postcondition. Un invariant trop faible (« \(i \ge 0\) ») est vrai mais
inutile.</li>
<li>Verifier qu'il est assez <strong>faible</strong> pour etre vrai des l'initialisation.</li>
</ol></div>

<div class="box example"><span class="box-title">Exemple redige 1 — recherche du maximum</span>
<pre><code class="language-python">def maximum(t):
    """Precondition  : t est une liste non vide.
    Postcondition : renvoie max(t)."""
    m = t[0]
    i = 1
    while i &lt; len(t):
        if t[i] &gt; m:
            m = t[i]
        i += 1
    return m</code></pre>
<p><strong>Terminaison.</strong> Variant \(V = \mathrm{len}(t) - i\). C'est un entier, positif
tant que \(i &lt; \mathrm{len}(t)\), et il decroit de 1 a chaque tour. La boucle effectue donc
exactement \(\mathrm{len}(t) - 1\) iterations.</p>
<p><strong>Invariant.</strong> \(P_i\) : « <em>\(m = \max(t[0], \dots, t[i-1])\)</em> ».</p>
<ul>
<li><em>Initialisation</em> : \(i = 1\) et \(m = t[0] = \max(t[0])\). \(P_1\) est vraie.</li>
<li><em>Conservation</em> : supposons \(P_i\) vraie, c'est-a-dire
\(m = \max(t[0..i-1])\). Apres le corps de boucle, la nouvelle valeur de \(m\) est
\(\max(m, t[i]) = \max(\max(t[0..i-1]), t[i]) = \max(t[0..i])\), et \(i\) devient \(i+1\) :
\(P_{i+1}\) est vraie.</li>
<li><em>Exploitation</em> : a la sortie, \(i = \mathrm{len}(t)\) et \(P_i\) donne
\(m = \max(t[0..\mathrm{len}(t)-1]) = \max(t)\). C'est la postcondition.</li>
</ul>
<p>L'algorithme est donc <strong>totalement correct</strong>, en \(\Theta(n)\).</p></div>

<div class="box example"><span class="box-title">Exemple redige 2 — exponentiation rapide iterative</span>
<pre><code class="language-python">def puissance(x, n):
    """Precondition  : n entier &gt;= 0.
    Postcondition : renvoie x**n."""
    resultat, base, k = 1, x, n
    while k &gt; 0:
        if k % 2 == 1:
            resultat *= base
        base *= base
        k //= 2
    return resultat</code></pre>
<p><strong>Terminaison.</strong> Variant \(V = k\). Entier positif, et \(k \ge 1\) implique
\(\lfloor k/2 \rfloor \le k/2 &lt; k\) : decroissance stricte.</p>
<p><strong>Invariant.</strong> \(P\) : « <em>\(\texttt{resultat} \times \texttt{base}^{k}
= x^n\)</em> ».</p>
<ul>
<li><em>Initialisation</em> : \(1 \times x^n = x^n\). Vrai.</li>
<li><em>Conservation</em> : notons \(r, b, k\) les valeurs avant le tour et \(r', b', k'\) apres.
<ul>
<li>Si \(k\) est pair : \(r' = r\), \(b' = b^2\), \(k' = k/2\), d'ou
\(r'b'^{k'} = r\,(b^2)^{k/2} = r\,b^{k} = x^n\).</li>
<li>Si \(k\) est impair : \(r' = rb\), \(b' = b^2\), \(k' = (k-1)/2\), d'ou
\(r'b'^{k'} = rb\,(b^2)^{(k-1)/2} = r\,b^{1 + k - 1} = r\,b^k = x^n\).</li>
</ul>
L'invariant est preserve dans les deux cas.</li>
<li><em>Exploitation</em> : a la sortie \(k = 0\), donc \(P\) donne
\(\texttt{resultat} \times \texttt{base}^0 = \texttt{resultat} = x^n\).</li>
</ul>
<p><strong>Complexite.</strong> Le variant est divise par au moins 2 a chaque tour, donc le
nombre d'iterations est \(\lfloor\log_2 n\rfloor + 1 = \Theta(\log n)\).</p></div>

<div class="box example"><span class="box-title">Exemple redige 3 — tri par insertion</span>
<pre><code class="language-python">def tri_insertion(t):
    """Postcondition : t est triee et est une permutation de sa valeur initiale."""
    for i in range(1, len(t)):
        x, j = t[i], i - 1
        while j &gt;= 0 and t[j] &gt; x:
            t[j+1] = t[j]
            j -= 1
        t[j+1] = x</code></pre>
<p><strong>Invariant de la boucle externe</strong> : « <em>\(t[0..i-1]\) est triee et contient
exactement les elements initialement en positions \(0\) a \(i-1\)</em> ».</p>
<p><strong>Invariant de la boucle interne</strong> : « <em>\(t[j+2..i]\) est triee, tous ses
elements sont \(&gt; x\), et \(t[0..j] \cup t[j+2..i] \cup \{x\}\) est l'ensemble initial
\(t[0..i]\)</em> ».</p>
<p><strong>Variant de la boucle interne</strong> : \(j+1\), entier positif decroissant de 1.</p>
<p>La preuve complete est detaillee dans la fiche d'exercices du chapitre 12.</p></div>

<h3>Correction des fonctions recursives</h3>
<div class="box method"><span class="box-title">Methode</span>
<p>On ne parle plus d'invariant mais de <strong>recurrence</strong> :</p>
<ul>
<li><strong>Terminaison</strong> : exhiber une quantite entiere positive qui decroit strictement a
chaque appel recursif, et verifier que les cas de base couvrent les valeurs minimales.</li>
<li><strong>Correction</strong> : recurrence <em>forte</em> sur cette quantite. On suppose la
fonction correcte pour toutes les valeurs strictement inferieures, et l'on montre qu'elle l'est
pour la valeur courante.</li>
</ul></div>

<div class="box example"><span class="box-title">Exemple redige — pgcd recursif</span>
<pre><code class="language-python">def pgcd(a, b):
    """Precondition  : a &gt;= 0, b &gt;= 0, (a, b) != (0, 0).
    Postcondition : renvoie pgcd(a, b)."""
    if b == 0:
        return a
    return pgcd(b, a % b)</code></pre>
<p><strong>Terminaison.</strong> Variant : \(b\). C'est un entier naturel, et lorsque
\(b \ne 0\), l'appel porte sur \((b, a \bmod b)\) dont le second argument verifie
\(a \bmod b &lt; b\). Le variant decroit strictement, la suite d'entiers naturels est finie : on
atteint necessairement \(b = 0\).</p>
<p><strong>Correction.</strong> Par recurrence forte sur \(b\).</p>
<ul>
<li><em>Base</em> \(b = 0\) : la fonction renvoie \(a\), et
\(\operatorname{pgcd}(a, 0) = a\) pour \(a &gt; 0\). Correct.</li>
<li><em>Heredite</em> : soit \(b \ge 1\), supposons le resultat vrai pour tout \(b' &lt; b\).
Comme \(a \bmod b &lt; b\), l'hypothese de recurrence s'applique a l'appel
<code>pgcd(b, a % b)</code>, qui renvoie donc \(\operatorname{pgcd}(b, a \bmod b)\).
Or, en ecrivant \(a = bq + r\) avec \(r = a \bmod b\) : tout diviseur commun de \(a\) et \(b\)
divise \(r = a - bq\), et tout diviseur commun de \(b\) et \(r\) divise \(a = bq + r\). Les deux
couples ont donc les <em>memes</em> diviseurs communs, donc le meme pgcd. La fonction renvoie
bien \(\operatorname{pgcd}(a,b)\).</li>
</ul></div>
'''

S3 = r'''
<h3>Assertions : la verification a l'execution</h3>
<pre><code class="language-python">def dichotomie(t, v):
    assert t == sorted(t), "precondition violee : t doit etre triee"
    g, d = 0, len(t) - 1
    while g &lt;= d:
        assert 0 &lt;= g and d &lt; len(t), "indices hors bornes"
        m = (g + d) // 2
        if t[m] == v:
            return m
        if t[m] &lt; v:
            g = m + 1
        else:
            d = m - 1
    return -1</code></pre>
<p>Un <code>assert</code> qui echoue leve <code>AssertionError</code> en indiquant la ligne : il
localise l'erreur au plus tot, avant que ses consequences ne se propagent. On y place les
preconditions, les invariants critiques et les postconditions.</p>
<div class="box warn"><span class="box-title">Assertions et performance</span>
<p>Le test <code>t == sorted(t)</code> coute \(\Theta(n\log n)\) : il annule tout l'interet de la
dichotomie. Les assertions couteuses sont a reserver a la phase de mise au point. L'option
<code>python -O</code> les desactive globalement.</p></div>

<div class="viz" id="viz-inv">
<div class="viz-title">Verifier un invariant a chaque iteration</div>
<div class="viz-controls" style="border-top:none;padding-top:0;margin-top:0">
  <select id="iv-a" style="font-family:var(--font-mono);font-size:.88rem;padding:6px 10px;border:1px solid var(--color-rule);border-radius:6px">
    <option value="max">maximum(t) — invariant : m = max(t[0..i-1])</option>
    <option value="pui">puissance(x,n) — invariant : r * b^k = x^n</option>
    <option value="div">division(a,b) — invariant : a = b.q + r</option>
    <option value="som">somme(t) — invariant : s = somme(t[0..i-1])</option>
  </select>
  <button class="primary" id="iv-init">Initialiser</button>
  <button id="iv-step">Iteration suivante</button>
  <button id="iv-all">Tout derouler</button>
</div>
<div id="iv-tab" style="margin-top:14px"></div>
<div class="viz-status" id="iv-msg">Choisir un algorithme puis « Initialiser ».</div>
</div>

<script>
(function () {
  var st = null, lignes = [], fini = false;
  var tab = document.getElementById("iv-tab");
  var msg = document.getElementById("iv-msg");

  var A = {
    max: {
      cols: ["i", "m", "invariant m = max(t[0..i-1])", "variant n - i"],
      init: function () { return {t: [3, 9, 2, 7, 5], i: 1, m: 3}; },
      cond: function (s) { return s.i < s.t.length; },
      step: function (s) { if (s.t[s.i] > s.m) s.m = s.t[s.i]; s.i++; },
      row: function (s) {
        var att = Math.max.apply(null, s.t.slice(0, s.i));
        return [s.i, s.m, s.m === att ? "VRAI (= " + att + ")" : "FAUX", s.t.length - s.i];
      },
      fin: function (s) { return "Sortie : i = n, donc m = max(t) = " + s.m + "."; },
      intro: "t = [3, 9, 2, 7, 5]. L'invariant affirme que m est le maximum du prefixe deja lu."
    },
    pui: {
      cols: ["k", "resultat", "base", "invariant r * b^k", "variant k"],
      init: function () { return {x: 3, n: 5, r: 1, b: 3, k: 5}; },
      cond: function (s) { return s.k > 0; },
      step: function (s) { if (s.k % 2 === 1) s.r *= s.b; s.b *= s.b; s.k = Math.floor(s.k / 2); },
      row: function (s) {
        var v = s.r * Math.pow(s.b, s.k);
        return [s.k, s.r, s.b, v + (v === Math.pow(s.x, s.n) ? " = 3^5 VRAI" : " FAUX"), s.k];
      },
      fin: function (s) { return "Sortie : k = 0, donc resultat = 3^5 = " + s.r + "."; },
      intro: "Calcul de 3^5. L'invariant r * b^k = x^n est conserve a chaque tour."
    },
    div: {
      cols: ["q", "r", "invariant a = b.q + r", "variant r"],
      init: function () { return {a: 17, b: 5, q: 0, r: 17}; },
      cond: function (s) { return s.r >= s.b; },
      step: function (s) { s.r -= s.b; s.q++; },
      row: function (s) {
        var v = s.b * s.q + s.r;
        return [s.q, s.r, v + (v === s.a ? " = 17 VRAI" : " FAUX"), s.r];
      },
      fin: function (s) { return "Sortie : r < b, donc 17 = 5x" + s.q + " + " + s.r + "."; },
      intro: "Division de 17 par 5 par soustractions successives."
    },
    som: {
      cols: ["i", "s", "invariant s = somme(t[0..i-1])", "variant n - i"],
      init: function () { return {t: [4, 1, 6, 2], i: 0, s: 0}; },
      cond: function (s) { return s.i < s.t.length; },
      step: function (s) { s.s += s.t[s.i]; s.i++; },
      row: function (s) {
        var att = s.t.slice(0, s.i).reduce(function (a, b) { return a + b; }, 0);
        return [s.i, s.s, s.s === att ? "VRAI (= " + att + ")" : "FAUX", s.t.length - s.i];
      },
      fin: function (s) { return "Sortie : i = n, donc s = somme(t) = " + s.s + "."; },
      intro: "t = [4, 1, 6, 2]."
    }
  };

  function algo() { return A[document.getElementById("iv-a").value]; }

  function render() {
    var a = algo();
    var h = "<table><thead><tr><th>tour</th>";
    a.cols.forEach(function (c) { h += "<th>" + c + "</th>"; });
    h += "</tr></thead><tbody>";
    lignes.forEach(function (r, i) {
      h += "<tr><td>" + i + "</td>";
      r.forEach(function (v) {
        var vrai = String(v).indexOf("VRAI") >= 0;
        var faux = String(v).indexOf("FAUX") >= 0;
        h += "<td" + (vrai ? ' style="color:var(--viz-ok);font-weight:600"' :
                      faux ? ' style="color:var(--viz-bad);font-weight:600"' : "") +
             "><code>" + v + "</code></td>";
      });
      h += "</tr>";
    });
    tab.innerHTML = h + "</tbody></table>";
  }

  function init() {
    var a = algo();
    st = a.init(); lignes = [a.row(st)]; fini = false;
    render();
    msg.textContent = a.intro + " L'invariant est vrai des l'initialisation.";
  }
  function step() {
    var a = algo();
    if (!st) { init(); return; }
    if (fini) return;
    if (!a.cond(st)) {
      fini = true;
      msg.textContent = "La condition de boucle est fausse : " + a.fin(st) +
        " L'invariant, combine a la negation de la condition, donne la postcondition.";
      return;
    }
    a.step(st); lignes.push(a.row(st)); render();
    msg.textContent = "L'invariant est preserve (conservation) et le variant a strictement " +
                      "diminue (terminaison).";
  }
  document.getElementById("iv-init").onclick = init;
  document.getElementById("iv-step").onclick = step;
  document.getElementById("iv-all").onclick = function () {
    if (!st) init();
    var g = 0;
    while (!fini && g++ < 100) step();
  };
  document.getElementById("iv-a").onchange = init;
  init();
})();
</script>

<h3>Complexite : rappels et definitions</h3>
<div class="box def"><span class="box-title">Notations de Landau</span>
<p>Pour deux fonctions \(f, g : \mathbb{N} \to \mathbb{R}_+^*\) :</p>
<ul>
<li>\(f = O(g)\) s'il existe \(C &gt; 0\) et \(n_0\) tels que \(f(n) \le C g(n)\) pour tout
\(n \ge n_0\) : \(g\) est une <em>majoration</em> ;</li>
<li>\(f = \Omega(g)\) si \(g = O(f)\) : \(g\) est une <em>minoration</em> ;</li>
<li>\(f = \Theta(g)\) si \(f = O(g)\) et \(f = \Omega(g)\) : \(f\) et \(g\) ont le
<em>meme ordre de grandeur</em>.</li>
</ul></div>
<table>
<thead><tr><th>Classe</th><th>Nom</th><th>\(n=10^3\)</th><th>\(n=10^6\)</th><th>Exemple</th></tr></thead>
<tbody>
<tr><td>\(\Theta(1)\)</td><td>constante</td><td>1</td><td>1</td><td>acces <code>t[i]</code></td></tr>
<tr><td>\(\Theta(\log n)\)</td><td>logarithmique</td><td>10</td><td>20</td><td>dichotomie</td></tr>
<tr><td>\(\Theta(n)\)</td><td>lineaire</td><td>\(10^3\)</td><td>\(10^6\)</td>
    <td>parcours</td></tr>
<tr><td>\(\Theta(n\log n)\)</td><td>quasi-lineaire</td><td>\(10^4\)</td><td>\(2\cdot10^7\)</td>
    <td>tri fusion</td></tr>
<tr><td>\(\Theta(n^2)\)</td><td>quadratique</td><td>\(10^6\)</td><td>\(10^{12}\)</td>
    <td>tri par selection</td></tr>
<tr><td>\(\Theta(2^n)\)</td><td>exponentielle</td><td>\(10^{301}\)</td><td>&mdash;</td>
    <td>Hanoi, parties</td></tr>
</tbody></table>
<p>A raison de \(10^9\) operations par seconde : un algorithme quadratique traite \(10^6\)
elements en 17 minutes, un algorithme quasi-lineaire en 0,02 seconde. Au-dela de \(n = 50\), un
algorithme exponentiel est inutilisable, quelle que soit la machine.</p>

<div class="box method"><span class="box-title">Methode — calculer une complexite</span>
<ol>
<li>Identifier l'<strong>operation elementaire</strong> pertinente (comparaison, affectation,
appel).</li>
<li>Compter les executions, en fonction de la taille \(n\) de l'entree.</li>
<li>Distinguer meilleur cas, pire cas, cas moyen si necessaire.</li>
<li>Simplifier : ne garder que le terme dominant, sans constante multiplicative.</li>
</ol>
<p>Sommes utiles : \(\sum_{k=1}^{n} k = \frac{n(n+1)}{2} = \Theta(n^2)\),
\(\sum_{k=1}^{n} k^2 = \Theta(n^3)\),
\(\sum_{k=0}^{n} 2^k = 2^{n+1}-1 = \Theta(2^n)\),
\(\sum_{k=1}^{n} \frac1k = \ln n + \gamma + o(1) = \Theta(\log n)\).</p></div>

<div class="keypoints">
<h3>L'essentiel du chapitre</h3>
<ul>
<li>Specifier avant de coder : precondition et postcondition.</li>
<li><strong>Terminaison</strong> : un variant entier positif strictement decroissant. Il majore
aussi le nombre d'iterations.</li>
<li><strong>Correction partielle</strong> : un invariant verifiant initialisation, conservation,
exploitation.</li>
<li>Correction totale = terminaison + correction partielle ; les deux sont independantes.</li>
<li>Un bon invariant, combine a la negation de la condition, doit donner la
postcondition.</li>
<li>Pour le recursif : variant decroissant et recurrence forte.</li>
<li>Le probleme de l'arret est indecidable : aucune methode automatique universelle n'existe.</li>
</ul>
</div>
'''

SECTIONS = [
    ("Specification, terminaison et variant", S1),
    ("Invariants de boucle et correction", S2),
    ("Assertions, verification interactive et complexite", S3),
]

EXO_INTRO = r'''
<p>Ces exercices demandent des <strong>redactions</strong>. Un code juste sans preuve ne vaut
qu'une partie des points dans un sujet de concours : l'enonce d'un invariant precis, suivi des
trois etapes (initialisation, conservation, exploitation), est ce qui est evalue.</p>
'''

E1 = r'''
<p>Pour chaque boucle, donner un variant et en deduire une majoration du nombre
d'iterations.</p>
<pre><code class="language-python">a) i = 0
   while i &lt; n: i += 1

b) i = n
   while i &gt; 1: i //= 2

c) g, d = 0, n - 1
   while g &lt; d: g += 1; d -= 1

d) i, j = 0, n - 1
   while i &lt; j:
       if t[i] &lt; t[j]: i += 1
       else: j -= 1

e) x = n
   while x != 1:
       x = x // 2 if x % 2 == 0 else 3*x + 1</code></pre>
'''

C1 = r'''
<table>
<thead><tr><th></th><th>Variant</th><th>Decroissance</th><th>Nombre d'iterations</th></tr></thead>
<tbody>
<tr><td>a</td><td>\(n - i\)</td><td>\(-1\) par tour</td><td>exactement \(n\)</td></tr>
<tr><td>b</td><td>\(i\)</td><td>divise par 2</td>
    <td>\(\lfloor\log_2 n\rfloor\), soit \(\Theta(\log n)\)</td></tr>
<tr><td>c</td><td>\(d - g\)</td><td>\(-2\) par tour</td><td>\(\lceil n/2 \rceil\)</td></tr>
<tr><td>d</td><td>\(j - i\)</td><td>\(-1\) par tour (dans les deux branches)</td>
    <td>au plus \(n-1\)</td></tr>
<tr><td>e</td><td><strong>aucun connu</strong></td><td>&mdash;</td>
    <td>conjecture de Collatz : indetermine</td></tr>
</tbody></table>
<p>Le cas (d) merite attention : la boucle comporte deux branches, et il faut verifier que le
variant decroit dans <em>chacune</em>. Ici <code>i += 1</code> comme <code>j -= 1</code>
diminuent \(j - i\) de 1 : c'est bien un variant.</p>
<p>Le cas (b) illustre le lien direct entre variant et complexite : un variant divise par 2
donne un nombre logarithmique d'iterations.</p>
'''

E2 = r'''
<p>On considere :</p>
<pre><code class="language-python">def somme_carres(n):
    """Precondition : n &gt;= 0. Postcondition : renvoie la somme des k^2 pour k de 1 a n."""
    s, k = 0, 1
    while k &lt;= n:
        s += k * k
        k += 1
    return s</code></pre>
<ol>
<li>Prouver la terminaison.</li>
<li>Enoncer un invariant et prouver la correction totale.</li>
<li>Verifier que \(s = \frac{n(n+1)(2n+1)}{6}\) a la sortie.</li>
<li>Que devient la preuve si l'on remplace <code>k &lt;= n</code> par <code>k &lt; n</code> ?</li>
</ol>
'''

C2 = r'''
<p><strong>1. Terminaison.</strong> Variant \(V = n - k + 1\). C'est un entier, positif tant que
la condition \(k \le n\) est vraie, et il decroit de 1 a chaque tour (<code>k += 1</code>). La
boucle effectue donc exactement \(n\) iterations.</p>

<p><strong>2. Invariant.</strong> \(P\) : « <em>\(s = \sum_{j=1}^{k-1} j^2\) et \(1 \le k \le
n+1\)</em> ».</p>
<ul>
<li><em>Initialisation</em> : \(k = 1\) et \(s = 0 = \sum_{j=1}^{0} j^2\) (somme vide). Vrai.</li>
<li><em>Conservation</em> : supposons \(P\) vraie et \(k \le n\). Apres le corps,
\(s' = s + k^2 = \sum_{j=1}^{k-1} j^2 + k^2 = \sum_{j=1}^{k} j^2\) et \(k' = k+1\), donc
\(s' = \sum_{j=1}^{k'-1} j^2\). De plus \(k' = k+1 \le n+1\). \(P\) est preservee.</li>
<li><em>Exploitation</em> : a la sortie, \(k &gt; n\) et \(k \le n+1\), donc \(k = n+1\).
L'invariant donne \(s = \sum_{j=1}^{n} j^2\), qui est la postcondition.</li>
</ul>
<p>La fonction est totalement correcte, en \(\Theta(n)\).</p>

<p><strong>3.</strong> Par recurrence : la formule est vraie pour \(n=0\) (les deux membres sont
nuls) et
\[ \frac{n(n+1)(2n+1)}{6} + (n+1)^2 = \frac{(n+1)\bigl(n(2n+1) + 6(n+1)\bigr)}{6}
  = \frac{(n+1)(2n^2+7n+6)}{6} = \frac{(n+1)(n+2)(2n+3)}{6}, \]
qui est bien la formule au rang \(n+1\).</p>
<pre><code class="language-python">for n in range(200):
    assert somme_carres(n) == n*(n+1)*(2*n+1) // 6</code></pre>

<p><strong>4.</strong> Avec <code>k &lt; n</code>, la boucle s'arrete des que \(k = n\) : le terme
\(n^2\) n'est jamais ajoute. L'invariant reste vrai (il ne depend pas de la condition), mais
l'exploitation change : a la sortie \(k = n\), donc \(s = \sum_{j=1}^{n-1} j^2\). La
postcondition <strong>n'est plus verifiee</strong> : c'est l'erreur classique du « decalage de
un » (<em>off-by-one</em>). C'est precisement l'etape d'exploitation qui la revele.</p>
'''

E3 = r'''
<p>Le tri par selection.</p>
<pre><code class="language-python">def tri_selection(t):
    n = len(t)
    for i in range(n - 1):
        imin = i
        for j in range(i + 1, n):
            if t[j] &lt; t[imin]:
                imin = j
        t[i], t[imin] = t[imin], t[i]</code></pre>
<ol>
<li>Enoncer l'invariant de la boucle interne et prouver qu'elle calcule bien l'indice du
minimum.</li>
<li>Enoncer l'invariant de la boucle externe.</li>
<li>Rediger la preuve complete de correction totale.</li>
<li>En deduire la complexite exacte en nombre de comparaisons.</li>
</ol>
'''

C3 = r'''
<p><strong>1. Boucle interne.</strong> Invariant \(Q_j\) : « <em>\(t[\texttt{imin}] =
\min(t[i..j-1])\) et \(i \le \texttt{imin} &lt; j\)</em> ».</p>
<ul>
<li><em>Initialisation</em> (\(j = i+1\)) : \(\texttt{imin} = i\) et
\(t[i] = \min(t[i..i])\). Vrai.</li>
<li><em>Conservation</em> : si \(t[j] &lt; t[\texttt{imin}]\), on pose \(\texttt{imin} = j\) et
alors \(t[\texttt{imin}] = t[j] = \min(t[i..j])\) ; sinon \(t[\texttt{imin}] \le t[j]\) reste le
minimum de \(t[i..j]\). Dans les deux cas \(Q_{j+1}\) est vraie.</li>
<li><em>Exploitation</em> : a la sortie \(j = n\), donc \(t[\texttt{imin}] = \min(t[i..n-1])\).</li>
</ul>
<p>La boucle interne est un <code>for</code> sur un <code>range</code> fini : elle termine.</p>

<p><strong>2. Boucle externe.</strong> Invariant \(P_i\) : « <em>\(t[0..i-1]\) est triee par
ordre croissant, contient les \(i\) plus petits elements de la liste initiale, et \(t\) est une
permutation de sa valeur initiale</em> ».</p>

<p><strong>3. Preuve complete.</strong></p>
<ul>
<li><em>Initialisation</em> (\(i=0\)) : \(t[0..-1]\) est vide, donc triee et contenant les 0 plus
petits elements ; \(t\) est inchangee, donc permutation d'elle-meme. \(P_0\) est vraie.</li>
<li><em>Conservation</em> : supposons \(P_i\) vraie. La boucle interne place dans
\(\texttt{imin}\) l'indice du minimum de \(t[i..n-1]\) (question 1). L'echange
\(t[i] \leftrightarrow t[\texttt{imin}]\) place ce minimum en position \(i\) : c'est une
transposition, donc \(t\) reste une permutation de sa valeur initiale.
<br>De plus, par \(P_i\), \(t[0..i-1]\) contient les \(i\) plus petits elements ; le minimum de
ce qui reste est donc le \((i+1)\)-ieme plus petit, et il est superieur ou egal a tous les
elements de \(t[0..i-1]\). Ainsi \(t[0..i]\) est triee et contient les \(i+1\) plus petits
elements : \(P_{i+1}\) est vraie.</li>
<li><em>Exploitation</em> : a la sortie, \(i = n-1\). \(P_{n-1}\) donne que \(t[0..n-2]\) est
triee et contient les \(n-1\) plus petits elements ; le dernier element restant est donc le plus
grand, et \(t\) tout entiere est triee. C'est la postcondition.</li>
</ul>
<p><em>Terminaison</em> : les deux boucles sont des <code>for</code> sur des <code>range</code>
finis. L'algorithme est totalement correct.</p>

<p><strong>4. Complexite.</strong> Pour chaque \(i\) de 0 a \(n-2\), la boucle interne effectue
\(n-1-i\) comparaisons. Total :
\[ \sum_{i=0}^{n-2}(n-1-i) = \sum_{k=1}^{n-1} k = \frac{n(n-1)}{2}. \]
C'est <strong>exact et independant de l'entree</strong> : le tri par selection n'a ni meilleur ni
pire cas en nombre de comparaisons. En revanche il effectue au plus \(n-1\) echanges.</p>
'''

E4 = r'''
<p>Recherche dichotomique.</p>
<pre><code class="language-python">def dichotomie(t, v):
    g, d = 0, len(t) - 1
    while g &lt;= d:
        m = (g + d) // 2
        if t[m] == v: return m
        if t[m] &lt; v: g = m + 1
        else: d = m - 1
    return -1</code></pre>
<ol>
<li>Preciser la precondition et la postcondition.</li>
<li>Prouver la terminaison, et majorer le nombre d'iterations.</li>
<li>Prouver la correction. Ou intervient exactement l'hypothese « \(t\) est triee » ?</li>
<li>Montrer qu'ecrire <code>g = m</code> au lieu de <code>g = m + 1</code> detruit la
terminaison.</li>
</ol>
'''

C4 = r'''
<p><strong>1. Specification.</strong></p>
<ul>
<li><em>Precondition</em> : \(t\) est une liste triee par ordre croissant.</li>
<li><em>Postcondition</em> : la fonction renvoie un indice \(i\) tel que \(t[i] = v\) si \(v\)
appartient a \(t\), et \(-1\) sinon.</li>
</ul>

<p><strong>2. Terminaison.</strong> Variant \(V = d - g + 1\) (taille de l'intervalle). C'est un
entier, positif tant que \(g \le d\). Avec \(m = \lfloor (g+d)/2 \rfloor\), on a
\(g \le m \le d\). Deux cas :</p>
<ul>
<li>\(g \leftarrow m+1\) : \(V' = d - m \le d - g &lt; V\) ;</li>
<li>\(d \leftarrow m-1\) : \(V' = m - g \le d - g &lt; V\).</li>
</ul>
<p>Decroissance stricte dans les deux cas. De plus \(V' \le \lceil V/2 \rceil\) : le nombre
d'iterations est \(\le \lfloor\log_2 n\rfloor + 1\).</p>

<p><strong>3. Correction.</strong> Invariant \(P\) : « <em>si \(v\) figure dans \(t\), alors
\(v\) figure dans \(t[g..d]\)</em> ».</p>
<ul>
<li><em>Initialisation</em> : \(t[0..n-1] = t\). Vrai.</li>
<li><em>Conservation</em> : supposons \(t[m] &lt; v\). <strong>Comme \(t\) est triee</strong>,
pour tout \(i \le m\) on a \(t[i] \le t[m] &lt; v\), donc \(t[i] \ne v\). Aucun indice de
\([g, m]\) ne convient : si \(v\) est dans \(t[g..d]\), il est dans \(t[m+1..d]\), ce qui est
exactement le nouvel intervalle. Le cas \(t[m] &gt; v\) est symetrique.</li>
<li><em>Exploitation</em> : deux sorties possibles. Si \(t[m] = v\), on renvoie \(m\) : correct.
Si \(g &gt; d\), l'intervalle est vide ; l'invariant dit que si \(v\) etait present, il serait
dans un intervalle vide, ce qui est absurde : \(v\) est absent, et \(-1\) est correct.</li>
</ul>
<p><strong>L'hypothese de tri intervient uniquement dans la conservation</strong>, pour affirmer
que tous les elements a gauche de \(m\) sont \(\le t[m]\). Sans elle, l'invariant n'est pas
preserve et l'algorithme peut conclure a tort a l'absence (voir chapitre 13, exercice 2).</p>

<p><strong>4.</strong> Avec <code>g = m</code>, prenons \(g = 0\) et \(d = 1\) avec
\(t[0] &lt; v\). Alors \(m = \lfloor 1/2 \rfloor = 0\), et l'on pose \(g = m = 0\) : l'etat
\((g,d) = (0,1)\) est inchange. Le variant \(d - g + 1 = 2\) ne decroit pas : la boucle est
<strong>infinie</strong>. C'est le bug le plus frequent dans une dichotomie ecrite a la main, et
il n'est visible que sur les intervalles de taille 2.</p>
<pre><code class="language-python">def dichotomie_buguee(t, v, max_tours=20):
    g, d, tours = 0, len(t) - 1, 0
    while g &lt;= d and tours &lt; max_tours:
        tours += 1
        m = (g + d) // 2
        if t[m] == v: return m, tours
        if t[m] &lt; v: g = m          # BUG
        else: d = m - 1
    return -1, tours

print(dichotomie_buguee([1, 3], 3))    # (-1, 20) : le garde-fou a du intervenir</code></pre>
'''

E5 = r'''
<p>Preuve de fonctions recursives.</p>
<ol>
<li>Prouver la correction totale de la puissance rapide recursive.</li>
<li>Prouver la correction totale du tri fusion.</li>
<li>Prouver que <code>hanoi(n)</code> effectue \(2^n - 1\) deplacements et produit une solution
valide.</li>
<li>Que se passe-t-il si l'on oublie un cas de base ?</li>
</ol>
'''

C5 = r'''
<p><strong>1. Puissance rapide.</strong></p>
<pre><code class="language-python">def puissance(x, n):
    if n == 0: return 1
    if n % 2 == 0:
        y = puissance(x, n // 2)
        return y * y
    return x * puissance(x, n - 1)</code></pre>
<p><em>Terminaison</em> : variant \(n \in \mathbb{N}\). Cas pair : l'appel porte sur \(n/2 &lt; n\)
(car \(n \ge 2\)). Cas impair : sur \(n - 1 &lt; n\). Le cas de base \(n=0\) est atteint.</p>
<p><em>Correction</em> : recurrence forte sur \(n\). Base : \(n=0\) renvoie \(1 = x^0\).
Heredite : soit \(n \ge 1\) ; si \(n = 2p\), l'hypothese donne \(y = x^p\) et la fonction renvoie
\(y^2 = x^{2p} = x^n\) ; si \(n\) est impair, elle renvoie \(x \cdot x^{n-1} = x^n\).</p>

<p><strong>2. Tri fusion.</strong></p>
<p><em>Terminaison</em> : variant \(\mathrm{len}(t)\). Pour \(\mathrm{len}(t) \ge 2\), on a
\(m = \lfloor \mathrm{len}(t)/2 \rfloor\) avec \(1 \le m &lt; \mathrm{len}(t)\), donc les deux
tranches sont strictement plus courtes et non vides. Le cas de base \(\mathrm{len}(t) \le 1\) est
atteint.</p>
<p><em>Correction</em> : recurrence forte sur \(\mathrm{len}(t)\). Base : une liste de 0 ou 1
element est triee. Heredite : par hypothese, les deux appels renvoient des listes triees
contenant respectivement les elements de \(t[:m]\) et \(t[m:]\) ; on a prouve (chapitre 12) que
<code>fusion</code> renvoie une liste triee contenant exactement leurs elements reunis. C'est donc
une permutation triee de \(t\).</p>

<p><strong>3. Hanoi.</strong> <em>Terminaison</em> : variant \(n\), qui decroit de 1 a chaque
appel ; base \(n = 0\).</p>
<p><em>Nombre de deplacements</em> : \(T(n) = 2T(n-1) + 1\), \(T(0)=0\), d'ou \(T(n) = 2^n-1\)
(voir chapitre 14).</p>
<p><em>Validite</em> : par recurrence forte sur \(n\). On montre la propriete plus forte :
« <em>l'appel <code>hanoi(n, a, c, b)</code> transfere les \(n\) plus petits disques de \(a\) vers
\(c\), sans jamais poser un disque sur un plus petit, en supposant que \(a\), \(b\), \(c\) ne
contiennent que des disques plus grands que ces \(n\)-la</em> ». Base \(n=0\) : rien a faire.
Heredite : le premier appel transfere les \(n-1\) plus petits de \(a\) vers \(b\) (hypothese
applicable car ils sont tous plus petits que le \(n\)-ieme, qui n'a pas bouge) ; le \(n\)-ieme
disque va alors sur \(c\), qui ne contient que des disques plus grands ; le second appel ramene
les \(n-1\) de \(b\) vers \(c\), au-dessus du \(n\)-ieme qui est plus grand. Aucune regle n'est
violee.</p>

<p><strong>4.</strong> Sans cas de base, la recursion est infinie : Python leve
<code>RecursionError</code> apres 1000 appels. Plus subtil : un cas de base <em>incomplet</em>
(par exemple <code>if n == 0</code> pour une fonction appelee avec \(n\) decroissant de 2 en 2
depuis un impair) provoque la meme erreur, mais seulement pour certaines entrees — bug bien plus
difficile a detecter. C'est pourquoi on ecrit <code>if n &lt;= 0</code> plutot que
<code>if n == 0</code> chaque fois que c'est semantiquement acceptable.</p>
'''

E6 = r'''
<p>Trouver le bon invariant.</p>
<p>Pour chacune de ces fonctions, enoncer un invariant permettant de prouver la
postcondition indiquee.</p>
<pre><code class="language-python">a) def inverse(t):        # postcondition : t est renversee
       g, d = 0, len(t) - 1
       while g &lt; d:
           t[g], t[d] = t[d], t[g]; g += 1; d -= 1

b) def compte(t, v):      # postcondition : renvoie le nombre d'occurrences de v
       c, i = 0, 0
       while i &lt; len(t):
           if t[i] == v: c += 1
           i += 1
       return c

c) def horner(P, x):      # postcondition : renvoie P(x), P = [a0,...,an]
       v = 0
       for a in reversed(P):
           v = v * x + a
       return v

d) def somme_max(t):      # postcondition : somme maximale d'un segment (Kadane)
       m = M = t[0]
       for j in range(1, len(t)):
           m = t[j] + max(0, m)
           M = max(M, m)
       return M</code></pre>
'''

C6 = r'''
<p><strong>a) Renversement.</strong> Invariant : « <em>\(t[0..g-1]\) et \(t[d+1..n-1]\) sont deja
echanges (ils contiennent respectivement la fin et le debut de la liste initiale, dans le bon
ordre), et \(t[g..d]\) est inchangee ; de plus \(g + d = n - 1\)</em> ».</p>
<p>A la sortie, \(g \ge d\), donc la zone centrale contient au plus un element (qui est son propre
symetrique) : la liste entiere est renversee. Variant : \(d - g\), qui decroit de 2.</p>

<p><strong>b) Comptage.</strong> Invariant : « <em>\(c = \mathrm{card}\{k &lt; i \mid t[k] = v\}\)
et \(0 \le i \le n\)</em> ».</p>
<ul>
<li><em>Initialisation</em> : \(i = 0\), \(c = 0\), l'ensemble est vide. Vrai.</li>
<li><em>Conservation</em> : le corps incremente \(c\) exactement lorsque \(t[i] = v\), c'est-a-dire
lorsque l'ensemble gagne l'element \(i\).</li>
<li><em>Exploitation</em> : \(i = n\), donc \(c\) compte toutes les occurrences.</li>
</ul>

<p><strong>c) Horner.</strong> Notons \(P = [a_0, \dots, a_n]\) et indexons les tours par
\(k = n, n-1, \dots, 0\) (les coefficients sont parcourus a l'envers). Invariant apres traitement
de \(a_k\) : « <em>\(v = \sum_{i=k}^{n} a_i x^{i-k}\)</em> ».</p>
<ul>
<li><em>Initialisation</em> : avant le premier tour, \(v = 0\), somme vide. Vrai (avec
\(k = n+1\)).</li>
<li><em>Conservation</em> : le tour calcule \(v' = vx + a_k\), soit
\(v' = x\sum_{i=k+1}^{n} a_i x^{i-k-1} + a_k = \sum_{i=k+1}^{n} a_i x^{i-k} + a_k
= \sum_{i=k}^{n} a_i x^{i-k}\). Preserve.</li>
<li><em>Exploitation</em> : apres le dernier tour \(k = 0\), donc
\(v = \sum_{i=0}^{n} a_i x^{i} = P(x)\).</li>
</ul>
<p>Le schema de Horner effectue \(n\) multiplications et \(n\) additions, ce qui est optimal.</p>

<p><strong>d) Kadane.</strong> Invariant avant le tour \(j\) :
« <em>\(m = \max_{i \le j-1} \sum_{k=i}^{j-1} t_k\) (meilleure somme d'un segment finissant en
\(j-1\)) et \(M = \max_{i \le l \le j-1} \sum_{k=i}^{l} t_k\) (meilleure somme d'un segment
inclus dans \([0, j-1]\))</em> ».</p>
<ul>
<li><em>Initialisation</em> : \(j = 1\), \(m = M = t_0\). Les deux maxima sur les segments inclus
dans \([0,0]\) valent \(t_0\). Vrai.</li>
<li><em>Conservation</em> : un segment finissant en \(j\) est soit \(\{j\}\) seul, soit un segment
finissant en \(j-1\) prolonge. D'ou \(m' = t_j + \max(0, m)\), qui est bien le nouveau \(m\).
Puis \(M' = \max(M, m')\) etend le maximum aux segments finissant en \(j\).</li>
<li><em>Exploitation</em> : \(j = n\), donc \(M\) est le maximum sur tous les segments non
vides.</li>
</ul>
<p>Complexite \(\Theta(n)\) en temps, \(\Theta(1)\) en espace : optimal.</p>
'''

E7 = r'''
<p>Complexite.</p>
<ol>
<li>Donner la complexite de chacun de ces fragments, en fonction de \(n\).</li>
<pre><code class="language-python">a) for i in range(n):
       for j in range(n): x += 1

b) for i in range(n):
       for j in range(i): x += 1

c) i = n
   while i &gt; 0: i //= 2

d) for i in range(n):
       j = n
       while j &gt; 0: j //= 2

e) for i in range(n):
       for j in range(i, n):
           for k in range(j, n): x += 1

f) def f(n):
       if n &lt;= 1: return 1
       return f(n-1) + f(n-1)</code></pre>
<li>Pour (b) et (e), donner le nombre exact d'executions.</li>
<li>Classer ces complexites par ordre croissant.</li>
</ol>
'''

C7 = r'''
<table>
<thead><tr><th></th><th>Complexite</th><th>Justification</th></tr></thead>
<tbody>
<tr><td>a</td><td>\(\Theta(n^2)\)</td><td>\(n \times n\) executions</td></tr>
<tr><td>b</td><td>\(\Theta(n^2)\)</td><td>\(\sum_{i=0}^{n-1} i = \frac{n(n-1)}{2}\)</td></tr>
<tr><td>c</td><td>\(\Theta(\log n)\)</td><td>le variant est divise par 2</td></tr>
<tr><td>d</td><td>\(\Theta(n\log n)\)</td><td>\(n\) fois une boucle logarithmique</td></tr>
<tr><td>e</td><td>\(\Theta(n^3)\)</td><td>voir le calcul exact ci-dessous</td></tr>
<tr><td>f</td><td>\(\Theta(2^n)\)</td><td>\(T(n) = 2T(n-1)+1\), donc \(T(n) = 2^n - 1\)</td></tr>
</tbody></table>

<p><strong>2. Calculs exacts.</strong></p>
<p>Pour (b) : \(\displaystyle\sum_{i=0}^{n-1} i = \frac{n(n-1)}{2}\).</p>
<p>Pour (e), le nombre d'executions est le nombre de triplets \((i,j,k)\) avec
\(0 \le i \le j \le k \le n-1\), c'est-a-dire le nombre de combinaisons avec repetition de 3
elements parmi \(n\) :
\[ \binom{n+2}{3} = \frac{n(n+1)(n+2)}{6} = \Theta(n^3). \]</p>
<pre><code class="language-python">def compte_e(n):
    x = 0
    for i in range(n):
        for j in range(i, n):
            for k in range(j, n):
                x += 1
    return x

from math import comb
for n in range(1, 30):
    assert compte_e(n) == comb(n + 2, 3)
print("formule verifiee")</code></pre>

<p><strong>3. Classement croissant :</strong></p>
<p>\[ \underbrace{\Theta(\log n)}_{(c)} \;&lt;\; \underbrace{\Theta(n\log n)}_{(d)}
   \;&lt;\; \underbrace{\Theta(n^2)}_{(a),(b)} \;&lt;\; \underbrace{\Theta(n^3)}_{(e)}
   \;&lt;\; \underbrace{\Theta(2^n)}_{(f)}. \]</p>
<p>Noter que (a) et (b) sont dans la meme classe \(\Theta(n^2)\) bien que (b) fasse deux fois
moins de travail : la notation \(\Theta\) ignore les constantes multiplicatives. C'est une
information a ne pas negliger en pratique, mais qui ne change pas l'ordre de grandeur.</p>
'''

E8 = r'''
<p><em>Type concours.</em> On considere l'algorithme de <strong>calcul de la mediane</strong> par
partition (quickselect), et l'on veut prouver sa correction totale.</p>
<pre><code class="language-python">def selection(t, k):
    """Precondition : 0 &lt;= k &lt; len(t). Postcondition : renvoie sorted(t)[k]."""
    u = t[:]
    g, d = 0, len(u) - 1
    while g &lt; d:
        p = partition(u, g, d)
        if k == p: return u[p]
        if k &lt; p: d = p - 1
        else: g = p + 1
    return u[g]</code></pre>
<ol>
<li>Specifier precisement ce que doit garantir <code>partition</code>. L'ecrire et prouver sa
correction par un invariant.</li>
<li>Prouver la terminaison de <code>selection</code>.</li>
<li>Enoncer et prouver l'invariant de <code>selection</code>.</li>
<li>Analyser la complexite en moyenne.</li>
</ol>
'''

C8 = r'''
<p><strong>1. Specification de <code>partition</code>.</strong></p>
<ul>
<li><em>Precondition</em> : \(0 \le g \le d &lt; \mathrm{len}(u)\).</li>
<li><em>Postcondition</em> : renvoie \(p \in [g, d]\) tel que, apres l'appel,
\(u[i] \le u[p]\) pour tout \(i \in [g, p]\) et \(u[i] &gt; u[p]\) pour tout
\(i \in [p+1, d]\) ; de plus \(u[g..d]\) est une permutation de sa valeur d'entree et
\(u\) est inchangee hors de \([g,d]\).</li>
</ul>
<pre><code class="language-python">import random

def partition(u, g, d):
    """Schema de Lomuto avec pivot aleatoire."""
    r = random.randint(g, d)
    u[r], u[d] = u[d], u[r]
    pivot = u[d]
    i = g
    for j in range(g, d):
        if u[j] &lt;= pivot:
            u[i], u[j] = u[j], u[i]
            i += 1
    u[i], u[d] = u[d], u[i]
    return i</code></pre>
<p><em>Invariant de la boucle</em> \(j\) : « <em>\(u[g..i-1] \le \text{pivot}\),
\(u[i..j-1] &gt; \text{pivot}\), \(u[d] = \text{pivot}\), et \(u[g..d]\) est une permutation de
sa valeur initiale</em> ».</p>
<ul>
<li><em>Initialisation</em> : \(i = j = g\), les deux zones sont vides. Vrai.</li>
<li><em>Conservation</em> : si \(u[j] \le \text{pivot}\), on echange \(u[i]\) et \(u[j]\) : la
valeur \(u[j]\) rejoint la zone des « \(\le\) » qui s'agrandit, et l'ancienne \(u[i]\) (qui etait
\(&gt;\) pivot, ou est \(u[j]\) si \(i=j\)) rejoint la zone des « \(&gt;\) ». Sinon on ne fait
rien et la zone des « \(&gt;\) » s'agrandit d'elle-meme. Dans les deux cas les echanges sont des
transpositions, donc la permutation est preservee.</li>
<li><em>Exploitation</em> : \(j = d\), donc \(u[g..i-1] \le \text{pivot} &lt; u[i..d-1]\).
L'echange final place le pivot en position \(i\), ce qui etablit la postcondition avec
\(p = i\).</li>
</ul>
<p>Complexite : \(\Theta(d - g)\) comparaisons.</p>

<p><strong>2. Terminaison de <code>selection</code>.</strong> Variant \(V = d - g\), entier
positif tant que \(g &lt; d\). Apres un tour, soit on renvoie, soit :</p>
<ul>
<li>\(d \leftarrow p - 1\) avec \(p \ge g\), donc \(V' = p-1-g \le d-1-g &lt; V\) ;</li>
<li>\(g \leftarrow p + 1\) avec \(p \le d\), donc \(V' = d-p-1 \le d-g-1 &lt; V\).</li>
</ul>
<p>Decroissance stricte : la boucle termine.</p>

<p><strong>3. Invariant.</strong> \(P\) : « <em>\(0 \le g \le k \le d &lt; \mathrm{len}(u)\), et
le \(k\)-ieme plus petit element de \(u\) (tout entier) se trouve dans \(u[g..d]\) ; plus
precisement, \(\mathrm{sorted}(u)[k] = \mathrm{sorted}(u[g..d])[k-g]\)</em> ».</p>
<ul>
<li><em>Initialisation</em> : \(g=0\), \(d=n-1\), la propriete est triviale.</li>
<li><em>Conservation</em> : apres <code>partition</code>, on sait que \(u[p]\) est a sa place
definitive dans le tri de \(u[g..d]\) : tous les elements a sa gauche lui sont inferieurs ou
egaux, tous ceux a sa droite lui sont superieurs. Donc :
<ul>
<li>si \(k = p\), \(u[p]\) est le \(k\)-ieme plus petit : on renvoie, correct ;</li>
<li>si \(k &lt; p\), le \(k\)-ieme plus petit est parmi \(u[g..p-1]\) (il y a exactement \(p-g\)
elements \(\le u[p]\) a gauche), donc \(d \leftarrow p-1\) preserve \(P\) ;</li>
<li>si \(k &gt; p\), symetriquement, \(g \leftarrow p+1\) preserve \(P\).</li>
</ul></li>
<li><em>Exploitation</em> : a la sortie de boucle \(g = d\), et \(P\) impose \(g \le k \le d\),
donc \(k = g\) : l'unique element de l'intervalle est le \(k\)-ieme plus petit. On renvoie
\(u[g]\) : correct.</li>
</ul>

<p><strong>4. Complexite en moyenne.</strong> Le pivot etant choisi uniformement, sa position
\(p\) est uniforme sur \([g,d]\). Avec probabilite \(1/2\), le pivot tombe dans le
« quartile central », auquel cas le sous-intervalle conserve a une taille \(\le 3m/4\) ou
\(m = d-g+1\). L'esperance du cout verifie donc
\[ T(m) \le T\!\left(\tfrac{3m}{4}\right) + \Theta(m), \]
d'ou, en deroulant, \(T(m) = \Theta\!\bigl(m\sum_{i\ge0}(3/4)^i\bigr) = \Theta(m)\) : la
serie geometrique converge et le cout est <strong>lineaire en moyenne</strong>.</p>
<p>Au pire (pivots systematiquement extremaux), \(T(n) = n + (n-1) + \cdots = \Theta(n^2)\), mais
avec un pivot aleatoire la probabilite d'un tel scenario est de l'ordre de \(1/n!\).</p>
<p>Il existe un algorithme deterministe en \(\Theta(n)\) au pire (<em>mediane des medianes</em>,
Blum-Floyd-Pratt-Rivest-Tarjan, 1973), fonde sur le choix d'un pivot garantissant une partition
au moins 30/70 ; sa constante est toutefois si grande qu'il est rarement utilise en pratique.</p>
'''

EXOS = [
    {"titre": "Trouver un variant", "diff": 1, "enonce": E1, "corrige": C1},
    {"titre": "Preuve complete d'une somme", "diff": 2, "enonce": E2, "corrige": C2},
    {"titre": "Correction du tri par selection", "diff": 3, "enonce": E3, "corrige": C3},
    {"titre": "Correction de la dichotomie", "diff": 3, "enonce": E4, "corrige": C4},
    {"titre": "Preuves par recurrence (recursivite)", "diff": 3, "enonce": E5, "corrige": C5},
    {"titre": "Trouver le bon invariant", "diff": 3, "enonce": E6, "corrige": C6},
    {"titre": "Calculs de complexite", "diff": 2, "enonce": E7, "corrige": C7},
    {"titre": "Correction totale de quickselect", "diff": 4, "enonce": E8, "corrige": C8},
]
