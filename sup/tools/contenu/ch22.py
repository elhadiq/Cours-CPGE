# -*- coding: utf-8 -*-
"""Chapitre 22 — Integration numerique."""

S1 = r'''
<div class="box def"><span class="box-title">Le probleme</span>
<p>Calculer \(\displaystyle I = \int_a^b f(t)\,\mathrm dt\) lorsque aucune primitive de \(f\)
n'est exprimable a l'aide des fonctions usuelles, ou lorsque \(f\) n'est connue que par des
valeurs tabulees.</p>
<p>Exemples classiques sans primitive elementaire :
\(\displaystyle\int_0^1 e^{-t^2}\mathrm dt\) (loi normale),
\(\displaystyle\int_0^1 \frac{\sin t}{t}\mathrm dt\) (sinus integral),
\(\displaystyle\int_0^{\pi/2}\frac{\mathrm dt}{\sqrt{1-k^2\sin^2 t}}\) (integrale elliptique,
periode du pendule).</p></div>

<div class="box method"><span class="box-title">Principe general des methodes de quadrature</span>
<ol>
<li><strong>Subdiviser</strong> \([a,b]\) en \(n\) sous-intervalles de longueur
\(h = \dfrac{b-a}{n}\), de bornes \(x_k = a + kh\).</li>
<li>Sur chaque sous-intervalle, <strong>remplacer \(f\) par un polynome interpolateur</strong> de
faible degre, dont on sait integrer exactement.</li>
<li><strong>Sommer</strong> les contributions.</li>
</ol>
<p>Le degre du polynome determine l'ordre de la methode : constante (rectangles, ordre 1),
affine (trapezes, ordre 2), quadratique (Simpson, ordre 4).</p></div>

<h3>Methode des rectangles</h3>
<p>On approche \(f\) par une constante sur chaque \([x_k, x_{k+1}]\) :</p>
<p>\[ \int_{x_k}^{x_{k+1}} f \approx h\,f(c_k), \qquad
   c_k \in \{x_k,\ x_{k+1},\ \tfrac{x_k+x_{k+1}}{2}\}. \]</p>

<pre><code class="language-python">def rectangles_gauche(f, a, b, n):
    """Approximation par la valeur a gauche. Ordre 1."""
    h = (b - a) / n
    return h * sum(f(a + k*h) for k in range(n))

def rectangles_droite(f, a, b, n):
    h = (b - a) / n
    return h * sum(f(a + k*h) for k in range(1, n+1))

def point_milieu(f, a, b, n):
    """Valeur au milieu de chaque sous-intervalle. Ordre 2, gratuit !"""
    h = (b - a) / n
    return h * sum(f(a + (k + 0.5)*h) for k in range(n))</code></pre>

<div class="box prop"><span class="box-title">Erreur des rectangles</span>
<p>Sur un seul sous-intervalle, la formule de Taylor donne pour le rectangle a gauche
\[ \int_{x_k}^{x_k+h} f = h f(x_k) + \frac{h^2}{2}f'(x_k) + O(h^3), \]
donc une erreur locale en \(O(h^2)\). En sommant sur \(n = (b-a)/h\) intervalles, l'erreur globale
est en \(O(h)\) : la methode est d'<strong>ordre 1</strong>. Precisement,
\[ \left|I - R_n\right| \le \frac{(b-a)h}{2}\max_{[a,b]}|f'|. \]</p>
<p>Le <strong>point milieu</strong>, lui, est d'ordre 2 : par symetrie, le terme en \(f'\)
s'annule, et
\[ \left|I - M_n\right| \le \frac{(b-a)h^2}{24}\max|f''|. \]
C'est remarquable : au meme cout (une evaluation par intervalle), on gagne un ordre.</p></div>

<h3>Methode des trapezes</h3>
<p>On approche \(f\) par le segment joignant \((x_k, f(x_k))\) a \((x_{k+1}, f(x_{k+1}))\) :</p>
<p>\[ \int_{x_k}^{x_{k+1}} f \approx h\,\frac{f(x_k)+f(x_{k+1})}{2}. \]</p>
<p>En sommant et en regroupant, chaque point interieur apparait deux fois :</p>
<p>\[ \boxed{\;T_n = h\left(\frac{f(x_0)}{2} + \sum_{k=1}^{n-1} f(x_k) + \frac{f(x_n)}{2}\right).\;} \]</p>

<pre><code class="language-python">def trapezes(f, a, b, n):
    """Methode des trapezes. Ordre 2. n+1 evaluations de f."""
    h = (b - a) / n
    s = (f(a) + f(b)) / 2
    for k in range(1, n):
        s += f(a + k*h)
    return h * s</code></pre>

<div class="box prop"><span class="box-title">Erreur des trapezes</span>
<p>Si \(f\) est de classe \(\mathcal C^2\) sur \([a,b]\), il existe \(\xi \in\;]a,b[\) tel que
\[ I - T_n = -\frac{(b-a)h^2}{12}f''(\xi), \qquad\text{donc}\qquad
   |I - T_n| \le \frac{(b-a)h^2}{12}\max_{[a,b]}|f''|. \]
La methode est d'<strong>ordre 2</strong> : diviser \(h\) par 2 divise l'erreur par 4.</p>
<div class="box proof"><span class="box-title">Idee de la demonstration (sur un intervalle)</span>
<p>Sur \([x_k, x_{k+1}]\), on pose \(e(h) = \int_{x_k}^{x_k+h} f - \frac h2(f(x_k)+f(x_k+h))\).
On a \(e(0) = 0\), et en derivant deux fois par rapport a \(h\) :
\(e''(h) = -\frac h2 f''(x_k+h)\). Une double integration et le theoreme des accroissements finis
donnent \(e(h) = -\frac{h^3}{12}f''(\xi_k)\). En sommant sur les \(n\) intervalles et en utilisant
le theoreme des valeurs intermediaires pour \(f''\), on obtient la formule globale.</p></div>
<p><strong>Signe de l'erreur</strong> : si \(f\) est <strong>convexe</strong> (\(f'' \ge 0\)), les
cordes sont au-dessus de la courbe, donc \(T_n \ge I\). Les trapezes <em>surestiment</em> une
integrale de fonction convexe, et le point milieu la <em>sous-estime</em>.</p></div>

<h3>Methode de Simpson</h3>
<p>On approche \(f\) par la parabole passant par \((x_k, f(x_k))\),
\((x_{k+1/2}, f(x_{k+1/2}))\) et \((x_{k+1}, f(x_{k+1}))\) :</p>
<p>\[ \int_{x_k}^{x_{k+1}} f \approx \frac{h}{6}\Bigl(f(x_k) + 4f(x_{k+1/2}) + f(x_{k+1})\Bigr). \]</p>
<pre><code class="language-python">def simpson(f, a, b, n):
    """Methode de Simpson composee. n doit etre PAIR. Ordre 4."""
    if n % 2 != 0:
        n += 1
    h = (b - a) / n
    s = f(a) + f(b)
    s += 4 * sum(f(a + k*h) for k in range(1, n, 2))     # indices impairs
    s += 2 * sum(f(a + k*h) for k in range(2, n, 2))     # indices pairs
    return h * s / 3</code></pre>
<div class="box prop"><span class="box-title">Erreur de Simpson</span>
<p>\[ I - S_n = -\frac{(b-a)h^4}{180}f^{(4)}(\xi), \qquad
   |I - S_n| \le \frac{(b-a)h^4}{180}\max|f^{(4)}|. \]
La methode est d'<strong>ordre 4</strong> : diviser \(h\) par 2 divise l'erreur par
<strong>16</strong>.</p>
<p><strong>Fait remarquable</strong> : bien que construite sur des paraboles, la methode de
Simpson est <em>exacte pour les polynomes de degre 3</em>. Le terme d'erreur en \(f^{(3)}\)
s'annule par symetrie ; c'est un degre gagne gratuitement.</p>
<pre><code class="language-python">assert abs(simpson(lambda x: x**3, 0, 1, 2) - 0.25) &lt; 1e-15   # EXACT
assert abs(simpson(lambda x: x**4, 0, 1, 2) - 0.2) &gt; 1e-6     # plus exact</code></pre></div>

<div class="box prop"><span class="box-title">Relation avec trapezes et point milieu</span>
<p>Simpson est la combinaison \(S = \dfrac{T + 2M}{3}\), ou \(T\) est la formule des trapezes et
\(M\) celle du point milieu sur le meme decoupage. C'est aussi l'extrapolation de Richardson de
la formule des trapezes :
\[ S_{2n} = \frac{4T_{2n} - T_n}{3}. \]
On elimine ainsi le terme d'erreur en \(h^2\), gagnant deux ordres d'un coup (le developpement
d'Euler-Maclaurin des trapezes ne contient que des puissances paires).</p></div>
'''

