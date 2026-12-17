# CCINP TSI — Modélisation 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de modélisation de la filière TSI (TSIMO06), session 2015 : durée 3 heures, **calculatrices autorisées**. Le sujet porte sur un **système de récupération d'énergie à partir des vibrations ambiantes** : un générateur résonant constitué d'une poutre encastrée (âme + deux lames de céramique piézoélectrique PZT + électrodes) portant une masse ponctuelle à son extrémité libre, dont la base est excitée par les vibrations de l'environnement (tablier de pont). **Trois parties indépendantes, 36 questions** :

- **Partie I (Q1–Q8, questions I.1 à I.8 du sujet)** : modèle dynamique de l'ensemble poutre + masse (torseurs, PFD), équivalence avec un modèle « poutre seule soumise à un effort en bout », puis raideur équivalente en flexion (torseur de cohésion, moment de flexion, déformée, flèche, application numérique) ;
- **Partie II (Q9–Q20, questions II.1 à II.12)** : modèle masse–ressort–amortisseur $m\ddot u + \mu\dot u + ku = f(t)$, $\mu = \mu_m + \mu_e$ ; efficacité sous excitation finie (énergies) puis harmonique (produit scalaire sur les fonctions $T$-périodiques, puissances moyennes, transformée de Laplace) ; optimisation et incertitudes ;
- **Partie III (Q21–Q36, questions III.1 à III.16)** : modèle électromécanique couplé ; forme matricielle $X' = LX$, changement de variable, réduction de $M$ (polynôme caractéristique, diagonalisabilité), résolution de l'ED matricielle, efficacité et coefficient $\mu_e$.

**Notions mobilisées** : torseurs et principes fondamentaux de la dynamique ; RDM de la poutre droite en flexion ; ED linéaires à coefficients constants ; produit scalaire sur $C^0_T$ ; transformée de Laplace ; réduction des matrices (polynôme caractéristique, diagonalisabilité, changement de base) ; calcul intégral ; incertitudes.

**Difficulté et gestion du temps** : compter environ 1 h par partie. La partie III est la plus calculatoire (matrices 3×3, nombres complexes, intégrales) mais très guidée : les matrices $R$, $Q$, $D$ et $N(s)$ sont données. **Questions abordables à ne pas manquer** : Q1–Q5 (torseurs directs), Q8 (application numérique de cours), Q9, Q12, Q13–Q14 (produit scalaire), Q15, Q18, Q19–Q20 (optimisation et incertitudes), Q22–Q25 (calculs de déterminants et de polynôme caractéristique), Q29, Q35–Q36 (intégrales et bilan énergétique).

**Limite de la source** : les figures 1 à 6 sont extraites en texte ASCII illisible, mais toutes les données nécessaires (géométrie, modules, paramètres, matrices $M$ et $N(s)$) figurent en clair dans le texte de l'énoncé ; aucune valeur n'est inventée.

## Partie I — Modélisation du générateur piézoélectrique

Cette partie passe du modèle dynamique complet (base + poutre + masse, figure 2) à un modèle « poutre seule soumise à un effort en bout » (figure 3), puis calcule la raideur de flexion de la poutre (figure 4). **Rappels de cours** : le torseur cinétique d'un solide en translation se réduit à la quantité de mouvement, et le moment dynamique en un point $O$ vaut $\vec\delta_O = \overrightarrow{OG}\wedge m\vec a$ ; le PFD s'écrit $\{D_{E/R}\} = \{\mathcal{T}_{ext\to E}\}$ (résultante et moment séparément) ; en RDM, pour une poutre droite, le torseur de cohésion en $G$ s'obtient en isolant une portion et en écrivant son équilibre, et la loi d'Euler–Bernoulli s'écrit $EI_{Gz}v''(x) = M_{fz}(x)$ avec les conditions d'encastrement $v(0) = v'(0) = 0$.

**A. Modèle d'excitation équivalent — questions I.1 à I.5 du sujet (Q1 à Q5).**

