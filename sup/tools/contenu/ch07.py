# -*- coding: utf-8 -*-
"""Chapitre 7 — Chaines de caracteres."""

S1 = r'''
<div class="box def"><span class="box-title">Definition</span>
<p>Une <strong>chaine de caracteres</strong> (<code>str</code>) est une sequence
<strong>ordonnee</strong> et <strong>immuable</strong> de caracteres Unicode. Immuable signifie
qu'aucune operation ne peut modifier une chaine existante : toute « modification » construit en
realite une <em>nouvelle</em> chaine.</p></div>

<pre><code class="language-python">s = "MPSI"
s[0]              # 'M'
s[0] = "X"        # TypeError: 'str' object does not support item assignment
s = "X" + s[1:]   # correct : on construit une nouvelle chaine, "XPSI"</code></pre>

<h3>Ecriture des litteraux</h3>
<pre><code class="language-python">'simple'                  "double"          # equivalents
"l'apostrophe"            'le "guillemet"'  # choisir le delimiteur qui evite l'echappement
"""chaine
sur plusieurs lignes"""
"tabulation\tretour\nligne"                 # sequences d'echappement
r"C:\nouveau\dossier"                       # chaine BRUTE : \n n'est pas interprete</code></pre>
<table>
<thead><tr><th>Sequence</th><th>Signification</th></tr></thead>
<tbody>
<tr><td><code>\n</code></td><td>retour a la ligne</td></tr>
<tr><td><code>\t</code></td><td>tabulation</td></tr>
<tr><td><code>\\</code></td><td>anti-slash litteral</td></tr>
<tr><td><code>\'</code>, <code>\"</code></td><td>apostrophe, guillemet</td></tr>
<tr><td><code>\u00e9</code></td><td>caractere Unicode par son code (ici &eacute;)</td></tr>
</tbody></table>

<h3>Unicode, <code>ord</code> et <code>chr</code></h3>
<p>Chaque caractere possede un <strong>point de code</strong> entier. Les fonctions
<code>ord</code> et <code>chr</code> font la conversion dans les deux sens.</p>
<pre><code class="language-python">ord("A")      # 65        ord("a")  # 97
ord("0")      # 48        ord("é")  # 233
chr(66)       # 'B'
chr(ord("a") + 3)         # 'd'</code></pre>
<div class="box prop"><span class="box-title">Proprietes utiles (table ASCII)</span>
<ul>
<li>les majuscules <code>A</code>..<code>Z</code> occupent les codes 65 a 90 ;</li>
<li>les minuscules <code>a</code>..<code>z</code> les codes 97 a 122 ;</li>
<li>l'ecart minuscule &minus; majuscule vaut donc <strong>32</strong> pour toute lettre ;</li>
<li>les chiffres <code>0</code>..<code>9</code> occupent 48 a 57, d'ou
<code>int(c) == ord(c) - 48</code>.</li>
</ul>
<pre><code class="language-python">def majuscule(c):
    """Version majuscule de c si c est une minuscule non accentuee."""
    if "a" &lt;= c &lt;= "z":
        return chr(ord(c) - 32)
    return c</code></pre></div>

<h3>Operations de base</h3>
<pre><code class="language-python">s = "informatique"
len(s)              # 12
s[3]                # 'o'
s[-1]               # 'e'
s[0:5]              # 'infor'
s[::-1]             # 'euqitamrofni'
"a" in s            # True
s.count("i")        # 3
s.index("m")        # 4       (ValueError si absent)
s.find("z")         # -1      (pas d'exception)
"info" + "rmatique" # concatenation
"ab" * 3            # 'ababab'</code></pre>

<h3>Les methodes indispensables</h3>
<table>
<thead><tr><th>Methode</th><th>Effet</th><th>Exemple</th></tr></thead>
<tbody>
<tr><td><code>lower()</code>, <code>upper()</code></td><td>casse</td>
    <td><code>"MPSI".lower()</code> &rarr; <code>'mpsi'</code></td></tr>
<tr><td><code>strip()</code></td><td>retire les blancs aux extremites</td>
    <td><code>"  a  ".strip()</code> &rarr; <code>'a'</code></td></tr>
<tr><td><code>split(sep)</code></td><td>decoupe en liste</td>
    <td><code>"a,b".split(",")</code> &rarr; <code>['a','b']</code></td></tr>
<tr><td><code>sep.join(t)</code></td><td>recolle une liste</td>
    <td><code>"-".join(["a","b"])</code> &rarr; <code>'a-b'</code></td></tr>
<tr><td><code>replace(a, b)</code></td><td>remplace toutes les occurrences</td>
    <td><code>"aaa".replace("a","b")</code> &rarr; <code>'bbb'</code></td></tr>
<tr><td><code>startswith</code>, <code>endswith</code></td><td>prefixe, suffixe</td>
    <td><code>"fichier.py".endswith(".py")</code></td></tr>
<tr><td><code>isdigit</code>, <code>isalpha</code>, <code>isupper</code></td>
    <td>tests de nature</td><td><code>"42".isdigit()</code> &rarr; <code>True</code></td></tr>
</tbody></table>

<div class="box warn"><span class="box-title">Toutes ces methodes RENVOIENT une chaine</span>
<pre><code class="language-python">s = "  MPSI  "
s.strip()          # renvoie 'MPSI' mais s est INCHANGEE
s = s.strip()      # il faut reaffecter</code></pre></div>

<div class="box tip"><span class="box-title">Le piege de la concatenation en boucle</span>
<pre><code class="language-python">s = ""
for c in t:
    s += c          # MAUVAIS : Theta(n^2) au total</code></pre>
<p>Chaque <code>+=</code> recopie toute la chaine (elle est immuable !). Sur \(n\) caracteres, le
cout total est \(1 + 2 + \cdots + n = \Theta(n^2)\). La bonne facon :</p>
<pre><code class="language-python">s = "".join(t)      # Theta(n)</code></pre>
<p>Sur \(10^5\) caracteres, la difference est de plusieurs secondes contre quelques
millisecondes.</p></div>
'''

