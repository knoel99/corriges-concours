# Mines-Ponts MP — Physique 2 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c55af7f8678defa2e3ad0e58f6ba6a5e95793ba4#diff-b10088ec60f88fd628aeb2113952df4ceb87b689d1c803757df51899fd49f6d4) |

## Présentation du sujet

L'épreuve, d'une durée de 3 h sans calculatrice, comporte 23 questions. Après une estimation de la masse du marteau de Thor, on étudie le spectre de la naine blanche Lawd 21, son équilibre gravitationnel et la possibilité d'un réseau cristallin de noyaux de carbone. Deux figures fournissent des données à lire : le spectre de la figure 2 (positions des raies, maximum de l'ajustement de Planck) et les largeurs à mi-hauteur de la figure 3. Ces lectures graphiques sont signalées comme telles, par opposition aux valeurs calculées.

## Partie I — Le marteau

### Q1
#### Solution

On attribue au matériau la masse volumique moyenne de l'étoile et on néglige le manche. Avec $R_\star=10^7\,\mathrm m$, cette masse volumique vaut
$$\rho_\star=\frac{3M_\star}{4\pi R_\star^3}\simeq 2\times10^8\,\mathrm{kg\,m^{-3}}.$$

En notant $V_m=(0{,}15\,\mathrm m)^2(0{,}21\,\mathrm m)$ le volume de la tête, on obtient
$$\boxed{m=\frac{3M_\star V_m}{4\pi R_\star^3}\simeq 1\times10^6\,\mathrm{kg}}.$$

### Q2
#### Solution

Pour un personnage de taille humaine, une descente du centre de masse de $H\sim1\,\mathrm m$ est plausible. Avec $g\simeq10\,\mathrm{m\,s^{-2}}$,
$$\boxed{\Delta E_p=-mgH\sim-10^7\,\mathrm J}.$$

**L'énergie libérée par la seule pesanteur est de l'ordre de dix fois l'énergie du bâton de dynamite** pris comme référence. Ce n'est pas nécessairement l'énergie effectivement transmise au rocher.

## Partie II — Analyse du spectre de l'étoile naine

### Q3
#### Solution

On note $E_0=13{,}6\,\mathrm{eV}$ l'énergie de liaison positive, de sorte que $E_n=-E_0/n^2$. Pour une émission $n\to1$, l'énergie du photon est $E_n-E_1=E_0(1-1/n^2)$. D'où
$$\boxed{\lambda_n=\lambda_\infty\frac{n^2}{n^2-1}},$$
où la limite de série vaut
$$\lambda_\infty=\frac{hc}{E_0}\simeq9\times10^1\,\mathrm{nm}.$$

Les premières longueurs d'onde sont respectivement $4/3$, $9/8$, $16/15$ et $25/24$ fois $\lambda_\infty$, soit environ $121$, $102$, $97$ et $95\,\mathrm{nm}$ pour Ly$\alpha$, Ly$\beta$, Ly$\gamma$ et Ly$\delta$. **Les raies prévues se situent donc vers $10^{-7}\,\mathrm m$, dans l'ultraviolet lointain**, conformément au domaine indiqué.

Lecture sur les figures : les deux raies détaillées sur la figure 3 sont centrées vers $102{,}58\,\mathrm{nm}$ et $97{,}26\,\mathrm{nm}$, ce qui correspond à Ly$\beta$ et Ly$\gamma$ ; Ly$\delta$ est annotée sur la figure 2 entre $92$ et $96\,\mathrm{nm}$. Ly$\alpha$ ($\simeq121\,\mathrm{nm}$) sort de la fenêtre tracée, qui s'arrête vers $118\,\mathrm{nm}$. L'affirmation est donc vraisemblable.

### Q4
#### Solution

Les niveaux $E_n=-E_0/n^2$ se resserrent vers l'énergie d'ionisation $E=0$ quand $n$ augmente : les photons de Lyman, d'énergie $E_0(1-1/n^2)$, s'accumulent vers $E_0$, donc les raies vers la limite de série $\lambda_\infty$. Précisément, $\lambda_n=\lambda_\infty[1+1/(n^2-1)]$ et la fonction $x\mapsto1/(x^2-1)$ est décroissante et convexe pour $x>1$ : **les raies se resserrent du côté des courtes longueurs d'onde, vers $\lambda_\infty$**.

