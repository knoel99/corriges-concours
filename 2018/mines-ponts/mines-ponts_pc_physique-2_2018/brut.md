# Mines-Ponts PC — Physique 2 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve « Électrons et atomes par l’expérience » dure quatre heures, sans calculatrice. Les 33 questions portent successivement sur l’atome de Thomson, la largeur d’une raie d’émission, les interférences électroniques, le recul du césium par absorption de photons, la durée de vie d’un état excité de l’hélium et les populations des niveaux de l’hydrogène. La lecture numérique de la figure 2 est limitée par l’extraction du sujet : on distingue les graduations, mais pas les profils des deux jets.

## Partie I — Modèle classique de Thomson de l’atome

### Q1
#### Solution

Par symétrie sphérique, le champ du noyau est radial et sa norme est constante sur la sphère de centre $O$ et de rayon $r$. Pour $r<a$, la charge intérieure est $e r^3/a^3$, puisque la densité volumique est uniforme. Le théorème de Gauss donne

$$4\pi r^2 E_n(r)=\frac{e r^3}{\varepsilon_0 a^3}.$$

Le champ et la force sur l’électron sont donc

$$\boxed{\vec E_n=\frac{e}{4\pi\varepsilon_0 a^3}\vec r}$$

$$\boxed{\vec F_n=-\frac{e^2}{4\pi\varepsilon_0 a^3}\vec r}.$$

La force est dirigée vers $O$. L’identification à $-m\omega_0^2\vec r$ donne

$$\boxed{\omega_0=\sqrt{\frac{e^2}{4\pi\varepsilon_0 m a^3}}}.$$

### Q2
#### Solution

Sur l’axe du mouvement, on note désormais $r$ l’abscisse **algébrique** de l’électron ; sa distance à $O$ est $|r|$. La dynamique sans pertes donne $\ddot r+\omega_0^2r=0$. Avec les conditions initiales imposées,

$$\boxed{r(t)=r_0\cos(\omega_0t)}.$$

En prenant l’énergie potentielle nulle en $O$, l’énergie mécanique conservée vaut

$$E=\frac{m}{2}\big(\dot r^2+\omega_0^2r^2\big).$$

À l’instant initial, l’électron est au repos, d’où

$$\boxed{E=\frac12 m\omega_0^2r_0^2}.$$

### Q3
#### Solution

Notons $A$ l’amplitude, pratiquement constante sur une période. La moyenne de $\cos^2$ vaut $1/2$, d’où

$$\langle\ddot r^2\rangle=\frac{\omega_0^4 A^2}{2}=\frac{\omega_0^2}{m}E.$$

Le bilan $\dot E=-\langle P\rangle$ et la formule de Larmor donnent

$$\boxed{\dot E=-\Gamma E},\qquad \Gamma=\frac{e^2\omega_0^2}{6\pi\varepsilon_0 m c^3}.$$

Ainsi,

$$\boxed{E(t)=E_0e^{-\Gamma t}},\qquad E_0=\frac12 m\omega_0^2r_0^2.$$

Pour la raie bleue, $\omega_0=2\pi c/\lambda$, donc

$$\boxed{\frac{1}{\Gamma}=\frac{3\varepsilon_0 m c\lambda^2}{2\pi e^2}\simeq1{,}1\times10^{-8}\ \mathrm{s}}.$$

La période $T_{\rm osc}=\lambda/c$ vaut $1{,}6\times10^{-15}\ \mathrm{s}$. La fraction d’énergie perdue par période est de l’ordre de $\Gamma T_{\rm osc}\simeq1{,}5\times10^{-7}$ : la moyenne à amplitude constante est justifiée.

## Partie II — Émission et absorption de rayonnement

### Q4
#### Solution

La projection de la deuxième loi de Newton donne

$$\ddot r+\Gamma\dot r+\omega_0^2r=0,\qquad \Gamma=\alpha\omega_0^2.$$

Comme $\eta=\alpha\omega_0\simeq2{,}4\times10^{-8}$, les racines caractéristiques sont $-\Gamma/2\pm i\omega$, avec $\omega=\sqrt{\omega_0^2-\Gamma^2/4}$. Les deux conditions initiales donnent