S2 = r'''
<h3>Parcours d'une chaine</h3>
<pre><code class="language-python">s = "MPSI"

for c in s:                      # par caractere
    print(c)

for i in range(len(s)):          # par indice
    print(i, s[i])

for i, c in enumerate(s):        # les deux
    print(i, c)</code></pre>

<h3>Algorithmes classiques</h3>
<pre><code class="language-python">def compte_voyelles(s):
    """Nombre de voyelles (non accentuees) dans s."""
    c = 0
    for x in s.lower():
        if x in "aeiouy":
            c += 1
    return c

def est_palindrome(s):
    """s est-elle un palindrome, en ignorant casse et espaces ?"""
    t = [c.lower() for c in s if c.isalpha()]
    g, d = 0, len(t) - 1
    while g &lt; d:
        if t[g] != t[d]:
            return False
        g += 1
        d -= 1
    return True

def frequences(s):
    """Dictionnaire lettre -&gt; nombre d'occurrences."""
    f = {}
    for c in s.lower():
        if c.isalpha():
            f[c] = f.get(c, 0) + 1
    return f

def inverse_mots(phrase):
    """'le chat dort' -&gt; 'dort chat le'."""
    return " ".join(phrase.split()[::-1])

assert compte_voyelles("Informatique") == 6
assert est_palindrome("Esope reste ici et se repose")
assert inverse_mots("le chat dort") == "dort chat le"</code></pre>

<h3>Recherche d'un motif</h3>
<div class="box def"><span class="box-title">Probleme</span>
<p>Etant donne un <em>texte</em> \(T\) de longueur \(n\) et un <em>motif</em> \(M\) de longueur
\(m\), determiner les positions \(i\) telles que \(T[i..i+m-1] = M\).</p></div>
<pre><code class="language-python">def recherche_naive(texte, motif):
    """Liste des positions d'apparition de motif dans texte. O(n*m)."""
    n, m = len(texte), len(motif)
    positions = []
    for i in range(n - m + 1):
        j = 0
        while j &lt; m and texte[i+j] == motif[j]:
            j += 1
        if j == m:
            positions.append(i)
    return positions

assert recherche_naive("abababa", "aba") == [0, 2, 4]</code></pre>
<p>Dans le pire des cas (texte <code>"aaaa...a"</code>, motif <code>"aaa...ab"</code>), chaque
position echoue au dernier caractere : \(\Theta((n-m+1)m)\) comparaisons. Les algorithmes de
Knuth-Morris-Pratt ou de Boyer-Moore ramenent ce cout a \(\Theta(n+m)\) en exploitant
l'information des comparaisons deja faites.</p>

<h3>Chiffrement par decalage (chiffre de Cesar)</h3>
<div class="box def"><span class="box-title">Principe</span>
<p>Chaque lettre est remplacee par celle situee \(k\) rangs plus loin dans l'alphabet, modulo 26.
Si \(x\) est le rang de la lettre (\(0\) pour <code>a</code>), la lettre chiffree a pour rang
\((x+k) \bmod 26\). Le dechiffrement se fait avec \(-k\).</p></div>
<pre><code class="language-python">def cesar(s, k):
    """Chiffre s par decalage de k. Les caracteres non alphabetiques sont conserves."""
    res = []
    for c in s:
        if "a" &lt;= c &lt;= "z":
            res.append(chr((ord(c) - ord("a") + k) % 26 + ord("a")))
        elif "A" &lt;= c &lt;= "Z":
            res.append(chr((ord(c) - ord("A") + k) % 26 + ord("A")))
        else:
            res.append(c)
    return "".join(res)

assert cesar("abc xyz", 3) == "def abc"
assert cesar(cesar("Bonjour MPSI !", 7), -7) == "Bonjour MPSI !"</code></pre>
<p>Le <code>% 26</code> gere a la fois le retour au debut de l'alphabet et les decalages
negatifs, grace au signe du modulo Python.</p>

<div class="box example"><span class="box-title">Cryptanalyse par force brute</span>
<p>Il n'y a que 26 cles possibles : le chiffre de Cesar se casse instantanement.</p>
<pre><code class="language-python">def casse_cesar(chiffre):
    """Affiche les 26 dechiffrements possibles."""
    for k in range(26):
        print(f"{k:2} : {cesar(chiffre, -k)}")</code></pre>
<p>Une methode plus fine utilise l'<strong>analyse frequentielle</strong> : en francais, le
<code>e</code> represente environ 15 % des lettres. Le decalage cherche est celui qui envoie la
lettre la plus frequente du chiffre sur <code>e</code>.</p>
<pre><code class="language-python">def casse_par_frequence(chiffre):
    """Retrouve la cle en supposant que la lettre la plus frequente code un 'e'."""
    f = frequences(chiffre)
    if not f:
        return 0
    plus_frequente = max(f, key=f.get)
    return (ord(plus_frequente) - ord("e")) % 26</code></pre></div>
'''

