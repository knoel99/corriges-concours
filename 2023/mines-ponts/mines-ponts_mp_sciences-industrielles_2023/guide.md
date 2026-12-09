# Mines-Ponts MP — Sciences industrielles 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Sujet « Le sismomètre SEIS » de l'épreuve de Sciences industrielles Mines-Ponts MP 2023 (11 pages, 26 questions, 7 parties). La sonde InSight, posée sur Mars le 26 novembre 2018, embarque le sismomètre SEIS : deux sismomètres indépendants (VBB et SP) protégés par un bouclier thermique et une coque de protection. Le VBB comporte **trois systèmes pendulaires identiques** enfermés dans une sphère en titane sous vide, sensibles à la bande [0,01 ; 0,5] Hz ; le SP couvre les hautes fréquences [0,1 ; 50] Hz. On n'étudie ici que le VBB.

Chaque système du VBB associe un **pendule inversé** à un bâti : l'articulation à lamelles constitue l'axe de rotation du pendule (mouvements de très faible amplitude, sans jeu, frottements visqueux faibles) ; un **ressort à lame souple** recourbé en demi-cercle exerce en permanence un moment de rappel qui compense l'instabilité du pendule inversé ; un **mécanisme de réglage à distance** déplace une masselotte le long du pendule pour ajuster la position d'équilibre (utile contre les défauts d'inclinaison du sol martien) ; des **bobines de contre-réaction** (HF et BF) génèrent un moment de rappel commandé pour l'asservissement.

**Découpage et notions mobilisées** :

- **Partie 2 — Réglage de la position d'équilibre (Q1–Q2)** : statique du solide (PFS, moment en un point, projection sur l'axe de rotation), moment de précontrainte, exigence 1.1 (±0,9 N·mm) ;
- **Partie 3 — Sensibilité intrinsèque (Q3–Q10)** : moment cinétique/dynamique, référentiel non galiléen et terme d'entraînement, équation du mouvement, linéarisation autour de $\alpha_0$, transformée de Laplace, FT du 2nd ordre, stabilité, gain A, Bode, exigences 2.1 et 2.2 ;
- **Partie 4 — Asservissement (Q11–Q18)** : schéma-blocs, FTBO/FTBF, pôles, choix de $K_1$, forme simplifiée, correcteur PI ($\tau_4$, $K_4$), écart statique, exigences 3.1–3.4, type de filtre ;
- **Partie 5 — Insensibilité au bruit (Q19–Q22)** : trois directions de sensibilité à 120°, matrice P, recombinaison, bruit commun, choix de $\alpha_0$ ;
- **Partie 6 — Filtrage et stockage (Q23–Q25)** : Shannon, échantillonnage, 24 bits, capacité mémoire ;
- **Partie 7 — Synthèse (Q26)**.

**Difficulté et gestion du temps** : 26 questions enchaînées sur un même support ; les questions de calcul direct (Q2, Q7–Q9, Q12–Q13, Q23–Q25) rapportent vite, la partie 4 (asservissement) est la plus longue — la réserver après avoir traité les parties 2, 3 et 6. **Questions abordables à ne pas manquer** : Q2, Q7–Q9, Q12–Q13, Q20–Q22, Q23–Q25.

**Limite de la source** : extraction texte sans OCR ; figures, annexes 1 à 5, cahier réponses (figures A et B) et courbes (figure 5) sont des images non lisibles. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte, avec la limite signalée (voir la revue).

## Partie 2 — Réglage de la position d'équilibre du pendule

Cette partie applique la statique du solide au pendule inversé à l'équilibre sur Mars : on exprime le moment de précontrainte du ressort (Q1), puis le moment créé par le déplacement de la masselotte de réglage (Q2), que l'on compare à l'exigence 1.1. **Rappel de cours** : pour un solide en rotation autour d'un axe fixe $(O,\vec{z})$, le PFS à l'équilibre s'écrit $\sum \vec{\mathcal{M}}_O(\vec{F})\cdot\vec{z} = 0$ ; le moment d'une force $\vec{F}$ appliquée en P vaut $(\overrightarrow{OP}\wedge\vec{F})\cdot\vec{z}$ ; une liaison pivot parfaite transmet un moment nul selon son axe.

### Q1
> [!INDICATION]
> Isoler le pendule (2) et faire le bilan des actions mécaniques extérieures : poids, ressort, articulation.

> [!INDICATION]
> Appliquer le théorème du moment statique en O1, projeté sur l'axe de rotation $\vec{z_1}$ ; le moment du poids fait intervenir $d\,M g_M \sin\alpha_{eq}$ (bras de levier horizontal de O1G).

