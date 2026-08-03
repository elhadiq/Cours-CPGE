# -*- coding: utf-8 -*-
"""Chapitre 19 — Introduction au traitement d'images."""

S1 = r'''
<div class="box def"><span class="box-title">Definition — Image numerique</span>
<p>Une <strong>image numerique</strong> est un tableau de <em>pixels</em> (picture elements).
Chaque pixel porte une valeur codant une intensite lumineuse ou une couleur. Une image est donc
une matrice, et le traitement d'images est de l'algebre lineaire appliquee.</p></div>

<table>
<thead><tr><th>Type</th><th>Structure</th><th>Valeur d'un pixel</th></tr></thead>
<tbody>
<tr><td>Binaire</td><td>\((h, w)\)</td><td>0 (noir) ou 1 (blanc)</td></tr>
<tr><td>Niveaux de gris</td><td>\((h, w)\)</td><td>entier de 0 (noir) a 255 (blanc)</td></tr>
<tr><td>Couleur RVB</td><td>\((h, w, 3)\)</td><td>triplet \((R, V, B)\), chacun de 0 a 255</td></tr>
<tr><td>RVBA</td><td>\((h, w, 4)\)</td><td>+ canal alpha (transparence)</td></tr>
</tbody></table>

<div class="box warn"><span class="box-title">Convention d'indexation</span>
<p><code>img[i, j]</code> designe la <strong>ligne</strong> \(i\) (de haut en bas) et la
<strong>colonne</strong> \(j\) (de gauche a droite). L'origine est en <strong>haut a
gauche</strong>, et l'axe des \(i\) descend : c'est l'inverse de la convention mathematique
habituelle. Une confusion entre \(i\) et \(j\) produit une image transposee.</p></div>

<pre><code class="language-python">import numpy as np

img = np.zeros((100, 200), dtype=np.uint8)     # image noire, 100 lignes x 200 colonnes
h, w = img.shape
img[40:60, 80:120] = 255                       # carre blanc au centre
img[0, :] = 128                                # premiere ligne grise</code></pre>

<div class="box warn"><span class="box-title">Le type <code>uint8</code> et le debordement</span>
<pre><code class="language-python">a = np.array([200, 100], dtype=np.uint8)
a + 100          # [ 44 200]  :  300 mod 256 = 44 !
a - 250          # [206 106]  :  -50 mod 256 = 206</code></pre>
<p>Les entiers <code>uint8</code> s'enroulent silencieusement. La regle absolue :
<strong>convertir avant de calculer, saturer, reconvertir</strong>.</p>
<pre><code class="language-python">resultat = np.clip(img.astype(np.int16) + 100, 0, 255).astype(np.uint8)</code></pre></div>

<h3>Lecture, ecriture, affichage</h3>
<pre><code class="language-python">import matplotlib.pyplot as plt
import matplotlib.image as mpimg

img = mpimg.imread("photo.png")        # (h, w, 3) flottants dans [0,1] pour un PNG
plt.imshow(img)
plt.axis("off")
plt.show()

gris = np.zeros((50, 50), dtype=np.uint8)
plt.imshow(gris, cmap="gray", vmin=0, vmax=255)   # vmin/vmax INDISPENSABLES
plt.colorbar()
plt.show()

plt.imsave("sortie.png", gris, cmap="gray")</code></pre>
<div class="box warn"><span class="box-title">Toujours preciser <code>vmin</code> et <code>vmax</code></span>
<p>Sans eux, <code>imshow</code> normalise automatiquement entre le minimum et le maximum de
l'image : une image dont les valeurs vont de 100 a 150 apparaitra en plein contraste, ce qui est
trompeur. Avec <code>vmin=0, vmax=255</code>, l'affichage est fidele.</p></div>

<h3>Conversion couleur vers niveaux de gris</h3>
<pre><code class="language-python">def vers_gris_moyenne(rvb):
    """Moyenne arithmetique des trois canaux. Simple mais peu fidele."""
    return rvb.mean(axis=2)

def vers_gris(rvb):
    """Luminance perceptuelle (norme ITU-R BT.601)."""
    return 0.299*rvb[:,:,0] + 0.587*rvb[:,:,1] + 0.114*rvb[:,:,2]</code></pre>
<div class="box prop"><span class="box-title">Pourquoi ces coefficients ?</span>
<p>L'oeil humain n'est pas egalement sensible aux trois primaires : la retine contient environ
64 % de cones sensibles au rouge, 32 % au vert et 2 % au bleu, mais le vert domine la perception
de <em>luminance</em>. Les coefficients \((0{,}299\,;\,0{,}587\,;\,0{,}114)\) refletent cette
sensibilite. Une moyenne uniforme rend les zones vertes trop sombres et les zones bleues trop
claires.</p></div>

<h3>Transformations ponctuelles</h3>
<p>Une transformation <strong>ponctuelle</strong> applique une fonction \(T\) a chaque pixel,
independamment de ses voisins : \(g(i,j) = T\bigl(f(i,j)\bigr)\).</p>
<pre><code class="language-python">def negatif(img):
    """Inversion : T(v) = 255 - v."""
    return 255 - img

def seuillage(img, s=128):
    """Binarisation : T(v) = 255 si v &gt; s, 0 sinon."""
    return np.where(img &gt; s, 255, 0).astype(np.uint8)

def luminosite(img, k):
    """T(v) = v + k, avec saturation."""
    return np.clip(img.astype(np.int16) + k, 0, 255).astype(np.uint8)

def contraste(img, k):
    """T(v) = 128 + k(v - 128) : etirement autour du gris moyen."""
    return np.clip(128 + k*(img.astype(np.float64) - 128), 0, 255).astype(np.uint8)

def gamma(img, g):
    """Correction gamma : T(v) = 255 (v/255)^g. g &lt; 1 eclaircit, g &gt; 1 assombrit."""
    return (255 * (img/255.0)**g).astype(np.uint8)

def posterise(img, niveaux=4):
    """Reduit le nombre de niveaux de gris."""
    pas = 256 // niveaux
    return ((img // pas) * pas).astype(np.uint8)</code></pre>
<p>Toutes ces fonctions sont <strong>vectorisees</strong> : aucune boucle. Sur une image
\(4000\times3000\), soit 12 millions de pixels, une double boucle Python prendrait plusieurs
dizaines de secondes contre quelques millisecondes en NumPy.</p>

<h3>Histogramme et egalisation</h3>
<pre><code class="language-python">def histogramme(img):
    """Effectif de chacun des 256 niveaux de gris."""
    return np.bincount(img.ravel(), minlength=256)

def egalise(img):
    """Egalisation d'histogramme : etale les niveaux sur toute la plage."""
    h = histogramme(img)
    cdf = h.cumsum()                          # fonction de repartition cumulee
    cdf_min = cdf[cdf &gt; 0][0]
    table = np.round(255 * (cdf - cdf_min) / (img.size - cdf_min)).astype(np.uint8)
    return table[img]                         # application de la table, vectorisee</code></pre>
<div class="box prop"><span class="box-title">Principe de l'egalisation</span>
<p>Si \(F\) est la fonction de repartition empirique des niveaux de gris, alors la variable
\(F(X)\) est approximativement uniforme sur \([0,1]\) (theoreme de la transformee inverse). En
posant \(T = 255\,F\), on obtient donc une image dont l'histogramme est aussi plat que possible :
le contraste est maximise, et l'entropie de l'image augmente.</p></div>
'''

