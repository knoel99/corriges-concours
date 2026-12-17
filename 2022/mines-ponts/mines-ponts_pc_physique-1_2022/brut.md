# Mines-Ponts PC — Physique 1 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8b7f6085d02dc48eb9934ca1f8d5d8171a92005b#diff-558a404d52bb9726e10d80ba8f165c1656c4a21f53117748892c466535e1c667) |

## Présentation du sujet

L’épreuve « Mesures optiques de propriétés mécaniques » comporte 26 questions, à traiter en 3 heures sans calculatrice. La partie I relie la dynamique d’un système de deux étoiles à la mesure de leur séparation angulaire. La partie II compare une estimation mécanique de la structure fine de la raie rouge de l’hydrogène à une mesure par interférométrie. Dans les deux expériences, l’information recherchée se lit dans le **contraste** des franges.

## Partie I — Les étoiles binaires et leur mesure

### I.A — Structure gravitationnelle d’une étoile binaire

### I.A.1 — Un premier modèle très simple

### Q1
#### Solution

Soit $\vec e_r$ le vecteur unitaire de $O$ vers $B$. Les étoiles sont séparées de $2r$. La force gravitationnelle sur $B$ est dirigée vers $A$ :

$$\boxed{\vec F_B=-\frac{GM^2}{4r^2}\vec e_r}$$

Par action et réaction, $\vec F_A=-\vec F_B$. En prenant l’énergie potentielle nulle à distance infinie, l’énergie de l’unique paire, à la distance $2r$, vaut

$$\boxed{E_p(r)=-\frac{GM^2}{2r}}$$

### Q2
#### Solution

La force sur $B$ est radiale et son accélération est centripète. Avec $\omega=2\pi/T_1$, l’équation radiale donne $Mr\omega^2=GM^2/(4r^2)$, d’où

$$\boxed{T_1=4\pi\sqrt{\frac{r^3}{GM}}}$$

On peut aussi écrire $T_1^2=4\pi^2(2r)^3/(2GM)$. Pour $2r=1\,\mathrm{UA}$, le numérateur est celui de la loi de Kepler pour la Terre, mais la masse totale est le double de celle du Soleil, la masse terrestre étant négligeable. Ainsi $T_1\simeq T_0/\sqrt{2}$, soit **environ $0{,}71$ an**.

Le calcul direct avec les valeurs arrondies de $G$, $M$ et de l’unité astronomique donne $0{,}70$ an à deux chiffres significatifs.

### Q3
#### Solution

Chaque étoile a la vitesse $r\omega$. L’énergie cinétique totale vaut $Mr^2\omega^2=GM^2/(4r)$. En ajoutant l’énergie potentielle de la paire :

$$\boxed{E_m=-\frac{GM^2}{4r}}$$

Cette énergie est négative : **le système est lié**, puisque deux étoiles infiniment éloignées auraient une énergie totale positive ou nulle avec la référence choisie.

### I.A.2 — Généralisation partielle du modèle

### Q4
#### Solution

Comme $\vec R=\overrightarrow{AB}$ est dirigé de $A$ vers $B$, la loi de Newton s’écrit

$$\boxed{\vec F_B=-Gm_A m_B\frac{\vec R}{R^3}}$$

La force sur $A$ est $\vec F_A=-\vec F_B$. **Ces forces d’interaction ne dépendent pas du référentiel** en mécanique newtonienne : elles dépendent des masses et de la position relative instantanée.

### Q5
#### Solution

Les seules forces sont intérieures et leur somme est nulle. Le théorème du centre de masse, appliqué dans le référentiel galiléen initial, donne $(m_A+m_B)\vec a_G=\vec 0$. Le référentiel $(Gxyz)$, d’axes parallèles à ceux de $(\Omega xyz)$, est donc en translation rectiligne uniforme par rapport à celui-ci : **il est galiléen**.

### Q6
#### Solution

La définition du barycentre donne $m_A\overrightarrow{GA}+m_B\overrightarrow{GB}=\vec 0$. En utilisant $\vec R=\overrightarrow{GB}-\overrightarrow{GA}$, il vient

$$\boxed{\overrightarrow{GB}=\frac{m_A}{m_A+m_B}\vec R}$$

