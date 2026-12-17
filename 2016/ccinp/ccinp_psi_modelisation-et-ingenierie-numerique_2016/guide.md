# CCINP PSI — Modélisation et ingénierie numérique 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique PSI « Modélisation et ingénierie numérique » du concours CCINP, session 2016 (PSIMI06, jeudi 5 mai 2016, 8 h – 12 h, 4 h, **calculatrices interdites**). Le sujet de 19 pages porte sur la **suspension magnétorhéologique** (amortisseur à fluide MR, dit MagneRide) : caractérisation de l'amortisseur et asservissement par le courant de la bobine. Les exigences du cahier des charges (tableau 1) sont : temps de réponse à un échelon $T_{r5\%}<35$ ms, charge maximale $<800$ kg, marge de phase $>45°$.

**Découpage et notions mobilisées** — trois parties indépendantes, **42 questions** :

- **Partie II — Caractérisation et modélisation de l'amortisseur (Q1–Q5)** : modèle « quart de véhicule » (masse suspendue $m$, ressort $k$, amortisseur $c$) ; torseurs d'action mécanique, PFD, transformée de Laplace, forme canonique du second ordre, diagramme de Bode et résonance ;
- **Partie III — Description de l'amortisseur à fluide MR** : écoulement de Poiseuille dans la valve annulaire (Q6–Q15 : incompressibilité, équation de Navier-Stokes simplifiée, développements limités, débit, pertes de charge, ordre de grandeur des forces), effet magnétorhéologique (Q16–Q18), circuit magnétique et électrique de la bobine (Q19–Q36 : équations de Maxwell, ARQS, théorème d'Ampère, solénoïde, flux, inductance, circuit RL) ;
- **Partie IV — Caractérisation expérimentale (Q37–Q42)** : identification de $H(p)$ sur le banc d'essai (Q37–Q38), choix du capteur de déplacement (Q39–Q42). La partie IV.3 (boucle fermée, figure 18) ne comporte pas de question numérotée dans le texte extrait.

**Difficulté et gestion du temps** : 4 h pour 42 questions, soit moins de 6 minutes par question en moyenne. Les questions de cours pures (Q19–Q22, Q28) et les calculs directs (Q6, Q10, Q11, Q14–Q15, Q25–Q26, Q29, Q31–Q32, Q34) rapportent vite des points et doivent être traitées sans hésiter. Les questions plus lourdes sont le DL de Q9, l'ordre de grandeur de Q13, la chaîne Ampère/flux de Q30–Q31 et l'identification de Q37–Q38. **Questions abordables à ne pas laisser passer** : Q1–Q4 (modèle standard), Q7–Q8 (équation donnée), Q19–Q26 (électromagnétisme de cours), Q33–Q34 (schéma et maille simples), Q39–Q42 (premier ordre). La partie III.1 enchaîne des questions très guidées : suivre l'énoncé étape par étape.

**Limite de la source** : extraction texte sans OCR ; les figures (1 à 18) et le tableau 2 sont des images. Pour les questions qui s'y appuient (Q5, Q17, Q30–Q31, Q35, Q37–Q40), la méthode est donnée et la réponse déductible du texte, avec la limite signalée.

## Partie II — Caractérisation et modélisation de l'amortisseur (modèle quart de véhicule)

Cette partie met en place le modèle « quart de véhicule » qui servira toute l'étude : un degré de liberté vertical, la caisse (masse $m$) reliée à la roue (position imposée $z_r$) par un ressort $k$ et un amortisseur $c$ en parallèle. **Rappel de cours** : un torseur d'action mécanique se réduit en un point $P$ par sa résultante $\vec R$ et son moment $\vec M_P$ ; le PFD en résultante s'écrit $m\vec a=m\sum\vec F_{ext}$ ; en Laplace, avec des CI nulles, $\mathcal L[\dot f]=pF(p)$ et $\mathcal L[\ddot f]=p^2F(p)$ ; la forme canonique du second ordre est $H(p)=\dfrac{K}{1+\frac{2\xi}{\omega_0}p+\frac{p^2}{\omega_0^2}}$.

### Q1
> [!INDICATION]
> Rappeler la forme générale d'un torseur (résultante + moment au point de réduction) et appliquer les hypothèses : aucun frottement sec, seul le mouvement vertical, contact roue/sol permanent.

> [!INDICATION]
> En A, la liaison est réalisée par le ressort et l'amortisseur : leurs torseurs sont donnés dans l'énoncé (équations (1) et (2)) et n'ont qu'une composante verticale. En B (essieu–roue), penser « pivot ». En C (roue–sol), penser « contact ponctuel sans frottement ».

#### Solution
- liaison en A (caisse 2 – essieu 3, ressort + amortisseur) : seule la composante verticale de la résultante est non nulle :

$$\{\mathcal{T}_{A}\}=\begin{pmatrix}0\\0\\-c(\dot z_m-\dot z_r)-k(z_m-z_r)\\0\\0\\0\end{pmatrix}_{A}$$

- liaison en B (pivot essieu 3 – roue 4, d'axe $(B,\vec x)$) : résultante quelconque, moment nul suivant l'axe du pivot :

$$\{\mathcal{T}_{B}\}=\begin{pmatrix}X_B\\Y_B\\Z_B\\L_B\\0\\N_B\end{pmatrix}_{B}$$

- liaison en C (contact ponctuel roue 4 – bâti 1, sans frottement) : réaction normale verticale :

$$\{\mathcal{T}_{C}\}=\begin{pmatrix}0\\0\\N_C\\0\\0\\0\end{pmatrix}_{C}$$

- action de la pesanteur sur la caisse, appliquée en G ($\vec z$ vertical ascendant) :

$$\{\mathcal{T}_{\text{pes}\to 2}\}=\begin{pmatrix}0\\0\\-mg\\0\\0\\0\end{pmatrix}_{G}$$

> [!METHODE]
> Pour la « forme d'un torseur transmissible », partir des hypothèses de la liaison (pivot → moment nul selon l'axe ; ponctuelle sans frottement → réaction normale seule) avant d'écrire les composantes.

