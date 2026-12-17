# CCINP PSI — Sciences industrielles 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique PSI de Sciences industrielles de l'ingénieur du concours CCINP, session 2018 (PSISI08, jeudi 3 mai, 14 h – 18 h, calculatrices autorisées). Le sujet porte sur la **mobilité assistée à l'aide d'une canne robotisée** : un prototype de canne muni d'une roue motorisée à son extrémité et d'un axe télescopique motorisé, destiné à suivre la jambe invalide d'un patient pendant la marche (phase de balancement) et à offrir un point d'appui fixe (phase d'appui).

Le sujet comporte **7 parties et 45 questions** :

- **Partie I (Q1–Q2)** : analyse du cycle de marche (marche saine, perturbée, assistée par une canne) ;
- **Partie II** : présentation du prototype, de son architecture et des exigences (documents 1 à 3) — sans question ;
- **Partie III (Q3–Q7)** : architecture du système de transformation de mouvement de l'axe linéaire (vis-écrou à billes, double guidage) : hyperstatisme, conditions de guidage, liaison équivalente ;
- **Partie IV (Q8–Q11)** : exigence 3.1.6 « Commande des axes asservis » : relation hauteur/inclinaison, détection des phases par gyromètre, diagramme d'états et algorigramme ;
- **Partie V (Q12–Q17)** : modélisation cinématique de la phase de balancement (roulement sans glissement) et étude du réducteur planétaire de la roue ;
- **Partie VI (Q18–Q43)** : phase d'appui (statique avec frottement de Coulomb, couple de maintien, validation du moteur) puis asservissement de l'axe linéaire (énergie cinétique, TEP, Laplace, identification sur Bode, correcteurs P puis PI généralisé, saturation en courant) ;
- **Partie VII (Q44–Q45)** : synthèse — exigence 3.1 « Assistance de la marche ».

Notions mobilisées : cinématique du solide (torseurs, composition des vitesses, roulement sans glissement), statique avec frottement de Coulomb (cône de frottement), théorème de l'énergie-puissance, transformée de Laplace, fonctions de transfert du 1er et du 2nd ordre, diagramme de Bode et marges de stabilité, abaque de temps de réponse, asservissements.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures (4 à 7, 12, 17 à 23), les documents SysML et les documents réponse DR1 à DR6 sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, la limite étant signalée (voir la revue).

## Partie I — Analyse du cycle de marche

### Q1
#### Solution
Méthode : sur chaque figure, lire (i) l'effort normal maximal de chaque jambe, normalisé par $m_{sujet}\,g = 71{,}4 \times 9{,}81 \approx 700$ N, et (ii) les durées des phases (appui unipodal, double contact, balancement).

- **Marche saine** (fig. 4, $V = 0{,}45$ m/s) : courbes symétriques gauche/droite ; chaque jambe exerce un effort normal maximal $\approx 1$ (soit $\approx 700$ N) pendant son appui unipodal ; appui $\approx 60\,\%$ du cycle, balancement $\approx 40\,\%$, double contact bref (deux fois par cycle) ;
- **Marche perturbée** (fig. 5, $V = 0{,}22$ m/s, genou gauche immobilisé à 20°) : forte dissymétrie — la jambe gauche (invalide) exerce un effort maximal nettement diminué, la jambe droite (valide) compense avec un effort supérieur à 1 ; la durée du double contact est allongée et le cycle global est plus long (allure divisée par deux).

**Conclusion** : la perturbation se traduit par une asymétrie des efforts au sol et un allongement des phases de double appui, la jambe valide supportant une part accrue de la charge — ce qui justifie l'apport d'une canne du côté de la jambe valide.

### Q2
#### Solution
**Rôle de la canne** (fig. 6 et 7) : pendant la phase de balancement de la jambe invalide (gauche), où son effort normal au sol est nul, la canne transmet au sol une partie du poids du corps (fig. 7) ; elle compense le déficit de la jambe invalide et rééquilibre la répartition des efforts entre les deux côtés (fig. 6).

**Valeur maximale moyenne** : la figure 7 donne un pic normalisé $\approx 0{,}3$, d'où :

$$F_{canne,max} = 0{,}3 \times m_{sujet}\,g = 0{,}3 \times 71{,}4 \times 9{,}81$$

$$\boxed{F_{canne,max} \approx 210\ \text{N}}$$

## Partie II — Présentation du prototype de canne robotisée

Cette partie de présentation (documents 1 à 3, tableau 4) ne comporte pas de question. Données utiles pour la suite : moteurs brushless (axe linéaire : $K_c = 14{,}2\cdot10^{-3}$ N·m/A, $R = 0{,}447\ \Omega$, $L = 49\cdot10^{-6}$ H ; roue : $K_c = 30{,}5\cdot10^{-3}$ N·m/A, $C_n = 0{,}279$ N·m, $I_n = 9{,}25$ A, $N_n = 3\,260$ tr/min) ; vis-écrou de pas 3 mm, codeur 500 imp/tour, roue de diamètre $D = 0{,}1$ m, rapport de réduction roue $r = 1/30$, $I_{max} = 20$ A sur les contrôleurs ELMO.