S3 = r'''
<div class="viz" id="viz-cesar">
<div class="viz-title">Chiffre de Cesar : chiffrement pas a pas</div>
<div class="viz-controls" style="border-top:none;padding-top:0;margin-top:0">
  <input type="text" id="cz-txt" value="mpsi" size="20">
  <label style="font-size:0.9rem">decalage k =
    <span id="cz-kv" style="font-family:var(--font-mono)">3</span>
    <input type="range" id="cz-k" min="0" max="25" value="3" style="width:170px"></label>
  <button class="primary" id="cz-init">Initialiser</button>
  <button id="cz-step">Lettre suivante</button>
  <button id="cz-all">Tout chiffrer</button>
</div>
<div class="viz-stage" id="cz-stage" style="flex-direction:column;gap:14px;align-items:center"></div>
<div class="viz-status" id="cz-msg">Saisir un texte, choisir un decalage, puis « Initialiser ».</div>
</div>

<script>
(function () {
  var src = "", k = 3, i = 0, out = "";
  var stage = document.getElementById("cz-stage");
  var msg = document.getElementById("cz-msg");
  var rk = document.getElementById("cz-k");
  rk.oninput = function () { document.getElementById("cz-kv").textContent = rk.value; };

  function ligne(txt, actif, classe) {
    var h = '<div style="display:flex;gap:4px;flex-wrap:wrap;justify-content:center">';
    for (var j = 0; j < txt.length; j++) {
      var c = "cell";
      if (j === actif) c += " active";
      else if (classe && j < actif) c += " " + classe;
      h += '<div class="' + c + '">' + (txt[j] === " " ? "&nbsp;" : txt[j]) + "</div>";
    }
    return h + "</div>";
  }

  function render(actif) {
    stage.innerHTML =
      '<div style="font-size:0.8rem;color:var(--color-muted);letter-spacing:.08em">CLAIR</div>' +
      ligne(src, actif, "excluded") +
      '<div style="font-size:0.8rem;color:var(--color-muted);letter-spacing:.08em">CHIFFRE</div>' +
      ligne(out + "\u00b7".repeat(Math.max(0, src.length - out.length)), -1, "found");
  }

  function init() {
    src = document.getElementById("cz-txt").value.toLowerCase();
    k = parseInt(rk.value, 10);
    i = 0; out = "";
    render(0);
    msg.textContent = "Pret. Chaque lettre va etre decalee de " + k + " rangs modulo 26.";
  }

  function step() {
    if (!src) { msg.textContent = "Initialiser d'abord."; return; }
    if (i >= src.length) {
      msg.textContent = "Termine. Texte chiffre : \"" + out +
                        "\". Pour dechiffrer, appliquer le decalage " + (26 - k) % 26 + ".";
      render(-1);
      return;
    }
    var c = src[i];
    if (c >= "a" && c <= "z") {
      var x = c.charCodeAt(0) - 97;
      var y = (x + k) % 26;
      out += String.fromCharCode(97 + y);
      msg.textContent = "'" + c + "' a pour rang " + x + " ; (" + x + " + " + k +
                        ") mod 26 = " + y + " donne '" + String.fromCharCode(97 + y) + "'.";
    } else {
      out += c;
      msg.textContent = "'" + (c === " " ? "espace" : c) +
                        "' n'est pas une lettre : conserve tel quel.";
    }
    i++;
    render(i);
  }

  document.getElementById("cz-init").onclick = init;
  document.getElementById("cz-step").onclick = step;
  document.getElementById("cz-all").onclick = function () {
    if (!src) init();
    var g = 0;
    while (i < src.length && g++ < 500) step();
    step();
  };
})();
</script>

<h3>Formatage et affichage</h3>
<pre><code class="language-python">nom, note = "Amine", 15.5
f"{nom} : {note}/20"              # 'Amine : 15.5/20'
f"{nom:&lt;10}|"                     # aligne a gauche sur 10 colonnes
f"{nom:&gt;10}|"                     # a droite
f"{nom:^10}|"                     # centre
f"{note:.1f}"                     # une decimale
f"{0.856:.1%}"                    # '85.6%'</code></pre>
<pre><code class="language-python"># tableau aligne
eleves = [("Amine", 15.5), ("Sara", 18.0), ("Youssef", 12.25)]
print(f"{'Nom':&lt;12}{'Note':&gt;8}")
print("-" * 20)
for nom, n in eleves:
    print(f"{nom:&lt;12}{n:&gt;8.2f}")</code></pre>

<h3>Conversions chaine / nombre</h3>
<pre><code class="language-python">int("42")           # 42
int("1010", 2)      # 10     : lecture en base 2
int("ff", 16)       # 255
float("3.14")       # 3.14
str(42)             # '42'
f"{255:b}"          # '11111111'
f"{255:x}"          # 'ff'</code></pre>
<pre><code class="language-python">def vers_entier(s):
    """Convertit une chaine de chiffres en entier, sans utiliser int()."""
    n = 0
    for c in s:
        if not ("0" &lt;= c &lt;= "9"):
            raise ValueError(f"caractere invalide : {c!r}")
        n = n * 10 + (ord(c) - ord("0"))     # schema de Horner en base 10
    return n

assert vers_entier("2024") == 2024</code></pre>

<div class="keypoints">
<h3>L'essentiel du chapitre</h3>
<ul>
<li>Une chaine est <strong>immuable</strong> : toute modification cree une nouvelle chaine.</li>
<li>Ne jamais concatener en boucle : utiliser <code>"".join(liste)</code> pour rester en
\(\Theta(n)\).</li>
<li><code>ord</code> / <code>chr</code> font le lien avec les entiers ; l'ecart
minuscule/majuscule vaut 32.</li>
<li><code>split</code> et <code>join</code> sont reciproques l'une de l'autre.</li>
<li>La recherche naive d'un motif coute \(O(nm)\) ; KMP la ramene a \(\Theta(n+m)\).</li>
<li>Le chiffre de Cesar repose sur \((x+k) \bmod 26\) et se casse par analyse frequentielle.</li>
</ul>
</div>
'''

