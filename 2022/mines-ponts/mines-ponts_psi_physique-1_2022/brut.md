# Mines-Ponts PSI — Physique 1 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

« Fourier dans tous ses états » est une épreuve de trois heures, sans calculatrice. Elle comporte trois parties largement indépendantes : échantillonnage et reconstruction d’un signal (Q1 à Q7), transmission acoustique à travers une cloison mobile (Q8 à Q14), diffusion thermique le long d’un anneau de fer (Q15 à Q23).

## Partie I — Analyse de Fourier et échantillonnage d’un signal électronique

### Q1
#### Solution

La formule du produit de deux cosinus donne
$$x_e(t)=\tfrac12\cos\big(2\pi(f_1-f_0)t\big)+\tfrac12\cos\big(2\pi(f_1+f_0)t\big).$$

Voici les deux **spectres de raies sur un axe commun**, en convention unilatérale : la hauteur est l’amplitude du cosinus.

| Signal | $f_0$ | $f_1-f_0$ | $f_1+f_0$ |
|---|---:|---:|---:|
| $x$ | $1$ | — | — |
| $x_e$ | — | $1/2$ | $1/2$ |

Si $f_1=2f_0$, les deux premières colonnes sont à la même abscisse. En convention bilatérale, chaque raie se partage par moitié entre la fréquence indiquée et son opposée.

### Q2
#### Solution

Posons $T_0=1/f_0$. Dans la représentation par échantillons, les hauteurs à placer aux instants $kT_e$ sont $x_e(kT_e)=\cos(2\pi kf_0/f_e)$. Le signal est nul hors des fenêtres très brèves de prélèvement.

| $f_e$ | Espacement $T_e$ | $k=0$ | $k=1$ | $k=2$ | $k=3$ | $k=4$ |
|---|---:|---:|---:|---:|---:|---:|
| $4f_0$ | $T_0/4$ | $1$ | $0$ | $-1$ | $0$ | $1$ |
| $2f_0$ | $T_0/2$ | $1$ | $-1$ | $1$ | $-1$ | $1$ |
| $4f_0/3$ | $3T_0/4$ | $1$ | $0$ | $-1$ | $0$ | $1$ |

Les motifs se répètent. Dans le deuxième cas, seuls les extrema du cosinus sont prélevés. Dans le troisième, le cosinus de fréquence $f_e-f_0=f_0/3$ donne exactement les mêmes échantillons, car $\cos(2\pi k-2\pi f_0kT_e)=\cos(2\pi f_0kT_e)$. **Le signal peut donc passer pour une oscillation trois fois plus lente.**

### Q3
#### Solution

Le terme constant de $w$ conserve une raie de coefficient $a_0$ en $f_0$. Par Q1, l’harmonique $k$ donne deux cosinus de coefficient $a_k/2$, aux fréquences $\lvert kf_e-f_0\rvert$ et $kf_e+f_0$. D’où le spectre unilatéral tronqué suivant ; les hauteurs sont les modules des coefficients.

| $f_e$ | $k=0$ : $a_0$ | $k=1$ : $a_1/2$ par raie | $k=2$ : $a_2/2$ par raie |
|---|---|---|---|
| $4f_0$ | $f_0$ | $3f_0$, $5f_0$ | $7f_0$, $9f_0$ |
| $4f_0/3$ | $f_0$ | $f_0/3$, $7f_0/3$ | $5f_0/3$, $11f_0/3$ |

Les motifs, centrés sur les multiples de $f_e$ dans le spectre bilatéral, s’étendent de part et d’autre de leur centre sur $f_0$. Ils sont séparés dans le premier cas. Dans le second, la raie $f_e-f_0$ du premier motif translaté passe **en dessous** de $f_0$ : les intervalles des motifs se chevauchent, sans que leurs raies doivent coïncider. Dans $[0,f_e]$, les fréquences $f_0$ et $f_e-f_0$ sont symétriques par rapport à la **fréquence de repliement $f_e/2$**, ici $2f_0/3$.

### Q4
#### Solution

Pour que la raie $f_e-f_0$ du motif voisin reste au-delà de $f_0$, il suffit que
$$\boxed{f_e>2f_0.}$$

C’est le critère de Shannon-Nyquist avec séparation stricte. L’égalité est un cas limite : elle donne bien l’alternance des extrema pour le cosinus de l’énoncé, mais un sinus de même fréquence serait échantillonné uniquement à ses zéros.

### Q5
#### Solution

