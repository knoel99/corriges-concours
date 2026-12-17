# Mines-Ponts PSI — Physique 1 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve « Au temps des Mayas » comporte 29 questions en deux parties indépendantes, à traiter en 3 h sans calculatrice. La première relie les retards des échos d'un escalier à leur sonogramme. La seconde cherche comment la lumière solaire atteint la Lune dans l'ombre de la Terre, puis pourquoi cette lumière est rougeâtre. Certaines figures ne sont conservées que par leurs axes ou leur légende dans l'extrait fourni ; on distingue ci-dessous les lectures manquantes des résultats calculables.

## Partie I — Écho de la grande pyramide de Chichén Itzá

### I.A. — Sonogramme

### Q1
#### Solution

La fréquence $f_1$ est l'abscisse du pic 1. Soient $L_1$ et $L_2$ les niveaux lus **au sommet** des deux pics. Comme il s'agit d'un spectre d'amplitude,

$$L_2-L_1=20\log_{10}\!\left(\frac{a_2}{a_1}\right).$$

Il vient donc

$$\boxed{a_2=100\times 10^{(L_2-L_1)/20}\ \mathrm{mV}.}$$

Les sommets des pics ne sont pas visibles dans l'extraction de la figure 3. Les graduations et les libellés « Pic 1 » et « Pic 2 » ne suffisent pas à mesurer $f_1$ et $L_2-L_1$.

### Q2
#### Solution

Soit $f_2$ la fréquence du pic 2, le plus élevé en fréquence des deux pics retenus. **Le seuil de Nyquist-Shannon est $f_{e,\min}=2f_2$** ; on prend en pratique $f_e>2f_2$. Si le pic 2 est l'harmonique de rang 2, ce seuil vaut $4f_1$. Sa valeur numérique nécessite l'abscisse du pic.

En revanche, la durée demandée est entièrement déterminée :

$$\boxed{T_a=\frac{1}{\Delta f}=10\ \mathrm{ms}.}$$

### Q3
#### Solution

Chaque spectre est calculé sur une fenêtre de durée $T_a$. Sa résolution est **$\Delta f=1/T_a$**, indépendamment de la durée totale $\tau$. Pour un pavage en rectangles entiers, il y a $\tau/T_a$ colonnes et $f_M/\Delta f$ lignes. Ainsi,

$$\boxed{N_{\mathrm{pixels}}=\frac{\tau}{T_a}\frac{f_M}{\Delta f}=\tau f_M.}$$

Avec les données et la fenêtre de Q2, cela donne **50 colonnes de 10 ms et 35 lignes de 100 Hz, soit 1 750 pixels**.

### Q4
#### Solution

Il faut de nombreuses fenêtres sur le temps d'évolution : $T_a\ll\tau_d$. Plus précisément, pour que le fondamental ne balaie pas plus d'une case fréquentielle durant une fenêtre, on demande

