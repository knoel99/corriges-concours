# Bac général Terminale — Mathématiques (spécialité) (octobre) — Nouvelle-Calédonie sujet 1, jour 1 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c7c0b55f32927a6fc1a3848f5e5c6ee47a80e3a2#diff-a44f0ee35e4eaf594cd03e4850d80b26ee88506f9ade9eaf9ab2fd9596894ba6) |

## Présentation du sujet

L’épreuve 22-MATJ1NC1 dure quatre heures. La calculatrice est autorisée en mode examen ou, sans mémoire, de type collège. Le candidat choisit trois des quatre exercices. Chaque exercice vaut 7 points et le total est ramené sur 20. Le corrigé couvre les quatre exercices.

- **Exercice 1.** Limites, variations et convexité d’une fonction avec un logarithme. La Q3 mobilise le théorème des valeurs intermédiaires et la Q4.b fait intervenir la position d’une corde.
- **Exercice 2.** Étude d’une suite définie par itération. La récurrence de la Q2.c donne le sens de variation de la suite et l’encadrement qui permet de choisir sa limite.
- **Exercice 3.** Coordonnées, produits scalaires, plans et droites dans l’espace. Les Q1 et Q2 exploitent directement les données du repère.
- **Exercice 4.** Probabilités conditionnelles et schéma de Bernoulli. Sur la copie, une lettre suffit pour chaque question du QCM.

Repérez d’abord les exercices dont vous savez engager les premières questions. Traitez les calculs directs, revenez ensuite sur les preuves plus longues et gardez du temps pour relire les signes, les arrondis et les lettres du QCM.

## Exercice 1 — Fonction logarithme et convexité

