# -*- coding: utf-8 -*-
"""Chapitre 8 — Utilisation des listes : matrices."""

S1 = r'''
<p>Python n'a pas de type « matrice » natif : on represente une matrice par une
<strong>liste de listes</strong>, chaque sous-liste etant une ligne. Cette representation est
simple, mais elle a des pieges qu'il faut connaitre avant d'ecrire la moindre ligne de code.</p>

<div class="box def"><span class="box-title">Convention</span>
<p>Une matrice \(A \in \mathcal{M}_{n,p}(\mathbb{R})\) est codee par une liste
<code>A</code> de \(n\) listes de \(p\) nombres. Le coefficient \(a_{i,j}\) (ligne \(i\), colonne
\(j\), <strong>indices a partir de 0</strong>) est <code>A[i][j]</code>.</p>
<pre><code class="language-python">A = [[1, 2, 3],
     [4, 5, 6]]        # matrice 2 x 3

n = len(A)             # 2 : nombre de lignes
p = len(A[0])          # 3 : nombre de colonnes
A[1][2]                # 6</code></pre></div>

<div class="box warn"><span class="box-title">Le piege de la construction</span>
<pre><code class="language-python">A = [[0] * 3] * 2         # PIEGE : une seule ligne, referencee deux fois
A[0][0] = 9
print(A)                  # [[9, 0, 0], [9, 0, 0]]

A = [[0] * 3 for _ in range(2)]     # CORRECT
A[0][0] = 9
print(A)                  # [[9, 0, 0], [0, 0, 0]]</code></pre>
<p><code>liste * n</code> repete la <em>reference</em>. La comprehension, elle, evalue
<code>[0]*3</code> a chaque tour et cree donc \(n\) listes distinctes. <strong>Toujours utiliser
la comprehension.</strong></p></div>

<h3>Constructions usuelles</h3>
<pre><code class="language-python">def matrice_nulle(n, p):
    """Matrice n x p remplie de zeros."""
    return [[0] * p for _ in range(n)]

def identite(n):
    """Matrice identite d'ordre n."""
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]

def matrice_depuis(f, n, p):
    """Matrice de terme general a[i][j] = f(i, j)."""
    return [[f(i, j) for j in range(p)] for i in range(n)]

H = matrice_depuis(lambda i, j: 1 / (i + j + 1), 3, 3)     # matrice de Hilbert
assert identite(2) == [[1, 0], [0, 1]]</code></pre>

<h3>Parcours</h3>
<pre><code class="language-python">A = [[1, 2, 3], [4, 5, 6]]
n, p = len(A), len(A[0])

# par indices : indispensable des qu'on modifie
for i in range(n):
    for j in range(p):
        A[i][j] *= 2

# par valeurs : quand on ne fait que lire
for ligne in A:
    for x in ligne:
        print(x, end=" ")

# une colonne
colonne_1 = [A[i][1] for i in range(n)]

# la diagonale d'une matrice carree
diagonale = [A[i][i] for i in range(min(n, p))]</code></pre>

<div class="box tip"><span class="box-title">Copie d'une matrice</span>
<pre><code class="language-python">B = A                              # alias : aucune copie
B = A[:]                           # copie SUPERFICIELLE : les lignes sont partagees !
B = [ligne[:] for ligne in A]      # copie correcte
import copy; B = copy.deepcopy(A)  # equivalent, plus general</code></pre></div>

<h3>Affichage lisible</h3>
<pre><code class="language-python">def affiche(A, largeur=7, decimales=2):
    """Affiche une matrice en colonnes alignees."""
    for ligne in A:
        print(" ".join(f"{x:{largeur}.{decimales}f}" if isinstance(x, float)
                       else f"{x:{largeur}d}" for x in ligne))

affiche([[1, 20, 300], [4000, 5, 6]])</code></pre>
<pre><code>      1      20     300
   4000       5       6</code></pre>
'''