### Q2
> [!INDICATION]
> Appliquer le PFD à la caisse seule, en résultante suivant $\vec z$ : sommer les trois actions (pesanteur, ressort, amortisseur).

#### Solution
$$m\ddot z_m=-mg-c(\dot z_m-\dot z_r)-k(z_m-z_r)$$

Avec les hypothèses $\dot z_r=\ddot z_r=0$ :

$$\boxed{m\ddot z_m+c\dot z_m+k z_m=k z_r-mg}$$

### Q3
> [!INDICATION]
> Le changement de variable $z_{m0}=z_m+mg/k$ fait disparaître le terme constant : substituer $z_m=z_{m0}-mg/k$ (les dérivées sont inchangées).

#### Solution
$$m\ddot z_{m0}+c\dot z_{m0}+k z_{m0}-mg=k z_r-mg$$

$$\boxed{m\ddot z_{m0}+c\dot z_{m0}+k z_{m0}=k z_r}$$

> [!PIEGE]
> $z_{m0}$ est la position mesurée **autour de la position d'équilibre statique** (où le ressort est comprimé de $mg/k$) : le poids ne disparaît pas physiquement, il est absorbé par le changement de variable.

### Q4
> [!INDICATION]
> Passer l'équation de Q3 en Laplace avec des CI nulles ($\mathcal L[\ddot f]=p^2F$), puis diviser par $k$ pour faire apparaître la forme canonique et identifier $K$, $\xi_0$, $\omega_0$.

#### Solution
$$(mp^2+cp+k)Z_{m0}(p)=k Z_r(p)$$

$$H(p)=\frac{k}{mp^2+cp+k}$$

Après division du numérateur et du dénominateur par $k$ :

$$H(p)=\frac{1}{1+\dfrac{c}{k}p+\dfrac{m}{k}p^2}$$

Par identification avec $H(p)=\dfrac{K}{1+\frac{2\xi_0}{\omega_0}p+\frac{p^2}{\omega_0^2}}$ :

$$\boxed{K=1}$$

$$\boxed{\omega_0=\sqrt{\frac{k}{m}}}$$

$$\boxed{\xi_0=\frac{c}{2k}\omega_0=\frac{c}{2\sqrt{km}}}$$

### Q5
> [!INDICATION]
> Écrire $H(j\omega)$ avec $u=\omega/\omega_0$ et discuter le module $|H|=\frac{1}{\sqrt{(1-u^2)^2+4\xi_0^2u^2}}$ selon que $\xi_0<1/\sqrt2$ (résonance) ou non.

> [!INDICATION]
> La pulsation de résonance vaut $\omega_r=\omega_0\sqrt{1-2\xi_0^2}$ et le pic de gain $\frac{1}{2\xi_0\sqrt{1-\xi_0^2}}$ ; en haute fréquence, $|H|\sim1/u^2$ (asymptote $-40$ dB/déc).

#### Solution
$$|H(j\omega)|=\frac{1}{\sqrt{(1-u^2)^2+4\xi_0^2u^2}}$$

- Basse fréquence ($u\ll1$) : $|H|\approx1$ (0 dB) — la caisse suit la roue.
- Haute fréquence ($u\gg1$) : $|H|\approx1/u^2$, asymptote $-40$ dB/décade — filtre passe-bas de pulsation de coupure $\approx\omega_0$ : la caisse est isolée des vibrations rapides de la roue.
- $\xi_0=0{,}5<1/\sqrt2$ : **résonance** à $u_r=\sqrt{1-2\xi_0^2}\approx0{,}71$, pic de gain $\approx1{,}15$ ($+1{,}2$ dB) : les vibrations proches de $\omega_r$ sont amplifiées.
- $\xi_0=1{,}5>1/\sqrt2$ : pas de résonance, gain monotone de 1 vers 0 : aucune amplification.

**Commentaire** : la suspension MR règle $\xi_0=\xi_{sky}$ par le courant (la classique a un $\xi$ fixe). Fort amortissement → filtrage sans amplification (confort) ; faible amortissement → meilleure transmission des basses fréquences mais résonance amplifiée.

> [!METHODE]
> Diagramme de Bode d'un passe-bas du 2nd ordre : plateau à $20\log K$ dB en basse fréquence, asymptote $-40$ dB/déc au-delà de $\omega_0$, résonance si et seulement si $\xi<1/\sqrt2$.

#### Compléments de cours — Partie II (modèle quart de véhicule et second ordre)

**Torseurs d'action mécanique.** Toute action mécanique transmissible par une liaison se représente par un torseur $\{\mathcal{T}_{i\to j}\}_{P}=\begin{pmatrix}\vec R\\\vec M_P\end{pmatrix}$ ; la résultante ne dépend pas du point de réduction, le moment y dépend ($\vec M_Q=\vec M_P+\overrightarrow{QP}\wedge\vec R$). Cas usuels : contact ponctuel sans frottement → $\vec R$ normale, $\vec M=\vec0$ ; pivot d'axe $\vec u$ → $\vec M\cdot\vec u=0$.

**PFD et Laplace.** Pour un solide de masse $m$ en translation suivant $\vec z$ : $m\ddot z=\sum F_z$. Avec des CI nulles, la dérivation temporelle devient une multiplication par $p$ : c'est ce qui transforme l'équation différentielle de Q3 en équation algébrique de Q4.

