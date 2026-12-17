# Mines-Ponts MP — Sciences industrielles 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Sciences industrielles du concours Mines-Ponts, filière MP, session 2020 : **durée 3 h**, calculatrice et tout dispositif électronique interdits ; énoncé de 16 pages + 3 pages d'annexes, travail reporté sur un **document-réponse de 12 pages** (figures R1 à R4 à compléter). Le sujet porte sur le **manipulateur cartésien FESTO EXCM-30** muni d'un troisième axe Z portant une visseuse, à intégrer dans un poste de vissage automatisé.

**Découpage et notions mobilisées** — 28 questions en trois parties :

- **Partie II — Logique de commande (Q1–Q7)** : diagramme d'états (GRAFCET-like), chronogramme, exigences de sécurité ; modèles géométriques direct et inverse d'une transmission à **courroie unique** (contraintes entre brins, enroulement $R_P\theta$) ; algorithme de retour en position initiale.
- **Partie III — Commande des axes (Q8–Q23)** : modélisation discrète de la courroie par **ressorts** (série/parallèle, raideur équivalente) ; fonction de transfert mécanique du 3e ordre et **approximation par pôle dominant** ; asservissements en cascade : boucle **tachymétrique** (erreur statique, correcteur PI) et boucle de **position** (codeur incrémental, adaptateur, correcteur P, diagramme de Bode, marges de gain/phase, dépassement).
- **Partie IV — Compatibilité de l'axe Z (Q24–Q28)** : matrice d'inertie d'un solide de révolution, **moment dynamique**, théorème du moment dynamique sur {porte-outil, coulisseau, visseuse}, torseur d'encastrement, **facteur de charge** des guidages.

**Difficulté et gestion du temps** : 28 questions en 3 h, soit environ 6 minutes par question en moyenne — avancer sans s'arrêter, les questions de calcul direct (Q4, Q5, Q8, Q13, Q14, Q20, Q27, Q28) rapportent vite. Les questions « image » (chronogramme R1, trajectoires R2, courbes R3, Bode R4) se préparent au brouillon en appliquant la méthode donnée ici. **Questions abordables à ne pas manquer** : Q2–Q5 (algèbre simple), Q8 (série/parallèle), Q12 (limite), Q13–Q14 (codeur, un pas), Q24–Q26 (formules de cours).

**Limite de la source** : extraction texte sans OCR ; annexe 1, figures 5, 6, 12, 19 et documents-réponses R1–R4 sont des images. Pour ces questions, la méthode est donnée et la réponse déductible du texte, avec la limite signalée (voir la revue).

## Partie II — Établissement de la logique de commande

Cette partie fait le lien entre le cahier des charges de sécurité (tableau 2) et la logique de commande : un **diagramme d'états** (Q1), puis les **modèles géométriques** de la transmission à courroie (Q2–Q5), puis l'**algorithme de retour en position initiale** (Q6–Q7). **Rappel de cours** : un diagramme d'états se lit état par état, les transitions étant étiquetées par les événements (boutons `dep`, `ret_pi`) et les conditions (`pos_init`, fins de course) ; pour une transmission à courroie inextensible sans glissement, la longueur totale des brins est conservée, ce qui fournit des contraintes entre leurs variations de longueur.

### Q1
> [!INDICATION]
> Quels sont les états du diagramme (figure 5) et quels événements/fonctions conditionnent chaque transition (tableau 3) ?

> [!INDICATION]
> Quelle est la durée de Prog_RET_PI, et quelles exigences du tableau 2 (Id.1221, Id.1222) ce scénario illustre-t-il ?

#### Solution
Scénario type du chronogramme (figure R1) : à la mise sous tension, le manipulateur est en position initiale (`pos_init` vrai) → état **Attente** ; l'appui sur `dep` enclenche le **Mode automatique** (transition validée seulement si `pos_init`, exigence Id.1221) ; l'appui sur `ret_pi`, possible depuis un état d'immobilité, fait passer en **Retour en PI** ; le programme `Prog_RET_PI` s'exécute pendant **3 s** (durée fixe donnée), puis retour à l'état **Attente** avec `pos_init` vrai.

Chronogramme : Attente → (dep) → Mode automatique → (ret_pi) → Retour en PI pendant 3 s → Attente.

**Conclusion** : les exigences de mise en sécurité sont respectées — le mode automatique n'est enclenchable qu'après un retour en position initiale (Id.1221), et le retour en position initiale est autonome depuis un état d'immobilité (Id.1222), en 3 s. La référence « 1.2.2.1 » de l'énoncé renvoie aux exigences Id.1221/Id.1222 du tableau 2 et à l'exigence Id 1.2.2 « Mise en sécurité » de la figure 4.

*Limite* : figure R1 image non fournie en texte ; le chronogramme ci-dessus est le scénario type déductible du diagramme d'états et des tableaux 2 et 3.

