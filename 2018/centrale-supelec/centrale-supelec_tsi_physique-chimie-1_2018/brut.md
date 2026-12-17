# Centrale-Supélec TSI — Physique-chimie 1 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve dure 4 heures, calculatrices autorisées. Ses 55 questions portent sur les vibrations libres d’un verre, la mesure optique de sa réponse forcée et la sélection de fréquence dans une boucle hautparleur–microphone. L’extraction conserve les graduations de plusieurs figures, mais pas leurs tracés. On distingue donc les valeurs calculables des mesures qui exigeraient la figure originale.

## Partie I — Analyse expérimentale des vibrations du verre

### I.A – Analyse qualitative de l’enregistrement

### Q1
#### Solution

Le choc excite plusieurs déformations libres du verre. Chacune possède une forme spatiale et une fréquence caractéristiques : c’est un **mode propre**. Le microphone enregistre la superposition de leurs contributions. Le mode de plus basse fréquence est le **fondamental** ; les autres sont des **partiels**, appelés **harmoniques** lorsque leurs fréquences sont des multiples entiers de la fondamentale.

### Q2
#### Solution

La fréquence du son désigne ici sa fondamentale, non la fréquence unique d’une sinusoïde. Elle se lit sur la première raie ou se déduit de la pseudo-période du signal. Le balayage ultérieur du mode 1, entre 538 et 541 Hz, permet de retenir

$$\boxed{f_1\simeq 5{,}4\times10^2\ \mathrm{Hz}}$$

soit une pseudo-période $T_1=1/f_1\simeq1{,}85\ \mathrm{ms}$.

### Q3
#### Solution

Le périmètre du bord vaut $P=\pi D\simeq0{,}38\ \mathrm m$. En prenant un tour de bord comme distance caractéristique parcourue en une période, on obtient

$$v\simeq \pi D f_1\simeq 2{,}0\times10^2\ \mathrm{m\,s^{-1}}.$$

Plus précisément, si le mode présente $p$ longueurs d’onde sur le bord, sa vitesse de phase est $\pi D f_1/p$ ; pour deux longueurs d’onde, elle vaut environ $1{,}0\times10^2\ \mathrm{m\,s^{-1}}$. **L’estimation est de l’ordre de $10^2\ \mathrm{m\,s^{-1}}$** pour un mode de bas rang. Ce n’est pas une mesure du temps de vol du choc.

### Q4
#### Solution

La relation harmonique est **$f_n=n f_1$**. Pour $f_1\simeq540\ \mathrm{Hz}$, les positions correspondantes dans la fenêtre de 0 à 2,5 kHz sont environ **0,54 ; 1,08 ; 1,62 ; 2,16 kHz**. Ce sont les positions calculées des quatre premiers rangs ; les traits du spectre extrait ne permettent pas de vérifier individuellement les rangs effectivement visibles.

### Q5
#### Solution

Il faut une **sensibilité pratiquement constante sur la bande contenant les raies étudiées**. Sinon, le microphone multiplie chaque amplitude par un gain différent et fausse leurs rapports. Pour une reproduction également fidèle de la forme temporelle, le déphasage doit, dans cette bande, se réduire à un retard commun.

### Q6
#### Solution

Les spectres successifs renseignent sur **l’amplitude, la persistance et l’amortissement de chaque mode**. On compare la hauteur d’une même raie à plusieurs dates, puis l’évolution des hauteurs relatives. Une disparition plus rapide des harmoniques que du fondamental rend le son tardif plus proche d’un son pur. Le classement détaillé des décroissances n’est pas lisible dans l’extraction.

### I.B – Estimation du facteur de qualité $Q$

### Q7
#### Solution

La projection de la deuxième loi de Newton donne $m\ddot x=-kx-\alpha\dot x$. Après division par $m$,

$$\ddot x+\frac{\omega_0}{Q}\dot x+\omega_0^2x=0,$$

avec

$$\boxed{\omega_0=\sqrt{\frac{k}{m}}}$$

$$\boxed{Q=\frac{\sqrt{km}}{\alpha}}$$

### Q8
#### Solution

**$\omega_0$ est la pulsation propre non amortie**, en $\mathrm{rad\,s^{-1}}$. **$Q$ est le facteur de qualité**, sans dimension. Plus il est grand, plus la perte relative d’énergie par période est faible et plus longtemps les oscillations libres persistent.

### Q9
#### Solution

