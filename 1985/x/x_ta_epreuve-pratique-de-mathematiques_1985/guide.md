# X TA — Épreuve pratique de mathématiques 1985 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9d49ff7dff3020c1bfedea2bd9f10eaf6709dd79#diff-dfbe40b4ce710ccca0020bb9c6c392c7d36c6ba96458f22737c58ee84aa8e3b5) |

## Présentation du sujet

Cette épreuve de deux heures comporte six questions reliées par un même problème. Une intégrale connue donne $\pi$. En ajoutant au numérateur un polynôme choisi pour éliminer le dénominateur, on obtient une intégrale rationnelle dont on peut borner l’écart à $\pi$.

Les Q1 et Q2 réalisent la construction avec un premier polynôme. Les Q3 et Q4 calculent les intégrales qui mesurent l’erreur. Les Q5 et Q6 reprennent la construction avec des puissances plus élevées. L’intégration par parties de Q3 et l’encadrement de Q4 sont courts. Sur les deux heures, consacrer davantage de temps au développement du quotient de Q5 et réserver quelques minutes à la comparaison des valeurs exactes avec les arrondis demandés.

### Q1

> [!INDICATION]
> Caractériser la divisibilité par $x^2+1$ en examinant le reste de la division euclidienne.

> [!INDICATION]
> Évaluer le numérateur en $i$ en regroupant $i$ et $1-i$ avant de les élever à la puissance quatre. Chercher ensuite une primitive de $1/(1+x^2)$ pour l’intégrale $I$.

#### Solution

**Rappel de cours.** Dans la division d’un polynôme réel par $x^2+1$, le reste s’écrit $ax+b$ à coefficients réels. En $i$, le produit du diviseur par le quotient s’annule. La valeur du polynôme est donc $ai+b$. Elle est nulle exactement lorsque ses parties réelle et imaginaire sont nulles, ce qui caractérise la divisibilité.

Posons $F(x)=x^4(1-x)^4$. On calcule d’abord $i(1-i)=1+i$. Le carré de $1+i$ vaut $2i$, donc

$$F(i)=-4$$

Ainsi $P_1(i)=A-4$ et la valeur unique qui convient est $\boxed{A=4}$. En divisant $4+F$ par $x^2+1$, on trouve

$$Q_1(x)=x^6-4x^5+5x^4-4x^2+4$$

Le produit par $x^2+1$ redonne le développement de $4+F$. La primitive de $x^k$ s’annulant en zéro est $x^{k+1}/(k+1)$. L’intégrale du quotient vaut donc

$$J_1=\frac17-\frac46+\frac55-\frac43+4$$

$$\boxed{J_1=\frac{22}{7}}$$

La dérivée de $\arctan$ est $1/(1+x^2)$. Comme $\arctan(0)=0$ et $\arctan(1)=\pi/4$, il vient

$$I=4[\arctan x]_0^1$$

$$\boxed{I=\pi}$$

Au millionième, les deux résultats sont

$$J_1\simeq 3{,}142857$$

$$I\simeq 3{,}141593$$

### Q2

> [!INDICATION]
> Pour calculer $K_1$ directement, développer $(1-x)^4$ et intégrer les monômes.

> [!INDICATION]
> Soustraire $I$ de $J_1$ sous le signe intégral. Comparer le facteur provenant du dénominateur à ses valeurs aux deux extrémités de l’intervalle.

#### Solution

La formule du binôme donne

$$F(x)=x^4-4x^5+6x^6-4x^7+x^8$$

Par intégration, on obtient

$$K_1=\frac15-\frac46+\frac67-\frac48+\frac19$$

$$\boxed{K_1=\frac1{630}}$$

D’après Q1, le terme constant du numérateur contribue exactement $\pi$ à $J_1$. Par conséquent,

$$J_1-\pi=\int_0^1\frac{F(x)}{1+x^2}\,\mathrm{d}x$$