SECTIONS = [
    ("Chaines : structure, Unicode et methodes", S1),
    ("Algorithmes sur les chaines et chiffrement", S2),
    ("Cesar interactif, formatage et conversions", S3),
]

EXO_INTRO = r'''
<p>Sauf mention contraire, on n'utilisera pas les methodes qui resolvent directement l'exercice
(par exemple <code>s[::-1]</code> pour renverser).</p>
'''

E1 = r'''
<p>Soit <code>s = "Informatique MPSI"</code>. Donner la valeur de :</p>
<pre><code class="language-python">a) len(s)              b) s[3]            c) s[-4:]
d) s.upper()           e) s.lower().count("i")
f) s.split()           g) s.replace("i", "!")
h) "-".join(s.split()) i) s.find("MPSI")  j) s.index("z")
k) s[:0]               l) s * 0</code></pre>
'''

C1 = r'''
<pre><code>a) 17
b) 'o'
c) 'MPSI'
d) 'INFORMATIQUE MPSI'
e) 3          ('informatique mpsi' contient trois 'i')
f) ['Informatique', 'MPSI']
g) 'Informat!que MPSI'      (le I majuscule n'est pas touche)
h) 'Informatique-MPSI'
i) 13
j) ValueError : substring not found      (find aurait renvoye -1)
k) ''
l) ''</code></pre>
<p>Retenir la difference entre <code>find</code> (renvoie \(-1\)) et <code>index</code> (leve une
exception) : on choisit selon que l'absence est un cas normal ou une anomalie.</p>
'''

E2 = r'''
<p>Ecrire sans utiliser les methodes ou tranches qui font le travail :</p>
<ol>
<li><code>renverse(s)</code>.</li>
<li><code>compte(s, c)</code> : nombre d'occurrences du caractere <code>c</code>.</li>
<li><code>majuscules(s)</code> : convertit les minuscules non accentuees en majuscules.</li>
<li><code>sans_espaces(s)</code>.</li>
<li>Pour chacune, donner la complexite.</li>
</ol>
'''

C2 = r'''
<pre><code class="language-python">def renverse(s):
    """Chaine renversee. Theta(n) grace a join (une concatenation en boucle serait Theta(n^2))."""
    lettres = []
    for i in range(len(s) - 1, -1, -1):
        lettres.append(s[i])
    return "".join(lettres)

def compte(s, c):
    """Nombre d'occurrences de c dans s. Theta(n)."""
    n = 0
    for x in s:
        if x == c:
            n += 1
    return n

def majuscules(s):
    """Minuscules non accentuees converties en majuscules. Theta(n)."""
    res = []
    for c in s:
        if "a" &lt;= c &lt;= "z":
            res.append(chr(ord(c) - 32))
        else:
            res.append(c)
    return "".join(res)

def sans_espaces(s):
    """Supprime tous les caracteres blancs. Theta(n)."""
    return "".join(c for c in s if not c.isspace())

assert renverse("MPSI") == "ISPM"
assert compte("banane", "a") == 2
assert majuscules("MPSI 2024 !") == "MPSI 2024 !"
assert majuscules("mpsi") == "MPSI"
assert sans_espaces(" a b\tc\n") == "abc"</code></pre>
<p>Toutes ces fonctions sont en \(\Theta(n)\) <strong>a condition</strong> d'accumuler dans une
liste puis de joindre. Avec <code>s += c</code>, elles seraient toutes en \(\Theta(n^2)\).</p>
'''

E3 = r'''
<ol>
<li>Ecrire <code>est_anagramme(m1, m2)</code> en \(\Theta(n\log n)\) puis en \(\Theta(n)\).</li>
<li>Ecrire <code>groupe_anagrammes(mots)</code> qui regroupe une liste de mots par classes
d'anagrammes.</li>
<li>Tester sur <code>["chien","niche","chine","porte","poter"]</code>.</li>
</ol>
'''