Posons $\gamma=\omega_0/(2Q)$. Pour $Q>1/2$, la pseudo-pulsation est $\omega_d=\sqrt{\omega_0^2-\gamma^2}$. Les conditions initiales imposent

$$x(t)=\frac{V_0}{\omega_d}e^{-\gamma t}\sin(\omega_dt).$$

En amortissement faible, $\omega_d\simeq\omega_0$, d’où

$$\boxed{x(t)\simeq\frac{V_0}{\omega_0}e^{-\omega_0t/(2Q)}\sin(\omega_0t)}$$

Le tracé part de zéro avec la pente $V_0$ et oscille entre deux enveloppes exponentielles opposées.

### Q10
#### Solution

Le frottement fluide prévoit des oscillations presque isochrones dont **l’enveloppe d’amplitude décroît exponentiellement**. Pour un mode isolé, les maxima de même signe séparés d’une pseudo-période sont donc dans un rapport constant. C’est le critère d’accord à vérifier sur la figure 3, de préférence après le transitoire où plusieurs modes se superposent.

### Q11
#### Solution

L’amplitude spectrale du mode 1 suit $a(t)=a(0)e^{-t/\tau_A}$ avec $\tau_A=2Q/\omega_0$. Pour deux hauteurs de raie aux dates $t_a<t_b$,

$$\boxed{Q\simeq\frac{\pi f_1(t_b-t_a)}{\ln[a(t_a)/a(t_b)]}}$$

À 540 Hz, $Q\simeq1{,}7\times10^3\,(\tau_A/1\ \mathrm s)$. **Une décroissance à l’échelle de la seconde suggère donc un facteur de qualité de l’ordre du millier.** Les dates seules, sans les hauteurs de la figure 5, ne donnent pas une mesure de $\tau_A$.

### Q12
#### Solution

Le transitoire à l’établissement du régime forcé est une solution de l’équation libre. Son amplitude résiduelle est divisée par $e$ en $\tau_A=Q/(\pi f_0)$, où $f_0=\omega_0/(2\pi)$. Elle est ramenée à 5 % en

$$\boxed{t_{5\,\%}=\tau_A\ln 20\simeq3\tau_A}$$

Il faut donc attendre **quelques secondes** pour un temps d’amortissement de l’ordre de la seconde ; la durée dépend de la tolérance choisie.

## Partie II — Étude de la résonance en amplitude du verre en régime sinusoïdal forcé

### II.A – Approche théorique

### Q13
#### Solution

$\underline X=Xe^{j\varphi}$ est **l’amplitude complexe du déplacement**. Son module $X$ est l’amplitude crête, en mètres ; son argument $\varphi$ est la phase du déplacement à l’origine des temps. Le déphasage par rapport à l’excitation vaut $\varphi-\Phi$.

### Q14
#### Solution

En notation complexe, la dérivation multiplie par $j\omega$. L’équation donne

$$\left(\omega_0^2-\omega^2+j\frac{\omega_0\omega}{Q}\right)\underline X=A_0e^{j\Phi}.$$

Pour $A_0\geq0$,

$$\boxed{X(\omega)=\frac{A_0}{\sqrt{(\omega_0^2-\omega^2)^2+(\omega_0\omega/Q)^2}}}$$

### Q15
#### Solution

À pulsation nulle, $X(0)=A_0/\omega_0^2$ est **non nul**. À haute pulsation, $X\sim A_0/\omega^2$ tend vers zéro. Avec le grand facteur de qualité du verre, le graphe présente un **pic étroit près de $\omega_0$** entre ces deux limites. C’est le graphe de passe-bas résonant répondant à ces trois critères ; son numéro n’est pas récupérable dans la figure 8 extraite.

### Q16
#### Solution

Posons $u=(\omega/\omega_0)^2$. Maximiser $X$ revient à minimiser $D(u)=(1-u)^2+u/Q^2$ sur $u\geq0$. Son minimum est atteint en $u=1-1/(2Q^2)$ si cette valeur est positive. Une résonance à pulsation strictement positive existe donc pour

$$\boxed{Q>Q_0=\frac{1}{\sqrt2}}$$

### Q17
#### Solution

La condition de minimum précédente donne

$$\boxed{\omega_r=\omega_0\sqrt{1-\frac{1}{2Q^2}}}$$

### Q18
#### Solution

Pour $Q\gg Q_0$, le terme correctif relatif est de l’ordre de $1/Q^2$ :

$$\boxed{\omega_r\simeq\omega_0}$$

### Q19
#### Solution

