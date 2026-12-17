# Centrale-Supélec PC — Physique 1 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve (4 h, calculatrice autorisée) relie trois échelles : la déformation du nuage électronique d’un atome, l’interaction entre deux atomes distants de quelques micromètres et la focalisation d’un laser permettant de les positionner. La partie I établit une loi d’interaction ; la partie II explique l’intérêt des états de Rydberg ; la partie III distingue pression de radiation et force de piégeage, puis confronte l’interaction au modèle. Les relevés expérimentaux dont les points ne sont pas visibles dans l’extrait sont traités sans leur attribuer de valeurs fictives.

## Partie I — Étude de la force de van der Waals

**I.A — Dipôle électrostatique**

### Q1
#### Solution

Un dipôle est constitué de deux charges opposées $-q$ en $N$ et $+q$ en $P$, séparées d’une distance non nulle. Son moment dipolaire est **orienté de la charge négative vers la charge positive** :

$$\boxed{\vec p=q\,\overrightarrow{NP}}$$

Il s’exprime en $\mathrm{C\,m}$. Pour une distribution neutre plus générale, $N$ et $P$ sont les barycentres respectifs des charges négatives et positives, de charges totales $-q$ et $+q$.

### Q2
#### Solution

La molécule d’eau possède un **dipôle permanent** dirigé, suivant la bissectrice de l’angle H–O–H, de l’oxygène vers les hydrogènes. Son moment vaut environ $1{,}85$ debye, soit **$6{,}2\times10^{-30}\ \mathrm{C\,m}$**.

**I.B — Potentiel et champ du dipôle**

### Q3
#### Solution

L’origine étant située au voisinage des charges, la distance d’observation doit être grande devant la taille $s$ de la distribution : **$r=OM\gg s$**. On peut alors négliger les termes d’ordre supérieur au terme dipolaire dans le potentiel.

### Q4
#### Solution

Avec $\vec p$ comme axe polaire, $V=p\cos\theta/(4\pi\varepsilon_0r^2)$. Dans $\vec E=-\overrightarrow{\mathrm{grad}}\,V$, la composante azimutale est nulle ; les deux autres sont $-\partial_r V$ et $-r^{-1}\partial_\theta V$. Ainsi :

$$\boxed{\vec E(M)=\frac{p}{4\pi\varepsilon_0r^3}\left(2\cos\theta\,\vec u_r+\sin\theta\,\vec u_\theta\right)}$$

### Q5
#### Solution

Coupe par un plan contenant le dipôle, $\vec p$ dirigé vers la droite :

```text
            ╭────────←────────╮
            ↓                 ↑
→───────── (−) ──────←────── (+) ─────────→
            ↑                 ↓
            ╰────────←────────╯
```

Les lignes **sortent de la charge positive et entrent dans la charge négative**. On complète le dessin par révolution autour de l’axe des charges. Dans l’approximation ponctuelle, les lignes hors de l’axe ont pour équation $r=C\sin^2\theta$, avec $C>0$.

**I.C — Polarisabilité d’un atome**

### Q6
#### Solution

Le champ décale le barycentre des charges négatives en sens opposé au champ par rapport à celui des charges positives. Le moment induit est donc de même sens que $\vec E_{\mathrm{ext}}$. Pour un atome isotrope, sans moment permanent et faiblement perturbé, la réponse au premier ordre est linéaire, d’où $\vec p_{\mathrm{ind}}=\alpha\varepsilon_0\vec E_{\mathrm{ext}}$ avec **$\alpha>0$**. Comme $\varepsilon_0 E$ s’exprime en $\mathrm{C\,m^{-2}}$, **$\alpha$ s’exprime en $\mathrm{m^3}$**.

### Q7
#### Solution

Notons $\vec r$ la position de l’électron par rapport à $O$. Pour $r<a$, la charge positive intérieure à la sphère de Gauss de rayon $r$ est $e r^3/a^3$. Par symétrie sphérique et par le théorème de Gauss, le champ de la sphère vaut $e\vec r/(4\pi\varepsilon_0a^3)$. Par conséquent :

$$\boxed{\vec F=-k_T\vec r},\qquad k_T=\frac{e^2}{4\pi\varepsilon_0a^3}$$

C’est une **force de rappel harmonique isotrope** ; le centre est une position d’équilibre stable.

### Q8
#### Solution

La force supplémentaire est $-e\vec E_{\mathrm{ext}}$. L’annulation de la force totale donne :

