# ENS-PSL PC — Physique PC1 2010 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

L’épreuve de Physique PC1 dure six heures et autorise la calculatrice. Elle suit la chaîne expérimentale qui permet de confiner des atomes froids dans des plans et de sonder leur comportement quantique. Les 68 questions se répartissent en trois parties largement indépendantes.

- **Q1 à Q27**. Le modèle de Bohr fixe des échelles atomiques. La réponse d’un oscillateur forcé permet de distinguer puissance absorbée, force dipolaire et pression de radiation, puis de comprendre l’imagerie du nuage.
- **Q28 à Q50**. Les équations de Maxwell mènent à l’enveloppe gaussienne. Le calcul de l’intensité donne la profondeur des pièges et, avec deux faisceaux opposés, l’écart entre niveaux axiaux.
- **Q51 à Q68**. L’équilibre thermodynamique fixe le profil de densité. Le temps de vol et l’équation de Schrödinger donnent accès à des différences de phase, à la circulation et à l’image d’un vortex.

Les Q1 à Q9, Q18 à Q21, Q28 à Q31 et Q51 à Q57 donnent des points d’entrée par des calculs relativement courts. Sur un premier passage, avancer jusqu’au résultat exploitable et réserver du temps aux calculs de champ moyen (Q24 à Q27), de courbure du réseau (Q46 à Q50) et de phase (Q58 à Q68). Pour les Q23 et Q60, les mesures d’ordre de grandeur sont lues sur le PDF et leur convention est précisée dans la solution.

## Partie I — Interaction lumière-matière

**Rappels de cours.** Pour une force centrale et une orbite circulaire, la vitesse est tangentielle et l’accélération radiale vaut en norme $v^2/r$. La notation complexe transforme un oscillateur linéaire en problème algébrique avec $\partial_t\to-i\omega$. Pour la puissance ou la force moyenne, on prend la moyenne des produits des champs physiques réels en conjuguant une amplitude et en introduisant un facteur $1/2$.

Les premières questions justifient l’approximation dipolaire par comparaison d’échelles. La suite sépare les effets de la partie réelle de la polarisabilité, qui intervient dans le gradient de potentiel, et de sa partie imaginaire, qui intervient dans le transfert de puissance.

### Q1

> [!INDICATION]
> Déterminer le signe du produit des charges. Relier ensuite la composante radiale de la force à la dérivée du potentiel en choisissant le zéro à l’infini.

#### Solution

Le proton, immobile à l’origine, porte la charge $-q_e$. En posant $C=q_e^2/(4\pi\varepsilon_0)$ et en orientant $\vec u_r$ du proton vers l’électron, la force de Coulomb donne

$$
\boxed{\vec F=-\frac{C}{r^2}\vec u_r}
$$

Avec une énergie potentielle nulle à l’infini, la relation $F_r=-\mathrm dE_p/\mathrm dr$ donne

$$
\boxed{E_p(r)=-\frac{C}{r}}
$$

### Q2

> [!INDICATION]
> Projeter l’accélération d’un mouvement circulaire sur le rayon. La norme de la vitesse est constante sur l’orbite.

#### Solution

Sur une orbite circulaire, l’accélération est centripète. La projection radiale du principe fondamental de la dynamique donne $m_e v^2/r=C/r^2$. On en déduit

$$
\boxed{v=\sqrt{\frac{C}{m_e r}}}
$$

### Q3

> [!INDICATION]
> Utiliser Q2 pour ramener l’énergie cinétique à une expression en fonction du seul rayon. Calculer ensuite le moment cinétique pour une vitesse tangentielle et éliminer le rayon.

#### Solution

Le mouvement étant circulaire, $L=m_e r v$. La vitesse de Q2 donne $L^2=m_e C r$ et l’énergie cinétique vaut $C/(2r)$. En ajoutant l’énergie potentielle puis en éliminant $r$, on obtient

$$
E_m=-\frac{C}{2r}
$$

$$
\boxed{E_m=-\frac{m_e q_e^4}{2(4\pi\varepsilon_0)^2 L^2}}
$$

Le signe de l’énergie se comprend en comparant les deux contributions au même rayon. Dans une orbite circulaire coulombienne, $E_c=-E_p/2$. La même relation fournit un contrôle immédiat si l’on exprime à nouveau l’énergie en fonction de $r$. Elle vaut ici sur les orbites circulaires utilisées par le modèle de Bohr.

### Q4

> [!INDICATION]
> Chercher ce que prédit l’électromagnétisme pour une charge dont la vitesse change continûment de direction. Examiner ensuite l’effet sur le bilan d’énergie.

#### Solution

**Une charge accélérée rayonne.** L’électron sur son orbite circulaire cède ainsi de l’énergie au champ électromagnétique. Comme $E_m=-C/(2r)$, une perte d’énergie entraîne une diminution de $r$. Le modèle classique conduit à la chute de l’électron vers le proton et ne permet donc pas de rendre compte de la stabilité de l’atome.

### Q5

> [!INDICATION]
> Introduire le postulat de Bohr dans l’expression de Q3. Examiner les valeurs accessibles quand on fait varier l’entier du postulat.

#### Solution

Le postulat de Bohr impose $L=n\hbar$ avec $n$ entier strictement positif. En substituant cette valeur dans l’énergie de Q3, les énergies permises forment la suite discrète

$$
\boxed{E_n=-\frac{m_e C^2}{2\hbar^2 n^2}}
$$

### Q6

> [!INDICATION]
> Identifier l’entier qui rend l’énergie de Q5 minimale.

> [!INDICATION]
> Utiliser le moment cinétique pour retrouver le rayon. La comparaison de la vitesse orbitale à celle de la lumière décide du régime mécanique.

#### Solution

Le niveau d’énergie le plus bas correspond à $n=1$. On prend $|q_e|\simeq 1{,}60\times10^{-19}\,\mathrm C$ pour les applications numériques.

$$
E_1=-\frac{m_e C^2}{2\hbar^2}
$$

$$
\boxed{E_1\simeq -13{,}7\,\mathrm{eV}}
$$

Avec $L^2=m_e C r$, le rayon correspondant est

$$
a_0=\frac{\hbar^2}{m_e C}
$$

$$
\boxed{a_0\simeq 5{,}3\times10^{-11}\,\mathrm m}
$$

À ce rayon, $v_1=C/\hbar$. Le rapport $v_1/c$ vaut environ $7{,}3\times10^{-3}$. **Le mouvement est non relativiste.**

> [!METHODE]
> Pour une énergie microscopique, diviser sa valeur en joules par la valeur en joules de $1\,\mathrm{eV}$. Pour l’hypothèse classique, examiner séparément l’importance des effets relativistes et la quantification du mouvement.

### Q7

> [!INDICATION]
> Calculer la différence d’énergie entre les deux niveaux et la comparer à l’énergie du photon.

> [!INDICATION]
> Pour simplifier le rapport, exprimer le rayon et la longueur d’onde avec le même coefficient coulombien $C$.

#### Solution

L’écart d’énergie entre les niveaux $n=1$ et $n=2$ vaut

$$
E_2-E_1=\frac{3m_e C^2}{8\hbar^2}
$$

À la résonance, l’énergie $hc/\lambda$ du photon est égale à cet écart.

$$
\boxed{\lambda=\frac{16\pi\hbar^3 c}{3m_e C^2}}
$$

Puisque $a_0=\hbar^2/(m_e C)$ et $\alpha=C/(\hbar c)$, il vient

$$
\boxed{\frac{\lambda}{a_0}=\frac{16\pi}{3\alpha}}
$$

### Q8

> [!INDICATION]
> Comparer les dimensions de $C$ et de $\hbar c$. Utiliser ensuite la formule de Q7 pour apprécier la séparation des deux longueurs.

#### Solution

$C$ et $\hbar c$ sont tous deux homogènes à une énergie multipliée par une longueur. **$\alpha$ est sans dimension.**

$$
\alpha\simeq 7{,}3\times10^{-3}
$$

$$
\boxed{\frac{\lambda}{a_0}\simeq 2{,}3\times10^3}
$$

La longueur d’onde résonante est très grande devant la taille de l’atome.

L’approximation de champ uniforme repose sur la phase vue aux deux extrémités de l’atome. Sa variation typique est $ka_0=2\pi a_0/\lambda$, soit quelques millièmes de radian à la résonance calculée. C’est le petit paramètre spatial utilisé ensuite dans le modèle dipolaire.

### Q9

> [!INDICATION]
> Comparer chacun des termes de rappel et de frottement au terme d’accélération une fois la masse simplifiée.

#### Solution

Le terme $\omega_0^2\vec r$ a la dimension d’une accélération, de même que $\gamma\dot{\vec r}$. **$\omega_0$ et $\gamma$ sont des inverses de temps**, exprimés en $\mathrm{s^{-1}}$.

### Q10

> [!INDICATION]
> Reprendre l’argument de Q4 pour un électron oscillant autour d’un noyau immobile. Repérer quelle forme d’énergie quitte le système mécanique.

#### Solution

L’électron lié et accéléré se comporte avec le noyau comme un dipôle oscillant qui émet du rayonnement. La force de frottement du modèle représente la perte d’énergie mécanique liée à ce **rayonnement dipolaire**. Sa puissance instantanée vaut $-m_e\gamma v^2$.

### Q11

> [!INDICATION]
> Écrire les équations de Maxwell sans charge ni courant. Pour l’onde proposée, remplacer les dérivées spatiales par les facteurs liés à $i\vec k$.

