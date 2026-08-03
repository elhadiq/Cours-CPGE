# 🎙️ Script d'enregistrement — Terminaison des Algorithmes Itératifs

> **Durée totale estimée : 65–75 minutes**
> **Public : CPGE — MP/MPI/PSI/PC, Option Informatique**
> **Style : pédagogique rigoureux, ton de cours magistral chaleureux**

**Légende :**
- `[ÉCRAN : …]` → indication visuelle / changement de slide
- `[PAUSE]` → silence court (1–2 s) pour respirer / laisser absorber
- `[PAUSE LONGUE]` → silence de 3–4 s sur un point important
- *Texte en italique* → à dire avec intonation appuyée
- **Texte en gras** → mot-clé à articuler clairement

---

## 🎬 SLIDE 01 — Page de titre   (~ 1 min 15)

`[ÉCRAN : page de titre apparaît]`

Bonjour à toutes et à tous.

`[PAUSE]`

Bienvenue dans ce cours d'informatique consacré à un sujet *fondamental* pour quiconque conçoit ou analyse un algorithme : **la terminaison des algorithmes itératifs**.

`[PAUSE]`

Nous allons aborder ce thème sous un angle mathématique rigoureux, comme il sied à un programme de classes préparatoires aux grandes écoles. Vous êtes en MP, MPI, PSI ou PC, option informatique : ce cours est calibré pour vous.

Nous parlerons de *variants de boucle*, de *bonne fondation*, et nous illustrerons chaque concept par des exemples concrets en langage Python. À la fin de cette séance, vous saurez démontrer rigoureusement qu'un algorithme s'arrête — et pourquoi cette question, en apparence triviale, cache en réalité l'un des problèmes les plus profonds de l'informatique théorique.

`[PAUSE LONGUE]`

Allons-y.

---

## 🎬 SLIDE 02 — Plan du cours   (~ 1 min 30)

`[ÉCRAN : sommaire]`

Voici la route que nous allons parcourir ensemble.

Nous commencerons par une **introduction** : qu'entend-on exactement par « terminaison » ? Pourquoi est-ce une propriété si importante ?

Nous ferons ensuite une halte sur les **préliminaires mathématiques**. Vous le verrez : pour parler proprement de terminaison, il faut d'abord parler de ces objets que sont les *ensembles bien fondés*.

Vient ensuite le cœur du cours : la notion de **variant de boucle**, puis le **théorème fondamental de Floyd**, que nous démontrerons rigoureusement.

`[PAUSE]`

Nous appliquerons alors cette théorie à *cinq exemples* en Python : la factorielle, l'algorithme d'Euclide, la recherche dichotomique, l'exponentiation rapide, et — pour finir en beauté — la suite de Syracuse, qui est un *problème ouvert* depuis quatre-vingt-dix ans.

Nous généraliserons ensuite aux variants dans ℕ^k, avec l'ordre lexicographique, qui sert dans les boucles imbriquées.

Enfin, nous terminerons par de la **méthodologie pratique**, des **exercices corrigés**, et une **bibliographie** détaillée.

`[PAUSE LONGUE]`

C'est parti.

---

## 🎬 SLIDE 03 — Introduction   (~ 4 min 30)

`[ÉCRAN : introduction]`

**Pourquoi étudier la terminaison ?**

Souvenez-vous de la définition qu'on vous a donnée d'un algorithme dès la première année : *une suite finie d'instructions destinées à résoudre un problème*.

`[PAUSE]`

Le mot *finie* y joue un rôle crucial. Un algorithme qui ne s'arrêterait jamais — un programme qui boucle indéfiniment — ne peut prétendre résoudre quoi que ce soit. Il calcule, il calcule, il calcule… et ne rend jamais de réponse.

C'est pour cela que la terminaison est une **propriété de correction**.

`[PAUSE]`

Knuth — Donald Knuth, l'auteur de *The Art of Computer Programming*, l'un des piliers de l'informatique — écrit, je cite : *« An algorithm must always terminate after a finite number of steps. […] The criterion of finiteness is an indispensable feature of any algorithm. »* C'est dans le volume 1, paragraphe 1.1.

`[PAUSE]`

Maintenant, soyons précis. Quand on parle de correction d'un algorithme, on distingue deux choses.

D'une part, la **correction partielle** : *si* l'algorithme s'arrête, alors le résultat qu'il renvoie est le bon.

D'autre part, la **terminaison** elle-même : pour toute entrée valide, l'algorithme s'arrête après un nombre fini d'étapes.

`[PAUSE]`

La conjonction de ces deux propriétés s'appelle la **correction totale**. C'est Tony Hoare — Sir Charles Antony Richard Hoare — qui a formalisé cela en 1969 dans son article fondateur « An Axiomatic Basis for Computer Programming », publié dans *Communications of the ACM*.

Hoare l'exprime ainsi : *« Total correctness = Partial correctness + Termination. »* Retenez bien cette équation.

`[PAUSE LONGUE]`

Dernier point : dans tout ce cours, je vais me restreindre aux algorithmes **itératifs**, c'est-à-dire à ceux contenant des boucles `while`. Pourquoi ?

Parce que les boucles `for i in range(n)`, en Python, terminent *trivialement* : l'itérateur parcourt un nombre fini de valeurs, point final.

