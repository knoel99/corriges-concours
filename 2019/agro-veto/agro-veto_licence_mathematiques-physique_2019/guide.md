# Agro-Véto Licence — Mathématiques-Physique 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

## Aborder le sujet

Les parties sont indépendantes. Pour les probabilités combinées, commencez par situer les deux seuils. En mécanique, précisez le système avant de calculer les travaux.

## Mathématiques — Endomorphisme du plan

### 1.1a — Matrice de l’endomorphisme

> [!INDICATION]
> Placer en colonnes les images des vecteurs de base.

#### Solution

$A_m=\begin{pmatrix}m&1\\1&m\end{pmatrix}$.

### 1.1b — Inversibilité

> [!INDICATION]
> Utiliser le déterminant.

#### Solution

$\det A_m=m^2-1$. L’endomorphisme est bijectif si et seulement si $m\notin\{-1,1\}$.

### 1.2 — Noyau et image

> [!INDICATION]
> Pour chacune des deux valeurs singulières, identifier le vecteur commun aux colonnes.

#### Solution

Pour $m=1$, $f(x,y)=(x+y,x+y)$, donc $\ker f=\operatorname{Vect}(1,-1)$ et $\mathrm{Im}\,f=\operatorname{Vect}(1,1)$. Pour $m=-1$, $f(x,y)=(-x+y,x-y)$, donc $\ker f=\operatorname{Vect}(1,1)$ et $\mathrm{Im}\,f=\operatorname{Vect}(1,-1)$.

### 1.3 — Éléments propres

> [!INDICATION]
> Tester les vecteurs somme et différence de la base.

#### Solution

$A_{-1}(1,1)=0$ et $A_{-1}(1,-1)=-2(1,-1)$. Les valeurs propres sont 0 et $-2$, de droites propres engendrées respectivement par $(1,1)$ et $(1,-1)$.

### 1.4 — Diagonalisation

> [!INDICATION]
> Vérifier que les deux vecteurs propres sont indépendants.

#### Solution

Les deux vecteurs de 1.3 forment une base du plan. Dans cette base la matrice vaut $\operatorname{diag}(0,-2)$, ce qui prouve la diagonalisabilité.

## Maximum et minimum

### 2.1 — Répartition du maximum

> [!INDICATION]
> Traduire l’inégalité sur le maximum par $n$ inégalités simultanées.

#### Solution

$Y\le y$ si et seulement si chaque $X_i\le y$. Par indépendance, **$F_Y(y)=F(y)^n$**.

### 2.2 — Survie du minimum

> [!INDICATION]
> Chercher la probabilité qu’aucune observation ne soit sous le seuil.

#### Solution

$\mathbb P(Z>x)=\mathbb P(\forall i,\ X_i>x)=(1-F(x))^n$.

### 2.3 — Répartition du minimum

> [!INDICATION]
> Prendre le complément de l’événement précédent.

#### Solution

$F_Z(z)=1-(1-F(z))^n$.

### 2.4 — Encadrement de toutes les observations

> [!INDICATION]
> L’intervalle $]z,y]$ est-il vide ?

#### Solution

Pour $z<y$, $\{Y\le y,Z>z\}$ signifie que tout $X_i$ est dans $]z,y]$. Sa probabilité est $(F(y)-F(z))^n$. Pour $z\ge y$, elle vaut zéro.

### 2.5 — Répartition conjointe

> [!INDICATION]
> Partager l’événement $Y\le y$ selon la valeur du minimum.

#### Solution

On soustrait la probabilité de 2.4 à $F(y)^n$. Ainsi $\mathbb P(Y\le y,Z\le z)=F(y)^n-(F(y)-F(z))^n$ pour $z<y$, et $F(y)^n$ pour $z\ge y$.

### 2.6 — Loi exponentielle

> [!INDICATION]
> Respecter le support de la densité.

#### Solution

En intégrant la densité, $F(x)=0$ si $x<0$ et $F(x)=1-e^{-\lambda x}$ si $x\ge0$.

### 2.7 — Densité du maximum

> [!INDICATION]
> Dériver $F_Y$ dans l’intérieur du support.

#### Solution

On obtient $f_Y(y)=n\lambda e^{-\lambda y}(1-e^{-\lambda y})^{n-1}$ pour $y>0$, et zéro pour $y<0$. La valeur en 0 ne modifie pas la loi.

### 2.8 — Densité du minimum

> [!INDICATION]
> Reconnaître la fonction de survie exponentielle.

#### Solution

Pour $z\ge0$, $\mathbb P(Z>z)=e^{-n\lambda z}$. Ainsi $f_Z(z)=n\lambda e^{-n\lambda z}\mathbf1_{z\ge0}$. Le minimum suit une loi exponentielle de taux $n\lambda$.

