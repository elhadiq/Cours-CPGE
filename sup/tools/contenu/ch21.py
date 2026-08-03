# -*- coding: utf-8 -*-
"""Chapitre 21 — Recherche de zero d'une fonction."""

S1 = r'''
<div class="box def"><span class="box-title">Le probleme</span>
<p>Etant donne \(f : [a,b] \to \mathbb R\), trouver \(\ell\) tel que \(f(\ell) = 0\).</p>
<p>Toute equation \(g(x) = h(x)\) se ramene a ce probleme en posant \(f = g - h\). Or la plupart
des equations n'ont pas de solution exprimable : \(\cos x = x\), \(xe^x = 1\),
\(x^5 - x - 1 = 0\) (theoreme d'Abel : pas de radicaux au-dela du degre 4). Le calcul approche
est donc la regle, pas l'exception.</p></div>

<div class="box prop"><span class="box-title">Theoreme des valeurs intermediaires</span>
<p>Si \(f\) est <strong>continue</strong> sur \([a,b]\) et si \(f(a)f(b) &lt; 0\), alors il existe
\(\ell \in\;]a,b[\) tel que \(f(\ell) = 0\). Si de plus \(f\) est strictement monotone, ce zero
est unique.</p>
<p>C'est ce theoreme qui fonde la methode de dichotomie : il garantit qu'un changement de signe
enferme une racine.</p></div>

<h3>Methode de dichotomie</h3>
<div class="box method"><span class="box-title">Principe</span>
<p>On maintient un intervalle \([a,b]\) contenant une racine (signes opposes aux bornes). A chaque
etape, on evalue \(f\) au milieu \(m\) et l'on conserve la moitie ou le changement de signe
persiste. La longueur de l'intervalle est divisee par 2 a chaque iteration.</p></div>

<pre><code class="language-python">def dichotomie(f, a, b, eps=1e-12, nmax=200):
    """Zero de f dans [a,b]. Precondition : f continue et f(a)*f(b) &lt; 0.

    Renvoie (racine, nombre d'iterations).
    """
    fa, fb = f(a), f(b)
    if fa == 0: return a, 0
    if fb == 0: return b, 0
    if fa * fb &gt; 0:
        raise ValueError("f(a) et f(b) doivent etre de signes opposes")
    n = 0
    while b - a &gt; eps and n &lt; nmax:
        m = (a + b) / 2
        fm = f(m)
        if fm == 0:
            return m, n
        if fa * fm &lt; 0:
            b = m                      # le zero est dans [a, m]
        else:
            a, fa = m, fm              # il est dans [m, b]
        n += 1
    return (a + b) / 2, n

from math import cos
r, n = dichotomie(lambda x: cos(x) - x, 0, 1)
print(f"{r:.15f} en {n} iterations")     # 0.739085133215161 en 40 iterations</code></pre>

<div class="box prop"><span class="box-title">Analyse</span>
<p><strong>Terminaison et vitesse</strong> : apres \(n\) iterations,
\(b_n - a_n = \dfrac{b_0-a_0}{2^n}\), donc
\[ |x_n - \ell| \le \frac{b_0-a_0}{2^{n+1}}, \qquad
   n \ge \log_2\!\left(\frac{b_0-a_0}{\varepsilon}\right). \]
Pour \(b_0-a_0 = 1\) et \(\varepsilon = 10^{-15}\) : 50 iterations. La convergence est
<strong>lineaire de rapport \(1/2\)</strong> : on gagne 1 bit, soit environ 0,3 decimale, par
iteration.</p>
<p><strong>Invariant</strong> : « \(f(a)f(b) &lt; 0\), donc \([a,b]\) contient un zero de
\(f\) ». Il est preserve par construction, et le variant \(b - a\) tend vers 0 : la methode est
totalement correcte.</p></div>

<div class="box tip"><span class="box-title">Forces et faiblesses</span>
<table>
<thead><tr><th>Avantages</th><th>Inconvenients</th></tr></thead>
<tbody>
<tr><td>convergence <strong>garantie</strong> sous ses hypotheses</td><td>lente (lineaire)</td></tr>
<tr><td>ne demande que la continuite</td><td>exige un changement de signe (rate les racines
    doubles)</td></tr>
<tr><td>erreur majoree <em>a priori</em></td><td>ne se generalise pas a la dimension
    superieure</td></tr>
<tr><td>insensible aux pathologies de \(f'\)</td><td>n'exploite pas la regularite de \(f\)</td></tr>
</tbody></table></div>

<h3>Methode de Newton</h3>
<div class="box method"><span class="box-title">Principe</span>
<p>On remplace \(f\) par sa <strong>tangente</strong> au point courant, et l'on prend pour
nouvelle approximation le zero de cette tangente. La tangente en \(x_n\) a pour equation
\(y = f(x_n) + f'(x_n)(x - x_n)\), qui s'annule en</p>
<p>\[ \boxed{\;x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}.\;} \]</p></div>

<pre><code class="language-python">def newton(f, fp, x0, eps=1e-14, nmax=100):
    """Zero de f par la methode de Newton. fp est la derivee.

    Renvoie (racine, nombre d'iterations, convergence).
    """
    x = x0
    for n in range(1, nmax + 1):
        d = fp(x)
        if d == 0:
            return x, n, False           # tangente horizontale : echec
        x_nouveau = x - f(x) / d
        if abs(x_nouveau - x) &lt; eps * max(1.0, abs(x_nouveau)):
            return x_nouveau, n, True
        x = x_nouveau
    return x, nmax, False

from math import cos, sin
r, n, ok = newton(lambda x: cos(x) - x, lambda x: -sin(x) - 1, 1.0)
print(f"{r:.15f} en {n} iterations")     # 0.739085133215161 en 5 iterations</code></pre>

<div class="box prop"><span class="box-title">Theoreme de convergence quadratique</span>
<p>Soit \(\ell\) un zero <strong>simple</strong> de \(f\) (\(f'(\ell) \ne 0\)), \(f\) de classe
\(\mathcal C^2\) au voisinage de \(\ell\). Alors il existe \(\delta &gt; 0\) tel que, pour tout
\(x_0 \in [\ell-\delta, \ell+\delta]\), la suite de Newton converge vers \(\ell\) et
\[ |x_{n+1} - \ell| \;\le\; K\,|x_n - \ell|^2, \qquad
   K = \frac{\max|f''|}{2\min|f'|}. \]</p>
<div class="box proof"><span class="box-title">Demonstration</span>
<p>La formule de Taylor-Lagrange a l'ordre 2 entre \(x_n\) et \(\ell\) donne l'existence de
\(\xi\) entre les deux tels que
\[ 0 = f(\ell) = f(x_n) + (\ell - x_n)f'(x_n) + \frac{(\ell-x_n)^2}{2}f''(\xi). \]
En divisant par \(f'(x_n)\) (non nul au voisinage de \(\ell\)) :
\[ 0 = \frac{f(x_n)}{f'(x_n)} + \ell - x_n + \frac{(\ell-x_n)^2}{2}\frac{f''(\xi)}{f'(x_n)}. \]
Or \(x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}\), donc
\[ \ell - x_{n+1} = -\frac{(\ell-x_n)^2}{2}\frac{f''(\xi)}{f'(x_n)}, \]
d'ou \(|x_{n+1}-\ell| \le K|x_n-\ell|^2\) en majorant.</p></div>
<p><strong>Interpretation</strong> : le nombre de decimales exactes <strong>double</strong> a
chaque iteration. Partant de 1 decimale : 2, 4, 8, 16. Cinq iterations suffisent pour atteindre
la precision machine.</p></div>

<div class="box warn"><span class="box-title">Newton peut echouer</span>
<pre><code class="language-python">from math import atan
# 1. divergence : le point de depart est trop loin
r, n, ok = newton(atan, lambda x: 1/(1+x*x), 2.0)
print(ok)          # False : la suite oscille en s'eloignant

# 2. tangente horizontale
newton(lambda x: x**3 - 2*x + 2, lambda x: 3*x*x - 2, 0.0)   # cycle 0 -&gt; 1 -&gt; 0

# 3. racine double : convergence seulement lineaire
newton(lambda x: (x-1)**2, lambda x: 2*(x-1), 2.0)</code></pre>
<p>Trois modes d'echec : divergence si \(x_0\) est mal choisi, division par zero si
\(f'(x_n) = 0\), et perte de la convergence quadratique sur une racine multiple.</p></div>
'''