S2 = r'''
<h3>Operations matricielles</h3>
<pre><code class="language-python">def dimensions(A):
    """(nombre de lignes, nombre de colonnes)."""
    return len(A), (len(A[0]) if A else 0)

def somme(A, B):
    """A + B. Precondition : memes dimensions. Theta(np)."""
    n, p = dimensions(A)
    return [[A[i][j] + B[i][j] for j in range(p)] for i in range(n)]

def scalaire(k, A):
    """k.A"""
    n, p = dimensions(A)
    return [[k * A[i][j] for j in range(p)] for i in range(n)]

def transposee(A):
    """A^T : la ligne i devient la colonne i. Theta(np)."""
    n, p = dimensions(A)
    return [[A[i][j] for i in range(n)] for j in range(p)]

def produit(A, B):
    """A x B. Precondition : colonnes(A) = lignes(B). Theta(n m p)."""
    n, m = dimensions(A)
    m2, p = dimensions(B)
    assert m == m2, "dimensions incompatibles"
    C = [[0] * p for _ in range(n)]
    for i in range(n):
        for j in range(p):
            s = 0
            for k in range(m):
                s += A[i][k] * B[k][j]
            C[i][j] = s
    return C

A = [[1, 2], [3, 4]]
I = [[1, 0], [0, 1]]
assert produit(A, I) == A
assert transposee(transposee(A)) == A
assert produit([[1, 2, 3]], [[1], [2], [3]]) == [[14]]</code></pre>

<div class="box prop"><span class="box-title">Complexite du produit</span>
<p>Le produit de deux matrices \(n\times n\) par la definition
\(c_{i,j} = \sum_{k} a_{i,k} b_{k,j}\) demande \(n^3\) multiplications et \(n^2(n-1)\) additions,
soit \(\Theta(n^3)\). Doubler \(n\) multiplie le temps par 8.</p>
<p>L'algorithme de <strong>Strassen</strong> (1969) abaisse ce cout a
\(\Theta(n^{\log_2 7}) \approx \Theta(n^{2{,}807})\) en remplacant 8 multiplications de blocs par
7, au prix d'additions supplementaires. Le meilleur exposant connu a ce jour est d'environ
\(2{,}37\), mais ces algorithmes ne sont pas utilises en pratique avant des tailles enormes.</p></div>

<h3>Puissance rapide d'une matrice</h3>
<pre><code class="language-python">def puissance(A, k):
    """A^k par exponentiation rapide. Theta(n^3 log k) au lieu de Theta(n^3 k)."""
    n = len(A)
    R = identite(n)
    P = [ligne[:] for ligne in A]
    while k &gt; 0:
        if k % 2 == 1:
            R = produit(R, P)
        P = produit(P, P)
        k //= 2
    return R

# suite de Fibonacci par puissance de matrice
F = [[1, 1], [1, 0]]
assert puissance(F, 10)[0][1] == 55        # F(10) = 55</code></pre>
<div class="box prop"><span class="box-title">Pourquoi cela marche</span>
<p>On ecrit \(k\) en base 2 : \(k = \sum_i b_i 2^i\). Alors
\(A^k = \prod_{i\,:\,b_i=1} A^{2^i}\). Les carres successifs \(A, A^2, A^4, \dots\) s'obtiennent
en elevant au carre le precedent : il y en a \(\lfloor\log_2 k\rfloor + 1\). Le nombre total de
produits matriciels est donc \(O(\log k)\) au lieu de \(k-1\). Pour \(k = 10^6\), on passe d'un
million de produits a une vingtaine.</p>
<p>Appliquee a \(F = \begin{pmatrix}1&1\\1&0\end{pmatrix}\), la relation
\(F^k = \begin{pmatrix}F_{k+1}&F_k\\F_k&F_{k-1}\end{pmatrix}\) donne le \(k\)-ieme terme de
Fibonacci en \(O(\log k)\) operations.</p></div>

<h3>Systemes lineaires : le pivot de Gauss</h3>
<pre><code class="language-python">def gauss(A, b):
    """Resout A x = b par elimination de Gauss avec pivot partiel.

    A : matrice carree n x n (non modifiee), b : liste de n reels.
    Renvoie la liste solution, ou None si la matrice est singuliere.
    """
    n = len(A)
    # matrice augmentee, copiee pour ne pas modifier les arguments
    M = [A[i][:] + [b[i]] for i in range(n)]

    for k in range(n):
        # 1. recherche du pivot de plus grande valeur absolue (stabilite numerique)
        imax = max(range(k, n), key=lambda i: abs(M[i][k]))
        if abs(M[imax][k]) &lt; 1e-12:
            return None                      # colonne nulle : pas de solution unique
        M[k], M[imax] = M[imax], M[k]

        # 2. elimination sous le pivot
        for i in range(k + 1, n):
            f = M[i][k] / M[k][k]
            for j in range(k, n + 1):
                M[i][j] -= f * M[k][j]

    # 3. remontee (substitution arriere)
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        s = M[i][n] - sum(M[i][j] * x[j] for j in range(i + 1, n))
        x[i] = s / M[i][i]
    return x

A = [[2, 1, -1], [-3, -1, 2], [-2, 1, 2]]
b = [8, -11, -3]
x = gauss(A, b)
print([round(v, 10) for v in x])       # [2.0, 3.0, -1.0]</code></pre>
<div class="box method"><span class="box-title">Pourquoi le pivot partiel ?</span>
<p>Diviser par un pivot tres petit amplifie les erreurs d'arrondi. Choisir a chaque etape le
coefficient de plus grande valeur absolue dans la colonne garantit que tous les facteurs
\(f = M_{i,k}/M_{k,k}\) sont de module \(\le 1\) : l'algorithme devient <strong>numeriquement
stable</strong>. Sans ce choix, un systeme parfaitement bien conditionne peut donner un resultat
faux.</p>
<p><strong>Complexite</strong> : l'elimination demande \(\sum_{k}(n-k)(n-k+2) \sim \frac{2n^3}{3}\)
operations, soit \(\Theta(n^3)\) ; la remontee \(\Theta(n^2)\).</p></div>
'''