Notons $F=f_{\max}$. La multiplication par chaque cosinus de la série de $w$ produit deux copies translatées du spectre :
$$X_e(f)=a_0X(f)+\sum_{k=1}^{\infty}\frac{a_k}{2}\big[X(f-kf_e)+X(f+kf_e)\big].$$

Pour représenter $X_e$, on reporte donc le motif de $X$ sur les bandes suivantes, avec le poids indiqué :

| Centre | $-kf_e$ | $0$ | $kf_e$ |
|---|---|---|---|
| Bande, pour $k\geq1$ | $[-kf_e-F,-kf_e+F]$ | $[-F,F]$ | $[kf_e-F,kf_e+F]$ |
| Poids | $a_k/2$ | $a_0$ | $a_k/2$ |

- **$f_e>2F$** : le bord $F$ du motif central précède $f_e-F$, bord gauche du premier motif positif. Toutes les copies sont disjointes.
- **$f_e<2F$** : ces deux bandes se recouvrent sur $[f_e-F,F]$ ; les contributions présentes dans la zone commune s’ajoutent. À l’égalité, les bandes se touchent.

Le critère assurant une séparation est donc $\boxed{f_e>2f_{\max}}$. Pour le son audible, on peut prendre $f_{\max}\simeq20\,\mathrm{kHz}$ et, par exemple, $f_e=48\,\mathrm{kHz}$.

### Q6
#### Solution

Sous le critère strict, seule la contribution $a_0X(f)$ subsiste dans $[-f_{\max},f_{\max}]$. On utilise un **passe-bas de reconstruction** de gain $1/a_0$ dans cette bande, sans déphasage pour une restitution à l’identique. Il doit rejeter les copies à partir de $f_e-f_{\max}$. Pour un passe-bas idéal, toute coupure telle que
$$\boxed{f_{\max}<f_c<f_e-f_{\max}}$$
convient, en particulier $f_c=f_e/2$. Le spectre de sortie est alors $X(f)$.

### Q7
#### Solution

Chaque prélèvement stéréo occupe $2\times16/8=4$ octets. La taille des données musicales non comprimées, hors en-tête, vaut en octets
$$N=t f_e\,\frac{2\times16}{8},$$
avec $t$ en secondes. En prenant $1\,\mathrm{Mo}=10^6$ octets, on obtient
$$N_{\mathrm{Mo}}=\frac{75\times60\times44{,}1\times10^3\times4}{10^6}.$$
La taille minimale est donc **$7{,}9\times10^2\,\mathrm{Mo}$**.

## Partie II — Analyse de Fourier et acoustique

### Q8
#### Solution

On considère de petites perturbations autour d’un état de repos uniforme : $\lvert p_1\rvert\ll P_0$, $\lvert\mu_1\rvert\ll\mu_0$ et $\lvert v_1\rvert\ll c_s$. On ne garde que les termes du premier ordre.

Pour une onde plane dans l’air, prenons par exemple $\lvert p_1\rvert\sim2\times10^{-2}\,\mathrm{Pa}$. Avec la célérité usuelle $c_s\simeq3{,}4\times10^2\,\mathrm{m\,s^{-1}}$, les relations $\mu_1=p_1/c_s^2$ et $\lvert v_1\rvert=\lvert p_1\rvert/(\mu_0c_s)$ donnent les ordres de grandeur
$$\begin{aligned}
\lvert\mu_1\rvert&\sim2\times10^{-7}\,\mathrm{kg\,m^{-3}},\\
\lvert v_1\rvert&\sim6\times10^{-5}\,\mathrm{m\,s^{-1}}.
\end{aligned}$$
Le domaine audible est approximativement **$20\,\mathrm{Hz}$ à $20\,\mathrm{kHz}$**.

### Q9
#### Solution

À masse fixée, le coefficient de compressibilité isentropique est
$$\begin{aligned}
\chi_S&=-\frac1V\left(\frac{\partial V}{\partial P}\right)_s\\
&=\frac1\mu\left(\frac{\partial\mu}{\partial P}\right)_s,
\end{aligned}$$
où $s$ désigne l’entropie massique. Il mesure la diminution relative du volume par unité d’augmentation de pression à entropie constante ; son unité est le $\mathrm{Pa^{-1}}$.

Les compressions acoustiques sont suffisamment rapides pour négliger les échanges thermiques et suffisamment peu dissipatives pour être assimilées à des transformations réversibles. En évaluant $\chi_S$ à l’équilibre, il vient au premier ordre
$$\boxed{\mu_1=\mu_0\chi_S p_1.}$$