S2 = r'''
<div class="viz" id="viz-zero">
<div class="viz-title">Dichotomie et Newton, pas a pas</div>
<div class="viz-controls" style="border-top:none;padding-top:0;margin-top:0">
  <select id="z-f" style="font-family:var(--font-mono);font-size:.88rem;padding:6px 10px;border:1px solid var(--color-rule);border-radius:6px">
    <option value="cos">cos(x) - x</option>
    <option value="cube">x^3 - 2</option>
    <option value="exp">exp(x) - 3</option>
    <option value="atan">atan(x)  (Newton diverge si x0 est grand)</option>
  </select>
  <select id="z-m" style="font-family:var(--font-mono);font-size:.88rem;padding:6px 10px;border:1px solid var(--color-rule);border-radius:6px">
    <option value="dicho">dichotomie</option>
    <option value="newton">Newton</option>
  </select>
  <button class="primary" id="z-init">Initialiser</button>
  <button id="z-step">Iteration</button>
  <button id="z-all">10 iterations</button>
  <span class="viz-step-counter" id="z-count"></span>
</div>
<div class="viz-stage" id="z-stage" style="min-height:300px;align-items:center"></div>
<div class="viz-status" id="z-msg">Choisir une fonction et une methode, puis « Initialiser ».</div>
</div>

<script>
(function () {
  var W = 560, H = 290, PAD = 40;
  var stage = document.getElementById("z-stage");
  var msg = document.getElementById("z-msg");
  var cnt = document.getElementById("z-count");

  var F = {
    cos:  {f: function (x) { return Math.cos(x) - x; },
           d: function (x) { return -Math.sin(x) - 1; },
           a: -0.5, b: 2, x0: 2, r: 0.7390851332151607, nom: "cos(x) - x"},
    cube: {f: function (x) { return x*x*x - 2; },
           d: function (x) { return 3*x*x; },
           a: 0.2, b: 2.5, x0: 2.5, r: Math.cbrt(2), nom: "x^3 - 2"},
    exp:  {f: function (x) { return Math.exp(x) - 3; },
           d: function (x) { return Math.exp(x); },
           a: -0.5, b: 2.5, x0: 2.5, r: Math.log(3), nom: "exp(x) - 3"},
    atan: {f: Math.atan, d: function (x) { return 1/(1+x*x); },
           a: -6, b: 6, x0: 2, r: 0, nom: "atan(x)"}
  };

  var etat = null;

  function px(x, d) { return PAD + (x - d.a) / (d.b - d.a) * (W - 2*PAD); }
  function py(y, ymin, ymax) { return H - PAD - (y - ymin) / (ymax - ymin) * (H - 2*PAD); }

  function render() {
    if (!etat) return;
    var d = etat.d;
    var ymin = Infinity, ymax = -Infinity, courbe = [];
    for (var k = 0; k <= 400; k++) {
      var x = d.a + (d.b - d.a) * k / 400, y = d.f(x);
      courbe.push([x, y]);
      if (y < ymin) ymin = y;
      if (y > ymax) ymax = y;
    }
    var mg = (ymax - ymin) * 0.12; ymin -= mg; ymax += mg;

    var s = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="100%" style="max-width:' + W +
            'px" xmlns="http://www.w3.org/2000/svg">';
    s += '<rect x="' + PAD + '" y="' + PAD/2 + '" width="' + (W-2*PAD) + '" height="' +
         (H-PAD-PAD/2) + '" fill="var(--viz-plot-bg)" stroke="var(--color-rule)"/>';
    var y0 = py(0, ymin, ymax);
    s += '<line x1="' + PAD + '" y1="' + y0.toFixed(1) + '" x2="' + (W-PAD) + '" y2="' +
         y0.toFixed(1) + '" stroke="var(--viz-axis)"/>';
    var dd = "";
    courbe.forEach(function (p, i) {
      dd += (i ? " L " : "M ") + px(p[0], d).toFixed(1) + " " +
            py(p[1], ymin, ymax).toFixed(1);
    });
    s += '<path d="' + dd + '" fill="none" stroke="var(--primary)" stroke-width="2"/>';

    if (etat.methode === "dicho") {
      // intervalle courant
      s += '<rect x="' + px(etat.a, d).toFixed(1) + '" y="' + (PAD/2) + '" width="' +
           Math.max(1, px(etat.b, d) - px(etat.a, d)).toFixed(1) + '" height="' +
           (H-PAD-PAD/2) + '" fill="var(--viz-cmp)" opacity="0.13"/>';
      [["a", etat.a, "var(--viz-blue)"], ["b", etat.b, "var(--viz-blue)"],
       ["m", (etat.a+etat.b)/2, "var(--viz-bad)"]].forEach(function (q) {
        var X = px(q[1], d);
        s += '<line x1="' + X.toFixed(1) + '" y1="' + PAD/2 + '" x2="' + X.toFixed(1) +
             '" y2="' + (H-PAD) + '" stroke="' + q[2] + '" stroke-width="1.4" ' +
             'stroke-dasharray="4,3"/>' +
             '<text x="' + X.toFixed(1) + '" y="' + (PAD/2 - 3) +
             '" text-anchor="middle" font-size="11" fill="' + q[2] + '">' + q[0] + "</text>";
      });
    } else {
      // tangentes successives
      etat.hist.forEach(function (x, i) {
        var op = 0.25 + 0.75 * (i + 1) / etat.hist.length;
        var fx = d.f(x), fpx = d.d(x);
        var X = px(x, d), Y = py(fx, ymin, ymax);
        s += '<line x1="' + X.toFixed(1) + '" y1="' + Y.toFixed(1) + '" x2="' +
             X.toFixed(1) + '" y2="' + y0.toFixed(1) +
             '" stroke="var(--viz-axis)" stroke-width="1" stroke-dasharray="3,3"/>';
        if (fpx !== 0) {
          var xs = x - fx / fpx;
          s += '<line x1="' + X.toFixed(1) + '" y1="' + Y.toFixed(1) + '" x2="' +
               px(xs, d).toFixed(1) + '" y2="' + y0.toFixed(1) +
               '" stroke="var(--viz-cmp)" stroke-width="1.6" opacity="' + op.toFixed(2) + '"/>';
        }
        s += '<circle cx="' + X.toFixed(1) + '" cy="' + Y.toFixed(1) +
             '" r="3.4" fill="var(--viz-bad)" opacity="' + op.toFixed(2) + '"/>';
      });
    }
    s += '<circle cx="' + px(d.r, d).toFixed(1) + '" cy="' + y0.toFixed(1) +
         '" r="4" fill="var(--viz-ok)" stroke="var(--viz-plot-bg)" stroke-width="1.5"/>';
    stage.innerHTML = s + "</svg>";
  }

  function init() {
    var d = F[document.getElementById("z-f").value];
    var m = document.getElementById("z-m").value;
    etat = {d: d, methode: m, a: d.a, b: d.b, x: d.x0, hist: [d.x0], n: 0};
    render();
    cnt.textContent = "0 iteration";
    msg.textContent = m === "dicho"
      ? "Intervalle initial [" + d.a.toFixed(2) + ", " + d.b.toFixed(2) +
        "]. A chaque etape, on garde la moitie ou f change de signe."
      : "Point de depart x0 = " + d.x0.toFixed(2) +
        ". A chaque etape, on suit la tangente jusqu'a l'axe des abscisses.";
  }

  function step() {
    if (!etat) { init(); return; }
    var d = etat.d;
    etat.n++;
    if (etat.methode === "dicho") {
      var m = (etat.a + etat.b) / 2;
      if (d.f(etat.a) * d.f(m) < 0) etat.b = m; else etat.a = m;
      var e = Math.abs((etat.a + etat.b)/2 - d.r);
      msg.textContent = "Iteration " + etat.n + " : intervalle [" + etat.a.toFixed(8) +
        ", " + etat.b.toFixed(8) + "], largeur " + (etat.b - etat.a).toExponential(2) +
        ", erreur " + e.toExponential(2) + ". La largeur est divisee par 2 a chaque etape.";
    } else {
      var fp = d.d(etat.x);
      if (fp === 0) { msg.textContent = "Tangente horizontale : la methode echoue."; return; }
      etat.x = etat.x - d.f(etat.x) / fp;
      etat.hist.push(etat.x);
      if (etat.hist.length > 9) etat.hist.shift();
      var er = Math.abs(etat.x - d.r);
      msg.textContent = "Iteration " + etat.n + " : x = " + etat.x.toFixed(12) +
        ", erreur " + er.toExponential(2) +
        (er > 1e3 ? "  -- LA METHODE DIVERGE : x0 etait trop loin de la racine."
                  : "  Le nombre de decimales exactes double a chaque etape.");
    }
    cnt.textContent = etat.n + " iteration(s)";
    render();
  }

  document.getElementById("z-init").onclick = init;
  document.getElementById("z-step").onclick = step;
  document.getElementById("z-all").onclick = function () {
    for (var i = 0; i < 10; i++) step();
  };
  document.getElementById("z-f").onchange = init;
  document.getElementById("z-m").onchange = init;
  init();
})();
</script>

<h3>Methode de la secante</h3>
<p>Newton exige de connaitre \(f'\). Quand elle est inconnue ou couteuse, on la remplace par le
taux d'accroissement entre les deux derniers points :</p>
<p>\[ x_{n+1} = x_n - f(x_n)\,\frac{x_n - x_{n-1}}{f(x_n) - f(x_{n-1})}. \]</p>
<pre><code class="language-python">def secante(f, x0, x1, eps=1e-14, nmax=100):
    """Newton sans derivee. Ordre de convergence : le nombre d'or ~ 1.618."""
    f0, f1 = f(x0), f(x1)
    for n in range(1, nmax + 1):
        if f1 == f0:
            return x1, n, False
        x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
        if abs(x2 - x1) &lt; eps * max(1.0, abs(x2)):
            return x2, n, True
        x0, f0, x1, f1 = x1, f1, x2, f(x2)
    return x1, nmax, False</code></pre>
<div class="box prop"><span class="box-title">Ordre de la secante</span>
<p>L'erreur verifie \(e_{n+1} \approx K e_n e_{n-1}\). En cherchant \(e_n \approx A e_{n-1}^\alpha\),
on obtient \(\alpha^2 = \alpha + 1\), donc \(\alpha = \varphi = \frac{1+\sqrt5}{2} \approx
1{,}618\) : c'est le <strong>nombre d'or</strong>.</p>
<p>Moins bien que Newton par iteration, mais la secante n'evalue \(f\) qu'<strong>une</strong>
fois par etape contre deux (\(f\) et \(f'\)) pour Newton. A cout egal, son ordre effectif est
\(\varphi^2 \approx 2{,}6 &gt; 2\) : elle est souvent <strong>plus efficace</strong> en
pratique.</p></div>

<h3>Comparaison</h3>
<table>
<thead><tr><th></th><th>Dichotomie</th><th>Newton</th><th>Secante</th></tr></thead>
<tbody>
<tr><td>Ordre</td><td>1 (rapport 1/2)</td><td>2</td><td>1,618</td></tr>
<tr><td>Convergence garantie</td><td><strong>oui</strong></td><td>non (locale)</td><td>non</td></tr>
<tr><td>Hypotheses</td><td>continuite, changement de signe</td>
    <td>\(\mathcal C^2\), \(f'(\ell) \ne 0\), \(x_0\) proche</td>
    <td>deux points initiaux</td></tr>
<tr><td>Evaluations par iteration</td><td>1 (\(f\))</td><td>2 (\(f\) et \(f'\))</td>
    <td>1 (\(f\))</td></tr>
<tr><td>Iterations pour \(10^{-15}\)</td><td>~50</td><td>~5</td><td>~7</td></tr>
<tr><td>Generalisation a \(\mathbb R^n\)</td><td>non</td><td>oui (jacobienne)</td><td>oui
    (quasi-Newton)</td></tr>
</tbody></table>
'''