**Forme canonique du second ordre.** $H(p)=\frac{K}{1+\frac{2\xi}{\omega_0}p+\frac{p^2}{\omega_0^2}}$ ; en sinusoïdal, avec $u=\omega/\omega_0$ : $H(j\omega)=\frac{K}{1-u^2+2j\xi u}$, donc $|H|=\frac{K}{\sqrt{(1-u^2)^2+4\xi^2u^2}}$. Résonance si $\xi<1/\sqrt2$ : $u_r=\sqrt{1-2\xi^2}$ et $|H|_{max}=\frac{K}{2\xi\sqrt{1-\xi^2}}$.

## Partie III — Description de l'amortisseur à fluide magnétorhéologique

**III.1 — Modélisation de l'écoulement du fluide dans la valve.** Cette sous-partie enchaîne des questions très guidées : incompressibilité (Q6), équation de l'écoulement et conditions aux limites (Q7–Q8), développement limité pour un entrefer mince (Q9), intégration du débit (Q10), comparaison à un calcul numérique (Q11), puis bilan des forces sur le piston (Q12–Q14) et application numérique (Q15). **Rappel de cours** : pour un fluide newtonien incompressible en écoulement de Poiseuille (régime rampant, $Re\ll1$), l'équation de Navier-Stokes se réduit à $\eta\Delta\vec v=\overrightarrow{\mathrm{grad}}\,P$ ; entre deux plans parallèles distant de $e$, le profil est parabolique $v(\gamma)=\frac{\Delta P}{2\eta L}\gamma(\gamma-e)$ et le débit par unité de largeur vaut $-\frac{e^3}{12\eta L}\Delta P$.

### Q6
> [!INDICATION]
> Incompressible = conservation du volume : le volume balayé par le piston par unité de temps passe entièrement par la valve, en sens inverse.

#### Solution
Avec $\vec V=-V_0\vec u_z$ (piston descendant), le fluide traverse la valve en montant :

$$\boxed{D_v=S_p V_0}$$

### Q7
> [!INDICATION]
> Condition d'adhérence à la paroi d'un cylindre immobile : la composante tangentielle de la vitesse du fluide s'annule au contact.

#### Solution
$$v_z(r_1)=0$$

$$v_z(r_2)=0$$

### Q8
> [!INDICATION]
> Intégrer deux fois $\frac{1}{r}\frac{d}{dr}(r\frac{dv_z}{dr})=\frac{\Delta P}{\eta L}$ (une primitive fait apparaître $\ln r$), puis utiliser les deux conditions aux limites.

#### Solution
$$v_z(r)=C_1\left[(r^2-r_1^2)-C_2\ln\frac{r}{r_1}\right]$$

$$\boxed{C_1=\frac{\Delta P}{4\eta L}}$$

$$\boxed{C_2=\frac{r_2^2-r_1^2}{\ln(r_2/r_1)}}$$

### Q9
> [!INDICATION]
> Poser $r=r_1+\gamma$, développer $r^2-r_1^2$, $\ln(r/r_1)$ et $C_2$ à l'ordre 2 en les petits rapports $e/r_1$ et $\gamma/r_1$ (DL donnés dans l'énoncé), puis simplifier.

#### Solution
$$r^2-r_1^2=2r_1\gamma+\gamma^2$$

$$\ln\frac{r}{r_1}\approx\frac{\gamma}{r_1}-\frac{\gamma^2}{2r_1^2}$$

$$C_2\approx2r_1^2+2r_1e$$

En reportant et en ne gardant que les termes d'ordre 2 :

$$v_z(\gamma)\approx\frac{\Delta P}{4\eta L}\left(2\gamma^2-2e\gamma\right)$$

$$\boxed{v_z(\gamma)=\frac{\Delta P}{2\eta L}\,\gamma(\gamma-e)}$$

> [!PIEGE]
> C'est le profil parabolique de Poiseuille **plan** : valable parce que $e\ll r_m$ ; ne pas garder les termes en $e\gamma^2/r_1$ (ordre 3).

### Q10
> [!INDICATION]
> La section élémentaire est $dS\approx w\,d\gamma$ ; intégrer le profil parabolique de Q9 entre 0 et $e$ (le résultat est celui de Poiseuille entre deux plans parallèles).

#### Solution
$$D_v=\int_0^e v_z(\gamma)\,w\,d\gamma$$

$$D_v=\frac{w\Delta P}{2\eta L}\int_0^e(\gamma^2-e\gamma)\,d\gamma$$

$$\boxed{D_v=-\frac{w e^3}{12\eta L}\Delta P}$$

### Q11
> [!INDICATION]
> Calculer le coefficient $we^3/(12\eta L)$ avec les valeurs numériques de l'énoncé et comparer à la valeur du logiciel ($-1{,}964\times10^{-10}\Delta P$).

#### Solution
Avec $w=2\pi r_m=2\pi\times7{,}5\times10^{-3}$ m, $e=10^{-3}$ m, $\eta=1{,}0$ Pa·s, $L=20\times10^{-3}$ m :

$$\frac{w e^3}{12\eta L}=\frac{2\pi\times7{,}5\times10^{-3}\times10^{-9}}{12\times1{,}0\times20\times10^{-3}}$$

$$62{,}5\pi\times10^{-12}\approx1{,}964\times10^{-10}\ \text{m}^3\cdot\text{Pa}^{-1}$$

$$\boxed{D_v\approx-1{,}964\times10^{-10}\,\Delta P}$$

L'approximation $e\ll r_m$ est **excellente** : le coefficient approché $1{,}9635\times10^{-10}$ diffère du coefficient exact (intégration de l'équation (5)) d'environ $0{,}03\,\%$.

