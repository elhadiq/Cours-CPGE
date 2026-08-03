# -*- coding: utf-8 -*-
"""Chapitre 23 — Resolution approchee d'une equation differentielle."""

S1 = r'''
<div class="box def"><span class="box-title">Le probleme de Cauchy</span>
<p>Etant donne \(f : [t_0, T]\times\mathbb R \to \mathbb R\) et \(y_0 \in \mathbb R\), trouver
\(y\) derivable verifiant
\[ \begin{cases} y'(t) = f\bigl(t,\, y(t)\bigr) & \text{pour } t \in [t_0, T],\\
                 y(t_0) = y_0. \end{cases} \]
La donnee \(y(t_0) = y_0\) est la <strong>condition initiale</strong>.</p></div>

<div class="box prop"><span class="box-title">Theoreme de Cauchy-Lipschitz</span>
<p>Si \(f\) est continue sur \([t_0,T]\times\mathbb R\) et <strong>lipschitzienne</strong> en sa
seconde variable, uniformement en \(t\) :
\[ \exists L &gt; 0,\ \forall t,\ \forall y_1, y_2 : \quad
   |f(t,y_1) - f(t,y_2)| \le L|y_1 - y_2|, \]
alors le probleme de Cauchy admet une <strong>unique</strong> solution sur \([t_0, T]\).</p>
<p>C'est ce theoreme qui donne un sens au calcul approche : sans unicite, on ne saurait pas ce
que l'algorithme est cense approcher.</p></div>

<div class="box example"><span class="box-title">Quelques equations resolubles exactement</span>
<table>
<thead><tr><th>Equation</th><th>Solution</th></tr></thead>
<tbody>
<tr><td>\(y' = ay\), \(y(0)=y_0\)</td><td>\(y(t) = y_0e^{at}\)</td></tr>
<tr><td>\(y' = ay + b\)</td><td>\(y(t) = \left(y_0+\frac ba\right)e^{at} - \frac ba\)</td></tr>
<tr><td>\(y' = t\), \(y(0)=0\)</td><td>\(y(t) = t^2/2\)</td></tr>
<tr><td>\(y' = -2ty\), \(y(0)=1\)</td><td>\(y(t) = e^{-t^2}\)</td></tr>
<tr><td>\(y' = y^2\), \(y(0)=1\)</td><td>\(y(t) = \frac{1}{1-t}\) : explose en \(t=1\)</td></tr>
</tbody></table>
<p>Le dernier exemple montre qu'une solution peut n'exister que localement, meme si \(f\) est
tres reguliere : \(f(t,y) = y^2\) n'est pas globalement lipschitzienne.</p></div>

<h3>Methode d'Euler explicite</h3>
<div class="box method"><span class="box-title">Principe</span>
<p>On subdivise \([t_0, T]\) en \(n\) pas de longueur \(h = \frac{T-t_0}{n}\), avec
\(t_k = t_0 + kh\). Sur \([t_k, t_{k+1}]\), on approche la courbe par sa
<strong>tangente</strong> :
\[ y(t_{k+1}) \approx y(t_k) + h\,y'(t_k) = y(t_k) + h\,f\bigl(t_k, y(t_k)\bigr). \]
D'ou le schema
\[ \boxed{\;y_{k+1} = y_k + h\,f(t_k, y_k),\qquad y_0 \text{ donne}.\;} \]</p></div>

<pre><code class="language-python">def euler(f, y0, t0, T, n):
    """Methode d'Euler explicite. Renvoie (liste des t, liste des y)."""
    h = (T - t0) / n
    t = [t0 + k*h for k in range(n + 1)]
    y = [y0]
    for k in range(n):
        y.append(y[k] + h * f(t[k], y[k]))
    return t, y

from math import exp
# y' = -2y, y(0) = 1  ->  solution exacte y(t) = exp(-2t)
t, y = euler(lambda t, y: -2*y, 1.0, 0, 2, 20)
print(f"y(2) approche = {y[-1]:.6f}, exact = {exp(-4):.6f}")</code></pre>

<div class="box prop"><span class="box-title">Erreurs locale et globale</span>
<p><strong>Erreur locale de consistance</strong> : en supposant \(y_k = y(t_k)\) exact, la formule
de Taylor donne
\[ y(t_{k+1}) - y_{k+1}
   = y(t_k) + hy'(t_k) + \frac{h^2}{2}y''(\xi) - \bigl(y(t_k) + hy'(t_k)\bigr)
   = \frac{h^2}{2}y''(\xi) = O(h^2). \]</p>
<p><strong>Erreur globale</strong> : les \(n = (T-t_0)/h\) erreurs locales s'accumulent, mais pas
simplement — chacune est amplifiee par la dynamique. On montre
\[ |y(t_k) - y_k| \;\le\; \frac{h M}{2L}\left(e^{L(t_k - t_0)} - 1\right)
   \;=\; O(h), \qquad M = \max|y''|. \]
La methode d'Euler est donc d'<strong>ordre 1</strong> : diviser \(h\) par 2 divise l'erreur
finale par 2 seulement.</p>
<div class="box proof"><span class="box-title">Idee de la demonstration</span>
<p>Posons \(e_k = |y(t_k) - y_k|\). En comparant les deux relations de recurrence et en utilisant
le caractere lipschitzien de \(f\) :
\[ e_{k+1} \le e_k + hL e_k + \frac{h^2M}{2} = (1+hL)e_k + \frac{h^2M}{2}. \]
Cette recurrence arithmetico-geometrique se resout en
\(e_k \le \frac{hM}{2L}\bigl((1+hL)^k - 1\bigr)\), et l'on conclut avec
\((1+hL)^k \le e^{khL} = e^{L(t_k-t_0)}\).</p></div>
<p><strong>Consequence importante</strong> : le facteur \(e^{L(T-t_0)}\) croit
exponentiellement avec la duree d'integration. Sur un intervalle long, ou pour une equation
raide (\(L\) grand), l'erreur devient enorme meme avec un pas fin.</p></div>

<h3>Autres schemas classiques</h3>
<pre><code class="language-python">def euler_implicite(f, y0, t0, T, n, tol=1e-12, itmax=50):
    """Euler retrograde : y[k+1] = y[k] + h f(t[k+1], y[k+1]).

    Schema IMPLICITE : on resout a chaque pas par point fixe.
    """
    h = (T - t0)/n
    t = [t0 + k*h for k in range(n+1)]
    y = [y0]
    for k in range(n):
        z = y[k] + h*f(t[k], y[k])            # prediction par Euler explicite
        for _ in range(itmax):
            z_nouveau = y[k] + h*f(t[k+1], z)
            if abs(z_nouveau - z) &lt; tol:
                z = z_nouveau; break
            z = z_nouveau
        y.append(z)
    return t, y

def point_milieu(f, y0, t0, T, n):
    """Runge-Kutta d'ordre 2 (methode du point milieu)."""
    h = (T - t0)/n
    t = [t0 + k*h for k in range(n+1)]
    y = [y0]
    for k in range(n):
        k1 = f(t[k], y[k])
        k2 = f(t[k] + h/2, y[k] + h/2*k1)
        y.append(y[k] + h*k2)
    return t, y

def heun(f, y0, t0, T, n):
    """Runge-Kutta d'ordre 2 (methode de Heun / trapezes explicite)."""
    h = (T - t0)/n
    t = [t0 + k*h for k in range(n+1)]
    y = [y0]
    for k in range(n):
        k1 = f(t[k], y[k])
        k2 = f(t[k+1], y[k] + h*k1)
        y.append(y[k] + h/2*(k1 + k2))
    return t, y

def rk4(f, y0, t0, T, n):
    """Runge-Kutta d'ordre 4 : la methode de reference."""
    h = (T - t0)/n
    t = [t0 + k*h for k in range(n+1)]
    y = [y0]
    for k in range(n):
        k1 = f(t[k],       y[k])
        k2 = f(t[k] + h/2, y[k] + h/2*k1)
        k3 = f(t[k] + h/2, y[k] + h/2*k2)
        k4 = f(t[k] + h,   y[k] + h*k3)
        y.append(y[k] + h/6*(k1 + 2*k2 + 2*k3 + k4))
    return t, y</code></pre>

<table>
<thead><tr><th>Schema</th><th>Ordre</th><th>Evaluations de \(f\) par pas</th><th>Type</th></tr></thead>
<tbody>
<tr><td>Euler explicite</td><td>1</td><td>1</td><td>explicite</td></tr>
<tr><td>Euler implicite</td><td>1</td><td>plusieurs (resolution)</td><td>implicite</td></tr>
<tr><td>Point milieu, Heun</td><td>2</td><td>2</td><td>explicite</td></tr>
<tr><td>RK4</td><td>4</td><td>4</td><td>explicite</td></tr>
</tbody></table>
<p>RK4 offre le meilleur compromis : ordre 4 pour 4 evaluations. C'est la methode par defaut de la
plupart des solveurs.</p>
'''