### Q1
> [!INDICATION]
> Lister les actions mécaniques extérieures sur $E = \{S_p, m\}$ : penser au poids (la poutre est de masse négligeable — où s'applique le poids ?) et à l'action de la liaison complète $S_B \to S_P$.

> [!INDICATION]
> La liaison glissière entre $S_B$ et $S_R$ n'agit pas directement sur $E$ : ne pas la compter ici.

#### Solution
Bilan des actions mécaniques extérieures sur $E$ :

- l'**action de pesanteur** : seul le poids de la masse $m$ intervient, appliqué en $A$ : $\vec P = -mg\,\vec{e_y}$ ;
- l'**action de la liaison complète** $S_B \to S_P$, transmissible en $O$ :

$$\{\mathcal{T}_{S_B\to S_P}\}_{O} = \begin{pmatrix} X_{BP}\,\vec{e_x} + Y_{BP}\,\vec{e_y} + Z_{BP}\,\vec{e_z} \\ L\,\vec{e_x} + M_{BP}\,\vec{e_y} + N_{BP}\,\vec{e_z} \end{pmatrix}_{O}$$

### Q2
> [!INDICATION]
> Quel est le mouvement de $E$ par rapport à $S_R$ ? (la poutre est solidaire de la base, elle-même en translation selon $\vec{e_y}$).

> [!INDICATION]
> Exprimer d'abord la quantité de mouvement $\vec\sigma(E/S_R)$, puis le moment dynamique en $O$ (masse ponctuelle en $A$ : $\vec\delta_O = \overrightarrow{OA}\wedge m\vec\Gamma$).

#### Solution
$E$ est en translation par rapport à $S_R$ : tout point de $E$ a pour accélération $\vec\Gamma = \gamma\,\vec{e_y}$. La quantité de mouvement vaut :

$$\vec\sigma(E/S_R) = m\gamma\,\vec{e_y}$$

et le moment dynamique en $O$ :

$$\vec\delta_O(E/S_R) = \overrightarrow{OA} \wedge m\gamma\,\vec{e_y} = \ell\,\vec{e_x} \wedge m\gamma\,\vec{e_y}$$

$$\boxed{\vec\delta_O(E/S_R) = m\,\ell\,\gamma\,\vec{e_z}}$$

$$\{D_{E/S_R}\}_{O} = \begin{pmatrix} m\gamma\,\vec{e_y} \\ m\ell\gamma\,\vec{e_z} \end{pmatrix}_{O}$$

> [!METHODE]
> Solide en translation = un seul vecteur accélération pour tous les points ; le torseur dynamique se réduit alors à $(\vec\sigma, \vec\delta_O)$ avec $\vec\delta_O = \overrightarrow{OG}\wedge\vec\sigma$ pour un solide de centre de masse $G$.

### Q3
> [!INDICATION]
> Appliquer le PFD à $E$ dans le référentiel galiléen : égalité des résultantes, puis égalité des moments en $O$. Projeter sur la base $(\vec{e_x},\vec{e_y},\vec{e_z})$.

> [!INDICATION]
> Ne pas oublier le poids dans la résultante, et le moment du poids en $O$ ($\overrightarrow{OA}\wedge\vec P$) dans le moment.

#### Solution
Résultantes : $m\gamma\,\vec{e_y} = X_{BP}\vec{e_x} + Y_{BP}\vec{e_y} + Z_{BP}\vec{e_z} - mg\vec{e_y}$, d'où $X_{BP} = 0$, $Z_{BP} = 0$ et

$$\boxed{Y_{BP} = m(\gamma + g)}$$

Moments en $O$ : $m\ell\gamma\vec{e_z} = L\vec{e_x} + M_{BP}\vec{e_y} + N_{BP}\vec{e_z} - mg\ell\vec{e_z}$, d'où $L = 0$, $M_{BP} = 0$ et

$$\boxed{N_{BP} = m\,\ell\,(\gamma + g)}$$

### Q4
> [!INDICATION]
> Appliquer la PFS à la poutre $S_P$ seule : quelles sont les actions sur elle ? (liaison en $O$ + effort $\vec F$ en $A$).

#### Solution
Résultante nulle : $X\vec{e_x} + Y\vec{e_y} + Z\vec{e_z} + f\vec{e_y} = \vec 0$, d'où $X = 0$, $Z = 0$ et

$$\boxed{Y = -f}$$

Moment nul en $O$ : $L\vec{e_x} + M\vec{e_y} + N\vec{e_z} + \ell f\vec{e_z} = \vec 0$, d'où $L = 0$, $M = 0$ et

$$\boxed{N = -\ell f}$$

### Q5
> [!INDICATION]
> « Équivalent du point de vue de la poutre » = même action transmise par la liaison : comparer les résultantes (et les moments) des deux modèles.

> [!PIEGE]
> Le signe de $f$ : au repos ($\gamma = 0$), on doit retrouver le poids $f = -mg$, pas $+mg$.

#### Solution
En égalant les résultantes de la liaison (Q3 et Q4) : $-f = m(\gamma+g)$, soit

$$\boxed{f = -m(\gamma + g)}$$

La comparaison des moments en $O$ redonne la même condition ($-\ell f = m\ell(\gamma+g)$) : les deux modèles sont bien équivalents. Amplitude : $|f| = m|\gamma+g|$.

**B. Déformation et raideur équivalente de la poutre — questions I.6 à I.8 (Q6 à Q8).**

### Q6
> [!INDICATION]
> Isoler une portion de la poutre et écrire son équilibre pour obtenir le torseur de cohésion en $G$ (résultante, puis moment en $G$ via $\overrightarrow{GA}\wedge\vec F$).

> [!INDICATION]
> Attention à la convention du moment de flexion : avec la loi de l'énoncé $EI_{Gz}v'' = M_{fz}$ et la flèche selon $\vec{e_y}$, on doit trouver $M_{fz}$ positif pour $f > 0$.

#### Solution
Équilibre global : l'encastrement exerce $\vec R_O = -f\vec{e_y}$ et $\vec M_O = -\ell f\vec{e_z}$. En isolant la portion gauche $[0,x]$, le torseur de cohésion en $G$ (action de la partie droite sur la partie gauche) vérifie $\vec R_{coh} = f\vec{e_y}$ et $\vec M_{coh}(G) = (\ell-x)f\vec{e_z}$ :

$$\{\mathcal{T}_{coh}\}_{G} = \begin{pmatrix} f\,\vec{e_y} \\ (\ell - x)f\,\vec{e_z} \end{pmatrix}_{G}$$

$$\boxed{M_{fz}(x) = f(\ell - x)}$$

> [!METHODE]
> Torseur de cohésion : couper la poutre en $G$, garder une portion, remplacer l'autre par son action, écrire l'équilibre (résultante nulle, moment nul en $G$).

### Q7
> [!INDICATION]
> Intégrer deux fois $EI_{Gz}v'' = M_{fz}$. Quelles sont les conditions aux limites en $O$ (encastrement) ?

#### Solution
$EI_{Gz}v''(x) = f(\ell-x)$, avec $v(0) = 0$ et $v'(0) = 0$ :

$$EI_{Gz}\,v'(x) = f\left(\ell x - \frac{x^2}{2}\right)$$

$$EI_{Gz}\,v(x) = f\left(\frac{\ell x^2}{2} - \frac{x^3}{6}\right)$$

$$\boxed{v(x) = \frac{f\,x^2(3\ell - x)}{6\,E I_{Gz}}}$$

### Q8
> [!INDICATION]
> La flèche est $v(\ell)$ ; la raideur est $k = f/v(\ell)$. Commencer par calculer $I_{Gz}^a$, $I_{Gz}^p$ puis $EI_{Gz}$, et passer toutes les longueurs en mètres.

#### Solution
$$k = \frac{f}{v(\ell)} = \frac{3\,EI_{Gz}}{\ell^3}$$

$$I_{Gz}^{a} = \frac{bh^3}{12} = 2{,}0\times10^{-11}\ \mathrm{m^4}$$

$$I_{Gz}^{p} = \frac{b[(h+2e)^3-h^3]}{12} = 1{,}4\times10^{-10}\ \mathrm{m^4}$$

$$\boxed{EI_{Gz} = 210\times10^{9}\times2{,}0\times10^{-11} + 70\times10^{9}\times1{,}4\times10^{-10} = 14{,}0\ \mathrm{N\cdot m^2}}$$

$$\boxed{k = \frac{3\times14{,}0}{(0{,}200)^3} = 5{,}25\times10^{3}\ \mathrm{N\cdot m^{-1}}}$$

> [!METHODE]
> Résultat de cours à retenir : poutre encastrée, charge $f$ en bout $\Rightarrow$ flèche $\dfrac{f\ell^3}{3EI}$ et raideur $\dfrac{3EI}{\ell^3}$. Section homogénéisée : $EI_{Gz} = E_aI_{Gz}^a + E_pI_{Gz}^p$.

#### Compléments de cours — Partie I (torseurs, PFD, flexion de la poutre)

**Torseurs et principes fondamentaux.** Le torseur cinétique d'un solide $S$ par rapport à $R$ est $\{\mathcal C_{S/R}\}_A = \begin{pmatrix}\vec\sigma(S/R)\\ \vec\delta_A(S/R)\end{pmatrix}_A$ avec $\vec\sigma = m\vec V(G/R)$ et $\vec\delta_A = \int_S \overrightarrow{AM}\wedge\vec a(M/R)\,dm$. Pour un solide en translation d'accélération $\vec\Gamma$, $\vec\delta_A = \overrightarrow{AG}\wedge m\vec\Gamma$. Le PFD dans un référentiel galiléen s'écrit $\{D_{S/R}\}_A = \{\mathcal T_{ext\to S}\}_A$ (égalité des résultantes et des moments en un même point), et la PFS ($S$ à l'équilibre) s'écrit $\{\mathcal T_{ext\to S}\}_A = \{0\}$.

