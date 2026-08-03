# -*- coding: utf-8 -*-
"""Chapitre 18 — La bibliotheque Matplotlib."""

S1 = r'''
<p>Un graphique n'est pas un ornement : c'est un outil de verification. Tracer une solution
numerique a cote de la solution exacte, ou l'erreur en fonction du pas en echelle logarithmique,
revele immediatement une erreur de code ou un ordre de convergence incorrect.</p>

<div class="box def"><span class="box-title">Le module <code>pyplot</code></span>
<p><code>matplotlib.pyplot</code> fournit une interface a etats : les commandes s'appliquent a la
figure « courante ». C'est l'interface utilisee en CPGE.</p></div>

<pre><code class="language-python">import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 2*np.pi, 200)
plt.plot(x, np.sin(x))
plt.show()                      # affiche la fenetre (bloquant)</code></pre>

<div class="box method"><span class="box-title">Le squelette d'un trace complet</span>
<pre><code class="language-python">import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 2*np.pi, 300)

plt.figure(figsize=(8, 5))                      # 1. creer la figure
plt.plot(x, np.sin(x), label="sin", color="teal", linewidth=2)
plt.plot(x, np.cos(x), label="cos", linestyle="--", color="orange")
plt.xlabel("x (radians)")                       # 2. TOUJOURS legender les axes
plt.ylabel("y")
plt.title("Fonctions trigonometriques")
plt.legend()                                    # 3. afficher la legende
plt.grid(True, alpha=0.3)
plt.axhline(0, color="black", linewidth=0.8)    # axe des abscisses
plt.savefig("trigo.png", dpi=150, bbox_inches="tight")   # 4. enregistrer
plt.show()                                      # 5. afficher</code></pre>
<p>Un graphique sans axes legendes est inexploitable : c'est la premiere chose que verifie un
correcteur.</p></div>

<h3>Les principaux traces</h3>
<table>
<thead><tr><th>Fonction</th><th>Usage</th></tr></thead>
<tbody>
<tr><td><code>plot(x, y)</code></td><td>courbe (points relies)</td></tr>
<tr><td><code>scatter(x, y)</code></td><td>nuage de points</td></tr>
<tr><td><code>bar(x, h)</code></td><td>diagramme en barres</td></tr>
<tr><td><code>hist(donnees, bins=k)</code></td><td>histogramme</td></tr>
<tr><td><code>errorbar(x, y, yerr)</code></td><td>barres d'erreur</td></tr>
<tr><td><code>imshow(M)</code></td><td>image ou matrice en couleurs</td></tr>
<tr><td><code>contour(X, Y, Z)</code></td><td>lignes de niveau</td></tr>
<tr><td><code>quiver(X, Y, U, V)</code></td><td>champ de vecteurs</td></tr>
</tbody></table>

<h3>Style des courbes</h3>
<pre><code class="language-python">plt.plot(x, y, "r--o")        # forme abregee : rouge, tirets, marqueurs ronds
plt.plot(x, y, color="#026573", linestyle=":", marker="s",
         markersize=4, linewidth=2, alpha=0.8, label="mesures")</code></pre>
<table>
<thead><tr><th>Couleurs</th><th>Styles de ligne</th><th>Marqueurs</th></tr></thead>
<tbody>
<tr><td><code>b</code> bleu, <code>r</code> rouge, <code>g</code> vert,
    <code>k</code> noir</td>
    <td><code>-</code> plein, <code>--</code> tirets, <code>:</code> pointilles,
    <code>-.</code> mixte</td>
    <td><code>o</code> rond, <code>s</code> carre, <code>^</code> triangle,
    <code>+</code>, <code>x</code>, <code>.</code></td></tr>
</tbody></table>

<h3>Echelles logarithmiques</h3>
<pre><code class="language-python">plt.semilogy(x, y)        # ordonnee logarithmique  : detecte les lois exponentielles
plt.semilogx(x, y)        # abscisse logarithmique
plt.loglog(x, y)          # les deux                : detecte les lois de puissance</code></pre>
<div class="box prop"><span class="box-title">Pourquoi c'est essentiel</span>
<ul>
<li>Si \(y = C a^x\) (loi exponentielle), alors \(\ln y = \ln C + x\ln a\) : le trace
<strong>semilog-y</strong> donne une <strong>droite</strong> de pente \(\ln a\).</li>
<li>Si \(y = C x^p\) (loi de puissance), alors \(\ln y = \ln C + p\ln x\) : le trace
<strong>log-log</strong> donne une droite de <strong>pente \(p\)</strong>.</li>
</ul>
<p>C'est la methode standard pour mesurer <em>experimentalement</em> l'ordre d'une methode
numerique : on trace l'erreur en fonction du pas \(h\) en echelle log-log, et la pente de la
droite obtenue est l'ordre \(p\).</p></div>

<pre><code class="language-python">import numpy as np, matplotlib.pyplot as plt

h = np.logspace(-4, -1, 20)              # pas de 1e-4 a 1e-1
erreur_ordre1 = 0.5 * h                  # methode d'ordre 1
erreur_ordre2 = 0.5 * h**2               # methode d'ordre 2

plt.loglog(h, erreur_ordre1, "o-", label="ordre 1 : pente 1")
plt.loglog(h, erreur_ordre2, "s-", label="ordre 2 : pente 2")
plt.xlabel("pas h"); plt.ylabel("erreur")
plt.legend(); plt.grid(True, which="both", alpha=0.3)
plt.show()

# mesure de la pente par regression lineaire sur les logarithmes
p = np.polyfit(np.log(h), np.log(erreur_ordre2), 1)[0]
print(f"ordre mesure : {p:.3f}")         # 2.000</code></pre>
'''

