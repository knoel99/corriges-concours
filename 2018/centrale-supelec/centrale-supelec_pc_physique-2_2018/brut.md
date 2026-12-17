# Centrale-Supélec PC — Physique 2 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

**De l’atome d’hydrogène aux galaxies** — Épreuve de 4 heures, calculatrices autorisées, 45 questions. La partie I identifie l’origine de la raie à 21 cm en distinguant les énergies orbitales de Bohr de la structure hyperfine. La partie II relie le nombre de photons émis à la quantité d’hydrogène, puis les vitesses mesurées par effet Doppler à la masse gravitationnelle d’une galaxie. Dans l’extraction fournie, les graduations des figures 2 et 3 subsistent, mais pas le tracé du spectre ni les contours des cartes.

## Partie I — La raie HI à 21 cm

**I.A – Étude classique de l’atome d’hydrogène**

### Q1
#### Solution
On note $\vec u_r$ le vecteur unitaire du proton vers l’électron et $C=e^2/(4\pi\varepsilon_0)$. Les charges étant opposées, la force de Coulomb est attractive :

$$\boxed{\vec F=-\frac{C}{r^2}\vec u_r}$$

### Q2
#### Solution
La relation $F_r=-\mathrm dE_P/\mathrm dr$ donne $\mathrm dE_P/\mathrm dr=C/r^2$. Avec $E_P(\infty)=0$, il vient

$$\boxed{E_P(r)=-\frac{C}{r}}$$

### Q3
#### Solution
La force est centrale : son moment par rapport au proton $O$ est nul. Le théorème du moment cinétique assure donc la conservation de $\vec L=\vec r\times m_e\vec v$. Si $\vec L\ne\vec 0$, la position vérifie constamment $\vec r\cdot\vec L=0$ : **le mouvement reste dans le plan fixe passant par $O$ et normal à $\vec L$**. Si $\vec L=\vec 0$, le mouvement est radial, donc également plan.

### Q4
#### Solution
En coordonnées polaires dans le plan du mouvement, $v^2=\dot r^2+r^2\dot\theta^2$ et $L^2=m_e^2r^4\dot\theta^2$. L’énergie mécanique conservée s’écrit donc

$$E=\frac12m_e\dot r^2+E_{P,\mathrm{eff}}(r)$$

avec

$$\boxed{E_{P,\mathrm{eff}}(r)=\frac{L^2}{2m_er^2}-\frac{C}{r}}$$

### Q5
#### Solution
Pour $L\ne0$, le potentiel effectif part de $+\infty$ en $0^+$, décroît, coupe l’axe des énergies, atteint un minimum $E_c<0$ en $r_c$, puis croît vers $0$ par valeurs négatives. Sa dérivée est

$$E'_{P,\mathrm{eff}}(r)=\frac{Cr-L^2/m_e}{r^3}.$$

Ainsi $r_c=L^2/(m_eC)$ et $E_c=-C/(2r_c)$. Quand $L$ augmente, le minimum se déplace vers les grands rayons et le puits devient moins profond. Les rayons accessibles vérifient **$E\ge E_{P,\mathrm{eff}}(r)$**.

| Énergie, pour $L\ne0$ | Mouvement |
|---|---|
| $E<E_c$ | Impossible. |
| $E=E_c$ | Rayon constant : cercle stable. |
| $E_c<E<0$ | Deux rayons de rebroussement : orbite liée elliptique. |
| $E=0$ | Orbite parabolique non liée, vitesse tendant vers zéro à l’infini. |
| $E>0$ | Orbite hyperbolique non liée, vitesse non nulle à l’infini. |

Pour $L=0$, le potentiel $-C/r$ croît de $-\infty$ à $0$ : il n’y a plus de barrière à l’origine. Le mouvement est rectiligne radial. Si $E<0$, le rayon maximal est $C/|E|$ ; si $E\ge0$, l’électron peut aller à l’infini. Une branche rentrante atteint le centre singulier.

### Q6
#### Solution
Il faut **$L\ne0$ et $E=E_c(L)$**. Le rayon est au minimum du potentiel effectif ; l’énergie cinétique radiale est alors nulle. D’où

$$\boxed{r_c=\frac{4\pi\varepsilon_0 L^2}{m_e e^2}}$$

et, en évaluant le potentiel effectif en $r_c$,

$$\boxed{E_c=-\frac{m_e e^4}{2(4\pi\varepsilon_0)^2L^2}}.$$