Sur $]0,1[$, le dénominateur $1+x^2$ est strictement compris entre un et deux, et $F$ est strictement positive. Ainsi $F(x)/(1+x^2)$ se situe strictement entre $F(x)/2$ et $F(x)$.

Les différences d’intégrandes sont continues et positives à l’intérieur de l’intervalle, donc leurs intégrales sont strictement positives. Il vient

$$\frac{K_1}{2}<J_1-\pi$$

$$J_1-\pi<K_1$$

La première relation donne la borne supérieure de $\pi$, la seconde sa borne inférieure.

$$\boxed{J_1-K_1<\pi}$$

$$\boxed{\pi<J_1-\frac{K_1}{2}}$$

Les bornes exactes sont $1979/630$ et $3959/1260$. Elles valent environ $3{,}141270$ et $3{,}142063$ respectivement.

> [!METHODE]
> Dans une intégrale pondérée avec un poids positif $w$, encadrer le facteur $g$ par des constantes. Multiplier ensuite par $w$ et intégrer. Ici, l’intégrale du poids donne l’ordre de grandeur de l’erreur.

### Q3

> [!INDICATION]
> Chercher une intégration par parties qui fasse monter l’exposant de $x$ et descendre celui de $1-x$.

> [!INDICATION]
> Suivre la somme des deux indices et répéter la relation jusqu’à une intégrale dont le second indice est nul.

#### Solution

**Rappel de cours.** Dans une intégration par parties, on choisit une primitive de l’un des facteurs et on dérive l’autre. Ici, on pose $u(x)=(1-x)^q$ et $v(x)=x^{p+1}/(p+1)$. Pour $q\ge 1$, on a

$$I_{p,q}=[u(x)v(x)]_0^1-\int_0^1 u'(x)v(x)\,\mathrm{d}x$$

En zéro, c’est $v$ qui s’annule, car $p+1$ est strictement positif. En un, c’est $u$ qui s’annule, car $q\ge 1$. Comme $u'(x)=-q(1-x)^{q-1}$, le signe moins devant l’intégrale disparaît. Ainsi,

$$\boxed{I_{p,q}=\frac{q}{p+1}I_{p+1,q-1}}$$

La somme des indices reste $p+q$. Au bout de $q$ étapes, on a accumulé les facteurs $q,q-1,\ldots,1$ au numérateur et $p+1,p+2,\ldots,p+q$ au dénominateur. L’intégrale finale est élémentaire.

$$I_{p+q,0}=\frac{1}{p+q+1}$$

Les $q$ facteurs du dénominateur forment le quotient $(p+q)!/p!$. En tenant compte du facteur $p+q+1$ apporté par l’intégrale finale, on obtient

$$\boxed{I_{p,q}=\frac{p!\,q!}{(p+q+1)!}}$$

Lorsque $q=0$, cette formule se réduit bien à l’intégrale directe de $x^p$, car $0!=1$. Pour retrouver la valeur de Q2, on applique la formule à $p=q=4$.

$$I_{4,4}=\frac{(4!)^2}{9!}$$

$$\boxed{I_{4,4}=\frac1{630}}$$

### Q4

> [!INDICATION]
> Appliquer la formule de Q3 en simplifiant le quotient de factorielles avant de passer aux décimales. Reprendre ensuite l’encadrement du facteur inverse utilisé en Q2.

#### Solution

Avec $p=q=8$, on a $K_2=(8!)^2/17!$. On peut simplifier le calcul en utilisant le coefficient binomial central.

$$K_2=\frac{1}{17\binom{16}{8}}$$

Comme $\binom{16}{8}=12870$, on obtient

$$\boxed{K_2=\frac1{218790}}$$

Son développement décimal commence par $0{,}00000457059$. L’entier le plus proche du nombre de millionièmes est donc $5$.

$$\boxed{K_2\simeq 0{,}000005}$$

Notons $E_2$ l’intégrale à encadrer.

$$E_2=\int_0^1\frac{x^8(1-x)^8}{1+x^2}\,\mathrm{d}x$$

Le poids $x^8(1-x)^8$ est strictement positif pour $x$ dans $]0,1[$. Le facteur $1/(1+x^2)$ y est strictement compris entre $1/2$ et $1$. En multipliant ces bornes par le poids, puis en intégrant, les différences d’intégrales restent strictement positives.

$$\boxed{\frac{K_2}{2}<E_2}$$

$$\boxed{E_2<K_2}$$

### Q5

> [!INDICATION]
> Lire $x^8(1-x)^8$ comme le carré de $F(x)$ et réutiliser sa valeur en $i$. Une fois le coefficient fixé, factoriser le numérateur pour faire réapparaître $P_1$.

> [!INDICATION]
> Exprimer $\pi$ en fonction de $J_2$ et de $E_2$. Tenir compte du signe du facteur qui multiplie $E_2$ avant d’y appliquer Q4.

> [!INDICATION]
> Pour la vérification numérique, comparer la précision des valeurs disponibles avec la distance de $\pi$ aux deux bornes.

#### Solution

On a $P_2=4+\lambda_2 F^2$. Comme $F(i)=-4$, l’annulation en $i$ impose $4+16\lambda_2=0$. L’unique valeur qui convient est $\boxed{\lambda_2=-1/4}$, par le critère de Q1.

Avec cette valeur, la différence de deux carrés donne

$$P_2(x)=(4+F(x))\left(1-\frac{F(x)}4\right)$$

Le quotient s’obtient donc par multiplication à partir de Q1.

$$Q_2(x)=Q_1(x)\left(1-\frac{F(x)}4\right)$$

En regroupant les termes de degré inférieur à huit puis les termes de degré supérieur ou égal à huit, on trouve

$$4Q_2(x)=16(1-x^2+x^4-x^6)+x^8 R(x)$$

$$R(x)=15+8x-43x^2+48x^3-27x^4+8x^5-x^6$$

En divisant par 4, les coefficients de $Q_2$ sont :

$$Q_2(x)=4-4x^2+4x^4-4x^6+\frac{15}{4}x^8+2x^9-\frac{43}{4}x^{10}+12x^{11}-\frac{27}{4}x^{12}+2x^{13}-\frac{1}{4}x^{14}$$

Notons $a_k$ le coefficient de $x^k$ dans $Q_2$. Le terme correspondant apporte $a_k/(k+1)$ à l’intégrale sur $[0,1]$. On somme les contributions pour les degrés de zéro à quatorze.

$$J_2=\sum_k\frac{a_k}{k+1}$$

$$\boxed{J_2=\frac{47171}{15015}}$$

La valeur décimale commence par $3{,}14159174159$. Au millionième,

$$\boxed{J_2\simeq 3{,}141592}$$

Le terme constant du numérateur contribue à nouveau $\pi$. Par conséquent,

$$\pi=J_2-\lambda_2 E_2$$

Le coefficient $-\lambda_2$ est strictement positif. En multipliant les deux inégalités de Q4 par ce coefficient et en ajoutant $J_2$, on obtient

$$\boxed{J_2-\lambda_2\frac{K_2}{2}<\pi}$$

$$\boxed{\pi<J_2-\lambda_2 K_2}$$

Avec les valeurs exactes de $J_2$ et de $K_2$, la borne inférieure vaut

$$J_2-\lambda_2\frac{K_2}{2}=\frac{38491543}{12252240}$$

Elle est inférieure à $3{,}1415926$. La borne supérieure vaut

$$J_2-\lambda_2 K_2=\frac{3849155}{1225224}$$

Elle est supérieure à $3{,}1415927$. Les deux décimaux encadrent $\pi$, ce qui permet de vérifier l’inégalité par comparaison avec les fractions exactes.

En substituant les arrondis au millionième, on obtient les bornes $3{,}141592625$ et $3{,}14159325$, qui encadrent $\pi$ : sur ces valeurs, la vérification réussit. Mais ce n’est pas une certification : l’arrondi de $J_2$ peut s’écarter d’un demi-millionième, soit davantage que la marge $\pi-\left(J_2+\frac{K_2}{8}\right)\simeq 3{,}4\times10^{-7}$ (valeurs exactes) de la borne inférieure.

Par exemple, $3{,}1415924$ s’arrondit aussi à $3{,}141592$. En l’ajoutant à la valeur exacte $K_2/8$, on obtient une borne inférieure supérieure à $3{,}1415929$, donc supérieure à $\pi$. **Les arrondis demandés sont insuffisants pour vérifier les inégalités exactes.**

### Q6

> [!INDICATION]
> Évaluer le cube de $F(i)$ et repérer le signe du coefficient qui rend le numérateur divisible.

> [!INDICATION]
> Exprimer l’écart à $\pi$ comme une intégrale signée. Calculer le poids total avec Q3 et encadrer le facteur dépendant du dénominateur.

#### Solution

Comme $P_3=4+\lambda_3 F^3$ et $F(i)=-4$, on doit résoudre $4-64\lambda_3=0$. Cela donne l’unique valeur $\boxed{\lambda_3=1/16}$. Le quotient par $x^2+1$ est à coefficients rationnels, puisque le dividende l’est et que le diviseur est unitaire. L’intégrale $J_3$ est donc rationnelle par intégration des monômes.

La formule de Q3 permet de calculer le poids total.

$$K_3=\frac{(12!)^2}{25!}$$

$$\boxed{K_3=\frac1{67603900}}$$

En séparant la contribution du terme constant, on obtient

$$\pi-J_3=-\frac1{16}\int_0^1\frac{x^{12}(1-x)^{12}}{1+x^2}\,\mathrm{d}x$$

L’intégrale est strictement positive. Le signe de l’écart suit immédiatement.

$$\boxed{\pi-J_3<0}$$

Comme en Q4, l’intégrale est strictement comprise entre $K_3/2$ et $K_3$. La valeur absolue de l’écart est le seizième de cette intégrale.

$$\frac{K_3}{32}<|\pi-J_3|$$

$$|\pi-J_3|<\frac{K_3}{16}$$

En substituant la valeur exacte de $K_3$, on trouve

$$\boxed{\frac1{2163324800}<|\pi-J_3|}$$

$$\boxed{|\pi-J_3|<\frac1{1081662400}}$$

En arrondissant les bornes vers l’extérieur, l’écart absolu est compris entre $4{,}62\times10^{-10}$ et $9{,}25\times10^{-10}$.

On peut préciser cette estimation avec la valeur exacte de $J_3$. La factorisation de $4+F^3/16$ donne le quotient

$$Q_3(x)=Q_1(x)\left(1-\frac{F(x)}4+\frac{F(x)^2}{16}\right)$$

D’après Q5, la contribution de $Q_1(1-F/4)$ à l’intégrale vaut $J_2$. Dans le terme restant, $F(x)^2=x^8(1-x)^8$. En multipliant par les monômes de $Q_1$, on reconnaît des intégrales de Q3.

$$J_3=J_2+\frac{4I_{8,8}-4I_{10,8}+5I_{12,8}-4I_{13,8}+I_{14,8}}{16}$$

$$J_3=\frac{431302721}{137287920}$$

La comparaison avec les décimales connues de $\pi$ donne $|\pi-J_3|\simeq 7{,}384\times10^{-10}$.

## Bilan

L’annulation en $i$ fixe le coefficient qui rend chaque numérateur divisible par $x^2+1$. Intégrer le quotient donne alors une valeur rationnelle. L’intégration par parties fait décroître le second indice de $I_{p,q}$ jusqu’à une intégrale de monôme, ce qui fournit des bornes exactes pour l’erreur.

En Q5, le signe de $\lambda_2$ place $J_2$ sous $\pi$, et les comparaisons se font à partir des fractions exactes. En Q6, $J_3$ est au-dessus de $\pi$ avec une erreur inférieure à $10^{-9}$.
