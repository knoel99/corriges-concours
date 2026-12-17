# Centrale-Supélec MP — Maths 2 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Mathématiques 2 du concours Centrale-Supélec, filière MP, session 2018 (4 heures, calculatrices autorisées). Le sujet s'intitule « Fonctions harmoniques et problème de Dirichlet » et comporte **cinq parties, 44 questions** :

- **Partie I (Q1–Q4)** : structure d'espace vectoriel de $\mathcal H(U)$, stabilité par dérivation, caractérisation des $f$ harmoniques telles que $f^2$ soit harmonique ;
- **Partie II (Q5–Q20)** : exemples de fonctions harmoniques sur $\mathbb R^2$ — variables séparées cartésiennes, laplacien en coordonnées polaires, fonctions radiales, séparation en polaires (équation d'Euler) ;
- **Partie III (Q21–Q25)** : principe du maximum faible pour le laplacien sur un ouvert borné de $\mathbb R^n$, unicité pour le problème de Dirichlet ;
- **Partie IV (Q26–Q37)** : lien entre fonctions développables en série entière sur un disque de $\mathbb R^2$ et fonctions harmoniques (parties réelle et imaginaire, produit $uv$, conjuguée harmonique), propriété de la moyenne, maximum du module, théorème de d'Alembert-Gauss ;
- **Partie V (Q38–Q44)** : résolution explicite du problème de Dirichlet dans le disque unité par le noyau de Poisson.

**Notions mobilisées** : calcul différentiel (laplacien, gradient, théorème de Schwarz), équations différentielles linéaires du second ordre et équations d'Euler, séries entières (rayon, dérivation et primitive terme à terme), intégration sur un segment, continuité uniforme (Heine). **Difficulté et gestion du temps** : 4 h pour 44 questions, environ 5 minutes par question en moyenne. Les parties I et III sont indépendantes et très abordables (Q1–Q4, Q21–Q25 rapportent vite) ; la partie II est un enchaînement de calculs sans piège majeur ; la partie IV repose sur un critère admis qu'il faut savoir appliquer (Q28, Q30) ; la partie V est la synthèse la plus délicate (Q42–Q44). **Questions à ne pas manquer** : Q1–Q4, Q10–Q12, Q15–Q17, Q21–Q25, Q28–Q29, Q32–Q36, Q39–Q41. Aucune figure n'est requise : le texte suffit à déterminer chaque réponse. Mode d'emploi de ce guidé : chercher seul, lire l'indication en cas de blocage, réessayer, puis seulement lire la solution.

## Partie I — Fonctions harmoniques : quelques propriétés

Cette partie est une mise en route formelle : linéarité du laplacien (Q1), stabilité par dérivation (Q2), formule du laplacien d'un carré (Q3), contre-exemple sur le produit (Q4). **Rappel de cours** : pour $f,g$ de classe $\mathcal C^2$,

$$\Delta(fg)=f\,\Delta g+g\,\Delta f+2\nabla f\cdot\nabla g\quad\text{et}\quad \Delta(f^2)=2f\,\Delta f+2\|\nabla f\|^2.$$

### Q1
> [!INDICATION]
> Le laplacien est un opérateur linéaire : écrire $\Delta(af+bg)$ en fonction de $\Delta f$ et $\Delta g$.

> [!INDICATION]
> Vérifier les deux axiomes d'un sous-espace vectoriel : la fonction nulle est dedans, et toute combinaison linéaire de deux éléments y reste.

#### Solution
Le laplacien est linéaire : pour $f,g\in\mathcal C^2(U,\mathbb R)$ et $a,b\in\mathbb R$,

$$\Delta(af+bg)=a\,\Delta f+b\,\Delta g.$$

La fonction nulle vérifie $\Delta 0=0$. Si $f,g\in\mathcal H(U)$, alors $\Delta(af+bg)=a\cdot0+b\cdot0=0$, donc $af+bg\in\mathcal H(U)$. Ainsi

$$\boxed{\mathcal H(U)\ \text{est un sous-espace vectoriel de}\ \mathcal C^2(U,\mathbb R).}$$

> [!METHODE]
> Pour montrer qu'un ensemble de fonctions est un espace vectoriel défini par une équation linéaire ($\Delta f=0$), on vérifie toujours : la fonction nulle convient, et la propriété est stable par combinaison linéaire.

### Q2
> [!INDICATION]
> Sur une fonction $\mathcal C^\infty$, les dérivées partielles commutent (théorème de Schwarz) : on peut intervertir $\Delta$ et n'importe quelle dérivée partielle.

#### Solution
Soit $\alpha$ un multi-indice. Comme $f$ est $\mathcal C^\infty$ et $\Delta f=0$, Schwarz donne

$$\Delta(\partial^\alpha f)=\partial^\alpha(\Delta f)=\partial^\alpha(0)=0.$$

Donc $\partial^\alpha f\in\mathcal H(U)$ pour tout $\alpha$ : **toute dérivée partielle à tout ordre de $f$ est harmonique**.

### Q3
> [!INDICATION]
> Calculer $\Delta(f^2)$ avec la formule de Laplace du carré ; il reste une condition sur le gradient de $f$.

> [!INDICATION]
> $\nabla f=0$ sur un ouvert connexe (ici connexe par arcs) entraîne $f$ constante — c'est le théorème fondamental du calcul différentiel.

#### Solution
Puisque $\Delta f=0$,

$$\Delta(f^2)=2f\,\Delta f+2\|\nabla f\|^2=2\|\nabla f\|^2.$$

Donc $f^2\in\mathcal H(U)$ si et seulement si $\nabla f=0$ sur $U$. Comme $U$ est connexe par arcs, donc connexe, ceci équivaut à $f$ constante. Réciproquement, si $f$ est constante, $f$ et $f^2$ sont harmoniques. Conclusion :

$$\boxed{f\ \text{et}\ f^2\ \text{harmoniques}\ \Longleftrightarrow\ f\ \text{constante sur}\ U.}$$

> [!PIEGE]
> Ne pas oublier l'hypothèse de connexité : sans elle, $f$ serait seulement localement constante (constante sur chaque composante connexe).

### Q4
> [!INDICATION]
> Une fonction affine, par exemple la première coordonnée, a un laplacien nul.

> [!INDICATION]
> Pour le produit : développer $\Delta(fg)$ ; le terme de gradient ne s'annule pas en général. Tester $f=g=x_1$.

#### Solution
$f:x\mapsto x_1$ est $\mathcal C^\infty$, non constante, et $\Delta f=0$ : c'est un élément non constant de $\mathcal H(U)$.

Le produit n'est pas harmonique en général : si $f,g\in\mathcal H(U)$,

$$\Delta(fg)=f\,\Delta g+g\,\Delta f+2\nabla f\cdot\nabla g=2\,\nabla f\cdot\nabla g.$$

Avec $f=g=x_1$ sur $\mathbb R^n$ : $fg=x_1^2$ et

$$\Delta(x_1^2)=2\neq0.$$

**Le produit de deux fonctions harmoniques n'est pas une fonction harmonique en général.**

> [!METHODE]
> Retenir la formule $\Delta(fg)=f\Delta g+g\Delta f+2\nabla f\cdot\nabla g$ : elle dit que le produit de deux harmoniques est harmonique si et seulement si $\nabla f\cdot\nabla g=0$.

## Partie II — Exemples de fonctions harmoniques

Cette partie construit des exemples explicites par **séparation des variables**. **Rappels de cours** : solutions de $z''+\lambda z=0$ selon le signe de $\lambda$ (constantes/affines si $\lambda=0$, exponentielles si $\lambda<0$, sinus/cosinus si $\lambda>0$) ; la dérivation en chaîne en polaires ; l'équation d'Euler $r^2z''+rz'+az=0$ se ramène à coefficients constants par $t=\ln r$.

## II.A — Variables séparées en coordonnées cartésiennes

### Q5
> [!INDICATION]
> Écrire $\Delta f=0$ avec $f(x,y)=u(x)v(y)$ : une équation du type $u''(x)v(y)+u(x)v''(y)=0$ pour tout $(x,y)$.

> [!INDICATION]
> Choisir un $y_0$ où $v$ ne s'annule pas pour exprimer $u''(x)$ proportionnellement à $u(x)$ ; le coefficient est une constante $\lambda$. Conclure de même pour $v$ avec un $x_0$ où $u$ ne s'annule pas.

#### Solution
L'harmonicité s'écrit, pour tout $(x,y)$ :

$$u''(x)\,v(y)+u(x)\,v''(y)=0. \qquad (\star)$$

Soit $y_0$ avec $v(y_0)\neq0$. Alors $(\star)$ donne $u''(x)=-\lambda u(x)$ pour tout $x$, avec $\lambda=v''(y_0)/v(y_0)$ : ainsi $u''+\lambda u=0$ sur $\mathbb R$. En reportant dans $(\star)$, $u(x)v''(y)=\lambda u(x)v(y)$ pour tout $(x,y)$ ; avec $x_0$ tel que $u(x_0)\neq0$, on obtient $v''-\lambda v=0$ sur $\mathbb R$. D'où

$$\boxed{\exists\lambda\in\mathbb R,\quad u''+\lambda u=0\ \text{et}\ v''-\lambda v=0.}$$

> [!PIEGE]
> Le nombre $\lambda$ est le même pour $u$ et $v$, avec des signes opposés dans les équations : $u''+\lambda u=0$ et $v''-\lambda v=0$. C'est la condition de séparation.

### Q6
> [!INDICATION]
> Résoudre les deux équations différentielles de Q5 en discutant selon le signe de $\lambda$.

#### Solution
- $\lambda=0$ : $u(x)=ax+b$, $v(y)=cy+d$, donc

$$f(x,y)=(ax+b)(cy+d);$$

- $\lambda=\omega^2>0$ : $u(x)=A\cos(\omega x)+B\sin(\omega x)$ et $v(y)=Ce^{\omega y}+De^{-\omega y}$ ;
- $\lambda=-\omega^2<0$ : $u(x)=Ae^{\omega x}+Be^{-\omega x}$ et $v(y)=C\cos(\omega y)+D\sin(\omega y)$.

Réciproquement, ces produits sont bien harmoniques (vérification directe), ce sont donc toutes les harmoniques non nulles à variables séparables.

## II.B — Coordonnées polaires

### Q7
> [!INDICATION]
> $g$ est la composée de $f$ avec l'application polaire ; vérifier le domaine d'arrivée de celle-ci quand $r>0$.

#### Solution
$(r,\theta)\mapsto(r\cos\theta,r\sin\theta)$ est $\mathcal C^\infty$ de $\mathbb R_+^*\times\mathbb R$ dans $\mathbb R^2\setminus\{(0,0)\}$ (l'origine est évitée car $r>0$). Par composition avec $f\in\mathcal C^2(\mathbb R^2\setminus\{(0,0)\})$, $g$ est $\mathcal C^2$ sur $\mathbb R_+^*\times\mathbb R$.

### Q8
> [!INDICATION]
> Dériver $g(r,\theta)=f(r\cos\theta,r\sin\theta)$ par rapport à $r$ puis à $\theta$ (chain rule).

#### Solution
En notant $f_x,f_y$ les dérivées de $f$ évaluées en $(r\cos\theta,r\sin\theta)$ :

$$\frac{\partial g}{\partial r}(r,\theta)=\cos\theta\,f_x+\sin\theta\,f_y$$

$$\frac{\partial g}{\partial \theta}(r,\theta)=-r\sin\theta\,f_x+r\cos\theta\,f_y$$

### Q9
> [!INDICATION]
> Dériver encore une fois les expressions de Q8 ; ne pas oublier les dérivées des coefficients $\cos\theta$, $-r\sin\theta$, etc.

#### Solution
Toujours au point $(r\cos\theta,r\sin\theta)$ :

$$\frac{\partial^2 g}{\partial r^2}(r,\theta)=\cos^2\theta\,f_{xx}+2\sin\theta\cos\theta\,f_{xy}+\sin^2\theta\,f_{yy}$$

$$\frac{\partial^2 g}{\partial \theta^2}(r,\theta)=r^2\sin^2\theta\,f_{xx}-2r^2\sin\theta\cos\theta\,f_{xy}+r^2\cos^2\theta\,f_{yy}-r\cos\theta\,f_x-r\sin\theta\,f_y$$

### Q10
> [!INDICATION]
> Former la combinaison $r^2 g_{rr}+g_{\theta\theta}+r g_r$ à partir de Q8–Q9 ; les termes parasites se compensent.

> [!INDICATION]
> Il doit rester $r^2(f_{xx}+f_{yy})$ ; conclure avec $r>0$.

#### Solution
En combinant Q8 et Q9, les termes en $f_{xy}$, $f_x$, $f_y$ se compensent :

$$r^2\frac{\partial^2 g}{\partial r^2}+\frac{\partial^2 g}{\partial\theta^2}+r\frac{\partial g}{\partial r}=r^2\bigl(f_{xx}+f_{yy}\bigr)=r^2\,\Delta f.$$

Comme $r>0$, $f\in\mathcal H(\mathbb R^2\setminus\{(0,0)\})$ si et seulement si, pour tout $(r,\theta)\in\mathbb R_+^*\times\mathbb R$,

$$\boxed{r^2\frac{\partial^2 g}{\partial r^2}(r,\theta)+\frac{\partial^2 g}{\partial\theta^2}(r,\theta)+r\frac{\partial g}{\partial r}(r,\theta)=0.}$$

> [!METHODE]
> Formule à retenir : en polaires dans $\mathbb R^2$, $\Delta f=\frac{1}{r^2}\Bigl(r^2g_{rr}+g_{\theta\theta}+rg_r\Bigr)$. Elle se retrouve en combinant les dérivées premières et secondes.

### Q11
> [!INDICATION]
> Si $g$ est indépendante de $\theta$, poser $g(r,\theta)=w(r)$ ; l'équation de Q10 devient une équation en $r$ seul.

> [!INDICATION]
> Reconnaître $(r w')'=0$ ; intégrer deux fois.

#### Solution
Avec $g(r,\theta)=w(r)$, Q10 donne $r^2w''(r)+rw'(r)=0$, soit $(rw')'=0$. Donc $rw'=a$, $w'=a/r$, puis $w(r)=a\ln r+b$. Les harmoniques radiales sont exactement

$$\boxed{f(x,y)=a\ln\|(x,y)\|+b,\qquad a,b\in\mathbb R.}$$

### Q12
> [!INDICATION]
> Utiliser la forme de Q11 avec deux constantes ; écrire les deux conditions aux cercles de rayons $r_1$ et $r_2$.

> [!INDICATION]
> Résoudre le système linéaire $2\times2$ en les constantes (il est inversible car $r_1\neq r_2$).

#### Solution
Cherchons $f(x,y)=\alpha\ln\|(x,y)\|+\beta$. Les conditions s'écrivent $\alpha\ln r_1+\beta=a$ et $\alpha\ln r_2+\beta=b$, d'où

$$\alpha=\frac{b-a}{\ln(r_2/r_1)},\qquad \beta=a-\alpha\ln r_1,$$

et finalement

$$\boxed{f(x,y)=a+(b-a)\,\frac{\ln\bigl(\|(x,y)\|/r_1\bigr)}{\ln(r_2/r_1)}.}$$

C'est une fonction de classe $\mathcal C^2$ sur $\mathbb R^2\setminus\{(0,0)\}$, harmonique d'après Q11, qui vaut $a$ sur le cercle de rayon $r_1$ et $b$ sur celui de rayon $r_2$.

## II.C — Variables polaires séparables

### Q13
> [!INDICATION]
> $f$ est univoque : les couples $(r,\theta)$ et $(r,\theta+2\pi)$ désignent le même point de $\mathbb R^2\setminus\{(0,0)\}$.

> [!INDICATION]
> Il existe un $r_0$ où $u(r_0)\neq0$ (sinon $f\equiv0$) ; diviser.

#### Solution
Pour tout $r>0$ et tout $\theta$, $(r\cos\theta,r\sin\theta)=(r\cos(\theta+2\pi),r\sin(\theta+2\pi))$, donc

$$u(r)v(\theta)=u(r)v(\theta+2\pi).$$

Comme $f\not\equiv0$, il existe $r_0>0$ avec $u(r_0)\neq0$, d'où $v(\theta)=v(\theta+2\pi)$ pour tout $\theta$ : **$v$ est $2\pi$-périodique**.

### Q14
> [!INDICATION]
> Appliquer Q10 à $g(r,\theta)=u(r)v(\theta)$ : on obtient $(r^2u''+ru')v+u v''=0$ pour tout $(r,\theta)$.

> [!INDICATION]
> Isoler en un $\theta_0$ où $v(\theta_0)\neq0$ pour obtenir l'équation en $r$ (II.1) avec une constante $\lambda$ ; puis en un $r_0$ où $u(r_0)\neq0$ pour obtenir (II.2).

#### Solution
D'après Q10, pour tout $(r,\theta)$ :

$$\bigl(r^2u''(r)+ru'(r)\bigr)v(\theta)+u(r)v''(\theta)=0.$$

Avec $\theta_0$ tel que $v(\theta_0)\neq0$, on obtient $r^2u''+ru'=-\frac{v''(\theta_0)}{v(\theta_0)}u=\lambda u$, soit (II.1). En reportant et avec $r_0$ tel que $u(r_0)\neq0$, on obtient $v''=-\lambda v$, soit (II.2). Donc

$$\boxed{\exists\lambda\in\mathbb R,\quad r^2u''+ru'-\lambda u=0\ \text{(II.1)}\quad\text{et}\quad v''+\lambda v=0\ \text{(II.2)}.}$$

### Q15
> [!INDICATION]
> Si $\lambda=0$, (II.2) est $z''=0$ ; quelles solutions sont $2\pi$-périodiques ?

#### Solution
$z''=0$ a pour solutions $z(\theta)=a\theta+b$ ; la $2\pi$-périodicité impose $a=0$. Les solutions $2\pi$-périodiques de (II.2) sont donc les **constantes**.

### Q16
> [!INDICATION]
> (II.1) avec $\lambda=0$ est une équation d'Euler : poser $t=\ln r$ et $Z(t)=z(e^t)$.

#### Solution
Avec $Z(t)=z(e^t)$, on a $r^2z''(r)+rz'(r)=Z''(t)$, donc l'équation devient $Z''=0$, d'où $Z(t)=At+B$ et

$$\boxed{z(r)=A\ln r+B.}$$

### Q17
> [!INDICATION]
> Combiner Q15 ($v$ constante) et Q16 ($u=A\ln r+B$) ; absorber les constantes.

#### Solution
$f(r\cos\theta,r\sin\theta)=c(A\ln r+B)=a\ln r+b$. Dans le cas $\lambda=0$, les harmoniques à variables polaires séparables sont donc

$$\boxed{f(x,y)=a\ln\|(x,y)\|+b.}$$

### Q18
> [!INDICATION]
> Résoudre $z''+\lambda z=0$ avec $\lambda\neq0$ ; discuter selon le signe de $\lambda$. Pour $\lambda<0$, écrire la condition de périodité sur les exponentielles. Pour $\lambda=\omega^2>0$, la solution $A\cos\omega\theta+B\sin\omega\theta$ est $2\pi$-périodique non nulle si et seulement si $\omega$ est un entier positif.

#### Solution
Si $\lambda=-\omega^2<0$, une solution $Ae^{\omega\theta}+Be^{-\omega\theta}$ qui est $2\pi$-périodique vérifie $A(e^{2\pi\omega}-1)e^{\omega\theta}+B(e^{-2\pi\omega}-1)e^{-\omega\theta}=0$ pour tout $\theta$, d'où $A=B=0$ : aucune solution périodique non nulle. Si $\lambda=\omega^2>0$, la $2\pi$-périodicité d'une solution non nulle de $A\cos\omega\theta+B\sin\omega\theta$ équivaut à $\omega\in\mathbb N^*$. Conclusion :

$$\boxed{\lambda=n^2,\ n\in\mathbb N^*,\quad\text{solutions}\quad \theta\mapsto A\cos(n\theta)+B\sin(n\theta).}$$

### Q19
> [!INDICATION]
> Justifier l'existence de $Z$ de classe $\mathcal C^2$ sur $\mathbb R$ avec $z(r)=Z(\ln r)$ : $r\mapsto\ln r$ est un difféomorphisme de $\mathbb R_+^*$ sur $\mathbb R$.

> [!INDICATION]
> Avec $Z$, (II.1) devient $Z''-\lambda Z=0$ (équation à coefficients constants) ; résoudre selon le signe de $\lambda$, puis revenir à $z$.

#### Solution
Posons $Z(t)=z(e^t)$ ; $Z$ est $\mathcal C^2$ sur $\mathbb R$ et $z(r)=Z(\ln r)$. On calcule $rz'=Z'(\ln r)$ et $r^2z''=Z''(\ln r)-Z'(\ln r)$, donc (II.1) équivaut à

$$Z''(t)-\lambda Z(t)=0.$$

- $\lambda=\omega^2>0$ : $Z(t)=Ae^{\omega t}+Be^{-\omega t}$, donc $z(r)=Ar^{\omega}+Br^{-\omega}$ ;
- $\lambda=-\omega^2<0$ : $Z(t)=A\cos\omega t+B\sin\omega t$, donc $z(r)=A\cos(\omega\ln r)+B\sin(\omega\ln r)$.

Dans le cas harmonique ($\lambda=n^2$, Q18) :

$$\boxed{z(r)=Ar^n+Br^{-n}.}$$

> [!METHODE]
> Toute équation d'Euler $r^2z''+raz'+bz=0$ se ramène à coefficients constants par $t=\ln r$ (poser $Z(t)=z(e^t)$, alors $rz'=Z'$, $r^2z''=Z''-Z'$).

### Q20
> [!INDICATION]
> Dans $z(r)=Ar^n+Br^{-n}$ (cas $\lambda=n^2$), quel terme empêche un prolongement continu en $0$ ?

#### Solution
$r^{-n}\to+\infty$ quand $r\to0^+$ pour $n\ge1$ : il faut $B=0$. Les solutions de (II.1) se prolongeant par continuité en $0$ sont donc

$$\boxed{z(r)=Ar^n,\quad\text{prolongée par}\ z(0)=0.}$$

(Dans le cas $\lambda<0$, $\cos(\omega\ln r)$ et $\sin(\omega\ln r)$ oscillent sans limite en $0^+$ ; seule la solution nulle se prolonge.)

#### Rappels de cours — Partie II (séparation des variables)

**Séparation cartésienne.** Si $f(x,y)=u(x)v(y)$ est harmonique avec $u,v\not\equiv0$, il existe $\lambda\in\mathbb R$ tel que $u''+\lambda u=0$ et $v''-\lambda v=0$ (Q5) : on fixe une variable en un point où l'autre fonction ne s'annule pas, ce qui fait apparaître une constante de séparation.

**Laplacien en polaires.** Pour $g(r,\theta)=f(r\cos\theta,r\sin\theta)$,

$$\Delta f=\frac{1}{r^2}\left(r^2g_{rr}+g_{\theta\theta}+rg_r\right),$$

formule obtenue en combinant dérivées premières et secondes (Q8–Q10). Conséquences : harmoniques radiales $a\ln r+b$ (Q11) ; harmoniques à variables polaires séparables $u(r)v(\theta)$ : $v$ est $2\pi$-périodique (Q13), $\lambda=n^2$, $v=A\cos n\theta+B\sin n\theta$, $u=Ar^n+Br^{-n}$ (Q14, Q18–Q19), et seules les $Ar^n$ se prolongent en $0$ (Q20).

**Équations différentielles utiles.** $z''+\lambda z=0$ : solutions affines ($\lambda=0$), exponentielles réelles ($\lambda<0$), sinus/cosinus ($\lambda=\omega^2>0$, période $2\pi/\omega$). Équation d'Euler $r^2z''+raz'+bz=0$ : le changement $t=\ln r$, $Z(t)=z(e^t)$ la ramène à $Z''+aZ'... $ à coefficients constants.

## Partie III — Principe du maximum faible

Cette partie, indépendante du reste, établit le **principe du maximum faible** : une fonction harmonique sur un ouvert borné atteint son maximum sur la frontière. La preuve passe par le cas $\Delta f>0$ (Q21–Q22) puis par la perturbation $g_\varepsilon=f+\varepsilon\|x\|^2$ (Q23–Q24). **Rappels de cours** : théorème des bornes atteintes sur un compact ; en un point intérieur où une fonction $\mathcal C^2$ atteint un maximum, le gradient est nul et la matrice hessienne est négative (en particulier chaque $\partial^2f/\partial x_i^2\le0$) ; $\Delta(\|x\|^2)=2n$.

## III.A — Maximum d'une fonction de laplacien strictement positif

### Q21
> [!INDICATION]
> $\overline U$ est un compact (ouvert borné) et $f$ est continue dessus : quel théorème s'applique ?

#### Solution
$\overline U$ est fermé borné, donc compact, et $f$ est continue sur $\overline U$. D'après le théorème des bornes atteintes, $f$ atteint son maximum en un point $x_0\in\overline U$ :

$$f(x_0)=\max_{x\in\overline U}f(x).$$

### Q22
> [!INDICATION]
> Supposer $x_0\in U$ et raisonner par l'absurde. Comme $\Delta f(x_0)>0$, il existe $i$ tel que $\frac{\partial^2f}{\partial x_i^2}(x_0)>0$.

> [!INDICATION]
> Étudier $\varphi(t)=f(x_0+te_i)$ au voisinage de $0$ : que valent $\varphi'(0)$ et $\varphi''(0)$ ? Un développement limité contredit la maximalité.

#### Solution
Supposons $x_0\in U$. Puisque $\Delta f(x_0)=\sum_i\frac{\partial^2f}{\partial x_i^2}(x_0)>0$, il existe $i$ avec $\frac{\partial^2f}{\partial x_i^2}(x_0)>0$. Posons $\varphi(t)=f(x_0+te_i)$ pour $|t|$ petit. Alors $\varphi'(0)=\frac{\partial f}{\partial x_i}(x_0)=0$ (maximum intérieur) et $\varphi''(0)>0$, donc $\varphi(t)=\varphi(0)+\frac{\varphi''(0)}{2}t^2+o(t^2)>\varphi(0)$ pour $0<|t|<\eta$ petit. Mais $x_0+te_i\in U\subset\overline U$ contredit $f(x_0)=\max_{\overline U}f$. Donc

$$\boxed{x_0\in\partial U.}$$

Alors $\sup_{\partial U}f=f(x_0)$ (car $x_0\in\partial U$ et $f\le f(x_0)$ sur $\overline U$). Pour $x\in U$, $f(x)\le f(x_0)$ ; l'égalité est exclue par le même argument appliqué à $x$. D'où

$$\boxed{\forall x\in U,\quad f(x)<\sup_{y\in\partial U}f(y).}$$

> [!METHODE]
> En un maximum intérieur d'une fonction $\mathcal C^2$, chaque dérivée seconde $\partial^2f/\partial x_i^2$ est $\le0$, donc $\Delta f\le0$ : c'est ce qui interdit un maximum intérieur quand $\Delta f>0$. La fonction $\varphi(t)=f(x_0+te_i)$ rend l'argument rigoureux.

## III.B — Principe du maximum faible et unicité

### Q23
> [!INDICATION]
> Calculer $\Delta(\|x\|^2)$ : chaque $\frac{\partial^2}{\partial x_i^2}(x_1^2+\dots+x_n^2)$ vaut $2$.

#### Solution
$g_\varepsilon=f+\varepsilon\|x\|^2$ est continue sur $\overline U$, $\mathcal C^2$ sur $U$, et sur $U$ :

$$\Delta g_\varepsilon=\Delta f+\varepsilon\Delta(\|x\|^2)=0+2n\varepsilon>0.$$

### Q24
> [!INDICATION]
> Appliquer Q22 à $g_\varepsilon$ ; majorer $\sup_{\partial U}g_\varepsilon$ par $\sup_{\partial U}f+\varepsilon M^2$ avec $M=\max_{\overline U}\|x\|$.

> [!INDICATION]
> Faire tendre $\varepsilon\to0^+$ dans l'inégalité obtenue pour $f(x)$.

#### Solution
Q22 appliqué à $g_\varepsilon$ donne, pour $x\in U$ : $g_\varepsilon(x)<\sup_{\partial U}g_\varepsilon$. Comme $g_\varepsilon(x)\ge f(x)$ et $\sup_{\partial U}g_\varepsilon\le\sup_{\partial U}f+\varepsilon M^2$ ($M=\max_{\overline U}\|x\|$ fini car $\overline U$ compact), on obtient pour tout $\varepsilon>0$ :

$$f(x)<\sup_{y\in\partial U}f(y)+\varepsilon(M^2+1).$$

À la limite $\varepsilon\to0^+$ :

$$\boxed{\forall x\in U,\quad f(x)\le\sup_{y\in\partial U}f(y).}$$

> [!METHODE]
> La perturbation $f+\varepsilon\|x\|^2$ est le ressort classique : elle rend le laplacien strictement positif ($2n\varepsilon$) tout en ne changeant $f$ que de $O(\varepsilon)$, ce qui permet de passer de $\Delta f>0$ à $\Delta f=0$ par passage à la limite.

### Q25
> [!INDICATION]
> Appliquer Q24 à $h=f_1-f_2$ et à $-h$ ; $h$ est nulle sur $\partial U$.

#### Solution
$h=f_1-f_2$ est continue sur $\overline U$, $\mathcal C^2$ et harmonique sur $U$ (Q1), nulle sur $\partial U$. Q24 appliqué à $h$ et $-h$ donne, pour $x\in U$ :

$$h(x)\le\sup_{\partial U}h=0\quad\text{et}\quad -h(x)\le0.$$

Donc $h=0$ sur $U$ : **si $f_1=f_2$ sur $\partial U$, alors $f_1=f_2$ sur $U$** (unicité).

#### Rappels de cours — Partie III (principe du maximum)

**Théorème des bornes atteintes.** Une fonction continue sur un compact de $\mathbb R^n$ y atteint ses bornes.

**Maximum intérieur et laplacien.** Si $f$ est $\mathcal C^2$ sur un ouvert et atteint un maximum en un point intérieur $x_0$, alors $\nabla f(x_0)=0$ et $\frac{\partial^2f}{\partial x_i^2}(x_0)\le0$ pour tout $i$, donc $\Delta f(x_0)\le0$. Contraposée : si $\Delta f>0$ sur $U$, le maximum sur $\overline U$ est atteint sur $\partial U$, avec inégalité stricte à l'intérieur (Q22).

**Principe du maximum faible.** Si $U$ est ouvert borné non vide et $f$ continue sur $\overline U$, $\mathcal C^2$ et harmonique sur $U$, alors $\max_{\overline U}f=\max_{\partial U}f$ (Q24). Conséquence : deux fonctions harmoniques égales sur $\partial U$ sont égales sur $U$ (Q25), d'où l'unicité du problème de Dirichlet.

## Partie IV — Fonctions harmoniques et fonctions développables en série entière

Cette partie relie série entière et harmonicité. **Rappels de cours** : une série entière $\sum a_nz^n$ de rayon $R$ est $\mathcal C^\infty$ (holomorphe) sur $|z|<R$, dérivable terme à terme avec le même rayon ; le critère admis de l'énoncé caractérise les séries entières par la condition de Cauchy–Riemann $\frac{\partial h}{\partial y}=i\frac{\partial h}{\partial x}$ pour une fonction $\mathcal C^1$ ; si $h=u+iv$ vérifie Cauchy–Riemann et est $\mathcal C^2$, alors $\Delta u=\Delta v=0$ (Schwarz).

## IV.A — Parties réelle et imaginaire

### Q26
> [!INDICATION]
> Appliquer le théorème de dérivation terme à terme des séries entières à $\sum a_nz^n$ (rayon $\ge R$) : quelles sont $\partial f/\partial x$ et $\partial f/\partial y$ ?

> [!INDICATION]
> Remarquer que $\partial f/\partial y=i\partial f/\partial x$ ; en déduire par récurrence que $f$ est $\mathcal C^\infty$.

#### Solution
La série $\sum a_nz^n$ a un rayon de convergence $\ge R$. Par le théorème de dérivation terme à terme (même rayon pour la série dérivée) :

$$\frac{\partial f}{\partial x}(x,y)=\sum_{n\ge1}na_nz^{n-1},\qquad \frac{\partial f}{\partial y}(x,y)=i\sum_{n\ge1}na_nz^{n-1}.$$

Les deux dérivées partielles se développent en série entière sur $D(0,R)$, et $\frac{\partial f}{\partial y}=i\frac{\partial f}{\partial x}$. Par récurrence, toutes les dérivées partielles de $f$ sont des sommes de séries entières de rayon $\ge R$ : **$f$ est $\mathcal C^\infty$ sur $D(0,R)$**.

### Q27
> [!INDICATION]
> Écrire $f=u+iv$ ; la relation $\partial f/\partial y=i\partial f/\partial x$ de Q26 donne les équations de Cauchy–Riemann.

> [!INDICATION]
> Exprimer $\Delta u$ et $\Delta v$ avec Cauchy–Riemann et conclure par le théorème de Schwarz.

#### Solution
$\frac{\partial f}{\partial y}=i\frac{\partial f}{\partial x}$ se traduit par $u_y+iv_y=-v_x+iu_x$, soit

$$u_x=v_y\quad\text{et}\quad u_y=-v_x.$$

$f$ étant $\mathcal C^\infty$, Schwarz s'applique :

$$\Delta u=u_{xx}+u_{yy}=v_{yx}-v_{xy}=0\qquad\text{et}\qquad \Delta v=v_{xx}+v_{yy}=-u_{yx}+u_{xy}=0.$$

Donc **$u$ et $v$ sont harmoniques** sur $D(0,R)$.

> [!METHODE]
> Toute fonction développable en série entière a des parties réelle et imaginaire harmoniques : c'est le lien fondamental série entière ↔ harmonicité, conséquence de Cauchy–Riemann + Schwarz.

## IV.B — Inverse et produit

### Q28
> [!INDICATION]
> $f$ ne s'annule pas : $1/f$ est $\mathcal C^1$. Vérifier pour $1/f$ la condition du critère admis de IV.B, sachant que $f_y=if_x$.

#### Solution
$1/f$ est $\mathcal C^1$ sur $D(0,R)$ et, puisque $f_y=if_x$ (Q26),

$$\frac{\partial(1/f)}{\partial y}=-\frac{f_y}{f^2}=-\frac{if_x}{f^2}=i\frac{\partial(1/f)}{\partial x}.$$

Par le critère admis, **$1/f$ se développe en série entière sur $D(0,R)$**.

### Q29
> [!INDICATION]
> Développer $\Delta(uv)$ ; il reste $2\nabla u\cdot\nabla v$. Exprimer ce produit scalaire avec Cauchy–Riemann.

#### Solution
$u$ et $v$ étant harmoniques (Q27),

$$\Delta(uv)=u\Delta v+v\Delta u+2\nabla u\cdot\nabla v=2(u_xv_x+u_yv_y).$$

Cauchy–Riemann ($u_x=v_y$, $u_y=-v_x$) donne $u_xv_x+u_yv_y=v_yv_x-v_xv_y=0$. Donc $\Delta(uv)=0$ : **$uv$ est harmonique** sur $D(0,R)$.

> [!PIEGE]
> Le produit de deux harmoniques n'est pas harmonique en général (Q4) — mais le produit des parties réelle et imaginaire d'une même série entière l'est, grâce à Cauchy–Riemann.

## IV.C — Conjuguée harmonique

### Q30
> [!INDICATION]
> $h=g_x-ig_y$ est $\mathcal C^1$ car $g$ est $\mathcal C^2$. Calculer $\partial h/\partial y$ et $i\partial h/\partial x$ ; l'égalité des parties réelles est Schwarz, celle des parties imaginaires utilise $\Delta g=0$.

#### Solution
$\frac{\partial h}{\partial y}=g_{xy}-ig_{yy}$ et $i\frac{\partial h}{\partial x}=ig_{xx}+g_{yx}$. Par Schwarz $g_{xy}=g_{yx}$, et $\Delta g=0$ donne $g_{xx}=-g_{yy}$ : donc $\frac{\partial h}{\partial y}=i\frac{\partial h}{\partial x}$. Par le critère admis, **$h$ se développe en série entière** sur $D(0,R)$.

### Q31
> [!INDICATION]
> Prendre une primitive terme à terme de la série entière de $h$ de Q30 : $H'=h$, $H$ série entière.

> [!INDICATION]
> Écrire $H=P+iQ$ ; comparer $H'=P_x-iP_y$ (Cauchy–Riemann) et $h=g_x-ig_y$ ; en déduire $\nabla(P-g)=0$, puis conclure sur le disque connexe.

#### Solution
Soit $h(z)=\sum b_nz^n$ sur $D(0,R)$. La série $H(z)=c+\sum\frac{b_n}{n+1}z^{n+1}$ ($c\in\mathbb R$) a même rayon, donc se développe en série entière, et $H'=h$. Avec $H=P+iQ$, Cauchy–Riemann donne $H'=P_x-iP_y$. Comme $H'=g_x-ig_y$, on a $P_x=g_x$ et $P_y=g_y$ sur $D(0,R)$ : $\nabla(P-g)=0$, donc $P-g=c_0$ constante (le disque est connexe). Alors $g=\mathrm{Re}(H-c_0)$ avec $H-c_0$ série entière : **toute harmonique sur un disque est partie réelle d'une série entière.**

> [!METHODE]
> La « conjuguée harmonique » $h=g_x-ig_y$ d'une harmonique $g$ est toujours développable en série entière sur un disque, et sa primitive fournit la série entière $H$ dont $g$ est la partie réelle (Q30–Q31).

## IV.D — Propriété de la moyenne et conséquences

### Q32
> [!INDICATION]
> Pour $r<R$, la série $\sum a_nr^ne^{int}$ converge normalement en $t$ sur $[0,2\pi]$ : intégrer terme à terme.

> [!INDICATION]
> $\int_0^{2\pi}e^{int}dt=0$ pour $n\ge1$ ; il ne reste que le terme constant.

#### Solution
Pour $r\in[0,R[$, la convergence normale de $\sum a_nr^ne^{int}$ sur $[0,2\pi]$ permet d'intégrer terme à terme :

$$\frac{1}{2\pi}\int_0^{2\pi}f(re^{it})dt=\sum_{n\ge0}a_nr^n\frac{1}{2\pi}\int_0^{2\pi}e^{int}dt=a_0=f(0).$$

$$\boxed{\forall r\in[0,R[,\quad f(0)=\frac{1}{2\pi}\int_0^{2\pi}f(r\cos t,r\sin t)dt.}$$

### Q33
> [!INDICATION]
> Utiliser Q31 : $g=\mathrm{Re}\,H$ avec $H$ série entière ; appliquer Q32 à $H$ et prendre les parties réelles.

#### Solution
Avec $g=\mathrm{Re}\,H$, Q32 appliqué à $H$ puis passage aux parties réelles (qui commute avec l'intégrale) donne la **propriété de la moyenne** pour les harmoniques :

$$\boxed{\forall r\in[0,R[,\quad g(0)=\frac{1}{2\pi}\int_0^{2\pi}g(r\cos t,r\sin t)dt.}$$

### Q34
> [!INDICATION]
> Partir de Q32 et appliquer l'inégalité triangulaire intégrale, puis majorer par le sup sur le cercle.

#### Solution
D'après Q32,

$$|f(0)|\le\frac{1}{2\pi}\int_0^{2\pi}|f(re^{it})|dt\le\sup_{t\in\mathbb R}|f(r\cos t,r\sin t)|.$$

### Q35
> [!INDICATION]
> Même démarche avec Q33 pour $g$ harmonique.

#### Solution
De même, pour $g\in\mathcal H(D(0,R))$ et $r\in[0,R[$ :

$$\boxed{|g(0)|\le\sup_{t\in\mathbb R}|g(r\cos t,r\sin t)|.}$$

### Q36
> [!INDICATION]
> Si $|f|$ est maximal en $0$, encadrer $|f(0)|$ par la moyenne de Q34 et par $|f(0)|$ ; en déduire l'égalité dans la moyenne, donc $|f|$ constante sur chaque cercle.

> [!INDICATION]
> Si $|f|=c>0$ constant, dériver $u^2+v^2=c^2$ et utiliser Cauchy–Riemann pour montrer $\nabla u=\nabla v=0$.

#### Solution
Supposons $|f(0)|\ge|f(z)|$ pour tout $z\in D(0,R)$. Pour $r<R$, Q34 et la majoration $|f(re^{it})|\le|f(0)|$ donnent

$$|f(0)|\le\frac{1}{2\pi}\int_0^{2\pi}|f(re^{it})|dt\le|f(0)|.$$

L'égalité a lieu ; la fonction continue $t\mapsto|f(re^{it})|$, majorée par $|f(0)|$ et de moyenne $|f(0)|$, lui est donc égale partout : $|f|=|f(0)|$ sur tout le disque. Si $f(0)=0$, $f\equiv0$. Sinon $c=|f(0)|>0$ et $u^2+v^2=c^2$ ; en dérivant et avec Cauchy–Riemann :

$$uu_x+vv_x=0\quad\text{et}\quad vu_x-uv_x=0,$$

de déterminant $-c^2\neq0$, donc $u_x=v_x=0$ puis $\nabla u=\nabla v=0$ : $u,v$ constantes sur le connexe $D(0,R)$. **Si $|f|$ admet un maximum en $0$, $f$ est constante sur $D(0,R)$.**

> [!METHODE]
> Principe du maximum du module pour les séries entières : l'inégalité de la moyenne (Q34) transforme « maximum en un point intérieur » en « module constant sur chaque cercle », puis Cauchy–Riemann conclut.

### Q37
> [!INDICATION]
> Par l'absurde : si $P$ non constant ne s'annule pas, $1/P$ vérifie le critère admis sur tout disque (comme en Q28), donc est développable en série entière sur $\mathbb C$.

> [!INDICATION]
> $|1/P(z)|\to0$ à l'infini (car $|P(z)|\to+\infty$), donc $|1/P|$ atteint un maximum global en un point $z_0$ ; appliquer Q36 à $w\mapsto1/P(z_0+w)$.

#### Solution
Soit $P$ non constant sans racine. $Q=1/P$ est $\mathcal C^1$ sur $\mathbb C$ et $Q_y=iQ_x$ (car $P_y=iP_x$), donc par le critère admis $Q$ se développe en série entière sur chaque $D(0,R)$, c'est-à-dire sur $\mathbb C$. Comme $P$ est non constant, $|P(z)|\to+\infty$ donc $|Q(z)|\to0$ quand $|z|\to+\infty$. Il existe $R_0$ tel que $|Q(z)|\le|Q(0)|$ pour $|z|\ge R_0$ ; sur le compact $\overline{D(0,R_0)}$, $|Q|$ atteint son max en $z_0$ avec $|Q(z_0)|\ge|Q(0)|$ : $|Q|$ a un maximum global en $z_0$. Q36 appliqué à $w\mapsto Q(z_0+w)$ (série entière sur tout disque, max du module en $0$) montre que $Q$ est constante sur tout disque centré en $z_0$, donc sur $\mathbb C$ ; $P$ serait constant, contradiction. **Tout polynôme complexe non constant admet au moins une racine** (d'Alembert-Gauss).

#### Rappels de cours — Partie IV (séries entières et harmonicité)

**Séries entières.** $\sum a_nz^n$ de rayon $R$ : somme $\mathcal C^\infty$ sur $|z|<R$, dérivée terme à terme $\sum na_nz^{n-1}$ (même rayon), primitive terme à terme (même rayon) ; convergence normale sur tout compact du disque, d'où intégration terme à terme sur les cercles $|z|=r<R$.

**Critère admis (IV.B).** $h:D(0,R)\to\mathbb C$ se développe en série entière si et seulement si $h$ est $\mathcal C^1$ et $\frac{\partial h}{\partial y}=i\frac{\partial h}{\partial x}$ (Cauchy–Riemann). Conséquences : $1/f$ série entière si $f$ série entière sans zéro (Q28) ; $h=g_x-ig_y$ série entière si $g$ harmonique (Q30) ; primitive de $h$ donne $H$ avec $g=\mathrm{Re}\,H$ (Q31).

**Propriété de la moyenne et maximum.** Pour $f$ série entière (Q32) puis $g$ harmonique (Q33) sur $D(0,R)$ : $f(0)$ (resp. $g(0)$) est la moyenne des valeurs sur chaque cercle $|z|=r<R$. Conséquences : $|f(0)|\le\sup_{|z|=r}|f|$ (Q34–Q35), principe du maximum du module (Q36), et théorème de d'Alembert-Gauss par l'inverse d'un polynôme sans racine (Q37).

## Partie V — Résolution du problème de Dirichlet dans le disque unité de $\mathbb R^2$

Cette partie conclut le sujet : on construit explicitement la solution du problème de Dirichlet dans le disque unité grâce au **noyau de Poisson**. **Rappels de cours** : pour $|w|<1$, $\frac{1+w}{1-w}=1+2\sum_{n\ge1}w^n$ (série géométrique) ; théorème de Heine : une fonction continue $2\pi$-périodique sur $\mathbb R$ est uniformément continue ; l'intégrale d'une fonction $2\pi$-périodique sur un intervalle de longueur $2\pi$ ne dépend pas de l'intervalle ; la positivité de $\mathcal P$ permet de couper les intégrales.

### Q38
> [!INDICATION]
> Pour $|z|<1$, poser $w=ze^{-it}$ ($|w|<1$) et écrire $\frac{e^{it}+z}{e^{it}-z}=\frac{1+w}{1-w}$, puis utiliser la série géométrique.

> [!INDICATION]
> Intégrer terme à terme contre $h(t)$ (convergence normale) pour écrire $g=\mathrm{Re}\,F$ avec $F$ série entière de rayon $\ge1$ ; conclure avec Q27.

#### Solution
Avec $w=ze^{-it}$, $|w|=|z|<1$ :

$$\frac{e^{it}+z}{e^{it}-z}=\frac{1+w}{1-w}=(1+w)\sum_{n\ge0}w^n=1+2\sum_{n\ge1}e^{-int}z^n.$$

C'est une série entière en $z$ de rayon $\ge1$. En posant $c_n=\frac{1}{2\pi}\int_0^{2\pi}h(t)e^{-int}dt$ (bien défini, $|c_n|\le M=\sup|h|$), la convergence normale en $t$ pour $|z|\le\rho<1$ permet d'intégrer terme à terme :

$$g(z)=c_0+2\,\mathrm{Re}\Bigl(\sum_{n\ge1}c_nz^n\Bigr)=\mathrm{Re}\,F(z)\quad\text{avec}\quad F(z)=c_0+2\sum_{n\ge1}c_nz^n.$$

La série $F$ a un rayon $\ge1$ (coefficients bornés), donc se développe en série entière sur $D(0,1)$, et par Q27 $(x,y)\mapsto g(x+iy)=\mathrm{Re}\,F(x+iy)$ est **harmonique sur $D(0,1)$**.

### Q39
> [!INDICATION]
> Intégrer terme à terme la série de Q38 en $t$ sur $[0,2\pi]$ (convergence uniforme pour $|z|<1$ fixé) ; les termes $n\ge1$ donnent $\int_0^{2\pi}e^{-int}dt=0$.

#### Solution
Pour $|z|<1$, uniformément en $t$ :

$$\frac{1}{2\pi}\int_0^{2\pi}\mathcal P(t,z)dt=\mathrm{Re}\left(1+2\sum_{n\ge1}z^n\frac{1}{2\pi}\int_0^{2\pi}e^{-int}dt\right)=1.$$

$$\boxed{\frac{1}{2\pi}\int_0^{2\pi}\mathcal P(t,z)dt=1.}$$

### Q40
> [!INDICATION]
> L'intégrande $t\mapsto h(t)\mathcal P(t,z)$ est $2\pi$-périodique en $t$ ; l'intégrale sur tout intervalle de longueur $2\pi$ est la même.

#### Solution
$h$ est $2\pi$-périodique et $\mathcal P(t+2\pi,z)=\mathcal P(t,z)$ (car $e^{i(t+2\pi)}=e^{it}$), donc $t\mapsto h(t)\mathcal P(t,z)$ est $2\pi$-périodique. Par changement de variable, son intégrale sur $[\varphi,\varphi+2\pi]$ égale celle sur $[0,2\pi]$ :

$$\boxed{g(z)=\frac{1}{2\pi}\int_{\varphi}^{\varphi+2\pi}h(t)\mathcal P(t,z)dt.}$$

### Q41
> [!INDICATION]
> Multiplier numérateur et dénominateur de $\frac{e^{it}+z}{e^{it}-z}$ par $e^{-it}$, avec $z=re^{i\theta}$ ; puis multiplier par le conjugué du dénominateur et prendre la partie réelle.

#### Solution
$\frac{e^{it}+re^{i\theta}}{e^{it}-re^{i\theta}}=\frac{1+re^{i(\theta-t)}}{1-re^{i(\theta-t)}}$. Avec $\alpha=\theta-t$, la partie réelle vaut $\frac{1-r^2}{|1-re^{i\alpha}|^2}$, d'où

$$\boxed{\mathcal P(t,re^{i\theta})=\frac{1-r^2}{1-2r\cos(t-\theta)+r^2}.}$$

En particulier $\mathcal P(t,z)\ge0$ pour $|z|<1$ (le dénominateur vaut $|e^{it}-z|^2>0$).

### Q42
> [!INDICATION]
> Utiliser la formule explicite de Q41 : sur l'arc $[\varphi+\delta,\varphi+2\pi-\delta]$, quand $z\to e^{i\varphi}$, le dénominateur $1-2r\cos(t-\theta)+r^2$ reste minoré par une constante $>0$ (car $|t-\theta|\ge\delta/2$ modulo $2\pi$), tandis que $1-r^2\to0$.

#### Solution
Soit $z=re^{i\theta}\to e^{i\varphi}$. Pour $t\in[\varphi+\delta,\varphi+2\pi-\delta]$ et $z$ assez proche de $e^{i\varphi}$, on a $t-\theta\in[\delta/2,2\pi-\delta/2]$ modulo $2\pi$, donc $\cos(t-\theta)\le\cos(\delta/2)<1$, et pour $r\ge1/2$ :

$$0\le\mathcal P(t,z)=\frac{1-r^2}{1-2r\cos(t-\theta)+r^2}\le\frac{1-r^2}{1-\cos(\delta/2)}.$$

Le membre de droite tend vers $0$ uniformément en $t$ quand $r\to1^-$, donc

$$\boxed{\int_{\varphi+\delta}^{\varphi+2\pi-\delta}\mathcal P(t,z)dt\xrightarrow[z\to e^{i\varphi}]{}0.}$$

> [!METHODE]
> C'est la **concentration du noyau de Poisson** au point $e^{i\varphi}$ : sa masse totale vaut $2\pi$ (Q39) mais se concentre sur les arcs de plus en plus proches de $\varphi$ quand $z\to e^{i\varphi}$.

### Q43
> [!INDICATION]
> $h$ continue $2\pi$-périodique est uniformément continue sur $\mathbb R$ (Heine) : pour $\varepsilon>0$ il existe $\delta$ tel que $|t-t'|\le\delta\Rightarrow|h(t)-h(t')|\le\varepsilon$.

> [!INDICATION]
> Écrire $g(z)-h(\varphi)=\frac{1}{2\pi}\int_{\varphi}^{\varphi+2\pi}(h(t)-h(\varphi))\mathcal P(t,z)dt$ (avec Q39–Q40), couper en trois intervalles, utiliser la positivité de $\mathcal P$ : $\varepsilon$ sur les arcs proches, $2M$ sur l'arc médian.

#### Solution
Soit $M=\sup_{t\in\mathbb R}|h(t)|<+\infty$. Par Heine, pour $\varepsilon>0$ il existe $\delta\in\,]0,\pi[$ tel que $|t-t'|\le\delta\Rightarrow|h(t)-h(t')|\le\varepsilon$. Pour $\varphi\in\mathbb R$ et $|z|<1$, Q39–Q40 donnent

$$g(z)-h(\varphi)=\frac{1}{2\pi}\int_{\varphi}^{\varphi+2\pi}(h(t)-h(\varphi))\mathcal P(t,z)dt.$$

Sur $[\varphi,\varphi+\delta]$ et $[\varphi+2\pi-\delta,\varphi+2\pi]$, $|h(t)-h(\varphi)|\le\varepsilon$ ; sur $[\varphi+\delta,\varphi+2\pi-\delta]$, $|h(t)-h(\varphi)|\le2M$. Comme $\mathcal P\ge0$ :

$$|g(z)-h(\varphi)|\le\varepsilon\cdot1+2M\cdot\frac{1}{2\pi}\int_{\varphi+\delta}^{\varphi+2\pi-\delta}\mathcal P(t,z)dt.$$

Donc, pour tout $\varphi$ et tout $z$, $|z|<1$ :

$$\boxed{|g(z)-h(\varphi)|\le\varepsilon+\bigl(M+|h(\varphi)|\bigr)\frac{1}{2\pi}\int_{\varphi+\delta}^{\varphi+2\pi-\delta}\mathcal P(t,z)dt,}$$

inégalité de la forme annoncée (la constante devant l'intégrale de l'arc médian est $\sup|h|+|h(\varphi)|\le2\sup|h|$ ; le point essentiel est que cette intégrale tend vers $0$ quand $z\to e^{i\varphi}$, d'après Q42).

### Q44
> [!INDICATION]
> Existence : prolonger $g$ au bord par $f(e^{i\varphi})=h(\varphi)$ et montrer la continuité au bord avec Q42–Q43 (la masse du noyau de Poisson fuit l'arc médian, Q42, et $h$ varie peu près de $\varphi$, Q43).

> [!INDICATION]
> Unicité : deux solutions coïncident sur le cercle unité ; appliquer le principe du maximum faible (Q25) avec $U=D(0,1)$.

#### Solution
**Existence.** On définit $f$ sur $\overline{D(0,1)}$ par $f(z)=g(z)$ si $|z|<1$, $f(e^{i\varphi})=h(\varphi)$ (bien défini car $h$ est $2\pi$-périodique). $f$ est continue sur $D(0,1)$ ($g$ est $\mathcal C^2$, Q38). Soit $e^{i\varphi}$ un point du bord et $\varepsilon>0$ ; prenons $\delta$ donné par Q43 pour $\varepsilon/2$, puis (Q42) $\eta>0$ tel que $|z-e^{i\varphi}|<\eta$ entraîne $\frac{1}{2\pi}\int_{\varphi+\delta}^{\varphi+2\pi-\delta}\mathcal P(t,z)dt<\frac{\varepsilon}{4M+2}$ (cas $M=0$ trivial). Alors Q43 donne $|g(z)-h(\varphi)|<\varepsilon$ : $f$ est continue sur $\overline{D(0,1)}$. Elle est $\mathcal C^2$ et harmonique sur $D(0,1)$ (Q38) et vaut $h$ sur le cercle unité. **Il existe une solution.**

**Unicité.** Si $f_1,f_2$ sont deux solutions, $U=D(0,1)$ est un ouvert borné de $\mathbb R^2$, $f_1-f_2$ est continue sur $\overline U$, $\mathcal C^2$ harmonique sur $U$ et nulle sur $\partial U$. Q25 donne $f_1=f_2$ sur $U$, puis sur $\overline U$ par continuité. **La solution est unique.**

#### Rappels de cours — Partie V (noyau de Poisson et problème de Dirichlet)

**Noyau de Poisson.** Pour $|z|<1$ et $t\in\mathbb R$,

$$\mathcal P(t,z)=\mathrm{Re}\frac{e^{it}+z}{e^{it}-z}=\frac{1-|z|^2}{|e^{it}-z|^2}=\frac{1-r^2}{1-2r\cos(t-\theta)+r^2}\ge0\quad(z=re^{i\theta}).$$

Il vérifie $\frac{1}{2\pi}\int_0^{2\pi}\mathcal P(t,z)dt=1$ (Q39) et se concentre en $e^{i\varphi}$ quand $z\to e^{i\varphi}$ : pour $\delta\in\,]0,\pi[$, l'intégrale sur $[\varphi+\delta,\varphi+2\pi-\delta]$ tend vers $0$ (Q42).

**Formule de Poisson.** Si $h$ est continue $2\pi$-périodique, $g(z)=\frac{1}{2\pi}\int_0^{2\pi}h(t)\mathcal P(t,z)dt$ est harmonique sur $D(0,1)$ (c'est $\mathrm{Re}\,F$ avec $F$ série entière, Q38), et $g(z)\to h(\varphi)$ quand $z\to e^{i\varphi}$ (Q43 + Q42 + Heine) : le prolongement de $g$ par $h$ au bord est continu et résout le problème de Dirichlet. L'unicité vient du principe du maximum faible (Q25).

## Bilan

**Méthodes à retenir**

- **Partie I** : linéarité du laplacien (Q1) ; Schwarz pour faire commuter $\Delta$ et les dérivées (Q2) ; formule $\Delta(f^2)=2f\Delta f+2\|\nabla f\|^2$ et connexité (Q3) ; contre-exemple $x_1^2$ pour le produit (Q4).
- **Partie II** : séparation des variables (constante de séparation $\lambda$, Q5, Q14) ; laplacien en polaires $r^2g_{rr}+g_{\theta\theta}+rg_r=r^2\Delta f$ (Q10) ; harmoniques radiales $a\ln r+b$ (Q11–Q12) ; équation d'Euler et changement $t=\ln r$ (Q16, Q19) ; condition $\lambda=n^2$ et prolongement en $0$ seulement pour $Ar^n$ (Q18, Q20).
- **Partie III** : maximum atteint sur le compact $\overline U$ (Q21) ; si $\Delta f>0$, pas de maximum intérieur (Q22, via $\varphi(t)=f(x_0+te_i)$) ; perturbation $f+\varepsilon\|x\|^2$ de laplacien $2n\varepsilon$ pour passer à $\Delta f=0$ (Q23–Q24) ; unicité par Q24 appliqué à $\pm(f_1-f_2)$ (Q25).
- **Partie IV** : série entière $\mathcal C^\infty$, dérivées terme à terme, $\partial_y f=i\partial_x f$ (Q26) ; Cauchy–Riemann + Schwarz donnent harmonicité de $u,v$ (Q27) ; critère admis pour $1/f$ (Q28) et pour $h=g_x-ig_y$ (Q30) ; primitive terme à terme pour $g=\mathrm{Re}\,H$ (Q31) ; propriété de la moyenne (Q32–Q33), inégalité (Q34–Q35), maximum du module (Q36), d'Alembert-Gauss (Q37).
- **Partie V** : développement $\frac{e^{it}+z}{e^{it}-z}=1+2\sum e^{-int}z^n$ (Q38) ; $g=\mathrm{Re}\,F$ harmonique ; $\int\mathcal P=2\pi$ (Q39) ; invariance par translation de $2\pi$ (Q40) ; forme explicite du noyau de Poisson (Q41) ; concentration au bord (Q42) ; Heine + découpage en trois arcs (Q43) ; existence et unicité de la solution du problème de Dirichlet (Q44).

**Pré-requis à revoir** : calcul différentiel (laplacien, gradient, Schwarz), équations différentielles linéaires du 2nd ordre et équations d'Euler, séries entières (rayon, dérivation/primitive terme à terme, convergence normale), équations de Cauchy–Riemann, théorème des bornes atteintes et de Heine, intégration sur un segment.

**Questions classiques transposables à d'autres sujets** : Q3 (carré harmonique), Q10 (laplacien en polaires), Q11–Q12 (harmoniques radiales, problème de l'anneau), Q18–Q20 (séparation en polaires, condition $n^2$), Q22–Q24 (principe du maximum faible), Q28–Q31 (série entière ↔ harmonique, conjuguée), Q32–Q36 (moyenne, maximum du module), Q37 (d'Alembert-Gauss), Q38–Q44 (noyau de Poisson, Dirichlet dans le disque).

**Limites** : le texte fourni est une extraction sans figures ; deux formules de la partie V (Q42, Q43) sont partiellement illisibles dans l'extraction (flèche de limite, constante devant l'intégrale). La méthode et les résultats sont entièrement déductibles du texte ; en Q43, la constante exacte devant l'intégrale de l'arc médian est $\sup|h|+|h(\varphi)|\le2\sup|h|$ dans la preuve rédigée. Aucun résultat n'a été inventé. Voir la revue pour le détail.