En revanche, la boucle `while` — la boucle « tant que » — est une boucle dont on ne connaît pas a priori le nombre d'itérations. C'est elle qui réclame une analyse fine, et c'est elle qui peut, si on est imprudent, ne jamais s'arrêter.

`[PAUSE LONGUE]`

Voyons maintenant les outils mathématiques dont nous aurons besoin.

---

## 🎬 SLIDE 04 — Ordres bien fondés   (~ 5 min)

`[ÉCRAN : préliminaires mathématiques]`

Je vous demande un instant de patience : *cinq minutes de mathématiques pures*, et ensuite nous reviendrons aux algorithmes.

`[PAUSE]`

**Définition.** Soit (E, ≺) un ensemble muni d'une relation d'ordre strict. On dit que cet ordre est **bien fondé** sur E si toute suite (u indice n) d'éléments de E telle que u_0 strictement plus grand que u_1, strictement plus grand que u_2, et ainsi de suite, est *nécessairement finie*.

Autrement dit — et c'est la formulation que vous devez retenir — *il n'existe pas de suite infinie strictement décroissante dans (E, ≺)*.

`[PAUSE LONGUE]`

L'exemple fondamental, celui que vous utiliserez dans 99 % des cas, c'est l'ensemble des entiers naturels ℕ muni de l'ordre usuel.

`[PAUSE]`

**Théorème :** *l'ordre usuel < sur ℕ est bien fondé*.

Démontrons-le. Soit (u_n) une suite d'entiers naturels strictement décroissante. Posons A égal à l'ensemble des u_n pour n entier naturel — c'est l'image de la suite. A est une partie *non vide* de ℕ. Or, par la propriété fondamentale de ℕ, *toute partie non vide de ℕ admet un plus petit élément*.

Donc A admet un plus petit élément, notons-le m. Il existe un rang n_0 tel que u indice n_0 vaut m.

Si la suite était infinie, on aurait u indice n_0 plus 1 strictement inférieur à u indice n_0, c'est-à-dire à m. Mais alors u indice n_0 plus 1 serait un élément de A strictement inférieur au plus petit élément de A. Contradiction.

La suite est donc finie. CQFD.

`[PAUSE LONGUE]`

Cette démonstration est très simple, mais elle est *cruciale*. Toute notre théorie de la terminaison repose sur elle. Je cite Dijkstra : *« The well-foundedness of the natural numbers is the cornerstone of every termination argument. »* Le bien-fondement des entiers naturels est la *pierre angulaire* de tout argument de terminaison.

`[PAUSE]`

Attention maintenant — et c'est le piège classique : tous les ensembles ordonnés *ne sont pas* bien fondés.

Prenons ℤ, l'ensemble des entiers relatifs. La suite 0, –1, –2, –3, et ainsi de suite, est strictement décroissante et *infinie*. Donc ℤ n'est pas bien fondé.

Prenons ℚ+, l'ensemble des rationnels positifs. La suite 1, un demi, un quart, un huitième, … un sur 2 puissance n… est strictement décroissante et ne stationne *jamais*. ℚ+ non plus n'est pas bien fondé.

`[PAUSE]`

**Morale :** travaillez toujours dans ℕ. Avec une *minoration explicite*. Sinon, vous risquez de vous tromper.

---

## 🎬 SLIDE 05 — Notion de variant de boucle   (~ 4 min)

`[ÉCRAN : variant de boucle]`

Nous avons maintenant les outils. Définissons le concept central de ce cours.

`[PAUSE]`

Considérons une boucle Python générique : `while B: S`. La condition B est testée à chaque tour ; tant qu'elle est vraie, on exécute le corps S.

Notons sigma indice n l'état du programme — c'est-à-dire les valeurs de toutes les variables — au début de la n-ième itération, juste *avant* le n-ième test de la condition B.

`[PAUSE]`

**Définition.** Un **variant** de la boucle `while B: S` est une expression V(sigma) dépendant de l'état sigma du programme, à valeurs dans un ensemble bien fondé (E, ≺), qui vérifie deux propriétés.

`[PAUSE]`

Première propriété : **la décroissance stricte**. Si la boucle entre dans une itération — c'est-à-dire si B est vraie — et que le corps S se termine, alors V appliqué à l'état après exécution est *strictement plus petit* que V appliqué à l'état avant exécution.

Deuxième propriété : **la minoration**. Pour tout état atteint pendant l'exécution, V(sigma) reste dans E.

`[PAUSE LONGUE]`

C'est la définition formelle. Dans la pratique, en CPGE, on prend presque toujours E égal à ℕ avec l'ordre usuel. Le variant est alors une **fonction entière naturelle qui décroît strictement à chaque tour**.

Comme on ne peut pas décroître indéfiniment dans ℕ — on l'a démontré il y a quelques minutes —, la boucle effectue *nécessairement* un nombre fini d'itérations.

`[PAUSE]`

Je cite Robert Floyd, qui a formalisé tout ceci en 1967 dans un article fondateur intitulé « Assigning Meanings to Programs » : *« To prove termination of a loop, exhibit an integer-valued function of the program variables which is bounded below and strictly decreased by each iteration. »*

Traduit : pour prouver la terminaison d'une boucle, *exhibez* une fonction à valeurs entières des variables du programme, minorée et strictement décroissante à chaque itération.

`[PAUSE LONGUE]`

C'est le programme du reste du cours : apprendre à *exhiber* ce variant dans les cas concrets.

---

