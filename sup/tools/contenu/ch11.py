# -*- coding: utf-8 -*-
"""Chapitre 11 — Les fichiers."""

S1 = r'''
<p>Jusqu'ici les donnees disparaissaient a la fin du programme. Les fichiers assurent la
<strong>persistance</strong> : ils permettent de conserver des resultats, de traiter des jeux de
donnees trop volumineux pour etre saisis a la main, et d'echanger de l'information entre
programmes.</p>

<div class="box def"><span class="box-title">Definition</span>
<p>Un <strong>fichier</strong> est une suite d'octets stockee sur un support persistant, designee
par un <em>chemin</em>. On distingue :</p>
<ul>
<li>les fichiers <strong>texte</strong> : la suite d'octets est interpretee comme des caracteres
selon un <em>encodage</em> (UTF-8, Latin-1...) et decoupee en lignes ;</li>
<li>les fichiers <strong>binaires</strong> : les octets sont manipules tels quels (images, sons,
donnees compressees).</li>
</ul>
<p>Au programme, on ne traite que les fichiers texte.</p></div>

<h3>Ouvrir et fermer</h3>
<pre><code class="language-python">f = open("donnees.txt", "r", encoding="utf-8")
contenu = f.read()
f.close()                       # obligatoire, et facile a oublier</code></pre>
<div class="box method"><span class="box-title">La forme a utiliser : <code>with</code></span>
<pre><code class="language-python">with open("donnees.txt", "r", encoding="utf-8") as f:
    contenu = f.read()
# ici le fichier est FERME, meme si une exception a ete levee</code></pre>
<p>Le bloc <code>with</code> garantit la fermeture. C'est la forme attendue systematiquement :
un fichier non ferme peut perdre des donnees non ecrites (le tampon n'est pas vide) et epuise les
descripteurs du systeme.</p></div>

<h3>Les modes d'ouverture</h3>
<table>
<thead><tr><th>Mode</th><th>Nom</th><th>Si le fichier existe</th><th>S'il n'existe pas</th></tr></thead>
<tbody>
<tr><td><code>"r"</code></td><td>lecture</td><td>ouvert au debut</td>
    <td><code>FileNotFoundError</code></td></tr>
<tr><td><code>"w"</code></td><td>ecriture</td><td><strong>vide integralement</strong></td>
    <td>cree</td></tr>
<tr><td><code>"a"</code></td><td>ajout</td><td>ouvert a la fin</td><td>cree</td></tr>
<tr><td><code>"x"</code></td><td>creation exclusive</td><td><code>FileExistsError</code></td>
    <td>cree</td></tr>
<tr><td><code>"r+"</code></td><td>lecture-ecriture</td><td>ouvert au debut</td>
    <td><code>FileNotFoundError</code></td></tr>
</tbody></table>
<div class="box warn"><span class="box-title">Le mode <code>"w"</code> detruit</span>
<p>Ouvrir un fichier existant en mode <code>"w"</code> efface immediatement tout son contenu,
<em>avant</em> meme la premiere ecriture. Pour ajouter a la suite, il faut le mode
<code>"a"</code>. Cette erreur est irrattrapable.</p></div>

<div class="box tip"><span class="box-title">Toujours preciser l'encodage</span>
<p>Sans <code>encoding="utf-8"</code>, Python utilise l'encodage par defaut du systeme, qui varie
(UTF-8 sous Linux et macOS, souvent CP1252 sous Windows). Le meme programme lit alors des
caracteres accentues differents selon la machine, ou leve
<code>UnicodeDecodeError</code>.</p></div>

<h3>Lire</h3>
<pre><code class="language-python">with open("f.txt", encoding="utf-8") as f:
    tout = f.read()             # UNE chaine contenant tout le fichier

with open("f.txt", encoding="utf-8") as f:
    lignes = f.readlines()      # liste des lignes, AVEC le "\n" final

with open("f.txt", encoding="utf-8") as f:
    premiere = f.readline()     # une seule ligne

with open("f.txt", encoding="utf-8") as f:
    for ligne in f:             # LA BONNE FACON : ligne par ligne, paresseuse
        traite(ligne.rstrip("\n"))</code></pre>
<div class="box prop"><span class="box-title">Pourquoi parcourir ligne par ligne</span>
<p><code>read()</code> et <code>readlines()</code> chargent <strong>tout</strong> le fichier en
memoire : \(\Theta(N)\) octets. Le parcours <code>for ligne in f</code> ne garde qu'une ligne a
la fois : \(\Theta(L)\) ou \(L\) est la longueur de la plus longue ligne. Sur un fichier de
plusieurs gigaoctets, seule la seconde methode fonctionne.</p></div>

<div class="box warn"><span class="box-title">Le <code>\n</code> parasite</span>
<pre><code class="language-python">for ligne in f:
    print(len(ligne))           # compte le "\n" final !
    n = int(ligne)              # fonctionne ici, int ignore les blancs
    mots = ligne.split()        # split() sans argument ignore aussi le "\n"
    ligne = ligne.rstrip("\n")  # la facon explicite et sure</code></pre>
<p>Utiliser <code>rstrip("\n")</code> plutot que <code>strip()</code> si les espaces de debut de
ligne sont significatifs (fichiers indentes).</p></div>

<h3>Ecrire</h3>
<pre><code class="language-python">with open("sortie.txt", "w", encoding="utf-8") as f:
    f.write("premiere ligne\n")        # le \n n'est PAS ajoute automatiquement
    f.write(f"resultat : {42}\n")
    f.writelines(["a\n", "b\n"])       # n'ajoute aucun \n non plus
    print("via print", file=f)         # print ajoute le \n : souvent plus pratique</code></pre>
<pre><code class="language-python">def sauvegarde(nom, lignes):
    """Ecrit une liste de chaines, une par ligne."""
    with open(nom, "w", encoding="utf-8") as f:
        for l in lignes:
            f.write(str(l) + "\n")

def ajoute_journal(nom, message):
    """Ajoute une ligne a la fin d'un journal, sans ecraser."""
    with open(nom, "a", encoding="utf-8") as f:
        f.write(message + "\n")</code></pre>
'''