$$\boxed{r(t)=r_0e^{-\Gamma t/2}\left[\cos(\omega t)+\frac{\Gamma}{2\omega}\sin(\omega t)\right]}.$$

À l’ordre un en $\eta$, la pulsation n’est pas modifiée et $\Gamma/(2\omega)\simeq\eta/2$. En conservant l’enveloppe d’amortissement, on obtient, à phase $\omega_0t$ fixée,

$$r(t)\simeq r_0e^{-\Gamma t/2}\left[\cos(\omega_0 t)+\frac{\alpha\omega_0}{2}\sin(\omega_0 t)\right].$$

### Q5
#### Solution

L’enveloppe de l’abscisse décroît avec le temps caractéristique

$$\boxed{\frac{2}{\Gamma}=\frac{2}{\alpha\omega_0^2}\simeq2{,}1\times10^{-8}\ \mathrm{s}}.$$

La pseudo-pulsation est $\omega=\omega_0\sqrt{1-\eta^2/4}=\omega_0-\delta\omega$. Le premier terme non nul du décalage est d’ordre deux :

$$\boxed{\delta\omega=\omega_0\left(1-\sqrt{1-\eta^2/4}\right)\simeq\frac{\alpha^2\omega_0^3}{8}}.$$

### Q6
#### Solution

La durée de vie énergétique vaut $1/\Gamma$. Le rayonnement se propageant à $c$, la longueur caractéristique mesurée sur l’enveloppe d’intensité vaut

$$\boxed{L_{\rm nat}^{(I)}=\frac{c}{\Gamma}\simeq3{,}2\ \mathrm{m}}.$$

Si l’on définit la longueur du train par la décroissance à $1/e$ de **l’amplitude du champ**, on trouve $L_{\rm nat}^{(A)}=2c/\Gamma\simeq6{,}4\ \mathrm m$. Le train n’a pas d’extrémité nette. Sa durée caractéristique finie implique que **la lumière n’est pas strictement monochromatique**.

### Q7
#### Solution

La longueur de cohérence naturelle est de plusieurs mètres, très supérieure à la longueur d’onde. **La cohérence temporelle serait donc élevée.** Dans un Michelson, le retard est la différence de marche divisée par $c$ ; les franges garderaient un fort contraste pour des différences de marche de quelques centimètres. Il faudrait au contraire atteindre des différences de marche de l’ordre de plusieurs mètres pour observer une perte notable de contraste due au seul amortissement naturel.

### Q8
#### Solution

En posant $\omega_c=\omega_0-\delta\omega$, on obtient une **lorentzienne** symétrique, maximale en $\omega_c$, décroissant vers zéro de part et d’autre. Pour $S=\mathrm dI/\mathrm d\omega$, quelques points du tracé sont :

| $\omega$ | $\omega_c-\Gamma$ | $\omega_c-\Gamma/2$ | $\omega_c$ | $\omega_c+\Gamma/2$ | $\omega_c+\Gamma$ |
|---|---:|---:|---:|---:|---:|
| $S/S_{\max}$ | $1/5$ | $1/2$ | $1$ | $1/2$ | $1/5$ |

La largeur **totale** à mi-hauteur est donc

$$\boxed{\Delta\omega=\Gamma=\alpha\omega_0^2\simeq9{,}4\times10^7\ \mathrm{rad\,s^{-1}}}.$$

La raie étant étroite, on différentie $\lambda=2\pi c/\omega$ en valeur absolue :

$$\boxed{\Delta\lambda\simeq\frac{2\pi c}{\omega_0^2}\Delta\omega=2\pi c\alpha\simeq1{,}2\times10^{-14}\ \mathrm m}.$$

D’après Q5,

$$\boxed{\frac{\delta\omega}{\Delta\omega}\simeq\frac{\alpha\omega_0}{8}\simeq3{,}0\times10^{-9}}.$$

Le déplacement du centre vers les basses fréquences est négligeable devant la largeur naturelle.

### Q9
#### Solution

L’atome qui se rapproche de l’observateur émet des fronts d’onde qui lui parviennent plus rapprochés dans le temps ; la fréquence reçue augmente. Elle diminue pour un atome qui s’éloigne. Les différentes composantes de vitesse sur la ligne de visée donnent ainsi des fréquences différentes.