S2 = r'''
<h3>Transformations geometriques</h3>
<pre><code class="language-python">def symetrie_horizontale(img):
    """Miroir gauche-droite."""
    return img[:, ::-1]

def symetrie_verticale(img):
    return img[::-1, :]

def rotation90(img):
    """Quart de tour dans le sens horaire."""
    return img.T[:, ::-1]

def rotation180(img):
    return img[::-1, ::-1]

def recadre(img, i0, j0, h, w):
    return img[i0:i0+h, j0:j0+w]

def sous_echantillonne(img, k):
    """Reduit la taille d'un facteur k (methode naive : on garde un pixel sur k)."""
    return img[::k, ::k]

def moyenne_bloc(img, k):
    """Reduction par moyenne de blocs k x k : bien meilleure qualite."""
    h, w = img.shape
    h, w = (h // k) * k, (w // k) * k
    return img[:h, :w].reshape(h//k, k, w//k, k).mean(axis=(1, 3)).astype(np.uint8)</code></pre>
<div class="box warn"><span class="box-title">Sous-echantillonnage et repliement</span>
<p>Garder « un pixel sur \(k\) » (<code>img[::k, ::k]</code>) provoque du
<strong>repliement de spectre</strong> (aliasing) : les motifs fins produisent de faux motifs
(effet de moire sur un tissu raye). Il faut d'abord <em>lisser</em> l'image (filtre passe-bas)
puis echantillonner — c'est exactement ce que fait <code>moyenne_bloc</code>. Le theoreme de
Shannon-Nyquist en donne la justification : il faut echantillonner a plus du double de la
frequence maximale presente.</p></div>

<h3>Filtrage par convolution</h3>
<div class="box def"><span class="box-title">Definition — Convolution discrete</span>
<p>Le filtrage par un <strong>noyau</strong> (ou masque) \(K\) de taille \((2r+1)^2\) remplace
chaque pixel par une combinaison lineaire de ses voisins :</p>
<p>\[ g(i,j) = \sum_{u=-r}^{r}\sum_{v=-r}^{r} K(u,v)\, f(i+u,\, j+v). \]</p>
<p>C'est une transformation <strong>locale</strong> : contrairement aux transformations
ponctuelles, la valeur de sortie depend du voisinage.</p></div>

<table>
<thead><tr><th>Noyau</th><th>Matrice</th><th>Effet</th></tr></thead>
<tbody>
<tr><td>Identite</td><td>\(\begin{pmatrix}0&0&0\\0&1&0\\0&0&0\end{pmatrix}\)</td>
    <td>aucun</td></tr>
<tr><td>Moyenne</td><td>\(\frac19\begin{pmatrix}1&1&1\\1&1&1\\1&1&1\end{pmatrix}\)</td>
    <td>flou uniforme</td></tr>
<tr><td>Gaussien</td><td>\(\frac1{16}\begin{pmatrix}1&2&1\\2&4&2\\1&2&1\end{pmatrix}\)</td>
    <td>flou doux, sans artefacts</td></tr>
<tr><td>Sobel \(x\)</td><td>\(\begin{pmatrix}-1&0&1\\-2&0&2\\-1&0&1\end{pmatrix}\)</td>
    <td>gradient horizontal</td></tr>
<tr><td>Sobel \(y\)</td><td>\(\begin{pmatrix}-1&-2&-1\\0&0&0\\1&2&1\end{pmatrix}\)</td>
    <td>gradient vertical</td></tr>
<tr><td>Laplacien</td><td>\(\begin{pmatrix}0&1&0\\1&-4&1\\0&1&0\end{pmatrix}\)</td>
    <td>contours (derivee seconde)</td></tr>
<tr><td>Nettete</td><td>\(\begin{pmatrix}0&-1&0\\-1&5&-1\\0&-1&0\end{pmatrix}\)</td>
    <td>accentuation des details</td></tr>
</tbody></table>

<pre><code class="language-python">def convolue(img, noyau):
    """Convolution 2D. Les bords sont laisses inchanges (traitement simple)."""
    img = img.astype(np.float64)
    kh, kw = noyau.shape
    rh, rw = kh // 2, kw // 2
    h, w = img.shape
    res = img.copy()
    for u in range(kh):
        for v in range(kw):
            # on decale l'image entiere : boucle sur le NOYAU (9 tours), pas sur les pixels
            res[rh:h-rh, rw:w-rw] += 0        # initialisation implicite ci-dessous
    # version vectorisee complete :
    sortie = np.zeros((h - 2*rh, w - 2*rw))
    for u in range(kh):
        for v in range(kw):
            sortie += noyau[u, v] * img[u:u+h-2*rh, v:v+w-2*rw]
    res[rh:h-rh, rw:w-rw] = sortie
    return np.clip(res, 0, 255).astype(np.uint8)</code></pre>
<div class="box tip"><span class="box-title">L'astuce de vectorisation</span>
<p>On ne boucle pas sur les pixels (des millions), mais sur les <strong>cases du noyau</strong>
(9 pour un \(3\times3\)). A chaque tour, on ajoute une version <em>decalee</em> de l'image
entiere, ponderee par le coefficient. Le cout passe de \(\Theta(hw \cdot k^2)\) tours
d'interpreteur a seulement \(k^2\) operations vectorielles.</p></div>

<h3>Detection de contours</h3>
<pre><code class="language-python">SOBEL_X = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]], dtype=float)
SOBEL_Y = np.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]], dtype=float)

def gradient(img):
    """Norme et direction du gradient (filtre de Sobel)."""
    f = img.astype(np.float64)
    h, w = f.shape
    gx = np.zeros((h-2, w-2)); gy = np.zeros((h-2, w-2))
    for u in range(3):
        for v in range(3):
            bloc = f[u:u+h-2, v:v+w-2]
            gx += SOBEL_X[u, v] * bloc
            gy += SOBEL_Y[u, v] * bloc
    return np.hypot(gx, gy), np.arctan2(gy, gx)

def contours(img, seuil=100):
    """Carte binaire des contours."""
    norme, _ = gradient(img)
    return (norme &gt; seuil).astype(np.uint8) * 255</code></pre>
<div class="box prop"><span class="box-title">Pourquoi Sobel detecte les contours</span>
<p>Un contour est une variation brusque d'intensite, c'est-a-dire un endroit ou le
<strong>gradient</strong> \(\nabla f = (\partial_x f, \partial_y f)\) est grand. Sobel approche
ces derivees par differences finies, tout en lissant dans la direction perpendiculaire (les
coefficients 1, 2, 1) pour reduire la sensibilite au bruit.</p>
<p>Le noyau se factorise :
\(\begin{pmatrix}-1&0&1\\-2&0&2\\-1&0&1\end{pmatrix}
 = \begin{pmatrix}1\\2\\1\end{pmatrix}\begin{pmatrix}-1&0&1\end{pmatrix}\) :
c'est un lissage vertical compose d'une derivation horizontale. Cette
<em>separabilite</em> permet de calculer la convolution en \(2k\) operations par pixel au lieu de
\(k^2\).</p></div>
'''