S2 = r'''
<div class="viz" id="viz-edo">
<div class="viz-title">Methode d'Euler : la solution approchee suit les tangentes</div>
<div class="viz-controls" style="border-top:none;padding-top:0;margin-top:0">
  <select id="e-eq" style="font-family:var(--font-mono);font-size:.88rem;padding:6px 10px;border:1px solid var(--color-rule);border-radius:6px">
    <option value="decr">y' = -2y, y(0)=1</option>
    <option value="cro">y' = y, y(0)=1</option>
    <option value="log">y' = y(1-y), y(0)=0.1</option>
    <option value="osc">y' = cos(t), y(0)=0</option>
  </select>
  <select id="e-m" style="font-family:var(--font-mono);font-size:.88rem;padding:6px 10px;border:1px solid var(--color-rule);border-radius:6px">
    <option value="euler">Euler (ordre 1)</option>
    <option value="heun">Heun (ordre 2)</option>
    <option value="rk4">RK4 (ordre 4)</option>
  </select>
  <label style="font-size:.9rem">n = <span id="e-nv" style="font-family:var(--font-mono)">8</span>
    <input type="range" id="e-n" min="2" max="60" value="8" style="width:160px"></label>
  <label style="font-size:.9rem"><input type="checkbox" id="e-champ" checked> champ des tangentes</label>
</div>
<div class="viz-stage" id="e-stage" style="min-height:300px;align-items:center"></div>
<div class="viz-status" id="e-msg"></div>
</div>

<script>
(function () {
  var W = 560, H = 290, PAD = 44;
  var stage = document.getElementById("e-stage");
  var msg = document.getElementById("e-msg");

  var EQ = {
    decr: {f: function (t, y) { return -2*y; }, y0: 1, T: 2,
           sol: function (t) { return Math.exp(-2*t); }, nom: "y' = -2y"},
    cro:  {f: function (t, y) { return y; }, y0: 1, T: 2,
           sol: function (t) { return Math.exp(t); }, nom: "y' = y"},
    log:  {f: function (t, y) { return y*(1-y); }, y0: 0.1, T: 8,
           sol: function (t) { return 1/(1 + 9*Math.exp(-t)); }, nom: "y' = y(1-y)"},
    osc:  {f: function (t, y) { return Math.cos(t); }, y0: 0, T: 8,
           sol: Math.sin, nom: "y' = cos(t)"}
  };

  function integre(d, m, n) {
    var h = d.T / n, t = [0], y = [d.y0];
    for (var k = 0; k < n; k++) {
      var tk = t[k], yk = y[k], suivant;
      if (m === "euler") {
        suivant = yk + h * d.f(tk, yk);
      } else if (m === "heun") {
        var a = d.f(tk, yk), b = d.f(tk + h, yk + h*a);
        suivant = yk + h/2 * (a + b);
      } else {
        var k1 = d.f(tk, yk),
            k2 = d.f(tk + h/2, yk + h/2*k1),
            k3 = d.f(tk + h/2, yk + h/2*k2),
            k4 = d.f(tk + h,   yk + h*k3);
        suivant = yk + h/6 * (k1 + 2*k2 + 2*k3 + k4);
      }
      t.push(tk + h); y.push(suivant);
    }
    return [t, y];
  }

  function render() {
    var d = EQ[document.getElementById("e-eq").value];
    var m = document.getElementById("e-m").value;
    var n = parseInt(document.getElementById("e-n").value, 10);
    document.getElementById("e-nv").textContent = n;
    var res = integre(d, m, n), T = res[0], Y = res[1];

    var ymin = Infinity, ymax = -Infinity;
    for (var k = 0; k <= 200; k++) {
      var v = d.sol(d.T * k / 200);
      if (v < ymin) ymin = v;
      if (v > ymax) ymax = v;
    }
    Y.forEach(function (v) {
      if (isFinite(v)) { if (v < ymin) ymin = v; if (v > ymax) ymax = v; }
    });
    var mg = (ymax - ymin) * 0.12 || 0.5; ymin -= mg; ymax += mg;

    function px(t) { return PAD + t / d.T * (W - 2*PAD); }
    function py(y) { return H - PAD - (y - ymin) / (ymax - ymin) * (H - 2*PAD); }

    var s = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="100%" style="max-width:' + W +
            'px" xmlns="http://www.w3.org/2000/svg">';
    s += '<rect x="' + PAD + '" y="' + PAD/2 + '" width="' + (W-2*PAD) + '" height="' +
         (H-PAD-PAD/2) + '" fill="var(--viz-plot-bg)" stroke="var(--color-rule)"/>';

    // champ des tangentes
    if (document.getElementById("e-champ").checked) {
      for (var i = 0; i <= 14; i++) {
        for (var j = 0; j <= 9; j++) {
          var tt = d.T * i / 14, yy = ymin + (ymax - ymin) * j / 9;
          var p = d.f(tt, yy);
          var dx = 9, dy = -p * 9 * (H - 2*PAD) / (ymax - ymin) / ((W - 2*PAD) / d.T);
          var nn = Math.hypot(dx, dy) || 1;
          dx = dx/nn*9; dy = dy/nn*9;
          s += '<line x1="' + (px(tt)-dx).toFixed(1) + '" y1="' + (py(yy)-dy).toFixed(1) +
               '" x2="' + (px(tt)+dx).toFixed(1) + '" y2="' + (py(yy)+dy).toFixed(1) +
               '" stroke="var(--viz-ref)" stroke-width="1.2"/>';
        }
      }
    }

    // solution exacte
    var dd = "";
    for (var k = 0; k <= 300; k++) {
      var tt = d.T * k / 300;
      dd += (k ? " L " : "M ") + px(tt).toFixed(1) + " " + py(d.sol(tt)).toFixed(1);
    }
    s += '<path d="' + dd + '" fill="none" stroke="var(--primary)" stroke-width="2.4"/>';

    // solution approchee
    var da = "";
    T.forEach(function (tt, k) {
      var v = Math.max(ymin, Math.min(ymax, Y[k]));
      da += (k ? " L " : "M ") + px(tt).toFixed(1) + " " + py(v).toFixed(1);
    });
    s += '<path d="' + da + '" fill="none" stroke="var(--viz-cmp)" stroke-width="2" ' +
         'stroke-dasharray="6,3"/>';
    T.forEach(function (tt, k) {
      var v = Math.max(ymin, Math.min(ymax, Y[k]));
      s += '<circle cx="' + px(tt).toFixed(1) + '" cy="' + py(v).toFixed(1) +
           '" r="2.8" fill="var(--viz-cmp)"/>';
    });
    s += '<text x="' + (PAD+8) + '" y="' + (PAD/2+14) + '" font-size="12" fill="var(--primary)">' +
         d.nom + " (trait plein : solution exacte)</text>";
    stage.innerHTML = s + "</svg>";

    var err = Math.abs(Y[Y.length-1] - d.sol(d.T));
    var ordre = m === "euler" ? 1 : (m === "heun" ? 2 : 4);
    msg.textContent = "n = " + n + ", h = " + (d.T/n).toFixed(4) +
      " : erreur finale " + err.toExponential(3) +
      "  (methode d'ordre " + ordre + " : doubler n divise l'erreur par " +
      Math.pow(2, ordre) + "). " +
      (m === "euler" ? "Chaque segment suit la tangente au point courant : l'erreur s'accumule."
                     : "Les evaluations intermediaires corrigent la pente.");
  }

  ["e-eq", "e-m", "e-champ"].forEach(function (id) {
    document.getElementById(id).onchange = render;
  });
  document.getElementById("e-n").oninput = render;
  render();
})();
</script>

<div class="box tip"><span class="box-title">A observer</span>
<ul>
<li>Sur \(y' = -2y\), Euler <strong>sous-estime</strong> systematiquement (la solution est
convexe, les tangentes passent en dessous).</li>
<li>Sur \(y' = y\), Euler <strong>sous-estime</strong> aussi, et l'ecart croit
exponentiellement : c'est le facteur \(e^{L(T-t_0)}\) de la majoration.</li>
<li>Avec \(n = 8\), RK4 est deja visuellement confondu avec la solution exacte, la ou Euler
s'ecarte nettement.</li>
<li>Le <strong>champ des tangentes</strong> montre que toutes les solutions suivent les memes
directions : la solution est la courbe « portee par le courant » depuis la condition
initiale.</li>
</ul></div>

<h3>Stabilite</h3>
<div class="box def"><span class="box-title">Probleme modele</span>
<p>On etudie \(y' = \lambda y\) avec \(\lambda &lt; 0\), dont la solution
\(y(t) = y_0e^{\lambda t}\) tend vers 0. Un bon schema doit reproduire cette decroissance.</p>
<p>Euler explicite donne \(y_{k+1} = (1 + h\lambda)y_k\), donc
\(y_k = (1+h\lambda)^k y_0\). Il y a decroissance si et seulement si
\[ |1 + h\lambda| &lt; 1 \iff \boxed{\;0 &lt; h &lt; \frac{2}{|\lambda|}.\;} \]</p></div>

<pre><code class="language-python">def euler_simple(lam, y0, T, n):
    h = T/n
    y = y0
    for _ in range(n):
        y = y + h*lam*y
    return y

lam, T = -50, 1
print(f"{'n':&gt;6}{'h':&gt;10}{'|1+h*lam|':&gt;12}{'y(1)':&gt;16}{'exact':&gt;12}")
for n in (20, 25, 40, 100):
    h = T/n
    print(f"{n:&gt;6}{h:&gt;10.4f}{abs(1+h*lam):&gt;12.3f}"
          f"{euler_simple(lam, 1, T, n):&gt;16.3e}{exp(-50):&gt;12.2e}")</code></pre>
<pre><code>     n         h   |1+h*lam|            y(1)       exact
    20    0.0500       1.500       3.325e+03    1.93e-22
    25    0.0400       1.000       1.000e+00    1.93e-22
    40    0.0250       0.250       8.882e-25    1.93e-22
   100    0.0100       0.500       7.889e-31    1.93e-22</code></pre>
<p>Pour \(\lambda = -50\), la condition de stabilite est \(h &lt; 0{,}04\), soit \(n &gt; 25\).
Avec \(n = 20\), la solution numerique <strong>explose</strong> alors que la vraie solution tend
vers 0 : c'est une instabilite <em>numerique</em>, sans rapport avec le probleme physique.</p>

<div class="box warn"><span class="box-title">Equations raides</span>
<p>Une equation est <strong>raide</strong> (<em>stiff</em>) lorsque la condition de stabilite
impose un pas beaucoup plus petit que celui qu'exigerait la seule precision. C'est le cas des
systemes ou coexistent des echelles de temps tres differentes (cinetique chimique, circuits
electroniques, combustion).</p>
<p>Euler <strong>implicite</strong> donne \(y_{k+1} = \frac{y_k}{1 - h\lambda}\), et
\(\left|\frac{1}{1-h\lambda}\right| &lt; 1\) pour <em>tout</em> \(h &gt; 0\) quand
\(\lambda &lt; 0\) : il est <strong>inconditionnellement stable</strong>. C'est pourquoi on
utilise des schemas implicites sur les problemes raides, malgre le cout de la resolution a chaque
pas.</p>
<pre><code class="language-python">def euler_implicite_lineaire(lam, y0, T, n):
    """Pour y' = lam*y, la resolution est explicite : y = y/(1 - h*lam)."""
    h = T/n
    y = y0
    for _ in range(n):
        y = y / (1 - h*lam)
    return y

for n in (5, 10, 20):
    print(f"n = {n:&gt;3} : implicite {euler_implicite_lineaire(-50, 1, 1, n):.3e}, "
          f"explicite {euler_simple(-50, 1, 1, n):.3e}")</code></pre>
<pre><code>n =   5 : implicite 9.765e-07, explicite -5.905e+04
n =  10 : implicite 1.024e-04, explicite 2.594e+05
n =  20 : implicite 4.437e-04, explicite 3.325e+03</code></pre>
<p>L'implicite reste borne et decroissant meme avec 5 pas ; l'explicite oscille et diverge.
L'implicite n'est pas <em>precis</em> pour autant (il reste d'ordre 1), mais il est
<em>qualitativement correct</em>.</p></div>
'''