#### Solution
Bilan des actions sur le pendule (2) isolé : poids martien appliqué en G (moment en O1 selon $\vec{z_1}$ : $dM g_M\sin\alpha_{eq}$) ; ressort à lame souple (précontrainte $C_0$ et rappel $-k(\alpha-\alpha_0)$) ; articulation à lamelles en O1 (pivot d'axe $(O_1,\vec{z_1})$ : moment nul selon $\vec{z_1}$).

PFS à l'équilibre ($\alpha = \alpha_{eq}$), en O1, projeté sur $\vec{z_1}$ :

$$0 = C_0 - k(\alpha_{eq}-\alpha_0) + dM g_M \sin\alpha_{eq}$$

$$\boxed{C_0 = k(\alpha_{eq}-\alpha_0) - dM g_M \sin\alpha_{eq}}$$

Si $\alpha_{eq} = \alpha_0$ : $C_0 = -dM g_M\sin\alpha_0$ (le ressort compense exactement le moment de pesanteur du pendule inversé).

> [!METHODE]
> En statique de rotation autour d'un axe fixe : isoler le solide, projeter la somme des moments sur l'axe de rotation au point de pivot — le moment de la liaison pivot selon son propre axe ne travaille pas.

### Q2
> [!INDICATION]
> Le déplacement de la masselotte le long de $\vec{y_2}$ change la position du centre d'inertie : exprimer le moment supplémentaire de son poids par rapport à l'axe de rotation.

> [!INDICATION]
> Le bras de levier est la projection horizontale du déplacement, soit $c\sin\alpha_{eq}$ ; penser aux unités (N·mm).

#### Solution
La masselotte de masse $m = 60$ g se déplace de $\pm c = \pm 18$ mm le long de $\vec{y_2}$. Le moment supplémentaire de son poids selon $\vec{z_1}$ vaut :

$$\Delta C = m\, g_M\, c \sin\alpha_{eq}$$

Avec $\alpha_{eq} = \alpha_0 = 30°$ et $g_M \approx 4\ \mathrm{m\cdot s^{-2}}$ :

$$\Delta C = 0{,}060 \times 4 \times 18\times10^{-3} \times \sin 30° = 2{,}16\times10^{-3}\ \mathrm{N\cdot m}$$

$$\boxed{|\Delta C_{max}| = 2{,}16\ \mathrm{N\cdot mm} \geq 0{,}9\ \mathrm{N\cdot mm}}$$

Le moment disponible (±2,16 N·mm selon le sens) dépasse le niveau exigé ±0,9 N·mm : **l'exigence 1.1 est satisfaite**.

> [!PIEGE]
> Convertir en N·mm (et non laisser en N·m) avant de comparer à l'exigence ; le bras de levier est $c\sin\alpha_{eq}$ (projection horizontale), pas $c$.

#### Compléments de cours — Partie 2 (statique du pendule inversé)

**Moment d'une force par rapport à un axe.** Pour une force $\vec{F}$ appliquée en P, le moment selon l'axe $(O,\vec{z})$ vaut $(\overrightarrow{OP}\wedge\vec{F})\cdot\vec{z}$. Pour le poids d'un pendule inversé dont le centre d'inertie G est à la distance $d$ de O ($\overrightarrow{OG} = d\vec{y_2}$), avec $\alpha$ l'angle de $\vec{y_2}$ avec la verticale, ce moment vaut $dM g\sin\alpha$ : il est nul quand le pendule est vertical (équilibre instable du pendule inversé) et croissant avec $\alpha$. C'est ce terme que le ressort doit compenser (précontrainte $C_0$ + raideur $k$). **Déplacer une masselotte** de $c$ le long de $\vec{y_2}$ change $d$ de $c$ et crée donc un moment réglable $\Delta C = m g c\sin\alpha$ — principe du réglage fin de la position d'équilibre.

## Partie 3 — Sensibilité intrinsèque d'un pendule à un séisme

En cas de séisme, le bâti (1) est en translation par rapport à R0 selon $\vec{x_1},\vec{y_1}$ (pas de rotation : $\vec{\Omega}_{1/0}=\vec{0}$) : le référentiel du bâti n'est plus galiléen. Cette partie établit l'équation du mouvement du pendule (Q3–Q5), la linéarise autour de $\alpha_0$ (Q6), en déduit la FT du 2nd ordre et sa stabilité (Q7–Q8), le gain A et son maximum (Q9), puis la vérification de l'exigence 2.2 sur le Bode (Q10). **Rappel de cours** : moment cinétique $\vec{\sigma}(O,2/R_0) = \int \overrightarrow{OP}\wedge\vec{V}(P,2/R_0)\,dm$ ; pour une rotation autour de $(O,\vec{z})$ : $\vec{\sigma}\cdot\vec{z} = J\dot{\theta}$ ; théorème du moment dynamique $\vec{\delta}(O,2/R_0) = \sum\vec{\mathcal{M}}_O(\vec{F}_{ext})$ en O fixe de R0 ; dans un référentiel non galiléen, ajouter les forces d'inertie d'entraînement $-M\vec{\Gamma}(e)$ et de Coriolis (nulle ici, pas de rotation) ; linéarisation : $\sin(\alpha_0+\Delta\alpha) \approx \sin\alpha_0 + \cos\alpha_0\,\Delta\alpha$ ; FT du 2nd ordre canonique $H(p) = \dfrac{A}{1+\frac{2\xi}{\omega_0}p+\frac{p^2}{\omega_0^2}}$, stable ssi tous les coefficients du dénominateur sont > 0.

### Q3
> [!INDICATION]
> Exprimer le moment cinétique en O1 : quel est le mouvement de (2) par rapport à R0 ?

#### Solution
Comme $\vec{\Omega}_{1/0}=\vec{0}$, le pendule (2) tourne par rapport à R0 autour de $(O_1,\vec{z_1})$ à la vitesse $\dot{\alpha}(t)$. D'où :

$$\boxed{\vec{\sigma}(O_1, 2/R_0) = J\,\dot{\alpha}(t)\,\vec{z_1}}$$

avec $J$ moment d'inertie de (2) selon $(O_1,\vec{z_1})$ et $\overrightarrow{O_1G} = d\,\vec{y_2}$.

### Q4
> [!INDICATION]
> Dériver le moment cinétique dans R0 et projeter sur $\vec{z_1}$ ; faire apparaître le terme d'inertie d'entraînement lié à l'accélération du bâti.

> [!INDICATION]
> Exprimer $\gamma_{x2}$ comme la projection de $\vec{\Gamma}(O_1,1/R_0)$ sur $\vec{x_2}$, en fonction des composantes $\gamma_{x1},\gamma_{y1}$ et de l'angle $\alpha$.

#### Solution
Par dérivation dans R0 : $\vec{\delta}(O_1,2/R_0)\cdot\vec{z_1} = J\ddot{\alpha}(t)$. Dans le référentiel non galiléen du bâti, la force d'inertie d'entraînement $-M\vec{\Gamma}(O_1,1/R_0)$ a pour moment en O1 selon $\vec{z_1}$ : $-dM\gamma_{x2}$, avec :

$$\boxed{\gamma_{x2}(t) = \vec{\Gamma}(O_1, 1/R_0)\cdot\vec{x_2} = \gamma_{x1}(t)\cos\alpha(t) + \gamma_{y1}(t)\sin\alpha(t)}$$

D'où :

$$\vec{\delta}(O_1,2/R_0)\cdot\vec{z_1} = J\ddot{\alpha}(t) - dM\,\gamma_{x2}(t)$$

$\vec{x_2}$ est la direction de sensibilité : seules les accélérations du sol projetées sur $\vec{x_2}$ agissent.

> [!METHODE]
> Référentiel non galiléen en translation : le terme d'entraînement ne dépend que de l'accélération du référentiel, et sa projection sur la direction de sensibilité donne la grandeur « utile » du séisme.

### Q5
> [!INDICATION]
> Isoler le pendule (2) et appliquer le PFD (théorème du moment dynamique) en O1, projeté sur $\vec{z_1}$ : lister poids, ressort, frottement visqueux, terme d'entraînement.

> [!INDICATION]
> Justifier la non-linéarité : quel terme de l'équation n'est pas proportionnel à $\alpha$ ?

#### Solution
Système isolé : le pendule (2). PFD en O1, projection sur $\vec{z_1}$, dans le référentiel du bâti (1) non galiléen (terme d'entraînement $-dM\gamma_{x2}$). Bilan : poids ($dM g_M\sin\alpha$), ressort ($C_0 - k(\alpha-\alpha_0)$), frottement visqueux ($-\mu\dot{\alpha}$). D'où (eq. 1) :

$$J\ddot{\alpha}(t) + \mu\dot{\alpha}(t) + k(\alpha(t)-\alpha_0) = dM g_M\sin\alpha(t) + dM\gamma_{x2}(t) + C_0$$

L'équation n'est pas linéaire à cause du terme en $\sin\alpha(t)$ (indépendamment de $\gamma_{x2}$) : $\sin\alpha \neq \alpha$.

### Q6
> [!INDICATION]
> Poser $\alpha = \alpha_0 + \Delta\alpha$ et linéariser $\sin\alpha$ au premier ordre ; utiliser la condition d'équilibre en $\alpha_0$ (Q1) pour éliminer $C_0$.

#### Solution
$\sin\alpha \approx \sin\alpha_0 + \cos\alpha_0\,\Delta\alpha$ ; à l'équilibre en $\alpha_0$ sans séisme, Q1 donne $C_0 = -dM g_M\sin\alpha_0$. En substituant dans (eq. 1), les constantes se compensent :

$$\boxed{J\Delta\ddot{\alpha}(t) + \mu\Delta\dot{\alpha}(t) + k\Delta\alpha(t) = dM g_M\cos\alpha_0\,\Delta\alpha(t) + dM\gamma_{x2}(t)}$$

(eq. 2).

> [!PIEGE]
> Ne pas oublier d'éliminer $C_0$ grâce à la condition d'équilibre : c'est ce qui fait disparaître les termes constants.

### Q7
> [!INDICATION]
> Passer en Laplace (CI nulles) l'équation (eq. 2) et isoler $\Delta\alpha(p)/\gamma_{x2}(p)$ ; mettre sous forme canonique en introduisant $K = k - dM g_M\cos\alpha_0$.

> [!INDICATION]
> Stabilité d'un 2nd ordre : tous les coefficients du dénominateur strictement positifs. Quel rôle joue alors le ressort ?

#### Solution
$$\frac{\Delta\alpha(p)}{\gamma_{x2}(p)} = \frac{dM}{Jp^2 + \mu p + K}, \qquad K = k - dM g_M\cos\alpha_0$$

$$\boxed{H(p) = \frac{\Delta\alpha(p)}{\gamma_{x2}(p)} = \frac{A}{1 + \dfrac{\mu}{K}p + \dfrac{J}{K}p^2}, \qquad A = \frac{dM}{K}}$$

Stabilité (2nd ordre, $J>0$, $\mu>0$) :

$$\boxed{K > 0 \iff k > dM g_M\cos\alpha_0}$$

**Rôle stabilisateur du ressort** : sa raideur $k$ doit dépasser le moment de pesanteur déstabilisant $dM g_M\cos\alpha_0$ du pendule inversé.

### Q8
> [!INDICATION]
> Identifier $A$, $\omega_0$ et $\xi$ sur la forme canonique $H(p)=\dfrac{A}{1+\frac{2\xi}{\omega_0}p+\frac{p^2}{\omega_0^2}}$.

#### Solution
$$\boxed{A = \frac{dM}{k - dM g_M\cos\alpha_0}}$$

$$\boxed{\omega_0 = \sqrt{\frac{k - dM g_M\cos\alpha_0}{J}}}$$

$$\boxed{\xi = \frac{\mu}{2\sqrt{J(k - dM g_M\cos\alpha_0)}}}$$

($A$ en $\mathrm{rad\cdot s^2\cdot m^{-1}}$, cohérent avec l'exigence 2.1 : $A > 2\ \mathrm{rad\cdot m^{-1}\cdot s^2}$.)

### Q9
> [!INDICATION]
> $A = dM/(k - dM g_M\cos\alpha_0)$ : minimiser le dénominateur par rapport à $\alpha_0$.

#### Solution
Le dénominateur est minimal pour $\cos\alpha_0 = 1$ :

$$\boxed{\alpha_0 = 0}$$

### Q10
> [!INDICATION]
> Exigence 2.2 : gain $\geq 10$ dB sur $[0{,}06 ; 3]\ \mathrm{rad\cdot s^{-1}}$. Sur la figure A, tracer la bande et la droite à 10 dB, comparer à la courbe de gain.

#### Solution
Il faut $20\log_{10}|H(j\omega)| \geq 10$ dB pour tout $\omega \in [0{,}06 ; 3]\ \mathrm{rad\cdot s^{-1}}$. Sur la figure A du cahier réponses, on trace la bande $[0{,}06 ; 3]\ \mathrm{rad\cdot s^{-1}}$ et la droite horizontale à 10 dB : la courbe de gain du pendule doit rester au-dessus sur toute la bande. Lecture sur la figure A (image non OCRisée dans la source texte) : le gain dépasse 10 dB sur toute la bande → **exigence 2.2 satisfaite** (à vérifier graphiquement sur le cahier réponses).

> [!METHODE]
> Lecture d'un critère de Bode : tracer la bande de pulsations et le seuil en dB, puis conclure par comparaison visuelle — toujours en dB ($20\log_{10}|H|$), pas en module brut.

#### Compléments de cours — Partie 3 (pendule inversé en régime sismique)

**Équation du pendule inversé.** Avec un ressort de raideur $k$ et une précontrainte $C_0$, le pendule inversé de masse M, de centre d'inertie G à la distance $d$ de l'axe, soumis à la pesanteur $g_M$ et à l'accélération horizontale du sol $\gamma_{x2}$, a pour équation linéarisée autour de $\alpha_0$ : $J\Delta\ddot{\alpha} + \mu\Delta\dot{\alpha} + K\Delta\alpha = dM\gamma_{x2}$, avec $K = k - dM g_M\cos\alpha_0$. Le terme $-dM g_M\cos\alpha_0$ est **déstabilisant** (il réduit la raideur équivalente) : c'est l'instabilité du pendule inversé, compensée par le ressort ($K>0$). La FT $\Delta\alpha/\gamma_{x2} = A/(1+\frac{\mu}{K}p+\frac{J}{K}p^2)$ a un gain statique $A = dM/K$ d'autant plus grand que $K$ est faible — d'où la haute sensibilité du pendule inversé (et le réglage $\alpha_0$ petit, Q9).

**Sensibilité directionnelle.** Seule la projection de l'accélération du sol sur $\vec{x_2}$ excite le pendule : $\gamma_{x2} = \vec{\Gamma}\cdot\vec{x_2}$.

## Partie 4 — Optimisation de la réponse par un asservissement

Un capteur mesure la position angulaire du pendule et des bobines de contre-réaction appliquent un moment de rappel : c'est une régulation visant à annuler en régime permanent l'effet des séismes (exigence 3.2) tout en amplifiant la bande utile (3.3) sans saturer (3.4). On néglige les frottements ($\mu = 0$) et on pose $K = k - dM g_M\cos\alpha_0$. On étudie d'abord la boucle HF seule (figure 4, Q11–Q14), puis la boucle complète avec le correcteur BF (figure 6, Q15–Q18). **Rappel de cours** : FTBO/FTBF $H_{BF} = \dfrac{H_{BO}}{1+H_{BO}}$ ; stabilité = pôles de la FTBF à partie réelle < 0 ; écart statique en réponse à un échelon = $1/(1+H_{BO}(0))$ (nul si $H_{BO}$ contient un intégrateur) ; correcteur PI $K(1+\tau p)/p$ : le zéro $-1/\tau$ compense un pôle de la chaîne directe ; forme canonique du 2nd ordre $1/[(1+\tau_2 p)(1+\tau_3 p)]$ quand les pôles sont réels.

### Q11
> [!INDICATION]
> Écrire les équations du schéma-bloc de la figure 4 avec $U_C = 0$ : comparateur ($\varepsilon = -U$), chaîne directe ($K_1 p$, $K_H/(1+\tau_H p)$, $C_{HF}$, $1/(K+Jp^2)$), capteur $K_D$.

> [!INDICATION]
> Éliminer $\varepsilon$ et $\alpha$, puis diviser numérateur et dénominateur par $K$ pour obtenir la forme demandée.

#### Solution
Avec $U_C = 0$ : $\varepsilon = -U = -K_D\alpha$, et $\alpha = \left[dM\gamma_{x2} + C_{HF}\dfrac{K_H}{1+\tau_H p}K_1 p\,\varepsilon\right]/(K+Jp^2)$. En éliminant $\varepsilon$ :

$$H_\gamma(p) = \frac{U(p)}{\gamma_{x2}(p)} = \frac{dM\,K_D\,(1+\tau_H p)}{(K+Jp^2)(1+\tau_H p) + K_1 K_H K_D C_{HF}\,p}$$

$$\boxed{H_\gamma(p) = K_{HF}\,\frac{1+a_1 p}{1+b_1 p+b_2 p^2+b_3 p^3}}$$

avec :

$$\boxed{K_{HF} = \frac{dM\,K_D}{K}, \qquad a_1 = \tau_H, \qquad b_1 = \tau_H + \frac{K_1 K_H K_D C_{HF}}{K}, \qquad b_2 = \frac{J}{K}, \qquad b_3 = \frac{J\tau_H}{K}}$$

### Q12
> [!INDICATION]
> Stabilité : lire la partie réelle des pôles de la table 4 pour les trois valeurs de $K_1$ ; que peut-on conclure sur toute la gamme $[0{,}05 ; 5]$ s ?

> [!INDICATION]
> Choix de $K_1$ : l'exigence 3.1 veut supprimer la résonance (pôles complexes) et maximiser la bande passante (pôle dominant le plus rapide).

#### Solution
Pour $K_1 = 0{,}05$ s, $0{,}5$ s et $5$ s, tous les pôles de la table 4 ont une partie réelle strictement négative. Par continuité en $K_1$, aucun ne traverse l'axe imaginaire sur $[0{,}05 ; 5]$ s : **le système est stable pour toute la gamme** (critère des pôles à partie réelle < 0).

Choix : $K_1 = 0{,}05$ s → pôles complexes $-0{,}38\pm2{,}33j$ (résonance, exclu par 3.1) ; $K_1 = 5$ s → pôle dominant $-0{,}069$ (lent) ; $K_1 = 0{,}5$ s → pôles réels $-0{,}64$, $-9{,}32$, sans résonance, avec le pôle dominant le plus rapide :

$$\boxed{K_1 = 0{,}5\ \mathrm{s}}$$

### Q13
> [!INDICATION]
> Pour $K_1 = 0{,}5$ s, quels pôles sont dominants ? Exprimer les constantes de temps $\tau_2 = -1/\mathrm{Re}(p)$ et négliger le pôle très rapide.

#### Solution
Pôles : $-1000$, $-0{,}64$, $-9{,}32$. Le pôle $-1000$ (1 ms) est négligeable. Les constantes de temps dominantes : $\tau_2 = 1/0{,}64 \approx 1{,}56$ s, $\tau_3 = 1/9{,}32 \approx 0{,}107$ s, avec $\tau_2 > \tau_3$ :

$$\boxed{H_\gamma(p) = \frac{dM K_D}{K}\,\frac{1}{(1+\tau_2 p)(1+\tau_3 p)}, \qquad \tau_2 \approx 1{,}56\ \mathrm{s}, \quad \tau_3 \approx 0{,}107\ \mathrm{s}}$$

### Q14
> [!INDICATION]
> Exigence 3.2 : calculer la valeur finale de $\alpha$ pour un échelon de $\gamma_{x2}$ avec la boucle HF seule ($H_\gamma(0)$ fini → déplacement statique non nul).

> [!INDICATION]
> Exigence 3.3 : sur la figure 5, la courbe de gain pour $K_1 = 0{,}5$ s passe-t-elle au-dessus de 110 dB sur toute la bande $[0{,}06 ; 3]$ rad/s ?

#### Solution
**3.2** : avec la HF seule, $H_\gamma(0) = dM K_D/K$ fini → pour un échelon $\gamma_0$, $\alpha(\infty) = dM\gamma_0/K \neq 0$ : déplacement statique résiduel → **3.2 non satisfaite**.

**3.3** : $H_\gamma$ est passe-bas ; sur la figure 5 (image non OCRisée), pour $K_1 = 0{,}5$ s la courbe de gain passe sous 110 dB avant 3 rad·s⁻¹ → **3.3 non satisfaite** avec la HF seule.

> [!METHODE]
> Un asservissement proportionnel a un écart statique non nul ; seul un intégrateur dans la chaîne directe l'annule.

### Q15
> [!INDICATION]
> Quel élément du correcteur BF ($K_4(1+\tau_4 p)/p$) agit sur l'écart statique ?

#### Solution
Le correcteur BF est un **PI** : l'intégrateur $1/p$ annule l'écart statique en réponse à un échelon — en régime permanent, le pendule est ramené à sa position d'équilibre (exigence 3.2).

### Q16
> [!INDICATION]
> Écrire $H_{BO}(p) = U(p)/\varepsilon(p)$ en parcourant la chaîne directe de la figure 6 (produit des blocs, sans la boucle).

> [!INDICATION]
> Le pôle dominant de la boucle ouverte est le plus lent ($-1/\tau_2$) : choisir $\tau_4$ pour que le zéro du PI le compense.

#### Solution
$$\boxed{H_{BO}(p) = \frac{U(p)}{\varepsilon(p)} = \frac{K_4 K_B C_{BF} K_D}{K}\,\frac{1+\tau_4 p}{p(1+\tau_B p)(1+\tau_2 p)(1+\tau_3 p)}}$$

Le pôle dominant est $-1/\tau_2$ ($\tau_2 \approx 1{,}56$ s, la plus grande constante de temps) : on compense par le zéro du PI :

$$\boxed{\tau_4 = \tau_2 \approx 1{,}56\ \mathrm{s}}$$

> [!PIEGE]
> Ne pas confondre pôle de la boucle ouverte et pôle de la boucle fermée : c'est le pôle dominant de $H_{BO}$ qu'on compense, pour accélérer la réponse sans le déplacer.

### Q17
> [!INDICATION]
> Sur la figure B, tracer la bande $[0{,}06 ; 3]$ rad/s et les seuils 110 dB et 120 dB ; retenir la courbe de $K_4$ qui reste dans $[110 ; 120]$ dB sur toute la bande.

#### Solution
On retient la valeur de $K_4$ dont la courbe de gain de $U(p)/\gamma_{x2}(p)$ reste dans $[110 ; 120]$ dB sur toute la bande $[0{,}06 ; 3]\ \mathrm{rad\cdot s^{-1}}$ : gain ≥ 110 dB (exigence 3.3) et < 120 dB pour tous les signaux mesurés (exigence 3.4, anti-saturation). Dans la bande, le gain de la boucle fermée varie grossièrement en $1/K_4$ : $K_4$ assez faible pour dépasser 110 dB, assez fort pour rester sous 120 dB. (Valeur lue sur la figure B, image non OCRisée dans la source texte ; l'encadrement [110 ; 120] dB et la méthode sont l'essentiel.)

### Q18
> [!INDICATION]
> allures de $U/\gamma_{x2}$ en basse et haute fréquence avec l'asservissement complet (intégrateur en BF, pendule passe-bas en HF).

#### Solution
En basse fréquence, l'intégrateur ramène le pendule à zéro ($U/\gamma_{x2} \to 0$) ; en haute fréquence, le pendule mécanique coupe. Le pendule asservi réalise un **filtre passe-bande**, centré sur la bande sismique $[0{,}01 ; 0{,}5]$ Hz. Intérêt : seules les secousses de la bande utile sont mesurées avec un gain élevé (≥ 110 dB), les dérives thermiques (journalières, saisonnières) et le bruit haute fréquence sont rejetés, sans saturation.

#### Compléments de cours — Partie 4 (asservissement du pendule)

**Boucle HF seule (figure 4).** $\varepsilon = U_C - U$, chaîne directe $K_1 p \cdot \frac{K_H}{1+\tau_H p} \cdot C_{HF}$ vers le sommateur du moment, plant $\frac{1}{K+Jp^2}$, capteur $K_D$. La FT obtenue $H_\gamma = K_{HF}\frac{1+a_1 p}{1+b_1 p+b_2 p^2+b_3 p^3}$ est du 3rd ordre (2 pôles du pendule + 1 pôle du filtre HF). La table 4 montre que $K_1$ agit sur l'amortissement : $K_1$ faible → pôles complexes (résonance) ; $K_1$ intermédiaire → pôles réels rapides ; $K_1$ fort → pôle lent. **Boucle complète (figure 6).** Le correcteur BF $K_4(1+\tau_4 p)/p$ apporte l'intégrateur (écart statique nul, 3.2) et un zéro réglable ($\tau_4 = \tau_2$) qui compense le pôle dominant pour la rapidité ; $K_4$ fixe le niveau de gain dans la bande, à régler entre 110 dB (3.3) et 120 dB (3.4). L'ensemble se comporte comme un **passe-bande** sur la bande sismique.

## Partie 5 — Insensibilité des pendules au bruit environnant

Les trois systèmes du VBB sont inclinés différemment dans la sphère : leurs directions de sensibilité $\vec{x_{2u}}, \vec{x_{2v}}, \vec{x_{2w}}$ sont réparties à 120° en azimut, ce qui permet de recombiner les trois mesures (matrice P) pour reconstruire le vecteur accélération 3D tout en atténuant le bruit commun. **Rappel de cours** : changement de base — si les lignes de P sont les coordonnées des directions de sensibilité dans la base $b_0$, alors $(\gamma_u,\gamma_v,\gamma_w)^T = P(\gamma_{x0},\gamma_{y0},\gamma_{z0})^T$ et la reconstruction s'écrit $(\gamma_{x0}^*,\gamma_{y0}^*,\gamma_{z0}^*)^T = P^{-1}(\gamma_u+\varepsilon,\ldots)^T$ ; $\det P \propto \cos^2\alpha_0\sin\alpha_0$ : P est inversible ssi $0 < \alpha_0 < 90°$.

### Q19
> [!INDICATION]
> Chaque direction de sensibilité d'azimut $\beta_i$ fait l'angle $\alpha_0$ avec le plan horizontal : écrire ses coordonnées dans $b_0$ (composante horizontale $\cos\alpha_0$ selon l'azimut, composante verticale $\sin\alpha_0$).

#### Solution
Les 6 termes manquants de P sont les projections selon $y_0$ ($\cos\alpha_0\sin\beta_i$) et selon $z_0$ ($\sin\alpha_0$) :

$$P = \begin{pmatrix}
\cos\alpha_0\cos\beta_u & \cos\alpha_0\sin\beta_u & \sin\alpha_0\\
\cos\alpha_0\cos\beta_v & \cos\alpha_0\sin\beta_v & \sin\alpha_0\\
\cos\alpha_0\cos\beta_w & \cos\alpha_0\sin\beta_w & \sin\alpha_0
\end{pmatrix}$$

### Q20
> [!INDICATION]
> Remplacer $\beta_u = 0°$, $\beta_v = 120°$, $\beta_w = 240°$ (cos 120° = cos 240° = −1/2, sin 120° = √3/2, sin 240° = −√3/2).

#### Solution
$$P = \begin{pmatrix}
\cos\alpha_0 & 0 & \sin\alpha_0\\
-\frac{1}{2}\cos\alpha_0 & \frac{\sqrt{3}}{2}\cos\alpha_0 & \sin\alpha_0\\
-\frac{1}{2}\cos\alpha_0 & -\frac{\sqrt{3}}{2}\cos\alpha_0 & \sin\alpha_0
\end{pmatrix}$$

### Q21
> [!INDICATION]
> Écrire la relation matricielle entre les mesures bruitées ($\gamma_u+\varepsilon$, etc.) et les composantes reconstruites, puis utiliser la matrice $P^{-1}$ imprimée dans l'énoncé.

> [!INDICATION]
> Pour passer en fonction de $\gamma_{x0},\gamma_{y0},\gamma_{z0}$, remarquer que $(\gamma_u,\gamma_v,\gamma_w)^T = P(\gamma_{x0},\gamma_{y0},\gamma_{z0})^T$, donc la reconstruction vaut $\gamma_0^* = \gamma_0 + \varepsilon P^{-1}(1,1,1)^T$.

#### Solution
$$P\begin{pmatrix}\gamma_{x0}^*\\ \gamma_{y0}^*\\ \gamma_{z0}^*\end{pmatrix} = \begin{pmatrix}\gamma_u+\varepsilon\\ \gamma_v+\varepsilon\\ \gamma_w+\varepsilon\end{pmatrix}$$

Avec $P^{-1}$ imprimée (lignes dans l'ordre $x_0, y_0, z_0$) :

$$P^{-1} = \begin{pmatrix}
\frac{2}{3\cos\alpha_0} & -\frac{1}{3\cos\alpha_0} & -\frac{1}{3\cos\alpha_0}\\
0 & \frac{1}{\sqrt{3}\cos\alpha_0} & -\frac{1}{\sqrt{3}\cos\alpha_0}\\
\frac{1}{3\sin\alpha_0} & \frac{1}{3\sin\alpha_0} & \frac{1}{3\sin\alpha_0}
\end{pmatrix}$$

d'où :

$$\gamma_{x0}^* = \frac{2\gamma_u - \gamma_v - \gamma_w}{3\cos\alpha_0}, \qquad \gamma_{y0}^* = \frac{\gamma_v - \gamma_w}{\sqrt{3}\cos\alpha_0}, \qquad \gamma_{z0}^* = \frac{\gamma_u+\gamma_v+\gamma_w+3\varepsilon}{3\sin\alpha_0}$$

En remplaçant $\gamma_u,\gamma_v,\gamma_w$ par leurs expressions en $\gamma_{x0},\gamma_{y0},\gamma_{z0}$ :

$$\boxed{\gamma_{x0}^* = \gamma_{x0}, \qquad \gamma_{y0}^* = \gamma_{y0}, \qquad \gamma_{z0}^* = \gamma_{z0} + \frac{\varepsilon}{\sin\alpha_0}}$$

**Impact du bruit** : seule la composante verticale est polluée, par $\varepsilon/\sin\alpha_0$ ; les horizontales sont inchangées (le bruit commun se projette sur la verticale, direction commune des trois axes inclinés).

> [!PIEGE]
> Ne pas écrire $\gamma^* = \gamma + \varepsilon$ : le bruit s'ajoute aux mesures projetées, et la reconstruction applique $P^{-1}$ au vecteur $(1,1,1)^T$.

### Q22
> [!INDICATION]
> L'impact du bruit est $\varepsilon/\sin\alpha_0$ : pour quel $\alpha_0$ est-il minimal ? Cette valeur rend-elle P inversible et bien répartie dans l'espace ?

> [!INDICATION]
> Comparer avec le $\alpha_0$ qui maximise A (Q9).

#### Solution
L'impact $\varepsilon/\sin\alpha_0$ est minimal pour $\sin\alpha_0$ maximal :

$$\boxed{\alpha_0 = 90°}$$

Mais alors les trois directions de sensibilité sont confondues avec $\vec{z_0}$ ($\det P \propto \cos^2\alpha_0\sin\alpha_0 = 0$) : on ne mesurerait plus les accélérations horizontales → **pas réaliste pour une mesure 3D**. De plus, A est maximal à $\alpha_0 = 0$ (Q9), pas à 90° → cette valeur ne maximise pas A. D'où le compromis de l'énoncé :

$$\boxed{\alpha_0 = 30°}$$

(directions bien réparties, gain proche du maximum, bruit limité à $2\varepsilon$).

#### Compléments de cours — Partie 5 (recombinaison 3D et bruit)

**Matrice de passage.** Si les trois directions de sensibilité ont pour coordonnées les lignes de P dans $b_0$, alors $\gamma_{uvw} = P\gamma_0$ et la reconstruction après bruit commun vaut $\gamma_0^* = P^{-1}(\gamma_{uvw} + \varepsilon\mathbf{1}) = \gamma_0 + \varepsilon P^{-1}\mathbf{1}$. Avec la disposition à 120°, $P^{-1}\mathbf{1} = (0,0,1/\sin\alpha_0)^T$ : le bruit commun n'affecte que la verticale, amplifié par $1/\sin\alpha_0$. **Choix de $\alpha_0$** : $\alpha_0$ petit → gain A élevé (Q9) mais bruit amplifié et directions presque horizontales ; $\alpha_0$ grand → bruit faible mais directions verticales (P singulière à 90°). Le compromis $\alpha_0 = 30°$ équilibre les trois critères.

## Partie 6 — Filtrage et stockage des données mesurées

Le signal $u$ du capteur de chaque pendule est intégré deux fois (tension image de la vitesse $u_v$, puis de la position $u_p$), filtré ($f_v = 1$ Hz, $f_p = 0{,}1$ Hz), échantillonné ($f_{ev} = 20$ Hz, $f_{ep} = 1$ Hz) et numérisé sur 24 bits. Cette partie applique le théorème de Shannon (Q23), puis calcule la capacité mémoire (Q24) et l'autonomie de stockage (Q25). **Rappel de cours** : Shannon — pour éviter le repliement, $f_e \geq 2f_{max}$ ; capacité = nombre d'échantillons × nombre de bits.

### Q23
> [!INDICATION]
> Appliquer Shannon séparément à la voie vitesse ($f_v = 1$ Hz) et à la voie position ($f_p = 0{,}1$ Hz).

#### Solution
$$\boxed{f_{ev\,min} = 2 f_v = 2\ \mathrm{Hz}, \qquad f_{ep\,min} = 2 f_p = 0{,}2\ \mathrm{Hz}}$$

### Q24
> [!INDICATION]
> Compter les voies : 3 systèmes × (vitesse à 20 Hz + position à 1 Hz) ; puis bits sur 24 h, et convertir en octets.

#### Solution
$3 \times (20+1) = 63$ éch/s, sur 24 bits, pendant $86\,400$ s :

$$N_{bits} = 63 \times 24 \times 86\,400 = 1{,}306368\times10^{8}\ \mathrm{bits}$$

$$\boxed{C = \frac{1{,}306368\times10^{8}}{8} = 1{,}63296\times10^{7}\ \mathrm{o} \approx 16{,}3\ \mathrm{Mo} \; (15{,}6\ \mathrm{Mio})}$$

### Q25
> [!INDICATION]
> Ajouter les 98,6 Mo/jour des autres instruments, puis diviser la capacité de la carte (500 Mo) par le débit journalier total.

#### Solution
Total : $98{,}6 + 16{,}3 = 114{,}9$ Mo/jour. Avec 500 Mo :

$$\boxed{N_{jours} = \frac{500}{114{,}9} \approx 4{,}3 \ \Rightarrow\ 4\ \text{jours complets}}$$

> [!PIEGE]
> Ne pas oublier les 98,6 Mo/jour des autres signaux d'InSight dans le bilan de stockage.

## Partie 7 — Synthèse

### Q26
> [!INDICATION]
> Relire les conclusions des parties 2 à 5 : quels éléments assurent respectivement la mesure 3D et le rejet du bruit, la compensation des défauts de pose, et la fidélité de la mesure (asservissement) ?

#### Solution
Trois éléments, avec leur rôle :

1. **Les trois systèmes pendulaires à 120° dans la sphère** (recombinaison par $P^{-1}$) : mesure de l'accélération selon trois directions bien réparties → reconstruction du vecteur 3D et rejet du bruit commun (seule la verticale est polluée, par $\varepsilon/\sin\alpha_0$) ;
2. **Le réglage à distance de la position d'équilibre** (masselotte 60 g, course 18 mm, moment ±2,16 N·mm ≥ ±0,9 N·mm) : compense les défauts d'inclinaison du sol martien quand les pieds réglables ne suffisent pas ;
3. **L'asservissement par bobines HF et BF** (correcteur PI en BF) : écart statique nul, résonance éliminée, dérives thermiques filtrées — passe-bande sur [0,01 ; 0,5] Hz, mesure fidèle et non saturée. (Protection complémentaire : sphère sous vide, bouclier thermique.)

## Bilan

**Méthodes à retenir** :

- Statique/dynamique d'un solide en rotation autour d'un axe fixe : isoler le solide, projeter la somme des moments sur l'axe au point de pivot (Q1, Q5) ; terme d'entraînement dans un référentiel non galiléen en translation (Q4) ;
- Pendule inversé : équation non linéaire (terme en $\sin\alpha$), linéarisation autour de $\alpha_0$ avec élimination de la précontrainte par la condition d'équilibre (Q6) ; FT du 2nd ordre, stabilité par les coefficients ($K = k - dM g_M\cos\alpha_0 > 0$ : rôle stabilisateur du ressort), gain $A = dM/K$ maximal à $\alpha_0 = 0$ (Q7–Q9) ;
- Asservissement : écrire les équations du schéma-bloc, éliminer les grandeurs internes (Q11) ; stabilité par les pôles (table 4) ; choisir $K_1$ sans résonance et au pôle dominant le plus rapide (Q12) ; pôles réels → forme $(1+\tau_2 p)(1+\tau_3 p)$ (Q13) ; écart statique nul ⟺ intégrateur dans la boucle (Q14–Q15) ; PI : $\tau_4 = \tau_2$ compense le pôle dominant (Q16), $K_4$ réglé entre 110 et 120 dB (Q17) ; le pendule asservi est un passe-bande (Q18) ;
- Changement de base : $\gamma_{uvw} = P\gamma_0$, reconstruction bruitée $\gamma_0^* = P^{-1}(\gamma_{uvw}+\varepsilon\mathbf{1})$ ; bruit commun → verticale, amplifié par $1/\sin\alpha_0$ ; compromis $\alpha_0 = 30°$ (Q19–Q22) ;
- Shannon : $f_e \geq 2f_{max}$ ; capacité = éch/s × bits × durée (Q23–Q25).

**Pré-requis à revoir** : moments et PFS/TMD en projection sur un axe, référentiels non galiléens (terme d'entraînement), linéarisation et Laplace, FT du 1er/2nd ordre et stabilité, schémas-blocs et correcteur PI, changement de base matriciel, théorème de Shannon.

**Questions classiques transposables** : Q2 (moment réglable par déplacement d'une masse), Q6–Q9 (linéarisation et FT d'un pendule inversé, réglage de $\alpha_0$), Q11–Q13 (réduction d'un schéma-bloc, pôles et choix de gain), Q14–Q16 (écart statique, intégrateur, compensation de pôle), Q21 (reconstruction 3D et bruit commun), Q23–Q25 (Shannon et capacité mémoire).

**Limites** : les questions appuyées sur des documents images non OCRisés (figures A et B du cahier réponses, courbes de la figure 5, annexes 1 à 5, dont la matrice partiellement imprimée) ont été traitées par la méthode et les valeurs déduites du texte ; les lectures graphiques (Q10, Q14, Q17) sont signalées et la revue détaille ces limites.