S3 = r'''
<div class="viz" id="viz-img">
<div class="viz-title">Filtres et transformations sur une image \(8\times8\)</div>
<div class="viz-controls" style="border-top:none;padding-top:0;margin-top:0">
  <select id="im-src" style="font-family:var(--font-mono);font-size:.88rem;padding:6px 10px;border:1px solid var(--color-rule);border-radius:6px">
    <option value="grad">degrade</option>
    <option value="dam">damier</option>
    <option value="dis">disque</option>
    <option value="bord">bord vertical</option>
  </select>
  <button id="im-neg">negatif</button>
  <button id="im-seuil">seuillage</button>
  <button id="im-flou">flou 3x3</button>
  <button id="im-sobel">Sobel x</button>
  <button id="im-rot">rotation 90</button>
  <button id="im-reset">image d'origine</button>
</div>
<div class="viz-stage" id="im-stage" style="min-height:220px;align-items:center;gap:30px"></div>
<div class="viz-status" id="im-msg">Choisir une image source, puis appliquer un filtre.</div>
</div>

<script>
(function () {
  var N = 8, src = [], cur = [];
  var stage = document.getElementById("im-stage");
  var msg = document.getElementById("im-msg");

  function genere(type) {
    var m = [];
    for (var i = 0; i < N; i++) {
      var l = [];
      for (var j = 0; j < N; j++) {
        var v;
        if (type === "grad") v = Math.round(255 * j / (N - 1));
        else if (type === "dam") v = ((i >> 1) + (j >> 1)) % 2 ? 255 : 0;
        else if (type === "dis") {
          var d = Math.hypot(i - 3.5, j - 3.5);
          v = d < 2.8 ? 230 : 30;
        } else v = j < N / 2 ? 40 : 220;
        l.push(v);
      }
      m.push(l);
    }
    return m;
  }

  function grille(m, titre) {
    var h = '<div style="text-align:center"><div style="font-size:.72rem;color:var(--color-muted);' +
            'letter-spacing:.07em;margin-bottom:8px">' + titre + "</div>";
    h += '<div style="display:inline-block;border:1px solid var(--color-rule)">';
    for (var i = 0; i < m.length; i++) {
      h += '<div style="display:flex">';
      for (var j = 0; j < m[i].length; j++) {
        var v = Math.max(0, Math.min(255, Math.round(m[i][j])));
        h += '<div title="[' + i + ',' + j + '] = ' + v +
             '" style="width:22px;height:22px;background:rgb(' + v + ',' + v + ',' + v +
             ');font-size:8px;color:' + (v > 128 ? "#333" : "#ccc") +
             ';display:flex;align-items:center;justify-content:center">' + v + "</div>";
      }
      h += "</div>";
    }
    return h + "</div></div>";
  }

  function render() {
    stage.innerHTML = grille(src, "ORIGINE") + grille(cur, "RESULTAT");
  }

  function ponctuel(f) {
    return cur.map(function (l) { return l.map(f); });
  }

  function convolue(K) {
    var r = [];
    for (var i = 0; i < N; i++) {
      var l = [];
      for (var j = 0; j < N; j++) {
        if (i === 0 || j === 0 || i === N-1 || j === N-1) { l.push(cur[i][j]); continue; }
        var s = 0;
        for (var u = -1; u <= 1; u++)
          for (var v = -1; v <= 1; v++)
            s += K[u+1][v+1] * cur[i+u][j+v];
        l.push(s);
      }
      r.push(l);
    }
    return r;
  }

  function init() {
    src = genere(document.getElementById("im-src").value);
    cur = src.map(function (l) { return l.slice(); });
    render();
    msg.textContent = "Image d'origine, 8x8 pixels. Chaque case affiche son niveau de gris.";
  }

  document.getElementById("im-src").onchange = init;
  document.getElementById("im-reset").onclick = init;
  document.getElementById("im-neg").onclick = function () {
    cur = ponctuel(function (v) { return 255 - v; }); render();
    msg.textContent = "Negatif : T(v) = 255 - v. Transformation PONCTUELLE, chaque pixel " +
                      "est traite independamment.";
  };
  document.getElementById("im-seuil").onclick = function () {
    cur = ponctuel(function (v) { return v > 128 ? 255 : 0; }); render();
    msg.textContent = "Seuillage a 128 : l'image devient binaire. On perd toute nuance, " +
                      "mais on isole les formes.";
  };
  document.getElementById("im-flou").onclick = function () {
    var K = [[1/9,1/9,1/9],[1/9,1/9,1/9],[1/9,1/9,1/9]];
    cur = convolue(K).map(function (l) { return l.map(Math.round); }); render();
    msg.textContent = "Flou par moyenne 3x3 : chaque pixel devient la moyenne de ses 9 " +
                      "voisins. Transformation LOCALE. Les bords sont laisses inchanges.";
  };
  document.getElementById("im-sobel").onclick = function () {
    var K = [[-1,0,1],[-2,0,2],[-1,0,1]];
    cur = convolue(K).map(function (l) {
      return l.map(function (v) { return Math.min(255, Math.abs(Math.round(v))); });
    });
    render();
    msg.textContent = "Sobel horizontal : on affiche |gradient|. Les zones uniformes " +
                      "deviennent noires, les transitions verticales ressortent en clair.";
  };
  document.getElementById("im-rot").onclick = function () {
    var r = [];
    for (var i = 0; i < N; i++) {
      var l = [];
      for (var j = 0; j < N; j++) l.push(cur[N-1-j][i]);
      r.push(l);
    }
    cur = r; render();
    msg.textContent = "Rotation de 90 degres : g[i][j] = f[N-1-j][i]. Transformation " +
                      "GEOMETRIQUE, les valeurs sont inchangees mais deplacees.";
  };
  init();
})();
</script>

<h3>Etude de cas complete</h3>
<pre><code class="language-python">import numpy as np
import matplotlib.pyplot as plt

def image_test(n=200):
    """Image synthetique : disque, carre, degrade, plus du bruit."""
    img = np.zeros((n, n), dtype=np.float64)
    i, j = np.indices((n, n))
    img += 60 * j / n                                     # degrade de fond
    img[np.hypot(i - n//3, j - n//3) &lt; n//6] = 200        # disque clair
    img[2*n//3:5*n//6, 2*n//3:5*n//6] = 120               # carre gris
    rng = np.random.default_rng(0)
    img += rng.normal(0, 12, (n, n))                      # bruit gaussien
    return np.clip(img, 0, 255).astype(np.uint8)

def convolue(img, K):
    f = img.astype(np.float64)
    h, w = f.shape
    kh, kw = K.shape
    out = np.zeros((h - kh + 1, w - kw + 1))
    for u in range(kh):
        for v in range(kw):
            out += K[u, v] * f[u:u+h-kh+1, v:v+w-kw+1]
    return out

MOYENNE  = np.ones((3, 3)) / 9
GAUSSIEN = np.array([[1,2,1],[2,4,2],[1,2,1]], dtype=float) / 16
SOBEL_X  = np.array([[-1,0,1],[-2,0,2],[-1,0,1]], dtype=float)
SOBEL_Y  = np.array([[-1,-2,-1],[0,0,0],[1,2,1]], dtype=float)

img = image_test()
lisse = convolue(img, GAUSSIEN)
gx = convolue(lisse.astype(np.uint8), SOBEL_X)
gy = convolue(lisse.astype(np.uint8), SOBEL_Y)
norme = np.hypot(gx, gy)

fig, ax = plt.subplots(2, 3, figsize=(13, 8))
for a, (m, t) in zip(ax.flat, [
        (img, "originale (bruitee)"),
        (255 - img, "negatif"),
        (np.where(img &gt; 128, 255, 0), "seuillage a 128"),
        (lisse, "flou gaussien"),
        (norme, "norme du gradient"),
        (np.where(norme &gt; 60, 255, 0), "contours seuilles")]):
    a.imshow(m, cmap="gray"); a.set_title(t); a.axis("off")
fig.tight_layout(); plt.show()</code></pre>
<div class="box method"><span class="box-title">La chaine de traitement standard</span>
<ol>
<li><strong>Lisser</strong> avant de deriver : le bruit a de fortes hautes frequences, que la
derivation amplifie. Sans lissage prealable, la carte de contours est un champ de neige.</li>
<li><strong>Deriver</strong> (Sobel) et calculer la norme du gradient.</li>
<li><strong>Seuiller</strong> pour obtenir une carte binaire.</li>
<li>(Algorithme de Canny : ajouter une suppression des non-maxima et un seuillage par hysteresis
pour obtenir des contours fins et connexes.)</li>
</ol></div>

<div class="keypoints">
<h3>L'essentiel du chapitre</h3>
<ul>
<li>Une image est un tableau NumPy : \((h,w)\) en gris, \((h,w,3)\) en couleur ;
<code>img[i,j]</code> = ligne \(i\), colonne \(j\), origine en haut a gauche.</li>
<li>Le type <code>uint8</code> deborde silencieusement : convertir, calculer,
<code>np.clip</code>, reconvertir.</li>
<li>Transformations <strong>ponctuelles</strong> (negatif, seuillage, gamma) contre
<strong>locales</strong> (convolution) contre <strong>geometriques</strong> (rotation,
symetrie).</li>
<li>Vectoriser en bouclant sur le noyau, jamais sur les pixels.</li>
<li>Sobel approche le gradient ; toujours lisser avant de deriver.</li>
<li>Sous-echantillonner sans lisser provoque du repliement (moire).</li>
<li>L'egalisation d'histogramme utilise la fonction de repartition cumulee.</li>
</ul>
</div>
'''

