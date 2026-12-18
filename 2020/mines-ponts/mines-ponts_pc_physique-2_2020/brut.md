# Mines-Ponts PC — Physique 2 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve de 4 h, sans calculatrice, porte sur la microscopie optique. Les 28 questions étudient successivement la résolution de l’œil, celle d’un microscope à une lentille, la conversion d’un déphasage en contraste d’intensité et la formation d’une image tridimensionnelle par génération de seconde harmonique.

Les documents 1 à 4 et les graduations du spectre de la figure 6 ne sont pas lisibles dans l’extrait. Les applications numériques qui en dépendent sont données avec leurs facteurs d’échelle, sans attribuer aux documents des valeurs non lisibles.

## Partie I — Pouvoir de résolution de l’œil humain

### Q1
#### Solution

Un cône occupe une aire de l’ordre de $1/N$ ; le pas des cônes est donc $p\simeq 1/\sqrt N$. Pour deux points à l’infini séparés angulairement de $\alpha$, la distance entre images rétiniennes vaut $f'\alpha$ aux petits angles. Le critère d’une séparation d’un pas donne

$$\boxed{\alpha_1\simeq\frac{1}{f'\sqrt N}}$$

En minutes d’arc, avec des valeurs de référence servant uniquement à normaliser le résultat :

$$\alpha_1\simeq 0{,}45'\,\frac{17\,\mathrm{mm}}{f'}\sqrt{\frac{2\times10^5\,\mathrm{mm}^{-2}}{N}}.$$

Si l’on exige un cône non stimulé entre les deux cônes éclairés, le seuil vaut **deux pas**, soit le double de cette estimation. La valeur documentaire précise dépend de $N$ et de $f'$.

### Q2
#### Solution

Selon le critère de Rayleigh pour deux points incohérents, le maximum d’une tache d’Airy doit atteindre le premier minimum de l’autre. Pour une pupille circulaire de diamètre $D$ :

$$\boxed{\alpha_2\simeq 1{,}22\,\frac{\bar\lambda}{D}}$$

Avec $\bar\lambda=500\,\mathrm{nm}$, cela donne $\alpha_2\simeq 2{,}1'\,(1\,\mathrm{mm}/D)$. Le rapport au seuil d’un pas est

$$\frac{\alpha_2}{\alpha_1}\simeq \frac{1{,}22\,\bar\lambda f'\sqrt N}{D}.$$

La minute d’arc retenue en Q3 est du même ordre que l’estimation rétinienne, un peu supérieure à l’estimation à un pas pour les échelles de Q1. **Le plus grand des deux seuils limite la résolution** ; leur classement dépend notamment du diamètre de la pupille.

### Q3
#### Solution

Le motif doit être placé à la plus petite distance de vision nette, le punctum proximum $d_{\mathrm{pp}}$. Avec $\alpha_2=1'$ :

$$\boxed{a_1\simeq d_{\mathrm{pp}}\alpha_2\simeq 73\,\mu\mathrm{m}\,\frac{d_{\mathrm{pp}}}{25\,\mathrm{cm}}}$$

Pour la distance conventionnelle de vision distincte de $25\,\mathrm{cm}$, on obtient environ $7\times10^{-5}\,\mathrm m$, comparable au **diamètre d’un cheveu**.

## Partie II — Microscope de Van Leeuwenhoek

### Q4
#### Solution

La lentille peut servir de loupe. Plaçons l’objet $AB$, de hauteur $h$, dans son plan focal objet, avec $A=F$. Voici la construction de deux rayons issus de $B$, par leurs hauteurs dans trois plans successifs ; l’œil se trouve à droite.

| Rayon, de gauche à droite | Objet : $z=-f'_L$ | Lentille : $z=0$ | Plan focal image : $z=f'_L$ |
|---|---:|---:|---:|
| Rayon passant par $C$, non dévié | $h$ | $0$ | $-h$ |
| Rayon incident parallèle à l’axe, émergent par $F'$ | $h$ | $h$ | $0$ |

Les deux rayons émergents sont parallèles. L’œil voit sans accommoder une image à l’infini sous l’angle $\alpha'\simeq h/f'_L$, au lieu de $\alpha_{\mathrm{nu}}\simeq h/d_{\mathrm{pp}}$ au mieux à l’œil nu. **Le gain angulaire est de l’ordre de $d_{\mathrm{pp}}/f'_L$**, grand pour une focale millimétrique.

### Q5
#### Solution

Les normales sont les rayons de la sphère. Le triangle $CIJ$ étant isocèle, $r_2=r_1$. Les deux réfractions de Snell-Descartes donnent alors **$i_2=i_1$** en valeur absolue. À l’entrée, $\sin i_1=x/R$ et $\sin r_1=\sin i_1/n$ ; dans l’approximation de Gauss :

$$
\begin{aligned}
i_1&\simeq x/R,\\
r_1&\simeq i_1/n.
\end{aligned}
$$

Notons $r=\widehat{F'CJ}$ l’inclinaison de la normale de sortie et $\delta=\widehat{CF'J}$ la déviation totale. Le rayon intérieur descend sous l’angle $i_1-r_1$ par rapport à l’axe ; la normale en $J$ fait avec lui l’angle $r_2$. D’où

$$
\begin{aligned}
r&=2r_1-i_1\\
 &\simeq (2/n-1)i_1\\
 &\simeq \frac{(2-n)x}{nR},\\
\delta&=i_1-r\\
 &\simeq \frac{2(n-1)x}{nR}.
\end{aligned}
$$

Les supports des rayons incident et émergent se coupent à la hauteur $x$ dans le plan de $C$. Ainsi $f'_L=x/\tan\delta$, soit

$$\boxed{f'_L\simeq\frac{nR}{2(n-1)}}$$

Pour $n=1{,}5$ et $R=0{,}60\,\mathrm{mm}$, **$f'_L=0{,}90\,\mathrm{mm}$**. On utilise ensuite la valeur imposée $1{,}0\,\mathrm{mm}$.

### Q6
#### Solution

Pour une image réelle à droite de l’objectif, posons $p=-\overline{CA}>0$ et $p'=\overline{CA'}>0$. La distance objet-image et la conjugaison donnent

$$
\begin{aligned}
p+p'&=\ell,\\
pp'&=\ell f'_L.
\end{aligned}
$$

Le grandissement est $\gamma=-p'/p$. La condition $|\gamma|>1$ sélectionne la petite racine de $p^2-\ell p+\ell f'_L=0$, donc

$$\boxed{\overline{CA}=-\frac{\ell}{2}\left(1-\sqrt{1-\frac{4f'_L}{\ell}}\right)}$$

Pour $\ell\gg 4f'_L$, $p$ est légèrement supérieur à $f'_L$ et $p'\simeq\ell$. Ainsi

$$\boxed{\gamma\simeq-\frac{\ell}{f'_L}}$$

Le grandissement est de l’ordre de $-195$ : **l’image réelle est renversée**.

### Q7
#### Solution

Une source ponctuelle monochromatique sur l’axe, au foyer objet d’un collimateur, fournit l’onde plane incidente. La transmittance $t_1=[1+\cos(2\pi x/a)]/2$ contient trois exponentielles spatiales. Posons $\kappa=2\pi/a$ et $k_0=2\pi/\lambda$. Le champ transmis est la somme des termes $A_j e^{i(\omega t-\vec k_j\cdot\vec r)}$ suivants :

| Ordre | $A_j$ | $\vec k_j$ |
|---|---:|---|
| $0$ | $A_0/2$ | $k_0\hat u_z$ |
| $+1$ | $A_0/4$ | $\kappa\hat u_x+\sqrt{k_0^2-\kappa^2}\,\hat u_z$ |
| $-1$ | $A_0/4$ | $-\kappa\hat u_x+\sqrt{k_0^2-\kappa^2}\,\hat u_z$ |

La composante longitudinale correspond à une propagation vers l’objectif ; elle est réelle car $a>\lambda$. Pour les ordres admis par la lentille, on observe des **images réelles de la source** dans son plan focal image : une tache en $F'$ et deux taches latérales aux abscisses

$$x'_\pm=\pm f'_L\tan\!\left(\arcsin\frac{\lambda}{a}\right).$$

Aux petits angles, $x'_\pm\simeq\pm f'_L\lambda/a$. Ponctuelles en optique géométrique, ces images sont élargies par la diffraction de la pupille.

### Q8
#### Solution

On a $\tan U=R/f'_L=0{,}60$. Si les deux ordres latéraux sont refusés, seul subsiste l’ordre uniforme : on ne voit plus la modulation. La condition de passage est $\lambda/a\leq\sin U$, d’où

$$
\begin{aligned}
a_2&=\frac{\lambda}{\sin U}\\
   &=\lambda\sqrt{1+\left(\frac{f'_L}{R}\right)^2}.
\end{aligned}
$$

Avec $\lambda=500\,\mathrm{nm}$, **$a_2\simeq 0{,}97\,\mu\mathrm m$**. Pour $a_1\simeq 73\,\mu\mathrm m$, le pas résolu est environ **75 fois plus petit** qu’à l’œil nu.

## Partie III — Microscope à contraste de phase

### Q9
#### Solution

Dans la zone $|x|<b$, le chemin optique est augmenté de $(n_0-1)e$ par rapport à la traversée de l’air. Après la lame, à un instant fixé, le front d’onde présente donc un **décrochement vers l’amont** si $n_0>1$. En coupe, si les deux portions extérieures du front sont à $z=z_{\mathrm{ext}}$, la portion centrale est à

$$\boxed{z_{\mathrm{int}}=z_{\mathrm{ext}}-(n_0-1)e}$$

Cette représentation géométrique néglige la diffraction aux bords.

### Q10
#### Solution

Dans la convention $e^{i(\omega t-\varphi)}$, la phase de propagation accumulée est le chemin optique multiplié par $2\pi/\lambda$. Donc

$$
\begin{aligned}
\varphi_1&=\frac{2\pi n_0e}{\lambda} && (|x|<b),\\
\varphi_2&=\frac{2\pi e}{\lambda} && (|x|>b).
\end{aligned}
$$

En retirant la phase commune $\varphi_2$, la transmittance vaut $1$ à l’extérieur et $e^{-i\varphi_0}$ à l’intérieur, avec

$$\boxed{\varphi_0=\frac{2\pi(n_0-1)e}{\lambda}}$$

### Q11
#### Solution

Le développement $e^{-i\varphi_0}=1-i\varphi_0+O(\varphi_0^2)$ est utilisable pour un **objet de phase faible**, c’est-à-dire pour

$$\boxed{|n_0-1|e\ll \frac{\lambda}{2\pi}}$$

Une faible épaisseur ou un faible écart d’indice permet de satisfaire cette condition.

### Q12
#### Solution

Une onde plane inclinée de $\theta$ a pour fréquence spatiale $u=\sin\theta/\lambda$. Elle converge à l’abscisse $x'=f'_L\tan\theta$ dans le plan focal image. Dans l’approximation de Gauss :

$$\boxed{u\simeq\frac{x'}{\lambda f'_L}}$$

### Q13
#### Solution

Notons $\chi=1$ pour $|X|<|\gamma|b$ et $\chi=0$ pour $|X|>|\gamma|b$. La partie uniforme et la perturbation de phase sont imagées linéairement. En incluant le facteur commun du champ dans $\alpha$ :

$$\boxed{S_1(X)=\alpha\left(1-i\frac{2\pi(n_0-1)e}{\lambda}\chi\right)}$$

Le carré du module de cette amplitude tronquée donne $I_1=|\alpha|^2$ à l’extérieur et $I_1=|\alpha|^2(1+\varphi_0^2)$ à l’intérieur. D’où le contraste formel

$$\boxed{C_1=\frac{\varphi_0^2}{2+\varphi_0^2}}$$

Il n’y a **aucun contraste au premier ordre**. Le terme d’ordre deux n’est pas une prédiction contrôlée de l’amplitude linéarisée : pour une imagerie idéale de la transmittance exacte $e^{-i\varphi_0}$, le contraste est strictement nul.

### Q14
#### Solution

Un déphasage de $+\pi/2$ ajouté à l’argument complexe multiplie par $i$ l’ordre direct, concentré en $F'$. Le disque de taille négligeable ne modifie pas sensiblement la composante diffractée étalée. Ainsi :

| Domaine | $S_2(X)$ | $I_2(X)$ |
|---|---|---|
| $\vert X\vert >\vert \gamma\vert b$ | $i\alpha$ | $\vert \alpha\vert ^2$ |
| $\vert X\vert <\vert \gamma\vert b$ | $i\alpha(1-\varphi_0)$ | $\vert \alpha\vert ^2(1-\varphi_0)^2$ |

Dans le modèle de champ linéarisé :

$$\boxed{C_2=\frac{|2\varphi_0-\varphi_0^2|}{2-2\varphi_0+\varphi_0^2}\simeq|\varphi_0|}$$

La variation d’intensité est maintenant **du premier ordre** ; pour $\varphi_0>0$ petit, l’objet apparaît plus sombre que le fond. Si l’on spécifie au contraire un *retard* de $\pi/2$ dans $\omega t-\varphi$, le disque multiplie par $-i$ : le facteur intérieur devient $1+\varphi_0$ par rapport au fond, et le contraste linéaire a le même module.

### Q15
#### Solution

Posons $t=|t_3(0)|$. Le champ direct devient $it\alpha$ ; le champ de l’objet reste $-i\alpha\varphi_0\chi$. Les intensités extérieure et intérieure sont respectivement $|\alpha|^2t^2$ et $|\alpha|^2(t-\varphi_0)^2$. Le contraste vaut donc

$$\boxed{C_3=\frac{|2t\varphi_0-\varphi_0^2|}{2t^2-2t\varphi_0+\varphi_0^2}}$$

Pour $|\varphi_0|\ll t$, **$C_3\simeq|\varphi_0|/t$** : atténuer le fond augmente le contraste, au prix d’un flux plus faible. Cette approximation n’est pas extrapolable à $t=0$. Pour $\varphi_0>0$, le modèle linéarisé prévoit même une extinction intérieure à $t=\varphi_0$.

## Partie IV — Microscopie non linéaire

### IV.A — Réponse non linéaire de l’échantillon

### Q16
#### Solution

Notons $\Gamma>0$ le coefficient de frottement par unité de masse : la force de friction vaut $-m\Gamma\dot x\,\hat u_x$. L’équation du mouvement est

$$\ddot x+\Gamma\dot x+\omega_p^2x=\frac qm E(t).$$

Sur une exponentielle $e^{i\Omega t}$, l’opérateur de gauche agit par multiplication par

$$\boxed{D(\Omega)=\omega_p^2-\Omega^2+i\Gamma\Omega}$$

Comme $D(-\omega)=D^*(\omega)$ et que $E_0$ est réel dans la convention de l’énoncé, la solution établie est

$$\boxed{x_1(t)=\frac{qE_0e^{i\omega t}}{mD(\omega)}+\frac{qE_0e^{-i\omega t}}{mD^*(\omega)}}$$

### Q17
#### Solution

Notons $\beta$ le coefficient de $x^2$ dans la force de rappel $-m(\omega_p^2x+\beta x^2)\hat u_x$. Puisque $F_x=-\mathrm dV/\mathrm dx$ :

$$\boxed{V(x)=V(0)+\frac{m\omega_p^2}{2}x^2+\frac{m\beta}{3}x^3}$$

Une symétrie de centre $O$ imposerait $V(-x)=V(x)$. **Le terme cubique est incompatible avec cette symétrie si $\beta\ne 0$.**

### Q18
#### Solution

En substituant $x=x_1+x_2$ et en soustrayant l’équation linéaire de $x_1$, il reste

$$\ddot x_2+\Gamma\dot x_2+\omega_p^2x_2=-\beta(x_1^2+2x_1x_2+x_2^2).$$

À l’ordre dominant de la perturbation, on ne conserve à droite que le carré du mouvement non perturbé. Il vient

$$\boxed{\ddot x_2+\Gamma\dot x_2+\omega_p^2x_2+\beta x_1^2=0}$$

### Q19
#### Solution

À partir de $x_1=X_1e^{i\omega t}+X_1^*e^{-i\omega t}$ :

$$x_1^2=X_1^2e^{2i\omega t}+(X_1^*)^2e^{-2i\omega t}+2|X_1|^2.$$

L’équation de $x_2$ est linéaire à coefficients constants, forcée aux seules pulsations $0$ et $\pm2\omega$. Après disparition du transitoire, sa solution réelle est donc de la forme

$$\boxed{x_2(t)=X_2e^{2i\omega t}+X_2^*e^{-2i\omega t}+K}$$

### Q20
#### Solution

On divise chaque coefficient du forçage $-\beta x_1^2$ par $D$ à la pulsation correspondante. Avec $X_1=qE_0/[mD(\omega)]$ et $D(0)=\omega_p^2$ :

$$\boxed{X_2(\omega)=-\frac{\beta(qE_0)^2}{m^2D(\omega)^2D(2\omega)}}$$

$$\boxed{X_2^*(\omega)=-\frac{\beta(qE_0)^2}{m^2[D^*(\omega)]^2D^*(2\omega)}}$$

$$\boxed{K=-\frac{2\beta(qE_0)^2}{m^2\omega_p^2D(\omega)D^*(\omega)}}$$

Le déplacement statique $K$ est réel. Il ne contribue pas au champ filtré à $2\omega$.

### Q21
#### Solution

**Il s’agit de génération de seconde harmonique** : deux photons incidents d’énergie $\hbar\omega$ donnent un photon d’énergie $\hbar(2\omega)$. Le champ rayonné à $2\omega$ est proportionnel à $X_2$, donc à $E_0^2$ ; l’intensité détectée est proportionnelle au carré de l’intensité incidente. Il ne s’agit pas ici de fluorescence.

### IV.B — Laser pulsé Titane-Saphir

### Q22
#### Solution

Il faut lire les deux longueurs d’onde $\lambda_< < \lambda_>$ délimitant la largeur utile de la **bande d’émission**. Si cette bande est exploitée, la relation durée-largeur donne

$$
\begin{aligned}
\Delta\nu&=c\left(\frac{1}{\lambda_<}-\frac{1}{\lambda_>}\right),\\
\tau_c&\sim\frac{\lambda_<\lambda_>}{c(\lambda_>-\lambda_<)}.
\end{aligned}
$$

Les bornes ne sont pas lisibles sur la figure 6 extraite. **L’échelle annoncée dans la suite est $10^{-14}\,\mathrm s$**, soit $10\,\mathrm{fs}$, correspondant à une largeur de l’ordre de $10^{14}\,\mathrm{Hz}$ ; ce n’est pas une mesure indépendante du graphe.

### Q23
#### Solution

On relève $\lambda_0$ au centre de la bande d’émission. Pour donner des résultats numériques adaptables à la lecture manquante, posons $s=\lambda_0/(0{,}80\,\mu\mathrm m)$ ; $0{,}80\,\mu\mathrm m$ est une échelle usuelle du Ti:saphir, non une lecture de la figure. Ainsi

$$\boxed{\omega_0=\frac{2\pi c}{\lambda_0}\simeq \frac{2{,}36\times10^{15}}{s}\,\mathrm{rad\,s^{-1}}}$$

La répétition à la période $T$ fixe l’espacement $\delta\omega$ des raies. La durée $\tau_c$ fixe la largeur $\Delta\omega$ de leur enveloppe. Avec les temps fournis :

$$\boxed{\delta\omega=\frac{2\pi}{T}\simeq 5{,}03\times10^8\,\mathrm{rad\,s^{-1}}}$$

$$\boxed{\Delta\omega\sim\frac{2\pi}{\tau_c}\sim 6\times10^{14}\,\mathrm{rad\,s^{-1}}}$$

La dernière évaluation est un ordre de grandeur, non une égalité exacte entre largeurs à mi-hauteur.

### Q24
#### Solution

Le flux d’énergie est proportionnel au carré du champ, et c’est aussi le carré du champ incident qui commande l’amplitude à $2\omega$. Assimilons l’enveloppe à un créneau de durée $\tau_c$. À même section, la puissance moyenne est proportionnelle à $E_0^2\tau_c/T$ pour le laser pulsé, à $E_{00}^2$ pour le continu. Leur égalité impose

$$\boxed{\frac{E_0^2}{E_{00}^2}\simeq\frac{T}{\tau_c}=1{,}25\times10^6}$$

À puissance moyenne identique, **l’intensité de crête est environ un million de fois plus élevée**, ce qui favorise la réponse non linéaire.

### Q25
#### Solution

Pour $W_0=0{,}50\,\mathrm{mm}$, avec le facteur $s$ défini en Q23 :

$$\boxed{z_R=\frac{\pi W_0^2}{\lambda_0}\simeq\frac{0{,}98\,\mathrm m}{s}}$$

À l’échelle millimétrique de l’objectif, ce faisceau incident, pris dans sa zone de waist, est donc **quasi collimaté**. Son front arrive pratiquement plan et la lentille le focalise au voisinage de son foyer image $F'$.

### Q26
#### Solution

Le faisceau focalisé a pour longueur de Rayleigh $z'_R=\pi W_0'^2/\lambda_0$. La pente asymptotique de son enveloppe est $W'_0/z'_R$. Du côté de la lentille, cette pente est approximativement $W_0/f'_L$, d’où

$$\boxed{W'_0\simeq\frac{\lambda_0 f'_L}{\pi W_0}\simeq 0{,}51\,s\,\mu\mathrm m}$$

La résolution latérale $2W'_0$ est donc d’environ $1{,}0\,s\,\mu\mathrm m$.

### Q27
#### Solution

Sur l’axe, le champ varie comme $[1+(z'/z'_R)^2]^{-1/2}$. L’intensité de seconde harmonique, proportionnelle à la puissance quatrième de ce champ, vérifie

$$\frac{I_{2\omega}(z')}{I_{2\omega}(0)}=\frac{1}{[1+(z'/z'_R)^2]^2}.$$

Le rapport vaut $1/10$ à $|z'|=\Delta z'/2$. La profondeur totale est donc

$$\boxed{\Delta z'=2\,\frac{\pi W_0'^2}{\lambda_0}\sqrt{\sqrt{10}-1}\simeq 3{,}0\,s\,\mu\mathrm m}$$

### Q28
#### Solution

La seconde harmonique est produite efficacement par les structures non centrosymétriques telles que le collagène. Sa dépendance en $I_{\omega_0}^2$ localise l’émission détectable dans un petit volume autour du foyer. On collecte par l’objectif la fraction du rayonnement qui revient de l’échantillon, puis on **sépare le signal à $2\omega_0$ de l’excitation à $\omega_0$** avant photodétection.

Un balayage transversal du foyer fournit une coupe : à chaque position est associée l’intensité mesurée. Un déplacement axial relatif de l’objectif et de l’échantillon permet de répéter le balayage à plusieurs profondeurs. **L’empilement des coupes forme une image tridimensionnelle, avec un contraste intrinsèque et sans colorant.**

## Bilan

La résolution de l’œil combine échantillonnage rétinien et diffraction. Celle du microscope à éclairage cohérent dépend du passage des ordres diffractés, pas du seul grandissement. Le disque de Zernike agit sur le champ direct pour faire apparaître une variation d’intensité linéaire en déphasage. En seconde harmonique, c’est la dépendance quadratique en intensité d’excitation qui assure à la fois l’intérêt du laser pulsé et la localisation du signal près du foyer.