À la résonance, $D(u_r)=Q^{-2}[1-1/(4Q^2)]$. Ainsi,

$$X_r=\frac{A_0Q}{\omega_0^2\sqrt{1-1/(4Q^2)}}.$$

Dans l’approximation retenue,

$$\boxed{X_r\simeq\frac{A_0Q}{\omega_0^2}}$$

### Q20
#### Solution

Les coupures encadrent le maximum et vérifient $X(\omega_1)=X(\omega_2)=X_r/\sqrt2$, soit $-3\ \mathrm{dB}$ par rapport au sommet. À grand $Q$, au voisinage de $\omega_0$,

$$\frac{X(\omega)}{X_r}\simeq\frac{1}{\sqrt{1+4Q^2[(\omega-\omega_0)/\omega_0]^2}}.$$

Les deux écarts à $\omega_0$ valent donc approximativement $\pm\omega_0/(2Q)$ et

$$\boxed{\Delta\omega=\omega_2-\omega_1\simeq\frac{\omega_0}{Q}}$$

### II.B – Tracé expérimental

### Q21
#### Solution

Tracer depuis $S'$ les demi-droites passant par les **deux extrémités du miroir**, puis les prolonger jusqu’à l’écran. Après leur passage par le miroir, elles représentent les rayons réfléchis limites ; les segments incidents relient $S$ à ces extrémités. **Hachurer sur l’écran la portion comprise entre les deux impacts et éclairée aussi directement par $S$.** C’est le champ d’interférence.

### Q22
#### Solution

Notons $L_s=\ell+d$. L’image $S'$ est à la cote $-\Delta$, la source à la cote $+\Delta$. En comptant le trajet réfléchi moins le trajet direct,

$$\delta_g=\sqrt{L_s^2+(x+\Delta)^2}-\sqrt{L_s^2+(x-\Delta)^2}.$$

Le développement des racines au premier ordre utile donne

$$\boxed{\delta_g\simeq\frac{2x\Delta}{L_s}}$$

Dans l’air d’indice assimilé à 1, le saut de phase à la réflexion ajoute une demi-longueur d’onde à la différence de marche effective :

$$\boxed{\delta=\delta_g+\frac{\lambda}{2}\pmod{\lambda}}$$

### Q23
#### Solution

Entre deux franges brillantes consécutives, la différence de marche augmente de $\lambda$. Comme $\delta(x+i)-\delta(x)=2\Delta i/L_s$,

$$\boxed{i=\frac{\lambda(\ell+d)}{2\Delta}}$$

### Q24
#### Solution

L’axe $Ox$ étant orienté vers $S$, la distance de la source fixe au miroir mobile vaut $\Delta-x_m(t)$. La séparation entre source et image en vaut le double. Pour $X<\Delta$,

$$\boxed{i(t)=\frac{\lambda(\ell+d)}{2[\Delta-X\cos(\omega t+\varphi)]}}$$

### Q25
#### Solution

L’interfrange est maximal lorsque le miroir est le plus proche de la source. Ainsi $1/i_{\max}=2(\Delta-X)/L_s\lambda$, où le dénominateur désigne le produit $L_s\lambda$. De même, $1/i_{\min}=2(\Delta+X)/(\lambda L_s)$. Par soustraction,

$$\boxed{X=\frac{\lambda(\ell+d)}{4}\left(\frac{1}{i_{\min}}-\frac{1}{i_{\max}}\right)}$$

### Q26
#### Solution

**Non.** La figure évolue à environ 540 Hz, soit une période d’environ 1,85 ms. L’intégration temporelle par l’œil empêche de distinguer les états successifs de l’interfrange.

### Q27
#### Solution

Pour retrouver la même phase à chaque image, l’intervalle entre prises de vue doit contenir un nombre entier $k$ de périodes :

$$\boxed{f_i=\frac{\omega}{2\pi k},\qquad k\in\mathbb N^*}$$

Il faut en outre $f_i\leq100\ \mathrm{Hz}$, soit $k\geq6$ près de 540 Hz, et une pose courte devant la période du mouvement. Cette condition d’immobilité fonctionne quelle que soit la phase initiale.

### Q28
#### Solution

L’immobilité fixe **une** phase d’observation, donc une seule valeur de $i$. À fréquence constante, changer $\Phi$ décale d’autant la phase du mouvement par rapport aux prises de vue. On peut alors **mesurer $i_{\min}$ et $i_{\max}$** sans modifier $X$.