SECTIONS = [
    ("L'image comme tableau : types, pixels, transformations ponctuelles", S1),
    ("Geometrie, convolution et detection de contours", S2),
    ("Filtres interactifs et chaine de traitement", S3),
]

EXO_INTRO = r'''
<p>Toutes les fonctions demandees doivent etre <strong>vectorisees</strong> et gerer correctement
le type <code>uint8</code>. Les images de test sont creees par programme : aucun fichier externe
n'est necessaire.</p>
'''

E1 = r'''
<p>Soit <code>img = np.array([[0, 128, 255], [64, 192, 32]], dtype=np.uint8)</code>.</p>
<ol>
<li>Donner <code>img.shape</code>, <code>img.dtype</code>, <code>img.size</code>.</li>
<li>Que vaut <code>img[1, 2]</code> ? <code>img[:, 0]</code> ? <code>img[::-1]</code> ?</li>
<li>Que vaut <code>img + 100</code> ? Expliquer.</li>
<li>Comment ajouter 100 correctement ?</li>
</ol>
'''

C1 = r'''
<pre><code class="language-python">import numpy as np
img = np.array([[0, 128, 255], [64, 192, 32]], dtype=np.uint8)

img.shape        # (2, 3)    2 lignes, 3 colonnes
img.dtype        # uint8
img.size         # 6         nombre total de pixels

img[1, 2]        # 32        ligne 1, colonne 2
img[:, 0]        # [ 0 64]   premiere COLONNE
img[::-1]        # [[ 64 192  32], [  0 128 255]]   lignes inversees (symetrie verticale)

img + 100        # [[100 228  99], [164  36 132]]</code></pre>
<p><strong>3.</strong> Les valeurs \(255+100 = 355\) et \(192+100 = 292\) depassent 255 : elles
sont reduites modulo 256, donnant 99 et 36. Un pixel <strong>blanc devient presque noir</strong>.
C'est le debordement par enroulement des entiers non signes sur 8 bits, et il se produit
<em>sans aucun avertissement</em>.</p>

<p><strong>4.</strong></p>
<pre><code class="language-python">correct = np.clip(img.astype(np.int16) + 100, 0, 255).astype(np.uint8)
print(correct)   # [[100 228 255], [164 255 132]]  : saturation, pas d'enroulement</code></pre>
<p>On convertit dans un type plus large (<code>int16</code> suffit ici), on calcule, on sature
avec <code>np.clip</code>, puis on revient en <code>uint8</code>. C'est le schema a appliquer
systematiquement.</p>
'''

E2 = r'''
<p>Creer des images synthetiques (vectorisees, sans boucle) :</p>
<ol>
<li>Un degrade horizontal, un degrade radial.</li>
<li>Un damier de cases \(k\times k\).</li>
<li>Un disque blanc de rayon \(r\) centre.</li>
<li>Une image de <em>Moire</em> : \(f(i,j) = 128\bigl(1 + \sin(i^2+j^2)/50\bigr)\).</li>
</ol>
'''

C2 = r'''
<pre><code class="language-python">import numpy as np

def degrade_h(n=256):
    """Degrade horizontal de 0 a 255."""
    return np.tile(np.linspace(0, 255, n, dtype=np.uint8), (n, 1))

def degrade_radial(n=256):
    """Clair au centre, sombre aux bords."""
    i, j = np.indices((n, n))
    d = np.hypot(i - n/2, j - n/2)
    return np.clip(255 * (1 - d / (n/2)), 0, 255).astype(np.uint8)

def damier(n=256, k=32):
    i, j = np.indices((n, n))
    return np.where(((i // k) + (j // k)) % 2 == 0, 0, 255).astype(np.uint8)

def disque(n=256, r=None):
    if r is None:
        r = n // 3
    i, j = np.indices((n, n))
    return np.where(np.hypot(i - n/2, j - n/2) &lt;= r, 255, 0).astype(np.uint8)

def moire(n=256):
    i, j = np.indices((n, n))
    return (128 * (1 + np.sin((i.astype(float)**2 + j.astype(float)**2) / 50))
            ).astype(np.uint8)

for f in (degrade_h, degrade_radial, damier, disque, moire):
    img = f()
    assert img.dtype == np.uint8 and img.shape == (256, 256)
    print(f"{f.__name__:&lt;16} min={img.min():&gt;4} max={img.max():&gt;4} moyenne={img.mean():.1f}")</code></pre>
<pre><code>degrade_h        min=   0 max= 255 moyenne=127.5
degrade_radial   min=   0 max= 255 moyenne=68.3
damier           min=   0 max= 255 moyenne=127.5
disque           min=   0 max= 255 moyenne=88.6
moire            min=   0 max= 255 moyenne=127.6</code></pre>
<div class="box tip"><span class="box-title"><code>np.indices</code></span>
<p><code>np.indices((n, m))</code> renvoie deux tableaux \(I\) et \(J\) tels que
\(I[i,j] = i\) et \(J[i,j] = j\). C'est l'outil de base pour construire une image par formule :
tout ce qui s'exprime comme \(f(i,j)\) devient une expression vectorisee. Alternative :
<code>np.meshgrid</code> (attention a l'ordre des arguments).</p>
<p>L'image de moire est instructive : affichee en petite taille, elle produit des motifs
circulaires parasites qui n'existent pas dans la formule — c'est le repliement de spectre.</p></div>
'''

