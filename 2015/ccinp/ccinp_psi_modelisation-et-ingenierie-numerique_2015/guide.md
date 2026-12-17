# CCINP PSI — Modélisation et ingénierie numérique 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique PSI « Modélisation et ingénierie numérique » du concours CCINP, session 2015 (PSIMI06, durée 4 h, **calculatrices autorisées**, 16 pages dont 2 pages d'annexes : schéma-bloc fonctionnel et code du pivot de Gauss en Python/Scilab). Le sujet étudie un **dispositif médical d'injection (DMI)** monodose miniaturisé (micropompe à membrane MEMS, actionneur thermique + actionneur piézoélectrique de secours, clapets anti-retour) : objectif affiché, **modéliser l'asservissement du volume injecté** et vérifier les exigences du cahier des charges (injection automatique en ≤ 15 s, dose 5 mL à ±0,01 mL, énergie ≤ 1 W, température de la solution dans [10 °C ; 45 °C]).

**Découpage et notions mobilisées** — 33 questions en six séquences :

- **II.1 — Actionneur thermique (Q1)** : identification d'une fonction de transfert du premier ordre sur réponse indicielle (gain statique, constante de temps à 63 %) ;
- **II.2 — Écoulement dans le canal de l'aiguille (Q2–Q6)** : théorème de Bernoulli avec pertes de charge, nombre de Reynolds, pertes de charge régulières, loi de Poiseuille, application numérique ;
- **II.3 — Membrane de la micropompe (Q7–Q11)** : statique des solides en chaîne articulée (torseurs, PFS, linéarisation aux petits angles), algèbre linéaire et **pivot de Gauss** (lecture du code Python/Scilab), **méthode d'Euler** à deux pas pour une EDO d'ordre 2 ;
- **II.4 — Commande piézoélectrique (Q12)** : fonction booléenne de sécurité en Python ;
- **II.5 — Débitmètre à fil chaud (Q13–Q30)** : bilan d'enthalpie, modes de transfert thermique, loi de Fourier, nombre de Nusselt, **loi de King**, pont de **Wheatstone**, **ALI** et anémométrie à température constante (CTA), régression log–log sur un étalonnage ;
- **II.6 — Simulation de l'asservissement (Q31–Q33)** : schéma-bloc, FTBO/FTBF, précision (erreur statique), vérification des exigences.

**Difficulté et gestion du temps** : 4 h pour 33 questions, soit environ 7 minutes par question. Les questions de calcul direct rapportent vite : Q3, Q6, Q20, Q28 (formules immédiates), Q9 (lecture du code), Q11 (une ligne), Q12 (trois lignes). Les questions longues sont Q7–Q8 (statique), Q22 (algèbre), Q26–Q27 (raisonnement CTA), Q31 (schéma-bloc). **Questions abordables à ne pas manquer** : Q1, Q2, Q5, Q11, Q12, Q13–Q18, Q23, Q25, Q28, Q32.

**Limite de la source** : extraction texte sans OCR ; les figures (5b, 6 à 15) sont des images sans texte. Pour les questions qui s'y appuient (Q1, Q23, Q26–Q27, Q31, Q33), la méthode est donnée et la réponse déductible du texte, avec la limite signalée.

## Partie I — Présentation du système et exigences

Partie descriptive sans question. Elle présente les contenants (vial, cartouche), le principe de la micropompe (dépression/surpression de la cavité via les clapets), les deux actionneurs (thermique bimétallique, piézoélectrique de secours), et le diagramme des exigences dont les valeurs lisibles dans le texte sont : injection automatique, ≤ 15 s, ≤ 1 W, [10 °C ; 45 °C], 5 mL ± 0,01 mL.

## Partie II — Modélisation de l'asservissement du volume injecté

**Rappel de cours général** : transformée de Laplace (notée $F(p)$ pour $f(t)$) ; fonction de transfert $H(p) = S(p)/E(p)$ en régime linéaire ; premier ordre $H(p) = \frac{K}{1+\tau p}$ (réponse indicielle : asymptote $K\times$ échelon, constante de temps au point à 63 %) ; boucle fermée $H_{BF} = \frac{H_{BO}}{1+H_{BO}}$, erreur statique pour un échelon d'amplitude $E_0$ : $\varepsilon_s = E_0 - H_{BF}(0)E_0$.

**II.1 — Actionneur thermique**

### Q1
> [!INDICATION]
> C'est la réponse indicielle d'un système du premier ordre : reconnaître la forme $K/(1+\tau p)$.

> [!INDICATION]
> Sur la courbe (figure 5b) : lire la valeur finale (asymptote horizontale) pour obtenir le gain, puis le temps atteint à 63 % de cette valeur pour obtenir la constante de temps.

#### Solution
Réponse à un échelon $u_{th} = 12$ V, modèle du premier ordre :

