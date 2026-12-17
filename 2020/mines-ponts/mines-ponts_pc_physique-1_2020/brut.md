# Mines-Ponts PC — Physique 1 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve « Au temps des Mayas » comporte deux parties indépendantes, à traiter en trois heures sans calculatrice. La première relie le sonogramme de l'écho de la pyramide de Chichén Itzá aux temps de parcours du son entre les marches et l'auditeur. La seconde explique comment la lumière solaire atteint la Lune dans l'ombre de la Terre et pourquoi cette lumière est rougie. Les mesures graphiques dont les tracés ont disparu de l'extrait sont distinguées des valeurs calculables.

## Partie I — Écho de la grande pyramide de Chichén Itzá

### I.A — Sonogramme

### Q1
#### Solution

La fréquence $f_1$ est l'abscisse du pic 1, sur l'axe gradué en kHz. Soient $L_1$ et $L_2$ les niveaux lus **aux sommets** des deux pics. Pour un spectre d'amplitude, leur différence vaut $20\log_{10}(a_2/a_1)$. Ainsi :

$$\boxed{a_2=(100\,\mathrm{mV})\,10^{(L_2-L_1)/20}}$$

Les graduations et les mots « Pic 1 » et « Pic 2 » subsistent dans l'extrait, mais pas les sommets des raies. **Ni $f_1$ ni l'écart de niveaux ne peuvent y être mesurés de façon fiable.**

### Q2
#### Solution

Notons $f_2$ la fréquence du pic supérieur en fréquence. Le seuil de Nyquist-Shannon est

$$\boxed{f_{e,\min}=2f_2}$$

soit $4f_1$ si le second pic est l'harmonique de rang 2. On échantillonne en pratique au-dessus du seuil. Sa valeur numérique nécessite l'abscisse du pic 2 de la figure 3. En revanche, $\Delta f=1/T_a$ donne directement :

$$\boxed{T_a=\frac{1}{100\,\mathrm{Hz}}=10\,\mathrm{ms}}$$

### Q3
#### Solution

Chaque spectre est calculé sur **une fenêtre $T_a$** : sa résolution est $\Delta f=1/T_a$, indépendamment de la durée totale $\tau$. Le sonogramme compte $\tau/T_a$ colonnes et $f_M/\Delta f$ bandes de fréquence, à un arrondi de bord près. Le nombre de rectangles est donc :

$$\boxed{N_{\mathrm{pix}}=f_M\tau}$$

Ici, il y a $50$ colonnes et $35$ bandes, soit **1 750 pixels**.

### Q4
#### Solution

Il faut disposer de nombreuses fenêtres au cours de l'évolution, donc $T_a\ll\tau_d$. Pour que la raie du fondamental reste localisée à une case fréquentielle près, son déplacement pendant une fenêtre doit en outre satisfaire

$$\frac{f_1T_a}{\tau_d}\lesssim\Delta f,$$

soit $\tau_d\gtrsim f_1T_a^2$. Le sonogramme idéal est formé de **deux segments décroissants**. Au rang $j$, l'ordonnée est $jf_1(1-t/\tau_d)$. Voici les points à joindre pour les rangs 1 et 2 :

| Raie | $t=0$ | $t=\tau_d/2$ |
|---|---:|---:|
| Fondamental | $f_1$ | $f_1/2$ |
| Harmonique 2 | $2f_1$ | $f_1$ |

Plus généralement, si le pic supérieur a pour rang $p=f_2/f_1$, ses deux ordonnées sont $f_2$ et $f_2/2$.

### Q5
#### Solution

Si $t_{\mathrm{déb}}$ et $t_{\mathrm{fin}}$ délimitent les traces du chant, alors $\tau_q=t_{\mathrm{fin}}-t_{\mathrm{déb}}$. Sur la verticale $t=140\,\mathrm{ms}$, on lit l'ordonnée du fondamental, puis celles des harmoniques visibles :

$$\boxed{f_{q,i}=i f_{q,1}}$$

La figure 5 n'est conservée que par sa légende : **la durée, la fréquence de base et les rangs effectivement visibles ne sont pas mesurables dans l'extrait**.

### I.B — Diffraction du son par une marche de l'escalier

### Q6
#### Solution

La propagation sans déformation introduit un retard $d_n/c_s$ à l'aller :

$$\boxed{\psi(S_n,t)=s(t-d_n/c_s)}$$