C3 = r'''
<pre><code class="language-python">def est_anagramme_tri(m1, m2):
    """Theta(n log n) : on compare les lettres triees."""
    return sorted(m1.lower()) == sorted(m2.lower())

def est_anagramme(m1, m2):
    """Theta(n) : on compare les tables de frequences."""
    if len(m1) != len(m2):
        return False
    f = {}
    for c in m1.lower():
        f[c] = f.get(c, 0) + 1
    for c in m2.lower():
        if c not in f:
            return False
        f[c] -= 1
        if f[c] == 0:
            del f[c]
    return len(f) == 0

def groupe_anagrammes(mots):
    """Regroupe les mots par classe d'anagrammes."""
    classes = {}
    for m in mots:
        cle = "".join(sorted(m.lower()))      # signature canonique
        classes.setdefault(cle, []).append(m)
    return list(classes.values())

assert est_anagramme("chien", "niche")
assert not est_anagramme("chien", "chiens")
print(groupe_anagrammes(["chien", "niche", "chine", "porte", "poter"]))
# [['chien', 'niche', 'chine'], ['porte', 'poter']]</code></pre>
<div class="box tip"><span class="box-title">Idee a retenir : la signature canonique</span>
<p>Pour regrouper des objets « equivalents », on leur associe une <strong>forme canonique</strong>
(ici les lettres triees) que l'on utilise comme cle de dictionnaire. Deux objets sont equivalents
si et seulement si leurs formes canoniques coincident. Le regroupement coute alors
\(\Theta(N)\) au lieu de \(\Theta(N^2)\) comparaisons deux a deux.</p></div>
'''

E4 = r'''
<p>Chiffrement de Cesar.</p>
<ol>
<li>Ecrire <code>cesar(s, k)</code> conservant la casse et les caracteres non alphabetiques.</li>
<li>Verifier que <code>cesar(cesar(s, k), -k) == s</code>.</li>
<li>Ecrire <code>casse_cesar(chiffre)</code> retrouvant la cle par analyse de frequence.</li>
<li>Le chiffre de <strong>Vigenere</strong> utilise une cle-mot : la \(i\)-ieme lettre du texte
est decalee de la \(i\)-ieme lettre de la cle (repetee). L'implementer.</li>
<li>Pourquoi Vigenere resiste-t-il a l'analyse frequentielle simple ?</li>
</ol>
'''

C4 = r'''
<pre><code class="language-python">def cesar(s, k):
    """Chiffrement par decalage de k, casse et ponctuation preservees."""
    res = []
    for c in s:
        if "a" &lt;= c &lt;= "z":
            res.append(chr((ord(c) - 97 + k) % 26 + 97))
        elif "A" &lt;= c &lt;= "Z":
            res.append(chr((ord(c) - 65 + k) % 26 + 65))
        else:
            res.append(c)
    return "".join(res)

def casse_cesar(chiffre):
    """Cle probable, en supposant que la lettre la plus frequente code un 'e'."""
    f = {}
    for c in chiffre.lower():
        if "a" &lt;= c &lt;= "z":
            f[c] = f.get(c, 0) + 1
    if not f:
        return 0
    plus_freq = max(f, key=f.get)
    return (ord(plus_freq) - ord("e")) % 26

def vigenere(s, cle, sens=1):
    """Chiffre (sens=1) ou dechiffre (sens=-1) s par la cle. cle : lettres minuscules."""
    cle = [ord(c) - 97 for c in cle.lower() if "a" &lt;= c &lt;= "z"]
    if not cle:
        return s
    res, j = [], 0
    for c in s:
        if "a" &lt;= c.lower() &lt;= "z":
            base = 97 if c.islower() else 65
            d = sens * cle[j % len(cle)]
            res.append(chr((ord(c) - base + d) % 26 + base))
            j += 1                    # la cle n'avance que sur les lettres
        else:
            res.append(c)
    return "".join(res)

texte = "Bonjour, MPSI !"
assert cesar(cesar(texte, 7), -7) == texte
assert vigenere(vigenere(texte, "cle"), "cle", -1) == texte

message = cesar("le message secret est bien cache dans ce texte assez long", 11)
print(casse_cesar(message))       # 11</code></pre>

<p><strong>5.</strong> Dans Cesar, une meme lettre claire donne <em>toujours</em> la meme lettre
chiffree : la distribution des frequences est simplement <em>permutee</em>, et le pic du
<code>e</code> reste visible. Dans Vigenere, la lettre <code>e</code> est chiffree
differemment selon sa position (modulo la longueur \(L\) de la cle) : les frequences sont
<strong>lissees</strong> et le pic disparait.</p>
<p>La cryptanalyse de Vigenere se fait en deux temps : d'abord retrouver \(L\) (test de
Kasiski, ou indice de coincidence), puis appliquer une analyse frequentielle sur chacune des
\(L\) sous-chaines de positions congrues modulo \(L\), qui sont chacune chiffrees par un simple
Cesar. Le chiffrement n'est <em>inconditionnellement</em> sur que si la cle est aleatoire, aussi
longue que le message et utilisee une seule fois : c'est le masque jetable de Vernam.</p>
'''

