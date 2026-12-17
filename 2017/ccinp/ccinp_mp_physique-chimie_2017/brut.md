# CCINP MP — Physique-chimie 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de Physique-Chimie du concours CCINP, filière MP, session 2017 (mercredi 3 mai, 8 h – 12 h, calculatrices autorisées). Le sujet, intitulé « Chasse au plomb », comporte **quatre parties toutes indépendantes** et **48 questions** :

- **Partie I — Trajectoires des plombs d'une cartouche (Q1 à Q23)** : dynamique du point soumis à une traînée quadratique, modèle gravitaire (portée, hauteur maximale), modèle de Tartaglia (phase rectiligne initiale, phase gravitaire intermédiaire, chute verticale finale), vitesse caractéristique $v_\infty$, tableaux numériques et portées utiles ;
- **Partie II — Obtention du plomb à partir du minerai (Q24 à Q33)** : thermochimie du grillage de la galène PbS et de la réduction de PbO par le carbone (enthalpie et entropie de réaction, enthalpie libre, constante d'équilibre, quotient de réaction, bilan adiabatique) ;
- **Partie III — Toxicité (Q34 à Q36)** : diagramme potentiel-pH du plomb, dissolution du plomb en milieu acide et acide aéré, solubilité en fonction du pH ;
- **Partie IV — Obtention de la grenaille de plomb (Q37 à Q48)** : principes de la thermodynamique, enthalpie libre et critère d'évolution, germination du plomb (germe sphérique, rayon critique, surfusion, rôle des germes solides d'antimoine et d'arsenic).

**Limite de la source** : le sujet a été extrait en texte sans OCR fiable ; les figures 1 à 7 sont des images sans texte. Pour les questions qui s'y appuient (notamment Q22 et Q23), la méthode est donnée et la réponse déductible des formules de l'énoncé est indiquée, avec la limite signalée (voir la revue).

## Partie I — Trajectoires des plombs d'une cartouche

Données : $\vec{g} = -g\,\vec{j}$ avec $g = 9{,}81\ \mathrm{m\cdot s^{-2}}$, $\rho = 11\,350\ \mathrm{kg\cdot m^{-3}}$, $\rho_a = 1{,}23\ \mathrm{kg\cdot m^{-3}}$, $v_0 = 380\ \mathrm{m\cdot s^{-1}}$, traînée $\vec{F}_D = -\frac{1}{2}\rho_a S C_D\, v\,\vec{v}$ avec $S = \pi R^2$ et $C_D \approx 0{,}44$. On néglige la poussée d'Archimède.

### Q1
#### Solution
Bilan des forces sur le plomb de masse $m$ : le poids $m\vec{g}$ et la traînée aérodynamique $\vec{F}_D$. Le théorème de la résultante cinétique dans le référentiel terrestre supposé galiléen s'écrit :

$$m\frac{\mathrm{d}\vec{v}}{\mathrm{d}t} = m\vec{g} - \frac{1}{2}\rho_a\pi R^2 C_D\, v\,\vec{v}$$

### Q2
#### Solution
Négliger le frottement devant le poids exige $\frac{1}{2}\rho_a\pi R^2 C_D v^2 \ll mg$, soit :

$$v_0 \ll \sqrt{\frac{2mg}{\rho_a \pi R^2 C_D}}$$

On pose par la suite :

$$\boxed{v_\infty = \sqrt{\frac{2mg}{\rho_a \pi R^2 C_D}}}$$

### Q3
#### Solution
Dans la base cartésienne $(O,\vec{i},\vec{j})$ (OX horizontal, OZ vertical ascendant, $\vec{g} = -g\,\vec{j}$), avec $\vec{v} = v_x\vec{i} + v_z\vec{j}$ et $v = \sqrt{v_x^2+v_z^2}$ :

$$m\frac{\mathrm{d}v_x}{\mathrm{d}t} = -\frac{1}{2}\rho_a\pi R^2 C_D\, v\, v_x$$

$$m\frac{\mathrm{d}v_z}{\mathrm{d}t} = -mg - \frac{1}{2}\rho_a\pi R^2 C_D\, v\, v_z$$

### Q4
#### Solution
Sans frottement fluide ($\vec{F}_D = \vec{0}$), avec $\vec{v}(0) = v_0(\cos\theta_0\,\vec{i} + \sin\theta_0\,\vec{j})$ et $\vec{r}(0) = \vec{0}$ :

$$v_x(t) = v_0\cos\theta_0$$

$$v_z(t) = v_0\sin\theta_0 - gt$$

$$x(t) = v_0 t\cos\theta_0$$

$$z(t) = v_0 t\sin\theta_0 - \frac{1}{2}gt^2$$

### Q5
#### Solution
En éliminant le temps, $z = x\tan\theta_0 - \dfrac{g x^2}{2v_0^2\cos^2\theta_0}$ : la trajectoire **gravitaire** est une **parabole**.

### Q6
#### Solution
La portée est atteinte pour $z = 0$, soit $t = \dfrac{2v_0\sin\theta_0}{g}$ :

$$\boxed{X_M = \frac{v_0^2\sin(2\theta_0)}{g}}$$

Le sommet est atteint pour $\mathrm{d}v_z/\mathrm{d}t = 0$, soit $t = \dfrac{v_0\sin\theta_0}{g}$ :

$$\boxed{H_M = \frac{v_0^2\sin^2\theta_0}{2g}}$$

### Q7
#### Solution
$\sin(2\theta_0)$ est maximal pour $2\theta_0 = 90°$ :

$$\boxed{\theta_0 = 45°}$$

### Q8
#### Solution
La masse vaut $m = \rho\frac{4}{3}\pi R^3$ et $v_\infty = \sqrt{\dfrac{8\rho g R}{3\rho_a C_D}}$. À $\theta_0 = 45°$ : $X_M = \dfrac{v_0^2}{g} = \dfrac{380^2}{9{,}81} \approx 1{,}47\times 10^4\ \mathrm{m}$ et $H_M = \dfrac{v_0^2}{4g} \approx 3{,}68\times 10^3\ \mathrm{m}$, indépendantes du plomb dans ce modèle. Tableau complété à deux chiffres significatifs :

| n° du plomb | 1 | 5 | 10 |
|---|---|---|---|
| Rayon (mm) | 2,0 | 1,5 | 0,875 |
| Masse (g) | 0,38 | **0,16** | 0,031 |
| Portée $X_M$ (km) | **15** | **15** | **15** |
| Hauteur $H_M$ (km) | **3,7** | **3,7** | **3,7** |
| $v_\infty$ (m·s⁻¹) | 33 | **29** | 22 |

### Q9
#### Solution
La règle du document 1 (diamètre × 100) donne une zone dangereuse de 400 m (n° 1, diamètre 4 mm), 300 m (n° 5, 3 mm) et 175 m (n° 10, 1,75 mm), et une portée utile de 35 à 40 m. Le modèle gravitaire prévoit $X_M \approx 15$ km, soit **30 à 80 fois plus** : il surestime considérablement la portée. Il faut l'abandonner car $v_0/v_\infty \approx 11$ à $17 \gg 1$ : la traînée domine largement le poids. Autre facteur : la **dispersion de la gerbe** (vitesses et angles initiaux dispersés).

### Q10
#### Solution
Le rapport traînée/poids vaut $\dfrac{\frac{1}{2}\rho_a\pi R^2 C_D v^2}{mg} = \left(\dfrac{v}{v_\infty}\right)^2$. Avec $v \approx v_0$ et $v_0/v_\infty \approx 11$ à $17$ :

$$\left(\frac{v_0}{v_\infty}\right)^2 \approx 130 \text{ à } 300 \gg 1$$

Le poids est négligeable devant la traînée en phase initiale.

### Q11
#### Solution
En phase rectiligne, en projetant sur OX′ et en négligeant le poids : $m\dfrac{\mathrm{d}v}{\mathrm{d}t} = -\dfrac{1}{2}\rho_a\pi R^2 C_D v^2$. Avec $\dfrac{\mathrm{d}v}{\mathrm{d}t} = v\dfrac{\mathrm{d}v}{\mathrm{d}X'}$ :

$$\frac{\mathrm{d}v}{\mathrm{d}X'} = -\frac{\rho_a\pi R^2 C_D}{2m}\,v = -\frac{g}{v_\infty^2}\,v$$

$$\boxed{\frac{\mathrm{d}\vec{v}}{\mathrm{d}X'} = -\frac{g}{v_\infty^2}\vec{v} = -\frac{1}{D}\vec{v} \quad\text{avec}\quad D = \frac{v_\infty^2}{g}}$$

### Q12
#### Solution
$[D] = \dfrac{[v^2]}{[g]} = \dfrac{\mathrm{m^2\cdot s^{-2}}}{\mathrm{m\cdot s^{-2}}}$ :

$$\boxed{[D] = \mathrm{L}\ \text{(une longueur)}}$$

### Q13
#### Solution
$$\boxed{v(X') = v_0\,\mathrm{e}^{-X'/D}}$$

$D = \dfrac{v_\infty^2}{g} = \dfrac{2m}{\rho_a\pi R^2 C_D}$ est la **distance caractéristique de freinage** : après la distance $D$, la vitesse est divisée par $e$.

### Q14
#### Solution
On a $D = v_\infty^2/g$, $v(X') = v_0\mathrm{e}^{-X'/D}$. La distance $d$ au bout de laquelle la vitesse vaut $v_\infty$ vaut $d = D\ln(v_0/v_\infty)$ (les valeurs 275 m et 140 m du tableau correspondent à cette formule). La vitesse après 40 m vaut $v_u = v_0\mathrm{e}^{-40/D}$ et $E_c = \frac{1}{2}mv_u^2$. Tableau complété à deux chiffres significatifs :

| n° du plomb | 1 | 5 | 10 |
|---|---|---|---|
| $D$ (m) | 110 | **84** | 50 |
| $v_0/v_\infty$ | 11 | **13** | 17 |
| $d$ (m) | 275 | **220** | 140 |
| $v_u$ (m·s⁻¹) | 270 | **240** | 170 |
| $E_c$ (J) | 13,5 | **4,5** | 0,45 |

### Q15
#### Solution
La **portée utile** est la distance maximale à laquelle le tir reste efficace : assez de plombs atteignent la cible avec une énergie cinétique suffisante pour tuer le gibier (le document 1 annonce 35 à 40 m).

### Q16
#### Solution
Deux plombs n° 1 à 40 m apportent $2\times 13{,}5 = 27$ J. Il faudrait donc environ :

$$\frac{27}{4{,}5} \approx 6 \text{ plombs n° 5}$$

$$\frac{27}{0{,}45} \approx 60 \text{ plombs n° 10}$$

L'énergie cinétique d'un plomb varie comme $E_c(x) = E_c(0)\mathrm{e}^{-2x/D}$ : elle chute d'un facteur $e$ sur la distance $D/2$ (50 à 110 m). La létalité n'est assurée que sur quelques dizaines de mètres, de l'ordre de $D/3$ : **portée utile ≈ 35–40 m**, très inférieure à la portée maximale.

### Q17
#### Solution
Les portées utiles (35–40 m) sont très inférieures aux zones dangereuses du document 1 (175–400 m) : le danger persiste bien au-delà de l'efficacité du tir. Pour le fer doux ($\rho' = 7\,600\ \mathrm{kg\cdot m^{-3}} < \rho$), à diamètre égal la masse est plus faible donc $D = \dfrac{2m}{\rho_a\pi R^2 C_D}$ est plus petit : le freinage est plus rapide et la portée dangereuse plus faible, d'où des **billes plus grosses** pour compenser. En cas d'**agglutination**, les billes forment un projectile de masse bien supérieure, donc de $D$ bien plus grand : elles restent dangereuses à des distances beaucoup plus grandes.

### Q18
#### Solution
La troisième phase est la **chute quasi verticale** du plomb : la trajectoire est devenue verticale et la vitesse tend vers la vitesse limite de chute.

### Q19
#### Solution
En chute verticale descendante (composante $v > 0$ vers le bas) : $m\dfrac{\mathrm{d}v}{\mathrm{d}t} = -mg + \dfrac{1}{2}\rho_a\pi R^2 C_D v^2$. La vitesse limite est atteinte pour $\mathrm{d}v/\mathrm{d}t = 0$ :

$$\boxed{v_\infty = \sqrt{\frac{2mg}{\rho_a\pi R^2 C_D}}}$$

La traînée, qui croît comme $v^2$, équilibre le poids : la vitesse de chute est **plafonnée** à $v_\infty$, comme butoir — d'où le terme de **« mur aérodynamique »**.

### Q20
#### Solution
En phase intermédiaire, la vitesse a diminué jusqu'à des valeurs de l'ordre de $v_\infty$ : la traînée ($\propto v^2$) et le poids sont du même ordre, la pesanteur n'est plus négligeable et gouverne à nouveau la trajectoire, quasi parabolique : c'est la **phase gravitaire**.

### Q21
#### Solution
$X_M \approx \dfrac{D\cos\theta_0}{2}\ln\left[1 + 4\left(\dfrac{v_0}{v_\infty}\right)^2\sin\theta_0\right]$ avec $\theta_0 = 16°$ ($\cos 16° \approx 0{,}961$, $\sin 16° \approx 0{,}276$) :

$$X_M(\text{n° }1) \approx 2{,}7\times 10^2\ \mathrm{m}$$

$$X_M(\text{n° }5) \approx 2{,}1\times 10^2\ \mathrm{m}$$

$$X_M(\text{n° }10) \approx 1{,}4\times 10^2\ \mathrm{m}$$

Soit environ **270 m, 210 m et 140 m**. Le document 1 annonce 400 m, 300 m et 175 m (règle diamètre × 100) : même ordre de grandeur, la règle grossière surestime un peu.

### Q22
#### Solution
La formule de l'énoncé donne $\theta_{max} \approx \arctan\sqrt{\dfrac{2\sqrt{2}(v_0/v_\infty)^2}{[1+2\sqrt{2}(v_0/v_\infty)^2]\ln[1+2\sqrt{2}(v_0/v_\infty)^2]}}$. Application numérique (la figure 3 est une image non lisible ; les valeurs sont déduites de la formule) :

$$\theta_{max}(\text{n° }1) \approx 22°$$

$$\theta_{max}(\text{n° }5) \approx 22°$$

$$\theta_{max}(\text{n° }10) \approx 21°$$

L'angle optimal est de l'ordre de **20–22°**, d'autant plus faible que $v_0/v_\infty$ est grand.

### Q23
#### Solution
Les portées maximales (obtenues ici par la formule de Q21 à $\theta_0 = \theta_{max}$ ; la figure 4, image non OCRisée, donne les trajectoires complètes) sont :

$$\boxed{X_M(\text{n° }1) \approx 2{,}7\times 10^2\ \mathrm{m}}$$

$$\boxed{X_M(\text{n° }5) \approx 2{,}2\times 10^2\ \mathrm{m}}$$

$$\boxed{X_M(\text{n° }10) \approx 1{,}4\times 10^2\ \mathrm{m}}$$

Elles sont du même ordre de grandeur que les zones dangereuses du document 1 (400, 300, 175 m), légèrement inférieures : la règle « diamètre × 100 » est une règle grossière cohérente avec le modèle de Tartaglia.

## Partie II — Obtention du plomb à partir du minerai

Données : $R = 8{,}31\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$, $\rho = 11\,350\ \mathrm{kg\cdot m^{-3}}$, $T_f(\mathrm{Pb}) = 596$ K, $T_f(\mathrm{PbO}) = 1\,161$ K, $T_f(\mathrm{PbS}) = 1\,387$ K ; données thermodynamiques à 298 K et capacités thermiques à 1 273 K selon l'énoncé. On suppose $\Delta_r H^\circ$ et $\Delta_r S^\circ$ indépendants de la température.

### Q24
#### Solution
À $T = 1\,161$ K, PbO change d'état (solide en dessous, liquide au-dessus) ; au-delà de 1 387 K, PbS fond à son tour. Les grandeurs de réaction présentent donc une discontinuité en 1 161 K (saut de $\Delta_{fus}H^\circ(\mathrm{PbO})$ et $\Delta_{fus}S^\circ(\mathrm{PbO})$). Pour $T > 1\,161$ K (grillage à 1 273 K, PbS solide et PbO liquide) :

$$\Delta_r H_1^\circ = [-219{,}0 + 11{,}7] + (-296{,}8) - (-120{,}4)$$

$$\boxed{\Delta_r H_1^\circ \approx -3{,}84\times 10^2\ \mathrm{kJ\cdot mol^{-1}}}\quad(-383{,}7\ \mathrm{kJ\cdot mol^{-1}})$$

avec $\Delta_{fus}S^\circ(\mathrm{PbO}) = \dfrac{11\,700}{1\,161} \approx 10{,}1\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$, donc $S^\circ(\mathrm{PbO,l}) \approx 76{,}6\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$ :

$$\Delta_r S_1^\circ = 76{,}6 + 248{,}2 - 91{,}2 - \frac{3}{2}\times 205{,}2$$

$$\boxed{\Delta_r S_1^\circ \approx -74\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}}\quad(-74{,}2\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}})$$

(Pour $T < 1\,161$ K, on trouverait $\Delta_r H_1^\circ = -395{,}4\ \mathrm{kJ\cdot mol^{-1}}$ et $\Delta_r S_1^\circ = -84{,}3\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$, PbO solide.)

### Q25
#### Solution
$\Delta_r H_1^\circ < 0$ : la réaction (1) est **exothermique**. $\Delta_r S_1^\circ < 0$ : on consomme $\frac{3}{2}$ mol de gaz (O₂) et on produit 1 mol de gaz (SO₂), le nombre de moles de gaz diminue, donc l'entropie diminue — signe cohérent.

### Q26
#### Solution
D'après la loi de van't Hoff, $\dfrac{\mathrm{d}\ln K^\circ}{\mathrm{d}T} = \dfrac{\Delta_r H_1^\circ}{RT^2} < 0$ : $K^\circ$ **diminue** quand $T$ augmente. Augmenter la température déplace l'équilibre dans le sens **inverse** (sens endothermique) : la réaction directe est défavorisée.

### Q27
#### Solution
Pour $T > 1\,161$ K :

$$\boxed{\Delta_r G_1^\circ(T) = \Delta_r H_1^\circ - T\Delta_r S_1^\circ = -383{,}7 + 0{,}0742\,T \ \ \mathrm{kJ\cdot mol^{-1}}}$$

### Q28
#### Solution
À $T = 1\,273$ K : $\Delta_r G_1^\circ = -383{,}7 + 0{,}0742\times 1\,273 \approx -289\ \mathrm{kJ\cdot mol^{-1}}$. Alors :

$$K_1^\circ = \exp\left(-\frac{\Delta_r G_1^\circ}{RT}\right) = \exp\left(\frac{2{,}89\times 10^5}{8{,}31\times 1\,273}\right)$$

$$\boxed{K_1^\circ(1\,273\ \mathrm{K}) \approx 7{,}5\times 10^{11} \gg 1}$$

La réaction (1) est **quasi totale** dans le sens direct à 1 273 K.

### Q29
#### Solution
Les solides ont une activité égale à 1 ; pour les gaz $p_i = \dfrac{n_i}{N}P$ (pressions partielles, $P$ en bar) :

$$Q = \frac{p_{\mathrm{SO_2}}/p^\circ}{(p_{\mathrm{O_2}}/p^\circ)^{3/2}} = \frac{(n'/N)P}{[(n/N)P]^{3/2}}$$

$$\boxed{Q = \frac{n'\sqrt{N}}{n^{3/2}\sqrt{P}}}\quad(P\ \text{en bar},\ p^\circ = 1\ \text{bar})$$

### Q30
#### Solution
$Q \propto P^{-1/2}$ : augmenter la pression fait **diminuer** $Q$, donc $Q < K^\circ$ et l'équilibre évolue dans le **sens direct**, qui diminue le nombre de moles de gaz ($\frac{3}{2} \to 1$) — conforme au principe de modération de Le Chatelier.

### Q31
#### Solution
Le diazote est inerte mais augmente le nombre total de moles de gaz $N$ : $Q \propto \sqrt{N}$ augmente, ce qui **défavorise** la réaction directe à $T$ et $P$ fixées (dilution). Les industriels utilisent l'air plutôt que O₂ pur pour des raisons de **coût, de disponibilité et de sécurité** (le dioxygène pur est un comburant très réactif, risque d'explosion et d'oxydations parasites).

### Q32
#### Solution
Bilan enthalpique adiabatique à partir des proportions stœchiométriques (1 mol PbS, 1,5 mol O₂, 6 mol N₂ à 1 273 K ; le N₂, inerte, se retrouve dans les produits et ses termes se compensent) :

$$\Delta_r H_1^\circ(1\,273) + \Delta C_p\,(T_f - 1\,273) = 0$$

avec $\Delta C_p = 45{,}8 + 39{,}9 - 49{,}5 - \frac{3}{2}\times 29{,}4 = -7{,}9\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$ :

$$T_f = 1\,273 + \frac{3{,}84\times 10^5}{7{,}9} \approx 5{,}0\times 10^4\ \mathrm{K}$$

**On ne peut pas réaliser le grillage en adiabatique** à partir de 1 273 K : la température atteinte serait absurde ; en pratique la chaleur de réaction est évacuée. On se positionne du **côté bas** du domaine 950–1 114 °C pour limiter l'élévation de température due à l'exothermicité et rester **en dessous de la fusion de PbS** (1 387 K = 1 114 °C), tout en restant au-dessus de 950 °C pour décomposer le phosphate de plomb formé simultanément.

### Q33
#### Solution
À 873 K : $\Delta_r G_2^\circ = 54{,}1 - 0{,}221\times 873 \approx -139\ \mathrm{kJ\cdot mol^{-1}}$. Donc :

$$K_2^\circ = \exp\left(\frac{1{,}39\times 10^5}{8{,}31\times 873}\right)$$

$$\boxed{K_2^\circ(873\ \mathrm{K}) \approx 2\times 10^8 \gg 1}$$

La réduction de PbO par le carbone est **quasi totale** dans le sens direct à 873 K.

## Partie III — Toxicité

### Q34
#### Solution
D'après le diagramme potentiel-pH (figure 5), le plomb métal est oxordable en milieu acide :

$$\mathrm{Pb(s)} + 2\mathrm{H^+} \longrightarrow \mathrm{Pb^{2+}} + \mathrm{H_2(g)}$$

car $E^\circ(\mathrm{H^+/H_2}) = 0\ \mathrm{V} > E^\circ(\mathrm{Pb^{2+}/Pb}) \approx -0{,}13\ \mathrm{V}$. En **eau acide aérée** (O₂ dissous), l'oxydation par le dioxygène est encore plus favorisée ($E^\circ(\mathrm{O_2/H_2O}) = +1{,}23\ \mathrm{V}$) :

$$2\mathrm{Pb(s)} + \mathrm{O_2(g)} + 4\mathrm{H^+} \longrightarrow 2\mathrm{Pb^{2+}} + 2\mathrm{H_2O}$$

### Q35
#### Solution
Le gésier des canards est fortement acide : les grenailles ingérées s'y dissolvent selon $\mathrm{Pb} + 2\mathrm{H^+} \to \mathrm{Pb^{2+}} + \mathrm{H_2}$ ; l'ion $\mathrm{Pb^{2+}}$ passe dans le sang, se fixe sur les os en remplaçant $\mathrm{Ca^{2+}}$ (temps de demi-vie 20 ans dans les os) : c'est le **saturnisme**.

### Q36
#### Solution
La solubilité totale est $s = [\mathrm{Pb^{2+}}] + [\mathrm{HPbO_2^-}]$. Avec $K_{s1} = [\mathrm{Pb^{2+}}][\mathrm{HO^-}]^2 = 10^{-14{,}4}$ et $K_w = 10^{-14}$ :

$$[\mathrm{Pb^{2+}}] = \frac{K_{s1}[\mathrm{H^+}]^2}{K_w^2} = 10^{13{,}6}[\mathrm{H^+}]^2 = 10^{13{,}6-2pH}$$

Avec $K_{s2} = [\mathrm{HPbO_2^-}][\mathrm{H^+}] = 10^{-15{,}4}$ :

$$[\mathrm{HPbO_2^-}] = 10^{pH-15{,}4}$$

Donc :

$$\boxed{s(pH) = 10^{13{,}6-2pH} + 10^{pH-15{,}4}\ \ \mathrm{mol\cdot L^{-1}}}$$

Le minimum est atteint pour $\dfrac{\mathrm{d}s}{\mathrm{d}pH} = 0$, soit $2\times 10^{13{,}6-2pH} = 10^{pH-15{,}4}$ :

$$\boxed{pH_{min} = \frac{2pK_w + pK_{s2} - pK_{s1} + \log 2}{3} \approx 9{,}8}$$

Au minimum, $[\mathrm{HPbO_2^-}] = 2[\mathrm{Pb^{2+}}]$ et :

$$s_{min} \approx 3{,}5\times 10^{-6}\ \mathrm{mol\cdot L^{-1}}$$

$$\boxed{s_{min} = 3{,}5\times 10^{-6}\times 207{,}2\ \mathrm{g\cdot L^{-1}} \approx 7{,}2\times 10^2\ \mu\mathrm{g\cdot L^{-1}}}$$

## Partie IV — Obtention de la grenaille de plomb

Données : $M(\mathrm{Pb}) = 207{,}2\ \mathrm{g\cdot mol^{-1}}$, $\rho = 11\,350\ \mathrm{kg\cdot m^{-3}}$, $T_f(\mathrm{Pb}) = 323\ °\mathrm{C} = 596$ K, $T_f(\mathrm{Sb}) = 630\ °\mathrm{C}$, $T_s(\mathrm{As}) = 614\ °\mathrm{C}$, $\Delta_{fus}H^\circ = 4{,}81\ \mathrm{kJ\cdot mol^{-1}}$ à 323 °C, $\sigma_{sl} = 460\ \mathrm{mN\cdot m^{-1}}$.

### Q37
#### Solution
Les lingots sont portés à une température **légèrement supérieure à la température de fusion** (au-delà d'environ 300 °C, le plomb est fondu bien que $T_f = 323\ °\mathrm{C}$, grâce à la **surfusion** facile du plomb, liquide jusqu'à 50 °C sous $T_f$). On reste proche de $T_f$ pour assurer l'écoulement à travers la grille calibrée tout en limitant les **vapeurs nocives de plomb** et l'oxydation (la « peau » d'oxydes).

### Q38
#### Solution
L'antimoine et l'arsenic (environ 8 % en masse) **durcissent** le plomb, trop mou à l'état pur (alliage de chasse). À la température du bain (~300–327 °C), inférieure à $T_f(\mathrm{Sb}) = 630\ °\mathrm{C}$ et à $T_s(\mathrm{As}) = 614\ °\mathrm{C}$, **les deux éléments sont solides**, en suspension dans le plomb liquide : ils servent de **germes de cristallisation**.

### Q39
#### Solution
Pour un système fermé immobile, à l'état initial I et final F :

$$\Delta U = W + Q \qquad\text{et}\qquad \mathrm{d}U = \delta W + \delta Q$$

$$\Delta S = S_{\text{échangée}} + S_{\text{créée}} \qquad\text{et}\qquad \mathrm{d}S = \frac{\delta Q}{T} + \delta S_c \ \text{avec}\ \delta S_c \geq 0$$

### Q40
#### Solution
$G = U + PV - TS$. Sa différentielle, avec $\mathrm{d}U = \delta Q - P\mathrm{d}V + \delta W^*$ ($\delta W^*$ : travail autre que celui des forces de pression) et $\mathrm{d}S = \dfrac{\delta Q}{T} + \delta S_c$, vaut :

$$\mathrm{d}G = -S\,\mathrm{d}T + V\,\mathrm{d}P + \delta W^* - T\,\delta S_c$$

À $T$ et $P$ constantes, sans travail autre que celui de la pression ($\delta W^* = 0$) :

$$\mathrm{d}G = -T\,\delta S_c \leq 0$$

puisque $\delta S_c \geq 0$ : **critère d'évolution spontanée isotherme et isobare** $\mathrm{d}G \leq 0$.

### Q41
#### Solution
À $T = T_f$, les deux phases coexistent à l'équilibre, donc :

$$\boxed{g_s^\circ(T_f) = g_l^\circ(T_f)}$$

L'entropie standard de fusion vaut :

$$\Delta_{fus}S^\circ = \frac{\Delta_{fus}H^\circ}{T_f} = \frac{4\,810}{596}$$

$$\boxed{\Delta_{fus}S^\circ \approx 8{,}1\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}}$$

### Q42
#### Solution
Pour $T < T_f$, avec $\Delta_{fus}H^\circ$ et $\Delta_{fus}S^\circ$ supposés constants : $g_l^\circ - g_s^\circ = \Delta_{fus}H^\circ_m\left(1 - \dfrac{T}{T_f}\right)$ (enthalpie libre massique), donc :

$$\boxed{g_s^\circ - g_l^\circ = -\frac{\Delta_{fus}H^\circ}{M}\left(1 - \frac{T}{T_f}\right) = -23\,215\left(1 - \frac{T}{596}\right)\ \mathrm{J\cdot kg^{-1}}}$$

Courbe (1) : droite croissante, **nulle en $T_f = 596$ K**, négative en dessous (le solide est la phase stable sous $T_f$).

### Q43
#### Solution
À $T = T_f$, $g_s^\circ = g_l^\circ = g^\circ$ :

$$G(r) = g^\circ m + 4\pi\sigma_{sl} r^2$$

$$\mathrm{d}G = 8\pi\sigma_{sl}\, r\,\mathrm{d}r > 0$$

$G(r)$ est **strictement croissante** : la croissance du germe ($\mathrm{d}r > 0$) augmente $G$, elle est défavorisée ; à $T_f$ il n'y a pas de cristallisation spontanée.

### Q44
#### Solution
Pour $T < T_f$, $g_s^\circ - g_l^\circ < 0$ :

$$G(r) = g_l^\circ m + \frac{4}{3}\pi\rho(g_s^\circ - g_l^\circ)r^3 + 4\pi\sigma_{sl}r^2$$

$$\mathrm{d}G = 4\pi r\left[\rho(g_s^\circ - g_l^\circ)r + 2\sigma_{sl}\right]\mathrm{d}r$$

$G(r)$ n'est **pas monotone** : elle croît jusqu'à $r^* = \dfrac{2\sigma_{sl}}{\rho(g_l^\circ - g_s^\circ)}$ (maximum) puis décroît.

### Q45
#### Solution
Le critère $\mathrm{d}G = \left(\dfrac{\partial G}{\partial r}\right)\mathrm{d}r \leq 0$ avec $\mathrm{d}r > 0$ (cristallisation) exige $\dfrac{\partial G}{\partial r} \leq 0$, soit $\rho(g_s^\circ - g_l^\circ)r + 2\sigma_{sl} \leq 0$, ce qui n'est possible que si $T < T_f$ ($g_l^\circ > g_s^\circ$) et :

$$\boxed{r \geq r_c = \frac{2\sigma_{sl}}{\rho\,(g_l^\circ - g_s^\circ)}}$$

Le germe ne peut croître que si son rayon dépasse le **rayon critique** $r_c$.

### Q46
#### Solution
Avec $g_l^\circ - g_s^\circ = 23\,215\left(1 - \dfrac{T}{596}\right)\ \mathrm{J\cdot kg^{-1}}$ et $r_c = \dfrac{2\times 0{,}460}{11\,350\,(g_l^\circ - g_s^\circ)}$ :

$$\boxed{r_c(285\ °\mathrm{C}) \approx 5{,}5\times 10^{-8}\ \mathrm{m} \approx 55\ \mathrm{nm}}$$

$$\boxed{r_c(300\ °\mathrm{C}) \approx 9{,}0\times 10^{-8}\ \mathrm{m} \approx 90\ \mathrm{nm}}$$

$$\boxed{r_c(323\ °\mathrm{C}) = +\infty}\ \text{(pas de germination à } T_f)\text{.}$$

### Q47
#### Solution
Sans germe solide ($r = 0$), tout germe de rayon $r < r_c$ fait **augmenter** $G$ : la cristallisation est énergétiquement défavorable, d'où la **surfusion** possible du plomb liquide. Les poudres d'antimoine et d'arsenic, solides à la température du bain, jouent le rôle de **germes hétérogènes** qui abaissent la barrière d'énergie et déclenchent la cristallisation (outre leur rôle de durcisseurs).

### Q48
#### Solution
Sur la courbe (1), plus $T$ est basse sous $T_f$, plus $g_l^\circ - g_s^\circ$ est grand, donc plus $r_c = \dfrac{2\sigma_{sl}}{\rho(g_l^\circ - g_s^\circ)}$ est **petit** : la cristallisation est d'autant plus facile que la surfusion est forte. Sur la figure 7 (courbe de solidification) : tant que du liquide coexiste avec le solide, la température reste au **palier de fusion 323 °C** ; en cas de surfusion (pas de germe), le liquide refroidit sous 323 °C (état métastable), puis la cristallisation déclenchée dégage la chaleur latente, provoquant une **récalescence** (remontée à 323 °C) avant le palier.

## Bilan

- **Partie I (balistique avec traînée quadratique)** : vitesse caractéristique $v_\infty = \sqrt{2mg/(\rho_a\pi R^2 C_D)}$ ; modèle gravitaire valable seulement si $v_0 \ll v_\infty$ (portée $v_0^2\sin2\theta_0/g$, sommet à 45°) ; ici $v_0/v_\infty \approx 11$–$17$, la phase initiale est rectiligne avec $v = v_0\mathrm{e}^{-X'/D}$, $D = v_\infty^2/g$ (distance de freinage) ; chute finale verticale à vitesse limite $v_\infty$ (« mur aérodynamique ») ; portées maximales de Tartaglia ≈ 140–270 m, cohérentes avec la règle « diamètre × 100 » du document 1, et portées utiles de 35–40 m.
- **Partie II (thermochimie)** : grillage $\mathrm{PbS} + \frac{3}{2}\mathrm{O_2} \to \mathrm{PbO(l)} + \mathrm{SO_2}$ à $T > 1\,161$ K : $\Delta_r H^\circ \approx -384\ \mathrm{kJ\cdot mol^{-1}}$, $\Delta_r S^\circ \approx -74\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$, $K^\circ(1\,273\ \mathrm{K}) \approx 7{,}5\times 10^{11}$ (réaction totale, exothermique donc défavorisée par $T$ ; favorisée par $P$) ; bilan adiabatique irréaliste ($T_f \sim 5\times 10^4$ K) ; réduction $2\mathrm{PbO} + \mathrm{C} \to 2\mathrm{Pb} + \mathrm{CO_2}$ : $K^\circ(873\ \mathrm{K}) \approx 2\times 10^8$. Quotient de réaction $Q = n'\sqrt{N}/(n^{3/2}\sqrt{P})$.
- **Partie III (toxicité)** : dissolution acide $\mathrm{Pb} + 2\mathrm{H^+} \to \mathrm{Pb^{2+}} + \mathrm{H_2}$ et oxydation en eau aérée ; solubilité $s(pH) = 10^{13{,}6-2pH} + 10^{pH-15{,}4}$, minimale à $pH \approx 9{,}8$ avec $s_{min} \approx 7{,}2\times 10^2\ \mu\mathrm{g\cdot L^{-1}}$.
- **Partie IV (germination)** : critère $\mathrm{d}G \leq 0$ à $T$, $P$ fixés ; $g_s^\circ - g_l^\circ = -\frac{\Delta_{fus}H^\circ}{M}(1 - T/T_f)$ ; rayon critique $r_c = \dfrac{2\sigma_{sl}}{\rho(g_l^\circ - g_s^\circ)}$ : 55 nm à 285 °C, 90 nm à 300 °C, infini à $T_f$ ; surfusion et rôle des germes solides (Sb, As).
- **Limites** : figures 1 à 7 non OCRisées (Q22, Q23 traités par les formules de l'énoncé) ; la valeur « 10 $v_\infty$ » de Q14 est un artefact de l'extraction, la distance $d$ du tableau correspond à $D\ln(v_0/v_\infty)$.