### Q7
#### Solution
Comme $m_er^2\dot\theta=0$ pour $r>0$, la trajectoire est portée par une droite passant par le proton. Exemple d’une chute radiale :

```text
proton O ●  ←──────────  ● électron
```

La trajectoire classique s’arrête ici à la collision avec $O$.

**I.B – Le modèle de Bohr de l’atome d’hydrogène**

### Q8
#### Solution
En portant $L=n\hbar$ dans le rayon circulaire de Q6, on obtient des rayons discrets :

$$\boxed{r_n=n^2a_0}$$

Le premier rayon, pour $n=1$, vaut

$$\boxed{a_0=\frac{4\pi\varepsilon_0\hbar^2}{m_e e^2}\simeq5{,}3\times10^{-11}\ \mathrm m}.$$

### Q9
#### Solution
L’énergie d’une orbite circulaire étant $-C/(2r_n)$, on obtient

$$\boxed{E_n=-\frac{m_e e^4}{2(4\pi\varepsilon_0)^2\hbar^2 n^2}}.$$

L’état fondamental a pour énergie $E_1\simeq-2{,}18\times10^{-18}\ \mathrm J$, soit **$E_1\simeq-13{,}6\ \mathrm{eV}$**.

### Q10
#### Solution
L’énergie d’ionisation à partir du fondamental est $E_{\mathrm{ion}}=-E_1$. En l’égalant à l’énergie cinétique moyenne de translation $3kT/2$ d’un atome, on trouve

$$T=\frac{2E_{\mathrm{ion}}}{3k}\simeq1{,}05\times10^5\ \mathrm K.$$

Avec la convention d’ordre de grandeur $kT\sim E_{\mathrm{ion}}$, on trouve $1{,}6\times10^5\ \mathrm K$. **L’échelle est donc $10^5\ \mathrm K$**, très supérieure à la température ordinaire. Ce n’est pas un seuil strict d’ionisation du gaz.

### Q11
#### Solution
Un photon à 21 cm transporte $hc/\lambda\simeq5{,}9\times10^{-6}\ \mathrm{eV}$. Or la plus petite excitation depuis le fondamental de Bohr coûte $E_2-E_1=10{,}2\ \mathrm{eV}$, et ce fondamental ne contient pas deux énergies distinctes dans le modèle. **Bohr n’explique pas cette raie.**

**I.C – La structure hyperfine de l’atome d’hydrogène**

### Q12
#### Solution
Orientons la normale $\vec n$ à l’orbite selon $\vec L$. Un électron de vitesse $v$ effectue un tour en une période $P=2\pi r/v$, soit un courant algébrique $i=-e/P$. Le moment magnétique de la boucle est

$$\vec M_o=i\pi r^2\vec n=-\frac{evr}{2}\vec n.$$

Comme $\vec L=m_e rv\vec n$, on a bien **$\vec M_o=\gamma_o\vec L$**.

### Q13
#### Solution
Par identification,

$$\boxed{\gamma_o=-\frac{e}{2m_e}}.$$

C’est le **rapport gyromagnétique orbital de l’électron**. Son signe vient de la charge négative.

### Q14
#### Solution
Le rayon proton-électron est perpendiculaire à $\vec M_p$ en tout point de l’orbite. Le terme en $\vec M_p\cdot\vec u_r$ du champ dipolaire s’annule. À la distance $a_0$,

$$\boxed{\vec B=-\frac{\mu_0}{4\pi a_0^3}\vec M_p}.$$

### Q15
#### Solution
La correction d’énergie est $U=-\vec M_e\cdot\vec B$, soit

$$U=\frac{\mu_0}{4\pi a_0^3}\vec M_e\cdot\vec M_p.$$

Dans le modèle axial proposé, prenons la normale selon $\vec M_p$. La projection de spin du proton sur cet axe vaut alors $+\hbar/2$, celle de l’électron vaut $\pm\hbar/2$. Les moments magnétiques étant proportionnels aux spins, $U$ prend les deux valeurs $\pm U_*$, avec

$$U_*=\frac{\mu_0}{4\pi a_0^3}\frac{g_Sg_p e^2\hbar^2}{16m_em_p}.$$

**Les énergies sont $E_l=E_1-U_*$ et $E_u=E_1+U_*$**, distinctes même pour le même état orbital de Bohr.

### Q16
#### Solution
L’écart entre ces deux corrections opposées est $2U_*$ :