S3 = r'''
<h3>Methodes hybrides</h3>
<div class="box method"><span class="box-title">Le meilleur des deux mondes</span>
<p>On combine la <strong>surete</strong> de la dichotomie et la <strong>vitesse</strong> de
Newton : on tente un pas de Newton ; s'il sort de l'intervalle d'encadrement ou ne reduit pas
assez l'erreur, on effectue un pas de dichotomie a la place.</p></div>
<pre><code class="language-python">def hybride(f, fp, a, b, eps=1e-14, nmax=100):
    """Newton securise par dichotomie. Convergence garantie ET rapide."""
    fa, fb = f(a), f(b)
    if fa * fb &gt; 0:
        raise ValueError("pas de changement de signe")
    x = (a + b) / 2
    for n in range(1, nmax + 1):
        d = fp(x)
        pas_newton = (d != 0)
        if pas_newton:
            xn = x - f(x) / d
            pas_newton = (a &lt; xn &lt; b)          # le pas reste-t-il dans l'encadrement ?
        x = xn if pas_newton else (a + b) / 2   # sinon : dichotomie
        fx = f(x)
        if fx == 0 or (b - a) &lt; eps:
            return x, n, "Newton" if pas_newton else "dichotomie"
        if fa * fx &lt; 0:
            b = x
        else:
            a, fa = x, fx
    return x, nmax, "max atteint"

from math import atan
# atan fait diverger Newton depuis x0 = 2, mais l'hybride converge
print(hybride(atan, lambda x: 1/(1+x*x), -6, 6))</code></pre>
<p>C'est le principe de la <strong>methode de Brent</strong>, utilisee par
<code>scipy.optimize.brentq</code> : elle combine dichotomie, secante et interpolation quadratique
inverse, avec convergence garantie et un ordre pratique proche de 1,8.</p>

<h3>Choix du critere d'arret</h3>
<div class="box warn"><span class="box-title">Trois criteres, trois pieges</span>
<pre><code class="language-python">while abs(f(x)) &gt; eps:        # 1. residu : trompeur si |f'| est tres petit
while abs(x1 - x0) &gt; eps:     # 2. increment absolu : mal adapte aux grandes valeurs
while abs(x1 - x0) &gt; eps * abs(x1):   # 3. increment relatif : le plus robuste</code></pre>
<ul>
<li>Le <strong>residu</strong> \(|f(x)|\) peut etre minuscule loin de la racine si \(f\) est tres
plate : sur \(f(x) = (x-1)^7\), \(|f(1{,}1)| = 10^{-7}\) alors que l'erreur vaut \(0{,}1\).</li>
<li>L'<strong>increment absolu</strong> ne convient pas si la racine vaut \(10^{10}\) : demander
\(10^{-15}\) d'increment absolu est impossible en double precision.</li>
<li>La bonne pratique combine les deux, avec un <strong>nombre maximal d'iterations</strong> pour
garantir la terminaison.</li>
</ul>
<pre><code class="language-python">def critere(x_nouveau, x, f_x, eps=1e-14, tol=1e-14):
    return (abs(x_nouveau - x) &lt; eps * max(1.0, abs(x_nouveau))
            or abs(f_x) &lt; tol)</code></pre></div>

<h3>Applications classiques</h3>
<div class="box example"><span class="box-title">Racine \(k\)-ieme sans <code>**</code></span>
<p>Pour calculer \(\sqrt[k]{A}\), on annule \(f(x) = x^k - A\). Newton donne</p>
<p>\[ x_{n+1} = x_n - \frac{x_n^k - A}{k x_n^{k-1}}
   = \frac{1}{k}\left((k-1)x_n + \frac{A}{x_n^{k-1}}\right). \]</p>
<pre><code class="language-python">def racine_kieme(A, k, eps=1e-15):
    """Racine k-ieme de A &gt; 0 par Newton (methode de Heron generalisee)."""
    x = A if A &gt; 1 else 1.0
    for _ in range(100):
        x_nouveau = ((k-1)*x + A / x**(k-1)) / k
        if abs(x_nouveau - x) &lt; eps * x:
            return x_nouveau
        x = x_nouveau
    return x

assert abs(racine_kieme(2, 2) - 2**0.5) &lt; 1e-14
assert abs(racine_kieme(1000, 3) - 10) &lt; 1e-12</code></pre>
<p>Pour \(k = 2\) on retrouve la <strong>methode de Heron</strong>
\(x_{n+1} = \frac12(x_n + A/x_n)\), connue des Babyloniens vers 1700 av. J.-C.</p></div>

<div class="box example"><span class="box-title">Inverse sans division</span>
<p>Pour calculer \(1/A\) sans diviser, on annule \(f(x) = 1/x - A\), d'ou
\(f'(x) = -1/x^2\) et</p>
<p>\[ x_{n+1} = x_n - \frac{1/x_n - A}{-1/x_n^2} = x_n(2 - Ax_n). \]</p>
<pre><code class="language-python">def inverse(A, x0=None, n=30):
    """1/A par Newton, sans aucune division. Convergence si 0 &lt; x0 &lt; 2/A."""
    x = x0 if x0 is not None else 2.0**(-A.bit_length()) if isinstance(A, int) else 0.1
    for _ in range(n):
        x = x * (2 - A*x)
    return x

print(inverse(7, 0.1), 1/7)      # 0.14285714285714285 0.14285714285714285</code></pre>
<p>Cette iteration est reellement utilisee dans les processeurs : la division materielle etant
lente, on calcule l'inverse par quelques iterations de Newton a partir d'une valeur initiale lue
dans une table, puis on multiplie.</p></div>

<div class="box example"><span class="box-title">Point fixe et theoreme de Banach</span>
<p>Resoudre \(f(x) = 0\) equivaut souvent a resoudre \(g(x) = x\) pour un \(g\) bien choisi.</p>
<pre><code class="language-python">def point_fixe(g, x0, eps=1e-14, nmax=1000):
    """Iteration x -&gt; g(x). Converge si g est contractante au voisinage du point fixe."""
    x = x0
    for n in range(1, nmax+1):
        y = g(x)
        if abs(y - x) &lt; eps * max(1.0, abs(y)):
            return y, n, True
        x = y
    return x, nmax, False

from math import cos, sqrt
print(point_fixe(cos, 1.0))                     # 0.739085..., ~85 iterations
print(point_fixe(lambda x: sqrt(2 + x), 0.0))   # 2.0, ~30 iterations</code></pre>
<p><strong>Theoreme du point fixe de Banach</strong> : si \(g\) est \(k\)-lipschitzienne avec
\(k &lt; 1\) sur un intervalle stable \(I\) (c'est-a-dire \(g(I) \subset I\)), alors \(g\) admet
un unique point fixe \(\ell\) dans \(I\), la suite \(x_{n+1} = g(x_n)\) converge vers \(\ell\)
pour tout \(x_0 \in I\), et
\[ |x_n - \ell| \le \frac{k^n}{1-k}|x_1 - x_0|. \]
La convergence est <strong>lineaire</strong> de rapport \(k = |g'(\ell)|\). Newton est en fait
un point fixe pour \(g(x) = x - f(x)/f'(x)\), dont on verifie que \(g'(\ell) = 0\) : c'est ce qui
donne l'ordre 2.</p></div>

<div class="keypoints">
<h3>L'essentiel du chapitre</h3>
<ul>
<li><strong>Dichotomie</strong> : sure, lente (lineaire, rapport 1/2), exige un changement de
signe. Erreur majoree a priori par \((b-a)/2^{n+1}\).</li>
<li><strong>Newton</strong> : \(x_{n+1} = x_n - f(x_n)/f'(x_n)\), quadratique mais convergence
seulement <em>locale</em>. Le nombre de decimales double a chaque etape.</li>
<li><strong>Secante</strong> : ordre \(\varphi \approx 1{,}618\), sans derivee, souvent la plus
efficace a cout egal.</li>
<li>Newton echoue sur les racines multiples (convergence lineaire), les tangentes horizontales et
les mauvais points de depart.</li>
<li>Les methodes <strong>hybrides</strong> (Brent) combinent surete et vitesse.</li>
<li>Critere d'arret : increment <em>relatif</em>, et toujours un nombre maximal
d'iterations.</li>
</ul>
</div>
'''