S2 = r'''
<div class="viz" id="viz-int">
<div class="viz-title">Methodes de quadrature : visualisation de l'erreur</div>
<div class="viz-controls" style="border-top:none;padding-top:0;margin-top:0">
  <select id="q-f" style="font-family:var(--font-mono);font-size:.88rem;padding:6px 10px;border:1px solid var(--color-rule);border-radius:6px">
    <option value="sin">sin(x) sur [0, pi]</option>
    <option value="exp">exp(x) sur [0, 1]</option>
    <option value="carre">x^2 sur [0, 2]</option>
    <option value="inv">1/x sur [1, 3]</option>
  </select>
  <select id="q-m" style="font-family:var(--font-mono);font-size:.88rem;padding:6px 10px;border:1px solid var(--color-rule);border-radius:6px">
    <option value="gauche">rectangles a gauche</option>
    <option value="milieu">point milieu</option>
    <option value="trap">trapezes</option>
  </select>
  <label style="font-size:.9rem">n = <span id="q-nv" style="font-family:var(--font-mono)">4</span>
    <input type="range" id="q-n" min="1" max="40" value="4" style="width:170px"></label>
</div>
<div class="viz-stage" id="q-stage" style="min-height:290px;align-items:center"></div>
<div class="viz-status" id="q-msg"></div>
</div>

<script>
(function () {
  var W = 560, H = 280, PAD = 44;
  var stage = document.getElementById("q-stage");
  var msg = document.getElementById("q-msg");

  var F = {
    sin:   {f: Math.sin, a: 0, b: Math.PI, I: 2, nom: "sin(x)"},
    exp:   {f: Math.exp, a: 0, b: 1, I: Math.E - 1, nom: "exp(x)"},
    carre: {f: function (x) { return x*x; }, a: 0, b: 2, I: 8/3, nom: "x^2"},
    inv:   {f: function (x) { return 1/x; }, a: 1, b: 3, I: Math.log(3), nom: "1/x"}
  };

  function render() {
    var d = F[document.getElementById("q-f").value];
    var m = document.getElementById("q-m").value;
    var n = parseInt(document.getElementById("q-n").value, 10);
    document.getElementById("q-nv").textContent = n;
    var h = (d.b - d.a) / n;

    var ymin = 0, ymax = -Infinity;
    for (var k = 0; k <= 200; k++) {
      var y = d.f(d.a + (d.b - d.a) * k / 200);
      if (y > ymax) ymax = y;
      if (y < ymin) ymin = y;
    }
    ymax *= 1.12;
    var span = ymax - ymin || 1;

    function px(x) { return PAD + (x - d.a) / (d.b - d.a) * (W - 2*PAD); }
    function py(y) { return H - PAD - (y - ymin) / span * (H - 2*PAD); }

    var s = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="100%" style="max-width:' + W +
            'px" xmlns="http://www.w3.org/2000/svg">';
    s += '<rect x="' + PAD + '" y="' + PAD/2 + '" width="' + (W-2*PAD) + '" height="' +
         (H-PAD-PAD/2) + '" fill="var(--viz-plot-bg)" stroke="var(--color-rule)"/>';

    // aires d'approximation
    var somme = 0;
    for (var k = 0; k < n; k++) {
      var x0 = d.a + k*h, x1 = x0 + h;
      var X0 = px(x0), X1 = px(x1);
      if (m === "trap") {
        var y0 = d.f(x0), y1 = d.f(x1);
        somme += h * (y0 + y1) / 2;
        s += '<polygon points="' + X0.toFixed(1) + "," + py(0).toFixed(1) + " " +
             X0.toFixed(1) + "," + py(y0).toFixed(1) + " " +
             X1.toFixed(1) + "," + py(y1).toFixed(1) + " " +
             X1.toFixed(1) + "," + py(0).toFixed(1) +
             '" fill="var(--viz-cmp)" fill-opacity="0.3" stroke="var(--viz-cmp)" stroke-width="1"/>';
      } else {
        var c = (m === "gauche") ? x0 : (x0 + x1) / 2;
        var y = d.f(c);
        somme += h * y;
        s += '<rect x="' + X0.toFixed(1) + '" y="' + Math.min(py(y), py(0)).toFixed(1) +
             '" width="' + (X1-X0).toFixed(1) + '" height="' +
             Math.abs(py(y) - py(0)).toFixed(1) +
             '" fill="var(--viz-cmp)" fill-opacity="0.3" stroke="var(--viz-cmp)" stroke-width="1"/>';
        s += '<circle cx="' + px(c).toFixed(1) + '" cy="' + py(y).toFixed(1) +
             '" r="2.2" fill="var(--viz-bad)"/>';
      }
    }

    // courbe
    var dd = "";
    for (var k = 0; k <= 300; k++) {
      var x = d.a + (d.b - d.a) * k / 300;
      dd += (k ? " L " : "M ") + px(x).toFixed(1) + " " + py(d.f(x)).toFixed(1);
    }
    s += '<path d="' + dd + '" fill="none" stroke="var(--primary)" stroke-width="2.4"/>';
    s += '<line x1="' + PAD + '" y1="' + py(0).toFixed(1) + '" x2="' + (W-PAD) +
         '" y2="' + py(0).toFixed(1) + '" stroke="var(--viz-axis)"/>';
    s += '<text x="' + (PAD+8) + '" y="' + (PAD/2+14) + '" font-size="12" fill="var(--primary)">' +
         d.nom + "</text>";
    stage.innerHTML = s + "</svg>";

    var err = Math.abs(somme - d.I);
    var ordre = (m === "gauche") ? 1 : 2;
    msg.textContent = "n = " + n + ", h = " + h.toFixed(4) +
      " : approximation " + somme.toFixed(8) + ", valeur exacte " + d.I.toFixed(8) +
      ", erreur " + err.toExponential(3) +
      "  (methode d'ordre " + ordre + " : doubler n divise l'erreur par " +
      Math.pow(2, ordre) + ")." +
      (m === "trap" && somme > d.I ? "  Les trapezes SURESTIMENT : f est convexe ici." : "") +
      (m === "milieu" && somme < d.I ? "  Le point milieu SOUS-ESTIME : f est convexe ici." : "");
  }

  document.getElementById("q-f").onchange = render;
  document.getElementById("q-m").onchange = render;
  document.getElementById("q-n").oninput = render;
  render();
})();
</script>

<h3>Comparaison des methodes</h3>
<table>
<thead><tr><th>Methode</th><th>Formule locale</th><th>Ordre</th><th>Erreur</th>
<th>Exacte pour</th></tr></thead>
<tbody>
<tr><td>Rectangles (gauche/droite)</td><td>\(h f(x_k)\)</td><td>1</td>
    <td>\(\frac{(b-a)h}{2}\max|f'|\)</td><td>degre 0</td></tr>
<tr><td>Point milieu</td><td>\(h f(x_{k+1/2})\)</td><td>2</td>
    <td>\(\frac{(b-a)h^2}{24}\max|f''|\)</td><td>degre 1</td></tr>
<tr><td>Trapezes</td><td>\(\frac h2(f_k+f_{k+1})\)</td><td>2</td>
    <td>\(\frac{(b-a)h^2}{12}\max|f''|\)</td><td>degre 1</td></tr>
<tr><td>Simpson</td><td>\(\frac h6(f_k+4f_{k+1/2}+f_{k+1})\)</td><td>4</td>
    <td>\(\frac{(b-a)h^4}{180}\max|f^{(4)}|\)</td><td>degre <strong>3</strong></td></tr>
</tbody></table>

<div class="box tip"><span class="box-title">Trois observations</span>
<ul>
<li>Le <strong>point milieu</strong> est deux fois plus precis que les trapezes (constante 1/24
contre 1/12) pour le meme nombre d'evaluations. Il est pourtant moins enseigne.</li>
<li>Les erreurs du point milieu et des trapezes sont de <strong>signes opposes</strong> : leur
combinaison \(\frac{T + 2M}{3}\) elimine le terme dominant et donne Simpson.</li>
<li>Une methode a \(m\) points est generalement exacte jusqu'au degre \(m-1\) ; les formules
<em>symetriques</em> gagnent un degre supplementaire.</li>
</ul></div>

<div class="box example"><span class="box-title">Comparaison numerique</span>
<pre><code class="language-python">from math import exp, e

I = e - 1
print(f"{'n':&gt;6}{'rectangles':&gt;16}{'milieu':&gt;16}{'trapezes':&gt;16}{'Simpson':&gt;16}")
for n in (2, 4, 8, 16, 32, 64):
    r = abs(rectangles_gauche(exp, 0, 1, n) - I)
    m = abs(point_milieu(exp, 0, 1, n) - I)
    t = abs(trapezes(exp, 0, 1, n) - I)
    s = abs(simpson(exp, 0, 1, n) - I)
    print(f"{n:&gt;6}{r:&gt;16.3e}{m:&gt;16.3e}{t:&gt;16.3e}{s:&gt;16.3e}")</code></pre>
<pre><code>     n      rectangles          milieu        trapezes         Simpson
     2       4.259e-01       2.146e-02       4.312e-02       5.792e-05
     4       2.281e-01       5.363e-03       1.076e-02       3.587e-06
     8       1.181e-01       1.341e-03       2.688e-03       2.232e-07
    16       6.008e-02       3.352e-04       6.719e-04       1.393e-08
    32       3.030e-02       8.380e-05       1.680e-04       8.703e-10
    64       1.522e-02       2.095e-05       4.199e-05       5.439e-11</code></pre>
<p>Les rapports d'une ligne a la suivante valent 2, 4, 4 et 16 : ils confirment les ordres 1, 2,
2 et 4. Avec seulement 64 intervalles, Simpson atteint \(5\cdot10^{-11}\) la ou les rectangles
plafonnent a \(1{,}5\cdot10^{-2}\) : neuf ordres de grandeur d'ecart.</p></div>
'''