Avec $R=N_Ak_B$, la vitesse quadratique moyenne fournit l’ordre de grandeur de la vitesse d’agitation :

$$u\sim\sqrt{\frac{3RT}{M}}\simeq5{,}7\times10^2\ \mathrm{m\,s^{-1}}.$$

La formule du sujet donne $(\Delta\omega)_D\simeq1{,}5\times10^{10}\ \mathrm{rad\,s^{-1}}$, donc

$$\boxed{\frac{\Delta\omega}{(\Delta\omega)_D}\simeq\frac{\alpha\omega_0c}{2u}\simeq6{,}3\times10^{-3}}.$$

Avec la convention spectrale $L_D=c/(\Delta\nu)_D$,

$$\boxed{L_D=\frac{2\pi c}{(\Delta\omega)_D}\simeq0{,}13\ \mathrm m}.$$

Sur l’échelle $c/\Delta\omega$ utilisée pour la longueur énergétique naturelle, la longueur correspondante vaut $2{,}0\ \mathrm{cm}$. À convention identique, la cohérence du gaz est réduite d’un facteur voisin de 160. Il ne s’agit pas d’une réduction de la durée de vie de chaque émetteur.

La largeur Doppler varie comme $\sqrt T$. L’égalité avec la largeur naturelle se produit pour

$$\boxed{T_0=T\left[\frac{\Delta\omega}{(\Delta\omega)_D(T)}\right]^2\simeq1{,}2\times10^{-2}\ \mathrm K}.$$

Pour que l’effet Doppler soit négligeable, il faudrait descendre encore sous ce seuil, très loin des conditions d’un gaz ordinaire à température ambiante.

## Partie III — Expérience de Faget et Fert

### Q10
#### Solution

Dans la zone de recouvrement, les deux ondes provenant de la même source interfèrent. On observe **des franges alternativement riches et pauvres en électrons, parallèles au fil et sensiblement équidistantes** dans l’approximation paraxiale. Par symétrie des deux trajets, la frange centrale est un maximum en l’absence de déphasage additionnel.

### Q11
#### Solution

On assimile le fil à un cylindre très long. À l’extérieur, une surface de Gauss cylindrique coaxiale de longueur $b$ donne $2\pi r b E(r)=\Lambda b/\varepsilon_0$, où $\Lambda>0$ est la charge linéique. En utilisant la valeur du champ à la surface,

$$\boxed{\vec E(r)=E_0\frac{r_0}{r}\,\hat e_r\quad(r\geq r_0)}.$$

Puisque $E_r=-\mathrm dV/\mathrm dr$,

$$\boxed{V(r)=V(r_0)-E_0r_0\ln\!\left(\frac r{r_0}\right)}.$$

### Q12
#### Solution

Le fil doit être au potentiel le plus élevé :

$$\boxed{U=E_0r_0\ln(f/r_0)>0}.$$

Avec le champ nominal $10^6\ \mathrm{V\,m^{-1}}$, le produit $E_0r_0$ vaut $1\ \mathrm V$ et $f/r_0=10^4$. On obtient **$U\simeq9{,}2\ \mathrm V$**, soit $\beta\simeq3{,}1\times10^{-5}\ \mathrm{rad}$.

Si l’on fixe plutôt la cible $\beta=10^{-4}\ \mathrm{rad}$, on élimine $E_0r_0$ par la loi de déviation :

$$U=\frac{mv^2}{e}\frac{\beta}{\pi}\ln(f/r_0)\simeq29\ \mathrm V.$$

Cette cible demande $E_0\simeq3{,}2\times10^6\ \mathrm{V\,m^{-1}}$. Les données sont des ordres de grandeur : **la tension est de l’ordre de la dizaine de volts**, et non la tension d’accélération du canon.

### Q13
#### Solution

**Chaque électron produit un impact localisé.** Les premiers impacts semblent distribués au hasard ; leur accumulation fait apparaître les franges dans l’histogramme des positions. L’interférence ne nécessite pas la présence simultanée de deux électrons.

### Q14
#### Solution