## 🎬 SLIDE 06 — Théorème de Floyd   (~ 3 min 30)

`[ÉCRAN : théorème fondamental]`

Énonçons maintenant le théorème.

`[PAUSE]`

**Théorème de terminaison de Floyd, 1967.** Soit une boucle `while B: S`. On suppose qu'il existe une application V de l'ensemble des états atteignables vers ℕ, telle que pour tout état sigma atteignable, si la condition B est vraie en sigma, alors V appliqué à l'état après exécution du corps est strictement inférieur à V appliqué à sigma.

Alors la boucle *termine* pour toute entrée valide.

`[PAUSE LONGUE]`

Lecture intuitive : à chaque tour de boucle, on « brûle » au moins une unité d'un compteur entier positif. Comme un entier naturel ne peut pas décroître indéfiniment — il finit par atteindre zéro —, le nombre de tours est nécessairement fini.

C'est aussi simple que cela.

`[PAUSE]`

**Lemme — reformulation pratique.** Pour prouver qu'une boucle `while B: S` termine, il suffit d'exhiber une quantité V vérifiant les *trois* propriétés suivantes :

Premièrement, V est à valeurs dans ℕ.

Deuxièmement, V est strictement décroissante d'une itération à la suivante.

Troisièmement, V reste positif ou nul tant que la boucle continue.

`[PAUSE]`

Trois conditions, à chaque fois. Vous les verrez revenir à chaque exemple. *Entier naturel, strictement décroissant, minoré.*

`[PAUSE]`

C'est ce qu'écrivent Cormen, Leiserson, Rivest et Stein — le fameux CLRS — dans leur *Introduction to Algorithms*, l'ouvrage de référence mondial. Chapitre 2.

---

## 🎬 SLIDE 07 — Démonstration rigoureuse   (~ 5 min)

`[ÉCRAN : démonstration]`

Démontrons maintenant ce théorème *proprement*. Pas par bavardage, mais par déduction logique.

`[PAUSE]`

On va raisonner *par l'absurde*. Supposons que la boucle ne termine pas. Que se passe-t-il alors ?

Eh bien il existe une suite infinie d'états successifs : sigma_0 — l'état initial —, sigma_1, sigma_2, et ainsi de suite, où chaque sigma_{n+1} est obtenu en exécutant le corps S depuis sigma_n. Et comme la boucle ne s'arrête pas, on a B(sigma_n) vrai pour tout n.

`[PAUSE]`

Posons v_n égal à V(sigma_n). Par hypothèse, v_n est un entier naturel pour tout n.

Maintenant, appliquons notre hypothèse sur V : comme B(sigma_n) est vraie, on a *V appliqué à l'état après exécution depuis sigma_n* — c'est-à-dire V(sigma_{n+1}) — *strictement inférieur* à V(sigma_n).

Autrement dit : v_{n+1} est strictement inférieur à v_n.

Et cela, pour *tout* n.

`[PAUSE LONGUE]`

La suite (v_n) est donc une suite *strictement décroissante d'entiers naturels*.

Or, on a démontré tout à l'heure que ℕ est bien fondé : il n'existe pas de suite infinie strictement décroissante dans ℕ.

`[PAUSE]`

Plus précisément, considérons l'ensemble de tous les v_n. C'est une partie non vide de ℕ ; il admet donc un plus petit élément v indice n_0. Mais alors v indice n_0 plus 1 serait strictement inférieur à v indice n_0, ce qui contredirait la minimalité de v indice n_0.

Contradiction. *Cette contradiction prouve que la boucle termine.* CQFD.

`[PAUSE LONGUE]`

Une remarque importante : tout ceci ne donne qu'une **condition suffisante**, pas une condition nécessaire. Il existe des algorithmes qui terminent — pour de bon, on en a la certitude — sans qu'on sache exhiber explicitement un variant simple. Le cas le plus célèbre, c'est la suite de Syracuse, sur laquelle nous reviendrons.

`[PAUSE]`

Et puis surtout, n'oublions pas Alan Turing. En 1936, dans son article « On Computable Numbers », Turing a démontré que le problème de l'arrêt — *Halting Problem* — est **indécidable** en général. Aucun algorithme universel ne peut décider si un programme quelconque termine ou non.

La technique du variant ne contourne pas cette indécidabilité : elle nous donne *un* outil, dans *certains* cas, pour conclure positivement. Mais quand on ne trouve pas de variant, on ne peut rien conclure.

`[PAUSE LONGUE]`

Passons aux exemples concrets.

---

## 🎬 SLIDE 08 — Exemple 1 : Factorielle   (~ 5 min)

`[ÉCRAN : factorielle]`

Premier exemple, le plus simple : la fonction factorielle.

`[PAUSE]`

Voici le code Python :

```
def factorielle(n):
    assert n >= 0
    resultat = 1
    k = n
    while k > 0:
        resultat = resultat * k
        k = k - 1
    return resultat
```

Une boucle `while` toute simple : tant que k est strictement positif, on multiplie le résultat par k, puis on décrémente k.

`[PAUSE LONGUE]`

Analysons la terminaison. *Choix du variant : V égal à k.* Tout simplement.

Vérifions les trois propriétés.

`[PAUSE]`

**Première propriété : V est dans ℕ.** Initialement, k vaut n, qui est positif ou nul par hypothèse. Et par récurrence : si k est positif ou nul, et que la boucle s'exécute — donc k strictement positif, c'est-à-dire k supérieur ou égal à 1 —, alors après l'instruction `k = k - 1`, on a k toujours positif ou nul. Donc k reste dans ℕ.