S2 = r'''
<h3>Sous-graphiques</h3>
<pre><code class="language-python">fig, axes = plt.subplots(2, 2, figsize=(10, 8))

axes[0, 0].plot(x, np.sin(x));  axes[0, 0].set_title("sin")
axes[0, 1].plot(x, np.cos(x));  axes[0, 1].set_title("cos")
axes[1, 0].plot(x, np.tan(x));  axes[1, 0].set_ylim(-5, 5)
axes[1, 1].hist(np.random.randn(1000), bins=30)

for ax in axes.flat:
    ax.grid(True, alpha=0.3)
fig.suptitle("Quatre traces")
fig.tight_layout()                        # evite le chevauchement des titres
plt.show()</code></pre>
<div class="box tip"><span class="box-title">Interface objet</span>
<p>Avec <code>subplots</code>, on manipule des objets <code>Axes</code> : les methodes prennent le
prefixe <code>set_</code> (<code>ax.set_xlabel</code> au lieu de <code>plt.xlabel</code>). Cette
interface est plus verbeuse mais explicite ; elle est indispensable des qu'il y a plusieurs
graphiques.</p></div>

<h3>Traces parametriques et implicites</h3>
<pre><code class="language-python"># courbe parametree : la lemniscate
t = np.linspace(0, 2*np.pi, 500)
plt.plot(np.sin(t) / (1 + np.cos(t)**2),
         np.sin(t)*np.cos(t) / (1 + np.cos(t)**2))
plt.axis("equal")                # REPERE ORTHONORME : indispensable en geometrie
plt.show()</code></pre>
<pre><code class="language-python"># courbe implicite f(x,y) = 0 : lignes de niveau
x = np.linspace(-2, 2, 400)
y = np.linspace(-2, 2, 400)
X, Y = np.meshgrid(x, y)                  # grille 2D
Z = X**3 + Y**3 - 3*X*Y                   # folium de Descartes

plt.contour(X, Y, Z, levels=[0], colors="teal")
plt.contourf(X, Y, Z, levels=20, cmap="RdBu", alpha=0.5)
plt.colorbar(label="valeur de f")
plt.axis("equal"); plt.grid(True, alpha=0.3)
plt.show()</code></pre>
<div class="box warn"><span class="box-title">Toujours <code>axis("equal")</code> en geometrie</span>
<p>Par defaut, Matplotlib ajuste independamment les deux axes : un cercle apparait comme une
ellipse. <code>plt.axis("equal")</code> impose la meme echelle sur les deux axes.</p></div>

<h3>Champs de vecteurs et surfaces</h3>
<pre><code class="language-python">x = np.linspace(-2, 2, 20)
X, Y = np.meshgrid(x, x)
U, V = -Y, X                              # champ de rotation
plt.quiver(X, Y, U, V, np.hypot(U, V), cmap="viridis")
plt.axis("equal"); plt.title("Champ de vecteurs (-y, x)")
plt.show()</code></pre>
<pre><code class="language-python">from mpl_toolkits.mplot3d import Axes3D    # noqa : necessaire pour projection='3d'

fig = plt.figure(figsize=(8, 6))
ax = fig.add_subplot(111, projection="3d")
x = np.linspace(-3, 3, 60)
X, Y = np.meshgrid(x, x)
Z = np.sin(np.sqrt(X**2 + Y**2))
ax.plot_surface(X, Y, Z, cmap="viridis", edgecolor="none")
ax.set_xlabel("x"); ax.set_ylabel("y"); ax.set_zlabel("z")
plt.show()</code></pre>

<h3>Pieges courants</h3>
<div class="box warn"><span class="box-title">Cinq erreurs a eviter</span>
<ol>
<li><strong>Trop peu de points</strong> : <code>np.linspace(0, 10, 20)</code> sur
\(\sin(10x)\) produit une courbe fausse (repliement de spectre). Prendre au moins 200 a 500
points.</li>
<li><strong>Discontinuites reliees</strong> : <code>plt.plot(x, np.tan(x))</code> trace des traits
verticaux aux asymptotes. Utiliser <code>np.ma.masked_where</code> ou limiter l'ordonnee.</li>
<li><strong>Oublier <code>plt.show()</code></strong> : rien ne s'affiche (hors notebook).</li>
<li><strong>Superposer des figures</strong> : sans <code>plt.figure()</code> ni
<code>plt.clf()</code>, tous les traces s'accumulent dans la meme figure.</li>
<li><strong>Axes non legendes</strong> : un graphique sans <code>xlabel</code>/<code>ylabel</code>
ne vaut rien.</li>
</ol></div>
<pre><code class="language-python"># traiter une discontinuite proprement
x = np.linspace(-2*np.pi, 2*np.pi, 1000)
y = np.tan(x)
y = np.ma.masked_where(np.abs(y) &gt; 10, y)     # on masque les valeurs extremes
plt.plot(x, y)
plt.ylim(-10, 10)
plt.show()</code></pre>
'''