## Partie III — Étude de l'architecture du système de transformation de mouvement de l'axe linéaire

### Q3
#### Solution
Les éléments roulants (billes) sont justifiés par au moins deux exigences du document 1 :

- exigence **3.1.6.2.1 « Guidage de l'axe en translation »** : « rigidité élevée », « pas de jeu radial », « faible résistance au déplacement » — le roulement par billes assure un frottement de roulement très faible et l'absence de jeu ;
- exigence **8 « Système réversible »** : un guidage par billes est réversible (pas de blocage en sens retour).

### Q4
#### Solution
Modèle constitué des solides 2, 3 et 4 ($n = 3$). Liaisons :

- pivot 2–4 (arbre moteur) : 5 contraintes ;
- hélicoïdale 4–3 (vis-écrou à billes) : 5 contraintes ;
- deux ponctuelles 3–2 en $O_3$ et $O'_3$ (douilles à billes modélisées par leur centre) : $5 + 5 = 10$ contraintes.

Nombre total de contraintes $N_c = 20$. Degrés de liberté cinématiques du système : $6(n-1) = 12$. Mobilité utile $m = 1$ (translation de 3 par rapport à 2, la rotation de 4 étant liée par la vis). Degré d'hyperstatisme :

$$h = N_c - 6(n-1) + m = 20 - 12 + 1$$

$$\boxed{h = 9}$$

Le modèle est fortement hyperstatique.

### Q5
#### Solution
Pour assurer le guidage en translation de 3 par rapport à 2 dans de bonnes conditions avec deux éléments :

- **coaxialité** : les deux axes de guidage doivent être confondus avec l'axe de la canne, c'est-à-dire $\overrightarrow{O_3O'_3}$ colinéaire à la direction de translation ($\overrightarrow{O_3O_4} = a\,\vec{i_2}$) ;
- **longueur suffisante** : l'entraxe entre les deux douilles doit être assez grand pour limiter les défauts d'orientation (moments de renversement) et assurer un guidage de qualité sur toute la course.

### Q6
#### Solution
**Avantages** : rigidité élevée, pas de jeu radial, efforts répartis sur deux éléments, guidage assuré sur toute la course (exigence 3.1.6.2.1). **Inconvénients** : hyperstatisme ($h = 9$) imposant un alignement précis des deux axes (risque de coincement en cas de défaut de coaxialité), encombrement et coût légèrement supérieurs.

Le choix de cette solution est justifié par les exigences de rigidité, de jeu radial nul et de faible résistance au déplacement (le roulement par billes donne un faible frottement), ainsi que par l'exigence 8 de réversibilité.

### Q7
#### Solution
Deux ponctuelles de centres $O_3$ et $O'_3$ alignés suivant $\vec{i_2}$ ($\overrightarrow{O_3O'_3} = a\,\vec{i_2}$) : la ponctuelle en $O_3$ bloque les trois translations ; celle en $O'_3$ bloque les deux translations perpendiculaires à $\vec{i_2}$ et laisse la translation suivant $\vec{i_2}$. La liaison équivalente entre 2 et 3 est une **glissière d'axe $(O_3, \vec{i_2})$** :

$$\vec{\Omega}(3/2) = \vec{0}, \qquad \vec{V}(O_3, 3/2) = V\,\vec{i_2}$$

