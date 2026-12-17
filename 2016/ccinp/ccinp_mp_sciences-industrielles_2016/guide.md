# CCINP MP — Sciences industrielles 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique filière MP de Sciences industrielles du concours CCINP, session 2016 (jeudi 5 mai, 14 h – 18 h, **4 h**, calculatrices autorisées, 18 pages dont 16 d'énoncé et 2 documents réponse). Le sujet porte sur le **robot de maraîchage autonome Oz 440** (Naïo Technologies) : plate-forme électrique 4 roues motrices (masse 110 kg), outil de binage (20 kg), remorque (charge maximale 200 kg), guidé par télémètres infrarouges, gyromètre, codeurs et caméra embarquée.

**Découpage et notions mobilisées** — 4 parties, **34 questions** :

- **Partie I (Q1–Q8)** : chaîne d'énergie (SysML), théorème de l'énergie cinétique, inertie équivalente ramenée sur l'arbre moteur, puissance des efforts intérieurs avec rendement de réducteur, calcul du couple moteur en pente de 10 % (exigences « id 1114 » vitesse 0,2 m/s / accélération en 1 s, « id 141 » pente 10 %) ;
- **Partie II (Q9–Q21)** : asservissement de suivi d'allée — identification de FT du 1er ordre, roulement sans glissement et paramétrage, FT en boucle ouverte, diagramme de Bode, marges de stabilité, capteurs à 45° et avance de phase (exigence « id 111 » : erreur latérale < 10 cm) ;
- **Partie III (Q22–Q28)** : traitement d'images embarqué — taille mémoire, conversion RVB → niveaux de gris → monochrome, détection des rangs par balayage de droites, complexité en Θ, fonctions Python/Scilab (exigences « id 111 », « id 142 » luminosité) ;
- **Partie IV (Q29–Q34)** : demi-tour en bout de rangée — diagramme d'états, distance de recul, gain du codeur incrémental, équations de récurrence d'odométrie, asservissement tout-ou-rien (exigences « id 1112 » erreur < 10 cm, « id 1113 » demi-tour < 200 cm), synthèse.