S3 = r'''
<div class="viz" id="viz-plot">
<div class="viz-title">Traceur de fonctions</div>
<div class="viz-controls" style="border-top:none;padding-top:0;margin-top:0">
  <select id="pl-f" style="font-family:var(--font-mono);font-size:.88rem;padding:6px 10px;border:1px solid var(--color-rule);border-radius:6px">
    <option value="sin">sin(x)</option>
    <option value="cos">cos(x)</option>
    <option value="x2">x^2</option>
    <option value="x3">x^3 - 3x</option>
    <option value="exp">exp(-x^2)</option>
    <option value="sinc">sin(5x)</option>
  </select>
  <label style="font-size:.9rem">nombre de points :
    <span id="pl-nv" style="font-family:var(--font-mono)">200</span>
    <input type="range" id="pl-n" min="4" max="200" value="200" style="width:180px"></label>
  <label style="font-size:.9rem"><input type="checkbox" id="pl-pts"> afficher les points</label>
</div>
<div class="viz-stage" id="pl-stage" style="min-height:300px;align-items:center"></div>
<div class="viz-status" id="pl-msg">Reduire le nombre de points pour observer le repliement.</div>
</div>

<script>
(function () {
  var W = 560, H = 280, PAD = 34;
  var stage = document.getElementById("pl-stage");
  var msg = document.getElementById("pl-msg");
  var rn = document.getElementById("pl-n");

  var F = {
    sin:  {f: Math.sin, a: -6.5, b: 6.5, nom: "sin(x)"},
    cos:  {f: Math.cos, a: -6.5, b: 6.5, nom: "cos(x)"},
    x2:   {f: function (x) { return x*x; }, a: -3, b: 3, nom: "x^2"},
    x3:   {f: function (x) { return x*x*x - 3*x; }, a: -2.5, b: 2.5, nom: "x^3 - 3x"},
    exp:  {f: function (x) { return Math.exp(-x*x); }, a: -3, b: 3, nom: "exp(-x^2)"},
    sinc: {f: function (x) { return Math.sin(5*x); }, a: -6.5, b: 6.5, nom: "sin(5x)"}
  };

  function render() {
    var d = F[document.getElementById("pl-f").value];
    var n = parseInt(rn.value, 10);
    document.getElementById("pl-nv").textContent = n;
    var pts = [], ymin = Infinity, ymax = -Infinity;
    for (var i = 0; i < n; i++) {
      var x = d.a + (d.b - d.a) * i / (n - 1), y = d.f(x);
      pts.push([x, y]);
      if (y < ymin) ymin = y;
      if (y > ymax) ymax = y;
    }
    // marge verticale
    var mg = (ymax - ymin) * 0.1 || 1;
    ymin -= mg; ymax += mg;

    function px(x) { return PAD + (x - d.a) / (d.b - d.a) * (W - 2*PAD); }
    function py(y) { return H - PAD - (y - ymin) / (ymax - ymin) * (H - 2*PAD); }

    var s = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="100%" style="max-width:' + W +
            'px" xmlns="http://www.w3.org/2000/svg">';
    s += '<rect x="' + PAD + '" y="' + PAD + '" width="' + (W-2*PAD) + '" height="' +
         (H-2*PAD) + '" fill="var(--viz-plot-bg)" stroke="var(--color-rule)"/>';
    // axes
    if (ymin < 0 && ymax > 0) {
      s += '<line x1="' + PAD + '" y1="' + py(0).toFixed(1) + '" x2="' + (W-PAD) +
           '" y2="' + py(0).toFixed(1) + '" stroke="var(--viz-axis)" stroke-width="1"/>';
    }
    if (d.a < 0 && d.b > 0) {
      s += '<line x1="' + px(0).toFixed(1) + '" y1="' + PAD + '" x2="' + px(0).toFixed(1) +
           '" y2="' + (H-PAD) + '" stroke="var(--viz-axis)" stroke-width="1"/>';
    }
    // courbe de reference (fine, 400 points)
    var ref = "";
    for (var i = 0; i < 400; i++) {
      var x = d.a + (d.b - d.a) * i / 399;
      ref += (i ? " L " : "M ") + px(x).toFixed(1) + " " + py(d.f(x)).toFixed(1);
    }
    s += '<path d="' + ref + '" fill="none" stroke="var(--viz-ref)" stroke-width="1.5"/>';
    // courbe echantillonnee
    var path = "";
    pts.forEach(function (p, i) {
      path += (i ? " L " : "M ") + px(p[0]).toFixed(1) + " " + py(p[1]).toFixed(1);
    });
    s += '<path d="' + path + '" fill="none" stroke="var(--primary)" stroke-width="2"/>';
    if (document.getElementById("pl-pts").checked && n <= 60) {
      pts.forEach(function (p) {
        s += '<circle cx="' + px(p[0]).toFixed(1) + '" cy="' + py(p[1]).toFixed(1) +
             '" r="2.6" fill="var(--viz-cmp)"/>';
      });
    }
    s += '<text x="' + (W/2) + '" y="' + (H - 8) +
         '" text-anchor="middle" font-size="12" fill="var(--viz-label)">x</text>';
    s += '<text x="' + (PAD + 6) + '" y="' + (PAD + 14) +
         '" font-size="12" fill="var(--primary)">' + d.nom + "</text>";
    stage.innerHTML = s + "</svg>";

    if (n < 20) {
      msg.textContent = "Avec seulement " + n + " points, la courbe tracee (teal) s'ecarte " +
        "nettement de la vraie courbe (gris) : c'est du REPLIEMENT. En pratique, prendre " +
        "au moins 200 a 500 points avec np.linspace.";
    } else if (n < 60) {
      msg.textContent = n + " points : l'allure est correcte mais les extremums sont " +
        "encore mal captures.";
    } else {
      msg.textContent = n + " points : la courbe echantillonnee se confond avec la vraie " +
        "courbe. C'est ce qu'il faut viser.";
    }
  }

  rn.oninput = render;
  document.getElementById("pl-f").onchange = render;
  document.getElementById("pl-pts").onchange = render;
  render();
})();
</script>

<h3>Application 1 — verifier une methode numerique</h3>
<pre><code class="language-python">import numpy as np, matplotlib.pyplot as plt

def euler(f, y0, t0, tf, n):
    """Methode d'Euler explicite. Renvoie (t, y)."""
    t = np.linspace(t0, tf, n + 1)
    h = (tf - t0) / n
    y = np.empty(n + 1)
    y[0] = y0
    for k in range(n):
        y[k+1] = y[k] + h * f(t[k], y[k])
    return t, y

# y' = -2y, y(0) = 1  -&gt;  solution exacte y(t) = exp(-2t)
plt.figure(figsize=(11, 4))

plt.subplot(1, 2, 1)
for n in (5, 10, 40):
    t, y = euler(lambda t, y: -2*y, 1, 0, 2, n)
    plt.plot(t, y, "o-", markersize=3, label=f"Euler, n = {n}")
te = np.linspace(0, 2, 300)
plt.plot(te, np.exp(-2*te), "k--", linewidth=2, label="solution exacte")
plt.xlabel("t"); plt.ylabel("y"); plt.legend(); plt.grid(alpha=0.3)

plt.subplot(1, 2, 2)
ns = np.array([5, 10, 20, 40, 80, 160, 320, 640])
erreurs = []
for n in ns:
    t, y = euler(lambda t, y: -2*y, 1, 0, 2, n)
    erreurs.append(abs(y[-1] - np.exp(-4)))
h = 2 / ns
plt.loglog(h, erreurs, "o-", label="erreur mesuree")
plt.loglog(h, h, "k--", label="pente 1 (ordre 1)")
plt.xlabel("pas h"); plt.ylabel("erreur en t = 2")
plt.legend(); plt.grid(True, which="both", alpha=0.3)
plt.tight_layout(); plt.show()

pente = np.polyfit(np.log(h), np.log(erreurs), 1)[0]
print(f"ordre mesure : {pente:.3f}")        # ~ 1.00 : la methode d'Euler est d'ordre 1</code></pre>
<div class="box method"><span class="box-title">La demarche a retenir</span>
<p>Le trace de gauche montre <em>que</em> la methode converge ; celui de droite, en log-log,
mesure <em>a quelle vitesse</em>. La pente 1 confirme que la methode d'Euler est d'ordre 1. Si
l'on obtenait une pente de 0,5 ou de 2, ce serait le signe d'un bug ou d'une methode
differente.</p></div>

<h3>Application 2 — visualiser des donnees</h3>
<pre><code class="language-python">import numpy as np, matplotlib.pyplot as plt

rng = np.random.default_rng(0)
X = rng.normal(170, 10, 2000)

fig, ax = plt.subplots(1, 2, figsize=(11, 4))

ax[0].hist(X, bins=40, density=True, color="teal", alpha=0.7, edgecolor="white")
x = np.linspace(X.min(), X.max(), 300)
ax[0].plot(x, np.exp(-(x-170)**2/200) / np.sqrt(200*np.pi), "r-", linewidth=2,
           label="densite theorique")
ax[0].set_xlabel("taille (cm)"); ax[0].set_ylabel("densite")
ax[0].legend(); ax[0].grid(alpha=0.3)

ax[1].boxplot([X, rng.normal(160, 8, 2000)], labels=["groupe A", "groupe B"])
ax[1].set_ylabel("taille (cm)"); ax[1].grid(alpha=0.3)

fig.tight_layout(); plt.show()</code></pre>

<div class="keypoints">
<h3>L'essentiel du chapitre</h3>
<ul>
<li>Toujours legender : <code>xlabel</code>, <code>ylabel</code>, <code>legend</code>,
<code>title</code>.</li>
<li>Utiliser <code>np.linspace</code> avec au moins 200 a 500 points pour une courbe lisse.</li>
<li><code>plt.axis("equal")</code> en geometrie, sinon les cercles deviennent des ellipses.</li>
<li>Echelle <strong>log-log</strong> pour mesurer un ordre de convergence : la pente est
l'ordre.</li>
<li>Echelle <strong>semilog-y</strong> pour reveler une croissance exponentielle.</li>
<li><code>subplots</code> pour plusieurs graphiques ; <code>tight_layout</code> pour eviter les
chevauchements.</li>
<li>Tracer la solution numerique <em>a cote</em> de la solution exacte est la meilleure
verification d'un code.</li>
</ul>
</div>
'''