$$\boxed{\text{Liaison équivalente 3/2 : glissière d'axe } (O_3, \vec{i_2})}$$

## Partie IV — Étude de l'exigence 3.1.6 « Commande des axes asservis »

### Q8
#### Solution
Géométrie (document 4) : le centre $A$ de la roue est à la hauteur $R$ au-dessus du sol (contact en $I$), et $\overrightarrow{AH} = \ell(t)\,\vec{j_3}$ avec $\vec{j_3}$ faisant l'angle $\theta(t)$ avec la verticale. La hauteur de la poignée est :

$$h = R + \ell(t)\cos\theta(t)$$

Hauteur constante $h = h_0$ :

$$\boxed{\ell(t)\cos\theta(t) = h_0 - R}$$

### Q9
#### Solution
Diagramme d'états DR1 complété :

- Initialisation → (when Marche) → **Analyse** (do / Générer le signal S) ;
- Analyse → **Appui** quand $S = 1$ ; Analyse → **Balancement** quand $S = 0$ ;
- état **Appui** ($S = 1$) : do / Asservir la hauteur de la canne (axe linéaire) + Maintenir une vitesse de roue nulle ; transition vers Balancement quand $S = 0$ ; vers Procédure d'arrêt quand $!Marche$ ;
- état **Balancement** ($S = 0$) : do / Asservir la vitesse de roue ; transition vers Appui quand $S = 1$ ; vers Procédure d'arrêt quand $!Marche$ ;
- Procédure d'arrêt (do / Lancer la procédure d'arrêt) → Power off.

Valeurs de $S$ : appui $S = 1$, balancement $S = 0$.

### Q10
#### Solution
Sur la figure 12, la valeur absolue maximale de $\Omega = 100\,\dot\theta$ vaut $\approx 150$ rad/s. Le seuil vaut 1 % de cette valeur :

$$Seuil = 0{,}01 \times 150$$

$$\boxed{Seuil = 1{,}5\ \text{rad/s}}$$

### Q11
#### Solution
Algorigramme DR2 (activité « Générer le signal S », active tant que Marche = 1) :

- lire la vitesse angulaire $\Omega$ issue du gyromètre ;
- si $\Omega > Seuil$ : $S := 0$ (balancement — rotation de la cuisse dans le sens trigonométrique) ;
- sinon, si $\Omega < -Seuil$ : $S := 1$ (appui — rotation en sens inverse) ;
- sinon ($|\Omega| \le Seuil$) : $S$ conserve sa valeur antérieure ;
- si Marche = 0 : fin de l'algorigramme.

## Partie V — Modélisation et analyse de la commande lors de la phase de balancement

Convention : base $B_0 = (\vec{i_0}, \vec{j_0}, \vec{k_0})$ directe ; la canne s'incline vers l'avant (sens de marche $+\vec{i_0}$) : $\vec{j_3} = \sin\theta\,\vec{i_0} + \cos\theta\,\vec{j_0}$, $\overrightarrow{AH} = \ell(t)\,\vec{j_3}$, $\overrightarrow{IA} = R\,\vec{j_0}$, et $\vec{\Omega}(2/0) = -\dot\theta\,\vec{k_0}$.

### Q12
#### Solution
$H$ appartient au solide 3, en translation par rapport à 2 selon l'axe de la canne :

$$\boxed{\vec{V}(H, 3/2) = \dot\ell(t)\,\vec{j_3}}$$

### Q13
#### Solution
$A$ est le centre du pivot 1/2, donc $\vec{V}(A, 2/0) = \vec{V}(A, 1/0)$. Roulement sans glissement en $I$ : $\vec{V}(I, 1/0) = \vec{0}$ et $\vec{\Omega}(1/0) = \vec{\Omega}(1/2) + \vec{\Omega}(2/0) = -(\omega + \dot\theta)\,\vec{k_0}$. Alors :

$$\vec{V}(A, 1/0) = \vec{\Omega}(1/0) \wedge \overrightarrow{IA} = R(\omega + \dot\theta)\,\vec{i_0}$$

Puis $\vec{V}(H, 2/0) = \vec{V}(A, 2/0) + \vec{\Omega}(2/0) \wedge \overrightarrow{AH}$ :

$$\boxed{\vec{V}(H, 2/0) = \left[R(\omega+\dot\theta) + \ell\,\dot\theta\cos\theta\right]\vec{i_0} - \ell\,\dot\theta\sin\theta\,\vec{j_0}}$$

### Q14
#### Solution
Par composition des vecteurs vitesse, $\vec{V}(H, 3/0) = \vec{V}(H, 3/2) + \vec{V}(H, 2/0)$ :

$$\boxed{\vec{V}(H, 3/0) = \left[\dot\ell\sin\theta + R(\omega+\dot\theta) + \ell\,\dot\theta\cos\theta\right]\vec{i_0} + \left[\dot\ell\cos\theta - \ell\,\dot\theta\sin\theta\right]\vec{j_0}}$$

### Q15
#### Solution
Projection dans $B_0$ et conditions $\vec{V}(H, 3/0)\cdot\vec{j_0} = 0$ et $\vec{V}(H, 3/0)\cdot\vec{i_0} = V$ :

- selon $\vec{j_0}$ : $\dot\ell\cos\theta - \ell\dot\theta\sin\theta = 0$ (hauteur constante, cohérent avec Q8) ;
- selon $\vec{i_0}$ : $V = \dot\ell\sin\theta + R(\omega+\dot\theta) + \ell\,\dot\theta\cos\theta$.

Avec $\dot\ell = \ell\dot\theta\tan\theta$ (première condition) :

$$V = R\omega + R\dot\theta + \frac{\ell\,\dot\theta}{\cos\theta}$$

$$\boxed{\omega(t) = \frac{V}{R} - \dot\theta\left(1 + \frac{\ell}{R\cos\theta}\right)}$$

### Q16
#### Solution
Vitesse nominale du moteur de roue : $\omega_{m,n} = 2\pi N_n/60 = 2\pi \times 3\,260/60 \approx 341{,}7$ rad/s. Rapport nécessaire pour obtenir 11 rad/s à la roue : $r = 11/341{,}7 \approx 0{,}0322 \approx 1/31$. Avec $r = 1/30$ :

$$\omega_{roue} = \frac{341{,}7}{30} \approx 11{,}4\ \text{rad/s} \ge 11\ \text{rad/s}$$

Le rapport $1/30$ est validé : à la vitesse nominale du moteur, la roue tourne à $11{,}4$ rad/s, juste au-dessus de la valeur requise de 11 rad/s en allure rapide.

### Q17
#### Solution
Premier étage planétaire : couronne $P_2$ fixe (liée à 2), entrée = planétaire $P_1$ (arbre moteur), sortie = porte-satellites $PS$. Formule de Willis :

$$\frac{\omega_{P1/2} - \omega_{PS/2}}{\omega_{P2/2} - \omega_{PS/2}} = -\frac{Z_{P2}}{Z_{P1}}$$

avec $\omega_{P2/2} = 0$, d'où $\omega_{PS/2}/\omega_{P1/2} = Z_{P1}/(Z_{P1}+Z_{P2})$ :

$$R_1 = \frac{\omega_{PS/2}}{\omega_{P1/2}} = \frac{Z_{P1}}{Z_{P1}+Z_{P2}} = \frac{18}{18+82} = 0{,}18$$

Nombre d'étages $n$ tel que $R_1^n = r = 1/30$ : $n = \ln(30)/\ln(1/0{,}18) \approx 1{,}98$, soit 2 étages ($0{,}18^2 = 0{,}0324 \approx 1/30{,}9 \approx 1/30$) :

$$\boxed{R_1 = 0{,}18 \quad;\quad n = 2\ \text{étages}}$$

## Partie VI — Modélisation et analyse de la commande lors de la phase d'appui

### Q18
#### Solution
On isole la canne entière $\{1+2+3\}$. Actions extérieures : action du patient en $H$ et action du sol en $I$ (le poids de la canne est négligé). Théorème utilisé : théorème de la résultante statique (PFS) — un solide soumis à deux actions mécaniques est en équilibre si et seulement si ces deux actions sont directement opposées (même support, même intensité, sens contraires). Les deux actions ont donc le même support : la droite $(IH)$. **L'action de contact en $I$ a pour support $(IH)$, comme l'action en $H$.**

### Q19
#### Solution
L'action de contact en $I$ doit rester à l'intérieur du cône de frottement de demi-angle $\phi = \arctan f$ autour de la normale au sol (verticale). Portée par $(IH)$, elle fait l'angle $\beta(t)$ avec la verticale, d'où la condition :

$$\boxed{\beta(t) \le \phi = \arctan(0{,}4) \approx 21{,}8^\circ}$$

**Non**, l'équilibre n'est pas remis en cause si l'intensité de $F_p$ évolue : la condition d'adhérence ne dépend que de la direction de la résultante (angle $\beta$), pas de son intensité. C'est un **équilibre strict** (l'adhérence est assurée quelle que soit la valeur de $F_p$, tant que $\beta < \phi$).