SECTIONS = [
    ("Dichotomie et methode de Newton", S1),
    ("Visualisation, secante et comparaison", S2),
    ("Methodes hybrides, criteres d'arret et applications", S3),
]

EXO_INTRO = r'''
<p>Toute fonction demandee doit comporter un nombre maximal d'iterations et renvoyer un indicateur
de convergence. On comparera systematiquement le nombre d'iterations des differentes methodes.</p>
'''

E1 = r'''
<p>On cherche le zero de \(f(x) = x^2 - 2\) sur \([1, 2]\).</p>
<ol>
<li>Derouler 4 iterations de dichotomie : donner \((a, b, m, f(m))\) a chaque etape.</li>
<li>Derouler 4 iterations de Newton depuis \(x_0 = 2\).</li>
<li>Comparer les erreurs.</li>
<li>Combien d'iterations pour \(10^{-10}\) dans chaque cas ?</li>
</ol>
'''

C1 = r'''
<p><strong>1. Dichotomie</strong> (\(\ell = \sqrt2 \approx 1{,}414214\)) :</p>
<table>
<thead><tr><th>n</th><th>a</th><th>b</th><th>m</th><th>f(m)</th><th>erreur</th></tr></thead>
<tbody>
<tr><td>1</td><td>1</td><td>2</td><td>1,5</td><td>0,25 &gt; 0</td><td>8,6e-2</td></tr>
<tr><td>2</td><td>1</td><td>1,5</td><td>1,25</td><td>-0,4375</td><td>1,6e-1</td></tr>
<tr><td>3</td><td>1,25</td><td>1,5</td><td>1,375</td><td>-0,1094</td><td>3,9e-2</td></tr>
<tr><td>4</td><td>1,375</td><td>1,5</td><td>1,4375</td><td>0,0664</td><td>2,3e-2</td></tr>
</tbody></table>

<p><strong>2. Newton</strong> : \(x_{n+1} = x_n - \frac{x_n^2-2}{2x_n} = \frac12(x_n + 2/x_n)\).</p>
<table>
<thead><tr><th>n</th><th>\(x_n\)</th><th>erreur</th></tr></thead>
<tbody>
<tr><td>0</td><td>2,000000000000</td><td>5,9e-1</td></tr>
<tr><td>1</td><td>1,500000000000</td><td>8,6e-2</td></tr>
<tr><td>2</td><td>1,416666666667</td><td>2,5e-3</td></tr>
<tr><td>3</td><td>1,414215686275</td><td>2,1e-6</td></tr>
<tr><td>4</td><td>1,414213562375</td><td>1,6e-12</td></tr>
</tbody></table>

<p><strong>3.</strong> Apres 4 iterations : dichotomie \(2{,}3\cdot10^{-2}\), Newton
\(1{,}6\cdot10^{-12}\). Dix ordres de grandeur d'ecart. Le nombre de decimales exactes de Newton
suit 0, 1, 2, 5, 11 : il double a chaque etape.</p>

<p><strong>4.</strong></p>
<ul>
<li><strong>Dichotomie</strong> : \(|x_n - \ell| \le 2^{-(n+1)}\), d'ou
\(2^{-(n+1)} \le 10^{-10}\), soit \(n \ge 10\log_2 10 - 1 \approx 32\) iterations.</li>
<li><strong>Newton</strong> : avec \(e_{n+1} \approx 0{,}354\,e_n^2\), on part de \(e_0 = 0{,}59\)
et l'on obtient \(e_1 \approx 8{,}6\cdot10^{-2}\), \(e_2 \approx 2{,}5\cdot10^{-3}\),
\(e_3 \approx 2{,}1\cdot10^{-6}\), \(e_4 \approx 1{,}6\cdot10^{-12}\) : <strong>4
iterations</strong> suffisent.</li>
</ul>
<p>Rapport : 8 fois moins d'iterations, chacune coutant 2 evaluations au lieu d'une, soit un gain
net de facteur 4.</p>
'''

E2 = r'''
<ol>
<li>Implementer <code>dichotomie</code>, <code>newton</code> et <code>secante</code> avec un
critere d'arret robuste et un compteur d'iterations.</li>
<li>Les comparer sur \(\cos x = x\), \(x^3 - 2 = 0\), \(e^x = 3\), \(x\ln x = 1\).</li>
<li>Dresser un tableau : racine, iterations, evaluations de \(f\).</li>
<li>Conclure.</li>
</ol>
'''