S2 = r'''
<h3>Le format CSV</h3>
<div class="box def"><span class="box-title">Definition</span>
<p>Un fichier <strong>CSV</strong> (<em>comma-separated values</em>) represente un tableau : une
ligne par enregistrement, des champs separes par un delimiteur (virgule, point-virgule ou
tabulation). La premiere ligne contient souvent les noms des colonnes.</p></div>
<pre><code>nom,classe,note
Amine,MPSI,15
Sara,PCSI,18
Youssef,MPSI,12</code></pre>

<pre><code class="language-python">def lit_csv(nom, sep=","):
    """Lit un CSV a en-tete et renvoie une liste de dictionnaires."""
    with open(nom, encoding="utf-8") as f:
        entetes = f.readline().rstrip("\n").split(sep)
        lignes = []
        for ligne in f:
            ligne = ligne.rstrip("\n")
            if not ligne:                    # on ignore les lignes vides
                continue
            valeurs = ligne.split(sep)
            lignes.append(dict(zip(entetes, valeurs)))
    return lignes

def ecrit_csv(nom, lignes, colonnes, sep=","):
    """Ecrit une liste de dictionnaires au format CSV."""
    with open(nom, "w", encoding="utf-8") as f:
        f.write(sep.join(colonnes) + "\n")
        for l in lignes:
            f.write(sep.join(str(l.get(c, "")) for c in colonnes) + "\n")</code></pre>

<div class="box warn"><span class="box-title">Les limites du <code>split</code> naif</span>
<p>Un champ peut contenir le separateur s'il est entre guillemets :
<code>"Dupont, Jean",MPSI,15</code>. Le <code>split</code> le decouperait a tort. Le module
standard <code>csv</code> gere correctement ces cas, ainsi que les guillemets echappes et les
sauts de ligne dans un champ.</p>
<pre><code class="language-python">import csv

with open("notes.csv", encoding="utf-8", newline="") as f:
    for ligne in csv.DictReader(f):
        print(ligne["nom"], ligne["note"])

with open("sortie.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["nom", "classe", "note"])
    w.writeheader()
    w.writerows(donnees)</code></pre>
<p>Le <code>newline=""</code> est necessaire pour eviter les lignes vides parasites sous
Windows.</p></div>

<h3>Chaine de traitement type</h3>
<pre><code class="language-python">def analyse_notes(fichier):
    """Lit un CSV de notes et renvoie des statistiques par classe."""
    # 1. LECTURE : convertir les types des la lecture
    donnees = []
    with open(fichier, encoding="utf-8") as f:
        entetes = f.readline().rstrip("\n").split(",")
        for numero, ligne in enumerate(f, start=2):
            champs = ligne.rstrip("\n").split(",")
            if len(champs) != len(entetes):
                print(f"ligne {numero} ignoree : {len(champs)} champs au lieu de {len(entetes)}")
                continue
            enreg = dict(zip(entetes, champs))
            try:
                enreg["note"] = float(enreg["note"])
            except ValueError:
                print(f"ligne {numero} ignoree : note illisible {enreg['note']!r}")
                continue
            donnees.append(enreg)

    # 2. TRAITEMENT : regroupement puis agregation
    par_classe = {}
    for e in donnees:
        par_classe.setdefault(e["classe"], []).append(e["note"])

    # 3. RESULTAT
    return {c: {"effectif": len(v),
                "moyenne": sum(v) / len(v),
                "min": min(v), "max": max(v)}
            for c, v in par_classe.items()}</code></pre>
<div class="box method"><span class="box-title">Methode — traiter un fichier de donnees</span>
<ol>
<li><strong>Lire</strong> ligne par ligne, en <em>convertissant les types immediatement</em> :
tout ce qui vient d'un fichier est une chaine.</li>
<li><strong>Valider</strong> : nombre de champs, valeurs convertibles. Signaler et ignorer les
lignes fautives plutot que planter — un jeu de donnees reel contient toujours des anomalies.</li>
<li><strong>Traiter</strong> en memoire avec les structures adaptees (dictionnaires pour les
regroupements).</li>
<li><strong>Ecrire</strong> le resultat, ou l'afficher.</li>
</ol></div>

<h3>Gestion des erreurs</h3>
<pre><code class="language-python">def lit_ou_defaut(nom, defaut=""):
    """Contenu du fichier, ou une valeur par defaut en cas de probleme."""
    try:
        with open(nom, encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print(f"fichier introuvable : {nom}")
    except PermissionError:
        print(f"acces refuse : {nom}")
    except UnicodeDecodeError:
        print(f"encodage incorrect : {nom} n'est pas de l'UTF-8")
    return defaut</code></pre>
<table>
<thead><tr><th>Exception</th><th>Cause</th></tr></thead>
<tbody>
<tr><td><code>FileNotFoundError</code></td><td>chemin inexistant, faute de frappe</td></tr>
<tr><td><code>PermissionError</code></td><td>droits insuffisants, fichier ouvert ailleurs</td></tr>
<tr><td><code>IsADirectoryError</code></td><td>le chemin designe un dossier</td></tr>
<tr><td><code>UnicodeDecodeError</code></td><td>mauvais encodage suppose</td></tr>
<tr><td><code>ValueError</code></td><td>conversion impossible (<code>int("abc")</code>)</td></tr>
</tbody></table>

<h3>Chemins</h3>
<pre><code class="language-python">import os

os.path.exists("donnees.txt")          # le fichier existe-t-il ?
os.path.getsize("donnees.txt")         # taille en octets
os.listdir(".")                        # contenu du dossier courant
os.path.join("dossier", "f.txt")       # separateur adapte au systeme</code></pre>
<p>Un chemin <strong>relatif</strong> part du dossier courant ; un chemin <strong>absolu</strong>
part de la racine. Toujours preferer <code>os.path.join</code> a une concatenation manuelle, car
le separateur differe selon les systemes.</p>
'''

