# Mines-Ponts MP — Physique 1 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

L'épreuve, d'une durée de 3 h sans calculatrice, porte sur les expériences de Jean Perrin et l'hypothèse atomique. On établit d'abord le profil vertical d'un gaz parfait, puis celui d'une suspension de grains. Deux mesures de la constante de Boltzmann sont proposées : l'une utilise la sédimentation, l'autre le mouvement brownien. La dernière partie étudie le microscope nécessaire aux observations. Les figures 1 et 2 ne livrent pas de points numériques dans l'extrait fourni ; on distingue ci-dessous les résultats expérimentaux à en tirer des prévisions du modèle.

## Partie I — Équilibre vertical d'un gaz à la température ambiante

### Q1
#### Solution

Prenons $T_0=293\,\mathrm K$ et $P_0=10^5\,\mathrm{Pa}$. L'équation d'état donne le volume molaire :

$$\boxed{V_m=\frac{RT_0}{P_0}\simeq 2\times10^{-2}\,\mathrm{m^3\,mol^{-1}}}$$

Une mole contient $N_A$ molécules. Avec $R_m\simeq 10^{-10}\,\mathrm m$, la fraction du volume occupée par les sphères vaut donc :

$$\boxed{\frac{V_{\rm sphères}}{V}=\frac{N_A(4\pi R_m^3/3)}{V_m}\simeq 10^{-4}}$$

### Q2
#### Solution

Un **gaz parfait** est modélisé par des particules ponctuelles, sans interaction mutuelle à distance ; les éventuels chocs entre particules sont élastiques. Il vérifie $PV=nRT$. La très faible fraction occupée justifie de négliger le volume propre des molécules. Cette dilution rend raisonnable le modèle pour un gaz ordinaire aux conditions choisies, sans démontrer à elle seule l'absence d'interactions.

### Q3
#### Solution

Pour une molécule de vitesse de norme $v$, avec l'origine de l'énergie potentielle au fond du récipient :

$$E_{cm}=\frac12m_m v^2$$

$$E_{pm}(z)=m_mgz$$

La masse moléculaire est $m_m=M/N_A\simeq5\times10^{-26}\,\mathrm{kg}$. Sur quelques mètres, la variation $m_mgh$ est de l'ordre de $10^{-24}\,\mathrm J$, alors que l'énergie cinétique moyenne de translation $3k_BT_0/2$ vaut environ $6\times10^{-21}\,\mathrm J$. **L'agitation thermique l'emporte à cette échelle** : le poids ne confine pas les molécules au fond.

### Q4
#### Solution

Dans un élément de volume en équilibre local, l'équation d'état donne :

$$\boxed{\rho(z)=\frac{M P(z)}{RT_0}}$$

L'axe $z$ étant ascendant, le bilan des forces verticales sur une tranche de section $S$ est :

$$P(z)S-P(z+dz)S-\rho(z)gS\,dz=0$$

Il en résulte $dP/dz=-\rho g$, soit :

$$\boxed{\frac{dP}{dz}+\frac{Mg}{RT_0}P=0}$$

### Q5
#### Solution

L'intégration avec $P(0)=P_0$ donne :

$$\boxed{\frac{P(z)}{P_0}=A(z)=\exp(-z/H)}$$

Puisque $R=N_Ak_B$, la hauteur caractéristique vaut :

$$\boxed{H=\frac{k_BT_0}{m_mg}\simeq8\times10^3\,\mathrm m}$$

Pour $h\ll H$, la chute de pression est $P_0-P(h)\simeq P_0h/H$, soit environ $10\,\mathrm{Pa}$ par mètre. Quelques dizaines de pascals sont généralement indécelables sur un manomètre usuel destiné à mesurer des pressions de l'ordre du bar, mais pas sur un capteur différentiel sensible. Dans l'eau liquide, la chute de pression est $\mu_e gh$, soit environ $10^4\,\mathrm{Pa}$ par mètre : **elle est aisément détectable**.

### Q6
#### Solution

Le rapport des pressions s'écrit :

$$A(z)=\exp\left[-\frac{E(z)}{k_BT_0}\right]$$

où $\boxed{E(z)=m_mgz}$ est l'énergie potentielle de pesanteur comptée depuis $z=0$. Ce **facteur de Boltzmann** donne le poids statistique relatif de deux petits volumes identiques situés en $z$ et en $0$. Plus le coût énergétique de l'élévation est grand devant $k_BT_0$, moins le volume en altitude est peuplé.