Pour le triplet de l'énoncé, Ly$\beta$ ($n=3$), Ly$\gamma$ ($n=4$) et Ly$\delta$ ($n=5$) :
$$\begin{aligned}\lambda_\beta-\lambda_\gamma&=\frac{7}{120}\lambda_\infty\simeq5\,\mathrm{nm},\\ \lambda_\gamma-\lambda_\delta&=\frac{3}{120}\lambda_\infty\simeq2\,\mathrm{nm}.\end{aligned}$$

**Ly$\delta$ est donc plus proche de Ly$\gamma$ que Ly$\gamma$ ne l'est de Ly$\beta$.** Entre Ly$\alpha$ et Ly$\beta$, l'écart est d'environ $2\times10^1\,\mathrm{nm}$. Cette propriété ne dépend pas de l'intensité des raies.

### Q5
#### Solution

L'agitation thermique des atomes d'hydrogène entraîne un **élargissement Doppler**. Au premier ordre en $v_\parallel/c$, le décalage relatif est $v_\parallel/c$ pour une vitesse de récession $v_\parallel$. Dans le référentiel du gaz, cette composante a une moyenne nulle et une variance $k_BT/m_{\mathrm H}$, avec $m_{\mathrm H}\simeq m_p$. Pour un profil dominé par cet effet, gaussien comme l'ajustement de la figure 3, l'écart-type en longueur d'onde est donc
$$\frac{\sigma_\lambda}{\lambda_0}=\sqrt{\frac{k_BT}{m_{\mathrm H}c^2}}.$$

La largeur $\delta\lambda$ de la figure 3 est la **largeur totale à mi-hauteur** de la gaussienne ajustée (flèches), soit $2\sqrt{2\ln2}\,\sigma_\lambda$. Avec $\lambda\simeq\lambda_0$ :
$$\boxed{\frac{\delta\lambda}{\lambda}=2\sqrt{2\ln2}\sqrt{\frac{k_BT}{m_{\mathrm H}c^2}}}$$
$$\boxed{T=\frac{m_{\mathrm H}c^2}{8\ln2\,k_B}\left(\frac{\delta\lambda}{\lambda}\right)^2}.$$

La température ainsi sondée est celle du gaz qui forme la raie. Application, avec les largeurs lues sur la figure 3 : $\delta\lambda\simeq0{,}036\,\mathrm{nm}$ pour $\lambda\simeq102{,}58\,\mathrm{nm}$ et $0{,}034\,\mathrm{nm}$ pour $97{,}26\,\mathrm{nm}$, soit dans les deux cas $\delta\lambda/\lambda\simeq3{,}5\times10^{-4}$ et $T\simeq2\times10^5\,\mathrm K$. Cet ordre de grandeur dépasse la température du continu trouvée en Q9 : l'effet thermique n'est pas la seule cause d'élargissement, ou les raies se forment dans une couche plus chaude.

### Q6
#### Solution

Posons $\kappa=e^2/(4\pi\varepsilon_0)$. Dans le modèle à noyau fixe, la force de Coulomb impose $m_ev^2=\kappa/r$. La quantification $m_evr=n\hbar$ donne alors
$$r_n=\frac{n^2\hbar^2}{m_e\kappa}.$$

Avec une énergie potentielle nulle à l'infini, l'énergie mécanique est $m_ev^2/2-\kappa/r_n=-\kappa/(2r_n)$. Par identification avec $-E_0/n^2$,
$$\boxed{E_0=\frac{m_e e^4}{2(4\pi\varepsilon_0)^2\hbar^2}}.$$

L'énergie **signée** du fondamental est l'opposée de cette expression.

### Q7
#### Solution

À $T$ fixée, $x=hc/(\lambda k_BT)$ est une bijection de $\mathbb R_+^*$ sur lui-même, de dérivée $-x/\lambda$ non nulle. Annuler la dérivée de $u$ par rapport à $x$ ou à $\lambda$ revient donc au même. À un facteur positif indépendant de $x$ près, $u$ est la fonction $x^5/(e^x-1)$. Sa dérivée logarithmique est
$$\frac{1}{u}\frac{\mathrm du}{\mathrm dx}=\frac5x-\frac{e^x}{e^x-1}.$$

L'équation cherchée est
$$\boxed{x=5(1-e^{-x}),\qquad x>0}.$$

### Q8
#### Solution

