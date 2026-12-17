# DNB Générale — Mathématiques (décembre) 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3e1139b04b0c8100d8d60c7b3017d516f37542ee#diff-817600113eb037c73c57feff5bc4272252c612a84b9d8ec4c320cd2bcae0a4ee) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2025 — sujet de décembre 2025 (code 25GENMATNC1, durée 2 h 00, 100 points, 8 pages, annexes des pages 7 et 8 à rendre avec la copie). L'usage de la calculatrice avec mode examen activé est autorisé (calculatrice sans mémoire « type collège » également autorisée) ; l'utilisation du dictionnaire est interdite. Le sujet comporte **six exercices indépendants**, que le candidat peut traiter dans l'ordre de son choix :

- **Exercice 1 — QCM (15 points)** : cinq questions à choix multiples, une seule réponse exacte par question, aucune justification demandée : nombre premier, aire d'une figure, fonction affine, vitesse moyenne arrondie à la centaine, pourcentage d'un effectif ;
- **Exercice 2 — Cerf-volant (20 points)** : trigonométrie dans un triangle rectangle (angle de 30°), altitude du cerf-volant (théorème de Pythagore), conversion de vitesse (nœuds → m/s → km/h) et comparaison à un seuil de sécurité ;
- **Exercice 3 — Programmes de calcul (16 points)** : deux programmes de calcul, vérification sur l'exemple 2, expressions littérales $f(x)$ et $g(x)$, antécédent d'une image, équation $f(x) = g(x)$ ;
- **Exercice 4 — Jeu de hasard (13 points)** : probabilité de tirage d'une bille dans une urne, comparaison de deux probabilités, dénombrement de l'univers d'une expérience à deux épreuves (bille puis dé) ;
- **Exercice 5 — Géométrie (20 points)** : triangles semblables et parallélisme (angles correspondants), proportionnalité des côtés homologues, agrandissement et aires (coefficient $k^2$), construction en vraie grandeur sur l'annexe 1 ;
- **Exercice 6 — Scratch (16 points)** : association de scripts par blocs à des figures tracées, complétion d'un script sur l'annexe 2.