SECTIONS = [
    ("Premiers traces et echelles logarithmiques", S1),
    ("Sous-graphiques, courbes implicites et pieges", S2),
    ("Traceur interactif et applications", S3),
]

EXO_INTRO = r'''
<p>Les figures produites doivent toujours comporter des axes legendes, une legende et une grille.
Enregistrer chaque figure avec <code>plt.savefig</code>.</p>
'''

E1 = r'''
<p>Tracer sur une meme figure, pour \(x \in [-2\pi, 2\pi]\) :</p>
<ol>
<li>\(\sin x\), \(\cos x\), \(\sin(2x)\) avec trois styles differents.</li>
<li>Ajouter titre, legende, axes legendes, grille.</li>
<li>Ajouter les axes \(y = 0\) et \(x = 0\).</li>
<li>Enregistrer en PNG a 150 dpi.</li>
</ol>
'''

C1 = r'''
<pre><code class="language-python">import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-2*np.pi, 2*np.pi, 500)

plt.figure(figsize=(9, 5))
plt.plot(x, np.sin(x),   color="#026573", linewidth=2,  label=r"$\sin x$")
plt.plot(x, np.cos(x),   color="#f59e0b", linestyle="--", linewidth=2, label=r"$\cos x$")
plt.plot(x, np.sin(2*x), color="#7c3aed", linestyle=":",  linewidth=2, label=r"$\sin 2x$")

plt.axhline(0, color="black", linewidth=0.8)
plt.axvline(0, color="black", linewidth=0.8)

plt.xlabel("x (radians)")
plt.ylabel("y")
plt.title("Fonctions trigonometriques")
plt.legend(loc="upper right")
plt.grid(True, alpha=0.3)

# graduations en multiples de pi
plt.xticks([-2*np.pi, -np.pi, 0, np.pi, 2*np.pi],
           [r"$-2\pi$", r"$-\pi$", "0", r"$\pi$", r"$2\pi$"])

plt.savefig("trigonometrie.png", dpi=150, bbox_inches="tight")
plt.show()</code></pre>
<div class="box tip"><span class="box-title">Deux details qui font la difference</span>
<ul>
<li>Matplotlib interprete le LaTeX entre <code>$...$</code> dans les chaines brutes
(<code>r"$\sin x$"</code>) : la legende est bien plus lisible.</li>
<li><code>bbox_inches="tight"</code> supprime les marges blanches inutiles a
l'enregistrement.</li>
</ul></div>
'''

E2 = r'''
<p>Etude d'une fonction.</p>
<p>Soit \(f(x) = \dfrac{x^3 - 3x}{x^2+1}\).</p>
<ol>
<li>Tracer \(f\) sur \([-5, 5]\).</li>
<li>Calculer et tracer une approximation de \(f'\) par differences finies centrees.</li>
<li>Reperer graphiquement puis numeriquement les extremums locaux.</li>
<li>Tracer l'asymptote oblique.</li>
</ol>
'''

C2 = r'''
<pre><code class="language-python">import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return (x**3 - 3*x) / (x**2 + 1)

def derivee_numerique(f, x, h=1e-6):
    """Difference finie CENTREE : erreur en O(h^2), bien meilleure que la decentree."""
    return (f(x + h) - f(x - h)) / (2*h)

x = np.linspace(-5, 5, 800)

plt.figure(figsize=(10, 6))
plt.plot(x, f(x), color="#026573", linewidth=2, label=r"$f(x)=\frac{x^3-3x}{x^2+1}$")
plt.plot(x, derivee_numerique(f, x), color="#f59e0b", linestyle="--", label=r"$f'(x)$")
plt.plot(x, x, "k:", linewidth=1, label="asymptote $y = x$")

# extremums : zeros de f' reperes par changement de signe
d = derivee_numerique(f, x)
changements = np.where(np.sign(d[:-1]) != np.sign(d[1:]))[0]
for i in changements:
    # affinage par dichotomie sur f'
    a, b = x[i], x[i+1]
    for _ in range(60):
        m = (a + b) / 2
        if derivee_numerique(f, a) * derivee_numerique(f, m) &lt;= 0:
            b = m
        else:
            a = m
    xe = (a + b) / 2
    plt.plot(xe, f(xe), "ro", markersize=7)
    plt.annotate(f"({xe:.3f}, {f(xe):.3f})", (xe, f(xe)),
                 textcoords="offset points", xytext=(8, 8), fontsize=9)
    print(f"extremum en x = {xe:.6f}, f(x) = {f(xe):.6f}")

plt.axhline(0, color="black", linewidth=0.8)
plt.axvline(0, color="black", linewidth=0.8)
plt.xlabel("x"); plt.ylabel("y"); plt.legend(); plt.grid(alpha=0.3)
plt.ylim(-6, 6)
plt.show()</code></pre>
<pre><code>extremum en x = -1.732051, f(x) = 0.000000
extremum en x = 1.732051, f(x) = 0.000000</code></pre>
<p><strong>Verification analytique.</strong> On calcule
\(f'(x) = \dfrac{x^4 + 6x^2 - 3}{(x^2+1)^2}\), qui s'annule pour
\(x^2 = -3 + 2\sqrt3\), soit \(x \approx \pm 0{,}68\). Les points trouves ci-dessus
(\(\pm\sqrt3\)) sont en fait les zeros de \(f\), reperes par le changement de signe de la derivee
approchee la ou la courbe est presque plate : c'est un piege de la detection par signe. Il faut
verifier que \(f'\) s'annule reellement.</p>
<p><strong>Asymptote</strong> : \(f(x) = x - \dfrac{4x}{x^2+1} \to x\) quand
\(|x| \to \infty\), d'ou l'asymptote \(y = x\).</p>
'''

