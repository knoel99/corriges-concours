# B/L · Mathématiques · 26 juin 2023 · Planche 2 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · vitesse non renseignée | 02/12/2026 | — |

## Exercice 1 · Un produit de Viète

Posons $\theta_n=\pi/2^{n+1}$ et $a_n=2\cos\theta_n$ pour $n\ge0$. Pour $n\ge1$, le nombre $a_n$ est strictement positif et $b_n=2/a_n$.

### Question 1.1

Comme $\theta_n=2\theta_{n+1}$, on a $a_{n+1}^2=4\cos^2\theta_{n+1}=2+2\cos(2\theta_{n+1})=2+a_n$. Or $0<\theta_{n+1}\le\pi/4$, donc $a_{n+1}>0$. Il vient $a_{n+1}=\sqrt{2+a_n}$.

### Question 1.2

On a $a_0=2\cos(\pi/2)=0$, puis
$$
a_1=\sqrt2,\quad a_2=\sqrt{2+\sqrt2},\quad
a_3=\sqrt{2+\sqrt{2+\sqrt2}},\quad
a_4=\sqrt{2+\sqrt{2+\sqrt{2+\sqrt2}}}.
$$

### Question 1.3

Au rang $1$, $a_1\sin\theta_1=2\cos(\pi/4)\sin(\pi/4)=1$. De plus, $a_{n+1}\sin\theta_{n+1}=\sin(2\theta_{n+1})=\sin\theta_n$. Ainsi
$$
\sin\theta_{n+1}\prod_{k=1}^{n+1}a_k
=\sin\theta_n\prod_{k=1}^n a_k,
$$
ce qui propage l’égalité à $1$ par récurrence.

### Question 1.4

Si $t_n=\pi/2^n$, alors $2^n\sin(2^{-n}\pi)=\pi\,\sin(t_n)/t_n$. Comme $t_n\to0$, le quotient tend vers $\sin'(0)=1$. La limite est $\pi$.

### Question 1.5

Par la question 3, $1/\prod_{k=1}^n a_k=\sin(\pi/2^{n+1})$. Par conséquent
$$
2\prod_{k=1}^n b_k=2^{n+1}\sin(\pi/2^{n+1})\longrightarrow\pi.
$$

## Exercice 2 · Un jeu à trois signes

Les vecteurs colonnes $v=(p,f,c)^{\mathsf T}$ et $v'=(p',f',c')^{\mathsf T}$ donnent les probabilités des signes pierre, feuille et ciseaux pour Alice et pour Bob. Chacun a des coordonnées positives ou nulles de somme un. Leurs choix sont indépendants.

### Question 2.1

La multiplication donne $Mv=(f-2c,-p+3c,2p-3f)^{\mathsf T}$. Il suit
$$
\langle v',Mv\rangle=p'(f-2c)+f'(-p+3c)+c'(2p-3f).
$$

### Question 2.2

L’indépendance donne pour chaque couple de signes le produit des deux probabilités. Les égalités rapportent zéro. Contre une pierre de Bob, Alice reçoit $+1$ avec feuille et $-2$ avec ciseaux. Contre une feuille, elle reçoit $-1$ avec pierre et $+3$ avec ciseaux. Contre des ciseaux, elle reçoit $+2$ avec pierre et $-3$ avec feuille. La somme espérée est donc $p'(f-2c)+f'(-p+3c)+c'(2p-3f)=\langle v',Mv\rangle$.

### Question 2.3

Pour un vecteur réel $(s,t,r)$, les deux premières lignes de $M(s,t,r)^{\mathsf T}=0$ donnent $t=2r$ et $s=3r$. La troisième donne alors $2s-3t=0$. Le noyau a pour base le vecteur $(3,2,1)$.

### Question 2.4

Le score moyen s’annule pour tout $v'$ si et seulement si $Mv=0$. La nécessité se voit en choisissant pour Bob chacun des trois vecteurs canoniques, et la réciproque est immédiate. Il faut donc $v=t(3,2,1)$. La contrainte $6t=1$ donne l’unique stratégie $(1/2,1/3,1/6)$, qui a bien des coordonnées admissibles.

![Le point du triangle représente la stratégie d’Alice qui annule son gain moyen contre tout choix de Bob.](figures/triangle-des-strategies.svg)

### Question 2.5

Notons $(r,s,t)=Mv$. La matrice est antisymétrique, et $M(3,2,1)^{\mathsf T}=0$, donc $3r+2s+t=0$. Pour une autre stratégie d’Alice, $Mv\ne0$ par la question 4. Ses coordonnées comprennent alors un nombre strictement positif et un nombre strictement négatif. En choisissant le signe correspondant à chacune de ces coordonnées avec probabilité un, Bob réalise respectivement un gain moyen d’Alice strictement positif et un gain moyen strictement négatif.