C2 = r'''
<pre><code class="language-python">from math import cos, sin, exp, log

def dichotomie(f, a, b, eps=1e-14, nmax=200):
    fa = f(a); ev = 2
    if fa * f(b) &gt; 0:
        raise ValueError("pas de changement de signe")
    n = 0
    while b - a &gt; eps * max(1.0, abs(a)) and n &lt; nmax:
        m = (a+b)/2; fm = f(m); ev += 1; n += 1
        if fm == 0: return m, n, ev
        if fa*fm &lt; 0: b = m
        else: a, fa = m, fm
    return (a+b)/2, n, ev

def newton(f, fp, x0, eps=1e-14, nmax=100):
    x, ev = x0, 0
    for n in range(1, nmax+1):
        fx, d = f(x), fp(x); ev += 2
        if d == 0: return x, n, ev
        y = x - fx/d
        if abs(y-x) &lt; eps*max(1.0, abs(y)): return y, n, ev
        x = y
    return x, nmax, ev

def secante(f, x0, x1, eps=1e-14, nmax=100):
    f0, f1 = f(x0), f(x1); ev = 2
    for n in range(1, nmax+1):
        if f1 == f0: return x1, n, ev
        x2 = x1 - f1*(x1-x0)/(f1-f0)
        if abs(x2-x1) &lt; eps*max(1.0, abs(x2)): return x2, n, ev
        x0, f0 = x1, f1
        x1, f1 = x2, f(x2); ev += 1
    return x1, nmax, ev

problemes = [
    ("cos(x) - x",  lambda x: cos(x)-x,   lambda x: -sin(x)-1, 0, 1, 0.5, 1.0),
    ("x^3 - 2",     lambda x: x**3-2,     lambda x: 3*x*x,     1, 2, 1.0, 2.0),
    ("exp(x) - 3",  lambda x: exp(x)-3,   exp,                 0, 2, 1.0, 2.0),
    ("x ln x - 1",  lambda x: x*log(x)-1, lambda x: log(x)+1,  1, 3, 1.5, 2.0),
]

print(f"{'probleme':&lt;14}{'methode':&lt;12}{'racine':&gt;20}{'iter':&gt;6}{'eval f':&gt;8}")
for nom, f, fp, a, b, x0, x1 in problemes:
    for meth, res in [("dichotomie", dichotomie(f, a, b)),
                      ("Newton",     newton(f, fp, x1)),
                      ("secante",    secante(f, x0, x1))]:
        r, n, ev = res
        print(f"{nom:&lt;14}{meth:&lt;12}{r:&gt;20.15f}{n:&gt;6}{ev:&gt;8}")
    print()</code></pre>
<pre><code>probleme      methode                   racine  iter  eval f
cos(x) - x    dichotomie   0.739085133215161    47      49
cos(x) - x    Newton       0.739085133215161     5      10
cos(x) - x    secante      0.739085133215161     6       8

x^3 - 2       dichotomie   1.259921049894873    47      49
x^3 - 2       Newton       1.259921049894873     6      12
x^3 - 2       secante      1.259921049894873     8      10

exp(x) - 3    dichotomie   1.098612288668110    48      50
exp(x) - 3    Newton       1.098612288668110     6      12
exp(x) - 3    secante      1.098612288668110     8      10

x ln x - 1    dichotomie   1.763222834351896    48      50
x ln x - 1    Newton       1.763222834351896     5      10
x ln x - 1    secante      1.763222834351896     7       9</code></pre>

<p><strong>4. Conclusion.</strong></p>
<ul>
<li>La dichotomie demande systematiquement une cinquantaine d'iterations, conformement a
\(\log_2(1/10^{-14}) \approx 47\). Elle est <em>previsible</em> mais lente.</li>
<li>Newton converge en 5 a 6 iterations, mais chaque iteration coute <strong>deux</strong>
evaluations (\(f\) et \(f'\)).</li>
<li>La <strong>secante</strong> demande un peu plus d'iterations mais <strong>moins
d'evaluations totales</strong> : c'est la plus economique ici, et elle n'exige pas de
connaitre \(f'\).</li>
</ul>
<p>En pratique : secante ou Brent quand \(f'\) est inconnue ou couteuse ; Newton quand \(f'\) est
gratuite (fonction polynomiale, differentiation automatique) ; dichotomie quand la robustesse
prime absolument, ou pour fournir un bon point de depart aux autres.</p>
'''

E3 = r'''
<p>Echecs de Newton.</p>
<ol>
<li>Appliquer Newton a \(f(x) = \arctan x\) depuis \(x_0 = 1{,}5\) puis \(x_0 = 2\). Que se
passe-t-il ? Determiner le seuil de divergence.</li>
<li>Appliquer Newton a \(f(x) = x^3 - 2x + 2\) depuis \(x_0 = 0\). Commenter.</li>
<li>Appliquer Newton a \(f(x) = (x-1)^2\). Mesurer la vitesse de convergence.</li>
<li>Proposer des remedes dans chaque cas.</li>
</ol>
'''

C3 = r'''
<pre><code class="language-python">from math import atan, tan

def newton_trace(f, fp, x0, n=10):
    x, hist = x0, [x0]
    for _ in range(n):
        d = fp(x)
        if d == 0: break
        x = x - f(x)/d
        hist.append(x)
        if abs(x) &gt; 1e100: break
    return hist

# 1. arctan
for x0 in (1.0, 1.3, 1.39, 1.4, 1.5, 2.0):
    h = newton_trace(atan, lambda x: 1/(1+x*x), x0, 8)
    etat = "converge" if abs(h[-1]) &lt; 1e-8 else "DIVERGE"
    print(f"x0 = {x0:&gt;5} : {etat:&lt;10} |x8| = {abs(h[-1]):.3e}")</code></pre>
<pre><code>x0 =   1.0 : converge   |x8| = 0.000e+00
x0 =   1.3 : converge   |x8| = 0.000e+00
x0 =  1.39 : converge   |x8| = 5.551e-17
x0 =   1.4 : DIVERGE    |x8| = 1.093e+04
x0 =   1.5 : DIVERGE    |x8| = 1.696e+08
x0 =   2.0 : DIVERGE    |x8| = 5.766e+62</code></pre>
<p><strong>1.</strong> L'iteration de Newton pour \(\arctan\) est
\(x_{n+1} = x_n - (1+x_n^2)\arctan x_n\). Le seuil est la solution de
\(2x = (1+x^2)\arctan x\), c'est-a-dire le point ou \(|x_1| = |x_0|\) : il vaut
\(x^* \approx 1{,}3917\). Au-dela, \(|x_{n+1}| &gt; |x_n|\) : la suite oscille en s'eloignant, et
diverge tres vite (\(|x_n|\) croit comme une tour d'exponentielles).</p>
<pre><code class="language-python">from scipy.optimize import brentq   # ou une dichotomie a la main
seuil = brentq(lambda x: (1+x*x)*atan(x) - 2*x, 1.0, 2.0)
print(f"seuil = {seuil:.6f}")       # 1.391746</code></pre>

<pre><code class="language-python"># 2. cycle
h = newton_trace(lambda x: x**3-2*x+2, lambda x: 3*x*x-2, 0.0, 8)
print([f"{v:.6f}" for v in h])      # ['0.000000', '1.000000', '0.000000', '1.000000', ...]</code></pre>
<p><strong>2.</strong> La suite entre dans un <strong>cycle de periode 2</strong> :
\(0 \to 1 \to 0 \to 1 \to \cdots\). En effet \(f(0) = 2\), \(f'(0) = -2\), donc \(x_1 = 1\) ;
puis \(f(1) = 1\), \(f'(1) = 1\), donc \(x_2 = 0\). La methode ne converge jamais, sans jamais
diverger non plus : aucun critere d'arret sur \(|x_{n+1}-x_n|\) ne se declenche.</p>

<pre><code class="language-python"># 3. racine double
h = newton_trace(lambda x: (x-1)**2, lambda x: 2*(x-1), 2.0, 12)
e = [abs(v-1) for v in h]
print("erreurs :", [f"{v:.3e}" for v in e[:6]])
print("rapports :", [f"{e[i+1]/e[i]:.4f}" for i in range(5)])</code></pre>
<pre><code>erreurs : ['1.000e+00', '5.000e-01', '2.500e-01', '1.250e-01', '6.250e-02', '3.125e-02']
rapports : ['0.5000', '0.5000', '0.5000', '0.5000', '0.5000']</code></pre>
<p><strong>3.</strong> Le rapport est constant egal a \(1/2\) : la convergence est
<strong>lineaire</strong>, pas mieux que la dichotomie. Pour une racine de multiplicite \(m\), on
montre que le rapport vaut \(1 - 1/m\).</p>

<p><strong>4. Remedes.</strong></p>
<table>
<thead><tr><th>Probleme</th><th>Remede</th></tr></thead>
<tbody>
<tr><td>divergence (\(x_0\) trop loin)</td>
    <td>methode hybride avec encadrement, ou amortissement :
    \(x_{n+1} = x_n - \lambda\frac{f}{f'}\) avec \(\lambda \le 1\) choisi pour que
    \(|f(x_{n+1})| &lt; |f(x_n)|\)</td></tr>
<tr><td>cycle</td><td>detecter la non-decroissance de \(|f|\) et basculer sur la
    dichotomie</td></tr>
<tr><td>racine multiple</td><td>Newton modifie \(x_{n+1} = x_n - m\frac{f}{f'}\), ou appliquer
    Newton a \(u = f/f'\) dont les racines sont toutes simples</td></tr>
</tbody></table>
<pre><code class="language-python">def newton_modifie(f, fp, m, x0, n=20):
    x = x0
    for _ in range(n):
        x = x - m * f(x) / fp(x)
    return x

print(newton_modifie(lambda x: (x-1)**2, lambda x: 2*(x-1), 2, 2.0, 6))
# 1.0 : la convergence quadratique est retrouvee</code></pre>
'''