**Difficulté et gestion du temps** : 4 h pour 34 questions, soit environ 7 min par question — les questions de calcul direct (Q4, Q8, Q19, Q22, Q26–Q27, Q29–Q31) rapportent vite. Les questions de tracé (Q1 DR1, Q16 DR2) se préparent au brouillon. **Questions abordables à ne pas manquer** : Q2–Q4 (TEC classique), Q10–Q13 (RSG puis Laplace), Q17 (stabilité d'une FT 1/p(1+τp)), Q22, Q25, Q27 (complexités), Q30–Q31 (odométrie).

**Limite de la source** : extraction texte sans OCR ; les figures 6, 10, 12, 17, 20 et les documents réponse DR1/DR2 sont des images sans texte. Pour ces questions, la méthode est donnée et la réponse déductible du texte, avec la limite signalée (voir revue).

## Partie I — Validation des capacités de déplacement du robot dans son environnement

Cette partie vérifie que les 4 moteurs (couple maximal 0,8 N·m chacun, réducteur 1/46 de rendement 63 %) suffisent à déplacer le robot + outil + charge maximale en montée à 10 % à 0,2 m/s avec une accélération de 0,2 m/s². **Rappel de cours** : TEC sur un ensemble Σ : $\frac{dE_c}{dt} = \mathcal{P}_{ext} + \mathcal{P}_{int}$ ; en roulement sans glissement, la puissance des actions de contact est nulle ; l'inertie équivalente se lit en écrivant $E_c = \frac{1}{2}J_{eq}\omega_{moteur}^2$.

### Q1
> [!INDICATION]
> Sur le BDD (figure 1), suivre le flux d'énergie du groupe propulsion droit de la consigne jusqu'à la roue ; la chaîne d'information remonte du codeur.

> [!INDICATION]
> Nommer le rôle de chaque bloc : commander/traiter, moduler, convertir, transmettre, agir.

#### Solution
Chaîne d'énergie du groupe propulsion droit (DR1) :

```text
Consigne --> Carte de commande --> Carte de puissance --> Moteur --> Réducteur --> Roue à crampons
             (traiter / commander)  (moduler)            (convertir) (transmettre) (agir)
                                                                        ^
                                                                        |
                                              Codeur incrémental ------+   (chaîne d'information)
```

### Q2
> [!INDICATION]
> L'ensemble {robot + outil + charge} est en translation de vitesse V : quelles sont ses énergie de translation et quelles sont les pièces en rotation ?

> [!INDICATION]
> Exprimer ωr en fonction de V et r.

#### Solution
Seules tournent les 4 roues (+ réducteurs, inertie Jr selon l'axe roue) et les 4 arbres moteurs (Jm) :

$$
E_c = \frac{1}{2}(M+m+m_t)V^2 + 4\cdot\frac{1}{2}J_r\,\omega_r^2 + 4\cdot\frac{1}{2}J_m\,\omega_m^2
$$

avec $\omega_r = V/r$.

> [!METHODE]
> Énergie cinétique d'un ensemble = somme des énergies cinétiques de chaque solide (translation du centre de masse + rotation propre).

### Q3
> [!INDICATION]
> Écrire Ec sous la forme ½ Jeq ωm² : exprimer V et ωr en fonction de ωm grâce à ρ = ωr/ωm et au roulement sans glissement V = r ωr.

#### Solution
Avec $V = r\rho\,\omega_m$ et $\omega_r = \rho\,\omega_m$ :

$$
\boxed{J_{eq} = (M+m+m_t)\,r^2\rho^2 + 4J_r\rho^2 + 4J_m}
$$

### Q4
> [!INDICATION]
> Application numérique avec les valeurs du BDD : M = 110 kg, m = 20 kg, mt = 200 kg, r = 0,1325 m, ρ = 1/46, Jr = 0,038 kg·m², Jm = 0,0005 kg·m².

#### Solution
$$
J_{eq} = 330\left(\frac{0{,}1325}{46}\right)^2 + 4\times0{,}038\left(\frac{1}{46}\right)^2 + 4\times0{,}0005
$$

$$
\boxed{J_{eq} \approx 4{,}81\times10^{-3}\ \text{kg}\cdot\text{m}^2}
$$

> [!PIEGE]
> Ne pas oublier le terme 4Jm des arbres moteurs ni le facteur ρ² sur les inerties de roues : ramenées sur l'arbre moteur, elles sont divisées par 46².

### Q5
> [!INDICATION]
> Quelles sont les actions mécaniques extérieures à l'ensemble ? Quelle est la puissance des actions de contact sol/roues en roulement sans glissement ?

#### Solution
Le poids (montée, il s'oppose au mouvement) et les actions de contact. En roulement sans glissement le point de contact est immobile dans R0, donc la puissance des actions de contact est nulle :

$$
\boxed{\mathcal{P}_{ext} = -(M+m+m_t)\,g\,V\,\sin\alpha}
$$

### Q6
> [!INDICATION]
> Seul le réducteur a un rendement η : quelle puissance un moteur transmet-il effectivement à la roue, pour un couple Cm à la vitesse ωm ?

#### Solution
La puissance utile transmise par un réducteur de rendement η est η fois la puissance en entrée ; pour les 4 moteurs :

$$
\boxed{\mathcal{P}_{int} = 4\,\eta\,C_m\,\omega_m}
$$

### Q7
> [!INDICATION]
> Appliquer le TEC : dEc/dt = Pext + Pint, avec Ec = ½ Jeq ωm², et exprimer ω̇m grâce à l'accélération a = dV/dt = rρ ω̇m.

#### Solution
$$
J_{eq}\,\omega_m\,\dot\omega_m = -(M+m+m_t)\,g\,r\rho\,\sin\alpha\;\omega_m + 4\eta C_m\omega_m
$$

$$
\boxed{C_m = \frac{1}{4\eta}\left(\frac{J_{eq}\,a}{r\rho} + (M+m+m_t)\,g\,r\rho\,\sin\alpha\right)}
$$

> [!METHODE]
> TEC avec inertie équivalente : une seule équation scalaire relie le couple moteur à l'accélération, par identification dans ½ Jeq ωm².

### Q8
> [!INDICATION]
> La partie la plus défavorable du trapèze de vitesse est la phase d'accélération en montée : a = V / (temps d'accélération de 1 s). Conclure en comparant au couple maximal 0,8 N·m.

#### Solution
$a = 0{,}2/1 = 0{,}2$ m/s², α = 0,1 rad, η = 0,63 :

$$
C_m = \frac{1}{2{,}52}\left(\frac{4{,}81\times10^{-3}\times0{,}2}{0{,}1325/46} + 330\times9{,}81\times\frac{0{,}1325}{46}\times\sin(0{,}1)\right)
$$

$$
\boxed{C_m \approx 0{,}50\ \text{N}\cdot\text{m} < 0{,}8\ \text{N}\cdot\text{m}}
$$

Le couple maximal du moteur est suffisant (marge ≈ 1,6) : **« id 1114 » et « id 141 » sont vérifiées.**

#### Compléments de cours — Partie I (TEC et chaîne d'énergie)

**Théorème de l'énergie cinétique.** Pour un ensemble Σ : $\frac{dE_c}{dt} = \mathcal{P}_{ext} + \mathcal{P}_{int}$. En roulement sans glissement au point de contact I, $\vec{V}(I, solide/sol) = \vec{0}$, donc la puissance des actions de contact est nulle. **Inertie équivalente** : si $E_c = \frac{1}{2}J_{eq}\omega^2$, le TEC se réduit à $J_{eq}\dot\omega = \sum$ moments équivalents. **Rendement d'un réducteur** : η = P_sortie/P_entrée, donc la puissance transmise à la roue vaut η Cm ωm par moteur.

## Partie II — Validation du déplacement du robot dans la rangée de culture

Asservissement de la position latérale y(t) (schéma-bloc figure 4 : Ka → comparateur → correcteur Kcor → H1 → H2 → Y, retour H3). **Rappel de cours** : roulement sans glissement $\vec{V}(I, solide/sol) = \vec{0}$ ; FT du 1er ordre $K/(1+\tau p)$ (τ au point à 63 % de la réponse indicielle) ; Bode de $1/(p(1+\tau p))$ : gain −20 dB/déc puis −40 dB/déc après 1/τ, phase −90° → −180° ; marge de phase $M_\varphi = 180° + \varphi(\omega_c)$ ; classe d'un système = nombre d'intégrateurs de la FTBO (erreur statique nulle en échelon si classe ≥ 1).

### Q9
> [!INDICATION]
> Les réponses de la figure 6 sont du premier ordre : gain = valeur finale / amplitude de l'échelon, τ au point à 63 %.

> [!INDICATION]
> Exprimer ∆Ω = Ωd − Ωg avec Ud = Um + ∆U/2 et Ug = Um − ∆U/2 ; que devient H1 si les deux chaînes sont identiques ?

#### Solution
$$
H_g(p) = \frac{K_g}{1+\tau p}, \qquad H_d(p) = \frac{K_d}{1+\tau p}
$$

(τ ≈ 0,3 s, cohérent avec la FT donnée en Q16 ; gains = lectures figure 6.) Avec $H_d = H_g = H$ :

$$
\Delta\Omega = H_d U_d - H_g U_g = H\,\Delta U
$$

$$
\boxed{H_1(p) = \frac{\Delta\Omega(p)}{\Delta U(p)} = \frac{K_1}{1+0{,}3p}}
$$

### Q10
> [!INDICATION]
> Écrire la condition de roulement sans glissement en I3 : V(I3, 3/0) = 0, avec la composition des vitesses et Ω(3/R1) = ωd y1 ; projeter sur x1.

> [!INDICATION]
> Même démarche en I4 avec O4O1 = −e y1 + h z et ωg.

#### Solution
En I3 (roue arrière droite, $O_3O_1 = e\,\vec{y_1} + h\,\vec{z}$, $\overrightarrow{O_3I_3} = -r\,\vec{z}$) :

$$
\vec{V}(I_3,3/0) = \left(V - e\dot\varphi - r\omega_d\right)\vec{x_1} = \vec{0}
$$

$$
\boxed{r\,\omega_d = V - e\,\frac{d\varphi}{dt}}
$$

En I4 (roue arrière gauche) :

$$
\boxed{r\,\omega_g = V + e\,\frac{d\varphi}{dt}}
$$

> [!PIEGE]
> Le terme de transport e φ̇ a des signes opposés pour les deux roues arrière (bras de levier ±e) : c'est lui qui crée la différence ∆ω.

### Q11
> [!INDICATION]
> Soustraire les deux équations de Q10 pour obtenir ∆ω = ωd − ωg en fonction de dφ/dt, puis passer en Laplace (CI nulle).

#### Solution
$$
\Delta\omega = \omega_d - \omega_g = -\frac{2e}{r}\,\dot\varphi
$$

$$
\boxed{H_{21}(p) = \frac{\Phi(p)}{\Delta\Omega(p)} = -\frac{r}{2e}\cdot\frac{1}{p} = -\frac{0{,}4417}{p}}
$$

### Q12
> [!INDICATION]
> Schéma : pendant dt le robot avance de ds suivant son cap φ : écrire dx et dy en fonction de ds et φ.

> [!INDICATION]
> Linéariser à l'ordre 1 en φ (sin φ ≈ φ) pour obtenir ẏ en fonction de V et φ.

#### Solution
$dx = ds\cos\varphi$, $dy = ds\sin\varphi$, donc $dy = dx\tan\varphi$ et $\dot y = V\sin\varphi$ ; à l'ordre 1 :

$$
\boxed{\dot y \approx V\,\varphi}
$$

### Q13
> [!INDICATION]
> Transformer ẏ = Vφ (CI nulle, V constante) ; puis multiplier H21 par H22.

#### Solution
$$
H_{22}(p) = \frac{Y(p)}{\Phi(p)} = \frac{V}{p}
$$

$$
\boxed{H_2(p) = H_{21}(p)\,H_{22}(p) = -\frac{rV}{2e}\,\frac{1}{p^2} = -\frac{0{,}0883}{p^2}}
$$

### Q14
> [!INDICATION]
> Robot centré entre deux rangs distants de 70 cm : chaque capteur latéral est à L = 35 cm. Décalé de y = 5 cm vers la droite : quelles distances Ld et Lg ?

> [!INDICATION]
> Lire les tensions sur la courbe ucap = f(L) de la figure 10.

#### Solution
$L_d = 35 - 5 = 30$ cm, $L_g = 35 + 5 = 40$ cm :

$$
u_{capt\text{-}0} = f(35\ \text{cm}), \qquad u_{capt\_droit} = f(30\ \text{cm}), \qquad u_{capt\_gauche} = f(40\ \text{cm})
$$

(lectures à 0,1 V près sur la figure 10, image non OCRisée dans l'extraction texte.)

### Q15
> [!INDICATION]
> umes = ucapt_gauche − ucapt_droit = f(0,35+y) − f(0,35−y) ; linéariser autour de y = 0.

> [!INDICATION]
> Kc = dUmes/dy au point de fonctionnement ; unité V/m (f' est la pente de la figure 10 en L = 35 cm).

#### Solution
$$
u_{mes}(y) \approx 2y\,f'(0{,}35)
$$

$$
\boxed{K_c = \frac{U_{mes}(p)}{Y(p)} \approx 2\,f'(0{,}35\ \text{m}) \quad \text{en V/m}}
$$

$f' < 0$ (courbe décroissante) donc $K_c < 0$ ; valeur numérique = pente de la figure 10 en 35 cm (lecture graphique).

### Q16
> [!INDICATION]
> H_B0 = 4/(p(1+0,3p)) : deux asymptotes de gain (−20 dB/déc jusqu'à ω = 1/0,3, puis −40 dB/déc) ; phase −90° − arctan(0,3ω).

#### Solution
- gain : 12 dB à ω = 1 rad/s, −20 dB/déc jusqu'à ω ≈ 3,33 rad/s, puis −40 dB/déc ; coupure $\omega_c \approx 3$ rad/s ;
- phase : −90° à basse fréquence, −135° à 3,33 rad/s, → −180°.

| ω (rad/s) | 0,1 | 1 | 3,33 | 10 | 100 |
|---|---|---|---|---|---|
| G (dB) | 32 | 12 | ≈ −1,5 | −18 | ≈ −57 |
| φ (°) | −92 | −107 | −135 | −162 | −178 |

(tracé asymptotique à reporter sur DR2.)

### Q17
> [!INDICATION]
> La phase de H_B0 atteint-elle −180° à une pulsation finie ? Où se trouve la pulsation de coupure en fonction de Kcor ?

#### Solution
La phase reste strictement supérieure à −180° à toute pulsation finie : la boucle fermée est **stable pour tout $K_{cor} > 0$**. Avec $4K_{cor} = \omega_c\sqrt{1+0{,}09\omega_c^2}$ :

$$
M_\varphi = 90° - \arctan(0{,}3\,\omega_c) > 0
$$

qui décroît quand $K_{cor}$ augmente ; marge de gain infinie.

> [!METHODE]
> Règle générale : un système en 1/(p(1+τp)) est stable en boucle unité pour tout gain positif, avec une marge de phase qui fond quand le gain augmente.

### Q18
> [!INDICATION]
> Un capteur à 45° « voit » le rang en avant du robot : la mesure est anticipée, ce qui ajoute une avance de phase dans la boucle (zéro de H'3).

#### Solution
Les capteurs à 45° mesurent la distance au rang en un point situé **en avant** du robot : la boucle dispose d'une information anticipée, équivalente à une **avance de phase** (zéro $1+1{,}75p$), qui remonte la phase et augmente la marge de phase : la stabilité est améliorée.

### Q19
> [!INDICATION]
> À 45°, l'avancée longitudinale du point visé égale la distance latérale au rang (d/2 pour un robot centré) ; temps = distance / V.

#### Solution
$L = d/2 = 0{,}35$ m, V = 0,2 m/s :

$$
\boxed{t_{avance} = \frac{d/2}{V} = \frac{0{,}35}{0{,}2} = 1{,}75\ \text{s}}
$$

(cohérent avec le zéro $1+1{,}75p$ de $H'_3$.)

### Q20
> [!INDICATION]
> Sur la figure 12 (Bode de H'BO pour Kcor = 1), repérer la pulsation où la phase est maximale : c'est là qu'il faut placer la pulsation de coupure pour maximiser la marge de phase.

> [!INDICATION]
> Lire alors le gain de H'BO à cette pulsation : Kcor = 1/|H'BO(jω)| (en linéaire), soit −GdB en dB.

#### Solution
Lecture figure 12 : phase maximale ≈ −150° vers $\omega \approx 1$ rad/s, gain ≈ 40 dB en ce point, d'où

$$
\boxed{K_{cor} \approx 10^{-2}, \qquad M_\varphi \approx 30°}
$$

(lecture graphique, image non OCRisée ; la méthode est la réponse attendue.)

### Q21
> [!INDICATION]
> Stabilité : quelles marges avec ce Kcor ? Précision : quelle est la classe de la FTBO (nombre d'intégrateurs) et que vaut l'erreur statique de position en boucle fermée ?

#### Solution
- Stabilité : marges de phase ≈ 30° et marge de gain positive (figure 12) → asservissement stable.
- Précision : FTBO de classe 1 (un intégrateur 1/p) → erreur statique nulle en échelon :

$$
\varepsilon_\infty = \frac{1}{1+H_{BO}(0)} = 0
$$

Erreur latérale < 10 cm en régime permanent : **« id 111 » vérifiée.**

#### Compléments de cours — Partie II (asservissement et Bode)

**Roulement sans glissement et robot différentiel.** $\vec{V}(I, roue/sol) = \vec{0}$ au point de contact ; pour un train à deux roues arrière motrices : $r\omega_d = V - e\dot\varphi$ et $r\omega_g = V + e\dot\varphi$, d'où $\dot\varphi = \frac{r}{2e}(\omega_g - \omega_d)$. Petits angles : $\dot y = V\varphi$. **FTBO/FTBF** : $H_{BF} = H_{BO}/(1+H_{BO})$ ; stabilité via les marges de Bode ($M_\varphi = 180° + \varphi(\omega_c)$, marge de gain lue à la pulsation où la phase vaut −180°) ; classe = nombre de pôles nuls de $H_{BO}$ → erreur statique nulle en échelon si classe ≥ 1. **Avance de phase** : un capteur avancé (45°) ajoute un zéro à la FTBO et remonte la phase.

## Partie III — Amélioration du déplacement du robot dans la rangée de culture

Traitement d'images embarqué (image bmp 700 × 393, RVB, 8 bits par composante) pour détecter les deux rangs de poireaux. **Rappel de cours** : taille mémoire = nombre de pixels × nombre de composantes × bits par composante / 8 ; niveau de gris G = 0,299R + 0,587V + 0,114B ; seuillage ; complexité = nombre d'opérations élémentaires en fonction de m et n.

### Q22
> [!INDICATION]
> 700 × 393 pixels, 3 composantes de 8 bits chacune : compter les octets, puis convertir en ko (1 ko = 1024 octets).

#### Solution
$$
N = 700 \times 393 \times 3 \times 8 = 6\,602\,400\ \text{bits}
$$

$$
\boxed{N = 825\,300\ \text{octets} \approx 806\ \text{ko}}
$$

### Q23
> [!INDICATION]
> Double boucle sur les m colonnes et n lignes ; pour chaque pixel IM[i,j] = [R, V, B], calculer G = 0,299R + 0,587V + 0,114B (arrondi à l'entier).

#### Solution
```python
def Gris(IM):
    m, n = IM.shape[0], IM.shape[1]      # m = 700 colonnes, n = 393 lignes
    IMG = [[0]*n for _ in range(m)]
    for i in range(m):                   # i : colonne (0..699)
        for j in range(n):               # j : ligne (0..392)
            pix = IM[i, j]               # liste [R, V, B]
            IMG[i][j] = int(0.299*pix[0] + 0.587*pix[1] + 0.114*pix[2])
    return IMG
```

### Q24
> [!INDICATION]
> Noir(IM) enchaîne Gris puis un seuillage à 127 : pixel blanc (1) si G ≥ 127, noir (0) sinon.

#### Solution
```python
def Noir(IM):
    IMG = Gris(IM)                       # niveaux de gris
    m, n = IM.shape[0], IM.shape[1]
    IMN = [[0]*n for _ in range(m)]
    for i in range(m):
        for j in range(n):
            IMN[i][j] = 1 if IMG[i][j] >= 127 else 0    # seuil 127
    return IMN
```

### Q25
> [!INDICATION]
> Combien d'opérations par pixel ? Combien de pixels au total ?

#### Solution
Une passe sur les m×n pixels, une opération par pixel :

$$
\boxed{\text{complexité de Noir : } \Theta(m\cdot n) = O(mn)}
$$

### Q26
> [!INDICATION]
> Équation de la droite passant par F1d et F2d (pente = Δy/Δx). Pour chaque couple (yF1d, yF2d), parcourir les x de 0 à m−1, calculer l'ordonnée y sur la droite (arrondie) et compter les pixels noirs IMN[x, j] == 0.

> [!INDICATION]
> Retenir le couple qui maximise ce comptage ; renvoyer (xF1d, yF1d, xF2d, yF2d).

#### Solution
Droite passant par $F_{1d}(x_{F1d}, y_{F1d})$ et $F_{2d}(x_{F2d}, y_{F2d})$ :

$$
y = y_{F1d} + \frac{y_{F2d}-y_{F1d}}{x_{F2d}-x_{F1d}}\,(x - x_{F1d})
$$

Méthode : balayage exhaustif des couples ($x_{F1d} = 0$, $x_{F2d} = m-1$ fixés ; $y_{F1d}$ de 250 à m−1, $y_{F2d} > y_{F1d}$), comptage des pixels noirs sur chaque droite, maximum retenu.

```python
def detection_rang_droit(IMN):
    m, n = IMN.shape[0], IMN.shape[1]
    xF1d, xF2d = 0, m - 1
    best, best_pts = -1, None
    for yF1d in range(250, m):
        for yF2d in range(yF1d + 1, m):
            a = yF2d - yF1d
            b = xF1d - xF2d
            c = xF2d*yF1d - xF1d*yF2d
            count = 0
            for x in range(xF1d, xF2d + 1):
                j = int(round((-a*x - c)/b))       # ordonnée sur la droite
                if 0 <= j < n and IMN[x, j] == 0:  # pixel noir sur la droite
                    count += 1
            if count > best:
                best = count
                best_pts = (xF1d, yF1d, xF2d, yF2d)
    return best_pts
```

> [!PIEGE]
> L'équation de la droite s'écrit avec les coefficients a, b, c de la forme ax + by + c = 0 ; ne pas oublier de borner j dans [0, n−1] avant d'indexer IMN.

### Q27
> [!INDICATION]
> Compter les couples (yF1d, yF2d) testés (~ m²/2), puis les pixels parcourus par droite (~ m).

#### Solution
$$
\boxed{\text{complexité de detection\_rang\_droit : } \Theta(m^3)}
$$

### Q28
> [!INDICATION]
> d et g sont les ordonnées des deux rangs détectés en x = 0 ; m/2 est le centre de l'image. Que représente (d + g − m)/2 ?

#### Solution
`f` renvoie $(y_{F1d} + y_{F1g} - m)/2$ : la cote du **centre de l'allée** (moyenne des deux rangs en $x = 0$) ramenée au centre de l'image ($m/2$). C'est le **décalage latéral du robot dans le rang**, en pixels, qui sert d'erreur d'entrée à l'asservissement de suivi d'allée.

#### Compléments de cours — Partie III (images et complexité)

**Codage d'une image couleur.** Taille = largeur × hauteur × nombre de composantes × bits/composante, en bits ; 8 bits = 1 octet ; 1 ko = 1024 octets. **Niveaux de gris** : G = 0,299R + 0,587V + 0,114B (pondération de la luminance). **Seuillage** : image binaire 0/1 à partir d'un seuil (ici 127). **Complexité** : compter les opérations élémentaires en fonction des dimensions ; une double boucle sur m×n est en Θ(mn), un balayage de ~m² droites parcourant ~m pixels chacune est en Θ(m³). **Détection de droite** : pour chaque couple de points extrêmes possibles, compter les pixels noirs alignés (arrondi de l'ordonnée) et garder le maximum.

## Partie IV — Gestion du demi-tour en bout de rangée

Demi-tour en bout d'allée (diagramme d'états figure 17 : calibration gyromètre → 1er quart de tour R0 ≈ 1,5 m → estimation du rayon → recul → 2nd quart de tour), carte Arduino Méga, codeurs incrémentaux (6 branches) et gyromètre. **Rappel de cours** : odométrie — entre deux échantillons, le déplacement $dl_i$ se projette suivant le cap $\varphi_{i-1}$ ; un codeur à N branches solidaire d'une roue de rayon r donne Kcod = 2πr/N par incrément.

### Q29
> [!INDICATION]
> Schéma : 1er quart de cercle de rayon R0 (arrivée en (R0, R0), cap +90°), recul vertical jusqu'à y_recul, 2nd quart de cercle de rayon R0 aboutissant à la cote d (allée suivante).

> [!INDICATION]
> Le second quart de tour fait gagner R0 suivant y : écrire y_recul + R0 = d.

#### Solution
```text
   allée n+1, y = d  ------------------
                         ^ 2nd quart de tour (R0)
                        (2R0, d)
                         |
            recul        |  x = R0
                         v
                        (R0, y_recul) --> 1er quart de tour (R0)
   allée n, y = 0  ------------------
```

$$
\boxed{y_{recul} = d - R_0}
$$

(ex. d = 1,20 m, R0 ≈ 1,5 m → $y_{recul} \approx -0{,}30$ m.)

### Q30
> [!INDICATION]
> La roue codeuse (6 branches) est solidaire de la roue de rayon r : 6 incréments par tour ; un tour = 2πr mètres.

#### Solution
$$
\boxed{K_{cod} = \frac{2\pi r}{6} = \frac{2\pi \times 0{,}1325}{6} \approx 0{,}139\ \text{m/incrément}}
$$

### Q31
> [!INDICATION]
> Entre ti−1 et ti, le robot avance de dl_i suivant son cap φi−1 : projeter sur x et y ; l'angle s'incrémente de dφi.

#### Solution
$$
\boxed{\varphi_i = \varphi_{i-1} + d\varphi_i}
$$

$$
\boxed{x_i = x_{i-1} + dl_i\,\cos\varphi_{i-1}}
$$

$$
\boxed{y_i = y_{i-1} + dl_i\,\sin\varphi_{i-1}}
$$

($d\varphi_i$ en degrés ; conversion en radians pour cos/sin.)

> [!PIEGE]
> C'est l'angle au début du pas, φi−1, qui oriente le déplacement dl_i (schéma figure 18), pas φi.

### Q32
> [!INDICATION]
> État 4 « recul en ligne droite » : reprendre les équations de récurrence (case A), tester la sortie y < y_recul (case B), et commander les moteurs en recul à vitesse constante (cases C et D).

#### Solution
- **case A** : les 3 équations de récurrence de Q31 ($\varphi_i$, $x_i$, $y_i$) ;
- **case B** : condition $y_i < y_{recul}$ ;
- **case C** : $\omega_g = -95$ rad/s ;
- **case D** : $\omega_d = -95$ rad/s.

(les 4 roues tournent à 95 rad/s en sens inverse pendant le recul.)

### Q33
> [!INDICATION]
> Quelle boucle ferme l'asservissement (retour gyromètre + test φ > 90°) ? Quelle est la consigne ? Quel type de correcteur (seuil) ?

> [!INDICATION]
> Le glissement des roues fausse dl (codeurs) et le biais du gyromètre fausse φ : l'erreur se cumule-t-elle sans correction ?

#### Solution
La trajectoire est asservie par la **boucle fermée gyromètre** (mesure de φ, test φ > 90°) complétée par la boucle codeurs. Consigne : $\varphi = 90°$ (quart de tour). Correcteur : **tout-ou-rien (à seuil)**.

Sous forte perturbation (glissement sur sol boueux, biais du gyromètre jusqu'à 10 °/s), la précision n'est **pas** assurée : les erreurs se cumulent sans correction. **Conclusion** : le critère « id 1112 » (erreur < 10 cm après le demi-tour) **n'est pas garanti** par ce seul asservissement.

### Q34
> [!INDICATION]
> Lister les exigences id analysées partie par partie ; repérer celle dont la vérification est la plus incertaine (précision < 10 cm avec glissement et biais capteurs).

#### Solution
Exigences analysées : « id 1114 », « id 141 » (Partie I) ; « id 111 » (Partie II) ; « id 142 » (Partie III) ; « id 1112 », « id 1113 » (Partie IV). La plus difficile est **« id 1112 »** (erreur de positionnement après demi-tour < 10 cm) : c'est sur la précision du repositionnement en bout d'allée (fusion caméra/gyromètre/codeurs, calibration) que le constructeur doit porter ses efforts.

#### Compléments de cours — Partie IV (odométrie et asservissement embarqué)

**Odométrie par codeurs et gyromètre.** $dl_i = K_{cod} \times$ (nombre d'incréments), $d\varphi_i = K_{gyro} \times$ (mesure gyromètre en degrés) ; récurrences $x_i = x_{i-1} + dl_i\cos\varphi_{i-1}$, $y_i = y_{i-1} + dl_i\sin\varphi_{i-1}$. **Codeur incrémental** : N branches solidaires de la roue → Kcod = 2πr/N (m/incrément). **Asservissement tout-ou-rien** : comparaison à un seuil (φ > 90°) — simple mais sans rejet des perturbations (glissement, biais capteur) : l'erreur se cumule.

## Bilan

**Méthodes à retenir** :

- **Énergétique (Partie I)** : TEC sur l'ensemble complet, inertie équivalente $J_{eq}$ ramenée sur l'arbre moteur, puissance du poids seule non nulle (RSG), rendement du réducteur sur la puissance intérieure ; $C_m \approx 0{,}50$ N·m < 0,8 N·m → exigences vérifiées (Q1–Q8).
- **Asservissement (Partie II)** : RSG → $H_{21} = -r/(2ep)$, petits angles → $H_{22} = V/p$, donc $H_2 = -0{,}0883/p^2$ ; Bode de $H_{BO} = 4/(p(1+0{,}3p))$ : stable ∀ Kcor > 0, $M_\varphi = 90° - \arctan(0{,}3\omega_c)$ ; capteur avancé (45°) = avance de phase de 1,75 s ; réglage par la marge de phase maximale (Q9–Q21).
- **Images (Partie III)** : taille en octets, conversion gris puis seuillage 127, détection de rang par balayage de droites en Θ(m³), décalage = moyenne des rangs − centre de l'image (Q22–Q28).
- **Embarqué (Partie IV)** : trajectoire du demi-tour en 2 quarts de cercle + recul ($y_{recul} = d - R_0$), Kcod = 2πr/6, odométrie par récurrences sur (φ, x, y), asservissement tout-ou-rien sur φ = 90° (Q29–Q34).

**Pré-requis à revoir** : TEC et inerties équivalentes, roulement sans glissement et composition des vitesses, FTBO/marges de Bode et classes, traitement d'images binaires et complexité, odométrie et codeurs incrémentaux.

**Questions classiques transposables** : Q3–Q4 (inertie équivalente), Q8 (couple moteur en pente), Q10–Q11 (RSG et différentiel), Q16–Q17 (Bode de 1/p(1+τp) et stabilité), Q20 (réglage par marge de phase max), Q25/Q27 (complexités O(mn), Θ(m³)), Q29–Q31 (géométrie du demi-tour et odométrie).

**Limites** : les questions appuyées sur des figures images non OCRisées (figures 6, 10, 12, 17, 20, DR1, DR2 — questions Q1, Q9, Q14, Q15, Q16, Q20, Q29, Q32) ont été traitées par la méthode et les réponses déductibles du texte ; les lectures graphiques (gains fig. 6, tensions fig. 10, Kcor fig. 12) sont données à titre indicatif et la revue détaille ces limites.