S3 = r'''
<div class="viz" id="viz-fic">
<div class="viz-title">Simulateur : effet des modes d'ouverture</div>
<p style="margin-top:0;font-size:.95em">Un fichier fictif <code>notes.txt</code> contient trois
lignes. Observer l'effet de chaque mode d'ouverture avant d'ecrire.</p>
<div class="viz-controls" style="border-top:none;padding-top:0;margin-top:0">
  <button id="fi-r">ouvrir "r" puis lire</button>
  <button id="fi-w">ouvrir "w" puis ecrire</button>
  <button id="fi-a">ouvrir "a" puis ecrire</button>
  <button id="fi-x">ouvrir "x"</button>
  <button id="fi-reset">Restaurer</button>
</div>
<div class="viz-stage" id="fi-stage" style="flex-direction:column;align-items:stretch;min-height:120px"></div>
<div class="viz-status" id="fi-msg">Choisir un mode d'ouverture.</div>
</div>

<script>
(function () {
  var initial = ["Amine,15", "Sara,18", "Youssef,12"];
  var contenu = initial.slice(), curseur = 0;
  var stage = document.getElementById("fi-stage");
  var msg = document.getElementById("fi-msg");

  function render(surligne) {
    var h = '<div style="font-family:var(--font-mono);font-size:.86rem;border:1px solid ' +
            'var(--color-rule);border-radius:8px;overflow:hidden">' +
            '<div style="background:var(--primary-soft);padding:6px 12px;font-size:.75rem;' +
            'letter-spacing:.06em;color:var(--primary-dark)">notes.txt</div>';
    if (!contenu.length) {
      h += '<div style="padding:14px;color:var(--color-muted)">(fichier vide)</div>';
    }
    contenu.forEach(function (l, i) {
      var fond = (surligne === "tout" || surligne === i) ? "background:var(--tip-bg);" : "";
      h += '<div style="padding:5px 12px;border-top:1px solid var(--color-rule);' + fond + '">' +
           (i === curseur ? '<span style="color:var(--primary)">&#9654;</span> ' : "&nbsp;&nbsp; ") +
           l + "</div>";
    });
    stage.innerHTML = h + "</div>";
  }

  document.getElementById("fi-r").onclick = function () {
    curseur = 0; render("tout");
    msg.textContent = 'Mode "r" : le curseur est place au debut, le contenu est intact. ' +
                      "Toute ecriture serait refusee (io.UnsupportedOperation).";
  };
  document.getElementById("fi-w").onclick = function () {
    contenu = ["nouvelle ligne"]; curseur = 0; render(0);
    msg.textContent = 'Mode "w" : le fichier a ete VIDE des l\'ouverture, avant meme ' +
                      "d'ecrire. Les trois lignes precedentes sont perdues definitivement.";
  };
  document.getElementById("fi-a").onclick = function () {
    contenu.push("ligne ajoutee"); curseur = contenu.length - 1;
    render(contenu.length - 1);
    msg.textContent = 'Mode "a" : le curseur est place a la FIN. Le contenu existant est ' +
                      "conserve, la nouvelle ligne s'ajoute apres.";
  };
  document.getElementById("fi-x").onclick = function () {
    render();
    msg.textContent = 'Mode "x" : le fichier existe deja, donc FileExistsError. ' +
                      "Ce mode sert a garantir qu'on n'ecrase jamais un fichier existant.";
  };
  document.getElementById("fi-reset").onclick = function () {
    contenu = initial.slice(); curseur = 0; render();
    msg.textContent = "Fichier restaure.";
  };
  render();
})();
</script>

<h3>Etude de cas complete — un carnet de notes</h3>
<pre><code class="language-python">import os

FICHIER = "carnet.csv"
COLONNES = ["nom", "matiere", "note"]

def charge(fichier=FICHIER):
    """Charge le carnet, ou renvoie une liste vide s'il n'existe pas encore."""
    if not os.path.exists(fichier):
        return []
    donnees = []
    with open(fichier, encoding="utf-8") as f:
        entetes = f.readline().rstrip("\n").split(",")
        for ligne in f:
            ligne = ligne.rstrip("\n")
            if not ligne:
                continue
            e = dict(zip(entetes, ligne.split(",")))
            try:
                e["note"] = float(e["note"])
            except (KeyError, ValueError):
                continue
            donnees.append(e)
    return donnees

def enregistre(donnees, fichier=FICHIER):
    """Ecrit tout le carnet (ecrasement volontaire)."""
    with open(fichier, "w", encoding="utf-8") as f:
        f.write(",".join(COLONNES) + "\n")
        for e in donnees:
            f.write(",".join(str(e[c]) for c in COLONNES) + "\n")

def ajoute(nom, matiere, note, fichier=FICHIER):
    """Ajoute une note SANS relire tout le fichier : mode append."""
    nouveau = not os.path.exists(fichier)
    with open(fichier, "a", encoding="utf-8") as f:
        if nouveau:
            f.write(",".join(COLONNES) + "\n")
        f.write(f"{nom},{matiere},{note}\n")

def moyennes(donnees):
    """Moyenne par eleve."""
    par_eleve = {}
    for e in donnees:
        par_eleve.setdefault(e["nom"], []).append(e["note"])
    return {n: sum(v) / len(v) for n, v in par_eleve.items()}

# utilisation
for n, m, x in [("Amine", "info", 15), ("Amine", "maths", 13), ("Sara", "info", 18)]:
    ajoute(n, m, x)
d = charge()
print(moyennes(d))          # {'Amine': 14.0, 'Sara': 18.0}
os.remove(FICHIER)          # nettoyage</code></pre>
<p>Noter le choix des modes : <code>"a"</code> pour ajouter une ligne (peu couteux), <code>"w"</code>
pour reecrire l'ensemble apres une modification. Reecrire tout le fichier a chaque ajout serait
en \(\Theta(n)\) par ajout, soit \(\Theta(n^2)\) au total.</p>

<div class="keypoints">
<h3>L'essentiel du chapitre</h3>
<ul>
<li>Toujours utiliser <code>with open(...) as f:</code> et preciser
<code>encoding="utf-8"</code>.</li>
<li>Le mode <code>"w"</code> vide le fichier des l'ouverture ; <code>"a"</code> ajoute a la
fin.</li>
<li>Parcourir avec <code>for ligne in f:</code> : memoire constante, quel que soit le volume.</li>
<li>Tout ce qui vient d'un fichier est une <strong>chaine</strong> : convertir explicitement.</li>
<li>Retirer le <code>"\n"</code> avec <code>rstrip("\n")</code>.</li>
<li>Anticiper <code>FileNotFoundError</code> et les lignes malformees.</li>
<li>Pour du CSV reel, utiliser le module <code>csv</code> plutot qu'un <code>split</code>.</li>
</ul>
</div>
'''