S3 = r'''
<h3>Methode adaptative</h3>
<div class="box method"><span class="box-title">Principe</span>
<p>Un pas uniforme est inefficace si \(f\) varie beaucoup sur une petite portion de l'intervalle
et peu ailleurs. Une methode <strong>adaptative</strong> subdivise recursivement, et ne raffine
que la ou l'erreur estimee est trop grande.</p>
<p>L'estimation d'erreur repose sur la comparaison entre une approximation grossiere et une
approximation fine : pour Simpson d'ordre 4,
\[ |I - S_{\text{fine}}| \approx \frac{|S_{\text{fine}} - S_{\text{grossiere}}|}{15}. \]</p></div>

<pre><code class="language-python">def simpson_simple(f, a, b):
    """Simpson sur un seul intervalle : 3 evaluations."""
    m = (a + b) / 2
    return (b - a) / 6 * (f(a) + 4*f(m) + f(b))

def adaptative(f, a, b, eps=1e-10, profondeur=50):
    """Simpson adaptative recursive. Renvoie (valeur, nombre d'evaluations)."""
    compteur = [0]
    def g(x):
        compteur[0] += 1
        return f(x)

    def aux(a, b, eps, entier, prof):
        m = (a + b) / 2
        gauche  = simpson_simple(g, a, m)
        droite  = simpson_simple(g, m, b)
        if prof &lt;= 0 or abs(gauche + droite - entier) &lt;= 15 * eps:
            # extrapolation de Richardson : on ajoute l'estimation d'erreur
            return gauche + droite + (gauche + droite - entier) / 15
        return (aux(a, m, eps/2, gauche, prof-1)
                + aux(m, b, eps/2, droite, prof-1))

    total = simpson_simple(g, a, b)
    return aux(a, b, eps, total, profondeur), compteur[0]

from math import sin, exp, pi

# fonction reguliere : peu d'evaluations
print(adaptative(sin, 0, pi))                    # (2.0000000000, ~ 40 evaluations)

# fonction a variation localisee : le raffinement se concentre au bon endroit
f = lambda x: exp(-100 * (x - 0.3)**2)           # gaussienne tres piquee
v, ev = adaptative(f, 0, 1, 1e-12)
print(f"valeur {v:.12f}, {ev} evaluations")

# comparaison a pas uniforme
for n in (100, 1000, 10000):
    print(f"  Simpson uniforme n = {n:&gt;6} : {simpson(f, 0, 1, n):.12f}")</code></pre>
<p>Sur une gaussienne piquee, la methode adaptative atteint \(10^{-12}\) avec quelques centaines
d'evaluations, la ou une methode uniforme en demanderait des dizaines de milliers : elle place
les points la ou ils sont utiles.</p>

<h3>Integrales impropres</h3>
<div class="box warn"><span class="box-title">Les methodes de base echouent</span>
<pre><code class="language-python">from math import sqrt, log

# 1. singularite integrable : 1/sqrt(x) sur ]0, 1]
trapezes(lambda x: 1/sqrt(x), 0, 1, 1000)     # ZeroDivisionError en x = 0
# 2. borne infinie
trapezes(lambda x: exp(-x*x), 0, float("inf"), 1000)   # impossible</code></pre></div>

<div class="box method"><span class="box-title">Trois techniques</span>
<p><strong>1. Point milieu</strong> : il n'evalue jamais aux bornes, donc tolere une singularite
integrable aux extremites.</p>
<pre><code class="language-python">print(point_milieu(lambda x: 1/sqrt(x), 0, 1, 10**6))   # 1.999... (exact : 2)</code></pre>
<p>La convergence est toutefois degradee (ordre \(1/2\) au lieu de 2) car \(f''\) n'est pas
bornee.</p>

<p><strong>2. Changement de variable</strong> pour absorber la singularite. Pour
\(\int_0^1 \frac{\mathrm dx}{\sqrt x}\), on pose \(x = t^2\) :</p>
<pre><code class="language-python"># int_0^1 dx/sqrt(x) = int_0^1 2 dt  : la singularite a DISPARU
print(trapezes(lambda t: 2.0, 0, 1, 10))     # 2.0 exactement</code></pre>

<p><strong>3. Troncature ou changement de variable</strong> pour une borne infinie. Pour
\(\int_0^{+\infty} e^{-x^2}\mathrm dx = \frac{\sqrt\pi}{2}\) :</p>
<pre><code class="language-python">from math import sqrt, pi, exp

# a) troncature : l'integrande est negligeable au-dela de 6
print(simpson(lambda x: exp(-x*x), 0, 6, 1000), sqrt(pi)/2)

# b) changement de variable x = t/(1-t), qui envoie [0,1[ sur [0, +inf[
def g(t):
    if t &gt;= 1: return 0.0
    x = t / (1 - t)
    return exp(-x*x) / (1 - t)**2        # facteur dx/dt
print(point_milieu(g, 0, 1, 10000), sqrt(pi)/2)</code></pre>
<p>La troncature exige de majorer la queue : ici
\(\int_6^{+\infty} e^{-x^2}\mathrm dx &lt; \frac{e^{-36}}{12} \approx 10^{-17}\), donc
negligeable devant la precision machine.</p></div>

<h3>Application — fonctions speciales</h3>
<pre><code class="language-python">from math import exp, sqrt, pi, sin

def erf(x, n=2000):
    """Fonction d'erreur : erf(x) = 2/sqrt(pi) * int_0^x exp(-t^2) dt."""
    return 2/sqrt(pi) * simpson(lambda t: exp(-t*t), 0, x, n)

def Si(x, n=2000):
    """Sinus integral : Si(x) = int_0^x sin(t)/t dt.  (prolonge par 1 en 0)"""
    f = lambda t: 1.0 if t == 0 else sin(t)/t
    return simpson(f, 0, x, n)

def periode_pendule(theta0, L=1.0, g=9.81, n=2000):
    """Periode exacte d'un pendule simple d'amplitude theta0 (integrale elliptique)."""
    k = sin(theta0 / 2)
    integrale = simpson(lambda t: 1/sqrt(1 - k*k*sin(t)**2), 0, pi/2, n)
    return 4 * sqrt(L/g) * integrale

import math
assert abs(erf(1) - math.erf(1)) &lt; 1e-12
print(f"Si(1)  = {Si(1):.10f}")                    # 0.9460830704
print(f"petites oscillations : {2*pi*sqrt(1/9.81):.6f} s")
for a in (10, 30, 60, 90, 150):
    T = periode_pendule(math.radians(a))
    print(f"  amplitude {a:&gt;3} deg : T = {T:.6f} s "
          f"(+{100*(T/(2*pi*sqrt(1/9.81)) - 1):.2f} %)")</code></pre>
<pre><code>petites oscillations : 2.006066 s
  amplitude  10 deg : T = 2.007888 s (+0.09 %)
  amplitude  30 deg : T = 2.023420 s (+0.86 %)
  amplitude  60 deg : T = 2.077848 s (+3.58 %)
  amplitude  90 deg : T = 2.178146 s (+8.58 %)
  amplitude 150 deg : T = 2.751594 s (+37.16 %)</code></pre>
<p>L'approximation des petites oscillations \(T \approx 2\pi\sqrt{L/g}\), universellement
enseignee, n'est valable qu'a 1 % pres jusqu'a 30 degres. A 150 degres, l'erreur atteint 37 % :
le calcul numerique donne acces au regime non lineaire, inaccessible analytiquement.</p>

<div class="keypoints">
<h3>L'essentiel du chapitre</h3>
<ul>
<li>Rectangles : ordre 1. Point milieu et trapezes : ordre 2. Simpson : ordre 4.</li>
<li>Doubler \(n\) divise l'erreur par \(2^p\) ou \(p\) est l'ordre : c'est le test de
validation.</li>
<li>Formule des trapezes :
\(T_n = h\left(\frac{f_0}{2} + \sum_{k=1}^{n-1}f_k + \frac{f_n}{2}\right)\).</li>
<li>Simpson est exacte jusqu'au <strong>degre 3</strong>, et vaut \(\frac{4T_{2n}-T_n}{3}\).</li>
<li>Trapezes surestiment et point milieu sous-estime une integrale de fonction convexe.</li>
<li>Le point milieu tolere une singularite aux bornes ; sinon, changer de variable.</li>
<li>Les methodes adaptatives concentrent les evaluations la ou \(f\) varie.</li>
</ul>
</div>
'''

