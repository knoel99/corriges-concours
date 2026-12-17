# BEL BL — Mathématiques (oral, tronc commun) — 15 juin, planche 1 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6123a723a0965f42557acae30c54c12c596e4b95#diff-6683ef174a8300637cc459157de50718a926fc7ec68d8b397111ed51197e76b7) |

## Présentation du sujet

Planche 1 de l'épreuve orale de mathématiques (tronc commun) du concours BEL BL, session 2024, passée le 15 juin 2024. Après 90 minutes de préparation, le candidat présente les **deux exercices indépendants** dans l'ordre de son choix. L'interrogation dure environ 30 minutes, échange avec le jury compris. Pour l'exposé initial sans intervention du jury, 10 à 15 minutes sont recommandées. Un exposé plus court est admis sans pénalité et le jury interrompt l'exposé au bout de 15 minutes.

- **Exercice 1 — Probabilités** : $X$ et $Y$ deux variables aléatoires indépendantes à valeurs dans $\mathbb{N}$ ; on y établit l'inégalité
$$P(X=Y) \le \sqrt{\Bigl(\sum_{i=0}^{+\infty} p_X(i)^2\Bigr)\Bigl(\sum_{j=0}^{+\infty} p_Y(j)^2\Bigr)}$$
par système complet d'événements, continuité croissante de la probabilité et inégalité de Cauchy-Schwarz.
- **Exercice 2 — Récurrences linéaires d'ordre 2** : pour $N \ge 2$ et $a,b \in \mathbb{R}$, étude de l'ensemble $E$ des vecteurs $u = (u_0,\dots,u_N) \in \mathbb{R}^{N+1}$ vérifiant la récurrence ; on montre que $E$ est un espace vectoriel de dimension 2, on en donne une base explicite selon les racines du polynôme $p(x) = x^2 - ax - b$, puis on résout deux exemples numériques.