### Q29
#### Solution

Sur chaque image, mesurer perpendiculairement aux franges la distance $p$ en pixels entre deux centres brillants séparés de $N$ interfranges. Alors $i=(p/N)\times1\ \mu\mathrm m$. Retenir les valeurs extrêmes et appliquer Q25. Avec les longueurs du montage,

$$\frac{\lambda(\ell+d)}{4}\simeq7{,}9\times10^{-8}\ \mathrm{m^2}.$$

**Ce coefficient multiplie $1/i_{\min}-1/i_{\max}$ en unités SI pour donner $X$ en mètres.** Si les phases photographiées manquent les extrema, l’estimation est par défaut. Les franges de la figure 10 ne sont pas lisibles : la taille de l’image seule ne détermine pas $X$.

### Q30
#### Solution

La fréquence du sommet est **$f_r\simeq5{,}4\times10^2\ \mathrm{Hz}$**, d’après la fenêtre du balayage. Lire $f_-$ et $f_+$ aux intersections avec $X/X_r=1/\sqrt2$. Alors

$$\boxed{Q\simeq\frac{f_r}{f_+-f_-}}$$

Le mode résonne bien au voisinage de sa fréquence libre, comme prévu en II.A. Un $Q$ de l’ordre du millier donnerait une largeur de l’ordre du demi-hertz. Les intersections manquent dans l’extraction : cette largeur théorique n’est pas une mesure de la figure 11.

### Q31
#### Solution

La fréquence visée est dans la gamme du GBF, mais sa précision de 0,5 % représente près de 540 Hz une incertitude d’environ **2,7 Hz**, supérieure à la demi-largeur de la résonance attendue. **L’accord sur la seule indication du GBF n’est pas fiable.** Cela n’exclut pas d’atteindre le maximum par un balayage suffisamment fin et stable avec contrôle de la réponse du verre.

## Partie III — Mise en résonance du verre par rétroaction : Effet Larsen

### III.A – Première analyse de l’effet Larsen

### Q32
#### Solution

Le hautparleur transforme le signal électrique amplifié en onde acoustique ; le microphone transforme la pression reçue en tension, renvoyée à l’entrée de l’amplificateur. Une fluctuation est renforcée à chaque tour si elle revient en phase et si le gain de boucle en module dépasse 1 au démarrage. Une oscillation s’établit, limitée en amplitude par les non-linéarités. **Le trajet direct dans l’air ferme la boucle même sans vibration notable du verre.**

### Q33
#### Solution

Le sifflement correspond à une **onde progressive pratiquement monochromatique**, donc à un signal quasi sinusoïdal. Dans le modèle unidimensionnel, avec le hautparleur en $z=0$ et l’axe orienté vers le microphone,

$$\boxed{s(z,t)=S_0\cos\!\left[2\pi f\left(t-\frac{z}{c}\right)+\phi_0\right]}$$

### Q34
#### Solution

Le retour électronique étant supposé instantané et non déphaseur, le retard acoustique $d/c$ doit correspondre à un nombre entier de périodes pour que le signal soit renforcé. Ainsi $2\pi f d/c=2\pi n$, d’où

$$\boxed{d=n\lambda_n,\qquad n\in\mathbb N^*}$$

### Q35
#### Solution

Avec $f_n=c/\lambda_n$, chaque rang $n$ définit une hyperbole :

$$\boxed{f_n(d)=\frac{nc}{d}}$$

La constante est **$K_n=nc$**, en $\mathrm{m\,s^{-1}}$.

### Q36
#### Solution

Il faut lire **l’ordonnée minimale et l’ordonnée maximale des points expérimentaux**, tous rangs confondus. Les graduations visibles, de 2,6 à 3,4 kHz, situent le sifflement **vers 3 kHz** ; ce ne sont pas nécessairement $f_1$ et $f_2$. Sans les points, les deux bornes mesurées ne peuvent être isolées.

### III.B – Le microphone électrostatique

### III.B.1) Capacité du condensateur au repos

### Q37
#### Solution

Tout plan contenant la normale à $P_1$ passant par $M$ est un plan de symétrie de la distribution. Le champ appartient à l’intersection de ces plans, donc à cette normale. Les translations parallèles à la plaque laissent la distribution inchangée. Ainsi, en dehors de la nappe chargée,

$$\boxed{\vec E_1(M)=E_{1x}(x)\,\vec e_x}$$

### Q38
#### Solution