L’onde est une **amplitude de probabilité** ; la densité de détection est proportionnelle à $|\psi_1+\psi_2|^2$. La longueur d’onde de de Broglie est $\lambda_e=h/(mv)$ dans le modèle non relativiste. Avec $mv^2=10^5\ \mathrm{eV}$, on trouve $\lambda_e\simeq5{,}5\times10^{-12}\ \mathrm m$.

À distance $D$ du plan des sources virtuelles, la différence de marche varie comme $sx/D$. Deux maxima successifs sont séparés par

$$\boxed{\delta x=\frac{\lambda_eD}{s}=\frac{hD}{2mv f\beta}}.$$

Pour $D=Z=10f$ et $\beta=10^{-4}\ \mathrm{rad}$, **$\delta x\simeq0{,}27\ \mu\mathrm m$** ; avec le champ nominal de Q12, on trouve $0{,}87\ \mu\mathrm m$. Si la cote $Z$ est prise depuis le fil et non depuis le plan des sources, il faut utiliser $D=Z+f$, soit une augmentation de 10 % pour ces données. À vitesse incidente fixée, $\beta$ est proportionnel à $U$ : **l’interfrange décroît comme $1/U$**.

### Q15
#### Solution

L’augmentation de $U$ accentue la déviation vers l’axe. À distance fil-écran fixée, les faisceaux issus des deux côtés pénètrent plus loin de l’autre côté de l’axe : **le champ d’interférences s’élargit**, tant que les ouvertures ne le limitent pas. Les franges sont donc à la fois plus nombreuses et plus serrées.

### Q16
#### Solution

La vitesse estimée classiquement vaut

$$v=\sqrt{\frac{10^5\times1{,}6\times10^{-19}\ \mathrm J}{m}}\simeq1{,}3\times10^8\ \mathrm{m\,s^{-1}}.$$

Ainsi **$v/c\simeq0{,}44$ n’est pas petit devant 1**. L’approximation non relativiste donne un ordre de grandeur, mais pas une valeur précise de la quantité de mouvement ni de l’interfrange.

## Partie IV — Déviation du césium par un faisceau lumineux

### Q17
#### Solution

Si $\hat u$ est le sens de propagation de la lumière dans le vide, la quantité de mouvement d’un photon est

$$\boxed{\vec p_\gamma=\frac{h\nu}{c}\hat u=\frac{h}{\lambda}\hat u}.$$

### Q18
#### Solution

Le photon incident est transverse au jet. Après absorption, les composantes de la quantité de mouvement de l’atome sont $p_z=mv$ et $p_x=h/\lambda$, en orientant $x$ dans le sens de la lumière. Ainsi,

$$\boxed{\tan\theta=\frac{h}{m\lambda v}}.$$

Avec $m=M_{\rm Cs}/N_A\simeq2{,}2\times10^{-25}\ \mathrm{kg}$, on trouve $\theta\simeq1{,}1\times10^{-5}\ \mathrm{rad}$. Au détecteur,

$$\boxed{\delta x=d\tan\theta=\frac{dh}{m\lambda v}\simeq7{,}9\ \mu\mathrm m}.$$

### Q19
#### Solution

Les impulsions des photons absorbés s’ajoutent dans le même sens ; le recul de réémission spontanée est nul **en moyenne** sur le jet en l’absence de direction privilégiée de réémission. Si $\bar x_1$ et $\bar x_2$ sont les centres des distributions non irradiée et irradiée,

$$\boxed{N_\gamma\simeq\frac{\bar x_2-\bar x_1}{7{,}9\ \mu\mathrm m}}.$$

Une graduation de déplacement de $100\ \mu\mathrm m$ représente donc **environ 13 photons**. Le tracé des profils n’est pas conservé dans l’extrait : on ne peut pas attribuer une séparation numérique déterminée aux deux centres.

### Q20
#### Solution

Notons $D_2$ la distance de la seconde fente au détecteur. Pour des passages aux abscisses $x_1,x_2$ dans les deux fentes, l’abscisse d’arrivée sans irradiation est

$$x=x_2+\frac{D_2}{\ell}(x_2-x_1).$$