$$\boxed{\overrightarrow{GA}=-\frac{m_B}{m_A+m_B}\vec R}$$

La soustraction des équations de Newton, chacune divisée par la masse de l’étoile correspondante, donne

$$\boxed{\ddot{\vec R}=\frac{\vec F_B}{m_B}-\frac{\vec F_A}{m_A}=-G(m_A+m_B)\frac{\vec R}{R^3}}$$

Avec le signe moins déjà présent dans la relation demandée, on lit **$K=G(m_A+m_B)$ et $n=3$**.

### Q7
#### Solution

Le mouvement relatif est képlérien, de paramètre gravitationnel $G(m_A+m_B)$. Une orbite liée non collisionnelle est une ellipse, cercle compris. Si $a_{\rm rel}$ est le **demi-grand axe de l’orbite relative** décrite par $\vec R$, la troisième loi de Kepler donne

$$\boxed{T_2=2\pi\sqrt{\frac{a_{\rm rel}^3}{G(m_A+m_B)}}}$$

Les deux positions barycentriques étant proportionnelles à $\vec R$, les deux étoiles ont cette même période. On a $a_{\rm rel}=a_A+a_B$, somme des demi-grands axes barycentriques. Le cas radial de collision de deux points matériels est exclu de la description orbitale.

### I.B — Mesure de l’écartement angulaire des étoiles doubles

### Q8
#### Solution

Avec l’échelle de diffraction fournie et aux petits angles,

$$\boxed{\theta_{\min}\simeq\frac{\lambda_0}{d}\simeq 1{,}1\times10^{-7}\ \mathrm{rad}}$$

Pour une séparation réelle $D=1\,\mathrm{UA}$, la séparation angulaire est au plus $D/L$, l’égalité correspondant à une séparation perpendiculaire à la ligne de visée. Dès que $L>L_{\max}$, même cette valeur maximale est insuffisante, avec

$$L_{\max}=\frac{D}{\theta_{\min}}\simeq\frac{Dd}{\lambda_0}$$

$$\boxed{L_{\max}\simeq 1{,}4\times10^2\ \mathrm{AL}}$$

### Q9
#### Solution

**Théorème de Malus-Dupin :** les rayons d’un faisceau issu d’un point restent orthogonaux aux surfaces d’onde après une suite de réflexions et de réfractions. Le chemin optique depuis la source est constant sur une même surface d’onde.

On note $a$ l’écartement transverse des deux faisceaux de sortie. On oriente l’abscisse $x$ du plan focal, d’origine $F'$, dans le sens de $M'_1$ vers $M'_2$.

Pour $A$ sur l’axe, les voies ont même chemin jusqu’à $F'$. En remontant les rayons depuis $P$, on obtient une onde plane inclinée d’un angle $\beta$ tel que $\tan\beta=x/f'$. La différence de marche est la projection de la base de sortie sur cette direction.