SECTIONS = [
    ("Ouvrir, lire, ecrire un fichier texte", S1),
    ("Fichiers CSV, traitement de donnees et erreurs", S2),
    ("Simulateur des modes et etude de cas", S3),
]

EXO_INTRO = r'''
<p>Les exercices creent leurs propres fichiers de test : ils sont directement executables. Penser
a supprimer les fichiers temporaires avec <code>os.remove</code>.</p>
'''

E1 = r'''
<p>Repondre en justifiant.</p>
<ol>
<li>Quelle est la difference entre les modes <code>"w"</code> et <code>"a"</code> ?</li>
<li>Que vaut <code>len(ligne)</code> pour une ligne <code>"abc"</code> suivie d'un retour a la
ligne ?</li>
<li>Pourquoi <code>f.write(42)</code> echoue-t-il ?</li>
<li>Quelle est la difference entre <code>f.read()</code> et <code>for ligne in f</code> pour un
fichier de 10 Go ?</li>
<li>Que se passe-t-il si l'on oublie <code>f.close()</code> sans <code>with</code> ?</li>
</ol>
'''

C1 = r'''
<ol>
<li><code>"w"</code> <strong>vide</strong> le fichier des l'ouverture ; <code>"a"</code> place le
curseur a la fin et conserve le contenu. Les deux creent le fichier s'il n'existe pas.</li>
<li>4 : trois caracteres plus le <code>"\n"</code>. C'est la cause d'innombrables comparaisons
qui echouent (<code>ligne == "abc"</code> est faux).</li>
<li><code>write</code> exige une chaine :
<code>TypeError: write() argument must be str</code>. Il faut ecrire
<code>f.write(str(42))</code> ou <code>print(42, file=f)</code>.</li>
<li><code>read()</code> tente de charger 10 Go en memoire : <code>MemoryError</code> sur la
plupart des machines. Le parcours ligne par ligne n'utilise que la memoire d'une ligne.</li>
<li>Le fichier reste ouvert jusqu'a ce que le ramasse-miettes le ferme, a un moment
imprevisible. En ecriture, les donnees encore dans le tampon peuvent etre <strong>perdues</strong>
si le programme s'interrompt. Sur un grand nombre de fichiers, on epuise les descripteurs
(<code>OSError: too many open files</code>).</li>
</ol>
'''

E2 = r'''
<ol>
<li>Ecrire <code>compte_lignes(nom)</code>, <code>compte_mots(nom)</code>,
<code>compte_caracteres(nom)</code> (equivalent de la commande <code>wc</code>).</li>
<li>Ecrire <code>lignes_contenant(nom, motif)</code> renvoyant les couples
<code>(numero, ligne)</code> (equivalent de <code>grep</code>).</li>
<li>Ecrire <code>tete(nom, k)</code> et <code>queue(nom, k)</code>.</li>
<li>Pour <code>queue</code>, comment eviter de charger tout le fichier ?</li>
</ol>
'''

C2 = r'''
<pre><code class="language-python">from collections import deque

def compte_lignes(nom):
    """Nombre de lignes. Theta(N) temps, Theta(1) memoire."""
    n = 0
    with open(nom, encoding="utf-8") as f:
        for _ in f:
            n += 1
    return n

def compte_mots(nom):
    n = 0
    with open(nom, encoding="utf-8") as f:
        for ligne in f:
            n += len(ligne.split())
    return n

def compte_caracteres(nom):
    n = 0
    with open(nom, encoding="utf-8") as f:
        for ligne in f:
            n += len(ligne)
    return n

def lignes_contenant(nom, motif):
    """Couples (numero de ligne, ligne) contenant le motif."""
    res = []
    with open(nom, encoding="utf-8") as f:
        for numero, ligne in enumerate(f, start=1):
            if motif in ligne:
                res.append((numero, ligne.rstrip("\n")))
    return res

def tete(nom, k=10):
    """k premieres lignes, sans lire le reste du fichier."""
    res = []
    with open(nom, encoding="utf-8") as f:
        for ligne in f:
            res.append(ligne.rstrip("\n"))
            if len(res) == k:
                break                     # on s'arrete des que possible
    return res

def queue(nom, k=10):
    """k dernieres lignes, en memoire Theta(k)."""
    with open(nom, encoding="utf-8") as f:
        return [l.rstrip("\n") for l in deque(f, maxlen=k)]

# test
with open("_t.txt", "w", encoding="utf-8") as f:
    for i in range(1, 101):
        f.write(f"ligne {i} du fichier\n")

assert compte_lignes("_t.txt") == 100
assert compte_mots("_t.txt") == 400
assert tete("_t.txt", 2) == ["ligne 1 du fichier", "ligne 2 du fichier"]
assert queue("_t.txt", 2) == ["ligne 99 du fichier", "ligne 100 du fichier"]
# "ligne 5" apparait dans "ligne 5" et dans "ligne 50" a "ligne 59" : 1 + 10 = 11
assert len(lignes_contenant("_t.txt", "ligne 5")) == 11
assert len(lignes_contenant("_t.txt", "ligne 5 ")) == 1     # avec l'espace : une seule
import os; os.remove("_t.txt")</code></pre>

<p><strong>4.</strong> <code>deque(f, maxlen=k)</code> est l'astuce : la deque ne conserve
jamais plus de \(k\) elements, les plus anciens sortant automatiquement. On parcourt donc le
fichier une seule fois, en memoire \(\Theta(k)\) au lieu de \(\Theta(N)\).</p>
<p>Une vraie commande <code>tail</code> fait mieux encore : elle se positionne pres de la fin du
fichier avec <code>f.seek(-taille, 2)</code> et ne lit que les derniers octets, en
\(\Theta(k)\) <em>temps</em> et non \(\Theta(N)\).</p>
'''