### Q7
#### Solution

La concentration **molaire** est $c_g(z)=P(z)/(RT_0)$. Ainsi :

$$\boxed{c_g(z)=c_{g0}A(z)}$$

$$\boxed{c_{g0}=\frac{P_0}{RT_0}\simeq4\times10^1\,\mathrm{mol\,m^{-3}}}$$

## Partie II — Étude d'un équilibre de sédimentation

### Q8
#### Solution

Dans le modèle de chute lente, le grain subit :

- son poids $\vec P=m_b\vec g$, vers le bas ;
- la poussée d'Archimède $\vec\Pi=-\mu_e V_b\vec g$, vers le haut ;
- le frottement de Stokes $\vec f=-\alpha\vec v$, vers le haut pendant la chute et nul au lâcher.

### Q9
#### Solution

La vitesse de chute $v$ est positive **vers le bas** : $\vec v=-v\hat e_z$. La deuxième loi de Newton projetée dans le sens descendant donne :

$$m_b\frac{dv}{dt}+\alpha v=m^\ast g$$

$$\boxed{m^\ast=(\mu_b-\mu_e)V_b\simeq7\times10^{-18}\,\mathrm{kg}}$$

C'est la **masse apparente** parce que le poids et la poussée ont pour résultante $m^\ast\vec g$. La masse inertielle reste $m_b$. Pour $v(0)=0$ :

$$\boxed{v(t)=v_\ell(1-e^{-t/\tau})}$$