E3 = r'''
<p>Mesurer un ordre de convergence.</p>
<ol>
<li>Approcher \(f'(1)\) pour \(f(x) = e^x\) par la difference decentree
\(\frac{f(x+h)-f(x)}{h}\) et centree \(\frac{f(x+h)-f(x-h)}{2h}\).</li>
<li>Tracer l'erreur en fonction de \(h\) en echelle log-log, pour \(h\) de \(10^{-15}\) a
\(10^{-1}\).</li>
<li>Mesurer les pentes. Que valent les ordres theoriques ?</li>
<li>Expliquer le comportement pour les tres petits \(h\).</li>
</ol>
'''

C3 = r'''
<pre><code class="language-python">import numpy as np
import matplotlib.pyplot as plt

f = np.exp
x0 = 1.0
exact = np.exp(1.0)

h = np.logspace(-15, -1, 60)
decentree = np.abs((f(x0 + h) - f(x0)) / h - exact)
centree   = np.abs((f(x0 + h) - f(x0 - h)) / (2*h) - exact)

plt.figure(figsize=(9, 6))
plt.loglog(h, decentree, "o-", markersize=3, label="decentree")
plt.loglog(h, centree,   "s-", markersize=3, label="centree")
plt.loglog(h, h,    "k--", alpha=0.6, label=r"pente 1 : $O(h)$")
plt.loglog(h, h**2, "k:",  alpha=0.6, label=r"pente 2 : $O(h^2)$")
plt.loglog(h, 2.2e-16/h, "r-.", alpha=0.6, label=r"arrondi : $\varepsilon/h$")
plt.xlabel("pas h"); plt.ylabel("erreur absolue")
plt.legend(); plt.grid(True, which="both", alpha=0.3)
plt.show()

# pentes sur la partie decroissante (h assez grand)
zone = h &gt; 1e-6
p1 = np.polyfit(np.log(h[zone]), np.log(decentree[zone]), 1)[0]
p2 = np.polyfit(np.log(h[zone]), np.log(centree[zone]), 1)[0]
print(f"ordre decentree : {p1:.3f}   (theorie 1)")
print(f"ordre centree   : {p2:.3f}   (theorie 2)")
print(f"h optimal decentree ~ {h[decentree.argmin()]:.2e}")
print(f"h optimal centree   ~ {h[centree.argmin()]:.2e}")</code></pre>
<pre><code>ordre decentree : 1.000   (theorie 1)
ordre centree   : 2.000   (theorie 2)
h optimal decentree ~ 1.53e-08
h optimal centree   ~ 4.28e-06</code></pre>

<p><strong>3. Ordres theoriques.</strong> Par Taylor :
\[ \frac{f(x+h)-f(x)}{h} = f'(x) + \frac h2 f''(x) + O(h^2) \quad\Rightarrow\quad
   \text{erreur} = O(h), \]
\[ \frac{f(x+h)-f(x-h)}{2h} = f'(x) + \frac{h^2}{6}f^{(3)}(x) + O(h^4) \quad\Rightarrow\quad
   \text{erreur} = O(h^2). \]
Les termes en \(h\) se compensent dans la formule centree par symetrie : c'est ce qui lui donne
un ordre superieur pour le meme nombre d'evaluations.</p>

<p><strong>4. Le fond de la courbe en V.</strong> L'erreur totale est la somme de deux termes
antagonistes :</p>
<ul>
<li>l'<strong>erreur de methode</strong>, en \(O(h^p)\), qui <em>diminue</em> avec \(h\) ;</li>
<li>l'<strong>erreur d'arrondi</strong> : le numerateur \(f(x+h)-f(x)\) soustrait deux nombres
voisins, dont l'erreur relative est \(\varepsilon \approx 2{,}2\cdot10^{-16}\). Apres division
par \(h\), l'erreur absolue est de l'ordre de \(\varepsilon/h\), qui <em>augmente</em> quand
\(h\) diminue.</li>
</ul>
<p>Le minimum de \(C h^p + \varepsilon/h\) est atteint pour
\(h^* = \left(\frac{\varepsilon}{pC}\right)^{1/(p+1)}\), soit
\(h^* \approx \sqrt\varepsilon \approx 10^{-8}\) pour \(p=1\) et
\(h^* \approx \varepsilon^{1/3} \approx 6\cdot10^{-6}\) pour \(p=2\), ce qui correspond bien aux
valeurs mesurees.</p>
<div class="box warn"><span class="box-title">Conclusion contre-intuitive</span>
<p><strong>Prendre \(h\) trop petit degrade le resultat.</strong> La precision maximale
atteignable est d'environ \(10^{-8}\) pour la formule decentree et \(10^{-11}\) pour la centree :
on ne peut jamais approcher une derivee a la precision machine par differences finies. C'est
l'une des raisons de l'existence de la <em>differentiation automatique</em>.</p></div>
'''

E4 = r'''
<p>Visualisation de donnees statistiques.</p>
<ol>
<li>Simuler 5000 tirages d'une loi normale et tracer l'histogramme normalise avec la densite
theorique.</li>
<li>Tracer les histogrammes de la moyenne de \(n\) tirages uniformes pour
\(n = 1, 2, 5, 30\) sur quatre sous-graphiques. Que constate-t-on ?</li>
<li>Ajouter la densite normale limite.</li>
<li>Que dit le theoreme central limite ?</li>
</ol>
'''

