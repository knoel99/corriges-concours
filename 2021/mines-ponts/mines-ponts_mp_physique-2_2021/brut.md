# Mines-Ponts MP — Physique 2 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve, d'une durée de 3 h sans calculatrice, comporte 23 questions. Après une estimation de la masse du marteau de Thor, on étudie le spectre de la naine blanche Lawd 21, son équilibre gravitationnel et la possibilité d'un réseau cristallin de noyaux de carbone. Les courbes des figures 2 et 3 ne sont pas lisibles dans l'extrait : on distinguera les valeurs calculées des lectures graphiques.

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

Les premières longueurs d'onde sont respectivement $4/3$, $9/8$ et $16/15$ fois $\lambda_\infty$. Elles dépassent la limite de série d'environ $3\times10^1\,\mathrm{nm}$, $1\times10^1\,\mathrm{nm}$ et $6\,\mathrm{nm}$. **Les raies prévues se situent donc vers $10^{-7}\,\mathrm m$, dans l'ultraviolet lointain**, conformément au domaine indiqué. Le pointage individuel des raies sur la figure 2 n'est pas possible dans l'extrait.

### Q4
#### Solution

On a $\lambda_n=\lambda_\infty[1+1/(n^2-1)]$. La fonction $x\mapsto1/(x^2-1)$ est décroissante et convexe pour $x>1$ : **les raies se resserrent du côté des courtes longueurs d'onde, vers $\lambda_\infty$**. Ainsi, les séparations théoriques Ly$\alpha$–Ly$\beta$, Ly$\beta$–Ly$\gamma$ et Ly$\gamma$–Ly$\delta$ valent, dans cet ordre, environ $2\times10^1\,\mathrm{nm}$, $5\,\mathrm{nm}$ et $2\,\mathrm{nm}$. Cette propriété ne dépend pas de l'intensité des raies.

### Q5
#### Solution

L'agitation thermique des atomes d'hydrogène entraîne un **élargissement Doppler**. Au premier ordre en $v_\parallel/c$, le décalage relatif est $v_\parallel/c$ pour une vitesse de récession $v_\parallel$. Dans le référentiel du gaz, cette composante a une moyenne nulle et une variance $k_BT/m_{\mathrm H}$, avec $m_{\mathrm H}\simeq m_p$. Pour un profil dominé par cet effet, l'écart-type en longueur d'onde est donc
$$\boxed{\frac{\sigma_\lambda}{\lambda_0}=\sqrt{\frac{k_BT}{m_{\mathrm H}c^2}}}.$$

Si la largeur considérée est la **largeur totale à mi-hauteur** de la gaussienne, on a plutôt
$$\boxed{\frac{\Delta\lambda}{\lambda_0}=2\sqrt{2\ln2}\sqrt{\frac{k_BT}{m_{\mathrm H}c^2}}}.$$

La température ainsi sondée est celle du gaz qui forme la raie.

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

Il faut lire l'abscisse du maximum de **l'ajustement continu de Planck**, et non celle d'une raie. La loi de Wien donne
$$\boxed{T_s\simeq(3\times10^4\,\mathrm K)\frac{10^2\,\mathrm{nm}}{\lambda_{\max}}}.$$

Un maximum à l'échelle de $10^2\,\mathrm{nm}$ correspond donc à quelques dizaines de milliers de kelvins. **L'abscisse du maximum de Lawd 21 n'est pas fournie dans le texte** : on ne peut préciser la valeur issue du tracé.

## Partie III — Estimation du rayon de la naine blanche

### Q10
#### Solution

Pour une estimation thermique, on compare $k_BT_s$ aux énergies d'ionisation. Le premier seuil correspond à $E_{i1}/k_B\simeq10^5\,\mathrm K$. Pour un maximum du continu voisin de $10^2\,\mathrm{nm}$, $k_BT_s$ est de quelques eV ; même l'énergie cinétique moyenne $3k_BT_s/2$ est alors inférieure à $11\,\mathrm{eV}$. **Le critère sommaire de l'agitation moyenne donne, à cette échelle, du carbone atomique, de degré d'ionisation 0.**

Il faut distinguer la **photoionisation** : un photon d'énergie comprise entre $E_{i1}$ inclus et $E_{i2}$ exclu peut produire $\mathrm{C}^+$, mais pas arracher un deuxième électron à cet ion. C'est notamment le cas des photons de Lyman issus de $n\ge3$. Une ionisation simple est donc possible par irradiation. Les seuils et le seul ordre de grandeur de $T_s$ ne fixent pas les proportions réelles d'atomes et d'ions en surface ; ils ne justifient pas d'y supposer le carbone entièrement ionisé comme dans le cœur.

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

Pour $M_\star=10^{30}\,\mathrm{kg}$, on trouve **un rayon de l'ordre de $10^7\,\mathrm m$, soit $10^4\,\mathrm{km}$**, en accord avec l'échelle utilisée en Q1.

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

La force $6e\vec E$ est centrale ; le moment cinétique en $O$ est conservé. Le mouvement se fait dans le plan perpendiculaire à ce vecteur, ou sur une droite s'il est nul. Avec $m_c=12m_p$, le principe fondamental de la dynamique donne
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

Notons $\delta=\sqrt{s^2}/a$ le rapport de Lindemann. L'identification demandée est $12m_p\omega^2a^2\delta^2=E_{\rm qs}$. Il vient
$$\boxed{\delta^2=\frac{\delta_0^2}{\tanh(\theta/T)}}.$$

On a $\delta_0^2=\hbar/(24m_p\omega a^2)$ et $\theta=\hbar\omega/(2k_B)$. Avec la pulsation de Q18 :
$$\delta_0^2=\frac{1}{24}\frac{\hbar}{e}\sqrt{\frac{\varepsilon_0}{m_pa}},$$
$$\theta=\frac12\frac{\hbar e}{k_B\sqrt{\varepsilon_0m_pa^3}}.$$

**Les constantes sont $A=1/24$ et $B=1/2$.**

### Q23
#### Solution

Pour un maximum dans l'UV lointain, $T_s\ll\theta$ : il suffit que $\lambda_{\max}$ soit grande devant $(3\,\mathrm{mm\,K})/\theta\simeq5\,\mathrm{nm}$. Ainsi $\tanh(\theta/T_s)\simeq1$ et
$$\boxed{\delta_s\simeq\sqrt{10^{-3}}\simeq3\times10^{-2}}.$$

Au cœur, $\theta/T_c\ll1$, donc $\tanh(\theta/T_c)\simeq\theta/T_c$. D'où
$$\delta_c^2\simeq10^{-3}\frac{T_c}{\theta}\simeq2\times10^{-2}.$$

**$\delta_c$ est de l'ordre de $10^{-1}$, du côté supérieur du seuil** : c'est son carré qu'il faut comparer à $10^{-2}$. Le modèle prévoit donc **un réseau solide dans les couches de surface modélisées et fondu au cœur**. Cette conclusion porte sur le matériau carboné à paramètres de réseau fixés, non sur l'atmosphère d'hydrogène.

## Bilan

Le spectre fournit deux diagnostics distincts : les écarts de niveaux fixent les positions des raies, tandis que le maximum du continu renseigne sur la température. À l'échelle de l'étoile, la pression électronique compense la gravité pour $R_\star\propto M_\star^{-1/3}$. À l'échelle d'une cellule, c'est le déplacement quadratique moyen des noyaux qui décide de la persistance du cristal.