$$\boxed{\vec r_{\mathrm{eq}}=-\frac{4\pi\varepsilon_0a^3}{e}\,\vec E_{\mathrm{ext}}}$$

L’électron est décalé à l’opposé du champ. La solution est intérieure si $E_{\mathrm{ext}}<e/(4\pi\varepsilon_0a^2)$.

### Q9
#### Solution

La charge positive étant centrée en $O$, $\vec p_{\mathrm{ind}}=-e\vec r_{\mathrm{eq}}$. La comparaison avec (I.1) donne :

$$\boxed{\alpha=4\pi a^3}$$

En prenant comme échelle de rayon celle de l’hydrogène, $a=a_0=52{,}92\ \mathrm{pm}$, on obtient $\alpha\simeq1{,}9\times10^{-30}\ \mathrm{m^3}$. C’est une estimation du modèle, non une mesure.

**I.D — Interactions entre atomes de rubidium**

### Q10
#### Solution

Un moment moyen nul n’exclut pas des **fluctuations du dipôle électronique**. Une fluctuation du premier atome produit un champ qui polarise le second. Les deux dipôles sont alors corrélés : même si chacun est nul en moyenne, leur énergie d’interaction ne l’est pas. C’est le mécanisme de dispersion de London.

### Q11
#### Solution

Sur l’axe, l’énergie d’un dipôle de composante $p_2$ dans le champ de composante $E_1$ est $-p_2E_1(x)$. Pour calculer la force sur ce dipôle, on dérive par rapport à sa position **à moment donné** :

$$\boxed{\vec F_{1/2}=-\left.\frac{\partial(-p_2E_1)}{\partial x}\right|_{p_2}\vec e_x=p_2\frac{\mathrm d E_1}{\mathrm d x}\vec e_x}$$

On pourra ensuite remplacer $p_2$ par sa valeur induite au point considéré.

### Q12
#### Solution

Pour $x>0$, la Q4 donne $E_1=p_1/(2\pi\varepsilon_0x^3)$, où $p_1$ est la composante du dipôle fluctuant sur l’axe. Or $p_2=\alpha_2\varepsilon_0E_1$ et $\mathrm dE_1/\mathrm dx=-3E_1/x$. Il vient :

$$\boxed{\vec F_{1/2}=\frac{K}{x^7}\vec e_x}$$

$$K=-\frac{3\alpha_2p_1^2}{4\pi^2\varepsilon_0}<0$$

La moyenne sur les fluctuations remplace $p_1^2$ par $\langle p_1^2\rangle$ sans changer le signe.

### Q13
#### Solution

La force est dirigée vers $O_1$ : elle est **attractive**. Le dipôle induit est aligné avec le champ local ; du côté où ce champ est le plus intense, les charges des deux dipôles qui se font face sont de signes opposés. L’attraction l’emporte.

### Q14
#### Solution

Avec $E_p(\infty)=0$ et $-\mathrm dE_p/\mathrm dx=K/x^7$, on obtient :

$$\boxed{E_p(x)=\frac{K}{6x^6}=-\frac{A}{x^6}}$$

La constante $A=-K/6$ est positive. L’énergie diminue lorsqu’on rapproche les atomes.

## Partie II — Atomes de Rydberg

**II.A — Atome d’hydrogène**

### Q15
#### Solution

La circularité est une **hypothèse du modèle**, non une conséquence de la seule attraction coulombienne. Sur un cercle centré sur le proton, la force est normale à la trajectoire. L’accélération tangentielle $\mathrm dv/\mathrm dt$ est donc nulle : le mouvement est uniforme.

### Q16
#### Solution

La force étant centrale, son moment par rapport au noyau est nul. Le théorème du moment cinétique donne **$\mathrm d\vec L_O/\mathrm dt=\vec 0$**. Le vecteur $\vec L_O$ est perpendiculaire au plan de l’orbite et sa norme est $m_e r v$.

### Q17
#### Solution

La trajectoire et la dynamique coulombienne sont classiques. En revanche, **la sélection des seules orbites telles que $L=n\hbar$** est un postulat de quantification que la mécanique classique n’impose pas. D’où la qualification de modèle semi-classique.

### Q18
#### Solution

Posons $\kappa=e^2/(4\pi\varepsilon_0)$. L’équation radiale donne $m_e v^2=\kappa/r$. En élevant $m_e r v=n\hbar$ au carré et en éliminant $v$, on obtient $m_e\kappa r=n^2\hbar^2$. Ainsi :