S3 = r'''
<div class="viz" id="viz-mat">
<div class="viz-title">Produit matriciel : le coefficient \(c_{i,j}\) pas a pas</div>
<div class="viz-stage" id="mx-stage" style="min-height:150px;align-items:center"></div>
<div class="viz-controls">
  <button class="primary" id="mx-step">Coefficient suivant</button>
  <button id="mx-all">Tout calculer</button>
  <button id="mx-reset">Recommencer</button>
  <span class="viz-step-counter" id="mx-count"></span>
</div>
<div class="viz-status" id="mx-msg">Cliquer pour calculer les coefficients de C = A x B un par un.</div>
</div>

<script>
(function () {
  var A = [[1, 2, 3], [4, 5, 6]];
  var B = [[7, 8], [9, 10], [11, 12]];
  var n = 2, m = 3, p = 2;
  var C, k;
  var stage = document.getElementById("mx-stage");
  var msg = document.getElementById("mx-msg");
  var cnt = document.getElementById("mx-count");

  function grille(M, titre, hi, hj, mode) {
    var h = '<div style="text-align:center"><div style="font-size:.75rem;color:var(--color-muted);' +
            'letter-spacing:.08em;margin-bottom:6px">' + titre + "</div>";
    for (var i = 0; i < M.length; i++) {
      h += '<div style="display:flex;gap:4px;justify-content:center;margin-bottom:4px">';
      for (var j = 0; j < M[i].length; j++) {
        var c = "cell";
        if (mode === "ligne" && i === hi) c += " active";
        if (mode === "colonne" && j === hj) c += " active";
        if (mode === "cible") c += (i === hi && j === hj) ? " found"
                                 : (i * p + j < k ? " bound" : " excluded");
        h += '<div class="' + c + '">' + (M[i][j] === null ? "?" : M[i][j]) + "</div>";
      }
      h += "</div>";
    }
    return h + "</div>";
  }

  function render() {
    var i = Math.floor(k / p), j = k % p;
    var fini = k >= n * p;
    stage.innerHTML =
      '<div style="display:flex;gap:22px;align-items:center;flex-wrap:wrap;justify-content:center">' +
      grille(A, "A (2x3)", fini ? -1 : i, -1, "ligne") +
      '<div style="font-size:1.4rem;color:var(--primary)">&times;</div>' +
      grille(B, "B (3x2)", -1, fini ? -1 : j, "colonne") +
      '<div style="font-size:1.4rem;color:var(--primary)">=</div>' +
      grille(C, "C (2x2)", fini ? -1 : i, fini ? -1 : j, "cible") +
      "</div>";
    cnt.textContent = Math.min(k, n * p) + " / " + (n * p) + " coefficients";
  }

  function reset() {
    C = [[null, null], [null, null]];
    k = 0;
    render();
    msg.textContent = "C est vide. Chaque coefficient c(i,j) est le produit scalaire " +
                      "de la ligne i de A par la colonne j de B.";
  }

  function step() {
    if (k >= n * p) {
      msg.textContent = "Termine : " + (n * m * p) +
        " multiplications ont ete effectuees, soit n x m x p. Pour des matrices n x n, c'est Theta(n^3).";
      return;
    }
    var i = Math.floor(k / p), j = k % p, s = 0, det = [];
    for (var q = 0; q < m; q++) {
      s += A[i][q] * B[q][j];
      det.push(A[i][q] + "x" + B[q][j]);
    }
    C[i][j] = s;
    k++;
    render();
    msg.textContent = "c(" + i + "," + j + ") = " + det.join(" + ") + " = " + s +
                      "   (" + m + " multiplications)";
  }

  document.getElementById("mx-step").onclick = step;
  document.getElementById("mx-reset").onclick = reset;
  document.getElementById("mx-all").onclick = function () {
    while (k < n * p) step();
    step();
  };
  reset();
})();
</script>

<h3>Matrices et images</h3>
<p>Une image en niveaux de gris est exactement une matrice d'entiers de 0 (noir) a 255 (blanc).
Les traitements du chapitre 19 sont donc des operations matricielles.</p>
<pre><code class="language-python">def negatif(img):
    """Inverse les niveaux de gris."""
    return [[255 - x for x in ligne] for ligne in img]

def rotation_90(A):
    """Rotation d'un quart de tour dans le sens horaire."""
    n, p = len(A), len(A[0])
    return [[A[n-1-i][j] for i in range(n)] for j in range(p)]

def symetrie_horizontale(A):
    return [ligne[::-1] for ligne in A]

A = [[1, 2], [3, 4]]
assert rotation_90(A) == [[3, 1], [4, 2]]
assert symetrie_horizontale(A) == [[2, 1], [4, 3]]</code></pre>
<div class="box tip"><span class="box-title">A retenir</span>
<p>La rotation de 90 degres est la composee de la transposition et d'une symetrie :
<code>rotation_90(A) == symetrie_horizontale(transposee(A))</code>. Verifier cette identite est
un bon exercice.</p></div>

<h3>Grilles et voisinages</h3>
<p>De nombreux problemes (jeu de la vie, labyrinthes, plus court chemin) manipulent une grille et
les voisins d'une case. Le motif standard :</p>
<pre><code class="language-python">def voisins(A, i, j, diagonales=False):
    """Liste des coordonnees des voisins valides de la case (i, j)."""
    n, p = len(A), len(A[0])
    if diagonales:
        deplacements = [(-1,-1), (-1,0), (-1,1), (0,-1),
                        (0,1), (1,-1), (1,0), (1,1)]
    else:
        deplacements = [(-1,0), (1,0), (0,-1), (0,1)]
    res = []
    for di, dj in deplacements:
        i2, j2 = i + di, j + dj
        if 0 &lt;= i2 &lt; n and 0 &lt;= j2 &lt; p:       # test de bord INDISPENSABLE
            res.append((i2, j2))
    return res</code></pre>
<div class="box warn"><span class="box-title">Le piege des indices negatifs</span>
<p>Oublier le test <code>0 &lt;= i2</code> ne provoque pas d'<code>IndexError</code> :
<code>A[-1]</code> designe la <em>derniere</em> ligne. La grille se comporte alors comme un tore
et le resultat est silencieusement faux. C'est un bug tres difficile a reperer.</p></div>

<div class="keypoints">
<h3>L'essentiel du chapitre</h3>
<ul>
<li>Construire une matrice avec <code>[[0]*p for _ in range(n)]</code>, jamais avec
<code>[[0]*p]*n</code>.</li>
<li><code>A[i][j]</code> : \(i\) est la ligne, \(j\) la colonne, indices a partir de 0.</li>
<li>Copier une matrice : <code>[ligne[:] for ligne in A]</code>.</li>
<li>Le produit matriciel naif coute \(\Theta(n^3)\) ; l'exponentiation rapide, \(\Theta(n^3\log k)\).</li>
<li>Le pivot de Gauss coute \(\Theta(n^3)\) ; le pivot partiel est indispensable a la stabilite
numerique.</li>
<li>Toujours tester les bornes avant d'acceder a un voisin dans une grille.</li>
</ul>
</div>
'''