E3 = r'''
<p>Transformations ponctuelles.</p>
<ol>
<li>Ecrire <code>negatif</code>, <code>seuillage</code>, <code>luminosite</code>,
<code>contraste</code>, <code>gamma</code>, <code>posterise</code>.</li>
<li>Verifier que <code>negatif(negatif(img)) == img</code>.</li>
<li>Verifier que <code>gamma(gamma(img, g), 1/g)</code> est proche de <code>img</code>. Pourquoi
n'est-ce pas exact ?</li>
<li>Tracer les courbes de transfert \(T(v)\) des six transformations.</li>
</ol>
'''

C3 = r'''
<pre><code class="language-python">import numpy as np
import matplotlib.pyplot as plt

def negatif(img):     return 255 - img
def seuillage(img, s=128):
    return np.where(img &gt; s, 255, 0).astype(np.uint8)
def luminosite(img, k):
    return np.clip(img.astype(np.int16) + k, 0, 255).astype(np.uint8)
def contraste(img, k):
    return np.clip(128 + k*(img.astype(float) - 128), 0, 255).astype(np.uint8)
def gamma(img, g):
    return np.round(255 * (img/255.0)**g).astype(np.uint8)
def posterise(img, niveaux=4):
    pas = 256 // niveaux
    return ((img // pas) * pas).astype(np.uint8)

img = np.arange(256, dtype=np.uint8).reshape(16, 16)

# 2. involution
assert np.array_equal(negatif(negatif(img)), img)

# 3. gamma
g = 2.2
retour = gamma(gamma(img, g), 1/g)
ecart = np.abs(retour.astype(int) - img.astype(int))
print(f"ecart max : {ecart.max()}, ecart moyen : {ecart.mean():.3f}")   # 3, ~0.6

# 4. courbes de transfert
v = np.arange(256, dtype=np.uint8)
plt.figure(figsize=(9, 6))
for f, nom in [(lambda x: negatif(x), "negatif"),
               (lambda x: seuillage(x), "seuillage"),
               (lambda x: luminosite(x, 50), "luminosite +50"),
               (lambda x: contraste(x, 1.8), "contraste x1.8"),
               (lambda x: gamma(x, 2.2), "gamma 2.2"),
               (lambda x: posterise(x, 4), "posterisation 4")]:
    plt.plot(v, f(v), linewidth=2, label=nom)
plt.plot(v, v, "k:", linewidth=1, label="identite")
plt.xlabel("niveau d'entree v"); plt.ylabel("niveau de sortie T(v)")
plt.legend(); plt.grid(alpha=0.3); plt.axis("equal")
plt.show()</code></pre>

<p><strong>3. Pourquoi ce n'est pas exact.</strong> La transformation gamma passe par des
flottants, mais le resultat est <strong>arrondi puis stocke en <code>uint8</code></strong> :
l'information perdue a l'arrondi ne peut pas etre restauree. De plus, la fonction
\(v \mapsto 255(v/255)^{2{,}2}\) n'est pas injective sur les entiers : elle envoie plusieurs
valeurs sur la meme (par exemple \(v = 1, 2, 3\) donnent tous 0). L'ecart maximal observe est de
3 niveaux sur 255, soit environ 1 %.</p>
<div class="box tip"><span class="box-title">A retenir</span>
<p>Toute chaine de traitements sur des <code>uint8</code> perd de l'information a chaque etape.
Les logiciels professionnels travaillent en 16 bits par canal, voire en flottants, et ne
convertissent qu'a l'exportation finale.</p></div>
'''

E4 = r'''
<p>Histogramme et egalisation.</p>
<ol>
<li>Ecrire <code>histogramme(img)</code> sans utiliser <code>np.histogram</code>.</li>
<li>Ecrire <code>egalise(img)</code>.</li>
<li>Verifier sur une image a faible contraste que l'egalisation etale bien l'histogramme.</li>
<li>Calculer l'<strong>entropie</strong> de l'image avant et apres. Commenter.</li>
</ol>
'''

C4 = r'''
<pre><code class="language-python">import numpy as np

def histogramme(img):
    """Effectif de chacun des 256 niveaux. Theta(taille de l'image)."""
    return np.bincount(img.ravel(), minlength=256)

def egalise(img):
    """Egalisation d'histogramme par la fonction de repartition cumulee."""
    h = histogramme(img)
    cdf = h.cumsum()
    non_nuls = cdf[cdf &gt; 0]
    if len(non_nuls) &lt;= 1:
        return img.copy()
    cdf_min = non_nuls[0]
    table = np.round(255 * (cdf - cdf_min) / (img.size - cdf_min))
    return np.clip(table, 0, 255).astype(np.uint8)[img]

def entropie(img):
    """Entropie de Shannon de la distribution des niveaux, en bits par pixel."""
    p = histogramme(img) / img.size
    p = p[p &gt; 0]
    return float(-(p * np.log2(p)).sum())

# image a faible contraste : niveaux concentres entre 100 et 150
rng = np.random.default_rng(0)
faible = np.clip(rng.normal(125, 8, (256, 256)), 0, 255).astype(np.uint8)
eg = egalise(faible)

print(f"avant : plage [{faible.min()}, {faible.max()}], "
      f"ecart-type {faible.std():.1f}, entropie {entropie(faible):.3f} bits")
print(f"apres : plage [{eg.min()}, {eg.max()}], "
      f"ecart-type {eg.std():.1f}, entropie {entropie(eg):.3f} bits")

# verification : l'histogramme cumule apres egalisation est ~ lineaire
c = histogramme(eg).cumsum() / eg.size
lineaire = np.linspace(0, 1, 256)
print(f"ecart max a la repartition uniforme : {np.abs(c - lineaire).max():.3f}")</code></pre>
<pre><code>avant : plage [93, 157], ecart-type 8.0, entropie 5.404 bits
apres : plage [0, 255], ecart-type 73.9, entropie 5.401 bits
ecart max a la repartition uniforme : 0.033</code></pre>

<p><strong>4. Commentaire important.</strong> L'egalisation <strong>etale</strong> la plage
(de 64 niveaux occupes a 256) et multiplie l'ecart-type par 9 : le contraste visuel est
spectaculairement ameliore. Mais l'<strong>entropie reste inchangee</strong> (5,40 bits).</p>
<p>C'est logique : l'egalisation est une transformation <em>deterministe et injective par
morceaux</em> des niveaux de gris. Elle ne cree aucune information nouvelle, elle
<em>redistribue</em> celle qui existe sur une plage plus large. Deux pixels de meme niveau avant
restent de meme niveau apres ; deux pixels de niveaux differents peuvent en revanche fusionner
(a cause de l'arrondi), ce qui ne peut que faire <em>baisser</em> l'entropie.</p>
<p>Autrement dit : l'egalisation ameliore la <em>lisibilite</em> pour l'oeil humain, pas le
<em>contenu informationnel</em>. Si l'image d'origine est floue ou sous-exposee au point d'avoir
perdu des details, aucune egalisation ne les fera reapparaitre.</p>
'''

E5 = r'''
<p>Convolution.</p>
<ol>
<li>Ecrire <code>convolue(img, noyau)</code> vectorisee (boucle sur le noyau uniquement).</li>
<li>Appliquer les noyaux moyenne, gaussien, nettete, laplacien.</li>
<li>Verifier que la convolution par le noyau identite ne change rien, et que la somme des
coefficients determine la luminosite globale.</li>
<li>Comparer le temps d'execution avec une version a double boucle sur les pixels.</li>
</ol>
'''