### Q12
> [!INDICATION]
> Les pressions sont uniformes de part et d'autre du piston (hypothèse vi) : la résultante des forces de pression vaut la différence de pression fois la surface du piston, suivant $\vec u_z$.

#### Solution
$$\boxed{\vec F_p=-S_p\,\Delta P\,\vec u_z}$$

(avec $\Delta P=P(L)-P(0)$ ; norme $S_p|\Delta P|$).

### Q13
> [!INDICATION]
> Ordre de grandeur : vitesse $U$ dans la valve donnée par la conservation du débit ($D_v=Uwe$), contrainte visqueuse $\eta U/e$, surface latérale du piston $2\pi r_pL$ ; comparer à $F_p=S_p\Delta P$ avec $\Delta P$ tirée de la loi de Poiseuille (7).

#### Solution
$$U=\frac{S_pV_0}{we}$$

$$F_{\text{visc}}\sim\frac{\eta U}{e}\,2\pi r_p L$$

$$F_p=S_p\Delta P=\pi r_p^2\frac{12\eta L U}{e^2}$$

$$\frac{F_{\text{visc}}}{F_p}\sim\frac{e}{6r_p}$$

avec $e/(6r_p)=1/60\approx0{,}017$ :

$$\boxed{\text{Les forces de viscosité sont négligeables devant les forces de pression (≈ 2 \,\%)}}$$

### Q14
> [!INDICATION]
> Ne retenir que les forces de pression ; éliminer $\Delta P$ entre la loi (7) et $D_v=S_pV_0$ pour faire apparaître $F=\alpha V_0$.

#### Solution
$$|F|=S_p|\Delta P|$$

$$|F|=S_p\,\frac{12\eta L}{we^3}\,D_v$$

$$|F|=\frac{12\eta L S_p^2}{we^3}\,V_0$$

$$\boxed{\vec F=-\alpha\vec V}$$

$$\boxed{\alpha=\frac{12\eta L S_p^2}{w e^3}}$$

### Q15
> [!INDICATION]
> Application numérique : $S_p=\pi r_p^2$, $w=2\pi r_m$ ; regrouper pour faire apparaître $160\pi$ (les données $16\pi\approx50$ et $\pi/16\approx0{,}1963$ aident). Comparer à $\alpha_v\sim10^4$ kg/s.

#### Solution
$$\alpha=\frac{12\eta L\pi^2 r_p^4}{2\pi r_m e^3}$$

$$\alpha=\frac{6\pi\times1{,}0\times20\times10^{-3}\times10^{-8}}{7{,}5\times10^{-3}\times10^{-9}}$$

$$\alpha=160\pi$$

$$\boxed{\alpha\approx5{,}0\times10^{2}\ \text{kg/s}}$$

Comme $\alpha_v\sim10^4$ kg/s : **non**, cet amortisseur de taille réduite est ≈ 20 fois trop « faible » pour une automobile — c'est un modèle de banc d'essai.

> [!METHODE]
> Toujours commencer par l'expression littérale (ici $\alpha=12\eta LS_p^2/(we^3)$) avant l'application numérique, et ramener le résultat à l'unité SI (kg/s).

**III.2 — Influence du caractère ferromagnétique du fluide.** **Rappel de cours** : une particule ferromagnétique placée dans un champ $\vec B$ acquiert un moment induit $\vec m$ colinéaire à $\vec B$ ; l'énergie d'interaction dipôle-dipôle est minimale quand les dipôles alignés se mettent « tête-bêche », d'où la formation de chaînes le long des lignes de champ.

### Q16
> [!INDICATION]
> Expliquer le mécanisme microscopique : moment induit sur chaque particule, interaction dipôle-dipôle, organisation en chaînes selon $\vec B$ (figure 8).

#### Solution
Sous l'action du champ magnétique, chaque particule ferromagnétique acquiert un moment magnétique induit colinéaire à $\vec B$. Les interactions dipôle-dipôle (attraction entre pôles de signes opposés alignés) organisent les particules en **chaînes colinéaires aux lignes de champ**. Ces agrégats gênent l'écoulement dans la valve : la viscosité apparente du fluide augmente fortement, donc la force d'amortissement.

### Q17
> [!INDICATION]
> Lire la figure 9 : la loi linéaire $F=\alpha(H)V$ correspond aux portions de courbes qui sont des droites passant par l'origine.

#### Solution
La loi $\vec F=-\alpha(H)\vec V$ n'est valable que dans le domaine où les courbes $F(V)$ de la figure 9 sont des **droites passant par l'origine**, c'est-à-dire aux **faibles vitesses** du piston ; au-delà, la force sature. C'est acceptable si les vitesses de sollicitation restent dans ce domaine linéaire (donnée : $0<V_0<100$ mm/s). La plage exacte se lit graphiquement sur la figure 9 (image non OCRisée).

### Q18
> [!INDICATION]
> Comparer le temps de formation des agrégats (3 ms) à l'exigence 1.1 du tableau 1 ($T_{r5\%}<35$ ms).

#### Solution
$$3\ \text{ms}\ll35\ \text{ms}$$