E3 = r'''
<p>On dispose d'un fichier <code>meteo.csv</code> :</p>
<pre><code>date,ville,temperature,pluie
2024-01-01,Rabat,14.2,0
2024-01-01,Fes,9.8,3.5
2024-01-02,Rabat,15.1,0
2024-01-02,Fes,11.2,1.2</code></pre>
<ol>
<li>Le creer par programme.</li>
<li>Ecrire <code>charge(nom)</code> convertissant les types.</li>
<li>Calculer la temperature moyenne par ville, et le cumul de pluie.</li>
<li>Ecrire le resultat dans <code>resume.csv</code>.</li>
<li>Ajouter une gestion des lignes malformees.</li>
</ol>
'''

C3 = r'''
<pre><code class="language-python">import os

CONTENU = """date,ville,temperature,pluie
2024-01-01,Rabat,14.2,0
2024-01-01,Fes,9.8,3.5
2024-01-02,Rabat,15.1,0
2024-01-02,Fes,11.2,1.2
2024-01-03,Rabat,abc,0
2024-01-03,Fes,10.5
"""

with open("meteo.csv", "w", encoding="utf-8") as f:
    f.write(CONTENU)

def charge(nom):
    """Liste de dictionnaires typees, lignes malformees ignorees et signalees."""
    donnees, rejets = [], []
    with open(nom, encoding="utf-8") as f:
        entetes = f.readline().rstrip("\n").split(",")
        for numero, ligne in enumerate(f, start=2):
            ligne = ligne.rstrip("\n")
            if not ligne:
                continue
            champs = ligne.split(",")
            if len(champs) != len(entetes):
                rejets.append((numero, "nombre de champs incorrect"))
                continue
            e = dict(zip(entetes, champs))
            try:
                e["temperature"] = float(e["temperature"])
                e["pluie"] = float(e["pluie"])
            except ValueError as err:
                rejets.append((numero, f"conversion impossible : {err}"))
                continue
            donnees.append(e)
    return donnees, rejets

def resume(donnees):
    """Temperature moyenne et cumul de pluie par ville."""
    par_ville = {}
    for e in donnees:
        v = par_ville.setdefault(e["ville"], {"temps": [], "pluie": 0.0})
        v["temps"].append(e["temperature"])
        v["pluie"] += e["pluie"]
    return {ville: {"temperature_moyenne": sum(v["temps"]) / len(v["temps"]),
                    "pluie_totale": v["pluie"],
                    "releves": len(v["temps"])}
            for ville, v in par_ville.items()}

def ecrit_resume(nom, r):
    with open(nom, "w", encoding="utf-8") as f:
        f.write("ville,temperature_moyenne,pluie_totale,releves\n")
        for ville, v in sorted(r.items()):
            f.write(f"{ville},{v['temperature_moyenne']:.2f},"
                    f"{v['pluie_totale']:.1f},{v['releves']}\n")

donnees, rejets = charge("meteo.csv")
for numero, raison in rejets:
    print(f"ligne {numero} rejetee : {raison}")
r = resume(donnees)
ecrit_resume("resume.csv", r)
print(open("resume.csv", encoding="utf-8").read())

os.remove("meteo.csv"); os.remove("resume.csv")</code></pre>
<pre><code>ligne 6 rejetee : conversion impossible : could not convert string to float: 'abc'
ligne 7 rejetee : nombre de champs incorrect
ville,temperature_moyenne,pluie_totale,releves
Fes,10.50,4.7,2
Rabat,14.65,0.0,2</code></pre>
<p>La separation entre <code>charge</code> (lecture et validation), <code>resume</code> (calcul
pur) et <code>ecrit_resume</code> (sortie) permet de tester chaque partie independamment : la
fonction <code>resume</code> n'a pas besoin de fichier pour etre testee.</p>
'''

E4 = r'''
<ol>
<li>Ecrire <code>fusionne(f1, f2, sortie)</code> concatenant deux fichiers texte.</li>
<li>Ecrire <code>filtre(entree, sortie, predicat)</code> ne conservant que les lignes verifiant
un predicat.</li>
<li>Ecrire <code>numerote(entree, sortie)</code> prefixant chaque ligne de son numero.</li>
<li>Ecrire <code>dedoublonne(entree, sortie)</code> supprimant les lignes en double, en
conservant l'ordre de premiere apparition.</li>
</ol>
'''

C4 = r'''
<pre><code class="language-python">import os

def fusionne(f1, f2, sortie):
    """Concatene deux fichiers. Memoire Theta(1)."""
    with open(sortie, "w", encoding="utf-8") as s:
        for nom in (f1, f2):
            with open(nom, encoding="utf-8") as f:
                for ligne in f:
                    s.write(ligne)
                if not ligne.endswith("\n"):     # eviter de coller deux lignes
                    s.write("\n")

def filtre(entree, sortie, predicat):
    """Conserve les lignes verifiant predicat(ligne_sans_saut)."""
    n = 0
    with open(entree, encoding="utf-8") as e, open(sortie, "w", encoding="utf-8") as s:
        for ligne in e:
            if predicat(ligne.rstrip("\n")):
                s.write(ligne)
                n += 1
    return n

def numerote(entree, sortie):
    with open(entree, encoding="utf-8") as e, open(sortie, "w", encoding="utf-8") as s:
        for i, ligne in enumerate(e, start=1):
            s.write(f"{i:5} | {ligne}")

def dedoublonne(entree, sortie):
    """Supprime les doublons, ordre de premiere apparition conserve. Memoire Theta(k)."""
    vues = set()
    with open(entree, encoding="utf-8") as e, open(sortie, "w", encoding="utf-8") as s:
        for ligne in e:
            cle = ligne.rstrip("\n")
            if cle not in vues:
                vues.add(cle)
                s.write(ligne)

# tests
with open("_a.txt", "w", encoding="utf-8") as f:
    f.write("alpha\nbeta\nalpha\ngamma\n")
dedoublonne("_a.txt", "_b.txt")
assert open("_b.txt", encoding="utf-8").read() == "alpha\nbeta\ngamma\n"
assert filtre("_a.txt", "_c.txt", lambda l: l.startswith("a")) == 2
numerote("_a.txt", "_d.txt")
print(open("_d.txt", encoding="utf-8").read())
for n in ("_a.txt", "_b.txt", "_c.txt", "_d.txt"):
    os.remove(n)</code></pre>
<p>Toutes ces fonctions travaillent en flux : elles fonctionnent sur des fichiers de taille
arbitraire. Seule <code>dedoublonne</code> consomme de la memoire proportionnelle au nombre de
lignes <em>distinctes</em>. Pour un fichier trop volumineux, on trierait d'abord le fichier
(tri externe) puis on supprimerait les doublons consecutifs, en memoire constante.</p>
'''

