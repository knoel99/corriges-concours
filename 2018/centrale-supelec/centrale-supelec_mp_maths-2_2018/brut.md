# Centrale-Supélec MP — Maths 2 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Mathématiques 2 du concours Centrale-Supélec, filière MP, session 2018 (4 heures, calculatrices autorisées). Le sujet s'intitule « Fonctions harmoniques et problème de Dirichlet » et comporte **cinq parties, 44 questions** :

- **Partie I (Q1–Q4)** : $\mathcal H(U)$ est un espace vectoriel, stabilité par dérivation partielle, caractérisation des fonctions harmoniques $f$ telles que $f^2$ soit harmonique ;
- **Partie II (Q5–Q20)** : exemples de fonctions harmoniques sur $\mathbb R^2$ — variables séparées cartésiennes, laplacien en coordonnées polaires, fonctions radiales, séparation en coordonnées polaires (équation d'Euler) ;
- **Partie III (Q21–Q25)** : principe du maximum faible pour le laplacien sur un ouvert borné de $\mathbb R^n$, unicité de la solution d'un problème de Dirichlet ;
- **Partie IV (Q26–Q37)** : lien entre fonctions développables en série entière sur un disque de $\mathbb R^2$ et fonctions harmoniques (parties réelle et imaginaire, produit $uv$, conjuguée harmonique), propriété de la moyenne, principe du maximum du module, théorème de d'Alembert-Gauss ;
- **Partie V (Q38–Q44)** : résolution explicite du problème de Dirichlet dans le disque unité de $\mathbb R^2$ à l'aide du noyau de Poisson.

Notions mobilisées : calcul différentiel en dimension finie (laplacien, théorème de Schwarz), équations différentielles linéaires du second ordre à coefficients constants et équations d'Euler, séries entières (rayon de convergence, dérivation et primitive terme à terme), intégration sur un segment, continuité uniforme (théorème de Heine). La partie III est largement indépendante du reste ; la partie V conclut le sujet. Questions rapides à ne pas manquer : Q1–Q4, Q10–Q12, Q15–Q17, Q21–Q25, Q28–Q29, Q32–Q36, Q39–Q41. Le texte du sujet suffit à déterminer chaque réponse ; aucune figure n'est requise.

## Partie I — Fonctions harmoniques : quelques propriétés

### Q1
#### Solution
Le laplacien est linéaire : pour $f,g\in\mathcal C^2(U,\mathbb R)$ et $a,b\in\mathbb R$, la linéarité des dérivées partielles donne

$$\Delta(af+bg)=a\,\Delta f+b\,\Delta g.$$

La fonction nulle est harmonique. Donc si $f,g\in\mathcal H(U)$ et $a,b\in\mathbb R$, alors $\Delta(af+bg)=0$, c'est-à-dire $af+bg\in\mathcal H(U)$. Ainsi $\mathcal H(U)$ est un **sous-espace vectoriel** de $\mathcal C^2(U,\mathbb R)$.

### Q2
#### Solution
Soit $\alpha$ un multi-indice et $\partial^\alpha f$ la dérivée partielle associée. Comme $f$ est $\mathcal C^\infty$ sur $U$, le théorème de Schwarz donne

$$\Delta(\partial^\alpha f)=\partial^\alpha(\Delta f)=\partial^\alpha(0)=0.$$

Donc toute dérivée partielle à tout ordre de $f$ appartient à $\mathcal H(U)$.

### Q3
#### Solution
La formule de Laplace du carré donne, puisque $\Delta f=0$,

$$\Delta(f^2)=2f\,\Delta f+2\|\nabla f\|^2=2\|\nabla f\|^2.$$

Ainsi $f^2\in\mathcal H(U)$ si et seulement si $\|\nabla f\|^2=0$ sur $U$, c'est-à-dire $\nabla f=0$ sur $U$. Comme $U$ est connexe par arcs, donc connexe, ceci équivaut à $f$ constante sur $U$. Réciproquement, toute fonction constante est harmonique et de carré harmonique. Finalement :

$$\boxed{f\in\mathcal H(U)\ \text{et}\ f^2\in\mathcal H(U)\ \Longleftrightarrow\ f\ \text{est constante sur}\ U.}$$

### Q4
#### Solution
La fonction $f:x\mapsto x_1$ (première coordonnée) est $\mathcal C^\infty$, non constante, et $\Delta f=0$ ; c'est donc un élément non nul de $\mathcal H(U)$ pour tout ouvert non vide $U$ de $\mathbb R^n$.

Le produit de deux fonctions harmoniques n'est **pas** harmonique en général : pour $f,g\in\mathcal H(U)$,

$$\Delta(fg)=f\,\Delta g+g\,\Delta f+2\nabla f\cdot\nabla g=2\,\nabla f\cdot\nabla g,$$

qui n'est pas nul en général. Exemple sur $U=\mathbb R^n$ : $f=g=x_1$, alors $fg=x_1^2$ et

$$\Delta(x_1^2)=2\neq 0.$$

## Partie II — Exemples de fonctions harmoniques

## II.A — Variables séparées en coordonnées cartésiennes

### Q5
#### Solution
Par hypothèse, pour tout $(x,y)\in\mathbb R^2$,

$$u''(x)\,v(y)+u(x)\,v''(y)=0. \qquad (\star)$$

Puisque $v\not\equiv 0$, choisissons $y_0$ tel que $v(y_0)\neq 0$. Alors $(\star)$ donne, pour tout $x$,

$$u''(x)=-\lambda\,u(x)\quad\text{avec}\quad \lambda=\frac{v''(y_0)}{v(y_0)}.$$

Donc $u''+\lambda u=0$ sur $\mathbb R$. En reportant dans $(\star)$, pour tout $(x,y)$ :

$$u(x)\,v''(y)=-u''(x)\,v(y)=\lambda\,u(x)\,v(y).$$

Puisque $u\not\equiv 0$, choisissons $x_0$ tel que $u(x_0)\neq 0$ ; il vient $v''(y)=\lambda v(y)$ pour tout $y$, soit $v''-\lambda v=0$ sur $\mathbb R$. Ainsi :

$$\boxed{u''+\lambda u=0\quad\text{et}\quad v''-\lambda v=0\ \text{sur}\ \mathbb R.}$$

### Q6
#### Solution
On discute selon le signe de $\lambda$. Les solutions de $z''+\lambda z=0$ et de $z''-\lambda z=0$ donnent :

- si $\lambda=0$ :

$$f(x,y)=(ax+b)(cy+d),\qquad a,b,c,d\in\mathbb R;$$

- si $\lambda=\omega^2>0$ :

$$f(x,y)=\bigl(A\cos(\omega x)+B\sin(\omega x)\bigr)\bigl(Ce^{\omega y}+De^{-\omega y}\bigr);$$

- si $\lambda=-\omega^2<0$ :

$$f(x,y)=\bigl(Ae^{\omega x}+Be^{-\omega x}\bigr)\bigl(C\cos(\omega y)+D\sin(\omega y)\bigr).$$

Réciproquement, chacune de ces fonctions est harmonique (vérification directe), donc ce sont exactement les fonctions harmoniques non nulles à variables séparables.

## II.B — Coordonnées polaires

### Q7
#### Solution
L'application $(r,\theta)\mapsto(r\cos\theta,r\sin\theta)$ est $\mathcal C^\infty$ de $\mathbb R_+^*\times\mathbb R$ dans $\mathbb R^2\setminus\{(0,0)\}$ (elle évite l'origine car $r>0$). Par composition avec $f$, de classe $\mathcal C^2$ sur $\mathbb R^2\setminus\{(0,0)\}$, la fonction $g$ est de classe $\mathcal C^2$ sur $\mathbb R_+^*\times\mathbb R$.