$$\boxed{\Delta E_{\mathrm{dip}}=\frac{\mu_0}{4\pi}\frac{g_Sg_p e^2\hbar^2}{8m_em_p a_0^3}}.$$

Il s’agit du modèle dipolaire sur une orbite, non du résultat quantique de contact.

### Q17
#### Solution
Le fondamental de Bohr est une orbite circulaire de moment cinétique $L=\hbar$. Le véritable état $1s$ a $\ell=0$ et **$L_o=0$**. Ces deux descriptions ne peuvent donc pas être identifiées.

### Q18
#### Solution
Classiquement, pour $L\ne0$, le terme positif en $1/r^2$ domine l’attraction en $-1/r$ près du proton : le potentiel effectif tend vers $+\infty$. À énergie finie l’électron n’atteint pas $O$. Pour $L=0$, la barrière disparaît et une chute radiale jusqu’à $O$ est possible. **L’accès classique au centre seulement pour $L=0$ est l’analogue du contact possible seulement pour les états s.** En quantique, $|\varphi(0)|^2$ est une densité de probabilité.

### Q19
#### Solution
Avec le magnéton de Bohr $\mu_B=e\hbar/(2m_e)$, l’écart **de contact donné** est

$$\Delta E=\frac{\mu_0}{4\pi}\frac83 g_Sg_p\frac{m_e}{m_p}\frac{\mu_B^2}{a_0^3}\simeq9{,}4\times10^{-25}\ \mathrm J.$$

L’énergie du photon vaut $h\nu_0$, d’où

$$\boxed{\nu_0=\frac{\Delta E}{h}\simeq1{,}4\times10^9\ \mathrm{Hz}}$$

et

$$\boxed{\lambda_0=\frac{c}{\nu_0}\simeq0{,}21\ \mathrm m}.$$

On retrouve la **raie radio à 21 cm**, dans le domaine des micro-ondes décimétriques.

## Partie II — Étude de l’émission et de l’absorption entre les deux niveaux hyperfins

**II.A – Bilan radiatif de la raie HI**

### Q20
#### Solution

| Processus | Transition et effet sur le rayonnement | Taux par atome du niveau de départ, à résonance |
|---|---|---|
| Émission spontanée | $u\to l$ ; émission d’un photon sans rayonnement incident, de direction aléatoire dans le modèle isotrope. | $A_{ul}$ |
| Émission stimulée | $u\to l$ sous l’action du rayonnement ; un photon s’ajoute dans le mode incident, de même fréquence, direction et polarisation, avec émission cohérente. | $B_{ul}u_{\nu_0}$ |
| Absorption | $l\to u$ ; disparition d’un photon résonant. | $B_{lu}u_{\nu_0}$ |

Dans les trois cas, l’énergie échangée à résonance est **$h\nu_0=E_u-E_l$**.

### Q21
#### Solution
Pour un atome excité isolé, la probabilité de survie suit $\dot P_u=-A_{ul}P_u$. La durée de vie radiative est

$$\boxed{\tau=\frac{1}{A_{ul}}\simeq3{,}51\times10^{14}\ \mathrm s\simeq1{,}1\times10^7\ \mathrm{ans}}.$$

### Q22
#### Solution
La transition est rare pour un atome, mais **le nombre d’atomes d’hydrogène neutre émetteurs sur une ligne de visée interstellaire est immense**. Leurs puissances s’ajoutent et la poussière diffuse peu ce rayonnement.

### Q23
#### Solution
À $100\ \mathrm K$, $kT\simeq8{,}6\times10^{-3}\ \mathrm{eV}$ est très inférieur à $E_2-E_1=10{,}2\ \mathrm{eV}$ : l’excitation électronique est négligeable. L’hydrogène atomique est donc pratiquement tout dans le fondamental électronique. En revanche, $x=h\nu_0/(kT)\simeq6{,}8\times10^{-4}$. À l’équilibre thermique local,

$$\frac{n_u}{n_l}=3e^{-x}\simeq3.$$

Ainsi **$n_H=n_l+n_u\simeq4n_l$ et $n_u\simeq3n_H/4$**.

### Q24
#### Solution
Les deux émissions alimentent le niveau $l$, l’absorption le dépeuple. Le bilan radiatif donne

$$\boxed{\frac{\mathrm dn_l}{\mathrm dt}=A_{ul}n_u+B_{ul}n_u u_{\nu_0}-B_{lu}n_l u_{\nu_0}}.$$