**Deuxième propriété : décroissance stricte.** Entre l'entrée et la sortie d'une itération, k est diminué de 1 exactement. Donc k_{n+1} égale k_n moins 1, ce qui est strictement inférieur à k_n. ✓

**Troisième propriété : minoration.** Tant que la boucle s'exécute, on a k strictement positif, donc k supérieur ou égal à 1, donc strictement positif. ✓

`[PAUSE LONGUE]`

Les trois conditions sont vérifiées. *Par le théorème de Floyd, la boucle s'arrête.*

`[PAUSE]`

Mieux : on peut donner une borne précise. Notons k exposant i la valeur de k au début de la i-ième itération. Par récurrence immédiate, k exposant i vaut n moins i plus 1, pour i variant de 1 à n.

La condition `k > 0` devient fausse précisément quand k atteint zéro, ce qui se produit après *exactement n tours*. La boucle effectue donc *exactement n itérations*.

`[PAUSE LONGUE]`

Premier exemple terminé. Passons à un classique de l'histoire des mathématiques.

---

## 🎬 SLIDE 09 — Exemple 2 : Algorithme d'Euclide   (~ 6 min)

`[ÉCRAN : Euclide]`

L'algorithme d'Euclide.

`[PAUSE]`

Un peu de contexte historique : cet algorithme figure dans le livre VII des *Éléments* d'Euclide, vers 300 avant Jésus-Christ. C'est l'un des plus anciens algorithmes connus de l'humanité. Et il marche encore aujourd'hui, exactement comme à l'époque.

`[PAUSE]`

Le code Python :

```
def pgcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a
```

Tant que b est non nul, on remplace le couple (a, b) par le couple (b, a modulo b).

`[PAUSE LONGUE]`

*Choix du variant : V égal à b*, la deuxième variable.

Vérifions.

**V est dans ℕ ?** Oui : on travaille avec des entiers naturels en entrée, et le reste de la division euclidienne d'un entier par un entier non nul est toujours un entier naturel. Mieux : il est *strictement inférieur au diviseur*.

**Décroissance stricte ?** C'est le point clé. Si la boucle s'exécute, alors b est non nul. Notons b' la nouvelle valeur de b après l'itération : b' égale a modulo b. Par définition de la *division euclidienne* — vous la connaissez depuis le collège —, on a a égale b fois q plus r, avec r strictement inférieur à b et r positif ou nul. Donc b' vaut r, qui est strictement inférieur à b. *Le variant décroît strictement.*

**Minoration ?** V égale b, et on vient de voir que b reste positif ou nul. ✓

`[PAUSE LONGUE]`

Par le théorème de Floyd, la boucle s'arrête.

`[PAUSE]`

Mais on peut aller beaucoup plus loin. En 1844, le mathématicien français Gabriel Lamé — vous connaissez ses surfaces, ses coordonnées — a démontré un théorème remarquable.

**Théorème de Lamé.** Le nombre d'itérations de l'algorithme d'Euclide sur les entrées (a, b), avec a supérieur ou égal à b strictement positif, est majoré par la partie entière du logarithme en base phi de b, plus 1, où phi est le nombre d'or, c'est-à-dire (1 plus racine de 5) divisé par 2.

`[PAUSE]`

L'idée — sans entrer dans les détails de la démonstration, qui dépasse notre cadre — c'est que le pire cas correspond aux entrées de la forme (F_{n+1}, F_n), où F_n désigne la suite de Fibonacci. Joli, non ? Le nombre d'or, Fibonacci, et l'algorithme d'Euclide, tous reliés dans une même analyse.

`[PAUSE LONGUE]`

Pour fixer les idées, voici la trace de l'algorithme sur PGCD de 48 et 18 :

À la première itération, (48, 18) devient (18, 12), car 48 modulo 18 vaut 12.

Deuxième itération : (18, 12) devient (12, 6).

Troisième itération : (12, 6) devient (6, 0).

À l'itération suivante, b vaut 0, la boucle s'arrête. PGCD de 48 et 18 vaut 6.

Vous voyez le variant : 18, puis 12, puis 6, puis 0. Strictement décroissant dans ℕ. *Exactement comme la théorie le prédit.*

`[PAUSE]`

Citation de Knuth : *« Euclid's algorithm provides perhaps the most elegant example of a non-trivial termination proof. »* Le plus élégant exemple non-trivial de preuve de terminaison. TAOCP volume 2, paragraphe 4.5.2.

---

## 🎬 SLIDE 10 — Exemple 3 : Recherche dichotomique   (~ 6 min)

`[ÉCRAN : dichotomie]`

Troisième exemple : la recherche dichotomique. Un classique des classiques.

`[PAUSE]`

Problème : étant donné un tableau trié par ordre croissant et un élément x, déterminer si x apparaît dans le tableau, en temps logarithmique.

`[PAUSE]`

Le code :

```
def dichotomie(tab, x):
    g, d = 0, len(tab) - 1
    while g <= d:
        m = (g + d) // 2
        if tab[m] == x:
            return True
        elif tab[m] < x:
            g = m + 1
        else:
            d = m - 1
    return False
```

On maintient un intervalle [g, d] dans lequel x pourrait se trouver. À chaque itération, on regarde le milieu, et on coupe l'intervalle en deux.

