# Centrale-Supélec TSI — Maths 2 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e71d8167c56eaefcfeaa80fbf648eb7c5af59558#diff-fd51ac5195b088a1483560585f64cb9421b05e227c0ceb23ad666984c4ea0fe3) |

## Présentation du sujet

Le sujet pose deux questions distinctes : une solution peut-elle s’éloigner arbitrairement de l’origine ? Reste-t-elle à distance constante d’un point ? La première concerne la **bornitude**, la seconde la **géométrie** de la trajectoire. Un mouvement elliptique, par exemple, peut être borné sans être circulaire.

- **Partie I, Q1–Q9.** On représente la solution d’une équation du second ordre par le point de coordonnées $x$ et $x'$. Le signe de $k$ change à la fois la forme des solutions et celle des niveaux d’énergie. Cette partie est indépendante.
- **Partie II, Q10–Q26.** Après un exemple de frottement, on résout $X'=AX$ sur des droites et des plans stables. Les outils sont la réduction des matrices, l’unicité dans le problème de Cauchy et la résolution des équations à coefficients constants.
- **Partie III, Q27–Q43.** On passe de la dérivée de la norme à une propriété de la matrice. La caractérisation en dimension 2 utilise les résultats de II ; le dernier exemple, en dimension 3, demande surtout de maîtriser produit scalaire, produit vectoriel et déterminant.

**Organisation possible des 4 heures** (calculatrice autorisée) : 40 minutes pour I, 1 h 40 pour II, 1 h 25 pour III et 15 minutes pour relire. Les calculs de Q1–Q3, Q10–Q11, Q27–Q28 et Q39 sont de bons points d’entrée. Les étapes à ne pas précipiter sont l’identification des coefficients en Q20, la nécessité en Q22 et le passage d’un cercle de centre inconnu à une norme constante en Q35. Pour chercher une question, commencer par sa première indication ; la suivante, lorsqu’elle existe, précise le calcul à tenter.

## Partie I — Une équation différentielle linéaire du second ordre

Dans le **plan de phase**, l’ordonnée est la dérivée de l’abscisse. Une équation cartésienne situe les points du mouvement ; la solution en fonction du temps indique quelle partie de la courbe est effectivement parcourue.

### I.A — Conservation de l’énergie

### Q1
> [!INDICATION]
> Vérifier séparément la dérivabilité de chacune des fonctions mises au carré. Chercher ensuite un facteur commun dans la dérivée.

#### Solution
L’hypothèse « deux fois dérivable » assure que $x$ et $x'$ sont toutes deux dérivables sur $\mathbb R$. Leurs carrés le sont donc aussi. La règle de dérivation du carré donne
$$
\begin{aligned}
E'(t)&=\tfrac12\bigl(2kx(t)x'(t)+2x'(t)x''(t)\bigr)\\
&=x'(t)\bigl(x''(t)+kx(t)\bigr).
\end{aligned}
$$
Le facteur entre parenthèses est nul d’après l’équation du mouvement. Ainsi **$E'(t)=0$ à tout instant**, y compris aux instants où $x'(t)=0$.

### Q2
> [!INDICATION]
> Utiliser le fait que le domaine temporel est un intervalle, puis traduire l’égalité obtenue dans les coordonnées du point $M$.

#### Solution
Une fonction dérivable de dérivée nulle sur un intervalle y est constante. Sa valeur ici est celle mesurée à $t=0$, soit $h$. En multipliant l’égalité $E(t)=h$ par 2, on obtient
$$kx(t)^2+x'(t)^2=2h.$$
Ainsi tout point $M(t)$ appartient à **la courbe $kx^2+y^2=2h$**.

> [!PIEGE]
> Cette preuve donne une inclusion. Elle ne dit pas qu’une trajectoire parcourt tout le niveau d’énergie : Q8 en donnera un exemple.

### I.B — Cas où $k$ est strictement positif

### Q3
> [!INDICATION]
> Former l’équation caractéristique. Pour fixer les coefficients de la solution réelle, évaluer la solution puis sa dérivée en zéro.

#### Solution
Ici $k=\omega^2$ avec $\omega>0$. Aux deux racines imaginaires pures $\pm i\omega$ de l’équation caractéristique correspondent les solutions réelles $t\mapsto\cos(\omega t)$ et $t\mapsto\sin(\omega t)$.

Leurs couples valeur-dérivée en zéro, $(1,0)$ et $(0,\omega)$, sont indépendants et permettent de réaliser toute condition initiale. Par unicité du problème de Cauchy, elles forment donc une base de l’espace des solutions.

Écrivons $x(t)=C\cos(\omega t)+D\sin(\omega t)$. Le premier coefficient est $C=x(0)$. Pour le second, il faut dériver : $x'(0)=\omega D$. Par conséquent
$$\boxed{x(t)=a\cos(\omega t)+\frac b\omega\sin(\omega t)}$$

### Q4
> [!INDICATION]
> Chercher quel couple de réels a pour norme $\sqrt{2h}$, en partant de l’énergie initiale.

> [!INDICATION]
> Avant de diviser pour obtenir un point du cercle unité, examiner le cas où cette norme est nulle.