Sur le domaine $]0\,;\,+\infty[$ du logarithme, le signe de $f'$ donne les variations et celui de $f''$ renseigne sur la convexité.

### Q1.a

> [!INDICATION]
> Séparez le polynôme du logarithme. De quel côté peut-on se rapprocher de $0$ dans le domaine de la fonction ?

#### Solution

Lorsque $x\to 0^+$, la partie polynomiale tend vers zéro. Le terme $4\ln x$ tend vers $-\infty$. Par somme,

$$
\boxed{\lim_{x\to0^+} f(x)=-\infty}
$$

Les ordonnées décroissent sans borne lorsque l’abscisse approche $0$. **L’axe des ordonnées, d’équation $x=0$, est une asymptote verticale à $\mathcal C_f$.**

### Q1.b

> [!INDICATION]
> Mettez $x$ en facteur dans les deux termes polynomiaux et examinez les limites des facteurs.

#### Solution

$$
f(x)=x(x-6)+4\ln x
$$

Les facteurs $x$ et $x-6$ tendent vers $+\infty$. Il en va de même pour le terme $4\ln x$. Par produit, puis par somme,

$$
\boxed{\lim_{x\to+\infty} f(x)=+\infty}
$$

> [!METHODE]
> Dans un polynôme, faire apparaître le terme dominant en factorisant permet de déterminer le signe ou la limite sans traiter séparément des termes de signes différents.

### Q2.a

> [!INDICATION]
> Dérivez terme à terme en utilisant la dérivée de $\ln$ sur son domaine.

#### Solution

La dérivée de $x^2-6x$ vaut $2x-6$. Sur $]0\,;\,+\infty[$, la dérivée de $4\ln x$ vaut $4/x$.

$$
\boxed{f'(x)=2x-6+\frac4x}
$$

### Q2.b

> [!INDICATION]
> Réduisez la dérivée au même dénominateur. Quel est le signe de ce dénominateur sur le domaine étudié ?

> [!INDICATION]
> Recherchez deux racines du trinôme obtenu, puis reportez les images de ces racines dans le tableau de variations.

#### Solution

En réduisant au même dénominateur,

$$
f'(x)=\frac{2(x^2-3x+2)}{x}
$$

Le trinôme se factorise en $(x-1)(x-2)$. Les deux facteurs sont négatifs sur $]0\,;\,1[$, de signes opposés sur $]1\,;\,2[$ et positifs au-delà de $2$.

Comme $2/x$ est positif, la dérivée suit le signe du produit et s’annule en $1$ et en $2$. On reporte les images $f(1)=-5$ et $f(2)=-8+4\ln 2$, ainsi que les limites de la Q1.

$$
\begin{array}{c|ccccccc}
x & 0^+ & & 1 & & 2 & & +\infty\\
\hline
\text{Signe de } f'(x) & & + & 0 & - & 0 & + & \\
\hline
f(x) & -\infty & \nearrow & -5 & \searrow & -8+4\ln 2 & \nearrow & +\infty
\end{array}
$$

### Q3

> [!INDICATION]
> Calculez les images des bornes de l’intervalle. À quelle condition le théorème des valeurs intermédiaires permet-il de trouver un antécédent de $0$ ?

> [!INDICATION]
> Utilisez la Q2.b pour déterminer combien de fois la fonction peut prendre la valeur $0$ sur cet intervalle.

#### Solution

La fonction est dérivable sur $]0\,;\,+\infty[$, donc continue sur $[4\,;\,5]$. On a $f(4)=-8+4\ln 4$ et $f(5)=-5+4\ln 5$. Ces valeurs, arrondies au millième, sont respectivement $-2{,}455$ et $1{,}438$.

Le théorème des valeurs intermédiaires s’applique car $0$ est strictement compris entre les deux images. Il existe donc une solution dans $]4\,;\,5[$.

Comme $f$ est strictement croissante sur $[4\,;\,5]$ d’après la Q2.b, deux abscisses distinctes de cet intervalle ont des images distinctes. **L’équation $f(x)=0$ admet donc une unique solution dans $[4\,;\,5]$.**

### Q4.a

> [!INDICATION]
> Repérez où le numérateur de $f''$ change de signe. Pour obtenir l’ordonnée du point d’inflexion, revenez à l’expression de $f$.

#### Solution

$$
f''(x)=\frac{2(x-\sqrt2)(x+\sqrt2)}{x^2}
$$

Comme $x+\sqrt2$ et $x^2$ sont positifs, le seul facteur qui change de signe est $x-\sqrt2$.

**La fonction est strictement concave sur $]0\,;\,\sqrt2]$ et strictement convexe sur $[\sqrt2\,;\,+\infty[$.** Le changement de convexité fait de $A$ l’unique point d’inflexion.

On calcule son ordonnée en utilisant $\ln(\sqrt2)=\tfrac12\ln 2$.

$$
\boxed{A\left(\sqrt2\,;\,2-6\sqrt2+2\ln 2\right)}
$$

> [!PIEGE]
> Une dérivée seconde nulle fournit un point à examiner. Le changement de signe de part et d’autre établit ici le changement de convexité.

### Q4.b

> [!INDICATION]
> Pour chacun des deux ordres possibles entre $t$ et $\sqrt2$, identifiez la convexité sur l’intervalle délimité par ces abscisses.

> [!INDICATION]
> Rappelez-vous comment la définition de la convexité compare le graphe et la corde entre deux points.

#### Solution

Pour $\lambda\in]0\,;\,1[$, l’abscisse $x=(1-\lambda)\sqrt2+\lambda t$ est intérieure au segment. L’ordonnée correspondante sur la corde est

$$
c(x)=(1-\lambda)f(\sqrt2)+\lambda f(t)
$$

Si $t<\sqrt2$, la fonction est strictement concave entre les deux points, donc $f(x)>c(x)$ aux abscisses intérieures. **Le segment est au-dessous de la courbe pour $x\in]t\,;\,\sqrt2[$.**

Si $t>\sqrt2$, la fonction est strictement convexe entre les deux points, donc $f(x)<c(x)$ aux abscisses intérieures. **Le segment est au-dessus de la courbe pour $x\in]\sqrt2\,;\,t[$.** Les extrémités $A$ et $M$ appartiennent à la courbe.

## Exercice 2 — Suites et fonction exponentielle

Si deux termes de la suite appartiennent à un intervalle où $f$ est croissante, leurs images par $f$ sont dans le même ordre. On utilise ce principe dans l’hérédité de la Q2.c.

### Q1.a

> [!INDICATION]
> Appliquez la formule une première fois à $u_0$ et une seconde fois au résultat exact.

#### Solution

On calcule $(-1)^3e^{-1}$ pour obtenir $u_1$.

$$
\boxed{u_1=-e^{-1}}
$$

On réutilise cette valeur exacte à l’étape suivante.

$$
u_2=(-e^{-1})^3 e^{-e^{-1}}
$$

Le cube vaut $-e^{-3}$. On additionne ensuite les exposants.

$$
\boxed{u_2=-e^{-3-e^{-1}}}
$$

Au millième, **$u_1\approx-0{,}368$** et **$u_2\approx-0{,}034$**.

### Q1.b

> [!INDICATION]
> Comptez les passages dans la boucle de `fonc(2)` et repérez quel terme est stocké dans `u` après chacun.

#### Solution

L’affectation `u=u**3*exp(u)` applique $f$ à la valeur de `u`. La boucle `range(2)` part de $u_0$ et effectue deux passages, donc la fonction renvoie $u_2$. **Au millième, `fonc(2)` renvoie $-0{,}034$.**

### Q2.a

> [!INDICATION]
> Utilisez la formule de dérivation d’un produit, puis cherchez les facteurs communs aux deux termes.

#### Solution

La dérivée de $x^3$ vaut $3x^2$ et l’exponentielle est sa propre dérivée. Pour tout réel $x$,

$$
f'(x)=3x^2e^x+x^3e^x
$$

On met $x^2e^x$ en facteur.

$$
\boxed{f'(x)=x^2e^x(x+3)}
$$

### Q2.b

> [!INDICATION]
> Repérez les facteurs qui peuvent changer de signe. À gauche, ramenez la limite à une comparaison entre une puissance et une exponentielle en $+\infty$.

#### Solution

La dérivée s’annule en $-3$ et en $0$. Ailleurs, elle a le signe de $x+3$ car $x^2e^x>0$.

La fonction décroît strictement jusqu’à $-3$ puis croît strictement sur $[-3\,;\,+\infty[$, en raccordant ses deux intervalles de croissance en $0$.

Lorsque $x\to-\infty$, le changement de variable $s=-x$ donne

$$
f(x)=-\frac{s^3}{e^s}
$$

Comme $s\to+\infty$, la croissance comparée donne une limite nulle. À droite, les deux facteurs de $x^3e^x$ tendent vers $+\infty$. On complète le tableau avec $f(-3)=-27e^{-3}$.

$$
\begin{array}{c|ccccc}
x & -\infty & & -3 & & +\infty\\
\hline
f(x) & 0 & \searrow & -27e^{-3} & \nearrow & +\infty
\end{array}
$$

> [!PIEGE]
> En $0$, la dérivée s’annule isolément et reste positive de part et d’autre. Le tableau garde donc une seule flèche croissante après $-3$.

### Q2.c

> [!INDICATION]
> Vérifiez l’encadrement pour les deux premiers termes. Parmi les intervalles de variation de la Q2.b, repérez celui qui contient les termes encadrés.

> [!INDICATION]
> Appliquez $f$ à l’inégalité entre les deux termes consécutifs puis comparez le dernier terme à $f(0)$.

#### Solution

Soit $\mathcal P_n$ la propriété « $-1\le u_n\le u_{n+1}\le 0$ ».

**Initialisation.** On a $u_0=-1$ et $u_1=-e^{-1}$. Puisque $e^{-1}$ est strictement compris entre zéro et un, on a bien $-1\le u_0\le u_1\le 0$.

**Hérédité.** Sous l’hypothèse $\mathcal P_n$, les termes $u_n$ et $u_{n+1}$ sont rangés dans cet ordre. Ils appartiennent à $[-1\,;\,0]$, où $f$ est croissante.

On applique $f$ d’abord à l’inégalité entre les deux termes, puis à l’inégalité $u_{n+1}\le 0$.

$$
u_{n+1}\le u_{n+2}
$$

$$
u_{n+2}\le f(0)
$$

Comme $f(0)=0$ et que $u_{n+1}\ge -1$ par l’hypothèse de récurrence, $\mathcal P_{n+1}$ est vraie.

**Conclusion.** Pour tout $n\in\mathbb N$, **$-1\le u_n\le u_{n+1}\le 0$**.

### Q2.d

> [!INDICATION]
> Repérez dans l’encadrement un majorant de la suite et l’inégalité qui donne son sens de variation.

#### Solution

La suite est croissante car $u_n\le u_{n+1}$ pour tout $n$. Elle est majorée par $0$, donc **elle converge**. Le passage à la limite dans l’encadrement donne $\ell\in[-1\,;\,0]$.

### Q2.e

> [!INDICATION]
> Regroupez les termes de $f(x)=x$ en un seul membre, puis factorisez. Comparez les solutions possibles à l’intervalle trouvé pour $\ell$.

#### Solution

La continuité de $f$ permet de passer à la limite dans $u_{n+1}=f(u_n)$. Pour résoudre $\ell=f(\ell)$ comme dans l’énoncé, on factorise l’équation $f(x)-x=0$.

$$
x(x^2e^x-1)=0
$$

Le produit s’annule si $x=0$ ou si $x^2e^x-1=0$. La seule racine du second facteur est strictement supérieure à $\tfrac12$ d’après l’énoncé. La seule solution de l’équation appartenant à $[-1\,;\,0]$ est alors $0$.

$$
\boxed{\ell=0}
$$

> [!METHODE]
> Pour une suite définie par itération, établissez la convergence avant d’utiliser l’équation vérifiée par la limite. Un encadrement déjà obtenu peut éliminer certains points fixes.

## Exercice 3 — Géométrie dans l’espace

Dans un repère orthonormé, on calcule un produit scalaire en additionnant les produits des coordonnées de même rang. Pour l’équation d’un plan, la normale donne les coefficients des coordonnées et un point du plan fixe le terme constant.

### Q1

> [!INDICATION]
> Suivez des arêtes parallèles aux trois vecteurs du repère pour aller de $A$ à $G$. Tenez compte de leurs longueurs.

#### Solution

On additionne les déplacements $\overrightarrow{AB}$, $\overrightarrow{AD}$ et $\overrightarrow{AE}$. Avec les longueurs données,

$$
\overrightarrow{AG}=3\vec i+2\vec j+\vec k
$$

Comme $A$ est l’origine, **$G(3\,;\,2\,;\,1)$**.

### Q2

> [!INDICATION]
> Utilisez les coordonnées du vecteur normal comme coefficients de l’équation, puis faites intervenir un point du plan dont les coordonnées sont connues.

#### Solution

La normale donnée impose une équation de la forme

$$
2x-3z+d=0
$$

On remplace les coordonnées par celles de $E(0\,;\,0\,;\,1)$, qui appartient au plan. Il vient $-3+d=0$, soit $d=3$.

$$
\boxed{2x-3z+3=0}
$$

### Q3

> [!INDICATION]
> Traduisez le fait que le triangle est isocèle en $I$ en comparant les carrés de deux distances. Quelle coordonnée subsiste après simplification ?

> [!INDICATION]
> Servez-vous de l’appartenance au plan $(EHI)$ et repérez sur la figure quelle façade le pignon $EIF$ prolonge.

#### Solution

Dans le repère, $E(0\,;\,0\,;\,1)$ et $F(3\,;\,0\,;\,1)$. Si $I(x_I\,;\,y_I\,;\,z_I)$, les carrés des distances valent

$$
IE^2=x_I^2+y_I^2+(z_I-1)^2
$$

$$
IF^2=(x_I-3)^2+y_I^2+(z_I-1)^2
$$

Le triangle est isocèle en $I$. En égalant les carrés, les termes en $y_I$ et $z_I$ se simplifient.

$$
x_I^2=(x_I-3)^2
$$

On en déduit $x_I=\tfrac32$, puis $z_I=2$ en reportant l’abscisse dans l’équation de $(EHI)$.

L’égalité des distances et l’équation de $(EHI)$ laissent $y_I$ libre. Comme le suggère la figure de la page 4, on suppose que le pignon $EIF$ est dans le plan de la façade $ABFE$.

Le plan de cette façade est dirigé par $\vec i$ et $\vec k$. Il passe par $A$ et a pour équation $y=0$. On obtient donc $y_I=0$.

$$
\boxed{I\left(\tfrac32\,;\,0\,;\,2\right)}
$$

> [!METHODE]
> L’équidistance de deux points peut également se traduire par l’appartenance au plan médiateur de leur segment. Ici, ce plan passe par le milieu de $[EF]$ et sa normale est parallèle à $\vec i$.

### Q4

> [!INDICATION]
> Formez les deux vecteurs issus du sommet de l’angle. Écrivez leur produit scalaire avec les coordonnées puis avec le cosinus.

#### Solution

Les deux vecteurs à utiliser sont

$$
\overrightarrow{IE}=\left(-\tfrac32\,;\,0\,;\,-1\right)
$$

$$
\overrightarrow{IF}=\left(\tfrac32\,;\,0\,;\,-1\right)
$$

Le produit scalaire vaut $-\tfrac94+1$, soit $-\tfrac54$. En le divisant par le produit des deux normes, qui vaut $\tfrac{13}{4}$, on obtient

$$
\cos\left(\widehat{EIF}\right)=-\frac{5}{13}
$$

La mesure est d’environ $112{,}62^\circ$ à la calculatrice en mode degrés. **Au degré près, l’angle $\widehat{EIF}$ mesure $113^\circ$.** Le signe négatif du cosinus confirme que l’angle est obtus.

### Q5.a

> [!INDICATION]
> Pour un point quelconque de la droite, exprimez le déplacement depuis $R$ comme un multiple du vecteur directeur.

#### Solution

Un point $P$ appartient à $\Delta$ si et seulement si $\overrightarrow{RP}=t\vec u$ avec un paramètre réel. On ajoute donc aux coordonnées de $R$ celles de $t\vec u$.

$$
\begin{cases}
x=6-3t\\
y=-3+4t\\
z=-1+t
\end{cases}
$$

Pour $t=0$, on retrouve le point de départ $R$.

### Q5.b

> [!INDICATION]
> Remplacez $x$ dans l’équation du plan par l’expression issue de la représentation paramétrique. Utilisez la même valeur du paramètre pour les trois coordonnées.

#### Solution

Les points de $(BFG)$ ont pour abscisse $3$. En utilisant la première équation paramétrique,

$$
6-3t=3
$$

Cette équation donne $t=1$. On le reporte dans les deux autres équations.

$$
\boxed{K(3\,;\,1\,;\,0)}
$$

### Q5.c

> [!INDICATION]
> Déterminez les coordonnées de $B$ et de $C$. Comparez celles de $K$ aux coordonnées de leur milieu.

#### Solution

L’arête $[BC]$ joint $B(3\,;\,0\,;\,0)$ à $C(3\,;\,2\,;\,0)$. Leurs abscisses et leurs cotes coïncident avec celles de $K$, dont l’ordonnée $1$ est la moyenne des leurs. **La tranchée atteint l’arête en son milieu $K$.**

## Exercice 4 — Probabilités

Dans un arbre pondéré, on multiplie les probabilités le long d’un chemin et on additionne les probabilités de chemins incompatibles. Pour les octets, le nombre de réussites parmi des essais indépendants de même probabilité suit une loi binomiale.

### Q1

> [!INDICATION]
> Suivez le chemin « envoyer $0$, recevoir $0$ ». La deuxième probabilité se déduit de l’autre branche issue de $E_0$.

#### Solution

Les sorties $R_0$ et $R_1$ sont complémentaires sur la branche issue de $E_0$.

$$
P_{E_0}(R_0)=1-0{,}01
$$

On multiplie par $P(E_0)$ pour obtenir la probabilité du chemin complet.

$$
P(E_0\cap R_0)=0{,}4\times 0{,}99
$$

**Réponse b.** La probabilité vaut $0{,}396$.

### Q2

> [!INDICATION]
> Repérez les deux chemins qui débouchent sur la réception d’un $0$. La probabilité d’émission d’un $1$ se déduit de celle d’un $0$.

#### Solution

On peut recevoir un $0$ après avoir envoyé un $0$ ou un $1$. La formule des probabilités totales donne

$$
P(R_0)=P(E_0\cap R_0)+P(E_1\cap R_0)
$$

On reprend le résultat de la Q1 et, pour le second chemin, on utilise $P(E_1)=0{,}6$.

$$
P(R_0)=0{,}396+0{,}6\times 0{,}02
$$

**Réponse c.** La probabilité vaut $0{,}408$.

### Q3

> [!INDICATION]
> Identifiez l’événement placé après « sachant ». Il fixe le dénominateur de la probabilité conditionnelle.

> [!INDICATION]
> Pour le numérateur, suivez la branche de l’arbre reliant l’émission d’un $0$ à la réception d’un $1$.

#### Solution

En complément de la Q2, on trouve $P(R_1)=0{,}592$. Le chemin $E_0$ puis $R_1$ a pour probabilité $0{,}4\times 0{,}01$. La formule de la probabilité conditionnelle donne

$$
P_{R_1}(E_0)=\frac{P(E_0\cap R_1)}{P(R_1)}
$$

$$
P_{R_1}(E_0)=\frac{0{,}004}{0{,}592}
$$

**Réponse c.** Au millième, le quotient vaut $0{,}007$.

> [!PIEGE]
> $P_{E_0}(R_1)$ répond à une question où le bit émis est connu. Ici, le bit reçu est connu et la population de référence est celle des réceptions d’un $1$.

### Q4

> [!INDICATION]
> Listez les situations où le bit envoyé et le bit reçu diffèrent. Calculez la probabilité de chacune comme celle d’un chemin complet.

#### Solution

On note $T$ l’événement « il y a une erreur de transmission ».

$$
T=(E_0\cap R_1)\cup(E_1\cap R_0)
$$

On additionne les probabilités des deux chemins.

$$
P(T)=0{,}4\times 0{,}01+0{,}6\times 0{,}02
$$

**Réponse b.** La probabilité vaut $0{,}016$.

### Q5

> [!INDICATION]
> Choisissez comme succès un octet transmis sans erreur. Comptez les manières de placer exactement sept succès dans les dix transmissions.

#### Solution

Le nombre $X$ d’octets transmis sans erreur suit la loi binomiale $\mathcal B(10\,;\,0{,}88)$ car les dix transmissions sont indépendantes et ont la même probabilité de succès.

Chaque placement de sept succès comporte trois échecs, de probabilité individuelle $0{,}12$. Le coefficient binomial compte les placements. La probabilité de l’événement $X=7$ se calcule ainsi.

$$
\binom{10}{7}0{,}88^7 0{,}12^3\approx0{,}084743
$$

**Réponse d.** La probabilité vaut $0{,}085$ au millième.

### Q6

> [!INDICATION]
> Reformulez le contraire de « au moins un succès » et calculez sa probabilité par indépendance.

#### Solution

L’événement contraire demande que chacun des dix octets comporte au moins une erreur. Comme les transmissions sont indépendantes, la probabilité de l’événement $X=0$ vaut $0{,}12^{10}$.

**Réponse a.** La probabilité cherchée vaut $1-0{,}12^{10}$.

### Q7

> [!INDICATION]
> Écrivez la probabilité d’obtenir une suite composée uniquement de succès et comparez-la au seuil demandé.

> [!INDICATION]
> Utilisez le logarithme pour faire apparaître $N$ en facteur. Vérifiez le signe du nombre par lequel vous divisez avant de retenir un entier.

#### Solution

Par indépendance, on cherche le plus grand entier naturel $N$ vérifiant

$$
0{,}88^N\ge 0{,}1
$$

La fonction $\ln$ est croissante sur $]0\,;\,+\infty[$, ce qui donne

$$
N\ln(0{,}88)\ge\ln(0{,}1)
$$

Comme $\ln(0{,}88)<0$, la division inverse le sens de l’inégalité.

$$
N\le\frac{\ln(0{,}1)}{\ln(0{,}88)}
$$

Le quotient vaut environ $18{,}0124$. Les probabilités aux deux entiers qui l’encadrent sont

$$
0{,}88^{18}\approx 0{,}100159
$$

$$
0{,}88^{19}\approx 0{,}088140
$$

La première est au-dessus du seuil $0{,}1$ et la seconde au-dessous. **Réponse b.** Le plus grand entier admissible est $N_0=18$.

## Bilan

- Pour une équation du type $f(x)=0$, exercez-vous à établir séparément l’existence par continuité et l’unicité par stricte monotonie. Pour une corde, révisez la position relative du graphe et du segment sur un intervalle de convexité ou de concavité.
- Pour une suite itérée, relevez l’intervalle sur lequel la fonction est croissante. Vérifiez que l’encadrement se propage, puis utilisez-le pour sélectionner le point fixe compatible avec la limite.
- En géométrie, une normale et un point déterminent une équation de plan. En y substituant les coordonnées d’un point de la droite, on obtient une équation en $t$. Si elle admet une unique solution, celle-ci donne le paramètre du point d’intersection. Une comparaison avec les extrémités vérifie ensuite l’appartenance au segment.
- En probabilités, identifiez le conditionnement avant d’écrire un quotient et la réussite avant d’appliquer la loi binomiale. Les Q3, Q6 et Q7 entraînent respectivement au calcul d’une conditionnelle, à l’événement contraire et à un seuil sur le nombre d’essais.