## Intégrales à bornes variables

### 3.1 — Développement du sinus

> [!INDICATION]
> Écrire le reste au voisinage de l’origine.

#### Solution

$\sin t=t-t^3/6+o(t^3)$ quand $t\to0$.

### 3.2 — Continuité à zéro

> [!INDICATION]
> Mettre au même dénominateur dans la définition de $f$.

#### Solution

$f(t)=(\sin t-t)/t^2=-t/6+o(t)$ tend vers $0=f(0)$.

### 3.3 — Encadrer la différence

> [!INDICATION]
> Intégrer d’abord une borne sur $1-\cos t$.

#### Solution

Pour $u\ge0$, $1-\cos u=\int_0^u\sin v\,\mathrm dv\le u$, et $1-\cos u\ge0$. Donc $0\le t-\sin t=\int_0^t(1-\cos u)\,\mathrm du\le t^2/2$.

### 3.4 — Majorer l’intégrale

> [!INDICATION]
> Utiliser la longueur de l’intervalle d’intégration.

#### Solution

Pour $t>0$, $|f(t)|\le1/2$ d’après 3.3. Alors $|g(x)|\le\int_{ax}^{bx}|f(t)|\,\mathrm dt\le(b-a)x/2$.

### 3.5 — Limite de $g$

> [!INDICATION]
> Faire tendre la borne supérieure vers zéro.

#### Solution

L’inégalité de 3.4 entraîne $\lim_{x\to0^+}g(x)=0$.

### 3.6 — Parité

> [!INDICATION]
> Faire le changement de variable $t=-u$ dans $h(-x)$.

#### Solution

La fonction $t\mapsto\sin(t)/t^2$ est impaire. Son changement de signe compense celui du différentiel dans le changement de variable : $h(-x)=\int_{ax}^{bx}\sin(u)/u^2\,\mathrm du=h(x)$.

### 3.7 — Prolongement continu

> [!INDICATION]
> Isoler l’intégrale de $1/t$.

#### Solution

Pour $x>0$, $h(x)=g(x)+\int_{ax}^{bx}\mathrm dt/t=g(x)+\ln(b/a)$. Les limites à droite et à gauche coïncident par parité. Il faut poser $h(0)=\ln(b/a)$.

### 3.8 — Dérivée hors de zéro

> [!INDICATION]
> Dériver les deux bornes mobiles avec leurs facteurs respectifs.

#### Solution

L’intégrande est continue sur chaque demi-axe. La dérivation donne $h'(x)=\sin(bx)/(b x^2)-\sin(ax)/(a x^2)$ pour $x\ne0$.

### 3.9 — Limite de la dérivée

> [!INDICATION]
> Développer chaque sinus avant de diviser par $x^2$.

#### Solution

Les termes en $x$ s’annulent. Il reste $h'(x)=(a^2-b^2)x/6+o(x)$, d’où $\lim_{x\to0}h'(x)=0$.

### 3.10 — Dérivabilité du prolongement

> [!INDICATION]
> Employer le théorème des accroissements finis entre 0 et $x$.

#### Solution

Le prolongement est continu à l’origine et dérivable de chaque côté. Le quotient $(h(x)-h(0))/x$ égale $h'(c_x)$ pour un point $c_x$ situé entre 0 et $x$. Comme $c_x\to0$, le quotient tend vers zéro. Ainsi $h'(0)=0$.

## Physique, A — Mouvement du bloc

### A1 — Mouvement le long du câble

> [!INDICATION]
> Projeter la force de pesanteur et le frottement dans le sens descendant.

#### Solution

$m\ddot x=mg\sin\alpha-F_r$ donne $a=g\sin\alpha-F_r/m$. Depuis le repos en O, $v_b(t)=at$ et $x_b(t)=at^2/2$. L’accélération est positive et vaut environ $0{,}5\ \mathrm{m\,s^{-2}}$.

### A2 — Durée du trajet

> [!INDICATION]
> Utiliser la condition $x_b(t_f)=L$.

#### Solution

$t_f=\sqrt{2L/a}=\sqrt{200/0{,}5}=\mathbf{20\ s}$.

### A3 — Vitesse finale

> [!INDICATION]
> Utiliser l’accélération constante.

#### Solution

$v_f=at_f=0{,}5\times20=\mathbf{10\ m\,s^{-1}}$.

### A4 — Mouvement sans frottement

> [!INDICATION]
> Écrire la perte d’énergie potentielle entre les deux extrémités.

#### Solution

$\tfrac12mv^2=mgL\sin\alpha$. Ainsi $v=\sqrt{2gL\sin\alpha}\simeq\sqrt{200}\simeq14\ \mathrm{m\,s^{-1}}$.

### A5 — Travail du frottement

