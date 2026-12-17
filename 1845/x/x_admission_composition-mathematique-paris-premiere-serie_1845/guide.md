# École polytechnique — Composition de mathématiques (Paris, 1re série) 1845 · Corrigé guidé

*Corrigé rédigé par IA, non officiel.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |
| Contribution (validation) (tour 1) | GPT-6.2 Astra | high · ultrafast | 04/12/2026 | — |

## Présentation du sujet

Un sommet et une asymptote fixes imposent simultanément une direction d'axe et une excentricité dès que le centre est choisi. La seconde demande de la série est très brève. On expose la division des entiers, des fractions et des polynômes en distinguant le quotient exact du quotient accompagné d'un reste.

## Lieu des foyers des hyperboles

> [!INDICATION]
> Où doit se trouver le centre d'une hyperbole dont on connaît une asymptote ? Sa distance au sommet fixé détermine alors le demi-axe transverse.

> [!INDICATION]
> Comparer l'angle entre l'axe transverse et l'asymptote à celui du triangle formé par les deux demi-axes et la distance focale.

#### Solution

Prenons l'asymptote donnée pour axe horizontal et son pied sous le sommet donné pour origine. Écrivons $A=(0,d)$ avec $d>0$, et $C=(s,0)$ pour le centre variable. L'axe transverse est $CA$ et le demi-axe transverse vaut $a=CA=\sqrt{s^2+d^2}$. Pour l'angle aigu $\alpha$ entre $CA$ et l'asymptote, on a $\cos\alpha=|s|/a$. Dans les axes propres d'une hyperbole, $\tan\alpha=b/a$ et la distance focale $c=\sqrt{a^2+b^2}=a/\cos\alpha$. La valeur $s=0$ rendrait l'asymptote perpendiculaire à l'axe et est exclue.

Les deux foyers ont donc la forme $C+\lambda(A-C)$, où $\lambda=\pm c/a$ et $\lambda^2=1+d^2/s^2$. Si $F=(x,y)$, on a $y=d\lambda$, $x=s(1-\lambda)$. En éliminant $s$,
$$x^2=d^2\frac{y-d}{y+d},\qquad
\boxed{y=d\,\frac{x^2+d^2}{d^2-x^2},\quad x\notin\{-d,0,d\}.}$$
En effet, $x=0$ donnerait $y=d$, c'est le sommet et non un foyer de l'une des hyperboles non dégénérées. Les valeurs $x=\pm d$ ne donnent aucun point fini. Réciproquement, pour chaque point ainsi décrit, $\lambda=y/d$ vérifie $|\lambda|>1$ et $s=x/(1-\lambda)$ est fini et non nul. Il définit une hyperbole de centre $(s,0)$, de sommet $A$, d'asymptote l'axe horizontal et dont ce point est un foyer. Si le sommet donné appartient à l'asymptote, une hyperbole non dégénérée est impossible. Le lieu, lorsque $d>0$, est symétrique par rapport à la perpendiculaire au sommet. Ses asymptotes sont $x=\pm d$ et $y=-d$.

> [!PIEGE]
> L'élimination livre le sommet fixe comme point limite en $x=0$. L'excentricité d'une hyperbole non dégénérée est strictement supérieure à un, ce qui exclut cette valeur.

## Théorie de la division

> [!INDICATION]
> Séparer la division euclidienne, qui donne aussi un reste, et l'opération inverse de la multiplication, qui donne un quotient exact dans un corps.

#### Solution

Pour $N\geq0$ entier et $D>0$ entier, il existe un unique quotient entier $q$ et un unique reste $r$ tels que $N=Dq+r$ et $0\leq r<D$. Prendre le plus grand entier $q$ dont le multiple $Dq$ ne dépasse pas $N$ donne l'existence. Deux écritures donneraient $D(q-q')=r'-r$, dont le membre de droite a valeur absolue strictement inférieure à $D$, d'où l'unicité. Pour tout dividende entier signé et tout diviseur $D>0$, $q=\lfloor N/D\rfloor$ donne la même convention de reste. La divisibilité équivaut à $r=0$.

Dans la division décimale posée, si le reste courant vaut $r$ et si l'on abaisse le chiffre $d$ du dividende, le nouveau dividende partiel est $10r+d$. Son quotient par $D$ est un chiffre entre $0$ et $9$ puisque $10r+d<10D$. Cette opération, répétée, maintient l'identité précédente. En poursuivant après la virgule, on abaisse des zéros. Un reste nul termine le développement. Faute de reste nul, la répétition de l'un des $D-1$ restes possibles entraîne un développement périodique.

Dans les rationnels ou les réels, la division par $D\ne0$ cherche le nombre $Q$ tel que $DQ=N$. Il est unique et vaut $ND^{-1}$. Pour des fractions, $(a/b)/(c/d)=ad/(bc)$ sous les conditions $b,c,d\ne0$. La division par zéro ne définit pas un quotient unique.

L'analogue algébrique consiste à écrire, pour deux polynômes sur un corps et $D\ne0$, $P=DQ+R$ avec $R=0$ ou $\deg R<\deg D$. On annule successivement le terme de plus haut degré du dividende restant par le monôme quotient des termes dominants. Le degré baisse strictement, assurant l'arrêt. Deux résultats distincts donneraient un multiple non nul de $D$ de degré inférieur au degré de $D$, ce qui est impossible.

> [!METHODE]
> Pour vérifier une division, contrôler l'identité du dividende, puis la condition sur le reste. L'identité seule ne détermine pas un quotient euclidien unique.

## Bilan

Dans le lieu focal, le paramètre naturel est le centre sur l'asymptote et la réciproque restitue l'hyperbole. Dans chacune des divisions, une condition d'unicité élimine l'ambiguïté qui subsiste si l'on écrit seulement une égalité.