### Q10
#### Solution

La conservation locale de la masse et l’équation d’Euler suivant $x$ pour un fluide non visqueux, en négligeant les forces volumiques, s’écrivent
$$\begin{aligned}
\partial_t\mu+\partial_x(\mu v_1)&=0,\\
\mu\big(\partial_t v_1+v_1\partial_xv_1\big)&=-\partial_xP .
\end{aligned}$$

L’équilibre est uniforme. Les produits de perturbations étant du deuxième ordre, il reste
$$\begin{aligned}
\partial_t\mu_1+\mu_0\partial_xv_1&=0,\\
\mu_0\partial_t v_1&=-\partial_xp_1.
\end{aligned}$$

D’après Q9, la première relation devient $\chi_S\partial_t p_1=-\partial_xv_1$. En la dérivant en temps et en utilisant la seconde, on obtient l’équation de d’Alembert
$$\boxed{\partial_x^2p_1-\frac{1}{c_s^2}\partial_t^2p_1=0},$$
avec
$$\boxed{c_s=\frac{1}{\sqrt{\mu_0\chi_S}}.}$$

### Q11
#### Solution

Pour l’onde incidente en $e^{j(\omega t-kx)}$, l’équation d’Euler donne $\mu_0\omega v^i=k p^i$. Comme $k=\omega/c_s$, l’**impédance acoustique caractéristique** de l’air vaut
$$\boxed{Z_a=\mu_0 c_s}$$
en $\mathrm{Pa\,s\,m^{-1}}$. Pour l’onde réfléchie, la dérivée spatiale change de signe. Les vitesses algébriques suivant $+x$ sont donc
$$\begin{aligned}
v^r&=-p^r/Z_a,\\
v^t&=p^t/Z_a .
\end{aligned}$$

### Q12
#### Solution

L’air au contact de chacune des faces a la vitesse normale de la cloison. À gauche, les vitesses incidente et réfléchie s’ajoutent ; à droite, seule subsiste l’onde transmise. Ainsi,
$$\boxed{v_{im}+v_{rm}=v_{tm}},$$
avec $v_{tm}=j\omega X_m$. En pression, cela impose $p_{im}-p_{rm}=p_{tm}$.

L’épaisseur est petite devant la longueur d’onde. De plus, évaluer la vitesse en $X(t)$ plutôt qu’en zéro ajoute au premier terme un correctif $X\partial_xv_1$ du deuxième ordre. Les deux conditions peuvent donc être écrites en $x=0$ à l’ordre acoustique.

### Q13
#### Solution

La résultante des pressions est dirigée vers $+x$ pour un excès de pression à gauche. En ajoutant le rappel $-KX$, on trouve
$$(K-m\omega^2)X_m=S(p_{im}+p_{rm}-p_{tm}).$$
Le membre de droite vaut $2S(p_{im}-p_{tm})$ par Q12. En remplaçant $X_m$ par $p_{tm}/(j\omega Z_a)$, il vient
$$\begin{aligned}
H(j\omega)&=\frac{1}{1+j(m\omega-K/\omega)/(2SZ_a)}\\
&=\frac{H_0}{1+jQ(\omega/\omega_0-\omega_0/\omega)} .
\end{aligned}$$
Les paramètres sont
$$\begin{aligned}
H_0&=1,\\
\omega_0&=\sqrt{K/m},\\
Q&=\frac{\sqrt{mK}}{2SZ_a}.
\end{aligned}$$

La cloison est un **passe-bande en transmission**, de module
$$\lvert H\rvert=\big[1+Q^2(\omega/\omega_0-\omega_0/\omega)^2\big]^{-1/2}.$$

| Domaine | Basses pulsations | $\omega=\omega_0$ | Hautes pulsations |
|---|---|---|---|
| Allure de $\lvert H\rvert$ | croît depuis zéro, comme $2SZ_a\omega/K$ | maximum $1$ | décroît vers zéro, comme $2SZ_a/(m\omega)$ |

À la résonance, $H=1$ et $p_{rm}=0$ : **transmission totale, sans déphasage** dans ce modèle.

### Q14
#### Solution

On peut négliger l’élasticité devant l’inertie si $K\ll m\omega^2$, soit $\omega\gg\omega_0$. Le modèle sans ressort donne alors
$$\boxed{H(j\omega)\simeq\frac{1}{1+jm\omega/(2SZ_a)}.}$$
C’est un passe-bas du premier ordre, de pulsation de coupure $2SZ_a/m$ : à haute fréquence, la transmission diminue lorsque la masse surfacique ou la fréquence augmente.