$$\boxed{r_n=n^2a_0}$$

$$\boxed{a_0=\frac{4\pi\varepsilon_0\hbar^2}{m_e e^2}}$$

### Q19
#### Solution

Sur l’orbite, l’énergie cinétique vaut $\kappa/(2r)$ et l’énergie potentielle, comptée depuis l’infini, vaut $-\kappa/r$. Leur somme vaut donc $-\kappa/(2r)$. En utilisant Q18 :

$$\boxed{E_n=-\frac{E_I}{n^2}}$$

$$E_I=\frac{\kappa}{2a_0}=\frac{m_e e^4}{2(4\pi\varepsilon_0)^2\hbar^2}$$

Numériquement, $E_I\simeq2{,}179\times10^{-18}\ \mathrm J$, soit **$13{,}60\ \mathrm{eV}$**.

### Q20
#### Solution

L’état fondamental a pour énergie $-E_I$. L’électron libéré à l’infini avec une vitesse finale nulle a pour énergie $0$. L’apport minimal est donc **$0-E_1=E_I$**, énergie d’ionisation depuis le fondamental.

**II.B — État de Rydberg d’un atome hydrogénoïde**

### Q21
#### Solution

$$\boxed{r_{100}=100^2a_0=0{,}5292\ \mathrm{\mu m}}$$

Il s’agit du rayon, non du diamètre.

### Q22
#### Solution

En supposant l’atome initialement dans le fondamental, l’énergie du photon absorbé doit valoir $E_{100}-E_1=E_I(1-100^{-2})$. Donc :

$$\boxed{\lambda=\frac{hc}{E_I(1-100^{-2})}\simeq91{,}2\ \mathrm{nm}}$$

Il s’agit d’**ultraviolet extrême**, près de la limite de la série de Lyman.

### Q23
#### Solution

À grande distance, le noyau et les dix électrons de cœur du sodium présentent une charge totale $11e-10e=+e$. L’électron de Rydberg subit donc sensiblement la même attraction coulombienne que l’électron de l’hydrogène. **Les niveaux très excités sont voisins**, aux corrections de pénétration dans le cœur et de masse réduite près.

### Q24
#### Solution

Assimilons l’atome à une sphère de rayon $a_0n^2$ et supposons les centres uniformément répartis à l’incidence. Pour traverser une fente sans toucher les bords, le centre dispose d’une largeur $d-2a_0n^2$ si cette quantité est positive. Comme le diamètre du fondamental est négligeable devant $d$, la transmission relative vaut dans ce modèle :

$$\boxed{T_{\mathrm{geom}}(n)\simeq\max\left(0,1-\frac{2a_0n^2}{d}\right)}$$

**Plus l’atome est excité, plus la largeur accessible est faible.**

### Q25
#### Solution

La fermeture géométrique d’une fente de largeur moyenne est prévue pour :

$$\boxed{n_{\mathrm{geom}}=\sqrt{\frac d{2a_0}}\simeq1{,}4\times10^2}$$

Cela correspond à $n^2\simeq1{,}9\times10^4$, bien au-delà de l’axe représenté. Même à $n^2=4000$, le diamètre prévu n’est que de $0{,}42\ \mathrm{\mu m}$ et le modèle prévoit encore environ $79\,\%$ de transmission. Si la transmission est déjà négligeable dans la fenêtre tracée, le seuil expérimental est au plus de l’ordre de $\sqrt{4000}\simeq63$ ; **la valeur précise ne peut être lue sur l’extrait**.

L’attraction entre l’atome très polarisable et la paroi métallique peut dévier vers un bord des atomes qui seraient passés en ligne droite. Cette perte réduit la largeur efficace de la fente au-delà du seul encombrement géométrique.

**II.C — Moment dipolaire induit d’un atome de Rydberg**

### Q26
#### Solution

Le noyau occupe un foyer de l’ellipse. L’électron, plus lent lorsqu’il est loin de ce foyer, séjourne davantage du côté de l’apocentre. Une orbite excentrée orientée présente donc un décalage entre le noyau et la position moyenne de l’électron. Sans champ, la moyenne sur les orientations de l’orbite en précession ne privilégie aucune direction. Un champ extérieur modifie la précession et déforme la distribution : le barycentre négatif se décale à l’opposé du champ sur la branche polarisable considérée. **Il apparaît un moment moyen induit.**