SECTIONS = [
    ("Representer une matrice par une liste de listes", S1),
    ("Operations matricielles et pivot de Gauss", S2),
    ("Produit interactif, images et grilles", S3),
]

EXO_INTRO = r'''
<p>On notera systematiquement la complexite des fonctions demandees en fonction des dimensions.
Aucune bibliotheque externe n'est autorisee : NumPy fait l'objet du chapitre 17.</p>
'''

E1 = r'''
<p>Soit <code>A = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]</code>. Donner :</p>
<pre><code class="language-python">a) len(A)                    b) len(A[0])
c) A[1][2]                   d) A[-1][-1]
e) [ligne[0] for ligne in A] f) [A[i][i] for i in range(3)]
g) [A[i][2-i] for i in range(3)]
h) sum(sum(ligne) for ligne in A)</code></pre>
<p>Puis expliquer ce que produit <code>A[:] </code> et pourquoi ce n'est pas une vraie copie.</p>
'''

C1 = r'''
<pre><code>a) 3        (nombre de lignes)
b) 3        (nombre de colonnes)
c) 6
d) 9
e) [1, 4, 7]      premiere colonne
f) [1, 5, 9]      diagonale principale
g) [3, 5, 7]      antidiagonale
h) 45             somme de tous les coefficients</code></pre>
<p><code>A[:]</code> cree une nouvelle liste externe, mais dont les elements sont les
<em>memes</em> objets-lignes. Modifier <code>B[0][0]</code> modifie donc <code>A[0][0]</code>.
Seule la copie ligne par ligne <code>[l[:] for l in A]</code> isole completement les deux
matrices.</p>
'''

E2 = r'''
<p>Ecrire et tester :</p>
<ol>
<li><code>est_carree(A)</code>, <code>est_symetrique(A)</code>.</li>
<li><code>trace(A)</code> pour une matrice carree.</li>
<li><code>est_triangulaire_sup(A)</code>.</li>
<li><code>est_matrice(A)</code> : verifie que toutes les lignes ont la meme longueur.</li>
<li>Complexites ?</li>
</ol>
'''

C2 = r'''
<pre><code class="language-python">def est_matrice(A):
    """Toutes les lignes ont-elles la meme longueur, non nulle ? Theta(n)."""
    return bool(A) and bool(A[0]) and all(len(l) == len(A[0]) for l in A)

def est_carree(A):
    """Theta(n)."""
    return est_matrice(A) and len(A) == len(A[0])

def est_symetrique(A):
    """A = A^T ? Theta(n^2), en ne parcourant que le triangle superieur."""
    if not est_carree(A):
        return False
    n = len(A)
    for i in range(n):
        for j in range(i + 1, n):
            if A[i][j] != A[j][i]:
                return False
    return True

def trace(A):
    """Somme des coefficients diagonaux. Theta(n)."""
    return sum(A[i][i] for i in range(len(A)))

def est_triangulaire_sup(A):
    """Tous les coefficients sous la diagonale sont-ils nuls ? Theta(n^2)."""
    n = len(A)
    for i in range(1, n):
        for j in range(i):
            if A[i][j] != 0:
                return False
    return True

assert est_symetrique([[1, 2], [2, 3]])
assert not est_symetrique([[1, 2], [0, 3]])
assert trace([[1, 2], [3, 4]]) == 5
assert est_triangulaire_sup([[1, 2], [0, 3]])
assert not est_matrice([[1, 2], [3]])</code></pre>
<p>Dans <code>est_symetrique</code>, la boucle interne demarre a <code>i+1</code> : tester
\(a_{i,j}\) et \(a_{j,i}\) puis \(a_{j,i}\) et \(a_{i,j}\) serait redondant. On divise ainsi le
travail par deux (la complexite reste \(\Theta(n^2)\), mais la constante compte).</p>
'''

E3 = r'''
<ol>
<li>Ecrire <code>transposee(A)</code> pour une matrice \(n \times p\) quelconque.</li>
<li>Ecrire <code>transpose_en_place(A)</code> pour une matrice <strong>carree</strong>, sans
allouer de nouvelle matrice.</li>
<li>Pourquoi la transposition en place est-elle impossible telle quelle pour une matrice
rectangulaire ?</li>
<li>Verifier que \((AB)^T = B^T A^T\) sur des exemples aleatoires.</li>
</ol>
'''