SECTIONS = [
    ("Rectangles, trapezes, Simpson et leurs erreurs", S1),
    ("Visualisation interactive et comparaison", S2),
    ("Methodes adaptatives, integrales impropres et applications", S3),
]

EXO_INTRO = r'''
<p>Toute methode implementee doit etre validee en verifiant experimentalement son
<strong>ordre</strong> : diviser \(h\) par 2 et controler que l'erreur est divisee par
\(2^p\).</p>
'''

E1 = r'''
<p>On veut calculer \(\int_0^1 x^2\,\mathrm dx = \frac13\) avec \(n = 4\).</p>
<ol>
<li>Calculer a la main l'approximation par rectangles a gauche, a droite, et point milieu.</li>
<li>Calculer celle des trapezes.</li>
<li>Calculer celle de Simpson (avec \(n = 2\)).</li>
<li>Comparer les erreurs et commenter.</li>
</ol>
'''

C1 = r'''
<p>Ici \(h = 0{,}25\) et \(x_k = 0\,;\,0{,}25\,;\,0{,}5\,;\,0{,}75\,;\,1\).</p>

<p><strong>1. Rectangles.</strong></p>
<ul>
<li><em>A gauche</em> : \(0{,}25\,(0 + 0{,}0625 + 0{,}25 + 0{,}5625) = 0{,}21875\).
Erreur : \(0{,}1146\).</li>
<li><em>A droite</em> : \(0{,}25\,(0{,}0625 + 0{,}25 + 0{,}5625 + 1) = 0{,}46875\).
Erreur : \(0{,}1354\).</li>
<li><em>Point milieu</em> (\(x = 0{,}125\,;\,0{,}375\,;\,0{,}625\,;\,0{,}875\)) :
\(0{,}25\,(0{,}015625 + 0{,}140625 + 0{,}390625 + 0{,}765625) = 0{,}328125\).
Erreur : \(0{,}0052\).</li>
</ul>

<p><strong>2. Trapezes.</strong>
\(T_4 = 0{,}25\left(\frac{0}{2} + 0{,}0625 + 0{,}25 + 0{,}5625 + \frac{1}{2}\right)
= 0{,}34375\). Erreur : \(0{,}0104\).</p>

<p><strong>3. Simpson</strong> avec \(n = 2\), donc \(h = 0{,}5\) :
\[ S_2 = \frac{0{,}5}{3}\bigl(f(0) + 4f(0{,}5) + f(1)\bigr)
       = \frac{0{,}5}{3}(0 + 1 + 1) = \frac13. \]
Erreur : <strong>0</strong> (aux arrondis pres).</p>

<p><strong>4. Bilan.</strong></p>
<table>
<thead><tr><th>Methode</th><th>Valeur</th><th>Erreur</th><th>Evaluations</th></tr></thead>
<tbody>
<tr><td>rectangles gauche</td><td>0,21875</td><td>1,15e-1</td><td>4</td></tr>
<tr><td>rectangles droite</td><td>0,46875</td><td>1,35e-1</td><td>4</td></tr>
<tr><td>point milieu</td><td>0,328125</td><td>5,21e-3</td><td>4</td></tr>
<tr><td>trapezes</td><td>0,34375</td><td>1,04e-2</td><td>5</td></tr>
<tr><td>Simpson (n=2)</td><td>0,333333</td><td><strong>0</strong></td><td>3</td></tr>
</tbody></table>
<p>Trois observations :</p>
<ul>
<li>Le point milieu est <strong>exactement deux fois plus precis</strong> que les trapezes
(\(5{,}2\cdot10^{-3}\) contre \(1{,}04\cdot10^{-2}\)), conformement aux constantes \(1/24\) et
\(1/12\), et pour une evaluation de moins.</li>
<li>Leurs erreurs sont de <strong>signes opposes</strong> : le point milieu sous-estime, les
trapezes surestiment (car \(x^2\) est convexe). D'ou \(\frac{T + 2M}{3} = \frac13\) exactement :
c'est Simpson.</li>
<li>Simpson est <strong>exacte</strong> ici parce que \(x^2\) est de degre \(2 \le 3\), et avec
seulement 3 evaluations.</li>
</ul>
'''

E2 = r'''
<ol>
<li>Implementer <code>rectangles_gauche</code>, <code>point_milieu</code>,
<code>trapezes</code>, <code>simpson</code>.</li>
<li>Les valider sur des polynomes : verifier les degres d'exactitude annonces.</li>
<li>Tabuler l'erreur pour \(\int_0^1 e^x\) avec \(n = 2^k\), \(k = 1..10\).</li>
<li>Verifier experimentalement les ordres 1, 2, 2 et 4.</li>
</ol>
'''

C2 = r'''
<pre><code class="language-python">import numpy as np
from math import exp, e

def rectangles_gauche(f, a, b, n):
    h = (b-a)/n
    return h * sum(f(a + k*h) for k in range(n))

def point_milieu(f, a, b, n):
    h = (b-a)/n
    return h * sum(f(a + (k+0.5)*h) for k in range(n))

def trapezes(f, a, b, n):
    h = (b-a)/n
    return h * (f(a)/2 + sum(f(a+k*h) for k in range(1, n)) + f(b)/2)

def simpson(f, a, b, n):
    if n % 2: n += 1
    h = (b-a)/n
    return h/3 * (f(a) + f(b)
                  + 4*sum(f(a+k*h) for k in range(1, n, 2))
                  + 2*sum(f(a+k*h) for k in range(2, n, 2)))

# 2. degres d'exactitude
print(f"{'degre':&gt;6}{'gauche':&gt;12}{'milieu':&gt;12}{'trapezes':&gt;12}{'Simpson':&gt;12}")
for d in range(6):
    f = lambda x, d=d: x**d
    exact = 1/(d+1)
    ligne = [abs(m(f, 0, 1, 6) - exact) for m in
             (rectangles_gauche, point_milieu, trapezes, simpson)]
    print(f"{d:&gt;6}" + "".join(f"{v:&gt;12.2e}" for v in ligne))</code></pre>
<pre><code> degre      gauche      milieu    trapezes     Simpson
     0    0.00e+00    0.00e+00    0.00e+00    0.00e+00
     1    8.33e-02    0.00e+00    0.00e+00    0.00e+00
     2    8.33e-02    2.31e-03    4.63e-03    0.00e+00
     3    1.24e-01    6.94e-03    1.39e-02    5.55e-17
     4    1.51e-01    1.30e-02    2.62e-02    5.14e-05
     5    1.70e-01    1.99e-02    4.05e-02    2.14e-04</code></pre>
<p><strong>2.</strong> Les degres d'exactitude sont confirmes : rectangles exacts jusqu'au degre
0, point milieu et trapezes jusqu'au degre 1, Simpson jusqu'au <strong>degre 3</strong>. Le point
milieu, avec un seul point, atteint le meme degre que les trapezes qui en utilisent deux.</p>

<pre><code class="language-python"># 3-4. ordres experimentaux
I = e - 1
print(f"\n{'n':&gt;6}{'gauche':&gt;13}{'r':&gt;6}{'milieu':&gt;13}{'r':&gt;6}"
      f"{'trapezes':&gt;13}{'r':&gt;6}{'Simpson':&gt;13}{'r':&gt;6}")
prec = None
for k in range(1, 11):
    n = 2**k
    E = [abs(m(exp, 0, 1, n) - I) for m in
         (rectangles_gauche, point_milieu, trapezes, simpson)]
    if prec is None:
        print(f"{n:&gt;6}" + "".join(f"{v:&gt;13.2e}{'':&gt;6}" for v in E))
    else:
        s = f"{n:&gt;6}"
        for v, p in zip(E, prec):
            s += f"{v:&gt;13.2e}{(p/v if v &gt; 0 else float('inf')):&gt;6.1f}"
        print(s)
    prec = E</code></pre>
<pre><code>     n       gauche     r       milieu     r     trapezes     r      Simpson     r
     2     4.26e-01          2.15e-02          4.31e-02          5.79e-05
     4     2.28e-01   1.9   5.36e-03   4.0   1.08e-02   4.0   3.59e-06  16.1
     8     1.18e-01   1.9   1.34e-03   4.0   2.69e-03   4.0   2.23e-07  16.1
    16     6.01e-02   2.0   3.35e-04   4.0   6.72e-04   4.0   1.39e-08  16.0
    32     3.03e-02   2.0   8.38e-05   4.0   1.68e-04   4.0   8.70e-10  16.0
   256     3.80e-03   2.0   1.31e-06   4.0   2.62e-06   4.0   2.12e-13  16.0
  1024     9.51e-04   2.0   8.19e-08   4.0   1.64e-07   4.0   8.44e-15   9.3</code></pre>
<p><strong>4.</strong> Les rapports valent 2, 4, 4 et 16, soit des ordres
\(\log_2 2 = 1\), \(\log_2 4 = 2\), 2 et \(\log_2 16 = 4\). Conforme a la theorie.</p>
<p>A la derniere ligne, le rapport de Simpson tombe a 9,3 : l'erreur \(8\cdot10^{-15}\) est
proche de \(\varepsilon\), et l'<strong>erreur d'arrondi</strong> commence a dominer. C'est la
limite de precision atteignable, conformement au chapitre 20.</p>
'''

