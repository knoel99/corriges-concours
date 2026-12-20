# X TA — Épreuve pratique de mathématiques 1985 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9d49ff7dff3020c1bfedea2bd9f10eaf6709dd79#diff-bfae5d6fce28eefe6fb4ac70227cc814aea09045c750641aa4f393931fa049c6) |

## Présentation du sujet

Cette épreuve de deux heures comporte six questions. Elle construit des approximations rationnelles de $\pi$ par division de polynômes et intégration. Les intégrales $I_{p,q}$ fournissent les bornes d’erreur.

### Q1

#### Solution

Dans la division par $x^2+1$, le reste est de la forme $ax+b$, à coefficients réels. Son évaluation en $i$ est nulle exactement lorsque ses deux coefficients sont nuls. L’annulation en $i$ caractérise donc la divisibilité.

Posons $F(x)=x^4(1-x)^4$. Comme $i(1-i)=1+i$ et $(1+i)^2=2i$, on trouve $F(i)=-4$. Ainsi $P_1(i)=A-4$ et l’unique choix est $\boxed{A=4}$.

La division donne le quotient suivant, que l’on vérifie en le multipliant par $x^2+1$.

$$Q_1(x)=x^6-4x^5+5x^4-4x^2+4$$

On intègre chacun de ses monômes.

$$J_1=\frac17-\frac46+\frac55-\frac43+4$$

$$\boxed{J_1=\frac{22}{7}}$$

Par ailleurs, l’intégrale $I$ vaut $4[\arctan x]_0^1$, donc $\boxed{I=\pi}$. Au millionième, on obtient

$$J_1\simeq 3{,}142857$$

$$I\simeq 3{,}141593$$

### Q2

#### Solution

En développant $(1-x)^4$ et en intégrant terme à terme, on obtient

$$K_1=\frac15-\frac46+\frac67-\frac48+\frac19$$

$$\boxed{K_1=\frac1{630}}$$

D’après Q1, la différence des deux intégrales s’écrit

$$J_1-\pi=\int_0^1\frac{F(x)}{1+x^2}\,\mathrm{d}x$$