C3 = r'''
<pre><code class="language-python">def transposee(A):
    """A^T, nouvelle matrice p x n. Theta(np)."""
    n, p = len(A), len(A[0])
    return [[A[i][j] for i in range(n)] for j in range(p)]

def transpose_en_place(A):
    """Transpose une matrice CARREE en place. Theta(n^2), Theta(1) memoire."""
    n = len(A)
    for i in range(n):
        for j in range(i + 1, n):        # triangle superieur strict uniquement
            A[i][j], A[j][i] = A[j][i], A[i][j]

M = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
transpose_en_place(M)
assert M == [[1, 4, 7], [2, 5, 8], [3, 6, 9]]</code></pre>

<p><strong>3.</strong> Une matrice \(n\times p\) devient \(p\times n\) : le nombre de lignes
change, donc la structure meme de la liste de listes doit etre reconstruite. On ne peut pas se
contenter d'echanger des coefficients. (En memoire lineaire contigue, comme en NumPy, la
transposition en place existe mais requiert de suivre les cycles de la permutation
d'indices — c'est nettement plus complexe.)</p>
<p>Noter aussi que si la boucle interne partait de <code>0</code> au lieu de <code>i+1</code>,
chaque paire serait echangee deux fois et la matrice resterait inchangee.</p>

<pre><code class="language-python">import random
def produit(A, B):
    n, m, p = len(A), len(B), len(B[0])
    return [[sum(A[i][k]*B[k][j] for k in range(m)) for j in range(p)] for i in range(n)]

for _ in range(200):
    n, m, p = (random.randint(1, 4) for _ in range(3))
    A = [[random.randint(-5, 5) for _ in range(m)] for _ in range(n)]
    B = [[random.randint(-5, 5) for _ in range(p)] for _ in range(m)]
    assert transposee(produit(A, B)) == produit(transposee(B), transposee(A))
print("(AB)^T = B^T A^T verifie")</code></pre>
'''

E4 = r'''
<ol>
<li>Ecrire <code>produit(A, B)</code> avec verification des dimensions.</li>
<li>Verifier que le produit n'est pas commutatif sur un contre-exemple \(2\times2\).</li>
<li>Ecrire <code>puissance(A, k)</code> par exponentiation rapide.</li>
<li>Calculer \(F^{50}\) avec \(F = \begin{pmatrix}1&1\\1&0\end{pmatrix}\) et en deduire
\(F_{50}\). Comparer le nombre de produits matriciels a la methode naive.</li>
</ol>
'''

C4 = r'''
<pre><code class="language-python">def identite(n):
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]

def produit(A, B):
    """A x B, avec verification des dimensions. Theta(n m p)."""
    n, m = len(A), len(A[0])
    if len(B) != m:
        raise ValueError(f"dimensions incompatibles : {n}x{m} et {len(B)}x{len(B[0])}")
    p = len(B[0])
    C = [[0] * p for _ in range(n)]
    for i in range(n):
        for k in range(m):
            a = A[i][k]
            if a:                      # petite optimisation : on saute les zeros
                for j in range(p):
                    C[i][j] += a * B[k][j]
    return C

def puissance(A, k):
    """A^k par exponentiation rapide. O(log k) produits matriciels."""
    R, P = identite(len(A)), [l[:] for l in A]
    produits = 0
    while k &gt; 0:
        if k &amp; 1:
            R = produit(R, P); produits += 1
        k &gt;&gt;= 1
        if k:
            P = produit(P, P); produits += 1
    return R, produits

A = [[0, 1], [1, 0]]
B = [[1, 1], [0, 1]]
assert produit(A, B) != produit(B, A)      # non commutativite

F = [[1, 1], [1, 0]]
R, nb = puissance(F, 50)
print(R[0][1], nb)          # 12586269025  et une dizaine de produits</code></pre>
<p>La methode naive demanderait 49 produits matriciels ; l'exponentiation rapide en utilise
\(\le 2\lfloor\log_2 50\rfloor + 1 = 11\). Pour \(k = 10^{18}\), on passe de \(10^{18}\)
produits (impossible) a environ 120.</p>
<p>Verification : \(F_{50} = 12\,586\,269\,025\). L'ordre de la boucle
<code>i, k, j</code> dans <code>produit</code> plutot que <code>i, j, k</code> ameliore la
localite memoire : on parcourt <code>B[k]</code> et <code>C[i]</code> de facon contigue.</p>
'''

E5 = r'''
<p>Le <strong>jeu de la vie</strong> de Conway se joue sur une grille de cellules vivantes (1) ou
mortes (0). A chaque generation, simultanement :</p>
<ul>
<li>une cellule vivante ayant 2 ou 3 voisines vivantes survit, sinon elle meurt ;</li>
<li>une cellule morte ayant exactement 3 voisines vivantes nait.</li>
</ul>
<p>Le voisinage comporte les 8 cases adjacentes.</p>
<ol>
<li>Ecrire <code>compte_voisins(G, i, j)</code>.</li>
<li>Ecrire <code>generation(G)</code> renvoyant la grille suivante.</li>
<li>Pourquoi ne peut-on pas modifier <code>G</code> en place ?</li>
<li>Faire evoluer le « planeur » et verifier qu'il se translate.</li>
</ol>
'''