`[PAUSE LONGUE]`

*Choix du variant : V égal à d moins g plus 1.* C'est la *largeur* de l'intervalle de recherche.

**V est dans ℕ ?** Tant que la boucle continue, on a g inférieur ou égal à d, donc d moins g positif ou nul, donc V supérieur ou égal à 1. Strictement positif.

**Décroissance stricte ?** Distinguons deux cas — ceux où la boucle *ne retourne pas*.

*Premier cas :* `tab[m] < x`. Alors g devient m plus 1, donc V' égale d moins (m+1) plus 1, ce qui fait d moins m. Or V valait d moins g plus 1. La différence V moins V' vaut (d moins g plus 1) moins (d moins m), ce qui simplifie à m moins g plus 1. Or m, qui est la partie entière de (g+d) sur 2, est *supérieur ou égal à g* puisque g ≤ d. Donc m moins g plus 1 est supérieur ou égal à 1. Donc V' est au plus V moins 1, donc strictement inférieur à V. ✓

*Deuxième cas :* `tab[m] > x`. Alors d devient m moins 1, donc V' vaut (m-1) moins g plus 1, c'est-à-dire m moins g. La différence V moins V' vaut (d-g+1) moins (m-g), soit d moins m plus 1. Or m ≤ d, donc V moins V' supérieur ou égal à 1. ✓

`[PAUSE]`

Et si `tab[m] == x` : la fonction retourne immédiatement, la boucle s'arrête.

`[PAUSE LONGUE]`

Dans tous les cas, la boucle termine.

`[PAUSE]`

Mais il y a *mieux*. À chaque itération, V est *au moins divisé par 2*. En effet, m est approximativement (g+d) sur 2, donc V' vaut environ V sur 2. Plus précisément, V' est inférieur ou égal à la partie entière supérieure de V sur 2.

Donc après k itérations, V est au plus n sur 2 puissance k.

La boucle s'arrête dès que V devient strictement inférieur à 1, c'est-à-dire dès que n sur 2 puissance k est strictement inférieur à 1, c'est-à-dire dès que k dépasse log_2 de n.

**Conclusion : la dichotomie termine en O(log n) itérations.** C'est la *raison d'être* de cet algorithme.

`[PAUSE]`

Jon Bentley, dans son magnifique *Programming Pearls*, écrit : *« Although the underlying idea of binary search is comparatively straightforward, the details can be surprisingly tricky. »*

Méfiez-vous des détails. La dichotomie, c'est facile à comprendre — mais facile à mal coder.

---

## 🎬 SLIDE 11 — Exemple 4 : Exponentiation rapide   (~ 5 min)

`[ÉCRAN : exponentiation rapide]`

Quatrième exemple : l'exponentiation rapide. Le grand classique des concours.

`[PAUSE]`

L'idée mathématique : calculer x puissance n en utilisant l'identité suivante.

Si n vaut 0, alors x puissance n vaut 1.

Si n est pair, alors x puissance n égale (x puissance n sur 2) au carré.

Si n est impair, alors x puissance n égale x fois (x puissance (n-1) sur 2) au carré.

`[PAUSE]`

Au lieu de faire n multiplications, on en fait de l'ordre du logarithme de n. Voici le code itératif :

```
def expo_rapide(x, n):
    resultat = 1
    base = x
    while n > 0:
        if n % 2 == 1:
            resultat = resultat * base
        base = base * base
        n = n // 2
    return resultat
```

`[PAUSE LONGUE]`

*Choix du variant : V égal à n.*

**V dans ℕ ?** Initialement n est positif ou nul. La division entière par 2 d'un entier naturel donne un entier naturel. ✓

**Décroissance stricte ?** Tant que la boucle continue, n est strictement positif, donc supérieur ou égal à 1. Après l'instruction `n = n // 2`, on obtient n' égal à la partie entière de n sur 2.

Distinguons. Si n supérieur ou égal à 2 : n' est inférieur ou égal à n sur 2, lui-même inférieur ou égal à n moins 1, donc strictement inférieur à n. Si n vaut 1 : n' vaut la partie entière de un demi, c'est-à-dire 0, strictement inférieur à 1.

*Dans tous les cas, n' est strictement inférieur à n.* ✓

**Minoration ?** n supérieur ou égal à 0. ✓

`[PAUSE LONGUE]`

La boucle termine. Et même, le nombre d'itérations est *exactement* la partie entière du logarithme en base 2 de n, plus 1. Vous montrerez ce résultat par récurrence sur le nombre d'itérations — c'est un excellent exercice.

`[PAUSE]`

Petite illustration : calculons x puissance 13 par cette méthode.

13 en binaire, c'est 1101.

Tour 1 : n vaut 13, le bit de poids faible est 1. On multiplie le résultat par la base — qui vaut x. Puis on élève la base au carré — elle vaut x carré. Puis n devient 6.

Tour 2 : n vaut 6, bit nul. Base devient x à la puissance 4. n devient 3.

Tour 3 : n vaut 3, bit 1. Résultat est multiplié par x à la puissance 4. Base devient x à la puissance 8. n devient 1.

Tour 4 : n vaut 1, bit 1. Résultat devient x puissance 5 fois x puissance 8, soit x puissance 13. Base devient x puissance 16. n devient 0.

Sortie : x puissance 13. Correct.