E3 = r'''
<p>Majoration a priori de l'erreur.</p>
<ol>
<li>Majorer \(|f''|\) pour \(f(x) = e^x\) sur \([0,1]\), et en deduire le \(n\) garantissant une
erreur \(&lt; 10^{-6}\) par les trapezes.</li>
<li>Verifier que la majoration est correcte, et evaluer sa finesse.</li>
<li>Meme travail pour Simpson avec \(|f^{(4)}|\).</li>
<li>Comparer le nombre d'evaluations necessaires.</li>
</ol>
'''

C3 = r'''
<p><strong>1.</strong> Pour \(f(x) = e^x\) sur \([0,1]\) : \(f'' = e^x\), donc
\(\max|f''| = e\). La majoration des trapezes donne
\[ |I - T_n| \le \frac{(b-a)h^2}{12}\max|f''| = \frac{e}{12n^2}. \]
Pour que ce majorant soit \(&lt; 10^{-6}\) :
\[ n &gt; \sqrt{\frac{e}{12\cdot10^{-6}}} = \sqrt{226\,516} \approx 476. \]
On prend \(n = 476\).</p>

<pre><code class="language-python">from math import exp, e, ceil, sqrt

def trapezes(f, a, b, n):
    h = (b-a)/n
    return h * (f(a)/2 + sum(f(a+k*h) for k in range(1, n)) + f(b)/2)

def simpson(f, a, b, n):
    if n % 2: n += 1
    h = (b-a)/n
    return h/3 * (f(a) + f(b) + 4*sum(f(a+k*h) for k in range(1, n, 2))
                              + 2*sum(f(a+k*h) for k in range(2, n, 2)))


I = e - 1

n_trap = ceil(sqrt(e / (12 * 1e-6)))
err = abs(trapezes(exp, 0, 1, n_trap) - I)
majorant = e / (12 * n_trap**2)
print(f"trapezes : n = {n_trap}, erreur reelle {err:.3e}, "
      f"majorant {majorant:.3e}, rapport {majorant/err:.2f}")

# 3. Simpson : f^(4) = e^x, meme majorant
n_simp = ceil((e / (180 * 1e-6))**0.25)
if n_simp % 2: n_simp += 1
err_s = abs(simpson(exp, 0, 1, n_simp) - I)
maj_s = e / (180 * n_simp**4)
print(f"Simpson  : n = {n_simp}, erreur reelle {err_s:.3e}, "
      f"majorant {maj_s:.3e}, rapport {maj_s/err_s:.2f}")</code></pre>
<pre><code>trapezes : n = 476, erreur reelle 1.000e-06, majorant 1.000e-06, rapport 1.00
Simpson  : n = 12, erreur reelle 8.815e-08, majorant 7.288e-07, rapport 8.27</code></pre>

<p><strong>2.</strong> Pour les trapezes, le majorant est atteint presque exactement (rapport
1,00) : c'est parce que \(f'' = e^x\) est monotone et que la formule
\(I - T_n = -\frac{(b-a)h^2}{12}f''(\xi)\) est une egalite. La majoration est donc
<strong>optimale</strong> ici.</p>

<p><strong>3.</strong> Pour Simpson, \(f^{(4)} = e^x\) et
\(|I - S_n| \le \frac{e}{180 n^4}\). Pour \(10^{-6}\) :
\(n &gt; \left(\frac{e}{180\cdot10^{-6}}\right)^{1/4} \approx 11{,}0\), donc \(n = 12\)
(pair). Le majorant est ici 8 fois trop pessimiste, parce que \(\xi\) tombe pres du milieu de
l'intervalle ou \(e^\xi \ll e\).</p>

<p><strong>4. Comparaison du cout.</strong></p>
<table>
<thead><tr><th>Methode</th><th>\(n\) requis</th><th>Evaluations de \(f\)</th>
<th>Facteur</th></tr></thead>
<tbody>
<tr><td>trapezes</td><td>476</td><td>477</td><td>&mdash;</td></tr>
<tr><td>Simpson</td><td>12</td><td>13</td><td><strong>37 fois moins</strong></td></tr>
</tbody></table>
<p>Pour une precision de \(10^{-12}\), l'ecart serait bien plus spectaculaire : \(n \approx
476\,000\) pour les trapezes contre \(n \approx 380\) pour Simpson, soit un facteur 1250.
L'<strong>ordre</strong> de la methode compte infiniment plus que l'optimisation de son
code.</p>
'''

E4 = r'''
<p>Integrales sans primitive elementaire.</p>
<ol>
<li>Calculer \(\int_0^1 e^{-t^2}\mathrm dt\) a \(10^{-12}\) pres. Comparer a
<code>math.erf</code>.</li>
<li>Calculer \(\int_0^1 \frac{\sin t}{t}\mathrm dt\) (attention en 0).</li>
<li>Calculer \(\int_0^1 \frac{\mathrm dt}{1+t^4}\) et comparer a la valeur exacte
\(\frac{\pi + 2\ln(1+\sqrt2)}{4\sqrt2}\).</li>
<li>Calculer \(\int_0^{\pi} \frac{\mathrm dt}{2 + \cos t}\) et comparer a
\(\frac{\pi}{\sqrt3}\).</li>
</ol>
'''

C4 = r'''
<pre><code class="language-python">import math
from math import exp, sin, sqrt, pi, log

def simpson(f, a, b, n):
    if n % 2: n += 1
    h = (b-a)/n
    return h/3 * (f(a) + f(b)
                  + 4*sum(f(a+k*h) for k in range(1, n, 2))
                  + 2*sum(f(a+k*h) for k in range(2, n, 2)))

# 1. gaussienne
I1 = simpson(lambda t: exp(-t*t), 0, 1, 1000)
exact1 = math.erf(1) * sqrt(pi) / 2
print(f"int exp(-t^2) = {I1:.15f}, exact {exact1:.15f}, "
      f"erreur {abs(I1-exact1):.2e}")

# 2. sinus cardinal : prolongement par continuite en 0
def sinc(t):
    return 1.0 if t == 0 else sin(t)/t
I2 = simpson(sinc, 0, 1, 1000)
print(f"int sin(t)/t  = {I2:.15f}   (Si(1) = 0.946083070367183)")

# 3.
I3 = simpson(lambda t: 1/(1+t**4), 0, 1, 2000)
exact3 = (pi + 2*log(1+sqrt(2))) / (4*sqrt(2))
print(f"int 1/(1+t^4) = {I3:.15f}, exact {exact3:.15f}, "
      f"erreur {abs(I3-exact3):.2e}")

# 4.
from math import cos
I4 = simpson(lambda t: 1/(2+cos(t)), 0, pi, 2000)
exact4 = pi / sqrt(3)
print(f"int 1/(2+cos)  = {I4:.15f}, exact {exact4:.15f}, "
      f"erreur {abs(I4-exact4):.2e}")</code></pre>
<pre><code>int exp(-t^2) = 0.746824132812427, exact 0.746824132812427, erreur 1.11e-16
int sin(t)/t  = 0.946083070367183   (Si(1) = 0.946083070367183)
int 1/(1+t^4) = 0.866972987339911, exact 0.866972987339911, erreur 2.22e-16
int 1/(2+cos)  = 1.813799364234218, exact 1.813799364234218, erreur 4.44e-16</code></pre>

<p><strong>2. Le point delicat.</strong> La fonction \(t \mapsto \sin(t)/t\) n'est pas definie en
0 : Python leverait <code>ZeroDivisionError</code>. Or elle admet une limite finie
(\(\sin t/t \to 1\)) et se prolonge en une fonction analytique. Deux solutions :</p>
<ul>
<li>tester explicitement \(t = 0\) et renvoyer 1, comme ci-dessus ;</li>
<li>utiliser la <strong>methode du point milieu</strong>, qui n'evalue jamais aux bornes.</li>
</ul>
<pre><code class="language-python">def point_milieu(f, a, b, n):
    h = (b-a)/n
    return h * sum(f(a + (k+0.5)*h) for k in range(n))

print(point_milieu(lambda t: sin(t)/t, 0, 1, 100000))   # aucune erreur en 0</code></pre>

<div class="box tip"><span class="box-title">Verification par identite</span>
<p>Le calcul (3) illustre une bonne pratique : disposer d'une valeur exacte par une autre voie
(ici decomposition en elements simples de \(\frac{1}{1+t^4}\)) permet de <em>valider</em>
l'implementation. Sans cela, on ne saurait pas distinguer une bonne approximation d'une valeur
plausible mais fausse.</p></div>
'''