C5 = r'''
<pre><code class="language-python">def compte_voisins(G, i, j):
    """Nombre de voisines vivantes parmi les 8 cases adjacentes."""
    n, p = len(G), len(G[0])
    c = 0
    for di in (-1, 0, 1):
        for dj in (-1, 0, 1):
            if di == 0 and dj == 0:
                continue
            i2, j2 = i + di, j + dj
            if 0 &lt;= i2 &lt; n and 0 &lt;= j2 &lt; p:
                c += G[i2][j2]
    return c

def generation(G):
    """Grille de la generation suivante. Theta(np)."""
    n, p = len(G), len(G[0])
    H = [[0] * p for _ in range(n)]
    for i in range(n):
        for j in range(p):
            v = compte_voisins(G, i, j)
            if G[i][j] == 1:
                H[i][j] = 1 if v in (2, 3) else 0
            else:
                H[i][j] = 1 if v == 3 else 0
    return H

def affiche(G):
    for ligne in G:
        print("".join("#" if x else "." for x in ligne))
    print()

# le planeur
G = [[0]*8 for _ in range(8)]
G[0][1] = G[1][2] = G[2][0] = G[2][1] = G[2][2] = 1

for etape in range(5):
    affiche(G)
    G = generation(G)</code></pre>
<p>Apres 4 generations, le motif est identique mais decale d'une case en diagonale : c'est ce qui
lui vaut son nom.</p>

<p><strong>3.</strong> Les regles s'appliquent <strong>simultanement</strong> a toutes les
cellules : chaque cellule doit etre evaluee d'apres l'etat de la generation <em>precedente</em>.
Si l'on ecrivait dans <code>G</code> au fur et a mesure, les cellules traitees en fin de parcours
verraient un voisinage deja partiellement mis a jour, et le resultat serait faux. Il faut donc une
grille <code>H</code> distincte. C'est le motif du <em>double tampon</em>, universel en
simulation.</p>
<div class="box tip"><span class="box-title">Optimisation</span>
<p>Pour de grandes grilles peu peuplees, on ne stocke que les coordonnees des cellules vivantes
dans un <code>set</code> de tuples : le cout d'une generation devient proportionnel au nombre de
cellules vivantes et non a la surface de la grille.</p></div>
'''

E6 = r'''
<p>Elimination de Gauss.</p>
<ol>
<li>Ecrire <code>gauss(A, b)</code> avec pivot partiel.</li>
<li>Le tester sur un systeme \(3\times3\) puis sur un systeme singulier.</li>
<li>Construire un exemple ou l'absence de pivot partiel donne un resultat numeriquement
faux.</li>
<li>Adapter pour calculer le determinant. Quel est le lien avec les echanges de lignes ?</li>
</ol>
'''

C6 = r'''
<pre><code class="language-python">def gauss(A, b, pivot_partiel=True):
    """Resout A x = b. Renvoie None si A est (numeriquement) singuliere."""
    n = len(A)
    M = [A[i][:] + [b[i]] for i in range(n)]
    for k in range(n):
        if pivot_partiel:
            imax = max(range(k, n), key=lambda i: abs(M[i][k]))
            M[k], M[imax] = M[imax], M[k]
        if abs(M[k][k]) &lt; 1e-14:
            return None
        for i in range(k + 1, n):
            f = M[i][k] / M[k][k]
            for j in range(k, n + 1):
                M[i][j] -= f * M[k][j]
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        x[i] = (M[i][n] - sum(M[i][j]*x[j] for j in range(i+1, n))) / M[i][i]
    return x

def determinant(A):
    """Determinant par elimination de Gauss. Theta(n^3)."""
    n = len(A)
    M = [l[:] for l in A]
    det, signe = 1.0, 1
    for k in range(n):
        imax = max(range(k, n), key=lambda i: abs(M[i][k]))
        if abs(M[imax][k]) &lt; 1e-14:
            return 0.0
        if imax != k:
            M[k], M[imax] = M[imax], M[k]
            signe = -signe                 # chaque echange change le signe
        det *= M[k][k]
        for i in range(k + 1, n):
            f = M[i][k] / M[k][k]
            for j in range(k, n):
                M[i][j] -= f * M[k][j]
    return signe * det

A = [[2, 1, -1], [-3, -1, 2], [-2, 1, 2]]
x = gauss(A, [8, -11, -3])
assert all(abs(v - r) &lt; 1e-9 for v, r in zip(x, [2, 3, -1]))
assert gauss([[1, 1], [2, 2]], [1, 2]) is None            # singuliere
assert abs(determinant([[1, 2], [3, 4]]) + 2) &lt; 1e-12     # det = -2</code></pre>

<p><strong>3. Instabilite sans pivot.</strong> Considerons
\[\begin{pmatrix} 10^{-18} & 1 \\ 1 & 1\end{pmatrix}
  \begin{pmatrix}x\\y\end{pmatrix} = \begin{pmatrix}1\\2\end{pmatrix},\]
de solution exacte \(x \approx 1\), \(y \approx 1\).</p>
<pre><code class="language-python">A = [[1e-18, 1.0], [1.0, 1.0]]
b = [1.0, 2.0]
print(gauss(A, b, pivot_partiel=False))   # [0.0, 1.0]   FAUX
print(gauss(A, b, pivot_partiel=True))    # [1.0, 1.0]   correct</code></pre>
<p>Sans pivot, le facteur vaut \(f = 1/10^{-18} = 10^{18}\). La deuxieme equation devient
\(y(1 - 10^{18}) = 2 - 10^{18}\) : les termes \(1\) et \(2\) sont absorbes par les arrondis, on
obtient \(y = 1\) puis, par remontee, \(x = (1 - y)/10^{-18} = 0\). Toute l'information de la
premiere ligne a ete detruite.</p>

<p><strong>4.</strong> L'elimination ne modifie pas le determinant (on ajoute a une ligne un
multiple d'une autre), mais chaque <em>echange</em> de lignes le change de signe. A la fin, la
matrice est triangulaire superieure et son determinant est le produit des pivots. D'ou
\(\det A = (-1)^{\text{nb echanges}} \prod_k M_{k,k}\). Cette methode coute \(\Theta(n^3)\), a
comparer aux \(n!\) termes du developpement par la formule de Leibniz : pour \(n=20\),
\(8000\) operations contre \(2{,}4\cdot10^{18}\).</p>
'''