**Équivalence de modèles.** Deux modèles sont équivalents « du point de vue de la poutre » si l'action mécanique transmise à la poutre (résultante et moment) est la même : c'est ce qui justifie de remplacer l'accélération de la base $\gamma$ par une force d'inertie d'entraînement $-m(\gamma+g)$ en bout de poutre (Q3–Q5).

**Flexion d'une poutre droite (Euler–Bernoulli).** En coupant la poutre en $G$ et en écrivant l'équilibre d'une portion, on obtient le torseur de cohésion ; la composante $M_{fz}$ du moment en $G$ est le moment de flexion, relié à la déformée $v$ (flèche selon $\vec e_y$) par $EI_{Gz}v''(x) = M_{fz}(x)$. Conditions d'encastrement en $O$ : $v(0) = 0$ et $v'(0) = 0$ (Q7). Pour une charge $f$ en bout ($x = \ell$) : $M_{fz}(x) = f(\ell-x)$, $v(x) = \frac{fx^2(3\ell-x)}{6EI_{Gz}}$, flèche $\frac{f\ell^3}{3EI}$, raideur $k = \frac{3EI}{\ell^3}$ (Q6–Q8). Section homogénéisée (deux matériaux) : $EI_{Gz} = E_aI_{Gz}^a + E_pI_{Gz}^p$ avec $I_{Gz}^a = \frac{bh^3}{12}$ et $I_{Gz}^p = \frac{b[(h+2e)^3-h^3]}{12}$.

## Partie II — Modélisation mécanique simplifiée du générateur piézoélectrique

Cette partie étudie l'oscillateur $m\ddot u + \mu\dot u + ku = f(t)$, d'abord sous excitation finie (bilan énergétique), puis harmonique (puissances moyennes). **Rappels de cours** : pour une EDL2 à coefficients constants, le discriminant de l'équation caractéristique $mr^2+\mu r+k$ décide du régime (ici pseudo-périodique, racines $-\alpha\pm i\beta$) ; l'énergie mécanique vaut $E_0 = \frac12m\dot u_0^2 + \frac12ku_0^2$ ; pour des fonctions $T$-périodiques continues, $\langle v,w\rangle = \frac1T\int_0^T vw$ est un produit scalaire et $\int_0^T\cos^2 = T/2$ ; en Laplace avec CI nulles, $\mathcal L(\dot u) = pU$, $\mathcal L(\ddot u) = p^2U$ ; en sinusoïdal, on passe en amplitude complexe $\underline A = Ae^{i\varphi}$.

**A. Efficacité sous excitation finie — questions II.1 à II.4 (Q9 à Q12).**

### Q9
> [!INDICATION]
> Existence/unicité : invoquer le théorème de Cauchy–Lipschitz (ED linéaire, second membre continu). Pour $t\geq\tau$ : équation homogène — calculer le discriminant de l'équation caractéristique.

> [!INDICATION]
> La condition $\frac{\mu}{2m} < \sqrt{\frac{k}{m}}$ signifie $\Delta = \mu^2-4mk < 0$ : racines $-\alpha\pm i\beta$. Exprimer $\alpha$ et $\beta$.