### Q8
#### Solution
Par dérivation en chaîne, en notant $f_x,f_y$ les dérivées partielles de $f$ évaluées en $(r\cos\theta,r\sin\theta)$ :

$$\frac{\partial g}{\partial r}(r,\theta)=\cos\theta\,f_x+\sin\theta\,f_y$$

$$\frac{\partial g}{\partial \theta}(r,\theta)=-r\sin\theta\,f_x+r\cos\theta\,f_y$$

### Q9
#### Solution
En dérivant une seconde fois (les dérivées de $f$ étant évaluées au même point) :

$$\frac{\partial^2 g}{\partial r^2}(r,\theta)=\cos^2\theta\,f_{xx}+2\sin\theta\cos\theta\,f_{xy}+\sin^2\theta\,f_{yy}$$

$$\frac{\partial^2 g}{\partial \theta^2}(r,\theta)=r^2\sin^2\theta\,f_{xx}-2r^2\sin\theta\cos\theta\,f_{xy}+r^2\cos^2\theta\,f_{yy}-r\cos\theta\,f_x-r\sin\theta\,f_y$$

### Q10
#### Solution
En combinant Q8 et Q9, les termes en $f_{xy}$, $f_x$ et $f_y$ se compensent et il reste

$$r^2\frac{\partial^2 g}{\partial r^2}+\frac{\partial^2 g}{\partial\theta^2}+r\frac{\partial g}{\partial r}=r^2\bigl(f_{xx}+f_{yy}\bigr)=r^2\,\Delta f.$$

Comme $r>0$, on a $\Delta f=0$ sur $\mathbb R^2\setminus\{(0,0)\}$ si et seulement si, pour tout $(r,\theta)\in\mathbb R_+^*\times\mathbb R$,

$$\boxed{r^2\frac{\partial^2 g}{\partial r^2}(r,\theta)+\frac{\partial^2 g}{\partial\theta^2}(r,\theta)+r\frac{\partial g}{\partial r}(r,\theta)=0.}$$

### Q11
#### Solution
Si $g$ est indépendante de $\theta$, on pose $g(r,\theta)=w(r)$. L'équation de Q10 devient

$$r^2 w''(r)+r w'(r)=0.$$

En posant $v=w'$, on obtient $(rv)'=rv'+v=0$, donc $rv=a$ puis $w'=a/r$ et $w(r)=a\ln r+b$. Les fonctions harmoniques radiales sur $\mathbb R^2\setminus\{(0,0)\}$ sont donc exactement

$$\boxed{f(x,y)=a\ln\|(x,y)\|+b=\frac a2\ln(x^2+y^2)+b,\qquad a,b\in\mathbb R.}$$

### Q12
#### Solution
D'après Q11, cherchons $f$ sous la forme $f(x,y)=\alpha\ln\|(x,y)\|+\beta$. Les conditions aux cercles de rayons $r_1,r_2$ donnent

$$\alpha\ln r_1+\beta=a,\qquad \alpha\ln r_2+\beta=b.$$

Comme $r_1\neq r_2$, on résout :

$$\alpha=\frac{b-a}{\ln(r_2/r_1)},\qquad \beta=a-\alpha\ln r_1.$$

D'où la fonction cherchée, de classe $\mathcal C^2$ sur $\mathbb R^2\setminus\{(0,0)\}$, harmonique d'après Q11 :

$$\boxed{f(x,y)=a+(b-a)\,\frac{\ln\bigl(\|(x,y)\|/r_1\bigr)}{\ln(r_2/r_1)}.}$$

## II.C — Variables polaires séparables

### Q13
#### Solution
Pour tout $r>0$ et tout $\theta$, les points $(r\cos\theta,r\sin\theta)$ et $(r\cos(\theta+2\pi),r\sin(\theta+2\pi))$ sont égaux, donc $f$ y prend la même valeur :

$$u(r)\,v(\theta)=u(r)\,v(\theta+2\pi).$$