$$\boxed{v_\ell=\frac{m^\ast g}{\alpha}\ \text{est de l'ordre de }10^{-8}\,\mathrm{m\,s^{-1}}}$$

$$\boxed{\tau=\frac{m_b}{\alpha}\simeq9\times10^{-9}\,\mathrm s}$$

### Q10
#### Solution

Les deux flux sont des nombres de grains par unité d'aire et de temps, en $\mathrm{m^{-2}\,s^{-1}}$. La loi de Fick impose $[D]=\mathrm{m^2\,s^{-1}}$. Le flux de chute vaut $\vec j_c=-cv_\ell\hat e_z$ et le flux de diffusion $\vec j_n=-D(dc/dz)\hat e_z$.

À l'équilibre, le flux total est constant en hauteur par conservation des grains et nul à travers le fond. Ainsi $\vec j_c+\vec j_n=\vec 0$, d'où :

$$D\frac{dc}{dz}+v_\ell c=0$$

$$\boxed{c(z)=c_0e^{-z/H_b}=c_0A(z)}$$

Ici, la longueur entrant dans $A$ est :

$$\boxed{H_b=\frac{D}{v_\ell}=\frac{6\pi\eta R_bD}{m^\ast g}}$$

### Q11
#### Solution

La résultante conservative valant $-m^\ast g\hat e_z$, son énergie potentielle, nulle au fond, est $\boxed{E_p^\ast(z)=m^\ast gz}$. Pour que $A(z)$ soit le facteur de Boltzmann associé, il faut identifier $z/H_b$ à $m^\ast gz/(k_BT_0)$. D'où $H_b=k_BT_0/(m^\ast g)$ et, par Q10 :

$$\boxed{D=\frac{k_BT_0}{6\pi\eta R_b}}$$

### Q12
#### Solution

La conservation du nombre de grains impose :

$$N=S\int_0^{h_1}c(z)\,dz=Sc_0H_b(1-e^{-h_1/H_b})$$

Dans l'approximation $h_1\gg H_b$, on obtient :

$$\boxed{c_0=\frac{N}{S H_b}}$$

### Q13
#### Solution

Pour une tranche mince de section observée $S_{\rm obs}$ et d'épaisseur $e$, $c(z)\simeq n(z)/(S_{\rm obs}e)$. Même pour une épaisseur finie et constante, l'intégrale de l'exponentielle entre $z$ et $z+e$ reste proportionnelle à $e^{-z/H_b}$. Deux comptages à des altitudes $z_1<z_2$ donnent donc :

$$\boxed{H_b^{\rm mes}=\frac{z_2-z_1}{\ln[n(z_1)/n(z_2)]}}$$

Les valeurs de la figure 1 ne sont pas lisibles dans l'extrait. **Contrôle théorique distinct de la mesure :** avec le $k_B$ fourni et $T_0=293\,\mathrm K$, on prévoit $H_b\simeq6\times10^{-5}\,\mathrm m$, soit $60\,\mu\mathrm m$. Pour $h_1=100\,\mu\mathrm m$, la fraction du profil infini au-dessus de $h_1$ serait $e^{-h_1/H_b}\simeq0{,}2$. **D'après ces paramètres, l'approximation de hauteur infinie n'est pas précise pour la normalisation.**

### Q14
#### Solution

La mesure de sédimentation donne :

$$\boxed{k_B^{\rm séd}=\frac{(\mu_b-\mu_e)V_b g}{T_0}\,H_b^{\rm mes}}$$

Le multiplicateur $m^\ast g/T_0$ vaut environ $2\times10^{-19}\,\mathrm{J\,K^{-1}\,m^{-1}}$. La valeur expérimentale de $k_B$ ne peut être chiffrée sans la pente de la figure 1. Les fluctuations de comptage, l'incertitude sur les altitudes, la dispersion des rayons ($V_b\propto R_b^3$), l'incertitude sur la différence des masses volumiques ou des courants de convection affectent cette détermination.

## Partie III — Le modèle de Langevin

### Q15
#### Solution

Sans pesanteur, l'équation de Langevin est :

$$\boxed{m_b\frac{d\vec v}{dt}=-\alpha\vec v+\vec F_c}\tag{EL}$$

En l'absence de chocs aléatoires, $\vec v(t)=\vec v(0)e^{-t/\tau}$, avec $\tau=m_b/\alpha\simeq9\times10^{-9}\,\mathrm s$. Tout mouvement initial s'amortirait donc en quelques dizaines de nanosecondes.

### Q16
#### Solution

La règle du produit et $dx/dt=v$ donnent :

$$\boxed{x\frac{dv}{dt}=\frac{d(xv)}{dt}-v^2}$$

### Q17
#### Solution

La vitesse quadratique moyenne est $u=\sqrt{\langle v^2\rangle}$. En dimension un, l'équipartition donne $\frac12m_b\langle v^2\rangle=\frac12 k_BT_0$, d'où :

$$\boxed{u=\sqrt{\frac{k_BT_0}{m_b}}}$$

### Q18
#### Solution

On multiplie la projection de (EL) par $x$ et on utilise Q16. En prenant la moyenne, avec $\langle xF_c\rangle=0$ et la commutation moyenne-dérivée admise, il vient pour $\varphi=\langle xv\rangle$ :

$$m_b\frac{d\varphi}{dt}+\alpha\varphi=m_b\langle v^2\rangle=k_BT_0$$

La solution vérifiant $\varphi(0)=0$ est :

$$\boxed{\varphi(t)=\frac{k_BT_0}{\alpha}\left(1-e^{-\alpha t/m_b}\right)}$$

### Q19
#### Solution

Notons $\psi(t)=\langle x^2\rangle$. La moyenne de $d(x^2)/dt=2xv$ donne $\psi'=2\varphi$. Comme $\psi(0)=0$, l'intégration fournit :

$$\boxed{\psi(t)=\frac{2k_BT_0}{\alpha}\left[t-\tau(1-e^{-t/\tau})\right]}$$

À l'échelle des observations, espacées de $30\,\mathrm s$, on a $t\gg\tau$. Le terme retranché est au plus égal à $\tau$, négligeable devant $t$. Ainsi $\langle x^2\rangle\simeq D_xt$, avec la convention du sujet :

$$\boxed{D_x=\frac{2k_BT_0}{\alpha}=2D}$$

### Q20
#### Solution

Si $p$ est la pente expérimentale de $\langle x^2\rangle$ en fonction de $t$, en $\mathrm{m^2\,s^{-1}}$, la mesure de diffusion donne :

$$\boxed{k_B^{\rm diff}=\frac{\alpha p}{2T_0}}$$

À $20\,^\circ\mathrm C$, le $k_B$ de référence ferait prévoir une pente de l'ordre de $2\times10^{-12}\,\mathrm{m^2\,s^{-1}}$ ; ce n'est pas une lecture de la figure 2. Pour que les deux mesures de Perrin concordent, il faut que $p\simeq2v_\ell H_b^{\rm mes}$ aux incertitudes près. **Faute de points lisibles sur les figures 1 et 2, ni la valeur expérimentale ni l'écart entre les deux déterminations ne peuvent être chiffrés.**

## Partie IV — Observations optiques

### Q21
#### Solution

Les conditions de Gauss consistent à utiliser des rayons proches de l'axe optique et faiblement inclinés sur lui. Au premier ordre, une lentille mince centrée présente :

- un **stigmatisme approché** : les rayons issus d'un point objet passent, eux ou leurs prolongements, par un même point image à l'approximation considérée ;
- un **aplanétisme approché** : l'image d'un petit objet plan perpendiculaire à l'axe est dans un plan perpendiculaire à l'axe.

### Q22
#### Solution

On place $A$ juste en amont de $F_1$ et l'on règle sa position pour que $A_1=F_2$. Schéma de principe, non à l'échelle :

```text
             L₁                                  L₂
 B           │                                   │
 ↑╲  ╲       │                                   │
 │  ╲    ╲   │                                   │             ↗     ↗
─A───F₁──────O₁──────F′₁─────────────F₂──────────O₂──────────F′₂──────→
      ╲      │   ╲                   │           │         ╱     ╱
        ╲    │       ╲               │           │       ╱     ╱
         ╲   │           ╲           │           │     ╱     ╱
          ╲  │               ╲       │           │   ╱     ╱
            ╲│                   ╲   ↓           │ ╱     ╱
             I────────────→──────────B₁──────────J     ╱
                                         ╲       │   ╱
                                             ╲   │ ╱
                                                 K
```

Le rayon $BF_1I$ ressort de l'objectif parallèlement à l'axe ; le rayon $BO_1$ n'est pas dévié. Ils se coupent en $B_1$, sous l'axe. Le premier atteint l'oculaire en $J$ et ressort par $F'_2$. Le second l'atteint en $K$ et ressort **parallèlement au premier** : $B_1$ appartient au plan focal objet de $L_2$. Leur direction commune est celle de $B_1O_2$.

### Q23
#### Solution

Orientons l'axe dans le sens de propagation. Puisque $A_1=F_2$, on a $\overline{F'_1A_1}=\Delta$. La relation de Newton pour $L_1$ donne :

$$\overline{F_1A}\,\Delta=-(f'_1)^2$$

$$\boxed{\overline{AF_1}=\frac{(f'_1)^2}{\Delta}\simeq7\,\mu\mathrm m}$$

Cette distance est positive et très petite devant $f'_1=1\,\mathrm{mm}$. L'image intermédiaire est **réelle, renversée, dans le plan focal objet de l'oculaire**. L'image finale à l'infini permet à l'œil emmétrope de voir net sans accommoder. Si $\overline{AF_1}<0$, l'objet réel est entre $F_1$ et $O_1$ : l'objectif en donne une image **virtuelle et droite, en amont de l'objectif**, et non plus en $F_2$.

### Q24
#### Solution

Le grandissement transversal de l'objectif est $\gamma_1=-\Delta/f'_1$. En valeur absolue, le petit angle émergent vaut $|\alpha'|\simeq |A_1B_1|/f'_2$. La puissance intrinsèque est donc :

$$\boxed{P_i=\frac{\Delta}{f'_1 f'_2}\simeq8\times10^3\,\mathrm{m^{-1}}}$$

Pour que le diamètre $2R_b$ soit vu sous un angle au moins égal au seuil angulaire $\varepsilon$ de l'œil, il faut $P_i\gtrsim\varepsilon/(2R_b)$. Avec le repère usuel d'une minute d'arc, soit $\varepsilon\simeq3\times10^{-4}\,\mathrm{rad}$, cela demande environ $8\times10^2$ dioptries. Le microscope de l'exemple donne pour ce diamètre un angle de $3\times10^{-3}\,\mathrm{rad}$. **Oui du point de vue du grossissement angulaire** ; la résolution effective des détails dépend aussi de l'ouverture de l'objectif et du contraste.

## Bilan

Le profil statique mesure $k_BT_0$ par la longueur $H_b$ ; le mouvement brownien le mesure par la pente de $\langle x^2\rangle$. Le lien entre ces deux observables est $D=v_\ell H_b=k_BT_0/\alpha$. Le microscope transforme enfin une longueur transverse de l'ordre du dixième de micromètre en un angle accessible à l'œil.