#### Solution
Cauchy–Lipschitz : (1) admet une unique solution $C^2$ sur $[0,+\infty[$. Pour $t\geq\tau$, $mr^2+\mu r+k = 0$ a pour discriminant $\Delta = \mu^2-4mk < 0$, racines $r = -\alpha\pm i\beta$ :

$$\boxed{\alpha = \frac{\mu}{2m}}$$

$$\boxed{\beta = \frac{\sqrt{4mk-\mu^2}}{2m} = \sqrt{\frac{k}{m}-\frac{\mu^2}{4m^2}}}$$

$$u(t) = e^{-\alpha t}(\lambda_1\cos\beta t + \lambda_2\sin\beta t)\quad(t\geq\tau)$$

### Q10
> [!INDICATION]
> Sur $[0,\tau]$ : continuité = bornitude. Pour $t\geq\tau$ : utiliser la forme de Q9 pour majorer $|\dot u|$ par $Ce^{-\alpha t}$ ; remarquer que $f = 0$ au-delà de $\tau$.

#### Solution
Sur $[0,\tau]$, $f\dot u$ et $\dot u^2$ sont continues donc intégrables. Pour $t\geq\tau$ : $|\dot u(t)|\leq C'e^{-\alpha t}$, donc $f(t)\dot u(t) = 0$ et $\dot u^2\leq C'^2e^{-2\alpha t}$ intégrable. $E_m$ et $E_e$ sont bien définies.

### Q11
> [!INDICATION]
> Majorer $|u(t)|$ et $|\dot u(t)|$ pour $t\geq\tau$ à l'aide de la forme de Q9 (dériver pour $\dot u$) ; conclure avec $\alpha > 0$.

#### Solution
$|u(t)|\leq(|\lambda_1|+|\lambda_2|)e^{-\alpha t}\to 0$ et, en dérivant,

$$\dot u(t) = e^{-\alpha t}\left[(\beta\lambda_2-\alpha\lambda_1)\cos\beta t - (\alpha\lambda_2+\beta\lambda_1)\sin\beta t\right]$$

donc $|\dot u(t)|\leq C''e^{-\alpha t}\to 0$.

### Q12
> [!INDICATION]
> Multiplier l'équation (1) par $\dot u$ et intégrer de $0$ à $+\infty$ : reconnaître les primitives de $\ddot u\dot u$ et $u\dot u$, et utiliser Q11 pour les bornes à l'infini.

> [!INDICATION]
> Exprimer $\mu\int\dot u^2$ en fonction de $E_e$ (qui contient $\mu_e$), puis conclure sur $E_{ff} = E_e/(E_0+E_m)$.

#### Solution
$$\int_0^{+\infty}m\ddot u\dot u\,dt + \mu\int_0^{+\infty}\dot u^2\,dt + k\int_0^{+\infty}u\dot u\,dt = E_m$$

$$\left[\frac{m\dot u^2}{2}\right]_0^{+\infty} = -\frac{m\dot u_0^2}{2}$$

$$\left[\frac{ku^2}{2}\right]_0^{+\infty} = -\frac{ku_0^2}{2}$$

$$\mu\int_0^{+\infty}\dot u^2\,dt = \frac{\mu}{\mu_e}E_e$$

$$\boxed{E_m = \frac{\mu}{\mu_e}E_e - E_0}$$

$$E_{ff} = \frac{E_e}{E_0+E_m} = \frac{E_e}{\frac{\mu}{\mu_e}E_e}$$

$$\boxed{E_{ff} = \frac{\mu_e}{\mu}}$$

> [!METHODE]
> Bilan d'énergie d'une EDL du second ordre : multiplier par $\dot u$ et intégrer — c'est la puissance des forces qui apparaît, et les termes cinétique/potentiel se lisent aux bornes.

**B. Efficacité sous excitation harmonique — questions II.5 à II.12 (Q13 à Q20).**

### Q13
> [!INDICATION]
> Vérifier bilinéarité, symétrie (évidentes), puis positivité ; pour le caractère défini, utiliser la continuité de $v$.

#### Solution
$\langle v,v\rangle = \frac1T\int_0^T v^2\geq 0$ ; si $\langle v,v\rangle = 0$, alors la fonction continue positive $v^2$ a une intégrale nulle sur $[0,T]$, donc $v = 0$. C'est un produit scalaire sur $E$.

> [!PIEGE]
> Ne pas oublier de justifier le caractère défini : l'intégrale nulle d'une fonction continue positive implique la fonction nulle (la continuité est essentielle).

### Q14
> [!INDICATION]
> Linéariser $\sin(\omega t)\cos(\omega t+\psi)$ avec $\sin a\cos b = \frac12[\sin(a+b)+\sin(a-b)]$ ; l'intégrale de $\sin(2\omega t+\psi)$ sur une période est nulle.

> [!INDICATION]
> Pour $\langle w,w\rangle$ : utiliser $\cos^2 a = \frac{1+\cos2a}{2}$.

#### Solution
$$\sin(\omega t)\cos(\omega t+\psi) = \frac12[\sin(2\omega t+\psi)-\sin\psi]$$

$$\boxed{\langle v,w\rangle = -\frac{VW}{2}\sin\psi}$$

$$\cos^2(\omega t+\psi) = \frac{1+\cos(2\omega t+2\psi)}{2}$$

$$\boxed{\langle w,w\rangle = \frac{W^2}{2}}$$

### Q15
> [!INDICATION]
> Passer (1) en Laplace avec les conditions initiales nulles : $\mathcal L(\dot u) = pU(p)$, $\mathcal L(\ddot u) = p^2U(p)$.

#### Solution
$$mp^2U(p)+\mu pU(p)+kU(p) = F(p)$$

$$\boxed{H(p) = \frac{U(p)}{F(p)} = \frac{1}{mp^2+\mu p+k}}$$

### Q16
> [!INDICATION]
> Passer en complexe : chercher $\underline u = \mathrm{Im}(\underline A e^{i\omega t})$ avec $\underline A = Ae^{i\varphi}$ ; le module de $\underline A$ donne $A$, son argument donne $\varphi$.

> [!INDICATION]
> Mettre $\underline A = \frac{f_0}{k-m\omega^2+i\mu\omega}$ sous forme algébrique (multiplier par le conjugué) pour lire $\cos\varphi$ et $\sin\varphi$.

#### Solution
$$(k-m\omega^2+i\mu\omega)\underline A = f_0$$

$$\underline A = \frac{f_0(k-m\omega^2-i\mu\omega)}{(k-m\omega^2)^2+\mu^2\omega^2}$$

Avec $D = (k-m\omega^2)^2+\mu^2\omega^2$ :

$$\boxed{A = \frac{f_0}{\sqrt D}}$$

$$\boxed{\cos\varphi = \frac{k-m\omega^2}{\sqrt D}}$$

$$\boxed{\sin\varphi = -\frac{\mu\omega}{\sqrt D}}$$

> [!PIEGE]
> $\sin\varphi < 0$ : la réponse est en retard de phase sur l'excitation (terme d'amortissement au dénominateur, partie imaginaire négative).

### Q17
> [!INDICATION]
> $\dot u(t) = A\omega\cos(\omega t+\varphi)$ : appliquer Q14 à $\langle\dot u,\dot u\rangle$ (cas $W = A\omega$) et à $\langle f,\dot u\rangle$ (cas $V = f_0$, $W = A\omega$, $\psi = \varphi$).

#### Solution
$$\boxed{P_e = \mu_e\langle\dot u,\dot u\rangle = \frac{\mu_eA^2\omega^2}{2}}$$

$$\boxed{P_m = \langle f,\dot u\rangle = -\frac{f_0A\omega}{2}\sin\varphi}$$

### Q18
> [!INDICATION]
> Former le quotient $P_e/P_m$ et simplifier en remplaçant $A$ et $\sin\varphi$ par les expressions de Q16.

#### Solution
$$E_{ff} = \frac{P_e}{P_m} = -\frac{\mu_eA\omega}{f_0\sin\varphi} = -\frac{\mu_e\omega\frac{f_0}{\sqrt D}}{f_0\left(-\frac{\mu\omega}{\sqrt D}\right)}$$

$$\boxed{E_{ff} = \frac{\mu_e}{\mu}}$$

On retrouve le résultat de Q12 : **l'efficacité ne dépend pas du type d'excitation** (finie ou harmonique), elle vaut $\mu_e/\mu$.

### Q19
> [!INDICATION]
> Exprimer $P_e$ en fonction de $\omega$ seul (avec $A$ de Q16) ; poser $x = \omega^2$ et étudier le signe de la dérivée de $\frac{x}{(k-mx)^2+\mu^2x}$.

> [!INDICATION]
> Pour l'application numérique : $m = k/\omega^2$ avec $\omega = 100\pi$ et $k = 5000$.

#### Solution
$$P_e = \frac{\mu_ef_0^2\omega^2}{2[(k-m\omega^2)^2+\mu^2\omega^2]}$$

Avec $x = \omega^2$, $g(x) = \frac{x}{m^2x^2+(\mu^2-2mk)x+k^2}$ et $g'(x) = \frac{k^2-m^2x^2}{[...]^2}$ : maximum en $x = k/m$, soit

$$\boxed{\omega = \sqrt{\frac{k}{m}}}$$

$$m = \frac{k}{\omega^2} = \frac{5000}{(100\pi)^2} = \frac{1}{2\pi^2}$$

$$\boxed{m \approx 5{,}07\times10^{-2}\ \mathrm{kg} \approx 50{,}7\ \mathrm{g}}$$

> [!METHODE]
> Maximiser une puissance en $\omega$ : poser $x = \omega^2$, la dérivée se factorise alors simplement ($k^2 - m^2x^2$). C'est la résonance d'amplitude de la vitesse (puissance) d'un oscillateur forcé.

### Q20
> [!INDICATION]
> $m = k\omega^{-2}$ avec $k$ certaine : propager les incertitudes relatives (coefficient = valeur absolue de l'exposant de $\omega$).

#### Solution
$$\frac{U(m)}{m} = |-2|\,\frac{U(\omega)}{\omega}$$

$$\boxed{\frac{U(m)}{m} = 2\times5\,\% = 10\ \%}$$

#### Compléments de cours — Partie II (oscillateur amorti, énergies, harmonique, Laplace)

**Régimes de l'EDL2 homogène.** $m\ddot u + \mu\dot u + ku = 0$, équation caractéristique $mr^2+\mu r+k = 0$, discriminant $\Delta = \mu^2-4mk$. Si $\Delta < 0$ (soit $\frac{\mu}{2m} < \sqrt{\frac{k}{m}}$), régime pseudo-périodique : racines $-\alpha\pm i\beta$ avec $\alpha = \frac{\mu}{2m}$ et $\beta = \sqrt{\frac{k}{m}-\frac{\mu^2}{4m^2}}$, solution $u(t) = e^{-\alpha t}(\lambda_1\cos\beta t + \lambda_2\sin\beta t)$ (Q9). L'amortissement fait tendre $u$ et $\dot u$ vers 0 (Q11), ce qui légitime les intégrations à l'infini (Q10).

**Bilan d'énergie.** En multipliant (1) par $\dot u$ et en intégrant de $0$ à $+\infty$ : $\int m\ddot u\dot u = -\frac12m\dot u_0^2$, $\int ku\dot u = -\frac12ku_0^2$, $\int \mu\dot u^2 = \frac{\mu}{\mu_e}E_e$ et $\int f\dot u = E_m$, d'où $E_m = \frac{\mu}{\mu_e}E_e - E_0$ et $E_{ff} = \frac{E_e}{E_0+E_m} = \frac{\mu_e}{\mu}$ (Q12). L'amortisseur « électrique » $\mu_e$ est le seul à dissiper de l'énergie récupérable : d'où l'efficacité $\mu_e/\mu$.

**Produit scalaire sur les fonctions $T$-périodiques.** $\langle v,w\rangle = \frac1T\int_0^T vw$ ; conséquences utiles : $\int_0^T\cos^2(\omega t+\psi)dt = T/2$, $\int_0^T\sin(2\omega t+\psi)dt = 0$, et $\langle V\sin\omega t, W\cos(\omega t+\psi)\rangle = -\frac{VW}{2}\sin\psi$ (Q13–Q14). Les puissances moyennes en régime permanent sont $P_m = \langle f,\dot u\rangle$ et $P_e = \mu_e\langle\dot u,\dot u\rangle$ (Q17).

**Laplace et amplitude complexe.** Avec CI nulles, $\mathcal L(\dot u) = pU(p)$, $\mathcal L(\ddot u) = p^2U(p)$, d'où $H(p) = \frac{1}{mp^2+\mu p+k}$ (Q15). En sinusoïdal $f = f_0\sin\omega t = \mathrm{Im}(f_0e^{i\omega t})$, la solution particulière a pour amplitude complexe $\underline A = \frac{f_0}{k-m\omega^2+i\mu\omega}$ : module $A = \frac{f_0}{\sqrt{(k-m\omega^2)^2+\mu^2\omega^2}}$, argument $\varphi$ tel que $\cos\varphi = \frac{k-m\omega^2}{\sqrt D}$, $\sin\varphi = -\frac{\mu\omega}{\sqrt D}$ (Q16, $D$ = dénominateur). L'efficacité harmonique $P_e/P_m$ redonne $\mu_e/\mu$ (Q18) : indépendance du type d'excitation.

**Optimisation et incertitudes.** $P_e = \frac{\mu_ef_0^2\omega^2}{2[(k-m\omega^2)^2+\mu^2\omega^2]}$ est maximale pour $\omega^2 = k/m$ (poser $x = \omega^2$, dériver : $g'(x) \propto k^2-m^2x^2$) (Q19). Pour $m = k\omega^{-2}$ avec $k$ certaine, $\frac{U(m)}{m} = 2\frac{U(\omega)}{\omega}$ (Q20).

## Partie III — Modélisation électromécanique couplée du générateur piézoélectrique

Cette partie couple la mécanique et l'électricité ($\theta$ = coefficient de couplage) : système (2), que l'on réduit à une ED matricielle $X' = LX$, que l'on simplifie par changement de variable, puis que l'on résout par réduction de $M$. **Rappels de cours** : un système linéaire $X' = AX$ a pour solutions $X(t) = e^{At}X_0$ ; si $P$ est inversible et $D = P^{-1}AP$, alors $e^{At} = Pe^{Dt}P^{-1}$ (changement de base) ; le polynôme caractéristique $\chi_M(\lambda) = \det(\lambda I - M)$ donne les valeurs propres, et une matrice est diagonalisable sur $\mathbb K$ ssi le polynôme caractéristique est scindé à racines simples sur $\mathbb K$ ; pour $Q$ telle que $Q\bar Q = I$, on a $Q^{-1} = \bar Q$ ; intégrale de Laplace : $\int_0^{+\infty}e^{-at}\cos(bt)dt = \mathrm{Re}\frac{1}{a-ib} = \frac{a}{a^2+b^2}$.

**A. Changement de variable — question III.1 (Q21).**

### Q21
> [!INDICATION]
> Dériver $Y(s) = KX(\alpha s)$ par rapport à $s$ (dérivation en chaîne : un facteur $\alpha$ apparaît).

> [!INDICATION]
> Exprimer $X(\alpha s)$ en fonction de $Y(s)$ via $K^{-1}$, et $\dot X(\alpha s)$ via l'équation $X' = LX$ ; conclure $Y' = MY$ avec $M = \alpha KLK^{-1}$, puis expliciter $M$.

#### Solution
$$\frac{dY}{ds}(s) = \alpha K\dot X(\alpha s) = \alpha KLX(\alpha s) = \alpha KLK^{-1}Y(s)$$

$$\boxed{M = \alpha KLK^{-1}}$$

Avec $K = \mathrm{diag}(1/\beta,1,\alpha/\beta)$ :

$$M = \begin{pmatrix} 0 & 0 & 1 \\ 0 & -\frac{\alpha}{RC} & \frac{\beta\theta}{C} \\ -\frac{\alpha^2k}{m} & -\frac{\alpha^2\theta}{\beta m} & -\frac{\alpha\mu}{m} \end{pmatrix}$$

qui redonne bien la matrice entière $\begin{pmatrix}0&0&1\\0&-4&1\\-10&-10&-2\end{pmatrix}$ avec les valeurs de l'énoncé.

**B. Réduction de la matrice M — questions III.2 et III.3 (Q22 et Q23).**

### Q22
> [!INDICATION]
> $\chi(\lambda) = \det(\lambda I_3 - M)$ : développer le déterminant 3×3 (développer par rapport à la première ligne).

> [!INDICATION]
> Utiliser l'indication $\chi(-2) = 0$ pour factoriser : il reste un trinôme du second degré, que l'on factorise avec $((\lambda+2)^2+16)$.

#### Solution
$$\chi(\lambda) = \det\begin{pmatrix}\lambda&0&-1\\0&\lambda+4&-1\\10&10&\lambda+2\end{pmatrix} = \lambda[(\lambda+4)(\lambda+2)+10]+10(\lambda+4)$$

$$\chi(\lambda) = \lambda^3+6\lambda^2+28\lambda+40$$

$$\boxed{\chi(\lambda) = (\lambda+2)(\lambda^2+4\lambda+20) = (\lambda+2)[(\lambda+2)^2+16]}$$

> [!PIEGE]
> Ne pas développer aveuglément et se tromper de signe : vérifier que $\chi(-2) = 0$ avant de factoriser.

### Q23
> [!INDICATION]
> Lire les valeurs propres sur la factorisation de $\chi$ ; trois valeurs propres distinctes $\Rightarrow$ diagonalisable sur $\mathbb C$. Pour $\mathbb R$ : une matrice réelle diagonalisable sur $\mathbb R$ a des valeurs propres réelles.

#### Solution
Valeurs propres : $-2$, $-2+4i$, $-2-4i$ (distinctes) : **M est diagonalisable sur $\mathbb C$**, **pas sur $\mathbb R$** (valeurs propres non réelles).

**C. Résolution du système différentiel homogène — questions III.4 à III.11 (Q24 à Q31).**

### Q24
> [!INDICATION]
> Calculer $\det R$ (développement par rapport à la première ligne) et conclure.

#### Solution
$$\det R = 1\times(40+60)+5\times(20-8)$$

$$\boxed{\det R = 160 \neq 0}$$

$R$ est inversible.

### Q25
> [!INDICATION]
> Calculer le produit $Q\bar Q$ bloc par bloc (les termes en $i$ s'éliminent) ; conclure $Q^{-1} = \bar Q$.

#### Solution
$$Q\bar Q = \frac12\begin{pmatrix}2&0&0\\0&1&i\\0&i&1\end{pmatrix}\begin{pmatrix}2&0&0\\0&1&-i\\0&-i&1\end{pmatrix} = \frac12\begin{pmatrix}4&0&0\\0&2&0\\0&0&2\end{pmatrix}$$

$$\boxed{Q\bar Q = I_3}$$

$$\boxed{Q^{-1} = \bar Q}$$

### Q26
> [!INDICATION]
> $P = RQ$ : produit de deux matrices inversibles ; écrire $P^{-1}$ avec les inverses dans l'ordre inverse.

#### Solution
$\det Q = \sqrt2 \neq 0$ donc $P$ est inversible et

$$\boxed{P^{-1} = Q^{-1}R^{-1} = \bar Q\,R^{-1}}$$

### Q27
> [!INDICATION]
> Poser $Y = PZ$ (soit $Z = P^{-1}Y$) et substituer dans (4) ou (5) ; utiliser $D = P^{-1}MP$, c'est-à-dire $M = PDP^{-1}$.

#### Solution
$Z' = DZ \Leftrightarrow P^{-1}Y' = DP^{-1}Y \Leftrightarrow Y' = PDP^{-1}Y = MY$. Les équations (4) et (5) sont équivalentes via $Y = PZ$.

### Q28
> [!INDICATION]
> $D$ est diagonale : le système $Z' = DZ$ se découple, chaque composante vérifie $Z_i' = d_iZ_i$.

#### Solution
$$\boxed{Z(s) = E_2(s)Z_0}$$

$$E_2(s) = e^{-2s}\begin{pmatrix}1&0&0\\0&e^{4is}&0\\0&0&e^{-4is}\end{pmatrix}$$

### Q29
> [!INDICATION]
> $E_1 = QE_2Q^{-1} = QE_2\bar Q$ : poser $A = \sqrt2\,Q$ pour ne manipuler que des entiers et des $i$, calculer $\frac12 A\,\mathrm{diag}(1,e^{4is},e^{-4is})\,\bar A$.

> [!INDICATION]
> Vérifier que les $e^{\pm4is}$ se recombinent en $\cos4s$ et $\sin4s$ (formules d'Euler), donc que $E_1(s)$ est réelle.

#### Solution
$$E_1(s) = e^{-2s}\begin{pmatrix}1&0&0\\0&\cos4s&\sin4s\\0&-\sin4s&\cos4s\end{pmatrix}$$

$$\boxed{\forall s\in\mathbb R,\ E_1(s)\in M_3(\mathbb R)}$$

> [!METHODE]
> $Q\mathrm{diag}(e^{i\theta},e^{-i\theta})\bar Q$ avec $Q\bar Q = I$ produit une matrice de rotation réelle : c'est le passage « base complexe → base réelle ».

### Q30
> [!INDICATION]
> $Y = PZ = RQZ$ avec $Z = E_2Z_0$ : faire apparaître $QE_2Q^{-1} = E_1$ en exprimant $Z_0$ en fonction de $Y_0 = Y(0) = RQZ_0$.

#### Solution
$Z_0 = Q^{-1}R^{-1}Y_0$, donc $Y(s) = RQE_2(s)Q^{-1}R^{-1}Y_0$ :

$$\boxed{Y(s) = N(s)Y_0}$$

$$N(s) = RE_1(s)R^{-1}$$

### Q31
> [!INDICATION]
> $N(s)$ est réelle (produit de matrices réelles) ; sens direct : $Y_0$ réelle $\Rightarrow Y(s)$ réelle. Sens réciproque : évaluer en $s = 0$ ($N(0) = I_3$).

#### Solution
$Y$ à valeurs réelles $\Leftrightarrow$ $Y_0 \in M_{3,1}(\mathbb R)$ ; les solutions réelles de (4) sont les $s\mapsto N(s)Y_0$, $Y_0\in M_{3,1}(\mathbb R)$.

**D. Efficacité du générateur et lien avec le modèle simplifié — questions III.12 à III.16 (Q32 à Q36).**

### Q32
> [!INDICATION]
> $Y_0 = KX(0)$ avec les conditions initiales $u(0) = u_0$, $v(0) = 0$, $\dot u(0) = 0$ ; puis $Y = NY_0$ ne fait intervenir que la première colonne de $N(s)$.

#### Solution
$$Y_0 = \begin{pmatrix}u_0/\beta\\0\\0\end{pmatrix}$$

$$Y(s) = \frac{u_0e^{-2s}}{8\beta}\begin{pmatrix}5+4\sin4s+3\cos4s\\5\cos4s-5\\10\cos4s-20\sin4s-10\end{pmatrix}$$

### Q33
> [!INDICATION]
> La deuxième composante de $Y(s)$ est $v(\alpha s)$ (noter la matrice $K$) : poser $s = t/\alpha$.

#### Solution
$$\boxed{v(t) = \frac{5u_0}{8\beta}e^{-2t/\alpha}\left(\cos\frac{4t}{\alpha}-1\right)}$$

### Q34
> [!INDICATION]
> Majorer $|v(t)|$ : utiliser $|\cos-1|\leq 2$, d'où $|v(t)|\leq Ce^{-2t/\alpha}$ et $v^2\leq C^2e^{-4t/\alpha}$ intégrable.

#### Solution
$v$ continue sur $[0,+\infty[$, $|v(t)|\leq \frac{5u_0}{4\beta}e^{-2t/\alpha}$ : $v^2$ est majorée par une exponentielle intégrable, donc $E_e = \frac1R\int_0^{+\infty}v^2dt$ est bien définie.

### Q35
> [!INDICATION]
> $\int_0^{+\infty}e^{-at}\cos(bt)dt = \mathrm{Re}\int_0^{+\infty}e^{-(a-ib)t}dt = \mathrm{Re}\frac{1}{a-ib}$.

> [!INDICATION]
> Pour $E_e$ : développer $(\cos\theta-1)^2$ avec $\cos^2\theta = \frac{1+\cos2\theta}{2}$, puis appliquer trois fois le résultat avec $(a,b) = (4/\alpha, 0)$, $(4/\alpha,4/\alpha)$, $(4/\alpha,8/\alpha)$.

#### Solution
$$\boxed{\int_0^{+\infty}e^{-at}\cos(bt)\,dt = \frac{a}{a^2+b^2}}$$

$$\int_0^{+\infty}e^{-4t/\alpha}dt = \frac{\alpha}{4}$$

$$\int_0^{+\infty}e^{-4t/\alpha}\cos\frac{4t}{\alpha}dt = \frac{\alpha}{8}$$

$$\int_0^{+\infty}e^{-4t/\alpha}\cos\frac{8t}{\alpha}dt = \frac{\alpha}{20}$$

$$\int_0^{+\infty}v(t)^2dt = \frac{25u_0^2}{64\beta^2}\times\frac{3\alpha}{20}$$

$$\boxed{E_e = \frac{15\,\alpha\,u_0^2}{256\,\beta^2 R}}$$

### Q36
> [!INDICATION]
> $E_{ff} = E_e/E_0$ avec $E_0 = ku_0^2/2$ : le $u_0^2$ se simplifie. Application numérique avec $\alpha$, $\beta$, $R$, $k$ du tableau.

> [!INDICATION]
> Pour $\mu_e$ : réutiliser le résultat de la partie II, $E_{ff} = \mu_e/\mu$ (indépendant de la sollicitation), donc $\mu_e = \mu E_{ff}$.

#### Solution
$$\boxed{E_{ff} = \frac{15\,\alpha}{128\,\beta^2Rk}}$$

$$E_{ff} = \frac{15\times1{,}25\times10^{-1}}{128\times(1{,}04\times10^{-4})^2\times5{,}00\times10^4\times57{,}6}$$

$$\boxed{E_{ff} \approx 0{,}470}$$

(soit 47,0 %).

$$\mu_e = \mu E_{ff} = 1{,}44\times0{,}470$$

$$\boxed{\mu_e \approx 0{,}68\ \mathrm{N\cdot s\cdot m^{-1}}}$$

(Valeur plus précise : $0{,}677\ \mathrm{N\cdot s\cdot m^{-1}}$.)

#### Compléments de cours — Partie III (systèmes différentiels matriciels, réduction, énergie électrique)

**Forme matricielle et changement de variable.** Le système couplé (3) se met en forme $X' = LX$ avec $X = (u,v,\dot u)^T$ et $L = \begin{pmatrix}0&0&1\\0&-\frac{1}{RC}&\frac{\theta}{C}\\-\frac{k}{m}&-\frac{\theta}{m}&-\frac{\mu}{m}\end{pmatrix}$. Le changement de variable $Y(s) = KX(\alpha s)$, $K = \mathrm{diag}(1/\beta,1,\alpha/\beta)$, donne $Y'(s) = MY(s)$ avec $M = \alpha KLK^{-1}$ (Q21) : choisir $\alpha$ (en s) et $\beta$ (sans unité) rend $M$ entière (ici $\begin{pmatrix}0&0&1\\0&-4&1\\-10&-10&-2\end{pmatrix}$).

**Réduction d'une matrice.** $\chi_M(\lambda) = \det(\lambda I - M) = \lambda^3+6\lambda^2+28\lambda+40 = (\lambda+2)[(\lambda+2)^2+16]$ (Q22) : valeurs propres $-2$, $-2\pm4i$, distinctes donc diagonalisable sur $\mathbb C$, mais pas sur $\mathbb R$ (valeurs propres non réelles) (Q23). Si $P = RQ$ avec $Q\bar Q = I_3$ (Q24–Q26), alors $D = P^{-1}MP$ est diagonale et les solutions de $X' = MX$ s'obtiennent par changement de base : $Y = PZ$, $Z' = DZ$ se découple (Q27–Q28), d'où $Y(s) = N(s)Y_0$ avec $N(s) = RE_1(s)R^{-1}$ et $E_1(s) = QE_2(s)Q^{-1}$ réelle (Q29–Q31). Ici $E_1(s) = e^{-2s}\begin{pmatrix}1&0&0\\0&\cos4s&\sin4s\\0&-\sin4s&\cos4s\end{pmatrix}$.

**Réponse libre et énergie récupérée.** Avec $u(0) = u_0$, $v(0) = 0$, $\dot u(0) = 0$ : $Y_0 = (u_0/\beta,0,0)^T$, donc $v(t) = \frac{5u_0}{8\beta}e^{-2t/\alpha}(\cos(4t/\alpha)-1)$ (Q32–Q33). L'énergie dissipée dans $R$ vaut $E_e = \frac1R\int_0^{+\infty}v^2dt$ ; le calcul utilise $\int_0^{+\infty}e^{-at}\cos(bt)dt = \frac{a}{a^2+b^2}$ et le développement de $(\cos\theta-1)^2$, d'où $E_e = \frac{15\alpha u_0^2}{256\beta^2R}$ (Q34–Q35). L'efficacité $E_{ff} = E_e/E_0 = \frac{15\alpha}{128\beta^2Rk} \approx 0{,}470$, et comme $E_{ff} = \mu_e/\mu$ (partie II), $\mu_e = \mu E_{ff} \approx 0{,}68$ N·s·m⁻¹ (Q36) : le modèle couplé calibre le coefficient d'amortissement électrique du modèle simplifié.

## Bilan

**Méthodes à retenir** :

- **Mécanique du solide (Partie I)** : torseur dynamique d'un solide en translation ($\vec\delta_O = \overrightarrow{OG}\wedge m\vec a$) ; PFD sur un ensemble, PFS sur une portion isolée pour le torseur de cohésion ; loi $EI v'' = M_{fz}$ avec $v(0)=v'(0)=0$ à l'encastrement ; raideur d'une poutre encastrée chargée en bout : $k = 3EI/\ell^3$ (Q1–Q8).
- **Énergétique des oscillateurs (Partie II)** : multiplier l'ED par $\dot u$ et intégrer pour relier travail de l'excitation, énergie dissipée et énergie initiale (Q12) ; en régime harmonique, tout se calcule avec le produit scalaire moyen $\langle v,w\rangle = \frac1T\int vw$ et les formules $\langle v,w\rangle = -\frac{VW}{2}\sin\psi$, $\langle w,w\rangle = W^2/2$ (Q13–Q18) ; amplitude complexe $\underline A = f_0/(k-m\omega^2+i\mu\omega)$ (Q15–Q16) ; puissance maximale à la résonance $\omega = \sqrt{k/m}$ (Q19) ; incertitude relative sur $m = k\omega^{-2}$ : le double de celle sur $\omega$ (Q20).
- **Systèmes différentiels matriciels (Partie III)** : $X' = LX$, changement de variable $Y = KX(\alpha s)$ pour obtenir $M = \alpha KLK^{-1}$ (Q21) ; réduction ($\chi$, diagonalisabilité, $Q\bar Q = I$) puis solutions $Y = N(s)Y_0$ avec $N(s) = RE_1(s)R^{-1}$ (Q22–Q31) ; énergie dissipée dans $R$ par intégration de $v^2$ (Q32–Q36).

**Résultats numériques à retenir** : $k = 5{,}25\times10^3$ N·m⁻¹ (Q8) ; $E_{ff} = \mu_e/\mu$ pour les deux types d'excitation (Q12, Q18) ; $m \approx 50{,}7$ g pour $\omega = 100\pi$ rad·s⁻¹ et $k = 5000$ N·m⁻¹, avec $U(m)/m = 10$ % (Q19–Q20) ; $\chi_M = (\lambda+2)[(\lambda+2)^2+16]$ (Q22) ; $v(t) = \frac{5u_0}{8\beta}e^{-2t/\alpha}(\cos(4t/\alpha)-1)$ (Q33) ; $E_{ff} \approx 0{,}470$ et $\mu_e \approx 0{,}68$ N·s·m⁻¹ (Q36).

**Pré-requis à revoir** : torseurs et PFD/PFS ; RDM de la poutre (torseur de cohésion, loi $EI v'' = M_{fz}$) ; EDL2 (régimes, discriminant) ; produit scalaire sur les fonctions périodiques ; transformée de Laplace ; réduction des matrices (polynôme caractéristique, diagonalisabilité, changement de base $P$) ; calcul intégral (exponentielles × cosinus) ; propagation des incertitudes.

**Questions classiques transposables** : Q3 (PFD sur un ensemble en translation), Q8 (raideur d'une poutre encastrée), Q12 (bilan d'énergie par multiplication par $\dot u$), Q14 (produit scalaire de sin/cos déphasés), Q16 (amplitude complexe), Q19 (résonance en puissance, $x = \omega^2$), Q20 (propagation logarithmique), Q22 (factorisation guidée de $\chi$), Q29 (matrice réelle obtenue par $Q\bar Q$), Q35 (intégrale $\int e^{-at}\cos bt$).

**Limites** : figures du sujet extraites en texte ASCII illisible, mais toutes les données chiffrées et les matrices $M$, $R$, $Q$, $N(s)$ figurent dans le texte de l'énoncé ; les questions ont été traitées à partir de ces données, sans rien inventer (voir la revue).