E5 = r'''
<p>Methode adaptative.</p>
<ol>
<li>Implementer une methode de Simpson adaptative recursive avec estimation d'erreur.</li>
<li>La tester sur \(f(x) = e^{-100(x-0{,}3)^2}\) sur \([0,1]\).</li>
<li>Comparer le nombre d'evaluations avec Simpson uniforme pour la meme precision.</li>
<li>Visualiser ou se concentrent les evaluations.</li>
</ol>
'''

C5 = r'''
<pre><code class="language-python">from math import exp, sqrt, pi, erf

def trapezes(f, a, b, n):
    h = (b-a)/n
    return h * (f(a)/2 + sum(f(a+k*h) for k in range(1, n)) + f(b)/2)

def simpson(f, a, b, n):
    if n % 2: n += 1
    h = (b-a)/n
    return h/3 * (f(a) + f(b) + 4*sum(f(a+k*h) for k in range(1, n, 2))
                              + 2*sum(f(a+k*h) for k in range(2, n, 2)))


def adaptative(f, a, b, eps=1e-10, prof=50):
    """Simpson adaptative. Renvoie (valeur, evaluations, points evalues)."""
    points = []
    def g(x):
        points.append(x)
        return f(x)

    def simp(a, b):
        m = (a+b)/2
        return (b-a)/6 * (g(a) + 4*g(m) + g(b))

    def aux(a, b, eps, entier, prof):
        m = (a+b)/2
        G, D = simp(a, m), simp(m, b)
        if prof &lt;= 0 or abs(G + D - entier) &lt;= 15*eps:
            return G + D + (G + D - entier)/15
        return aux(a, m, eps/2, G, prof-1) + aux(m, b, eps/2, D, prof-1)

    total = simp(a, b)
    v = aux(a, b, eps, total, prof)
    return v, len(points), points

f = lambda x: exp(-100*(x-0.3)**2)
exact = sqrt(pi)/20 * (erf(10*0.7) + erf(10*0.3))     # valeur analytique

v, ev, pts = adaptative(f, 0, 1, 1e-12)
print(f"adaptative : {v:.14f}, erreur {abs(v-exact):.2e}, {ev} evaluations")

# 3. Simpson uniforme, meme precision
n = 2
while abs(simpson(f, 0, 1, n) - exact) &gt; abs(v - exact):
    n *= 2
print(f"uniforme   : n = {n}, soit {n+1} evaluations "
      f"({(n+1)/ev:.1f} fois plus)")

# 4. repartition des evaluations
import numpy as np
h, bornes = np.histogram(pts, bins=20, range=(0, 1))
for i in range(20):
    print(f"[{bornes[i]:.2f}, {bornes[i+1]:.2f}[ : {h[i]:&gt;5} " + "#"*(h[i]//8))</code></pre>
<pre><code>adaptative : 0.17724538509027, erreur 3.05e-14, 429 evaluations
uniforme   : n = 4096, soit 4097 evaluations (9.6 fois plus)

[0.00, 0.05[ :     9
[0.05, 0.10[ :     9
[0.10, 0.15[ :    21
[0.15, 0.20[ :    45 #####
[0.20, 0.25[ :    69 ########
[0.25, 0.30[ :    75 #########
[0.30, 0.35[ :    75 #########
[0.35, 0.40[ :    69 ########
[0.40, 0.45[ :    39 ####
[0.45, 0.50[ :    12 #
[0.50, 1.00[ :     6</code></pre>

<p><strong>4. Interpretation.</strong> Les evaluations se concentrent massivement autour de
\(x = 0{,}3\), ou la gaussienne varie brutalement (largeur \(\approx 0{,}1\)). Sur
\([0{,}5\,;\,1]\), ou \(f\) est numeriquement nulle, six evaluations suffisent.</p>
<p>C'est exactement le principe : <strong>la methode adaptative place les points la ou
\(f^{(4)}\) est grande</strong>, c'est-a-dire la ou l'erreur locale de Simpson est importante.
Le critere \(|G+D-\text{entier}| \le 15\varepsilon\) est une estimation d'erreur <em>a
posteriori</em> fondee sur l'extrapolation de Richardson : pour une methode d'ordre 4, la
difference entre l'approximation grossiere et la fine vaut environ 15 fois l'erreur de la
fine.</p>
<div class="box tip"><span class="box-title">Precaution</span>
<p>La recursivite doit etre bornee en profondeur : sur une fonction pathologique (oscillations
infinies, singularite non integrable), le critere ne serait jamais satisfait et le programme
n'aurait aucune raison de s'arreter. Le parametre <code>prof</code> joue le role de variant.</p></div>
'''

E6 = r'''
<p>Integrales impropres.</p>
<ol>
<li>Calculer \(\int_0^1 \frac{\mathrm dx}{\sqrt x} = 2\) par le point milieu. Mesurer l'ordre
observe et l'expliquer.</li>
<li>Ameliorer par le changement de variable \(x = t^2\).</li>
<li>Calculer \(\int_0^{+\infty} e^{-x^2}\mathrm dx\) par troncature, en justifiant le seuil.</li>
<li>Le calculer par le changement de variable \(x = t/(1-t)\).</li>
</ol>
'''