Si l’orbite ne pénètre pas notablement dans le cœur, son demi-grand axe est de l’ordre de $a_0n^2$. Le décalage sur une ellipse orientée est de l’ordre de la distance centre–foyer $a_0n^2\epsilon$. Pour une excentricité appréciable et une orientation privilégiée, l’échelle maximale est donc :

$$\boxed{p_{\max}\ \text{de l’ordre de}\ e a_0 n^2}$$

Pour $n=100$, cela représente environ $8{,}5\times10^{-26}\ \mathrm{C\,m}$. Un cercle non déformé n’a pas un tel dipôle moyen.

## Partie III — Mesure de l’énergie potentielle d’interaction de van der Waals à l’aide d’atomes de Rydberg piégés

**III.A — Interaction d’un atome de rubidium avec un laser**

### Q27
#### Solution

Au centre $z=0$, la phase spatiale est nulle. Pour employer le même champ **partout dans l’atome**, son extension $s$ selon la propagation doit vérifier **$ks\ll1$**, avec $k=2\pi/\lambda$. C’est l’approximation dipolaire électrique.

### Q28
#### Solution

L’onde se propage suivant $+\vec u_z$. La relation d’onde plane $\vec B=\vec u_z\times\vec E/c$ donne :

$$\boxed{\vec B=\frac{E_0}{c}\cos(\omega t-kz)\,\vec u_y}$$

La valeur moyenne du flux du vecteur de Poynting $\vec E\times\vec B/\mu_0$ à travers une surface normale à la propagation vaut :

$$\boxed{I=\frac{E_0^2}{2\mu_0c}=\frac12\varepsilon_0 c E_0^2}$$

### Q29
#### Solution

Avec $x(t)=\operatorname{Re}(X e^{i\omega t})$, l’amplitude complexe est :

$$X=\frac{-eE_0/m_e}{\omega_0^2-\omega^2+i\gamma\omega}$$

Posons $D=\sqrt{(\omega_0^2-\omega^2)^2+\gamma^2\omega^2}$. Puisque $X=x_0e^{-i\varphi}$ avec $x_0\geq0$, on trouve :

$$\boxed{x_0=\frac{eE_0}{m_eD}}$$

$$
\begin{aligned}
\cos\varphi&=\frac{\omega^2-\omega_0^2}{D},\\
\sin\varphi&=-\frac{\gamma\omega}{D}.
\end{aligned}
$$

Ces relations déterminent $\varphi$ modulo $2\pi$, y compris son quadrant.

### Q30
#### Solution

La force d’amortissement $-m_e\gamma\dot x\,\vec u_x$ dissipe de l’énergie. En régime périodique, l’énergie mécanique reprend sa valeur après une période : **le champ fournit à chaque cycle l’énergie perdue par amortissement**.

### Q31
#### Solution

Par bilan de puissance en régime forcé, $\langle P\rangle=m_e\gamma\langle\dot x^2\rangle$. Comme $\langle\dot x^2\rangle=\omega^2x_0^2/2$ :

$$\boxed{\langle P\rangle=\frac{e^2E_0^2}{2m_e}\frac{\gamma\omega^2}{(\omega_0^2-\omega^2)^2+\gamma^2\omega^2}}$$

La courbe part de zéro, atteint son maximum $P_{\max}=e^2E_0^2/(2m_e\gamma)$ à $\omega=\omega_0$, puis décroît vers zéro. Pour $\gamma\ll\omega_0$, le pic a une largeur à mi-hauteur de l’ordre de $\gamma$ en pulsation.

```text
〈P〉
Pmax │               ╭╮
     │              ╱  ╲
     │           __╱    ╲___
   0 └────────────────────────────→ ω
                     ω0
```

### Q32
#### Solution

À $\omega=\omega_0$, $X=i eE_0/(m_e\gamma\omega_0)$. En prenant la partie réelle puis en dérivant :

$$\boxed{x(t)=-\frac{eE_0}{m_e\gamma\omega_0}\sin(\omega_0t)}$$

$$\boxed{v(t)=-\frac{eE_0}{m_e\gamma}\cos(\omega_0t)}$$

### Q33
#### Solution

La force électrique est de moyenne nulle. Pour la force magnétique, on utilise la vitesse transverse de Q32 et le champ de Q28. Le produit $-e v_x B_y$ est positif et proportionnel à $\cos^2(\omega_0t)$. Ainsi :