La diffraction multiplie l'onde par $\kappa$, puis le retour introduit le même retard. La contribution de $S_n$ au signal reçu en $S$ est donc

$$\boxed{\psi'_n(S,t)=\kappa\,s(t-2d_n/c_s)}$$

### Q7
#### Solution

Pour $s_\omega(t)=s_m\cos(\omega t)$, l'onde de retour est $\kappa s_m\cos[\omega(t-2d_n/c_s)]$. Sa phase, en laissant le signe éventuel de $\kappa$ dans l'amplitude, est

$$\boxed{\phi'_n(t)=\omega t-\frac{2\omega d_n}{c_s}\pmod{2\pi}}$$

### I.C — Superposition constructive en S

### Q8
#### Solution

Dans l'ordre de soustraction demandé, la phase temporelle commune s'élimine :

$$\boxed{\Delta\phi'_n=\phi'_n(t)-\phi'_{n+1}(t)=\frac{2\omega}{c_s}(d_{n+1}-d_n)}$$

### Q9
#### Solution

Les retours sont en phase si $\Delta\phi'_n=2\pi m$. Avec $\omega=2\pi\nu$, cela sélectionne les fréquences

$$\boxed{\nu_m=\frac{m c_s}{2(d_{n+1}-d_n)}}$$

On retient les entiers $m\geq 1$ donnant une fréquence audible ; $m=0$ ne correspond pas à un son.

### Q10
#### Solution

Depuis $S$, les projections horizontale et verticale de $\overrightarrow{SS_n}$ valent $a+nb$ et $nb$. D'où

$$\boxed{d_n=\sqrt{(a+nb)^2+(nb)^2}}$$

En développant les carrés aux indices $n+1$ et $n$, on obtient exactement

$$\boxed{d_{n+1}^2-d_n^2=2b[a+(2n+1)b]}$$

On divise par $d_{n+1}+d_n\simeq2d_n$ pour obtenir $d_{n+1}-d_n$, puis on applique Q9 au rang 1. Il vient $\nu_1\simeq[c_s/(2ab)]g(n)d_n$, avec

$$\boxed{g(n)=\frac{a}{a+(2n+1)b}}$$

### Q11
#### Solution

L'abscisse de l'extrémité droite de la figure 7 se retrouve par Q10 : $Nb\simeq23{,}9\,\mathrm m$, d'où **$d_N\simeq50{,}0\,\mathrm m$**. Le premier retour vient du pied $S_0$, le dernier du sommet $S_N$. Les dates, comptées depuis le clap, sont

$$\begin{aligned}
t_1&=\frac{2a}{c_s}\simeq118\,\mathrm{ms},\\
t_N&=\frac{2d_N}{c_s}\simeq294\,\mathrm{ms}.
\end{aligned}$$

**L'écho dure environ $0{,}177\,\mathrm s$.** Compter le premier retour depuis $S_1$ plutôt que $S_0$ décalerait le début d'environ $1{,}6\,\mathrm{ms}$.

### Q12
#### Solution

La première paire est $(S_0,S_1)$, la dernière $(S_{N-1},S_N)$. Par Q10, les ordonnées $g(n)d_n$ correspondantes valent environ $19{,}7\,\mathrm m$ et $14{,}7\,\mathrm m$. En les multipliant par $c_s/(2ab)\simeq32{,}3\,\mathrm{Hz\,m^{-1}}$, on obtient :

$$\boxed{\nu_1(t_1)\simeq0{,}64\,\mathrm{kHz}}$$

$$\boxed{\nu_1(t_N)\simeq0{,}48\,\mathrm{kHz}}$$

### Q13
#### Solution

Pour chaque paire, on place les quatre ordonnées $\nu_m=m\nu_1$, pour $1\leq m\leq4$, au temps du retour correspondant. Voici le tracé par points, **fréquences en kHz**, avec les extrémités marquées d'une croix :

| Rang | $t_1\simeq118\,\mathrm{ms}$ | $171\,\mathrm{ms}$ | $230\,\mathrm{ms}$ | $t_N\simeq294\,\mathrm{ms}$ |
|---|---:|---:|---:|---:|
| 1 | $\times\,0{,}64$ | 0,52 | 0,49 | $\times\,0{,}48$ |
| 2 | $\times\,1{,}28$ | 1,04 | 0,98 | $\times\,0{,}95$ |
| 3 | $\times\,1{,}91$ | 1,56 | 1,46 | $\times\,1{,}43$ |
| 4 | $\times\,2{,}55$ | 2,08 | 1,95 | $\times\,1{,}90$ |

Les colonnes intermédiaires correspondent à $n=30$ et $n=60$. Relier les points de chaque rang par une **courbe décroissante, plus pentue au début qu'à la fin**. Il n'y a pas de trace de l'écho avant $t_1$.

### Q14
#### Solution

Le modèle produit un son d'environ $0{,}18\,\mathrm s$, à bandes harmoniques glissant ensemble vers le grave. C'est cette allure, et non une fréquence unique, qu'il faut comparer à celle du chant. Pour juger l'écart de hauteur, il faut confronter les **fondamentaux**, celui de l'écho étant entre $0{,}48$ et $0{,}64\,\mathrm{kHz}$.

Sans la figure 5, **on ne peut pas déclarer l'écart fréquentiel négligeable ni le chiffrer**. Si le jeune quetzal chante plus aigu que l'écho, un chant adulte plus grave, comme on peut s'y attendre d'un oiseau plus grand, pourrait réduire l'écart. Ce rapprochement n'est pas une mesure du chant adulte.

## Partie II — Couleur de la Lune totalement éclipsée

### II.A — Sources de lumière éclairant la Lune

### Q15
#### Solution

Un disque entièrement dans l'ombre correspond à l'intervalle **2–3**. Si une partie du disque reçoit encore le Soleil direct, le limbe resté clair est à l'arrière du mouvement lunaire lors de l'entrée (**1–2**), à l'avant lors de la sortie (**3–4**). Il faut orienter la photographie et comparer le côté éclairé au sens de parcours de la figure 8b.

**La photographie n'est pas visible dans l'extrait.** Sa date identifie l'éclipse, pas la phase à laquelle le cliché a été pris.

### Q16
#### Solution

Pour le diamètre $D=2R_T$ et une longueur d'onde visible $\lambda\simeq 5\times10^{-7}\,\mathrm m$, l'angle caractéristique de diffraction est de l'ordre de $\lambda/D$, soit **$4\times10^{-14}\,\mathrm{rad}$**. Dans le plan de la Lune, le rayon caractéristique est

$$\boxed{a_d\sim r_L\theta_d\sim 2\times10^{-5}\,\mathrm m}$$

Même le diamètre de la tache n'est que de quelques dizaines de micromètres, contre $2R_L\simeq3{,}5\times10^6\,\mathrm m$ pour la Lune. **La diffraction ainsi modélisée n'explique pas l'éclairement du disque.** Les autres étoiles et la lumière solaire réfléchie par d'autres planètes constituent des sources possibles, mais très faibles.

### II.B — Modèle d'atmosphère isotherme

### Q17
#### Solution

L'équilibre hydrostatique impose $dP/dZ=-\rho_a g$. La loi des gaz parfaits donne $P=\rho_a RT/M_a$. À température constante, on obtient $d\rho_a/dZ=-\rho_a/H_c$, avec

$$\boxed{H_c=\frac{RT}{M_a g}\simeq8{,}6\,\mathrm{km}}$$

On a utilisé $T\simeq293\,\mathrm K$ et $M_a=0{,}029\,\mathrm{kg\,mol^{-1}}$. L'intégration donne

$$\boxed{\rho_a(Z)=\rho_a(0)e^{-Z/H_c}}$$

### Q18
#### Solution

Au niveau de la mer, $\rho_a(0)=P(0)M_a/(RT)\simeq1{,}19\,\mathrm{kg\,m^{-3}}$. À $Z_E=8\,848\,\mathrm m$, le modèle donne

$$\boxed{\rho_a(Z_E)=\rho_a(0)e^{-Z_E/H_c}\simeq0{,}42\,\mathrm{kg\,m^{-3}}}$$

Il prédit de même $P(Z_E)\simeq356\,\mathrm{hPa}$, contre $321\,\mathrm{hPa}$ mesurés. Pour une température au sommet de $-23\,^\circ\mathrm C$ (signe moins vraisemblablement perdu dans l'extraction), la masse volumique tirée des mesures est d'environ $0{,}45\,\mathrm{kg\,m^{-3}}$. **L'ordre de grandeur est bon, mais l'hypothèse d'une température uniforme de $20\,^\circ\mathrm C$ ne décrit pas l'atmosphère réelle.** Une lecture littérale à $+23\,^\circ\mathrm C$ donnerait $0{,}38\,\mathrm{kg\,m^{-3}}$.

### II.C — Onde électromagnétique incidente

### Q19
#### Solution

Avec $k=\omega/c$, la phase $\varphi=\omega t-kx$ traduit la propagation vers les $x$ croissants. La relation $\mathbf B=\mathbf e_x\times\mathbf E/c$ fixe le sens et l'amplitude du champ magnétique :

$$\boxed{\mathbf E(x,t)=E_m\cos\varphi\,\mathbf e_y}$$

$$\boxed{\mathbf B(x,t)=\frac{E_m}{c}\cos\varphi\,\mathbf e_z}$$

Ainsi $B_m=E_m/c$. Sur le même graphique, les composantes normalisées $E_y/E_m$ et $B_z/B_m$ tracent **la même cosinusoïde**, de période spatiale $\lambda=2\pi/k$ :

| $x-ct$ | $0$ | $\lambda/4$ | $\lambda/2$ | $3\lambda/4$ | $\lambda$ |
|---|---:|---:|---:|---:|---:|
| $E_y/E_m$ et $B_z/B_m$ | 1 | 0 | −1 | 0 | 1 |

### Q20
#### Solution

Le vecteur de Poynting est le produit vectoriel $\mathbf E\times\mathbf B/\mu_0$, d'où

$$\boxed{\mathbf R(x,t)=\frac{E_m^2}{\mu_0c}\cos^2(\omega t-kx)\,\mathbf e_x}$$

Sa norme moyenne vaut $I_0=E_m^2/(2\mu_0c)$. Pour $I_0=10^3\,\mathrm{W\,m^{-2}}$, il vient

$$\boxed{E_m=\sqrt{2\mu_0cI_0}\simeq8\times10^2\,\mathrm{V\,m^{-1}}}$$

L'ordre de grandeur est $10^3\,\mathrm{V\,m^{-1}}$.

### II.D — Transfert du rayonnement solaire à travers l'atmosphère terrestre

### Q21
#### Solution

La masse moyenne d'une molécule d'air est $M_a/N_A$, où $N_A$ est la constante d'Avogadro. Ainsi,

$$\boxed{\eta_a(x)=\frac{N_A}{M_a}\rho_a(x)}$$

### Q22
#### Solution

Pour une tranche de section $A$ et d'épaisseur $dx$, la puissance perdue par le faisceau vaut $(\eta_a P_a+\eta_p P_p)A\,dx$. Elle est égale à $A[I(x)-I(x+dx)]$ au premier ordre. Posons

$$\alpha_\omega(x)=k_a\left(\frac{\omega}{\omega_0}\right)^4\eta_a(x)+k_p\eta_p(x).$$

Le bilan donne

$$\boxed{I(x+dx)=I(x)[1-\alpha_\omega(x)\,dx]+o(dx)}$$

### Q23
#### Solution

La relation $dI/dx=-\alpha_\omega I$ s'intègre avec la condition initiale $I(0)$. On obtient $I(x)=I(0)e^{-d_o(x)}$, où

$$\boxed{d_o(x)=k_a\left(\frac{\omega}{\omega_0}\right)^4\int_0^x\eta_a(\xi)\,d\xi+k_p\int_0^x\eta_p(\xi)\,d\xi}$$

Cette densité optique est positive ou nulle et sans dimension.

### II.E — Réfraction atmosphérique

### Q24
#### Solution

À longueur d'onde fixée, **l'indice décroît avec l'altitude**, comme la masse volumique dont dépend $n-1$. En traversant obliquement les couches d'air d'indices différents, le rayon change de direction et se courbe vers les couches de plus fort indice, du côté de la Terre.

### Q25
#### Solution

Avec $r=r_0+u$, on a $r^2-r_0^2=u(2r_0+u)$. Comme $u\ll R_T$ et $r_0\simeq R_T$,

$$\boxed{\sqrt{\frac{r^2}{r_0^2}-1}\simeq\sqrt{\frac{2u}{R_T}}}$$

À longueur d'onde fixée, $\varepsilon$ est constant et la loi d'indice donne

$$\boxed{dn=\frac{\varepsilon}{\rho_a(0)}\,d\rho_a}$$

Enfin, $\rho_a(Z)=\rho_a(Z_0)e^{-u/H_c}$, d'où

$$\boxed{d\rho_a=-\frac{\rho_a(Z_0)}{H_c}e^{-u/H_c}\,du}$$

### Q26
#### Solution

Les bornes $n=1$ et $n=n_0$ correspondent respectivement à $u=+\infty$ et $u=0$. L'inversion des bornes compense le signe moins de $dn/du$. Après substitution dans l'intégrale de déviation,

$$\theta_d\simeq\frac{2\varepsilon}{H_c}e^{-Z_0/H_c}\sqrt{\frac{R_T}{2}}\int_0^\infty e^{-u/H_c}\frac{du}{\sqrt u}.$$

En posant $v=u/H_c$, l'intégrale vaut $\sqrt{\pi H_c}$. Ainsi $\theta_d\simeq\Theta(Z_0)\varepsilon$, avec

$$\boxed{\Theta(Z_0)=\sqrt{\frac{2\pi R_T}{H_c}}\,e^{-Z_0/H_c}}$$

Cette fonction décroît : la déviation maximale est celle du **rayon rasant le sol, $Z_m=0$**.

### Q27
#### Solution

Notons $\lambda_r=0{,}42\,\mathrm{nm}$ la longueur figurant dans $\varepsilon=a+(\lambda_r/\lambda)^2$. À $Z_0$ fixé, l'écart entre les déviations à $\lambda+\Delta\lambda$ et à $\lambda$ est

$$\boxed{\Delta\theta_d\simeq\Theta(Z_0)\lambda_r^2\left[\frac{1}{(\lambda+\Delta\lambda)^2}-\frac{1}{\lambda^2}\right]}$$

Au premier ordre en $\Delta\lambda/\lambda$, il vient

$$\boxed{\Delta\theta_d\simeq-2\Theta(Z_0)\frac{\lambda_r^2}{\lambda^3}\Delta\lambda}$$

Les grandes longueurs d'onde sont un peu moins déviées. L'estimation fournie, $0{,}25'$ en valeur absolue, est très petite devant $70'$.

### Q28
#### Solution

Soit $P$ un point voisin du bord terrestre supérieur, dans le plan de la figure. Les angles ne sont pas à l'échelle :

```text
du bord solaire supérieur  ↘
du centre solaire  → → → → P · · · · · → parallèle à ST
                           │ ╲
                           │   ╲ rayon vers N
axe ST  ────────────────── T ──── N
```

La direction $PN$ plonge d'environ $\theta_T=57'$ par rapport à l'axe. Un rayon incident du bord solaire supérieur plonge déjà de $\theta_S=16'$ et ne demande qu'une déviation de $41'$. Pour le centre solaire il faut environ $57'$ ; pour le bord opposé, $73'$.

**Oui : la plage disponible, de $0'$ à $70'$, comprend $41'$ et $57'$.** Il suffit qu'une partie des rayons puisse atteindre $N$ ; il n'est pas nécessaire d'atteindre $73'$ de ce côté de la Terre.

### II.F — Prévision du spectre de la lumière reçue par la Lune

### Q29
#### Solution

À chaque longueur d'onde, on multiplie l'éclairement spectral solaire $S_\lambda$ (figure 12, à gauche) par la transmission $\mathcal T_\lambda=e^{-d_o}$ (à droite) :

$$\boxed{S_{\lambda,N}=S_\lambda\mathcal T_\lambda}$$

Par exemple, aux abscisses $400$, $500$, $600$ et $700\,\mathrm{nm}$, on reporte respectivement $S_{400}\mathcal T_{400}$, $S_{500}\mathcal T_{500}$, $S_{600}\mathcal T_{600}$ et $S_{700}\mathcal T_{700}$, en $\mathrm{W\,m^{-2}\,nm^{-1}}$. **Les deux courbes manquent dans l'extrait : leurs graduations seules ne donnent pas les ordonnées numériques.**

La densité optique moléculaire varie en $\lambda^{-4}$ : le bleu est bien plus diffusé hors du faisceau que le rouge. Les poussières ajoutent une atténuation non sélective. La lumière réfractée qui éclaire la Lune est donc enrichie en rouge : **la Lune en totalité présente une teinte rouge orangé, cuivrée**.

## Bilan

L'intervalle entre les retours de deux marches successives fixe la période du fondamental de l'écho. Il augmente au cours de la réception : le son descend vers le grave, sans que cette ressemblance avec un chant établisse une intention architecturale. Pour l'éclipse, deux effets distincts sont nécessaires : **la réfraction explique le trajet jusqu'à la Lune ; la diffusion sélective explique le rougissement**.