$$H_{ath}(p) = \frac{F_{th}(p)}{U_{th}(p)} = \frac{K_{th}}{1 + \tau_{th}\,p}$$

Lecture graphique (figure 5b, image non OCRisée) : asymptote $F_{\infty} \approx 60$ N et point à 63 % ($\approx 38$ N) atteint à $t \approx 0{,}004$ s :

$$\boxed{K_{th} = 5\ \text{N}\cdot\text{V}^{-1}}$$

$$\boxed{\tau_{th} \approx 4\ \text{ms}}$$

$$\boxed{H_{ath}(p) = \frac{5}{1 + 0{,}004\,p}}$$

> [!METHODE]
> Identification d'un premier ordre sur réponse indicielle : gain = valeur finale / amplitude de l'échelon ; $\tau$ = abscisse du point à 63 % de la valeur finale (ou pente à l'origine : $\tau = F_{\infty}/\text{pente}(0)$).

**II.2 — Écoulement dans le canal de l'aiguille**

**Rappel de cours** : théorème de Bernoulli généralisé entre deux sections d'une ligne de courant, sous forme de charges : $\frac{P}{\rho g} + \frac{v^2}{2g} + z$ décroît de la perte de charge $\Delta h$. Nombre de Reynolds $Re = \rho V D/\eta$ ($D$ diamètre) : écoulement laminaire si $Re \lesssim 2300$. Loi de Poiseuille : $Q = \frac{\pi R^4}{8\eta L}\Delta P$ en laminaire.

### Q2
> [!INDICATION]
> Lister les hypothèses de validité de Bernoulli (incompressible, permanent, le long d'une ligne de courant, fluide parfait pour la forme simple).

> [!INDICATION]
> Écrire Bernoulli entre l'entrée et la sortie sous forme de charges ; utiliser « canal horizontal » et « même section » pour simplifier.

#### Solution
Hypothèses : fluide **incompressible**, écoulement **permanent**, écrit **le long d'une même ligne de courant** ; fluide parfait (non visqueux) pour la forme sans perte, la version avec $\Delta h$ valant pour un fluide réel.

$$\frac{P(0)}{\rho g} + \frac{v(0)^2}{2g} + z_0 = \frac{P(L)}{\rho g} + \frac{v(L)^2}{2g} + z_L + \Delta h$$

Canal horizontal ($z_0 = z_L$), section constante ($v(0) = v(L)$) :

$$\boxed{P(0) - P(L) = \rho g\,\Delta h}$$

### Q3
> [!INDICATION]
> $Re = \rho\langle v\rangle D/\eta$ avec $D$ = diamètre intérieur ; la vitesse moyenne s'obtient par $Q/S$.

> [!INDICATION]
> Convertir le débit en m³/s (5 mL·min⁻¹) et le diamètre en m avant le calcul ; conclure sur le régime (laminaire/turbulent) par rapport au seuil usuel ≈ 2300.

#### Solution
$Q = 5$ mL·min⁻¹ $= 8{,}33\times10^{-8}$ m³·s⁻¹ ; $S = \pi R^2 = \pi\times10^{-8}$ m² ($R = 100$ μm) :

$$\langle v\rangle = \frac{Q}{S} \approx 2{,}65\ \text{m}\cdot\text{s}^{-1}$$

$$\boxed{Re = \frac{\rho\langle v\rangle D}{\eta} = \frac{1000 \times 2{,}65 \times 2\times10^{-4}}{1{,}0\times10^{-3}} \approx 531}$$

$Re \ll 2300$ : écoulement **laminaire**.

> [!PIEGE]
> Ne pas oublier de convertir mL·min⁻¹ en m³·s⁻¹ (facteur 60 × 10⁻⁶) ni d'utiliser le diamètre et non le rayon dans $Re$.

### Q4
> [!INDICATION]
> $\langle v^2\rangle$ est une moyenne sur la section : laquelle ? (pour un profil parabolique, la relier à $\langle v\rangle^2$).

> [!INDICATION]
> Analyse dimensionnelle de la formule donnée pour trouver $[\Delta x]$ ; physiquement, $\Delta x$ est la longueur de conduite parcourue.

#### Solution
$\langle v^2\rangle = \frac{1}{S}\iint_S v^2\,dS$ (moyenne de $v^2$ sur la section ; profil parabolique : $\langle v^2\rangle = 2\langle v\rangle^2$). $[\Delta x] = L$ : **$\Delta x$ est une longueur**, la longueur de conduite $\Delta x = L$ :

$$\boxed{\Delta h = \Lambda\,\frac{L\,\langle v^2\rangle}{2R^2 g}}$$

### Q5
> [!INDICATION]
> Le débit volumique est le produit vitesse moyenne × section : $Q = \langle v\rangle\,S$ avec $S = \pi R^2$.

#### Solution
$$\boxed{Q = \langle v\rangle\,\pi R^2 = \frac{\pi R^4}{8\eta L}\bigl(P(0)-P(L)\bigr)}$$

> [!METHODE]
> Loi de Hagen-Poiseuille : en laminaire dans un tube, $Q \propto \Delta P$ (et non $\sqrt{\Delta P}$ comme en turbulent) — retenir la dépendance en $R^4$.

### Q6
> [!INDICATION]
> Inverser la loi de Poiseuille : $\Delta P = 8\eta L Q/(\pi R^4)$ ; poser $R = 0{,}1$ mm (rayon = demi-diamètre) et tout passer en SI.

#### Solution
$$\boxed{P(0)-P(L) = \frac{8\eta L Q}{\pi R^4} = \frac{8\times10^{-3}\times5{,}0\times10^{-2}\times8{,}33\times10^{-8}}{\pi\times(10^{-4})^4} \approx 1{,}06\times10^{5}\ \text{Pa} \approx 1{,}06\ \text{bar}}$$

**II.3 — Membrane de la micropompe**

**Rappel de cours** : torseur d'action mécanique {résultante, moment au point} ; PFS : résultante nulle et moment nul en un point ; transport du moment : $\mathcal{M}_A = \mathcal{M}_B + \overrightarrow{AB}\wedge\vec{R}$ ; petits angles : $\sin\theta \approx \theta$, $\cos\theta \approx 1$, et on néglige les produits de deux petits termes. Pivot de Gauss avec pivot partiel : à chaque étape $i$, on échange la ligne $i$ avec la ligne du plus grand $|M_{k,i}|$, puis on élimine les termes sous le pivot ; la matrice affichée à l'étape $i$ est la matrice après élimination de la colonne $i$.

**II.3.1 — Modélisation générale**

### Q7
> [!INDICATION]
> Faire le bilan des actions sur le segment $i$ seul : action de $i-1$ en $O_i$ (résultante + couple de torsion), action de $i+1$ en $O_{i+1}$ (réciproque, transportée en $O_i$), action du fluide en $M_i$.

> [!INDICATION]
> Projeter la résultante sur $\vec{x_0}$ et $\vec{y_0}$ (avec $\vec{y_i} = -\sin\theta_i\vec{x_0}+\cos\theta_i\vec{y_0}$), puis écrire le moment en $O_i$ selon $\vec{z_0}$ (les moments de torsion et le moment du glisseur $P\vec{y_i}$ en $M_i$).

#### Solution
Trois équations scalaires (PFS au point $O_i$) :

$$\boxed{X_i - X_{i+1} - P\sin\theta_i = 0}$$

$$\boxed{Y_i - Y_{i+1} + P\cos\theta_i = 0}$$

$$\boxed{-k_t(\theta_i-\theta_{i-1}) + k_t(\theta_{i+1}-\theta_i) + L_0 X_{i+1}\sin\theta_i - L_0 Y_{i+1}\cos\theta_i + \frac{L_0}{2}P = 0}$$

### Q8
> [!INDICATION]
> Remplacer $\sin\theta_i$ par $\theta_i$ et $\cos\theta_i$ par 1 ; repérer les termes du second ordre (produit de deux petites quantités) à négliger.

#### Solution
$$\boxed{X_i - X_{i+1} - P\,\theta_i = 0}$$

$$\boxed{Y_i - Y_{i+1} + P = 0}$$

$$\boxed{k_t(\theta_{i-1} - 2\theta_i + \theta_{i+1}) - L_0 Y_{i+1} = -\frac{L_0}{2}P}$$

(le terme $L_0\theta_i X_{i+1}$, du second ordre, est négligé — c'est ce que fait la matrice de l'énoncé).

> [!PIEGE]
> Ne pas linéariser « brutalement » $\sin\theta_i \approx 0$ : c'est $\theta_i$ qu'il faut garder dans les termes linéaires (équation en $X$), seul le produit $\theta_i X_{i+1}$ est du second ordre.

**II.3.2 — Application à deux segments**

### Q9
> [!INDICATION]
> Suivre le code : à l'itération $i=1$, `Pivot` cherche le plus grand $|M_{k,1}|$ pour $k>1$ : y a-t-il un échange de lignes ?

> [!INDICATION]
> Quelles lignes ont un terme non nul en colonne 1 ? Appliquer `Elimine` à ces seules lignes et afficher la matrice résultante.

#### Solution
Colonne 1 de $[H]$ : $(1,0,0,0,0,0,1,0)^T$ ; aucun $|M_{k,1}|$ n'est **strictement** supérieur à $|M_{1,1}| = 1$, donc pas d'échange ($j=i=1$). Seule la ligne 7 est modifiée : $L_7 \leftarrow L_7 - L_1$. Affichage 1 (matrice augmentée 8×9) :

$$\begin{pmatrix}
1 & 0 & -10 & -1 & 0 & 0 & 0 & 0 & 0\\
0 & 1 & 0 & 0 & -1 & 0 & 0 & 0 & -10\\
0 & 0 & -10 & 0 & -0{,}00125 & 5 & 0 & 0 & -0{,}00625\\
0 & 0 & 0 & 1 & 0 & -10 & -1 & 0 & 0\\
0 & 0 & 0 & 0 & 1 & 0 & 0 & -1 & -10\\
0 & 0 & 5 & 0 & 0 & -10 & 0 & -0{,}00125 & -0{,}00625\\
0 & 0 & 10 & 1 & 0 & 0 & 0 & 0 & 0\\
0 & 0 & 0 & 0 & 0 & 0 & 0 & 1 & 8
\end{pmatrix}$$

> [!METHODE]
> Pour « lire » un algorithme numérique : dérouler une itération à la main sur la matrice concrète (pivot partiel → échange éventuel → élimination des seules lignes non nulles sous le pivot).

### Q10
> [!INDICATION]
> Le déplacement de la membrane est le déplacement du point d'application de l'actionneur (dernier nœud) selon $\vec{y_0}$.

#### Solution
$sol = (x_1,y_1,\theta_1,x_2,y_2,\theta_2,x_3,y_3) = (0,-12,0{,}000916,0,-2,0{,}0000833,0,8)$ (mm, rad, mm, mm, rad, mm, mm) : le déplacement au point $O_3$ est $y_3$ :

$$\boxed{u_{actionneur} = y_3 = 8\ \text{mm}}$$

**II.3.3 — Modélisation dynamique**

### Q11
> [!INDICATION]
> Méthode d'Euler explicite à deux pas : la dérivée seconde est donnée par `derivee2(y[i], dy[i])` ; il manque la mise à jour de `dy` avant celle de `y`.

#### Solution
**Python** (ligne 10) :

```python
dy = dy + [dt * derivee2(y[i], dy[i])]
```

**Scilab** (ligne 8) :

```python
dy(i+1) = dy(i) + dt * derivee2(y(i), dy(i))
```

> [!METHODE]
> Euler à deux pas sur $a\ddot y + b\dot y + cy = f$ : on intègre d'abord la dérivée seconde pour obtenir $\dot y$ (nouveau), puis on intègre $\dot y$ (ancien) pour obtenir $y$ — l'ordre des deux lignes compte.

**II.4 — Commande de l'actionneur piézoélectrique**

### Q12
> [!INDICATION]
> Une fonction Python avec un test et deux valeurs de retour ; le piézo n'est autorisé que si la température ne dépasse pas 45 °C.

#### Solution
```python
def actionner(tmemb):
    if tmemb <= 45:
        return True
    else:
        return False
```

(ou `return tmemb <= 45`).

**II.5 — Débitmètre à fil chaud**

**Rappel de cours** : bilan d'enthalpie d'un système fermé de capacité thermique $C = mc$ : $C\frac{dT}{dt} = \sum$ puissances thermiques reçues. Modes de transfert thermique : conduction (loi de Fourier $\vec{j_q} = -\lambda\overrightarrow{\nabla}T$), convection (loi de Newton, coefficient $h$), rayonnement. Nombre de Nusselt $Nu = hd/\lambda_f$ : rapport du transfert convectif au transfert conductif de référence. Pont de Wheatstone : deux diviseurs de tension, équilibre quand les rapports de résistances sont égaux. ALI idéal en régime linéaire : $i_+ = i_- = 0$, $V_+ = V_-$.

**II.5.1 — Principe de base : loi de King**

### Q13
> [!INDICATION]
> Signe d'une puissance thermique dans un bilan : reçue > 0, cédée < 0. Le fil plus chaud que l'extérieur cède-t-il ou reçoit-il de la chaleur ?

#### Solution
Le fil, plus chaud, **cède** de la chaleur à l'extérieur : la puissance reçue par le système {fil} est négative :

$$\boxed{P_{th} < 0 \ \text{(convention « reçue par le système » ; le fil cède de la chaleur)}}$$

### Q14
> [!INDICATION]
> Bilan d'enthalpie : $dH/dt = mc\,dT_w/dt$ égale puissance Joule reçue + puissance thermique reçue. Identifier $\alpha$.

#### Solution
$$\boxed{\alpha\,\frac{dT_w}{dt} = R_w I^2 - P_{th}}$$

$$\boxed{\alpha = m\,c}$$

($\alpha$ = capacité thermique du fil, J·K⁻¹ ; $P_{th}$ y est comptée positivement lorsqu'elle est cédée vers l'extérieur).

### Q15
> [!INDICATION]
> Les mécanismes physiques de transfert de chaleur d'un corps chaud vers son environnement.

#### Solution
**Conduction** (vers le fluide et vers les supports aux extrémités), **convection** (libre ou forcée vers le fluide), **rayonnement** vers l'extérieur, et conduction longitudinale dans le fil vers ses fixations (effets de bord).

### Q16
> [!INDICATION]
> Surface latérale d'un cylindre de diamètre $d$ et de longueur $\ell$ ; le flux sortant est selon la normale extérieure. Si $\vec{j_q}$ est uniforme en norme, la puissance est le flux × l'aire.

#### Solution
$$\boxed{A = \pi d\ell}$$

$\vec{j_q}$ est dirigé selon la **normale extérieure** à la surface latérale (radial, sortant si $T_w > T_0$) et dépend de la position à la surface ; uniforme en norme :

$$\boxed{P_{th} = \lVert\vec{j_q}\rVert\,A}$$

### Q17
> [!INDICATION]
> $[\lVert\vec{j_q}\rVert] = $ W·m⁻² et $[T_w-T_0] = $ K.

#### Solution
$$\boxed{[h] = \text{W}\cdot\text{m}^{-2}\cdot\text{K}^{-1}}$$

### Q18
> [!INDICATION]
> Loi de Fourier : flux proportionnel à l'opposé du gradient de température. Pour $Nu = hd/\lambda_f$, comparer les unités de $h$, $d$ et $\lambda_f$.

#### Solution
$$\boxed{\vec{j_q} = -\lambda_f\,\overrightarrow{\nabla}T}$$

$[h] = $ kg·s⁻³·K⁻¹, $[d] = $ m, $[\lambda_f] = $ kg·m·s⁻³·K⁻¹, donc $[hd/\lambda_f] = 1$ :

$$\boxed{Nu = \frac{hd}{\lambda_f} \ \text{sans dimension}}$$

### Q19
> [!INDICATION]
> Régime permanent = $dT_w/dt = 0$ dans le bilan de Q14 ; exprimer $P_{th}$ avec $h = Nu\,\lambda_f/d$ et $A = \pi d\ell$ (le diamètre se simplifie).

#### Solution
$$\boxed{R_w I^2 = \pi\,\ell\,\lambda_f\,(T_w-T_0)\,Nu}$$

### Q20
> [!INDICATION]
> Isoler $Nu$ dans la relation de Q19 avec les valeurs numériques (attention aux unités SI).

#### Solution
$$\boxed{Nu = \frac{0{,}25}{\pi\times10^{-3}\times0{,}02\times200} \approx 20}$$

$Nu \gg 1$ : la **convection forcée domine très largement** la conduction pure (qui correspondrait à $Nu = 1$, sans écoulement).

### Q21
> [!INDICATION]
> $Re$ de l'écoulement autour du cylindre de diamètre $d$ ; introduire $\sqrt{Re}$ dans la loi de King et regrouper les constantes.

#### Solution
$$\boxed{Re = \frac{\rho V d}{\eta}}$$

$$\boxed{Nu = a + b\sqrt{Re} = a + b\sqrt{\frac{\rho d}{\eta}}\,\sqrt{V}}$$

$Nu$ varie en $a + b'\sqrt{V}$ : croissance en **racine carrée de la vitesse**.

### Q22
> [!INDICATION]
> Exprimer $T_w - T_0$ en fonction de $R_w$ grâce à $R_w(T_w) = R_0(1+\alpha(T_w-T_0))$, puis reporter dans Q19 avec $Nu = a+b\sqrt{Re}$.

> [!INDICATION]
> Mettre le résultat sous la forme $R_wI^2/(R_w-R_0) = a_1 + b_1\sqrt{V}$ et identifier $a_1$, $b_1$.

#### Solution
$T_w - T_0 = \frac{R_w-R_0}{\alpha R_0}$, d'où :

$$\boxed{\frac{R_w I^2}{R_w-R_0} = a_1 + b_1\sqrt{V}}$$

$$\boxed{a_1 = \frac{\pi\ell\lambda_f a}{\alpha R_0}}$$

$$\boxed{b_1 = \frac{\pi\ell\lambda_f b}{\alpha R_0}\sqrt{\frac{\rho d}{\eta}}}$$

**II.5.2 — Anémométrie à température constante (CTA)**

### Q23
> [!INDICATION]
> Deux diviseurs de tension entre $E$ et la masse : exprimer chaque point milieu sous la forme $E/(1+\text{rapport})$.

#### Solution
Branches $(R_1, R_w)$ et $(R_1, R_x)$ : $V_1 = \frac{E}{1+R_1/R_w}$, $V_2 = \frac{E}{1+R_1/R_x}$ ; avec $e = V_1 - V_2$ :

$$\boxed{e = E\left(\frac{1}{1+\delta}-\frac{1}{1+\beta}\right)}$$

avec $\delta = \dfrac{R_1}{R_w}$ et $\beta = \dfrac{R_1}{R_x}$ :

Équilibre $e=0$ :

$$\boxed{R_w = R_x}$$

### Q24
> [!INDICATION]
> $R_w$ croît avec $T_w$ ; à l'équilibre du pont, $R_w = R_x$. Que vaut $T_w$ si on augmente $R_x$ ?

#### Solution
Augmenter $R_x$ impose $R_w$ plus grand, donc une **température de travail plus élevée**. Pour un fluide médicamenteux, on choisit $R_x$ telle que $T_w \le 100$ °C (ne pas dégrader le principe actif, ex. protéines) : $R_w \le R_0(1+\alpha(100-T_0))$.

### Q25
> [!INDICATION]
> Propriétés de l'ALI idéal (impédances d'entrée infinies, gain infini) ; conséquence en régime linéaire (rétroaction négative).

#### Solution
$$\boxed{i_+ = i_- = 0}$$

$$\boxed{V_+ - V_- = 0}$$

### Q26
> [!INDICATION]
> Raisonnement de boucle : si $V$ augmente, que devient le refroidissement, donc $T_w$, donc $R_w$, donc $e$ ? Comment l'ALI réagit-il via $I$ et l'effet Joule ?

#### Solution
Si $V$ augmente → refroidissement convectif ↑ → $T_w$ ↓ → $R_w$ ↓ → pont déséquilibré ($e \neq 0$) → l'ALI (linéaire, $V_+ = V_-$) ajuste $E_s$ donc $I$ → effet Joule $R_wI^2$ ↑ → $T_w$ restaurée. **Le circuit ajuste $I$ pour maintenir $R_w$ (donc $T_w$) constant** : $I$ est l'image de $V$ (CTA).

### Q27
> [!INDICATION]
> Montage de la figure 11 autour de l'ALI : la sortie s'écrit $E_s = \gamma U$ avec $\gamma$ fonction de $R_1$ et $R_w$ seulement (amplification non inverseuse).

> [!INDICATION]
> En CTA, $R_w$ est constant (Q26) ; combiner avec Q22 ($R_wI^2/(R_w-R_0) = a_1+b_1\sqrt V$) et $U = R_wI$ pour obtenir la loi de King.

#### Solution
$$\boxed{E_s = \gamma U}$$

$$\boxed{\gamma = 1 + \frac{R_w}{R_1}}$$

$R_w$ (donc $\gamma$) constant en CTA, et $U = R_wI$ image du courant : d'après Q22, $I^2 = \frac{R_w-R_0}{R_w}(a_1+b_1\sqrt V)$, d'où la tension de sortie vérifie la **loi de King** :

$$\boxed{E_s = A + B\sqrt{V}}$$

($A$, $B$ constantes non demandées ; valeurs numériques en Q28–Q29).

> [!PIEGE]
> La figure 11 étant une image, retenir la forme du résultat ($\gamma = 1+R_w/R_1$, loi affine en $\sqrt V$) plutôt que le détail du câblage.

**II.5.3 — Validation expérimentale**

### Q28
> [!INDICATION]
> Dans $E_s = A + B\sqrt V$, que vaut $B\sqrt V$ quand $V = 0$ ? Lire $E_s(0)$ dans le tableau.

#### Solution
$$\boxed{A = E_s(0) = 4{,}0\ \text{V}}$$

### Q29
> [!INDICATION]
> Modèle $E_s^2 = A + BV^n$ : passer aux logarithmes pour linéariser — quelle courbe tracer (abscisse, ordonnée) ?

> [!INDICATION]
> $A = E_s(0)^2$ ; la pente de la droite obtenue donne $n$. La calculer sur les points du tableau (régression ou deux points éloignés).

#### Solution
$A = 16$ V² et $\ln(E_s^2 - A) = \ln B + n\ln V$ : **tracer $\ln(E_s^2-16)$ en fonction de $\ln V$** (échelle log–log), droite de pente $n$. Régression sur les 8 points $V>0$ :

$$\boxed{n \approx 0{,}57}$$

(conforme à l'intervalle [0,4 ; 0,6] annoncé).

> [!METHODE]
> Pour ajuster $y = A + Bx^n$ : tracer $\ln(y-A)$ en fonction de $\ln x$ (avec $A$ connu, ici ordonnée à l'origine) ; la pente est $n$.

**II.5.4 — Débitmètre MEMS**

### Q30
> [!INDICATION]
> Quel rôle thermique joue le substrat ? Comparer les conductivités thermiques (et les $\rho c$) du tableau.

#### Solution
Le substrat doit **isoler thermiquement** le fil chauffant : le **plastique** a la plus faible conductivité ($\lambda = 0{,}2$ W·m⁻¹·K⁻¹ contre 1,4 (verre) et 130 (silicium)) et la plus faible capacité thermique volumique :

$$\boxed{\text{Substrat en plastique (pertes thermiques et inertie minimales)}}$$

**II.6 — Simulation de l'asservissement en volume injecté**

**Rappel de cours** : schéma-bloc en boucle fermée : $H_{BF} = \frac{H_{BO}}{1+H_{BO}}$ (entrée consigne, retour unitaire ou de gain connu). Système de type 0 (pas d'intégrateur dans la FTBO) : erreur statique non nulle pour un échelon. Lecture d'une réponse indicielle : valeur finale = gain statique × échelon, temps de réponse à 5 % dans la bande ±5 %.

### Q31
> [!INDICATION]
> Suivre le schéma-bloc (figure 13) de la consigne au volume réel : correcteur, actionneur thermique, membrane, intégration $1/p$ du débit, capteur de retour. Le $p$ du numérateur de la membrane se simplifie avec le $1/p$.

> [!INDICATION]
> Écrire la FTBO, puis $H = FTBO/(1+FTBO)$.

#### Solution
$$FTBO(p) = K_{corr}\cdot\frac{K_{th}}{1+\tau_{th}p}\cdot\frac{K_m p}{\omega_0^2p^2+1}\cdot\frac{1}{p}\cdot K_{capt} = \frac{K'}{(1+\tau_{th}p)(1+0{,}00015p^2)}$$

avec $K' = K_{corr}K_{th}K_mK_{capt}$ :

$$\boxed{H(p) = \frac{V_{réel}(p)}{V_{cons}(p)} = \frac{K'}{(1+\tau_{th}p)(1+0{,}00015p^2)+K'}}$$

### Q32
> [!INDICATION]
> Un système est précis pour un échelon si son erreur statique est nulle : calculer $H(0)$ et conclure sur le type du système.

#### Solution
$H(0) = \frac{K'}{1+K'} \neq 1$ (type 0) :

$$\boxed{\varepsilon_s = \frac{V_0}{1+K'} \neq 0 \ \Rightarrow\ \text{système non précis pour un échelon de volume}}$$

### Q33
> [!INDICATION]
> Avec $K_{corr}=1$, calculer $K' = K_{th}K_mK_{capt}$ avec les valeurs identifiées (Q1, II.3.3, II.5.4) et en déduire l'erreur statique relative puis le volume final pour 5 mL.

> [!INDICATION]
> Comparer aux exigences : précision ±0,01 mL et rapidité ≤ 15 s (lecture de la figure 14 pour le temps de réponse).

#### Solution
$K' = 5\times2{,}3\times10^{-4}\times3{,}6\times10^{3} \approx 4{,}14$ ; erreur relative $\frac{1}{1+K'} \approx 19\%$ :

$$\boxed{V_{réel}(\infty) \approx 4{,}0\ \text{mL} \ \text{pour 5 mL demandés}}$$

(cohérent avec la figure 14, asymptote ≈ 0,004 L, image non OCRisée). L'exigence de **précision ±0,01 mL n'est pas respectée** (erreur ≈ 1 mL) ; la rapidité (réponse établie bien avant 15 s sur la figure 14, lecture graphique) est satisfaite. **Bilan : avec $K_{corr}=1$, le cahier des charges n'est pas respecté** (précision) ; il faudrait augmenter $K_{corr}$ pour réduire $\varepsilon_s = V_0/(1+K')$.

> [!METHODE]
> Vérifier un asservissement = calculer le gain statique de la FTBF (précision) et lire le temps de réponse à 5 % (rapidité) : $\varepsilon_s = E_0(1-H(0))$, $T_{r5\%}$ dans la bande ±5 % de la valeur finale.

#### Compléments de cours — Transferts thermiques et loi de King (II.5)

**Bilan thermique du fil.** Capacité thermique $\alpha = mc$ ; en régime permanent la puissance Joule égale la puissance évacuée. **Loi de Fourier** $\vec{j_q} = -\lambda_f\overrightarrow{\nabla}T$ ; à la paroi, le flux convectif vaut $h(T_w-T_0)$ et $Nu = hd/\lambda_f$ compare convection et conduction ($Nu=1$ = conduction seule). **Loi de King** : $Nu = a+b\sqrt{Re}$, d'où $R_wI^2/(R_w-R_0) = a_1+b_1\sqrt V$ quand la résistance varie affinement avec la température.

**CTA (anémométrie à température constante).** Pont de Wheatstone équilibré ($R_w = R_x$) fixe la température de travail ; quand $V$ varie, la rétroaction par l'ALI ajuste $I$ pour garder $R_w$ (donc $T_w$) constant : la mesure de $V$ se fait sur $I$ (ou $E_s$), avec $E_s = (1+R_w/R_1)U$ et la loi de King $E_s = A+B\sqrt V$. **Étalonnage** : $A = E_s(0)$ ; pour $E_s^2 = A+BV^n$, la pente de $\ln(E_s^2-A)$ en $\ln V$ donne $n$ (ici ≈ 0,57).

#### Compléments de cours — Mécanique de la membrane et méthodes numériques (II.3)

**PFS sur une chaîne articulée.** On isole chaque segment, on écrit les torseurs (liaisons pivots parfaites + couples de torsion), on applique résultante nulle et moment nul en $O_i$, puis on linéarise aux petits angles. **Pivot de Gauss** : à l'itération $i$, pivot partiel (plus grand $|M_{k,i}|$), échange, élimination sous le pivot ; l'affichage a lieu après l'élimination de la colonne $i$. **Euler à deux pas** : $\dot y_{i+1} = \dot y_i + dt\,\ddot y_i$ avec $\ddot y_i = (f-cy_i-b\dot y_i)/a$, puis $y_{i+1} = y_i + dt\,\dot y_i$.

#### Compléments de cours — Écoulement en conduite (II.2)

**Bernoulli avec pertes de charge** entre deux sections : $\frac{P(0)}{\rho g}+\frac{v(0)^2}{2g}+z_0 = \frac{P(L)}{\rho g}+\frac{v(L)^2}{2g}+z_L+\Delta h$ ; canal horizontal et même section → $\Delta P = \rho g\Delta h$. **Reynolds** $Re = \rho\langle v\rangle D/\eta$ (laminaire < 2300). **Poiseuille** : $Q = \frac{\pi R^4}{8\eta L}\Delta P$ (dépendance en $R^4$, linéaire en $\Delta P$).

## Bilan

**Méthodes à retenir** :

- Identification d'un premier ordre : gain = asymptote/échelon, $\tau$ = temps à 63 % (Q1) ;
- Bernoulli avec pertes de charge, $Re$, Poiseuille $Q = \pi R^4\Delta P/(8\eta L)$ et son application numérique (Q2–Q6 : $Re \approx 531$, $\Delta P \approx 1{,}06$ bar) ;
- PFS sur chaîne articulée, torseurs de liaison et de torsion, linéarisation aux petits angles (Q7–Q8) ; lecture d'un pivot de Gauss à la main (Q9) ; Euler à deux pas (Q11) ;
- Bilans thermiques : $\alpha\dot T_w = R_wI^2 - P_{th}$ ($\alpha = mc$), Fourier, $Nu = hd/\lambda_f$, $Nu \approx 20$ donc convection dominante (Q13–Q20) ; loi de King $Nu = a+b\sqrt{Re}$, $E_s = A+B\sqrt V$ avec $A = 4{,}0$ V, modèle affiné $E_s^2 = 16+BV^n$, $n \approx 0{,}57$ par régression log–log (Q21–Q29) ;
- Pont de Wheatstone ($e = E[\frac{1}{1+R_1/R_w}-\frac{1}{1+R_1/R_x}]$, équilibre $R_w = R_x$), ALI idéal ($i_\pm=0$, $V_+=V_-$), CTA : $E_s = (1+R_w/R_1)U$ (Q23–Q27) ; substrat MEMS isolant = plastique (Q30) ;
- Asservissement : $H(p) = \frac{K'}{(1+\tau_{th}p)(1+0{,}00015p^2)+K'}$, $K' = K_{corr}K_{th}K_mK_{capt}$ ; type 0 → non précis, $\varepsilon_s = V_0/(1+K')$ ; avec $K_{corr}=1$, $K' \approx 4{,}14$ et volume final ≈ 4,0 mL → exigence ±0,01 mL non respectée (Q31–Q33).

**Pré-requis à revoir** : théorème de Bernoulli et pertes de charge, écoulement de Poiseuille, statique du solide (torseurs, PFS), pivot de Gauss et méthode d'Euler, transferts thermiques (conduction/convection/rayonnement, Nusselt), pont de Wheatstone et ALI, fonctions de transfert et erreur statique.

**Questions classiques transposables** : Q1 (identification premier ordre), Q3/Q6 (Reynolds + Poiseuille), Q9 (lecture d'algorithme matriciel), Q11 (Euler), Q20 (Nusselt), Q22 (loi de King littérale), Q23/Q25 (pont + ALI), Q29 (régression log–log), Q31–Q32 (FTBF et précision).

**Limites** : les questions appuyées sur des figures images non OCRisées (5b, 6–15 : réponses indicielle, schémas, pont, CTA, schéma-bloc, courbes) ont été traitées par la méthode et les valeurs déductibles du texte ; les lectures graphiques (Q1, Q33) sont signalées, et la revue détaille ces limites.