La fonction $g(x)=5(1-e^{-x})-x$ est strictement concave, nulle en zéro, positive en 4 et négative en 5. Son unique zéro strictement positif est donc entre 4 et 5. Il correspond au maximum, puisque $u$ est positive et tend vers zéro aux deux extrémités du domaine.

Négliger $e^{-x}$ devant 1 donne $x_{\max}\simeq5$, ce qui est cohérent puisque $e^{-5}<10^{-2}$. Il vient
$$\boxed{\lambda_{\max}T\simeq\frac{hc}{5k_B}\simeq3\times10^{-3}\,\mathrm{m\,K}}.$$

### Q9
#### Solution

Il faut lire l'abscisse du maximum de **l'ajustement continu de Planck** de la figure 2, et non celle d'une raie. Le sommet de la courbe d'ajustement se situe vers $\lambda_{\max}\simeq108\,\mathrm{nm}$ (lecture graphique). La loi de Wien donne $T_s=(3\,\mathrm{mm\,K})/\lambda_{\max}$, d'où
$$\boxed{T_s\simeq\frac{3\times10^{-3}}{1{,}08\times10^{-7}}\simeq3\times10^4\,\mathrm K}.$$

Cette température est cohérente avec un maximum dans l'ultraviolet lointain.

## Partie III — Estimation du rayon de la naine blanche

### Q10
#### Solution

Pour une estimation thermique, on compare $k_BT_s$ aux énergies d'ionisation. Le premier seuil correspond à $E_{i1}/k_B\simeq10^5\,\mathrm K$. Avec $T_s\simeq3\times10^4\,\mathrm K$ (Q9), $k_BT_s\simeq4\times10^{-19}\,\mathrm J\simeq3\,\mathrm{eV}$ ; même l'énergie cinétique moyenne $3k_BT_s/2\simeq4\,\mathrm{eV}$ est inférieure à $11\,\mathrm{eV}$. **Le critère sommaire de l'agitation moyenne donne du carbone atomique, de degré d'ionisation 0.**

Il faut distinguer la **photoionisation** : un photon d'énergie comprise entre $E_{i1}$ inclus et $E_{i2}$ exclu peut produire $\mathrm{C}^+$, mais pas arracher un deuxième électron à cet ion. C'est le cas des photons de Lyman issus de $n\ge3$, d'énergie $12{,}1$ à $13{,}6\,\mathrm{eV}$ ; les photons du maximum du continu, d'énergie $hc/\lambda_{\max}\simeq11\,\mathrm{eV}$, sont au voisinage du premier seuil. Une ionisation simple est donc possible par irradiation. Les seuils et la seule valeur de $T_s$ ne fixent pas les proportions réelles d'atomes et d'ions en surface.

Au cœur, $T_c\simeq10^7\,\mathrm K$ (donnée de Q23) donne $k_BT_c\simeq9\times10^2\,\mathrm{eV}>E_{i6}\simeq490\,\mathrm{eV}$ : le carbone y est entièrement ionisé, comme l'admet Q11.

### Q11
#### Solution

Un noyau de carbone 12 a pour masse $12m_p$ dans l'approximation du sujet. En négligeant la masse des électrons, on compte $M_\star/(12m_p)$ noyaux. Chacun fournit six électrons :
$$\boxed{N_e=\frac{M_\star}{2m_p}}.$$

### Q12
#### Solution

$\hbar$ a pour dimension celle d'une action. On a donc $[\hbar^2/m_e]=\mathrm{kg\,m^4\,s^{-2}}$ en unités SI. Le facteur $(3N_e/V_\star)^{5/3}$ est en $\mathrm{m^{-5}}$. Par produit,
$$\boxed{[P_e]=\mathrm{kg\,m^{-1}\,s^{-2}}=\mathrm{Pa}}.$$

### Q13
#### Solution

Soit $\hat{\mathbf r}_{12}$ le vecteur unitaire dirigé de la masse 1 vers la masse 2. La force exercée sur 2 par 1 est attractive :
$$\boxed{\vec F_{1\to2}=-\frac{Gm_1m_2}{r^2}\hat{\mathbf r}_{12}}.$$

De $F_r=-\mathrm dE_p/\mathrm dr$ et $E_p(\infty)=0$, on déduit
$$\boxed{E_p(r)=-\frac{Gm_1m_2}{r}}.$$

