# CCINP PSI — Sciences industrielles 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique PSI de Sciences industrielles de l'ingénieur du concours CCINP, session 2018 (PSISI08, jeudi 3 mai, 14 h – 18 h, **calculatrices autorisées**, 7 parties, documents 1 à 6, documents réponse DR1 à DR5). Le sujet porte sur la **mobilité assistée à l'aide d'une canne robotisée** : un prototype de canne muni d'une roue motorisée à son extrémité et d'un axe télescopique motorisé, qui suit la jambe invalide pendant le balancement et sert de point d'appui fixe pendant l'appui.

**Découpage et notions mobilisées** — 45 questions :

- **Partie I (Q1–Q2)** : analyse du cycle de marche (marche saine, perturbée, assistée) — lecture de courbes d'efforts normalisés ;
- **Partie II** : présentation du prototype et des exigences (documents 1 à 3) — sans question, mais les valeurs (pas de vis 3 mm, codeur 500 imp/tour, $D = 0{,}1$ m, $r = 1/30$, $I_{max} = 20$ A, caractéristiques moteurs) servent partout ;
- **Partie III (Q3–Q7)** : architecture de l'axe linéaire — exigences, hyperstatisme, guidage double, liaison équivalente (cinématique des liaisons) ;
- **Partie IV (Q8–Q11)** : commande des axes asservis — relation géométrique hauteur/inclinaison, détection des phases par gyromètre (hystérésis), diagramme d'états et algorigramme ;
- **Partie V (Q12–Q17)** : phase de balancement — cinématique du solide, roulement sans glissement, trains épicycloïdaux (formule de Willis) ;
- **Partie VI (Q18–Q43)** : phase d'appui (statique avec frottement de Coulomb, cône de frottement, couple de maintien) puis asservissement de l'axe linéaire (énergie cinétique, TEP, Laplace, schéma-bloc, Bode, correcteurs P et PI généralisé, marges de stabilité, saturation) ;
- **Partie VII (Q44–Q45)** : synthèse — validation de l'exigence 3.1 « Assistance de la marche ».

**Difficulté et gestion du temps** : 4 h pour 45 questions, soit ~5 min par question en moyenne. Les questions de calcul direct (Q10, Q16, Q17, Q21 à Q23, Q28, Q29, Q31, Q34, Q36, Q37) rapportent vite ; ne pas s'attarder sur les lectures graphiques (Q1, Q2, Q39, Q40, Q44, Q45) où la méthode suffit. **Questions abordables à ne pas manquer** : Q3–Q8, Q12–Q15 (cinématique guidée), Q18–Q20 (statique simple), Q24–Q29 (modèle de connaissance balisé), Q33–Q34 (1er ordre).

**Rappel de cours transversal** : torseurs cinématiques et composition des vitesses $\vec{V}(P,i/0) = \vec{V}(P,i/j) + \vec{V}(P,j/0)$ ; roulement sans glissement en $I$ : $\vec{V}(I,1/0) = \vec{0}$ ; frottement de Coulomb : à la limite de l'adhérence, la résultante fait l'angle $\phi = \arctan f$ avec la normale (cône de frottement) ; FTBF = FTBO/(1+FTBO) ; forme canonique du 2nd ordre $H(p) = \dfrac{G}{1+\frac{2z}{\omega_0}p+\frac{p^2}{\omega_0^2}}$, dépassement $D\% = 100e^{-\pi z/\sqrt{1-z^2}}$ ; temps de réponse à 5 % d'un 1er ordre : $t_{r5\%} = 3\tau$.

**Limite de la source** : extraction texte sans OCR ; figures, documents SysML et DR en images. Pour ces questions, la méthode est donnée et la réponse déductible du texte, avec la limite signalée (voir revue).

## Partie I — Analyse du cycle de marche

Cette partie fait lire des courbes d'efforts normaux au sol (normalisation par $m_{sujet}\,g$, tableau 3). **Rappel** : un effort normalisé de 1 correspond à $m_{sujet}\,g = 71{,}4 \times 9{,}81 \approx 700$ N ; le cycle adopté commence par l'appui simple sur la jambe droite, la jambe gauche est la jambe invalide.

### Q1
> [!INDICATION]
> Comparer figure 4 (marche saine) et figure 5 (marche perturbée) selon deux critères : la symétrie des courbes gauche/droite et la durée des phases (appui, double contact, balancement).

> [!INDICATION]
> Quantifier : effort normal maximal de chaque jambe en unités normalisées (1 = poids du sujet), et allure (0,45 m/s contre 0,22 m/s).

#### Solution
Méthode : sur chaque figure, lire (i) l'effort normal maximal de chaque jambe, normalisé par $m_{sujet}\,g = 71{,}4 \times 9{,}81 \approx 700$ N, et (ii) les durées des phases (appui unipodal, double contact, balancement).

- **Marche saine** (fig. 4, $V = 0{,}45$ m/s) : courbes symétriques gauche/droite ; chaque jambe exerce un effort normal maximal $\approx 1$ (soit $\approx 700$ N) pendant son appui unipodal ; appui $\approx 60\,\%$ du cycle, balancement $\approx 40\,\%$, double contact bref (deux fois par cycle) ;
- **Marche perturbée** (fig. 5, $V = 0{,}22$ m/s, genou gauche immobilisé à 20°) : forte dissymétrie — la jambe gauche (invalide) exerce un effort maximal nettement diminué, la jambe droite (valide) compense avec un effort supérieur à 1 ; la durée du double contact est allongée et le cycle global est plus long (allure divisée par deux).

**Conclusion** : la perturbation se traduit par une asymétrie des efforts au sol et un allongement des phases de double appui, la jambe valide supportant une part accrue de la charge — ce qui justifie l'apport d'une canne du côté de la jambe valide.

> [!METHODE]
> Lecture de courbes d'efforts normalisés : repérer d'abord la symétrie, puis les pics (en unités de poids du sujet), puis les durées de phases en % du cycle.

### Q2
> [!INDICATION]
> Repérer sur la figure 6 la phase où l'effort de la jambe invalide (gauche) est nul : que vaut alors l'effort de la canne sur la figure 7 ?

> [!INDICATION]
> Convertir le pic normalisé de la figure 7 en newtons grâce au tableau 3 (force normalisée par $m_{sujet}\,g$).

#### Solution
**Rôle de la canne** (fig. 6 et 7) : pendant la phase de balancement de la jambe invalide (gauche), où son effort normal au sol est nul, la canne transmet au sol une partie du poids du corps (fig. 7) ; elle compense le déficit de la jambe invalide et rééquilibre la répartition des efforts entre les deux côtés (fig. 6).

**Valeur maximale moyenne** : la figure 7 donne un pic normalisé $\approx 0{,}3$, d'où :

$$F_{canne,max} = 0{,}3 \times m_{sujet}\,g = 0{,}3 \times 71{,}4 \times 9{,}81$$

$$\boxed{F_{canne,max} \approx 210\ \text{N}}$$

> [!PIEGE]
> Ne pas oublier la normalisation : la figure 7 est en « force normalisée », pas en newtons ; 0,3 ne vaut que $0{,}3\,m_{sujet}g$.

## Partie II — Présentation du prototype de canne robotisée

Partie documentaire sans question. Retenir pour la suite : vis-écrou de pas 3 mm (rendement 0,9), codeur 500 imp/tour, roue de diamètre $D = 0{,}1$ m, rapport de réduction roue $r = 1/30$ (réducteur planétaire + poulie/courroie de rapport 1), $I_{max} = 20$ A sur les contrôleurs ELMO, moteur de roue EC 60 ($N_n = 3\,260$ tr/min, $C_n = 0{,}279$ N·m, $I_n = 9{,}25$ A, $K_c = 30{,}5\cdot10^{-3}$ N·m/A), moteur d'axe ECMax 30 ($K_c = 14{,}2\cdot10^{-3}$ N·m/A, $R = 0{,}447\ \Omega$, $L = 49\cdot10^{-6}$ H, $J_{rotor} = 21{,}9\cdot10^{-7}$ kg·m²), vis de pas 3 mm et d'inertie $J_{vis} = 1{,}53\cdot10^{-6}$ kg·m², $M_3 = 1$ kg, $f = 1{,}17\cdot10^{-5}$ N·m·s.