### Q25
#### Solution
Chaque émission crée simultanément un photon et un atome dans le niveau inférieur ; chaque absorption en retire un de chaque. Pour ces seuls processus,

$$\boxed{\frac{\mathrm dn}{\mathrm dt}=\frac{\mathrm dn_l}{\mathrm dt}}.$$

### Q26
#### Solution
La fraction des transitions dans la bande $\mathrm d\nu$ est pondérée par $\Phi(\nu)\,\mathrm d\nu$ et les termes induits y dépendent de $u_\nu$. Le bilan du nombre de photons dans cette bande, divisé par $\mathrm d\nu$, est

$$\boxed{\frac{\mathrm dn_\nu}{\mathrm dt}=\Phi(\nu)\left[A_{ul}n_u+B_{ul}n_u u_\nu-B_{lu}n_l u_\nu\right]}.$$

### Q27
#### Solution
À l’équilibre thermique, **$\mathrm dn_\nu/\mathrm dt=0$**. Là où le profil est non nul, le bilan précédent donne

$$\boxed{u_\nu=\frac{A_{ul}n_u}{B_{lu}n_l-B_{ul}n_u}}.$$

### Q28
#### Solution
Au centre de la raie, avec $x=h\nu_0/(kT)$, Boltzmann et Q27 donnent

$$\frac{A_{ul}}{u_{\nu_0}}=B_{lu}\frac{g_l}{g_u}e^x-B_{ul}.$$

La loi de Planck donne pour ce même rapport $[A_{ul}c^3/(8\pi h\nu_0^3)](e^x-1)$. Les termes en $e^x$ et les termes constants s’identifient pour toute température :

$$\boxed{g_uB_{ul}=g_lB_{lu}}$$

$$\boxed{B_{ul}=\frac{c^3}{8\pi h\nu_0^3}A_{ul}}.$$

**II.B – Intensité spécifique de la raie HI émise par un nuage d’hydrogène atomique**

### Q29
#### Solution
Dans le vide, le vecteur de Poynting instantané, flux surfacique d’énergie, est

$$\boxed{\vec\Pi=\frac{\vec E\times\vec B}{\mu_0}}.$$

### Q30
#### Solution
Pour une onde plane progressive de direction $\vec s$ unitaire, $\vec B=\vec s\times\vec E/c$. Les densités d’énergie électrique et magnétique sont égales : la densité totale instantanée est $w=\varepsilon_0 E^2$. Le vecteur de Poynting vaut $cw\vec s$. En moyennant sur une période et en projetant sur $\vec s$,

$$\boxed{I=c\langle w\rangle=cu}.$$

### Q31
#### Solution
Chaque photon de la bande $\mathrm d\nu$ transporte l’énergie $h\nu$ ; l’énergie par unité de volume dans cette bande vaut donc $h\nu n_\nu\,\mathrm d\nu$. Ainsi

$$\boxed{u_\nu=h\nu n_\nu}.$$

### Q32
#### Solution
On a $I_\nu=ch\nu n_\nu/(4\pi)$. En posant $\mathrm dz=c\,\mathrm dt$, on obtient $\mathrm dI_\nu/\mathrm dz=[h\nu/(4\pi)]\,\mathrm dn_\nu/\mathrm dt$. Dans Q26, on remplace $u_\nu$ par $4\pi I_\nu/c$. Il vient

$$\boxed{\frac{\mathrm d I_\nu}{\mathrm dz}=j_\nu-\kappa_\nu I_\nu}$$

avec

$$\boxed{j_\nu=\frac{h\nu}{4\pi}A_{ul}n_u\Phi(\nu)}$$

et $\kappa_\nu=(h\nu/c)\Phi(\nu)(B_{lu}n_l-B_{ul}n_u)$. Les relations d’Einstein et de Boltzmann donnent finalement

$$\boxed{\kappa_\nu=\frac{c^2\nu}{8\pi\nu_0^3}\Phi(\nu)A_{ul}n_l\frac{g_u}{g_l}\left(1-e^{-h\nu_0/(kT)}\right)}.$$

### Q33
#### Solution
Pour des coefficients uniformes dans le nuage, la solution de l’équation linéaire vérifiant $I_\nu(0)=0$ est

$$\boxed{I_\nu(z)=\frac{j_\nu}{\kappa_\nu}\left(1-e^{-\kappa_\nu z}\right)}.$$