#### Solution
L’énergie initiale donne $2h=\omega^2a^2+b^2$, donc $h\ge0$. Pour $h>0$, on dispose du vecteur unitaire
$$\frac{1}{\sqrt{2h}}\begin{pmatrix}\omega a\\ b\end{pmatrix}.$$
Tout point du cercle unité a pour coordonnées $(\cos\theta,\sin\theta)$ avec un représentant de l’angle dans $[0,2\pi[$. En revenant à $a$ et $b$, on trouve
$$
\begin{aligned}
x(0)&=\frac{\sqrt{2h}}{\omega}\cos\theta,\\
x'(0)&=\sqrt{2h}\sin\theta.
\end{aligned}
$$
Lorsque $h=0$, les deux données initiales sont nulles et ces égalités sont vraies par exemple avec $\theta=0$. Dans ce cas l’angle n’est pas déterminé par les données, mais son existence est bien assurée.

### Q5
> [!INDICATION]
> Remplacer les deux coefficients de Q3 à l’aide de Q4. Quelle formule d’addition fait intervenir deux produits avec un signe plus ?

#### Solution
Les deux coefficients devant $\cos(\omega t)$ et $\sin(\omega t)$ ont maintenant le facteur commun $\sqrt{2h}/\omega$. Il vient
$$
\begin{aligned}
x(t)&=\frac{\sqrt{2h}}{\omega}
\bigl(\cos\theta\cos(\omega t)+\sin\theta\sin(\omega t)\bigr)\\
&=\frac{\sqrt{2h}}{\omega}\cos(\omega t-\theta).
\end{aligned}
$$
La dérivation multiplie l’amplitude par $\omega$ et transforme le cosinus en l’opposé du sinus :
$$x'(t)=-\sqrt{2h}\sin(\omega t-\theta).$$
Le cosinus et le sinus prenant leurs valeurs dans $[-1,1]$, **les deux coordonnées sont bornées sur $\mathbb R$**.

**Lecture géométrique.** Pour $h>0$, le couple $(\omega x(t),x'(t))$ parcourt un cercle de rayon $\sqrt{2h}$. Le retour à l’abscisse $x(t)$ donne une ellipse de demi-axes $\sqrt{2h}/\omega$ et $\sqrt{2h}$.

### Q6
> [!INDICATION]
> Examiner les signes des deux termes de l’énergie à l’instant initial, puis revenir au problème de Cauchy.

#### Solution
Comme $\omega^2>0$, la somme $\omega^2a^2+b^2$ ne peut valoir zéro que si chacun des deux termes s’annule. Il faut donc $a=b=0$. La formule de Q3 donne alors la **solution identiquement nulle**, qui a bien une énergie nulle. La trajectoire est le point $(0,0)$.

### I.C — Cas où $k$ est strictement négatif

### Q7
> [!INDICATION]
> Reprendre l’équation caractéristique avec le nouveau signe. Pour déterminer les constantes, utiliser la somme et la différence des coefficients des deux solutions de base.

#### Solution
Cette fois $k=-\omega^2$ avec $\omega>0$. L’équation caractéristique $r^2-\omega^2=0$ possède deux racines réelles distinctes. Les fonctions $t\mapsto e^{\omega t}$ et $t\mapsto e^{-\omega t}$ forment donc une base. En écrivant $x(t)=c_+e^{\omega t}+c_-e^{-\omega t}$, on a
$$
\begin{aligned}
a&=c_++c_-,\\
b/\omega&=c_+-c_-.
\end{aligned}
$$
L’addition, puis la soustraction des deux lignes donnent les deux coefficients. Ainsi
$$\boxed{x(t)=\frac{a+b/\omega}{2}\,e^{\omega t}+\frac{a-b/\omega}{2}\,e^{-\omega t}}$$

### Q8
> [!INDICATION]
> Partir de l’énergie à l’instant zéro. Comment factoriser une différence de deux carrés ?

> [!INDICATION]
> Pour passer de l’équation d’une droite à la trajectoire, déterminer les valeurs prises par l’abscisse quand $t$ parcourt $\mathbb R$.

#### Solution
On a maintenant $2h=b^2-\omega^2a^2$. La condition $h=0$ équivaut à $(b-\omega a)(b+\omega a)=0$.

- Si $b=\omega a$, Q7 donne $x(t)=ae^{\omega t}$. Alors $x'(t)=\omega x(t)$.
- Si $b=-\omega a$, Q7 donne $x(t)=ae^{-\omega t}$. Alors $x'(t)=-\omega x(t)$.

Réciproquement, ces solutions annulent bien l’énergie. L’exponentielle parcourt $]0,+\infty[$. Ainsi, lorsque $a\ne0$, la variable $x(t)$ parcourt tous les réels strictement du signe de $a$.

L’image est donc **une demi-droite ouverte** portée par la droite $y=\omega x$ ou la droite $y=-\omega x$. Lorsque $a=0$, la condition d’énergie nulle impose aussi $b=0$ et l’image est réduite à l’origine.

> [!PIEGE]
> Le niveau d’énergie nulle est la réunion de deux droites entières. Un mouvement non nul de ce niveau ne passe jamais par leur point d’intersection.

### Q9
> [!INDICATION]
> Pour chaque exponentielle de Q7, chercher dans quel sens du temps elle croît. Une borne sur $\mathbb R$ doit convenir dans les deux sens.

#### Solution
Dans la solution générale, si $c_+\ne0$, on peut écrire
$$x(t)=e^{\omega t}\bigl(c_++c_-e^{-2\omega t}\bigr).$$
En $+\infty$, le facteur entre parenthèses tend vers un réel non nul ; $|x(t)|$ tend donc vers l’infini. Une trajectoire bornée impose $c_+=0$.

Le terme restant $c_-e^{-\omega t}$ diverge à son tour en module en $-\infty$, sauf si $c_-=0$. Ces conditions sont suffisantes car elles donnent $x=x'=0$. **La seule trajectoire bornée est le point origine.**

## Partie II — Étude des trajectoires de systèmes linéaires

Le couple $(x,x')$ devient un vecteur d’état $X$. Pour comprendre son évolution, on cherche un espace stable assez petit pour qu’on puisse y résoudre le système en coordonnées.

### II.A — Exemple d’un frottement visqueux en dimension 2

### Q10
> [!INDICATION]
> Nommer $y$ la seconde coordonnée de l’état. Dans le sens réciproque, lire la première ligne du système avant la seconde.

#### Solution
Si $x$ est solution, posons $y=x'$. La première équation est alors $x'=y$. La seconde est obtenue en isolant $x''$ dans (II.1) : $y'=-\omega^2 x-2\alpha y$. Les coefficients de ces deux expressions fournissent les lignes de la matrice :
$$
\begin{pmatrix}x'\\y'\end{pmatrix}
=\begin{pmatrix}0&1\\-\omega^2&-2\alpha\end{pmatrix}
\begin{pmatrix}x\\y\end{pmatrix}.
$$
Inversement, si la colonne de coordonnées $x,y$ est solution, $x'=y$ est dérivable puisque $y$ l’est. Ainsi $x''=y'$. La seconde ligne est donc exactement l’équation du second ordre pour $x$. Cela établit **l’équivalence**, et non seulement le passage de l’équation au système.

### Q11
> [!INDICATION]
> Calculer $\det(rI_2-A)$. Pour un vecteur propre, regarder quelle relation sa première et sa seconde coordonnée doivent vérifier.

#### Solution
Le déterminant donne
$$\chi_A(r)=r(r+2\alpha)+\omega^2.$$
Le discriminant est $4(\alpha^2-\omega^2)>0$, d’où deux valeurs propres
$$\lambda_\pm=-\alpha\pm\sqrt{\alpha^2-\omega^2}.$$
Pour un vecteur de coordonnées $u,v$, la première ligne de l’équation propre impose $v=\lambda u$. En choisissant $u=1$, on obtient $v=\lambda$ ; la seconde ligne demande $-\omega^2-2\alpha\lambda=\lambda^2$, ce que garantit l’équation caractéristique. Ainsi
$$V_\pm=\begin{pmatrix}1\\\lambda_\pm\end{pmatrix}$$
sont deux vecteurs propres associés à deux valeurs propres distinctes. **Ils forment une base propre réelle.** Enfin, $\sqrt{\alpha^2-\omega^2}<\alpha$, donc même la plus grande valeur propre $\lambda_+$ est strictement négative.

### Q12
> [!INDICATION]
> Pour déterminer la dimension de l’espace des fonctions solutions, demander quelle donnée fixe une solution de manière unique.

> [!INDICATION]
> Associer une fonction solution à chaque vecteur propre. Pour discuter la bornitude en temps négatif, comparer les deux vitesses de croissance.

#### Solution
**Rappel de cours.** Le théorème de Cauchy pour un système linéaire à coefficients constants donne, pour tout $X_0\in\mathbb R^2$, une unique solution définie sur $\mathbb R$ de valeur $X_0$ en zéro. L’évaluation en zéro est donc une bijection linéaire de l’espace des solutions sur $\mathbb R^2$ : sa **dimension est 2**.

Les fonctions $S_\pm:t\mapsto e^{\lambda_\pm t}V_\pm$ vérifient $S_\pm'=AS_\pm$, puisque $AV_\pm=\lambda_\pm V_\pm$. Leurs valeurs en zéro forment la base de Q11. Ainsi **$(S_+,S_-)$ est une base de l’espace des solutions**.

Sur $\mathbb R_+$, chaque exponentielle est au plus égale à 1. Toute combinaison des deux solutions est bornée et tend vers zéro en $+\infty$. En particulier, $x$ et $x'$ ont ces propriétés. Sur $\mathbb R$, examinons déjà la première coordonnée :
$$x(t)=e^{\lambda_-t}\bigl(c_-+c_+e^{(\lambda_+-\lambda_-)t}\bigr).$$
En $-\infty$, le facteur entre parenthèses tend vers $c_-$ car $\lambda_+-\lambda_->0$. Si $c_-\ne0$, le module de $x$ diverge.

Si seul $c_+$ est non nul, il reste une exponentielle de taux $\lambda_+<0$, également non bornée en $-\infty$. **Seule la solution nulle reste bornée sur tout $\mathbb R$.**

> [!METHODE]
> Pour montrer que des fonctions solutions forment une base, il suffit ici de tester leurs valeurs à un instant fixé. L’unicité du problème de Cauchy permet de revenir des vecteurs aux fonctions.

### II.B — Résultats préliminaires sur le comportement des trajectoires

### II.B.1) Condition initiale propre

### Q13
> [!INDICATION]
> Chercher le plus petit sous-espace contenant $X_0$ et vérifier directement sa stabilité.

#### Solution
Comme $X_0$ est propre, il est non nul et vérifie $AX_0=\lambda X_0$. Pour tout multiple $cX_0$, son image par $A$ est encore un multiple de $X_0$. La droite $\operatorname{Vect}(X_0)$ est donc stable.

Le résultat admis dans l’énoncé assure que la trajectoire issue de $X_0$ reste dans cette droite. Pour chaque temps $t$, il existe ainsi un unique réel $a(t)$ tel que **$X(t)=a(t)X_0$**.

### Q14
> [!INDICATION]
> Substituer la représentation de Q13 dans le système. Ne pas oublier de traduire la condition initiale pour la fonction scalaire.

#### Solution
Le vecteur $X_0$ ne dépend pas de $t$. En dérivant puis en utilisant l’équation, on trouve
$$a'(t)X_0=a(t)\lambda X_0.$$
L’égalité porte sur les coefficients puisque $X_0\ne0$. Ainsi $a'=\lambda a$, et $a(0)=1$ résulte de $X(0)=X_0$. L’unique solution scalaire est $a(t)=e^{\lambda t}$. Le mouvement sur la droite propre a donc pour équation
$$\boxed{X(t)=e^{\lambda t}X_0}$$

### Q15
> [!INDICATION]
> L’hypothèse vaut pour toutes les conditions initiales : en choisir une qui isole la valeur propre réelle à tester.

#### Solution
Soit $\lambda$ une valeur propre réelle de la matrice réelle $A$. On peut prendre un vecteur propre réel $X_0\ne0$. Pour cette condition initiale, la norme vaut $e^{\lambda t}\|X_0\|$ par Q14.

Si $\lambda>0$, elle diverge lorsque $t\to+\infty$. Si $\lambda<0$, elle diverge lorsque $t\to-\infty$. Toute valeur propre réelle doit donc être nulle.

> [!PIEGE]
> « La seule valeur propre réelle possible est $0$ » ne signifie pas que $0$ est valeur propre. La matrice peut ne pas avoir de valeur propre réelle.

### II.B.2) Condition initiale dans $\ker(A^2)$ mais pas dans $\ker A$

### Q16
> [!INDICATION]
> Partir d’une relation linéaire nulle. Quel opérateur peut-on lui appliquer pour faire disparaître exactement un terme ?

#### Solution
Les deux informations disponibles sont $A^2X_0=0$ et $AX_0\ne0$. Supposons $uX_0+vAX_0=0$. Son image par $A$ donne
$$uAX_0+vA^2X_0=0.$$
Le second terme disparaît et le premier vecteur $AX_0$ n’est pas nul ; ainsi $u=0$. Dans la relation de départ, il reste alors $vAX_0=0$, donc $v=0$. **Les deux vecteurs sont indépendants.**

### Q17
> [!INDICATION]
> Écrire d’un côté la dérivée de la décomposition dans le plan, de l’autre son image par $A$. Utiliser Q16 pour comparer.

#### Solution
Dans la base $(X_0,AX_0)$ du plan stable, les coordonnées initiales sont $(1,0)$. La décomposition donnée par l’énoncé fournit
$$
\begin{aligned}
X'&=a'X_0+b'AX_0,\\
AX&=aAX_0.
\end{aligned}
$$
L’égalité des premières coordonnées impose $a'=0$. Avec $a(0)=1$, on obtient $a(t)=1$. L’égalité des secondes coordonnées donne $b'=a$, donc $b(t)=t$ puisque $b(0)=0$. Finalement
$$\boxed{X(t)=X_0+tAX_0}$$
Le vecteur vitesse est constant et non nul. Sur $\mathbb R$, l’image est **la droite affine entière de point $X_0$ et de direction $AX_0$**. Elle ne passe pas par l’origine, d’après Q16, et elle n’est pas bornée.

> [!METHODE]
> L’absence de valeur propre réelle non nulle ne suffit pas à garantir la bornitude. Dans le plan de cette question, la matrice envoie $X_0$ sur $AX_0$ et annule ce dernier vecteur. Le déplacement qui en résulte est linéaire en temps.

### II.C — Étude de certaines trajectoires pseudo-périodiques

Pour alléger les calculs, on notera $\sigma=\mu\cos\varphi$ et $\nu=\mu\sin\varphi$. On a $\sigma^2+\nu^2=\mu^2$. Seul $\nu$ est assuré d’être non nul ; son signe n’est pas imposé.

### Q18
> [!INDICATION]
> Mettre le trinôme sous forme canonique et exploiter l’hypothèse sur l’angle.

#### Solution
Avec les notations précédentes, le polynôme se récrit
$$
\begin{aligned}
P(s)&=s^2-2\sigma s+\mu^2\\
&=(s-\sigma)^2+\nu^2.
\end{aligned}
$$
Puisque $\varphi\notin\pi\mathbb Z$ et $\mu>0$, on a $\nu^2>0$. Même au minimum du trinôme, atteint pour $s=\sigma$, la valeur est donc strictement positive. **L’équation $P(s)=0$ n’a pas de racine réelle.**

### Q19
> [!INDICATION]
> Raisonner par l’absurde : si les deux vecteurs sont liés, quel rôle le coefficient de proportionnalité joue-t-il pour le polynôme de Q18 ?

#### Solution
Comme $X_0\ne0$, si la famille est liée, il existe $c\in\mathbb R$ tel que $AX_0=cX_0$. En appliquant $A$ une deuxième fois, on obtient $A^2X_0=c^2X_0$. L’hypothèse de II.C s’écrit alors
$$\bigl(c^2-2\sigma c+\mu^2\bigr)X_0=0.$$
Il faudrait donc que $P(c)=0$, impossible dans $\mathbb R$. **La famille $(X_0,AX_0)$ est libre**, ce qui autorisera l’identification des coefficients dans le plan.

### Q20
> [!INDICATION]
> Calculer $AX$ à partir de la décomposition donnée, en remplaçant $A^2X_0$ grâce à l’hypothèse.

> [!INDICATION]
> Avant de dériver une deuxième fois, regarder la régularité des membres de droite du système obtenu pour les coefficients.

#### Solution
L’hypothèse fournit $A^2X_0=2\sigma AX_0-\mu^2X_0$. À partir de $X=aX_0+bAX_0$, on en déduit
$$
\begin{aligned}
X'&=a'X_0+b'AX_0,\\
AX&=-\mu^2bX_0+(a+2\sigma b)AX_0.
\end{aligned}
$$
Par Q19, $X'=AX$ équivaut à un système sur les coefficients :
$$
\begin{aligned}
a'&=-\mu^2 b,\\
b'&=a+2\sigma b.
\end{aligned}
$$
Comme les deux fonctions sont de classe $\mathcal C^1$, ces relations montrent que leurs deux dérivées sont elles-mêmes de classe $\mathcal C^1$. **Les fonctions sont donc de classe $\mathcal C^2$.**

La décomposition de $X(0)=X_0$ donne $(a(0),b(0))=(1,0)$. La première équation entraîne alors $a'(0)=0$. On peut maintenant dériver :
$$
\begin{aligned}
a''&=-\mu^2(a+2\sigma b)\\
&=-\mu^2a+2\sigma a'.
\end{aligned}
$$
On a bien **$a''-2\mu\cos\varphi\,a'+\mu^2a=0$**, avec les deux conditions initiales demandées.

### Q21
> [!INDICATION]
> Utiliser les racines complexes du trinôme de Q18 pour écrire une base réelle de solutions.

> [!INDICATION]
> Lors de l’évaluation de la dérivée en zéro, tenir compte aussi de la dérivée du facteur exponentiel.

#### Solution
Les racines sont $\sigma+i\nu$ et $\sigma-i\nu$. On écrit donc
$$a(t)=e^{\sigma t}\bigl(C\cos(\nu t)+D\sin(\nu t)\bigr).$$
En zéro, $a(0)=C$, d’où $C=1$. La règle du produit donne $a'(0)=\sigma C+\nu D$. Pour obtenir une dérivée nulle, il faut donc $D=-\sigma/\nu$. Ainsi
$$\boxed{a(t)=e^{\sigma t}\left(\cos(\nu t)-\frac{\sigma}{\nu}\sin(\nu t)\right)}$$
Dans les paramètres de l’énoncé, le rapport $\sigma/\nu$ est $\cos\varphi/\sin\varphi$ ; il est bien défini même si $\cos\varphi=0$.

### Q22
> [!INDICATION]
> Distinguer le facteur d’amplitude et les termes périodiques. Pour prouver une non-bornitude, une suite d’instants bien choisis suffit.

> [!INDICATION]
> Essayer les instants où la phase a effectué un nombre entier de tours ; choisir ensuite le sens du temps.

#### Solution
Avec le $b$ admis dans l’énoncé, la solution peut se regrouper sous la forme
$$X(t)=e^{\sigma t}\left(\cos(\nu t)X_0+\frac{\sin(\nu t)}{\nu}(AX_0-\sigma X_0)\right).$$
Si $\sigma=0$, la quantité entre parenthèses est bornée par l’inégalité triangulaire, et le facteur exponentiel vaut 1. Cela prouve la bornitude.

Si $\sigma\ne0$, une croissance du facteur exponentiel doit encore être distinguée d’une éventuelle compensation par les autres termes. Prenons $t_m=2\pi m/|\nu|$ avec $m$ entier. Alors
$$X(t_m)=e^{\sigma t_m}X_0.$$
Si $\sigma>0$, on prend $m\to+\infty$. Si $\sigma<0$, on prend $m\to-\infty$. Dans les deux cas, la norme tend vers l’infini car $X_0\ne0$.

Puisque $\mu>0$, la condition $\sigma=0$ équivaut à $\cos\varphi=0$. **C’est la condition nécessaire et suffisante cherchée.**

### Q23
> [!INDICATION]
> Lorsque le cosinus est nul, quelles sont les valeurs possibles du sinus de l’angle ? Examiner l’effet de son signe à la fois au numérateur et au dénominateur de $b$.

#### Solution
L’hypothèse donne $\sin\varphi\in\{-1,1\}$, donc $\nu\in\{-\mu,\mu\}$, tandis que $\sigma=0$. Dans l’expression admise, il reste $b(t)=\sin(\nu t)/\nu$. Le changement de signe de $\nu$ change à la fois le signe du sinus et celui du dénominateur. Ainsi
$$\boxed{b(t)=\frac{1}{\mu}\sin(\mu t)}$$
De même, en Q21 le terme en $\sigma$ disparaît et la parité du cosinus donne $a(t)=\cos(\mu t)$.

### Q24
> [!INDICATION]
> Développer le produit scalaire du vecteur solution avec lui-même. La base utilisée dans le plan est-elle nécessairement orthogonale ?

#### Solution
Notons $U=X_0$ et $V=AX_0$. À partir des deux coefficients précédents,
$$X(t)=\cos(\mu t)U+\frac{\sin(\mu t)}{\mu}V.$$
En prenant le carré de la norme, on doit conserver le terme croisé :
$$
\|X(t)\|^2
=\cos^2(\mu t)\|U\|^2
+\frac{\sin(2\mu t)}{\mu}\langle U,V\rangle
+\frac{\sin^2(\mu t)}{\mu^2}\|V\|^2.
$$
On a utilisé $2\sin(\mu t)\cos(\mu t)=\sin(2\mu t)$. À $t=0$, on retrouve bien $\|X_0\|^2$.

### Q25
> [!INDICATION]
> Dériver séparément les coefficients des deux normes au carré et celui du produit scalaire. Regrouper les termes ayant la même phase.

#### Solution
Pour les termes diagonaux, les règles de dérivation et la formule de l’angle double donnent
$$
\begin{aligned}
\frac{\mathrm d}{\mathrm dt}\cos^2(\mu t)&=-\mu\sin(2\mu t),\\
\frac{\mathrm d}{\mathrm dt}\sin^2(\mu t)&=\mu\sin(2\mu t).
\end{aligned}
$$
Pour le terme croisé, la dérivée de $\sin(2\mu t)/\mu$ vaut $2\cos(2\mu t)$. En rassemblant les deux termes proportionnels à $\sin(2\mu t)$, on obtient
$$\boxed{\frac{\mathrm d}{\mathrm dt}\|X(t)\|^2=2\cos(2\mu t)\langle U,V\rangle+\frac{\sin(2\mu t)}{\mu}\bigl(\|V\|^2-\mu^2\|U\|^2\bigr)}$$
C’est la formule demandée avec $U=X_0$ et $V=AX_0$.

### Q26
> [!INDICATION]
> Dans le plan de la trajectoire, traduire l’appartenance à un cercle de centre fixé en une condition sur une fonction réelle.

> [!INDICATION]
> Pour séparer les deux coefficients de Q25, choisir deux instants où un seul des termes trigonométriques subsiste.

#### Solution
Le plan est $\operatorname{Vect}(U,V)$, muni de la norme euclidienne de l’espace ambiant. La trajectoire y est tracée dans un cercle **centré à l’origine** exactement lorsque la norme est constante, ou, de manière équivalente, lorsque la dérivée de son carré est identiquement nulle.

Supposons cette dérivée nulle. En $t=0$, Q25 donne $2\langle U,V\rangle=0$. En $t=\pi/(4\mu)$, l’angle double vaut $\pi/2$ : on obtient $\|V\|^2-\mu^2\|U\|^2=0$. Comme $\mu>0$, on peut passer aux normes. Réciproquement, si ces deux conditions sont satisfaites, la formule de Q25 s’annule à tout instant. Ainsi le critère est
$$\boxed{U\perp V\quad\text{et}\quad\|V\|=\mu\|U\|}$$

**Interprétation.** La trajectoire a pour paramétrage $U\cos(\mu t)+(V/\mu)\sin(\mu t)$. Les deux vecteurs qui multiplient le cosinus et le sinus doivent être orthogonaux et de même longueur. Dans ce cas, après division par $\|U\|$, ils forment une base orthonormée du plan : on parcourt bien tout le cercle de rayon $\|U\|$.

## Partie III — Étude des trajectoires sphériques

On appellera sphérique une trajectoire contenue dans une sphère, éventuellement de rayon zéro. Le centre n’est pas fixé a priori. La distinction entre **centre quelconque** et **origine** intervient surtout en III.B et III.C.

### III.A — Cas des matrices antisymétriques

### III.A.1) Propriété directe

### Q27
> [!INDICATION]
> Quelle est la taille du produit $X^\top AY$ ? Appliquer la règle de transposition d’un produit.

#### Solution
Les trois facteurs ont pour tailles $1\times n$, $n\times n$ et $n\times1$. Leur produit est une matrice de taille $1\times1$. Elle coïncide avec sa transposée. Or
$$(X^\top AY)^\top=Y^\top A^\top X.$$
On obtient donc **$X^\top AY=Y^\top A^\top X$**. Il n’y a aucune hypothèse de symétrie sur $A$ à ce stade.

### Q28
> [!INDICATION]
> Prendre deux vecteurs égaux dans Q27 et utiliser l’hypothèse faite sur la transposée.

#### Solution
Pour $Y=X$, l’égalité de Q27 donne $X^\top AX=X^\top A^\top X$. Si la matrice est antisymétrique, le membre de droite est l’opposé du membre de gauche. Le seul réel égal à son opposé est zéro. Ainsi
$$\boxed{X^\top AX=0\quad\text{pour tout }X}$$
Géométriquement, $AX$ est orthogonal à $X$.

### III.A.2) Réciproque

### Q29
> [!INDICATION]
> Évaluer l’hypothèse sur une somme de vecteurs. Dans le développement, quels termes restent à étudier ?

> [!INDICATION]
> Une fois les termes croisés réunis en un produit scalaire, utiliser la liberté de choix du second vecteur.

#### Solution
Notons $q(X)=X^\top AX$. Par hypothèse, $q(X+Y)$ est nul, tout comme $q(X)$ et $q(Y)$. En soustrayant les termes purs, on trouve
$$
\begin{aligned}
0&=X^\top AY+Y^\top AX\\
&=Y^\top(A^\top+A)X,
\end{aligned}
$$
la seconde écriture résultant de Q27. Pour $X$ fixé, le vecteur $(A^\top+A)X$ est donc orthogonal à **tout** $Y$. En choisissant $Y=(A^\top+A)X$, on voit que sa norme au carré est nulle. On a bien **$AX=-A^\top X$**.

> [!METHODE]
> Passer de $q(X)$ à $q(X+Y)-q(X)-q(Y)$ fait apparaître les termes bilinéaires. Cela permet d’exploiter une hypothèse quadratique connue pour tous les vecteurs.

### Q30
> [!INDICATION]
> Se rappeler comment on lit les colonnes d’une matrice à partir de son action sur des vecteurs particuliers.

#### Solution
Par Q29, $A$ et $-A^\top$ envoient chaque vecteur de la base canonique sur le même vecteur. Pour le $j$-ième vecteur de base, ce vecteur image est précisément la $j$-ième colonne de la matrice. L’égalité colonne à colonne donne $A=-A^\top$. **La matrice est antisymétrique.**

### III.A.3) Trajectoires sphériques

### Q31
> [!INDICATION]
> Écrire le carré de la norme comme un produit scalaire, le dériver et remplacer la vitesse au moyen du système.

#### Solution
Par bilinéarité et symétrie du produit scalaire,
$$
\begin{aligned}
\frac{\mathrm d}{\mathrm dt}\langle X(t),X(t)\rangle
&=2\langle X(t),X'(t)\rangle\\
&=2X(t)^\top AX(t).
\end{aligned}
$$
Par Q28, cette expression est nulle pour une matrice antisymétrique. La norme au carré est donc constante, de valeur initiale $\|X(0)\|^2$. En prenant la racine positive, on trouve
$$\boxed{\|X(t)-0\|=\|X(0)\|}$$
On a exhibé un centre et un rayon. Il n’est pas nécessaire que la trajectoire parcoure toute la sphère. Le cas $X(0)=0$ donne le point origine.

### III.B — Caractérisation du cas où les trajectoires sont sphériques en dimension 2

### Q32
> [!INDICATION]
> Pour appliquer la partie II, chercher un majorant de la distance à l’origine à partir du centre et du rayon de chaque trajectoire.

#### Solution
Pour une condition initiale donnée, l’hypothèse fournit un centre $Z$ et un rayon $r$. On a donc $\|X(t)-Z\|=r$ pour tout $t$. L’inégalité triangulaire appliquée à $X(t)=(X(t)-Z)+Z$ donne
$$\|X(t)\|\le r+\|Z\|.$$
Ce majorant ne dépend pas du temps. Comme l’argument vaut pour chaque condition initiale, on peut appliquer Q15 : **aucune valeur propre réelle non nulle n’est possible**. Le majorant, lui, n’a pas à être commun à toutes les conditions initiales.

### Q33
> [!INDICATION]
> En supposant le polynôme caractéristique scindé, déterminer la diagonale d’une forme triangulaire réelle de $A$.

> [!INDICATION]
> Examiner ce que produirait un vecteur appartenant à $\ker(A^2)$ sans appartenir à $\ker A$. Comparer avec Q17.

#### Solution
Si le polynôme de degré 2 est scindé sur $\mathbb R$, ses deux racines sont réelles, donc nulles par Q32. Prenons un vecteur propre et complétons-le en une base de $\mathbb R^2$. La droite portée par ce vecteur étant stable, la matrice dans cette base est triangulaire supérieure. Ses coefficients diagonaux sont ses valeurs propres ; elle est donc de la forme
$$T=\begin{pmatrix}0&d\\0&0\end{pmatrix}.$$
Le produit $T^2$ est nul, et la similitude donne bien $A^2=0$.

Pour tout $X$ tel que $AX=0$, on a aussi $A^2X=0$, ce qui donne une première inclusion des noyaux. Si l’inclusion était stricte, on pourrait prendre $X_0\in\ker(A^2)\setminus\ker A$. Q17 donnerait alors la droite non bornée paramétrée par $X_0+tAX_0$, en contradiction avec Q32 et son majorant. Finalement,
$$\ker A=\ker(A^2).$$
Or $\ker(A^2)=\mathbb R^2$ puisque $A^2=0$. La matrice $A$ annulerait donc tout vecteur : cela contredit $A\ne0$. **L’hypothèse de scindement réel est exclue.**

> [!PIEGE]
> Le carré nul ne suffit pas, à lui seul, pour affirmer que la matrice est nulle. C’est la bornitude des trajectoires qui exclut ici le cas d’une inclusion stricte des noyaux.

### Q34
> [!INDICATION]
> Préciser d’abord le nombre et la nature des racines du polynôme caractéristique sur $\mathbb C$. Appliquer ensuite la proposition 1.

> [!INDICATION]
> Calculer le carré dans une base propre complexe : quelle particularité a la matrice obtenue ?

#### Solution
Un polynôme réel de degré 2 non scindé sur $\mathbb R$ a deux racines non réelles conjuguées. Elles sont distinctes, donc la matrice $A$ possède une base propre sur $\mathbb C$.

De plus toutes les trajectoires sont bornées sur $\mathbb R$. La proposition 1 de l’énoncé impose une partie réelle nulle à chacune des racines ; elles s’écrivent $i\mu$ et $-i\mu$, où l’on choisit $\mu>0$.

La matrice diagonale dans la base propre est
$$D=\begin{pmatrix}i\mu&0\\0&-i\mu\end{pmatrix}.$$
Son carré est $-\mu^2 I_2$. Si $A=PDP^{-1}$, alors $A^2=PD^2P^{-1}$, et la conjugaison laisse inchangée une matrice scalaire. D’où l’égalité, qui est aussi une égalité de matrices réelles,
$$\boxed{A^2=-\mu^2 I_2}$$

### Q35
> [!INDICATION]
> Appliquer II.C à un vecteur initial non nul grâce à Q34. Comparer les points de la trajectoire à une demi-période d’intervalle.

> [!INDICATION]
> Si deux points opposés sont sur le même cercle de centre $Z$, comparer leurs distances au carré à $Z$. Utiliser ensuite deux valeurs de la phase.

#### Solution
On travaille ici dans $\mathbb R^2$. Le vecteur nul vérifie l’égalité demandée. Prenons donc $X_0\ne0$. Comme $(A^2+\mu^2I_2)X_0=0$, on se trouve dans le cas de II.C avec $\varphi=\pi/2$. Les vecteurs $U=X_0$ et $V=AX_0$ forment une base du plan par Q19, et le mouvement s’écrit
$$X(t)=\cos(\mu t)U+\frac{\sin(\mu t)}{\mu}V.$$
Une translation du temps de $\pi/\mu$ change simultanément le signe des deux coefficients : le point opposé à $X(t)$ est donc lui aussi sur la trajectoire.

L’hypothèse de sphéricité donne un cercle de centre $Z$, **pas nécessairement supposé nul**. Les points $X(t)$ et $-X(t)$ ayant même distance à $Z$, on a
$$\|X(t)-Z\|^2=\|X(t)+Z\|^2.$$
En développant, on obtient $\langle X(t),Z\rangle=0$ à tout instant. À l’instant zéro, cela rend $Z$ orthogonal à $U$. À l’instant $\pi/(2\mu)$, cela rend $Z$ orthogonal à $V/\mu$.

Ces deux directions engendrent $\mathbb R^2$ : le centre est donc l’origine. On peut appliquer le critère de Q26 (proposition 2), qui donne en particulier
$$\boxed{\langle X_0,AX_0\rangle=0}$$

> [!METHODE]
> Quand le centre d’un cercle est inconnu, deux points opposés fournissent une contrainte sur ce centre : il appartient à la médiatrice de leur segment. Deux directions indépendantes suffisent ici à le déterminer.

### Q36
> [!INDICATION]
> Pour la nécessité, traduire la conclusion de Q35 sous forme matricielle. Pour la suffisance, repérer le résultat de III.A qui ne dépend pas de la dimension.

#### Solution
Si toutes les trajectoires sont sphériques et $A\ne0$, la question précédente affirme que $X_0^\top AX_0=0$ pour tout vecteur réel $X_0$. C’est exactement l’hypothèse de III.A.2 : la matrice est antisymétrique. Si $A=0$, elle est antisymétrique également, et toutes les solutions sont constantes.

Inversement, dès que $A$ est antisymétrique, Q31 donne une distance à l’origine constante, pour toute condition initiale. On a donc montré **l’équivalence en dimension 2**. La suffisance vaut dans toutes les dimensions ; c’est la nécessité qu’on vient d’établir dans le plan.

### III.C — Systèmes différentiels à trajectoires sphériques en dimension 3

### Q37
> [!INDICATION]
> Fixer le premier facteur du produit vectoriel et écrire les composantes de l’image d’un vecteur. Les coefficients de ces composantes donnent la matrice.

#### Solution
Le produit vectoriel est bilinéaire. En fixant $\omega$, on obtient donc une application linéaire de $\mathbb R^3$ vers $\mathbb R^3$. Dans la base canonique directe, la première composante de $\omega\wedge x$ est $\omega_2x_3-\omega_3x_2$ ; les deux suivantes s’en déduisent par permutation cyclique. La matrice est
$$
\begin{pmatrix}
0&-\omega_3&\omega_2\\
\omega_3&0&-\omega_1\\
-\omega_2&\omega_1&0
\end{pmatrix}.
$$
Chaque coefficient est l’opposé de son symétrique par rapport à la diagonale. **L’endomorphisme $f_\omega$ est antisymétrique.**

### Q38
> [!INDICATION]
> Distinguer d’abord le cas de deux vecteurs $y,z$ colinéaires. Sinon, choisir une base orthonormée adaptée à leur plan comme le propose l’énoncé.

> [!INDICATION]
> Dans cette base, calculer $y\wedge z$ avant d’introduire les composantes de $x$ ; comparer ensuite les deux membres dans le plan de $y,z$.

#### Solution
Si $y=0$, les deux membres sont nuls. Si $y\ne0$ et $z=\lambda y$, alors $y\wedge z=0$ et les deux termes du membre de droite se compensent. L’identité est donc vraie dans le cas lié.

Dans le cas libre, choisissons $e_2$ unitaire porté par $y$. Dans le plan de $y,z$, choisissons $e_3$ unitaire et orthogonal à $e_2$.

Avec $e_1=e_2\wedge e_3$, la base $(e_1,e_2,e_3)$ est orthonormée directe.

Écrivons $y=y_2e_2$ et $z=z_2e_2+z_3e_3$. Il vient $y\wedge z=y_2z_3e_1$. En notant $x_j$ les coordonnées de $x$, on en déduit
$$x\wedge(y\wedge z)=y_2z_3(x_3e_2-x_2e_3).$$
De l’autre côté, le produit scalaire se lit en coordonnées orthonormées :
$$
\begin{aligned}
\langle x,z\rangle y-\langle x,y\rangle z
&=(x_2z_2+x_3z_3)y_2e_2-x_2y_2(z_2e_2+z_3e_3)\\
&=y_2z_3(x_3e_2-x_2e_3).
\end{aligned}
$$
Les deux expressions coïncident, ce qui prouve **la formule du double produit vectoriel**.

### Q39
> [!INDICATION]
> Dériver le produit scalaire avec le vecteur fixe $\omega$. Tester séparément l’orthogonalité des deux termes de la vitesse avec ce vecteur.

#### Solution
Le vecteur $\omega$ ne dépendant pas du temps, la dérivée cherchée est $\langle X'(t),\omega\rangle$. D’après l’équation de $X$,
$$\langle X',\omega\rangle=\langle\omega\wedge X,\omega\rangle+\langle X,\omega\rangle\langle v,\omega\rangle.$$
Le produit vectoriel est orthogonal à son premier facteur, et $v\perp\omega$ par hypothèse. Les deux termes sont donc nuls. En posant $K=\langle X(0),\omega\rangle$, on obtient l’invariant
$$\boxed{\langle X(t),\omega\rangle=K}$$

**Lecture géométrique.** La trajectoire est contenue dans le plan affine d’équation $\langle x,\omega\rangle=K$. Cette information seule ne la rend pas sphérique, mais elle permet de choisir un centre dans ce plan.

### Q40
> [!INDICATION]
> Développer la distance au carré au point $a$. Dans le terme croisé, isoler la partie dont Q39 garantit la constance.

#### Solution
Comme $\omega\ne0$, le réel $\alpha=K/\|\omega\|^2$ est bien défini. Pour la trajectoire considérée, $\alpha$ et $a$ sont constants. Le développement usuel donne
$$
\begin{aligned}
\|X-a\|^2
&=\|X\|^2-2\langle X,a\rangle+\|a\|^2\\
&=\|X\|^2-2\alpha\langle X,\omega\rangle-2\alpha\langle X,\omega\wedge v\rangle+\|a\|^2.
\end{aligned}
$$
En remplaçant $\langle X,\omega\rangle$ par $K$, on obtient l’expression demandée avec
$$\boxed{C=\|a\|^2-2\alpha K}$$
La valeur de $C$ peut dépendre de la condition initiale ; l’essentiel est qu’elle ne dépende pas de $t$.

### Q41
> [!INDICATION]
> Dériver la formule de Q40 avant de développer la vitesse. Dans chacun des deux produits scalaires obtenus, chercher le terme nul par orthogonalité.

#### Solution
La constante $C$ disparaît à la dérivation ; il reste
$$\frac{\mathrm d}{\mathrm dt}\|X-a\|^2=2\langle X',X\rangle-2\alpha\langle X',\omega\wedge v\rangle.$$
Pour le premier produit scalaire, le terme en $\omega\wedge X$ est nul car il est orthogonal à $X$. Pour le second, le terme porté par $v$ est nul car $v\perp(\omega\wedge v)$. On a donc
$$
\begin{aligned}
\langle X',X\rangle&=\langle X,\omega\rangle\langle X,v\rangle,\\
\langle X',\omega\wedge v\rangle&=\langle\omega\wedge X,\omega\wedge v\rangle.
\end{aligned}
$$
Par substitution,
$$\boxed{\frac{\mathrm d}{\mathrm dt}\|X-a\|^2=2\langle X,\omega\rangle\langle X,v\rangle-2\alpha\langle\omega\wedge X,\omega\wedge v\rangle}$$

### Q42
> [!INDICATION]
> Écrire le produit mixte comme un déterminant. Effectuer une permutation cyclique qui isole $X$ dans un produit scalaire.

> [!INDICATION]
> Avant d’appliquer Q38, contrôler l’ordre des facteurs du double produit vectoriel.

#### Solution
Dans l’orientation canonique, $\det(u,v,w)=\langle u\wedge v,w\rangle$. La permutation cyclique des trois colonnes ne change pas le déterminant. On peut ainsi déplacer le produit vectoriel :
$$
\begin{aligned}
\langle\omega\wedge X,\omega\wedge v\rangle
&=\det(\omega,X,\omega\wedge v)\\
&=\det(X,\omega\wedge v,\omega)\\
&=\langle X,(\omega\wedge v)\wedge\omega\rangle.
\end{aligned}
$$
Le vecteur à calculer dans la dernière ligne est l’opposé de $\omega\wedge(\omega\wedge v)$. D’après Q38,
$$\omega\wedge(\omega\wedge v)=\langle\omega,v\rangle\omega-\|\omega\|^2v.$$
L’orthogonalité de $v$ et $\omega$ annule le premier terme. Le changement d’ordre fournit alors $(\omega\wedge v)\wedge\omega=\|\omega\|^2v$, d’où
$$\boxed{\langle\omega\wedge X,\omega\wedge v\rangle=\|\omega\|^2\langle X,v\rangle}$$

### Q43
> [!INDICATION]
> Réunir Q39 et Q42 dans la dérivée de Q41. Relire la définition de $\alpha$, puis identifier le rayon à l’instant initial.

#### Solution
Le premier terme de Q41 contient le facteur $K$ ; dans le second, Q42 fait apparaître $\|\omega\|^2$. En factorisant,
$$\frac{\mathrm d}{\mathrm dt}\|X-a\|^2=2\bigl(K-\alpha\|\omega\|^2\bigr)\langle X,v\rangle.$$
Or $\alpha\|\omega\|^2=K$. La distance au carré au point $a$ est donc constante sur $\mathbb R$. On peut prendre **le centre $a$ et le rayon $r=\|X(0)-a\|$** : la trajectoire est sphérique.

**Pourquoi ce centre ?** La formule de Q38 donne $\omega\wedge a=-Kv$. Par suite, le vecteur translaté $Y=X-a$ vérifie $Y'=\omega\wedge Y$. Dans ces nouvelles coordonnées, on retrouve l’endomorphisme antisymétrique de Q37. De plus, $\langle a,\omega\rangle=K$, donc $Y$ reste orthogonal à $\omega$. Si le rayon est non nul, la trajectoire se situe sur le cercle obtenu en coupant la sphère par le plan de Q39.

## Bilan

- **Passer au plan de phase.** Une énergie constante fournit un niveau contenant la trajectoire ; la solution paramétrée permet de distinguer un niveau entier, une branche ou un point.
- **Résoudre dans un sous-espace stable.** Écrire $X$ dans une base de cet espace, calculer $AX$, puis identifier les coefficients de $X'=AX$. La preuve de liberté de la famille est ce qui autorise cette identification.
- **Tester la bornitude sur le bon domaine.** Un terme exponentiel décroissant en temps positif peut diverger en temps négatif. Avec une oscillation, choisir des instants de même phase isole le facteur de croissance.
- **Distinguer centre imposé et centre à trouver.** L’antisymétrie garantit une distance constante à l’origine. En dimension 2, la symétrie du mouvement après une demi-période permet de revenir à ce cas. Dans l’exemple de dimension 3, le centre $a$ vaut zéro lorsque $K=0$ et s’en écarte lorsque $K\ne0$. Toutes les trajectoires de $g$ sont sphériques. Pour $x=\omega+v$, on a $\langle x,g(x)\rangle=\|\omega\|^2\|v\|^2>0$, ce qui exclut l’antisymétrie de cet endomorphisme.