E5 = r'''
<p>Un <strong>journal</strong> (log) contient des lignes de la forme :</p>
<pre><code>2024-03-01 08:12:45 INFO connexion utilisateur=amine
2024-03-01 08:13:02 ERROR echec authentification utilisateur=inconnu
2024-03-01 08:15:30 WARNING disque plein a 91%</code></pre>
<ol>
<li>Ecrire <code>analyse(nom)</code> comptant les lignes par niveau.</li>
<li>Extraire toutes les erreurs avec leur horodatage.</li>
<li>Trouver l'heure ayant le plus d'erreurs.</li>
<li>Extraire les utilisateurs mentionnes (champ <code>utilisateur=</code>).</li>
</ol>
'''

C5 = r'''
<pre><code class="language-python">import os

JOURNAL = """2024-03-01 08:12:45 INFO connexion utilisateur=amine
2024-03-01 08:13:02 ERROR echec authentification utilisateur=inconnu
2024-03-01 08:15:30 WARNING disque plein a 91%
2024-03-01 09:01:11 ERROR timeout base de donnees
2024-03-01 09:22:40 ERROR echec authentification utilisateur=sara
2024-03-01 10:00:00 INFO sauvegarde terminee utilisateur=amine
"""
with open("_j.log", "w", encoding="utf-8") as f:
    f.write(JOURNAL)

def analyse(nom):
    """Compte les lignes par niveau, extrait erreurs, heures et utilisateurs."""
    niveaux, erreurs, par_heure, utilisateurs = {}, [], {}, set()
    with open(nom, encoding="utf-8") as f:
        for ligne in f:
            champs = ligne.rstrip("\n").split()
            if len(champs) &lt; 3:
                continue
            date, heure, niveau = champs[0], champs[1], champs[2]
            message = " ".join(champs[3:])

            niveaux[niveau] = niveaux.get(niveau, 0) + 1
            if niveau == "ERROR":
                erreurs.append((date, heure, message))
                h = heure[:2]
                par_heure[h] = par_heure.get(h, 0) + 1
            for c in champs:
                if c.startswith("utilisateur="):
                    utilisateurs.add(c.split("=", 1)[1])
    return niveaux, erreurs, par_heure, utilisateurs

niveaux, erreurs, par_heure, utilisateurs = analyse("_j.log")
print(niveaux)                    # {'INFO': 2, 'ERROR': 3, 'WARNING': 1}
print(len(erreurs))               # 3
print(max(par_heure, key=par_heure.get))       # '09'
print(sorted(utilisateurs))       # ['amine', 'inconnu', 'sara']
os.remove("_j.log")</code></pre>
<p>Le decoupage par <code>split()</code> suppose que les trois premiers champs ne contiennent pas
d'espace, ce qui est le cas ici. Le <code>split("=", 1)</code> avec la limite 1 est important :
il preserve un eventuel <code>=</code> dans la valeur.</p>
<p>Un seul parcours du fichier alimente les quatre statistiques : sur un journal de plusieurs
gigaoctets, relire le fichier quatre fois serait quatre fois plus lent.</p>
'''

E6 = r'''
<p>On veut ecrire un correcteur orthographique elementaire.</p>
<ol>
<li>Charger un dictionnaire de mots depuis un fichier (un mot par ligne) dans un ensemble.
Pourquoi un ensemble et non une liste ?</li>
<li>Ecrire <code>mots_inconnus(texte, dico)</code>.</li>
<li>Ecrire <code>suggestions(mot, dico)</code> proposant les mots du dictionnaire a distance
d'edition 1 (une insertion, suppression, substitution ou transposition).</li>
<li>Estimer le nombre de candidats generes pour un mot de longueur \(n\).</li>
</ol>
'''