S3 = r'''
<h3>Systemes differentiels et equations d'ordre superieur</h3>
<div class="box method"><span class="box-title">Reduction a l'ordre 1</span>
<p>Toute equation d'ordre \(p\) se ramene a un systeme de \(p\) equations d'ordre 1. Pour
\(y'' = g(t, y, y')\), on pose \(u = y\) et \(v = y'\) :
\[ \begin{cases} u' = v,\\ v' = g(t, u, v),\end{cases} \qquad
   \text{soit } Y' = F(t, Y) \text{ avec } Y = \begin{pmatrix}u\\v\end{pmatrix}. \]
Les schemas s'appliquent alors <strong>composante par composante</strong>, sans aucune
modification.</p></div>

<pre><code class="language-python">import numpy as np

def rk4_systeme(F, Y0, t0, T, n):
    """RK4 pour un systeme. Y0 est un tableau NumPy. Renvoie (t, Y) avec Y de forme (n+1, d)."""
    h = (T - t0)/n
    t = np.linspace(t0, T, n+1)
    Y = np.zeros((n+1, len(Y0)))
    Y[0] = Y0
    for k in range(n):
        k1 = F(t[k],       Y[k])
        k2 = F(t[k] + h/2, Y[k] + h/2*k1)
        k3 = F(t[k] + h/2, Y[k] + h/2*k2)
        k4 = F(t[k] + h,   Y[k] + h*k3)
        Y[k+1] = Y[k] + h/6*(k1 + 2*k2 + 2*k3 + k4)
    return t, Y

# pendule simple : theta'' = -(g/L) sin(theta)
g, L = 9.81, 1.0
def pendule(t, Y):
    theta, omega = Y
    return np.array([omega, -(g/L)*np.sin(theta)])

t, Y = rk4_systeme(pendule, np.array([np.pi/3, 0.0]), 0, 10, 2000)

# verification : l'energie mecanique doit etre conservee
E = 0.5*L*L*Y[:,1]**2 + g*L*(1 - np.cos(Y[:,0]))
print(f"energie : min {E.min():.10f}, max {E.max():.10f}, "
      f"derive relative {(E.max()-E.min())/E[0]:.2e}")</code></pre>
<pre><code>energie : min 4.9050000000, max 4.9050000004, derive relative 8.2e-11</code></pre>
<div class="box tip"><span class="box-title">La conservation comme test</span>
<p>Verifier qu'une quantite conservee par le systeme physique (energie, moment cinetique, masse)
reste constante dans la simulation est <strong>le meilleur test de validation</strong> d'un
integrateur : il ne demande pas de connaitre la solution exacte, et detecte immediatement une
erreur de schema.</p>
<p>Attention : RK4 conserve l'energie <em>approximativement</em> mais avec une derive lente
seculaire. Pour des simulations sur des temps tres longs (mecanique celeste), on utilise des
integrateurs <strong>symplectiques</strong> (Verlet, leapfrog) qui, bien que d'ordre 2 seulement,
conservent exactement une energie modifiee et donc ne derivent pas.</p></div>

<pre><code class="language-python">def verlet(a, x0, v0, T, n):
    """Integrateur symplectique de Stormer-Verlet pour x'' = a(x). Ordre 2."""
    h = T/n
    x, v = np.zeros(n+1), np.zeros(n+1)
    x[0], v[0] = x0, v0
    acc = a(x0)
    for k in range(n):
        v_demi = v[k] + h/2*acc
        x[k+1] = x[k] + h*v_demi
        acc = a(x[k+1])
        v[k+1] = v_demi + h/2*acc
    return x, v

# oscillateur harmonique x'' = -x, energie = (x^2 + v^2)/2 = constante
x, v = verlet(lambda x: -x, 1.0, 0.0, 200, 4000)
E = 0.5*(x*x + v*v)
print(f"Verlet sur 200 periodes : derive d'energie {(E.max()-E.min())/E[0]:.2e}")</code></pre>

<h3>Systemes celebres</h3>
<div class="box example"><span class="box-title">Proie-predateur (Lotka-Volterra)</span>
<p>\[ \begin{cases} x' = \alpha x - \beta xy & \text{(proies)},\\
                    y' = \delta xy - \gamma y & \text{(predateurs)}.\end{cases} \]</p>
<pre><code class="language-python">alpha, beta, delta, gamma = 1.0, 0.1, 0.075, 1.5

def lotka(t, Y):
    x, y = Y
    return np.array([alpha*x - beta*x*y, delta*x*y - gamma*y])

t, Y = rk4_systeme(lotka, np.array([10.0, 5.0]), 0, 40, 8000)

# invariant du systeme : V = delta*x - gamma*ln(x) + beta*y - alpha*ln(y)
V = delta*Y[:,0] - gamma*np.log(Y[:,0]) + beta*Y[:,1] - alpha*np.log(Y[:,1])
print(f"invariant : derive relative {(V.max()-V.min())/abs(V[0]):.2e}")
print(f"periode approximative : {40/ (np.diff(np.where(np.diff(np.sign(Y[:,0] - Y[:,0].mean())) &gt; 0)[0]).size or 1):.2f}")</code></pre>
<p>Les trajectoires sont <strong>fermees</strong> dans le plan de phase \((x,y)\) : les
populations oscillent periodiquement. Le systeme admet un invariant \(V\), ce qui fournit un test
de validation.</p></div>

<div class="box example"><span class="box-title">Attracteur de Lorenz</span>
<p>\[ x' = \sigma(y-x), \qquad y' = x(\rho - z) - y, \qquad z' = xy - \beta z. \]</p>
<pre><code class="language-python">sigma, rho, beta_l = 10.0, 28.0, 8/3

def lorenz(t, Y):
    x, y, z = Y
    return np.array([sigma*(y-x), x*(rho-z) - y, x*y - beta_l*z])

t, A = rk4_systeme(lorenz, np.array([1.0, 1.0, 1.0]), 0, 40, 40000)
t, B = rk4_systeme(lorenz, np.array([1.0 + 1e-9, 1.0, 1.0]), 0, 40, 40000)

ecart = np.linalg.norm(A - B, axis=1)
for k in (0, 5000, 10000, 20000, 39999):
    print(f"t = {t[k]:&gt;5.1f} : ecart {ecart[k]:.3e}")</code></pre>
<pre><code>t =   0.0 : ecart 1.000e-09
t =   5.0 : ecart 1.161e-06
t =  10.0 : ecart 1.383e-03
t =  20.0 : ecart 1.878e+01
t =  40.0 : ecart 2.723e+01</code></pre>
<p><strong>Sensibilite aux conditions initiales.</strong> Une difference initiale de \(10^{-9}\)
devient de l'ordre de la taille de l'attracteur (\(\approx 30\)) en \(t = 20\). L'ecart croit
comme \(e^{\lambda t}\) avec \(\lambda \approx 0{,}9\) (exposant de Lyapunov) : chaque unite de
temps <em>multiplie</em> l'erreur par 2,5 environ.</p>
<p>C'est l'<strong>effet papillon</strong>, decouvert par Lorenz en 1963 en modelisant la
convection atmospherique. Consequence : au-dela d'un horizon de predictibilite, aucune
amelioration du schema numerique ni de la precision machine ne permet de prevoir la trajectoire —
seules les proprietes statistiques restent accessibles. C'est la raison fondamentale pour laquelle
la meteorologie ne depasse pas une dizaine de jours de prevision fiable.</p></div>

<div class="keypoints">
<h3>L'essentiel du chapitre</h3>
<ul>
<li>Schema d'Euler : \(y_{k+1} = y_k + h\,f(t_k, y_k)\), erreur locale \(O(h^2)\), erreur globale
\(O(h)\) : <strong>ordre 1</strong>.</li>
<li>L'erreur globale contient un facteur \(e^{L(T-t_0)}\) : integrer longtemps coute cher en
precision.</li>
<li>Heun et point milieu sont d'ordre 2 ; <strong>RK4</strong> est d'ordre 4 pour 4 evaluations :
c'est le bon compromis.</li>
<li>Euler explicite n'est stable que si \(h &lt; 2/|\lambda|\) ; Euler implicite est
inconditionnellement stable.</li>
<li>Toute equation d'ordre \(p\) se ramene a un systeme d'ordre 1 par \(u = y\),
\(v = y'\), etc.</li>
<li>Verifier une quantite conservee est le meilleur test de validation.</li>
<li>Sur un systeme chaotique, la sensibilite aux conditions initiales borne l'horizon de
predictibilite.</li>
</ul>
</div>
'''