> [!INDICATION]
> Tenir compte du sens opposé au déplacement.

#### Solution

$W_r=-F_rL=-50\times100=\mathbf{-5000\ J}$.

### A6 — Retrouver la vitesse réelle

> [!INDICATION]
> Le travail des frottements modifie l’énergie mécanique.

#### Solution

$\tfrac12mv_f^2=mgL\sin\alpha-F_rL\simeq10000-5000=5000$ J. Pour 100 kg, $v_f=\sqrt{100}=10\ \mathrm{m\,s^{-1}}$.

## B — Transfert thermique

### B — Échauffement du bronze

> [!INDICATION]
> Le travail négatif pour le mouvement devient une énergie thermique positive.

#### Solution

Le bloc reçoit $Q=-W_r=5000$ J. Son élévation de température vaut $Q/(m_bc)=5000/(2{,}5\times400)=5$ K. Sa température finale est **25 °C**.

## C — Traînée de l’air

### C1 — Masse volumique de l’air

> [!INDICATION]
> Introduire la masse molaire en kilogrammes par mole.

#### Solution

L’équation d’état donne $\rho=pM/(RT)=10^5\times0{,}030/(8\times300)=\mathbf{1{,}25\ kg\,m^{-3}}$.

### C2 — Importance de la traînée

> [!INDICATION]
> Estimer sa valeur à la vitesse finale prévue en A.

#### Solution

À $10\ \mathrm{m\,s^{-1}}$, $F_a\simeq\rho v^2 S_f/2\simeq62{,}5$ N, comparable au frottement du câble de 50 N et à la composante du poids de 100 N. La traînée peut être faible au départ mais ne peut être négligée sur tout le trajet sans modifier le modèle.

## D — Déformation du câble

### D1 — Tension à vide

> [!INDICATION]
> Trouver la raideur équivalente de ressorts en série.

#### Solution

Les 100 ressorts subissent la même traction et leurs allongements s’additionnent. La raideur équivalente est $k/100=10^4\ \mathrm{N\,m^{-1}}$. La longueur libre totale est 99 m pour 100 m tendus. La tension vaut donc **$10^4\ \mathrm N$**.

### D2 — Forces au point B

> [!INDICATION]
> Représenter les deux directions des demi-câbles vers les ancrages.

#### Solution

Sous la charge, les deux demi-câbles tendus se rejoignent en B sous la corde OA. Les deux forces de tension sur le système sont dirigées de B vers O et de B vers A ; la troisième force extérieure est le poids $m\vec g$, vertical descendant. L’attache est intérieure au système représenté.

![Deux tensions vers les ancrages et poids appliqué au système suspendu.](figures/cable.svg)

### D3 — Tension du demi-câble

> [!INDICATION]
> Diviser aussi bien le nombre de ressorts que la longueur au repos.

#### Solution

La partie OB contient $n_r/2$ ressorts en série, a pour longueur à vide $n_rL_{rv}/2$ et pour raideur $2k/n_r$. Sa force de tension a pour norme $T_{OB}=(2k/n_r)(\|\overrightarrow{OB}\|-n_rL_{rv}/2)$.

### D4 — Condition vectorielle

> [!INDICATION]
> Normaliser les vecteurs orientés de chaque ancrage vers B.

#### Solution

Avec $T_{AB}=(2k/n_r)(\|\overrightarrow{AB}\|-n_rL_{rv}/2)$ et la même expression pour $T_{OB}$, l’équilibre s’écrit
$$-T_{OB}\frac{\overrightarrow{OB}}{\|\overrightarrow{OB}\|}-T_{AB}\frac{\overrightarrow{AB}}{\|\overrightarrow{AB}\|}+m\vec g=\vec0.$$

### D5 — Flèche approximative au milieu

> [!INDICATION]
> Dans la configuration symétrique, seules les composantes verticales des tensions s’ajoutent.

#### Solution

À angle de pente nul, les tensions valent environ $T_0=10^4$ N et vérifient $2T_0\sin\theta=mg$. Pour $h\ll L$, $\sin\theta\simeq 2h/L$, d’où $h\simeq mgL/(4T_0)=\mathbf{2{,}5\ m}$. Le rapport $h/L=0{,}025$ valide l’approximation géométrique. La longueur d’un demi-câble augmente alors d’environ $h^2/L=0{,}063$ m ; la correction de tension est de l’ordre de 1,3 kN sur 10 kN. Le résultat est une estimation au premier ordre.

## Sources

[Sujet officiel](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/concours_b_2019-maths_physique_pour_mise_en_ligne_site_scav.pdf) · [Rapport de mathématiques](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/b_rapport-maths_pub.pdf) · [Rapport de physique](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/rapport_physique_pub_2.pdf)