> [!INDICATION]
> La divergence du champ et son rotationnel donnent respectivement sa direction et le lien entre $\vec E$ et $\vec B$.

#### Solution

Dans le vide, $\operatorname{div}\vec E=0$ impose la transversalité.

$$
\vec k\cdot\vec E_0=0
$$

La loi de Faraday fixe l’amplitude du champ magnétique.

$$
\boxed{\vec B_0=\frac{\vec k\times\vec E_0}{\omega}}
$$

L’équation de Maxwell-Ampère donne $\omega=c\|\vec k\|$ pour cette onde. Le champ magnétique est en phase avec le champ électrique. Les directions de $\vec E$, de $\vec B$ et de propagation forment un trièdre direct, et $E_0/B_0=c$ en norme.

Le remplacement $\operatorname{rot}\to i\vec k\times$ vient de la phase $e^{i\vec k\cdot\vec r}$. La dérivée temporelle correspond ici à $-i\omega$. En particulier, Maxwell-Ampère donne $\vec k\times\vec B_0=-(\omega/c^2)\vec E_0$. En y injectant Faraday et la transversalité, on retrouve la relation de dispersion. Vérifier aussi le sens du flux par le produit $\vec E\times\vec B$.

### Q12

> [!INDICATION]
> Écrire d’abord la force de Lorentz complète. Comparer la contribution magnétique à l’électrique avec le rapport trouvé en Q11.

> [!INDICATION]
> Comparer la variation de phase de l’onde sur la taille de l’oscillation à un radian pour décider où évaluer le champ.

#### Solution

Avec les champs physiques réels, la dynamique de l’électron est

$$
m_e\ddot{\vec r}=-m_e\omega_0^2\vec r-m_e\gamma\dot{\vec r} +q_e\bigl(\vec E(\vec r,t)+\dot{\vec r}\times\vec B(\vec r,t)\bigr)
$$

Le terme magnétique est d’ordre relatif $v/c$. Dans l’approximation dipolaire, $k\|\vec r\|\ll 1$ et le champ électrique peut être évalué au noyau. Pour un électron non relativiste, l’équation linéarisée devient

$$
\boxed{\ddot{\vec r}+\gamma\dot{\vec r}+\omega_0^2\vec r=\frac{q_e}{m_e}\vec E(\vec 0,t)}
$$

Les deux approximations se contrôlent indépendamment. Une longueur d’onde grande devant la taille du déplacement justifie l’évaluation du champ au noyau. Une faible vitesse devant $c$ justifie de négliger la force magnétique dans l’équation qui calcule le dipôle. La force totale sur l’atome fera intervenir le terme magnétique à l’ordre dipolaire en Q24.

### Q13

> [!INDICATION]
> Chercher une solution à la fréquence de la force et transformer les deux dérivées temporelles en facteurs algébriques. Revenir ensuite au moment dipolaire de la paire de charges.

#### Solution

En régime forcé, la représentation complexe de la position est $\vec r_0 e^{-i\omega t}$. L’équation du mouvement donne

$$
(\omega_0^2-\omega^2-i\gamma\omega)\vec r_0=\frac{q_e}{m_e}\vec E_0
$$

Avec le noyau pour origine, le dipôle de l’ensemble neutre vaut $q_e\vec r$. Son représentant complexe est $\chi(\omega)\vec E_0 e^{-i\omega t}$, avec

$$
\boxed{\chi(\omega)=\frac{q_e^2}{m_e(\omega_0^2-\omega^2-i\gamma\omega)}}
$$

On peut lire l’équation comme celle d’un filtre de second ordre dont l’entrée est le champ et la sortie le dipôle. Le terme forcé persiste à la fréquence de la source après extinction du transitoire pour $\gamma>0$. Avec $e^{-i\omega t}$, une partie imaginaire positive peut s’accompagner d’un retard physique du dipôle par rapport au champ réel.

### Q14

> [!INDICATION]
> Rationaliser le dénominateur complexe et étudier les signes sur les deux flancs de la résonance.

> [!INDICATION]
> Si l’amortissement est faible, comparer les courbes en utilisant un désaccord mesuré en unités de demi-largeur.

#### Solution

Posons $D(\omega)=\omega_0^2-\omega^2$ et $K=q_e^2/m_e$. En multipliant par le conjugué du dénominateur, on obtient