$$\langle\vec F_L\rangle=\frac{e^2E_0^2}{2m_e\gamma c}\,\vec u_z$$

$$\boxed{\langle\vec F_L\rangle=\frac{\mu_0e^2}{m_e\gamma}I\,\vec u_z}$$

La force moyenne est **dans le sens de propagation**.

### Q34
#### Solution

Un photon absorbé apporte une quantité de mouvement $h\nu/c$ dans le sens de l’onde. Si la réémission n’a pas de direction moyenne privilégiée, son recul moyen est nul. Le taux d’absorption étant $\langle P\rangle/(h\nu)$, on retrouve la **pression de radiation**, de force moyenne $\langle P\rangle/c$ pour l’atome.

### Q35
#### Solution

L’amplitude complexe du dipôle est $-eX$. Pour le désaccord rouge indiqué, $\omega_0^2-\omega^2=(\omega_0+\omega)|\Delta|\gg\gamma\omega$. Le dipôle est pratiquement en phase avec le champ et :

$$\boxed{\alpha\simeq\frac{e^2}{m_e\varepsilon_0(\omega_0^2-\omega^2)}>0}$$

### Q36
#### Solution

Le dipôle induit est aligné avec le champ. Le couplage $-\vec p\cdot\vec E$ est donc négatif et proportionnel à $E^2$. Pour le potentiel mécanique d’un dipôle induit, l’intégration de $-\vec p\cdot\mathrm d\vec E$ introduit un facteur $1/2$ par rapport au couplage seul, sans changer cette dépendance. Puisque $I=\varepsilon_0c\langle E^2\rangle$ :

$$\boxed{\langle E_{\mathrm{pot}}\rangle=-\eta I(r,z),\qquad \eta>0}$$

### Q37
#### Solution

À $z$ fixé, le profil est une **demi-gaussienne** pour $r\geq0$. Il part de $I(0,z)=I_0W_0^2/W(z)^2$ avec une tangente horizontale et tend vers zéro.

```text
I(r,z)
I(0,z) │──╮
       │   ╲
       │    ╲
       │     ╲___
     0 └───────────────→ r
       0
```

### Q38
#### Solution

**$W(z)$ est le rayon à $1/e^2$ en intensité** :

$$\boxed{I(W(z),z)=e^{-2}I(0,z)}$$

Ce n’est pas un bord matériel du faisceau.

### Q39
#### Solution

Les deux contours à $1/e^2$ dans un plan axial ont pour ordonnées transverses $\pm W(z)$.

```text
          ╲                       ╱
           ╲_____           _____╱
                 ───────────         +W0 au col
──────────────────────O────────────────────→ z
                 ───────────         −W0 au col
           ╱‾‾‾‾‾           ‾‾‾‾‾╲
          ╱                       ╲
```

Pour $|z|\ll L_R$, $W(z)\simeq W_0$ : le faisceau est presque cylindrique. Pour $|z|\gg L_R$, $W(z)\simeq W_0|z|/L_R$ : **l’enveloppe est asymptotiquement conique**.

### Q40
#### Solution

L’asymptote de Q39 fait avec l’axe un angle $\theta_{\mathrm{div}}$ tel que :

$$\boxed{\tan\theta_{\mathrm{div}}=\frac{W_0}{L_R}=\frac{\lambda}{\pi W_0}}$$

Aux petits angles, c’est le **demi-angle de divergence** en radians. Comme pour la diffraction par une ouverture de dimension $W_0$, la largeur angulaire est proportionnelle à $\lambda/W_0$ ; le coefficient dépend du profil et de la convention de largeur.

### Q41
#### Solution

La longueur de Rayleigh est la **distance depuis le col** à laquelle le rayon est multiplié par $\sqrt{2}$, donc la section caractéristique doublée et l’intensité sur l’axe divisée par deux. La zone proche du col a une longueur caractéristique $2L_R$.

### Q42
#### Solution

Le minimum du potentiel $-\eta I$ se situe au maximum de l’intensité : **$r=0$, $z=0$**. Au voisinage de ce point, au deuxième ordre :

$$\langle E_{\mathrm{pot}}\rangle\simeq-\eta I_0+\eta I_0\left(\frac{2r^2}{W_0^2}+\frac{z^2}{L_R^2}\right)$$