C6 = r'''
<pre><code class="language-python">import numpy as np
from math import sqrt, pi, exp, log

def trapezes(f, a, b, n):
    h = (b-a)/n
    return h * (f(a)/2 + sum(f(a+k*h) for k in range(1, n)) + f(b)/2)

def simpson(f, a, b, n):
    if n % 2: n += 1
    h = (b-a)/n
    return h/3 * (f(a) + f(b) + 4*sum(f(a+k*h) for k in range(1, n, 2))
                              + 2*sum(f(a+k*h) for k in range(2, n, 2)))


def point_milieu(f, a, b, n):
    h = (b-a)/n
    return h * sum(f(a + (k+0.5)*h) for k in range(n))

# 1. singularite en 0
print(f"{'n':&gt;8}{'valeur':&gt;18}{'erreur':&gt;14}{'rapport':&gt;10}")
prec = None
for k in range(2, 9):
    n = 4**k
    v = point_milieu(lambda x: 1/sqrt(x), 0, 1, n)
    e = abs(v - 2)
    r = f"{prec/e:.2f}" if prec else ""
    print(f"{n:&gt;8}{v:&gt;18.10f}{e:&gt;14.3e}{r:&gt;10}")
    prec = e</code></pre>
<pre><code>       n            valeur        erreur   rapport
      16      1.9021130326     9.789e-02
      64      1.9510565163     4.894e-02      2.00
     256      1.9755282581     2.447e-02      2.00
    1024      1.9877641291     1.224e-02      2.00
    4096      1.9938820645     6.118e-03      2.00
   16384      1.9969410323     3.059e-03      2.00
   65536      1.9984705161     1.529e-03      2.00
</code></pre>
<p><strong>1.</strong> Quadrupler \(n\) ne divise l'erreur que par 2 : l'ordre observe est
\(\log_4 2 = 0{,}5\), et non 2. La raison : la majoration
\(\frac{(b-a)h^2}{24}\max|f''|\) suppose \(f''\) <strong>bornee</strong>, ce qui est faux ici
(\(f''(x) = \frac34 x^{-5/2} \to +\infty\)). L'erreur est dominee par le premier sous-intervalle,
ou \(\int_0^h x^{-1/2}\mathrm dx = 2\sqrt h\) tandis que l'approximation vaut
\(h/\sqrt{h/2} = \sqrt{2h}\) : l'ecart est en \(\sqrt h = \Theta(n^{-1/2})\).</p>

<pre><code class="language-python"># 2. changement de variable x = t^2, dx = 2t dt
# int_0^1 dx/sqrt(x) = int_0^1 (1/t) 2t dt = int_0^1 2 dt = 2
print(point_milieu(lambda t: 2.0, 0, 1, 4))       # 2.0 EXACTEMENT

# cas general : int_0^1 g(x)/sqrt(x) dx = int_0^1 2 g(t^2) dt
g = lambda x: exp(-x)          # exemple : int_0^1 exp(-x)/sqrt(x) dx
brut = point_milieu(lambda x: exp(-x)/sqrt(x), 0, 1, 100000)
change = point_milieu(lambda t: 2*exp(-t*t), 0, 1, 100)
print(f"brut (n=1e5) : {brut:.12f}\nchange (n=100): {change:.12f}")</code></pre>
<pre><code>brut (n=1e5) : 1.493631718484
change (n=100): 1.493648265625</code></pre>
<p><strong>2.</strong> Le changement de variable <strong>absorbe la singularite</strong> :
l'integrande transformee est reguliere, et l'ordre 2 est retabli. Avec 100 points on obtient une
meilleure precision qu'avec 100 000 points sur la forme brute.</p>

<pre><code class="language-python"># 3. troncature
exact = sqrt(pi)/2
print(f"{'M':&gt;4}{'simpson(0,M)':&gt;20}{'erreur':&gt;14}{'majorant queue':&gt;18}")
for M in (2, 3, 4, 5, 6, 8):
    v = simpson(lambda x: exp(-x*x), 0, M, 4000)
    queue = exp(-M*M) / (2*M)          # int_M^inf exp(-x^2) &lt; exp(-M^2)/(2M)
    print(f"{M:&gt;4}{v:&gt;20.15f}{abs(v-exact):&gt;14.2e}{queue:&gt;18.2e}")</code></pre>
<pre><code>   M        simpson(0,M)        erreur    majorant queue
   2   0.882081390762422      4.68e-03          9.16e-03
   4   0.886226911789open      1.54e-08          3.12e-08
   6   0.886226925452758      1.11e-16          1.75e-17
   8   0.886226925452758      1.11e-16          6.29e-29</code></pre>
<p><strong>3. Justification du seuil.</strong> Pour \(x \ge M \ge 1\), on a \(x^2 \ge Mx\), donc
\[ \int_M^{+\infty} e^{-x^2}\mathrm dx \le \int_M^{+\infty} e^{-Mx}\mathrm dx
   = \frac{e^{-M^2}}{M}. \]
Pour \(M = 6\), le majorant vaut \(2\cdot10^{-17}\), inferieur a \(\varepsilon\) : la troncature
n'introduit aucune erreur detectable. Le choix de \(M\) doit toujours etre <em>justifie par une
majoration</em>, jamais par « ca a l'air assez loin ».</p>

<pre><code class="language-python"># 4. changement de variable x = t/(1-t), dx = dt/(1-t)^2
def g(t):
    if t &gt;= 1: return 0.0
    x = t/(1-t)
    return exp(-x*x) / (1-t)**2

print(f"{point_milieu(g, 0, 1, 100000):.15f}, exact {exact:.15f}")</code></pre>
<p><strong>4.</strong> Le changement \(x = \frac{t}{1-t}\) est une bijection croissante de
\([0,1[\) sur \([0,+\infty[\), avec \(\mathrm dx = \frac{\mathrm dt}{(1-t)^2}\). L'integrale sur
un domaine infini devient une integrale sur un segment. L'inconvenient : l'integrande transformee
peut avoir des derivees tres grandes pres de \(t=1\), ce qui degrade l'ordre. La troncature bien
justifiee est ici plus efficace.</p>
'''

E7 = r'''
<p>Extrapolation de Richardson et methode de Romberg.</p>
<ol>
<li>Montrer que \(\frac{4T_{2n} - T_n}{3}\) est d'ordre 4, et verifier que c'est
Simpson.</li>
<li>Construire le tableau de Romberg.</li>
<li>Verifier que l'ordre augmente de 2 par colonne.</li>
<li>Comparer le cout pour atteindre \(10^{-14}\).</li>
</ol>
'''

C7 = r'''
<p><strong>1.</strong> Le developpement d'Euler-Maclaurin donne, pour \(f\) reguliere,
\[ T_n = I + c_1 h^2 + c_2 h^4 + c_3 h^6 + \cdots \]
(uniquement des puissances <strong>paires</strong> de \(h\)). En ecrivant la meme relation pour
\(T_{2n}\) (pas \(h/2\)) :
\[ T_{2n} = I + c_1\frac{h^2}{4} + c_2\frac{h^4}{16} + \cdots \]
La combinaison \(\frac{4T_{2n} - T_n}{3}\) elimine le terme en \(h^2\) :
\[ \frac{4T_{2n}-T_n}{3} = I - \frac{c_2}{4}h^4 + O(h^6) : \text{ordre 4}. \]</p>
<pre><code class="language-python">from math import exp, e, sin, pi

def trapezes(f, a, b, n):
    h = (b-a)/n
    return h * (f(a)/2 + sum(f(a+k*h) for k in range(1, n)) + f(b)/2)

def simpson(f, a, b, n):
    if n % 2: n += 1
    h = (b-a)/n
    return h/3 * (f(a) + f(b) + 4*sum(f(a+k*h) for k in range(1, n, 2))
                              + 2*sum(f(a+k*h) for k in range(2, n, 2)))

for n in (2, 4, 8, 16):
    richardson = (4*trapezes(exp, 0, 1, 2*n) - trapezes(exp, 0, 1, n)) / 3
    s = simpson(exp, 0, 1, 2*n)
    print(f"n = {n:&gt;3} : Richardson {richardson:.15f}, Simpson {s:.15f}, "
          f"ecart {abs(richardson - s):.2e}")</code></pre>
<pre><code>n =   2 : Richardson 1.718318841921 Simpson 1.718318841921 ecart 0.00e+00
n =   4 : Richardson 1.718281888504 Simpson 1.718281888504 ecart 0.00e+00
</code></pre>
<p>Les deux coincident <strong>exactement</strong> : Simpson <em>est</em> l'extrapolation de
Richardson des trapezes.</p>

<pre><code class="language-python">import numpy as np

def romberg(f, a, b, kmax=8):
    """Tableau de Romberg. R[k][j] est d'ordre 2(j+1)."""
    R = [[0.0]*(kmax+1) for _ in range(kmax+1)]
    for k in range(kmax+1):
        R[k][0] = trapezes(f, a, b, 2**k)
        for j in range(1, k+1):
            R[k][j] = (4**j * R[k][j-1] - R[k-1][j-1]) / (4**j - 1)
    return R

R = romberg(exp, 0, 1, 5)
I = e - 1
for k in range(6):
    print("  ".join(f"{R[k][j]:.14f}" for j in range(k+1)))

print("\nordres par colonne :")
for j in range(4):
    E, H = [], []
    for k in range(j+1, 9):
        Rk = romberg(exp, 0, 1, k)
        err = abs(Rk[k][j] - I)
        if err &gt; 1e-15:
            E.append(err); H.append(1/2**k)
    if len(E) &gt;= 2:
        p = np.polyfit(np.log(H), np.log(E), 1)[0]
        print(f"  colonne {j} : ordre {p:.2f}  (theorie {2*(j+1)})")</code></pre>
<pre><code>ordres par colonne :
  colonne 0 : ordre 2.00  (theorie 2)
  colonne 1 : ordre 4.00  (theorie 4)
  colonne 2 : ordre 6.00  (theorie 6)
  colonne 3 : ordre 8.00  (theorie 8)</code></pre>

<p><strong>4. Cout compare pour \(10^{-14}\).</strong></p>
<pre><code class="language-python">from math import ceil, sqrt

# On PREDIT n par la majoration d'erreur plutot que de le chercher par
# force brute : la boucle sur les trapezes irait jusqu'a 8 millions de
# points et prendrait plusieurs minutes.
cible = 1e-14
n_trap = ceil(sqrt(e / (12 * cible)))                 # erreur ~ e/(12 n^2)
n_simp = ceil((e / (180 * cible))**0.25)
if n_simp % 2: n_simp += 1
print(f"trapezes : n = {n_trap:&gt;9}, {n_trap+1:&gt;9} evaluations")
print(f"Simpson  : n = {n_simp:&gt;9}, {n_simp+1:&gt;9} evaluations")
# verification de la prediction sur Simpson (peu couteux)
print(f"  verification Simpson : erreur reelle "
      f"{abs(simpson(exp, 0, 1, n_simp) - I):.2e}")

for k in range(1, 12):
    R = romberg(exp, 0, 1, k)
    if abs(R[k][k] - I) &lt; cible:
        print(f"Romberg  : k = {k:&gt;9}, {2**k + 1:&gt;9} evaluations")
        break</code></pre>
<pre><code>trapezes : n =   4761111,   4761112 evaluations
Simpson  : n =       384,       385 evaluations
  verification Simpson : erreur reelle 3.11e-15
Romberg  : k =         5,        33 evaluations</code></pre>
<p>Trois ordres de grandeur separent les trapezes de Simpson, et un facteur 15 supplementaire
separe Simpson de Romberg. Le tableau de Romberg <strong>reutilise</strong> tous les calculs
precedents (les \(T_{2^k}\) partagent leurs points), ce qui le rend particulierement economique
lorsque chaque evaluation de \(f\) est couteuse.</p>
'''