Les milieux étant identiques, $I_t/I_i=\lvert H\rvert^2$. Un affaiblissement $10\log_{10}(I_i/I_t)=40$ impose $I_t/I_i=10^{-4}$. Avec $m/S=\mu_c e$, on en déduit
$$\boxed{e=\frac{Z_a}{\pi f\mu_c}\sqrt{10^4-1}.}$$
En prenant pour l’air $c_s\simeq3{,}4\times10^2\,\mathrm{m\,s^{-1}}$ avec la masse volumique fournie, on obtient à $200\,\mathrm{Hz}$ **$e\simeq4{,}5\,\mathrm{cm}$**.

## Partie III — Analyse de Fourier et diffusion thermique

### Q15
#### Solution

La conductivité $\lambda$ divisée par la capacité thermique volumique $\mu c$ a la dimension d’une diffusivité :
$$\boxed{D=\frac{\lambda}{\mu c}}$$
en $\mathrm{m^2\,s^{-1}}$. L’équilibre des ordres de grandeur entre les deux termes de l’équation de diffusion donne
$$\boxed{\tau\sim\frac{L^2}{D}.}$$
Pour le fer, $D\simeq2{,}5\times10^{-5}\,\mathrm{m^2\,s^{-1}}$. Sur $L=0{,}50\,\mathrm m$, le temps caractéristique est de l’ordre de **$9{,}9\times10^3\,\mathrm s$, soit $2{,}7\,\mathrm h$**.

### Q16
#### Solution

La loi de Fourier est $\vec j_{\rm th}=-\lambda\,\vec\nabla T$. La température ne dépendant spatialement que de $\theta$, on obtient
$$\boxed{\vec j_{\rm th}=-\frac{\lambda}{r}\,\partial_\theta T\,\hat e_\theta},$$
où $r\simeq R$ dans l’anneau mince. Les lignes de champ sont des arcs de cercle à $r$ et $z$ fixés. Elles vont de la source chaude vers l’antipode sur les deux branches. Sur l’anneau déroulé, leur orientation est **$-\pi\ \longleftarrow\ 0\ \longrightarrow\ +\pi$**, les deux extrémités représentant le même point.

### Q17
#### Solution

L’arc élémentaire a pour longueur $R\,d\theta$. En le multipliant par la section, puis par le périmètre de la section, on trouve respectivement
$$\begin{aligned}
dV&\simeq a^2R\,d\theta,\\
dS_{\rm lat}&\simeq4aR\,d\theta.
\end{aligned}$$
La puissance conduite dans le sens croissant de $\theta$ à travers une section est $\Phi(\theta)\simeq-(\lambda a^2/R)\partial_\theta T$. Hors du point de chauffage, le bilan d’énergie de la tranche est
$$\mu c\,dV\,\partial_tT=\Phi(\theta)-\Phi(\theta+d\theta)-h(T-T_e)dS_{\rm lat}.$$
Au premier ordre en $d\theta$, après division par $dV$, il vient
$$\boxed{\mu c\,\partial_tT=\frac{\lambda}{R^2}\partial_\theta^2T-\frac{4h}{a}(T-T_e).}$$
Ici, $\mu=\mu_f$.

### Q18
#### Solution

Introduisons $\ell=\sqrt{\lambda a/(4h)}$. Le rapport $\lambda/h$ est une longueur, donc $\ell$ est également **une longueur**. En régime stationnaire, l’écart $u=T-T_e$ vérifie $u''-(R/\ell)^2u=0$ hors de la source. La solution sur la branche positive est
$$\boxed{T(\theta)=T_e+A e^{R\theta/\ell}+B e^{-R\theta/\ell}.}$$
La branche négative se déduit de la parité de $T$.

### Q19
#### Solution