La fonction $F$ est strictement positive sur $]0,1[$. Le facteur $1/(1+x^2)$ y est strictement compris entre un demi et un.

En intégrant, on minore $J_1-\pi$ par $K_1/2$ et on le majore par $K_1$, avec des inégalités strictes. En isolant $\pi$, on obtient

$$\boxed{J_1-K_1<\pi}$$

$$\boxed{\pi<J_1-\frac{K_1}{2}}$$

Les deux bornes rationnelles sont respectivement $1979/630$ et $3959/1260$.

### Q3

#### Solution

Pour $q\ge 1$, on intègre par parties en prenant $x^{p+1}/(p+1)$ pour primitive de $x^p$. Le terme de bord s’annule en zéro par le facteur $x^{p+1}$ et en un par le facteur $(1-x)^q$. Comme la dérivée de $(1-x)^q$ vaut $-q(1-x)^{q-1}$, le signe moins de l’intégration par parties disparaît. Il vient

$$\boxed{I_{p,q}=\frac{q}{p+1}I_{p+1,q-1}}$$

Après $q$ applications, le produit des numérateurs vaut $q!$ et celui des dénominateurs vaut $(p+q)!/p!$. L’intégrale restante est $I_{p+q,0}=1/(p+q+1)$. Par conséquent,

$$\boxed{I_{p,q}=\frac{p!\,q!}{(p+q+1)!}}$$

La formule vaut aussi pour $q=0$ par intégration directe. Avec les deux indices égaux à $4$, on retrouve la valeur $I_{4,4}=1/630$ de Q2.

### Q4

#### Solution

D’après Q3, $K_2=(8!)^2/17!$. Après simplification,

$$\boxed{K_2=\frac1{218790}}$$

Sa valeur décimale commence par $0{,}00000457059$. Au millionième, on obtient $\boxed{K_2\simeq 0{,}000005}$.

Notons $E_2$ l’intégrale à encadrer.

$$E_2=\int_0^1\frac{x^8(1-x)^8}{1+x^2}\,\mathrm{d}x$$

Sur $]0,1[$, le poids $x^8(1-x)^8$ est strictement positif. Le facteur $1/(1+x^2)$ y est strictement compris entre $1/2$ et $1$. En multipliant puis en intégrant, on obtient

$$\boxed{\frac{K_2}{2}<E_2}$$

$$\boxed{E_2<K_2}$$

### Q5

#### Solution

On a $P_2=4+\lambda_2 F^2$ et $F(i)=-4$. L’annulation en $i$ impose $4+16\lambda_2=0$. La valeur $\boxed{\lambda_2=-1/4}$ est donc l’unique choix qui assure la divisibilité par $x^2+1$.

En factorisant $4-F^2/4$, on obtient le quotient $Q_2$.

$$Q_2(x)=Q_1(x)\left(1-\frac{F(x)}4\right)$$

Le développement se lit sous la forme suivante.

$$4Q_2(x)=16(1-x^2+x^4-x^6)+x^8 R(x)$$

$$R(x)=15+8x-43x^2+48x^3-27x^4+8x^5-x^6$$

En divisant par 4, les coefficients de $Q_2$ sont :

$$Q_2(x)=4-4x^2+4x^4-4x^6+\frac{15}{4}x^8+2x^9-\frac{43}{4}x^{10}+12x^{11}-\frac{27}{4}x^{12}+2x^{13}-\frac{1}{4}x^{14}$$

En intégrant terme à terme, on obtient

$$J_2=4-\frac43+\frac45-\frac47+\frac5{12}+\frac15-\frac{43}{44}+1-\frac{27}{52}+\frac17-\frac1{60}$$

$$\boxed{J_2=\frac{47171}{15015}}$$

Au millionième,

$$\boxed{J_2\simeq 3{,}141592}$$

Le terme constant $4$ de $P_2$ contribue $I=\pi$ (Q1), donc $J_2=\pi+\lambda_2 E_2$. Puisque $-\lambda_2>0$, l’encadrement de Q4 donne

$$\boxed{J_2-\lambda_2\frac{K_2}{2}<\pi}$$

$$\boxed{\pi<J_2-\lambda_2 K_2}$$

Les valeurs exactes permettent de vérifier numériquement ces inégalités. La borne inférieure vaut $38491543/12252240$, qui est strictement inférieur à $3{,}1415926$. La borne supérieure vaut $3849155/1225224$, qui est strictement supérieur à $3{,}1415927$. La valeur connue de $\pi$ est comprise entre ces deux décimaux.

Les arrondis au millionième sont insuffisants pour certifier la comparaison. Une valeur de $J_2$ égale à $3{,}1415924$ aurait le même arrondi. Avec $K_2$ exact, cette valeur donnerait une borne inférieure supérieure à $\pi$.

### Q6

#### Solution

On a $P_3=4+\lambda_3 F^3$. Comme $F(i)=-4$, l’annulation en $i$ impose $4-64\lambda_3=0$. Le choix $\boxed{\lambda_3=1/16}$ assure la divisibilité par $x^2+1$.

L’intégrale $J_3$ du quotient est rationnelle puisque celui-ci est un polynôme à coefficients rationnels.

Par Q3, $K_3=(12!)^2/25!$, d’où

$$\boxed{K_3=\frac1{67603900}}$$

Le terme constant de $P_3$ contribue $\pi$, comme en Q1, donc la différence s’écrit

$$\pi-J_3=-\frac1{16}\int_0^1\frac{x^{12}(1-x)^{12}}{1+x^2}\,\mathrm{d}x$$

L’intégrale est strictement positive, donc $\boxed{\pi-J_3<0}$. En encadrant le facteur $1/(1+x^2)$ comme en Q4, on obtient

$$\boxed{\frac{1}{2163324800}<|\pi-J_3|}$$

$$\boxed{|\pi-J_3|<\frac{1}{1081662400}}$$

L’erreur absolue est ainsi comprise entre $4{,}62\times10^{-10}$ et $9{,}25\times10^{-10}$, avec des arrondis vers l’extérieur.

## Bilan

Les quotients polynomiaux donnent trois approximations rationnelles. $J_1$ et $J_3$ sont supérieurs à $\pi$. $J_2$ lui est inférieur. L’erreur de $J_3$ est strictement inférieure à $10^{-9}$.