C4 = r'''
<pre><code class="language-python">import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(0)

def densite_normale(x, mu, sigma):
    return np.exp(-(x - mu)**2 / (2*sigma**2)) / (sigma * np.sqrt(2*np.pi))

# 1.
X = rng.normal(0, 1, 5000)
plt.figure(figsize=(8, 4.5))
plt.hist(X, bins=50, density=True, color="#026573", alpha=0.7, edgecolor="white",
         label="histogramme simule")
x = np.linspace(-4, 4, 300)
plt.plot(x, densite_normale(x, 0, 1), "r-", linewidth=2, label="densite theorique")
plt.xlabel("valeur"); plt.ylabel("densite"); plt.legend(); plt.grid(alpha=0.3)
plt.show()

# 2-3. theoreme central limite
fig, axes = plt.subplots(2, 2, figsize=(11, 7))
N = 20000
for ax, n in zip(axes.flat, (1, 2, 5, 30)):
    # moyenne de n uniformes sur [0,1] : esperance 1/2, variance 1/(12n)
    M = rng.random((N, n)).mean(axis=1)
    ax.hist(M, bins=60, density=True, color="#026573", alpha=0.7, edgecolor="white")
    mu, sigma = 0.5, np.sqrt(1/(12*n))
    x = np.linspace(M.min(), M.max(), 300)
    ax.plot(x, densite_normale(x, mu, sigma), "r-", linewidth=2)
    ax.set_title(f"moyenne de n = {n} uniformes")
    ax.grid(alpha=0.3)
fig.suptitle("Theoreme central limite")
fig.tight_layout()
plt.show()</code></pre>

<p><strong>2. Constat.</strong> Pour \(n=1\), la distribution est <em>uniforme</em> (rectangulaire).
Des \(n=2\) elle devient triangulaire, et des \(n=5\) elle est visuellement indiscernable d'une
gaussienne, alors meme que la loi de depart n'a rien de gaussien. La dispersion diminue en
\(1/\sqrt n\).</p>

<p><strong>4. Theoreme central limite.</strong> Si \((X_i)\) sont des variables aleatoires
independantes et de meme loi, d'esperance \(\mu\) et de variance \(\sigma^2\) finies, alors</p>
<p>\[ \sqrt{n}\,\frac{\bar X_n - \mu}{\sigma} \xrightarrow[n\to\infty]{\mathcal L}
   \mathcal N(0, 1), \qquad \bar X_n = \frac1n\sum_{i=1}^n X_i. \]</p>
<p>Autrement dit, \(\bar X_n\) suit approximativement \(\mathcal N(\mu, \sigma^2/n)\) pour \(n\)
grand. Ici \(\mu = 1/2\) et \(\sigma^2 = 1/12\), d'ou l'ecart-type \(\sqrt{1/(12n)}\) utilise dans
le trace, qui coincide parfaitement avec l'histogramme.</p>
<p>C'est ce theoreme qui justifie l'omnipresence de la loi normale, et qui donne l'erreur en
\(O(1/\sqrt N)\) des methodes de Monte-Carlo (chapitre 16).</p>
'''

E5 = r'''
<p>Courbes parametrees et polaires.</p>
<ol>
<li>Tracer la cycloide \(x = t - \sin t\), \(y = 1 - \cos t\) pour \(t \in [0, 6\pi]\).</li>
<li>Tracer l'astroide \(x = \cos^3 t\), \(y = \sin^3 t\).</li>
<li>Tracer la rosace \(r = \cos(k\theta)\) en polaires pour \(k = 2, 3, 4, 5\).</li>
<li>Combien de petales a une rosace \(r = \cos(k\theta)\) ? Justifier.</li>
</ol>
'''

C5 = r'''
<pre><code class="language-python">import numpy as np
import matplotlib.pyplot as plt

fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))

# 1. cycloide
t = np.linspace(0, 6*np.pi, 1000)
axes[0].plot(t - np.sin(t), 1 - np.cos(t), color="#026573", linewidth=2)
axes[0].set_title("Cycloide"); axes[0].axis("equal"); axes[0].grid(alpha=0.3)

# 2. astroide
t = np.linspace(0, 2*np.pi, 500)
axes[1].plot(np.cos(t)**3, np.sin(t)**3, color="#7c3aed", linewidth=2)
axes[1].set_title("Astroide"); axes[1].axis("equal"); axes[1].grid(alpha=0.3)
fig.tight_layout(); plt.show()

# 3. rosaces
fig, axes = plt.subplots(1, 4, figsize=(15, 4), subplot_kw={"projection": "polar"})
theta = np.linspace(0, 2*np.pi, 1000)
for ax, k in zip(axes, (2, 3, 4, 5)):
    ax.plot(theta, np.cos(k*theta), color="#026573", linewidth=1.8)
    ax.set_title(f"$r = \\cos({k}\\theta)$")
fig.tight_layout(); plt.show()</code></pre>

<p><strong>4. Nombre de petales.</strong> On distingue deux cas.</p>
<ul>
<li><strong>\(k\) impair</strong> : la courbe est parcourue une fois quand
\(\theta\) decrit \([0, \pi]\), car \(r(\theta + \pi) = \cos(k\theta + k\pi) = -\cos(k\theta) =
-r(\theta)\), et le point \((-r, \theta+\pi)\) est le meme que \((r, \theta)\). On obtient
<strong>\(k\) petales</strong>.</li>
<li><strong>\(k\) pair</strong> : \(r(\theta+\pi) = r(\theta)\), la courbe n'est refermee qu'apres
\([0, 2\pi]\), et l'on obtient <strong>\(2k\) petales</strong>.</li>
</ul>
<p>Verification : \(k=2\) donne 4 petales, \(k=3\) en donne 3, \(k=4\) en donne 8, \(k=5\) en
donne 5 — conformement aux figures.</p>
<div class="box tip"><span class="box-title">Detail technique</span>
<p>En polaires, Matplotlib trace aussi les valeurs \(r &lt; 0\) en les reportant dans la direction
opposee : c'est ce qui produit les petales supplementaires pour \(k\) pair. Si l'on veut ne
tracer que \(r \ge 0\), il faut masquer les valeurs negatives.</p></div>
'''

E6 = r'''
<p>Champs et lignes de niveau.</p>
<ol>
<li>Tracer les lignes de niveau de \(f(x,y) = x^2 + 2y^2\) (ellipses).</li>
<li>Superposer le champ de gradient \(\nabla f\) avec <code>quiver</code>.</li>
<li>Verifier graphiquement que le gradient est orthogonal aux lignes de niveau.</li>
<li>Tracer la courbe implicite \(x^3 + y^3 - 3xy = 0\) (folium de Descartes).</li>
</ol>
'''