E5 = r'''
<p>Analyse d'un texte.</p>
<ol>
<li>Ecrire <code>mots(texte)</code> qui renvoie la liste des mots en minuscules, sans
ponctuation.</li>
<li>Ecrire <code>frequences_mots(texte)</code> puis afficher les 5 mots les plus frequents.</li>
<li>Ecrire <code>longueur_moyenne(texte)</code>.</li>
<li>Ecrire <code>mots_plus_longs(texte, k)</code> : les \(k\) mots les plus longs, sans
doublon.</li>
</ol>
'''

C5 = r'''
<pre><code class="language-python">PONCTUATION = ".,;:!?'\"()[]{}-—…«»\n\t"

def mots(texte):
    """Liste des mots en minuscules, ponctuation retiree."""
    propre = "".join(" " if c in PONCTUATION else c for c in texte.lower())
    return propre.split()

def frequences_mots(texte):
    f = {}
    for m in mots(texte):
        f[m] = f.get(m, 0) + 1
    return f

def top(texte, k=5):
    """k mots les plus frequents, ordre decroissant puis alphabetique."""
    f = frequences_mots(texte)
    return sorted(f.items(), key=lambda c: (-c[1], c[0]))[:k]

def longueur_moyenne(texte):
    m = mots(texte)
    return sum(len(x) for x in m) / len(m) if m else 0.0

def mots_plus_longs(texte, k=3):
    """k mots distincts les plus longs."""
    distincts = set(mots(texte))
    return sorted(distincts, key=lambda m: (-len(m), m))[:k]

t = """Le petit chat dort. Le chat mange, puis le petit chien dort aussi !
Le chien et le chat dorment beaucoup."""
print(top(t))                    # [('le', 5), ('chat', 3), ...]
print(f"{longueur_moyenne(t):.2f}")
print(mots_plus_longs(t))        # ['beaucoup', 'dorment', 'aussi']</code></pre>
<p>La construction de <code>propre</code> remplace la ponctuation par des espaces plutot que de
la supprimer : ainsi <code>"chat,chien"</code> donne bien deux mots.</p>
'''

E6 = r'''
<p>Verification d'expressions parenthesees.</p>
<ol>
<li>Ecrire <code>parentheses_correctes(s)</code> ne traitant que <code>(</code> et
<code>)</code>, en utilisant un simple compteur.</li>
<li>Pourquoi un compteur ne suffit-il plus avec plusieurs types de delimiteurs
<code>()[]{}</code> ? Reecrire la fonction avec une pile.</li>
<li>Enoncer et prouver l'invariant de la boucle.</li>
<li>Faire renvoyer a la fonction la position de la premiere erreur.</li>
</ol>
'''

C6 = r'''
<pre><code class="language-python">def parentheses_correctes(s):
    """Version a un seul type de delimiteur : un compteur suffit."""
    c = 0
    for x in s:
        if x == "(":
            c += 1
        elif x == ")":
            c -= 1
            if c &lt; 0:            # une fermeture sans ouverture
                return False
    return c == 0

def delimiteurs_corrects(s):
    """Version generale, avec pile."""
    ouvrants = {")": "(", "]": "[", "}": "{"}
    pile = []
    for x in s:
        if x in "([{":
            pile.append(x)
        elif x in ouvrants:
            if not pile or pile.pop() != ouvrants[x]:
                return False
    return not pile

def premiere_erreur(s):
    """Position de la premiere erreur, ou -1 si l'expression est correcte."""
    ouvrants = {")": "(", "]": "[", "}": "{"}
    pile = []
    for i, x in enumerate(s):
        if x in "([{":
            pile.append((x, i))
        elif x in ouvrants:
            if not pile or pile[-1][0] != ouvrants[x]:
                return i                     # fermeture orpheline ou mal appariee
            pile.pop()
    return pile[0][1] if pile else -1        # ouverture jamais fermee

assert parentheses_correctes("(()())") and not parentheses_correctes("())(")
assert delimiteurs_corrects("{[()]}")
assert not delimiteurs_corrects("([)]")      # correct pour un compteur, faux ici
assert premiere_erreur("([)]") == 2
assert premiere_erreur("(()") == 0
assert premiere_erreur("(())") == -1</code></pre>

<p><strong>2.</strong> Un compteur ne retient que <em>combien</em> de delimiteurs sont ouverts,
pas <em>lesquels</em> ni dans quel ordre. La chaine <code>"([)]"</code> a autant d'ouvrants que
de fermants de chaque type, mais l'imbrication est incorrecte. Il faut memoriser l'ordre : c'est
exactement le role d'une <strong>pile</strong> (dernier ouvert, premier ferme).</p>

<p><strong>3. Invariant.</strong> Apres avoir lu le prefixe \(s[0..i-1]\), la pile contient,
de bas en haut, la suite des delimiteurs ouverts et non encore fermes, dans l'ordre de leur
ouverture.</p>
<ul>
<li><em>Initialisation</em> : prefixe vide, pile vide. Vrai.</li>
<li><em>Conservation</em> : si \(s_i\) est un ouvrant, il devient le dernier ouvert non ferme, et
on l'empile au sommet : correct. Si \(s_i\) est un fermant, le seul delimiteur qu'il peut
legalement fermer est le dernier ouvert, c'est-a-dire le sommet ; on verifie la correspondance et
on depile : l'invariant est retabli. Si la pile est vide ou le sommet ne correspond pas,
l'expression est irremediablement incorrecte et l'on s'arrete.</li>
<li><em>Conclusion</em> : a la fin, l'invariant dit que la pile contient les delimiteurs ouverts
non fermes. L'expression est correcte si et seulement si cette pile est vide.</li>
</ul>
<p><strong>Complexite</strong> : chaque caractere est traite une fois, avec un nombre constant
d'operations de pile : \(\Theta(n)\) temps, \(\Theta(n)\) espace dans le pire cas
(<code>"((((..."</code>).</p>
'''

