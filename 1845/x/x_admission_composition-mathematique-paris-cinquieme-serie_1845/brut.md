# École polytechnique — Composition de mathématiques (Paris, 5e série) 1845 · Corrigé brut

*Corrigé rédigé par IA, non officiel.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |
| Contribution (validation) (tour 1) | GPT-6.2 Astra | high · ultrafast | 04/12/2026 | — |
| Révision (tour 1) | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |

## Construction de la courbe polaire

L'équation est $\rho=(1-\sin\varphi)/(1+\cos\varphi)$. Sur $-\pi<\varphi<\pi$, posons $t=\tan(\varphi/2)$, qui parcourt toute la droite réelle. Les formules de l'angle moitié donnent
$$\boxed{\rho=\frac{(t-1)^2}{2},\qquad
x=\frac{(t-1)^2(1-t^2)}{2(1+t^2)},\qquad
y=\frac{t(t-1)^2}{1+t^2}.}$$
Chaque direction admissible porte un seul point, et le rayon reste positif sauf pour $t=1$. Quand l'angle augmente de $-\pi$ à $\pi/2$, le rayon décroît de l'infini à zéro. De $\pi/2$ à $\pi$, il augmente de zéro à l'infini. La direction $\varphi=\pi$ n'a pas de point à distance finie. Le passage par $t=-1$ donne $(0,-2)$, par $t=0$ le point $(1/2,0)$, et par $t=1$ l'origine.

Près de la pointe, $t=1+s$ donne $x=-s^3/2+O(s^4)$ et $y=s^2/2+O(s^3)$. Les deux arcs parviennent donc à l'origine par $y>0$, avec la même demi-tangente verticale ascendante. Ils sont de part et d'autre de la droite $x=0$. Aux deux extrémités, $x\sim-t^2/2$ et $y\sim t$. **Les deux branches infinies s'ouvrent vers la gauche, l'une au-dessous et l'autre au-dessus de l'axe.** Elles ont une direction asymptotique horizontale, mais aucune asymptote horizontale, car $|y|$ augmente indéfiniment. Le sens de parcours dans la figure est celui de $t$ croissant.

![Courbe polaire à deux branches infinies et pointe à tangente verticale au pôle.](figures/courbe-polaire.svg)

## Addition, soustraction et généralisation des formules trigonométriques

Dans un repère orthonormé direct, la rotation d'angle $a$ envoie le premier vecteur de base sur $(\cos a,\sin a)$ et le second sur $(-\sin a,\cos a)$. Appliquée au vecteur $(\cos b,\sin b)$, elle donne le vecteur de l'angle $a+b$. En remplaçant $b$ par $-b$ et en utilisant la parité, il vient pour tout couple d'angles orientés
$$\boxed{\sin(a\pm b)=\sin a\cos b\ \pm\ \cos a\sin b,}$$
$$\boxed{\cos(a\pm b)=\cos a\cos b\ \mp\ \sin a\sin b.}$$
Aucune division n'intervient. Les formules s'appliquent même lorsqu'un sinus ou un cosinus est nul et restent invariantes si l'on ajoute un tour complet à un angle. Pour trois angles, on les applique à $(a+b)+c$. Plus généralement, la partie réelle et la partie imaginaire de
$$\prod_{j=1}^k(\cos a_j+i\sin a_j)$$
sont respectivement $\cos(\sum_j a_j)$ et $\sin(\sum_j a_j)$, par récurrence à partir des formules à deux angles. Si tous les angles valent $a$, on obtient la formule de Moivre $(\cos a+i\sin a)^k=\cos(ka)+i\sin(ka)$, valable pour $k$ entier, les exposants négatifs correspondant à l'angle opposé. En particulier $\sin(2a)=2\sin a\cos a$, $\cos(2a)=\cos^2a-\sin^2a=1-2\sin^2a$. On tire aussi, lorsque $\cos a\cos b\cos(a\pm b)\ne0$, la formule $\tan(a\pm b)=(\tan a\pm\tan b)/(1\mp\tan a\tan b)$.