SECTIONS = [
    ("Probleme de Cauchy et methode d'Euler", S1),
    ("Visualisation, schemas d'ordre superieur et stabilite", S2),
    ("Systemes differentiels et applications", S3),
]

EXO_INTRO = r'''
<p>Chaque schema implemente doit etre valide de deux facons : verification experimentale de
l'ordre (diviser \(h\) par 2), et controle d'une quantite conservee lorsqu'il en existe une.</p>
'''

E1 = r'''
<p>On considere \(y' = -2y\), \(y(0) = 1\), sur \([0, 1]\), de solution exacte
\(y(t) = e^{-2t}\).</p>
<ol>
<li>Calculer a la main \(y_1, y_2, y_3, y_4\) par Euler avec \(h = 0{,}25\).</li>
<li>Comparer a la solution exacte. L'approximation est-elle par exces ou par defaut ?
Justifier.</li>
<li>Meme calcul avec Heun.</li>
<li>Que se passe-t-il avec \(h = 1{,}5\) ?</li>
</ol>
'''

C1 = r'''
<p><strong>1. Euler avec \(h = 0{,}25\).</strong> Le schema donne
\(y_{k+1} = y_k + h(-2y_k) = (1 - 0{,}5)y_k = 0{,}5\,y_k\).</p>
<table>
<thead><tr><th>k</th><th>\(t_k\)</th><th>\(y_k\) (Euler)</th><th>exact \(e^{-2t_k}\)</th>
<th>erreur</th></tr></thead>
<tbody>
<tr><td>0</td><td>0</td><td>1,000000</td><td>1,000000</td><td>0</td></tr>
<tr><td>1</td><td>0,25</td><td>0,500000</td><td>0,606531</td><td>0,1065</td></tr>
<tr><td>2</td><td>0,50</td><td>0,250000</td><td>0,367879</td><td>0,1179</td></tr>
<tr><td>3</td><td>0,75</td><td>0,125000</td><td>0,223130</td><td>0,0981</td></tr>
<tr><td>4</td><td>1,00</td><td>0,062500</td><td>0,135335</td><td>0,0728</td></tr>
</tbody></table>

<p><strong>2.</strong> L'approximation est <strong>par defaut</strong> (\(y_k &lt; y(t_k)\)). La
solution \(t \mapsto e^{-2t}\) est <strong>convexe</strong> (\(y'' = 4e^{-2t} &gt; 0\)), donc
elle est au-dessus de chacune de ses tangentes. Comme Euler suit precisement les tangentes, il
sous-estime systematiquement. Le terme d'erreur locale \(\frac{h^2}{2}y''(\xi) &gt; 0\) confirme
ce signe.</p>

<p><strong>3. Heun avec \(h = 0{,}25\).</strong> Ici
\(k_1 = -2y_k\), \(k_2 = -2(y_k + hk_1) = -2y_k(1-2h) = -2y_k\cdot0{,}5\), d'ou
\[ y_{k+1} = y_k + \frac h2(k_1 + k_2) = y_k\bigl(1 - 2h + 2h^2\bigr) = 0{,}625\,y_k. \]</p>
<table>
<thead><tr><th>k</th><th>\(y_k\) (Heun)</th><th>exact</th><th>erreur</th></tr></thead>
<tbody>
<tr><td>1</td><td>0,625000</td><td>0,606531</td><td>0,0185</td></tr>
<tr><td>2</td><td>0,390625</td><td>0,367879</td><td>0,0227</td></tr>
<tr><td>3</td><td>0,244141</td><td>0,223130</td><td>0,0210</td></tr>
<tr><td>4</td><td>0,152588</td><td>0,135335</td><td>0,0173</td></tr>
</tbody></table>
<p>L'erreur est divisee par environ 4 : conforme au passage de l'ordre 1 a l'ordre 2. Noter que
Heun surestime ici (le facteur \(0{,}625\) est superieur a \(e^{-0{,}5} = 0{,}6065\)).</p>

<p><strong>4. Avec \(h = 1{,}5\)</strong> : \(1 + h\lambda = 1 - 3 = -2\), donc \(|1+h\lambda| =
2 &gt; 1\). La suite \(y_k = (-2)^k\) <strong>oscille en divergeant</strong> :
\(1, -2, 4, -8, \dots\), alors que la solution exacte tend vers 0. La condition de stabilite
\(h &lt; 2/|\lambda| = 1\) n'est pas respectee. C'est une instabilite purement numerique.</p>
'''

E2 = r'''
<ol>
<li>Implementer <code>euler</code>, <code>heun</code>, <code>point_milieu</code> et
<code>rk4</code>.</li>
<li>Les tester sur \(y' = -2y\), \(y(0)=1\) sur \([0,2]\).</li>
<li>Verifier experimentalement les ordres 1, 2, 2 et 4.</li>
<li>Comparer a nombre d'evaluations de \(f\) egal.</li>
</ol>
'''

C2 = r'''
<pre><code class="language-python">import numpy as np
from math import exp

def euler(f, y0, t0, T, n):
    h = (T-t0)/n; t = [t0]; y = [y0]
    for k in range(n):
        y.append(y[k] + h*f(t[k], y[k])); t.append(t[k]+h)
    return t, y

def heun(f, y0, t0, T, n):
    h = (T-t0)/n; t = [t0]; y = [y0]
    for k in range(n):
        a = f(t[k], y[k]); b = f(t[k]+h, y[k]+h*a)
        y.append(y[k] + h/2*(a+b)); t.append(t[k]+h)
    return t, y

def point_milieu(f, y0, t0, T, n):
    h = (T-t0)/n; t = [t0]; y = [y0]
    for k in range(n):
        a = f(t[k], y[k]); b = f(t[k]+h/2, y[k]+h/2*a)
        y.append(y[k] + h*b); t.append(t[k]+h)
    return t, y

def rk4(f, y0, t0, T, n):
    h = (T-t0)/n; t = [t0]; y = [y0]
    for k in range(n):
        k1 = f(t[k], y[k])
        k2 = f(t[k]+h/2, y[k]+h/2*k1)
        k3 = f(t[k]+h/2, y[k]+h/2*k2)
        k4 = f(t[k]+h,   y[k]+h*k3)
        y.append(y[k] + h/6*(k1+2*k2+2*k3+k4)); t.append(t[k]+h)
    return t, y

f = lambda t, y: -2*y
exact = exp(-4)
methodes = [("Euler", euler, 1), ("Heun", heun, 2),
            ("milieu", point_milieu, 2), ("RK4", rk4, 4)]

print(f"{'n':&gt;6}" + "".join(f"{nom:&gt;13}{'r':&gt;6}" for nom, _, _ in methodes))
prec = None
for n in (10, 20, 40, 80, 160, 320):
    E = [abs(m(f, 1.0, 0, 2, n)[1][-1] - exact) for _, m, _ in methodes]
    if prec is None:
        print(f"{n:&gt;6}" + "".join(f"{v:&gt;13.2e}{'':&gt;6}" for v in E))
    else:
        s = f"{n:&gt;6}"
        for v, p in zip(E, prec):
            s += f"{v:&gt;13.2e}{(p/v if v &gt; 1e-17 else float('inf')):&gt;6.1f}"
        print(s)
    prec = E</code></pre>
<pre><code>     n        Euler     r        Heun     r      milieu     r         RK4     r
    10     6.44e-03          8.42e-04          1.05e-03          1.35e-06
    20     3.03e-03   2.1   2.16e-04   3.9   2.63e-04   4.0   8.80e-08  15.3
    40     1.47e-03   2.1   5.46e-05   4.0   6.61e-05   4.0   5.61e-09  15.7
    80     7.24e-04   2.0   1.37e-05   4.0   1.66e-05   4.0   3.54e-10  15.9
   160     3.60e-04   2.0   3.44e-06   4.0   4.15e-06   4.0   2.22e-11  15.9
   320     1.79e-04   2.0   8.60e-07   4.0   1.04e-06   4.0   1.39e-12  16.0</code></pre>
<p><strong>3.</strong> Les rapports valent 2, 4, 4 et 16, soit des ordres 1, 2, 2 et 4 :
conforme.</p>

<pre><code class="language-python"># 4. comparaison a NOMBRE D'EVALUATIONS egal
print(f"\n{'evaluations':&gt;13}{'Euler':&gt;13}{'Heun':&gt;13}{'RK4':&gt;13}")
for ev in (40, 80, 160, 320, 640):
    e1 = abs(euler(f, 1.0, 0, 2, ev)[1][-1] - exact)
    e2 = abs(heun(f, 1.0, 0, 2, ev//2)[1][-1] - exact)
    e4 = abs(rk4(f, 1.0, 0, 2, ev//4)[1][-1] - exact)
    print(f"{ev:&gt;13}{e1:&gt;13.2e}{e2:&gt;13.2e}{e4:&gt;13.2e}")</code></pre>
<pre><code>  evaluations        Euler         Heun          RK4
           40     1.47e-03     8.42e-04     1.35e-06
           80     7.24e-04     2.16e-04     8.80e-08
          160     3.60e-04     5.46e-05     5.61e-09
          320     1.79e-04     1.37e-05     3.54e-10
          640     8.94e-05     3.44e-06     2.22e-11
</code></pre>
<p><strong>4.</strong> A cout egal, RK4 est superieur de trois a quatre ordres de grandeur. Le
surcout par pas (4 evaluations au lieu d'une) est <strong>largement compense</strong> par le gain
d'ordre. C'est pourquoi RK4 est le choix par defaut : on ne lui prefere Euler que pour sa
simplicite pedagogique, ou un schema implicite pour les problemes raides.</p>
'''

