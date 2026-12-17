# Mines-Ponts MP — Sciences industrielles 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Sciences industrielles du concours Mines-Ponts, filière MP, session 2016 (durée 3 h, **calculatrice autorisée**). Le sujet (9 pages + 5 pages d annexes + document réponse de 9 pages) porte sur le **micromanipulateur compact pour la chirurgie endoscopique MC²E** (laboratoire de robotique de l'université Paris Diderot), robot « troisième main » utilisé en cholécystectomie (ablation de la vésicule biliaire) : quatre degrés de liberté — trois rotations dont les axes concourent au point d'incision O0 (trocart), et une translation de la pince (4) le long de l'instrument.

**Découpage et notions mobilisées** — cinq parties, **22 questions** :

- **Partie 1 (Q1)** : architecture mécanique, point de concours fixe (*remote center*) ;
- **Partie 2 (Q2–Q4)** : statique du solide et des ensembles de solides — torseurs d'action mécanique, théorème du moment statique (TMS), équilibre d'un système articule, couple de maintien d'un moteur ;
- **Partie 3 (Q5–Q7)** : asservissement en position — schéma-blocs, chaîne directe et retour, gain d'adaptateur, perturbations, capteur (codeur incrémental) et résolution de mesure ;
- **Partie 4 (Q8–Q20)** : asservissement en effort de l'axe de translation — cinématique d'une transmission (réducteur, courroie, pignons, galets), énergie cinétique et inertie équivalente, théorème de l'énergie cinétique (TEC), fonctions de transfert, boucle fermée, amortissement par retour tachymétrique, correcteur PI, erreur statique, marges de stabilité, réglage de gain ;
- **Partie 5 (Q21–Q22)** : essai expérimental sur mannequin avec respirateur (0,25 Hz) — lecture de courbes, discussion d'hypothèse de modélisation.

**Difficulté et gestion du temps** : 3 h pour 22 questions, soit environ 8 minutes par question — les questions courtes (Q1, Q6, Q8, Q13–Q18) doivent être enchaînées rapidement ; les questions de calcul (Q3, Q9, Q11, Q15, Q16) demandent du soin. **Questions abordables à ne pas manquer** : Q1 (justification d'architecture), Q2 (démarche d'isolement), Q5 ($K_a$), Q6, Q7 (résolution du codeur), Q8 (chaînage cinématique), Q14 (comportement non amorti), Q16 ($B$ et $\tau$), Q17 (erreur statique nulle).

**Limite de la source** : extraction texte sans OCR ; schémas cinématiques, diagrammes SysML (exigences, définition de blocs), schémas-blocs du document réponse, abaques et courbes expérimentales en images. Pour ces questions, la méthode est donnée et la réponse déductible du texte, avec la limite signalée.

## Partie 1 — Présentation générale du système MC²E

Cette partie (une seule question) fait justifier le choix d'architecture : trois axes de rotation concourants et une translation. **Rappel de cours** : un point de concours fixe des axes de rotation est un *remote center* ; s'il est placé au point d'entrée de l'instrument dans le patient, toute rotation de ces axes réoriente l'instrument sans déplacer le point d'entrée.

### Q1
> [!INDICATION]
> Interpréter « point de concours des axes de rotation » : où se situe $O_0$ par rapport au patient, et quel élément du montage y est placé ?

> [!INDICATION]
> Si les trois axes concourent en un point fixe placé au point d'incision, que font les trois rotations sur la position de ce point ? Penser au rôle du trocart et à la paroi abdominale.

#### Solution
Les trois axes de rotation concourent en $O_0$, confondu avec le **point d'incision** où se trouve le **trocart** (interface entre l'abdomen du patient et l'instrument). Les rotations ne font alors que **réorienter l'instrument autour du point d'entrée**, sans déplacer ce point :

- pas d'agrandissement de la plaie, pas d'effort de levier sur la paroi abdominale (le trocart travaille en pivot) ;
- les grands mouvements de l'extrémité de la pince sont obtenus par de petits débattements angulaires autour de $O_0$ ;
- la liaison glissière restante, d'axe $\vec{z_3}$, règle la **profondeur d'insertion** de la pince.

C'est le principe du **centre de rotation déporté** (*remote center of motion*).

> [!METHODE]
> Pour justifier une architecture de robot chirurgical : raisonner en termes de point fixe de l'espace et de déplacement du point d'entrée dans le patient — la sécurité du patient prime.

## Partie 2 — Validation des performances statiques des motorisations

Cette partie modélise la **phase de maintien statique** : les trois axes de rotation sont asservis en position, l'axe de translation en effort. **Rappels de cours** : torseur d'action mécanique $\{\mathcal{T}\}_{O} = \begin{pmatrix} \vec{R} \\ \vec{M}(O) \end{pmatrix}$ ; théorème de la résultante statique (TRS) $\sum \vec{F}_{ext} = \vec{0}$ ; théorème du moment statique (TMS) en un point $A$ projeté sur un axe $\vec{u}$ : $\sum \vec{M}(A)\cdot\vec{u} = 0$ ; une liaison pivot parfaite d'axe $(O,\vec{u})$ transmet une résultante quelconque mais **aucun moment suivant $\vec{u}$** — c'est cette propriété qui fait éliminer la liaison amont quand on projette le TMS sur l'axe du moteur.