En sortie,

$$\boxed{I_\nu(L)=\frac{j_\nu}{\kappa_\nu}\left(1-e^{-\kappa_\nu L}\right)}.$$

Pour $\kappa_\nu=0$, la solution limite est $I_\nu(z)=j_\nu z$.

### Q34
#### Solution
Ici $h\nu_0\ll kT$, donc $1-e^{-h\nu_0/(kT)}\simeq h\nu_0/(kT)$. Avec $g_u/g_l=3$ et $n_l\simeq n_H/4$, il vient

$$\boxed{\kappa_\nu\simeq\frac{3c^2 h\nu}{32\pi kT\nu_0^2}\Phi(\nu)A_{ul}n_H}.$$

### Q35
#### Solution
On convertit $n_H=2{,}5\times10^7\ \mathrm{m^{-3}}$ et $L=9{,}27\times10^{16}\ \mathrm m$. La formule de Q34 au centre de la raie donne $\kappa_{\nu_0}\simeq3{,}9\times10^{-19}\ \mathrm{m^{-1}}$. L’épaisseur optique y vaut

$$\tau_{\nu_0}=\kappa_{\nu_0}L\simeq3{,}6\times10^{-2}.$$

Elle est petite même au maximum du profil. Le nuage est **optiquement mince** : dans Q33, $1-e^{-\kappa_\nu L}\simeq\kappa_\nu L$, d’où

$$\boxed{I_\nu(L)\simeq j_\nu L}.$$

### Q36
#### Solution
Entre le nuage et le détecteur, sans émission ni extinction et dans la géométrie de propagation du sujet, $\mathrm dI_\nu/\mathrm dz=0$. **L’intensité spécifique est conservée le long du rayon.** C’est l’angle solide apparent du nuage qui diminue avec la distance.

### Q37
#### Solution
On utilise $I_\nu(L)\simeq j_\nu L$ et $n_u\simeq3n_H/4$. Avec la densité de colonne $N(H)=n_H L$,

$$\boxed{I_\nu(L)\simeq\frac{3h\nu}{16\pi}A_{ul}N(H)\Phi(\nu)}.$$

### Q38
#### Solution
Pour un nuage lointain, un élément d’aire projetée $\mathrm dS_\perp$ sous-tend $\mathrm d\Omega=\mathrm dS_\perp/D^2$. L’intégrale de la colonne sur la surface projetée donne le nombre total d’atomes : $\int N(H)\,\mathrm dS_\perp=N_H$. En intégrant Q37 sur l’image,

$$\boxed{F_\nu=\frac{3h\nu}{16\pi D^2}A_{ul}N_H\Phi(\nu)}$$

dans l’approximation optiquement mince.

### Q39
#### Solution
Le profil est normalisé et la raie fine, donc $\int_0^\infty\nu\Phi(\nu)\,\mathrm d\nu\simeq\nu_0$. Le flux intégré vaut

$$\boxed{\mathcal F=\int_0^\infty F_\nu\,\mathrm d\nu\simeq\frac{3h\nu_0}{16\pi D^2}A_{ul}N_H}.$$

**II.C – Quelles informations nous apporte la raie HI émise par une galaxie ?**

### Q40
#### Solution
La raie a une fréquence au repos connue. À l’ordre un en $V_\parallel/c$, l’effet Doppler donne

$$\boxed{\nu_{\mathrm{obs}}\simeq\nu_0\left(1-\frac{V_\parallel}{c}\right)}.$$

Il y a correspondance univoque entre fréquence observée et composante de vitesse le long de la visée, dite « tangentielle » dans le sujet. Les deux échelles sont de sens opposés.

### Q41
#### Solution
Soient $V_-$ et $V_+$ les vitesses lues aux deux bords de la raie à une même hauteur au-dessus du fond. Pour un profil de rotation à peu près symétrique, la vitesse du centre de la galaxie est $V_0\simeq(V_-+V_+)/2$. La loi de Hubble donne alors

$$\boxed{D\simeq\frac{V_-+V_+}{2H_0}}.$$

Pour le flux, on mesure l’aire au-dessus du fond. Soit $\mathcal S$ la valeur numérique de cette aire sur l’axe des vitesses, en $\mathrm{Jy\,km\,s^{-1}}$. Par Q40, un intervalle de $1\ \mathrm{km\,s^{-1}}$ correspond à $4{,}73\times10^3\ \mathrm{Hz}$. D’où