E7 = r'''
<p>Recherche de motif.</p>
<ol>
<li>Implementer <code>recherche_naive(texte, motif)</code> et compter les comparaisons.</li>
<li>Construire un cas ou le nombre de comparaisons est proche de \(nm\).</li>
<li>Implementer la recherche par <strong>hachage roulant</strong> (Rabin-Karp) : on compare les
empreintes plutot que les chaines, en mettant a jour l'empreinte en \(\Theta(1)\).</li>
<li>Quelle est la complexite en moyenne ? Dans le pire cas ? Pourquoi ?</li>
</ol>
'''

C7 = r'''
<pre><code class="language-python">def recherche_naive(texte, motif):
    """Positions d'apparition, avec comptage des comparaisons."""
    n, m = len(texte), len(motif)
    positions, comparaisons = [], 0
    for i in range(n - m + 1):
        j = 0
        while j &lt; m and texte[i+j] == motif[j]:
            comparaisons += 1
            j += 1
        if j &lt; m:
            comparaisons += 1
        if j == m:
            positions.append(i)
    return positions, comparaisons

print(recherche_naive("a"*20 + "b", "a"*5 + "b")[1])   # ~ 100 comparaisons</code></pre>

<p><strong>2.</strong> Le pire cas est <code>texte = "aaaa...a"</code> (longueur \(n\)) et
<code>motif = "aaa...ab"</code> (longueur \(m\)) : chaque position teste \(m-1\) caracteres
identiques avant d'echouer sur le dernier, soit \(\Theta((n-m)m)\) comparaisons.</p>

<pre><code class="language-python">def rabin_karp(texte, motif, base=257, module=(1 &lt;&lt; 61) - 1):
    """Recherche par hachage roulant. Theta(n + m) en moyenne."""
    n, m = len(texte), len(motif)
    if m == 0 or m &gt; n:
        return []
    # base^(m-1) mod module, pour retirer le caractere sortant
    puissance = pow(base, m - 1, module)

    h_motif = 0
    h_fenetre = 0
    for j in range(m):
        h_motif = (h_motif * base + ord(motif[j])) % module
        h_fenetre = (h_fenetre * base + ord(texte[j])) % module

    positions = []
    for i in range(n - m + 1):
        if h_fenetre == h_motif and texte[i:i+m] == motif:   # verification
            positions.append(i)
        if i &lt; n - m:
            # on retire texte[i], on decale, on ajoute texte[i+m] : Theta(1)
            h_fenetre = ((h_fenetre - ord(texte[i]) * puissance) * base
                         + ord(texte[i+m])) % module
    return positions

import random, string
for _ in range(200):
    t = "".join(random.choice("ab") for _ in range(random.randint(0, 40)))
    m = "".join(random.choice("ab") for _ in range(random.randint(1, 5)))
    assert rabin_karp(t, m) == recherche_naive(t, m)[0]
print("Rabin-Karp valide")</code></pre>

<p><strong>4.</strong> Le calcul des empreintes initiales coute \(\Theta(m)\), et chaque
decalage \(\Theta(1)\) : la boucle est en \(\Theta(n)\). La verification explicite
<code>texte[i:i+m] == motif</code> ne se declenche qu'en cas d'egalite des empreintes, donc pour
les vraies occurrences et pour les rares <em>faux positifs</em>. Avec un module premier de
l'ordre de \(2^{61}\), la probabilite de collision par position est de l'ordre de
\(m/2^{61}\), negligeable : le cout moyen est \(\Theta(n+m)\).</p>
<p>Dans le pire cas (adversaire choisissant le texte pour provoquer des collisions, ou module
trop petit), toutes les positions declenchent une verification en \(\Theta(m)\) : on retombe a
\(\Theta(nm)\). C'est pourquoi Rabin-Karp est un algorithme <em>probabiliste</em>, alors que
Knuth-Morris-Pratt garantit \(\Theta(n+m)\) de facon deterministe.</p>
'''