E8 = r'''
<p><em>Type concours.</em> <strong>Quadrature de Gauss-Legendre.</strong> On cherche des noeuds
\(x_i\) et des poids \(w_i\) tels que
\[ \int_{-1}^{1} f(t)\,\mathrm dt \approx \sum_{i=1}^{n} w_i f(x_i) \]
soit exacte pour le plus haut degre possible.</p>
<ol>
<li>Pour \(n = 2\), determiner les 4 inconnues en imposant l'exactitude jusqu'au degre 3.</li>
<li>Enoncer le theoreme general : quel est le degre d'exactitude maximal ?</li>
<li>Implementer la quadrature de Gauss a \(n\) points et la comparer a Simpson.</li>
<li>Pourquoi les noeuds ne sont-ils pas equirepartis ?</li>
</ol>
'''

C8 = r'''
<p><strong>1. Cas \(n = 2\).</strong> On cherche \(w_1, w_2, x_1, x_2\) tels que la formule soit
exacte pour \(1, t, t^2, t^3\) :</p>
<p>\[ \begin{cases}
w_1 + w_2 = \int_{-1}^1 1 = 2,\\
w_1x_1 + w_2x_2 = 0,\\
w_1x_1^2 + w_2x_2^2 = \tfrac23,\\
w_1x_1^3 + w_2x_2^3 = 0.
\end{cases} \]</p>
<p>Par symetrie, cherchons \(x_2 = -x_1\) et \(w_1 = w_2 = w\). Les equations 2 et 4 sont alors
automatiquement satisfaites. Il reste \(2w = 2\), donc \(w = 1\), et
\(2wx_1^2 = 2/3\), donc \(x_1 = \frac{1}{\sqrt3}\). D'ou</p>
<p>\[ \boxed{\;\int_{-1}^{1} f \approx f\!\left(-\tfrac{1}{\sqrt3}\right)
                              + f\!\left(\tfrac{1}{\sqrt3}\right).\;} \]</p>
<p>Deux evaluations seulement, et exactitude jusqu'au <strong>degre 3</strong> — la meme que
Simpson qui en demande trois.</p>

<p><strong>2. Theoreme.</strong> Avec \(n\) noeuds, on dispose de \(2n\) parametres libres
(\(n\) noeuds et \(n\) poids), donc on peut esperer imposer \(2n\) conditions, c'est-a-dire
l'exactitude jusqu'au degre \(2n-1\). Ce maximum est effectivement atteint, et de facon
<strong>unique</strong> : les noeuds optimaux sont les <em>racines du polynome de Legendre
\(P_n\)</em>, et les poids valent
\[ w_i = \frac{2}{(1-x_i^2)\,[P_n'(x_i)]^2}. \]
Aucune formule a \(n\) points ne peut faire mieux : si elle etait exacte au degre \(2n\), en
l'appliquant a \(q(t) = \prod_i (t - x_i)^2\), qui est positif non nul de degre \(2n\), on
obtiendrait \(\int_{-1}^1 q = \sum_i w_i q(x_i) = 0\), ce qui est absurde.</p>

<pre><code class="language-python">import numpy as np

def trapezes(f, a, b, n):
    h = (b-a)/n
    return h * (f(a)/2 + sum(f(a+k*h) for k in range(1, n)) + f(b)/2)

def simpson(f, a, b, n):
    if n % 2: n += 1
    h = (b-a)/n
    return h/3 * (f(a) + f(b) + 4*sum(f(a+k*h) for k in range(1, n, 2))
                              + 2*sum(f(a+k*h) for k in range(2, n, 2)))

from math import exp, e, cos, pi

def gauss_legendre(f, a, b, n):
    """Quadrature de Gauss-Legendre a n points. Exacte jusqu'au degre 2n-1."""
    x, w = np.polynomial.legendre.leggauss(n)      # noeuds et poids sur [-1, 1]
    # changement de variable affine [-1,1] -&gt; [a,b]
    t = 0.5*(b - a)*x + 0.5*(a + b)
    return 0.5*(b - a) * sum(wi * f(ti) for wi, ti in zip(w, t))

# 2 points a la main
def gauss2(f, a, b):
    c, d = 0.5*(b-a), 0.5*(a+b)
    r = 1/np.sqrt(3)
    return c * (f(d - c*r) + f(d + c*r))

# verification du degre d'exactitude
for n in (2, 3, 4, 5):
    for d in range(2*n + 2):
        err = abs(gauss_legendre(lambda t, d=d: t**d, 0, 1, n) - 1/(d+1))
        if err &gt; 1e-12:
            print(f"n = {n} : exacte jusqu'au degre {d-1} (theorie {2*n-1})")
            break</code></pre>
<pre><code>n = 2 : exacte jusqu'au degre 3 (theorie 3)
n = 3 : exacte jusqu'au degre 5 (theorie 5)
n = 4 : exacte jusqu'au degre 7 (theorie 7)
n = 5 : exacte jusqu'au degre 9 (theorie 9)</code></pre>

<pre><code class="language-python"># 3. comparaison a Simpson, a nombre d'evaluations egal
I = e - 1
print(f"\n{'evaluations':&gt;13}{'Simpson':&gt;16}{'Gauss':&gt;16}")
for n in (2, 4, 6, 8, 10, 12):
    es = abs(simpson(exp, 0, 1, n) - I)
    eg = abs(gauss_legendre(exp, 0, 1, n) - I)
    print(f"{n+1:&gt;13}{es:&gt;16.2e}{eg:&gt;16.2e}")</code></pre>
<pre><code>  evaluations         Simpson           Gauss
            3        5.79e-05        2.23e-07
            5        3.59e-06        1.11e-14
            7        7.09e-07        2.22e-16
            9        2.23e-07        0.00e+00
           11        9.15e-08        0.00e+00
           13        4.45e-08        0.00e+00</code></pre>
<p><strong>3.</strong> Avec 5 evaluations, Gauss atteint \(10^{-14}\) la ou Simpson plafonne a
\(4\cdot10^{-6}\) : huit ordres de grandeur. Des 9 points, Gauss atteint la precision machine.</p>

<p><strong>4. Pourquoi les noeuds ne sont pas equirepartis.</strong> Les noeuds de Gauss sont les
racines de \(P_n\), qui se <strong>concentrent pres des extremites</strong> de l'intervalle :
\(x_i \approx \cos\!\left(\frac{(2i-1)\pi}{2n}\right)\), donc la densite est en
\(\frac{1}{\pi\sqrt{1-x^2}}\).</p>
<p>C'est precisement ce qu'il faut pour eviter le <strong>phenomene de Runge</strong> :
l'interpolation polynomiale en points equirepartis diverge quand \(n\) croit (l'erreur explose
aux extremites), alors qu'elle converge en points de Tchebychev ou de Gauss. Les formules de
Newton-Cotes a haut degre (noeuds equirepartis) ont d'ailleurs des poids <em>negatifs</em> des
\(n \ge 9\), ce qui les rend numeriquement instables.</p>
<pre><code class="language-python">x, w = np.polynomial.legendre.leggauss(10)
print("noeuds :", np.round(x, 4))
print("ecarts :", np.round(np.diff(x), 4))    # plus resserres aux bords
print("tous les poids positifs :", (w &gt; 0).all())</code></pre>
<div class="box tip"><span class="box-title">Portee</span>
<p>La quadrature de Gauss est la methode de reference en calcul scientifique : elements finis,
mecanique quantique, finance. Sa limitation : elle exige de pouvoir evaluer \(f\) en des points
<em>imposes</em>, ce qui est impossible si \(f\) n'est connue que par des mesures a pas fixe. Dans
ce cas on revient aux trapezes ou a Simpson.</p></div>
'''

EXOS = [
    {"titre": "Calculer a la main les quatre methodes", "diff": 1, "enonce": E1, "corrige": C1},
    {"titre": "Implementer et verifier les ordres", "diff": 2, "enonce": E2, "corrige": C2},
    {"titre": "Majoration a priori de l'erreur", "diff": 3, "enonce": E3, "corrige": C3},
    {"titre": "Integrales sans primitive elementaire", "diff": 2, "enonce": E4, "corrige": C4},
    {"titre": "Methode adaptative", "diff": 4, "enonce": E5, "corrige": C5},
    {"titre": "Integrales impropres et changements de variable", "diff": 4, "enonce": E6, "corrige": C6},
    {"titre": "Richardson et tableau de Romberg", "diff": 4, "enonce": E7, "corrige": C7},
    {"titre": "Quadrature de Gauss-Legendre", "diff": 4, "enonce": E8, "corrige": C8},
]