C6 = r'''
<pre><code class="language-python">import os
from string import ascii_lowercase as ALPHABET

MOTS = ["chat", "chien", "chien", "chine", "chaton", "char", "chat", "chats", "niche"]
with open("_dico.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(MOTS) + "\n")

def charge_dico(nom):
    """Ensemble des mots du dictionnaire. Theta(N) une fois, puis Theta(1) par test."""
    with open(nom, encoding="utf-8") as f:
        return {l.strip().lower() for l in f if l.strip()}

def mots_inconnus(texte, dico):
    """Mots du texte absents du dictionnaire, sans doublon."""
    propre = "".join(c if c.isalpha() else " " for c in texte.lower())
    return sorted({m for m in propre.split() if m not in dico})

def variantes(mot):
    """Tous les mots a distance d'edition 1 de mot."""
    v = set()
    for i in range(len(mot) + 1):
        g, d = mot[:i], mot[i:]
        if d:
            v.add(g + d[1:])                        # suppression
            if len(d) &gt; 1:
                v.add(g + d[1] + d[0] + d[2:])      # transposition
            for c in ALPHABET:
                v.add(g + c + d[1:])                # substitution
        for c in ALPHABET:
            v.add(g + c + d)                        # insertion
    v.discard(mot)
    return v

def suggestions(mot, dico):
    """Mots du dictionnaire a distance d'edition 1."""
    return sorted(variantes(mot.lower()) &amp; dico)

dico = charge_dico("_dico.txt")
assert mots_inconnus("Le chat et le chein dorment.", dico) == ["chein", "dorment", "et", "le"]
print(suggestions("chein", dico))      # ['chien']
print(suggestions("cha", dico))        # ['char', 'chat']
os.remove("_dico.txt")</code></pre>

<p><strong>1.</strong> Un dictionnaire francais comporte environ \(3\cdot10^5\) mots. Avec une
liste, chaque test <code>mot in dico</code> couterait \(\Theta(N)\) : verifier un texte de
\(10^4\) mots demanderait \(3\cdot10^9\) comparaisons. Avec un ensemble, chaque test est en
\(\Theta(1)\) : \(10^4\) operations. Facteur \(3\cdot10^5\).</p>

<p><strong>4.</strong> Pour un mot de longueur \(n\) sur un alphabet de taille \(a = 26\) :</p>
<table>
<thead><tr><th>Operation</th><th>Nombre de variantes</th></tr></thead>
<tbody>
<tr><td>suppressions</td><td>\(n\)</td></tr>
<tr><td>transpositions</td><td>\(n-1\)</td></tr>
<tr><td>substitutions</td><td>\(a\,n\) (dont \(n\) redonnent le mot)</td></tr>
<tr><td>insertions</td><td>\(a(n+1)\)</td></tr>
<tr><td><strong>total</strong></td><td>\(\approx 54n + 25\)</td></tr>
</tbody></table>
<p>Soit environ 300 candidats pour un mot de 5 lettres : c'est negligeable, et l'intersection
avec le dictionnaire est en \(\Theta(1)\) par candidat. C'est exactement l'approche du correcteur
de Peter Norvig. Pour la distance 2, on genererait \(\approx (54n)^2 \approx 10^5\) candidats,
encore praticable.</p>
'''

E7 = r'''
<p><strong>Tri externe</strong> : trier un fichier trop volumineux pour tenir en memoire.</p>
<ol>
<li>Decrire le principe du tri-fusion externe (decoupage en blocs tries, puis fusion).</li>
<li>Implementer <code>decoupe(entree, taille_bloc)</code> produisant des fichiers temporaires
tries.</li>
<li>Implementer la fusion de \(k\) fichiers tries a l'aide d'un tas.</li>
<li>Quelle memoire est utilisee ? Quelle complexite ?</li>
</ol>
'''

C7 = r'''
<p><strong>1. Principe.</strong> Le fichier de \(N\) lignes ne tient pas en memoire, mais un bloc
de \(B\) lignes, oui. On procede en deux phases :</p>
<ul>
<li><em>Phase de tri</em> : lire \(B\) lignes, les trier en memoire, les ecrire dans un fichier
temporaire. Repeter : on obtient \(\lceil N/B\rceil\) fichiers tries.</li>
<li><em>Phase de fusion</em> : fusionner ces fichiers en gardant une seule ligne de chacun en
memoire, en prenant a chaque etape le minimum (grace a un tas).</li>
</ul>

<pre><code class="language-python">import os, heapq, random

def decoupe(entree, taille_bloc):
    """Decoupe le fichier en blocs tries. Renvoie la liste des fichiers temporaires."""
    temporaires, bloc, k = [], [], 0
    with open(entree, encoding="utf-8") as f:
        for ligne in f:
            bloc.append(ligne.rstrip("\n"))
            if len(bloc) == taille_bloc:
                temporaires.append(_ecrit_bloc(bloc, k)); k += 1
                bloc = []
    if bloc:
        temporaires.append(_ecrit_bloc(bloc, k))
    return temporaires

def _ecrit_bloc(bloc, k):
    bloc.sort()
    nom = f"_bloc{k}.tmp"
    with open(nom, "w", encoding="utf-8") as f:
        f.write("\n".join(bloc) + "\n")
    return nom

def fusionne_fichiers(fichiers, sortie):
    """Fusionne k fichiers tries. Memoire Theta(k)."""
    ouverts = [open(n, encoding="utf-8") for n in fichiers]
    tas = []
    for i, f in enumerate(ouverts):
        ligne = f.readline()
        if ligne:
            heapq.heappush(tas, (ligne.rstrip("\n"), i))
    with open(sortie, "w", encoding="utf-8") as s:
        while tas:
            valeur, i = heapq.heappop(tas)         # minimum global
            s.write(valeur + "\n")
            suivante = ouverts[i].readline()       # on reapprovisionne ce flux
            if suivante:
                heapq.heappush(tas, (suivante.rstrip("\n"), i))
    for f in ouverts:
        f.close()

def tri_externe(entree, sortie, taille_bloc=1000):
    temporaires = decoupe(entree, taille_bloc)
    fusionne_fichiers(temporaires, sortie)
    for n in temporaires:
        os.remove(n)

# test
valeurs = [f"{random.randint(0, 999999):06d}" for _ in range(5000)]
with open("_gros.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(valeurs) + "\n")

tri_externe("_gros.txt", "_trie.txt", taille_bloc=300)
resultat = [l.rstrip("\n") for l in open("_trie.txt", encoding="utf-8")]
assert resultat == sorted(valeurs)
print("tri externe valide :", len(resultat), "lignes")
os.remove("_gros.txt"); os.remove("_trie.txt")</code></pre>

<p><strong>4.</strong> La memoire utilisee est \(\Theta(B)\) pendant la phase de tri (un bloc) et
\(\Theta(k)\) pendant la fusion (une ligne par fichier, plus le tas), avec
\(k = \lceil N/B\rceil\). Elle est donc <strong>independante de \(N\)</strong>, ce qui est tout
l'interet.</p>
<p>En temps : le tri des blocs coute \(\Theta\!\left(\frac{N}{B} \cdot B\log B\right)
= \Theta(N\log B)\) ; la fusion traite \(N\) lignes avec une operation de tas en
\(\Theta(\log k)\) chacune, soit \(\Theta(N\log k)\). Total :
\(\Theta(N\log N)\) comme un tri interne, mais avec un nombre d'acces disque minimal — c'est ce
dernier critere qui compte pour de gros volumes.</p>
'''