### Q14
#### Solution

À masse fixée, l'énergie de liaison gravitationnelle signée est $E_g=-3GM_\star^2/(5R_\star)$. Le travail de la gravitation est $\delta W_g=-\mathrm dE_g$. Définissons la pression de compression **positive** par $\delta W_g=-P_{\rm grav}\,\mathrm dV_\star$. Comme $\mathrm dV_\star=4\pi R_\star^2\,\mathrm dR_\star$,
$$\boxed{P_{\rm grav}=\frac{\mathrm dE_g}{\mathrm dV_\star}=\frac{3GM_\star^2}{20\pi R_\star^4}}.$$

La pression algébrique de la gravitation, comptée positivement vers l'expansion, est $-P_{\rm grav}$.

### Q15
#### Solution

En remplaçant $N_e$ et $V_\star$ dans la pression de Fowler, on obtient
$$P_e=\frac{\pi^{4/3}\hbar^2}{15m_e}\left(\frac{9M_\star}{8\pi m_p}\right)^{5/3}\frac{1}{R_\star^5}.$$

À l'équilibre, $P_e=P_{\rm grav}$. La simplification des puissances de $R_\star$ et de $M_\star$ donne
$$\boxed{R_\star=\frac{(9\pi)^{2/3}}{8}\frac{\hbar^2}{Gm_e m_p^{5/3}M_\star^{1/3}}}.$$

Pour $M_\star=10^{30}\,\mathrm{kg}$, on a $M_\star^{1/3}=10^{10}\,\mathrm{kg^{1/3}}$ et $m_p^{5/3}=1{,}7^{5/3}\times10^{-45}$ en unités SI. L'indication $\frac18\frac{(9\pi)^{2/3}}{1{,}7^{5/3}}\simeq\frac12$ de l'énoncé absorbe le facteur numérique :
$$\begin{aligned}R_\star&\simeq\frac12\frac{\hbar^2}{Gm_e\times10^{-45}\times10^{10}}\\&\simeq\frac12\frac{(1{,}1\times10^{-34})^2}{6{,}7\times10^{-11}\times9{,}1\times10^{-31}\times10^{-35}}\\&\simeq10^7\,\mathrm m.\end{aligned}$$

On trouve **un rayon de l'ordre de $10^7\,\mathrm m$, soit $10^4\,\mathrm{km}$**, en accord avec l'échelle utilisée en Q1.

## Partie IV — Au cœur de la naine blanche

### Q16
#### Solution

La neutralité impose $N_c=N_e/6$, soit
$$\boxed{N_c=\frac{M_\star}{12m_p}}.$$

Chaque noyau occupe une cellule de volume $a^3$. De $N_c a^3=4\pi R_\star^3/3$, on tire
$$\boxed{a=R_\star\left(\frac{16\pi m_p}{M_\star}\right)^{1/3}\simeq4\times10^{-12}\,\mathrm m}.$$

### Q17
#### Solution

La densité de charge électronique est **négative** : $\rho_e=-6e/a^3$, avec $e>0$. Le champ de cette distribution sphérique est radial. Sur une sphère de rayon $r<a$, le théorème de Gauss donne
$$4\pi r^2 E_r=\frac{4\pi r^3\rho_e}{3\varepsilon_0}.$$

Le champ dans lequel se meut le noyau est ainsi
$$\boxed{\vec E(M)=-\frac{2e}{\varepsilon_0a^3}\vec r}.$$

### Q18
#### Solution

La force $6e\vec E$ est centrale ; le moment cinétique en $O$ est conservé. Le mouvement se fait dans le plan perpendiculaire à ce vecteur, ou sur une droite s'il est nul. Avec $m_c=12m_p$, le principe fondamental de la dynamique donne $12m_p\ddot{\vec r}=6e\vec E=-\dfrac{12e^2}{\varepsilon_0a^3}\vec r$, soit
$$\ddot{\vec r}+\omega^2\vec r=\vec 0,$$
avec
$$\boxed{\omega=\frac{e}{\sqrt{\varepsilon_0m_pa^3}}}.$$

Les deux coordonnées planes sont donc harmoniques. Pour $\vec r_0=\vec r(0)$ et $\vec v_0=\dot{\vec r}(0)$,
$$\vec r(t)=\vec r_0\cos(\omega t)+\frac{\vec v_0}{\omega}\sin(\omega t).$$