La réflexion par rapport à $P_1$ conserve les charges et transforme le champ en son symétrique. Le champ étant normal au plan, **sa composante change de signe** :

$$\boxed{\vec E_1(M')=-\vec E_1(M)}$$

### Q39
#### Solution

Choisissons un cylindre d’axe normal à $P_1$, de bases d’aire $B$ symétriques par rapport à la plaque. Le flux latéral est nul ; chaque base contribue pour $E_1 B$ au flux sortant. La charge enfermée est $\sigma B$. Le théorème de Gauss donne $2E_1B=\sigma B/\varepsilon_0$. Pour $P_1$ en $x=0$,

$$\boxed{\vec E_1(x)=\frac{\sigma}{2\varepsilon_0}\operatorname{sgn}(x)\,\vec e_x\quad(x\ne0)}$$

### Q40
#### Solution

Par superposition, les champs se compensent à l’extérieur et s’ajoutent entre les plaques, de l’armature positive vers la négative :

$$\vec E(x)=
\begin{cases}
\vec 0 & x<0\ \text{ou}\ x>e,\\
\dfrac{\sigma}{\varepsilon_0}\vec e_x & 0<x<e .
\end{cases}$$

**Le champ intérieur est uniforme.** Aux nappes idéales, on distingue les valeurs limites de part et d’autre.

### Q41
#### Solution

Puisque $\vec E=-\operatorname{grad} V$, on a $V_{P_1}-V_{P_2}=\int_0^e E_x\,\mathrm dx$. Avec $\sigma=q/S$, on trouve $u_c=qe/(\varepsilon_0 S)$, soit $u_c=q/C_0$ avec

$$\boxed{C_0=\frac{\varepsilon_0 S}{e}}$$

### III.B.2) Réponse du circuit électrique en régime permanent sinusoïdal

### Q42
#### Solution

L’entrefer instantané vaut $e-x_1(t)$. Au premier ordre en $X_1/e$,

$$C(t)=\frac{\varepsilon_0S}{e-x_1(t)}\simeq C_0\left(1+\frac{X_1}{e}\cos\omega t\right).$$

Ainsi $C(t)\simeq C_0+C_1\cos\omega t$ avec

$$\boxed{C_1=C_0\frac{X_1}{e}}$$

### Q43
#### Solution

La loi des mailles donne $u_c=U_0-u$. Avec les conventions du circuit, $q=C(t)u_c$ et $u/R=\dot q$. La relation exacte est

$$\boxed{\frac{u}{R}=\frac{\mathrm d}{\mathrm dt}\big[C(t)(U_0-u)\big]}$$

### Q44
#### Solution

Au repos, $u=0$. La variation $\delta C=C-C_0$ et la tension $u$ étant du premier ordre en $X_1/e$, on néglige le produit $\delta C\,u$. Q43 devient $u/R=U_0\dot{\delta C}-C_0\dot u$. Or $\dot{\delta C}=-\omega C_1\sin(\omega t)$. Il vient

$$\boxed{\dot u+\omega_0 u=\omega A\cos\!\left(\omega t+\frac{\pi}{2}\right)}$$

avec $A=U_0X_1/e$ et, **pour le circuit du microphone**, $\omega_0=1/(RC_0)$.

### Q45
#### Solution

L’équation complexe est $(\omega_0+j\omega)\underline U=j\omega A$. Pour une polarisation $U_0>0$,

$$\boxed{U=\frac{U_0X_1}{e}\frac{\omega}{\sqrt{\omega_0^2+\omega^2}}}$$

### Q46
#### Solution

À amplitude mécanique $X_1$ donnée, la réponse électrique normalisée vérifie

$$20\log_{10}(U/A)=-10\log_{10}\!\left[1+\left(\frac{\omega_0}{\omega}\right)^2\right].$$

C’est un **passe-haut du premier ordre** : pente de $+20\ \mathrm{dB}$ par décade à basse fréquence, puis palier pour $\omega\gg\omega_0$. C’est le comportement compatible avec la remontée vers la zone de réponse uniforme sous 10 kHz ; ce modèle ne décrit pas le pic mécanique à plus haute fréquence.

### Q47
#### Solution

Lire la fréquence $f_c$ à 3 dB sous le palier de la réponse basse fréquence. Comme $2\pi f_c=1/(RC_0)$,

$$\boxed{C_0=\frac{1}{2\pi Rf_c}}$$

Avec $R=10\ \mathrm{k\Omega}$, cela donne $C_0\simeq15{,}9\ \mu\mathrm F\times(1\ \mathrm{Hz}/f_c)$. La fréquence de coupure n’est pas déductible des seules graduations de la figure 2.

### Q48
#### Solution

La pulsation mécanique propre est repérée, en ordre de grandeur, par la pulsation du pic de la membrane :

$$\boxed{\sqrt{\frac{k_e}{m_e}}\ \sim\ 2\pi f_{\mathrm{pic}}}$$

La résonance est située au-delà de 10 kHz, dans la région des dizaines de kilohertz de la figure 2 : l’échelle correspondante est **de l’ordre de $10^5\ \mathrm{rad\,s^{-1}}$**.

### Q49
#### Solution

Vers 3 kHz, le microphone est dans sa zone de sensibilité pratiquement uniforme, bien au-dessous de la résonance mécanique. **Il ne présente pas dans la bande du sifflement le pic sélectif nécessaire** pour privilégier ces fréquences au détriment de leurs voisines.

### III.C – Rôle du hautparleur dans la cavité acoustique

### Q50
#### Solution

À excitation constante, le microphone étant pratiquement uniforme dans la bande utile, la tension efficace mesurée reproduit le profil d’émission du hautparleur. Celui-ci se comporte comme un **passe-bande**. Les coupures $f_{c1}$ et $f_{c2}$ sont les abscisses des deux intersections avec

$$U_m=\frac{U_{m,\max}}{\sqrt2}.$$

La courbe de la figure 17 n’est pas restituée ; ses coupures numériques ne peuvent pas être lues.

### Q51
#### Solution

La cavité autorise les fréquences $nc/d$, mais le hautparleur ne fournit un gain important que dans une bande limitée. **Le sifflement se fixe sur un mode de la cavité suffisamment amplifié par le hautparleur** : il reste donc dans la même zone de fréquences lors des changements de rang. Les limites expérimentales ne sont pas nécessairement les coupures à $-3\ \mathrm{dB}$ : l’entretien dépend du gain de la boucle entière.

### Q52
#### Solution

Les réflexions sur les deux miroirs superposent deux ondes lumineuses de sens opposés : il se forme une **onde stationnaire**. La condition de phase porte sur un **aller-retour** de longueur $2L$, donc $2L=p\lambda$. Dans la boucle acoustique, seul l’aller de longueur $d$ est parcouru par l’onde sonore ; le retour est électronique.

### Q53
#### Solution

Sur le profil de la figure B, tracer une raie verticale à chaque $f_n=nc/d$, avec un espacement

$$\boxed{\Delta f=\frac{340}{1{,}22}\ \mathrm{Hz}\simeq279\ \mathrm{Hz}}$$

Autour du sifflement, les abscisses à reporter sont :

| Rang $n$ | 9 | 10 | 11 | 12 | 13 |
|---|---:|---:|---:|---:|---:|
| $f_n$ (kHz) | 2,51 | 2,79 | 3,07 | 3,34 | 3,62 |

Prolonger ce peigne sur le domaine de la figure B. Le profil du hautparleur indique la pondération des raies, non leur espacement.

### Q54
#### Solution

À $d=1{,}22\ \mathrm m$, **deux fréquences discrètes peuvent avoir un gain de boucle suffisant**. Selon le mode qui s’établit, deux mesures à cette distance peuvent donc donner deux sifflements distincts. Deux rangs voisins sont séparés de 0,279 kHz. Les ordonnées des deux points, nécessaires pour attribuer leurs rangs précis, ne sont pas visibles.

### Q55
#### Solution

À rang fixé, $f_n=nc/d$ diminue lorsque $d$ augmente. Lorsque le mode devient moins bien amplifié, un mode de rang supérieur, typiquement $n+1$, se trouve mieux placé dans la bande du hautparleur. **La fréquence saute alors vers le haut, puis recommence à décroître sur la nouvelle hyperbole.**

## Bilan

La même dissipation fixe la durée d’extinction du verre et la largeur de sa résonance : à grand $Q$, $\tau_A\simeq Q/(\pi f_0)$ et $\Delta f\simeq f_0/Q$. Les extrema d’interfrange donnent accès à l’amplitude du bord sans contact. Enfin, le sifflement du montage en boucle n’est pas la signature de la résonance du verre : sa fréquence dépend du retard de propagation et de la bande du hautparleur. Aucune contrainte de rupture ni amplitude de rupture n’étant donnée, l’épreuve ne permet pas de calculer un seuil de bris du verre.