Pour un chauffage, $T-T_e$ est pair, maximal en zéro, puis décroît sur $[0,\pi]$ jusqu’à un minimum à tangente horizontale. La composante $j_{\rm th,\theta}$ est impaire : positive sur $]0,\pi[$, elle diminue jusqu’à zéro à l’antipode. Elle change de signe avec un saut à la source, qui fournit la puissance aux deux branches.

Posons $\alpha=R/\ell$. La température imposée donne $A+B=T_1-T_e$. La symétrie autour de l’antipode, point régulier de l’anneau, impose $T'(\pi)=0$, donc $A e^{\alpha\pi}=B e^{-\alpha\pi}$. Ainsi
$$\begin{aligned}
A&=\frac{T_1-T_e}{1+e^{2\alpha\pi}},\\
B&=\frac{T_1-T_e}{1+e^{-2\alpha\pi}}.
\end{aligned}$$
En regroupant les exponentielles, on obtient sur $[0,\pi]$
$$\boxed{T(\theta)=T_e+(T_1-T_e)\frac{\cosh\big(R(\pi-\theta)/\ell\big)}{\cosh(\pi R/\ell)}.}$$
Le flux longitudinal nul à l’antipode n’impose donc pas $T(\pi)=T_e$.

### Q20
#### Solution

Le point le plus éloigné du chauffage par conduction est l’antipode, à une distance $\pi R\simeq0{,}50\,\mathrm m$ le long du fer. Si la diffusion domine le transitoire, Q15 donne
$$t_{\rm diff}\sim\frac{(\pi R)^2}{D}.$$
On trouve **environ $1{,}0\times10^4\,\mathrm s$, soit $2{,}8\,\mathrm h$**. Une stabilisation observée au bout de deux heures est du bon ordre de grandeur.

### Q21
#### Solution

Après chauffage, l’anneau isolé évolue sans source ni perte :
$$\boxed{\partial_tT=\frac{D}{R^2}\partial_\theta^2T.}$$
Pour $T_n=f_ng_n$, le rapport $g_n'/g_n$ est égal à $(D/R^2)f_n''/f_n$, donc constant. Une constante positive ne permet pas de solution angulaire périodique non nulle ; une constante nulle donne un mode uniforme et constant. Pour les autres modes, notons la constante $-1/\tau_n$ et posons $d_n^2=D\tau_n$. Alors
$$\begin{aligned}
g_n(t)&=C_n e^{-t/\tau_n},\\
f_n(\theta)&=U_n\cos(R\theta/d_n)+V_n\sin(R\theta/d_n).
\end{aligned}$$
La parité impose $V_n=0$. En absorbant les facteurs constants dans $B_n$, on trouve
$$\boxed{T_n(\theta,t)=B_n\cos(R\theta/d_n)e^{-t/\tau_n}.}$$
$d_n$ est une longueur et $\tau_n=d_n^2/D$ est un temps.

### Q22
#### Solution

$T_m$ est la **température moyenne initiale** de l’anneau :
$$T_m=\frac1{2\pi}\int_{-\pi}^{\pi}T_0(\theta)\,d\theta.$$
Elle reste constante : l’intégrale de $\partial_\theta^2T$ sur un tour est nulle par périodicité.

À chaque instant, $T$ est paire et périodique : ses modes de Fourier non constants sont les $\cos(n\theta)$, avec $n$ entier positif. En projetant l’équation linéaire sur ce mode, son coefficient $b_n(t)$ vérifie $b_n'(t)=-(Dn^2/R^2)b_n(t)$, avec $b_n(0)=b_n$. Chaque mode évolue indépendamment. L’identification avec Q21 donne
$$\begin{aligned}
B_n&=b_n,\\
d_n&=R/n,\\
\tau_n&=\frac{\mu c R^2}{\lambda n^2}.
\end{aligned}$$
Le mode uniforme et les modes non constants reconstituent donc toute la solution :
$$\boxed{T(\theta,t)=T_m+\sum_{n=1}^{\infty}b_n\cos(n\theta)\exp\!\left(-\frac{Dn^2t}{R^2}\right).}$$

### Q23
#### Solution

Comme $\tau_n=\tau_1/n^2$, les harmoniques de rang élevé disparaissent plus vite que le fondamental. Si $b_1\ne0$, après extinction relative des modes $n\ge2$, on a
$$\boxed{T(\theta,t)-T_m\simeq b_1 e^{-t/\tau_1}\cos\theta.}$$
La forme observée est donc celle du mode non uniforme le plus lent ; son amplitude continue de décroître jusqu’à l’uniformisation à $T_m$. Si $b_1=0$, le premier harmonique présent prend ce rôle.

## Bilan

Le produit par un signal périodique déplace les fréquences : on reconstruit le signal si l’on peut isoler la copie centrale. La cloison, elle, sélectionne les fréquences par compensation de l’inertie et du rappel élastique à la résonance. Enfin, dans l’anneau isolé, ce sont les **fréquences spatiales** qui sont sélectionnées : la moyenne est conservée, tandis que le temps de décroissance des harmoniques varie en $1/n^2$.