> [!METHODE]
> Pour un chronogramme d'états : placer les états en fonction du temps et ne faire changer d'état qu'aux instants d'événements (boutons) en vérifiant la condition de garde ; la conclusion porte sur l'exigence du cahier des charges que le scénario illustre.

### Q2
> [!INDICATION]
> Quand une poulie de rayon $R_P$ tourne de $\theta_1$, quelle longueur de courroie enroule-t-elle (hypothèse de non-glissement) ?

> [!INDICATION]
> Entre les points A et D, la longueur de courroie variable est composée de quels brins ($x_1$, $y_1$) ? Écrire la conservation de la longueur totale.

#### Solution
Lorsque P2 est bloquée, la rotation $\theta_1$ de P1 dans le sens positif enroule sur P1 une longueur $R_P\theta_1$, prélevée sur le brin libre entre A et D, de longueur utile $x_1 + y_1$ (longueurs enroulées constantes négligées) :

$$\delta x_1 + \delta y_1 = R_P\,\theta_1$$

De même, en inversant les rôles de P1 et P2 :

$$\delta x_2 + \delta y_2 = R_P\,\theta_2$$

(Les signes dépendent de la convention de sens positif de l'annexe 1, image non OCRisée ; la structure des relations est déduite du texte.)

> [!PIEGE]
> Ne pas oublier l'hypothèse de non-glissement poulie/courroie : c'est elle qui donne la longueur enroulée $R_P\theta$.

### Q3
> [!INDICATION]
> Quelles sont les quatre contraintes données entre longueurs de brins ($L_x$, $L_y$ constantes) ? Les dériver une à une.

#### Solution
En dérivant les quatre contraintes géométriques, avec $u_1 = \delta x_1$, $u_2 = \delta x_3$, $u_3 = \delta y_1$, $u_4 = \delta y_2$, $u_x = \delta x_2$, $u_y = \delta y_2$, $u_{x_4} = \delta x_4$ :

$$u_1 + u_2 = 0$$

$$u_1 = u_x$$

$$u_3 + u_4 = 0$$

$$u_2 = u_{x_4}$$

### Q4
> [!INDICATION]
> Combiner les deux relations de Q2 avec les contraintes de Q3 ($u_x = u_1$, $u_y = -u_3$) pour obtenir un système de deux équations à deux inconnues $u_x$, $u_y$.

> [!INDICATION]
> Résoudre par demi-somme et demi-différence.

#### Solution
On obtient :

$$u_x - u_y = R_P\,\theta_1$$

$$u_x + u_y = R_P\,\theta_2$$

d'où :

$$\boxed{\delta x_2 = \frac{R_P}{2}\,(\theta_1 + \theta_2)}$$

$$\boxed{\delta y_2 = \frac{R_P}{2}\,(\theta_2 - \theta_1)}$$

> [!METHODE]
> Transmission à courroie de ce type (cinématique type CoreXY) : la coordonnée selon x dépend de la **somme** des rotations moteurs, celle selon y de leur **différence**.

### Q5
> [!INDICATION]
> Inverser le système de Q4 pour exprimer $\theta_1$ et $\theta_2$ en fonction de $\delta x_2$ et $\delta y_2$.

> [!INDICATION]
> Cas particulier $\delta y_2 = 0$ : que valent $\theta_1$ et $\theta_2$ ? quels moteurs tournent, dans quel sens relatif ?

#### Solution
Par inversion :

$$\boxed{\theta_1 = \frac{\delta x_2 - \delta y_2}{R_P}}$$

$$\boxed{\theta_2 = \frac{\delta x_2 + \delta y_2}{R_P}}$$

Pour un déplacement longitudinal ($\delta x_2 \neq 0$, $\delta y_2 = 0$) : $\theta_1 = \theta_2 = \delta x_2/R_P$. **Les deux moteurs M1 et M2 doivent tourner dans le même sens**, à la même vitesse angulaire (sens positif si $\delta x_2 > 0$, convention de l'annexe 1).

### Q6
> [!INDICATION]
> Pendant le retour en PI, chaque moteur est bloqué ou tourne à $\pm v$ (même $|v|$ pour les deux). Quelles directions de vitesse du chariot cela donne-t-il, d'après Q4 ?

> [!INDICATION]
> Lire l'algorigramme (figure 6) : quelles commandes selon les fins de course fc_x0, fc_y0 ? Où est la position initiale ?

#### Solution
Les directions possibles sont les axes et les diagonales à 45°. Depuis la position de départ de la figure R2, la trajectoire à tracer (flèches) est un **trait brisé dirigé vers $(x_{mini}, y_{mini})$** : par exemple un segment diagonal (un seul moteur tourne) jusqu'à une fin de course, puis un segment selon l'autre direction jusqu'au coin $(x_{mini}, y_{mini})$.

*Limite* : la figure R2 (document-réponses) est une image ; la forme de la trajectoire (segments axiaux et diagonaux vers le coin) est déduite de l'algorigramme et de Q4.

### Q7
> [!INDICATION]
> Lister toutes les combinaisons de rotation possibles des deux moteurs ($\theta_i \in \{-\omega,0,+\omega\}$) et la direction résultante (utiliser Q4).

> [!INDICATION]
> Quelles trajectoires manquent au type proposé sur R2 pour couvrir toutes les positions de départ ?

#### Solution
Les huit directions possibles :

| Commande moteurs | $(\theta_1,\theta_2)$ | Direction du chariot |
|---|---|---|
| M1+ et M2+ | $(+,+)$ | $+x$ |
| M1− et M2− | $(-,-)$ | $-x$ |
| M1− et M2+ | $(-,+)$ | $+y$ |
| M1+ et M2− | $(+,-)$ | $-y$ |
| M1+ seul | $(+,0)$ | $(+x,-y)$ |
| M1− seul | $(-,0)$ | $(-x,+y)$ |
| M2+ seul | $(0,+)$ | $(+x,+y)$ |
| M2− seul | $(0,-)$ | $(-x,-y)$ |

Le type de trajectoire proposé sur R2 (segments axiaux dans un ordre fixé) ne permet pas le retour pour toutes les positions de départ : il faut **ajouter les trajectoires en diagonale à 45°** (un seul moteur tournant) et les variantes d'ordre (x puis y, ou y puis x). L'algorigramme enchaîne : tant que ni fc_x0 ni fc_y0, déplacement en diagonale vers le coin $(x_{mini}, y_{mini})$ (direction $(-x,-y)$, commande M2− seul) ; dès qu'une fin de course est atteinte, déplacement selon l'autre axe ; terminé quand fc_x0 et fc_y0 sont vraies.

> [!PIEGE]
> Une trajectoire « en L » toujours dans le même ordre (d'abord x, puis y) échoue si le départ est tel qu'il faudrait d'abord longer l'autre axe ou couper en diagonal ; d'où les trajectoires supplémentaires à ajouter sur R2.

## Partie III — Commande des axes du manipulateur

Cette partie enchaîne la **modélisation mécanique** (courroie élastique modélisée par ressorts, Q8–Q12) et l'**asservissement** (boucles tachymétrique et de position, Q13–Q23). **Rappel de cours** : ressorts en série (même force, allongements qui s'ajoutent : $1/k = \sum 1/k_i$) et en parallèle (même déplacement, forces qui s'ajoutent : $k = \sum k_i$) ; torseur cinématique, roulement sans glissement ($X_c = R_P\Theta$) ; transformée de Laplace, FTBO/FTBF ($H_{BF} = H_{BO}/(1+H_{BO})$) ; erreur statique d'un système de classe 0 ($\varepsilon = 1/(1+H_{BO}(0))$ pour un échelon unitaire) ; correcteur PI (classe 1 → erreur nulle) ; codeur incrémental en quadrature (4 fronts par période) ; diagramme de Bode (asymptotes −20 dB/déc par pôle/intégrateur), marges de gain et de phase, critère de Nyquist, forme canonique du 2nd ordre ($\omega_0$, $z$, dépassement nul si $z \geq 1$).

### Q8
> [!INDICATION]
> Cas 2 : le point intermédiaire A est-il soumis à quelle force de chaque côté ? Les déplacements de $k_1$ et $k_2$ s'ajoutent-ils ?

> [!INDICATION]
> Cas 3 : les deux ressorts ont-ils le même déplacement ? Leurs forces s'ajoutent-elles ?

#### Solution
**Cas 2 (série)** : A sans masse → même force $F$ dans $k_1$ et $k_2$ ; allongements $F/k_1$ et $F/k_2$ qui s'ajoutent :

$$x = \frac{F}{k_1} + \frac{F}{k_2}$$

$$\boxed{k = \frac{k_1 k_2}{k_1 + k_2}}$$

**Cas 3 (parallèle)** : même déplacement $x$ ; $F = k_1 x + k_2 x$ :

$$\boxed{k = k_1 + k_2}$$

### Q9
> [!INDICATION]
> Isoler la poulie PR (masse et inertie négligées) : que dit le PFD sur les tensions des deux tronçons de courroie qui la sollicitent ?

> [!INDICATION]
> Deux ressorts soumis à la même tension, dont les allongements s'ajoutent : quelle association, et quelle formule de raideur équivalente (Q8) ?

#### Solution
PFD appliqué à la poulie PR isolée (actions : tensions des tronçons, action de la liaison pivot en H) : la résultante des moments en H étant nulle, les deux tronçons $k_{c2}$ et $k_{c3}$ exercent la **même tension** → leurs allongements s'ajoutent → ils sont **en série** :

$$\frac{1}{K_{eq}} = \frac{1}{k_{c2}} + \frac{1}{k_{c3}}$$

$$\boxed{K_{eq} = \frac{k_{c2}\,k_{c3}}{k_{c2} + k_{c3}}}$$

Hypothèses : PR sans masse ni inertie, pivot parfait, dissipations négligées, autres solides indéformables.

> [!METHODE]
> Pour justifier une association de ressorts : isoler le solide intermédiaire ; s'il est sans masse (ou en équilibre), la même force le traverse → série ; s'il subit le même déplacement → parallèle.

### Q10
> [!INDICATION]
> Écrire les trois équations du modèle en Laplace : rotor+poulie motrice (théorème du moment dynamique, avec $X_c = R_P\Theta$), ressort équivalent, ensemble E (théorème de la résultante dynamique).

> [!INDICATION]
> Éliminer $T_c$ et $X_c$ ; factoriser par $p$ au dénominateur pour obtenir la forme $R_PK_{eq}/(a_0+a_1p+a_2p^2+a_3p^3)$.

#### Solution
Équations (Laplace, CI nulles) :

$$(J_R p^2 + f_1 p)\,\Theta = C_m - R_P\,T_c' \qquad (X_c = R_P\Theta)$$

$$T_c' = T_c = K_{eq}(X_c - X)$$

$$(M_t p^2 + f_2 p)\,X = T_c$$

En éliminant $T_c$ et $X_c$, avec $V_x = pX$ :

$$\boxed{H(p) = \frac{V_x(p)}{C_m(p)} = \frac{R_P\,K_{eq}}{a_0 + a_1 p + a_2 p^2 + a_3 p^3}}$$

avec :

$$\boxed{a_0 = K_{eq}(f_1 + R_P^2 f_2)}$$

$$\boxed{a_1 = K_{eq}(J_R + R_P^2 M_t) + f_1 f_2}$$

$$\boxed{a_2 = J_R f_2 + f_1 M_t}$$

$$\boxed{a_3 = J_R M_t}$$

> [!PIEGE]
> Ne pas oublier de ramener la masse $M_t$ à l'axe moteur (facteur $R_P^2$) ni le frottement $f_2$ (facteur $R_P^2$), et de factoriser le $p$ commun (la FT cherchée va de $C_m$ à $V_x$, pas à $X$).

### Q11
> [!INDICATION]
> Sur le lieu des pôles, repérer le pôle le plus proche de l'axe imaginaire (pôle dominant) et la position des deux autres.

#### Solution
Un pôle réel est très proche de l'axe imaginaire (**pôle dominant**) ; les deux autres, complexes conjugués, ont une partie réelle très négative (dynamiques rapides et amorties, négligeables). On approche donc :

$$H(p) \approx H_a(p) = \frac{K_a}{1+\tau_a p}$$

(Lecture qualitative de la figure 12, image non OCRisée.)

> [!METHODE]
> Approximation par pôle dominant : négliger les pôles de partie réelle très grande devant celle du pôle le plus lent ; la FT résultante garde le gain statique.

### Q12
> [!INDICATION]
> Diviser numérateur et dénominateur de H(p) par $K_{eq}$ ; que deviennent $a_i/K_{eq}$ quand $K_{eq} \to \infty$ ?

#### Solution
Quand $K_{eq} \to \infty$ : $a_0/K_{eq} \to f_1 + R_P^2f_2$, $a_1/K_{eq} \to J_R + R_P^2M_t$, $a_2/K_{eq} \to 0$, $a_3/K_{eq} \to 0$, d'où :

$$\boxed{H_a(p) = \frac{K_a}{1+\tau_a p}}$$

$$\boxed{K_a = \frac{R_P}{f_1+R_P^2 f_2}}$$

$$\boxed{\tau_a = \frac{J_R+R_P^2 M_t}{f_1+R_P^2 f_2}}$$

$K_a$ et $\tau_a$ sont **indépendants de $K_{eq}$** : courroie très raide = inertie ramenée à l'axe moteur $J_R + M_tR_P^2$ et frottement ramené $f_1 + f_2R_P^2$, système du premier ordre.

### Q13
> [!INDICATION]
> Combien de points le codeur délivre-t-il par tour (2 voies × 500 fentes, fronts montants et descendants des deux voies) ? En déduire les points par radian.

> [!INDICATION]
> $K_a$ doit rendre la consigne $X$ (en m) comparable à la mesure $K_{pos}\theta$ (en points) : utiliser $x = R_P\theta$.

#### Solution
Décodage en quadrature : 4 points par période de fente, soit $4 \times 500 = 2000$ points par tour :

$$\boxed{K_{pos} = \frac{2000}{2\pi} \approx 318\ \text{pt}\cdot\text{rad}^{-1}}$$

L'adaptateur amène la consigne en m dans l'unité de la mesure (points) : $\text{points} = K_{pos}\theta = \frac{K_{pos}}{R_P}x$, donc :

$$\boxed{K_a = \frac{K_{pos}}{R_P} = \frac{2000}{2\pi R_P} \approx 6{,}37\times10^4\ \text{pt}\cdot\text{m}^{-1}}$$

($R_P = 5$ mm ; équivalent à $1/R_P = 200$ rad/m si la comparaison se fait en radians.)

> [!PIEGE]
> 2000 points par **tour**, pas par radian : diviser par $2\pi$. Et $K_a$ dépend de $R_P$ (conversion m → rad), pas seulement du codeur.

### Q14
> [!INDICATION]
> Un pas vaut $2\pi/N_{pas}$ rad ; le déplacement de la traverse par pas vaut $R_P$ fois cet angle. Comparer au critère 0,05 mm.

#### Solution
$$\Delta x = R_P\,\frac{2\pi}{N_{pas}} = 0{,}005 \times \frac{2\pi}{2000}\ \text{m}$$

$$\boxed{\Delta x \approx 1{,}57\times10^{-5}\ \text{m} \approx 0{,}016\ \text{mm}}$$

Erreur de quantification maximale $\pm\Delta x/2 \approx \pm 0{,}008$ mm. Dans les deux cas $0{,}016\ \text{mm} < 0{,}05\ \text{mm}$ : **exigence Id 1.1.1 respectée** par la seule résolution de la commande.

### Q15
> [!INDICATION]
> Écrire la FTBO de la boucle tachymétrique avec $C_\Omega = 1$ (figure 16) ; appliquer la formule de l'erreur statique pour un échelon unitaire.

#### Solution
$$H_{bo}(p) = \frac{K_b K_m}{1+\tau_m p}$$

$$\boxed{\varepsilon_\Omega = \frac{1}{1+H_{bo}(0)} = \frac{1}{1+K_b K_m} \neq 0}$$

**Conclusion** : erreur statique de vitesse non nulle → l'exigence du tableau 5 (nulle) **n'est pas respectée** avec un simple gain.

### Q16
> [!INDICATION]
> Quel terme du correcteur PI ajoute un pôle en $p=0$ à la FTBO (classe 1) ? Que devient alors l'erreur statique pour un échelon ?

#### Solution
Le terme $\frac{1}{T_i p}$ rend la FTBO de **classe 1** (présence d'un intégrateur) :

$$C_\Omega(p) = K_{cor}\left(1+\frac{1}{T_i p}\right) = K_{cor}\frac{1+T_i p}{T_i p}$$

$$\varepsilon_\Omega = \lim_{p\to 0}\frac{1}{1+C_\Omega(p)\frac{K_bK_m}{1+\tau_m p}} = 0$$

L'action intégrale accumule l'erreur jusqu'à l'annuler : c'est ce qu'exige le cahier des charges (erreur statique de vitesse nulle).

### Q17
> [!INDICATION]
> Sur les réponses à un échelon de 20 rad/s (figure R3) : quelle valeur finale atteignent toutes les courbes avec le PI ? Où se lit le $t_{5\%}$ (bande à ±5 %) ?

> [!INDICATION]
> Parmi les $K_{cor}$ proposés, lesquels donnent $t_{5\%} \leq 30$ ms sans oscillation excessive ?

#### Solution
Avec le PI, **toutes** les courbes atteignent 20 rad/s en régime permanent (erreur statique nulle, quel que soit $K_{cor}$). Le CdC ajoute $t_{5\%} \leq 30$ ms : retenir les valeurs de $K_{cor}$ proposées sur R3 dont la réponse entre dans la bande 19–21 rad/s en moins de 30 ms, sans dépassement excessif ($K_{cor}$ trop grand → oscillations ; trop petit → trop lent).

*Limite* : figure R3 image non OCRisée ; les valeurs numériques des $K_{cor}$ ne sont pas dans le texte — méthode et critère donnés.

### Q18
> [!INDICATION]
> Quelles pentes doit avoir le gain sur R4 (un intégrateur $1/p$ dans la chaîne, puis un premier ordre) ? Où se lit le gain $K_{bo}$ ?

> [!INDICATION]
> La boucle tachymétrique étant fermée et bien réglée (gain statique 1), la FTBO de position s'écrit $K_{bo}/[p(1+\tau p)]$. Utiliser les log approchés de l'énoncé pour tracer.

#### Solution
$$\boxed{H_{bo_\theta}(p) = \frac{K_{bo}}{p(1+\tau p)}}$$

Diagramme asymptotique sur R4 : pente **−20 dB/déc** à basse fréquence (intégrateur), cassure à $\omega = 1/\tau$ puis **−40 dB/déc** ; $K_{bo}$ lu sur l'asymptote basse fréquence ($G_{dB} = 20\log_{10}K_{bo} - 20\log_{10}\omega$), avec $\log_{10}2 \approx 0{,}3$, $\log_{10}3 \approx 0{,}5$, $\log_{10}5 \approx 0{,}7$.

*Limite* : $K_{bo}$ et $\tau$ numériques à lire sur la figure R4 (image) ; la structure est déduite du schéma-blocs (figure 14).

### Q19
> [!INDICATION]
> FTBF = FTBO/(1+FTBO) ; mettre le dénominateur sous la forme $\tau p^2 + p + K_{bo}$ et identifier la forme canonique du 2nd ordre (gain, $\omega_0$, $z$).

#### Solution
$$\boxed{H_{bf_\theta}(p) = \frac{K_{bo}}{\tau p^2 + p + K_{bo}}}$$

Gain statique 1 ; forme canonique :

$$\omega_0 = \sqrt{\frac{K_{bo}}{\tau}}$$

$$z = \frac{1}{2\sqrt{K_{bo}\tau}}$$

### Q20
> [!INDICATION]
> Avec $C_\theta = K_{cor}$, reprendre Q19 avec $K_{bo} \to K_{cor}K_{bo}$ ; exprimer $z_{cor}$ en fonction de $K_{cor}$.

> [!INDICATION]
> Le dépassement est nul si et seulement si $z \geq 1$ : en déduire l'inégalité sur $K_{cor}$.

#### Solution
$$\boxed{H_{bf\_cor}(p) = \frac{K_{cor}K_{bo}}{\tau p^2 + p + K_{cor}K_{bo}}}$$

$$z_{cor} = \frac{1}{2\sqrt{K_{cor}K_{bo}\tau}} \geq 1 \iff K_{cor} \leq \frac{1}{4K_{bo}\tau}$$

$$\boxed{K_{cor,\,max} = \frac{1}{4K_{bo}\tau}}$$

### Q21
> [!INDICATION]
> Multiplier la FTBO par $K_{cor}$ : que devient le diagramme de Bode (gain et phase) ?

#### Solution
$H_{bo\_cor}(p) = K_{cor}H_{bo_\theta}(p)$ : sur R4, superposer le diagramme **translaté verticalement de $20\log_{10}K_{cor}$ dB** sur la courbe de gain ; la phase est inchangée. Allure : mêmes pentes (−20 puis −40 dB/déc), mêmes cassures ; seule la pulsation de coupure à 0 dB est déplacée.

### Q22
> [!INDICATION]
> Stabilité : appliquer le critère de Nyquist à $H_{bo\_cor}(j\omega) = K_{cor}K_{bo}/[j\omega(1+j\tau\omega)]$ (ou Routh sur la FTBF). Quelles sont les définitions de $M_G$ et $M_\varphi$ ? Les lire sur R4.

#### Solution
La phase de $H_{bo\_cor}(j\omega)$ varie de −90° à −180° sans atteindre −180° → **stable en BF pour tout $K_{cor} > 0$** (Nyquist ; ou Routh : $\tau p^2 + p + K_{cor}K_{bo}$, coefficients > 0).

Marges sur R4 : à la pulsation de coupure à 0 dB $\omega_c$,

$$\boxed{M_\varphi = 180° + \arg H_{bo\_cor}(j\omega_c) = 90° - \arctan(\omega_c\tau)}$$

et $M_G = -G_{dB}(\omega_\pi)$ à la pulsation où la phase vaut −180° (infinie ici, la phase n'atteignant −180° qu'asymptotiquement). CdC : $M_G \geq 10$ dB (satisfaite dans ce modèle) et $M_\varphi \geq 40°$ (équivaut à $\omega_c\tau \leq \tan 50° \approx 1{,}19$), à vérifier sur R4 pour le $K_{cor}$ retenu.

### Q23
> [!INDICATION]
> Récapituler les trois exigences de position du tableau 5 (erreur statique, dépassement, marges) et dire lesquelles sont assurées par la structure, lesquelles par le choix de $K_{cor}$.

#### Solution
- Erreur statique de position : **nulle** (intégrateur $1/p$ dans la chaîne ; résolution du moteur suffisante, Q14) → exigence < 0,05 mm satisfaite.
- Dépassement nul : assuré si $K_{cor} \leq K_{cor,\,max} = 1/(4K_{bo}\tau)$.
- Stabilité et marges : stabilité pour tout $K_{cor} > 0$ ; $M_G \geq 10$ dB et $M_\varphi \geq 40°$ à vérifier sur R4.

**Conclusion** : la commande avec un correcteur proportionnel est **validée vis-à-vis du cahier des charges** pour les $K_{cor}$ entre la contrainte de marges et $K_{cor,\,max}$ (plage lue sur R4).

## Partie IV — Compatibilité de l'axe Z embarqué avec le manipulateur

Cette partie est un exercice de **mécanique du solide** : matrice d'inertie (Q24), moment dynamique (Q25), théorème du moment dynamique sur l'ensemble embarqué (Q26), lecture de la surface des résultats (Q27) et critère de dimensionnement des guidages, le **facteur de charge** $f_v$ (Q28). **Rappel de cours** : solide de révolution d'axe $(G,\vec z)$ → matrice d'inertie diagonale $(A, A, C)$ ; moment dynamique $\vec\delta(O,S/0) = \frac{d\vec\sigma(O,S/0)}{dt}\big|_0$ avec $\vec\sigma(O,S/0) = I(G,S)\cdot\vec\omega(S/0) + m\,\overrightarrow{OG}\wedge\vec V(G/0)$ ; théorème du moment dynamique en O projeté sur un axe ; torseur d'action mécanique réduit en un point ; facteur de charge $f_v = \sum \frac{|\text{composante}|}{\text{composante max admissible}} < 1$.

### Q24
> [!INDICATION]
> Quelles propriétés d'un solide de révolution d'axe $(G_5,\vec z)$ pour la matrice d'inertie (produits d'inertie, égalité de deux moments) ?

#### Solution
Produits d'inertie nuls, moments selon $\vec x_5$ et $\vec y_5$ égaux ($A_5$), moment selon $\vec z$ noté $C_5$ :

$$I(G_5,5) = \begin{pmatrix} A_5 & 0 & 0 \\ 0 & A_5 & 0 \\ 0 & 0 & C_5 \end{pmatrix}_{B_5}$$

### Q25
> [!INDICATION]
> $\vec\omega(5/0) = \Omega\vec z$ constante : que vaut $\frac{d}{dt}(I(G_5,5)\cdot\vec\omega(5/0))$ ? Quelle formule reste-t-il pour $\vec\delta(O_2,5/0)$ ?

> [!INDICATION]
> Quelle est l'accélération de $G_5$ dans 0 (compositions des mouvements : 1/0 selon x, 4/3 selon z) ? Projeter $\overrightarrow{O_2G_5}\wedge\vec a(G_5/0)$ sur $\vec y$.

#### Solution
$\vec\omega(5/0) = \Omega\vec z$ constante → $\frac{d}{dt}(C_5\Omega\vec z) = \vec 0$. Il reste :

$$\vec\delta(O_2,5/0) = m_5\,\overrightarrow{O_2G_5}\wedge\vec a(G_5/0)$$

avec $\overrightarrow{O_2G_5} = x_5\vec x + z_5\vec z$ et $\vec a(G_5/0) = \frac{dv_x}{dt}\vec x + \frac{dv_z}{dt}\vec z$ :

$$\boxed{\delta(O_2,5/0)\cdot\vec y = m_5\left(z_5\frac{dv_x}{dt} - x_5\frac{dv_z}{dt}\right)}$$

### Q26
> [!INDICATION]
> Quel système isoler pour faire apparaître directement l'action de l'encastrement 2→3 (et faire disparaître les actions internes 4→3, 5→4) ?

> [!INDICATION]
> TMD en $O_2$ projeté sur $\vec y$ : quelles actions extérieures (poids, encastrement) ? Exprimer $M_{32} = -\mathcal{M}_y(\{2\to3\})$.

#### Solution
On isole $S = \{3,4,5\}$. TMD en $O_2$ selon $\vec y$ :

$$\vec\delta(O_2,S/0)\cdot\vec y = \mathcal{M}_y(\{2\to3\}_{O_2}) + \mathcal{M}_y(\text{pesanteur})$$

Actions : poids de 3, 4, 5 ($-m_ig\vec z$ en $G_i$) ; encastrement 2→3 en $O_2$ (L32 = N32 = 0 ici). Hypothèses : liaisons parfaites, broche à vitesse constante. Avec $\mathcal{M}_y(\text{pesanteur}) = g\sum m_i x_i$ et $\delta_y = (\sum m_i z_i)\frac{dv_x}{dt} - (m_4x_4+m_5x_5)\frac{dv_z}{dt}$ :

$$\boxed{M_{32} = g\sum_{i=3}^{5}m_i x_i - \left(\sum_{i=3}^{5}m_i z_i\right)\frac{dv_x}{dt} + (m_4x_4+m_5x_5)\frac{dv_z}{dt}}$$

> [!METHODE]
> Pour un torseur d'encastrement : isoler tout ce qui est embarqué au-dessus de l'encastrement, écrire le TMD scalaire sur l'axe utile, et lire la composante cherchée par changement de signe (action réciproque).

### Q27
> [!INDICATION]
> Sur la figure 19, où $|M_{32}|$ est-elle maximale : bords du domaine des accélérations, coins ? Quelles valeurs extrêmes lisibles sur les axes et les graduations ?

#### Solution
$M_{32}$ est la plus contraignante aux **coins du domaine**, pour

$$\left|\frac{dv_x}{dt}\right| = \left|\frac{dv_z}{dt}\right| = 10\ \text{m·s}^{-2}$$

(les signes tels que les termes inertiels s'ajoutent au terme statique). Valeur lue sur les graduations :

$$\boxed{|M_{32}|_{max} = 1{,}5\ \text{N·m}}$$

(le coin exact se lit sur la figure 19, image non OCRisée.)

### Q28
> [!INDICATION]
> Formule du facteur de charge $f_v$ ; dans cette configuration, quelles composantes sont nulles (L32, N32) ?

> [!INDICATION]
> $Z_{32}$ vaut le poids de l'ensemble embarqué (masse totale 1 kg, $g = 10$) ; conclure avec $f_v < 1$.

#### Solution
$$f_v = \frac{Z_{32}}{Z_{32}^{max}} + \frac{L_{32}}{L_{32}^{max}} + \frac{M_{32}}{M_{32}^{max}} + \frac{N_{32}}{N_{32}^{max}} = \frac{Z_{32}}{100} + 0 + \frac{1{,}5}{67} + 0$$

avec $Z_{32} = mg = 1\times10 = 10$ N (majoré à 20 N avec la composante dynamique verticale) :

$$f_v = \frac{10}{100} + \frac{1{,}5}{67} \approx 0{,}100 + 0{,}022$$

$$\boxed{f_v \approx 0{,}12 < 1}$$

(majoré : $\leq 0{,}22 < 1$). **Conclusion** : $f_v < 1$ en toutes circonstances → les guidages supportent les actions → **l'utilisation de l'EXCM-30 sur le poste de vissage est possible** du point de vue des efforts de liaison.

> [!PIEGE]
> Ne pas oublier les composantes nulles (L32 = N32 = 0) mais ne pas oublier non plus la résultante verticale $Z_{32}$ (le poids de 1 kg = 10 N pèse dans le facteur de charge).

## Bilan

**Méthodes à retenir** :

- **Modèles géométriques de transmission à courroie (Q2–Q5)** : écrire la conservation de la longueur des brins (contraintes), et la longueur enroulée $R_P\theta$ par poulie motrice ; combiner → $\delta x_2 = \frac{R_P}{2}(\theta_1+\theta_2)$, $\delta y_2 = \frac{R_P}{2}(\theta_2-\theta_1)$ ; mêmes sens des moteurs = déplacement longitudinal, sens opposés = transversal.
- **Logique de commande (Q1, Q6–Q7)** : diagramme d'états (transitions gardées) ; trajectoires de retour limitées aux axes et diagonales à 45° quand les moteurs sont bloqués ou à ±v identiques.
- **Ressorts et modélisation mécanique (Q8–Q12)** : série ($1/k = \sum 1/k_i$), parallèle ($k = \sum k_i$) ; isoler le solide sans masse pour justifier la série ; FT du 3e ordre, pôle dominant → 1er ordre ; $K_{eq} \to \infty$ → $K_a = R_P/(f_1+R_P^2f_2)$, $\tau_a = (J_R+R_P^2M_t)/(f_1+R_P^2f_2)$ (masse et frottement ramenés à l'axe moteur).
- **Asservissement (Q13–Q23)** : codeur en quadrature (4 fronts/période) → $K_{pos} = 2000/2\pi$ pt/rad, $K_a = K_{pos}/R_P$ ; un pas = 0,016 mm ; erreur statique d'un classe 0 → PI pour l'annuler (classe 1) ; boucle de position $H_{bo} = K_{bo}/[p(1+\tau p)]$, FTBF 2nd ordre, dépassement nul si $K_{cor} \leq 1/(4K_{bo}\tau)$, stabilité pour tout $K_{cor}>0$, marges lues sur le Bode.
- **Mécanique du solide (Q24–Q28)** : matrice d'inertie d'un solide de révolution ; $\vec\delta = m\overrightarrow{OG}\wedge\vec a(G/0)$ quand $\vec\omega$ est constante ; TMD sur l'ensemble embarqué pour le torseur d'encastrement ; facteur de charge $f_v < 1$.

**Pré-requis à revoir** : cinématique des transmissions à courroie, diagrammes d'états et algorigrammes, associations de ressorts, transformée de Laplace et fonctions de transfert (pôles dominants, formes canoniques), asservissements (FTBO/FTBF, Bode, marges, correcteurs P et PI, codeurs), théorèmes de la mécanique du solide (moment dynamique, torseurs d'encastrement).

**Questions classiques transposables** : Q2–Q5 (modèle géométrique courroie), Q8–Q9 (ressorts), Q10–Q12 (FT mécanique et pôle dominant), Q13–Q14 (codeur et résolution), Q15–Q17 (erreur statique et PI), Q18–Q23 (boucle de position, correcteur P, marges), Q24–Q28 (TMD et facteur de charge).

**Limites** : les questions appuyées sur des images non OCRisées (annexe 1, figures 5, 6, 12, 19, document-réponses R1–R4) ont été traitées par la méthode et les réponses déduites du texte ; les lectures graphiques (Kcor sur R3, $K_{bo}$/τ/marges sur R4, coin de la figure 19) sont signalées comme telles — voir la revue.