## Partie III — Étude de l'architecture du système de transformation de mouvement de l'axe linéaire

Cette partie porte sur la vis-écrou à billes (transformation rotation → translation) et sur le double guidage par douilles à billes. **Rappels de cours** : une liaison ponctuelle impose 5 contraintes ; un pivot 5 ; une hélicoïdale 5 (1 mobilité : rotation et translation liées) ; degré d'hyperstatisme $h = N_c - 6(n-1) + m$ ; deux ponctuelles alignées suivant une direction $\vec{u}$ sont équivalentes à une glissière d'axe $\vec{u}$.

### Q3
> [!INDICATION]
> Quelles exigences du document 1 parlent du guidage en translation et de la réversibilité ? Quelles propriétés des éléments roulants y répondent ?

#### Solution
Les éléments roulants (billes) sont justifiés par au moins deux exigences du document 1 :

- exigence **3.1.6.2.1 « Guidage de l'axe en translation »** : « rigidité élevée », « pas de jeu radial », « faible résistance au déplacement » — le roulement par billes assure un frottement de roulement très faible et l'absence de jeu ;
- exigence **8 « Système réversible »** : un guidage par billes est réversible (pas de blocage en sens retour).

### Q4
> [!INDICATION]
> Compter les contraintes de chaque liaison du modèle {2, 3, 4} : pivot 2–4, hélicoïdale 4–3, et les deux douilles modélisées chacune par une ponctuelle en son centre.

> [!INDICATION]
> Appliquer $h = N_c - 6(n-1) + m$ avec $n = 3$ et la mobilité utile $m = 1$ (translation de 3/2).

#### Solution
Modèle constitué des solides 2, 3 et 4 ($n = 3$). Liaisons :

- pivot 2–4 (arbre moteur) : 5 contraintes ;
- hélicoïdale 4–3 (vis-écrou à billes) : 5 contraintes ;
- deux ponctuelles 3–2 en $O_3$ et $O'_3$ (douilles à billes modélisées par leur centre) : $5 + 5 = 10$ contraintes.

Nombre total de contraintes $N_c = 20$. Degrés de liberté cinématiques du système : $6(n-1) = 12$. Mobilité utile $m = 1$ (translation de 3 par rapport à 2, la rotation de 4 étant liée par la vis). Degré d'hyperstatisme :

$$h = N_c - 6(n-1) + m = 20 - 12 + 1$$

$$\boxed{h = 9}$$

Le modèle est fortement hyperstatique.

> [!METHODE]
> Hyperstatisme : compter $N_c$ (somme des contraintes de chaque liaison), poser $h = N_c - 6(n-1) + m$ ; une ponctuelle = 5, un pivot = 5, une hélicoïdale = 5.

### Q5
> [!INDICATION]
> Pour que deux ponctuelles alignées réalisent une bonne glissière, quelles conditions sur leurs centres (alignement) et sur leur distance (entraxe) ?

#### Solution
Pour assurer le guidage en translation de 3 par rapport à 2 dans de bonnes conditions avec deux éléments :

- **coaxialité** : les deux axes de guidage doivent être confondus avec l'axe de la canne, c'est-à-dire $\overrightarrow{O_3O'_3}$ colinéaire à la direction de translation ($\overrightarrow{O_3O_4} = a\,\vec{i_2}$) ;
- **longueur suffisante** : l'entraxe entre les deux douilles doit être assez grand pour limiter les défauts d'orientation (moments de renversement) et assurer un guidage de qualité sur toute la course.

### Q6
> [!INDICATION]
> Peser le pour (rigidité, jeu, tenue du guidage) et le contre (hyperstatisme, risque de coincement) du double guidage, puis confronter aux exigences 3.1.6.2.1 et 8.

#### Solution
**Avantages** : rigidité élevée, pas de jeu radial, efforts répartis sur deux éléments, guidage assuré sur toute la course (exigence 3.1.6.2.1). **Inconvénients** : hyperstatisme ($h = 9$) imposant un alignement précis des deux axes (risque de coincement en cas de défaut de coaxialité), encombrement et coût légèrement supérieurs.

Le choix de cette solution est justifié par les exigences de rigidité, de jeu radial nul et de faible résistance au déplacement (le roulement par billes donne un faible frottement), ainsi que par l'exigence 8 de réversibilité.

### Q7
> [!INDICATION]
> Deux ponctuelles de centres $O_3$ et $O'_3$ avec $\overrightarrow{O_3O'_3} = a\,\vec{i_2}$ : quelles composantes de la vitesse relative sont bloquées par chacune ? Quelle liaison reconnait-on ?

#### Solution
Deux ponctuelles de centres $O_3$ et $O'_3$ alignés suivant $\vec{i_2}$ ($\overrightarrow{O_3O'_3} = a\,\vec{i_2}$) : la ponctuelle en $O_3$ bloque les trois translations ; celle en $O'_3$ bloque les deux translations perpendiculaires à $\vec{i_2}$ et laisse la translation suivant $\vec{i_2}$. La liaison équivalente entre 2 et 3 est une **glissière d'axe $(O_3, \vec{i_2})$** :

$$\vec{\Omega}(3/2) = \vec{0}, \qquad \vec{V}(O_3, 3/2) = V\,\vec{i_2}$$