E7 = r'''
<p>Un <strong>carre magique</strong> d'ordre \(n\) est une matrice \(n\times n\) contenant chaque
entier de 1 a \(n^2\) une fois, dont toutes les lignes, colonnes et les deux diagonales ont la
meme somme.</p>
<ol>
<li>Montrer que cette somme commune vaut necessairement \(\frac{n(n^2+1)}{2}\).</li>
<li>Ecrire <code>est_magique(A)</code>.</li>
<li>Implementer la <strong>methode siamoise</strong> qui construit un carre magique pour tout
\(n\) impair : partir de la case du milieu de la premiere ligne, puis placer chaque entier
suivant en montant d'une case et en allant a droite (avec rebouclage), sauf si la case est
occupee auquel cas on descend d'une case.</li>
<li>Verifier pour \(n = 3, 5, 7, 9\).</li>
</ol>
'''

C7 = r'''
<p><strong>1.</strong> La somme de tous les coefficients vaut
\(1 + 2 + \cdots + n^2 = \frac{n^2(n^2+1)}{2}\). Comme les \(n\) lignes ont toutes la meme somme
\(S\) et partitionnent la matrice, \(nS = \frac{n^2(n^2+1)}{2}\), d'ou
\(S = \frac{n(n^2+1)}{2}\). Pour \(n=3\) : \(S = 15\).</p>

<pre><code class="language-python">def est_magique(A):
    """A est-elle un carre magique ?"""
    n = len(A)
    if any(len(l) != n for l in A):
        return False
    if sorted(x for l in A for x in l) != list(range(1, n*n + 1)):
        return False
    S = n * (n*n + 1) // 2
    if any(sum(l) != S for l in A):
        return False
    if any(sum(A[i][j] for i in range(n)) != S for j in range(n)):
        return False
    if sum(A[i][i] for i in range(n)) != S:
        return False
    return sum(A[i][n-1-i] for i in range(n)) == S

def siamoise(n):
    """Carre magique d'ordre n impair (methode siamoise / de La Loubere)."""
    assert n % 2 == 1, "n doit etre impair"
    A = [[0] * n for _ in range(n)]
    i, j = 0, n // 2                    # milieu de la premiere ligne
    for k in range(1, n*n + 1):
        A[i][j] = k
        i2, j2 = (i - 1) % n, (j + 1) % n     # monter a droite, avec rebouclage
        if A[i2][j2] == 0:
            i, j = i2, j2
        else:
            i = (i + 1) % n             # case occupee : descendre
    return A

for n in (3, 5, 7, 9, 11):
    A = siamoise(n)
    assert est_magique(A), f"echec pour n = {n}"
print("carres magiques valides")

for ligne in siamoise(3):
    print(" ".join(f"{x:3}" for x in ligne))</code></pre>
<pre><code>  8   1   6
  3   5   7
  4   9   2</code></pre>
<p>Les operations <code>% n</code> realisent le rebouclage : la grille se comporte comme un tore,
ce qui evite tout test de bord. C'est l'un des rares cas ou le comportement « circulaire » des
indices est voulu.</p>
<p><strong>Complexite</strong> : \(\Theta(n^2)\), soit un temps constant par case — optimal.</p>
'''

E8 = r'''
<p><em>Type concours.</em> Soit \(A\) la matrice d'adjacence d'un graphe oriente a \(n\) sommets :
\(a_{i,j} = 1\) s'il existe un arc de \(i\) vers \(j\), 0 sinon.</p>
<ol>
<li>Montrer que le coefficient \((i,j)\) de \(A^k\) est le nombre de chemins de longueur
exactement \(k\) de \(i\) vers \(j\). Le demontrer par recurrence.</li>
<li>En deduire un test d'existence d'un chemin de \(i\) a \(j\). Quelle complexite ?</li>
<li>L'algorithme de <strong>Roy-Warshall</strong> calcule la fermeture transitive en
\(\Theta(n^3)\) : l'implementer et justifier sa correction par un invariant.</li>
<li>Comparer les deux approches.</li>
</ol>
'''