**Notions du programme mobilisées** : divisibilité et nombres premiers ; aires de figures usuelles ; fonctions affines ; vitesse moyenne et arrondis ; pourcentage ; trigonométrie (sinus, cosinus, tangente) dans le triangle rectangle ; théorème de Pythagore ; calcul littéral et équations du premier degré ; probabilités (équiprobabilité, univers d'une expérience aléatoire) ; triangles semblables, angles correspondants et alternes-internes, théorème de Thalès, agrandissement-réduction (longueurs × $k$, aires × $k^2$) ; lecture et exécution pas à pas de scripts de type Scratch.

**Difficulté et gestion du temps** : 2 h pour 100 points répartis sur 6 exercices, soit environ 20 minutes par exercice en moyenne. L'exercice 1 (QCM) se traite sans rédaction : on enchaîne. Les exercices 3 et 4 rapportent des points sûrs et rapides (calculs courts, pas de rédaction lourde). L'exercice 2 enchaîne trois calculs indépendants qui ne se réutilisent pas. L'exercice 5 demande de la rigueur dans la rédaction de la preuve de parallélisme (Q1) et du soin pour la construction (Q4, annexe à rendre). **Questions abordables à ne pas laisser passer** : tout le QCM, les Q1a à Q3b de l'exercice 3, les trois questions de l'exercice 4, les Q1 à Q3 de l'exercice 5, la Q3 de l'exercice 2.

## Exercice 1 — QCM (15 points)

**Rappel de cours** : un nombre premier est un entier naturel supérieur à 1 qui admet exactement deux diviseurs distincts, 1 et lui-même ; pour tester si $n$ est premier, on essaie de le diviser par les nombres premiers inférieurs ou égaux à $\sqrt{n}$. Critères rapides de divisibilité : par 2 (dernier chiffre pair), par 3 (somme des chiffres divisible par 3), par 5 (dernier chiffre 0 ou 5).

L'aire d'un rectangle vaut $L \times \ell$, celle d'un triangle $\frac{\text{base} \times \text{hauteur}}{2}$. Une fonction affine est de la forme $x \mapsto ax + b$. La vitesse moyenne vaut $v = \frac{d}{t}$. Un pourcentage se traduit par une multiplication par $\frac{t}{100}$.

### Q1
> [!INDICATION]
> Quels critères de divisibilité évidents (2, 3, 5) éliminent rapidement deux des trois nombres proposés ?

> [!INDICATION]
> Pour le nombre restant, jusqu'où faut-il chercher des diviseurs pour conclure qu'il est premier ?

#### Solution

- 687 : la somme de ses chiffres vaut 6 + 8 + 7 = 21, divisible par 3, donc 687 est divisible par 3 :

$$687 = 3 \times 229$$

687 n'est pas premier.
- 935 se termine par 5, donc 935 est divisible par 5 :

$$
\begin{aligned}
935 &= 5 \times 187 \\
&= 5 \times 11 \times 17
\end{aligned}
$$

935 n'est pas premier.
- 719 : on a $\sqrt{719} \approx 26{,}8$, donc il suffit de tester les nombres premiers inférieurs ou égaux à 26 : 2, 3, 5, 7, 11, 13, 17, 19, 23. 719 est impair (non divisible par 2), la somme de ses chiffres vaut 17 (non divisible par 3), il ne se termine ni par 0 ni par 5. Les divisions par les autres nombres premiers de la liste donnent toutes un reste non nul.

$$
\begin{aligned}
719 &= 7 \times 102 + 5 \\
719 &= 11 \times 65 + 4 \\
719 &= 13 \times 55 + 4 \\
719 &= 17 \times 42 + 5 \\
719 &= 19 \times 37 + 16 \\
719 &= 23 \times 31 + 6
\end{aligned}
$$

$$\boxed{719 \text{ est premier}}$$

**Réponse A.**

> [!METHODE]
> Pour tester si un entier $n>1$ est premier, il suffit de chercher un diviseur premier inférieur ou égal à $\sqrt n$. En effet, si $n$ est le produit de deux entiers supérieurs à 1, l'un d'eux au moins est inférieur ou égal à $\sqrt n$ et possède un diviseur premier.

### Q2
> [!INDICATION]
> Comment obtenir l'aire d'une figure qui n'est ni un rectangle ni un triangle ?

> [!INDICATION]
> Compléter la figure en un grand rectangle. Quelle longueur le double trait indique-t-il sur le bord vertical du rectangle manquant ?

#### Solution

Le grand rectangle mesure 7 cm sur 5 cm. Les deux segments marqués du même double trait ont la même longueur. Le rectangle manquant en bas à gauche a donc pour hauteur 2 cm et pour largeur $7-2=5$ cm.

$$
\begin{aligned}
\mathcal{A} &= 7 \times 5 - 5 \times 2 \\
&= \boxed{25\ \text{cm}^2}
\end{aligned}
$$

**Réponse C.**

> [!PIEGE]
> Ne pas confondre aire et périmètre, et ne pas oublier que l'unité d'aire est le cm² (un carré de 1 cm de côté a une aire de 1 cm²).

### Q3
> [!INDICATION]
> Quelle est la forme générale de l'expression d'une fonction affine ?

> [!INDICATION]
> Développer et réduire les expressions si nécessaire. Laquelle peut s'écrire $ax+b$ avec deux nombres fixes $a$ et $b$ ?

#### Solution

Une fonction affine est une fonction de la forme $x \mapsto ax + b$.

- $f(x) = 3(x+1) = 3x + 3$ : de la forme $ax + b$ avec $a = 3$ et $b = 3$, donc $f$ est affine ;
- $g(x) = \frac{5}{x} + 1$ : fait intervenir $\frac{1}{x}$, donc $g$ n'est pas affine ;
- $h(x) = x^2 + 1$ : fait intervenir $x^2$, donc $h$ n'est pas affine.

**Réponse A** ($f$).

> [!METHODE]
> Fonction affine ⇔ expression développable sous la forme $ax + b$ ; si de plus $b = 0$, la fonction est linéaire ($x \mapsto ax$).

### Q4
> [!INDICATION]
> Quelle est la formule de la vitesse moyenne ? Ne pas oublier l'arrondi demandé : à la centaine de km/h.

> [!INDICATION]
> Après le calcul de $v = \frac{6\,980}{9}$, entre quelles deux centaines se trouve la valeur obtenue ? Quelle est la centaine la plus proche ?

#### Solution

La vitesse moyenne est le quotient de la distance parcourue par la durée du trajet :

$$
\begin{aligned}
v &= \frac{6\,980}{9} \\
&\approx 775{,}6\ \text{km/h}
\end{aligned}
$$

Arrondie à la centaine de km/h la plus proche (775,6 est plus proche de 800 que de 700) :

$$\boxed{v \approx 800\ \text{km/h}}$$

**Réponse B.**

> [!PIEGE]
> Pour arrondir 775,6 à la centaine, on choisit la plus proche des deux centaines qui l'encadrent. Une simple troncature donnerait 700 km/h.

### Q5
> [!INDICATION]
> « 60 % des 730 élèves sont des filles » : quel calcul poser ? (Penser à $\frac{60}{100} \times 730$.)

#### Solution

60 % des 730 élèves sont des filles :

$$
\begin{aligned}
N &= \frac{60}{100} \times 730 \\
&= 0{,}6 \times 730 \\
&= \boxed{438}
\end{aligned}
$$

**Réponse A.**

> [!PIEGE]
> Le calcul $730 - 60 = 670$ confond un pourcentage et un nombre d'élèves. Les 40 % restants représentent $730 - 438 = 292$ élèves.

## Exercice 2 — Cerf-volant (20 points)

**Rappel de cours** : dans un triangle rectangle, pour un angle aigu $\theta$ : $\sin\theta = \frac{\text{côté opposé}}{\text{hypoténuse}}$, $\cos\theta = \frac{\text{côté adjacent}}{\text{hypoténuse}}$, $\tan\theta = \frac{\text{côté opposé}}{\text{côté adjacent}}$.

Valeurs usuelles : $\tan 30° = \frac{1}{\sqrt{3}}$, $\sin 30° = \frac{1}{2}$, $\cos 30° = \frac{\sqrt{3}}{2}$.

Théorème de Pythagore : dans un triangle rectangle d'hypoténuse $h$ et de côtés $a$, $b$ : $a^2 + b^2 = h^2$.

Conversions : $1\ \text{nœud} = 0{,}514\ \text{m/s}$ et $1\ \text{m/s} = 3{,}6\ \text{km/h}$ (car 1 h = 3 600 s et 1 km = 1 000 m).

### Q1
> [!INDICATION]
> Que vaut ED sachant que CD = 40 cm et ED = EC ? (E est le milieu de [CD].)

> [!INDICATION]
> Dans le triangle BED rectangle en E, quel rapport trigonométrique relie l'angle $\widehat{EBD} = 30°$, le côté opposé ED et le côté adjacent BE ?

#### Solution

Sur la figure, E appartient au segment [CD]. Comme ED = EC, E est le milieu de [CD]. On sait que CD = 40 cm.

$$
\begin{aligned}
ED &= \frac{CD}{2} \\
&= \frac{40}{2}\ \text{cm} \\
&= 20\ \text{cm}
\end{aligned}
$$

Le triangle BED est rectangle en E ($\widehat{DEB} = 90°$). Par rapport à l'angle $\widehat{EBD} = 30°$, le côté [ED] est le côté opposé et le côté [BE] le côté adjacent, donc :

$$\tan(30°) = \frac{ED}{BE}$$

$$
\begin{aligned}
BE &= \frac{ED}{\tan(30^\circ)} \\
&= \frac{20}{\tan(30^\circ)}\ \text{cm} \\
&= 20\sqrt{3}\ \text{cm} \\
&\approx 34{,}64\ \text{cm}
\end{aligned}
$$

$$\boxed{BE \approx 346\ \text{mm}}$$

(20√3 cm ≈ 34,64 cm = 346,4 mm, soit 346 mm arrondi au millimètre.)

> [!METHODE]
> Dans un triangle rectangle, dès qu'un angle aigu et un côté sont connus, choisir sin, cos ou tan selon la position du côté cherché (opposé, adjacent, hypoténuse). Ici tan relie les deux côtés de l'angle droit.

> [!PIEGE]
> Ne pas confondre $\tan 30° = \frac{1}{\sqrt{3}}$ avec $\sin 30° = \frac{1}{2}$ : écrire d'abord le rapport, puis inverser.

### Q2
> [!INDICATION]
> Quelle figure géométrique reconnaissez-vous dans la situation : piquet S au sol, point T à la verticale sous le cerf-volant H ?

> [!INDICATION]
> Lire les longueurs de la corde et du segment au sol sur le schéma. Quel côté est l'hypoténuse ?

#### Solution

Le schéma indique que le triangle SHT est rectangle en T, avec $SH = 20{,}50$ m et $ST = 7{,}60$ m. D'après le théorème de Pythagore,

$$SH^2 = ST^2 + HT^2$$

On en déduit, en mètres,

$$
\begin{aligned}
HT &= \sqrt{SH^2 - ST^2} \\
&= \sqrt{20{,}50^2 - 7{,}60^2} \\
&= \sqrt{362{,}49} \\
&\approx 19{,}04.
\end{aligned}
$$

L'altitude arrondie au mètre est donc $\boxed{HT \approx 19\ \text{m}}$.

> [!PIEGE]
> Dans le triangle SHT rectangle en T, c'est [SH] (la corde) qui est l'hypoténuse, pas [HT] : on écrit $HT = \sqrt{SH^2 - ST^2}$, jamais $HT = \sqrt{ST^2 - SH^2}$.

### Q3
> [!INDICATION]
> Convertir 15 nœuds en m/s avec le taux donné, puis convertir ce résultat en km/h.

> [!INDICATION]
> Comparer la vitesse obtenue au seuil de 20 km/h et conclure.

#### Solution

Convertissons la vitesse maximale annoncée, 15 nœuds, en m/s.

$$
\begin{aligned}
v_{\max} &= 15 \times 0{,}514 \\
&= 7{,}71\ \text{m/s}
\end{aligned}
$$

En km/h, on utilise $1\ \text{m/s} = 3{,}6\ \text{km/h}$.

$$
\begin{aligned}
v_{\max} &= 7{,}71 \times 3{,}6\ \text{km/h} \\
&= 27{,}756\ \text{km/h} \\
&\approx 27{,}8\ \text{km/h}
\end{aligned}
$$

Or il est conseillé de ne pas utiliser le cerf-volant lorsque le vent dépasse 20 km/h :

$$27{,}8 > 20$$

**Non, la prévision ne garantit pas un vol sans risque.** Le vent peut dépasser le seuil conseillé tout en restant inférieur à 15 nœuds.

> [!METHODE]
> Conversion d'unités de vitesse : $1\ \text{m/s} = \frac{3\,600}{1\,000}\ \text{km/h} = 3{,}6\ \text{km/h}$. On peut aussi comparer en m/s : 20 km/h = $\frac{20}{3{,}6} \approx 5{,}6$ m/s, et 7,71 > 5,6.

## Exercice 3 — Programmes de calcul (16 points)

**Rappel de cours** : un programme de calcul définit une fonction du nombre de départ $x$ : on applique les opérations dans l'ordre annoncé.

Un antécédent d'un nombre $y$ par une fonction $f$ est un nombre $x$ tel que $f(x) = y$. On trouve tous les antécédents en résolvant cette équation.

Deux programmes donnent le même résultat pour un nombre $x$ quand $f(x) = g(x)$.

### Q1a
> [!INDICATION]
> Exécuter le programme A dans l'ordre de ses étapes, avec le nombre 2 : que vaut le résultat intermédiaire après « ajouter 4 » ?

#### Solution

Avec le nombre 2, le programme A calcule successivement 2 + 4 = 6, puis 6 × 3 :

$$
\begin{aligned}
(2 + 4) \times 3 &= 6 \times 3 \\
&= \boxed{18}
\end{aligned}
$$

On obtient bien 18 avec le programme A.

### Q1b
> [!INDICATION]
> Exécuter le programme B étape par étape avec 2. Attention à la dernière étape : on soustrait le nombre de départ, pas 3.

#### Solution

Avec le nombre 2, le programme B calcule successivement :

$$2 \times 5 = 10$$

$$10 - 3 = 7$$

$$7 - 2 = \boxed{5}$$

On obtient bien 5 avec le programme B.

> [!PIEGE]
> Dans le programme B, la dernière opération est « soustraire le nombre de départ » : $5 \times 2 - 3 - 2 = 5$, et non $5 \times 2 - 3 - 3 = 4$.

### Q2a
> [!INDICATION]
> Écrire le résultat du programme A en fonction de $x$, sans oublier de distribuer le 3.

#### Solution

Soit $x$ le nombre choisi. Le programme A calcule $3(x + 4)$ :

$$
\begin{aligned}
f(x) &= 3(x + 4) \\
&= 3x + 12
\end{aligned}
$$

$$\boxed{f(x) = 3x + 12}$$

### Q2b
> [!INDICATION]
> L'antécédent de 27 est le nombre $x$ solution de $f(x) = 27$. Résoudre cette équation, puis vérifier en remplaçant.

#### Solution

On résout :

$$3x + 12 = 27$$

$$3x = 15$$

$$x = \boxed{5}$$

Vérification : $f(5) = 3 \times 5 + 12 = 27$. **L'antécédent de 27 par $f$ est 5.**

### Q3a
> [!INDICATION]
> Même démarche pour le programme B : écrire le résultat en fonction de $x$ et regrouper les termes en $x$.

#### Solution

Soit $x$ le nombre choisi. Le programme B calcule $5x - 3 - x$ :

$$
\begin{aligned}
g(x) &= 5x - 3 - x \\
&= \boxed{4x - 3}
\end{aligned}
$$

### Q3b
> [!INDICATION]
> On cherche $x$ tel que $g(x) = 2$ : résoudre l'équation, puis donner la valeur exacte (fraction) et la valeur décimale.

#### Solution

On résout :

$$4x - 3 = 2$$

$$4x = 5$$

$$
\begin{aligned}
x &= \frac{5}{4} \\
&= \boxed{1{,}25}
\end{aligned}
$$

**Il faut choisir 1,25 avec le programme B pour obtenir 2.**

### Q4
> [!INDICATION]
> « Même résultat avec les deux programmes » se traduit par une équation en $x$. L'écrire et la résoudre.

> [!INDICATION]
> Vérifier le nombre obtenu en exécutant les deux programmes avec ce nombre.

#### Solution

Hugo a trouvé le même résultat avec les deux programmes : on résout $f(x) = g(x)$ :

$$3x + 12 = 4x - 3$$

$$12 + 3 = 4x - 3x$$

$$x = \boxed{15}$$

Vérification : $f(15) = 3 \times 15 + 12 = 57$ et $g(15) = 4 \times 15 - 3 = 57$. **Hugo a choisi le nombre 15.**

> [!METHODE]
> « Trouver le nombre pour lequel deux programmes donnent le même résultat » = résoudre $f(x) = g(x)$ ; toujours vérifier en remplaçant.

## Exercice 4 — Jeu de hasard (13 points)

**Rappel de cours** : dans une situation d'équiprobabilité, la probabilité d'un événement vaut $\frac{\text{effectif favorable}}{\text{effectif total}}$. L'univers d'une expérience aléatoire est l'ensemble de toutes les issues possibles. Ici l'expérience comporte deux épreuves : le tirage d'une bille (trois couleurs de probabilités différentes) puis le lancer du dé de la couleur obtenue.

### Q1
> [!INDICATION]
> Compter les billes bleues et les billes au total dans la boîte, puis faire le quotient.

#### Solution

La boîte contient 15 + 10 + 5 = 30 billes. Elles sont indiscernables au toucher, donc chaque bille a la même probabilité d'être tirée. Cinq sont bleues.

$$
\begin{aligned}
P(\text{bille bleue}) &= \frac{5}{30} \\
&= \boxed{\frac{1}{6}}
\end{aligned}
$$

### Q2
> [!INDICATION]
> Pour chaque joueur, la probabilité de gagner ne dépend que du dé de la couleur tirée : combien de faces comporte ce dé, et combien de faces portent le numéro 1 ?

> [!INDICATION]
> Comparer les deux fractions obtenues (elles ont le même numérateur 1).

#### Solution

On suppose les dés équilibrés. Chacun possède une seule face numérotée 1.

- Amandine a tiré une bille verte : elle lance le dé vert à 6 faces (numérotées de 1 à 6), donc la probabilité qu'il affiche 1 est :

$$P(\text{Amandine gagne}) = \frac{1}{6}$$

- Alexis a tiré une bille rouge : il lance le dé rouge à 10 faces (numérotées de 0 à 9), donc la probabilité qu'il affiche 1 est :

$$P(\text{Alexis gagne}) = \frac{1}{10}$$

Les deux fractions ont pour numérateur 1 et leurs dénominateurs sont positifs. La plus grande est celle dont le dénominateur est le plus petit.

$$\frac{1}{6} > \frac{1}{10}$$

$$\boxed{\text{C'est Amandine qui a le plus de chance de gagner.}}$$

> [!PIEGE]
> Le dé rouge a 10 faces (0 à 9), pas 6 : la probabilité pour Alexis est $\frac{1}{10} = 0{,}1$, strictement inférieure à $\frac{1}{6} \approx 0{,}167$. Ne pas comparer le nombre de billes de chaque couleur (15 rouges contre 10 vertes), qui ne sert pas ici puisque la couleur est déjà tirée.

### Q3
> [!INDICATION]
> Une issue est un couple (couleur ; numéro du dé de cette couleur). Pour chaque couleur, quelles sont les valeurs possibles du numéro ?

> [!INDICATION]
> Dénombrer : 10 issues rouges, 6 vertes, 4 bleues. Écrire l'univers en extension.

#### Solution

L'univers comporte :

- 10 issues rouges : (R ; 0) à (R ; 9), car le dé rouge a 10 faces numérotées de 0 à 9 ;
- 6 issues vertes : (V ; 1) à (V ; 6), car le dé vert a 6 faces numérotées de 1 à 6 ;
- 4 issues bleues : (B ; 1) à (B ; 4), car le dé bleu a 4 faces numérotées de 1 à 4 ;

soit 20 issues au total :

$$
\boxed{
\mathcal{U} = \left\{
\begin{aligned}
&(R;0), (R;1), (R;2), (R;3), (R;4),\\
&(R;5), (R;6), (R;7), (R;8), (R;9),\\
&(V;1), (V;2), (V;3), (V;4), (V;5), (V;6),\\
&(B;1), (B;2), (B;3), (B;4)
\end{aligned}
\right\}
}
$$

> [!METHODE]
> Pour dénombrer l'univers d'une expérience à plusieurs épreuves : lister les choix possibles à chaque étape. Ici ce n'est pas un produit de 3 × 10, car le dé dépend de la couleur tirée : on somme les possibilités, $10 + 6 + 4 = 20$.

## Exercice 5 — Géométrie (20 points)

**Rappel de cours** : deux triangles ayant deux angles deux à deux égaux sont semblables ; les longueurs de leurs côtés homologues sont alors proportionnelles. Des angles correspondants (ou alternes-internes) formés par deux droites avec une sécante, et égaux, caractérisent des droites parallèles. Théorème de Thalès : dans le triangle ACD, si B appartient à [AC], E à [AD] et (BE) ∥ (CD), alors $\frac{AE}{AD} = \frac{AB}{AC} = \frac{BE}{CD}$. Lors d'un agrandissement de coefficient $k$, les longueurs sont multipliées par $k$ et les aires par $k^2$.

### Q1
> [!INDICATION]
> Sur la figure, B appartient à [AC] et E à [AD]. Quel angle les deux triangles ont-ils en commun ?

> [!INDICATION]
> Avec en plus les deux angles de 110°, que dire des triangles ABE et ACD ? Quels angles en résultent égaux, et que caractérisent-ils pour les droites (BE) et (CD) ?

#### Solution

D'après la figure, B est sur [AC] et E sur [AD]. Les angles $\widehat{BAE}$ et $\widehat{CAD}$ sont le même angle. De plus $\widehat{BEA} = \widehat{CDA} = 110°$. Les triangles ABE et ACD ont donc deux angles deux à deux égaux : ils sont semblables. En particulier, leurs troisièmes angles sont égaux :

$$\widehat{ABE} = \widehat{ACD}$$

Les angles $\widehat{ABE}$ et $\widehat{ACD}$, formés par les droites (BE) et (CD) avec la sécante (AC), sont des **angles correspondants** ; comme ils sont égaux, les droites (BE) et (CD) sont parallèles :

$$\boxed{(BE) \parallel (CD)}$$

> [!METHODE]
> Angles correspondants égaux (ou alternes-internes égaux) ⇒ droites parallèles : c'est la réciproque du « droites parallèles ⇒ angles égaux ».

### Q2
> [!INDICATION]
> Utiliser la proportionnalité des côtés homologues des triangles semblables : $\frac{BE}{CD} = \frac{AE}{AD}$ (c'est aussi le théorème de Thalès, puisque (BE) ∥ (CD)).

> [!INDICATION]
> Isoler CD et faire le calcul avec AE = 6, AD = 15, BE = 4.

#### Solution

Les triangles ABE et ACD sont semblables (Q1), donc :

$$\frac{BE}{CD} = \frac{AE}{AD}$$

$$
\begin{aligned}
CD &= BE \times \frac{AD}{AE} \\
&= 4 \times \frac{15}{6}\ \text{cm} \\
&= 4 \times 2{,}5\ \text{cm} \\
&= \boxed{10\ \text{cm}}
\end{aligned}
$$

### Q3
> [!INDICATION]
> Quel est le coefficient d'agrandissement $k$ qui permet de passer du triangle ABE au triangle ACD ? (Rapport des longueurs homologues.)

> [!INDICATION]
> Par quel nombre sont multipliées les aires dans un agrandissement de coefficient $k$ ?

#### Solution

Le triangle ACD est un agrandissement du triangle ABE, de coefficient :

$$
\begin{aligned}
k &= \frac{AD}{AE} \\
&= \frac{15}{6} \\
&= 2{,}5
\end{aligned}
$$

Lors d'un agrandissement de coefficient $k$, les aires sont multipliées par $k^2$ :

$$\mathcal{A}_{ACD} = 6{,}25 \times \mathcal{A}_{ABE}$$

Avec l'aire de 11,3 cm² **déjà arrondie** dans l'énoncé, le calcul donne

$$6{,}25 \times 11{,}3 = 70{,}625.$$

On en déduit une **estimation de 70,6 cm²** au dixième.

L'arrondi intermédiaire change ici le chiffre des dixièmes. Pour calculer l'aire sans cet arrondi, on appelle H le pied de la hauteur issue de C sur (AD). Comme $\widehat{CDA} = 110^\circ$, H est au-delà de D sur la demi-droite [AD) et $\widehat{CDH} = 180^\circ - 110^\circ = 70^\circ$.

Dans le triangle CDH rectangle en H, $CH = CD \times \sin(70^\circ)$. Avec $CD = 10$ cm (Q2) et $AD = 15$ cm, on obtient

$$
\begin{aligned}
\mathcal{A}_{ACD} &= \frac{AD \times CH}{2} \\
&= \frac{15 \times 10 \times \sin(70^\circ)}{2}\ \text{cm}^2 \\
&\approx 70{,}477\ \text{cm}^2.
\end{aligned}
$$

L'aire de la figure, arrondie seulement à la fin, vaut donc **70,5 cm²**.

> [!PIEGE]
> Les longueurs sont multipliées par $2{,}5$ et les aires par $2{,}5^2 = 6{,}25$. Ce facteur multiplie aussi l'écart dû à l'arrondi de l'aire du petit triangle.

### Q4
> [!INDICATION]
> Construire d'abord le triangle ABE : on connaît AE = 6 cm, BE = 4 cm et l'angle $\widehat{BEA} = 110°$.

> [!INDICATION]
> Comment placer D (AD = 15 cm, A, E, D alignés) puis C (A, B, C alignés et (CD) ∥ (BE)) ?

#### Solution

Programme de construction en vraie grandeur sur l'annexe 1 :

1. Tracer un segment [AD] de 15 cm et placer le point E sur [AD] tel que AE = 6 cm (donc ED = 9 cm).
2. En E, construire un angle de 110° avec la demi-droite [EA) ; sur le deuxième côté de cet angle, placer le point B tel que EB = 4 cm.
3. Tracer la droite (AB).
4. Tracer la droite passant par D et parallèle à (BE) ; elle coupe la droite (AB) en C.

On obtient la figure en vraie grandeur : A, B, C alignés, A, E, D alignés, AE = 6 cm, AD = 15 cm, BE = 4 cm, $\widehat{BEA} = 110°$ ; le parallélisme (BE) ∥ (CD) entraîne $\widehat{CDA} = \widehat{BEA} = 110°$ (angles correspondants égaux pour la sécante (AD)).

> [!METHODE]
> Pour construire une figure « en vraie grandeur » à partir de longueurs et d'angles : commencer par le triangle dont on connaît deux côtés et l'angle compris (ou un côté et deux angles), puis achever avec les alignements et le parallélisme.

## Exercice 6 — Scratch (16 points)

**Rappel de cours** : un script Scratch s'exécute bloc par bloc, dans l'ordre. Pour prévoir la figure tracée par un lutin : noter la position de départ, les blocs « avancer de … pas », les blocs « tourner de … degrés » (gauche ou droite) et le nombre de répétitions de la boucle « répéter … fois ».

### Q1
> [!INDICATION]
> Exécuter chaque script pas à pas : combien de côtés sont tracés, avec quelle longueur et quels angles de rotation ?

> [!INDICATION]
> Comparer la figure obtenue à chacune des figures A, B et C proposées : laquelle correspond à chaque script ?

#### Solution

Chaque script trace trois segments de 100 pas et fait tourner le lutin vers la droite après chaque segment.

- **Script 1 → figure C.** Le lutin tourne de 60° à chaque fois. Les deux angles du tracé ouvert mesurent chacun $180^\circ - 60^\circ = 120^\circ$.
- **Script 2 → figure A.** Les rotations de 90° font tracer trois côtés d'un carré.
- **Script 3 → figure B.** Les rotations de 120° donnent des angles intérieurs de 60°. Les trois segments forment un triangle équilatéral.

> [!METHODE]
> Pour exécuter un script à la main : dessiner au fur et à mesure, ou tenir un tableau (étape, position, direction, longueur du segment tracé).

### Q2
> [!INDICATION]
> Lire les quatre longueurs du script de la figure D. Quelle est la première et de combien augmente-t-elle à chaque étape ?

> [!INDICATION]
> Suivre le tracé de la figure E depuis le centre jusqu'au lutin. Combien de segments faut-il tracer, à raison d'un segment par répétition ?

#### Solution

Le script de la figure D fait avancer le lutin de 20, 40, 60 puis 80 pas. Pour la figure E, on commence donc à 20 pas et on ajoute 20 pas après chaque segment.

Du centre jusqu'au lutin, on compte trois groupes de quatre segments, puis un dernier segment horizontal vers la droite. Il faut donc $3 \times 4 + 1 = 13$ répétitions.

Sur l'annexe 2, les cinq cases à remplir de haut en bas sont **20**, **13**, **longueur**, **20** et **longueur**.

```text
quand le drapeau vert est cliqué
mettre longueur à 20
stylo en position d'écriture
répéter 13 fois
    avancer de longueur pas
    tourner à droite de 90 degrés
    ajouter 20 à longueur
```

> [!PIEGE]
> L'augmentation de la longueur intervient **après** le déplacement. Le premier segment mesure 20 pas et le dernier $13 \times 20 = 260$ pas. La dernière rotation ne trace aucun segment supplémentaire.

## Bilan

**Méthodes à retenir** :

- **Nombres premiers** : tester les diviseurs premiers jusqu'à $\sqrt{n}$ ; utiliser les critères de divisibilité par 2, 3, 5 pour éliminer vite (QCM 1).
- **Aire d'une figure composée** — Pour le QCM 2, retirer du grand rectangle le rectangle manquant en bas à gauche. Les marques d'égalité permettent de retrouver sa hauteur.
- **Fonctions** : reconnaître une fonction affine $x \mapsto ax+b$ après développement (QCM 3) ; un programme de calcul définit une fonction de $x$ (exercice 3) ; antécédent = résoudre $f(x) = y$ ; « même résultat » = résoudre $f(x) = g(x)$, toujours vérifier en remplaçant.
- **Vitesse moyenne et arrondis** : $v = \frac{d}{t}$ ; arrondi à la centaine la plus proche (QCM 4 : 775,6 → 800 km/h) ; conversion $1\ \text{m/s} = 3{,}6\ \text{km/h}$ (exercice 2, Q3 : 15 nœuds = 7,71 m/s ≈ 27,8 km/h > 20 km/h).
- **Trigonométrie et Pythagore** : dans un triangle rectangle, $\tan\theta = \frac{\text{opposé}}{\text{adjacent}}$ (exercice 2, Q1 : $BE = 20\sqrt{3}\ \text{cm} \approx 346\ \text{mm}$). Pour l'altitude (Q2), on obtient $HT = \sqrt{SH^2 - ST^2} \approx 19\ \text{m}$.
- **Probabilités** : $P = \frac{\text{favorable}}{\text{total}}$ en équiprobabilité (exercice 4 : $\frac{5}{30} = \frac{1}{6}$) ; comparer $\frac{1}{6}$ et $\frac{1}{10}$ ; l'univers d'une expérience à deux épreuves se liste par couples (20 issues).
- **Géométrie** : dans la configuration de la figure, les deux angles correspondants de 110° prouvent le parallélisme (exercice 5, Q1) ; côtés homologues proportionnels (Q2 : CD = 10 cm) ; agrandissement de coefficient $k$ : aires × $k^2$ (Q3, estimation de 70,6 cm² avec la donnée arrondie, aire de 70,5 cm² en arrondissant seulement à la fin) ; construction en vraie grandeur étape par étape (Q4, annexe 1).
- **Scratch** — Suivre les rotations pour reconnaître le tracé (exercice 6, Q1). Pour la spirale, compter les segments et repérer la longueur initiale et l'augmentation à chaque tour de boucle (Q2).

**Pré-requis à revoir** : critères de divisibilité et nombres premiers ; formules d'aire ; fonctions affines et équations du premier degré ; vitesse moyenne, pourcentages et conversions d'unités ; triangle rectangle (Pythagore, sin/cos/tan) ; équiprobabilité et univers ; triangles semblables, angles correspondants/alternes-internes, Thalès, agrandissement ($k$, $k^2$) ; lecture de scripts par blocs.

**Questions classiques transposables à d'autres sujets** : QCM 1 (test de primalité), QCM 4 (vitesse moyenne + arrondi), QCM 5 (pourcentage d'effectif), exercice 2 Q1 (triangle rectangle avec angle de 30°), exercice 2 Q3 (conversion nœuds/km/h et comparaison à un seuil), exercice 3 (programmes de calcul, antécédent, équation), exercice 4 (urne + dé, comparaison de probabilités, univers en couples), exercice 5 (preuve de parallélisme par angles correspondants, Thalès, aires et $k^2$), exercice 6 (exécution de scripts Scratch).