$$\boxed{\mathcal F\simeq(4{,}73\times10^{-23}\ \mathrm{W\,m^{-2}})\,\mathcal S}.$$

**Le tracé manque.** L’échelle de 600 à $1400\ \mathrm{km\,s^{-1}}$ situe $D$ à l’ordre d’une dizaine de Mpc si la raie est contenue dans cet intervalle. Les graduations ne permettent ni de mesurer son centre ni d’intégrer son flux.

### Q42
#### Solution
Dans un disque en rotation incliné, un côté s’approche et l’autre s’éloigne **par rapport au centre de la galaxie**. Sur un anneau de vitesse circulaire $v$, la vitesse observée est $V_0+v\sin\alpha\cos\phi$, où $\phi$ est l’azimut mesuré depuis le grand axe projeté, dans le plan du disque. Près des deux vitesses extrêmes, cette projection varie peu avec l’azimut : beaucoup de gaz contribue à un même petit intervalle de vitesse. Si $v$ varie peu sur les anneaux riches en HI, leurs maxima s’ajoutent. **Les deux concentrations de flux forment les cornes du spectre.**

### Q43
#### Solution
La masse d’un atome est voisine de $m_p$. En inversant Q39,

$$\boxed{M_{\mathrm{HI}}\simeq\frac{16\pi m_pD^2}{3h\nu_0 A_{ul}}\mathcal F}.$$

Avec les unités de Q41 et la masse solaire de l’annexe, cela donne

$$\boxed{\frac{M_{\mathrm{HI}}}{M_\odot}\simeq2{,}36\times10^5\left(\frac{D}{\mathrm{Mpc}}\right)^2\mathcal S}.$$

**Le chiffrage pour UGC 11707 nécessite l’aire du spectre de la figure 2**, non restituée.

### Q44
#### Solution
Soient $a$ et $b$ les demi-grand et demi-petit axes angulaires d’un même contour externe du disque, supposé circulaire et mince. Sa projection donne

$$\boxed{\alpha=\arccos(b/a)}.$$

Aux extrémités du grand axe, la composante de rotation en ligne de visée atteint son amplitude maximale. Si $p$ intervalles d’isovitesse séparent les deux extrêmes de la carte, cette amplitude, **dans le référentiel galactique**, est estimée par

$$\boxed{|v_{\parallel,\mathrm p}|\simeq\frac{p\,\Delta V_\parallel}{2}=p\times10\ \mathrm{km\,s^{-1}}}.$$

Les signes sont opposés sur les deux côtés. Pour un disque incliné, la vitesse circulaire totale au bord est alors

$$\boxed{v_{\mathrm{rot}}\simeq\frac{|v_{\parallel,\mathrm p}|}{\sin\alpha}}.$$

**Les contours de la figure 3 manquent** : ni $b/a$ ni $p$ ne peuvent être lus.

### Q45
#### Solution
Le rayon physique du dernier anneau mesuré est $R\simeq Da$, avec $a$ en radians. Sous l’hypothèse de symétrie sphérique du champ, l’accélération circulaire $v_{\mathrm{rot}}^2/R$ est égale à $GM(<R)/R^2$. Ainsi

$$\boxed{M_{\mathrm{dyn}}(<R)=\frac{R v_{\mathrm{rot}}^2}{G}}.$$

En masses solaires,

$$\frac{M_{\mathrm{dyn}}(<R)}{M_\odot}\simeq2{,}32\times10^5\left(\frac{R}{\mathrm{kpc}}\right)\left(\frac{v_{\mathrm{rot}}}{\mathrm{km\,s^{-1}}}\right)^2.$$

Cette estimation de la masse galactique **porte seulement sur la masse intérieure à $R$**. L’hydrogène atomique n’en est qu’une composante, à côté notamment des étoiles. La masse numérique et le rapport à $M_{\mathrm{HI}}$ ne sont pas déterminables sans les lectures des figures 2 et 3.

## Bilan

La raie à 21 cm correspond à une transition **entre deux sous-niveaux d’un même fondamental électronique**. Dans un milieu optiquement mince, son flux intégré mesure $N_H/D^2$ ; sa distribution en fréquence mesure les vitesses projetées. Le flux conduit à la masse d’hydrogène neutre, tandis que la vitesse de rotation et le rayon conduisent à la masse dynamique : ce sont deux mesures physiquement distinctes.