Notions mobilisées : probabilités discrètes (système complet d'événements, indépendance, limite monotone), inégalité de Cauchy-Schwarz dans $\mathbb{R}^{n+1}$ ; sous-espace vectoriel, application linéaire, isomorphisme et dimension, polynôme caractéristique d'une suite récurrente linéaire d'ordre 2.

## Exercice 1 — Indépendance et inégalité de Cauchy-Schwarz

Soient $X$ et $Y$ deux variables aléatoires indépendantes à valeurs dans $\mathbb{N} = \{0,1,2,\dots\}$. Pour tout entier $n \ge 0$, on note $p_X(n) = P(X=n)$ et $p_Y(n) = P(Y=n)$.

### Q1
#### Solution

La famille d'événements $(\{X=n\})_{n\in\mathbb{N}}$ forme un **système complet d'événements** : ces événements sont deux à deux disjoints et leur réunion est $\Omega$, puisque $X$ prend toutes ses valeurs dans $\mathbb{N}$. La sigma-additivité de $P$ donne donc
$$\sum_{n=0}^{+\infty} P(X=n) = P(\Omega)$$
et comme $P(\Omega) = 1$,
$$\boxed{\sum_{n=0}^{+\infty} p_X(n) = 1}$$
(la série est à termes positifs et ses sommes partielles sont majorées par 1, donc elle converge).

### Q2
#### Solution

Posons $A_n = \{X = Y \text{ et } X \le n\}$ pour $n \ge 1$. La suite $(A_n)_{n\ge1}$ est **croissante** ($A_n \subset A_{n+1}$) et
$$\bigcup_{n=1}^{+\infty} A_n = \{X = Y\}$$
car chaque issue telle que $X=Y$ donne une valeur entière finie commune aux deux variables.
Pour justifier la **continuité croissante** de la probabilité, posons $B_1=A_1$ et $B_k=A_k\setminus A_{k-1}$ pour $k\ge 2$. Ces événements sont deux à deux disjoints et leur réunion jusqu'au rang $n$ est $A_n$.

Ainsi $P(A_n)$ est la somme partielle de rang $n$ de la série des $P(B_k)$, dont la somme vaut $P(X=Y)$ par sigma-additivité. On obtient donc
$$P(X=Y) = \lim_{n\to+\infty} P(A_n).$$

La suite $(a_n)$ est croissante et majorée, donc **convergente** ; notons $L = \lim_{n\to+\infty} a_n$. Comme $P(A_n) \le a_n$ pour tout $n$, on obtient en passant à la limite (les deux suites convergent) :
$$\boxed{P(X=Y) \le L}$$

### Q3
#### Solution

Les événements $\{X=i\}\cap\{Y=i\}$ sont deux à deux disjoints, et l'indépendance de $X$ et $Y$ donne $P(X=i,\, Y=i) = p_X(i)\,p_Y(i)$. Donc
$$P(X=Y,\ X\le n) = \sum_{i=0}^{n} p_X(i)\,p_Y(i).$$
Les réels $p_X(i)$ et $p_Y(i)$ étant positifs, l'**inégalité de Cauchy-Schwarz** dans $\mathbb{R}^{n+1}$, appliquée aux vecteurs $(p_X(i))_{0\le i\le n}$ et $(p_Y(j))_{0\le j\le n}$, donne
$$\sum_{i=0}^{n} p_X(i)\,p_Y(i) \le \Bigl(\sum_{i=0}^{n} p_X(i)^2\Bigr)^{1/2}\Bigl(\sum_{j=0}^{n} p_Y(j)^2\Bigr)^{1/2}$$
et finalement
$$\boxed{P(X=Y,\ X\le n) \le \sqrt{\Bigl(\sum_{i=0}^{n} p_X(i)^2\Bigr)\Bigl(\sum_{j=0}^{n} p_Y(j)^2\Bigr)}}$$

### Q4
#### Solution

Posons
$$a_n = \sqrt{\Bigl(\sum_{i=0}^{n} p_X(i)^2\Bigr)\Bigl(\sum_{j=0}^{n} p_Y(j)^2\Bigr)}.$$
La suite $(a_n)$ est **croissante** (sommes partielles à termes positifs, racine carrée croissante) et **majorée** : comme $0 \le p_X(i) \le 1$, on a $p_X(i)^2 \le p_X(i)$, d'où
$$\sum_{i=0}^{n} p_X(i)^2 \le \sum_{i=0}^{n} p_X(i)$$
et, d'après Q1,
$$\sum_{i=0}^{n} p_X(i) \le 1$$
de même $\sum_{j=0}^{n} p_Y(j)^2 \le 1$ ; ainsi $a_n \le 1$ pour tout $n$. D'après Q3, l'hypothèse $P(X=Y,\ X\le n) \le a_n$ est satisfaite, donc Q2 s'applique : la suite $(a_n)$ converge et
$$P(X=Y) \le \lim_{n\to+\infty} a_n.$$
Les séries $\sum_{i\ge0} p_X(i)^2$ et $\sum_{j\ge0} p_Y(j)^2$ convergent (termes positifs, sommes partielles majorées par 1), donc par continuité du produit et de la racine carrée
$$\lim_{n\to+\infty} a_n = \sqrt{\Bigl(\sum_{i=0}^{+\infty} p_X(i)^2\Bigr)\Bigl(\sum_{j=0}^{+\infty} p_Y(j)^2\Bigr)}$$
et finalement
$$\boxed{P(X=Y) \le \sqrt{\Bigl(\sum_{i=0}^{+\infty} p_X(i)^2\Bigr)\Bigl(\sum_{j=0}^{+\infty} p_Y(j)^2\Bigr)}}$$

## Exercice 2 — L'espace des suites vérifiant une récurrence linéaire d'ordre 2

Soient $N \ge 2$ un entier et $a,b$ deux réels. On note $E$ l'ensemble des vecteurs $u = (u_0,\dots,u_N) \in \mathbb{R}^{N+1}$ vérifiant, pour tout $n \in \{0,1,\dots,N-2\}$,
$$u_{n+2} = a\,u_{n+1} + b\,u_n.$$

### Q1
#### Solution

$E$ est un sous-espace vectoriel de $\mathbb{R}^{N+1}$ :

- le vecteur nul vérifie $0 = a\cdot 0 + b\cdot 0$, donc $0 \in E$ ;
- si $u,v \in E$ et $\lambda \in \mathbb{R}$, alors $w = u + \lambda v$ vérifie, pour tout $n \in \{0,\dots,N-2\}$,
$$w_{n+2} = u_{n+2} + \lambda v_{n+2}$$
et comme $u_{n+2} = a u_{n+1} + b u_n$ et $v_{n+2} = a v_{n+1} + b v_n$,
$$w_{n+2} = a u_{n+1} + b u_n + \lambda\bigl(a v_{n+1} + b v_n\bigr)$$
$$a u_{n+1} + b u_n + \lambda\bigl(a v_{n+1} + b v_n\bigr) = a w_{n+1} + b w_n$$
donc $w \in E$.

### Q2
#### Solution

L'application $\phi : E \to \mathbb{R}^2$, $u \mapsto (u_0,u_1)$, est linéaire car prendre les deux premières coordonnées conserve les combinaisons linéaires.

**Injectivité** : si $\phi(u) = (0,0)$, alors $u_0 = u_1 = 0$ et la récurrence donne $u_2 = a u_1 + b u_0 = 0$, puis une récurrence immédiate donne $u_n = 0$ pour tout $n$ ; ainsi $\ker\phi = \{0\}$.

**Surjectivité** : étant donné $(\alpha,\beta) \in \mathbb{R}^2$, on pose $u_0 = \alpha$, $u_1 = \beta$, puis $u_{n+2} = a u_{n+1} + b u_n$ pour $n = 0,\dots,N-2$ : on construit ainsi un élément $u \in E$ tel que $\phi(u) = (\alpha,\beta)$.

Ainsi $\phi$ est un **isomorphisme**, et
$$\boxed{\dim E = 2}$$

### Q3
#### Solution

Soit $r \in \mathbb{R}$ et $v_r = (1, r, \dots, r^N)$. Par définition de $v_r$, on prend $r^0=1$ même si $r=0$.
Le vecteur $v_r$ appartient à $E$ si et seulement si, pour tout $n \in \{0,\dots,N-2\}$,
$$r^{n+2} = a r^{n+1} + b r^n$$
c'est-à-dire si et seulement si, pour tout $n$,
$$r^n\bigl(r^2 - ar - b\bigr) = 0.$$
Pour $n = 0$, on obtient la condition nécessaire $r^2 - ar - b = 0$, qui est aussi suffisante (il suffit de multiplier par $r^n$). Donc
$$\boxed{v_r \in E \iff p(r) = 0}$$
où $p$ est le polynôme $p(x) = x^2 - ax - b$ : les réels $r$ cherchés sont les **racines réelles** de $p$.

### Q4a
#### Solution

Supposons que $p$ admette deux racines réelles distinctes $r_1 \ne r_2$. D'après Q3, $v_{r_1}$ et $v_{r_2}$ sont dans $E$. Ils sont libres : si $\alpha v_{r_1} + \beta v_{r_2} = 0$, les coordonnées d'indice $0$ et $1$ donnent
$$\alpha + \beta = 0$$
$$\alpha r_1 + \beta r_2 = 0$$
et comme $r_1 \ne r_2$, ce système a pour seule solution $\alpha = \beta = 0$. Puisque $\dim E = 2$ (Q2) :
$$\boxed{(v_{r_1},\, v_{r_2}) \text{ est une base de } E}$$

Tout élément $u \in E$ s'écrit donc $u = \alpha v_{r_1} + \beta v_{r_2}$, c'est-à-dire, pour tout $n \in \{0,\dots,N\}$,
$$\boxed{u_n = \alpha\, r_1^{\,n} + \beta\, r_2^{\,n}}$$
avec $\alpha = \dfrac{u_1 - r_2 u_0}{r_1 - r_2}$ et $\beta = \dfrac{r_1 u_0 - u_1}{r_1 - r_2}$ (résolution du système $u_0 = \alpha + \beta$, $u_1 = \alpha r_1 + \beta r_2$).

### Q4b
#### Solution

Si $p$ admet une racine réelle double $r$, alors $p(r) = 0$ et $p'(r) = 2r - a = 0$, donc $a = 2r$ et $b = -r^2$ ; la récurrence s'écrit $u_{n+2} = 2r\,u_{n+1} - r^2 u_n$.

D'après Q3, $v_r = (r^n)_{0\le n\le N} \in E$. Posons $w = (n r^n)_{0\le n\le N}$, c'est-à-dire $w = (0, r, 2r^2, \dots, N r^N)$. Pour tout $n \in \{0,\dots,N-2\}$,
$$w_{n+2} = (n+2) r^{n+2}$$
et
$$2r\,w_{n+1} - r^2 w_n = 2(n+1) r^{n+2} - n r^{n+2}$$
$$2(n+1) r^{n+2} - n r^{n+2} = (n+2) r^{n+2}$$
donc $w \in E$.

- Si $r \ne 0$ : $v_r$ et $w$ sont libres (si $\alpha v_r + \beta w = 0$, la coordonnée d'indice $0$ donne $\alpha = 0$, celle d'indice $1$ donne $\beta r = 0$, donc $\beta = 0$). Comme $\dim E = 2$, $(v_r, w)$ est une base de $E$, et tout élément de $E$ s'écrit, pour tout $n \in \{0,\dots,N\}$,
$$\boxed{u_n = (\alpha + \beta n)\, r^n}$$
- Si $r = 0$ (c'est-à-dire $a = b = 0$), la récurrence devient $u_{n+2} = 0$. Les deux premières coordonnées sont arbitraires et $u_n = 0$ pour $2 \le n \le N$.
$$E = \{(s,t,0,\dots,0) \mid (s,t)\in\mathbb{R}^2\}.$$
Dans ce cas $w = 0$. Une base de $E$ est $(e_0, e_1)$ avec $e_0 = (1,0,\dots,0)$ et $e_1 = (0,1,0,\dots,0)$.

### Q5a
#### Solution

Ici $a = -2$ et $b = 3$, donc $p(x) = x^2 + 2x - 3 = (x-1)(x+3)$ : deux racines réelles distinctes $r_1 = 1$ et $r_2 = -3$. D'après Q4a, pour tout $n \in \{0,\dots,N\}$,
$$u_n = \alpha + \beta (-3)^n.$$
Les conditions $u_0 = 0$ et $u_1 = 1$ donnent
$$\alpha + \beta = 0$$
$$\alpha - 3\beta = 1$$
d'où $\beta = -1/4$ et $\alpha = 1/4$. Finalement, pour tout $n \in \{0,\dots,N\}$ :
$$\boxed{u_n = \frac{1 - (-3)^n}{4}}$$
(Cohérence : la formule donne $u_2 = -2$ et la récurrence donne $-2u_1 + 3u_0 = -2$.)

### Q5b
#### Solution

Ici $a = 4$ et $b = -4$, donc $p(x) = x^2 - 4x + 4 = (x-2)^2$ : racine double $r = 2 \ne 0$. D'après Q4b, pour tout $n \in \{0,\dots,N\}$,
$$u_n = (\alpha + \beta n)\, 2^n.$$
Les conditions $u_0 = 0$ et $u_1 = 1$ donnent $\alpha = 0$ et $2(\alpha + \beta) = 1$, donc $\beta = 1/2$. Finalement, pour tout $n \in \{0,\dots,N\}$ :
$$\boxed{u_n = n\,2^{n-1}}$$
(car $u_n = \frac{n}{2}\,2^n$). Cohérence : la formule donne $u_2 = 4$ et la récurrence donne $4u_1 - 4u_0 = 4$.

## Bilan

- **Exercice 1** : $\sum_n p_X(n) = 1$ car $(\{X=n\})_n$ est un système complet d'événements (Q1). L'inégalité repose sur la continuité croissante de $P$ pour la suite croissante $A_n = \{X=Y,\ X\le n\}$ de réunion $\{X=Y\}$ (Q2), sur l'indépendance $P(X=i,Y=i) = p_X(i)p_Y(i)$ et Cauchy-Schwarz dans $\mathbb{R}^{n+1}$ (Q3), puis sur le fait que $a_n = \sqrt{\bigl(\sum_{i\le n}p_X(i)^2\bigr)\bigl(\sum_{j\le n}p_Y(j)^2\bigr)}$ est croissante et majorée par 1 car $p^2 \le p$ pour $0\le p\le 1$ (Q4).
- **Exercice 2** : $E$ est un espace vectoriel de dimension 2, isomorphe à $\mathbb{R}^2$ par $u \mapsto (u_0,u_1)$ — l'unicité de la suite récurrente connaissant $(u_0,u_1)$ est le point clé (Q1, Q2). Les vecteurs $(r^n)$ sont dans $E$ exactement lorsque $r$ est racine du polynôme caractéristique $p(x) = x^2-ax-b$ (Q3). Deux racines réelles distinctes $r_1 \ne r_2$ donnent la base $(v_{r_1}, v_{r_2})$ et $u_n = \alpha r_1^n + \beta r_2^n$ (Q4a) ; une racine double $r \ne 0$ donne la base $(v_r, (nr^n))$ et $u_n = (\alpha+\beta n)r^n$ (Q4b, avec le cas dégénéré $r=0$ traité à part).
- **Applications numériques** : Q5a (racines $1$ et $-3$) : $u_n = \frac{1-(-3)^n}{4}$ ; Q5b (racine double $2$) : $u_n = n\,2^{n-1}$.
- **Méthodes à retenir** : continuité monotone d'une probabilité sur une suite croissante d'événements ; Cauchy-Schwarz pour majorer une somme de produits de probabilités ; pour une récurrence linéaire d'ordre 2, passer par le polynôme caractéristique $x^2-ax-b$, discuter selon ses racines, et utiliser l'isomorphisme $(u_0,u_1) \mapsto u$ pour conclure à la dimension 2.