C8 = r'''
<p><strong>1. Demonstration par recurrence sur \(k\).</strong></p>
<p><em>Initialisation</em> : pour \(k=1\), \((A^1)_{i,j} = a_{i,j}\) vaut 1 s'il existe un arc,
c'est-a-dire un chemin de longueur 1, et 0 sinon.</p>
<p><em>Heredite</em> : supposons que \((A^k)_{i,j}\) compte les chemins de longueur \(k\). Alors
\[ (A^{k+1})_{i,j} = \sum_{l=1}^{n} (A^k)_{i,l}\, a_{l,j}. \]
Tout chemin de longueur \(k+1\) de \(i\) a \(j\) se decompose de maniere <strong>unique</strong>
en un chemin de longueur \(k\) de \(i\) vers un sommet intermediaire \(l\), suivi de l'arc
\(l \to j\). Le terme \((A^k)_{i,l}\,a_{l,j}\) compte exactement les chemins passant par ce
\(l\) en avant-dernier sommet ; la somme sur \(l\) les compte tous, sans repetition. D'ou le
resultat.</p>

<p><strong>2.</strong> Un chemin (s'il existe) peut toujours etre choisi sans repetition de
sommet, donc de longueur \(\le n-1\). Il existe un chemin de \(i\) a \(j\) si et seulement si
\(\bigl(A + A^2 + \cdots + A^{n-1}\bigr)_{i,j} &gt; 0\). Le calcul coute \(n-2\) produits
matriciels, soit \(\Theta(n^4)\) ; par exponentiation rapide sur \((I+A)^{n-1}\) on descend a
\(\Theta(n^3\log n)\).</p>

<pre><code class="language-python">def roy_warshall(A):
    """Fermeture transitive de la matrice d'adjacence A. Theta(n^3)."""
    n = len(A)
    T = [[bool(A[i][j]) for j in range(n)] for i in range(n)]
    for k in range(n):                       # sommet intermediaire autorise
        for i in range(n):
            if T[i][k]:                      # petite optimisation
                for j in range(n):
                    if T[k][j]:
                        T[i][j] = True
    return [[1 if T[i][j] else 0 for j in range(n)] for i in range(n)]

# graphe 0 -&gt; 1 -&gt; 2 -&gt; 3
A = [[0,1,0,0], [0,0,1,0], [0,0,0,1], [0,0,0,0]]
F = roy_warshall(A)
assert F[0] == [0, 1, 1, 1]
assert F[3] == [0, 0, 0, 0]

# verification par les puissances de matrice
def produit_bool(X, Y):
    n = len(X)
    return [[1 if any(X[i][k] and Y[k][j] for k in range(n)) else 0
             for j in range(n)] for i in range(n)]
import random
for _ in range(100):
    n = random.randint(1, 6)
    A = [[random.randint(0, 1) for _ in range(n)] for _ in range(n)]
    P, acc = A, [l[:] for l in A]
    for _ in range(n - 1):
        P = produit_bool(P, A)
        acc = [[1 if acc[i][j] or P[i][j] else 0 for j in range(n)] for i in range(n)]
    assert roy_warshall(A) == acc
print("Roy-Warshall valide")</code></pre>

<p><strong>3. Invariant.</strong> Notons \(T^{(k)}\) l'etat de la matrice apres les \(k\)
premieres iterations de la boucle externe. L'invariant est :</p>
<blockquote>\(T^{(k)}_{i,j}\) est vrai si et seulement s'il existe un chemin de \(i\) a \(j\)
dont tous les <em>sommets intermediaires</em> appartiennent a \(\{0, \dots, k-1\}\).</blockquote>
<ul>
<li><em>Initialisation</em> : \(T^{(0)} = A\), et un chemin sans sommet intermediaire est
exactement un arc. Vrai.</li>
<li><em>Conservation</em> : un chemin de \(i\) a \(j\) d'intermediaires dans
\(\{0,\dots,k\}\) soit n'utilise pas \(k\) (il est deja compte dans \(T^{(k)}_{i,j}\)), soit
l'utilise, et se decompose alors en un chemin de \(i\) a \(k\) puis de \(k\) a \(j\), tous deux
d'intermediaires dans \(\{0,\dots,k-1\}\) : c'est le test
<code>T[i][k] and T[k][j]</code>. La mise a jour realise donc exactement
\(T^{(k+1)}_{i,j} = T^{(k)}_{i,j} \vee \bigl(T^{(k)}_{i,k} \wedge T^{(k)}_{k,j}\bigr)\).</li>
<li><em>Conclusion</em> : pour \(k = n\), tous les sommets sont autorises comme intermediaires :
\(T^{(n)}_{i,j}\) vaut vrai si et seulement s'il existe un chemin de \(i\) a \(j\).</li>
</ul>
<p><em>Subtilite</em> : la mise a jour se fait en place, mais c'est sans danger car la ligne
\(k\) et la colonne \(k\) ne changent pas pendant l'iteration \(k\) (on aurait
\(T_{k,j} \vee (T_{k,k}\wedge T_{k,j}) = T_{k,j}\)).</p>

<p><strong>4.</strong> Roy-Warshall est en \(\Theta(n^3)\) avec une constante minuscule (des
tests booleens), contre \(\Theta(n^3\log n)\) et de l'arithmetique entiere pour les puissances.
En revanche, les puissances de \(A\) donnent une information plus riche : le <em>nombre</em> de
chemins de chaque longueur, et non seulement leur existence.</p>
'''

EXOS = [
    {"titre": "Lire une matrice", "diff": 1, "enonce": E1, "corrige": C1},
    {"titre": "Predicats sur les matrices", "diff": 1, "enonce": E2, "corrige": C2},
    {"titre": "Transposition, en place et hors place", "diff": 2, "enonce": E3, "corrige": C3},
    {"titre": "Produit, puissance rapide et Fibonacci", "diff": 3, "enonce": E4, "corrige": C4},
    {"titre": "Le jeu de la vie", "diff": 3, "enonce": E5, "corrige": C5},
    {"titre": "Pivot de Gauss, stabilite et determinant", "diff": 4, "enonce": E6, "corrige": C6},
    {"titre": "Carres magiques", "diff": 3, "enonce": E7, "corrige": C7},
    {"titre": "Matrice d'adjacence et fermeture transitive", "diff": 4, "enonce": E8, "corrige": C8},
]