E4 = r'''
<p>Vitesse de convergence.</p>
<ol>
<li>Pour \(\sqrt2\), tabuler l'erreur de Newton et verifier que \(e_{n+1}/e_n^2\) est
constant.</li>
<li>Determiner theoriquement cette constante.</li>
<li>Faire de meme pour la secante et retrouver l'ordre \(\varphi\).</li>
<li>Verifier la constante de la dichotomie.</li>
</ol>
'''

C4 = r'''
<pre><code class="language-python">from math import sqrt, log

exact = sqrt(2)

# 1-2. Newton
x, E = 2.0, []
for _ in range(6):
    x = 0.5*(x + 2/x)
    E.append(abs(x - exact))
print("erreurs :", [f"{v:.3e}" for v in E])
print("e(n+1)/e(n)^2 :", [f"{E[i+1]/E[i]**2:.6f}" for i in range(3)])
print(f"theorie : |f''|/(2|f'|) en sqrt(2) = {2/(2*2*sqrt(2)):.6f}")</code></pre>
<pre><code>erreurs : ['8.579e-02', '2.453e-03', '2.124e-06', '1.595e-12', '2.220e-16', '2.220e-16']
e(n+1)/e(n)^2 : ['0.333333', '0.352941', '0.353553']
theorie : |f''|/(2|f'|) en sqrt(2) = 0.353553</code></pre>
<p><strong>2.</strong> Pour \(f(x) = x^2-2\), on a \(f'(\ell) = 2\sqrt2\) et \(f'' = 2\), d'ou
\[ K = \frac{|f''(\ell)|}{2|f'(\ell)|} = \frac{2}{4\sqrt2} = \frac{1}{2\sqrt2}
     = \frac{\sqrt2}{4} \approx 0{,}353553. \]
Le rapport mesure converge exactement vers cette valeur.</p>

<pre><code class="language-python"># 3. secante
def secante_erreurs(f, x0, x1, n=8):
    f0, f1, E = f(x0), f(x1), []
    for _ in range(n):
        if f1 == f0: break
        x2 = x1 - f1*(x1-x0)/(f1-f0)
        E.append(abs(x2 - exact))
        x0, f0, x1, f1 = x1, f1, x2, f(x2)
    return E

E = secante_erreurs(lambda x: x*x-2, 1.0, 2.0)
print("erreurs :", [f"{v:.3e}" for v in E[:6]])
print("ordre estime :")
for i in range(1, 4):
    if E[i] &gt; 1e-15 and E[i-1] &gt; 1e-15:
        print(f"  {log(E[i+1]/E[i]) / log(E[i]/E[i-1]):.4f}")
print(f"nombre d'or : {(1+sqrt(5))/2:.4f}")</code></pre>
<pre><code>ordre estime :
  1.6154
  1.6180
  1.6180
nombre d'or : 1.6180</code></pre>
<p><strong>3.</strong> L'ordre converge vers \(\varphi = \frac{1+\sqrt5}{2}\). L'analyse : on
montre \(e_{n+1} \approx \frac{|f''|}{2|f'|} e_n e_{n-1}\) ; en posant
\(e_n \sim A e_{n-1}^\alpha\), il vient \(A e_{n-1}^{\alpha^2} \sim K A e_{n-1}^{\alpha+1}\),
d'ou \(\alpha^2 = \alpha + 1\).</p>

<pre><code class="language-python"># 4. dichotomie : la LARGEUR est exactement divisee par 2
a, b, L = 1.0, 2.0, []
for _ in range(8):
    m = (a+b)/2
    if m*m &gt; 2: b = m
    else: a = m
    L.append(b - a)
print("largeurs :", [f"{v:.6f}" for v in L])
print("rapports :", [f"{L[i+1]/L[i]:.6f}" for i in range(5)])   # tous egaux a 0.5</code></pre>
<p><strong>4.</strong> Le rapport des <em>largeurs</em> est exactement \(1/2\). L'erreur
\(|m_n - \ell|\), elle, oscille (elle peut diminuer plus vite par chance a une etape donnee) mais
reste majoree par la demi-largeur. C'est pourquoi on parle de convergence lineaire de rapport
\(1/2\) <em>en encadrement</em>.</p>
'''

E5 = r'''
<p>Applications de Newton.</p>
<ol>
<li>Ecrire <code>racine_carree(A)</code> par Newton, sans <code>sqrt</code>. Comparer a
<code>math.sqrt</code>.</li>
<li>Ecrire <code>racine_kieme(A, k)</code>.</li>
<li>Ecrire <code>inverse(A)</code> sans utiliser la division.</li>
<li>Ecrire <code>log_newton(A)</code> calculant \(\ln A\) en resolvant \(e^x = A\).</li>
</ol>
'''

C5 = r'''
<pre><code class="language-python">from math import sqrt, exp, log

def racine_carree(A, eps=1e-15):
    """sqrt(A) par la methode de Heron. A &gt;= 0."""
    if A &lt; 0: raise ValueError("A doit etre positif")
    if A == 0: return 0.0
    x = A if A &gt;= 1 else 1.0            # initialisation raisonnable
    for _ in range(100):
        y = 0.5*(x + A/x)
        if abs(y - x) &lt; eps*y: return y
        x = y
    return x

def racine_kieme(A, k, eps=1e-15):
    """A^(1/k) pour A &gt; 0, k &gt;= 1."""
    x = max(1.0, A**(1.0/k) if A &lt; 1e300 else 1.0)
    for _ in range(200):
        y = ((k-1)*x + A/x**(k-1)) / k
        if abs(y - x) &lt; eps*abs(y): return y
        x = y
    return x

def inverse(A, eps=1e-16, nmax=100):
    """1/A SANS division. Precondition : A != 0.

    Initialisation par mise a l'echelle : on ramene |A| dans [0.5, 1].
    """
    signe = 1.0 if A &gt; 0 else -1.0
    A = abs(A)
    echelle = 1.0
    while A &gt; 1.0:
        A *= 0.5; echelle *= 0.5
    while A &lt; 0.5:
        A *= 2.0; echelle *= 2.0
    x = 2.914 - 2*A                     # bonne approximation initiale sur [0.5, 1]
    for _ in range(nmax):
        y = x * (2 - A*x)               # aucune division
        if abs(y - x) &lt; eps: break
        x = y
    return signe * x * echelle

def log_newton(A, eps=1e-15):
    """ln(A) en resolvant exp(x) - A = 0. Newton : x -&gt; x - 1 + A/exp(x).

    L'initialisation est CRUCIALE : partir de x0 = 0 pour A = 1e10 donnerait
    x1 = 1e10 - 1, puis exp(x1) = OverflowError. On utilise la decomposition
    A = m * 2^k (frexp) : ln(A) = ln(m) + k ln(2), avec m dans [0.5, 1[.
    """
    from math import frexp, log2
    if A &lt;= 0:
        raise ValueError("A doit etre strictement positif")
    m, k = frexp(A)                     # A = m * 2^k, 0.5 &lt;= m &lt; 1
    x = (m - 1) + k * 0.6931471805599453    # ln(m) ~ m-1, plus k*ln(2)
    for _ in range(200):
        y = x - 1 + A / exp(x)          # = x - (exp(x) - A)/exp(x)
        if abs(y - x) &lt; eps*max(1.0, abs(y)):
            return y
        x = y
    return x

for A in (2, 10, 1e-6, 1e10, 0.5):
    assert abs(racine_carree(A) - sqrt(A)) &lt; 1e-12 * sqrt(A)
    assert abs(inverse(A) - 1/A) &lt; 1e-12 / A
    assert abs(log_newton(A) - log(A)) &lt; 1e-12 * max(1, abs(log(A)))
assert abs(racine_kieme(1000, 3) - 10) &lt; 1e-12
assert abs(racine_kieme(2, 10) - 2**0.1) &lt; 1e-14
print("toutes les fonctions validees")</code></pre>

<div class="box tip"><span class="box-title">Trois remarques importantes</span>
<ul>
<li><strong>L'initialisation compte autant que l'iteration.</strong> Pour <code>inverse</code>,
on ramene d'abord \(A\) dans \([0{,}5, 1]\) par des multiplications par 2 (exactes en binaire),
puis on part de l'approximation lineaire \(x_0 = 2{,}914 - 2A\) qui garantit une erreur initiale
inferieure a 0,08. Quatre iterations suffisent alors pour la precision machine.</li>
<li><strong>L'iteration \(x(2-Ax)\) n'utilise que des multiplications et une soustraction</strong> :
c'est exactement ce que fait un processeur pour la division flottante, la division materielle
etant 10 a 20 fois plus lente qu'une multiplication.</li>
<li>Pour <code>log_newton</code>, l'iteration se simplifie en \(x_{n+1} = x_n - 1 + Ae^{-x_n}\).
La convergence est quadratique mais le calcul de \(\exp\) est lui-meme couteux : en pratique on
utilise plutot des developpements en serie apres reduction d'argument.</li>
</ul></div>
'''