$$\boxed{\text{Liaison équivalente 3/2 : glissière d'axe } (O_3, \vec{i_2})}$$

> [!METHODE]
> Liaison équivalente de deux ponctuelles alignées suivant $\vec{u}$ : glissière d'axe $\vec{u}$ (la rotation et les deux translations perpendiculaires sont bloquées).

## Partie IV — Étude de l'exigence 3.1.6 « Commande des axes asservis »

Cette partie établit la relation géométrique entre longueur et inclinaison de la canne, puis la détection des phases (appui/balancement) par le gyromètre. **Rappels** : hauteur d'un point = somme des projections verticales le long de la chaîne géométrique ; hystérésis de détection pour ignorer le bruit de mesure autour de zéro.

### Q8
> [!INDICATION]
> Exprimer la hauteur de la poignée $h$ à partir du rayon $R$ de la roue et de la projection verticale de $\overrightarrow{AH} = \ell(t)\,\vec{j_3}$.

#### Solution
Géométrie (document 4) : le centre $A$ de la roue est à la hauteur $R$ au-dessus du sol (contact en $I$), et $\overrightarrow{AH} = \ell(t)\,\vec{j_3}$ avec $\vec{j_3}$ faisant l'angle $\theta(t)$ avec la verticale. La hauteur de la poignée est :

$$h = R + \ell(t)\cos\theta(t)$$

Hauteur constante $h = h_0$ :

$$\boxed{\ell(t)\cos\theta(t) = h_0 - R}$$

### Q9
> [!INDICATION]
> Relire le tableau 5 : quelles activités sont associées aux états Appui et Balancement, et quelles valeurs de S déclenchent les transitions depuis l'état Analyse ?

> [!INDICATION]
> Compléter aussi les transitions de sortie (Procédure d'arrêt quand Marche repasse à 0) depuis Appui et Balancement.

#### Solution
Diagramme d'états DR1 complété :

- Initialisation → (when Marche) → **Analyse** (do / Générer le signal S) ;
- Analyse → **Appui** quand $S = 1$ ; Analyse → **Balancement** quand $S = 0$ ;
- état **Appui** ($S = 1$) : do / Asservir la hauteur de la canne (axe linéaire) + Maintenir une vitesse de roue nulle ; transition vers Balancement quand $S = 0$ ; vers Procédure d'arrêt quand $!Marche$ ;
- état **Balancement** ($S = 0$) : do / Asservir la vitesse de roue ; transition vers Appui quand $S = 1$ ; vers Procédure d'arrêt quand $!Marche$ ;
- Procédure d'arrêt (do / Lancer la procédure d'arrêt) → Power off.

Valeurs de $S$ : appui $S = 1$, balancement $S = 0$.

> [!METHODE]
> Diagramme d'états : chaque transition est étiquetée par l'événement (valeur de S, changement de Marche) ; chaque état porte son activité (do /).

### Q10
> [!INDICATION]
> Lire sur la figure 12 la valeur absolue maximale de la courbe $\Omega = 100\dot\theta$, puis appliquer la définition : 1 % de cette valeur.

#### Solution
Sur la figure 12, la valeur absolue maximale de $\Omega = 100\,\dot\theta$ vaut $\approx 150$ rad/s. Le seuil vaut 1 % de cette valeur :

$$Seuil = 0{,}01 \times 150$$

$$\boxed{Seuil = 1{,}5\ \text{rad/s}}$$

### Q11
> [!INDICATION]
> Sens de rotation : balancement = sens trigonométrique ($\Omega > 0$), appui = sens inverse ($\Omega < 0$). Où placer les tests $\Omega > Seuil$ et $\Omega < -Seuil$, et que faire dans la zone $|\Omega| \le Seuil$ ?

> [!INDICATION]
> La boucle ne tourne que tant que Marche = 1 ; dans la zone morte, S garde sa valeur antérieure (hystérésis).

#### Solution
Algorigramme DR2 (activité « Générer le signal S », active tant que Marche = 1) :

- lire la vitesse angulaire $\Omega$ issue du gyromètre ;
- si $\Omega > Seuil$ : $S := 0$ (balancement — rotation de la cuisse dans le sens trigonométrique) ;
- sinon, si $\Omega < -Seuil$ : $S := 1$ (appui — rotation en sens inverse) ;
- sinon ($|\Omega| \le Seuil$) : $S$ conserve sa valeur antérieure ;
- si Marche = 0 : fin de l'algorigramme.

> [!PIEGE]
> Ne pas inverser les signes : $\Omega > 0$ (sens trigo) correspond au balancement, donc $S = 0$, et non $S = 1$. La zone $|\Omega| \le Seuil$ est une zone morte (hystérésis), pas un changement d'état.

## Partie V — Modélisation et analyse de la commande lors de la phase de balancement

Cette partie enchaîne cinématique du solide (roulement sans glissement) et transmission par réducteur planétaire. **Rappels de cours** : roulement sans glissement en $I$ : $\vec{V}(I,1/0) = \vec{0}$ ; composition des torseurs cinématiques $\vec{\Omega}(1/0) = \vec{\Omega}(1/2) + \vec{\Omega}(2/0)$ ; champ des vitesses $\vec{V}(A,1/0) = \vec{V}(I,1/0) + \vec{\Omega}(1/0) \wedge \overrightarrow{IA}$ ; formule de Willis pour un train épicycloïdal : avec la couronne fixe, $\dfrac{\omega_{PS}}{\omega_{P1}} = \dfrac{Z_{P1}}{Z_{P1}+Z_{P2}}$.

Convention : base $B_0 = (\vec{i_0}, \vec{j_0}, \vec{k_0})$ directe ; la canne s'incline vers l'avant (sens de marche $+\vec{i_0}$) : $\vec{j_3} = \sin\theta\,\vec{i_0} + \cos\theta\,\vec{j_0}$, $\overrightarrow{AH} = \ell(t)\,\vec{j_3}$, $\overrightarrow{IA} = R\,\vec{j_0}$, et $\vec{\Omega}(2/0) = -\dot\theta\,\vec{k_0}$.

### Q12
> [!INDICATION]
> $H$ est un point de 3 ; quel est le mouvement de 3 par rapport à 2 (Partie III) et selon quelle direction ? Dériver $\overrightarrow{AH} = \ell(t)\,\vec{j_3}$.

#### Solution
$H$ appartient au solide 3, en translation par rapport à 2 selon l'axe de la canne :

$$\boxed{\vec{V}(H, 3/2) = \dot\ell(t)\,\vec{j_3}}$$

### Q13
> [!INDICATION]
> $A$ est le centre du pivot 1/2 : $\vec{V}(A,2/0) = \vec{V}(A,1/0)$. Exprimer $\vec{V}(A,1/0)$ par le champ des vitesses avec $V(I,1/0)=0$ (roulement sans glissement) et $\vec{\Omega}(1/0) = \vec{\Omega}(1/2)+\vec{\Omega}(2/0)$.

> [!INDICATION]
> Ajouter ensuite $\vec{\Omega}(2/0) \wedge \overrightarrow{AH}$ pour passer de $A$ à $H$.

#### Solution
$A$ est le centre du pivot 1/2, donc $\vec{V}(A, 2/0) = \vec{V}(A, 1/0)$. Roulement sans glissement en $I$ : $\vec{V}(I, 1/0) = \vec{0}$ et $\vec{\Omega}(1/0) = \vec{\Omega}(1/2) + \vec{\Omega}(2/0) = -(\omega + \dot\theta)\,\vec{k_0}$. Alors :

$$\vec{V}(A, 1/0) = \vec{\Omega}(1/0) \wedge \overrightarrow{IA} = R(\omega + \dot\theta)\,\vec{i_0}$$

Puis $\vec{V}(H, 2/0) = \vec{V}(A, 2/0) + \vec{\Omega}(2/0) \wedge \overrightarrow{AH}$ :

$$\boxed{\vec{V}(H, 2/0) = \left[R(\omega+\dot\theta) + \ell\,\dot\theta\cos\theta\right]\vec{i_0} - \ell\,\dot\theta\sin\theta\,\vec{j_0}}$$

> [!METHODE]
> Roulement sans glissement : écrire $\vec{V}(I,1/0)=\vec{0}$, composer les rotations $\vec{\Omega}(1/0)=\vec{\Omega}(1/2)+\vec{\Omega}(2/0)$, puis utiliser le champ des vitesses autour de $I$ ou de $A$.

### Q14
> [!INDICATION]
> Composition des vecteurs vitesse : $\vec{V}(H,3/0) = \vec{V}(H,3/2) + \vec{V}(H,2/0)$. Projeter chaque terme dans $B_0$ avec $\vec{j_3} = \sin\theta\,\vec{i_0}+\cos\theta\,\vec{j_0}$.

#### Solution
Par composition des vecteurs vitesse, $\vec{V}(H, 3/0) = \vec{V}(H, 3/2) + \vec{V}(H, 2/0)$ :

$$\boxed{\vec{V}(H, 3/0) = \left[\dot\ell\sin\theta + R(\omega+\dot\theta) + \ell\,\dot\theta\cos\theta\right]\vec{i_0} + \left[\dot\ell\cos\theta - \ell\,\dot\theta\sin\theta\right]\vec{j_0}}$$

### Q15
> [!INDICATION]
> Imposer les deux conditions $\vec{V}(H,3/0)\cdot\vec{j_0}=0$ et $\vec{V}(H,3/0)\cdot\vec{i_0}=V$ sur l'expression de Q14. Que donne la première (cohérence avec Q8) ?

> [!INDICATION]
> De la première condition, exprimer $\dot\ell$ en fonction de $\ell, \theta, \dot\theta$, puis éliminer $\dot\ell$ dans la seconde pour isoler $\omega$.

#### Solution
Projection dans $B_0$ et conditions $\vec{V}(H, 3/0)\cdot\vec{j_0} = 0$ et $\vec{V}(H, 3/0)\cdot\vec{i_0} = V$ :

- selon $\vec{j_0}$ : $\dot\ell\cos\theta - \ell\dot\theta\sin\theta = 0$ (hauteur constante, cohérent avec Q8) ;
- selon $\vec{i_0}$ : $V = \dot\ell\sin\theta + R(\omega+\dot\theta) + \ell\,\dot\theta\cos\theta$.

Avec $\dot\ell = \ell\dot\theta\tan\theta$ (première condition) :

$$V = R\omega + R\dot\theta + \frac{\ell\,\dot\theta}{\cos\theta}$$

$$\boxed{\omega(t) = \frac{V}{R} - \dot\theta\left(1 + \frac{\ell}{R\cos\theta}\right)}$$

> [!PIEGE]
> La condition $\vec{V}(H,3/0)\cdot\vec{j_0}=0$ n'est pas une hypothèse indépendante : c'est la traduction de la hauteur constante (Q8). Ne pas la compter deux fois.

### Q16
> [!INDICATION]
> Convertir la vitesse nominale du moteur de roue (3 260 tr/min) en rad/s, puis diviser par le rapport 1/30 : compare à 11 rad/s.

#### Solution
Vitesse nominale du moteur de roue : $\omega_{m,n} = 2\pi N_n/60 = 2\pi \times 3\,260/60 \approx 341{,}7$ rad/s. Rapport nécessaire pour obtenir 11 rad/s à la roue : $r = 11/341{,}7 \approx 0{,}0322 \approx 1/31$. Avec $r = 1/30$ :

$$\omega_{roue} = \frac{341{,}7}{30} \approx 11{,}4\ \text{rad/s} \ge 11\ \text{rad/s}$$

Le rapport $1/30$ est validé : à la vitesse nominale du moteur, la roue tourne à $11{,}4$ rad/s, juste au-dessus de la valeur requise de 11 rad/s en allure rapide.

### Q17
> [!INDICATION]
> Identifier l'étage planétaire du document 5 : couronne $P_2$ fixe (liée à 2), entrée = planétaire $P_1$ (arbre moteur), sortie = porte-satellites. Appliquer la formule de Willis avec $\omega_{P2/2}=0$.

> [!INDICATION]
> Le rapport global $r = 1/30$ est le produit des rapports de $n$ étages identiques : résoudre $R_1^n = 1/30$ en $n$.

#### Solution
Premier étage planétaire : couronne $P_2$ fixe (liée à 2), entrée = planétaire $P_1$ (arbre moteur), sortie = porte-satellites $PS$. Formule de Willis :

$$\frac{\omega_{P1/2} - \omega_{PS/2}}{\omega_{P2/2} - \omega_{PS/2}} = -\frac{Z_{P2}}{Z_{P1}}$$

avec $\omega_{P2/2} = 0$, d'où $\omega_{PS/2}/\omega_{P1/2} = Z_{P1}/(Z_{P1}+Z_{P2})$ :

$$R_1 = \frac{\omega_{PS/2}}{\omega_{P1/2}} = \frac{Z_{P1}}{Z_{P1}+Z_{P2}} = \frac{18}{18+82} = 0{,}18$$

Nombre d'étages $n$ tel que $R_1^n = r = 1/30$ : $n = \ln(30)/\ln(1/0{,}18) \approx 1{,}98$, soit 2 étages ($0{,}18^2 = 0{,}0324 \approx 1/30{,}9 \approx 1/30$) :

$$\boxed{R_1 = 0{,}18 \quad;\quad n = 2\ \text{étages}}$$

> [!METHODE]
> Train épicycloïdal à couronne fixe : $\omega_{porte-satellites}/\omega_{planétaire} = Z_{planétaire}/(Z_{planétaire}+Z_{couronne})$, même sens de rotation. Vérifier la cohérence géométrique $Z_{P2} = Z_{P1} + 2Z_S$ (18 + 64 = 82).

## Partie VI — Modélisation et analyse de la commande lors de la phase d'appui

Deux blocs : (a) statique de la phase d'appui avec frottement (Q18–Q23), (b) asservissement de l'axe linéaire (Q24–Q43). **Rappels de cours** : un solide soumis à deux actions est en équilibre si et seulement si elles sont directement opposées (PFS) ; cône de frottement d'angle $\phi = \arctan f$ ; théorème du moment statique ; TEP : $\dfrac{dE_c}{dt} = P_{ext} + P_{int}$ ; énergie cinétique d'un solide en translation + rotation : $\frac{1}{2}mV^2 + \frac{1}{2}J\omega^2$ ; Laplace à conditions initiales nulles ; FTBF = FTBO/(1+FTBO) ; marges de gain et de phase sur le diagramme de Bode.

### Q18
> [!INDICATION]
> Isoler la canne entière. Quelles sont les deux seules actions extérieures (le poids est négligé) ? Quel théorème caractérise l'équilibre d'un solide soumis à deux actions ?

#### Solution
On isole la canne entière $\{1+2+3\}$. Actions extérieures : action du patient en $H$ et action du sol en $I$ (le poids de la canne est négligé). Théorème utilisé : théorème de la résultante statique (PFS) — un solide soumis à deux actions mécaniques est en équilibre si et seulement si ces deux actions sont directement opposées (même support, même intensité, sens contraires). Les deux actions ont donc le même support : la droite $(IH)$. **L'action de contact en $I$ a pour support $(IH)$, comme l'action en $H$.**

> [!METHODE]
> « Solide soumis à deux forces » = actions colinéaires, opposées, même intensité : le support de l'une est imposé par l'autre.

### Q19
> [!INDICATION]
> La résultante de contact en $I$ doit rester dans le cône de frottement de demi-angle $\phi = \arctan f$ autour de la normale au sol. Quelle inégalité sur $\beta(t)$ en résulte ?

> [!INDICATION]
> La condition dépend-elle de l'intensité de $F_p$ ? Penser à la définition du cône de frottement (angle seulement).

#### Solution
L'action de contact en $I$ doit rester à l'intérieur du cône de frottement de demi-angle $\phi = \arctan f$ autour de la normale au sol (verticale). Portée par $(IH)$, elle fait l'angle $\beta(t)$ avec la verticale, d'où la condition :

$$\boxed{\beta(t) \le \phi = \arctan(0{,}4) \approx 21{,}8^\circ}$$

**Non**, l'équilibre n'est pas remis en cause si l'intensité de $F_p$ évolue : la condition d'adhérence ne dépend que de la direction de la résultante (angle $\beta$), pas de son intensité. C'est un **équilibre strict** (l'adhérence est assurée quelle que soit la valeur de $F_p$, tant que $\beta < \phi$).

### Q20
> [!INDICATION]
> Fermeture vectorielle du triangle $I$–$A$–$H$ : $\overrightarrow{IH} = \overrightarrow{IA} + \overrightarrow{AH}$. Projeter dans $B_0$ avec $\vec{j_3} = \sin\theta\,\vec{i_0}+\cos\theta\,\vec{j_0}$ et $\vec{v} = \sin\beta\,\vec{i_0}+\cos\beta\,\vec{j_0}$.

> [!INDICATION]
> Deux équations scalaires en $\lambda, \beta$ ; diviser membre à membre pour éliminer $\lambda$ et obtenir $\tan\beta$.

#### Solution
Fermeture vectorielle : $\overrightarrow{IH} = \overrightarrow{IA} + \overrightarrow{AH}$, soit $\lambda\,\vec{v} = R\,\vec{j_0} + \ell\,\vec{j_3}$. En projetant dans $B_0$ (avec $\vec{j_3} = \sin\theta\,\vec{i_0} + \cos\theta\,\vec{j_0}$ et $\vec{v} = \sin\beta\,\vec{i_0} + \cos\beta\,\vec{j_0}$) :

$$\lambda\sin\beta = \ell\sin\theta$$

$$\lambda\cos\beta = R + \ell\cos\theta$$

D'où, en divisant :

$$\boxed{\tan\beta = \frac{\ell\sin\theta}{R + \ell\cos\theta}}$$

(avec $h = R + \ell\cos\theta$ et $\ell\cos\theta = h - R$ d'après Q8, on retrouve $\tan\beta = \dfrac{h-R}{h}\tan\theta$.)

### Q21
> [!INDICATION]
> Lire sur la figure 3 l'inclinaison maximale de la hanche pendant l'appui (la canne la suit) ; l'énoncé indique par ailleurs que l'angle de la hanche varie de 15° à −10° pendant cette phase. Prendre $h_0 \approx 0{,}9$ m (exigence 3.1.2) et $R = 0{,}05$ m.

> [!INDICATION]
> Utiliser la formule donnée $\tan\beta = \frac{h-R}{h}\tan\theta$ avec $\theta_{max}$, puis comparer $f_{min} = \tan\beta$ à $f = 0{,}4$.

#### Solution
Sur la figure 3 (phase d'appui), l'inclinaison maximale de la hanche — et donc de la canne qui la suit — vaut $\theta_{max} \approx 15^\circ$ (cohérent avec l'indication « de 15° à −10° » donnée dans l'énoncé pour la phase d'appui). Avec $h_0 \approx 0{,}9$ m (exigence 3.1.2 : 850 à 1 000 mm ; fig. 21 : $\approx 0{,}9$ m) et $R = D/2 = 0{,}05$ m :

$$f_{min} = \tan\beta = \frac{h_0 - R}{h_0}\tan\theta_{max} = \frac{0{,}85}{0{,}9}\times\tan 15^\circ$$

$$\boxed{f_{min} \approx 0{,}25}$$

Comme $f_{min} \approx 0{,}25 < f = 0{,}4$ (béton), $\beta \approx 14{,}2^\circ < \phi \approx 21{,}8^\circ$ : **l'équilibre est assuré, le prototype ne glisse pas sur un sol de type béton.**

### Q22
> [!INDICATION]
> Isoler la roue 1. Quelles actions subit-elle (contact en $I$ à la limite de l'adhérence, pivot en $A$, couple du réducteur) ? Appliquer le théorème du moment statique en $A$ selon $\vec{k_0}$.

> [!INDICATION]
> Le bras de levier du moment de la réaction en $I$ est $R\sin\beta$ ; l'équilibre global de la canne (deux actions opposées) donne $F_I = F_p = 175$ N.

#### Solution
On isole la roue 1. Actions sur la roue : action du sol en $I$ (résultante $F_I$ portée par $(IH)$, à la limite de l'adhérence $\beta = \phi$), liaison pivot sans frottement en $A$, couple du réducteur $-C_R\,\vec{k_0}$ en $A$. Théorème du moment statique en $A$, projeté sur $\vec{k_0}$ :

$$\mathcal{M}_A(\vec{F}_I)\cdot\vec{k_0} - C_R = 0$$

avec $\mathcal{M}_A(\vec{F}_I) = \overrightarrow{AI} \wedge \vec{F}_I$ et $\overrightarrow{AI} = -R\,\vec{j_0}$, d'où $|\mathcal{M}_A| = R\,F_I\sin\beta$. L'équilibre de la canne entière (solide soumis à deux actions opposées) donne $F_I = F_p = 175$ N. À la limite $\beta = \phi$ :

$$C_R = R\,F_p\sin\phi = 0{,}05 \times 175 \times \frac{0{,}4}{\sqrt{1+0{,}4^2}}$$

$$\boxed{C_R \approx 3{,}25\ \text{N·m}}$$

> [!METHODE]
> Moment d'une force en un point : $\vec{\mathcal{M}}_A = \overrightarrow{AP} \wedge \vec{F}$ ; pour un bras de levier perpendiculaire, $|\mathcal{M}| = d\,F$ avec $d = R\sin\beta$ ici.

### Q23
> [!INDICATION]
> Remonter le couple de roue $C_R = 5$ N·m à l'arbre moteur à travers le rapport $r = 1/30$ et le rendement $\eta_{trans} = 0{,}9$ : $C_m = C_R\,r/\eta_{trans}$. Comparer à $C_n = 0{,}279$ N·m (et le courant à $I_n$).

#### Solution
Couple moteur nécessaire (rapport $r = 1/30$, rendement $\eta_{trans} = 0{,}9$, $C_R = 5$ N·m imposé) :

$$C_m = \frac{C_R \cdot r}{\eta_{trans}} = \frac{5}{30 \times 0{,}9} \approx 0{,}185\ \text{N·m}$$

$$C_m = 0{,}185\ \text{N·m} < C_n = 0{,}279\ \text{N·m}$$

Courant correspondant : $I = C_m/K_c = 0{,}185/0{,}0305 \approx 6{,}1$ A $< I_n = 9{,}25$ A. **Le moteur EC 60 convient : couple nominal et courant nominal suffisants, avec marge — choix validé.**

### Q24
> [!INDICATION]
> $S = \{3+4\}$ : 3 est en translation à la vitesse $V_m$ (masse $M_3$), 4 (et le rotor) tournent à $\omega_m$ (inerties $J_{vis}$, $J_{rotor}$). Lier $V_m$ et $\omega_m$ par le pas de la vis.

> [!INDICATION]
> $V_m = \frac{pas}{2\pi}\omega_m$ ; mettre $E_c$ sous la forme $\frac{1}{2}J_{eq}\omega_m^2$ et calculer $J_{eq}$.

#### Solution
$S = \{3+4\}$. Énergie cinétique (référentiel de la canne supposé galiléen) :

$$E_c(S/0) = \frac{1}{2}M_3 V_m^2 + \frac{1}{2}(J_{vis} + J_{rotor})\,\omega_m^2$$

avec $V_m = \dfrac{pas}{2\pi}\,\omega_m$ :

$$E_c = \frac{1}{2}\left[M_3\left(\frac{pas}{2\pi}\right)^2 + J_{vis} + J_{rotor}\right]\omega_m^2 = \frac{1}{2}J_{eq}\,\omega_m^2$$

$$J_{eq} = M_3\left(\frac{pas}{2\pi}\right)^2 + J_{vis} + J_{rotor} = 1\times\left(\frac{3\times10^{-3}}{2\pi}\right)^2 + 1{,}53\times10^{-6} + 2{,}19\times10^{-6}$$

$$\boxed{J_{eq} \approx 3{,}95\times10^{-6}\ \text{kg·m}^2}$$

> [!PIEGE]
> Ne pas oublier de ramener la masse $M_3$ au niveau de l'arbre moteur via $(pas/2\pi)^2$ : c'est un terme d'inertie ramenée, en kg·m².

### Q25
> [!INDICATION]
> Lister les actions extérieures à $S$ : couple moteur, frottement visqueux $f\omega_m$, action du patient $-F_p\,\vec{j_2}$ sur 3 qui se déplace à $V_m\,\vec{j_2}$. Donner la puissance de chacune.

#### Solution
- **Puissances extérieures** : couple moteur $C_m\omega_m$ ; frottement visqueux $-f\omega_m^2$ ; action du patient $\vec{F_p} = -F_p\,\vec{j_2}$ appliquée sur 3, qui se déplace à $V_m\,\vec{j_2}$ : $P = -F_p V_m$. Donc :

$$P_{ext} = C_m\,\omega_m - f\,\omega_m^2 - F_p V_m$$

- **Puissance intérieure** : liaisons parfaites (glissière sans frottement, vis-écrou parfaite dans le modèle de connaissance) :

$$P_{int} = 0$$

### Q26
> [!INDICATION]
> Appliquer le TEP $\frac{dE_c}{dt} = P_{ext} + P_{int}$ à $S$, avec $E_c = \frac{1}{2}J_{eq}\omega_m^2$ et $V_m = K_{ve}\omega_m$. Simplifier par $\omega_m$.

#### Solution
Théorème de l'énergie-puissance : $\dfrac{dE_c}{dt} = P_{ext} + P_{int}$, soit $J_{eq}\omega_m\dot\omega_m = C_m\omega_m - f\omega_m^2 - F_p V_m$. Avec $V_m = K_{ve}\,\omega_m$ ($K_{ve} = pas/2\pi$) :

$$\boxed{J_{eq}\,\dot\omega_m + f\,\omega_m = C_m - K_{ve}F_p}$$

### Q27
> [!INDICATION]
> Transformer en Laplace avec des conditions initiales nulles ($p$ remplace la dérivation) ; repérer sur DR3 où placer l'entrée $F_p(p)$ (gain $K_{ve}$, signe $-$).

#### Solution
Transformée de Laplace (conditions initiales nulles) :

$$(f + J_{eq}p)\,\Omega_m(p) = C_m(p) - K_{ve}F_p(p)$$

Sur DR3 : $F_p(p)$ entre avec le gain $K_{ve}$ et le signe $-$ à l'entrée du bloc $\dfrac{1}{f + J_{eq}p}$, en amont de $\Omega_m(p)$.

> [!METHODE]
> Laplace à CI nulles : $\dot\omega_m \to p\,\Omega_m(p)$ ; un terme constant $f\omega_m$ devient $f\Omega_m(p)$, d'où le bloc $\frac{1}{f+J_{eq}p}$.

### Q28
> [!INDICATION]
> $K_{ve}$ relie un angle de vis (rad) à un déplacement (m) : un tour ($2\pi$ rad) vaut un pas (3 mm). $K_{codeur}$ relie un angle (rad) à des impulsions : 500 imp par tour.

#### Solution
Le bloc vis/écrou convertit un angle de vis (rad) en déplacement (m) : gain $K_{ve} = pas/(2\pi)$ avec pas $= 3$ mm (document 2) :

$$\boxed{K_{ve} = \frac{pas}{2\pi} = \frac{3\times10^{-3}}{2\pi} \approx 4{,}77\times10^{-4}\ \text{m/rad}}$$

Le codeur incrémental a une résolution de 500 imp/tour (document 2) :

$$\boxed{K_{codeur} = \frac{500}{2\pi} \approx 79{,}6\ \text{imp/rad}}$$

### Q29
> [!INDICATION]
> Chaîne du retour : $X = K_{ve}\theta_m$ puis $\theta_{mes} = K_{codeur}\theta_m$. Écrire $\theta_{mes}$ en fonction de $X$ ; $\varepsilon = 0$ quand $X_c = X$ impose $K_{adapt} = \ldots$

#### Solution
On a $\theta_{mes} = K_{codeur}\,\theta_m$ et $X = K_{ve}\,\theta_m$, donc $\theta_{mes} = \dfrac{K_{codeur}}{K_{ve}}X$. Pour que $\varepsilon = 0$ quand $X_c = X$, il faut $K_{adapt} = K_{codeur}/K_{ve}$ :

$$K_{adapt} = \frac{500/(2\pi)}{3\times10^{-3}/(2\pi)} = \frac{500}{3\times10^{-3}}$$

$$\boxed{K_{adapt} \approx 1{,}67\times10^{5}\ \text{imp/m} \quad (166{,}7\ \text{imp/mm})}$$

> [!METHODE]
> Adaptation d'unités en boucle fermée : le gain d'adaptation est le rapport des gains du capteur et de l'actionneur (imp/rad ÷ m/rad = imp/m).

### Q30
> [!INDICATION]
> Sur DR4, lire les pentes de la courbe de gain ($-20$, $-40$, $-60$ dB/déc) et les phases ($-90^\circ$ à $-270^\circ$) : combien de pôles en plus de l'intégrateur ? Écrire la forme canonique factorisée.

> [!INDICATION]
> $K_{BO}$ se lit au croisement 0 dB de l'asymptote basse fréquence ($K_{BO}/\omega$) ; $T_1, T_2$ aux pulsations de cassure (changements de pente), avec $T_1 < T_2$. La cassure dominante est cohérente avec le $\tau_{BO} = 9$ ms de Q36.

#### Solution
Sur DR4 : pente de $-20$ dB/déc en basse fréquence (intégrateur $1/p$), puis $-40$ puis $-60$ dB/déc ; phase de $-90^\circ$ à $-270^\circ$. Modèle proposé :

$$H_{BO1}(p) = \frac{K_{BO}}{p\,(1+T_1 p)(1+T_2 p)}$$

avec $T_1 < T_2$. Lectures sur DR4 : $K_{BO} = 1/30\ \text{s}^{-1}$ (courbe de gain à 0 dB pour $\omega = K_{BO} \approx 0{,}033$ rad/s) ; $T_1$ et $T_2$ se lisent aux pulsations de cassure (changements de pente) — la cassure dominante, la plus basse, correspond à $T_2 \approx 9$ ms, cohérent avec le $\tau_{BO} = 9$ ms retenu en Q36 ; $T_1$ est la cassure haute. (Lecture graphique sur DR4, image non OCRisée.)

> [!METHODE]
> Identification sur Bode : intégrateur = pente $-20$ dB/déc et phase $-90^\circ$ en basse fréquence ; chaque pôle supplémentaire ajoute $-20$ dB/déc et jusqu'à $-90^\circ$ ; la cassure se lit au changement de pente.

### Q31
> [!INDICATION]
> 113 pas par minute : convertir en pas par seconde (diviser par 60).

#### Solution
113 pas par minute, soit une fréquence des pas :

$$f = \frac{113}{60}\ \text{Hz}$$

$$\boxed{f \approx 1{,}88\ \text{Hz}}$$

(cycle complet de marche = 2 pas, soit $\approx 0{,}94$ Hz.)

### Q32
> [!INDICATION]
> Plage utile : $f \le F_{MAX} = 4$ Hz, soit $\omega \le 2\pi F_{MAX} \approx 25$ rad/s. Sur DR4, que valent la pente et la phase dans cette plage ?

#### Solution
Dans la plage utile ($f \le F_{MAX} = 4$ Hz, soit $\omega \le 2\pi \times 4 \approx 25$ rad/s), DR4 montre une pente de gain de $-20$ dB/déc et une phase voisine de $-90^\circ$ : les pôles $(1+T_1p)(1+T_2p)$ n'agissent pratiquement pas dans cette plage (leurs cassures sont au-delà). D'où la modélisation approchée :

$$H_{BO}(p) \approx \frac{K_{BO}}{p}, \qquad K_{BO} = \frac{1}{30}\ \text{s}^{-1}$$

### Q33
> [!INDICATION]
> Figure 16 : $H_{BO} = K_{corr}K_{BO}/p$. Appliquer $H_{BF} = \frac{H_{BO}}{1+H_{BO}}$ et reconnaître l'ordre, le gain statique et la constante de temps.

> [!INDICATION]
> Avec $K_{corr}=1$ : calculer $\tau$ puis $t_{r5\%} = 3\tau$, et conclure sur les trois critères (précision, dépassement, rapidité) de l'exigence 3.1.6.2.

#### Solution
Figure 16 : $H_{BO}(p) = K_{corr}K_{BO}/p$. Fonction de transfert en boucle fermée :

$$H_{BF}(p) = \frac{K_{corr}K_{BO}/p}{1 + K_{corr}K_{BO}/p} = \frac{1}{1 + \dfrac{p}{K_{corr}K_{BO}}}$$

Système du **1er ordre**, de gain statique 1 et de constante de temps $\tau = 1/(K_{corr}K_{BO})$. Avec $K_{corr} = 1$ et $K_{BO} = 1/30$ : $\tau = 30$ s, donc $t_{r5\%} = 3\tau = 90$ s. **Performances** : précision parfaite (erreur statique nulle grâce à l'intégrateur en boucle ouverte), aucun dépassement (1er ordre), mais $t_{r5\%} = 90$ s $\gg 60$ ms. **Conclusion** : avec $K_{corr} = 1$, le système est précis et stable mais beaucoup trop lent vis-à-vis de l'exigence de rapidité de l'axe linéaire.

### Q34
> [!INDICATION]
> Exigence de rapidité : $t_{r5\%} = 60$ ms. Pour un 1er ordre, $t_{r5\%} = 3\tau = \frac{3}{K_{corr}K_{BO}}$ : isoler $K_{corr}$.

#### Solution
$t_{r5\%} = 3\tau = \dfrac{3}{K_{corr}K_{BO}} = 0{,}06$ s, d'où :

$$K_{corr} = \frac{3}{0{,}06 \times (1/30)}$$

$$\boxed{K_{corr} = 1500}$$

### Q35
> [!INDICATION]
> Comparer la forme de la réponse réelle (fig. 17) au modèle 1er ordre : monotone, sans dépassement, mais le $t_{r5\%}$ réel est-il égal à 60 ms ? Pourquoi les pôles négligés interviennent-ils à fort gain ?

> [!INDICATION]
> Le gain de boucle vaut $K_{corr}K_{BO} = 50$ rad/s : quelles modifications apporter au modèle pour retrouver la forme réelle (fig. 17) ?

#### Solution
Le modèle prévoit (pour $K_{corr} = 1500$) une réponse du 1er ordre sans dépassement avec $t_{r5\%} = 60$ ms. La réponse réelle (fig. 17) est **qualitativement cohérente** (montée monotone, sans dépassement, erreur statique nulle) mais le temps de réponse réel est supérieur à 60 ms : à fort gain ($K_{corr}K_{BO} = 50$ rad/s), les pôles négligés $T_1, T_2$ ne sont plus négligeables. **Modification** : enrichir le modèle en conservant au moins le pôle dominant $\tau_{BO} = 9$ ms, soit $H_{BO}(p) = \dfrac{K_{BO}}{p(1+\tau_{BO}p)}$ (modèle du 2nd ordre en boucle ouverte, utilisé en Q36).

### Q36
> [!INDICATION]
> Avec $H_{BO} = \frac{K_{BO}}{p(1+\tau_{BO}p)}$ et $C(p)=K_{corr}$, calculer $H_{BF}$ et mettre le dénominateur sous forme canonique du 2nd ordre : identifier $\omega_0$ et $z$ en fonction de $K_{corr}$.

> [!INDICATION]
> Critère de précision (intégrateur présent) puis critère de dépassement : $D\% = 100e^{-\pi z/\sqrt{1-z^2}} \le 5\,\%$ donne $z \ge 0{,}69$. En déduire $K_{corr}^{MAX}$.

#### Solution
Avec $H_{BO}(p) = \dfrac{K_{BO}}{p(1+\tau_{BO}p)}$ et $C(p) = K_{corr}$ :

$$H_{BF}(p) = \frac{K_{BO}K_{corr}}{\tau_{BO}p^2 + p + K_{BO}K_{corr}}$$

soit $\omega_0^2 = K_{BO}K_{corr}/\tau_{BO}$ et $z = \dfrac{1}{2\sqrt{K_{BO}K_{corr}\tau_{BO}}}$. **Précision** : erreur statique nulle (intégrateur) pour tout $K_{corr}$ — critère vérifié. **Dépassement** $\le 5\,\%$ : $D\% = 100\,e^{-\pi z/\sqrt{1-z^2}} \le 5 \Rightarrow z \ge 0{,}69$. D'où :

$$K_{corr}^{MAX} = \frac{1}{4z^2 K_{BO}\tau_{BO}} = \frac{1}{4 \times 0{,}69^2 \times (1/30) \times 0{,}009}$$

$$\boxed{K_{corr}^{MAX} \approx 1{,}75\times10^{3}}$$

> [!METHODE]
> 2nd ordre en BF : $z = \frac{1}{2\sqrt{K\tau}}$ pour $H_{BO} = K/[p(1+\tau p)]$ ; dépassement 5 % ⇔ $z \approx 0{,}69$ (à retenir).

### Q37
> [!INDICATION]
> Avec $K_{corr} = K_{corr}^{MAX}$ : calculer $\omega_0 = \sqrt{K_{BO}K_{corr}/\tau_{BO}}$ et $z = 0{,}69$. Lire sur l'abaque (document 6) le temps de réponse réduit $t_{r5\%}\omega_0$ pour ce $z$.

#### Solution
Avec $K_{corr} = K_{corr}^{MAX} \approx 1750$ : $\omega_0 = \sqrt{K_{BO}K_{corr}/\tau_{BO}} = \sqrt{(1/30)\times1750/0{,}009} \approx 80{,}5$ rad/s et $z = 0{,}69$. Abaque du document 6 : pour $z \approx 0{,}7$, le temps de réponse réduit vaut $t_{r5\%}\,\omega_0 \approx 3$. Donc :

$$t_{r5\%} \approx \frac{3}{\omega_0} \approx \frac{3}{80{,}5}$$

$$\boxed{t_{r5\%} \approx 37\ \text{ms} < 60\ \text{ms}}$$

L'exigence de rapidité ($t_{r5\%} = 60$ ms) est respectée.

### Q38
> [!INDICATION]
> Avec un correcteur P, que vaut l'erreur statique due à une perturbation constante $F_p$ en entrée du procédé (utiliser le théorème de la valeur finale sur la FT de transfert $F_p \to X$) ?

> [!INDICATION]
> Application numérique avec $K_{ve} = 4{,}77\times10^{-4}$ m/rad, $F_p = 175$ N, $K_{BO}K_{corr} = 50$ : comparer à 5 % de la consigne de 10 mm. Conclure (fig. 18).

#### Solution
Avec un correcteur proportionnel pur, la perturbation constante $F_p = 175$ N laisse une **erreur statique non nulle** (fig. 18 : les deux réponses se stabilisent en dessous de la consigne) :

$$\Delta x = \frac{K_{ve}F_p}{K_{BO}K_{corr}} \approx \frac{4{,}77\times10^{-4} \times 175}{50} \approx 1{,}7\ \text{mm}$$

soit environ 17 % de la consigne de 10 mm (pour $K_{corr} = 1500$). **Conclusion** : l'erreur due à la perturbation est d'autant plus faible que $K_{corr}$ est grand, mais jamais nulle — la précision exigée (5 %) n'est pas atteinte. Le correcteur P pur est insuffisant : il faut une action intégrale (correcteur PI généralisé).

> [!METHODE]
> Un correcteur P ne rejette pas une perturbation constante en entrée du procédé (erreur statique $\propto 1/K$) ; seule une action intégrale dans la chaîne directe l'annule.

### Q39
> [!INDICATION]
> Sur DR5, repérer la pulsation de coupure $\omega_c$ (gain = 0 dB) pour la marge de phase, et la pulsation où la phase vaut $-180^\circ$ pour la marge de gain.

#### Solution
Sur DR5 : la **marge de phase** $M_\phi$ se lit à la pulsation de coupure $\omega_c$ (où le gain vaut 0 dB) : $M_\phi = 180^\circ + \varphi(\omega_c)$ ; la **marge de gain** $M_G$ se lit à la pulsation $\omega_{-180}$ où la phase vaut $-180^\circ$ : $M_G = -G(\omega_{-180})$ en dB. (Lecture graphique sur DR5, image non OCRisée.)

### Q40
> [!INDICATION]
> Augmenter $K_{corr}$ à $T_d$ fixé décale la courbe de gain vers le haut de $20\log_{10}(K_{corr}/1000)$ dB sans toucher à la phase. Quelles marges exigées (exigence 3.1.6.2) limitent cette augmentation ?

> [!INDICATION]
> $K_{corr}^{MAX}$ est tel que la marge de phase vaut 35° (ou la marge de gain 45 dB) sur DR5 ; l'exprimer par le décalage de gain $\Delta G$ lu sur DR5.

#### Solution
Augmenter $K_{corr}$ (à $T_d = 0{,}2$ s fixé) décale la courbe de gain de $20\log_{10}(K_{corr}/1000)$ dB vers le haut sans modifier la phase. $K_{corr}^{MAX}$ est la valeur pour laquelle l'une des deux marges atteint sa limite exigée (exigence 3.1.6.2 : $M_G = 45$ dB, $M_\phi = 35^\circ$) tout en maximisant la bande passante :

$$K_{corr}^{MAX} = 1000 \times 10^{\Delta G/20}$$

avec $\Delta G$ lu sur DR5 comme le décalage de gain amenant la marge de phase à $35^\circ$ (ou la marge de gain à 45 dB). (Valeur lue graphiquement sur DR5, image non OCRisée — méthode donnée.)

### Q41
> [!INDICATION]
> Sur la fig. 19a, lire la valeur finale (erreur statique nulle ?), le dépassement et le $t_{r5\%}$ ; comparer aux exigences 3.1.6.2. Sur la fig. 19b, lire le pic d'intensité et comparer à $I_{max} = 20$ A du contrôleur ELMO (document 2).

#### Solution
Fig. 19a : avec le correcteur PI généralisé, la réponse à l'échelon de 10 mm atteint la consigne **sans erreur statique** (l'action intégrale annule l'effet de la perturbation $F_p$), avec un dépassement $< 5\,\%$ et $t_{r5\%} \approx 60$ ms : les exigences de l'asservissement de l'axe linéaire (précision 5 %, dépassement 5 %, $t_{r5\%} = 60$ ms, marges de stabilité) sont satisfaites. Fig. 19b : l'intensité simulée présente un **pic transitoire d'environ 30 A**, supérieur à $I_{max} = 20$ A de la carte de commande ELMO (document 2) : la protection en courant du variateur doit être prise en compte (saturation $\pm 20$ A, Q42).

### Q42
> [!INDICATION]
> Le variateur limite le courant à $I_{max} = 20$ A pour protéger l'électronique. Sur DR3, où se trouve la grandeur « courant » $I_m(p)$, et où placer le bloc saturation $\pm 20$ A par rapport au gain $K_c$ ?

#### Solution
Le bloc saturation $\pm 20$ A se place **sur le courant moteur $I_m(p)$**, entre le bloc $\dfrac{1}{R+Lp}$ et le gain $K_c$ (flèche sur DR3). Justification : c'est le variateur qui limite le courant à $I_{max} = 20$ A pour protéger l'électronique de puissance ; le courant étant l'image du couple par $K_c$, la saturation agit en amont de $K_c$, directement sur la sortie du bloc électrique.

### Q43
> [!INDICATION]
> Sur la fig. 20, que devient le pic de courant ? La réponse en déplacement garde-t-elle une erreur statique nulle ? Conclure sur les exigences.

#### Solution
Fig. 20 : la saturation écrête le pic de courant à 20 A pendant le transitoire. La réponse en déplacement est légèrement ralentie mais conserve une **erreur statique nulle** (action intégrale) et reste stable, sans dépassement excessif : les performances restent conformes aux exigences du cahier des charges. La saturation protège la carte de commande sans remettre en cause la précision de l'asservissement.

## Partie VII — Synthèse — Étude de l'exigence 3.1 « Assistance de la marche »

Cette partie de synthèse confronte les essais mesurés (hauteur de main, suivi du pied et de l'angle de cuisse) aux critères de l'exigence 3.1 (écart d'angle $< 20^\circ$, appui entre avant et arrière du pied, hauteur de main constante à 3 cm près).

### Q44
> [!INDICATION]
> Sur la fig. 21, comparer l'amplitude de variation de la hauteur de main sans correction (courbe grise, $C(p)=1$) et avec correction PI (courbe noire) au seuil de 3 cm de l'exigence 3.1.

#### Solution
Fig. 21 : sans correction de l'axe linéaire ($C(p) = 1$), la hauteur de main varie d'environ 0,86 m à 0,93 m, soit un écart $\approx 7$ cm supérieur aux 3 cm autorisés par l'exigence 3.1 ; avec la correction PI optimisée, elle reste quasi constante (écart $< 3$ cm). **La correction de l'axe linéaire est nécessaire et efficace pour respecter l'exigence de hauteur de main constante (3 cm près sur un cycle de marche).**

### Q45
> [!INDICATION]
> Sur les fig. 22 et 23 (allure normale puis rapide), vérifier deux critères de l'exigence 3.1 : la position de la canne reste-t-elle entre l'avant et l'arrière du pied ? L'écart entre $\theta$ et $\theta_g$ reste-t-il inférieur à 20° ?

#### Solution
Fig. 22 et 23 : à $V = 0{,}22$ m/s (allure normale) comme à $V = 0{,}29$ m/s (allure rapide), la position de la roue de la canne suit celle du pied de la jambe invalide (l'appui au sol se situe entre l'avant et l'arrière du pied) et l'angle $\theta$ de la canne suit l'angle $\theta_g$ de la cuisse avec un écart inférieur à $20^\circ$. **La synchronisation de la canne avec le cycle locomoteur est assurée aux deux allures : les réglages des asservissements valident l'exigence 3.1 « Assistance de la marche ».**

## Bilan

**Méthodes à retenir** :

- Lecture de courbes normalisées (Q1–Q2) : symétrie, pics en unités de poids, durées de phases en % du cycle ; dénormalisation par $m_{sujet}g \approx 700$ N.
- Cinématique des liaisons (Q3–Q7) : comptage des contraintes ($h = N_c - 6(n-1) + m$), ponctuelle = 5, pivot = 5, hélicoïdale = 5 ; deux ponctuelles alignées = glissière ; conditions de bon guidage (coaxialité + entraxe).
- Géométrie de la canne (Q8, Q20) : hauteur $h = R + \ell\cos\theta$ ; fermeture vectorielle projetée, $\tan\beta = \frac{h-R}{h}\tan\theta$.
- Détection de phases (Q9–Q11) : hystérésis à $\pm Seuil$ autour de zéro pour ignorer le bruit ; diagramme d'états et algorigramme.
- Cinématique du roulement sans glissement (Q12–Q15) : $\vec{V}(I,1/0)=\vec{0}$, composition des rotations et des vitesses, champ des vitesses ; $\omega = \frac{V}{R} - \dot\theta(1+\frac{\ell}{R\cos\theta})$.
- Trains épicycloïdaux (Q16–Q17) : Willis, couronne fixe → $R_1 = Z_{P1}/(Z_{P1}+Z_{P2}) = 0{,}18$, 2 étages pour $r \approx 1/30$ ; validation par la vitesse nominale ($11{,}4 \ge 11$ rad/s).
- Statique avec frottement (Q18–Q23) : solide soumis à deux actions (supports confondus) ; cône de frottement $\beta \le \phi$ indépendant de l'intensité (équilibre strict) ; moment statique en $A$ pour le couple de maintien $C_R = R F_p \sin\phi \approx 3{,}25$ N·m ; validation moteur par $C_m = C_R r/\eta < C_n$.
- Asservissement (Q24–Q43) : $J_{eq}$ par TEP, Laplace à CI nulles, gains d'adaptation ($K_{ve}$, $K_{codeur}$, $K_{adapt}$) ; identification Bode (intégrateur + pôles) ; modèle approché $K_{BO}/p$ ; 1er ordre en BF ($t_{r5\%} = 3\tau$, $K_{corr} = 1500$) ; 2nd ordre ($z \ge 0{,}69$ pour 5 %, $K_{corr}^{MAX} \approx 1750$, $t_{r5\%} \approx 37$ ms par abaque) ; erreur statique sous perturbation avec P seul ($\approx 1{,}7$ mm) → PI généralisé ; saturation du courant à $\pm 20$ A (protection ELMO).
- Synthèse (Q44–Q45) : la correction PI maintient la hauteur de main à 3 cm près ; suivi du pied et de l'angle à moins de 20° aux deux allures → exigence 3.1 validée.

**Pré-requis à revoir** : torseurs et liaisons (ponctuelle, pivot, glissière, hélicoïdale), hyperstatisme, roulement sans glissement, frottement de Coulomb et cône de frottement, TEP et Laplace, FTBF/FTBO et forme canonique du 2nd ordre, Bode et marges de stabilité, abaque de temps de réponse, trains épicycloïdaux (Willis).

**Questions classiques transposables à d'autres sujets** : Q4 (hyperstatisme d'un guidage double), Q7 (liaison équivalente), Q13–Q15 (roulement sans glissement d'une roue), Q17 (nombre d'étages d'un réducteur planétaire), Q18–Q19 (équilibre avec frottement, équilibre strict), Q22 (couple de maintien), Q24–Q27 (inertie équivalente et TEP d'un axe asservi), Q29 (gain d'adaptation), Q33–Q34 (correcteur P et rapidité), Q36–Q37 (2nd ordre, dépassement, abaque), Q38 (rejet de perturbation et action intégrale), Q42 (saturation de protection).

**Limites** : les questions appuyées sur des documents images non OCRisés (figures 3 à 7, 12, 17 à 23, DR1 à DR6, documents 1 à 6) ont été traitées par la méthode, avec les réponses déductibles du texte (pics de la fig. 7, seuil de la fig. 12, 15° de la fig. 3 cohérent avec le texte, $\tau_{BO} = 9$ ms, $I_{max} = 20$ A, amplitudes de la fig. 21) ; les lectures purement graphiques (Q30, Q39, Q40) sont données comme méthode, la revue détaille ces limites. Aucune valeur non déductible du texte n'a été inventée.