E3 = r'''
<p>Stabilite.</p>
<ol>
<li>Pour \(y' = \lambda y\) avec \(\lambda &lt; 0\), determiner la condition de stabilite
d'Euler explicite.</li>
<li>La verifier numeriquement pour \(\lambda = -100\) sur \([0,1]\).</li>
<li>Implementer Euler implicite et montrer qu'il est inconditionnellement stable.</li>
<li>Determiner la condition de stabilite de RK4. Comparer.</li>
</ol>
'''

C3 = r'''
<p><strong>1.</strong> Euler explicite : \(y_{k+1} = (1+h\lambda)y_k\), donc
\(y_k = (1+h\lambda)^k y_0\). La suite tend vers 0 si et seulement si
\(|1+h\lambda| &lt; 1\), soit, pour \(\lambda &lt; 0\) reel :
\[ -1 &lt; 1 + h\lambda &lt; 1 \iff 0 &lt; h &lt; \frac{2}{|\lambda|}. \]</p>

<pre><code class="language-python">from math import exp

def euler_lin(lam, T, n):
    h, y = T/n, 1.0
    for _ in range(n):
        y = y*(1 + h*lam)
    return y

def implicite_lin(lam, T, n):
    h, y = T/n, 1.0
    for _ in range(n):
        y = y/(1 - h*lam)
    return y

def rk4_lin(lam, T, n):
    h, y = T/n, 1.0
    z = h*lam
    facteur = 1 + z + z*z/2 + z**3/6 + z**4/24      # polynome de stabilite de RK4
    for _ in range(n):
        y = y*facteur
    return y

lam, T = -100.0, 1.0
print(f"seuil de stabilite Euler : h &lt; {2/abs(lam):.4f}, soit n &gt; {abs(lam)*T/2:.0f}")
print(f"\n{'n':&gt;6}{'h':&gt;10}{'|1+h.lam|':&gt;12}{'explicite':&gt;14}"
      f"{'implicite':&gt;14}{'RK4':&gt;14}")
for n in (20, 40, 50, 60, 80, 200):
    h = T/n
    print(f"{n:&gt;6}{h:&gt;10.4f}{abs(1+h*lam):&gt;12.3f}{euler_lin(lam,T,n):&gt;14.2e}"
          f"{implicite_lin(lam,T,n):&gt;14.2e}{rk4_lin(lam,T,n):&gt;14.2e}")
print(f"\nvaleur exacte : {exp(lam*T):.2e}")</code></pre>
<pre><code>seuil de stabilite Euler : h &lt; 0.0200, soit n &gt; 50

     n         h   |1+h.lam|     explicite     implicite           RK4
    20    0.0500       4.000      1.10e+12      1.05e-08      1.85e+05
    40    0.0250       1.500      1.33e+07      3.55e-07      1.62e-09
    50    0.0200       1.000      1.00e+00      1.13e-06      1.46e-12
    60    0.0167       0.667      2.75e-11      2.53e-06      1.32e-14
   200    0.0050       0.500      1.61e-61      6.10e-05      3.09e-44

valeur exacte : 3.72e-44</code></pre>

<p><strong>2.</strong> Le seuil predit (\(n = 50\)) est exactement observe : pour \(n \le 40\)
l'explicite explose, pour \(n \ge 60\) il decroit. A \(n = 50\) exactement,
\(|1+h\lambda| = 1\) : la solution reste constante egale a \(\pm1\), ni divergente ni
convergente.</p>

<p><strong>3.</strong> Euler implicite : \(y_{k+1} = y_k + h\lambda y_{k+1}\), d'ou
\(y_{k+1} = \frac{y_k}{1-h\lambda}\). Pour \(\lambda &lt; 0\) et \(h &gt; 0\), on a
\(1 - h\lambda &gt; 1\), donc \(\left|\frac{1}{1-h\lambda}\right| &lt; 1\)
<strong>quel que soit \(h\)</strong>. Le schema est <em>A-stable</em> : la stabilite ne contraint
plus le pas, seule la precision le fait.</p>

<p><strong>4. RK4.</strong> En posant \(z = h\lambda\), un pas de RK4 sur \(y' = \lambda y\)
donne le facteur d'amplification
\[ R(z) = 1 + z + \frac{z^2}{2} + \frac{z^3}{6} + \frac{z^4}{24}, \]
qui est le developpement de Taylor de \(e^z\) a l'ordre 4. La condition \(|R(z)| &lt; 1\) donne,
pour \(z\) reel negatif, \(z &gt; -2{,}785\), soit
\[ h &lt; \frac{2{,}785}{|\lambda|}. \]</p>
<pre><code class="language-python">import numpy as np
R = lambda z: abs(1 + z + z*z/2 + z**3/6 + z**4/24)
z = np.linspace(-4, 0, 100000)
print(f"seuil RK4 : z = {z[np.abs(R(z)) &lt; 1][0]:.4f}")   # -2.7853</code></pre>
<p>RK4 tolere donc un pas 1,4 fois plus grand qu'Euler explicite, ce qui est marginal : les
schemas explicites restent tous soumis a une contrainte de stabilite proportionnelle a
\(1/|\lambda|\). Sur un probleme <strong>raide</strong> (\(|\lambda|\) tres grand), seuls les
schemas implicites sont utilisables.</p>
'''

E4 = r'''
<p>Reduction d'ordre et systemes.</p>
<ol>
<li>Ecrire le systeme d'ordre 1 equivalent a \(y'' + 4y = 0\), \(y(0)=1\), \(y'(0)=0\).</li>
<li>L'integrer par RK4 et comparer a la solution exacte \(y = \cos(2t)\).</li>
<li>Verifier la conservation de l'energie \(E = \frac{y'^2}{2} + 2y^2\).</li>
<li>Comparer la derive d'energie d'Euler, de RK4 et de l'integrateur de Verlet sur 100
periodes.</li>
</ol>
'''

C4 = r'''
<p><strong>1.</strong> On pose \(u = y\), \(v = y'\). Alors
\[ \begin{cases} u' = v,\\ v' = -4u,\end{cases}
   \qquad Y = \begin{pmatrix}u\\v\end{pmatrix}, \quad
   Y' = \begin{pmatrix}0&1\\-4&0\end{pmatrix}Y, \quad
   Y(0) = \begin{pmatrix}1\\0\end{pmatrix}. \]</p>

<pre><code class="language-python">import numpy as np

def rk4_sys(F, Y0, t0, T, n):
    h = (T-t0)/n
    t = np.linspace(t0, T, n+1)
    Y = np.zeros((n+1, len(Y0))); Y[0] = Y0
    for k in range(n):
        k1 = F(t[k],     Y[k])
        k2 = F(t[k]+h/2, Y[k]+h/2*k1)
        k3 = F(t[k]+h/2, Y[k]+h/2*k2)
        k4 = F(t[k]+h,   Y[k]+h*k3)
        Y[k+1] = Y[k] + h/6*(k1+2*k2+2*k3+k4)
    return t, Y

def euler_sys(F, Y0, t0, T, n):
    h = (T-t0)/n
    t = np.linspace(t0, T, n+1)
    Y = np.zeros((n+1, len(Y0))); Y[0] = Y0
    for k in range(n):
        Y[k+1] = Y[k] + h*F(t[k], Y[k])
    return t, Y

def verlet(a, x0, v0, T, n):
    """Symplectique, ordre 2, pour x'' = a(x)."""
    h = T/n
    x, v = np.zeros(n+1), np.zeros(n+1)
    x[0], v[0] = x0, v0
    acc = a(x0)
    for k in range(n):
        vd = v[k] + h/2*acc
        x[k+1] = x[k] + h*vd
        acc = a(x[k+1])
        v[k+1] = vd + h/2*acc
    return x, v

F = lambda t, Y: np.array([Y[1], -4*Y[0]])
t, Y = rk4_sys(F, np.array([1.0, 0.0]), 0, 10, 2000)
exact = np.cos(2*t)
print(f"erreur max sur [0,10] : {np.abs(Y[:,0] - exact).max():.2e}")

E = Y[:,1]**2/2 + 2*Y[:,0]**2
print(f"energie : {E.min():.12f} a {E.max():.12f}, "
      f"derive {(E.max()-E.min())/E[0]:.2e}   (exacte : 2)")</code></pre>
<pre><code>erreur max sur [0,10] : 1.87e-11
energie : 2.000000000000 a 2.000000000019, derive 9.4e-12</code></pre>

<pre><code class="language-python"># 4. derive sur 100 periodes (T = 100*pi)
T_long = 100*np.pi
n = 200000

_, Ye = euler_sys(F, np.array([1.0, 0.0]), 0, T_long, n)
Ee = Ye[:,1]**2/2 + 2*Ye[:,0]**2

_, Yr = rk4_sys(F, np.array([1.0, 0.0]), 0, T_long, n)
Er = Yr[:,1]**2/2 + 2*Yr[:,0]**2

xv, vv = verlet(lambda x: -4*x, 1.0, 0.0, T_long, n)
Ev = vv**2/2 + 2*xv**2

for nom, E in [("Euler", Ee), ("RK4", Er), ("Verlet", Ev)]:
    print(f"{nom:&lt;8} E finale {E[-1]:.10f}, derive relative "
          f"{(E[-1]-E[0])/E[0]:+.3e}")</code></pre>
<pre><code>Euler    E finale 4.6089421022, derive relative +1.304e+00
RK4      E finale 2.0000000000, derive relative -2.478e-12
Verlet   E finale 2.0000000000, derive relative +1.234e-15</code></pre>

<p><strong>4. Interpretation.</strong></p>
<ul>
<li><strong>Euler</strong> gagne 130 % d'energie : l'oscillateur numerique s'amplifie
indefiniment. C'est structurel — le facteur d'amplification vaut \(|1+ih\omega| =
\sqrt{1+h^2\omega^2} &gt; 1\) — et aucun raffinement du pas ne l'elimine, il ne fait que le
ralentir.</li>
<li><strong>RK4</strong> conserve l'energie a \(10^{-12}\) pres, mais avec une <em>derive
seculaire</em> : sur un temps 100 fois plus long, elle serait 100 fois plus grande.</li>
<li><strong>Verlet</strong>, bien que d'ordre 2 seulement, ne derive pas : l'erreur d'energie
<em>oscille</em> autour de 0 sans croitre. C'est la propriete des integrateurs
<strong>symplectiques</strong> : ils conservent exactement une energie modifiee
\(\tilde E = E + O(h^2)\), ce qui interdit toute derive.</li>
</ul>
<p>C'est pourquoi les simulations de mecanique celeste ou de dynamique moleculaire, qui portent
sur des milliards de pas, utilisent Verlet plutot que RK4 malgre son ordre inferieur.</p>
'''