$$\boxed{\delta_A=(AM_1P)-(AM_2P)=a\sin\beta\simeq\frac{ax}{f'}}$$

L’interfrange correspond à une augmentation de $\lambda_0$ de la différence de marche :

$$\boxed{i=\frac{\lambda_0 f'}{a}\simeq 7{,}3\ \mu\mathrm m}$$

Les franges sont très serrées dans le plan focal ; leur observation exige un grossissement ou un détecteur de résolution spatiale suffisante.

### Q10
#### Solution

Les deux voies issues de $A$ sont cohérentes et contribuent à égalité. En dehors du facteur commun d’enveloppe de diffraction, la formule des interférences à deux ondes donne

$$\boxed{I_A(P)=2I_{0A}\left[1+\cos\left(\frac{2\pi ax}{\lambda_0 f'}\right)\right]}$$

L’éclairement varie donc entre zéro et $4I_{0A}$.

### Q11
#### Solution

**Les étoiles sont mutuellement incohérentes** : leurs émissions sont indépendantes, même à longueur d’onde identique. En revanche, chacune interfère avec elle-même par les deux voies.

Soit $b$ la distance entre les centres de $M_1$ et $M_2$. Sur la figure 4, pour $\theta>0$, le rayon incident de $B$ descend dans le sens de la propagation.

Le produit scalaire de sa direction unitaire avec $\overrightarrow{M_2M_1}$ donne la contribution d’entrée $b\sin\theta$. Ainsi

$$\boxed{\delta_B=\delta_A+b\sin\theta\simeq\delta_A+b\theta}$$

### Q12
#### Solution

Posons $\phi=2\pi x/i$ et $\psi=2\pi b\sin\theta/\lambda_0$. Avec $I_{0B}$ rapporté à une voie comme $I_{0A}$, on additionne les éclairements :

$$I(P)=2(I_{0A}+I_{0B})+2I_{0A}\cos\phi+2I_{0B}\cos(\phi+\psi)$$

D’après le formulaire, le carré de l’amplitude de la somme des deux cosinus pondérés, avant le facteur 2, vaut $(I_{0A}+I_{0B})^2-4I_{0A}I_{0B}\sin^2(\psi/2)$. On obtient ainsi

$$I(P)=K\left[1+V(\theta)\cos\left(2\pi\frac{x-x_0}{\Delta x}\right)\right]$$

avec $K=2(I_{0A}+I_{0B})$, $\Delta x=\lambda_0 f'/a$ et, aux petits angles,

$$\boxed{V(\theta)=\sqrt{1-\frac{4I_{0A}I_{0B}}{(I_{0A}+I_{0B})^2}\sin^2\left(\frac{\pi b\theta}{\lambda_0}\right)}}$$

### Q13
#### Solution

**$\Delta x$ est l’interfrange ; $x_0$ est l’abscisse d’un maximum**, définie modulo $\Delta x$ lorsque $V\ne 0$. Le contraste mesuré par $(I_{\max}-I_{\min})/(I_{\max}+I_{\min})$ vaut $V$.

En faisant varier la base d’entrée $b$ depuis les petites valeurs, le premier minimum de contraste est obtenu pour $b_1|\theta_\parallel|=\lambda_0/2$, où $\theta_\parallel$ est la séparation angulaire projetée sur la base. Ainsi

$$\boxed{|\theta_\parallel|\simeq\frac{\lambda_0}{2b_1}}$$

Ce minimum n’est nul que pour des étoiles de même éclat. Plusieurs orientations de base donnent accès à la séparation sur le ciel. **Des mesures répétées de la position relative** peuvent révéler une orbite périodique projetée, contrairement à un simple alignement fortuit. Une mesure instantanée ne suffit pas à conclure.

### Q14
#### Solution

Soit $\ell_\perp$ la largeur utile d’un miroir auxiliaire, projetée perpendiculairement au faisceau dans la direction des franges à compter. La demi-largeur du lobe central de diffraction est $X\simeq f'\lambda_0/\ell_\perp$. De chaque côté, les maxima d’ordres $k$ utiles vérifient $ki<X$, soit $k<a/\ell_\perp$.

Pour **une dizaine en tout**, soit cinq de chaque côté, il faut $\ell_\perp<a/5=0{,}50\ \mathrm m$. Sur la figure 4, les miroirs font un angle de $45^\circ$ avec le faisceau axial. Une largeur $\ell$ mesurée sur le miroir se projette selon $\ell_\perp=\ell/\sqrt{2}$. On choisit donc $\ell$ un peu inférieure à la borne

$$\boxed{\frac{\sqrt{2}\,a}{5}\simeq0{,}71\ \mathrm m}$$

Un maximum situé au premier zéro de diffraction n’est plus observable.

## Partie II — La raie rouge de l’hydrogène

### II.A — Les raies d’émission de l’atome d’hydrogène

### II.A.1 — Le modèle de Bohr et les raies de Balmer

### Q15
#### Solution

Posons $k=e^2/(4\pi\varepsilon_0)$. La force coulombienne $\vec F=-k\vec e_r/r^2$ est centrale, donc de moment nul en $O$. Le moment cinétique $\vec L_O=\vec r\times m_e\vec v$ est constant.

Puisque $\vec r$ est perpendiculaire à $\vec L_O$, **le mouvement a lieu dans le plan fixe passant par $O$ et normal à $\vec L_O$**. Si le moment cinétique est nul, le mouvement est rectiligne radial. On notera $\sigma=\|\vec L_O\|$.

### Q16
#### Solution

L’énergie mécanique est conservée, avec une énergie coulombienne $-k/r$. En coordonnées polaires orientées dans le sens du mouvement, $\sigma=m_e r^2\dot\varphi$. En remplaçant la vitesse orthoradiale dans l’énergie cinétique, on obtient

$$\frac12m_e\dot r^2+U_{\rm eff}(r)=E=\text{constante}$$

$$\boxed{U_{\rm eff}(r)=\frac{\sigma^2}{2m_e r^2}-\frac{e^2}{4\pi\varepsilon_0 r}}$$

### Q17
#### Solution

À $\sigma$ fixé non nul, le minimum est un **équilibre radial stable**. Si $\dot r=0$ à ce minimum, la trajectoire est circulaire. L’équation $U'_{\rm eff}(r_c)=0$ donne $kr_c=\sigma^2/m_e$, et $U''_{\rm eff}(r_c)=k/r_c^3>0$. Ainsi

$$\boxed{r_c=\frac{4\pi\varepsilon_0 \sigma^2}{m_e e^2}}$$

L’énergie de l’orbite est $U_{\rm eff}(r_c)=-k/(2r_c)$, soit

$$\boxed{E_c=-\frac{m_e e^4}{2(4\pi\varepsilon_0)^2\sigma^2}}$$

### Q18
#### Solution

La quantification $\sigma=n\hbar$ donne $E_n=-m_e e^4/(8\varepsilon_0^2h^2 n^2)$. L’énergie positive du photon émis lors du passage de $3$ à $2$ vaut

$$\Delta E=\frac{m_e e^4}{8\varepsilon_0^2h^2}\left(\frac14-\frac19\right)$$

$$\boxed{\Delta E=\frac{5m_e e^4}{288\varepsilon_0^2h^2}}$$

Comme $\Delta E=hc/\lambda_0$,

$$\boxed{\lambda_0=\frac{288\varepsilon_0^2 h^3 c}{5m_e e^4}}$$

On trouve environ $3{,}0\times10^{-19}\ \mathrm J$ pour le photon, soit une longueur d’onde de $6{,}6\times10^{-7}\ \mathrm m$ dans le rouge.

### II.A.2 — Une correction relativiste

### Q19
#### Solution

$e^2/(4\pi\varepsilon_0)$ et $\hbar c$ s’expriment tous deux en $\mathrm{J\,m}$. La constante de structure fine est **sans dimension**. Les données donnent

$$\boxed{\alpha=\frac{e^2}{2\varepsilon_0 hc}\simeq 7{,}3\times10^{-3}}$$

Son ordre de grandeur est $10^{-2}$.

### Q20
#### Solution

En posant $\beta=v/c$ et en développant $(1-\beta^2)^{-1/2}$ autour de zéro :

$$E=mc^2\left[1+\frac12\beta^2+\frac38\beta^4+o(\beta^4)\right]$$

**$E_0=mc^2$ est l’énergie de repos** ; **$\kappa=m/2$** donne pour deuxième terme l’énergie cinétique newtonienne. Le coefficient du premier terme correctif est

$$\boxed{\mu=\frac{3m}{8c^2}}$$

### Q21
#### Solution

Sur l’orbite circulaire, $m_ev^2=k/r$ et $\sigma=m_evr$, donc $v=k/\sigma$. Pour $\sigma=n\hbar$, il vient $v_n/c=\alpha/n$.

Le terme en $v^4$ est, relativement au terme cinétique en $v^2$, d’ordre $v^2/c^2$. L’énergie de liaison est elle-même de l’ordre de $m_ev^2$. L’énergie de repos disparaît des différences de niveaux. Pour les niveaux $2$ et $3$ fixés, on en déduit

$$\boxed{p=2}$$

L’échelle relative est **$\alpha^2\simeq5{,}3\times10^{-5}$**, à un facteur numérique près dépendant des niveaux. Il ne s’agit pas d’un calcul du dédoublement exact.

### II.B — Spectrométrie interférentielle

### II.B.1 — La méthode de Michelson

### Q22
#### Solution

La compensatrice est du côté du bras fixe. Voici les parcours, en omettant les portions communes ; $R$ et $T$ désignent réflexion et transmission :

```text
Bras fixe   : R sur la face (1) → C → Mf → C → T par S → sortie
Bras mobile : T par S → Mm → verre de S → R sur (1) → verre de S → sortie
```

Le bras fixe traverse une fois le verre de S ; le bras mobile le traverse trois fois, dont deux lors de la réflexion vue du côté du verre. Les deux passages dans C sur le bras fixe rétablissent l’égalité. **La face semi-réfléchissante de S est donc la face supérieure (1), tournée vers C.** En égalisant les épaisseurs de verre traversées à même incidence, C compense aussi la différence de phase due à la dispersion du verre.

### Q23
#### Solution

L’image d’un miroir par la séparatrice est parallèle à l’autre miroir : l’interféromètre est en **lame d’air**. La différence de marche $2e_{\rm air}\cos j$ dépend de l’inclinaison $j$, pas du point d’incidence. Avec la source étendue, on observe des **franges d’égale inclinaison, circulaires, localisées à l’infini**, donc dans le plan focal image d’une lentille convergente placée en sortie. Au contact optique, le champ est uniforme.

### Q24
#### Solution

Sur l’axe, le déplacement $vt$ du miroir modifie le chemin aller-retour de $2vt$ depuis le contact optique. Les voies fournissent chacune $I_0$. Avec la convention d’un contact brillant en sortie,

$$\boxed{I(t)=2I_0\left[1+\cos\left(\frac{4\pi vt}{\lambda_0}\right)\right]}$$

Une phase instrumentale constante s’ajouterait à l’argument du cosinus ; elle ne change pas la période, $\lambda_0/(2|v|)$.

### II.B.2 — La mesure de la structure fine de la raie rouge

### Q25
#### Solution

Les deux raies fournissent des éclairements qui s’ajoutent. Leurs modulations ont pour phases $\phi_j=4\pi vt/\lambda_j$. Le contraste local est l’amplitude de modulation divisée par le niveau moyen :

$$C(t)=\frac{\sqrt{I_1^2+I_2^2+2I_1I_2\cos(\phi_1-\phi_2)}}{I_1+I_2}$$

Posons $\Delta\lambda=\lambda_2-\lambda_1$. Au premier ordre, $1/\lambda_1-1/\lambda_2\simeq\Delta\lambda/\lambda_0^2$. Avec l’identité du cosinus de l’angle double, on obtient

$$\boxed{C(t)\simeq\sqrt{1-\frac{4I_1I_2}{(I_1+I_2)^2}\sin^2\left(\frac{2\pi vt\,\Delta\lambda}{\lambda_0^2}\right)}}$$

Les modulations en phase donnent **$C_{\max}=1$**. En opposition de phase et puisque $I_1>I_2$, elles donnent

$$\boxed{C_{\min}=\frac{I_1-I_2}{I_1+I_2}}$$

### Q26
#### Solution

L’inversion de la formule précédente donne

$$\boxed{\frac{I_2}{I_1}=\frac{1-C_{\min}}{1+C_{\min}}\simeq0{,}74}$$

Le contraste décroît depuis le contact : il s’agit du **premier minimum**. Pour le déplacement $x=8{,}5\ \mathrm{mm}$, l’argument du sinus de Q25 atteint $\pi/2$ en valeur absolue. On en tire

$$\boxed{\frac{|\Delta\lambda|}{\lambda_0}\simeq\frac{\lambda_0}{4x}\simeq1{,}9\times10^{-5}}$$

Cela représente $|\Delta\lambda|\simeq 0{,}013\ \mathrm{nm}$. Comme l’énergie d’un photon varie en $1/\lambda$, l’écart relatif en énergie a le même module au premier ordre. **La mesure est du même ordre que $\alpha^2$**, sans que cette estimation mécanique explique à elle seule la structure des raies.

## Bilan

Pour les étoiles, la période dépend du demi-grand axe **relatif** et de la somme des masses. En optique, la base de sortie fixe l’interfrange, tandis que la base d’entrée au premier minimum de contraste mesure la séparation angulaire. Pour l’hydrogène, c’est le déplacement du miroir jusqu’au premier minimum qui mesure la séparation spectrale : la valeur relative $1{,}9\times10^{-5}$ est comparable à l’échelle relativiste attendue.