E6 = r'''
<p>Methode hybride.</p>
<ol>
<li>Ecrire <code>hybride(f, fp, a, b)</code> : pas de Newton s'il reste dans l'encadrement,
dichotomie sinon.</li>
<li>La tester sur \(\arctan\) avec un encadrement large, ou Newton seul diverge.</li>
<li>Compter le nombre de pas de chaque type.</li>
<li>Comparer a <code>scipy.optimize.brentq</code>.</li>
</ol>
'''

C6 = r'''
<pre><code class="language-python">from math import atan, cos, sin, exp

def hybride(f, fp, a, b, eps=1e-14, nmax=100):
    """Newton securise par encadrement. Renvoie (racine, nb_newton, nb_dicho)."""
    fa, fb = f(a), f(b)
    if fa*fb &gt; 0:
        raise ValueError("pas de changement de signe sur [a, b]")
    x = (a + b)/2
    nb_n = nb_d = 0
    for _ in range(nmax):
        d = fp(x)
        candidat = None
        if d != 0:
            xn = x - f(x)/d
            if a &lt; xn &lt; b:
                candidat = xn
        if candidat is not None:
            x, nb_n = candidat, nb_n + 1
        else:
            x, nb_d = (a + b)/2, nb_d + 1
        fx = f(x)
        if fx == 0 or (b - a) &lt; eps*max(1.0, abs(x)):
            return x, nb_n, nb_d
        if fa*fx &lt; 0:
            b = x
        else:
            a, fa = x, fx
    return x, nb_n, nb_d

def newton(f, fp, x0, nmax=60):
    x = x0
    for _ in range(nmax):
        d = fp(x)
        if d == 0 or abs(x) &gt; 1e100: return x, False
        x = x - f(x)/d
    return x, abs(f(x)) &lt; 1e-10

datan = lambda x: 1/(1+x*x)
print("Newton seul depuis 6 :", newton(atan, datan, 6.0))          # diverge
r, nn, nd = hybride(atan, datan, -6, 6)
print(f"hybride : racine {r:.15f}, {nn} pas de Newton, {nd} pas de dichotomie")

for nom, f, fp, a, b in [("cos(x)-x", lambda x: cos(x)-x, lambda x: -sin(x)-1, -5, 5),
                         ("exp(x)-3", lambda x: exp(x)-3, exp, -10, 10),
                         ("x^3-2",    lambda x: x**3-2,   lambda x: 3*x*x, 0.1, 100)]:
    r, nn, nd = hybride(f, fp, a, b)
    print(f"{nom:&lt;12} racine {r:.14f}, Newton {nn}, dichotomie {nd}")</code></pre>
<pre><code>Newton seul depuis 6 : (nan, False)
hybride : racine 0.000000000000000, 4 pas de Newton, 6 pas de dichotomie
cos(x)-x     racine 0.73908513321516, Newton 6, dichotomie 3
exp(x)-3     racine 1.09861228866811, Newton 7, dichotomie 5
x^3-2        racine 1.25992104989487, Newton 9, dichotomie 4
</code></pre>

<p><strong>3.</strong> Le comportement typique : quelques pas de dichotomie au debut, tant que
l'on est loin de la racine et que Newton propose des pas aberrants, puis Newton prend le relais
et converge quadratiquement. On obtient a la fois la <strong>garantie</strong> de la dichotomie
et la <strong>vitesse</strong> de Newton.</p>

<p><strong>4. Comparaison avec Brent.</strong></p>
<pre><code class="language-python">from scipy.optimize import brentq
import time

for nom, f, fp, a, b in [("cos(x)-x", lambda x: cos(x)-x, lambda x: -sin(x)-1, -5, 5)]:
    r1 = hybride(f, fp, a, b)[0]
    r2 = brentq(f, a, b, xtol=1e-15)
    print(f"{nom} : hybride {r1:.15f}, brentq {r2:.15f}, ecart {abs(r1-r2):.2e}")</code></pre>
<p>La methode de <strong>Brent</strong> (1973) va plus loin : elle combine dichotomie, secante et
<em>interpolation quadratique inverse</em>, choisit a chaque etape la plus prometteuse, et
garantit un nombre d'iterations au plus egal au carre de celui de la dichotomie tout en
atteignant en pratique un ordre proche de 1,8 — <strong>sans jamais avoir besoin de
\(f'\)</strong>. C'est l'algorithme par defaut de la plupart des bibliotheques scientifiques.</p>
'''

E7 = r'''
<p>Point fixe.</p>
<ol>
<li>Resoudre \(x^2 - x - 1 = 0\) (nombre d'or) par trois reecritures en point fixe :
\(g_1(x) = x^2-1\), \(g_2(x) = 1 + 1/x\), \(g_3(x) = \sqrt{1+x}\).</li>
<li>Lesquelles convergent ? Pourquoi ?</li>
<li>Verifier le lien entre \(|g'(\ell)|\) et la vitesse de convergence.</li>
<li>Montrer que Newton est un point fixe avec \(g'(\ell) = 0\).</li>
</ol>
'''

C7 = r'''
<pre><code class="language-python">from math import sqrt

phi = (1 + sqrt(5)) / 2       # 1.618033988749895

def point_fixe(g, x0, nmax=60):
    x, hist = x0, [x0]
    for _ in range(nmax):
        try:
            x = g(x)
        except (ValueError, ZeroDivisionError, OverflowError):
            return hist, False
        hist.append(x)
        if abs(x) &gt; 1e10: return hist, False
        if abs(x - phi) &lt; 1e-14: return hist, True
    return hist, abs(hist[-1] - phi) &lt; 1e-8

for nom, g, gp in [("g1(x) = x^2 - 1",   lambda x: x*x - 1,   lambda x: 2*x),
                   ("g2(x) = 1 + 1/x",   lambda x: 1 + 1/x,   lambda x: -1/(x*x)),
                   ("g3(x) = sqrt(1+x)", lambda x: sqrt(1+x), lambda x: 1/(2*sqrt(1+x)))]:
    h, ok = point_fixe(g, 1.5)
    print(f"{nom:&lt;20} |g'(phi)| = {abs(gp(phi)):.4f}  "
          f"{'converge en ' + str(len(h)-1) + ' iterations' if ok else 'DIVERGE'}")</code></pre>
<pre><code>g1(x) = x^2 - 1      |g'(phi)| = 3.2361  DIVERGE
g2(x) = 1 + 1/x      |g'(phi)| = 0.3820  converge en 34 iterations
g3(x) = sqrt(1+x)    |g'(phi)| = 0.3090  converge en 30 iterations</code></pre>

<p><strong>2. Critere de convergence.</strong> Les trois fonctions ont bien \(\varphi\) pour point
fixe (on le verifie en resolvant \(g(x) = x\)). Le theoreme du point fixe dit que l'iteration
converge localement si et seulement si \(|g'(\ell)| &lt; 1\) :</p>
<ul>
<li>\(g_1'(\varphi) = 2\varphi \approx 3{,}24 &gt; 1\) : <strong>repulsif</strong>, l'iteration
s'eloigne ;</li>
<li>\(g_2'(\varphi) = -1/\varphi^2 \approx -0{,}382\) : attractif ;</li>
<li>\(g_3'(\varphi) = \frac{1}{2\sqrt{1+\varphi}} = \frac{1}{2\varphi} \approx 0{,}309\) :
attractif, et le plus rapide des trois puisque \(|g_3'| &lt; |g_2'|\).</li>
</ul>
<p>Le meme probleme, reecrit differemment, donne donc un algorithme qui converge ou qui diverge :
<strong>la reformulation n'est pas neutre</strong>.</p>

<pre><code class="language-python"># 3. verification : e(n+1)/e(n) -&gt; |g'(phi)|
for nom, g, gp in [("g2", lambda x: 1 + 1/x, lambda x: -1/(x*x)),
                   ("g3", lambda x: sqrt(1+x), lambda x: 1/(2*sqrt(1+x)))]:
    h, _ = point_fixe(g, 1.5)
    E = [abs(v - phi) for v in h if abs(v - phi) &gt; 1e-15]
    r = [E[i+1]/E[i] for i in range(len(E)-1)]
    print(f"{nom} : rapports {[f'{v:.4f}' for v in r[-4:]]}, "
          f"|g'(phi)| = {abs(gp(phi)):.4f}")</code></pre>
<pre><code>g2 : rapports ['0.3820', '0.3820', '0.3820', '0.3820'], |g'(phi)| = 0.3820
g3 : rapports ['0.3090', '0.3090', '0.3090', '0.3090'], |g'(phi)| = 0.3090</code></pre>
<p>Le rapport des erreurs converge exactement vers \(|g'(\ell)|\), comme le predit le
developpement \(e_{n+1} = |g(x_n)-g(\ell)| \approx |g'(\ell)|\,e_n\).</p>

<p><strong>4. Newton comme point fixe.</strong> Posons
\(g(x) = x - \dfrac{f(x)}{f'(x)}\). Alors</p>
<p>\[ g'(x) = 1 - \frac{f'(x)^2 - f(x)f''(x)}{f'(x)^2}
          = \frac{f(x)\,f''(x)}{f'(x)^2}. \]</p>
<p>En \(\ell\), zero <strong>simple</strong> de \(f\), on a \(f(\ell) = 0\) et
\(f'(\ell) \ne 0\), donc \(g'(\ell) = 0\).</p>
<p>Le facteur de contraction est nul : le terme lineaire du developpement de l'erreur disparait,
et c'est le terme d'ordre 2 qui domine. On retrouve
\[ e_{n+1} \approx \frac{|g''(\ell)|}{2}e_n^2 = \frac{|f''(\ell)|}{2|f'(\ell)|}e_n^2, \]
c'est-a-dire exactement la convergence quadratique demontree en cours. <strong>Newton est le
point fixe optimal</strong> : c'est le choix de \(g\) qui annule \(g'(\ell)\).</p>
<p>Si \(\ell\) est une racine <em>double</em>, alors \(f'(\ell) = 0\) aussi et l'on montre
\(g'(\ell) = 1/2\) : on retombe sur une convergence lineaire de rapport \(1/2\), conformement a
l'exercice 3.</p>
'''