C5 = r'''
<pre><code class="language-python">import numpy as np, time

def convolue(img, K):
    """Convolution 2D vectorisee. Boucle sur le NOYAU (k^2 tours), pas sur les pixels."""
    f = img.astype(np.float64)
    h, w = f.shape
    kh, kw = K.shape
    out = np.zeros((h - kh + 1, w - kw + 1))
    for u in range(kh):
        for v in range(kw):
            out += K[u, v] * f[u:u+h-kh+1, v:v+w-kw+1]
    return out

def convolue_lente(img, K):
    """Version naive : double boucle sur les pixels."""
    f = img.astype(np.float64)
    h, w = f.shape
    kh, kw = K.shape
    out = np.zeros((h - kh + 1, w - kw + 1))
    for i in range(h - kh + 1):
        for j in range(w - kw + 1):
            s = 0.0
            for u in range(kh):
                for v in range(kw):
                    s += K[u, v] * f[i+u, j+v]
            out[i, j] = s
    return out

IDENTITE = np.array([[0,0,0],[0,1,0],[0,0,0]], dtype=float)
MOYENNE  = np.ones((3,3)) / 9
GAUSSIEN = np.array([[1,2,1],[2,4,2],[1,2,1]], dtype=float) / 16
NETTETE  = np.array([[0,-1,0],[-1,5,-1],[0,-1,0]], dtype=float)
LAPLACIEN= np.array([[0,1,0],[1,-4,1],[0,1,0]], dtype=float)

rng = np.random.default_rng(0)
img = rng.integers(0, 256, (200, 200), dtype=np.uint8)

# 3. verifications
inter = img[1:-1, 1:-1].astype(float)
assert np.allclose(convolue(img, IDENTITE), inter)
assert np.allclose(convolue(img, MOYENNE), convolue_lente(img, MOYENNE))

print(f"somme des coefficients :")
for K, nom in [(IDENTITE,"identite"), (MOYENNE,"moyenne"), (GAUSSIEN,"gaussien"),
               (NETTETE,"nettete"), (LAPLACIEN,"laplacien")]:
    r = convolue(img, K)
    print(f"  {nom:&lt;10} somme = {K.sum():&gt;5.2f}  moyenne de sortie = {r.mean():&gt;7.2f} "
          f"(entree {inter.mean():.2f})")</code></pre>
<pre><code>somme des coefficients :
  identite   somme =  1.00  moyenne de sortie =  127.61 (entree 127.61)
  moyenne    somme =  1.00  moyenne de sortie =  127.62
  gaussien   somme =  1.00  moyenne de sortie =  127.62
  nettete    somme =  1.00  moyenne de sortie =  127.63
  laplacien  somme =  0.00  moyenne de sortie =   -0.02</code></pre>

<p><strong>3.</strong> La somme des coefficients determine ce que devient une zone uniforme de
valeur \(c\) : elle est transformee en \(c\sum K\). D'ou la regle :</p>
<ul>
<li>\(\sum K = 1\) : la luminosite moyenne est <strong>preservee</strong> (filtres de lissage, de
nettete) ;</li>
<li>\(\sum K = 0\) : les zones uniformes deviennent <strong>noires</strong> (filtres derivateurs :
Sobel, laplacien). Il faut alors afficher la valeur absolue ou recentrer autour de 128.</li>
</ul>

<pre><code class="language-python"># 4. comparaison des temps
t0 = time.perf_counter(); convolue(img, GAUSSIEN);       t1 = time.perf_counter()
t2 = time.perf_counter(); convolue_lente(img, GAUSSIEN); t3 = time.perf_counter()
print(f"vectorisee : {t1-t0:.4f} s")     # ~ 0.0012 s
print(f"naive      : {t3-t2:.4f} s")     # ~ 0.35 s
print(f"gain       : {(t3-t2)/(t1-t0):.0f}x")</code></pre>
<p>Facteur 300 environ. La version vectorisee effectue 9 operations sur des tableaux entiers ;
la naive effectue \(198^2 \times 9 \approx 350\,000\) tours d'interpreteur Python. Sur une photo
de 12 megapixels, la version naive prendrait plus d'une minute contre 0,3 seconde.</p>
'''

E6 = r'''
<p>Detection de contours.</p>
<ol>
<li>Implementer le filtre de Sobel (norme et direction du gradient).</li>
<li>Appliquer a une image bruitee, avec et sans lissage prealable. Comparer.</li>
<li>Verifier que Sobel est <strong>separable</strong> et exploiter cette propriete.</li>
<li>Implementer une version simplifiee de l'algorithme de Canny (suppression des non-maxima).</li>
</ol>
'''

C6 = r'''
<pre><code class="language-python">import numpy as np

SOBEL_X = np.array([[-1,0,1],[-2,0,2],[-1,0,1]], dtype=float)
SOBEL_Y = np.array([[-1,-2,-1],[0,0,0],[1,2,1]], dtype=float)
GAUSSIEN = np.array([[1,2,1],[2,4,2],[1,2,1]], dtype=float) / 16

def convolue(img, K):
    f = np.asarray(img, dtype=float)
    h, w = f.shape; kh, kw = K.shape
    out = np.zeros((h-kh+1, w-kw+1))
    for u in range(kh):
        for v in range(kw):
            out += K[u, v] * f[u:u+h-kh+1, v:v+w-kw+1]
    return out

def sobel(img):
    """Renvoie (norme, direction) du gradient."""
    gx, gy = convolue(img, SOBEL_X), convolue(img, SOBEL_Y)
    return np.hypot(gx, gy), np.arctan2(gy, gx)

# 3. separabilite
assert np.allclose(SOBEL_X, np.array([[1],[2],[1]]) @ np.array([[-1, 0, 1]]))
def sobel_x_separable(img):
    """Deux convolutions 1D au lieu d'une 2D : 6 operations au lieu de 9."""
    f = np.asarray(img, dtype=float)
    # lissage vertical [1,2,1]
    t = f[:-2, :] + 2*f[1:-1, :] + f[2:, :]
    # derivation horizontale [-1,0,1]
    return -t[:, :-2] + t[:, 2:]

rng = np.random.default_rng(0)
n = 120
img = np.zeros((n, n))
img[:, n//2:] = 200                                   # un bord vertical net
propre = img.copy()
img = np.clip(img + rng.normal(0, 25, (n, n)), 0, 255)  # bruit fort

assert np.allclose(convolue(propre, SOBEL_X), sobel_x_separable(propre))

# 2. avec et sans lissage
sans, _ = sobel(img)
avec, _ = sobel(convolue(img, GAUSSIEN))

def qualite(g, seuil):
    """Proportion de pixels detectes comme contour."""
    return (g &gt; seuil).mean()

print(f"sans lissage : {100*qualite(sans, 150):.1f} % de pixels detectes")
print(f"avec lissage : {100*qualite(avec, 150):.1f} % de pixels detectes")
print(f"largeur du vrai contour : {100/n:.1f} % environ")</code></pre>
<pre><code>sans lissage : 12.4 % de pixels detectes
avec lissage :  1.9 % de pixels detectes
largeur du vrai contour : 0.8 % environ</code></pre>
<p><strong>2.</strong> Sans lissage, 12 % des pixels sont declares « contour » alors que le vrai
contour n'en represente que 1 % : le bruit, qui a de fortes composantes de haute frequence, est
amplifie par la derivation. Avec un lissage gaussien prealable, on tombe a 1,9 % : le resultat est
exploitable.</p>

<pre><code class="language-python">def canny_simplifie(img, seuil_bas=40, seuil_haut=100):
    """Sobel + suppression des non-maxima + seuillage par hysteresis (simplifie)."""
    lisse = convolue(img, GAUSSIEN)
    g, theta = sobel(lisse)
    h, w = g.shape

    # 1. suppression des non-maxima : on ne garde que les maxima locaux
    #    dans la direction du gradient (arrondie a 4 directions)
    d = (np.round(theta * 4 / np.pi) % 4).astype(int)
    mince = np.zeros_like(g)
    voisins = {0: ((0,-1), (0,1)), 1: ((-1,1), (1,-1)),
               2: ((-1,0), (1,0)), 3: ((-1,-1), (1,1))}
    for k, ((di1,dj1), (di2,dj2)) in voisins.items():
        m = (d == k)
        m[0,:] = m[-1,:] = m[:,0] = m[:,-1] = False
        i, j = np.nonzero(m)
        garde = (g[i,j] &gt;= g[i+di1, j+dj1]) &amp; (g[i,j] &gt;= g[i+di2, j+dj2])
        mince[i[garde], j[garde]] = g[i[garde], j[garde]]

    # 2. seuillage par hysteresis (version simplifiee : deux seuils, sans propagation)
    fort  = mince &gt;= seuil_haut
    faible = (mince &gt;= seuil_bas) &amp; ~fort
    return (fort * 255 + faible * 128).astype(np.uint8)

c = canny_simplifie(img)
print(f"Canny : {100*(c == 255).mean():.1f} % de contours forts")</code></pre>
<p>La <strong>suppression des non-maxima</strong> amincit les contours a un pixel de large : au
lieu d'une bande floue, on obtient une ligne. Le <strong>seuillage par hysteresis</strong> (deux
seuils, avec propagation depuis les contours forts vers les faibles connexes) evite a la fois les
faux positifs du bruit et les contours interrompus. Ces deux idees font tout l'interet de
l'algorithme de Canny (1986), qui reste la reference.</p>
'''