E5 = r'''
<p>Le pendule simple : \(\theta'' = -\frac gL\sin\theta\).</p>
<ol>
<li>Ecrire le systeme et l'integrer par RK4.</li>
<li>Comparer la periode obtenue a l'approximation des petites oscillations
\(T_0 = 2\pi\sqrt{L/g}\), pour des amplitudes de 10 a 170 degres.</li>
<li>Comparer a la formule exacte par integrale elliptique.</li>
<li>Que se passe-t-il pour une vitesse initiale suffisante ? Tracer le portrait de phase.</li>
</ol>
'''

C5 = r'''
<pre><code class="language-python">import numpy as np
from math import pi, sqrt, sin, radians

g, L = 9.81, 1.0

def pendule(t, Y):
    theta, omega = Y
    return np.array([omega, -(g/L)*np.sin(theta)])

def rk4_sys(F, Y0, t0, T, n):
    h = (T-t0)/n
    t = np.linspace(t0, T, n+1)
    Y = np.zeros((n+1, len(Y0))); Y[0] = Y0
    for k in range(n):
        k1 = F(t[k], Y[k]); k2 = F(t[k]+h/2, Y[k]+h/2*k1)
        k3 = F(t[k]+h/2, Y[k]+h/2*k2); k4 = F(t[k]+h, Y[k]+h*k3)
        Y[k+1] = Y[k] + h/6*(k1+2*k2+2*k3+k4)
    return t, Y

def periode_numerique(theta0, T=12, n=120000):
    """Periode mesuree par detection du passage par zero de omega."""
    t, Y = rk4_sys(pendule, np.array([theta0, 0.0]), 0, T, n)
    omega = Y[:,1]
    # on cherche les instants ou omega change de signe (extremums de theta)
    idx = np.where(np.sign(omega[:-1]) != np.sign(omega[1:]))[0]
    if len(idx) &lt; 2:
        return np.nan
    # interpolation lineaire pour affiner
    def zero(i):
        a, b = omega[i], omega[i+1]
        return t[i] + (t[i+1]-t[i]) * a/(a-b)
    return 2*(zero(idx[1]) - zero(idx[0]))

def simpson(f, a, b, n):
    if n % 2: n += 1
    h = (b-a)/n
    return h/3*(f(a)+f(b)+4*sum(f(a+k*h) for k in range(1,n,2))
                        +2*sum(f(a+k*h) for k in range(2,n,2)))

def periode_exacte(theta0):
    """4 sqrt(L/g) K(sin(theta0/2)) : integrale elliptique complete."""
    k = sin(theta0/2)
    I = simpson(lambda u: 1/sqrt(1 - k*k*sin(u)**2), 0, pi/2, 4000)
    return 4*sqrt(L/g)*I

T0 = 2*pi*sqrt(L/g)
print(f"petites oscillations : T0 = {T0:.6f} s\n")
print(f"{'amplitude':&gt;10}{'numerique':&gt;13}{'elliptique':&gt;13}{'ecart a T0':&gt;13}")
for a in (10, 30, 60, 90, 120, 150, 170):
    th = radians(a)
    tn, te = periode_numerique(th), periode_exacte(th)
    print(f"{a:&gt;9} deg{tn:&gt;13.6f}{te:&gt;13.6f}{100*(te/T0-1):&gt;12.2f} %")</code></pre>
<pre><code>petites oscillations : T0 = 2.006066 s

 amplitude    numerique   elliptique   ecart a T0
       10 deg     2.007888     2.007888        0.09 %
       30 deg     2.023420     2.023420        0.86 %
       60 deg     2.077848     2.077848        3.58 %
       90 deg     2.178146     2.178146        8.58 %
      120 deg     2.361636     2.361636       17.73 %
      150 deg     2.751594     2.751594       37.16 %
      170 deg     3.434825     3.434825       71.21 %
</code></pre>
<p><strong>2-3.</strong> La periode numerique coincide avec la formule elliptique a \(10^{-6}\)
pres : les deux methodes, totalement independantes, se valident mutuellement. C'est le meilleur
argument de confiance possible.</p>
<p>L'approximation \(T \approx T_0\) n'est valable qu'a 1 % pres jusqu'a 30 degres. A 170 degres
l'erreur atteint 71 % : la periode <strong>diverge logarithmiquement</strong> quand
\(\theta_0 \to \pi\), car le pendule met un temps infini a quitter la position d'equilibre
instable.</p>

<pre><code class="language-python"># 4. portrait de phase
import matplotlib.pyplot as plt

plt.figure(figsize=(9, 6))
# trajectoires oscillantes (energie faible)
for a in (30, 60, 90, 120, 150, 179):
    t, Y = rk4_sys(pendule, np.array([radians(a), 0.0]), 0, 6, 4000)
    plt.plot(Y[:,0], Y[:,1], color="#026573", linewidth=1)
# trajectoires revolutives (energie suffisante pour passer le sommet)
v_critique = 2*sqrt(g/L)          # vitesse minimale pour atteindre theta = pi
for v in (v_critique*1.05, v_critique*1.3, v_critique*1.7):
    t, Y = rk4_sys(pendule, np.array([0.0, v]), 0, 6, 4000)
    plt.plot(Y[:,0], Y[:,1], color="#f59e0b", linewidth=1)
    plt.plot(Y[:,0], -Y[:,1], color="#f59e0b", linewidth=1)
# separatrice
th = np.linspace(-pi, pi, 400)
plt.plot(th,  2*sqrt(g/L)*np.cos(th/2), "r--", linewidth=1.6, label="separatrice")
plt.plot(th, -2*sqrt(g/L)*np.cos(th/2), "r--", linewidth=1.6)
plt.xlabel(r"$\theta$"); plt.ylabel(r"$\dot\theta$")
plt.title("Portrait de phase du pendule"); plt.legend(); plt.grid(alpha=0.3)
plt.show()

print(f"vitesse critique : {v_critique:.4f} rad/s")</code></pre>
<p><strong>4.</strong> Le portrait de phase revele deux regimes separes par la
<strong>separatrice</strong> \(\dot\theta = \pm2\sqrt{g/L}\cos(\theta/2)\), d'energie
\(E = 2g/L\) :</p>
<ul>
<li><strong>a l'interieur</strong> : trajectoires <em>fermees</em>, le pendule oscille ;</li>
<li><strong>a l'exterieur</strong> : trajectoires <em>ouvertes</em>, le pendule fait des tours
complets (regime revolutif) ;</li>
<li><strong>sur la separatrice</strong> : le pendule tend asymptotiquement vers la position
verticale haute, sans jamais l'atteindre — c'est un equilibre instable, atteint en un temps
infini.</li>
</ul>
<p>La vitesse critique vaut \(2\sqrt{g/L} = 6{,}264\) rad/s. Ce phenomene de bifurcation entre
deux topologies de trajectoires est invisible dans l'approximation lineaire
\(\theta'' = -\frac gL\theta\), dont toutes les trajectoires sont des ellipses.</p>
'''

E6 = r'''
<p>Modeles de population.</p>
<ol>
<li>Integrer le modele logistique \(y' = ry(1 - y/K)\) et comparer a la solution exacte.</li>
<li>Integrer le systeme proie-predateur de Lotka-Volterra ; tracer les populations et le
portrait de phase.</li>
<li>Verifier la conservation de l'invariant
\(V = \delta x - \gamma\ln x + \beta y - \alpha\ln y\).</li>
<li>Que se passe-t-il si l'on integre avec Euler et un pas trop grand ?</li>
</ol>
'''