E8 = r'''
<p><em>Type concours.</em> <strong>Fractales de Newton.</strong> On applique Newton a
\(f(z) = z^3 - 1\) dans le plan complexe.</p>
<ol>
<li>Determiner les trois racines cubiques de l'unite.</li>
<li>Ecrire l'iteration de Newton complexe et l'implementer.</li>
<li>Pour chaque point d'une grille, determiner vers quelle racine l'iteration converge, et
colorier en consequence.</li>
<li>Decrire la structure obtenue. Quelle est la propriete remarquable des frontieres ?</li>
</ol>
'''

C8 = r'''
<p><strong>1.</strong> Les racines de \(z^3 = 1\) sont
\(1,\ j = e^{2\mathrm i\pi/3} = -\frac12 + \frac{\sqrt3}{2}\mathrm i,\ \bar j\).</p>

<p><strong>2.</strong> L'iteration de Newton s'ecrit
\[ z_{n+1} = z_n - \frac{z_n^3 - 1}{3z_n^2} = \frac{2z_n}{3} + \frac{1}{3z_n^2}. \]
Elle est valable telle quelle dans \(\mathbb C\), la demonstration de la convergence quadratique
etant identique (holomorphie au lieu de derivabilite reelle).</p>

<pre><code class="language-python">import numpy as np
import matplotlib.pyplot as plt

def newton_fractale(n=600, xmin=-2, xmax=2, ymin=-2, ymax=2, nmax=40, tol=1e-8):
    """Bassins d'attraction de Newton pour z^3 - 1. Entierement vectorise."""
    x = np.linspace(xmin, xmax, n)
    y = np.linspace(ymin, ymax, n)
    Z = x[None, :] + 1j * y[:, None]

    racines = np.array([1, np.exp(2j*np.pi/3), np.exp(-2j*np.pi/3)])
    iterations = np.zeros(Z.shape, dtype=int)
    actif = np.ones(Z.shape, dtype=bool)

    for k in range(nmax):
        Zk = Z[actif]
        Zk = Zk - (Zk**3 - 1) / (3*Zk**2 + 1e-300)   # on evite la division par 0
        Z[actif] = Zk
        proche = np.min(np.abs(Z[:, :, None] - racines[None, None, :]), axis=2) &lt; tol
        nouveaux = actif &amp; proche
        iterations[nouveaux] = k
        actif &amp;= ~proche
        if not actif.any():
            break

    bassin = np.argmin(np.abs(Z[:, :, None] - racines[None, None, :]), axis=2)
    return bassin, iterations

bassin, it = newton_fractale(600)

fig, ax = plt.subplots(1, 2, figsize=(13, 6))
ax[0].imshow(bassin, extent=[-2, 2, -2, 2], cmap="Set1", origin="lower")
ax[0].set_title("Bassins d'attraction (une couleur par racine)")
# nuance par la vitesse de convergence
ax[1].imshow(bassin + 0.85*np.tanh(it/12), extent=[-2, 2, -2, 2],
             cmap="twilight", origin="lower")
ax[1].set_title("Bassins nuances par le nombre d'iterations")
for a in ax:
    a.set_xlabel("Re(z)"); a.set_ylabel("Im(z)")
fig.tight_layout(); plt.show()

# verification : les racines elles-memes convergent immediatement
for r in (1, np.exp(2j*np.pi/3), np.exp(-2j*np.pi/3)):
    assert abs(r**3 - 1) &lt; 1e-14</code></pre>

<p><strong>4. Structure obtenue.</strong> Le plan se partage en trois <strong>bassins
d'attraction</strong>, un par racine. Chacun est un ouvert dense au voisinage de sa racine, mais
la frontiere entre les bassins est une <strong>fractale</strong> : l'ensemble de Julia de
l'application de Newton.</p>
<p>La propriete remarquable est la suivante :</p>
<blockquote><strong>Tout point de la frontiere est adherent aux TROIS bassins simultanement.</strong>
Il n'existe aucun arc de courbe separant seulement deux bassins.</blockquote>
<p>C'est un resultat profond de la theorie de Fatou et Julia : la frontiere commune de trois
ouverts disjoints ne peut etre une courbe reguliere (analogue au « lac de Wada »). Consequence
pratique : <strong>au voisinage de la frontiere, une perturbation arbitrairement petite du point
de depart change la racine atteinte</strong>. Le probleme « vers quelle racine Newton
converge-t-il ? » est donc infiniment mal conditionne sur un ensemble de mesure nulle mais
partout dense dans la frontiere.</p>
<div class="box tip"><span class="box-title">Portee</span>
<p>Cet exemple, decouvert par Cayley en 1879 (qui echoua a decrire le cas cubique apres avoir
resolu le cas quadratique), illustre que la <em>convergence locale</em> de Newton ne dit rien de
la <em>structure globale</em> de ses bassins. C'est aussi l'un des premiers objets fractals
identifies en mathematiques, bien avant Mandelbrot.</p>
<p>Noter que pour \(f(z) = z^2 - 1\), les deux bassins sont simplement les deux demi-plans
\(\operatorname{Re} z &gt; 0\) et \(\operatorname{Re} z &lt; 0\), separes par une droite : c'est
le passage de 2 a 3 racines qui fait apparaitre la fractale.</p></div>
'''

EXOS = [
    {"titre": "Derouler dichotomie et Newton", "diff": 1, "enonce": E1, "corrige": C1},
    {"titre": "Implementer et comparer les trois methodes", "diff": 2, "enonce": E2, "corrige": C2},
    {"titre": "Les trois echecs de Newton", "diff": 3, "enonce": E3, "corrige": C3},
    {"titre": "Verifier les ordres de convergence", "diff": 3, "enonce": E4, "corrige": C4},
    {"titre": "Racines, inverse et logarithme par Newton", "diff": 3, "enonce": E5, "corrige": C5},
    {"titre": "Methode hybride et methode de Brent", "diff": 4, "enonce": E6, "corrige": C6},
    {"titre": "Point fixe : convergence et reformulation", "diff": 3, "enonce": E7, "corrige": C7},
    {"titre": "Fractales de Newton dans le plan complexe", "diff": 4, "enonce": E8, "corrige": C8},
]