Comme $f\not\equiv 0$, il existe $r_0>0$ tel que $u(r_0)\neq 0$ ; on en déduit $v(\theta)=v(\theta+2\pi)$ pour tout $\theta$. La fonction $v$ est donc **$2\pi$-périodique**.

### Q14
#### Solution
D'après Q10, l'harmonicité de $f$ s'écrit, pour tout $(r,\theta)\in\mathbb R_+^*\times\mathbb R$,

$$r^2 u''(r)\,v(\theta)+u(r)\,v''(\theta)+r u'(r)\,v(\theta)=0. \qquad (\star\star)$$

Puisque $f\not\equiv 0$, il existe $\theta_0$ tel que $v(\theta_0)\neq 0$. Alors $(\star\star)$ donne, pour tout $r>0$,

$$r^2 u''(r)+r u'(r)=-\frac{v''(\theta_0)}{v(\theta_0)}\,u(r)=\lambda\,u(r)$$

avec $\lambda=-v''(\theta_0)/v(\theta_0)$. Ainsi $u$ vérifie (II.1). En reportant dans $(\star\star)$, pour tout $(r,\theta)$ :

$$u(r)\,v''(\theta)=-\bigl(r^2u''(r)+ru'(r)\bigr)v(\theta)=-\lambda\,u(r)\,v(\theta).$$

Il existe $r_0>0$ tel que $u(r_0)\neq 0$, donc $v''(\theta)=-\lambda v(\theta)$ pour tout $\theta$ : $v$ vérifie (II.2).

### Q15
#### Solution
Si $\lambda=0$, (II.2) s'écrit $z''=0$, de solutions $z(\theta)=a\theta+b$. La $2\pi$-périodicité impose $a=0$. Les solutions $2\pi$-périodiques de (II.2) sont donc les **fonctions constantes**.

### Q16
#### Solution
L'équation (II.1) avec $\lambda=0$ est l'équation d'Euler $r^2z''+rz'=0$. En posant $t=\ln r$ et $Z(t)=z(e^t)$, on a $r z'(r)=Z'(t)$ et $r^2z''(r)=Z''(t)-Z'(t)$, donc $r^2z''+rz'=Z''(t)$. L'équation devient $Z''=0$, d'où $Z(t)=At+B$ et

$$\boxed{z(r)=A\ln r+B,\qquad A,B\in\mathbb R.}$$

### Q17
#### Solution
Si $\lambda=0$, Q15 donne $v$ constante, $v\equiv c$, et Q16 donne $u(r)=A\ln r+B$. Alors

$$f(r\cos\theta,r\sin\theta)=c\,(A\ln r+B)=a\ln r+b.$$

Les fonctions harmoniques à variables polaires séparables dans le cas $\lambda=0$ sont donc exactement

$$\boxed{f(x,y)=a\ln\|(x,y)\|+b,\qquad a,b\in\mathbb R.}$$

### Q18
#### Solution
L'équation (II.2) est $z''+\lambda z=0$ avec $\lambda\neq 0$.

- Si $\lambda=-\omega^2<0$, les solutions sont $A e^{\omega\theta}+B e^{-\omega\theta}$. Si une telle solution est $2\pi$-périodique et non nulle, en écrivant la périodicité on obtient $A(e^{2\pi\omega}-1)e^{\omega\theta}+B(e^{-2\pi\omega}-1)e^{-\omega\theta}=0$ pour tout $\theta$, d'où $A=B=0$ car $e^{\pm2\pi\omega}\neq 1$ : **aucune solution périodique non nulle**.
- Si $\lambda=\omega^2>0$, les solutions sont $A\cos(\omega\theta)+B\sin(\omega\theta)$. Une solution non nulle est $2\pi$-périodique si et seulement si $\omega\in\mathbb N^*$, c'est-à-dire $\lambda=n^2$ avec $n\in\mathbb N^*$.

Conclusion :

$$\boxed{\text{(II.2) admet des solutions $2\pi$-périodiques non nulles}\ \Longleftrightarrow\ \lambda=n^2,\ n\in\mathbb N^*,}$$

et ce sont alors les fonctions

$$\boxed{\theta\mapsto A\cos(n\theta)+B\sin(n\theta).}$$

### Q19
#### Solution
Posons $Z(t)=z(e^t)$ pour $t\in\mathbb R$ : comme $r\mapsto\ln r$ est un difféomorphisme $\mathcal C^\infty$ de $\mathbb R_+^*$ sur $\mathbb R$, $Z$ est $\mathcal C^2$ sur $\mathbb R$ et $z(r)=Z(\ln r)$. On a $rz'(r)=Z'(\ln r)$ et $r^2z''(r)=Z''(\ln r)-Z'(\ln r)$, donc (II.1) équivaut à

$$Z''(t)-\lambda Z(t)=0.$$

- Si $\lambda=\omega^2>0$ : $Z(t)=Ae^{\omega t}+Be^{-\omega t}$, donc

$$z(r)=A\,r^{\omega}+B\,r^{-\omega};$$

- si $\lambda=-\omega^2<0$ : $Z(t)=A\cos(\omega t)+B\sin(\omega t)$, donc

$$z(r)=A\cos(\omega\ln r)+B\sin(\omega\ln r).$$

Dans le cas harmonique de Q18 ($\lambda=n^2$), les solutions de (II.1) sur $\mathbb R_+^*$ sont donc

$$\boxed{z(r)=A\,r^{n}+B\,r^{-n}.}$$

### Q20
#### Solution
Dans le cas $\lambda=n^2>0$, une solution $z(r)=Ar^n+Br^{-n}$ admet une limite en $0^+$ si et seulement si $B=0$, car $r^{-n}\to+\infty$ quand $r\to0^+$ (et $r^n\to0$). Les solutions se prolongeant par continuité en $0$ sont donc

$$\boxed{z(r)=A\,r^{n},\qquad \text{prolongée par}\ z(0)=0.}$$

(Dans le cas $\lambda<0$, $\cos(\omega\ln r)$ et $\sin(\omega\ln r)$ n'ont pas de limite en $0^+$ ; seule la solution nulle se prolonge.)

## Partie III — Principe du maximum faible

## III.A — Maximum d'une fonction de laplacien strictement positif

### Q21
#### Solution
L'adhérence $\overline U$ est un compact de $\mathbb R^n$ (fermé borné), et $f$ est continue sur $\overline U$. D'après le théorème des bornes atteintes, $f$ est bornée et atteint ses bornes sur $\overline U$ : il existe $x_0\in\overline U$ tel que

$$f(x_0)=\max_{x\in\overline U}f(x).$$

### Q22
#### Solution
Supposons par l'absurde $x_0\in U$. Comme $\Delta f(x_0)>0$, au moins un des termes de la somme $\sum_i \partial^2f/\partial x_i^2(x_0)$ est strictement positif : il existe $i$ tel que

$$\frac{\partial^2 f}{\partial x_i^2}(x_0)>0.$$

Considérons $\varphi(t)=f(x_0+t e_i)$, définie pour $|t|$ assez petit puisque $U$ est ouvert. Alors $\varphi'(0)=\frac{\partial f}{\partial x_i}(x_0)=0$ (point intérieur où $f$ atteint son maximum sur $\overline U$, donc gradient nul) et $\varphi''(0)=\frac{\partial^2 f}{\partial x_i^2}(x_0)>0$. Par développement limité, $\varphi(t)=\varphi(0)+\frac{\varphi''(0)}{2}t^2+o(t^2)>\varphi(0)$ pour $0<|t|<\eta$ assez petit. Mais $x_0+te_i\in U\subset\overline U$, donc $f(x_0+te_i)>f(x_0)$ contredit la maximalité de $f(x_0)$ sur $\overline U$. Ainsi $x_0\notin U$, c'est-à-dire

$$\boxed{x_0\in\partial U.}$$

Comme $x_0\in\partial U$ et $f(x)\le f(x_0)$ pour tout $x\in\overline U$, on a $\sup_{y\in\partial U}f(y)=f(x_0)$. Pour $x\in U$, on a $f(x)\le f(x_0)$ ; si $f(x)=f(x_0)$, le point $x$ serait un point intérieur de $\overline U$ où $f$ atteint son maximum, et le raisonnement ci-dessus (avec $x$ à la place de $x_0$) donnerait une contradiction. Donc

$$\boxed{\forall x\in U,\quad f(x)<\sup_{y\in\partial U}f(y).}$$

### Q23
#### Solution
$g_\varepsilon=f+\varepsilon\|x\|^2$ est continue sur $\overline U$ et $\mathcal C^2$ sur $U$ (somme de fonctions ayant ces régularités). De plus, sur $U$,

$$\Delta g_\varepsilon=\Delta f+\varepsilon\,\Delta(\|x\|^2)=0+\varepsilon\cdot 2n>0$$

car $\Delta(\|x\|^2)=\sum_{i=1}^n\frac{\partial^2}{\partial x_i^2}\Bigl(\sum_{j=1}^n x_j^2\Bigr)=2n$.

## III.B — Principe du maximum faible et unicité

### Q24
#### Solution
D'après Q23, $g_\varepsilon$ est continue sur $\overline U$, $\mathcal C^2$ sur $U$ et vérifie $\Delta g_\varepsilon>0$ sur $U$. Le résultat de Q22 appliqué à $g_\varepsilon$ donne, pour tout $x\in U$,

$$g_\varepsilon(x)<\sup_{y\in\partial U}g_\varepsilon(y).$$

Or $\sup_{\partial U}g_\varepsilon\le\sup_{\partial U}f+\varepsilon\sup_{\partial U}\|y\|^2=\sup_{\partial U}f+\varepsilon M^2$ avec $M=\max_{\overline U}\|x\|$ (fini, $\overline U$ compact), et $g_\varepsilon(x)=f(x)+\varepsilon\|x\|^2\ge f(x)$. Donc pour tout $x\in U$ et tout $\varepsilon>0$ :

$$f(x)<\sup_{y\in\partial U}f(y)+\varepsilon(M^2+1).$$

En faisant tendre $\varepsilon\to0^+$ :

$$\boxed{\forall x\in U,\quad f(x)\le\sup_{y\in\partial U}f(y).}$$

### Q25
#### Solution
Posons $h=f_1-f_2$. Alors $h$ est continue sur $\overline U$, $\mathcal C^2$ et harmonique sur $U$ (Q1), et $h=0$ sur $\partial U$. En appliquant Q24 à $h$ et à $-h$ :

$$\forall x\in U,\quad h(x)\le\sup_{\partial U}h=0\quad\text{et}\quad -h(x)\le\sup_{\partial U}(-h)=0.$$

Donc $h(x)=0$ pour tout $x\in U$ : les fonctions $f_1$ et $f_2$ sont **égales sur $U$**.

## Partie IV — Fonctions harmoniques et fonctions développables en série entière

## IV.A — Parties réelle et imaginaire

### Q26
#### Solution
La série $\sum a_n z^n$ (avec $z=x+iy$) a un rayon de convergence au moins égal à $R$. D'après le théorème sur les séries entières, sa somme $f$ est $\mathcal C^\infty$ sur $D(0,R)$ et les dérivées partielles s'obtiennent par dérivation terme à terme, les séries dérivées ayant même rayon :

$$\frac{\partial f}{\partial x}(x,y)=\sum_{n\ge1}n a_n z^{n-1},\qquad \frac{\partial f}{\partial y}(x,y)=i\sum_{n\ge1}n a_n z^{n-1}.$$

On en déduit que **$f$ est de classe $\mathcal C^\infty$ sur $D(0,R)$** : par récurrence, toutes les dérivées partielles à tout ordre de $f$ sont des sommes de séries entières de rayon au moins $R$.

### Q27
#### Solution
Posons $f=u+iv$. De Q26, $\frac{\partial f}{\partial y}=i\frac{\partial f}{\partial x}$, ce qui donne les équations de Cauchy–Riemann :

$$u_x=v_y\quad\text{et}\quad u_y=-v_x.$$

Comme $f$ est $\mathcal C^\infty$, $u$ et $v$ sont $\mathcal C^\infty$ et le théorème de Schwarz s'applique :

$$\Delta u=u_{xx}+u_{yy}=(v_y)_x+(-v_x)_y=v_{yx}-v_{xy}=0$$

$$\Delta v=v_{xx}+v_{yy}=(-u_y)_x+(u_x)_y=-u_{yx}+u_{xy}=0.$$

Donc $u$ et $v$ sont harmoniques sur $D(0,R)$.

## IV.B — Inverse et produit

### Q28
#### Solution
Si $f$ ne s'annule pas sur $D(0,R)$, alors $1/f$ est $\mathcal C^1$ sur $D(0,R)$ (composée de $f$, $\mathcal C^1$ d'après Q26, et de $z\mapsto1/z$, $\mathcal C^1$ sur $\mathbb C^*$). De plus,

$$\frac{\partial(1/f)}{\partial y}=-\frac{f_y}{f^2}=-\frac{i f_x}{f^2}=i\,\frac{\partial(1/f)}{\partial x}.$$

D'après le critère admis en IV.B, $1/f$ se développe en série entière sur $D(0,R)$.

### Q29
#### Solution
D'après Q27, $u$ et $v$ sont harmoniques, donc

$$\Delta(uv)=u\,\Delta v+v\,\Delta u+2\nabla u\cdot\nabla v=2\,(u_xv_x+u_yv_y).$$

Les équations de Cauchy–Riemann donnent $u_x=v_y$ et $u_y=-v_x$, d'où

$$u_xv_x+u_yv_y=v_yv_x-v_xv_y=0.$$

Ainsi $\Delta(uv)=0$ : **$uv$ est harmonique** sur $D(0,R)$.

## IV.C — Conjuguée harmonique

### Q30
#### Solution
$h=g_x-i g_y$ est $\mathcal C^1$ sur $D(0,R)$ car $g$ est $\mathcal C^2$. Calculons :

$$\frac{\partial h}{\partial y}=g_{xy}-i g_{yy}\qquad\text{et}\qquad i\frac{\partial h}{\partial x}=i g_{xx}+g_{yx}.$$

Par le théorème de Schwarz, $g_{xy}=g_{yx}$, et comme $g$ est harmonique, $g_{xx}=-g_{yy}$. Donc $\frac{\partial h}{\partial y}=i\frac{\partial h}{\partial x}$ sur $D(0,R)$. D'après le critère admis, $h$ se développe en série entière sur $D(0,R)$.

### Q31
#### Solution
D'après Q30, écrivons $h(z)=\sum_{n\ge0}b_n z^n$ sur $D(0,R)$. La série primitive

$$H(z)=c+\sum_{n\ge0}\frac{b_n}{n+1}z^{n+1},\qquad c\in\mathbb R,$$

a même rayon de convergence, donc se développe en série entière sur $D(0,R)$, et $H'=h$. Écrivons $H=P+iQ$ ; $H$ étant développable en série entière, Cauchy–Riemann donne $P_x=Q_y$, $P_y=-Q_x$, et

$$H'=P_x+iQ_x=P_x-iP_y.$$

Comme $H'=h=g_x-i g_y$, on obtient $P_x=g_x$ et $P_y=g_y$ sur $D(0,R)$. Ainsi $\nabla(P-g)=0$ sur le disque connexe $D(0,R)$, donc $P-g$ est une constante réelle $c_0$. Alors $g=P-c_0=\mathrm{Re}(H-c_0)$, et $H-c_0$ se développe encore en série entière sur $D(0,R)$.

## IV.D — Propriété de la moyenne et conséquences

### Q32
#### Solution
Soit $r\in[0,R[$. Sur le cercle $|z|=r<R$, la série $\sum a_n r^n e^{int}$ converge normalement en $t$ (car $\sum|a_n|r^n$ converge), donc on peut intégrer terme à terme :

$$\frac{1}{2\pi}\int_0^{2\pi}f(re^{it})\,dt=\sum_{n\ge0}a_nr^n\frac{1}{2\pi}\int_0^{2\pi}e^{int}\,dt=a_0=f(0),$$

puisque $\int_0^{2\pi}e^{int}dt=0$ pour $n\ge1$. Donc

$$\boxed{\forall r\in[0,R[,\quad f(0)=\frac{1}{2\pi}\int_0^{2\pi}f(r\cos t,r\sin t)\,dt.}$$

### Q33
#### Solution
Soit $g\in\mathcal H(D(0,R))$. D'après Q31, $g=\mathrm{Re}\,H$ avec $H$ développable en série entière sur $D(0,R)$. Q32 appliqué à $H$ donne $H(0)=\frac{1}{2\pi}\int_0^{2\pi}H(re^{it})dt$. En prenant les parties réelles (l'intégrale d'une fonction continue à valeurs complexes commute avec $\mathrm{Re}$) :

$$\boxed{\forall r\in[0,R[,\quad g(0)=\frac{1}{2\pi}\int_0^{2\pi}g(r\cos t,r\sin t)\,dt.}$$

(Propriété de la moyenne pour les fonctions harmoniques.)

### Q34
#### Solution
D'après Q32 et l'inégalité triangulaire intégrale, pour tout $r\in[0,R[$ :

$$|f(0)|=\left|\frac{1}{2\pi}\int_0^{2\pi}f(re^{it})\,dt\right|\le\frac{1}{2\pi}\int_0^{2\pi}|f(re^{it})|\,dt\le\sup_{t\in\mathbb R}|f(r\cos t,r\sin t)|.$$

### Q35
#### Solution
De même, pour $g\in\mathcal H(D(0,R))$ et $r\in[0,R[$, Q33 donne

$$\boxed{|g(0)|\le\sup_{t\in\mathbb R}|g(r\cos t,r\sin t)|.}$$

### Q36
#### Solution
Supposons que $|f|$ admette un maximum en $0$ : $|f(0)|\ge|f(z)|$ pour tout $z\in D(0,R)$. Soit $r\in[0,R[$. D'après Q34,

$$|f(0)|\le\frac{1}{2\pi}\int_0^{2\pi}|f(re^{it})|\,dt\le\frac{1}{2\pi}\int_0^{2\pi}|f(0)|\,dt=|f(0)|.$$

Les inégalités sont donc des égalités ; comme $t\mapsto|f(re^{it})|$ est continue et majorée par $|f(0)|$, la moyenne égale à $|f(0)|$ force $|f(re^{it})|=|f(0)|$ pour tout $t$. Ainsi $|f|=|f(0)|$ sur chaque cercle $|z|=r<R$, donc sur $D(0,R)$.

Si $f(0)=0$, alors $f\equiv0$ sur $D(0,R)$ : $f$ est constante. Sinon, $c:=|f(0)|>0$ et $u^2+v^2=c^2$ sur $D(0,R)$. En dérivant par rapport à $x$ et $y$, puis en utilisant Cauchy–Riemann ($u_x=v_y$, $u_y=-v_x$) :

$$u u_x+v v_x=0\qquad\text{et}\qquad v u_x-u v_x=0.$$

Le déterminant du système en $(u_x,v_x)$ vaut $-(u^2+v^2)=-c^2\neq0$, donc $u_x=v_x=0$ sur $D(0,R)$, puis $u_y=v_y=0$. Les fonctions $u$ et $v$ sont donc constantes sur le connexe $D(0,R)$, et **$f$ est constante** sur $D(0,R)$.

### Q37
#### Solution
Soit $P\in\mathbb C[X]$ non constant. Supposons par l'absurde que $P$ ne s'annule pas sur $\mathbb C$. Alors $Q:=1/P$ est définie sur $\mathbb C$, de classe $\mathcal C^1$, et comme $P$ est développable en série entière sur tout disque (polynôme), on a $P_y=iP_x$, d'où

$$Q_y=-\frac{P_y}{P^2}=i\left(-\frac{P_x}{P^2}\right)=iQ_x.$$

Par le critère admis (IV.B) appliqué sur chaque $D(0,R)$, $Q$ se développe en série entière sur $\mathbb C$. Comme $P$ est non constant, $|P(z)|\to+\infty$ quand $|z|\to+\infty$, donc $|Q(z)|\to0$. Il existe donc $R_0$ tel que $|Q(z)|\le|Q(0)|$ pour $|z|\ge R_0$. Sur le compact $\overline{D(0,R_0)}$, $|Q|$ atteint son maximum en un point $z_0$, et $|Q(z_0)|\ge|Q(0)|\ge\sup_{|z|\ge R_0}|Q|$ : ainsi $|Q|$ admet un **maximum global** en $z_0\in\mathbb C$.

Appliquons Q36 à la fonction $w\mapsto Q(z_0+w)$, développable en série entière sur $D(0,\rho)$ pour tout $\rho>0$, et dont le module admet un maximum en $0$ : elle est constante sur $D(0,\rho)$, pour tout $\rho$. Donc $Q$ est constante sur $\mathbb C$, puis $P$ aussi, ce qui contredit le fait que $P$ est non constant. Finalement, **tout polynôme complexe non constant admet au moins une racine** (théorème de d'Alembert-Gauss).

## Partie V — Résolution du problème de Dirichlet dans le disque unité de $\mathbb R^2$

### Q38
#### Solution
Pour $t$ fixé et $|z|<1$, posons $w=z e^{-it}$, de sorte que $|w|=|z|<1$. Alors

$$\frac{e^{it}+z}{e^{it}-z}=\frac{1+ze^{-it}}{1-ze^{-it}}=\frac{1+w}{1-w}=(1+w)\sum_{n\ge0}w^n=1+2\sum_{n\ge1}w^n.$$

La série géométrique converge normalement pour $|w|\le|z|<1$, donc

$$\boxed{\frac{e^{it}+z}{e^{it}-z}=1+2\sum_{n\ge1}e^{-int}z^{n},}$$

série entière en $z$ de rayon au moins $1$. En prenant la partie réelle, $\mathcal P(t,z)=1+2\sum_{n\ge1}\mathrm{Re}(e^{-int}z^n)$.

Posons $c_n=\frac{1}{2\pi}\int_0^{2\pi}h(t)e^{-int}dt$. Par convergence normale en $t$ pour $|z|\le\rho<1$, on intègre terme à terme dans la définition de $g$ :

$$g(z)=c_0+2\,\mathrm{Re}\Bigl(\sum_{n\ge1}c_n z^n\Bigr)=\mathrm{Re}\,F(z)\quad\text{avec}\quad F(z)=c_0+2\sum_{n\ge1}c_n z^n.$$

Comme $h$ est continue $2\pi$-périodique, $|c_n|\le M:=\sup_{t\in\mathbb R}|h(t)|<+\infty$, donc la série définissant $F$ a un rayon de convergence au moins $1$ : $F$ se développe en série entière sur $D(0,1)$. D'après Q27, $(x,y)\mapsto\mathrm{Re}\,F(x+iy)=g(x+iy)$ est **harmonique sur $D(0,1)$**.

### Q39
#### Solution
Pour $|z|<1$, la série de Q38 converge uniformément en $t$ sur $[0,2\pi]$, donc on intègre terme à terme :

$$\frac{1}{2\pi}\int_0^{2\pi}\mathcal P(t,z)\,dt=\mathrm{Re}\left(1+2\sum_{n\ge1}z^n\frac{1}{2\pi}\int_0^{2\pi}e^{-int}dt\right)=\mathrm{Re}(1)=1.$$

$$\boxed{\forall z,\ |z|<1,\quad \frac{1}{2\pi}\int_0^{2\pi}\mathcal P(t,z)\,dt=1.}$$

### Q40
#### Solution
Pour $z$ fixé, l'application $t\mapsto h(t)\mathcal P(t,z)$ est $2\pi$-périodique : $h$ l'est par hypothèse, et $\mathcal P(t+2\pi,z)=\mathcal P(t,z)$ car $e^{i(t+2\pi)}=e^{it}$. L'intégrale d'une fonction continue $2\pi$-périodique sur un intervalle quelconque de longueur $2\pi$ est la même (par périodicité et changement de variable). Donc

$$\boxed{\forall\varphi\in\mathbb R,\ \forall z,\ |z|<1,\quad g(z)=\frac{1}{2\pi}\int_{\varphi}^{\varphi+2\pi}h(t)\mathcal P(t,z)\,dt.}$$

### Q41
#### Solution
Soit $z=re^{i\theta}$ avec $r\in[0,1[$. En multipliant numérateur et dénominateur par $e^{-it}$ :

$$\frac{e^{it}+re^{i\theta}}{e^{it}-re^{i\theta}}=\frac{1+re^{i(\theta-t)}}{1-re^{i(\theta-t)}}.$$

En notant $\alpha=\theta-t$ et en multipliant par le conjugué du dénominateur, la partie réelle vaut

$$\mathrm{Re}\left(\frac{1+re^{i\alpha}}{1-re^{i\alpha}}\right)=\frac{1-r^2}{|1-re^{i\alpha}|^2}=\frac{1-r^2}{1-2r\cos\alpha+r^2}.$$

Comme $\cos(\theta-t)=\cos(t-\theta)$ :

$$\boxed{\mathcal P(t,re^{i\theta})=\frac{1-r^2}{1-2r\cos(t-\theta)+r^2}.}$$

En particulier $\mathcal P(t,z)\ge0$ pour $|z|<1$.

### Q42
#### Solution
Soit $\delta\in\,]0,\pi[$ et $\varphi\in\mathbb R$. Écrivons $z=re^{i\theta}$ avec $z\to e^{i\varphi}$ (donc $r\to1^-$ et $\theta\to\varphi$). Pour $t\in[\varphi+\delta,\varphi+2\pi-\delta]$ et $z$ assez proche de $e^{i\varphi}$, la quantité $t-\theta$ (modulo $2\pi$) appartient à $[\delta/2,2\pi-\delta/2]$, donc $\cos(t-\theta)\le\cos(\delta/2)<1$. D'après Q41, pour $r\ge1/2$ :

$$0\le\mathcal P(t,z)=\frac{1-r^2}{1-2r\cos(t-\theta)+r^2}\le\frac{1-r^2}{1-\cos(\delta/2)}.$$

Cette majoration est uniforme en $t$ sur l'intervalle et le membre de droite tend vers $0$ quand $r\to1^-$. On en déduit

$$\boxed{\int_{\varphi+\delta}^{\varphi+2\pi-\delta}\mathcal P(t,z)\,dt\xrightarrow[z\to e^{i\varphi}]{}0.}$$

### Q43
#### Solution
$h$ est continue et $2\pi$-périodique sur $\mathbb R$, donc uniformément continue sur $\mathbb R$ (théorème de Heine sur $[0,2\pi]$, transporté par périodicité). Notons $M=\sup_{t\in\mathbb R}|h(t)|<+\infty$. Soit $\varepsilon>0$ ; il existe $\delta\in\,]0,\pi[$ tel que

$$|t-t'|\le\delta\ \Longrightarrow\ |h(t)-h(t')|\le\varepsilon.$$

Fixons $\varphi\in\mathbb R$ et $z$ avec $|z|<1$. D'après Q39 et Q40,

$$g(z)-h(\varphi)=\frac{1}{2\pi}\int_{\varphi}^{\varphi+2\pi}\bigl(h(t)-h(\varphi)\bigr)\mathcal P(t,z)\,dt.$$

On coupe $[\varphi,\varphi+2\pi]$ en $[\varphi,\varphi+\delta]$, $[\varphi+\delta,\varphi+2\pi-\delta]$ et $[\varphi+2\pi-\delta,\varphi+2\pi]$. Sur les deux intervalles extrêmes, $|t-\varphi|\le\delta$ ou $|t-(\varphi+2\pi)|\le\delta$, donc $|h(t)-h(\varphi)|\le\varepsilon$ (car $h(\varphi+2\pi)=h(\varphi)$) ; sur l'intervalle médian, $|h(t)-h(\varphi)|\le2M$. Comme $\mathcal P(t,z)\ge0$ (Q41) :

$$|g(z)-h(\varphi)|\le\varepsilon\,\frac{1}{2\pi}\int_{\varphi}^{\varphi+2\pi}\mathcal P(t,z)\,dt+2M\,\frac{1}{2\pi}\int_{\varphi+\delta}^{\varphi+2\pi-\delta}\mathcal P(t,z)\,dt.$$

Avec Q39, il vient, pour tout $\varphi\in\mathbb R$ et tout $z$, $|z|<1$ :

$$\boxed{|g(z)-h(\varphi)|\le\varepsilon+\bigl(M+|h(\varphi)|\bigr)\,\frac{1}{2\pi}\int_{\varphi+\delta}^{\varphi+2\pi-\delta}\mathcal P(t,z)\,dt,}$$

inégalité de la forme annoncée (la constante devant l'intégrale sur l'arc « lointain » est $\sup_t|h(t)|+|h(\varphi)|\le2\sup_t|h(t)|$ ; seule importe pour la suite le fait que cette intégrale tend vers $0$ quand $z\to e^{i\varphi}$, d'après Q42).

### Q44
#### Solution
**Existence.** Définissons $f$ sur $\overline{D(0,1)}$ par $f(z)=g(z)$ si $|z|<1$ et $f(e^{i\varphi})=h(\varphi)$. C'est bien défini car $e^{i\varphi}=e^{i\varphi'}$ entraîne $\varphi'=\varphi+2k\pi$ et $h(\varphi')=h(\varphi)$. La fonction $f$ est continue sur $D(0,1)$ (car $g$ est $\mathcal C^2$ d'après Q38) et, sur le bord, si $z\to e^{i\varphi}$ dans le disque : étant donné $\varepsilon>0$, on choisit $\delta$ donné par Q43 pour $\varepsilon/2$, puis, d'après Q42, $\eta>0$ tel que $|z-e^{i\varphi}|<\eta$ entraîne $\frac{1}{2\pi}\int_{\varphi+\delta}^{\varphi+2\pi-\delta}\mathcal P(t,z)dt<\frac{\varepsilon}{4M+2}$ (si $M=0$, $h\equiv0$ et $g\equiv0$, cas trivial). Alors Q43 donne $|g(z)-h(\varphi)|<\varepsilon$. Donc $g(z)\to h(\varphi)$ quand $z\to e^{i\varphi}$ : $f$ est continue sur $\overline{D(0,1)}$. Par construction, $f$ est $\mathcal C^2$ sur $D(0,1)$ avec $\Delta f=0$ (Q38) et $f(\cos t,\sin t)=h(t)$ pour tout $t$. **Il existe une solution.**

**Unicité.** Soient $f_1,f_2$ deux solutions. L'ouvert $U=D(0,1)$ de $\mathbb R^2$ est borné et non vide, $f_1-f_2$ est continue sur $\overline U$, $\mathcal C^2$ et harmonique sur $U$, et nulle sur $\partial U=\partial D(0,1)$ (car $f_1=f_2=h$ sur le cercle unité). D'après Q25, $f_1=f_2$ sur $U$, puis sur $\overline U$ par continuité. **La solution est unique.**

## Bilan

- **Partie I** : $\mathcal H(U)$ est un sous-espace vectoriel stable par dérivations partielles (Q1–Q2) ; $f$ et $f^2$ harmoniques simultanément si et seulement si $f$ est constante sur $U$ connexe (Q3) ; le produit de deux fonctions harmoniques n'est pas harmonique en général, $\Delta(fg)=2\nabla f\cdot\nabla g$ (Q4).
- **Partie II** : les harmoniques à variables séparées cartésiennes sont les produits $(ax+b)(cy+d)$, cos/sinh ou exp/cos selon le signe de $\lambda$ (Q5–Q6) ; en polaires, $\Delta f=0$ équivaut à $r^2g_{rr}+g_{\theta\theta}+rg_r=0$ (Q10) ; les harmoniques radiales sont $a\ln r+b$ (Q11–Q12), ce qui résout le problème des deux cercles concentriques (Q12) ; en polaires séparables, $\lambda=n^2$, $v=A\cos n\theta+B\sin n\theta$, $u=Ar^n+Br^{-n}$, et seules les $Ar^n$ se prolongent en $0$ (Q13–Q20).
- **Partie III** : principe du maximum faible — si $f$ est continue sur $\overline U$, $\mathcal C^2$ et harmonique sur l'ouvert borné $U$, alors $\max_{\overline U}f=\max_{\partial U}f$, avec inégalité stricte à l'intérieur si $\Delta f>0$ (Q21–Q24) ; d'où l'unicité pour le problème de Dirichlet (Q25). La preuve clé est la perturbation $g_\varepsilon=f+\varepsilon\|x\|^2$, de laplacien $2n\varepsilon>0$.
- **Partie IV** : une série entière est $\mathcal C^\infty$, ses parties réelle et imaginaire sont harmoniques (Cauchy–Riemann), $1/f$ est série entière si $f$ ne s'annule pas, $uv$ est harmonique, toute harmonique $g$ sur un disque est partie réelle d'une série entière (primitive de $g_x-ig_y$) (Q26–Q31) ; propriété de la moyenne pour les séries entières puis pour les harmoniques (Q32–Q33), inégalité de la moyenne (Q34–Q35), principe du maximum du module (Q36), théorème de d'Alembert-Gauss (Q37).
- **Partie V** : le noyau de Poisson $\mathcal P(t,z)=\mathrm{Re}\frac{e^{it}+z}{e^{it}-z}=\frac{1-|z|^2}{|e^{it}-z|^2}$ est positif, d'intégrale $2\pi$ (Q38–Q39, Q41), et sa masse se concentre au point $e^{i\varphi}$ quand $z\to e^{i\varphi}$ (Q42–Q43, théorème de Heine) ; la formule intégrale de Poisson $g(z)=\frac{1}{2\pi}\int_0^{2\pi}h(t)\mathcal P(t,z)dt$ fournit alors une solution continue au bord du problème de Dirichlet dans le disque unité (Q38, Q44), unique d'après le principe du maximum faible (Q25, Q44).
- **Méthodes à retenir** : séparation des variables et équations d'Euler (changement $t=\ln r$), laplacien en polaires, perturbation $f+\varepsilon\|x\|^2$ pour le maximum faible, dérivation/primitive terme à terme des séries entières, équations de Cauchy–Riemann, propriété de la moyenne, concentration du noyau de Poisson (Heine + positivité).