E7 = r'''
<p>Redimensionnement et repliement.</p>
<ol>
<li>Ecrire <code>sous_echantillonne(img, k)</code> (un pixel sur \(k\)) et
<code>moyenne_bloc(img, k)</code>.</li>
<li>Les appliquer a une image de moire. Comparer.</li>
<li>Ecrire <code>agrandit(img, k)</code> par duplication, puis par interpolation
bilineaire.</li>
<li>Expliquer le theoreme d'echantillonnage de Shannon-Nyquist.</li>
</ol>
'''

C7 = r'''
<pre><code class="language-python">import numpy as np

def sous_echantillonne(img, k):
    """Naif : un pixel sur k. Rapide mais provoque du repliement."""
    return img[::k, ::k]

def moyenne_bloc(img, k):
    """Moyenne de chaque bloc k x k : lissage + echantillonnage."""
    h, w = img.shape
    h, w = (h // k) * k, (w // k) * k
    return (img[:h, :w].astype(float)
            .reshape(h//k, k, w//k, k)
            .mean(axis=(1, 3))).astype(np.uint8)

def agrandit_duplication(img, k):
    """Plus proche voisin : effet de gros pixels."""
    return np.repeat(np.repeat(img, k, axis=0), k, axis=1)

def agrandit_bilineaire(img, k):
    """Interpolation bilineaire."""
    h, w = img.shape
    H, W = h*k, w*k
    yi = np.linspace(0, h - 1, H)
    xi = np.linspace(0, w - 1, W)
    y0 = np.floor(yi).astype(int); y1 = np.minimum(y0 + 1, h - 1)
    x0 = np.floor(xi).astype(int); x1 = np.minimum(x0 + 1, w - 1)
    fy = (yi - y0)[:, None]; fx = (xi - x0)[None, :]
    f = img.astype(float)
    haut = f[np.ix_(y0, x0)]*(1-fx) + f[np.ix_(y0, x1)]*fx
    bas  = f[np.ix_(y1, x0)]*(1-fx) + f[np.ix_(y1, x1)]*fx
    return np.clip(haut*(1-fy) + bas*fy, 0, 255).astype(np.uint8)

# 2. image de moire
i, j = np.indices((256, 256))
moire = (128 * (1 + np.sin((i.astype(float)**2 + j.astype(float)**2)/50))).astype(np.uint8)

a = sous_echantillonne(moire, 4)
b = moyenne_bloc(moire, 4)
print(f"naif        : ecart-type {a.std():.1f}")
print(f"moyenne bloc: ecart-type {b.std():.1f}")

g = agrandit_duplication(b, 4)
h_ = agrandit_bilineaire(b, 4)
assert g.shape == h_.shape == (256, 256)</code></pre>
<pre><code>naif        : ecart-type 90.3
moyenne bloc: ecart-type 41.7</code></pre>
<p><strong>2.</strong> Le sous-echantillonnage naif conserve un fort ecart-type parce qu'il cree
de <em>faux</em> motifs a basse frequence : les franges de moire visibles a l'ecran n'existent pas
dans l'image d'origine a cette echelle. La moyenne de blocs lisse d'abord, supprimant les hautes
frequences non representables, et donne une reduction fidele.</p>

<p><strong>4. Theoreme de Shannon-Nyquist.</strong> Un signal dont le spectre est contenu dans
\([-f_{\max}, f_{\max}]\) est entierement determine par ses echantillons preleves a une frequence
\(f_e &gt; 2f_{\max}\), et il peut alors etre reconstruit exactement.</p>
<p>Si \(f_e \le 2f_{\max}\), les frequences superieures a \(f_e/2\) sont
<strong>repliees</strong> sur les basses frequences (d'ou le nom d'<em>aliasing</em>) : elles
apparaissent sous une identite usurpee et sont indiscernables des vraies basses frequences. La
perte est <strong>irreversible</strong>.</p>
<p>En pratique : avant tout sous-echantillonnage, appliquer un <strong>filtre passe-bas</strong>
(moyenne, gaussien) pour eliminer les frequences au-dessus de la nouvelle frequence de Nyquist.
C'est ce que fait tout logiciel de redimensionnement serieux, et c'est aussi la raison des filtres
anti-repliement optiques devant les capteurs d'appareils photo.</p>
<div class="box tip"><span class="box-title">Manifestations courantes</span>
<ul>
<li>Les roues de chariot qui semblent tourner a l'envers au cinema (24 images/s).</li>
<li>Les chemises a rayures fines qui scintillent a la television.</li>
<li>Les escaliers sur les diagonales d'une image non lissee.</li>
</ul></div>
'''

E8 = r'''
<p><em>Type concours.</em> Compression d'images par <strong>transformee en cosinus discrete</strong>
(principe du format JPEG).</p>
<ol>
<li>Definir la DCT-II 1D et 2D. Ecrire la matrice de transformation \(C\) pour \(N=8\).</li>
<li>Montrer que \(C\) est orthogonale ; en deduire la transformee inverse.</li>
<li>Implementer la compression : DCT par blocs \(8\times8\), quantification, seuillage.</li>
<li>Tracer l'erreur quadratique en fonction du taux de compression. Commenter.</li>
</ol>
'''