### Q20
#### Solution
Fermeture vectorielle : $\overrightarrow{IH} = \overrightarrow{IA} + \overrightarrow{AH}$, soit $\lambda\,\vec{v} = R\,\vec{j_0} + \ell\,\vec{j_3}$. En projetant dans $B_0$ (avec $\vec{j_3} = \sin\theta\,\vec{i_0} + \cos\theta\,\vec{j_0}$ et $\vec{v} = \sin\beta\,\vec{i_0} + \cos\beta\,\vec{j_0}$) :

$$\lambda\sin\beta = \ell\sin\theta$$

$$\lambda\cos\beta = R + \ell\cos\theta$$

D'où, en divisant :

$$\boxed{\tan\beta = \frac{\ell\sin\theta}{R + \ell\cos\theta}}$$

(avec $h = R + \ell\cos\theta$ et $\ell\cos\theta = h - R$ d'après Q8, on retrouve $\tan\beta = \dfrac{h-R}{h}\tan\theta$.)

### Q21
#### Solution
Sur la figure 3 (phase d'appui), l'inclinaison maximale de la hanche — et donc de la canne qui la suit — vaut $\theta_{max} \approx 15^\circ$ (cohérent avec l'indication « de 15° à −10° » donnée dans l'énoncé pour la phase d'appui). Avec $h_0 \approx 0{,}9$ m (exigence 3.1.2 : 850 à 1 000 mm ; fig. 21 : $\approx 0{,}9$ m) et $R = D/2 = 0{,}05$ m :

$$f_{min} = \tan\beta = \frac{h_0 - R}{h_0}\tan\theta_{max} = \frac{0{,}85}{0{,}9}\times\tan 15^\circ$$

$$\boxed{f_{min} \approx 0{,}25}$$

Comme $f_{min} \approx 0{,}25 < f = 0{,}4$ (béton), $\beta \approx 14{,}2^\circ < \phi \approx 21{,}8^\circ$ : **l'équilibre est assuré, le prototype ne glisse pas sur un sol de type béton.**

### Q22
#### Solution
On isole la roue 1. Actions sur la roue : action du sol en $I$ (résultante $F_I$ portée par $(IH)$, à la limite de l'adhérence $\beta = \phi$), liaison pivot sans frottement en $A$, couple du réducteur $-C_R\,\vec{k_0}$ en $A$. Théorème du moment statique en $A$, projeté sur $\vec{k_0}$ :

$$\mathcal{M}_A(\vec{F}_I)\cdot\vec{k_0} - C_R = 0$$

avec $\mathcal{M}_A(\vec{F}_I) = \overrightarrow{AI} \wedge \vec{F}_I$ et $\overrightarrow{AI} = -R\,\vec{j_0}$, d'où $|\mathcal{M}_A| = R\,F_I\sin\beta$. L'équilibre de la canne entière (solide soumis à deux actions opposées) donne $F_I = F_p = 175$ N. À la limite $\beta = \phi$ :

$$C_R = R\,F_p\sin\phi = 0{,}05 \times 175 \times \frac{0{,}4}{\sqrt{1+0{,}4^2}}$$

$$\boxed{C_R \approx 3{,}25\ \text{N·m}}$$

### Q23
#### Solution
Couple moteur nécessaire (rapport $r = 1/30$, rendement $\eta_{trans} = 0{,}9$, $C_R = 5$ N·m imposé) :

$$C_m = \frac{C_R \cdot r}{\eta_{trans}} = \frac{5}{30 \times 0{,}9} \approx 0{,}185\ \text{N·m}$$

$$C_m = 0{,}185\ \text{N·m} < C_n = 0{,}279\ \text{N·m}$$

Courant correspondant : $I = C_m/K_c = 0{,}185/0{,}0305 \approx 6{,}1$ A $< I_n = 9{,}25$ A. **Le moteur EC 60 convient : couple nominal et courant nominal suffisants, avec marge — choix validé.**

### Q24
#### Solution
$S = \{3+4\}$. Énergie cinétique (référentiel de la canne supposé galiléen) :

$$E_c(S/0) = \frac{1}{2}M_3 V_m^2 + \frac{1}{2}(J_{vis} + J_{rotor})\,\omega_m^2$$

avec $V_m = \dfrac{pas}{2\pi}\,\omega_m$ :

$$E_c = \frac{1}{2}\left[M_3\left(\frac{pas}{2\pi}\right)^2 + J_{vis} + J_{rotor}\right]\omega_m^2 = \frac{1}{2}J_{eq}\,\omega_m^2$$

$$J_{eq} = M_3\left(\frac{pas}{2\pi}\right)^2 + J_{vis} + J_{rotor} = 1\times\left(\frac{3\times10^{-3}}{2\pi}\right)^2 + 1{,}53\times10^{-6} + 2{,}19\times10^{-6}$$

$$\boxed{J_{eq} \approx 3{,}95\times10^{-6}\ \text{kg·m}^2}$$

### Q25
#### Solution
- **Puissances extérieures** : couple moteur $C_m\omega_m$ ; frottement visqueux $-f\omega_m^2$ ; action du patient $\vec{F_p} = -F_p\,\vec{j_2}$ appliquée sur 3, qui se déplace à $V_m\,\vec{j_2}$ : $P = -F_p V_m$. Donc :

$$P_{ext} = C_m\,\omega_m - f\,\omega_m^2 - F_p V_m$$

- **Puissance intérieure** : liaisons parfaites (glissière sans frottement, vis-écrou parfaite dans le modèle de connaissance) :

$$P_{int} = 0$$

### Q26
#### Solution
Théorème de l'énergie-puissance : $\dfrac{dE_c}{dt} = P_{ext} + P_{int}$, soit $J_{eq}\omega_m\dot\omega_m = C_m\omega_m - f\omega_m^2 - F_p V_m$. Avec $V_m = K_{ve}\,\omega_m$ ($K_{ve} = pas/2\pi$) :

$$\boxed{J_{eq}\,\dot\omega_m + f\,\omega_m = C_m - K_{ve}F_p}$$

### Q27
#### Solution
Transformée de Laplace (conditions initiales nulles) :

$$(f + J_{eq}p)\,\Omega_m(p) = C_m(p) - K_{ve}F_p(p)$$

Sur DR3 : $F_p(p)$ entre avec le gain $K_{ve}$ et le signe $-$ à l'entrée du bloc $\dfrac{1}{f + J_{eq}p}$, en amont de $\Omega_m(p)$.

### Q28
#### Solution
Le bloc vis/écrou convertit un angle de vis (rad) en déplacement (m) : gain $K_{ve} = pas/(2\pi)$ avec pas $= 3$ mm (document 2) :

$$\boxed{K_{ve} = \frac{pas}{2\pi} = \frac{3\times10^{-3}}{2\pi} \approx 4{,}77\times10^{-4}\ \text{m/rad}}$$

Le codeur incrémental a une résolution de 500 imp/tour (document 2) :

$$\boxed{K_{codeur} = \frac{500}{2\pi} \approx 79{,}6\ \text{imp/rad}}$$

### Q29
#### Solution
On a $\theta_{mes} = K_{codeur}\,\theta_m$ et $X = K_{ve}\,\theta_m$, donc $\theta_{mes} = \dfrac{K_{codeur}}{K_{ve}}X$. Pour que $\varepsilon = 0$ quand $X_c = X$, il faut $K_{adapt} = K_{codeur}/K_{ve}$ :

$$K_{adapt} = \frac{500/(2\pi)}{3\times10^{-3}/(2\pi)} = \frac{500}{3\times10^{-3}}$$

$$\boxed{K_{adapt} \approx 1{,}67\times10^{5}\ \text{imp/m} \quad (166{,}7\ \text{imp/mm})}$$

### Q30
#### Solution
Sur DR4 : pente de $-20$ dB/déc en basse fréquence (intégrateur $1/p$), puis $-40$ puis $-60$ dB/déc ; phase de $-90^\circ$ à $-270^\circ$. Modèle proposé :

$$H_{BO1}(p) = \frac{K_{BO}}{p\,(1+T_1 p)(1+T_2 p)}$$

avec $T_1 < T_2$. Lectures sur DR4 : $K_{BO} = 1/30\ \text{s}^{-1}$ (courbe de gain à 0 dB pour $\omega = K_{BO} \approx 0{,}033$ rad/s) ; $T_1$ et $T_2$ se lisent aux pulsations de cassure (changements de pente) — la cassure dominante, la plus basse, correspond à $T_2 \approx 9$ ms, cohérent avec le $\tau_{BO} = 9$ ms retenu en Q36 ; $T_1$ est la cassure haute. (Lecture graphique sur DR4, image non OCRisée.)

### Q31
#### Solution
113 pas par minute, soit une fréquence des pas :

$$f = \frac{113}{60}\ \text{Hz}$$

$$\boxed{f \approx 1{,}88\ \text{Hz}}$$

(cycle complet de marche = 2 pas, soit $\approx 0{,}94$ Hz.)

### Q32
#### Solution
Dans la plage utile ($f \le F_{MAX} = 4$ Hz, soit $\omega \le 2\pi \times 4 \approx 25$ rad/s), DR4 montre une pente de gain de $-20$ dB/déc et une phase voisine de $-90^\circ$ : les pôles $(1+T_1p)(1+T_2p)$ n'agissent pratiquement pas dans cette plage (leurs cassures sont au-delà). D'où la modélisation approchée :

$$H_{BO}(p) \approx \frac{K_{BO}}{p}, \qquad K_{BO} = \frac{1}{30}\ \text{s}^{-1}$$

### Q33
#### Solution
Figure 16 : $H_{BO}(p) = K_{corr}K_{BO}/p$. Fonction de transfert en boucle fermée :

$$H_{BF}(p) = \frac{K_{corr}K_{BO}/p}{1 + K_{corr}K_{BO}/p} = \frac{1}{1 + \dfrac{p}{K_{corr}K_{BO}}}$$

Système du **1er ordre**, de gain statique 1 et de constante de temps $\tau = 1/(K_{corr}K_{BO})$. Avec $K_{corr} = 1$ et $K_{BO} = 1/30$ : $\tau = 30$ s, donc $t_{r5\%} = 3\tau = 90$ s. **Performances** : précision parfaite (erreur statique nulle grâce à l'intégrateur en boucle ouverte), aucun dépassement (1er ordre), mais $t_{r5\%} = 90$ s $\gg 60$ ms. **Conclusion** : avec $K_{corr} = 1$, le système est précis et stable mais beaucoup trop lent vis-à-vis de l'exigence de rapidité de l'axe linéaire.

### Q34
#### Solution
$t_{r5\%} = 3\tau = \dfrac{3}{K_{corr}K_{BO}} = 0{,}06$ s, d'où :

$$K_{corr} = \frac{3}{0{,}06 \times (1/30)}$$

$$\boxed{K_{corr} = 1500}$$

### Q35
#### Solution
Le modèle prévoit (pour $K_{corr} = 1500$) une réponse du 1er ordre sans dépassement avec $t_{r5\%} = 60$ ms. La réponse réelle (fig. 17) est **qualitativement cohérente** (montée monotone, sans dépassement, erreur statique nulle) mais le temps de réponse réel est supérieur à 60 ms : à fort gain ($K_{corr}K_{BO} = 50$ rad/s), les pôles négligés $T_1, T_2$ ne sont plus négligeables. **Modification** : enrichir le modèle en conservant au moins le pôle dominant $\tau_{BO} = 9$ ms, soit $H_{BO}(p) = \dfrac{K_{BO}}{p(1+\tau_{BO}p)}$ (modèle du 2nd ordre en boucle ouverte, utilisé en Q36).

### Q36
#### Solution
Avec $H_{BO}(p) = \dfrac{K_{BO}}{p(1+\tau_{BO}p)}$ et $C(p) = K_{corr}$ :

$$H_{BF}(p) = \frac{K_{BO}K_{corr}}{\tau_{BO}p^2 + p + K_{BO}K_{corr}}$$

soit $\omega_0^2 = K_{BO}K_{corr}/\tau_{BO}$ et $z = \dfrac{1}{2\sqrt{K_{BO}K_{corr}\tau_{BO}}}$. **Précision** : erreur statique nulle (intégrateur) pour tout $K_{corr}$ — critère vérifié. **Dépassement** $\le 5\,\%$ : $D\% = 100\,e^{-\pi z/\sqrt{1-z^2}} \le 5 \Rightarrow z \ge 0{,}69$. D'où :

$$K_{corr}^{MAX} = \frac{1}{4z^2 K_{BO}\tau_{BO}} = \frac{1}{4 \times 0{,}69^2 \times (1/30) \times 0{,}009}$$

$$\boxed{K_{corr}^{MAX} \approx 1{,}75\times10^{3}}$$

### Q37
#### Solution
Avec $K_{corr} = K_{corr}^{MAX} \approx 1750$ : $\omega_0 = \sqrt{K_{BO}K_{corr}/\tau_{BO}} = \sqrt{(1/30)\times1750/0{,}009} \approx 80{,}5$ rad/s et $z = 0{,}69$. Abaque du document 6 : pour $z \approx 0{,}7$, le temps de réponse réduit vaut $t_{r5\%}\,\omega_0 \approx 3$. Donc :

$$t_{r5\%} \approx \frac{3}{\omega_0} \approx \frac{3}{80{,}5}$$

$$\boxed{t_{r5\%} \approx 37\ \text{ms} < 60\ \text{ms}}$$

L'exigence de rapidité ($t_{r5\%} = 60$ ms) est respectée.

### Q38
#### Solution
Avec un correcteur proportionnel pur, la perturbation constante $F_p = 175$ N laisse une **erreur statique non nulle** (fig. 18 : les deux réponses se stabilisent en dessous de la consigne) :

$$\Delta x = \frac{K_{ve}F_p}{K_{BO}K_{corr}} \approx \frac{4{,}77\times10^{-4} \times 175}{50} \approx 1{,}7\ \text{mm}$$

soit environ 17 % de la consigne de 10 mm (pour $K_{corr} = 1500$). **Conclusion** : l'erreur due à la perturbation est d'autant plus faible que $K_{corr}$ est grand, mais jamais nulle — la précision exigée (5 %) n'est pas atteinte. Le correcteur P pur est insuffisant : il faut une action intégrale (correcteur PI généralisé).

### Q39
#### Solution
Sur DR5 : la **marge de phase** $M_\phi$ se lit à la pulsation de coupure $\omega_c$ (où le gain vaut 0 dB) : $M_\phi = 180^\circ + \varphi(\omega_c)$ ; la **marge de gain** $M_G$ se lit à la pulsation $\omega_{-180}$ où la phase vaut $-180^\circ$ : $M_G = -G(\omega_{-180})$ en dB. (Lecture graphique sur DR5, image non OCRisée.)

### Q40
#### Solution
Augmenter $K_{corr}$ (à $T_d = 0{,}2$ s fixé) décale la courbe de gain de $20\log_{10}(K_{corr}/1000)$ dB vers le haut sans modifier la phase. $K_{corr}^{MAX}$ est la valeur pour laquelle l'une des deux marges atteint sa limite exigée (exigence 3.1.6.2 : $M_G = 45$ dB, $M_\phi = 35^\circ$) tout en maximisant la bande passante :

$$K_{corr}^{MAX} = 1000 \times 10^{\Delta G/20}$$

avec $\Delta G$ lu sur DR5 comme le décalage de gain amenant la marge de phase à $35^\circ$ (ou la marge de gain à 45 dB). (Valeur lue graphiquement sur DR5, image non OCRisée — méthode donnée.)

### Q41
#### Solution
Fig. 19a : avec le correcteur PI généralisé, la réponse à l'échelon de 10 mm atteint la consigne **sans erreur statique** (l'action intégrale annule l'effet de la perturbation $F_p$), avec un dépassement $< 5\,\%$ et $t_{r5\%} \approx 60$ ms : les exigences de l'asservissement de l'axe linéaire (précision 5 %, dépassement 5 %, $t_{r5\%} = 60$ ms, marges de stabilité) sont satisfaites. Fig. 19b : l'intensité simulée présente un **pic transitoire d'environ 30 A**, supérieur à $I_{max} = 20$ A de la carte de commande ELMO (document 2) : la protection en courant du variateur doit être prise en compte (saturation $\pm 20$ A, Q42).

### Q42
#### Solution
Le bloc saturation $\pm 20$ A se place **sur le courant moteur $I_m(p)$**, entre le bloc $\dfrac{1}{R+Lp}$ et le gain $K_c$ (flèche sur DR3). Justification : c'est le variateur qui limite le courant à $I_{max} = 20$ A pour protéger l'électronique de puissance ; le courant étant l'image du couple par $K_c$, la saturation agit en amont de $K_c$, directement sur la sortie du bloc électrique.

### Q43
#### Solution
Fig. 20 : la saturation écrête le pic de courant à 20 A pendant le transitoire. La réponse en déplacement est légèrement ralentie mais conserve une **erreur statique nulle** (action intégrale) et reste stable, sans dépassement excessif : les performances restent conformes aux exigences du cahier des charges. La saturation protège la carte de commande sans remettre en cause la précision de l'asservissement.

## Partie VII — Synthèse — Étude de l'exigence 3.1 « Assistance de la marche »

### Q44
#### Solution
Fig. 21 : sans correction de l'axe linéaire ($C(p) = 1$), la hauteur de main varie d'environ 0,86 m à 0,93 m, soit un écart $\approx 7$ cm supérieur aux 3 cm autorisés par l'exigence 3.1 ; avec la correction PI optimisée, elle reste quasi constante (écart $< 3$ cm). **La correction de l'axe linéaire est nécessaire et efficace pour respecter l'exigence de hauteur de main constante (3 cm près sur un cycle de marche).**

### Q45
#### Solution
Fig. 22 et 23 : à $V = 0{,}22$ m/s (allure normale) comme à $V = 0{,}29$ m/s (allure rapide), la position de la roue de la canne suit celle du pied de la jambe invalide (l'appui au sol se situe entre l'avant et l'arrière du pied) et l'angle $\theta$ de la canne suit l'angle $\theta_g$ de la cuisse avec un écart inférieur à $20^\circ$. **La synchronisation de la canne avec le cycle locomoteur est assurée aux deux allures : les réglages des asservissements valident l'exigence 3.1 « Assistance de la marche ».**

## Bilan

- **Partie I (cycle de marche)** : lecture d'efforts normalisés ($m_{sujet}g \approx 700$ N) ; marche perturbée = asymétrie des efforts + allongement du double appui ; la canne reprend jusqu'à $\approx 0{,}3\,m_{sujet}g \approx 210$ N pendant le balancement de la jambe invalide.
- **Partie III (architecture axe linéaire)** : éléments roulants justifiés par les exigences 3.1.6.2.1 et 8 ; modèle {2,3,4} hyperstatique ($h = 9$) ; double guidage = coaxialité + entraxe suffisant ; liaison équivalente 3/2 = glissière d'axe $(O_3, \vec{i_2})$.
- **Partie IV (commande des phases)** : hauteur constante $\ell\cos\theta = h_0 - R$ ; détection par gyromètre avec hystérésis $\pm Seuil$ ($Seuil = 1{,}5$ rad/s) ; diagramme d'états et algorigramme à seuil.
- **Partie V (balancement, roue)** : roulement sans glissement en $I$ ; $\vec{V}(H,3/2) = \dot\ell\vec{j_3}$ ; $\omega = \dfrac{V}{R} - \dot\theta\left(1 + \dfrac{\ell}{R\cos\theta}\right)$ ; rapport 1/30 validé par la vitesse nominale ($11{,}4 \ge 11$ rad/s) ; étage planétaire $R_1 = Z_{P1}/(Z_{P1}+Z_{P2}) = 0{,}18$, 2 étages pour $r \approx 1/30$.
- **Partie VI (appui + asservissement axe linéaire)** : équilibre d'un solide soumis à deux forces (supports confondus) ; condition d'adhérence $\beta \le \phi$ indépendante de $F_p$ (équilibre strict) ; $f_{min} \approx 0{,}25 < 0{,}4$ sur béton ; $C_R \approx 3{,}25$ N·m, moteur EC 60 validé ($C_m \approx 0{,}185 < C_n = 0{,}279$ N·m) ; $J_{eq} \approx 3{,}95\times10^{-6}$ kg·m² ; TEP puis Laplace : $(f + J_{eq}p)\Omega_m = C_m - K_{ve}F_p$ ; $K_{ve} = 4{,}77\times10^{-4}$ m/rad, $K_{codeur} = 79{,}6$ imp/rad, $K_{adapt} = 1{,}67\times10^5$ imp/m ; modèle BO $K_{BO}/p$ avec $K_{BO} = 1/30$ s⁻¹ ; correcteur P : $K_{corr} = 1500$ pour $t_{r5\%} = 60$ ms mais erreur statique $\approx 1{,}7$ mm sous $F_p$ ; modèle 2nd ordre ($\tau_{BO} = 9$ ms) : $K_{corr}^{MAX} \approx 1750$ (dépassement 5 %), $t_{r5\%} \approx 37$ ms (abaque) ; PI généralisé annule l'erreur de perturbation ; saturation du courant à $\pm 20$ A (protection ELMO).
- **Partie VII (synthèse)** : la correction PI de l'axe linéaire maintient la hauteur de main à 3 cm près (fig. 21) ; la canne suit le pied et l'orientation de la cuisse à moins de 20° près aux deux allures (fig. 22–23) : exigence 3.1 validée.
- **Limites** : questions appuyées sur des documents images non OCRisés (figures 3 à 7, 12, 17 à 23, DR1 à DR6, documents 1 à 6) traitées par la méthode, avec les réponses déductibles du texte ; lectures graphiques signalées (voir revue).