Chaque abscisse de passage varie entre $-\epsilon/2$ et $+\epsilon/2$. La largeur géométrique totale possible du jet est donc $\epsilon(1+2D_2/\ell)$. Le balayage par le fil de diamètre $w=10\ \mu\mathrm m$ ajoute $w$ à la largeur du **support** de la réponse. Même pour un jet parallèle uniforme de largeur $\epsilon=w$, la réponse est triangulaire, de support $20\ \mu\mathrm m$ et de **largeur à mi-hauteur $10\ \mu\mathrm m$**. La divergence finie élargit ce profil ; $\ell$ n’est pas chiffré.

Pour le jet irradié, à cette largeur s’ajoutent les **fluctuations du nombre d’absorptions**, le **recul de direction aléatoire lors des réémissions**, la dispersion des vitesses longitudinales et celle des positions d’absorption sur la longueur $a$. Les atomes n’acquièrent donc ni la même impulsion transverse ni le même déplacement au détecteur.

## Partie V — Mesures expérimentales de la durée de vie de certains états excités de l’hélium

### Q21
#### Solution

**Le libre parcours moyen doit être grand devant la longueur utile du jet.** Une collision avec le gaz résiduel peut dévier un atome, modifier sa vitesse ou le désexciter sans émission du photon étudié. Le profil lumineux ne traduirait plus la seule décroissance spontanée au cours d’un vol balistique.

### Q22
#### Solution

Un atome neutre ne subit pas de force de translation dans le champ électrique uniforme du condensateur. **L’ionisation permet de l’accélérer par la force $e\vec E$** ; sa neutralisation ultérieure prépare l’atome rapide dans l’état excité recherché.

### Q23
#### Solution

L’énergie du photon de désexcitation vaut $E_2-E_1=2{,}7\ \mathrm{eV}$. Sa longueur d’onde dans le vide est

$$\boxed{\lambda=\frac{hc}{E_2-E_1}\simeq4{,}6\times10^{-7}\ \mathrm m}.$$

Il s’agit de lumière bleue.

### Q24
#### Solution

Le travail accélérateur sur un cation $\mathrm{He}^+$ est $eU$. L’énergie cinétique initiale étant négligeable et $m_{\rm He}\simeq M_{\rm He}/N_A$,

$$\boxed{v=\sqrt{\frac{2eU}{m_{\rm He}}}\simeq1{,}8\times10^6\ \mathrm{m\,s^{-1}}}.$$

On néglige le changement de vitesse lors de la capture de l’électron.

### Q25
#### Solution

La probabilité de désexcitation dans l’intervalle est la diminution de la probabilité de survie :

$$\boxed{P(t)-P(t+\mathrm dt)\simeq\frac{1}{\tau}e^{-t/\tau}\,\mathrm dt}.$$

Le mouvement est uniforme à partir de la zone de préparation, donc $z=vt$. La probabilité de désexcitation dans la tranche spatiale vaut

$$\boxed{\mathrm dP_{\rm dés}=\frac{1}{v\tau}e^{-z/(v\tau)}\,\mathrm dz}.$$

### Q26
#### Solution

Le débit d’atomes préparés est $n^\ast Sv$, avec $n^\ast$ la densité à l’entrée du trajet de désexcitation. On multiplie ce débit par la probabilité de Q25, l’énergie d’un photon et la fraction collectée :

$$\boxed{\mathrm dI(z)=K(E_2-E_1)\frac{n^\ast S}{\tau}\,e^{-z/(v\tau)}\,\mathrm dz}.$$

### Q27
#### Solution

L’intensité par unité de longueur a la forme $i(z)=i(0)e^{-z/(v\tau)}$. Sa tangente à l’origine a pour équation $y=i(0)[1-z/(v\tau)]$. Elle s’annule pour $\ell=v\tau$. Avec $\ell=4{,}2\ \mathrm{cm}$,

$$\boxed{\tau=\frac{\ell}{v}\simeq2{,}4\times10^{-8}\ \mathrm s}.$$

## Partie VI — Irradiation d’une vapeur d’hydrogène atomique

### Q28
#### Solution