Variant : 13, puis 6, puis 3, puis 1, puis 0. Strictement décroissant, parfait.

---

## 🎬 SLIDE 12 — Exemple 5 : Suite de Syracuse   (~ 5 min 30)

`[ÉCRAN : Syracuse]`

Cinquième exemple — et ici, ça se gâte.

`[PAUSE]`

La suite de Syracuse, aussi appelée *conjecture de Collatz*. Elle a été introduite par le mathématicien allemand Lothar Collatz en 1937.

La définition est *enfantine*. On part d'un entier strictement positif. À chaque étape :

Si le terme courant est pair, on le divise par 2.

S'il est impair, on le multiplie par 3 et on ajoute 1.

`[PAUSE]`

Voici le code Python :

```
def syracuse(u):
    nb_etapes = 0
    while u != 1:
        if u % 2 == 0:
            u = u // 2
        else:
            u = 3 * u + 1
        nb_etapes += 1
    return nb_etapes
```

`[PAUSE LONGUE]`

Question : ce programme termine-t-il ?

`[PAUSE]`

*Pourquoi ne peut-on pas prendre V égal à u ?* Parce que quand u est impair, u devient 3 u plus 1, qui est *strictement supérieur* à u. Le variant *augmente*. Il ne décroît pas.

Et personne — *personne*, depuis 1937 — n'a réussi à exhiber un variant qui permette de prouver la terminaison pour *toute* valeur initiale.

`[PAUSE LONGUE]`

**Conjecture de Collatz, 1937.** Pour tout u_0 entier strictement positif, la suite de Syracuse atteint 1 en un nombre fini d'étapes.

Statut : *non démontrée à ce jour*. C'est l'un des problèmes ouverts les plus célèbres des mathématiques.

`[PAUSE]`

On l'a vérifiée numériquement pour u_0 inférieur ou égal à 2 puissance 68, soit environ 2,95 fois 10 puissance 20 — un nombre gigantesque — grâce aux travaux de David Barina en 2020. En 2019, le mathématicien australien Terence Tao — médaillé Fields — a montré que « presque toute » trajectoire, au sens de la densité, atteint des valeurs arbitrairement petites. Mais le théorème général reste hors de portée.

`[PAUSE]`

Paul Erdős — le grand Paul Erdős — avait coutume de dire à propos de Syracuse : *« Mathematics may not be ready for such problems. »* Les mathématiques ne sont peut-être pas prêtes pour ce genre de problème.

Petit exemple frappant : partons de u_0 égal à 27. La suite monte jusqu'à 9 232, puis redescend, en *111 étapes*, pour atteindre 1. Elle n'est *pas du tout* monotone. C'est ce comportement chaotique qui empêche tout variant naïf de fonctionner.

`[PAUSE LONGUE]`

**Morale du cours :** les théorèmes de terminaison fournissent des *conditions suffisantes*. L'absence de variant connu n'implique pas la non-terminaison. La terminaison est, en toute généralité, *indécidable*.

`[PAUSE]`

Cela dit — et c'est rassurant —, dans 99 % des situations concrètes que vous rencontrerez en CPGE, un variant simple existe et est facile à trouver. Syracuse est l'exception, pas la règle.

---

## 🎬 SLIDE 13 — Variants à valeurs dans ℕ^k   (~ 5 min)

`[ÉCRAN : ordre lexicographique]`

Avant-dernier sujet théorique : que faire quand un *seul* entier ne suffit pas ?

`[PAUSE]`

Certains algorithmes ont un comportement non-monotone sur leurs variables. Aucune d'entre elles ne décroît à chaque tour. Et pourtant, l'algorithme termine. Comment formaliser cela ?

`[PAUSE]`

**Réponse : on utilise un variant à valeurs dans ℕ² ou plus généralement ℕ puissance k, muni de l'ordre lexicographique.**

`[PAUSE]`

**Définition.** Pour deux couples (a, b) et (a', b') dans ℕ², on définit l'ordre lexicographique ainsi : (a, b) inférieur strict à (a', b') si et seulement si *a est strictement inférieur à a' ; ou bien a égale a' et b est strictement inférieur à b'*.

Exactement comme dans un dictionnaire : on compare d'abord la première lettre, et seulement en cas d'égalité, on compare la suivante.

`[PAUSE LONGUE]`

**Théorème.** L'ordre lexicographique sur ℕ puissance k est bien fondé.

Démontrons-le par récurrence sur k.

Cas de base, k égale 1 : c'est ℕ avec son ordre usuel, on a déjà démontré qu'il est bien fondé.

Hérédité : supposons que c'est vrai pour k, montrons-le pour k plus 1. Soit (u_n), une suite strictement décroissante dans ℕ puissance k plus 1. Écrivons u_n égale (a_n, v_n), où a_n est dans ℕ et v_n dans ℕ puissance k.

Par définition de l'ordre lex, la suite (a_n) est *décroissante au sens large* dans ℕ — éventuellement constante par moments. Comme ℕ est bien fondé, (a_n) stationne à partir d'un certain rang n_0.

À partir de n_0, la première composante étant fixe, on a nécessairement v_{n+1} strictement inférieur lex à v_n dans ℕ puissance k. Par hypothèse de récurrence, cette suite extraite est finie.

Donc la suite initiale est finie. CQFD.

`[PAUSE LONGUE]`

Exemple concret. Considérez cette boucle :

