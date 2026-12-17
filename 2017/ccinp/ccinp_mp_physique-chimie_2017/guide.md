# CCINP MP — Physique-chimie 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de Physique-Chimie du concours CCINP, filière MP, session 2017 (mercredi 3 mai, 8 h – 12 h, **calculatrices autorisées**). Le sujet, intitulé « Chasse au plomb », comporte **quatre parties toutes indépendantes** et **48 questions** :

- **Partie I — Trajectoires des plombs d'une cartouche (Q1–Q23)** : dynamique du point avec force de traînée quadratique, modèle gravitaire puis modèle de Tartaglia (phase rectiligne, phase gravitaire, chute verticale), vitesse caractéristique $v_\infty$, tableaux numériques, portées utiles ;
- **Partie II — Obtention du plomb à partir du minerai (Q24–Q33)** : thermochimie du grillage de la galène et de la réduction de PbO (enthalpie, entropie, enthalpie libre, constante d'équilibre, quotient de réaction, bilan adiabatique) ;
- **Partie III — Toxicité (Q34–Q36)** : diagramme potentiel-pH du plomb, dissolution en milieu acide/aéré, solubilité en fonction du pH ;
- **Partie IV — Obtention de la grenaille (Q37–Q48)** : principes de la thermodynamique, enthalpie libre, germination homogène (rayon critique, surfusion, germes solides d'antimoine et d'arsenic).

**Difficulté et gestion du temps** : 4 h pour 48 questions, les parties étant indépendantes — on peut les aborder dans l'ordre ou commencer par la partie la plus à l'aise. Les questions à ne pas manquer car elles rapportent vite : Q2, Q6–Q8 (formules directes), Q11–Q14 (tableau), Q24, Q28, Q33 (thermochimie chiffrée), Q36 (solubilité), Q41–Q46 (germination). Les tableaux Q8 et Q14 se remplissent colonne par colonne en vérifiant sur les cases déjà données. **Attention aux pièges** : unités (mm, g, °C/K), chiffres significatifs (deux chiffres demandés), le « 10 » parasite de Q14, et les figures 1–7 qui sont des images.

**Limite de la source** : extraction texte sans OCR fiable ; les figures 1 à 7 sont des images sans texte. Pour Q22 et Q23, la méthode est donnée et la réponse est déduite des formules de l'énoncé, la limite étant signalée (voir la revue).

## Partie I — Trajectoires des plombs d'une cartouche

Cette partie enchaîne un modèle gravitaire (Q1–Q9) et un modèle avec traînée quadratique, dit de Tartaglia (Q10–Q23). **Rappel de cours** : théorème de la résultante cinétique dans un référentiel galiléen ; en l'absence de frottement, la trajectoire est parabolique, portée $X_M = v_0^2\sin(2\theta_0)/g$ maximale à 45° ; avec une traînée $\vec{F} = -k\,v\,\vec{v}$, poser $v = \mathrm{d}X'/\mathrm{d}t$ et utiliser $\mathrm{d}v/\mathrm{d}t = v\,\mathrm{d}v/\mathrm{d}X'$ pour éliminer le temps.

### Q1
> [!INDICATION]
> Faire le bilan des forces (poids + traînée quadratique donnée) et appliquer le théorème de la résultante cinétique.

#### Solution
Le plomb de masse $m$ est soumis à son poids $m\vec{g}$ et à la traînée $\vec{F}_D = -\frac{1}{2}\rho_a S C_D\, v\,\vec{v}$ (poussée d'Archimède négligée). Dans le référentiel terrestre galiléen :

$$m\frac{\mathrm{d}\vec{v}}{\mathrm{d}t} = m\vec{g} - \frac{1}{2}\rho_a\pi R^2 C_D\, v\,\vec{v}$$

### Q2
> [!INDICATION]
> Écrire que la norme de la traînée est négligeable devant le poids, et faire apparaître la vitesse seuil.

#### Solution
Négliger le frottement exige $\frac{1}{2}\rho_a\pi R^2 C_D v^2 \ll mg$, soit $v^2 \ll \dfrac{2mg}{\rho_a\pi R^2 C_D}$ :

$$v_0 \ll \sqrt{\frac{2mg}{\rho_a\pi R^2 C_D}}$$

$$\boxed{v_\infty = \sqrt{\frac{2mg}{\rho_a\pi R^2 C_D}}}$$

### Q3
> [!INDICATION]
> Projeter l'équation vectorielle de Q1 sur les deux axes du repère (OX horizontal, OZ vertical ascendant) ; poser $v = \sqrt{v_x^2+v_z^2}$.

#### Solution
Avec $\vec{v} = v_x\vec{i} + v_z\vec{j}$ et $\vec{g} = -g\vec{j}$ :

$$m\frac{\mathrm{d}v_x}{\mathrm{d}t} = -\frac{1}{2}\rho_a\pi R^2 C_D\, v\, v_x$$

$$m\frac{\mathrm{d}v_z}{\mathrm{d}t} = -mg - \frac{1}{2}\rho_a\pi R^2 C_D\, v\, v_z$$

### Q4
> [!INDICATION]
> Dans le modèle gravitaire, le frottement est nul : intégrer deux équations scalaires du premier ordre avec les conditions initiales $v_x(0) = v_0\cos\theta_0$, $v_z(0) = v_0\sin\theta_0$.

#### Solution
$$v_x(t) = v_0\cos\theta_0$$

$$v_z(t) = v_0\sin\theta_0 - gt$$

$$x(t) = v_0 t\cos\theta_0$$

$$z(t) = v_0 t\sin\theta_0 - \frac{1}{2}gt^2$$

### Q5
> [!INDICATION]
> Éliminer $t$ entre $x(t)$ et $z(t)$ et reconnaître la courbe.

#### Solution
$z = x\tan\theta_0 - \dfrac{g x^2}{2v_0^2\cos^2\theta_0}$ : la trajectoire est une **parabole**.

### Q6
> [!INDICATION]
> Portée : annuler $z(t)$ (autre que $t=0$) et reporter dans $x(t)$. Hauteur maximale : annuler $v_z(t)$.

> [!INDICATION]
> Vérifier l'homogénéité : $v_0^2/g$ est bien une longueur.

#### Solution
$z = 0$ pour $t = \dfrac{2v_0\sin\theta_0}{g}$, d'où :

$$\boxed{X_M = \frac{v_0^2\sin(2\theta_0)}{g}}$$

$v_z = 0$ pour $t = \dfrac{v_0\sin\theta_0}{g}$, d'où :

$$\boxed{H_M = \frac{v_0^2\sin^2\theta_0}{2g}}$$

### Q7
> [!INDICATION]
> Maximiser $\sin(2\theta_0)$.

#### Solution
$$\boxed{\theta_0 = 45°}$$

### Q8
> [!INDICATION]
> Masse d'une sphère $m = \rho\frac{4}{3}\pi R^3$ ; en simplifiant, $v_\infty = \sqrt{8\rho g R/(3\rho_a C_D)}$ ne dépend que de $R$. Portée et hauteur à $\theta_0 = 45°$ : $X_M = v_0^2/g$, $H_M = v_0^2/(4g)$, indépendantes du plomb.

#### Solution
Tableau complété à deux chiffres significatifs ($v_0 = 380\ \mathrm{m\cdot s^{-1}}$, $X_M = 380^2/9{,}81 \approx 15$ km, $H_M \approx 3{,}7$ km) :

| n° du plomb | 1 | 5 | 10 |
|---|---|---|---|
| Rayon (mm) | 2,0 | 1,5 | 0,875 |
| Masse (g) | 0,38 | **0,16** | 0,031 |
| Portée $X_M$ (km) | **15** | **15** | **15** |
| Hauteur $H_M$ (km) | **3,7** | **3,7** | **3,7** |
| $v_\infty$ (m·s⁻¹) | 33 | **29** | 22 |

> [!PIEGE]
> Dans le modèle gravitaire, $X_M$ et $H_M$ ne dépendent pas du rayon du plomb : ne pas chercher à les différencier par ligne du tableau.

### Q9
> [!INDICATION]
> Appliquer la règle « diamètre × 100 » du document 1 aux trois diamètres (4 ; 3 ; 1,75 mm) et comparer à 15 km. Conclure avec le rapport $v_0/v_\infty$ du tableau.

#### Solution
Zones dangereuses du document 1 : 400 m (n° 1), 300 m (n° 5), 175 m (n° 10) ; portée utile 35–40 m. Le modèle gravitaire donne 15 km, soit **30 à 80 fois plus** : il faut l'abandonner. C'est que $v_0/v_\infty \approx 11$ à $17 \gg 1$ : la **traînée domine le poids**. Autre facteur : la **dispersion de la gerbe** (vitesses et directions initiales dispersées).

### Q10
> [!INDICATION]
> Former le rapport norme de la traînée / poids et reconnaître $(v/v_\infty)^2$.

#### Solution
$$\frac{\frac{1}{2}\rho_a\pi R^2 C_D v^2}{mg} = \left(\frac{v}{v_\infty}\right)^2$$

Avec $v \approx v_0$ : $\left(v_0/v_\infty\right)^2 \approx 130$ à $300 \gg 1$ — le poids est négligeable en phase initiale.

### Q11
> [!INDICATION]
> En phase rectiligne, projeter sur OX′ : poids négligé, il reste $m\,\mathrm{d}v/\mathrm{d}t = -\frac{1}{2}\rho_a\pi R^2 C_D v^2$. Éliminer le temps avec $\mathrm{d}v/\mathrm{d}t = v\,\mathrm{d}v/\mathrm{d}X'$, puis utiliser $v_\infty^2 = 2mg/(\rho_a\pi R^2 C_D)$.

#### Solution
$$m\,v\frac{\mathrm{d}v}{\mathrm{d}X'} = -\frac{1}{2}\rho_a\pi R^2 C_D v^2 \ \Rightarrow\ \frac{\mathrm{d}v}{\mathrm{d}X'} = -\frac{g}{v_\infty^2}v$$

$$\boxed{\frac{\mathrm{d}\vec{v}}{\mathrm{d}X'} = -\frac{g}{v_\infty^2}\vec{v} = -\frac{1}{D}\vec{v} \quad\text{avec}\quad D = \frac{v_\infty^2}{g}}$$

### Q12
> [!INDICATION]
> Analyse dimensionnelle de $D = v_\infty^2/g$.

#### Solution
$$\boxed{[D] = \mathrm{L}\ \text{(longueur)}}$$

### Q13
> [!INDICATION]
> Intégrer $\mathrm{d}v/\mathrm{d}X' = -v/D$ avec $v(0) = v_0$. Interpréter $D$.

#### Solution
$$\boxed{v(X') = v_0\,\mathrm{e}^{-X'/D}}$$

$D = \dfrac{v_\infty^2}{g} = \dfrac{2m}{\rho_a\pi R^2 C_D}$ est la **distance caractéristique de freinage** : après $D$, la vitesse est divisée par $e$.

### Q14
> [!INDICATION]
> $D = v_\infty^2/g$ ; la distance $d$ telle que $v = v_\infty$ vaut $d = D\ln(v_0/v_\infty)$ (cohérent avec les 275 m et 140 m donnés). $v_u = v_0\mathrm{e}^{-40/D}$, $E_c = \frac{1}{2}mv_u^2$. Attention aux unités (R en m, m en kg).

> [!INDICATION]
> Vérifier vos valeurs sur les cases déjà remplies du tableau (n° 1 et n° 10) avant de remplir la colonne n° 5.

#### Solution
Tableau complété à deux chiffres significatifs :

| n° du plomb | 1 | 5 | 10 |
|---|---|---|---|
| $D$ (m) | 110 | **84** | 50 |
| $v_0/v_\infty$ | 11 | **13** | 17 |
| $d$ (m) | 275 | **220** | 140 |
| $v_u$ (m·s⁻¹) | 270 | **240** | 170 |
| $E_c$ (J) | 13,5 | **4,5** | 0,45 |

> [!PIEGE]
> Dans l'extraction, Q14 mentionne « 10 $v_\infty$ » : c'est un artefact, incohérent avec les valeurs 275 m et 140 m du tableau ; la distance $d$ correspond à $d = D\ln(v_0/v_\infty)$, atteinte de $v_\infty$.

### Q15
> [!INDICATION]
> Définir la portée utile à partir de la létalité (énergie cinétique communiquée au gibier), pas de la portée maximale.

#### Solution
La **portée utile** est la distance maximale à laquelle le tir reste efficace : suffisamment de plombs atteignent la cible avec assez d'énergie cinétique pour tuer (35 à 40 m d'après le document 1).

### Q16
> [!INDICATION]
> Deux plombs n° 1 à 40 m = 27 J. Diviser par $E_c$ des n° 5 et n° 10. Relier la portée utile à $D$ via $E_c(x) = E_c(0)\mathrm{e}^{-2x/D}$.

> [!INDICATION]
> L'énergie cinétique varie comme $v^2$, donc comme $\mathrm{e}^{-2x/D}$ : la distance caractéristique de perte d'énergie est $D/2$, pas $D$.

#### Solution
Il faudrait environ :

$$\dfrac{27}{4{,}5} \approx 6 \text{ plombs n° 5}$$

$$\dfrac{27}{0{,}45} \approx 60 \text{ plombs n° 10}$$

Comme $E_c(x) = E_c(0)\mathrm{e}^{-2x/D}$, l'énergie chute d'un facteur $e$ sur $D/2$ (25 à 55 m) : la portée utile est de l'ordre de quelques dizaines de mètres (**35–40 m**), très inférieure à la portée maximale.

### Q17
> [!INDICATION]
> Comparer 35–40 m aux zones dangereuses (175–400 m). Pour le fer doux : $D = 2m/(\rho_a\pi R^2 C_D)$ diminue si $\rho$ diminue. Pour l'agglutination : la masse du projectile augmente.

#### Solution
Le danger persiste bien au-delà de la portée utile (zones dangereuses 175–400 m). Avec le fer doux ($\rho' = 7\,600 < 11\,350\ \mathrm{kg\cdot m^{-3}}$), $D$ est plus petit à diamètre égal : il faut des **billes plus grosses** pour garder la même portée. Les billes **agglutinées** ont une masse bien plus grande, donc un $D$ bien plus grand : elles sont dangereuses à très grande distance.

### Q18
> [!INDICATION]
> Relire la description des trois phases : la troisième est verticale, à vitesse constante.

#### Solution
La troisième phase correspond à la **chute verticale à vitesse limite** $v_\infty$ (traînée = poids).

### Q19
> [!INDICATION]
> Chute verticale descendante : $m\,\mathrm{d}v/\mathrm{d}t = -mg + \frac{1}{2}\rho_a\pi R^2 C_D v^2$ ; vitesse limite pour $\mathrm{d}v/\mathrm{d}t = 0$. Interpréter « mur aérodynamique ».

#### Solution
$$\boxed{v_\infty = \sqrt{\frac{2mg}{\rho_a\pi R^2 C_D}}}$$

La traînée en $v^2$ croît très vite et équilibre le poids : la vitesse de chute est plafonnée à $v_\infty$, comme un **mur** que le projectile ne peut franchir.

### Q20
> [!INDICATION]
> Comparer traînée et poids quand $v \sim v_\infty$ : que gouverne la trajectoire ?

#### Solution
Quand $v \sim v_\infty$, traînée et poids sont comparables et la pesanteur gouverne à nouveau la trajectoire, quasi parabolique : c'est la **phase gravitaire**.

### Q21
> [!INDICATION]
> Appliquer la formule donnée avec $\theta_0 = 16°$, $D$ et $v_0/v_\infty$ du tableau 2. Comparer aux valeurs du document 1 (400, 300, 175 m).

#### Solution
$X_M = \dfrac{D\cos\theta_0}{2}\ln\left[1+4(v_0/v_\infty)^2\sin\theta_0\right]$ :

$$X_M(\text{n° }1) \approx 2{,}7\times 10^2\ \mathrm{m}$$

$$X_M(\text{n° }5) \approx 2{,}1\times 10^2\ \mathrm{m}$$

$$X_M(\text{n° }10) \approx 1{,}4\times 10^2\ \mathrm{m}$$

Même ordre de grandeur que le document 1 (400, 300, 175 m) : la règle « diamètre × 100 » est cohérente, elle surestime légèrement.

### Q22
> [!INDICATION]
> La figure 3 est une image non lisible ; utiliser la formule de l'énoncé avec les trois valeurs de $v_0/v_\infty$ (11, 13, 17).

#### Solution
$\theta_{max} \approx \arctan\sqrt{\dfrac{2\sqrt{2}(v_0/v_\infty)^2}{[1+2\sqrt{2}(v_0/v_\infty)^2]\ln[1+2\sqrt{2}(v_0/v_\infty)^2]}}$ :

$$\theta_{max}(\text{n° }1) \approx 22°$$

$$\theta_{max}(\text{n° }5) \approx 22°$$

$$\theta_{max}(\text{n° }10) \approx 21°$$

L'angle optimal vaut environ **20–22°** et diminue lentement quand $v_0/v_\infty$ augmente.

### Q23
> [!INDICATION]
> La figure 4 (trajectoires) est une image ; évaluer les portées maximales par la formule de Q21 à $\theta_0 = \theta_{max}$, puis comparer au document 1.

#### Solution
$$\boxed{X_M(\text{n° }1) \approx 2{,}7\times 10^2\ \mathrm{m}}$$

$$\boxed{X_M(\text{n° }5) \approx 2{,}2\times 10^2\ \mathrm{m}}$$

$$\boxed{X_M(\text{n° }10) \approx 1{,}4\times 10^2\ \mathrm{m}}$$

Légèrement inférieures aux zones dangereuses du document 1 (400, 300, 175 m) : cohérence d'ensemble du modèle de Tartaglia.

> [!METHODE]
> Traînée quadratique : retenir le trio $v_\infty$ (seuil poids/traînée), $D = v_\infty^2/g$ (freinage exponentiel $v = v_0 e^{-x/D}$ en phase rectiligne) et la chute verticale à $v_\infty$. C'est toute la partie I.

#### Compléments de cours — Partie I (dynamique du point avec traînée quadratique)

**Traînée quadratique.** $\vec{F}_D = -\frac{1}{2}\rho_a S C_D\, v\vec{v}$ ; le rapport traînée/poids vaut $(v/v_\infty)^2$ avec $v_\infty^2 = 2mg/(\rho_a S C_D)$. Tant que $v \gg v_\infty$, le poids est négligeable ; quand $v \to v_\infty$, la chute devient verticale à vitesse limite (équilibre poids = traînée).

**Élimination du temps en mouvement rectiligne.** Avec $v = \mathrm{d}X'/\mathrm{d}t$, on a $\mathrm{d}v/\mathrm{d}t = v\,\mathrm{d}v/\mathrm{d}X'$, ce qui linéarise l'équation du mouvement : $v(X') = v_0\mathrm{e}^{-X'/D}$.

**Modèle gravitaire.** Sans frottement : parabole, $X_M = v_0^2\sin(2\theta_0)/g$ (max à 45°), $H_M = v_0^2\sin^2\theta_0/(2g)$.

## Partie II — Obtention du plomb à partir du minerai

Thermochimie du grillage de la galène puis réduction de l'oxyde. **Rappel de cours** : $\Delta_r H^\circ = \sum\nu_i\Delta_f H_i^\circ$, $\Delta_r S^\circ = \sum\nu_i S_i^\circ$ ; $\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ$ et $K^\circ = \exp(-\Delta_r G^\circ/RT)$ ; loi de van't Hoff $\mathrm{d}\ln K^\circ/\mathrm{d}T = \Delta_r H^\circ/(RT^2)$ ; quotient de réaction avec activités des solides = 1 et $p_i = x_i P$ ; changement d'état à $T_f$ : saut de $\Delta_{fus}H^\circ$ et $\Delta_{fus}S^\circ = \Delta_{fus}H^\circ/T_f$.

### Q24
> [!INDICATION]
> Quel composé change d'état à 1 161 K ? (PbO ; PbS fond à 1 387 K.) Pour $T > 1\,161$ K, PbO est liquide : ajouter $\Delta_{fus}H^\circ(\mathrm{PbO})$ à $\Delta_f H^\circ(\mathrm{PbO,s})$ et $\Delta_{fus}H^\circ/T_f$ à $S^\circ(\mathrm{PbO,s})$.

#### Solution
La discontinuité vient du changement d'état de PbO en 1 161 K. Pour $T > 1\,161$ K (PbS solide, PbO liquide à 1 273 K) :

$$\Delta_r H_1^\circ = [-219{,}0 + 11{,}7] + (-296{,}8) - (-120{,}4)$$

$$\boxed{\Delta_r H_1^\circ \approx -383{,}7\ \mathrm{kJ\cdot mol^{-1}}}$$

avec $S^\circ(\mathrm{PbO,l}) = 66{,}5 + \dfrac{11\,700}{1\,161} \approx 76{,}6\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$ :

$$\Delta_r S_1^\circ = 76{,}6 + 248{,}2 - 91{,}2 - \frac{3}{2}\times 205{,}2$$

$$\boxed{\Delta_r S_1^\circ \approx -74{,}2\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}}$$

### Q25
> [!INDICATION]
> Signe de $\Delta_r H_1^\circ$ ? Comparer les moles de gaz réactifs et produits pour $\Delta_r S_1^\circ$.

#### Solution
$\Delta_r H_1^\circ < 0$ : réaction **exothermique**. $\Delta_r S_1^\circ < 0$ : on passe de $\frac{3}{2}$ mol de gaz à 1 mol de gaz, l'entropie diminue — cohérent.

### Q26
> [!INDICATION]
> Loi de van't Hoff avec $\Delta_r H_1^\circ < 0$ : que devient $K^\circ$ quand $T$ augmente ?

> [!INDICATION]
> Retrouver le même sens qualitativement avec le principe de Le Chatelier (réaction exothermique).

#### Solution
$\dfrac{\mathrm{d}\ln K^\circ}{\mathrm{d}T} = \dfrac{\Delta_r H_1^\circ}{RT^2} < 0$ : $K^\circ$ diminue quand $T$ augmente ; l'équilibre est déplacé dans le **sens inverse** (endothermique).

### Q27
> [!INDICATION]
> $\Delta_r G_1^\circ(T) = \Delta_r H_1^\circ - T\Delta_r S_1^\circ$, avec les valeurs de Q24.

#### Solution
$$\boxed{\Delta_r G_1^\circ(T) = -383{,}7 + 0{,}0742\,T\ \ \mathrm{kJ\cdot mol^{-1}}}\quad(T > 1\,161\ \mathrm{K})$$

### Q28
> [!INDICATION]
> $K^\circ = \exp(-\Delta_r G^\circ/RT)$ à $T = 1\,273$ K. conclurer sur le caractère total.

#### Solution
$\Delta_r G_1^\circ(1\,273) \approx -289\ \mathrm{kJ\cdot mol^{-1}}$ :

$$K_1^\circ = \exp\left(\frac{2{,}89\times 10^5}{8{,}31\times 1\,273}\right)$$

$$\boxed{K_1^\circ(1\,273\ \mathrm{K}) \approx 7{,}5\times 10^{11} \gg 1}$$

Réaction quasi totale dans le sens direct.

### Q29
> [!INDICATION]
> Activités des solides = 1 ; pressions partielles $p_i = (n_i/N)P$ ; $p^\circ = 1$ bar.

#### Solution
$$Q = \frac{p_{\mathrm{SO_2}}/p^\circ}{(p_{\mathrm{O_2}}/p^\circ)^{3/2}}$$

$$\boxed{Q = \frac{n'\sqrt{N}}{n^{3/2}\sqrt{P}}}\quad(P\ \text{en bar})$$

### Q30
> [!INDICATION]
> Sens de variation de $Q$ avec $P$ ; penser au nombre de moles de gaz (Le Chatelier).

#### Solution
$Q \propto P^{-1/2}$ : si $P$ augmente, $Q$ diminue, $Q < K^\circ$ : évolution dans le **sens direct** (moins de moles de gaz, $\frac{3}{2} \to 1$).

### Q31
> [!INDICATION]
> Le diazote augmente $N$ sans réagir : effet sur $Q$ à $T$, $P$ fixés ? Pourquoi l'air plutôt que O₂ pur en industrie ?

#### Solution
$Q \propto \sqrt{N}$ : le diazote **défavorise** la réaction directe (dilution inerte). L'air est utilisé pour son **coût nul, sa disponibilité et la sécurité** (O₂ pur = comburant dangereux).

### Q32
> [!INDICATION]
> Bilan enthalpique adiabatique : $\Delta_r H^\circ(1\,273) + \Delta C_p(T_f - 1\,273) = 0$ avec les $C_p^\circ$ à 1 273 K ; le N₂ inerte se compense. Interpréter le résultat et le choix du côté bas du domaine 950–1 114 °C.

#### Solution
$\Delta C_p = 45{,}8 + 39{,}9 - 49{,}5 - \frac{3}{2}\times 29{,}4 = -7{,}9\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$ :

$$T_f = 1\,273 + \frac{3{,}84\times 10^5}{7{,}9} \approx 5{,}0\times 10^4\ \mathrm{K}$$

**Grillage non réalisable en adiabatique** (température absurde ; la chaleur est en pratique évacuée). On travaille du côté bas du domaine pour limiter l'exothermicité et rester sous la fusion de PbS (1 387 K = 1 114 °C), tout en restant au-dessus de 950 °C (décomposition du phosphate de plomb).

### Q33
> [!INDICATION]
> $K_2^\circ = \exp(-\Delta_r G_2^\circ/RT)$ avec $\Delta_r G_2^\circ(873) = 54{,}1 - 0{,}221\times 873$ en kJ/mol.

#### Solution
$\Delta_r G_2^\circ(873) \approx -139\ \mathrm{kJ\cdot mol^{-1}}$ :

$$K_2^\circ = \exp\left(\frac{1{,}39\times 10^5}{8{,}31\times 873}\right)$$

$$\boxed{K_2^\circ(873\ \mathrm{K}) \approx 2\times 10^8 \gg 1}$$

Réduction quasi totale dans le sens direct.

> [!METHODE]
> Thermochimie : repérer d'abord les changements d'état (sauts de $\Delta_{fus}H^\circ$), puis $\Delta_r G^\circ(T) = \Delta_r H^\circ - T\Delta_r S^\circ$, $K^\circ = \exp(-\Delta_r G^\circ/RT)$, van't Hoff pour le sens de déplacement, quotient de réaction avec $p_i = x_iP$.

#### Compléments de cours — Partie II (thermochimie des réactions de grillage et de réduction)

**Grandeurs de réaction.** $\Delta_r H^\circ = \sum \nu_i \Delta_f H_i^\circ$ (produits $-$ réactifs), idem pour $S^\circ$. À un changement d'état à $T_f$ : $\Delta_{fus}S^\circ = \Delta_{fus}H^\circ/T_f$. **Loi de van't Hoff** : $\mathrm{d}\ln K^\circ/\mathrm{d}T = \Delta_r H^\circ/(RT^2)$ — une réaction exothermique est défavorisée par une hausse de température ; une augmentation de pression favorise le sens qui diminue le nombre de moles de gaz. **Quotient de réaction** : solides et liquides purs ont une activité de 1 ; $p_i = x_i P$. **Bilan adiabatique** : $\Delta H = 0$ entre l'état initial et l'état final, avec $\Delta C_p$ supposé constant (les inertes se compensent s'ils sont présents des deux côtés).

## Partie III — Toxicité

Diagramme potentiel-pH et solubilité du plomb. **Rappel de cours** : un métal est oxordable si le potentiel du couple $\mathrm{M^{n+}/M}$ est inférieur à celui du couple oxydant (H⁺/H₂ à 0 V, O₂/H₂O à +1,23 V) ; produit de solubilité $K_s$ et $K_w = [\mathrm{H^+}][\mathrm{HO^-}] = 10^{-14}$ à 25 °C ; la solubilité totale est la somme des concentrations de toutes les espèces dissoutes.

### Q34
> [!INDICATION]
> Sur le diagramme, le plomb métal est en bas (immunité). Quelles couples redox impliquer avec H⁺ (non aéré) puis avec O₂ dissous (aéré) en milieu acide ?

#### Solution
En milieu acide : $\mathrm{Pb(s)} + 2\mathrm{H^+} \to \mathrm{Pb^{2+}} + \mathrm{H_2(g)}$ (car $E^\circ(\mathrm{Pb^{2+}/Pb}) \approx -0{,}13\ \mathrm{V} < 0$). En eau **acide aérée** :

$$2\mathrm{Pb(s)} + \mathrm{O_2(g)} + 4\mathrm{H^+} \to 2\mathrm{Pb^{2+}} + 2\mathrm{H_2O}$$

($E^\circ(\mathrm{O_2/H_2O}) = +1{,}23\ \mathrm{V}$ : oxydation très favorisée).

### Q35
> [!INDICATION]
> Le gésier est fortement acide : quelle réaction de Q34 s'y produit ? Que devient Pb²⁺ dans l'organisme ?

#### Solution
Dans le gésier acide, $\mathrm{Pb} + 2\mathrm{H^+} \to \mathrm{Pb^{2+}} + \mathrm{H_2}$ : les grenailles se dissolvent, $\mathrm{Pb^{2+}}$ passe dans le sang et se fixe sur les os (substitution à $\mathrm{Ca^{2+}}$, demi-vie 20 ans) : **saturnisme**.

### Q36
> [!INDICATION]
> $s = [\mathrm{Pb^{2+}}] + [\mathrm{HPbO_2^-}]$ ; exprimer chaque terme en fonction de $[\mathrm{H^+}]$ avec $K_{s1}$, $K_{s2}$, $K_w$. Le minimum s'obtient pour $\mathrm{d}s/\mathrm{d}pH = 0$. Convertir en µg/L avec $M(\mathrm{Pb}) = 207{,}2\ \mathrm{g\cdot mol^{-1}}$.

> [!INDICATION]
> Au minimum, on a la relation $[\mathrm{HPbO_2^-}] = 2[\mathrm{Pb^{2+}}]$ (conséquence de la dérivation), ce qui simplifie le calcul.

#### Solution
$$[\mathrm{Pb^{2+}}] = \frac{K_{s1}[\mathrm{H^+}]^2}{K_w^2} = 10^{13{,}6-2pH} \qquad [\mathrm{HPbO_2^-}] = \frac{K_{s2}}{[\mathrm{H^+}]} = 10^{pH-15{,}4}$$

$$\boxed{s(pH) = 10^{13{,}6-2pH} + 10^{pH-15{,}4}\ \ \mathrm{mol\cdot L^{-1}}}$$

Minimum pour $2\times 10^{13{,}6-2pH} = 10^{pH-15{,}4}$ :

$$\boxed{pH_{min} = \frac{2pK_w + pK_{s2} - pK_{s1} + \log 2}{3} \approx 9{,}8}$$

$$s_{min} \approx 3{,}5\times 10^{-6}\ \mathrm{mol\cdot L^{-1}}$$

$$\boxed{s_{min} \approx 3{,}5\times 10^{-6}\times 207{,}2\ \mathrm{g\cdot L^{-1}} \approx 7{,}2\times 10^2\ \mu\mathrm{g\cdot L^{-1}}}$$

> [!PIEGE]
> Ne pas oublier le $K_w^2$ au dénominateur pour $[\mathrm{Pb^{2+}}] = K_{s1}/[\mathrm{HO^-}]^2$ : c'est lui qui fait apparaître $10^{2pK_w}$ et décale le pH optimal vers la basicité.

## Partie IV — Obtention de la grenaille de plomb

Thermodynamique de la germination : principes, enthalpie libre, germe sphérique. **Rappel de cours** : $G = U + PV - TS$, $\mathrm{d}G = -S\mathrm{d}T + V\mathrm{d}P + \delta W^* - T\delta S_c$ ; à $T$, $P$ fixés et sans travail autre que la pression, $\mathrm{d}G = -T\delta S_c \leq 0$ ; à l'équilibre entre phases à $T_f$, $g_s^\circ = g_l^\circ$ et $\Delta_{fus}S^\circ = \Delta_{fus}H^\circ/T_f$.

### Q37
> [!INDICATION]
> Le plomb fond vers 300 °C bien que $T_f = 323\ °\mathrm{C}$ : penser à la surfusion (50 °C sous $T_f$). Pourquoi rester proche de $T_f$ ?

#### Solution
On chauffe juste au-dessus de ~300 °C : la **surfusion** permet au plomb de rester liquide jusqu'à 50 °C sous $T_f$. Rester proche de $T_f$ limite les **vapeurs nocives** et l'oxydation tout en assurant l'écoulement à travers la grille calibrée.

### Q38
> [!INDICATION]
> Rôle mécanique de Sb et As (dureté) ; comparer la température du bain (~300–327 °C) à $T_f(\mathrm{Sb}) = 630\ °\mathrm{C}$ et $T_s(\mathrm{As}) = 614\ °\mathrm{C}$ : états physiques ?

#### Solution
Sb et As **durcissent** le plomb (alliage à ~8 % en masse). À la température du bain, ils sont tous deux **solides** (non fondus, non sublimés), en suspension : ce sont des **germes de cristallisation**.

### Q39
> [!INDICATION]
> Écrire les deux principes sous forme intégrale puis infinitésimale pour un système fermé immobile ; ne pas oublier le terme de création d'entropie.

#### Solution
$$\Delta U = W + Q \qquad \mathrm{d}U = \delta W + \delta Q$$

$$\Delta S = S_e + S_c \qquad \mathrm{d}S = \frac{\delta Q}{T} + \delta S_c \ \ (\delta S_c \geq 0)$$

### Q40
> [!INDICATION]
> $G = U + PV - TS$ ; différentier, introduire $\mathrm{d}U = \delta Q - P\mathrm{d}V + \delta W^*$ et $\mathrm{d}S = \delta Q/T + \delta S_c$. Conclure à $T$, $P$ constantes sans $\delta W^*$.

#### Solution
$$\mathrm{d}G = -S\,\mathrm{d}T + V\,\mathrm{d}P + \delta W^* - T\,\delta S_c$$

À $T$, $P$ constantes et $\delta W^* = 0$ : $\mathrm{d}G = -T\delta S_c \leq 0$. **Critère** : $\mathrm{d}G \leq 0$.

### Q41
> [!INDICATION]
> À $T_f$, coexistence des deux phases à l'équilibre : égalité de quoi ? $\Delta_{fus}S^\circ = \Delta_{fus}H^\circ/T_f$.

#### Solution
$$\boxed{g_s^\circ(T_f) = g_l^\circ(T_f)}$$

$$\Delta_{fus}S^\circ = \frac{4\,810}{596} \approx 8{,}1\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$$

### Q42
> [!INDICATION]
> $g_l^\circ - g_s^\circ = \Delta_{fus}H^\circ_m - T\Delta_{fus}S^\circ_m = \Delta_{fus}H^\circ_m(1 - T/T_f)$ avec $\Delta_{fus}H^\circ_m = \Delta_{fus}H^\circ/M$. Tracer : droite nulle en $T_f$.

#### Solution
$$\boxed{g_s^\circ - g_l^\circ = -\frac{4\,810}{0{,}207\,2}\left(1 - \frac{T}{596}\right) = -23\,215\left(1 - \frac{T}{596}\right)\ \mathrm{J\cdot kg^{-1}}}$$

Courbe (1) : droite croissante, nulle en 596 K, **négative en dessous** (le solide est stable sous $T_f$).

### Q43
> [!INDICATION]
> À $T = T_f$, $g_s^\circ = g_l^\circ$ : simplifier $G(r)$, dériver par rapport à $r$. Que vaut le signe de $\mathrm{d}G$ pour $\mathrm{d}r > 0$ ?

#### Solution
$$G(r) = g^\circ m + 4\pi\sigma_{sl}r^2 \qquad \mathrm{d}G = 8\pi\sigma_{sl}\,r\,\mathrm{d}r > 0$$

$G(r)$ strictement croissante : la croissance du germe est défavorisée à $T_f$.

### Q44
> [!INDICATION]
> Pour $T < T_f$, $g_s^\circ - g_l^\circ < 0$ : $G(r)$ contient un terme en $r^3$ négatif et un terme en $r^2$ positif. Dériver, trouver le maximum $r^*$.

#### Solution
$$G(r) = g_l^\circ m + \frac{4}{3}\pi\rho(g_s^\circ - g_l^\circ)r^3 + 4\pi\sigma_{sl}r^2$$

$$\mathrm{d}G = 4\pi r\left[\rho(g_s^\circ - g_l^\circ)r + 2\sigma_{sl}\right]\mathrm{d}r$$

$G(r)$ **non monotone** : maximum en $r^* = \dfrac{2\sigma_{sl}}{\rho(g_l^\circ - g_s^\circ)}$ (barrière de germination).

### Q45
> [!INDICATION]
> $\mathrm{d}G = (\partial G/\partial r)\mathrm{d}r \leq 0$ avec $\mathrm{d}r > 0$ exige $\partial G/\partial r \leq 0$ : résoudre l'inéquation en $r$. Condition sur $T$ ?

> [!INDICATION]
> L'inéquation $\rho(g_s^\circ - g_l^\circ)r + 2\sigma_{sl} \leq 0$ n'a de solution $r > 0$ que si $g_s^\circ - g_l^\circ < 0$, c'est-à-dire $T < T_f$.

#### Solution
La cristallisation n'a lieu que si $T < T_f$ et :

$$\boxed{r \geq r_c = \frac{2\sigma_{sl}}{\rho\,(g_l^\circ - g_s^\circ)}}$$

### Q46
> [!INDICATION]
> $r_c = \dfrac{2\times 0{,}460}{11\,350\times 23\,215(1 - T/596)}$ avec $T$ en K (285 °C = 558 K, 300 °C = 573 K, 323 °C = 596 K).

#### Solution
$$\boxed{r_c(285\ °\mathrm{C}) \approx 55\ \mathrm{nm} \qquad r_c(300\ °\mathrm{C}) \approx 90\ \mathrm{nm} \qquad r_c(323\ °\mathrm{C}) = +\infty}$$

### Q47
> [!INDICATION]
> Sans germe, $r$ part de 0 où $\partial G/\partial r > 0$ : la barrière est infranchissable (surfusion). Quel rôle jouent les impuretés solides (Sb, As) ?

#### Solution
Sans germe solide, aucun germe de rayon $r < r_c$ ne peut croître ($\mathrm{d}G > 0$) : la cristallisation spontanée est impossible, d'où la **surfusion**. Les particules solides d'antimoine et d'arsenic servent de **germes hétérogènes** qui abaissent la barrière et déclenchent la solidification.

### Q48
> [!INDICATION]
> Sur la courbe (1), plus $T$ est basse sous $T_f$, plus $g_l^\circ - g_s^\circ$ est grand, donc plus $r_c$ est petit. Interpréter la figure 7 (palier à 323 °C, récalescence en cas de surfusion).

#### Solution
Plus la surfusion est forte (T basse sous $T_f$), plus $r_c$ est petit : la cristallisation est **d'autant plus facile**. Figure 7 : palier à 323 °C tant que liquide et solide coexistent ; avec surfusion, le liquide descend sous 323 °C (métastable) puis la cristallisation dégage la chaleur latente → **récalescence** (remontée à 323 °C) avant le palier.

> [!METHODE]
> Germination homogène : $G(r) = g_l m + \frac{4}{3}\pi\rho(g_s-g_l)r^3 + 4\pi\sigma r^2$ ; barrière en $r_c = 2\sigma/(\rho(g_l-g_s))$ ; $r_c \to \infty$ à $T_f$ et diminue quand $T$ s'abaisse (surfusion) ; les germes solides (impuretés) déclenchent la cristallisation.

#### Compléments de cours — Partie IV (principes et germination)

**Premier et deuxième principes.** $\mathrm{d}U = \delta W + \delta Q$ ; $\mathrm{d}S = \delta Q/T + \delta S_c$ avec $\delta S_c \geq 0$ (nul si réversible). **Enthalpie libre** $G = U + PV - TS$ : à $T$, $P$ fixés, $\mathrm{d}G = \delta W^* - T\delta S_c$, d'où le critère $\mathrm{d}G \leq 0$ sans travail autre que la pression. **Changement d'état pur** : à $T_f$, $g_s = g_l$ ; $\Delta_{fus}S = \Delta_{fus}H/T_f$ ; en dessous, $g_l - g_s = \Delta_{fus}H_m(1 - T/T_f) > 0$. **Germination homogène d'une sphère** : le terme de volume ($\propto r^3$, négatif sous $T_f$) s'oppose au terme de surface ($\propto r^2$, positif) ; barrière de hauteur finie seulement sous $T_f$, de rayon critique $r_c = 2\sigma/(\rho\Delta g)$.

## Bilan

**Méthodes à retenir** :

- **Traînée quadratique (Partie I)** : vitesse caractéristique $v_\infty = \sqrt{2mg/(\rho_a\pi R^2 C_D)}$ ; tant que $v \gg v_\infty$, phase rectiligne avec $v = v_0\mathrm{e}^{-X'/D}$, $D = v_\infty^2/g$ ; puis phase gravitaire ; chute verticale finale à $v_\infty$ (« mur aérodynamique »). Modèle gravitaire valable seulement si $v_0 \ll v_\infty$ (parabole, portée max à 45°). Ici $v_0/v_\infty \approx 11$–$17$ : portées maximales ≈ 140–270 m, portées utiles 35–40 m.
- **Thermochimie (Partie II)** : sauts de $\Delta_r H^\circ$, $\Delta_r S^\circ$ aux changements d'état ; $\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ$ ; $K^\circ = \exp(-\Delta_r G^\circ/RT)$ ($7{,}5\times 10^{11}$ à 1 273 K pour le grillage, $2\times 10^8$ à 873 K pour la réduction) ; van't Hoff ; quotient $Q = n'\sqrt{N}/(n^{3/2}\sqrt{P})$ ; bilan adiabatique $\Delta H = 0$ avec $\Delta C_p$.
- **Diagrammes E-pH et solubilité (Partie III)** : oxydation de Pb en milieu acide, surtout aéré (O₂) ; $s(pH) = 10^{13{,}6-2pH} + 10^{pH-15{,}4}$, minimum à $pH \approx 9{,}8$, $s_{min} \approx 7{,}2\times 10^2\ \mu\mathrm{g\cdot L^{-1}}$.
- **Germination (Partie IV)** : $\mathrm{d}G \leq 0$ à $T$, $P$ fixés ; $g_s - g_l = -\frac{\Delta_{fus}H}{M}(1-T/T_f)$ ; rayon critique $r_c = 2\sigma_{sl}/(\rho(g_l-g_s))$ : 55 nm à 285 °C, 90 nm à 300 °C, infini à $T_f$ ; surfusion et germes solides (Sb, As).

**Pré-requis à revoir** : dynamique du point et changement de variable $\mathrm{d}v/\mathrm{d}t = v\,\mathrm{d}v/\mathrm{d}x$ ; thermochimie (lois de Hess, van't Hoff, quotient de réaction, bilans adiabatiques) ; produits de solubilité et diagrammes E-pH ; premier/deuxième principes et enthalpie libre.

**Questions classiques transposables** : Q2/Q10 (rapport traînée/poids et $v_\infty$), Q6–Q8 (portée gravitaire et tableau), Q13–Q14 (freinage exponentiel et énergies), Q24/Q28 (changement d'état et constante d'équilibre), Q29–Q32 (quotient de réaction, Le Chatelier, bilan adiabatique), Q36 (solubilité amphotère et minimum), Q43–Q46 (germination, rayon critique).

**Limites** : figures 1 à 7 non OCRisées (Q22, Q23 traités par les formules de l'énoncé, valeurs déduites) ; le « 10 $v_\infty$ » de Q14 est un artefact de l'extraction (la distance $d$ du tableau correspond à $D\ln(v_0/v_\infty)$) ; la formule de $\theta_{max}$ en Q22, partiellement dégradée, a été interprétée sous la forme la plus standard — la revue détaille ces points.

**Grandeurs numériques de référence du sujet** (à vérifier dans vos calculs) : tableau 1 — $m_5 = 0{,}16$ g, $X_M = 15$ km, $H_M = 3{,}7$ km, $v_\infty = 33/29/22\ \mathrm{m\cdot s^{-1}}$ ; tableau 2 — $D = 110/84/50$ m, $v_0/v_\infty = 11/13/17$, $d = 275/220/140$ m, $v_u = 270/240/170\ \mathrm{m\cdot s^{-1}}$, $E_c = 13{,}5/4{,}5/0{,}45$ J ; Q21 — $X_M(16°) \approx 270/210/140$ m ; Q22 — $\theta_{max} \approx 22°/22°/21°$ ; Q28 — $K_1^\circ \approx 7{,}5\times 10^{11}$ ; Q33 — $K_2^\circ \approx 2\times 10^8$ ; Q36 — $pH_{min} \approx 9{,}8$, $s_{min} \approx 7{,}2\times 10^2\ \mu\mathrm{g\cdot L^{-1}}$ ; Q41 — $\Delta_{fus}S^\circ \approx 8{,}1\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$ ; Q46 — $r_c \approx 55/90/\infty$ nm à 285/300/323 °C.