E8 = r'''
<p><em>Type concours.</em> On appelle <strong>sous-suite</strong> d'une chaine toute chaine
obtenue en supprimant des caracteres sans changer l'ordre des restants
(<code>"ace"</code> est une sous-suite de <code>"abcde"</code>).</p>
<ol>
<li>Ecrire <code>est_sous_suite(u, s)</code> en \(\Theta(|s|)\). Prouver sa correction.</li>
<li>On note \(L(i,j)\) la longueur de la plus longue sous-suite commune (PLSC) a \(u[0..i-1]\)
et \(v[0..j-1]\). Etablir la relation de recurrence verifiee par \(L\).</li>
<li>Programmer le calcul de \(L(|u|,|v|)\) par une table. Complexite en temps et memoire ?</li>
<li>Reconstruire une PLSC effective.</li>
</ol>
'''

C8 = r'''
<pre><code class="language-python">def est_sous_suite(u, s):
    """u est-elle une sous-suite de s ? Theta(|s|), algorithme glouton."""
    i = 0
    for c in s:
        if i &lt; len(u) and c == u[i]:
            i += 1
    return i == len(u)

assert est_sous_suite("ace", "abcde")
assert not est_sous_suite("aec", "abcde")</code></pre>
<p><strong>Correction.</strong> Invariant : « <code>i</code> est le plus grand entier tel que
\(u[0..i-1]\) soit une sous-suite du prefixe de \(s\) deja lu ». L'initialisation est immediate.
Pour la conservation, il faut voir que consommer <code>u[i]</code> des sa <em>premiere</em>
occurrence possible ne fait jamais perdre de solution : si un plongement de \(u\) dans \(s\)
utilise une occurrence ulterieure de <code>u[i]</code>, on peut la remplacer par la premiere sans
gener les caracteres suivants, qui sont tous plus a droite. C'est un argument d'<em>echange</em>,
typique des algorithmes gloutons.</p>

<p><strong>2.</strong> En comparant les derniers caracteres :</p>
<p>\[ L(i,j) = \begin{cases}
0 & \text{si } i = 0 \text{ ou } j = 0,\\
L(i-1,j-1) + 1 & \text{si } u_{i-1} = v_{j-1},\\
\max\bigl(L(i-1,j),\, L(i,j-1)\bigr) & \text{sinon.}
\end{cases} \]</p>
<p>Justification : si les derniers caracteres coincident, on peut toujours supposer qu'ils sont
apparies dans une PLSC optimale (argument d'echange). Sinon, l'un des deux au moins n'est pas
utilise, d'ou le maximum sur les deux sous-problemes.</p>

<pre><code class="language-python">def plsc_longueur(u, v):
    """Longueur de la plus longue sous-suite commune. Theta(nm) temps et memoire."""
    n, m = len(u), len(v)
    L = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if u[i-1] == v[j-1]:
                L[i][j] = L[i-1][j-1] + 1
            else:
                L[i][j] = max(L[i-1][j], L[i][j-1])
    return L[n][m], L

def plsc(u, v):
    """Une plus longue sous-suite commune (reconstruction par remontee)."""
    _, L = plsc_longueur(u, v)
    i, j, res = len(u), len(v), []
    while i &gt; 0 and j &gt; 0:
        if u[i-1] == v[j-1]:
            res.append(u[i-1]); i -= 1; j -= 1
        elif L[i-1][j] &gt;= L[i][j-1]:
            i -= 1
        else:
            j -= 1
    return "".join(reversed(res))

assert plsc_longueur("ABCBDAB", "BDCABA")[0] == 4
print(plsc("ABCBDAB", "BDCABA"))       # 'BCBA' (ou 'BDAB', plusieurs solutions)
assert est_sous_suite(plsc("ABCBDAB", "BDCABA"), "ABCBDAB")</code></pre>

<p><strong>3.</strong> Deux boucles imbriquees remplissant une table \((n+1)\times(m+1)\) en
\(\Theta(1)\) par case : \(\Theta(nm)\) en temps et en memoire. Si seule la longueur est
demandee, deux lignes suffisent, d'ou \(\Theta(\min(n,m))\) memoire.</p>
<p><strong>4.</strong> La remontee part de la case \((n,m)\) et suit le chemin des decisions :
elle coute \(\Theta(n+m)\), chaque etape diminuant \(i+j\) d'au moins 1.</p>
<div class="box tip"><span class="box-title">Applications</span>
<p>La PLSC est au coeur de la commande <code>diff</code> et des systemes de gestion de versions
(git), ainsi que de l'alignement de sequences en bio-informatique (algorithme de
Needleman-Wunsch, qui n'est qu'une PLSC ponderee).</p></div>
'''

EXOS = [
    {"titre": "Manipulations de base", "diff": 1, "enonce": E1, "corrige": C1},
    {"titre": "Reecrire les methodes de chaine", "diff": 1, "enonce": E2, "corrige": C2},
    {"titre": "Anagrammes et signature canonique", "diff": 2, "enonce": E3, "corrige": C3},
    {"titre": "Cesar, Vigenere et cryptanalyse", "diff": 3, "enonce": E4, "corrige": C4},
    {"titre": "Analyse statistique d'un texte", "diff": 2, "enonce": E5, "corrige": C5},
    {"titre": "Expressions bien parenthesees", "diff": 3, "enonce": E6, "corrige": C6},
    {"titre": "Recherche de motif : naive et Rabin-Karp", "diff": 4, "enonce": E7, "corrige": C7},
    {"titre": "Plus longue sous-suite commune", "diff": 4, "enonce": E8, "corrige": C8},
]