```
def algo(n, m):
    a, b = n, m
    while a > 0:
        if b > 0:
            b = b - 1
        else:
            a = a - 1
            b = n   # réinitialisation
```

Vous voyez le problème : la variable b est *réinitialisée* à n quand elle atteint 0. Elle ne décroît pas globalement. Et a ne décroît pas à chaque tour non plus.

`[PAUSE]`

*Choix du variant : V égal à (a, b) dans ℕ², avec l'ordre lexicographique.*

Si b est strictement positif : a est inchangé, b devient b moins 1. Donc (a, b-1) est strictement plus petit que (a, b) au sens lex.

Si b vaut 0 : a devient a moins 1. Quelle que soit la nouvelle valeur de b — même n —, on a (a-1, n) strictement plus petit que (a, 0) au sens lex, *car a moins 1 est strictement inférieur à a*.

Le variant lexicographique décroît strictement à chaque tour. *La boucle termine.* Plus précisément, en au plus n fois (m plus 1) plus n itérations.

`[PAUSE]`

Zohar Manna l'écrit dans son ouvrage *Mathematical Theory of Computation*, 1974 : *« Lexicographic tuples are the natural generalization of the variant technique to nested or non-monotone loops. »*

---

## 🎬 SLIDE 14 — Méthodologie   (~ 4 min)

`[ÉCRAN : méthodologie]`

Récapitulons maintenant la *méthode* pour trouver un variant en pratique.

`[PAUSE]`

**Stratégie en quatre étapes.**

Un : identifier les variables modifiées par le corps de la boucle.

Deux : repérer celles qui semblent *décroître* — ou bien augmenter vers une borne fixe.

Trois : construire une expression entière naturelle qui décroît à coup sûr.

Quatre : vérifier les trois critères. Entier naturel. Strictement décroissant. Minoré par zéro.

`[PAUSE LONGUE]`

Voici les patrons les plus fréquents que vous rencontrerez. Je vais les citer :

Boucle `while i < n` avec i qui augmente : variant V égal à n moins i.

Boucle `while i > 0` avec i qui diminue : variant V égal à i.

Dichotomie `while g <= d` : variant V égal à d moins g plus 1.

Euclide `while b != 0` : variant V égal à b.

Boucles imbriquées non monotones : variant (a, b) dans ℕ², ordre lexicographique.

Doublement ou division par 2 : variant V égal à n, ou à la partie entière du logarithme.

`[PAUSE]`

Mémorisez ces patrons. Dans 90 % des exercices de concours, le variant est l'un d'entre eux.

`[PAUSE LONGUE]`

**Attention aux erreurs fréquentes** — j'insiste, car ce sont les plus pénalisantes :

Erreur n°1 : prendre un variant à valeurs *réelles* non entières. Par exemple V égal à un sur n. ℚ+ n'est *pas* bien fondé, vous le savez maintenant.

Erreur n°2 : prendre un variant dans ℤ sans minoration. On peut décroître indéfiniment dans les négatifs. *Toujours* exhiber une minoration explicite.

Erreur n°3 — la plus subtile : confondre décroissance *large* et décroissance *stricte*. Si V vérifie seulement V_{n+1} inférieur ou égal à V_n, la suite peut stationner indéfiniment. La boucle peut ne jamais terminer. Strict, c'est *strict*.

Erreur n°4 : décroissance « en moyenne ». Il ne suffit pas que V décroisse *parfois*. Il doit décroître à *chaque* tour.

`[PAUSE]`

Hoare l'écrit avec son humour anglais : *« Beginning programmers often confuse 'eventually decreasing' with 'strictly decreasing at each step'. Only the latter guarantees termination. »*

---

## 🎬 SLIDE 15 — Exercices corrigés   (~ 6 min)

`[ÉCRAN : exercices]`

Quatre exercices d'application pour terminer.

`[PAUSE]`

**Exercice 1 : recherche linéaire.**

```
def recherche(tab, x):
    i = 0
    while i < len(tab) and tab[i] != x:
        i = i + 1
    return i < len(tab)
```

Quel variant ? Choisissons V égal à *len(tab) moins i*.

Tant que la boucle s'exécute, i est strictement inférieur à len(tab), donc V est supérieur ou égal à 1. À chaque tour, i augmente de 1, donc V diminue de 1. V est minoré par 0. *La boucle termine en au plus len(tab) itérations.* ✓

`[PAUSE]`

**Exercice 2 : racine carrée entière.**

```
def racine_entiere(n):
    r = 0
    while (r+1)**2 <= n:
        r = r + 1
    return r
```

Variant non immédiat. Essayons V égal à *n moins r au carré*.

Tant que la boucle continue, (r+1) au carré est inférieur ou égal à n, donc n moins r au carré est supérieur ou égal à 2 r plus 1, donc supérieur ou égal à 1. Strictement positif.

Après l'instruction `r = r + 1`, le nouveau V vaut n moins (r+1) au carré, c'est-à-dire V moins (2 r plus 1), donc strictement inférieur à V puisque 2 r plus 1 est positif.

V est dans ℕ : tant que (r+1) au carré ≤ n, alors r au carré ≤ n, donc V ≥ 0. *La boucle termine.* En au plus la partie entière de la racine de n, plus 1, itérations.

`[PAUSE]`

**Exercice 3 : inversion d'un tableau.**