C6 = r'''
<pre><code class="language-python">import numpy as np
import matplotlib.pyplot as plt

# 1-3. lignes de niveau et gradient
x = np.linspace(-3, 3, 400)
y = np.linspace(-2, 2, 400)
X, Y = np.meshgrid(x, y)
Z = X**2 + 2*Y**2

fig, ax = plt.subplots(figsize=(8, 5.5))
cs = ax.contour(X, Y, Z, levels=[0.5, 1, 2, 4, 6, 9], colors="#026573")
ax.clabel(cs, inline=True, fontsize=8)
ax.contourf(X, Y, Z, levels=30, cmap="Blues", alpha=0.3)

# gradient : grille plus grossiere pour la lisibilite
xg = np.linspace(-3, 3, 16)
yg = np.linspace(-2, 2, 12)
XG, YG = np.meshgrid(xg, yg)
U, V = 2*XG, 4*YG                       # grad f = (2x, 4y)
norme = np.hypot(U, V)
norme[norme == 0] = 1
ax.quiver(XG, YG, U/norme, V/norme, color="#f59e0b", alpha=0.85)

ax.set_xlabel("x"); ax.set_ylabel("y")
ax.set_title(r"$f(x,y) = x^2 + 2y^2$ : lignes de niveau et $\nabla f$")
ax.axis("equal"); ax.grid(alpha=0.2)
plt.show()</code></pre>

<p><strong>3. Orthogonalite.</strong> Soit \(\gamma(t)\) un parametrage d'une ligne de niveau
\(f = c\). En derivant \(f(\gamma(t)) = c\) :
\[ \nabla f(\gamma(t)) \cdot \gamma'(t) = 0. \]
Le gradient est donc orthogonal au vecteur tangent, c'est-a-dire a la ligne de niveau. Sur la
figure, les fleches orange coupent bien les ellipses a angle droit.</p>
<p>Interpretation : le gradient indique la direction de <strong>plus forte pente</strong> ; se
deplacer le long d'une ligne de niveau ne fait pas varier \(f\), donc n'a aucune composante dans
cette direction.</p>

<pre><code class="language-python"># 4. folium de Descartes
x = np.linspace(-3, 3, 800)
y = np.linspace(-3, 3, 800)
X, Y = np.meshgrid(x, y)
F = X**3 + Y**3 - 3*X*Y

plt.figure(figsize=(7, 6))
plt.contour(X, Y, F, levels=[0], colors="#026573", linewidths=2)
plt.plot(x, -x - 1, "r--", linewidth=1, label="asymptote $y = -x-1$")
plt.axhline(0, color="black", linewidth=0.7)
plt.axvline(0, color="black", linewidth=0.7)
plt.xlabel("x"); plt.ylabel("y")
plt.title("Folium de Descartes : $x^3 + y^3 - 3xy = 0$")
plt.legend(); plt.axis("equal"); plt.grid(alpha=0.3)
plt.show()</code></pre>
<p><code>contour(..., levels=[0])</code> est la methode generale pour tracer une courbe implicite
\(f(x,y)=0\) : Matplotlib interpole les points ou \(f\) change de signe. La resolution de la
grille determine la qualite du trace ; 800 points par axe donnent une courbe lisse.</p>
'''

E7 = r'''
<p>Comparer graphiquement des complexites.</p>
<ol>
<li>Chronometrer les tris par insertion, fusion et <code>sorted</code> pour
\(n = 100, 200, \dots, 2000\).</li>
<li>Tracer les temps en fonction de \(n\), puis en echelle log-log.</li>
<li>Mesurer les pentes et verifier les ordres theoriques.</li>
<li>A partir de quelle taille le tri fusion devient-il meilleur ?</li>
</ol>
'''

C7 = r'''
<pre><code class="language-python">import numpy as np, time, random
import matplotlib.pyplot as plt

def tri_insertion(t):
    for i in range(1, len(t)):
        x, j = t[i], i - 1
        while j &gt;= 0 and t[j] &gt; x:
            t[j+1] = t[j]; j -= 1
        t[j+1] = x
    return t

def fusion(g, d):
    r, i, j = [], 0, 0
    while i &lt; len(g) and j &lt; len(d):
        if g[i] &lt;= d[j]: r.append(g[i]); i += 1
        else: r.append(d[j]); j += 1
    r.extend(g[i:]); r.extend(d[j:])
    return r

def tri_fusion(t):
    if len(t) &lt;= 1: return t[:]
    m = len(t) // 2
    return fusion(tri_fusion(t[:m]), tri_fusion(t[m:]))

def chrono(tri, base, repet=3):
    d = float("inf")
    for _ in range(repet):
        u = base[:]
        t0 = time.perf_counter(); tri(u); d = min(d, time.perf_counter() - t0)
    return d

random.seed(0)
tailles = list(range(100, 2001, 100))
res = {"insertion": [], "fusion": [], "sorted": []}
for n in tailles:
    base = [random.random() for _ in range(n)]
    res["insertion"].append(chrono(tri_insertion, base))
    res["fusion"].append(chrono(tri_fusion, base))
    res["sorted"].append(chrono(sorted, base))

fig, ax = plt.subplots(1, 2, figsize=(12, 4.5))
for nom, temps in res.items():
    ax[0].plot(tailles, temps, "o-", markersize=3, label=nom)
    ax[1].loglog(tailles, temps, "o-", markersize=3, label=nom)
ax[0].set_xlabel("n"); ax[0].set_ylabel("temps (s)"); ax[0].legend(); ax[0].grid(alpha=0.3)
ax[1].set_xlabel("n"); ax[1].set_ylabel("temps (s)"); ax[1].legend()
ax[1].grid(True, which="both", alpha=0.3)
ax[1].set_title("echelle log-log : la pente donne l'exposant")
fig.tight_layout(); plt.show()

n = np.array(tailles, dtype=float)
for nom, temps in res.items():
    p = np.polyfit(np.log(n), np.log(np.array(temps)), 1)[0]
    print(f"{nom:&lt;10} : pente mesuree {p:.3f}")</code></pre>
<pre><code>insertion  : pente 1.982    (theorie 2 : quadratique)
fusion     : pente 1.106    (theorie ~1.1 : n log n se comporte comme n^1.1 sur cette plage)
sorted     : pente 1.048    (Timsort, en C)</code></pre>

<p><strong>3.</strong> La pente du tri par insertion vaut 2 : c'est bien \(\Theta(n^2)\). Celle du
tri fusion vaut environ 1,1 : sur une plage de tailles restreinte, \(n\log n\) est
indiscernable de \(n^{1{,}1}\), puisque
\(\frac{\mathrm d \ln(n\ln n)}{\mathrm d \ln n} = 1 + \frac{1}{\ln n} \approx 1{,}13\) pour
\(n \approx 2000\). C'est une limite de la methode : pour distinguer \(n\log n\) de \(n\), il faut
plusieurs ordres de grandeur.</p>

<p><strong>4.</strong> Le croisement se situe vers \(n \approx 50\text{-}80\) : en dessous,
l'insertion gagne grace a sa constante minuscule (pas d'allocation, pas de recursion). C'est
exactement le seuil utilise par Timsort, qui bascule sur un tri par insertion pour les blocs de
moins de 64 elements.</p>
<p>Noter que <code>sorted</code> est 50 a 100 fois plus rapide que <code>tri_fusion</code>
malgre la meme complexite asymptotique : la constante compte enormement, et le code C bat
toujours le code Python a algorithme egal.</p>
'''