La courbe est **une ellipse centrée en $O$**, éventuellement un cercle, un segment ou un point. En moyennant sur une période, le terme croisé disparaît :
$$\boxed{s_0^2=\frac12\left(r_0^2+\frac{v_0^2}{\omega^2}\right)}.$$

Seules les deux normes initiales interviennent. En termes des deux amplitudes cartésiennes $X,Y$, ceci s'écrit aussi $s_0^2=(X^2+Y^2)/2$, indépendamment des deux phases.

### Q19
#### Solution

Fixons l'énergie potentielle à zéro en $O$. L'énergie mécanique, constante, peut être évaluée à $t=0$ :
$$E_{\rm cl}=\frac{m_c}{2}\left(v_0^2+\omega^2r_0^2\right).$$

D'après Q18,
$$\boxed{E_{\rm cl}=12m_p\omega^2s_0^2}.$$

### Q20
#### Solution

À l'équilibre canonique, $p_i=e^{-\beta E_i}/Z$, avec $\beta=1/(k_BT)$. Pour les niveaux donnés, comptés une fois chacun, la série géométrique de normalisation vaut
$$Z=\frac{e^{-\beta\hbar\omega/2}}{1-e^{-\beta\hbar\omega}}.$$

Ainsi,
$$\boxed{p_i=(1-e^{-\beta\hbar\omega})e^{-i\beta\hbar\omega},\qquad i\in\mathbb N}.$$

### Q21
#### Solution

Posons $q=e^{-\beta\hbar\omega}$. La loi précédente donne $\langle i\rangle=q/(1-q)$ par dérivation de la série géométrique. Comme $E_i=(i+1/2)\hbar\omega$, on obtient
$$E_{\rm qs}=\hbar\omega\left(\frac12+\frac{1}{e^{\beta\hbar\omega}-1}\right),$$
soit
$$\boxed{E_{\rm qs}=\frac{\hbar\omega}{2\tanh\!\left(\hbar\omega/(2k_BT)\right)}}.$$

### Q22
#### Solution

Notons $\gamma=\sqrt{s^2}/a$ le rapport de Lindemann. L'identification demandée est $12m_p\omega^2a^2\gamma^2=E_{\rm qs}$. Il vient
$$\boxed{\gamma^2=\frac{\gamma_0^2}{\tanh(\theta/T)}}.$$

On a $\gamma_0^2=\hbar/(24m_p\omega a^2)$ et $\theta=\hbar\omega/(2k_B)$. Avec la pulsation de Q18 :
$$\gamma_0^2=\frac{1}{24}\frac{\hbar}{e}\sqrt{\frac{\varepsilon_0}{m_pa}},$$
$$\theta=\frac12\frac{\hbar e}{k_B\sqrt{\varepsilon_0m_pa^3}}.$$

**Les constantes sont $A=1/24$ et $B=1/2$.**

### Q23
#### Solution

À la surface, $T_s\simeq3\times10^4\,\mathrm K$ (Q9), donc $\theta/T_s\simeq2\times10^1\gg1$ et $\tanh(\theta/T_s)\simeq1$ :
$$\boxed{\gamma_s\simeq\sqrt{10^{-3}}\simeq3\times10^{-2}}.$$

Au cœur, $\theta/T_c\simeq5{,}5\times10^{-2}\ll1$, donc $\tanh(\theta/T_c)\simeq\theta/T_c$. D'où
$$\gamma_c^2\simeq10^{-3}\frac{T_c}{\theta}\simeq2\times10^{-2}.$$

**$\gamma_c\simeq0{,}13$ est de l'ordre de $10^{-1}$, du côté supérieur du seuil** : c'est son carré qu'il faut comparer à $10^{-2}$. Le modèle prévoit donc **un réseau solide dans les couches de surface modélisées et fondu au cœur**. Cette conclusion porte sur le matériau carboné à paramètres de réseau fixés, non sur l'atmosphère d'hydrogène.

## Bilan

Le spectre fournit deux diagnostics distincts : les écarts de niveaux fixent les positions des raies, tandis que le maximum du continu renseigne sur la température. À l'échelle de l'étoile, la pression électronique compense la gravité pour $R_\star\propto M_\star^{-1/3}$. À l'échelle d'une cellule, c'est le déplacement quadratique moyen des noyaux qui décide de la persistance du cristal.