### Q2
> [!INDICATION]
> Pour la résultante $F_{m34}$ : isoler la pince (4) seule et appliquer le TRS. Quelles sont les deux actions sur (4), et suivant quelle direction ?

> [!INDICATION]
> Pour chaque couple moteur $C_{m23}$, $C_{m12}$, $C_{m01}$ : isoler le sous-ensemble « en aval » de ce moteur ({3+4}, {2+3+4}, {1+2+3+4}) et appliquer le TMS en $O_0$ projeté sur l'axe du moteur. Pourquoi la liaison pivot amont disparaît-elle ?

#### Solution
- Isoler **{4}** (TRS) : les actions sont le glisseur moteur $\vec{F}_{m34} = F_{m34}\vec{z_3}$ en $O_4$ et l'action extérieure $\vec{R}_{ext\to4} = R_{ext}\vec{z_4}$ avec $\vec{z_4} = \vec{z_3}$, toutes deux de moment nul en $O_4$ :

$$\boxed{F_{m34} = -R_{ext}}$$

- Isoler **{3+4}**, TMS en $O_0$ suivant $\vec{z_3}$ → $C_{m23}$ (la liaison (2)/(3), pivot parfait d'axe $\vec{z_3}$, a un moment nul suivant $\vec{z_3}$).
- Isoler **{2+3+4}**, TMS en $O_0$ suivant $\vec{z_2}$ → $C_{m12}$.
- Isoler **{1+2+3+4}**, TMS en $O_0$ suivant $\vec{z_1}$ → $C_{m01}$.

> [!METHODE]
> En statique d'un système articulé, isoler du « bout » vers l'amont et projeter le TMS sur l'axe de chaque liaison motrice : chaque projection élimine la liaison amont et isole un couple moteur.

### Q3
> [!INDICATION]
> Modèle simplifié : tout le poids $Mg$ est concentré en $G$ avec $\overrightarrow{O_0G} = l\vec{z_2}$. Isoler {1+2+3+4} et écrire le TMS en $O_0$ projeté sur $\vec{z_1}$.

> [!INDICATION]
> Il faut exprimer $\vec{z_2}$ dans la base $R_0$ : enchaîner la rotation $\alpha_1$ (autour de $\vec{x_0}$), la rotation $\theta_1$, puis la rotation $\alpha_2$ (autour de $\vec{x_1}$). Utiliser le produit mixte $(\vec{z_2}\wedge\vec{z_0})\cdot\vec{z_1} = \vec{z_2}\cdot(\vec{z_0}\wedge\vec{z_1})$ et $\vec{z_0}\wedge\vec{z_1} = \sin\alpha_1\,\vec{x_0}$.

> [!INDICATION]
> Attention aux signes : $\alpha_2 = -70^\circ$ est négatif, et $\vec{y_1}\cdot\vec{x_0} = -\sin\theta_1$. Vérifier le signe final du couple.

#### Solution
TMS en $O_0$ sur $\vec{z_1}$ pour {1+2+3+4} (action de l'organe négligée, moment de la liaison pivot nul suivant $\vec{z_1}$) :

$$C_{m01} + \vec{z_1}\cdot\left(\overrightarrow{O_0G}\wedge(-Mg\,\vec{z_0})\right) = 0$$

Changements de base :

$$\vec{z_1} = -\sin\alpha_1\,\vec{y_0} + \cos\alpha_1\,\vec{z_0}$$

$$\vec{z_2} = -\sin\alpha_2\,\vec{y_1} + \cos\alpha_2\,\vec{z_1}$$

$$\vec{y_1}\cdot\vec{x_0} = -\sin\theta_1$$

$$\vec{z_2}\cdot\vec{x_0} = \sin\alpha_2\sin\theta_1$$

$$(\vec{z_2}\wedge\vec{z_0})\cdot\vec{z_1} = \sin\alpha_1\sin\alpha_2\sin\theta_1$$

D'où :

$$\boxed{C_{m01} = M\,g\,l\,\sin\alpha_1\,\sin\alpha_2\,\sin\theta_1}$$

Application numérique ($l = 0{,}05$ m, $g = 9{,}81\ \mathrm{m\cdot s^{-2}}$, $\alpha_1 = 70^\circ$, $\alpha_2 = -70^\circ$, $\theta_1 = 45^\circ$) :

$$\sin 70^\circ \times (-\sin 70^\circ) \times \sin 45^\circ \approx -0{,}6245$$

$$\boxed{C_{m01} \approx -0{,}306\,M\ \mathrm{N\cdot m}\quad (M\ \text{en kg})}$$

Le signe négatif signifie que le moteur doit s'opposer au moment de la pesanteur. La masse $M$ n'est pas chiffrée dans le texte extrait (diagramme de définition de blocs, image) : l'application numérique reste en fonction de $M$.

> [!PIEGE]
> Ne pas oublier $\alpha_2$ dans la formule : la position de $G$ est suivant $\vec{z_2}$, dont l'inclinaison dépend de $\alpha_1$, $\theta_1$ **et** $\alpha_2$. Oublier le signe de $\alpha_2 = -70^\circ$ inverse le signe du résultat.

### Q4
> [!INDICATION]
> « Bonne tenue du moteur en couple statique » : comparer le couple de maintien calculé au couple maximal admissible du moteur (donnée constructeur du diagramme de définition de blocs) et au couple minimal exigé (exigence 1.1.1 du diagramme d'exigences).

#### Solution
Le critère de validation est :

$$C_{\text{exigence 1.1.1}} \le |C_{m01}|$$

$$|C_{m01}| \le C_{\max,M1}$$

avec $|C_{m01}| \approx 0{,}31\,M$ N·m (M en kg). Les valeurs de $C_{\max,M1}$ et de l'exigence 1.1.1 figurent sur des documents images non OCRisés (annexe 1 figure 2 et annexe 2 figure 2) : le raisonnement est posé, la comparaison chiffrée n'est pas restituable (voir revue).

> [!METHODE]
> Valider un moteur en statique : couple nécessaire (calcul) ≤ couple disponible (constructeur), avec marge ; et couvrir l'exigence du cahier des charges.

## Partie 3 — Analyse partielle de la structure de régulation en position des axes en rotation

Cette partie construit la boucle d'asservissement en position d'un axe. **Rappels de cours** : schéma-blocs d'une chaîne asservie (consigne → adaptateur → comparateur → correcteur → actionneur → système → capteur → retour) ; pour une boucle « correctement définie » (unitaire en régime nominal), le gain de l'adaptateur de consigne vaut $K_a = K_{capteur}/K_{transmission aval}$ ; un codeur incrémental à deux voies avec comptage des fronts montants et descendants multiplie par 4 la résolution de base.

### Q5
> [!INDICATION]
> Suivre le signal sur le schéma : consigne $\theta_{1c}$ → adaptateur $K_a$ → tension $U_{1c}$ ; mesure : $\theta_m$ → codeur $K_c$ → $U_m$ ; écart $\varepsilon = U_{1c} - U_m$ → correcteur $C(p)$ → $I_m$ → $K_T$ → $C_m$ → moteur $M(p) = 1/(J_t p)$ → $\Omega_m$ → $1/p$ → $\theta_m$ → réducteur $K_r$ → $\theta_1$. Où se reboucle la mesure ? Où intervient la perturbation $C_r$ ?

> [!INDICATION]
> Pour que la boucle soit unitaire en position : en régime permanent $\theta_1 = \theta_{1c}$, donc $U_m = K_c\theta_m = (K_c/K_r)\theta_1$. En déduire $K_a$.

#### Solution
Schéma-blocs :

```text
theta_1c --Ka--> U_1c --( - )--> eps --C(p)--> I_m --KT--> C_m --( - Cr )--> 1/(J_t p) --> omega_m --1/p--> theta_m --Kr--> theta_1
                          ^                                                                                          |
                          +----------------------------- U_m = Kc * theta_m <-------------------------------------+
```

En régime permanent, $\theta_1 = \theta_{1c}$ et $U_m = K_c\theta_m = (K_c/K_r)\,\theta_1$ ; l'égalité $K_a\theta_{1c} = U_m$ pour $\theta_1 = \theta_{1c}$ donne :

$$\boxed{K_a = \frac{K_c}{K_r}}$$

> [!METHODE]
> Gain d'adaptateur d'une boucle : égaliser les gains de la chaîne de consigne et de la chaîne de retour ramenés à la grandeur asservie.

### Q6
> [!INDICATION]
> Quelles actions extérieures créent un couple $C_r$ sur l'arbre moteur ? Penser à la pesanteur et à l'action de l'organe du patient sur la pince.

> [!INDICATION]
> En phase de maintien (position fixe), le couple de pesanteur est-il constant ? Pendant la dissection, l'action de l'organe varie-t-elle ?

#### Solution
Deux sources de perturbation :

- le **couple de pesanteur** (actions de la pesanteur sur les solides mobiles, ramené sur l'arbre moteur) : **constant au cours du temps** en phase de maintien ;
- le **couple résultant de l'action de l'organe du patient sur la pince** ($\mathcal{T}_{ext\to4}$) transmis par la structure : **variable au cours du temps**.

### Q7
> [!INDICATION]
> Le traitement sur deux voies avec comptage des fronts montants et descendants ramène à 2048 impulsions par tour. La précision angulaire est $2\pi/2048$.

> [!INDICATION]
> Pour conclure sur le choix du codeur : passer à la position de sortie $\theta_1$ par le rapport de réduction $K_r$, et comparer à l'exigence 1.1.2 (précision de positionnement exigée).

#### Solution
$$\Delta\theta_m = \frac{2\pi}{2048}\ \mathrm{rad}$$

$$\Delta\theta_m \approx 3{,}07\times10^{-3}\ \mathrm{rad}$$

$$\Delta\theta_m \approx 0{,}176^\circ$$

$$\Delta\theta_1 = K_r\,\Delta\theta_m$$

$$\Delta\theta_1 \approx 0{,}176^\circ \times K_r$$

Le critère de validation est $\Delta\theta_1 \le$ exigence 1.1.2. Le rapport $K_r$ et l'exigence figurent sur des documents images non OCRisés (annexe 2 figure 2, annexe 1 figure 2) : la comparaison chiffrée n'est pas restituable (voir revue). La résolution de $0{,}176^\circ$ sur l'arbre moteur est très fine, et la réduction améliore encore la précision en sortie.

> [!PIEGE]
> Ne pas confondre résolution du codeur (impulsions/tour) et précision sur la grandeur asservie : il faut toujours ramener par le rapport de réduction.

## Partie 4 — Validation des performances de l'asservissement d'effort

C'est la partie la plus longue (Q8–Q20) : elle modélise la transmission d'effort jusqu'à la pince, applique le TEC, puis construit et règle la boucle d'asservissement en effort. **Rappels de cours** : roulement sans glissement en un point de contact (égalité des vitesses), rapport d'un réducteur $r = \omega_i/\omega_m$, courroie sans glissement $R_i\omega_i = R_e\omega_e$, roues dentées sans glissement (égalité des vitesses périphériques) ; énergie cinétique d'un solide en rotation $\frac{1}{2}I\omega^2$ et en translation $\frac{1}{2}mv^2$ ; inertie équivalente $J$ définie par $E_c = \frac{1}{2}J\omega_m^2$ ; TEC : $\frac{dE_c}{dt} = P_{ext} + P_{int}$ ; FTBO/FTBF $H_{BF} = \frac{H_{BO}}{1+H_{BO}}$ ; forme canonique du 2nd ordre $H(p) = \frac{K}{1+\frac{2\xi}{\omega_0}p+\frac{p^2}{\omega_0^2}}$ ; erreur statique $\varepsilon_\infty = \lim_{p\to0} p\,E(p)$, nulle si la FTBO est de classe ≥ 1 ; correcteur PI $K_i(1+\frac{1}{T_ip})$.

**4.1 — Équation de mouvement.** On pose $k' = r\,R_iR_g/R_e$.

### Q8
> [!INDICATION]
> Chaîner les liaisons cinématiques : réducteur ($\omega_i = r\omega_m$), courroie sans glissement ($R_i\omega_i = R_e\omega_e$), deux pignons de même rayon primitif (même vitesse de rotation), galets solidaires de l'arbre du second pignon.

> [!INDICATION]
> Le roulement sans glissement d'un galet de rayon $R_g$ sur la pince donne $v = R_g\omega_g$. Intégrer ensuite avec des conditions initiales nulles pour obtenir $z(t)$ en fonction de $\theta_m(t)$.

#### Solution
$$\omega_i = r\,\omega_m$$

$$R_i\,\omega_i = R_e\,\omega_e$$

$$\omega_g = \omega_e$$

$$v = R_g\,\omega_g$$

D'où :

$$\boxed{v(t) = k'\,\omega_m(t)}$$

et, à conditions initiales nulles :

$$\boxed{z(t) = k'\,\theta_m(t)}$$

> [!METHODE]
> Loi de mouvement d'une transmission : écrire l'égalité des vitesses (ou des vitesses périphériques) à chaque contact sans glissement, de l'entrée jusqu'à la sortie.

> [!PIEGE]
> La précision du chaînage dépend du schéma de l'annexe 5 (image) : on adopte ici la lecture standard (galets solidaires de l'arbre du second pignon, de même vitesse $\omega_e$) ; le $R_g$ vient du roulement galet/pince.

### Q9
> [!INDICATION]
> Lister tous les solides en mouvement (rotor, réducteur, poulie motrice, poulie réceptrice, 2 pignons, 6 galets, pince) et écrire leur énergie cinétique ; tout exprimer en fonction de $\omega_m$.

> [!INDICATION]
> Poser $E_c = \frac{1}{2}J\omega_m^2$ et regrouper : $J$ est la somme des inerties ramenées (chaque inertie multipliée par le carré de son rapport de vitesse à $\omega_m$).

#### Solution
$$E_c = \frac{1}{2}I_m\omega_m^2 + \frac{1}{2}(I_r+I_i)\,\omega_i^2 + \frac{1}{2}(I_e+2I_p+6I_g)\,\omega_e^2 + \frac{1}{2}m_4\,v^2$$

avec $\omega_i = r\omega_m$, $\omega_e = (R_i/R_e)r\omega_m$, $v = R_g\omega_e$. D'où :

$$\boxed{J = I_m + r^2(I_r+I_i) + \left(r\frac{R_i}{R_e}\right)^2\left(I_e + 2I_p + 6I_g + m_4R_g^2\right)}$$

> [!METHODE]
> Inertie équivalente : $J = \sum I_j\left(\frac{\omega_j}{\omega_m}\right)^2 + \sum m_j\left(\frac{v_j}{\omega_m}\right)^2$ — chaque terme est ramené sur l'arbre moteur.

### Q10
> [!INDICATION]
> Quelles actions extérieures travaillent sur l'ensemble en mouvement ? Le couple moteur (stator sur rotor), le ressort, la pesanteur de la pince (seule la pince se translate). Et les efforts intérieurs (liaisons parfaites, contacts sans glissement) ?

#### Solution
$$P_{mot} = C_m\,\omega_m$$

$$P_{res} = -k\,z\,v$$

$$P_{pes} = -m_4\,g\,v$$

$$\boxed{P_{ext} = C_m\omega_m - k\,z\,v - m_4\,g\,v}$$

$$\boxed{P_{int} = 0}$$

> [!PIEGE]
> Ne pas oublier la pesanteur de la pince dans $P_{ext}$ : elle fera le couple constant $C_p$ de la Q11. Les poids des solides (1), (2), (3) ne travaillent pas (ils sont fixes).

### Q11
> [!INDICATION]
> TEC : $\frac{dE_c}{dt} = P_{ext} + P_{int}$, soit $J\omega_m\dot{\omega}_m = C_m\omega_m - kzv - m_4gv$. Exprimer $v$ et $z$ en fonction de $\omega_m$ et $\theta_m$ (Q8), diviser par $\omega_m$.

> [!INDICATION]
> Identifier avec $J\ddot{\theta}_m = C_m - C_e(t) - C_p(t)$ : le terme en $\theta_m$ donne $C_e(t)$ (lié au ressort), le terme constant donne $C_p(t)$ (lié à la pesanteur).

#### Solution
Avec $v = k'\omega_m$ et $z = k'\theta_m$ :

$$J\ddot{\theta}_m = C_m - k\,k'^2\,\theta_m - m_4\,g\,k'$$

$$\boxed{C_e(t) = k\,k'^2\,\theta_m(t)}$$

$$K_{C\theta} = k\,k'^2$$

$$\boxed{C_p(t) = C_{p0}\ \text{(constante)}}$$

$$C_{p0} = m_4\,g\,k'$$

> [!METHODE]
> TEC sur un ensemble en mouvement : une fois $J$ et les puissances exprimés en fonction de $\theta_m$, l'identification terme à terme avec l'équation du mouvement donnée est immédiate.

**4.2 — Modèle de connaissance de l'asservissement.** Après compensation de la pesanteur : $J\ddot{\theta}_m = C_m - C_e$ avec $C_e = K_{C\theta}\theta_m$. **Rappel de cours** : FTBO d'une boucle à retour unitaire $H_{BF} = \frac{H_{BO}}{1+H_{BO}}$ ; un système du 2nd ordre de FT $H(p) = \frac{\omega_0^2}{p^2+\omega_0^2}$ a $\xi = 0$ : pôles imaginaires purs, réponse indicielle en oscillations entretenues.

### Q12
> [!INDICATION]
> La compensation de pesanteur annule le terme $C_p$ : le calculateur ajoute en entrée du bloc moteur un couple $C_{comp}$ égal à $C_p$. Sous forme de Laplace, $C_p(t) = C_{p0}u(t)$ devient $C_{p0}/p$.

#### Solution
On ajoute une branche de précommande au sommateur d'entrée du bloc $1/(Jp^2)$ :

```text
        Ccomp(p) = Cp0/p
          |
          v
Cc --( - )--> Hcor --> C_m --(+)--> [1/(J p^2)] --> theta_m --KCtheta--> C_e
              ^                    ^                                   |
              |                    +---------- C_p = Cp0/p ----------+ (retranché)
              +---------------------------- C_e ----------------------+
```

$$Jp^2\theta_m = C_m + C_{comp} - C_p - C_e$$

avec $C_{comp} = C_p$, il reste :

$$\boxed{J\ddot{\theta}_m = C_m - C_e}$$

> [!METHODE]
> Compenser une perturbation constante mesurée/modélisée : feedforward du même terme, au même sommateur, signe opposé.

### Q13
> [!INDICATION]
> La chaîne directe va du couple moteur $C_m$ au couple mesuré $C_e$ : passer par la vitesse $\Omega_m$ (bloc $1/(Jp)$), la position $\theta_m$ (bloc $1/p$), puis le couple $C_e = K_{C\theta}\theta_m$. Quels sont les trois blocs $H_1$, $H_2$, $H_3$ ?

#### Solution
$$\boxed{H_1(p) = \frac{1}{Jp} \quad (C_m \to \Omega_m)}$$

$$\boxed{H_2(p) = \frac{1}{p} \quad (\Omega_m \to \theta_m)}$$

$$\boxed{H_3(p) = K_{C\theta} \quad (\theta_m \to C_e)}$$

Avec le correcteur $H_{cor}(p) = 1$ en amont et le retour unitaire sur $C_e$ : $H_{BO}(p) = \dfrac{K_{C\theta}}{Jp^2}$.

### Q14
> [!INDICATION]
> $H_{BF} = \frac{H_{BO}}{1+H_{BO}}$ avec $H_{BO} = K_{C\theta}/(Jp^2)$. Mettre sous forme canonique du second ordre : quel est $\xi$ ?

> [!INDICATION]
> $\xi = 0$ : pôles imaginaires purs. Quel est le comportement en réponse à un échelon ? (oscillations entretenues, pas de régime permanent, marge de phase nulle).

#### Solution
$$H_{BF}(p) = \frac{K_{C\theta}}{Jp^2+K_{C\theta}}$$

$$H_{BF}(p) = \frac{\omega_0^2}{p^2+\omega_0^2}$$

$$\omega_0^2 = \frac{K_{C\theta}}{J}$$

$\xi = 0$ : **oscillations entretenues** en réponse à un échelon, $C_e(t) = C_{c0}(1-\cos\omega_0 t)$, marge de phase nulle. **Conclusion** : comportement inacceptable, il faut amortir la boucle (boucle tachymétrique, Q15–Q16).

> [!PIEGE]
> Ne pas conclure « stable » parce que la réponse est bornée : un système à pôles imaginaires purs est marginalement instable (marge de phase nulle), la moindre perturbation le fait diverger.

### Q15
> [!INDICATION]
> La boucle tachymétrique retranche $B\Omega_m = Bp\theta_m$ dans l'équation de mouvement : $Jp^2\theta_m = C_m - Bp\theta_m - C_e$, avec $C_e = K_{C\theta}\theta_m$. Isoler $C_e/C_m$.

#### Solution
$$\theta_m(Jp^2+Bp+K_{C\theta}) = C_m$$

$$\boxed{G(p) = \frac{C_e(p)}{C_m(p)} = \frac{K_{C\theta}}{Jp^2+Bp+K_{C\theta}}}$$

> [!METHODE]
> Un retour tachymétrique (retour de vitesse) ajoute un terme d'amortissement $Bp$ au dénominateur : c'est le moyen standard d'amortir une boucle du 2nd ordre.

### Q16
> [!INDICATION]
> Pour $H_{cor}=1$, $H_{BO} = G(p)$. Mettre $H_{BO}$ sous la forme $\frac{1}{1+ap+bp^2}$ et identifier avec $\frac{1}{(1+\tau p)^2} = \frac{1}{1+2\tau p+\tau^2p^2}$.

> [!INDICATION]
> Deux équations, deux inconnues ($B$ et $\tau$) : $a = B/K_{C\theta} = 2\tau$ et $b = J/K_{C\theta} = \tau^2$.

#### Solution
$$H_{BO}(p) = \frac{1}{1+\frac{B}{K_{C\theta}}p+\frac{J}{K_{C\theta}}p^2}$$

Identification avec $(1+\tau p)^2 = 1+2\tau p+\tau^2p^2$ :

$$\tau^2 = \frac{J}{K_{C\theta}}$$

$$\frac{B}{K_{C\theta}} = 2\tau$$

$$\boxed{B = 2\sqrt{J\,K_{C\theta}}}$$

$$\boxed{\tau = \sqrt{\frac{J}{K_{C\theta}}}}$$

> [!METHODE]
> Pour obtenir une FTBO à double pôle $(1+\tau p)^2$ : ajuster le gain de retour d'amortissement pour réaliser le « pôle double » (amortissement critique $\xi = 1$ de la boucle).

### Q17
> [!INDICATION]
> Correcteur PI : $H_{cor}(p) = K_i(1+\frac{1}{T_ip})$, qui ajoute un pôle à l'origine à la FTBO. Erreur statique : $\varepsilon_\infty = \lim_{p\to0} p\frac{C_c(p)}{1+H_{BO}(p)}$ pour un échelon $C_{c0}/p$. Que vaut la limite si $H_{BO}$ a un pôle en 0 (classe 1) ?

#### Solution
$$H_{cor}(p) = K_i\frac{T_ip+1}{T_ip}$$

$$\lim_{p\to0}H_{BO}(p) = +\infty$$

$$\varepsilon_\infty = \frac{C_{c0}}{1+\lim_{p\to0}H_{BO}(p)}$$

$$\varepsilon_\infty = 0$$

**Erreur statique nulle** en réponse à un échelon de consigne : conforme au cahier des charges (exigences 1.2.1.x).

> [!METHODE]
> Classe d'un système = nombre de pôles à l'origine de la FTBO : classe 1 → erreur statique nulle en échelon, finie en rampe.

### Q18
> [!INDICATION]
> On veut une FTBF du second ordre. Le PI a un zéro en $-1/T_i$ ; la plante vaut $1/(1+\tau p)^2$ (réglage de Q16). Choisir $T_i$ pour compenser un des deux pôles de la plante.

> [!INDICATION]
> Vérifier qu'avec ce choix, $H_{BF}$ est bien du second ordre et exprimer $\omega_{0,BF}$ et $\xi_{BF}$ en fonction de $K_i$ et $\tau$.

#### Solution
Le choix simple est $T_i = \tau$ (le zéro du PI compense un pôle de la plante) :

$$\boxed{T_i = \tau}$$

$$\tau = \sqrt{\frac{J}{K_{C\theta}}}$$

Alors $H_{BO}(p) = \dfrac{K_i}{\tau p(1+\tau p)}$ et :

$$H_{BF}(p) = \frac{K_i/\tau}{p^2+\frac{1}{\tau}p+\frac{K_i}{\tau}}$$

second ordre, gain statique 1, avec $\omega_{0,BF}^2 = K_i/\tau$ et $\frac{2\xi_{BF}}{\omega_{0,BF}} = \frac{1}{\tau}$.

### Q19
> [!INDICATION]
> Sur le document réponse : réponse fréquentielle en boucle ouverte tracée pour $K_i = 1$, réponses en boucle fermée pour plusieurs $K_i$, abaques 1 et 2. Pour chaque $K_i$ : relever marges de gain et de phase, dépassement, $T_{r5\%}$, erreur statique, et comparer aux exigences 1.2.1.1–1.2.1.4.

> [!INDICATION]
> Formules de secours avec $T_i = \tau$ : $\omega_{0,BF} = \sqrt{K_i/\tau}$, $\xi_{BF} = \frac{1}{2\sqrt{K_i\tau}}$, $D\% = 100e^{-\pi\xi/\sqrt{1-\xi^2}}$, $T_{r5\%} \approx 6\tau$, marge de phase $\varphi_m = 90^\circ-\arctan(\tau\omega_c)$ avec $\tau\omega_c\sqrt{1+(\tau\omega_c)^2} = K_i$. Choisir le $K_i$ le plus grand qui satisfait toutes les exigences.

#### Solution
Méthode : lecture graphique sur les tracés du DR (marges de stabilité sur la courbe de BO, dépassement et $T_{r5\%}$ sur les courbes de BF), choix du $K_i$ satisfaisant simultanément toutes les performances (exigences 1.2.1.1 à 1.2.1.4). Les relations analytiques ci-dessus permettent de recouper le choix. **Les courbes et abaques étant des images non OCRisées, la valeur numérique de $K_i$ n'est pas restituable ici** (voir revue) ; elle se lit sur le document réponse.

> [!PIEGE]
> Ne pas régler $K_i$ « au plus fort » : au-delà d'une certaine valeur, les marges de stabilité (phase surtout) s'effondrent. Le réglage se fait à partir des marges, pas du seul dépassement.

### Q20
> [!INDICATION]
> Remplir le tableau du DR avec les valeurs de la Q19 (marges, dépassement, $T_{r5\%}$, erreur statique) et conclure sur la validation des critères. Tracer l'allure de la réponse indicielle à un échelon $C_{c0}$.

> [!INDICATION]
> Allure d'une réponse indicielle de 2nd ordre amorti : départ de 0, dépassement $D\%$, oscillations amorties, valeur finale $C_{c0}$ (erreur statique nulle), $T_{r5\%}$ dans la bande à ±5 %.

#### Solution
Tableau : marges de stabilité (gain, phase) lues sur la BO ; dépassement $D\%$ et $T_{r5\%}$ lus sur la BF (ou calculés via $\xi_{BF}$, $\omega_{0,BF}$) ; erreur statique en échelon = 0 (classe 1). Conclusion : critères validés si toutes les valeurs sont dans les exigences. Allure indicielle : montée avec dépassement $D\%$, retour dans la bande à ±5 % au bout de $T_{r5\%}$, régime permanent $C_{c0}$. Valeurs numériques : lectures sur le DR (images, voir revue).

## Partie 5 — Étude des performances en régulation d'effort lors de l'opération

**Rappel de cours** : en asservissement d'effort, la consigne est un effort et la position est libre (conséquence de l'interaction avec l'organe) — il n'y a donc pas de « position désirée » ; un respirateur artificiel à 0,25 Hz impose un régime périodique de période 4 s.

### Q21
> [!INDICATION]
> Relire l'énoncé : consigne d'effort $-0{,}5$ N, respirateur à 0,25 Hz. Quels relevés sont possibles sans les courbes ? (valeur moyenne de l'effort, fréquence/période des oscillations)

> [!INDICATION]
> Pourquoi n'y a-t-il pas de « position désirée » tracée ? Parce que la boucle asservit l'effort : la position n'est pas commandée.

> [!INDICATION]
> Interprétation physique : quand la vessie se gonfle/dégonfle, à effort imposé la pince doit avancer/reculer → la position oscille à la même fréquence.

#### Solution
Relevés : valeur moyenne de l'effort mesuré $\approx -0{,}5$ N (consigne atteinte en moyenne) ; oscillations de l'effort et de la position à la fréquence du respirateur $f = 0{,}25$ Hz, soit $T = 4$ s (amplitudes crête-crête à relever sur les courbes du DR, images non OCRisées — voir revue). Pas de position désirée tracée car la consigne est un **effort** : la position est une conséquence libre. L'exigence 1.2.1.5 (limitation de l'effort) est respectée tant que l'effort reste proche de $-0{,}5$ N.

### Q22
> [!INDICATION]
> Quelles oscillations observe-t-on à la Q21, et à quelle fréquence ? Quelle hypothèse posée en partie 2 (« étude quasi statique suffisante ») devient discutable ?

> [!INDICATION]
> Secondairement : l'organe est-il bien modélisé par un ressort de raideur constante $k$ au cours du cycle respiratoire ?

#### Solution
Les oscillations à 0,25 Hz montrent un **régime périodique dynamique** : l'hypothèse **« une étude quasi statique est suffisante »** (partie 2, admise tout au long du sujet) est remise en cause. Secondairement, la modélisation de l'organe par un ressort de raideur constante $k$ est simplificatrice (organe déformable, raideur variable au cours du cycle).

> [!METHODE]
> Interpréter un essai : comparer la fréquence des phénomènes observés à une fréquence connue du montage (ici le respirateur) pour identifier la cause, puis remonter à l'hypothèse de modélisation invalidée.

## Bilan

**Méthodes à retenir** :

- Statique des systèmes articulés : isolements du bout vers l'amont, TMS projeté sur l'axe de chaque moteur (Q2–Q3) ; $C_{m01} = Mgl\sin\alpha_1\sin\alpha_2\sin\theta_1 \approx -0{,}306\,M$ N·m ; validation moteur par comparaison au couple constructeur et à l'exigence (Q4).
- Asservissement en position : schéma-blocs, $K_a = K_c/K_r$ (Q5) ; perturbations classées constante/variable (Q6) ; résolution d'un codeur : $2\pi/N$ sur l'arbre, ramenée par $K_r$ en sortie (Q7).
- Chaîne de transmission : égalité des vitesses à chaque contact sans glissement → $v = k'\omega_m$, $z = k'\theta_m$ avec $k' = rR_iR_g/R_e$ (Q8) ; inertie équivalente $J = I_m + r^2(I_r+I_i) + (rR_i/R_e)^2(I_e+2I_p+6I_g+m_4R_g^2)$ (Q9) ; TEC → $C_e = K_{C\theta}\theta_m$ avec $K_{C\theta} = kk'^2$ et $C_p = m_4gk'$ (Q10–Q11) ; compensation de pesanteur par feedforward $C_{p0}/p$ (Q12).
- Asservissement en effort : $H_{BO} = K_{C\theta}/(Jp^2)$ non amorti (Q13–Q14) ; retour tachymétrique $G = K_{C\theta}/(Jp^2+Bp+K_{C\theta})$ (Q15) ; réglage $B = 2\sqrt{JK_{C\theta}}$, $\tau = \sqrt{J/K_{C\theta}}$ donnant $H_{BO} = 1/(1+\tau p)^2$ (Q16) ; PI : erreur statique nulle (Q17), $T_i = \tau$ pour une BF du 2nd ordre (Q18), réglage de $K_i$ sur les courbes du DR (Q19–Q20).
- Essai expérimental : fréquence du respirateur 0,25 Hz → période 4 s ; pas de position de consigne en asservissement d'effort ; remise en cause de l'hypothèse quasi statique (Q21–Q22).

**Pré-requis à revoir** : torseurs et TMS, changements de base et produits mixtes, cinématique des liaisons (roulement/courroie/engrenages), TEC et inertie équivalente, FTBO/FTBF et forme canonique du 2nd ordre, classe et erreur statique, correcteur PI, marges de stabilité.

**Questions classiques transposables** : Q3 (TMS avec changement de base), Q7 (résolution de codeur), Q8–Q9 (loi de mouvement et inertie équivalente d'une transmission), Q14 (réponse non amortie), Q16 (réglage d'un retour tachymétrique en pôle double), Q17 (erreur statique et classe), Q21 (lecture de courbes d'essai).

**Limites** : les questions appuyées sur des images non OCRisées (diagrammes SysML annexes 1–2, schémas-blocs et courbes du document réponse, abaques, annexe 5) ont été traitées par la méthode et les valeurs déduites du texte ; les comparaisons chiffrées (Q4, Q7, Q19, Q20) et les lectures graphiques (Q21) sont signalées dans la revue.