$$\left|\frac{\mathrm df'_1}{\mathrm dt}\right|T_a=\frac{f_1T_a}{\tau_d}\lesssim\Delta f,$$

soit **$\tau_d\gtrsim f_1T_a^2$** pour une trace fine. Sur l'intervalle demandé, la baisse totale $f_1/2$ doit elle-même être résoluble.

Sur les axes temps–fréquence, tracer deux **segments de droite** en reliant les points de chaque ligne du tableau. Le rapport $p=f_2/f_1$ est le rang de l'autre harmonique.

| Fréquence | $t=0$ | $t=\tau_d/4$ | $t=\tau_d/2$ |
|---|---:|---:|---:|
| Fondamental | $f_1$ | $3f_1/4$ | $f_1/2$ |
| Autre harmonique | $f_2$ | $3f_2/4$ | $f_2/2$ |

Pour $p=2$, le second segment descend de $2f_1$ à $f_1$.

### Q5
#### Solution

En notant $t_{\mathrm{début}}$ et $t_{\mathrm{fin}}$ les abscisses extrêmes de la trace du chant,

$$\boxed{\tau_q=t_{\mathrm{fin}}-t_{\mathrm{début}}.}$$

Les fréquences demandées sont les ordonnées des intersections des traces avec la verticale $t=140\ \mathrm{ms}$. Les harmoniques de rang $i$ vérifient **$f_{q,i}=i f_{q,1}$**. La figure 5 est réduite à sa légende : ni les deux dates, ni la fréquence fondamentale, ni les rangs effectivement visibles ne peuvent être mesurés.

### I.B. — Diffraction du son par une marche de l'escalier

### Q6
#### Solution

Notons $\psi$ l'onde incidente. La propagation sans déformation introduit le seul retard $d_n/c_s$, d'où

$$\boxed{\psi(S_n,t)=s\!\left(t-\frac{d_n}{c_s}\right).}$$

La diffraction multiplie ce signal par $\kappa$ et le retour ajoute le même retard. La contribution de l'arête $S_n$ en $S$ est donc

$$\boxed{\psi'_n(S,t)=\kappa\,s\!\left(t-\frac{2d_n}{c_s}\right).}$$

L'onde retour totale est la somme de ces contributions sur les arêtes.

### Q7
#### Solution

Pour $s_\omega(t)=s_m\cos(\omega t)$, la phase de l'onde de retour est, modulo $2\pi$,

$$\boxed{\varphi'_n(t)=\omega t-\frac{2\omega d_n}{c_s}.}$$

On a laissé le facteur réel $\kappa$ dans l'amplitude. S'il est négatif et qu'on impose une amplitude positive, il faut ajouter une phase $\pi$, commune à toutes les arêtes.

### I.C. — Superposition constructive en S

### Q8
#### Solution

Dans l'ordre de soustraction indiqué, les termes $\omega t$ s'éliminent :

$$\boxed{\Delta\varphi'_n=\varphi'_n(t)-\varphi'_{n+1}(t)=\frac{2\omega}{c_s}(d_{n+1}-d_n).}$$

### Q9
#### Solution

La superposition est constructive pour $\Delta\varphi'_n=2\pi m$. Avec $\omega=2\pi\nu$, on obtient

$$\boxed{\nu_m=\frac{m c_s}{2(d_{n+1}-d_n)},\qquad m=1,2,\ldots}$$

On retient les fréquences du domaine audible. La solution formelle $m=0$ ne représente pas un son.

### Q10
#### Solution

L'arête $S_n$ est à l'altitude $nb$ et à la distance horizontale $a+nb$ de $S$. Ainsi,

$$\boxed{d_n=\sqrt{(a+nb)^2+(nb)^2}.}$$

La différence des carrés est exacte :

$$d_{n+1}^2-d_n^2=2ab+2(2n+1)b^2.$$

En divisant par $d_{n+1}+d_n\simeq 2d_n$, il vient

$$d_{n+1}-d_n\simeq\frac{b[a+(2n+1)b]}{d_n}.$$

La fréquence fondamentale s'écrit donc $\nu_1\simeq c_s g(n)d_n/(2ab)$ avec

$$\boxed{g(n)=\frac{1}{1+(2n+1)b/a}.}$$

### Q11
#### Solution

L'abscisse extrême de la figure 7 se retrouve par le calcul : $Nb\simeq23{,}9\ \mathrm m$, d'où **$d_N\simeq50{,}0\ \mathrm m$** par Q10. Le début de l'écho correspond au bas de l'escalier, à $d_0=a$, et sa fin au sommet :

$$\begin{aligned}
t_1&=\frac{2a}{c_s}\simeq 0{,}118\ \mathrm s,\\
t_N&=\frac{2d_N}{c_s}\simeq 0{,}294\ \mathrm s.
\end{aligned}$$

**L'écho dure environ $0{,}177\ \mathrm s$, soit $0{,}18\ \mathrm s$.**

### Q12
#### Solution

Le coefficient $c_s/(2ab)$ vaut environ $32{,}3\ \mathrm{Hz\,m^{-1}}$. Pour la première paire, $g(0)d_0\simeq19{,}7\ \mathrm m$ ; pour la dernière, $g(N-1)d_{N-1}\simeq14{,}7\ \mathrm m$. D'où, aux extrémités de l'écho,

$$\boxed{\nu_1(t_1)\simeq 0{,}64\ \mathrm{kHz},\qquad \nu_1(t_N)\simeq 0{,}48\ \mathrm{kHz}.}$$

### Q13
#### Solution

On porte en abscisse le temps de retour $t\simeq2d_n/c_s$, en ordonnée $\nu_m=m\nu_1$, pour $1\le m\le4$. On peut interpoler la courbe à l'aide de $a+2nb=\sqrt{2d_n^2-a^2}$. Avec $d=c_st/2$, la prescription de tracé devient

$$\nu_m(t)\simeq\frac{m c_s}{2b}\frac{d}{\sqrt{2d^2-a^2}+b}.$$

Voici les points de tracé, en **kHz**. Chaque signe × marque une extrémité demandée.

| $t$ (ms) | Fondamental | Rang 2 | Rang 3 | Rang 4 |
|---:|---:|---:|---:|---:|
| 118 | × 0,64 | × 1,28 | × 1,92 | × 2,56 |
| 200 | 0,50 | 1,00 | 1,50 | 2,00 |
| 294 | × 0,48 | × 0,95 | × 1,43 | × 1,90 |

**Les quatre courbes décroissent, plus rapidement au début qu'à la fin.** Il n'y a pas de trace de l'écho avant $t_1$ ni après $t_N$ dans le modèle du clap bref.

### Q14
#### Solution

L'écho présente un faisceau d'harmoniques descendants pendant environ $0{,}18\ \mathrm s$. À $140\ \mathrm{ms}$ après le clap, Q13 donne $\nu_1\simeq0{,}56\ \mathrm{kHz}$. À repères temporels correspondants, il faut donc comparer $f_{q,1}$ à cette valeur, et $\tau_q$ à la durée de l'écho. **La ressemblance des formes ne suffirait pas à établir l'égalité des hauteurs.**

La mesure de Q5 manque pour décider si l'écart est négligeable. Si le jeune quetzal chante plus aigu que l'écho, un chant adulte plus grave et plus proche de $0{,}56\ \mathrm{kHz}$ réduirait l'écart ; l'âge seul ne fournit pas une fréquence.

## Partie II — Couleur de la Lune totalement éclipsée

### II.A. — Sources de lumière éclairant la Lune

### Q15
#### Solution

Une partie du disque encore directement éclairée, avec **assombrissement du bord avant** dans le mouvement relatif de la Lune, correspond à l'entrée, entre **1 et 2**. À la sortie, entre **3 et 4**, c'est le bord avant qui a déjà retrouvé la lumière. Un disque entièrement dans l'ombre correspond à la **totalité, entre 2 et 3**. Il faut orienter la photographie à l'aide du zénith et comparer ses parties claire et sombre au sens de parcours de la figure 8b. Le disque photographié n'étant pas visible dans l'extrait de la figure 9, l'intervalle particulier ne peut être choisi.

### Q16
#### Solution

Dans le modèle d'ouverture circulaire imposé, le rayon angulaire de la tache centrale est de l'ordre de $\lambda/(2R_T)$. À $\lambda\simeq500\ \mathrm{nm}$, en prenant le coefficient $1{,}22$ du premier minimum, on trouve

$$\begin{aligned}
\theta_d&\simeq1{,}22\frac{\lambda}{2R_T}\simeq 5\times10^{-14}\ \mathrm{rad},\\
a_d&\simeq r_L\theta_d\simeq 2\times10^{-5}\ \mathrm m.
\end{aligned}$$

Cette taille est un rayon ; prendre le diamètre ne change pas la conclusion. **Une tache de quelques dizaines de micromètres n'explique pas l'éclairage du disque lunaire**, de rayon $1{,}74\times10^6\ \mathrm m$. En l'absence d'atmosphère terrestre, subsistent notamment la lumière des étoiles et celle du Soleil réfléchie par les autres planètes.

### II.B. — Modèle d'atmosphère isotherme

### Q17
#### Solution

L'équilibre hydrostatique donne $\mathrm dp/\mathrm dZ=-\rho_a g$. La loi du gaz parfait, $p=\rho_a RT/M_a$, à température constante, conduit à

$$\frac{\mathrm d\rho_a}{\mathrm dZ}=-\frac{M_ag}{RT}\rho_a.$$

Ainsi,

$$\boxed{\rho_a(Z)=\rho_a(0)e^{-Z/H_c},\qquad H_c=\frac{RT}{M_ag}.}$$

Avec $T=293\ \mathrm K$ et $M_a=0{,}029\ \mathrm{kg\,mol^{-1}}$, on trouve **$H_c\simeq8{,}6\ \mathrm{km}$**.

### Q18
#### Solution

Au niveau de la mer, puis au sommet dans le modèle isotherme,

$$\begin{aligned}
\rho_a(0)&=\frac{p(0)M_a}{RT}\simeq1{,}19\ \mathrm{kg\,m^{-3}},\\
\rho_a(8\,848\ \mathrm m)&=\rho_a(0)e^{-8848/8570}\simeq0{,}42\ \mathrm{kg\,m^{-3}}.
\end{aligned}$$

La pression prédite est d'environ $356\ \mathrm{hPa}$, contre $321\ \mathrm{hPa}$ mesurés. En lisant la température sommitale comme $-23\ ^\circ\mathrm C$, soit $250\ \mathrm K$, la masse volumique issue des mesures vaut $pM_a/(RT)\simeq0{,}45\ \mathrm{kg\,m^{-3}}$. **Le modèle donne un bon ordre de grandeur de la densité, mais ne reproduit pas le refroidissement avec l'altitude.** Le signe de la température est perdu ou ambigu dans l'extrait : une lecture littérale $+23\ ^\circ\mathrm C$ donnerait $0{,}38\ \mathrm{kg\,m^{-3}}$, sans modifier la prédiction isotherme.

### II.C. — Onde électromagnétique incidente

### Q19
#### Solution

Avec $k=\omega/c$, les champs réels sont

$$\boxed{\mathbf E(x,t)=E_m\cos(\omega t-kx)\,\mathbf e_y,}$$

$$\boxed{\mathbf B(x,t)=\frac{E_m}{c}\cos(\omega t-kx)\,\mathbf e_z.}$$

En effet, $\mathbf B=\mathbf e_x\times\mathbf E/c$, d'où **$B_m=E_m/c$**. À date fixée, sur les mêmes axes, les courbes $E_y/E_m$ et $B_z/B_m$ sont deux cosinusoïdes **confondues** de période spatiale $\lambda=2\pi/k$ :

| $(x-ct)/\lambda$ | 0 | $1/4$ | $1/2$ | $3/4$ | 1 |
|---|---:|---:|---:|---:|---:|
| $E_y/E_m$ et $B_z/B_m$ | 1 | 0 | −1 | 0 | 1 |

### Q20
#### Solution

Le vecteur de Poynting vaut

$$\boxed{\mathbf R(x,t)=\frac{\mathbf E\times\mathbf B}{\mu_0}=\frac{E_m^2}{\mu_0c}\cos^2(\omega t-kx)\,\mathbf e_x.}$$

La moyenne temporelle du cosinus carré vaut $1/2$, donc $I_0=E_m^2/(2\mu_0c)$. Pour $I_0=10^3\ \mathrm{W\,m^{-2}}$,

$$\boxed{E_m=\sqrt{2\mu_0cI_0}\simeq8\times10^2\ \mathrm{V\,m^{-1}}.}$$

### II.D. — Transfert du rayonnement solaire à travers l'atmosphère terrestre

### Q21
#### Solution

La masse moyenne d'une molécule d'air est $M_a/N_A$, où $N_A$ est la constante d'Avogadro. Par conséquent,

$$\boxed{\eta_a(x)=\frac{N_A}{M_a}\rho_a(x).}$$

### Q22
#### Solution

Pour une tranche de section $A$ et d'épaisseur $\mathrm dx$, la puissance incidente moins la puissance transmise est celle qui est diffusée ou absorbée. Au premier ordre,

$$A[I(x)-I(x+\mathrm dx)]=A\,\mathrm dx\, [\eta_a(x)P_a+\eta_p(x)P_p].$$

En posant

$$\alpha(x)=k_a\left(\frac{\omega}{\omega_0}\right)^4\eta_a(x)+k_p\eta_p(x),$$

on obtient

$$\boxed{I(x+\mathrm dx)=I(x)[1-\alpha(x)\,\mathrm dx]+o(\mathrm dx).}$$

### Q23
#### Solution

L'équation $\mathrm dI/\mathrm dx=-\alpha(x)I(x)$ s'intègre en **$I(x)=I(0)\exp[-d_o(x)]$**, avec

$$\boxed{d_o(x)=k_a\left(\frac{\omega}{\omega_0}\right)^4\int_0^x\eta_a(\xi)\,\mathrm d\xi+k_p\int_0^x\eta_p(\xi)\,\mathrm d\xi.}$$

La densité optique est sans dimension et positive ou nulle.

### II.E. — Réfraction atmosphérique

### Q24
#### Solution

L'indice de l'air suit la masse volumique, qui décroît avec l'altitude. Un rayon oblique traverse donc des couches d'indices différents : **il se courbe vers les indices les plus élevés, c'est-à-dire vers les basses altitudes**. Un rayon normal aux couches ne change pas de direction.

### Q25
#### Solution

Puisque $r-r_0=u=Z-Z_0$, la factorisation de la différence des carrés donne

$$\boxed{\sqrt{\frac{r^2}{r_0^2}-1}=\frac{\sqrt{u(2R_T+Z+Z_0)}}{R_T+Z_0}\simeq\sqrt{\frac{2u}{R_T}}.}$$

À longueur d'onde fixée, $\varepsilon$ est constant. Les différentielles demandées sont

$$\boxed{\mathrm dn=\frac{\varepsilon}{\rho_a(0)}\,\mathrm d\rho_a,}$$

$$\boxed{\mathrm d\rho_a=-\frac{\rho_a(Z_0)}{H_c}e^{-u/H_c}\,\mathrm du.}$$

### Q26
#### Solution

Lorsque $n$ croît de $1$ à $n_0$, $u$ décroît de $+\infty$ à $0$. En inversant les bornes pour absorber le signe de $\mathrm dn/\mathrm du$, on trouve

$$\theta_d\simeq\frac{2\varepsilon}{H_c}e^{-Z_0/H_c}\sqrt{\frac{R_T}{2}}\int_0^\infty\frac{e^{-u/H_c}}{\sqrt{u}}\,\mathrm du.$$

Le changement de variable $v=u/H_c$ donne $\sqrt{\pi H_c}$ pour l'intégrale. D'où

$$\boxed{\theta_d(Z_0,\lambda)\simeq\varepsilon(\lambda)\Theta(Z_0),\qquad \Theta(Z_0)=\sqrt{\frac{2\pi R_T}{H_c}}\,e^{-Z_0/H_c}.}$$

La déviation décroît avec $Z_0$ : **elle est maximale pour $Z_m=0$**, rayon rasant le sol dans le modèle.

### Q27
#### Solution

Pour un même $Z_0$, seule varie la quantité $\varepsilon=a+(\lambda_r/\lambda)^2$, avec $\lambda_r=0{,}42\ \mathrm{nm}$. En prenant la déviation à $\lambda+\Delta\lambda$ moins celle à $\lambda$, on obtient dans le modèle

$$\Delta\theta_d\simeq\Theta(Z_0)\lambda_r^2\left[\frac{1}{(\lambda+\Delta\lambda)^2}-\frac{1}{\lambda^2}\right].$$

Au premier ordre en $\Delta\lambda/\lambda$,

$$\boxed{\Delta\theta_d\simeq-2\Theta(Z_0)\frac{\lambda_r^2}{\lambda^3}\Delta\lambda.}$$

Les grandes longueurs d'onde sont un peu **moins** déviées ; l'écart indiqué, de l'ordre de $0{,}25'$, est faible devant $70'$.

### Q28
#### Solution

Soit $A$ le point de passage près du bord supérieur de la Terre. Le schéma, non à l'échelle, représente un rayon incident sensiblement parallèle à l'axe :

```text
rayon axial → → → → A · · · · · · · parallèle à ST
                    │ ╲
                 RT │   ╲  rayon vers N
                    │     ↘
axe ST ──────────── T ───── N
```

La direction $AN$ est inclinée vers le bas d'environ $\theta_T=57'$. Les incidences solaires couvrant de $-\theta_S$ à $+\theta_S$ par rapport à l'axe, les déviations requises depuis ce bord vont de $\theta_T-\theta_S=41'$ à $\theta_T+\theta_S=73'$. **Oui, $N$ peut être éclairé** : l'intervalle accessible $[0,70']$ contient notamment $57'$, nécessaire pour la direction centrale. Il n'est pas nécessaire de pouvoir produire $73'$.

### II.F. — Prévision du spectre de la lumière reçue par la Lune

### Q29
#### Solution

Notons $S_\lambda$ l'éclairement spectral solaire hors atmosphère et $\mathcal T_\lambda=\exp[-d_o(\lambda)]$ la transmission vers $N$. Le spectre demandé a pour ordonnées

$$\boxed{S_{\lambda,N}=S_\lambda\mathcal T_\lambda.}$$

Par exemple, aux abscisses 400, 500, 600 et 700 nm, il faut reporter respectivement $S_{400}\mathcal T_{400}$, $S_{500}\mathcal T_{500}$, $S_{600}\mathcal T_{600}$ et $S_{700}\mathcal T_{700}$, en $\mathrm{W\,m^{-2}\,nm^{-1}}$. Les deux courbes de la figure 12 ne sont pas lisibles ; leurs seules graduations ne donnent pas les ordonnées numériques.

La perte par diffusion varie comme $\lambda^{-4}$ dans le coefficient d'extinction : le bleu est beaucoup plus atténué que le rouge. La perte par les poussières est non sélective dans ce modèle. **La Lune totalement éclipsée apparaît rougeâtre, souvent cuivrée.**

## Bilan

Pour l'escalier, c'est la **différence des temps d'aller-retour** qui fixe la hauteur du son, et non la durée totale de l'écho. Pour l'éclipse, deux fonctions de l'atmosphère sont à distinguer : **la réfraction fait parvenir la lumière dans l'ombre géométrique ; la diffusion sélective rougit la lumière transmise**.