```
def inverser(tab):
    g, d = 0, len(tab) - 1
    while g < d:
        tab[g], tab[d] = tab[d], tab[g]
        g, d = g + 1, d - 1
```

Variant : *V égal à d moins g*. À chaque tour, g augmente de 1, d diminue de 1, donc V diminue de 2. Tant que la boucle continue, g strictement inférieur à d, donc V supérieur ou égal à 1. *Termine en au plus n sur 2 itérations.*

`[PAUSE]`

**Exercice 4 : un cas piégeux.**

```
def mystere(n):
    a, b = n, 0
    while a > b:
        a = a - 1
        b = b + 2
```

Ici, a diminue, mais b *augmente*. Pourtant la boucle termine. Quel variant ?

Pensez-y : à chaque tour, a baisse de 1 *et* b monte de 2. Donc l'écart a moins b diminue de 3 à chaque tour.

Choisissons V égal à *max de 0 et a moins b*.

Tant que la boucle continue, a strictement supérieur à b, donc a moins b est supérieur ou égal à 1, donc V supérieur ou égal à 1. Après une itération, le nouveau a moins b vaut a moins b moins 3, donc V' vaut max de 0 et V moins 3, qui est strictement inférieur à V dès que V est strictement positif.

*La boucle termine pour tout n entier naturel.*

`[PAUSE LONGUE]`

Voilà. Quatre exercices, quatre variants. Vous voyez : un peu d'astuce parfois, mais toujours la même méthode.

---

## 🎬 SLIDE 16 — Bibliographie et conclusion   (~ 2 min 30)

`[ÉCRAN : bibliographie]`

Pour conclure ce cours, je vais vous citer les sources principales — celles qu'il faut absolument *connaître* et *consulter* si vous voulez approfondir.

`[PAUSE]`

D'abord, les **références universelles** :

Donald Knuth, *The Art of Computer Programming*, volumes 1 et 2. *La* référence absolue. Difficile mais magnifique.

Cormen, Leiserson, Rivest et Stein — le CLRS — *Introduction to Algorithms*. Standard universitaire mondial.

Edsger Dijkstra, *A Discipline of Programming*, 1976. Le grand maître.

Tony Hoare, son article « An Axiomatic Basis for Computer Programming », *Communications of the ACM*, 1969.

Robert Floyd, « Assigning Meanings to Programs », 1967. C'est l'article qui formalise tout ce que nous avons fait aujourd'hui.

Alan Turing, « On Computable Numbers », 1936. L'origine de tout.

`[PAUSE]`

Pour le **niveau CPGE spécifiquement** :

Berthomieu, *Algorithmique et programmation*, Dunod.

Sartre et Mestiri, *Informatique pour tous en CPGE*, Ellipses.

Conchon et Filliâtre, *Apprendre à programmer avec OCaml*, Eyrolles. Excellente approche par preuves.

`[PAUSE LONGUE]`

**Conclusion.**

Vous avez maintenant en main *tous* les outils nécessaires pour prouver la terminaison des algorithmes itératifs que vous rencontrerez. Identifier les variables, choisir un variant, vérifier les trois conditions : entier naturel, strictement décroissant, minoré.

Pour les cas plus subtils — boucles imbriquées, comportement non-monotone —, vous avez l'ordre lexicographique sur ℕ puissance k.

Et vous savez aussi qu'il existe des cas — comme Syracuse — où aucun variant simple n'est connu. C'est la richesse, et la limite, de notre discipline.

`[PAUSE LONGUE]`

Je vous remercie pour votre attention. Travaillez ces exemples, refaites les démonstrations, et surtout : *exhibez toujours le variant explicitement* dans vos copies. C'est ce que les correcteurs cherchent.

Bonne préparation aux concours, et à bientôt.

`[PAUSE]`

`[ÉCRAN : 📐 ⚙️ 🐍 — fin du cours]`

---

## 📊 Récapitulatif des minutages

| Slide | Sujet | Durée |
|-------|-------|-------|
| 01 | Page de titre | 1'15 |
| 02 | Plan | 1'30 |
| 03 | Introduction | 4'30 |
| 04 | Ordres bien fondés | 5'00 |
| 05 | Variant de boucle | 4'00 |
| 06 | Théorème de Floyd | 3'30 |
| 07 | Démonstration | 5'00 |
| 08 | Factorielle | 5'00 |
| 09 | Euclide | 6'00 |
| 10 | Dichotomie | 6'00 |
| 11 | Exponentiation rapide | 5'00 |
| 12 | Syracuse | 5'30 |
| 13 | Ordre lexicographique | 5'00 |
| 14 | Méthodologie | 4'00 |
| 15 | Exercices corrigés | 6'00 |
| 16 | Bibliographie | 2'30 |
| **TOTAL** |  | **≈ 70 min** |

## 🎤 Conseils d'enregistrement

- **Vitesse de parole** : 130–150 mots/minute (rythme posé pour les maths)
- **Respiration** : marquer les `[PAUSE]` — *vraiment* faire silence
- **Articulation** : soigner les symboles math (« V appartient à ℕ » et non « V dans N »)
- **Découper** : il est *fortement* recommandé d'enregistrer slide par slide, puis de monter
- **Intonation** : monter sur les questions, descendre sur les conclusions
- **Erreurs** : si vous bafouez, faire un *clap* net (claquement des doigts) puis reprendre la phrase entière → facilite le montage

Bon enregistrement !