Les deux niveaux initiaux ont des énergies de liaison différentes. Un même photon laisse donc **deux énergies cinétiques possibles** au photoélectron dans le référentiel de l’atome, d’où deux pics. Dans le laboratoire, la vitesse initiale de l’atome s’ajoute vectoriellement à la vitesse d’éjection. La dispersion d’une composante de cette vitesse thermique croît comme $\sqrt{k_BT/M}$ : **les pics s’élargissent quand la température augmente**.

### Q29
#### Solution

En prenant l’énergie nulle à l’ionisation,

$$\boxed{E_n=-\frac{E_i}{n^2}}.$$

Dans le référentiel de l’atome initial, en négligeant le recul de l’ion lourd, $mv_n^2/2=h\nu+E_n$ pour un photoélectron non relativiste. Ainsi,

$$\boxed{v_1=\sqrt{\frac{2(h\nu-E_i)}{m}}}$$

$$\boxed{v_2=\sqrt{\frac{2(h\nu-E_i/4)}{m}}}.$$

L’électron issu du niveau 2, moins lié, est le plus rapide.

### Q30
#### Solution

Avec la loi de population donnée, le rapport vaut $\exp[-(E_2-E_1)/(k_BT)]$. Comme $E_2-E_1=3E_i/4$,

$$\boxed{T=\frac{3E_i}{4k_B\ln(10^5)}\simeq1{,}0\times10^4\ \mathrm K}.$$

C’est un ordre de grandeur réaliste pour la photosphère d’une étoile plus chaude que le Soleil, dont la température de surface est voisine de $5{,}8\times10^3\ \mathrm K$. Ici $k_BT\simeq0{,}89\ \mathrm{eV}$, bien inférieur à l’écart des deux niveaux. Cette estimation porte sur l’hydrogène neutre et néglige, à ce stade, les dégénérescences.

### Q31
#### Solution

Dans le modèle à deux niveaux, la normalisation est $N=N(E_1)+N(E_2)$. D’où

$$\boxed{C=\frac{N}{\exp[E_i/(k_BT)]+\exp[E_i/(4k_BT)]}}.$$

### Q32
#### Solution

Pour un même $n$, le nombre quantique orbital prend les valeurs $l=0,\ldots,n-1$. Il y a $2l+1$ valeurs du nombre quantique magnétique et deux états de spin par orbitale. Par conséquent,

$$\boxed{g_n=2\sum_{l=0}^{n-1}(2l+1)=2n^2}.$$

C’est le nombre d’états à un électron de la couche, non le nombre d’électrons présents dans un atome d’hydrogène. En comptant chaque état avec son poids de Boltzmann, on obtient formellement

$$C=\frac{N}{\displaystyle\sum_{n=1}^{\infty}2n^2\exp\!\left(\frac{E_i}{n^2k_BT}\right)}.$$

Le terme général est équivalent à $2n^2$. **La série diverge : aucune constante $C$ ne normalise ces populations à un nombre fini $N>0$.**

### Q33
#### Solution

Le rayon caractéristique est $r_n=r_1n^2$. Dans une vapeur de volume $V$ contenant $N$ atomes, l’espacement typique est $b\sim(V/N)^{1/3}$. Dès que $r_n$ est de l’ordre de $b$, l’électron ne peut plus être décrit par un état lié de l’atome isolé : les voisins perturbent fortement les états très étendus. Une coupure physique d’ordre

$$\boxed{n_{\max}\sim\sqrt{b/r_1}}$$

remplace alors la somme infinie par une somme finie. Seule la dépendance en $n^2$ est nécessaire ; en unités SI, le rayon de Bohr s’écrit $r_1=4\pi\varepsilon_0\hbar^2/(me^2)$.

## Bilan

L’amortissement de l’amplitude et celui de l’énergie diffèrent d’un facteur deux ; la largeur naturelle est fixée par $\Gamma$, non par le très petit décalage du centre de raie. Dans les jets atomiques, le déplacement **moyen** renseigne sur l’impulsion reçue, tandis que la **largeur** renseigne sur les dispersions et sur l’appareil de mesure. Enfin, le vol uniforme convertit une durée de vie en longueur $v\tau$, et la taille finie des états atomiques physiquement accessibles est essentielle à la normalisation des populations.
