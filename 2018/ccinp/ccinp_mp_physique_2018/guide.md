# CCINP MP — Physique 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de Physique du concours CCINP, filière MP, session 2018 (vendredi 4 mai, 8 h – 12 h, durée 4 h ; calculatrices autorisées ; énoncé de 16 pages dont 3 pages d'annexe). Le sujet, « Questionnements et découvertes autour de l'atome le plus simple de l'univers », retrace en sept parties quasi indépendantes l'histoire des niveaux d'énergie de l'atome d'hydrogène, de Bohr (1913) à la raie à 21 cm (1944–1951).

**Découpage et notions mobilisées** — 40 questions :

- **Partie I (Q1–Q8)** : modèle de Bohr — électrostatique (loi de Coulomb), théorème de la quantité de mouvement, théorème du viriel ($E_c = -E_p/2$), moment cinétique, postulat de quantification de Bohr, rayon de Bohr, constante de Rydberg ;
- **Partie II (Q9–Q12)** : équation de Schrödinger indépendante du temps, états stationnaires, Laplacien en coordonnées cylindriques restreint au plan z = 0, équation différentielle du second ordre, condition de raccordement périodique ;
- **Partie III (Q13–Q14)** : modèle du photon ($E = hc/\lambda$), relation de Ritz, série de Balmer, comparaison à des mesures expérimentales ;
- **Partie IV (Q15–Q20)** : constante de structure fine $\alpha = v_1/c$, niveaux de Sommerfeld, structure fine de Hα, nombre d'onde, écarts relatifs, comparaison au doublet du sodium ;
- **Partie V (Q21–Q29)** : interféromètre de Michelson en lame d'air (séparatrice + compensatrice, miroir fictif, franges d'égale inclinaison), ordre d'interférence, brouillage d'un doublet, interféromètre historique de 1887 ;
- **Partie VI (Q30–Q35)** : moment cinétique orbital, champ magnétique d'une spire, énergie d'un dipôle dans un champ, expérience de Stern et Gerlach, couplage $\vec{L}\cdot\vec{S}$, précession de Thomas ;
- **Partie VII (Q36–Q40)** : raie à 21 cm et fréquence 1420 MHz, magnéton de Bohr et magnéton nucléaire, interaction dipôle–dipôle, définition de la seconde (césium 133).

**Difficulté et gestion du temps** : 4 h pour 40 questions, soit 6 minutes par question en moyenne. Les parties I–III et VII sont très abordables (calculs guidés, résultats classiques) ; la partie V demande du soin dans les raisonnements d'optique (Q22–Q23 : construction géométrique) ; la partie VI (Q32, Q34, Q35) est la plus délicate (changements de référentiel, moyennes quantiques). **Questions à ne pas manquer** : Q3, Q5–Q8 (Bohr), Q11–Q12 (Schrödinger), Q13–Q14 (Ritz), Q15–Q16 (α), Q25–Q28 (Michelson), Q30–Q31, Q36–Q40.

**Conventions de l'énoncé** : constantes données avec 5 chiffres significatifs ; applications numériques avec 4 chiffres significatifs de Q1 à Q17, puis 3 à partir de Q18.

**Limite de la source** : extraction texte sans OCR des figures (figures 1, 2, 3, schéma 1). Pour les questions qui s'y appuient (Q18, Q22, Q23, Q29), la méthode est donnée et la réponse déductible du texte, avec la limite signalée.

## Partie I — Modèle historique de Bohr de l'atome d'hydrogène (1913)

Cette partie met en place le modèle de Bohr à partir de la mécanique du point et de l'électrostatique. **Rappels de cours** : loi de Coulomb $\vec{F} = \frac{q_1q_2}{4\pi\varepsilon_0 r^2}\vec{u_r}$ ; théorème de la quantité de mouvement dans un référentiel galiléen ; mouvement circulaire uniforme (accélération $-v^2/r\,\vec{u_r}$) ; énergie potentielle électrostatique nulle à l'infini ; moment cinétique $\vec{L}_O = \overrightarrow{OM}\wedge m\vec{v}$ ; théorème du viriel pour un potentiel en $1/r$ : $2E_c = -E_p$.

### Q1
> [!INDICATION]
> Une seule force à considérer : l'interaction électrostatique entre deux charges ponctuelles +e et −e séparées de r.

#### Solution
L'interaction gravitationnelle étant négligée, il ne reste que l'interaction électrostatique, attractive, donnée par la loi de Coulomb :

$$
\boxed{\vec{F} = -\frac{e^2}{4\pi\varepsilon_0 r^2}\,\vec{u_r}}
$$

### Q2
> [!INDICATION]
> Appliquer le théorème de la quantité de mouvement au point M ; en mouvement circulaire uniforme, l'accélération est purement centripète.

#### Solution
Dans le référentiel galiléen du laboratoire où le proton est immobile en O, le théorème de la quantité de mouvement s'écrit $m_e\vec{a} = \vec{F}$. En projection sur $\vec{u_r}$, avec $\vec{a} = -v^2/r\,\vec{u_r}$ :

$$
-m_e\frac{v^2}{r} = -\frac{e^2}{4\pi\varepsilon_0 r^2}
$$

d'où :

$$
v = \sqrt{\frac{e^2}{4\pi\varepsilon_0 m_e r}}
$$

$$
\boxed{v = \frac{e}{\sqrt{4\pi\varepsilon_0 m_e r}}}
$$

> [!METHODE]
> Orbite circulaire sous force centrale : projeter toujours le PFD sur $\vec{u_r}$ (radial) et $\vec{u_\theta}$ (orthoradial, qui donne 0 = 0).