$$\boxed{\text{Oui, ce temps de réponse est acceptable (marge d'un facteur ≈ 12)}}$$

**III.3 — Modélisation du circuit magnétique et du circuit électrique de la bobine.** **Rappel de cours** : équations de Maxwell en milieu non chargé : $\operatorname{rot}\vec H=\vec j+\frac{\partial\vec D}{\partial t}$, $\operatorname{div}\vec B=0$ ; en ARQS on néglige $\partial\vec D/\partial t$ ; théorème d'Ampère $\oint\vec H\cdot\vec{dl}=\sum I$ ; milieu linéaire : $\vec B=\mu_0\mu_r\vec H$ ; flux $\Phi=\iint\vec B\cdot d\vec S$ et inductance propre $L=\Phi_{propre}/i$ ; circuit RL série : $L\frac{di}{dt}+Ri=u$, constante de temps $\tau=L/R$.

### Q19
> [!INDICATION]
> Citer les deux équations de Maxwell utiles ici (conservation du flux magnétique et lien champ/courants).

#### Solution
$$\operatorname{rot}\vec H=\vec j+\frac{\partial\vec D}{\partial t}$$

$$\operatorname{div}\vec B=0$$

### Q20
> [!INDICATION]
> ARQS = négliger le courant de déplacement quand les variations sont lentes devant le temps de propagation $L/c$ ; simplifier Maxwell-Ampère.

#### Solution
L'ARQS consiste à négliger $\partial\vec D/\partial t$ devant $\vec j$ lorsque les champs varient lentement à l'échelle du temps de propagation $L/c$ sur la taille $L$ du système. Maxwell-Ampère devient :

$$\operatorname{rot}\vec H=\vec j$$

### Q21
> [!INDICATION]
> Intégrer $\operatorname{rot}\vec H=\vec j$ sur une surface s'appuyant sur un contour fermé et appliquer Stokes.

#### Solution
$$\oint_{\mathcal C}\vec H\cdot\vec{dl}=\sum I_{\text{enlacés}}$$

C'est le **théorème d'Ampère**.

### Q22
> [!INDICATION]
> Par symétrie (translation selon l'axe, rotation), $\vec H$ est axial à l'intérieur ; appliquer Ampère à un rectangle dont un côté intérieur vaut $H l$ et le côté extérieur est nul.

#### Solution
$$H\,l=n l\,i$$

$$\boxed{\vec H=n i\,\vec u_z\ \text{à l'intérieur}}$$

$$\boxed{\vec H=\vec 0\ \text{à l'extérieur}}$$

### Q23
> [!INDICATION]
> Conséquence directe du résultat Q22 sur la géométrie des lignes de champ.

#### Solution
À l'intérieur du solénoïde infini, les lignes de champ sont des **droites parallèles à l'axe** (champ uniforme) ; à l'extérieur, le champ est nul.

### Q24
> [!INDICATION]
> Pour un solénoïde fini, les lignes de champ se referment à l'extérieur ; relier cela à $\operatorname{div}\vec B=0$ (pas de monopôle magnétique).

#### Solution
Pour un solénoïde de longueur finie, les lignes de champ sont des **courbes fermées** : quasi rectilignes et parallèles à l'axe à l'intérieur, elles se resserrent aux extrémités puis se referment à l'extérieur (allure de l'aimant droit). C'est imposé par $\operatorname{div}\vec B=0$ : les lignes de champ magnétique sont toujours fermées (ou vont à l'infini).

### Q25
> [!INDICATION]
> Flux d'un champ uniforme $B=\mu_0ni$ à travers la section circulaire $\pi\delta^2$ d'une spire.

#### Solution
$$\phi=B\,\pi\delta^2$$

$$\boxed{\phi=\mu_0 n i\,\pi\delta^2}$$

### Q26
> [!INDICATION]
> Le flux propre est la somme des flux à travers les $N_t$ spires ($N_t=nl$) ; l'inductance propre vaut $L_p=\Phi_p/i$.

#### Solution
$$\Phi_p=N_t\phi$$

$$\Phi_p=\mu_0 n^2 l\,\pi\delta^2\,i$$

$$L_p=\frac{\Phi_p}{i}$$

$$\boxed{L_p=\mu_0 n^2 l\,\pi\delta^2}$$

(soit $L_p=\mu_0N_t^2\pi\delta^2/l$ avec $N_t=nl$).

### Q27
> [!INDICATION]
> Justifier par la symétrie de révolution du circuit et la canalisation totale des lignes de champ : axiales dans le noyau, radiales dans l'entrefer mince.

#### Solution
Le circuit magnétique est à symétrie de révolution et canalise la totalité des lignes de champ : au niveau de la bobine (noyau cylindrique), les lignes sont **axiales** ($\vec u_z$) et le champ uniforme ; dans l'entrefer entre E et D, les lignes traversent **radialement** ($\vec u_r$), et le champ y est uniforme car l'entrefer est mince (conservation du flux, $\operatorname{div}\vec B=0$).

### Q28
> [!INDICATION]
> Loi constitutive d'un milieu ferromagnétique doux (linéaire, sans hystérésis).

#### Solution
$$\boxed{\vec B=\mu_0\mu_r\vec H}$$

avec $\mu_r=\mu_1\simeq5\,000$ (acier) et $\mu_r=\mu_2\simeq2{,}5$ (fluide MR).

### Q29
> [!INDICATION]
> Conservation du flux (pas de fuite) : $B_1S_1=B_3S_3$ ; la surface de l'entrefer est la surface latérale $2\pi r_mh$ du cylindre de rayon moyen $r_m$ et de hauteur $h$.

#### Solution
$$B_1S_1=B_3\,2\pi r_m h$$

$$\boxed{B_3=B_1\frac{\pi r_0^2}{2\pi r_m h}}$$

(soit $B_3=B_1 r_0^2/(2r_mh)$).

### Q30
> [!INDICATION]
> Sur le contour C, la contribution de l'acier est négligeable car $H_1=B_1/(\mu_0\mu_1)$ avec $\mu_1=5\,000$ ; il reste deux traversées de l'entrefer, de longueur $e$ chacune, où règne $H_3$.

#### Solution
$$\frac{H_3}{H_1}=\frac{\mu_1}{\mu_2}$$

$$\frac{\mu_1}{\mu_2}=2\,000$$

$$\oint_{\mathcal C}\vec H\cdot\vec{dl}\simeq eH_3+eH_3$$

$$\boxed{\oint_{\mathcal C}\vec H\cdot\vec{dl}\simeq 2eH_3}$$

### Q31
> [!INDICATION]
> Appliquer le théorème d'Ampère au contour C ($N$ spires enlacées) pour obtenir $H_3$ en fonction de $i$, puis conclure sur le pilotage de $\alpha(H)$.

#### Solution
$$2eH_3=Ni$$

$$\boxed{H_3=\frac{Ni}{2e}}$$

Comme $\alpha=\alpha(H)$ (figure 9), **modifier $i$ modifie $H_3$, donc modifie $\alpha$** : c'est le pilotage de l'amortisseur.

> [!METHODE]
> Chaîne causale du pilotage : $i$ → (Ampère) $H_3=Ni/(2e)$ → (figure 9) $\alpha(H)$ → (Q14) force d'amortissement $\vec F=-\alpha\vec V$.

### Q32
> [!INDICATION]
> À géométrie et courant fixés, le flux propre est proportionnel à $\mu_r$ du milieu ; comparer bobine dans l'air ($\mu_2=1$, inductance $L_0$) et dans le fluide MR ($\mu_2\simeq2{,}5$).

#### Solution
$$\Phi_p\propto\mu_2$$

$$\boxed{L_\mu=\mu_2L_0}$$

### Q33
> [!INDICATION]
> La bobine réelle a un comportement inductif (flux propre → f.é.m. auto-induite) et résistif (fil de cuivre → pertes Joule) : les deux en série.

#### Solution
La bobine réelle se modélise par une **inductance $L_\mu$ en série avec une résistance $R_b$** :

```
   + ──── L_µ ──── R_b ──── −
```

### Q34
> [!INDICATION]
> Écrire la maille pour $t>0$ ($U_e=E$) et reconnaître un circuit RL série ; le temps caractéristique est $\tau=L/R$.

#### Solution
$$L_\mu\frac{di}{dt}+R_b\,i=E$$

$$\boxed{\tau=\frac{L_\mu}{R_b}}$$

et, avec $i(0)=0$ : $i(t)=\dfrac{E}{R_b}\left(1-e^{-t/\tau}\right)$.

### Q35
> [!INDICATION]
> Sur la figure 12, lire la constante de temps de chaque courbe (63 % de la valeur finale) ; comparer le rapport des deux $\tau$ à $\mu_2\simeq2{,}5$ et exprimer $L_0$ avec $R_b=1{,}7\ \Omega$.

#### Solution
Les deux courbes ont la même valeur finale $E/R_b$ ; leurs constantes de temps sont :

$$\tau_{\text{sans}}=\frac{L_0}{R_b}$$

$$\tau_{\text{avec}}=\frac{L_\mu}{R_b}=\mu_2\tau_{\text{sans}}$$

$$\boxed{\frac{\tau_{\text{avec}}}{\tau_{\text{sans}}}=\mu_2\simeq2{,}5}$$

$$\boxed{L_0=R_b\,\tau_{\text{sans}}=1{,}7\,\tau_{\text{sans}}}$$

La cohérence avec $L_\mu=\mu_2L_0$ se vérifie si le rapport des temps de montée lus vaut $\approx2{,}5$. (Figure 12 non OCRisée : critère donné, valeurs lues graphiquement.)

> [!PIEGE]
> Ne pas confondre valeur finale ($E/R_b$, identique avec et sans fluide) et constante de temps (multipliée par $\mu_2$) : la présence du fluide MR ne change pas $R_b$, seulement $L$.

### Q36
> [!INDICATION]
> Comparer à l'exigence 1.1 ($T_{r5\%}<35$ ms) les deux temps de réponse du système : la constante de temps électrique $\tau=L_\mu/R_b$ et le temps de formation des agrégats (3 ms).

#### Solution
$$\tau=\frac{L_\mu}{R_b}\ll35\ \text{ms}$$

$$3\ \text{ms}\ll35\ \text{ms}$$

$$\boxed{\text{Oui, le facteur d'amortissement }\alpha\text{ peut être adapté en « temps réel »}}$$

#### Compléments de cours — Partie III (fluides, électromagnétisme, circuits)

**Écoulement de Poiseuille.** Pour un fluide newtonien incompressible en régime laminaire établi entre deux parois immobiles, $\eta\Delta\vec v=\overrightarrow{\mathrm{grad}}\,P$. Entre deux plans parallèles distant de $e$ (écoulement selon $z$, invariance selon $y$) : profil parabolique $v_z(\gamma)=\frac{\Delta P}{2\eta L}\gamma(\gamma-e)$ et débit par unité de largeur $q=-\frac{e^3}{12\eta L}\Delta P$. Pour un entrefer annulaire mince ($e\ll r_m$), le même résultat s'applique avec la largeur $w=2\pi r_m$ (ce que vérifie Q11 à 0,03 % près). Le débit volumique se conserve le long d'une canalisation à paroi rigide (incompressibilité, Q6).

**Forces sur le piston.** La résultante des forces de pression vaut $S_p\Delta P$ ; les forces de viscosité, en $\eta U/e$ sur la surface latérale, sont ici négligeables (rapport $e/6r_p\approx2\,\%$, Q13). D'où la loi d'amortissement linéaire $\vec F=-\alpha\vec V$ avec $\alpha=12\eta LS_p^2/(we^3)$.

**Électromagnétisme en ARQS.** Maxwell : $\operatorname{rot}\vec H=\vec j+\partial\vec D/\partial t$ et $\operatorname{div}\vec B=0$ ; en ARQS, $\operatorname{rot}\vec H=\vec j$, d'où le théorème d'Ampère $\oint\vec H\cdot\vec{dl}=\sum I$ par Stokes. Milieu linéaire : $\vec B=\mu_0\mu_r\vec H$. Solénoïde infini : $\vec H=ni\vec u_z$ à l'intérieur, nul à l'extérieur. Flux $\Phi=\iint\vec B\cdot d\vec S$ ; inductance propre $L=\Phi_{propre}/i$ ; conservation du flux dans un circuit magnétique sans fuite ($B_1S_1=B_3S_3$). La circulation de $\vec H$ le long d'un circuit magnétique vaut $Ni$ et se concentre dans l'entrefer quand $\mu_{acier}\gg\mu_{fluide}$ : d'où $H_3=Ni/(2e)$.

**Circuit RL.** Bobine réelle = $L$ en série avec $R$. Échelon de tension : $L\frac{di}{dt}+Ri=E$, solution $i(t)=\frac{E}{R}(1-e^{-t/\tau})$ avec $\tau=L/R$. Changer le milieu magnétique ($\mu_2$) multiplie $L$ par $\mu_2$ et donc $\tau$ par $\mu_2$, sans changer la valeur finale $E/R$.

## Partie IV — Caractérisation expérimentale de la suspension MR

**IV.1 — Identification des paramètres pilotant la suspension.** **Rappel de cours** : sur un diagramme de Bode en gain, un passe-bas du second ordre a un plateau à $20\log K$ dB, une asymptote à $-40$ dB/décade, et un pic de résonance à $\omega_r=\omega_0\sqrt{1-2\xi^2}$ si $\xi<1/\sqrt2$ ; le temps de réponse réduit $\omega_0T_{r5\%}$ se lit sur un abaque en fonction de $\xi$.

### Q37
> [!INDICATION]
> Reconnaître sur la figure 14 la forme d'un passe-bas du 2nd ordre (plateau 0 dB, asymptote −40 dB/déc) ; le gain statique se lit sur le plateau.

> [!INDICATION]
> $\omega_0$ se lit au croisement de l'asymptote $-40$ dB/déc avec 0 dB ; le pic de résonance est à $\omega_r=0{,}934\,\omega_0$ (rapport donné en Q38).

#### Solution
$$H(p)=\frac{1}{1+\frac{2\xi_0}{\omega_0}p+\frac{p^2}{\omega_0^2}}$$

$$\boxed{K=1}$$

$\omega_0$ se lit graphiquement sur la figure 14 au croisement de l'asymptote $-40$ dB/décade avec l'axe 0 dB (figure non OCRisée).

### Q38
> [!INDICATION]
> Utiliser $\left(\omega_r/\omega_0\right)^2=1-2\xi_0^2$ avec la valeur donnée 0,8725 pour trouver $\xi_0$, puis lire l'abaque (figure 15) à cette valeur de $z$.

#### Solution
$$\left(\frac{\omega_r}{\omega_0}\right)^2=1-2\xi_0^2$$

$$1-2\xi_0^2=0{,}8725$$

$$\xi_0^2=\frac{1-0{,}8725}{2}$$

$$\xi_0^2=0{,}06375$$

$$\boxed{\xi_0\approx0{,}25}$$

À $z=0{,}25$, l'abaque (figure 15) donne un temps de réponse réduit $\omega_0T_{r5\%}\approx5$ :

$$\boxed{T_{r5\%}\approx\frac{5}{\omega_0}}$$

(Figures 14 et 15 non OCRisées : méthode et relations données.)

**IV.2 — Caractérisation du capteur de déplacement.** **Rappel de cours** : réponse à un échelon d'un premier ordre $H(p)=\frac{K}{1+\tau p}$ : $s(t)=KS(1-e^{-t/\tau})$ ; la constante de temps $\tau$ se lit à 63 % de la valeur finale et $T_{r5\%}\approx3\tau$. Un capteur est « instantané » devant un système si sa constante de temps est très inférieure aux temps caractéristiques du système.

### Q39
> [!INDICATION]
> Sur chaque courbe de la figure 17, lire la valeur finale $S$ puis l'instant où la réponse vaut $0{,}63S$ : c'est $\tau$ ; en déduire $T_{r5\%}\approx3\tau$.

#### Solution
- capteur capacitif ($S\approx12$ SI) :

$$\boxed{\tau_{\text{capacitif}}\approx2\times10^{-3}\ \text{s}}$$

- capteur optique ($S\approx16$ SI) :

$$\boxed{\tau_{\text{optique}}\approx2\times10^{-4}\ \text{s}}$$

soit $T_{r5\%}\approx6$ ms (capacitif) et $T_{r5\%}\approx0{,}6$ ms (optique). (Figure 17 non OCRisée : lectures graphiques approchées.)

### Q40
> [!INDICATION]
> Le capteur choisi doit être assez rapide pour ne pas déformer la mesure de la suspension : comparer $3\tau$ à l'exigence 1.1 (35 ms) et à la période des sollicitations (20 Hz → 50 ms) ; la plage de mesure doit couvrir 10 mm (tableau 2).

#### Solution
Le **capteur optique** convient : $T_{r5\%}\approx0{,}6$ ms $\ll35$ ms et bande passante $\approx\frac{1}{2\pi\tau}\approx800$ Hz $\gg20$ Hz. Le capacitif ($T_{r5\%}\approx6$ ms) ajouterait sa propre dynamique aux réponses rapides.

$$\boxed{\text{Capteur optique (triangulation laser)}}$$

### Q41
> [!INDICATION]
> « Instantané » signifie : constante de temps du capteur négligeable devant celle du système (35 ms) et devant la période minimale des sollicitations.

#### Solution
$$\tau_{\text{capteur}}\ll T_{\text{suspension}}=35\ \text{ms}$$

$$\tau_{\text{capteur}}\ll\frac{1}{2\pi\times20\ \text{Hz}}\approx8\ \text{ms}$$

$$\boxed{\text{Le capteur optique peut être considéré comme « instantané » devant la suspension}}$$

### Q42
> [!INDICATION]
> Si le capteur est instantané, sa fonction de transfert ne dépend plus de $p$ : quelle fonction reste-t-il ?

#### Solution
$$H_{\text{capteur}}(p)=K$$

$$\boxed{\text{C'est un gain pur (capteur proportionnel, de gain }K\approx1\text{ en unité SI})}$$

> [!METHODE]
> Chaîne de mesure : capteur (gain $K$, dynamique négligeable) → le système mesuré n'est pas « ralenti » par la chaîne d'acquisition ; c'est le critère de choix d'un capteur (Q40–Q41).

**IV.3 — Pilotage de la suspension et choix du correcteur.** Le texte extrait ne comporte pas de question numérotée ici : la page correspond au schéma de la figure 18 (boucle fermée : consigne $V_{m\text{ref}}=0$, correcteur $C(p)$, bobine, suspension ; exigence 1.3 : marge de phase $>45°$). Aucune question n'y est traitée.

## Bilan

**Méthodes à retenir** :

- **Modèle quart de véhicule (Q1–Q5)** : torseur d'une liaison = résultante + moment au point de réduction (pivot → moment nul selon l'axe ; ponctuelle sans frottement → normale seule) ; PFD selon $\vec z$ ; changement de variable autour de la position d'équilibre ($z_{m0}=z_m+mg/k$) ; Laplace avec CI nulles ; identification de $K$, $\omega_0=\sqrt{k/m}$, $\xi_0=c/(2\sqrt{km})$ sur la forme canonique ; Bode : passe-bas du 2nd ordre, résonance ssi $\xi<1/\sqrt2$, $u_r=\sqrt{1-2\xi^2}$, pic $\frac{1}{2\xi\sqrt{1-\xi^2}}$.
- **Poiseuille dans la valve (Q6–Q15)** : incompressibilité → $D_v=S_pV_0$ ; adhérence $v_z(r_1)=v_z(r_2)=0$ ; double intégration → profil logarithmique (Q8) ; DL à l'ordre 2 pour $e\ll r_1$ → profil parabolique plan $v_z=\frac{\Delta P}{2\eta L}\gamma(\gamma-e)$ ; débit $D_v=-\frac{we^3}{12\eta L}\Delta P$ (écart ≈ 0,03 % avec le calcul exact, Q11) ; forces de pression dominantes (viscosité ≈ $e/6r_p$) ; $\vec F=-\alpha\vec V$, $\alpha=\frac{12\eta LS_p^2}{we^3}\approx5\times10^2$ kg/s (modèle réduit).
- **Effet MR (Q16–Q18)** : chaînes de particules alignées sur $\vec B$ → viscosité apparente ; loi linéaire aux faibles vitesses ; temps de réponse 3 ms ≪ 35 ms.
- **Électromagnétisme et bobine (Q19–Q36)** : Maxwell + ARQS → Ampère ; solénoïde infini $\vec H=ni\vec u_z$ ; $L_p=\mu_0n^2l\pi\delta^2$ ; conservation du flux $B_1S_1=B_3S_3$ ; circulation $\simeq2eH_3=Ni$ → $H_3=Ni/(2e)$ ; $L_\mu=\mu_2L_0$ ; bobine = $L_\mu$ série $R_b$, $\tau=L_\mu/R_b$, rapport des $\tau$ = $\mu_2\approx2{,}5$ ; pilotage en temps réel de $\alpha$.
- **Identification et capteur (Q37–Q42)** : $K=1$ (plateau 0 dB), $\xi_0\approx0{,}25$ via $(\omega_r/\omega_0)^2=1-2\xi_0^2=0{,}8725$, $T_{r5\%}\approx5/\omega_0$ (abaque) ; capteur optique ($\tau\approx0{,}2$ ms, $T_{r5\%}\approx0{,}6$ ms ≪ 35 ms), instantané → gain pur $K$.

**Pré-requis à revoir** : torseurs et PFD, transformée de Laplace et forme canonique du 2nd ordre, écoulement de Poiseuille (plans et annulaire mince), équations de Maxwell et ARQS, théorème d'Ampère et solénoïde, flux et inductance propre, circuit RL et échelon, lecture de diagrammes de Bode et de réponses à un échelon.

**Questions classiques transposables** : Q4 (identification d'un 2nd ordre), Q5 (résonance et Bode), Q8–Q10 (Poiseuille), Q13 (ordre de grandeur des forces), Q14–Q15 (loi d'amortissement et unités), Q22/Q26 (solénoïde et inductance), Q29–Q31 (conservation du flux et Ampère), Q34–Q35 (RL et rapport $\mu_2$), Q39–Q42 (capteur du premier ordre et critère « instantané »).

**Limites** : les questions appuyées sur des figures non OCRisées (figures 2, 3, 9, 10, 12, 14, 15, 17, tableau 2, figure 18) ont été traitées par la méthode et les relations déductibles du texte ; les lectures graphiques (Q5, Q17, Q30, Q35, Q37–Q40) sont données à titre indicatif et la revue détaille ces limites. Aucune valeur non déductible du texte n'a été inventée.