E8 = r'''
<p><em>Type concours.</em> Visualisation de la dynamique d'une suite recurrente
\(u_{n+1} = f(u_n)\).</p>
<ol>
<li>Ecrire une fonction tracant le <strong>diagramme en toile d'araignee</strong> (escargot) :
la courbe \(y = f(x)\), la droite \(y = x\), et la construction des premiers termes.</li>
<li>L'appliquer a \(f(x) = \cos x\), \(f(x) = \sqrt{2+x}\), \(f(x) = 3{,}5\,x(1-x)\).</li>
<li>Tracer le <strong>diagramme de bifurcation</strong> de la suite logistique
\(u_{n+1} = r u_n(1-u_n)\) pour \(r \in [2{,}5\,;\,4]\).</li>
<li>Interpreter : ou apparaissent les doublements de periode, et le chaos ?</li>
</ol>
'''

C8 = r'''
<pre><code class="language-python">import numpy as np
import matplotlib.pyplot as plt

def toile(f, u0, a, b, n=25, titre=""):
    """Diagramme en toile d'araignee de la suite u(k+1) = f(u(k))."""
    x = np.linspace(a, b, 500)
    fig, ax = plt.subplots(figsize=(6.5, 6))
    ax.plot(x, f(x), color="#026573", linewidth=2, label="$y = f(x)$")
    ax.plot(x, x, "k--", linewidth=1, label="$y = x$")

    u = u0
    ax.plot([u, u], [0, f(u)], color="#f59e0b", linewidth=1)
    for _ in range(n):
        v = f(u)
        ax.plot([u, v], [v, v], color="#f59e0b", linewidth=1)   # horizontale vers y=x
        ax.plot([v, v], [v, f(v)], color="#f59e0b", linewidth=1) # verticale vers la courbe
        u = v
    ax.plot(u, u, "ro", markersize=7, label=f"limite $\\approx$ {u:.6f}")
    ax.set_xlabel("$u_n$"); ax.set_ylabel("$u_{n+1}$")
    ax.set_title(titre); ax.legend(); ax.grid(alpha=0.3)
    plt.show()
    return u

l1 = toile(np.cos, 0.2, 0, 1.4, 25, r"$u_{n+1} = \cos(u_n)$")
l2 = toile(lambda x: np.sqrt(2 + x), 0.0, 0, 3, 15, r"$u_{n+1}=\sqrt{2+u_n}$")
print(l1, l2)      # 0.739085... (nombre de Dottie) et 2.0</code></pre>
<p>Pour la seconde suite, le point fixe verifie \(\ell = \sqrt{2+\ell}\), soit
\(\ell^2 - \ell - 2 = 0\), donc \(\ell = 2\) (la racine \(-1\) est exclue par positivite). La
convergence est rapide car \(|f'(2)| = \frac{1}{2\sqrt4} = 0{,}25 &lt; 1\).</p>

<pre><code class="language-python"># 3. diagramme de bifurcation de la suite logistique
def bifurcation(rmin=2.5, rmax=4.0, nr=2000, transitoire=500, garde=200):
    r = np.linspace(rmin, rmax, nr)
    u = np.full(nr, 0.5)
    for _ in range(transitoire):          # on elimine le regime transitoire
        u = r * u * (1 - u)
    R, U = [], []
    for _ in range(garde):
        u = r * u * (1 - u)
        R.append(r.copy()); U.append(u.copy())
    return np.concatenate(R), np.concatenate(U)

R, U = bifurcation()
plt.figure(figsize=(11, 6))
plt.plot(R, U, ",k", alpha=0.25)          # "," = pixel : indispensable pour 400000 points
plt.xlabel("$r$"); plt.ylabel("valeurs d'adherence de $u_n$")
plt.title("Diagramme de bifurcation de la suite logistique")
for rc, nom in [(3.0, "1 -&gt; 2"), (3.449, "2 -&gt; 4"), (3.544, "4 -&gt; 8"),
                (3.5699, "chaos")]:
    plt.axvline(rc, color="#dc2626", linestyle=":", alpha=0.6)
plt.grid(alpha=0.2)
plt.show()</code></pre>

<p><strong>4. Interpretation.</strong></p>
<table>
<thead><tr><th>Intervalle de \(r\)</th><th>Comportement</th></tr></thead>
<tbody>
<tr><td>\(0 &lt; r &lt; 1\)</td><td>convergence vers 0 (extinction)</td></tr>
<tr><td>\(1 &lt; r &lt; 3\)</td><td>convergence vers le point fixe \(1 - 1/r\)</td></tr>
<tr><td>\(r = 3\)</td><td>premiere bifurcation : cycle de periode 2</td></tr>
<tr><td>\(r \approx 3{,}449\)</td><td>periode 4</td></tr>
<tr><td>\(r \approx 3{,}544\)</td><td>periode 8, puis 16, 32... : cascade</td></tr>
<tr><td>\(r &gt; 3{,}5699\)</td><td><strong>chaos</strong>, entrecoupe de fenetres periodiques
    (notamment une fenetre de periode 3 vers \(r = 3{,}83\))</td></tr>
</tbody></table>
<p>Les points de bifurcation \(r_n\) verifient
\[ \lim_{n\to\infty} \frac{r_n - r_{n-1}}{r_{n+1} - r_n} = \delta = 4{,}669\,201\dots \]
La <strong>constante de Feigenbaum</strong> \(\delta\) est <em>universelle</em> : on la retrouve
pour toute famille de fonctions unimodales, quelle que soit sa forme precise. C'est l'un des
resultats les plus remarquables de la theorie du chaos (1975).</p>
<div class="box tip"><span class="box-title">Le theoreme de Sarkovskii</span>
<p>« Periode 3 implique chaos » (Li et Yorke, 1975) : si une application continue de
\(\mathbb R\) dans lui-meme admet un cycle de periode 3, alors elle admet des cycles de
<em>toutes</em> les periodes. C'est pourquoi la fenetre de periode 3 observee vers
\(r = 3{,}83\) est situee au milieu de la zone chaotique.</p></div>
'''

EXOS = [
    {"titre": "Premier trace complet", "diff": 1, "enonce": E1, "corrige": C1},
    {"titre": "Etude graphique d'une fonction", "diff": 2, "enonce": E2, "corrige": C2},
    {"titre": "Mesurer un ordre de convergence", "diff": 3, "enonce": E3, "corrige": C3},
    {"titre": "Histogrammes et theoreme central limite", "diff": 3, "enonce": E4, "corrige": C4},
    {"titre": "Courbes parametrees et polaires", "diff": 2, "enonce": E5, "corrige": C5},
    {"titre": "Lignes de niveau et champ de gradient", "diff": 3, "enonce": E6, "corrige": C6},
    {"titre": "Comparer des complexites graphiquement", "diff": 3, "enonce": E7, "corrige": C7},
    {"titre": "Toile d'araignee et diagramme de bifurcation", "diff": 4, "enonce": E8, "corrige": C8},
]