E8 = r'''
<p><em>Type concours.</em> Le codage de <strong>Huffman</strong> compresse un fichier en donnant
aux caracteres frequents des codes binaires courts.</p>
<ol>
<li>Calculer les frequences des caracteres d'un fichier.</li>
<li>Construire l'arbre de Huffman a l'aide d'une file de priorite. Decrire l'algorithme.</li>
<li>En deduire la table des codes, puis coder et decoder.</li>
<li>Montrer que le code obtenu est <strong>prefixe</strong>, et calculer le taux de compression
sur un exemple. Enoncer le lien avec l'entropie de Shannon.</li>
</ol>
'''

C8 = r'''
<pre><code class="language-python">import heapq, os
from collections import Counter

def frequences(texte):
    return Counter(texte)

def arbre_huffman(freq):
    """Construit l'arbre. Les noeuds sont (poids, compteur, contenu)."""
    tas = [(p, i, c) for i, (c, p) in enumerate(sorted(freq.items()))]
    heapq.heapify(tas)
    compteur = len(tas)
    if len(tas) == 1:                      # cas degenere : un seul caractere
        p, _, c = tas[0]
        return (p, 0, (c, None))
    while len(tas) &gt; 1:
        p1, _, g = heapq.heappop(tas)      # les deux plus petits poids
        p2, _, d = heapq.heappop(tas)
        heapq.heappush(tas, (p1 + p2, compteur, (g, d)))
        compteur += 1
    return tas[0]

def table_codes(arbre):
    """Dictionnaire caractere -&gt; code binaire, par parcours de l'arbre."""
    codes = {}
    def parcours(noeud, prefixe):
        if isinstance(noeud, str):         # feuille
            codes[noeud] = prefixe or "0"
            return
        g, d = noeud
        parcours(g, prefixe + "0")
        if d is not None:
            parcours(d, prefixe + "1")
    parcours(arbre[2], "")
    return codes

def code(texte, codes):
    return "".join(codes[c] for c in texte)

def decode(bits, arbre):
    """Decodage : on descend dans l'arbre bit a bit."""
    racine = arbre[2]
    res, noeud = [], racine
    for b in bits:
        if isinstance(noeud, str):
            res.append(noeud); noeud = racine
        noeud = noeud[0] if b == "0" else noeud[1]
        if isinstance(noeud, str):
            res.append(noeud); noeud = racine
    return "".join(res)

texte = "abracadabra" * 30
f = frequences(texte)
a = arbre_huffman(f)
codes = table_codes(a)
bits = code(texte, codes)

print({c: codes[c] for c in sorted(codes)})
print(f"original  : {len(texte) * 8} bits (8 bits par caractere)")
print(f"compresse : {len(bits)} bits")
print(f"taux      : {100 * (1 - len(bits) / (8*len(texte))):.1f} % d'economie")
assert decode(bits, a) == texte</code></pre>
<pre><code>{'a': '0', 'b': '111', 'c': '1101', 'd': '1100', 'r': '10'}
original  : 2640 bits (8 bits par caractere)
compresse : 690 bits
taux      : 73.9 % d'economie</code></pre>

<p><strong>2. Algorithme.</strong> On place chaque caractere dans une file de priorite avec son
effectif comme cle. Tant qu'il reste plus d'un element, on extrait les <em>deux plus petits</em>,
on cree un noeud interne de poids la somme, et on le reinsere. Le dernier element est la racine.
Complexite : \(\Theta(a\log a)\) pour \(a\) caracteres distincts.</p>

<p><strong>4. Code prefixe.</strong> Les caracteres sont places aux <strong>feuilles</strong> de
l'arbre, et le code d'un caractere est le chemin de la racine a sa feuille. Or aucun chemin
racine-feuille n'est prefixe d'un autre chemin racine-feuille (un prefixe correspondrait a un
noeud interne, qui ne porte aucun caractere). Le decodage est donc non ambigu et se fait sans
separateur, simplement en descendant dans l'arbre.</p>
<p><strong>Optimalite et entropie.</strong> Huffman produit un code prefixe de longueur moyenne
minimale. Le theoreme de Shannon donne l'encadrement
\[ H(X) \;\le\; \bar{\ell} \;&lt;\; H(X) + 1, \qquad
   H(X) = -\sum_{c} p_c \log_2 p_c, \]
ou \(H\) est l'<strong>entropie</strong> de la source et \(\bar\ell\) la longueur moyenne des
codes. Aucun codage sans perte ne peut descendre en dessous de \(H(X)\) bits par symbole en
moyenne.</p>
<pre><code class="language-python">from math import log2
n = len(texte)
H = -sum((v/n) * log2(v/n) for v in f.values())
print(f"entropie : {H:.3f} bits/symbole")
print(f"Huffman  : {len(bits)/n:.3f} bits/symbole")
# entropie : 2.040   Huffman : 2.091   -&gt; on est bien dans [H, H+1[</code></pre>
<div class="box tip"><span class="box-title">Portee</span>
<p>Huffman est utilise dans les formats ZIP (deflate), JPEG, PNG et MP3, generalement combine a
un pretraitement (LZ77 pour deflate, transformee en cosinus pour JPEG) qui reduit d'abord la
redondance.</p></div>
'''

EXOS = [
    {"titre": "Comprendre les modes et les pieges", "diff": 1, "enonce": E1, "corrige": C1},
    {"titre": "Reecrire wc, grep, head et tail", "diff": 2, "enonce": E2, "corrige": C2},
    {"titre": "Traitement d'un fichier CSV meteo", "diff": 2, "enonce": E3, "corrige": C3},
    {"titre": "Filtres et transformations de fichiers", "diff": 2, "enonce": E4, "corrige": C4},
    {"titre": "Analyse d'un journal", "diff": 3, "enonce": E5, "corrige": C5},
    {"titre": "Correcteur orthographique", "diff": 3, "enonce": E6, "corrige": C6},
    {"titre": "Tri externe d'un gros fichier", "diff": 4, "enonce": E7, "corrige": C7},
    {"titre": "Compression de Huffman", "diff": 4, "enonce": E8, "corrige": C8},
]