Il s’agit d’un **équilibre stable** : la force de gradient ramène l’atome froid vers le foyer. Déplacer le foyer déplace le piège. La pression de radiation axiale est négligée ici ; si l’on néglige aussi toute variation de l’enveloppe selon $z$, seule la stabilité transverse subsiste dans cette approximation.

### Q43
#### Solution

Une lentille associe à une direction incidente d’angle $\theta$ un point de son plan focal situé à la hauteur $f'\tan\theta$. Le schéma représente les deux directions caractéristiques du faisceau :

```text
                     lentille        plan focal
                        │               • +Rf
                        │           ╱   │
axe ────────────────────O───────────────F′────→ z
                        │           ╲   │
                        │               • −Rf
                        |<----- f′ ---->|
```

Le rayon focal est $R_f=f'\tan\theta_{\mathrm{div}}$. En l’absence de limitation par la pupille, le **diamètre à $1/e^2$** est donc :

$$\boxed{D_f=\frac{2f'\lambda}{\pi W_0}}$$

Pour $f'=W_0$ et $\lambda=850\ \mathrm{nm}$, **$D_f\simeq0{,}54\ \mathrm{\mu m}$**.

### Q44
#### Solution

La tache submicrométrique est de l’ordre de l’extension d’un gros atome de Rydberg (diamètre d’environ $1{,}06\ \mathrm{\mu m}$ pour $n=100$) et plus petite que les séparations de quelques micromètres envisagées. **On peut donc adresser un site sans adresser son voisin.** À faible densité, le volume du piège peut ne contenir qu’un atome ; la focalisation seule n’impose pas une occupation égale à un.

**III.B — Mesure de l’énergie potentielle d’interaction de van der Waals**

### Q45
#### Solution

La basse température rend possible le piégeage et limite les fluctuations de position : il faut bien connaître $d$ pour mesurer une interaction en $d^{-6}$. La très basse pression supprime l’essentiel des collisions avec le gaz résiduel, qui déplaceraient, désexciteraient ou ioniseraient ces atomes fragiles. **On mesure ainsi l’interaction d’une paire isolée à distance contrôlée.**

### Q46
#### Solution

À $n$ fixé, la loi de Q14 impose à la grandeur positive $Y=|U|/h$ de vérifier :

$$\boxed{Yd^6=\frac{A_n}{h}=\text{constante}}$$

Dans les axes logarithmiques de la figure, la prédiction est donc **une droite de pente $-6$** par état ; doubler $d$ doit diviser $Y$ par $64$. Une incertitude de $5\,\%$ sur $d$ représente environ $30\,\%$ sur la valeur prédite de $Y$, au premier ordre. La légende annonce la comparaison aux courbes théoriques, mais les points ne sont pas visibles dans l’extrait : leur compatibilité avec ces droites ne peut pas être vérifiée directement. De plus, **l’accord en module ne testerait pas le signe attractif** de Q14 ; une énergie signée positive, avec le même zéro à l’infini, n’aurait pas ce signe.

### Q47
#### Solution

Quand $n$ augmente, le nuage s’étend, les moments dipolaires accessibles augmentent et le nuage se polarise plus facilement. **Le module de l’énergie d’interaction augmente à $d$ fixé** ; pour le modèle attractif, l’énergie signée devient plus négative.

Pour tester $A_n\propto n^\alpha$, on détermine $A_n=hYd^6$ pour chaque série. Une puissance unique impose que les exposants

$$\alpha_{ij}=\frac{\ln(A_{n_j}/A_{n_i})}{\ln(n_j/n_i)}$$

soient compatibles, pour les paires $(53,62)$ et $(62,82)$, compte tenu des incertitudes. La croissance seule ne suffit pas. **Les ordonnées des séries manquent dans l’extrait : il ne permet ni de retenir ni d’exclure expérimentalement une puissance unique.**

## Bilan

Le champ d’un dipôle varie en $d^{-3}$. Il induit chez le voisin un dipôle proportionnel à ce champ, d’où une énergie en $d^{-6}$ et une force en $d^{-7}$. Les états de Rydberg renforcent l’effet en augmentant la taille et la déformabilité de l’atome. Pour positionner les atomes, on exploite la force de gradient d’un laser désaccordé vers le rouge, distincte de la poussée résonante dans le sens de propagation. La mesure finale porte sur l’énergie ; le passage à la force demande une dérivation par rapport à la distance.