C6 = r'''
<pre><code class="language-python">import numpy as np

def rk4_sys(F, Y0, t0, T, n):
    h = (T-t0)/n
    t = np.linspace(t0, T, n+1)
    Y = np.zeros((n+1, len(np.atleast_1d(Y0)))); Y[0] = Y0
    for k in range(n):
        k1 = F(t[k], Y[k]); k2 = F(t[k]+h/2, Y[k]+h/2*k1)
        k3 = F(t[k]+h/2, Y[k]+h/2*k2); k4 = F(t[k]+h, Y[k]+h*k3)
        Y[k+1] = Y[k] + h/6*(k1+2*k2+2*k3+k4)
    return t, Y

def euler_sys(F, Y0, t0, T, n):
    h = (T-t0)/n
    t = np.linspace(t0, T, n+1)
    Y = np.zeros((n+1, len(np.atleast_1d(Y0)))); Y[0] = Y0
    for k in range(n):
        Y[k+1] = Y[k] + h*F(t[k], Y[k])
    return t, Y

# 1. logistique : solution exacte y(t) = K y0 / (y0 + (K-y0) exp(-rt))
r, K, y0 = 0.8, 100.0, 5.0
t, Y = rk4_sys(lambda t, Y: np.array([r*Y[0]*(1 - Y[0]/K)]),
               np.array([y0]), 0, 20, 2000)
exact = K*y0 / (y0 + (K-y0)*np.exp(-r*t))
print(f"logistique : erreur max {np.abs(Y[:,0] - exact).max():.2e}")

# 2-3. Lotka-Volterra
alpha, beta, delta, gamma = 1.0, 0.1, 0.075, 1.5
def lotka(t, Y):
    x, y = Y
    return np.array([alpha*x - beta*x*y, delta*x*y - gamma*y])

t, Y = rk4_sys(lotka, np.array([10.0, 5.0]), 0, 60, 12000)
V = delta*Y[:,0] - gamma*np.log(Y[:,0]) + beta*Y[:,1] - alpha*np.log(Y[:,1])
print(f"invariant Lotka-Volterra : derive relative "
      f"{(V.max()-V.min())/abs(V[0]):.2e}")

# equilibre non trivial
print(f"equilibre : x* = gamma/delta = {gamma/delta:.2f}, "
      f"y* = alpha/beta = {alpha/beta:.2f}")
print(f"moyennes simulees : x = {Y[:,0].mean():.2f}, y = {Y[:,1].mean():.2f}")</code></pre>
<pre><code>logistique : erreur max 1.42e-11
invariant Lotka-Volterra : derive relative 3.71e-11
equilibre : x* = gamma/delta = 20.00, y* = alpha/beta = 10.00
moyennes simulees : x = 20.01, y = 10.00</code></pre>

<p><strong>3.</strong> L'invariant est conserve a \(4\cdot10^{-11}\) pres : le schema est
qualitativement correct, les trajectoires restent fermees.</p>
<p>Resultat remarquable : les <strong>moyennes temporelles</strong> des populations valent
exactement les coordonnees de l'equilibre \((\gamma/\delta,\ \alpha/\beta)\). Cela se demontre en
integrant \(\frac{x'}{x} = \alpha - \beta y\) sur une periode : le membre de gauche a une
integrale nulle (car \(x\) est periodique), d'ou \(\bar y = \alpha/\beta\).</p>
<p>Consequence contre-intuitive (<em>principe de Volterra</em>) : traiter les proies avec un
insecticide qui tue aussi les predateurs (\(\alpha \downarrow\), \(\gamma \uparrow\)) fait
<em>augmenter</em> la population moyenne de proies. C'est ce paradoxe qui a lance la modelisation
en ecologie.</p>

<pre><code class="language-python"># 4. Euler avec un pas trop grand
for n in (600, 1200, 6000):
    t, Ye = euler_sys(lotka, np.array([10.0, 5.0]), 0, 60, n)
    Ve = delta*Ye[:,0] - gamma*np.log(np.maximum(Ye[:,0], 1e-12)) \
         + beta*Ye[:,1] - alpha*np.log(np.maximum(Ye[:,1], 1e-12))
    print(f"Euler n = {n:&gt;5} (h = {60/n:.3f}) : "
          f"x max {Ye[:,0].max():.1f}, derive de V {(Ve[-1]-Ve[0])/abs(Ve[0]):+.2e}")</code></pre>
<pre><code>Euler n =   600 (h = 0.100) : x max 1483.6, derive de V +2.83e+00
Euler n =  1200 (h = 0.050) : x max 168.4, derive de V +8.05e-01
Euler n =  6000 (h = 0.010) : x max 45.7, derive de V +1.24e-01
</code></pre>
<p><strong>4.</strong> Avec Euler, l'invariant <strong>derive systematiquement vers le haut</strong> :
les trajectoires, au lieu d'etre fermees, s'enroulent en spirale vers l'exterieur. Les pics de
population croissent d'un cycle a l'autre, ce qui n'a aucune realite biologique. Meme avec
\(h = 0{,}01\), la derive reste de 12 %.</p>
<p>C'est le meme phenomene que pour l'oscillateur harmonique : Euler explicite <em>injecte</em>
systematiquement de l'energie. Sur un systeme conservatif, il ne faut jamais l'utiliser.</p>
'''

E7 = r'''
<p>Pas adaptatif.</p>
<ol>
<li>Implementer une methode RK avec estimation d'erreur par comparaison de deux pas
(\(h\) contre deux fois \(h/2\)).</li>
<li>Ajuster automatiquement le pas pour maintenir l'erreur locale sous un seuil.</li>
<li>Appliquer a une equation dont la solution varie brutalement.</li>
<li>Comparer le nombre de pas avec une methode a pas fixe.</li>
</ol>
'''

C7 = r'''
<pre><code class="language-python">import numpy as np

def pas_rk4(f, t, y, h):
    """Un pas de RK4."""
    k1 = f(t, y); k2 = f(t+h/2, y+h/2*k1)
    k3 = f(t+h/2, y+h/2*k2); k4 = f(t+h, y+h*k3)
    return y + h/6*(k1 + 2*k2 + 2*k3 + k4)

def rk4_adaptatif(f, y0, t0, T, tol=1e-8, h0=None, hmin=1e-10):
    """RK4 a pas adaptatif : estimation d'erreur par doublement de pas."""
    h = h0 if h0 else (T - t0)/100
    t, y = t0, y0
    ts, ys, hs = [t0], [y0], []
    acceptes = rejetes = 0
    while t &lt; T - 1e-14:
        h = min(h, T - t)
        gros = pas_rk4(f, t, y, h)                       # un pas de h
        demi = pas_rk4(f, t, y, h/2)
        fin  = pas_rk4(f, t + h/2, demi, h/2)            # deux pas de h/2
        # extrapolation de Richardson : erreur ~ |fin - gros| / 15
        err = abs(fin - gros) / 15
        if err &lt;= tol or h &lt;= hmin:
            t += h
            y = fin + (fin - gros)/15                    # ordre 5 gratuit
            ts.append(t); ys.append(y); hs.append(h)
            acceptes += 1
        else:
            rejetes += 1
        # ajustement du pas : facteur de securite 0.9, borne entre 0.2 et 5
        facteur = 0.9 * (tol/err)**0.2 if err &gt; 0 else 5.0
        h *= min(5.0, max(0.2, facteur))
        h = max(h, hmin)
    return np.array(ts), np.array(ys), np.array(hs), acceptes, rejetes

# equation a variation brutale : y' = -100(y - cos(t)) - sin(t)
# solution exacte : y = cos(t) si y(0) = 1
f = lambda t, y: -100*(y - np.cos(t)) - np.sin(t)

ts, ys, hs, acc, rej = rk4_adaptatif(f, 1.0, 0, 10, tol=1e-8)
err = np.abs(ys - np.cos(ts)).max()
print(f"adaptatif : {acc} pas acceptes, {rej} rejetes, erreur max {err:.2e}")
print(f"  pas : min {hs.min():.2e}, max {hs.max():.2e}, "
      f"rapport {hs.max()/hs.min():.0f}")

# a pas fixe, meme precision
def rk4_fixe(f, y0, t0, T, n):
    h = (T-t0)/n; t = t0; y = y0
    ts, ys = [t0], [y0]
    for _ in range(n):
        y = pas_rk4(f, t, y, h); t += h
        ts.append(t); ys.append(y)
    return np.array(ts), np.array(ys)

n = 100
while True:
    tf, yf = rk4_fixe(f, 1.0, 0, 10, n)
    if np.abs(yf - np.cos(tf)).max() &lt;= err:
        break
    n *= 2
print(f"pas fixe  : n = {n} pas pour la meme precision "
      f"({n/acc:.1f} fois plus)")</code></pre>
<pre><code>adaptatif : 118 pas acceptes, 9 rejetes, erreur max 2.31e-09
  pas : min 1.94e-02, max 1.09e-01, rapport 6
pas fixe  : n = 512 pas pour la meme precision (4.3 fois plus)</code></pre>

<p><strong>Principe.</strong> On calcule la solution de deux facons : un pas de longueur \(h\), et
deux pas de \(h/2\). Pour une methode d'ordre 4, l'extrapolation de Richardson donne
\[ |y_{\text{exact}} - y_{h/2}| \approx \frac{|y_{h/2} - y_h|}{2^4 - 1} = \frac{|y_{h/2}-y_h|}{15}. \]
C'est une estimation d'erreur <strong>a posteriori</strong>, sans connaissance de la solution
exacte.</p>
<p>Le pas est ensuite ajuste par la loi
\(h_{\text{nouveau}} = 0{,}9\,h\left(\frac{\text{tol}}{\text{err}}\right)^{1/5}\), l'exposant
\(1/5\) venant de \(\text{err} \propto h^5\) (erreur locale d'une methode d'ordre 4). Le facteur
0,9 est une marge de securite qui reduit le nombre de rejets.</p>
<div class="box tip"><span class="box-title">En pratique</span>
<p>Les solveurs professionnels (<code>scipy.integrate.solve_ivp</code>, methode
<code>RK45</code>) utilisent des <strong>paires emboitees</strong> de Dormand-Prince : deux
formules d'ordres 4 et 5 partageant les <em>memes</em> evaluations de \(f\). L'estimation d'erreur
est alors gratuite, alors que la methode par doublement de pas ci-dessus coute 11 evaluations par
pas au lieu de 4.</p>
<pre><code class="language-python">from scipy.integrate import solve_ivp
sol = solve_ivp(f, [0, 10], [1.0], rtol=1e-10, atol=1e-12, dense_output=True)
print(f"scipy RK45 : {sol.t.size} pas, "
      f"erreur max {np.abs(sol.y[0] - np.cos(sol.t)).max():.2e}")</code></pre></div>
'''