### Q3
> [!INDICATION]
> Énergie potentielle de deux charges ponctuelles (nulle à l'infini), puis énergie cinétique avec la vitesse de Q2 ; comparer.

#### Solution

$$
E_p = -\frac{e^2}{4\pi\varepsilon_0 r}
$$

$$
E_c = \frac{1}{2}m_e v^2 = \frac{e^2}{8\pi\varepsilon_0 r}
$$

$$
\boxed{E_c = -\frac{E_p}{2}}
$$

> [!PIEGE]
> Ne pas oublier que $E_p$ est négative (attraction) et choisie nulle à l'infini ; le viriel $E = E_p/2$ ne vaut que pour le potentiel en $1/r$.

### Q4
> [!INDICATION]
> Moment cinétique en O d'un point matériel en mouvement circulaire : norme $m v r$ ; éliminer v grâce à Q2.

#### Solution

$$
L = \lVert \overrightarrow{OM}\wedge m_e\vec{v}\rVert
$$

$$
\boxed{L = m_e v r}
$$

$$
\boxed{L = e\sqrt{\frac{m_e r}{4\pi\varepsilon_0}}}
$$

### Q5
> [!INDICATION]
> Poser $L = n\hbar$ dans le résultat de Q4 et isoler r.

> [!INDICATION]
> Le coefficient devant $n^2$ s'identifie au rayon de Bohr $a_B$ ; l'exprimer avec $m_e$, e, $\varepsilon_0$, $\hbar$.

#### Solution

$$
e\sqrt{\frac{m_e r_n}{4\pi\varepsilon_0}} = n\hbar
$$

$$
r_n = \frac{4\pi\varepsilon_0\hbar^2}{m_e e^2}\,n^2
$$

$$
\boxed{r_n = a_B\,n^2}
$$

$$
\boxed{a_B = \frac{4\pi\varepsilon_0\hbar^2}{m_e e^2}}
$$

### Q6
> [!INDICATION]
> $E_n = E_c + E_p = E_p/2$ (Q3) ; remplacer $r_n$ par $a_B n^2$ et faire apparaître $R_y$.

#### Solution

$$
E_n = -\frac{e^2}{8\pi\varepsilon_0 r_n} = -\frac{m_e e^4}{32\pi^2\varepsilon_0^2\hbar^2 n^2}
$$

Or $R_y = \dfrac{m_e}{2\hbar^2}\left(\dfrac{e^2}{4\pi\varepsilon_0}\right)^2 = \dfrac{m_e e^4}{32\pi^2\varepsilon_0^2\hbar^2}$, donc :

$$
\boxed{E_n = -\frac{R_y}{n^2}}
$$

> [!METHODE]
> Dans tout problème de Bohr, le passage obligé est : PFD → v(r) → L(r) → quantification → $r_n$ → $E_n = E_p/2$.

### Q7
> [!INDICATION]
> Signification physique de $a_B$ : rayon de l'orbite n = 1. Conversions : 1 pm = $10^{-12}$ m ; 1 eV = $1{,}6022\times10^{-19}$ J.

#### Solution
Le rayon de Bohr est le **rayon de la première orbite (n = 1)**, c'est-à-dire la distance électron–proton de l'état fondamental dans le modèle de Bohr.

$$
a_B = 5{,}2919\times10^{-11}\ \text{m}
$$

$$
\boxed{a_B = 52{,}92\ \text{pm}}
$$

$$
R_y = \frac{2{,}1799\times10^{-18}\ \text{J}}{1{,}6022\times10^{-19}\ \text{J/eV}}
$$

$$
\boxed{R_y = 13{,}61\ \text{eV}}
$$

### Q8
> [!INDICATION]
> Réinjecter $r_n = a_B n^2$ dans v de Q2 ; utiliser $e^2/(4\pi\varepsilon_0 m_e a_B) = 2R_y/m_e$. Pour le caractère relativiste, comparer $v_1$ à c.

#### Solution

$$
v_n = \frac{1}{n}\sqrt{\frac{e^2}{4\pi\varepsilon_0 m_e a_B}} = \frac{1}{n}\sqrt{\frac{2R_y}{m_e}}
$$

$$
v_n = \frac{1}{n}\sqrt{\frac{2R_y}{m_e}}
$$

$$
v_1 = \sqrt{\frac{2\times2{,}1799\times10^{-18}}{9{,}1094\times10^{-31}}}
$$

$$
\boxed{v_1 = 2{,}188\times10^{6}\ \text{m/s}}
$$

$$
\frac{v_1}{c} = \frac{2{,}188\times10^{6}}{2{,}9979\times10^{8}} = 7{,}297\times10^{-3} \ll 1
$$

**Le mouvement n'est pas relativiste** ($v_1 \approx c/137$).

#### Compléments de cours — Partie I (modèle de Bohr)

**Loi de Coulomb et énergie potentielle.** Pour deux charges $q_1$, $q_2$ séparées de r : $\vec{F} = \frac{q_1q_2}{4\pi\varepsilon_0 r^2}\vec{u_r}$ et $E_p = \frac{q_1q_2}{4\pi\varepsilon_0 r}$ (nulle à l'infini). Ici $q_1q_2 = -e^2$ : force et énergie potentielle sont négatives.

**Théorème du viriel pour le potentiel en 1/r.** Sur une orbite circulaire de la force de Coulomb, $E_c = -E_p/2$ et $E = E_c + E_p = E_p/2 = -E_c$ : l'énergie totale est négative (états liés) et égale à la moitié de l'énergie potentielle.

**Postulat de Bohr.** En 1913, Bohr quantifie le moment cinétique : $L = n\hbar$, n entier strictement positif. C'est un postulat ad hoc (les états « stationnaires » ne rayonnent pas), justifié a posteriori par la mécanique quantique (Q12).

**Grandeurs de référence.** $a_B = \frac{4\pi\varepsilon_0\hbar^2}{m_ee^2} = 52{,}92$ pm (échelle atomique) ; $R_y = \frac{m_ee^4}{2\hbar^2(4\pi\varepsilon_0)^2} = 13{,}61$ eV (énergie d'ionisation de l'hydrogène) ; $v_1 = \sqrt{2R_y/m_e} = 2{,}188\times10^6$ m/s.

## Partie II — Une résolution simplifiée de l'atome de Bohr par l'équation de Schrödinger (1926)

Cette partie justifie la quantification de Bohr par l'équation de Schrödinger restreinte à des cercles. **Rappels de cours** : équation de Schrödinger $i\hbar\frac{\partial\psi}{\partial t} = -\frac{\hbar^2}{2m}\Delta\psi + E_p\psi$ ; état stationnaire $\psi = \kappa(\vec{r})e^{-iEt/\hbar}$ ; Laplacien en cylindriques restreint au plan z = 0 et au cercle r = R : $\Delta\kappa = \frac{1}{R^2}\frac{d^2\kappa}{d\theta^2}$ ; équation $\kappa'' + \eta^2\kappa = 0$ : solutions sinusoïdales, condition de raccordement périodique.

### Q9
> [!INDICATION]
> Injecter $\psi = \kappa(\vec{r})e^{-iEt/\hbar}$ dans l'équation de Schrödinger et simplifier par l'exponentielle.

#### Solution

$$
\boxed{-\frac{\hbar^2}{2m_e}\Delta\kappa + E_p\,\kappa = E\,\kappa}
$$

C'est l'équation de Schrödinger indépendante du temps : $H\kappa = E\kappa$ avec $H = -\frac{\hbar^2}{2m_e}\Delta + E_p$.

### Q10
> [!INDICATION]
> Réutiliser l'énergie potentielle de Q3 en y fixant r = R.

#### Solution

$$
\boxed{E_p = -\frac{e^2}{4\pi\varepsilon_0 R}}
$$

### Q11
> [!INDICATION]
> Sur le cercle r = R du plan z = 0, le Laplacien ne garde que le terme en $1/R^2\,d^2/d\theta^2$. Utiliser $E_p = 2E$ (Q3) pour éliminer $E_p$.

> [!INDICATION]
> L'équation obtenue est $\kappa'' = -\eta^2\kappa$ avec $\eta^2 = -2m_eR^2E/\hbar^2$ ; expliciter $\eta^2$ avec $E = E_p/2$. Résoudre.

#### Solution

$$
-\frac{\hbar^2}{2m_e R^2}\kappa'' + E_p\kappa = E\kappa
$$

Avec $E_p = 2E$ (Q3) :

$$
\boxed{\frac{\hbar^2}{2m_e R^2}\frac{d^2\kappa}{d\theta^2} = E\,\kappa}
$$

Pour un état lié, $E = E_p/2 = -\frac{e^2}{8\pi\varepsilon_0 R} < 0$. En posant $\eta^2 = \frac{m_eRe^2}{4\pi\varepsilon_0\hbar^2}$ (égal à $-2m_eR^2E/\hbar^2$) :

$$
\kappa'' = -\eta^2\kappa
$$

$$
\boxed{\kappa(\theta) = A\cos(\eta\theta) + B\sin(\eta\theta)}
$$

### Q12
> [!INDICATION]
> La fonction d'onde doit être définie sans ambiguïté sur le cercle : $\kappa(\theta+2\pi) = \kappa(\theta)$. Quelle condition sur $\eta$ ?

> [!INDICATION]
> En déduire $R_n$ puis $E_n = -e^2/(8\pi\varepsilon_0 R_n)$ ; comparer à la partie I.

#### Solution
La périodicité impose $\eta\cdot2\pi = 2n\pi$, soit $\eta = n$ (n entier strictement positif) :

$$
R_n = \frac{4\pi\varepsilon_0\hbar^2}{m_ee^2}n^2
$$

$$
\boxed{R_n = a_B n^2}
$$

$$
E_n = -\frac{e^2}{8\pi\varepsilon_0 R_n}
$$

$$
\boxed{E_n = -\frac{R_y}{n^2}}
$$

**Commentaire** : la condition de raccordement périodique de la fonction d'onde redonne exactement la condition de Bohr $L = n\hbar$ (à un facteur près) et donc les mêmes rayons et niveaux : le spectre de Bohr est justifié par la mécanique ondulatoire.

> [!METHODE]
> Condition de quantification « à la Schrödinger » : fonction d'onde de de Broglie qui boucle sur elle-même (condition de Bohr-Sommerfeld $L = n\hbar$).

#### Compléments de cours — Partie II (équation de Schrödinger)

**États stationnaires.** Toute solution de l'équation de Schrödinger à énergie définie s'écrit $\psi(\vec{r},t) = \kappa(\vec{r})e^{-iEt/\hbar}$ ; $\kappa$ vérifie $H\kappa = E\kappa$. La densité de probabilité $|\psi|^2 = |\kappa|^2$ est indépendante du temps.

**Laplacien en cylindriques.** $\Delta f = \frac{1}{r}\frac{\partial}{\partial r}\left(r\frac{\partial f}{\partial r}\right) + \frac{1}{r^2}\frac{\partial^2 f}{\partial\theta^2} + \frac{\partial^2 f}{\partial z^2}$. Ici, r = R fixé et z = 0 : seul reste $\frac{1}{R^2}\frac{d^2\kappa}{d\theta^2}$.

**Condition de raccordement.** Sur un cercle, $\theta$ et $\theta+2\pi$ désignent le même point : $\kappa$ doit être $2\pi$-périodique, ce qui sélectionne les valeurs quantifiées de $\eta$ (donc de R, donc de E).

## Partie III — Spectre de raies de l'hydrogène

**Rappels de cours** : modèle du photon d'Einstein (1905), $E = h\nu = hc/\lambda$ ; une transition entre niveaux d'énergie $E_{sup} > E_{inf}$ émet un photon d'énergie $E_{sup} - E_{inf}$ ; nombre d'onde $\sigma = 1/\lambda$.

### Q13
> [!INDICATION]
> Écrire la conservation de l'énergie pour l'émission d'un photon : $hc/\lambda = E_{sup}-E_{inf}$.

> [!INDICATION]
> Remplacer $E_n = -R_y/n^2$ et identifier la constante de Ritz $R_H$.

#### Solution

$$
E_\gamma = h\nu = \frac{hc}{\lambda} = E_{sup} - E_{inf}
$$

Pour l'hydrogène ($n' < n$) :

$$
\frac{hc}{\lambda_{nn'}} = R_y\left(\frac{1}{n'^2}-\frac{1}{n^2}\right)
$$

$$
\boxed{\frac{1}{\lambda_{nn'}} = R_H\left(\frac{1}{n'^2}-\frac{1}{n^2}\right), \qquad R_H = \frac{R_y}{hc}}
$$

### Q14
> [!INDICATION]
> Série de Balmer : n' = 2, n = 3, 4, 5, 6. Calculer $R_H = R_y/(hc)$ en m⁻¹, puis chaque $1/\lambda$.

#### Solution
$R_H = 1{,}0974\times10^{7}\ \text{m}^{-1}$ (soit $R_y/(hc)$ avec les constantes de l'énoncé).

| Raie | Transition | $\lambda_{Ritz}$ (nm) | $\lambda_{exp}$ 1885 (nm) | Compatible ? |
|---|---|---|---|---|
| Hα | 3 → 2 | 656,1 | 656,3 ± 0,3 | oui |
| Hβ | 4 → 2 | 486,0 | 486,1 ± 0,2 | oui |
| Hγ | 5 → 2 | 433,9 | 434,0 ± 0,2 | oui |
| Hδ | 6 → 2 | 410,1 | 410,2 ± 0,2 | oui |

Par exemple Hα : $\frac{1}{\lambda} = \frac{5R_H}{36}$, soit $\lambda = 656{,}1$ nm.

**Oui, les intervalles d'incertitude expérimentaux englobent les quatre valeurs de Ritz** : la formule prévoit correctement le spectre de Balmer (premier grand succès quantitatif du modèle de Bohr).

> [!PIEGE]
> Attention aux unités : $R_H$ en m⁻¹ donne des λ en m ; convertir en nm. 4 chiffres significatifs jusqu'à Q17.

#### Compléments de cours — Partie III (spectre de l'hydrogène)

**Relation de Ritz (1908).** Balmer avait établi empiriquement en 1885 que les raies visibles de l'hydrogène vérifient $1/\lambda = R_H(1/4 - 1/n^2)$. La formule de Bohr en donne l'interprétation théorique : $R_H = R_y/(hc) = 1{,}0974\times10^7$ m⁻¹ (constante de Rydberg, mesurée avec une grande précision en spectroscopie).

**Séries spectrales.** n' = 1 : série de Lyman (UV) ; n' = 2 : série de Balmer (visible) ; n' = 3 : série de Paschen (IR), etc.

## Partie IV — Corrections relativistes de Sommerfeld (1916) : introduction de la constante de structure fine

Cette partie introduit la constante de structure fine et la structure fine des niveaux. **Rappels de cours** : $\alpha = e^2/(4\pi\varepsilon_0\hbar c)$ est sans dimension (rapport $v_1/c$) ; la formule de Sommerfeld $E_{n,l} = -\frac{R_y}{n^2}[1+\frac{\alpha^2}{n^2}(\frac{n}{l+1/2}-\frac{3}{4})]$ redonne Bohr quand $\alpha\to0$ ; nombre d'onde $\sigma = 1/\lambda$ (souvent en cm⁻¹ en spectroscopie).

### Q15
> [!INDICATION]
> Partir de $v_1 = \sqrt{2R_y/m_e}$ (Q8) et expliciter $R_y$ ; montrer que $v_1 = e^2/(4\pi\varepsilon_0\hbar)$.

#### Solution

$$
\frac{2R_y}{m_e} = \frac{e^4}{(4\pi\varepsilon_0)^2\hbar^2}
$$

$$
v_1 = \frac{e^2}{4\pi\varepsilon_0\hbar}
$$

$$
\alpha = \frac{e^2}{4\pi\varepsilon_0\hbar c}
$$

$$
\boxed{\alpha = \frac{v_1}{c}}
$$

$\alpha$ est un rapport de vitesses : **sans dimension**.

### Q16
> [!INDICATION]
> $\alpha = v_1/c$ avec les valeurs numériques de Q8 ; puis inverser.

#### Solution

$$
\alpha = \frac{2{,}188\times10^{6}}{2{,}9979\times10^{8}}
$$

$$
\boxed{\alpha = 7{,}297\times10^{-3}}
$$

$$
\boxed{\frac{1}{\alpha} = 137{,}0}
$$

### Q17
> [!INDICATION]
> Faire tendre $\alpha$ vers 0 dans la formule de Sommerfeld. Que reste-t-il ? Combien de valeurs de l pour un n donné ?

#### Solution
Quand $\alpha \to 0$, $E_{n,l} \to -R_y/n^2 = E_n$ (Bohr) : la correction est de l'ordre de $\alpha^2/n^2 \approx 5\times10^{-5}$ en relatif. Chaque niveau n se décompose en n sous-niveaux (l = 0, …, n−1) : **structure fine**.

- n = 2 : **2 sous-niveaux** (l = 0, 1) ;
- n = 3 : **3 sous-niveaux** (l = 0, 1, 2).

### Q18
> [!INDICATION]
> Sur la figure 2 (droite), identifier les sous-niveaux de n = 2 : (2,0) et (2,1). Calculer $E_{2,1}$ et $E_{2,0}$ avec la formule de Sommerfeld, puis leur différence.

> [!INDICATION]
> Pour l = 1 : $\frac{n}{l+1/2}-\frac{3}{4} = \frac{2}{3/2}-\frac{3}{4} = \frac{7}{12}$ ; pour l = 0 : $\frac{2}{1/2}-\frac{3}{4} = \frac{13}{4}$.

#### Solution
La raie Hα (n = 3 → n = 2) se décompose en transitions entre sous-niveaux : n = 2 → (2,0), (2,1) ; n = 3 → (3,0), (3,1), (3,2).

$$
E_{2,1} = -\frac{R_y}{4}\left[1 + \frac{7\alpha^2}{48}\right]
$$

$$
E_{2,0} = -\frac{R_y}{4}\left[1 + \frac{13\alpha^2}{16}\right]
$$

$$
\boxed{\Delta E_f = E_{2,1} - E_{2,0} = \frac{R_y\alpha^2}{6}}
$$

Application numérique (3 chiffres significatifs à partir de Q18), $\alpha^2 = 5{,}325\times10^{-5}$ :

$$
\Delta E_f = \frac{2{,}1799\times10^{-18}\times5{,}325\times10^{-5}}{6}
$$

$$
\Delta E_f = 1{,}93\times10^{-23}\ \text{J}
$$

$$
\boxed{\Delta E_f = 1{,}21\times10^{-4}\ \text{eV}}
$$

### Q19
> [!INDICATION]
> Écrire $hc\sigma_a$ et $hc\sigma_b$ pour les deux transitions (a) et (b) partageant le niveau initial (3,1) ; faire la différence.

#### Solution
(a) : $hc\sigma_a = E_{3,1} - E_{2,0}$ ; (b) : $hc\sigma_b = E_{3,1} - E_{2,1}$. Par différence :

$$
hc(\sigma_a-\sigma_b) = E_{2,1}-E_{2,0}
$$

$$
hc(\sigma_a-\sigma_b) = \Delta E_f
$$

$$
\boxed{\Delta\sigma = \frac{\Delta E_f}{hc}}
$$

$$
\Delta\sigma = \frac{1{,}935\times10^{-23}}{1{,}9864\times10^{-25}}
$$

$$
\Delta\sigma = 97{,}4\ \text{m}^{-1}
$$

$$
\boxed{\Delta\sigma = 0{,}974\ \text{cm}^{-1}}
$$

### Q20
> [!INDICATION]
> Couleur : convertir $\sigma_m$ en longueur d'onde. Écart relatif : $\Delta\sigma_{exp}/\sigma_m$. Pour le sodium, passer par $\Delta\sigma \approx \Delta\lambda/\lambda^2$.

#### Solution
$\lambda = 1/\sigma_m = 1/(15237{,}40\ \text{cm}^{-1}) = 656{,}3$ nm : le doublet Hα est **rouge**.

$$
\frac{\Delta\sigma_{exp}}{\sigma_m} = \frac{0{,}360}{15237{,}40} = 2{,}36\times10^{-5}
$$

Doublet du sodium : $\Delta\sigma_{Na} \approx \Delta\lambda/\lambda^2 = 17{,}3\ \text{cm}^{-1}$ pour $\sigma_{m,Na} = 1{,}697\times10^{4}\ \text{cm}^{-1}$, soit un écart relatif $\Delta\sigma_{Na}/\sigma_{m,Na} = 1{,}02\times10^{-3}$.

**Comparaison** : l'écart relatif du doublet Hα est environ 43 fois plus faible que celui du doublet du sodium — d'où l'intérêt d'une méthode interférométrique (partie V) pour le résoudre.

#### Compléments de cours — Partie IV (constante de structure fine)

**Constante de structure fine.** $\alpha = \frac{e^2}{4\pi\varepsilon_0\hbar c} = \frac{v_1}{c} \approx \frac{1}{137}$ : rapport de la vitesse de l'électron sur la première orbite de Bohr à la vitesse de la lumière. Sans dimension, elle mesure le « couplage » de la charge à la champ électromagnétique ; en électrodynamique quantique, c'est la constante de couplage de l'interaction électromagnétique.

**Niveaux de Sommerfeld (1916).** Le traitement relativiste des orbites elliptiques de Bohr donne $E_{n,l} = -\frac{R_y}{n^2}[1+\frac{\alpha^2}{n^2}(\frac{n}{l+1/2}-\frac{3}{4})]$. Pour $\alpha\to0$, on retrouve Bohr. La levée de dégénérescence selon l (n sous-niveaux par niveau n) explique les multiplets observés en spectroscopie de haute résolution (structure fine).

**Nombre d'onde.** En spectroscopie, on utilise $\sigma = 1/\lambda$, exprimé en cm⁻¹ : l'énergie d'un photon vaut $hc\sigma$. Un écart d'énergie $\Delta E$ correspond à un écart spectral $\Delta\sigma = \Delta E/(hc)$.

## Partie V — Résolution interférométrique d'un doublet spectral

Cette partie applique l'interféromètre de Michelson à la mesure d'un très petit écart spectral. **Rappels de cours** : lame séparatrice (semi-réfléchissante) + lame compensatrice (même verre, même épaisseur, pour égaliser les chemins dans le verre) ; lame d'air équivalente entre M2 et le miroir fictif M′1 (image de M1) ; différence de marche $\delta = 2e\cos i$ en lame d'air d'épaisseur e ; franges d'égale inclinaison localisées à l'infini, observées dans le plan focal d'une lentille ; ordre p = δσ ; brouillage quand deux longueurs d'onde ont des ordres décalés de 1/2.

### Q21
> [!INDICATION]
> Deux lames dans Ls : laquelle réfléchit (semi-argentée) et laquelle est en verre simple ? Compter les traversées de verre de chaque bras.

#### Solution
Ls = **lame séparatrice** (semi-réfléchissante) + **lame compensatrice** (verre simple, même épaisseur et même matériau). Le rayon réfléchi vers M1 traverse le verre de la séparatrice une fois, le rayon transmis vers M2 trois fois ; la compensatrice rétablit la symétrie (trois traversées de verre pour chaque bras), indispensable pour des franges nettes en lumière blanche.

### Q22
> [!INDICATION]
> En O, le rayon (r) est divisé : composante réfléchie vers M2, composante transmise vers M1. Après réflexion normale sur chaque miroir, les deux rayons reviennent en O et émergent vers Lp. Utiliser les symétries par rapport à Ls (pas de rapporteur).

#### Solution
Construction raisonnée (avec SO = OH1 = 2 OH2) :

```text
          y
          │
     M2 ─ H2        (r1) : S → O → H2 → O → (réfléchi sur Ls) → vers Lp
          │         (r2) : S → O → H1 → O → (transmis par Ls) → vers Lp
          O ───────── H1 ────────────────────────────────→ x
         /│ Ls à 45°
        / │          M1 (miroir plan ⊥ Ox en H1)    Lp    E (plan focal, C)
       S  (r)
```

Les deux rayons émergents (r1) et (r2) sont **parallèles** et dirigés vers Lp, qui les focalise en un point de son plan focal image.

> [!PIEGE]
> Ne pas oublier la réflexion sur Ls au retour : c'est elle qui envoie les deux rayons vers la sortie (Lp), et non vers la source.

### Q23
> [!INDICATION]
> M′1 est l'image de M1 par réflexion sur Ls : M1 ⊥ Ox en H1 → M′1 ⊥ Oy à la distance OH1 de O. Avec OH1 = 2 OH2, où se trouve M′1 par rapport à M2 ?

#### Solution
M′1 est perpendiculaire à Oy à la distance OH1 de O, donc au-delà de M2 (à OH2), à la distance $e = OH_1 - OH_2 = OH_2$ de M2 : la « lame d'air » est la lame d'air d'épaisseur e entre les plans parallèles M2 et M′1. Q1 est l'intersection du plan de M′1 avec les prolongements fictifs de (r1) et (r2). Après Lp, deux rayons parallèles inclinés de i convergent dans le plan focal image à la distance $f'\tan i$ de C.

### Q24
> [!INDICATION]
> Franges localisées à l'infini, observées au foyer d'une lentille, avec une lame d'air (miroirs parallèles) : quelle forme ?

#### Solution
Des **anneaux circulaires centrés sur C** : les **franges d'égale inclinaison** (franges de Haidinger), localisées à l'infini.

### Q25
> [!INDICATION]
> Au centre, incidence normale sur la lame d'air d'indice 1 : la différence de marche vaut deux fois l'épaisseur.

#### Solution

$$
\boxed{\delta(C) = 2e}
$$

### Q26
> [!INDICATION]
> Ordre d'interférence p = δσ ; au centre δ = 2e.

#### Solution

$$
p_1 = 2e\sigma_1
$$

$$
p_2 = 2e\sigma_2
$$

### Q27
> [!INDICATION]
> Brouillage quand un ordre est entier et l'autre demi-entier : $p_1-p_2 = k+1/2$. Exprimer $p_1-p_2$ avec $\Delta\sigma$ ; en déduire la variation de δ entre deux brouillages consécutifs, puis celle de e.

#### Solution
$p_1 - p_2 = 2e\,\Delta\sigma$. Brouillage pour $p_1-p_2 = k+1/2$. Entre deux brouillages consécutifs : $\Delta(2e\Delta\sigma) = 1$, donc :

$$
\boxed{D\delta = \frac{1}{\Delta\sigma}}
$$

Ce sont les **brouillages périodiques** lors du déplacement du miroir. Application (doublet Hα, $\Delta\sigma = 0{,}360\ \text{cm}^{-1}$) :

$$
D_e = \frac{D\delta}{2}
$$

$$
D_e = \frac{1}{2\times0{,}360\ \text{cm}^{-1}}
$$

$$
\boxed{D_e = 1{,}39\ \text{cm}}
$$

(soit 13,9 mm).

> [!METHODE]
> Un déplacement d du miroir mobile change δ de 2d (aller-retour) : le nombre de brouillages balayés vaut $2d\,\Delta\sigma$ — utile pour Q28.

### Q28
> [!INDICATION]
> Relier le nombre de brouillages balayés (3 de chaque côté) au déplacement du miroir $d = L_0/160$ via $2d\,\Delta\sigma$, puis inverser.

#### Solution
Avec 3 brouillages par côté pour $d = L_0/160$ :

$$
2\,\frac{L_0}{160}\,\Delta\sigma = 3
$$

$$
L_0 = \frac{3\times160}{2\times36{,}0\ \text{m}^{-1}}
$$

$$
\boxed{L_0 = 6{,}67\ \text{m}}
$$

($\Delta\sigma = 0{,}360\ \text{cm}^{-1} = 36{,}0\ \text{m}^{-1}$.)

### Q29
> [!INDICATION]
> Sur la figure 3, compter les allers-retours du faisceau dans chaque bras (miroirs multiples sur une table de 130 × 110 cm) et multiplier par la longueur d'un trajet.

#### Solution
Chaque bras est replié par réflexions multiples : le faisceau traverse chaque bras environ 5 fois une distance de l'ordre de 1,1–1,3 m, soit $L_0 \approx 5\times1{,}2 \approx 6$ m. L'ordre de grandeur (quelques mètres) est **en accord** avec $L_0 = 6{,}67$ m (Q28). (Comptage approché sur une figure non OCRisée — limite signalée dans la revue.)

#### Compléments de cours — Partie V (interféromètre de Michelson)

**Lame d'air équivalente.** L'ensemble séparatrice + miroir M1 est équivalent à un miroir M′1 (image de M1 par la séparatrice) : l'interféromètre se comporte comme une lame d'air entre M2 et M′1. Si les deux plans sont parallèles (M2 // M′1), les franges sont des anneaux localisés à l'infini (franges d'égale inclinaison) ; si le faisceau est large, on peut aussi travailler en lame mince à faces parallèles.

**Compensation.** Sans lame compensatrice, les deux bras contiendraient des épaisseurs de verre différentes (1 traversée d'un côté, 3 de l'autre) : la différence de marche dépendrait de la longueur d'onde (dispersion du verre), interdisant les franges en lumière blanche. La compensatrice égalise les chemins dans le verre.

**Ordre et différence de marche.** p = δσ (σ = 1/λ). En lame d'air d'épaisseur e, au centre (incidence normale) : δ = 2ne (n = 1 pour l'air). Franges brillantes pour p entier, sombres pour p demi-entier.

**Résolution d'un doublet.** Deux radiations de nombres d'onde $\sigma_1$, $\sigma_2$ donnent deux systèmes d'anneaux ; le contraste s'annule (brouillage) quand $p_1 - p_2 = k+1/2$. En déplaçant le miroir mobile, les brouillages reviennent périodiquement avec $D\delta = 1/\Delta\sigma$ : la mesure du déplacement entre deux brouillages donne $\Delta\sigma = 1/D\delta$. C'est la méthode utilisée par Michelson et Morley en 1887 pour mesurer l'écart du doublet Hα ($\Delta\sigma = 0{,}360\ \text{cm}^{-1}$) et en déduire la longueur des bras de leur interféromètre ($L_0 \approx 6{,}67$ m, bras repliés par réflexions multiples sur une table de pierre flottante).

## Partie VI — Calcul d'une structure fine par l'interaction spin-orbite

Cette partie explique la structure fine par le couplage du spin de l'électron au champ magnétique créé par le mouvement relatif du proton. **Rappels de cours** : moment cinétique $\vec{L} = \vec{r}\wedge m\vec{v}$ ; champ au centre d'une spire de courant I, de rayon r : $B = \mu_0I/(2r)$ ; courant équivalent d'une charge e tournant à la vitesse v : $I = ev/(2\pi r)$ ; énergie d'un dipôle magnétique $\vec{\mu}$ dans un champ $\vec{B}$ : $E = -\vec{\mu}\cdot\vec{B}$ ; moment magnétique de spin $\vec{\mu_s} = g\gamma\vec{S}$ avec $\gamma_e = -e/(2m_e)$ ; $\vec{L}\cdot\vec{S} = \frac{\hbar^2}{2}[j(j+1)-l(l+1)-s(s+1)]$.

### Q30
> [!INDICATION]
> Moment cinétique en O d'un point en mouvement circulaire : $\vec{L} = \overrightarrow{OM}\wedge m_e\vec{v}$.

#### Solution

$$
\vec{L} = \overrightarrow{OM}\wedge m_e\vec{v}
$$

$$
\vec{L} = r\vec{u_r}\wedge m_e v\vec{u_\theta}
$$

$$
\boxed{\vec{L} = m_e r v\,\vec{u_z}}
$$

### Q31
> [!INDICATION]
> Dans le référentiel de l'électron, le proton tourne : c'est une spire de courant I = e/T. Appliquer la formule du champ au centre de l'énoncé.

> [!INDICATION]
> Éliminer v grâce à $L = m_e r v$.

#### Solution
$I = e/T = ev/(2\pi r)$ ; au centre de la spire :

$$
\vec{B} = \frac{\mu_0 I}{2r}\vec{u_z}
$$

$$
\vec{B} = \frac{\mu_0 e v}{4\pi r^2}\,\vec{u_z}
$$

$$
\boxed{\vec{B} = \frac{\mu_0 e}{4\pi m_e r^3}\,\vec{L}}
$$

### Q32
> [!INDICATION]
> $E_{SO} = -\vec{\mu_s}\cdot\vec{B}$ avec $\vec{\mu_s} = g_e\gamma_e\vec{S}$ ; remplacer $\vec{B}$ par Q31, puis $\gamma_e = -e/(2m_e)$.

> [!INDICATION]
> Pour la forme demandée, utiliser $e^2/m_e^2 = 4\gamma_e^2$ et l'identité $\gamma_e^2 = \frac{2\pi\alpha^2R_ya_B^3}{\mu_0\hbar^2}$ (qui découle des définitions de $\alpha$, $R_y$, $a_B$).

#### Solution

$$
E_{SO} = -g_e\gamma_e\,\vec{S}\cdot\vec{B}
$$

$$
E_{SO} = \frac{g_e\mu_0 e^2}{8\pi m_e^2 r^3}\,\vec{L}\cdot\vec{S}
$$

Avec $\frac{\mu_0e^2}{8\pi m_e^2} = \frac{\mu_0\gamma_e^2}{2\pi} = \frac{\alpha^2R_ya_B^3}{\hbar^2}$ :

$$
\boxed{E_{SO} = g_e\alpha^2R_y\left(\frac{a_B}{r}\right)^3\frac{\vec{L}\cdot\vec{S}}{\hbar^2}}
$$

### Q33
> [!INDICATION]
> Quelle expérience historique a montré que le moment magnétique atomique ne prend que des valeurs discrètes en projection ? (atomes d'argent, champ inhomogène)

#### Solution
L'**expérience de Stern et Gerlach (1922)** : faisceau d'atomes d'argent à travers un champ magnétique fortement inhomogène → deux taches discrètes sur l'écran, révélant la quantification spatiale du moment magnétique (spin 1/2, projections $\pm\hbar/2$).

### Q34
> [!INDICATION]
> En mécanique quantique, r varie : remplacer $(a_B/r)^3$ par sa moyenne sur $|\psi|^2$. Avec $d^3r = r^2\sin\theta\,dr\,d\theta\,d\phi$ et la 2p $\psi_{2,1}\propto (r/a_B)\sin\theta\,e^{-r/2a_B}$, utiliser les deux intégrales données dans l'énoncé.

#### Solution
On remplace $(a_B/r)^3$ par $\iiint|\psi_{n,l}|^2(a_B/r)^3d^3r$. Pour n = 2, l = 1, avec $\psi_{2,1} = \frac{1}{(4a_B)^{3/2}\sqrt{\pi a_B}}\frac{r}{a_B}\sin\theta\,e^{-r/2a_B}$ :

$$
|\psi_{2,1}|^2 = \frac{r^2\sin^2\theta\,e^{-r/a_B}}{64\pi a_B^5}
$$

$$
\left\langle\left(\frac{a_B}{r}\right)^3\right\rangle = \frac{a_B^3}{64\pi a_B^5}\int_0^\infty r e^{-r/a_B}dr\int_0^\pi\sin^3\theta\,d\theta\int_0^{2\pi}d\phi
$$

$$
\left\langle\left(\frac{a_B}{r}\right)^3\right\rangle = \frac{1}{64\pi a_B^2}\times a_B^2\times\frac{4}{3}\times2\pi
$$

$$
\boxed{\left\langle\left(\frac{a_B}{r}\right)^3\right\rangle_{2,1} = \frac{1}{24}}
$$

> [!PIEGE]
> L'intégrale ne converge que parce que la fonction 2p s'annule en r = 0 (facteur r/a_B) : c'est bien la valeur moyenne quantique, pas la valeur classique en r = a_B.

### Q35
> [!INDICATION]
> Lister les triplets (2, l, j) avec l = 0, 1 et j = 1/2 (l = 0) ou j = l±1/2 (l = 1). Calculer $\vec{L}\cdot\vec{S}$ pour chacun.

> [!INDICATION]
> $E_{SO,n,l,j} = g_e\alpha^2R_y\langle(a_B/r)^3\rangle\frac{\vec{L}\cdot\vec{S}}{\hbar^2}$ ; pour l = 0, $\vec{L}=0$. Appliquer la correction de Thomas (×1/2) et comparer à Q18.

#### Solution
États : (2,0,1/2), (2,1,1/2), (2,1,3/2). Avec $s = 1/2$ :

$$
\vec{L}\cdot\vec{S} = \frac{\hbar^2}{2}[j(j+1)-l(l+1)-s(s+1)]
$$

- (2,0,1/2) : $\vec{L}\cdot\vec{S} = 0$ → $E_{SO} = 0$ ;
- (2,1,1/2) : $\vec{L}\cdot\vec{S} = -\hbar^2$ → $E_{SO} = -\frac{g_e\alpha^2R_y}{24}$ ;
- (2,1,3/2) : $\vec{L}\cdot\vec{S} = +\frac{\hbar^2}{2}$ → $E_{SO} = +\frac{g_e\alpha^2R_y}{48}$.

$$
\boxed{\Delta E_{SO,n=2} = \frac{g_e\alpha^2R_y}{16}}
$$

Après correction de Thomas (facteur 1/2) :

$$
\Delta E_{SO,n=2}^{\text{Thomas}} = \frac{g_e\alpha^2R_y}{32}
$$

$$
\boxed{\Delta E_{SO,n=2}^{\text{Thomas}} = 4{,}53\times10^{-5}\ \text{eV}}
$$

**Comparaison avec Q18** ($\Delta E_f = R_y\alpha^2/6 = 1{,}21\times10^{-4}$ eV) : même ordre de grandeur ($\sim\alpha^2R_y$, correction relativiste d'ordre $\alpha^2$), préfacteurs différents car modèles simplifiés.

#### Compléments de cours — Partie VI (spin-orbite)

**Champ magnétique « vu » par l'électron.** Dans le référentiel de l'électron, le proton décrit un cercle : spire de courant $I = ev/(2\pi r)$, champ au centre $B = \mu_0I/(2r) = \frac{\mu_0ev}{4\pi r^2}$, colinéaire à $\vec{L}$ : $\vec{B} = \frac{\mu_0e}{4\pi m_er^3}\vec{L}$.

**Énergie spin-orbite.** $E_{SO} = -\vec{\mu_s}\cdot\vec{B}$ avec $\vec{\mu_s} = g_e\gamma_e\vec{S}$, $\gamma_e = -e/(2m_e)$, $g_e \approx 2$ : $E_{SO} = g_e\alpha^2R_y(a_B/r)^3\frac{\vec{L}\cdot\vec{S}}{\hbar^2}$.

**Précession de Thomas (1927).** Le référentiel de l'électron est accéléré (mouvement circulaire) : le changement de référentiel relativiste introduit un facteur 1/2 sur l'énergie spin-orbite. C'est ce facteur qui réconcilie la valeur $g_e \approx 2$ (effet Zeeman) avec la structure fine observée.

**Couplage L·S.** Avec $\vec{J} = \vec{L}+\vec{S}$ : $\vec{L}\cdot\vec{S} = \frac{1}{2}(J^2-L^2-S^2) = \frac{\hbar^2}{2}[j(j+1)-l(l+1)-s(s+1)]$. Pour l = 1, s = 1/2 : j = 1/2 donne $-\hbar^2$, j = 3/2 donne $+\hbar^2/2$.

## Partie VII — Encore plus fin (!) : la structure hyperfine du niveau fondamental de l'atome d'hydrogène

Dernière étape : l'interaction entre le moment magnétique de spin de l'électron et celui du proton (raie à 21 cm, base de la radioastronomie et de la plaque de Pioneer). **Rappels de cours** : unité SI du moment magnétique A·m² ; magnéton de Bohr $\mu_B = e\hbar/(2m_e)$, magnéton nucléaire $\mu_N = e\hbar/(2m_p)$ ; interaction dipôle–dipôle à distance d : $E \sim \frac{\mu_0}{4\pi}\frac{\mu_1\mu_2}{d^3}$ ; $E = h\nu = hc/\lambda$.

### Q36
> [!INDICATION]
> Pourquoi 1420 MHz ? Penser à la raie de l'hydrogène neutre (λ ≈ 21 cm), élément le plus abondant, fenêtre radio de la Galaxie. Vérifier ν = c/λ.

#### Solution
1420 MHz = fréquence de la raie hyperfine de H neutre (λ ≈ 21,1 cm) : hydrogène omniprésent, fenêtre radio transparente à la poussière galactique, unité naturelle pour un message (Pioneer/SETI). $\nu = c/\lambda = 2{,}9979\times10^8/0{,}211 = 1{,}42\times10^9$ Hz ≈ 1420 MHz.

$$
\Delta E_{hf,exp} = h\nu = \frac{hc}{\lambda}
$$

$$
\Delta E_{hf,exp} = \frac{1{,}9864\times10^{-25}}{0{,}211}
$$

$$
\Delta E_{hf,exp} = 9{,}41\times10^{-25}\ \text{J}
$$

$$
\boxed{\Delta E_{hf,exp} = 5{,}88\times10^{-6}\ \text{eV} \approx 5{,}9\ \mu\text{eV}}
$$

### Q37
> [!INDICATION]
> Unité SI du moment magnétique : A·m². Magnétons : $\mu = e\hbar/(2m)$ avec $m = m_e$ puis $m = m_p$.

#### Solution

$$
\boxed{\text{unité SI : A}\cdot\text{m}^2 \ ( = \text{J/T})}
$$

$$
\mu_B = \frac{e\hbar}{2m_e}
$$

$$
\boxed{\mu_B = 9{,}27\times10^{-24}\ \text{A}\cdot\text{m}^2}
$$

$$
\mu_N = \frac{e\hbar}{2m_p}
$$

$$
\boxed{\mu_N = 5{,}05\times10^{-27}\ \text{A}\cdot\text{m}^2}
$$

(Projections des spins : $\pm g_e\mu_B/2$ et $\pm g_p\mu_N/2$ ; $\mu_N/\mu_B = m_e/m_p \approx 1/1836$.)

### Q38
> [!INDICATION]
> Deux dipôles ponctuels $\mu_B$ et $\mu_N$ séparés de $a_B$ : énergie dipôle–dipôle $\frac{\mu_0}{4\pi}\frac{\mu_B\mu_N}{a_B^3}$.

#### Solution

$$
\boxed{\Delta E_{hf,classique} \sim \frac{\mu_0\mu_B\mu_N}{4\pi a_B^3}}
$$

$$
\Delta E_{hf,classique} = \frac{10^{-7}\times9{,}274\times10^{-24}\times5{,}051\times10^{-27}}{(5{,}2919\times10^{-11})^3}
$$

$$
\Delta E_{hf,classique} = 3{,}16\times10^{-26}\ \text{J}
$$

### Q39
> [!INDICATION]
> Multiplier par 16/3, convertir en eV, et comparer à la valeur expérimentale de Q36.

#### Solution

$$
\Delta E_{hf} = \frac{16}{3}\times3{,}161\times10^{-26}
$$

$$
\Delta E_{hf} = 1{,}69\times10^{-25}\ \text{J}
$$

$$
\boxed{\Delta E_{hf} = 1{,}05\times10^{-6}\ \text{eV}}
$$

Valeur expérimentale : $5{,}88\times10^{-6}$ eV. Le modèle donne le **bon ordre de grandeur** (µeV) : cohérent comme estimation, avec un facteur ≈ 5,6 d'écart attendu (modèle classique rudimentaire ; facteurs de Landé et moyenne quantique dans le traitement exact).

### Q40
> [!INDICATION]
> Quelle unité SI est définie par une transition hyperfine ? (penser à la définition actuelle de la seconde)

#### Solution
La **seconde** : depuis 1967, elle est définie par la transition hyperfine de l'état fondamental du césium 133, de fréquence fixée à exactement 9 192 631 770 Hz.

#### Compléments de cours — Partie VII (structure hyperfine et raie à 21 cm)

**Structure hyperfine.** L'interaction entre le moment magnétique de spin de l'électron ($\mu_B$) et celui du proton ($\mu_N$) lève la dégénérescence du niveau fondamental en deux niveaux (spins parallèles ou antiparallèles), séparés de $\Delta E_{hf} \approx 5{,}9\ \mu$eV, soit une raie à $\lambda = hc/\Delta E \approx 21$ cm (fréquence 1420,4 MHz).

**La raie à 21 cm en astronomie.** Prédite par van de Hulst en 1944 (à la demande de Oort), observée par Ewen et Purcell en 1951 : l'hydrogène neutre étant omniprésent, cette raie radio (qui traverse la poussière galactique) a révélé la structure spirale de la Voie lactée. Morrison et Cocconi (1959) en ont fait la fréquence de référence pour le programme SETI.

**Magnétons.** $\mu_B = e\hbar/(2m_e) = 9{,}27\times10^{-24}$ A·m² ; $\mu_N = e\hbar/(2m_p) = \mu_B\times m_e/m_p = 5{,}05\times10^{-27}$ A·m². L'interaction dipôle–dipôle à la distance $a_B$ donne l'ordre de grandeur $\frac{\mu_0}{4\pi}\frac{\mu_B\mu_N}{a_B^3}$ ; le calcul quantique exact en donne 16/3 fois la valeur classique.

**La seconde (SI).** Définie depuis 1967 par la transition hyperfine du $^{133}$Cs : $\Delta\nu_{Cs} = 9\,192\,631\,770$ Hz exactement.

## Bilan

**Méthodes à retenir** :

- **Modèle de Bohr** : PFD sur l'orbite circulaire → v(r) ; viriel $E_c = -E_p/2$ (potentiel en 1/r) ; $L = m_evr$ ; quantification $L = n\hbar$ → $r_n = a_Bn^2$, $E_n = -R_y/n^2$, $v_n = \frac{1}{n}\sqrt{2R_y/m_e}$ (Q1–Q8).
- **Schrödinger simplifié** : états stationnaires, Laplacien restreint au cercle, équation $\kappa'' = -\eta^2\kappa$, condition de périodicité → mêmes résultats que Bohr (Q9–Q12).
- **Spectre** : photon $E = hc/\lambda$, relation de Ritz $1/\lambda = R_H(1/n'^2-1/n^2)$, $R_H = R_y/(hc)$ ; Balmer n' = 2 : 656,1 / 486,0 / 433,9 / 410,1 nm (Q13–Q14).
- **Structure fine** : $\alpha = v_1/c = 7{,}297\times10^{-3}$ (1/α = 137) ; Sommerfeld : correction en $\alpha^2/n^2$, n sous-niveaux par niveau ; $\Delta E_f = R_y\alpha^2/6$, $\Delta\sigma = \Delta E_f/(hc)$ ; écart relatif d'un doublet = $\Delta\sigma/\sigma_m$ (Q15–Q20).
- **Michelson** : séparatrice + compensatrice ; lame d'air équivalente (miroir fictif M′1) ; franges d'égale inclinaison ; $\delta(C) = 2e$ ; brouillage pour $p_1-p_2 = k+1/2$, d'où $D\delta = 1/\Delta\sigma$ entre brouillages consécutifs, $D_e = 1/(2\Delta\sigma)$ ; interféromètre de 1887 : $L_0 = 6{,}67$ m (Q21–Q29).
- **Spin-orbite** : $\vec{B} = \frac{\mu_0e}{4\pi m_er^3}\vec{L}$ ; $E_{SO} = g_e\alpha^2R_y(a_B/r)^3\frac{\vec{L}\cdot\vec{S}}{\hbar^2}$ ; Stern–Gerlach ; $\langle(a_B/r)^3\rangle_{2,1} = 1/24$ ; $\vec{L}\cdot\vec{S} = \frac{\hbar^2}{2}[j(j+1)-l(l+1)-s(s+1)]$ ; correction de Thomas ×1/2 (Q30–Q35).
- **Hyperfin** : raie 21 cm (1420 MHz), $\Delta E = 5{,}88\times10^{-6}$ eV ; $\mu_B = 9{,}27\times10^{-24}$ A·m², $\mu_N = 5{,}05\times10^{-27}$ A·m² ; $\Delta E_{hf,cl} = \frac{\mu_0\mu_B\mu_N}{4\pi a_B^3}$, version quantique ×16/3 = 1,05×10⁻⁶ eV ; seconde = transition hyperfine du Cs 133 (Q36–Q40).

**Pré-requis à revoir** : électrostatique (Coulomb, énergie potentielle), mécanique du point en mouvement circulaire (TQM, moment cinétique), équation de Schrödinger et états stationnaires, photon et relation de Ritz, dipôle magnétique et champ de spire, interférences à deux ondes (différence de marche, ordres, visibilité), couplage de moments cinétiques.

**Questions classiques transposables** : Q3 (viriel), Q5–Q6 (Bohr), Q12 (condition de périodicité), Q14 (Ritz), Q16 (α), Q25–Q28 (Michelson et doublet), Q31–Q32 (spin-orbite), Q34 (moyenne quantique de 1/r³), Q37–Q39 (magnétons et hyperfin).

**Limites** : les questions appuyées sur des figures non OCRisées (figure 2 pour Q18, schéma 1 pour Q22–Q23, figure 3 pour Q29) ont été traitées par la méthode et les réponses déductibles du texte ; le détail est dans la revue.