$$
\boxed{\chi'(\omega)=K\frac{D(\omega)}{D(\omega)^2+\gamma^2\omega^2}}
$$

$$
\boxed{\chi''(\omega)=K\frac{\gamma\omega}{D(\omega)^2+\gamma^2\omega^2}}
$$

Pour $\omega>0$, $\chi'$ est positive sous la résonance, nulle en $\omega_0$, puis négative. Elle part de $K/\omega_0^2$ à fréquence nulle et tend vers zéro par valeurs négatives aux grandes fréquences. $\chi''$ est positive, nulle à fréquence nulle et tend vers zéro à l’infini.

À faible amortissement, voici l’allure du profil au voisinage de la résonance. L’abscisse réduite est $u=2(\omega-\omega_0)/\gamma$, et l’ordonnée est divisée par $\chi''(\omega_0)$.

La dispersion est marquée par ×, la partie imaginaire par ○ et leurs croisements par ◆.

~~~text
   1                     ○○○
                        ○ │ ○
                       ○  │  ○
                      ○   │   ○
 0,5              ×××◆××  │    ○
            ×××××× ○○   × │     ○○
      ××××××    ○○○      ×│       ○○○
       ○○○○○○○○○          │          ○○○○○○○○○
   0  ○───────────────────×───────────────────○  u
                          │
                          │×             ××××××
                          │ ×      ××××××
−0,5                      │  ××××××
      −4        −2        0         2         4
~~~

| Abscisse réduite $u$ | Flanc gauche | $-1$ | $0$ | $1$ | Flanc droit |
| --- | --- | --- | --- | --- | --- |
| Dispersion $\chi'$ réduite | Proche de $0^+$ | $1/2$ | $0$ | $-1/2$ | Proche de $0^-$ |
| Absorption $\chi''$ réduite | Proche de $0^+$ | $1/2$ | $1$ | $1/2$ | Proche de $0^+$ |

On obtient une courbe dispersive à deux lobes et un pic lorentzien au premier ordre en $\gamma/\omega_0$.

Pour retrouver les deux courbes normalisées, développer $D(\omega)$ au premier ordre autour de $\omega_0$ et évaluer $\gamma\omega$ à la résonance. On trouve, avec le $u$ du tableau,

$$
\frac{\chi'}{\chi''(\omega_0)}\simeq-\frac{u}{1+u^2}
$$

$$
\frac{\chi''}{\chi''(\omega_0)}\simeq\frac{1}{1+u^2}
$$

Les demi-hauteurs de la courbe imaginaire correspondent à des désaccords d’environ $\pm\gamma/2$. Dans la formule exacte, le maximum de $\chi''$ est légèrement en deçà de $\omega_0$ en régime faiblement amorti. La puissance de Q17 comporte en plus un facteur $\omega$.

### Q15

> [!INDICATION]
> Former le rapport des modules pour éliminer le dénominateur commun. Factoriser la différence de deux carrés qui subsiste.

#### Solution

D’après Q14, pour $\omega>0$,

$$
\frac{|\chi'|}{\chi''}=\frac{|\Delta|(\omega+\omega_0)}{\gamma\omega}
$$

Le facteur $(\omega+\omega_0)/\omega$ est supérieur à un. **$|\Delta|\gg\gamma$ implique donc $|\chi'|\gg\chi''$.**

### Q16

> [!INDICATION]
> Exprimer la puissance instantanée par la dérivée du dipôle. Calculer la moyenne avec une amplitude complexe conjuguée.

#### Solution

La puissance instantanée de la force électrique vaut $\vec E\cdot\dot{\vec p}$. Pour deux grandeurs sinusoïdales représentées par des amplitudes complexes, la moyenne du produit scalaire vaut la moitié de la partie réelle du produit de l’une par la conjuguée de l’autre. Ici l’amplitude de $\dot{\vec p}$ est $-i\omega\chi\vec E_0$.

$$
P=\frac12\operatorname{Re}\bigl(-i\omega\chi\,\vec E_0^{\,*}\cdot\vec E_0\bigr)
$$

$$
\boxed{P=\frac{\omega}{2}\chi''\|\vec E_0\|^2}
$$

On peut aussi travailler entièrement avec des cosinus. Pour un champ réel $E_0\cos\omega t$ sur l’axe de polarisation, le dipôle réel est $E_0(\chi'\cos\omega t+\chi''\sin\omega t)$. Dans $E\dot p$, le terme en $\cos\omega t\sin\omega t$ se moyenne à zéro. Seule la composante en quadrature du dipôle produit un transfert d’énergie moyen.

### Q17

> [!INDICATION]
> Remplacer $\chi''$ par son expression et diviser par le carré de la pulsation pour faire apparaître un dénominateur qui se borne simplement.

> [!INDICATION]
> Relier ensuite la pulsation à l’énergie d’un photon.

#### Solution

En substituant $\chi''$ et en divisant le numérateur et le dénominateur par $\gamma^2\omega^2$, on trouve pour $\omega>0$

$$
P(\omega)=\frac{q_e^2\|\vec E_0\|^2}{2m_e\gamma} \frac{1}{1+\left(\dfrac{\omega_0^2-\omega^2}{\gamma\omega}\right)^2}
$$

À amplitude incidente fixée, le dénominateur est minimal en $\omega_0$. **La puissance est maximale pour $\omega=\omega_0$.** Dans la description corpusculaire, l’absorption est favorisée lorsque l’énergie $\hbar\omega$ du photon coïncide avec l’écart $\hbar\omega_0$ de la transition. L’amortissement donne une largeur à la résonance.

### Q18

> [!INDICATION]
> Partir du produit vectoriel des deux champs et exploiter la structure d’onde plane calculée en Q11. Penser à la moyenne du carré d’une sinusoïde.

#### Solution

Pour l’onde plane progressive, $\vec B=\vec u_z\times\vec E/c$ et le vecteur de Poynting instantané vaut $\vec E\times\vec B/\mu_0$. Comme la moyenne du carré du champ réel vaut $\|\vec E_0\|^2/2$, on trouve

$$
\boxed{\langle\vec R\rangle=\frac{\varepsilon_0 c}{2}\|\vec E_0\|^2\vec u_z}
$$

### Q19

> [!INDICATION]
> Comparer les unités de la puissance reçue et de l’intensité. Utiliser les deux expressions où figure le carré de l’amplitude du champ.

#### Solution

$R=\|\langle\vec R\rangle\|$ est une puissance par unité de surface. Le rapport $P/R$ est donc **une section efficace**, exprimée en $\mathrm{m^2}$. Avec Q16 et Q18,

$$
\boxed{\sigma=\frac{\omega\chi''}{\varepsilon_0 c}}
$$

### Q20

> [!INDICATION]
> Calculer le nombre d’atomes contenus dans une tranche et la puissance que chacun retire au faisceau. Écrire la différence entre puissance sortante et entrante.

#### Solution

Une tranche de section $\mathrm d^2 S$ et d’épaisseur $\mathrm dz$ contient $n\,\mathrm d^2 S\,\mathrm dz$ atomes. Dans le modèle d’absorption indépendante, chacun retire la puissance $\sigma R$ du faisceau. Ceci donne au premier ordre

$$
\bigl(R(z+\mathrm dz)-R(z)\bigr)\mathrm d^2 S=-n\,\sigma R(z)\,\mathrm d^2 S\,\mathrm dz
$$

$$
\boxed{\partial_z R=-n\sigma R}
$$

> [!METHODE]
> Dans un bilan local, écrire d’abord les puissances traversant les deux faces avec la même orientation. Un terme de perte par unité de volume produit alors une pente négative de l’intensité le long du faisceau.

### Q21

> [!INDICATION]
> Intégrer l’équation pour le logarithme de l’intensité entre les deux côtés du nuage. Repérer ce qui reste après division par la section efficace.

#### Solution

À $x,y$ fixés, on intègre $\partial_z\ln R=-\sigma n$ depuis l’amont du nuage.

$$
R(x,y,z)=R(x,y,-\infty)\exp\!\left(-\sigma\int_{-\infty}^{z}n(x,y,s)\,\mathrm ds\right)
$$

Pour une sonde de section efficace connue et non nulle, le rapport des intensités incidente et transmise donne

$$
\boxed{\bar n(x,y)=\frac1{\sigma}\ln\!\left(\frac{R(x,y,-\infty)}{R(x,y,+\infty)}\right)}
$$

Le logarithme du rapport incident sur transmis est la profondeur optique. Sa carte donne accès à un nombre d’atomes par unité de surface, car elle intègre toute la colonne alignée avec la sonde. Une seule incidence ne suffit pas à déterminer la répartition des atomes au sein de chaque colonne.

### Q22

> [!INDICATION]
> Estimer le volume sur une échelle de dix micromètres. Déduire de la densité une distance entre voisins, puis comparer la traversée du nuage à un libre parcours moyen dans un modèle de collisions géométriques.

#### Solution

Pour une taille initiale $L_0$ de l’ordre de $10\,\mu\mathrm m$, le volume est d’ordre $L_0^3$. La densité initiale et la distance typique entre atomes sont donc

$$
n_0\sim\frac{N}{L_0^3}
$$

$$
\boxed{n_0\sim 10^{21}\,\mathrm{m^{-3}}}
$$

$$
n_0^{-1/3}\sim 10^{-7}\,\mathrm m
$$

Cette distance dépasse largement la taille microscopique d’un atome. Après coupure du piège, un modèle de collisions à courte portée et de section géométrique d’ordre atomique donne un libre parcours moyen $1/(n_0\sigma_{\rm coll})$ très supérieur à $L_0$. L’expansion dilue ensuite le gaz. **Une première modélisation est donc l’expansion balistique.** Une validation quantitative dans le rubidium froid demanderait la section efficace collisionnelle réelle, absente des données.

La condition balistique au premier ordre peut s’écrire en comparant la probabilité de collision sur une traversée à l’unité.

$$
n_0\sigma_{\rm coll}L_0\ll1
$$

Une section de l’ordre du carré d’une taille atomique de quelques dixièmes de nanomètre est très inférieure au seuil $1/(n_0 L_0)\sim10^{-16}\,\mathrm{m^2}$. Ce calcul motive le modèle géométrique avec les données du sujet. Pour un gaz ultrafroid, les propriétés de diffusion quantique fixent la section réelle. La section optique de Q19 décrit un autre processus.

### Q23

> [!INDICATION]
> Sur la coupe de la figure 1, relever une largeur du profil à une hauteur définie. Sous l’hypothèse balistique, relier cette largeur à une dispersion des vitesses.

> [!INDICATION]
> L’équipartition s’applique à la composante de vitesse dans la direction de la mesure.

#### Solution

Dans l’expansion balistique, une coordonnée transverse évolue selon $x(t)=x(0)+v_x t$. Pour un gaz initialement à l’équilibre, la covariance entre position et vitesse est nulle. En notant $s_x$ la largeur quadratique du profil sur cette direction, l’équipartition donne

$$
s_x(t)^2=s_x(0)^2+\frac{k_BT}{m_{\rm Rb}}t^2
$$

Sur la coupe de la figure 1 du PDF, la largeur à mi-hauteur est de l’ordre de $4\times10^2\,\mu\mathrm m$. Pour un profil gaussien, $s_x(t)$ vaut cette largeur divisée par $2\sqrt{2\ln 2}$. Cette largeur quadratique est grande devant la taille initiale. À $t=20\,\mathrm{ms}$, on trouve

$$
T\simeq\frac{m_{\rm Rb}}{k_B}\frac{s_x(t)^2}{t^2}
$$

$$
\boxed{T\sim 10^{-6}\,\mathrm K}
$$

> [!PIEGE]
> L’échelle horizontale complète du graphe est le champ de la mesure. Pour estimer la dispersion de vitesse, utiliser la largeur de la bosse autour de son maximum et préciser la convention de largeur.

La coupe atteint environ la moitié du maximum vers $0{,}56$ et $0{,}95\,\mathrm{mm}$. La dispersion spatiale est ainsi proche de $0{,}17\,\mathrm{mm}$, soit une dispersion de vitesse de l’ordre de $9\,\mathrm{mm\,s^{-1}}$. La température obtenue est une estimation dans le modèle balistique et dépend donc à la fois de la lecture de la largeur et de la conversion du profil en écart type.

### Q24

> [!INDICATION]
> Sommer les forces de Lorentz du noyau et de l’électron avant de développer le champ autour du noyau. Repérer la contribution qui disparaît par neutralité.

#### Solution

Dans le modèle de la partie I, le noyau est au repos au point où l’on développe le champ. La somme des forces électriques sur les deux charges vaut $q_e$ fois la différence entre le champ en $\vec r$ et le champ au noyau. Au premier ordre en la séparation, cela donne $(\vec p\cdot\operatorname{grad})\vec E$ avec $\vec p=q_e\vec r$. Au même ordre dipolaire, le champ magnétique peut être évalué au noyau dans la force sur le courant $q_e\dot{\vec r}$. D’où

$$
\boxed{\vec F=(\vec p\cdot\operatorname{grad})\vec E+\dot{\vec p}\times\vec B}
$$

### Q25

> [!INDICATION]
> Moyenner la dérivée complète du produit vectoriel $\vec p\times\vec B$. Utiliser la loi de Faraday pour remplacer la dérivée du champ magnétique.

#### Solution

La moyenne de $\dot A$ sur une période est nulle, car $A$ reprend sa valeur initiale. Appliquée à la dérivée de $\vec p\times\vec B$, cette propriété donne

$$
\langle\dot{\vec p}\times\vec B\rangle=-\langle\vec p\times\partial_t\vec B\rangle
$$

La loi de Faraday, $\partial_t\vec B=-\operatorname{rot}\vec E$, permet de conclure.

$$
\boxed{\langle\vec F\rangle=\langle(\vec p\cdot\operatorname{grad})\vec E\rangle +\langle\vec p\times\operatorname{rot}\vec E\rangle}
$$

La dérivée complète de $\vec p\times\vec B$ comporte deux contributions. Une fois moyennée, elle établit l’égalité entre ces contributions avec un signe opposé. On conserve ainsi l’effet magnétique sur la force moyenne alors même qu’on a calculé le dipôle à partir de la réponse au champ électrique seul.

### Q26

> [!INDICATION]
> Développer en composantes la somme du gradient directionnel et du terme de rotationnel.

> [!INDICATION]
> Dans la moyenne complexe, distinguer l’effet de la dérivée de l’amplitude de celui de la dérivée de la phase. Comparer leurs coefficients grâce à Q15.

#### Solution

En composantes cartésiennes, la somme des deux termes de Q25 donne

$$
\langle F_i\rangle=\sum_j\langle p_j\partial_i E_j\rangle
$$

Posons $\vec{\mathcal E}=\vec E_0 e^{i\varphi}$, d’où l’amplitude du dipôle $\chi\vec{\mathcal E}$. La moyenne donne $\frac12\operatorname{Re}(\chi^*\sum_j\mathcal E_j^*\partial_i\mathcal E_j)$. La dérivée fait apparaître un terme réel en $\partial_i E_0^2$ et un terme imaginaire en $\partial_i\varphi$. On obtient

$$
\langle\vec F\rangle=\frac{\chi'}4\operatorname{grad} E_0^2+ \frac{\chi''}2 E_0^2\operatorname{grad}\varphi
$$

Ici $E_0^2=\|\vec E_0\|^2$. Pour $|\Delta|\gg\gamma$, le terme réactif domine dans les régions où le gradient d’intensité est suffisant devant le terme de pression de radiation. À profil fixé, le terme dominant dans ce régime est

$$
\boxed{\langle\vec F\rangle\simeq \frac{\chi'}4\operatorname{grad} E_0^2}
$$

Pour expliciter le passage à la moyenne, en coordonnées cartésiennes la composante $i$ de $\vec p\times\operatorname{rot}\vec E$ vaut $\sum_j(p_j\partial_i E_j-p_j\partial_j E_i)$. Le second terme se simplifie avec la dérivée directionnelle. Avec $\vec E_0$ réel, l’expression spatiale utile devient

$$
\sum_j\mathcal E_j^*\partial_i\mathcal E_j=\frac12\partial_i E_0^2+iE_0^2\partial_i\varphi
$$

Une onde plane d’amplitude uniforme illustre la portée de l’approximation. Le gradient d’intensité y est nul et le petit terme de pression de radiation peut encore exercer une force dans le sens de propagation.

### Q27

> [!INDICATION]
> À fréquence fixée, chercher le potentiel du terme de gradient de Q26.

> [!INDICATION]
> Pour retrouver la forme de l’énoncé, factoriser $\omega_0^2-\omega^2$ et estimer la somme des pulsations près de la résonance.

#### Solution

Cette **force dipolaire** vient du dipôle induit par le champ. Pour une fréquence donnée, $\chi'$ est constante dans l’espace, donc le terme de gradient dérive du potentiel

$$
E_p=-\frac{\chi'}4 E_0^2
$$

Hors de la largeur de résonance, $\chi'\simeq q_e^2/[m_e(\omega_0^2-\omega^2)]$. En approchant $\omega+\omega_0$ par $2\omega_0$, soit dans le régime $\gamma\ll|\Delta|\ll\omega_0$, on trouve la forme demandée.

$$
\boxed{E_p\simeq\frac{q_e^2 E_0^2}{8m_e\omega_0\Delta}}
$$

Pour $\Delta<0$, le potentiel est plus bas aux fortes intensités et **l’atome est attiré**. Pour $\Delta>0$, il est plus haut et **l’atome est repoussé**. Ces signes suivent aussi de l’expression avec $\omega_0^2-\omega^2$.

> [!METHODE]
> Pour trouver où s’accumulent les atomes, chercher les minima du potentiel. Avec une polarisabilité positive, ils correspondent aux maxima d’intensité. Le signe est fixé par le désaccord dans le modèle de l’oscillateur.

## Partie II — Optique gaussienne, pièges dipolaires

**Rappels de cours.** Une onde monochromatique dans le vide vérifie l’équation de Helmholtz pour son amplitude spatiale. Distinguer la porteuse $e^{ikz}$ de l’enveloppe permet de comparer les dérivées sur leurs échelles respectives. Une intensité est proportionnelle au carré du module du champ complexe. Près d’un minimum de potentiel, la dérivée seconde dans une direction donne la raideur $m\omega_i^2$.

La partie passe d’un faisceau unique à deux faisceaux cohérents. Garder la même convention pour le rayon du faisceau et pour la profondeur $\Delta E_p$ permet de comparer les résultats entre ces deux montages.

### Q28

> [!INDICATION]
> Prendre le rotationnel de la loi de Faraday et utiliser l’équation de Maxwell-Ampère. Appliquer ensuite l’identité du double rotationnel.

#### Solution

Dans le vide, la loi de Faraday et l’équation de Maxwell-Ampère donnent $\operatorname{rot}(\operatorname{rot}\vec E)=-\mu_0\varepsilon_0\partial_t^2\vec E$. Comme $\operatorname{div}\vec E=0$, l’identité du double rotationnel et $\mu_0\varepsilon_0=1/c^2$ conduisent à

$$
\boxed{\Delta\vec E-\frac{1}{c^2}\partial_t^2\vec E=\vec 0}
$$

### Q29

> [!INDICATION]
> Dériver deux fois le produit de l’enveloppe et de la porteuse selon $z$. Regrouper les termes qui ne contiennent aucune dérivée de l’enveloppe.

#### Solution

La composante transverse dominante du champ harmonique satisfait l’équation de Helmholtz. La dérivée spatiale s’écrit

$$
\Delta(Ee^{ikz})=e^{ikz}\bigl(\Delta E+2ik\partial_z E-k^2E\bigr)
$$

Le terme en $-k^2E$ se simplifie avec celui issu de la dérivée temporelle. Il reste

$$
\boxed{\partial_z^2 E+2ik\partial_z E+\Delta_\perp E=0}
$$

Un faisceau de largeur finie possède généralement une faible composante longitudinale. Par transversalité, on estime $k|E_z|\sim|\partial_x E_x|$ pour une polarisation principale selon $x$. Le rapport $|E_z|/|E_x|$ est alors de l’ordre de $1/(kL_\perp)$. L’ansatz de l’énoncé décrit la composante dominante dans ce régime.

### Q30

> [!INDICATION]
> Associer à chaque dérivée spatiale l’inverse de sa longueur caractéristique. Comparer en particulier les deux termes contenant des dérivées selon $z$.

#### Solution

Dans un faisceau peu divergent, l’échelle transverse $L_\perp$ de l’enveloppe est du même ordre selon $x$ et $y$. L’échelle longitudinale $L_z$ est beaucoup plus grande, de sorte que $\partial_z^2 E$ est petite devant $\Delta_\perp E$.

La dérivée seconde est aussi petite devant $2ik\partial_z E$ si $kL_z\gg1$. **L’approximation paraxiale** donne alors

$$
\boxed{2ik\partial_z E+\Delta_\perp E=0}
$$

Si le terme de propagation et le terme de diffraction se compensent à l’ordre dominant, leurs tailles sont respectivement de l’ordre de $2k|E|/L_z$ et de $|E|/L_\perp^2$. Cette estimation donne $L_z$ d’ordre $kL_\perp^2$. Un faisceau beaucoup plus large que la longueur d’onde évolue ainsi sur une distance axiale bien plus grande que sa largeur.

### Q31

> [!INDICATION]
> Calculer le module carré de l’exponentielle complexe. Imposer ensuite l’intensité prescrite en un point situé à une mi-largeur de l’axe.

#### Solution

L’intensité est proportionnelle au module carré du champ. Comme $\operatorname{Re}(1/q)=q_r/|q|^2$,

$$
I(r,z)=I(0,z)\exp\!\left(-\frac{2kq_r}{|q|^2}r^2\right)
$$

Il faut $q_r>0$ pour avoir un faisceau d’intensité localisée. La définition de la mi-largeur donne

$$
\boxed{\delta(z)=\sqrt{\frac{q_r^2+q_i^2}{kq_r}}}
$$

Sur un diamètre, le profil est une cloche gaussienne centrée sur l’axe.

L’abscisse signée $s$ est exprimée en unités de $\delta(z)$ et l’ordonnée est normalisée par $I(0,z)$.

~~~text
   1                     ●●●
                       ●● │ ●●
                      ●   │   ●
                     ●    │    ●
 0,5                ●     │     ●
                   ●      │      ●
                 ●●       │       ●●
               ●●         │         ●●
   0  ●●●●●●●●●───────────┼───────────●●●●●●●●●  s
      −2        −1        0         1         2
~~~

| Abscisse sur un diamètre | $-2\delta$ | $-\delta$ | $0$ | $\delta$ | $2\delta$ |
| --- | --- | --- | --- | --- | --- |
| Intensité réduite $I/I(0,z)$ | $e^{-8}$ | $e^{-2}$ | $1$ | $e^{-2}$ | $e^{-8}$ |

> [!PIEGE]
> La taille définie par l’énoncé correspond à $1/e^2$ en intensité. Le champ a donc, à cette distance, un module de $1/e$ de sa valeur sur l’axe.

### Q32

> [!INDICATION]
> Utiliser le laplacien radial du formulaire. Mettre le facteur exponentiel en commun et identifier les puissances de $r$ qui subsistent.

#### Solution

Pour $E=A e^{-kr^2/q}$, la dérivée longitudinale et le laplacien transverse s’écrivent

$$
\partial_z E=\left(A'+\frac{Akr^2 q'}{q^2}\right)e^{-kr^2/q}
$$

$$
\Delta_\perp E=\left(-\frac{4k}{q}+\frac{4k^2r^2}{q^2}\right)E
$$

On substitue dans Q30, puis on identifie le terme indépendant de $r$ et le coefficient de $r^2$.

$$
\boxed{iA'-\frac{2A}{q}=0}
$$

$$
\boxed{iq'+2=0}
$$

La dérivée radiale du profil fait apparaître le facteur $-2kr/q$. Dans le laplacien, la dérivée de ce facteur et le terme $r^{-1}\partial_r E$ apportent chacun une contribution $-2kE/q$. Ce calcul donne le facteur quatre du terme indépendant de $r$.

### Q33

> [!INDICATION]
> Intégrer d’abord l’équation sur $q$. Chercher à quel point du repère initial sa partie imaginaire passe par zéro.

#### Solution

La seconde équation donne $q'=2i$, donc

$$
\boxed{q(z)=q_0+2iz}
$$

Si l’origine initiale donne un $q_0$ complexe, il suffit de prendre pour nouvelle origine l’ancien point $z=-\operatorname{Im}(q_0)/2$. Dans ce repère, $q_0$ est réel et positif pour un faisceau localisé.

### Q34

> [!INDICATION]
> Chercher un produit de $A$ avec une fonction déjà déterminée dont la dérivée s’annule. Fixer la constante en exploitant la condition en $z=0$.

#### Solution

La première équation de Q32 donne $A'=-2iA/q$. Avec $q'=2i$, la dérivée du produit $Aq$ est nulle. Sa valeur en $z=0$ est $A_0q_0$, d’où

$$
\boxed{A(z)=\frac{A_0}{1+2iz/q_0}}
$$

### Q35

> [!INDICATION]
> Insérer dans la relation de Q31 les deux parties de $q(z)$. Évaluer la même relation au col pour exprimer le paramètre $q_0$.

#### Solution

Avec $q_r=q_0$ et $q_i=2z$, la relation de Q31 donne

$$
\delta^2(z)=\frac{q_0^2+4z^2}{kq_0}
$$

En particulier, $\delta_0^2=q_0/k$. Ainsi, $q_0/2$ vaut $\pi\delta_0^2/\lambda$, soit $z_R$. Il vient

$$
\boxed{\delta(z)=\delta_0\sqrt{1+\left(\frac z{z_R}\right)^2}}
$$

La forme de la largeur montre que $z_R$ est la distance sur laquelle la section caractéristique double par rapport au col. L’intensité au centre est proportionnelle à $|A(z)|^2$. Avec Q34, celle-ci diminue du même facteur, ce qui prépare la conservation de la puissance intégrée.

### Q36

> [!INDICATION]
> Repérer la parité, le minimum et la pente au col. Extraire ensuite le terme dominant sous la racine à grande distance.

#### Solution

La largeur est paire en $z$, minimale et de tangente horizontale au col $z=0$. Elle croît de part et d’autre et atteint $\sqrt2\,\delta_0$ en $z=\pm z_R$.

~~~text
δ
│  ╲                       ╱
│   ╲                     ╱
│    ╲                   ╱
│     ╲____         ____╱
│          ╲_______╱
└──────────────┼────────────── z
               0
~~~

Aux grandes distances, elle suit deux asymptotes linéaires.

$$
\delta(z)\sim \frac{\delta_0}{z_R}|z|
$$

Le faisceau diffracte en s’ouvrant de part et d’autre du col, avec un demi-angle paraxial

$$
\boxed{\theta_{\rm div}\simeq\frac{\lambda}{\pi\delta_0}}
$$

### Q37

> [!INDICATION]
> Prendre un ordre de grandeur pour un faisceau de laboratoire et une longueur d’onde du domaine visible. Employer le rayon dans l’expression de la longueur de Rayleigh.

#### Solution

Un faisceau laser collimaté de laboratoire a couramment un diamètre de l’ordre du millimètre. Pour $\delta_0\simeq 0{,}5\,\mathrm{mm}$ et une longueur d’onde optique de l’ordre de $0{,}5\,\mu\mathrm m$,

$$
z_R=\frac{\pi\delta_0^2}{\lambda}
$$

$$
\boxed{z_R\sim 1\,\mathrm m}
$$

### Q38

> [!INDICATION]
> Comparer la distance d’observation à $z_R$. Dans la région du col, examiner le premier terme non constant du développement de la largeur.

#### Solution

Pour $|z|\ll z_R$, la largeur relative varie seulement au second ordre.

$$
\frac{\delta(z)-\delta_0}{\delta_0}\simeq\frac12\left(\frac{z}{z_R}\right)^2
$$

On peut alors assimiler le faisceau à un faisceau parallèle. Pour $|z|\gg z_R$, **la divergence par diffraction** entraîne un élargissement linéaire avec la distance au col. L’intensité axiale décroît alors en $1/z^2$.

L’expression « faisceau parallèle » désigne ici une approximation sur une plage axiale. Un rayon de faisceau presque constant sur le montage n’implique aucune absence de diffraction à grande distance. La baisse de l’intensité axiale accompagne l’augmentation de la section éclairée.

### Q39

> [!INDICATION]
> Utiliser les échelles $\delta_0$ et $z_R$ maintenant calculées pour estimer le terme longitudinal négligé. Relier la condition obtenue à la divergence du faisceau.

#### Solution

Au voisinage du col, $z_R$ est l’échelle longitudinale et $\delta_0$ l’échelle transverse. Le rapport des deux termes à dérivées longitudinales dans Q29 est d’ordre

$$
\frac{|\partial_z^2 E|}{|2k\partial_z E|}\sim\frac{1}{2kz_R}
$$

Or $2kz_R=(k\delta_0)^2$. **L’approximation est cohérente si $k\delta_0\gg1$.** Cette condition garantit aussi un petit angle de divergence au loin. Pour un col réduit à l’échelle de la longueur d’onde, cette séparation des échelles disparaît.

### Q40

> [!INDICATION]
> Dans le rotationnel, distinguer les dérivées de l’enveloppe et celles de $e^{ikz}$. Choisir le signe temporel de Faraday en accord avec la convention de l’énoncé.

#### Solution

Le rotationnel du champ comprend un terme où le gradient agit sur l’enveloppe et un terme où il dérive la phase porteuse $kz$. Pour $k\delta_0\gg 1$ et $kz_R\gg 1$, le second domine.

$$
\boxed{\operatorname{rot}\vec E\simeq ik\vec u_z\times\vec E}
$$

Pour la dépendance temporelle $e^{-i\omega t}$, la loi de Faraday s’écrit $\operatorname{rot}\vec E=i\omega\vec B$. Avec $\omega=ck$,

$$
\boxed{\vec B\simeq\frac{\vec u_z\times\vec E}{c}}
$$

Le champ magnétique est donc principalement polarisé selon $\vec u_y$.

### Q41

> [!INDICATION]
> Écrire la moyenne du produit vectoriel avec le champ magnétique conjugué. Simplifier par la double règle du produit vectoriel.

#### Solution

En représentation complexe, le vecteur de Poynting moyen vaut $\operatorname{Re}(\vec E\times\vec B^{\,*})/(2\mu_0)$. On utilise l’expression approchée de $\vec B$ de Q40 et $\vec E\perp\vec u_z$ à l’ordre dominant.

$$
\boxed{\langle\vec R\rangle\simeq\frac{\varepsilon_0 c}{2}|E(\vec r)|^2\vec u_z}
$$

Le résultat axial est l’ordre dominant de l’approximation. Les petites composantes transverses du flux rendent possible l’élargissement de la section. Pour la puissance intégrée dans un plan perpendiculaire à l’axe, la composante axiale calculée suffit à l’ordre retenu.

### Q42

> [!INDICATION]
> Intégrer le flux sur des anneaux centrés sur l’axe. L’exponentielle devient une intégrale élémentaire avec le changement de variable en $r^2$.

#### Solution

Au col, $|E|^2=|A_0|^2 e^{-2r^2/\delta_0^2}$. Le flux à travers le plan d’orientation $\vec u_z$ s’obtient en intégrant avec l’élément de surface $2\pi r\,\mathrm dr$.

$$
P=\pi\varepsilon_0 c |A_0|^2\int_0^\infty r e^{-2r^2/\delta_0^2}\,\mathrm dr
$$

L’intégrale vaut $\delta_0^2/4$, d’où

$$
\boxed{P=\frac{\pi\varepsilon_0 c}{4}|A_0|^2\delta_0^2}
$$

> [!METHODE]
> En intégrant une intensité axisymétrique, la couronne de rayon $r$ apporte l’élément $2\pi r\,\mathrm dr$. Pour un profil gaussien, la dérivée de l’exponentielle est proportionnelle à $r$ fois cette même exponentielle.

### Q43

> [!INDICATION]
> Convertir les deux longueurs d’onde en pulsations. Le signe du désaccord et le profil d’intensité déterminent où le potentiel est minimal.

> [!INDICATION]
> Pour estimer la pression de radiation, reprendre l’expression à deux termes de Q26 et utiliser la longueur de Rayleigh.

#### Solution

Le désaccord est une différence de pulsations.

$$
\Delta=2\pi c\left(\frac{1}{\lambda}-\frac{1}{\lambda_{\rm Rb}}\right)
$$

$$
\Delta\simeq -6{,}5\times10^{14}\,\mathrm{s^{-1}}
$$

$$
\boxed{\frac{\Delta}{\gamma_{\rm Rb}}\simeq-1{,}6\times10^7}
$$

La formule exacte de Q15 donne $\chi''/|\chi'|\simeq 2{,}6\times10^{-8}$. Sur une distance axiale de l’ordre de $z_R$, le rapport des ordres de grandeur entre le terme de pression de radiation et le terme dipolaire est de l’ordre de $2(\chi''/|\chi'|)kz_R$, soit $10^{-2}$ ici. Dans la direction transverse, l’échelle $\delta_0$ est encore plus courte. La force dipolaire gouverne donc le confinement.

Le désaccord est rouge et le potentiel dipolaire décroît lorsque l’intensité augmente. L’intensité gaussienne est maximale au centre du col, où le potentiel possède **un minimum stable**. La force rappelle l’atome vers l’axe et, au voisinage de celui-ci, vers le plan du col.

Le caractère attractif découle déjà du signe de $\omega_0^2-\omega^2$. Le critère $|\Delta|\gg\gamma_{\rm Rb}$ se rapporte à la largeur de raie. Le remplacement de $\omega+\omega_0$ par $2\omega_0$ utilisé pour l’amplitude du potentiel est une approximation distincte. Ici $|\Delta|/\omega_0$ est de l’ordre de $0{,}27$, ce qui conduit aux ordres de grandeur demandés par le modèle de Q44.

### Q44

> [!INDICATION]
> Calculer la différence de potentiel entre le centre du col et une région sans lumière. Éliminer l’amplitude à l’aide de la puissance calculée en Q42.

#### Solution

On fixe le zéro du potentiel hors du faisceau. Avec la forme approchée de Q27, sa profondeur positive est la valeur absolue du potentiel au col, où $E_0^2=|A_0|^2$.

$$
\Delta E_p=\frac{q_e^2|A_0|^2}{8m_e\omega_{0,\rm Rb}|\Delta|}
$$

En exprimant $|A_0|^2$ par la puissance de Q42, il vient

$$
\boxed{\Delta E_p=\frac{q_e^2 P}{2\pi\varepsilon_0 m_e\delta_0^2 c\omega_{0,\rm Rb}|\Delta|}}
$$

### Q45

> [!INDICATION]
> Comparer la profondeur à l’énergie cinétique moyenne calculée par équipartition pour les trois composantes de vitesse.

#### Solution

Avec $\omega_{0,\rm Rb}=2\pi c/\lambda_{\rm Rb}$, la profondeur de Q44 vaut

$$
\boxed{\Delta E_p\simeq 1{,}1\times10^{-27}\,\mathrm J}
$$

Elle correspond à $\Delta E_p/k_B\simeq 78\,\mu\mathrm K$. L’énergie cinétique moyenne d’un atome dans un gaz parfait classique tridimensionnel vaut $3k_BT/2$. En la comparant à la profondeur du piège, la température caractéristique de capture est

$$
T_{\rm cap}\sim\frac{2\Delta E_p}{3k_B}
$$

$$
\boxed{T_{\rm cap}\sim 5\times10^{-5}\,\mathrm K}
$$

Un piégeage efficace demande une température inférieure à cette échelle afin de limiter la population de particules qui dépassent la profondeur du puits.

La profondeur divisée par $k_B$ exprime une échelle d’énergie en kelvins. La comparaison avec $3k_BT/2$ sert à estimer le confinement dans un seul faisceau. À l’échelle de cette température, la distribution d’énergies comporte encore des atomes très rapides. L’écart entre les niveaux du réseau formé par deux faisceaux est un autre critère, traité en Q50.

### Q46

> [!INDICATION]
> Obtenir le faisceau retour en inversant l’axe de propagation.

> [!INDICATION]
> Avec une même amplitude au col, repérer ce qui est pair et ce qui est impair dans le module et la phase des amplitudes spatiales.

#### Solution

Le faisceau retour s’obtient en remplaçant $z$ par $-z$ dans le champ de Q31 à Q35, avec la même polarisation et la même amplitude complexe $A_0$ au col. Posons

$$
G(r,z)=\frac{\delta_0}{\delta(z)}\exp\!\left(-\frac{r^2}{\delta(z)^2}\right)
$$

$$
\eta(r,z)=-\arctan\!\left(\frac{z}{z_R}\right)+\frac{k r^2 z}{2(z_R^2+z^2)}
$$

$G$ est paire en $z$ et $\eta$ impaire. Les deux amplitudes spatiales s’écrivent $A_0 G e^{\pm i(kz+\eta)}$. Leur somme donne le champ complexe

$$
\boxed{\vec E=2A_0 G(r,z)\cos\bigl(kz+\eta(r,z)\bigr)e^{-i\omega t}\vec u_x}
$$

Le terme $-\arctan(z/z_R)$ provient de la phase de $A(z)$. Le terme proportionnel à $r^2$ vient de la partie imaginaire de $-kr^2/q(z)$. Ils traduisent respectivement la phase de Gouy et la courbure du front d’onde. Tous deux changent de signe quand on inverse la propagation.

### Q47

> [!INDICATION]
> Insérer dans le potentiel dipolaire le carré de l’amplitude de la somme des deux champs. Comparer l’échelle du facteur oscillant à celle de l’enveloppe.

#### Solution

Avec $\Delta E_p$ la profondeur obtenue pour un seul faisceau en Q44, le potentiel de Q27 est

$$
\boxed{E_p(r,z)=-4\Delta E_p\,G(r,z)^2\cos^2\bigl(kz+\eta(r,z)\bigr)}
$$

L’enveloppe en valeur absolue vaut

$$
U_{\rm env}(r,z)=\frac{4\Delta E_p}{1+(z/z_R)^2}\exp\!\left(-\frac{2r^2}{\delta(z)^2}\right)
$$

Le facteur $\cos^2$ est la somme d’une constante et d’une sinusoïde de phase $2(kz+\eta)$. Dans le cœur du faisceau, $\eta$ évolue sur l’échelle de Rayleigh. La période locale du réseau est donc voisine de $\lambda/2$.

$$
\frac{\lambda}{2}\simeq 0{,}53\,\mu\mathrm m
$$

$$
z_R\simeq 3{,}0\,\mathrm{cm}
$$

Sur quelques périodes près du col, on peut prendre $A(z)\simeq A_0$ et $\delta(z)\simeq\delta_0$ et négliger la correction lente de phase devant $kz$.

> [!PIEGE]
> Additionner les champs complexes avant de calculer leur module carré. Pour deux faisceaux cohérents de même amplitude, le maximum du champ est doublé à un ventre.

Le signe rouge du désaccord place les minima dans les zones de champ maximal. Près du col, les plans de piégeage ont donc les positions $kz\simeq j\pi$ pour $j$ entier. La variation de l’enveloppe sur une maille est petite puisque $\lambda/(2z_R)$ est de l’ordre de $2\times10^{-5}$.

### Q48

> [!INDICATION]
> Développer le potentiel autour d’un ventre central favorable au désaccord rouge. Soustraire le fond du puits avant d’identifier les raideurs.

#### Solution

Le minimum central correspond à $r=0$ et $z=0$. À température assez basse, les atomes restent près de ce minimum, où $r\ll\delta_0$ et $|kz|\ll1$. Avec l’approximation de Q47 et en retranchant le fond du puits $E_p(0,0)=-4\Delta E_p$, le développement à l’ordre deux donne

$$
E_p(r,z)-E_p(0,0)\simeq 4\Delta E_p\left(\frac{2(x^2+y^2)}{\delta_0^2}+k^2z^2\right)
$$

L’identification avec l’énergie harmonique demandée donne

$$
\boxed{\omega_x=\sqrt{\frac{16\Delta E_p}{m_{\rm Rb}\delta_0^2}}}
$$

$$
\boxed{\omega_y=\omega_x}
$$

$$
\boxed{\omega_z=k\sqrt{\frac{8\Delta E_p}{m_{\rm Rb}}}}
$$

Dans les directions transverses, la courbure provient du développement $e^{-2r^2/\delta_0^2}\simeq 1-2r^2/\delta_0^2$. Selon $z$, c’est le développement $\cos^2(kz)\simeq 1-k^2z^2$ qui domine. Le produit des deux corrections est d’ordre quatre. La profondeur $\Delta E_p$ désigne toujours celle à un seul faisceau, utilisée comme unité d’énergie dans le réseau.

### Q49

> [!INDICATION]
> Former le quotient des pulsations pour simplifier la profondeur du puits et la masse. Comparer les deux tailles caractéristiques qui restent.

#### Solution

Les pulsations de Q48 donnent

$$
\frac{\omega_x}{\omega_z}=\frac{\sqrt2}{k\delta_0}
$$

$$
\boxed{\frac{\omega_x}{\omega_z}\simeq 2{,}4\times10^{-3}}
$$

Le confinement est beaucoup plus fort selon $z$ que dans le plan transverse.

### Q50

> [!INDICATION]
> Convertir l’écart entre les niveaux axiaux en une température. Formuler le critère en comparant des énergies.

#### Solution

L’écart entre les niveaux axiaux successifs vaut $\hbar\omega_z$. Le mouvement axial est gelé dans le niveau fondamental lorsque $k_BT\ll\hbar\omega_z$. La pulsation calculée en Q48 vaut

$$
\omega_z\simeq 1{,}4\times10^6\,\mathrm{s^{-1}}
$$

La température caractéristique est donc

$$
T_z=\frac{\hbar\omega_z}{k_B}
$$

$$
\boxed{T_z\simeq 1{,}1\times10^{-5}\,\mathrm K}
$$

Le régime bidimensionnel est atteint à des températures **nettement inférieures à une dizaine de microkelvins**.

Pour un oscillateur axial à l’équilibre thermique, le rapport des populations du premier état excité et de l’état fondamental comporte le facteur $e^{-\hbar\omega_z/(k_BT)}$. Le régime à deux dimensions correspond à la suppression exponentielle de cette excitation. Le mouvement axial garde l’énergie de point zéro $\hbar\omega_z/2$ dans le niveau fondamental.

## Partie III — Physique des gaz d’atomes froids à deux dimensions

**Rappels de cours.** L’équilibre d’un système isolé rend stationnaire l’entropie vis-à-vis des échanges internes. Pour deux amplitudes cohérentes, le terme d’interférence dépend de leur différence de phase. Dans une description par une fonction d’onde, la densité est liée au module carré, et le courant s’exprime à partir du gradient de la phase.

Les interférences produites après le temps de vol mesurent la phase relative des deux plans. Un enroulement autour d’un cœur déplace localement les franges et donne un accès expérimental à la phase du gaz.

### Q51

> [!INDICATION]
> Partir de l’identité thermodynamique pour un système dont le nombre de particules varie. Tenir compte du fait que la région reste de volume fixé.

#### Solution

L’identité thermodynamique du gaz dans la région $i$ s’écrit $\mathrm dU_i=T_i\mathrm dS_i-p_i\mathrm dV_i+\mu_i\mathrm dN_i$. Pour une région de volume fixé, elle donne

$$
\boxed{\mathrm dS_i=\frac{\mathrm dU_i-\mu_i\mathrm dN_i}{T_i}}
$$

### Q52

> [!INDICATION]
> Écrire l’entropie totale à partir des entropies régionales. Préciser le critère variationnel d’équilibre du système global isolé.

#### Solution

L’entropie est additive pour les deux sous-systèmes thermodynamiques.

$$
\mathrm dS=\mathrm dS_1+\mathrm dS_2
$$

À l’équilibre du système isolé $V_1+V_2$, l’entropie est maximale sous les contraintes sur l’énergie et le nombre de particules. **Sa variation au premier ordre est nulle** pour tout échange infinitésimal autorisé.

### Q53

> [!INDICATION]
> Choisir l’énergie et le nombre de particules d’une seule région comme variables d’échange. Exiger la stationnarité pour chacun des deux types d’échange.

#### Solution

Les échanges internes vérifient $\mathrm dU_2=-\mathrm dU_1$ et $\mathrm dN_2=-\mathrm dN_1$. En utilisant Q51 dans la condition de Q52, on trouve

$$
\left(\frac1{T_1}-\frac1{T_2}\right)\mathrm dU_1+ \left(\frac{\mu_2}{T_2}-\frac{\mu_1}{T_1}\right)\mathrm dN_1=0
$$

Les variations $\mathrm dU_1$ et $\mathrm dN_1$ étant indépendantes, leurs coefficients s’annulent. On en déduit successivement

$$
\boxed{T_1=T_2}
$$

$$
\boxed{\mu_1=\mu_2}
$$

Le coefficient associé à l’échange d’énergie s’annule en premier et fixe l’égalité des températures. À cette température commune, le coefficient de l’échange de particules fixe l’égalité des potentiels chimiques. L’argument suppose une paroi fictive perméable aux deux échanges et fixe les volumes tout au long de la variation.

### Q54

> [!INDICATION]
> Varier le choix des deux régions de la construction précédente. Examiner la portée de la conclusion pour les points qui communiquent à l’intérieur du gaz.

#### Solution

On peut choisir deux régions quelconques dans le gaz en équilibre entre lesquelles les échanges d’énergie et de particules sont possibles. D’après Q53, elles ont la même température et le même potentiel chimique. **$T$ et $\mu$ sont uniformes dans le gaz**, y compris en présence du potentiel extérieur qui intervient dans $\mu$.

### Q55

> [!INDICATION]
> Lire le potentiel chimique comme le coût d’ajout d’une particule. Distinguer l’interaction avec le piège de celle avec le gaz déjà présent.

#### Solution

Le potentiel chimique est la dérivée de l’énergie interne par rapport au nombre de particules à entropie et volume fixés. Dans le modèle local de l’énoncé, **$E_p(r)$ est le coût d’énergie potentiel externe pour un atome ajouté**, et **$gn_{2D}(r)$ le coût dû à l’interaction avec les atomes déjà présents**. Ce dernier terme correspond à une énergie d’interaction par unité de surface $gn_{2D}^2/2$.

L’énergie d’interaction surfacique du modèle vaut $gn^2/2$ pour la densité $n$. Sa dérivée par rapport à cette densité vaut $gn$. Le facteur $1/2$ évite de compter deux fois les paires dans l’énergie, et disparaît dans le coût marginal. En présence du piège, le coût total reste commun à l’équilibre grâce au réarrangement spatial de la densité.

### Q56

> [!INDICATION]
> Utiliser l’uniformité de $\mu$ pour isoler la densité. Chercher où cette expression s’annule, puis imposer la positivité de la densité.

#### Solution

Avec $\mu$ uniforme, la relation d’état dans le gaz donne $n_{2D}(r)=(\mu-\kappa r^2/2)/g$. Pour un gaz répulsif ($g>0$) et un piège harmonique de raideur $\kappa>0$, la densité est donnée par cette expression lorsqu’elle est positive, puis vaut zéro.

$$
\boxed{n_{2D}(r)=\frac1g\max\!\left(0,\mu-\frac{\kappa r^2}{2}\right)}
$$

À la limite du nuage, $\kappa R_0^2/2=\mu$, d’où

$$
\boxed{R_0=\sqrt{\frac{2\mu}{\kappa}}}
$$

Le profil radial est une arche parabolique décroissante, de tangente horizontale à l’origine et tronquée en $R_0$. Sur un diamètre, il s’étend symétriquement de $-R_0$ à $R_0$.

~~~text
n₂D
│────╮
│    ╰─╮
│      ╰╮
│       ╰╮
│        ╰╮
└─────────┴──────── r
0         R₀
~~~

> [!METHODE]
> Dans un profil de densité à bord libre, commencer par résoudre l’équation d’état dans la région occupée. Déterminer le rayon du support par l’annulation de la densité, puis prolonger par le vide.

Quand $\kappa$ est positif, le coût extérieur croît vers le bord. Pour $g>0$, la densité est donc maximale au centre et décroît vers le bord. La parabole est ici radiale. L’intégrale de normalisation se fait sur un disque et tient compte de l’aire croissante des couronnes.

### Q57

> [!INDICATION]
> Intégrer en coordonnées polaires jusqu’à la limite du support. Remplacer le rayon par la relation trouvée en Q56 avant d’isoler $\mu$.

#### Solution

Le nombre total est l’intégrale de la densité surfacique sur le disque occupé.

$$
N=\frac{2\pi}{g}\int_0^{R_0}\left(\mu-\frac{\kappa r^2}{2}\right)r\,\mathrm dr
$$

Avec $R_0^2=2\mu/\kappa$, cette intégrale donne

$$
N=\frac{\pi\mu^2}{g\kappa}
$$

Pour un nuage non vide et avec le fond du piège comme origine d’énergie, $\mu>0$. Ainsi,

$$
\boxed{\mu=\sqrt{\frac{Ng\kappa}{\pi}}}
$$

Une manière rapide de vérifier le facteur numérique consiste à poser $u=r^2/R_0^2$. L’élément de surface vaut alors $\pi R_0^2\,\mathrm du$. Dans cette variable, la densité décroît linéairement de sa valeur centrale à zéro, de $0$ à $1$. La densité moyenne sur le disque vaut donc la moitié de la densité centrale.

### Q58

> [!INDICATION]
> Calculer séparément le déplacement et l’énergie cinétique pour chacun des deux trajets. Évaluer les contributions spatiale et temporelle à la phase avec les relations données.

#### Solution

La particule se déplace librement selon $z$, avec pour vitesse constante

$$
\boxed{\vec v_\pm=\frac{z\mp d/2}{t}\vec u_z}
$$

Les relations de Planck-Einstein donnent $\vec q_\pm=m\vec v_\pm/\hbar$ et $\omega_\pm=mv_\pm^2/(2\hbar)$. En évaluant $\vec q_\pm\cdot\overrightarrow{M_\pm M}-\omega_\pm t$ avec la vitesse associée à ce trajet, on obtient

$$
\boxed{\varphi_\pm(M)=\frac{m(z\mp d/2)^2}{2\hbar t}}
$$

L’onde associée à chaque trajet a la vitesse imposée par son déplacement pendant le temps de vol. Le produit spatial $\vec q_\pm\cdot\overrightarrow{M_\pm M}$ vaut $m v_\pm^2 t/\hbar$. Le terme temporel en vaut la moitié. Cette différence rend la phase quadratique en déplacement, quel que soit le signe de la vitesse.

### Q59

> [!INDICATION]
> Soustraire les deux phases de Q58 et repérer les termes qui se compensent. Préciser l’ordre de la soustraction.

#### Solution

On choisit de soustraire la phase issue de $M_+$ à celle issue de $M_-$.

$$
\delta\varphi=\varphi_--\varphi_+
$$

La différence des carrés $(z+d/2)^2-(z-d/2)^2$ vaut $2zd$. Il en résulte

$$
\boxed{\delta\varphi=\frac{mdz}{\hbar t}}
$$

### Q60

> [!INDICATION]
> Relier les maxima voisins à la périodicité du terme d’interférence. Mesurer plusieurs intervalles le long de $z$ sur la figure 2.b et utiliser la barre d’échelle.

#### Solution

L’interférence des deux ondes de matière module la densité selon $z$. Les bandes de la figure 2.b, sensiblement parallèles à $x$, indiquent une phase relative presque constante le long de chaque frange. Entre deux maxima voisins, le déphasage varie de $2\pi$. L’interfrange $i_z$ vérifie donc

$$
i_z=\frac{2\pi\hbar t}{md}
$$

Sur la figure du PDF, l’écart entre plusieurs maxima successifs, ramené à une période, est comparable à la barre de $20\,\mu\mathrm m$. Pour le rubidium et $t=12\,\mathrm{ms}$,

$$
d=\frac{ht}{m_{\rm Rb}i_z}
$$

$$
\boxed{d\simeq 3\,\mu\mathrm m}
$$

Cette valeur est déduite de l’image expérimentale. Elle est supérieure à la période géométrique du réseau modélisé avec les deux faisceaux opposés de la partie II.

La densité est proportionnelle au module carré de la somme des amplitudes des deux plans. En notant $\rho_\pm$ leurs contributions séparées et $\phi_{\rm rel}$ leur phase relative initiale dans l’ordre choisi,

$$
\rho_{\rm tot}=\rho_++\rho_-+2\sqrt{\rho_+\rho_-}\cos\!\left(\frac{mdz}{\hbar t}+\phi_{\rm rel}\right)
$$

Une phase initiale constante translate les franges sans modifier leur espacement. On compare sur le panneau 2.b la distance entre plusieurs crêtes et la barre de $20\,\mu\mathrm m$. L’interfrange donne un écart proche de $2{,}7\,\mu\mathrm m$ avant arrondi. La demi-longueur d’onde du piège illustratif de Q47 donnerait un interfrange d’environ $100\,\mu\mathrm m$ pour ce temps de vol. C’est la mesure sur la figure qui fixe l’écart des plans dans cette expérience.

### Q61

> [!INDICATION]
> Dériver le module carré, puis utiliser les équations pour $\psi$ et pour sa conjuguée. Repérer le terme qui s’élimine quand le potentiel est réel.

> [!INDICATION]
> Reconnaître une divergence avant d’introduire le module et la phase de la fonction d’onde.

#### Solution

On dérive $N\psi^*\psi$ et on applique l’équation de Schrödinger et sa conjuguée. Le potentiel réel s’élimine. Il reste

$$
\partial_t\rho=\frac{i\hbar N}{2m}\bigl(\psi^*\Delta\psi-\psi\Delta\psi^*\bigr)
$$

Par l’identité de divergence de l’énoncé, le courant de particules est

$$
\vec j=\frac{\hbar N}{2im}\bigl(\psi^*\operatorname{grad}\psi-\psi\operatorname{grad}\psi^*\bigr)
$$

En écrivant $\psi=\sqrt{\rho/N}e^{i\chi}$, les dérivées du module se compensent. Là où $\rho>0$, on peut écrire $\vec j=\rho\vec v$ et on obtient

$$
\boxed{\vec v=\frac{\hbar}{m}\operatorname{grad}\chi}
$$

$$
\boxed{\partial_t\rho+\operatorname{div}(\rho\vec v)=0}
$$

L’équation traduit **la conservation locale du nombre de particules**. $\vec v$ est la vitesse du courant de particules, c’est-à-dire le flux de particules rapporté à leur densité.

En dérivant $\psi$, le terme qui différencie le module est réel après multiplication par $\psi^*$. Il se simplifie avec son conjugué dans le courant. La dérivée de la phase fournit, elle, la partie imaginaire du gradient complexe. En intégrant l’équation de continuité sur un domaine du plan, la variation du nombre d’atomes y est égale à l’opposé du flux sortant à travers son bord.

### Q62

> [!INDICATION]
> Reconnaître dans l’intégrale la différentielle de la phase le long du trajet. Choisir cette phase de façon continue sur le contour.

#### Solution

Le long d’un chemin où $\psi$ est non nulle, on suit une détermination continue de sa phase. En intégrant $\vec v\cdot\mathrm d\vec\ell=(\hbar/m)\,\mathrm d\chi$,

$$
\boxed{\int_A^B\vec v\cdot\mathrm d\vec\ell=\frac{\hbar}{m}\Delta\chi}
$$

### Q63

> [!INDICATION]
> Comparer les facteurs de phase au point de départ et au point de retour. Distinguer la valeur de l’exponentielle de celle de son argument suivi continûment.

#### Solution

Au retour au point de départ, la fonction d’onde reprend sa valeur. Son facteur de phase vérifie $e^{i\Delta\chi}=1$. Une phase suivie continûment peut donc varier d’un nombre entier de tours.

$$
\boxed{\Delta\chi=2\pi n}
$$

> [!PIEGE]
> Une phase calculée avec un argument principal peut sauter lorsqu’on traverse sa coupure. Pour une circulation, on suit la phase sans saut sur tout le trajet et on compare les valeurs déroulées au départ et à l’arrivée.

### Q64

> [!INDICATION]
> Combiner les deux résultats précédents et convertir $\hbar$ en $h$. Examiner le rôle du sens de parcours.

#### Solution

En substituant la variation de phase de Q63 dans Q62 et en utilisant $h=2\pi\hbar$, on obtient pour un contour fermé

$$
\boxed{\Gamma_n=n\frac{h}{m}}
$$

L’entier $n$ est signé et dépend de l’enroulement de la phase pour l’orientation choisie.

### Q65

> [!INDICATION]
> La rotation fixe la dépendance en angle des composantes polaires. Pour décider si une composante radiale est possible, faire un bilan de particules à travers un cercle.

#### Solution

La symétrie de révolution impose que les composantes polaires dépendent seulement de $r$. Pour un tourbillon stationnaire sans source ni puits, le flux de particules à travers tout cercle est nul. Comme $v_r$ est constante sur un cercle, le flux vaut $2\pi r\bar\rho(r)v_r(r)$, où $\bar\rho(r)$ est la densité moyenne sur ce cercle. Dès que cette densité est positive, $v_r$ est nulle. **Le champ de vitesse est orthoradial**, de direction $\vec u_\theta$.

Une rotation peut laisser invariant un champ dont les deux composantes polaires dépendent seulement de $r$. Il faut donc utiliser aussi l’absence de débit radial du vortex stationnaire. Le bilan d’un disque impose la nullité de la composante radiale sur son bord, et l’on peut recommencer pour tout rayon où le fluide est présent.

### Q66

> [!INDICATION]
> Choisir comme contour un cercle centré sur le cœur. La symétrie donne la même composante orthoradiale tout le long.

#### Solution

Sur un cercle centré à l’origine et orienté dans le sens de $\theta$ croissant, la circulation vaut $2\pi r v_\theta(r)$. En l’identifiant à $h/m$, on obtient pour $r>0$

$$
\boxed{\vec v(r,\theta)=\frac{\hbar}{mr}\vec u_\theta}
$$

### Q67

> [!INDICATION]
> Écrire le gradient en polaires et identifier chacune de ses composantes. Intégrer les relations obtenues en tenant compte du sens du vortex.

#### Solution

La composante radiale du gradient de phase donne $\partial_r\chi=0$. Sa composante orthoradiale vaut $\partial_\theta\chi/r$, donc $\partial_\theta\chi=1$. On obtient la phase à une constante spatiale près.

$$
\boxed{\chi(r,\theta)=\theta+\chi_0\pmod{2\pi}}
$$

La phase $\theta+\chi_0$ comporte une variation de $2\pi$ quand on fait un tour positif, conformément à Q63. Le champ de vitesse est singulier au centre dans cette description idéale. Pour une fonction d’onde continue, le module s’annule au cœur où la phase ne peut être définie.

### Q68

> [!INDICATION]
> Comparer le facteur de phase en deux points opposés et insérer ce changement dans le terme d’interférence avec l’autre plan. Chercher sur la figure 2.c la conséquence sur les franges.

#### Solution

Un demi-tour autour du cœur augmente la phase de $\pi$ et multiplie le facteur de phase par $-1$. Pour un module axisymétrique, $\psi(r,\theta+\pi)=-\psi(r,\theta)$. Si un seul des deux plans contient le tourbillon, la perturbation de phase se retrouve dans le terme d’interférence. Le décalage de $\pi$ échange crêtes et creux, soit un décalage local d’une demi-frange. **La dislocation des franges visible sur la figure 2.c est compatible avec ce tourbillon dans l’un des plans.**

Sur le panneau 2.b, une frange peut se suivre le long de $x$ à $z$ presque constant. Dans le panneau 2.c, les franges se décalent de part et d’autre du défaut. Le profil attendu est celui d’un terme d’interférence dont la phase relative s’enroule. Le changement de signe après un demi-tour fournit la lecture locale du décalage observé.

## Bilan

- **Oscillateur et dipôle.** Rationaliser une réponse complexe pour identifier dispersion et absorption. Revenir aux amplitudes physiques pour calculer les produits moyens. Refaire Q16 et Q26 avec la convention $e^{-i\omega t}$ pour contrôler les signes.
- **Faisceau et confinement.** Comparer la largeur à l’échelle de Rayleigh, intégrer le flux avec l’élément de surface polaire et déterminer une raideur par développement au second ordre. Q39, Q42 et Q48 donnent trois exemples de ces calculs.
- **Équilibre et mesure.** Traiter les échanges d’énergie et de particules comme deux variations indépendantes. En expansion balistique, distinguer la largeur thermique d’un nuage de la période des franges formées par deux nuages. Reprendre Q23 et Q60 avec leurs deux échelles de longueur.
- **Phase et circulation.** Passer de Schrödinger à l’équation de continuité, puis intégrer le gradient de phase en suivant l’argument le long du contour. Q61 à Q66 expliquent pourquoi la présence d’un cœur peut donner une circulation non nulle.

Les points à revoir sont les relations de Maxwell en notation complexe, la moyenne d’un produit sinusoïdal, l’équipartition et la définition thermodynamique du potentiel chimique. Dans les applications numériques, conserver la distinction entre fréquence et pulsation, et comparer $k_BT$ à l’écart d’énergie pertinent pour le degré de liberté étudié.