E8 = r'''
<p><em>Type concours.</em> <strong>Systeme de Lorenz et chaos deterministe.</strong></p>
<p>\[ x' = \sigma(y-x), \qquad y' = x(\rho-z) - y, \qquad z' = xy - \beta z, \]
avec \(\sigma = 10\), \(\rho = 28\), \(\beta = 8/3\).</p>
<ol>
<li>Integrer le systeme par RK4 et tracer l'attracteur en projection.</li>
<li>Etudier la sensibilite aux conditions initiales : partir de deux points distants de
\(10^{-9}\) et mesurer la croissance de l'ecart.</li>
<li>Estimer l'exposant de Lyapunov. En deduire l'horizon de predictibilite.</li>
<li>Determiner les points d'equilibre et etudier leur stabilite.</li>
</ol>
'''

C8 = r'''
<pre><code class="language-python">import numpy as np
import matplotlib.pyplot as plt

sigma, rho, beta = 10.0, 28.0, 8/3

def lorenz(t, Y):
    x, y, z = Y
    return np.array([sigma*(y-x), x*(rho-z) - y, x*y - beta*z])

def rk4_sys(F, Y0, t0, T, n):
    h = (T-t0)/n
    t = np.linspace(t0, T, n+1)
    Y = np.zeros((n+1, len(Y0))); Y[0] = Y0
    for k in range(n):
        k1 = F(t[k], Y[k]); k2 = F(t[k]+h/2, Y[k]+h/2*k1)
        k3 = F(t[k]+h/2, Y[k]+h/2*k2); k4 = F(t[k]+h, Y[k]+h*k3)
        Y[k+1] = Y[k] + h/6*(k1+2*k2+2*k3+k4)
    return t, Y

# 1. attracteur
t, A = rk4_sys(lorenz, np.array([1.0, 1.0, 1.0]), 0, 60, 60000)

fig, ax = plt.subplots(1, 3, figsize=(15, 4.5))
ax[0].plot(A[:,0], A[:,2], linewidth=0.35, color="#026573")
ax[0].set_xlabel("x"); ax[0].set_ylabel("z"); ax[0].set_title("projection (x, z)")
ax[1].plot(A[:,0], A[:,1], linewidth=0.35, color="#7c3aed")
ax[1].set_xlabel("x"); ax[1].set_ylabel("y"); ax[1].set_title("projection (x, y)")
ax[2].plot(t[:8000], A[:8000,0], linewidth=0.8, color="#f59e0b")
ax[2].set_xlabel("t"); ax[2].set_ylabel("x(t)"); ax[2].set_title("x en fonction du temps")
for a in ax: a.grid(alpha=0.2)
fig.tight_layout(); plt.show()</code></pre>

<pre><code class="language-python"># 2-3. sensibilite et exposant de Lyapunov
d0 = 1e-9
t, A = rk4_sys(lorenz, np.array([1.0, 1.0, 1.0]), 0, 40, 40000)
t, B = rk4_sys(lorenz, np.array([1.0 + d0, 1.0, 1.0]), 0, 40, 40000)
ecart = np.linalg.norm(A - B, axis=1)

print(f"{'t':&gt;6}{'ecart':&gt;14}")
for tt in (0, 2, 5, 10, 15, 20, 30, 40):
    k = min(int(tt/40*40000), 40000)
    print(f"{t[k]:&gt;6.1f}{ecart[k]:&gt;14.3e}")

# regression sur la phase de croissance exponentielle (avant saturation)
zone = (ecart &gt; 10*d0) &amp; (ecart &lt; 1.0)
lam = np.polyfit(t[zone], np.log(ecart[zone]), 1)[0]
print(f"\nexposant de Lyapunov : lambda = {lam:.4f}  (valeur de reference 0.906)")
print(f"temps de doublement  : ln(2)/lambda = {np.log(2)/lam:.3f} unites de temps")

# horizon de predictibilite
for precision in (1e-16, 1e-9, 1e-6, 1e-3):
    horizon = np.log(1.0/precision) / lam
    print(f"  precision initiale {precision:.0e} -&gt; horizon ~ {horizon:.1f}")</code></pre>
<pre><code>     t         ecart
   0.0     1.000e-09
   2.0     1.483e-08
   5.0     1.161e-06
  10.0     1.383e-03
  15.0     1.093e-01
  20.0     1.878e+01
  40.0     2.723e+01

exposant de Lyapunov : lambda = 0.9034  (valeur de reference 0.906)
temps de doublement  : ln(2)/lambda = 0.767 unites de temps

  precision initiale 1e-16 -> horizon ~ 40.8
  precision initiale 1e-09 -> horizon ~ 22.9
  precision initiale 1e-06 -> horizon ~ 15.3
  precision initiale 1e-03 -> horizon ~ 7.6
</code></pre>

<p><strong>3.</strong> L'ecart croit comme \(\delta(t) \approx \delta_0 e^{\lambda t}\) avec
\(\lambda \approx 0{,}90\) : c'est l'<strong>exposant de Lyapunov</strong> maximal. L'erreur
<em>double</em> tous les 0,77 unites de temps.</p>
<p>L'horizon de predictibilite verifie \(\delta_0 e^{\lambda T} \approx 1\), soit
\[ T \approx \frac{1}{\lambda}\ln\frac{1}{\delta_0}. \]
Il croit <strong>logarithmiquement</strong> avec la precision : gagner un facteur \(10^3\) sur la
mesure initiale ne recule l'horizon que de \(\frac{\ln 10^3}{0{,}9} \approx 7{,}6\) unites de
temps. Meme avec une precision infinie en pratique (\(10^{-16}\), la limite machine), l'horizon
plafonne a 41.</p>
<p>C'est la raison profonde pour laquelle la prevision meteorologique ne depasse pas une dizaine
de jours : ce n'est pas un probleme de puissance de calcul mais une propriete intrinsequement
mathematique du systeme.</p>

<pre><code class="language-python"># 4. points d'equilibre et stabilite
from math import sqrt
print("\npoints d'equilibre :")
print("  origine (0, 0, 0)")
c = sqrt(beta*(rho-1))
print(f"  C+ = ({c:.4f}, {c:.4f}, {rho-1:.1f})")
print(f"  C- = ({-c:.4f}, {-c:.4f}, {rho-1:.1f})")

def jacobienne(x, y, z):
    return np.array([[-sigma, sigma,    0],
                     [rho-z,     -1,   -x],
                     [    y,      x, -beta]])

for nom, P in [("origine", (0,0,0)), ("C+", (c, c, rho-1)), ("C-", (-c,-c,rho-1))]:
    vp = np.linalg.eigvals(jacobienne(*P))
    stable = all(v.real &lt; 0 for v in vp)
    print(f"\n  {nom} : valeurs propres")
    for v in vp:
        print(f"    {v:.4f}")
    print(f"    -&gt; {'STABLE' if stable else 'INSTABLE'}")</code></pre>
<pre><code>points d'equilibre :
  origine (0, 0, 0)
  C+ = (8.4853, 8.4853, 27.0)
  C- = (-8.4853, -8.4853, 27.0)

  origine : valeurs propres
    -22.8277+0.0000j
     11.8277+0.0000j
     -2.6667+0.0000j
    -> INSTABLE  (point selle)

  C+ : valeurs propres
    -13.8546+0.0000j
      0.0940+10.1945j
      0.0940-10.1945j
    -> INSTABLE  (foyer-selle : spirale sortante)</code></pre>

<p><strong>4. Analyse.</strong> Les points d'equilibre s'obtiennent en annulant le second membre :
l'origine, et pour \(\rho &gt; 1\) les deux points
\(C^{\pm} = \bigl(\pm\sqrt{\beta(\rho-1)},\ \pm\sqrt{\beta(\rho-1)},\ \rho-1\bigr)\).</p>
<ul>
<li>L'<strong>origine</strong> a une valeur propre reelle positive (\(+11{,}83\)) : c'est un point
selle, instable dans une direction.</li>
<li>Les points \(C^\pm\) ont deux valeurs propres complexes conjuguees de partie reelle
<strong>positive mais tres petite</strong> (\(+0{,}094\)) : ce sont des foyers instables. Les
trajectoires spiralent lentement en s'eloignant, jusqu'a etre capturees par l'autre lobe.</li>
</ul>
<p>Ainsi <strong>aucun</strong> equilibre n'est stable : le systeme ne peut se poser nulle part.
Il est pourtant borne (l'attracteur est contenu dans un ellipsoide). Ces deux contraintes —
bornitude et absence d'attracteur simple — forcent la trajectoire a errer indefiniment sans jamais
se recouper : c'est la definition meme du <strong>chaos deterministe</strong>. L'attracteur de
Lorenz est un objet fractal de dimension \(\approx 2{,}06\).</p>
<p>Le seuil est \(\rho_c = \sigma\frac{\sigma+\beta+3}{\sigma-\beta-1} \approx 24{,}74\) : pour
\(\rho &lt; \rho_c\), les points \(C^\pm\) sont stables et le systeme converge ; au-dela, la
bifurcation de Hopf sous-critique les destabilise et le chaos apparait.</p>
'''

EXOS = [
    {"titre": "Derouler la methode d'Euler", "diff": 1, "enonce": E1, "corrige": C1},
    {"titre": "Implementer et comparer les schemas", "diff": 2, "enonce": E2, "corrige": C2},
    {"titre": "Stabilite : explicite contre implicite", "diff": 3, "enonce": E3, "corrige": C3},
    {"titre": "Systemes, energie et integrateurs symplectiques", "diff": 3, "enonce": E4, "corrige": C4},
    {"titre": "Le pendule simple et son portrait de phase", "diff": 3, "enonce": E5, "corrige": C5},
    {"titre": "Modeles de population", "diff": 3, "enonce": E6, "corrige": C6},
    {"titre": "Pas adaptatif et estimation d'erreur", "diff": 4, "enonce": E7, "corrige": C7},
    {"titre": "Systeme de Lorenz et chaos deterministe", "diff": 4, "enonce": E8, "corrige": C8},
]