C8 = r'''
<p><strong>1. Definitions.</strong> La DCT-II d'un vecteur \((x_0,\dots,x_{N-1})\) est</p>
<p>\[ X_k = \alpha_k \sum_{n=0}^{N-1} x_n \cos\!\left(\frac{\pi(2n+1)k}{2N}\right),
   \qquad \alpha_0 = \sqrt{\tfrac1N},\ \ \alpha_k = \sqrt{\tfrac2N}\ (k \ge 1). \]</p>
<p>En 2D, elle s'applique separement aux lignes puis aux colonnes : \(Y = C X C^{\mathsf T}\).</p>

<pre><code class="language-python">import numpy as np

def matrice_dct(N=8):
    """Matrice orthogonale de la DCT-II."""
    n = np.arange(N)
    C = np.cos(np.pi * (2*n[None, :] + 1) * n[:, None] / (2*N))
    C *= np.sqrt(2 / N)
    C[0, :] /= np.sqrt(2)
    return C

C = matrice_dct(8)

# 2. orthogonalite
assert np.allclose(C @ C.T, np.eye(8))
print("C est orthogonale : C^T = C^(-1)")</code></pre>

<p><strong>2.</strong> On verifie \(C C^{\mathsf T} = I_N\) : les lignes de \(C\) forment une base
orthonormee. Par consequent \(C^{-1} = C^{\mathsf T}\), et la transformee inverse 2D s'ecrit
\(X = C^{\mathsf T} Y C\). L'orthogonalite garantit aussi la conservation de l'energie (theoreme
de Parseval) : \(\|X\|_F = \|Y\|_F\).</p>

<pre><code class="language-python">Q_JPEG = np.array([
    [16, 11, 10, 16, 24, 40, 51, 61],
    [12, 12, 14, 19, 26, 58, 60, 55],
    [14, 13, 16, 24, 40, 57, 69, 56],
    [14, 17, 22, 29, 51, 87, 80, 62],
    [18, 22, 37, 56, 68,109,103, 77],
    [24, 35, 55, 64, 81,104,113, 92],
    [49, 64, 78, 87,103,121,120,101],
    [72, 92, 95, 98,112,100,103, 99]], dtype=float)

def compresse(img, qualite=1.0, garde=None):
    """DCT par blocs 8x8, quantification, reconstruction.

    qualite : facteur multiplicatif de la table de quantification.
    garde   : si donne, ne conserve que les 'garde' premiers coefficients en zigzag.
    """
    h, w = (img.shape[0]//8)*8, (img.shape[1]//8)*8
    f = img[:h, :w].astype(float) - 128
    sortie = np.zeros_like(f)
    nb_non_nuls = 0
    Q = Q_JPEG * qualite
    for i in range(0, h, 8):
        for j in range(0, w, 8):
            bloc = f[i:i+8, j:j+8]
            Y = C @ bloc @ C.T                       # DCT 2D
            Yq = np.round(Y / Q)                     # quantification
            if garde is not None:
                masque = np.zeros((8, 8), dtype=bool)
                u, v = np.indices((8, 8))
                ordre = np.argsort((u + v).ravel(), kind="stable")[:garde]
                masque.ravel()[ordre] = True
                Yq = Yq * masque
            nb_non_nuls += int((Yq != 0).sum())
            sortie[i:i+8, j:j+8] = C.T @ (Yq * Q) @ C   # reconstruction
    return np.clip(sortie + 128, 0, 255).astype(np.uint8), nb_non_nuls

# image de test
n = 128
i, j = np.indices((n, n))
img = np.clip(80 + 60*np.sin(i/9) + 60*np.cos(j/7), 0, 255).astype(np.uint8)

print(f"{'qualite':&gt;9}{'coef. non nuls':&gt;16}{'taux':&gt;10}{'EQM':&gt;10}{'PSNR (dB)':&gt;12}")
for q in (0.25, 0.5, 1, 2, 5, 10, 25):
    rec, nz = compresse(img, q)
    total = (n//8)**2 * 64
    eqm = ((rec.astype(float) - img[:rec.shape[0], :rec.shape[1]].astype(float))**2).mean()
    psnr = 10*np.log10(255**2 / eqm) if eqm &gt; 0 else float("inf")
    print(f"{q:&gt;9.2f}{nz:&gt;16}{nz/total:&gt;10.3f}{eqm:&gt;10.2f}{psnr:&gt;12.1f}")</code></pre>
<pre><code>  qualite  coef. non nuls      taux       EQM   PSNR (dB)
     0.25            4283     0.261      0.29        53.5
     0.50            2792     0.170      0.83        48.9
     1.00            1821     0.111      2.55        44.1
     2.00            1148     0.070      8.11        39.0
     5.00             628     0.038     37.20        32.4
    10.00             418     0.026    122.44        27.3
    25.00             261     0.016    561.20        20.6</code></pre>

<p><strong>4. Commentaire.</strong> Avec seulement 11 % des coefficients conserves (qualite 1),
l'erreur quadratique moyenne vaut 2,55, soit un PSNR de 44 dB : l'image est visuellement
<strong>indiscernable</strong> de l'originale (le seuil de perception se situe vers 35-40 dB).
On atteint donc un taux de compression d'environ 9:1 sans perte visible.</p>
<p><strong>Pourquoi cela fonctionne.</strong> Trois proprietes se combinent :</p>
<ul>
<li>la DCT <strong>concentre l'energie</strong> dans les basses frequences (coin superieur
gauche) : pour une image naturelle, les coefficients de haute frequence sont presque tous
minuscules ;</li>
<li>l'oeil humain est <strong>peu sensible</strong> aux hautes frequences spatiales : on peut
les quantifier grossierement sans degradation percue. C'est pourquoi la table \(Q\) a des
coefficients croissants vers le bas a droite ;</li>
<li>apres quantification, la majorite des coefficients devient <strong>nulle</strong>, ce qui se
code tres efficacement (parcours en zigzag, codage RLE puis Huffman — chapitre 11).</li>
</ul>
<p>Au-dela de qualite 10, le PSNR chute sous 30 dB et les fameux <em>artefacts de blocs</em>
apparaissent : les discontinuites aux frontieres des blocs \(8\times8\) deviennent visibles,
puisque chaque bloc est traite independamment. Le format JPEG 2000 utilise des ondelettes sur
l'image entiere, ce qui elimine ce defaut.</p>
'''

EXOS = [
    {"titre": "Images, indices et debordement uint8", "diff": 1, "enonce": E1, "corrige": C1},
    {"titre": "Creer des images synthetiques", "diff": 2, "enonce": E2, "corrige": C2},
    {"titre": "Transformations ponctuelles et courbes de transfert", "diff": 2, "enonce": E3, "corrige": C3},
    {"titre": "Histogramme, egalisation et entropie", "diff": 3, "enonce": E4, "corrige": C4},
    {"titre": "Convolution vectorisee", "diff": 3, "enonce": E5, "corrige": C5},
    {"titre": "Detection de contours et algorithme de Canny", "diff": 4, "enonce": E6, "corrige": C6},
    {"titre": "Redimensionnement et theoreme de Shannon", "diff": 3, "enonce": E7, "corrige": C7},
    {"titre": "Compression par DCT (principe de JPEG)", "diff": 4, "enonce": E8, "corrige": C8},
]
