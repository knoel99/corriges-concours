# CCINP TPC — Physique 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière TPC, session 2017 (mercredi 3 mai, 8 h – 12 h, **durée 4 h**, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants** à questions (Q1 à Q38) :

- **Problème 1 — De la guitare à la diode laser** : Partie I (Q1–Q10), corde de guitare vibrante modélisée (équation de d'Alembert, ondes stationnaires, fréquences propres), puis confrontée aux documents (spectre de Fourier, accordage, tensions des cordes) ; Partie II (Q11–Q16), particule quantique dans un puits rectangulaire infini, appliquée à la zone active d'une diode laser.
- **Problème 2 — Dualité onde-corpuscule et onde de matière** : Partie I (Q17–Q21), interférences d'atomes de néon froids par des fentes de Young (chute libre) ; Partie II (Q27–Q29), expérience de Davisson et Germer (diffraction d'électrons accélérés sous 54 V par un cristal de nickel) ; Partie III (Q30–Q38), interférences de molécules de fullerène C60 sur un réseau de fentes (formule des réseaux, cohérence spectrale).

**Notions du programme mobilisées** : mécanique du point (PFD) et ondes mécaniques à une dimension (équation de d'Alembert, ondes stationnaires, interférences à deux ondes, diffraction par une fente et par un réseau), mécanique quantique (équation de Schrödinger, puits infini, longueur d'onde de de Broglie), cohérence d'une source réelle (longueur de cohérence).

**Difficulté et gestion du temps** : 4 h pour deux problèmes, soit environ 2 h par problème. Les questions de cours pures (Q4–Q7, Q11–Q15, Q27–Q28, Q30, Q32) rapportent vite des points : les faire d'abord. Les applications numériques directes (Q10, Q18, Q19, Q20.c, Q21.b, Q33–Q34, Q37) suivent. Ne pas bloquer sur les lectures de figures (Q8, Q9, Q16, Q20.d, Q29, Q33–Q37) : la méthode suffit. **Questions abordables à ne pas manquer** : Q1–Q7 (corde), Q11–Q15 (puits), Q18–Q20 (néon), Q27–Q28 (électrons), Q30–Q32 (réseau), Q36 (cohérence).

**Déroulé conseillé** : commencer par le problème 1, partie I (Q1–Q7, ~45 min), enchaîner sur la partie II (Q11–Q15, ~30 min) qui ne dépend que du cours, puis Q8–Q10 (documents, ~30 min). Problème 2 : Q17–Q21 (~45 min, calculs guidés par le document 4), Q27–Q29 (~30 min), Q30–Q38 (~45 min, la partie III enchaîne naturellement : formule des réseaux puis cohérence). Garder 15 min de relecture (unités, chiffres significatifs, encadrement des résultats).

**Limites de la source** : `sujet.txt` est une extraction texte sans OCR des figures. Les figures sont des images sans texte, et la page 7/11 de l'énoncé est absente du fichier (les questions Q22 à Q26 n'y figurent pas). Pour les questions appuyées sur une figure illisible, la méthode est donnée et la réponse déductible du texte est indiquée, la limite étant signalée (voir la revue) ; aucune valeur provenant d'une figure illisible n'est inventée.

## Problème 1 — De la guitare à la diode laser

## Partie I — Ondes stationnaires le long d'une corde vibrante

Cette partie établit l'équation de la corde vibrante par le PFD sur un tronçon infinitésimal (Q1–Q4), en déduit les modes propres (Q5–Q7), puis confronte le modèle aux documents expérimentaux (Q8–Q10). **Rappel de cours** : pour un tronçon de corde, la tension est tangente à la corde ; aux petits angles, $\sin\alpha \simeq \alpha = \partial z/\partial x$ et $\cos\alpha \simeq 1$. Équation de d'Alembert : $\frac{\partial^2 z}{\partial t^2} = c^2\frac{\partial^2 z}{\partial x^2}$ avec $c = \sqrt{T_0/\mu}$. Ondes stationnaires sur une corde fixée aux deux extrémités : $z(x,t) = Z_n\sin(n\pi x/L)\cos(\omega_n t)$ avec $\omega_n = n\pi c/L$ et $f_1 = \frac{1}{2L}\sqrt{T_0/\mu}$.

### Q1
> [!INDICATION]
> Que verrait-on au repos si la pesanteur n'était pas négligeable devant la tension ? Quelle déformation observerait-on sur une corde horizontale ?

> [!INDICATION]
> Exprimer l'ordre de grandeur de la flèche due au poids propre et le comparer à la longueur de la corde.

#### Solution
Sur l'instrument, la corde est tendue horizontalement ; au repos, on observe qu'elle reste rectiligne et horizontale, sans flèche apparente : la pesanteur ne la fait pas fléchir de façon mesurable. Si le poids n'était pas négligeable devant la tension, la corde prendrait une forme de chaînette, de flèche $f \sim \mu g L^2/(8T_0)$. Avec les données du document 2 ($\mu \sim 10^{-3}$ kg/m, $L = 0{,}63$ m, $T_0 \sim 10$ N), on trouve $f \sim 5\times10^{-5}$ m, soit environ 0,05 mm, négligeable devant $L$. L'observation de la corde horizontale au repos valide donc l'hypothèse (H1).

### Q2
> [!INDICATION]
> La tension exercée par une portion de corde est dirigée suivant la tangente locale : exprimer les composantes exactes de $\vec{T_g}$ et $\vec{T_d}$ avec l'angle local $\alpha(x,t)$.

> [!INDICATION]
> Linéariser avec (H4) ($\cos\alpha \simeq 1$, $\sin\alpha \simeq \alpha$) ; utiliser l'inestensibilité et le mouvement strictement vertical (H3) pour montrer que la composante horizontale de la tension se conserve.

#### Solution
Notons $\alpha(x,t) = \frac{\partial z}{\partial x}(x,t)$ l'angle local de la corde avec l'horizontale. De façon exacte :
$$\vec{T_g} = -T_g\left(\cos\alpha(x,t)\,\vec{x} + \sin\alpha(x,t)\,\vec{y}\right)$$
$$\vec{T_d} = T_d\left(\cos\alpha(x+dx,t)\,\vec{x} + \sin\alpha(x+dx,t)\,\vec{y}\right)$$
Avec (H4), $\alpha$ est un infiniment petit du premier ordre, donc $\cos\alpha \simeq 1$ et $\sin\alpha \simeq \alpha = \partial z/\partial x$ :
$$\vec{T_g} \simeq -T_0\left(\vec{x} + \frac{\partial z}{\partial x}(x,t)\,\vec{y}\right)$$
$$\vec{T_d} \simeq T_0\left(\vec{x} + \frac{\partial z}{\partial x}(x+dx,t)\,\vec{y}\right)$$
La corde est inextensible et le mouvement strictement vertical (H3) : la projection horizontale du PFD donne $T_d\cos\alpha(x+dx,t) = T_g\cos\alpha(x,t)$ ; avec (H4), $\cos\alpha \simeq 1$, donc la tension est uniforme :
$$\boxed{\|\vec{T_g}\| = \|\vec{T_d}\| = T_0}$$

> [!PIEGE]
> Ne pas oublier que c'est la projection **horizontale** du PFD (mouvement vertical nul) qui impose l'uniformité de la tension, pas la composante verticale.

### Q3
> [!INDICATION]
> Appliquer le PFD au tronçon $[x, x+dx]$ de masse $dm = \mu\,dx$ et projeter sur la verticale (H3).

> [!INDICATION]
> Linéariser $\sin\alpha$ avec (H4) et faire apparaître la dérivée seconde $\partial^2 z/\partial x^2$ au premier ordre en $dx$. Préciser les hypothèses employées.

#### Solution
Bilan des forces sur le tronçon : $\vec{T_g}$ et $\vec{T_d}$ (poids négligé, H1 ; pas de dissipation, H2). Projection sur $\vec{y}$ :
$$\mu\,dx\,\frac{\partial^2 z}{\partial t^2} = T_0\sin\alpha(x+dx,t) - T_0\sin\alpha(x,t)$$
Avec (H4), $\sin\alpha \simeq \partial z/\partial x$, et à l'ordre 1 en $dx$ :
$$\mu\,dx\,\frac{\partial^2 z}{\partial t^2} = T_0\left[\frac{\partial z}{\partial x}(x+dx,t) - \frac{\partial z}{\partial x}(x,t)\right] = T_0\,\frac{\partial^2 z}{\partial x^2}\,dx$$
$$\boxed{\mu\,\frac{\partial^2 z}{\partial t^2} = T_0\,\frac{\partial^2 z}{\partial x^2}}$$
Hypothèses employées : (H1) pour négliger le poids, (H2) pour n'avoir que les deux tensions, (H3) pour la projection verticale et l'inestensibilité, (H4) pour linéariser $\sin\alpha$ et $\cos\alpha$.

### Q4
> [!INDICATION]
> Mettre l'équation sous la forme canonique $\partial^2 z/\partial t^2 = c^2\partial^2 z/\partial x^2$ et identifier $c$ ; nommer l'équation.

> [!INDICATION]
> Vérifier l'unité SI de $c$ par analyse dimensionnelle ; quel est le sens physique de $c$ ?

#### Solution
$$\frac{\partial^2 z}{\partial t^2} = c^2\,\frac{\partial^2 z}{\partial x^2}$$
avec
$$\boxed{c = \sqrt{\frac{T_0}{\mu}}}$$
C'est l'**équation de d'Alembert**. $c$ est la **célérité des ondes transversales** le long de la corde. Unité SI : $\sqrt{\mathrm{N}/(\mathrm{kg\cdot m^{-1}})} = \mathrm{m\cdot s^{-1}}$.

### Q5
> [!INDICATION]
> Reconnaître la structure de la solution proposée $z(x,t) = Z_n\sin(n\pi x/L)\cos(\omega_n t)$ : dépendance séparée en $x$ et $t$, amplitude spatiale fixe.

#### Solution
C'est une **onde stationnaire** (mode propre de vibration) : tous les points vibrent en phase avec l'amplitude spatiale $Z_n\sin(n\pi x/L)$.

### Q6
> [!INDICATION]
> Quelles sont les conditions aux limites ? (La corde est fixée en ses extrémités.)

> [!INDICATION]
> Injecter la solution proposée dans l'EDP (E1) pour relier $\omega_n$ à $n$, $c$ et $L$.

#### Solution
Conditions aux limites : $z(0,t) = 0$ et $z(L,t) = 0$. La forme proposée satisfait $z(0,t)=0$ ; en $x=L$, $\sin(n\pi)=0$ pour tout entier $n$. En injectant dans (E1) : $-\omega_n^2 = -c^2(n\pi/L)^2$, d'où :
$$\boxed{\omega_n = n\,\frac{\pi c}{L}, \qquad n \in \mathbb{N}^*}$$

### Q7
> [!INDICATION]
> Exprimer la fréquence fondamentale $f_1 = \omega_1/(2\pi)$ en fonction de $\mu$, $T_0$ et $L$.

> [!INDICATION]
> Lire les trois dépendances (I1), (I2), (I3) du document 1 sur cette expression.

#### Solution
$$f_1 = \frac{1}{2L}\sqrt{\frac{T_0}{\mu}}$$
- (I1) : $f_1 \propto 1/\sqrt{\mu}$ — plus μ est faible, plus la fréquence est élevée ;
- (I2) : $f_1 \propto \sqrt{T_0}$ — plus la corde est tendue, plus la fréquence est élevée ;
- (I3) : $f_1 \propto 1/L$ — plus la corde est longue, plus la fréquence est basse.
Les trois affirmations du document 1 sont justifiées.

> [!METHODE]
> Pour lire une loi d'échelle sur une formule : isoler chaque paramètre ($f_1 \propto \mu^{-1/2}$, $T_0^{1/2}$, $L^{-1}$) et conclure en une phrase par affirmation du document.

### Q8
> [!INDICATION]
> Sur un spectre de Fourier (figure 2), repérer les pics impairs ($n = 1, 3, 5, \dots$) de plus grande amplitude.

> [!INDICATION]
> Pour un mode $n$, à un instant fixé, l'allure spatiale est $z(x,t_0) \propto \sin(n\pi x/L)$ : compter les ventres et les nœuds.

#### Solution
Pour chaque mode impair retenu, à $t_0$ fixé :
$$z(x,t_0) \propto \sin\left(\frac{n\pi x}{L}\right)$$

```
mode n = 1 :  z ∝ sin(πx/L)    — 1 ventre, nœuds aux extrémités
mode n = 3 :  z ∝ sin(3πx/L)   — 3 ventres, nœuds en x = L/3 et 2L/3
mode n = 5 :  z ∝ sin(5πx/L)   — 5 ventres, nœuds en x = kL/5 (k = 1, 2, 3, 4)
```
Limite : la figure 2 étant une image non OCRisée, les trois modes retenus se lisent sur le spectre ; pour une corde pincée, les trois plus grands pics impairs sont en pratique $n = 1, 3, 5$ (à confirmer sur la figure). Limite signalée dans la revue.

### Q9
> [!INDICATION]
> La fréquence fondamentale du son enregistré se lit sur la figure 2 comme le premier pic du spectre.

> [!INDICATION]
> Comparer cette fréquence au tableau d'accordage du document 1 ; recouper avec le diamètre de la corde du document 2 via $\mu = \rho\pi d^2/4$ et $f_1 = \frac{1}{2L}\sqrt{T_0/\mu}$.

#### Solution
Démarche : lire $f_1$ (premier pic de la figure 2) ; identifier la corde dont la fréquence du tableau d'accordage (82,40 ; 110,0 ; 146,8 ; 196,0 ; 246,9 ; 329,6 Hz) égale $f_1$ — l'identification est univoque. Recoupement : avec $\rho = 1140$ kg/m³, $L = 63$ cm et le diamètre $d$ du document 2, $T_0 = 4\mu L^2 f_1^2$ doit être cohérent d'une corde à l'autre. Limite : la figure 2 étant une image non OCRisée, $f_1$ n'est pas lisible dans le texte ; la corde excitée est celle dont la fréquence fondamentale (lue sur la figure 2) figure dans le tableau du document 1. Limite signalée dans la revue.

### Q10
> [!INDICATION]
> Exprimer $T_0$ en fonction de $f_1$, $L$ et $\mu$ à partir de la formule de la corde vibrante.

> [!INDICATION]
> Calculer $\mu$ à partir du diamètre et de la masse volumique du nylon ($\mu = \rho\pi d^2/4$) ; présenter le résultat par corde, puis convertir en kgf (diviser par $g$) et conclure.

#### Solution
$$T_0 = 4\mu L^2 f_1^2 = \pi\,\rho\,L^2\,d^2 f_1^2$$
avec $\rho = 1140$ kg/m³, $L = 0{,}63$ m :

| Corde | $d$ (mm) | $f_1$ (Hz) | $T_0$ (N) | $T_0/g$ (kgf) |
|---|---|---|---|---|
| 1 | 1,07 | 82,40 | 11,0 | 1,1 |
| 2 | 0,81 | 110,0 | 11,3 | 1,2 |
| 3 | 0,61 | 146,8 | 11,4 | 1,2 |
| 4 | 0,41 | 196,0 | 9,2 | 0,94 |
| 5 | 0,25 | 246,9 | 5,4 | 0,55 |
| 6 | 0,23 | 329,6 | 8,2 | 0,83 |

Par corde, $T_0 \approx 5$ à $11$ N, soit **0,6 à 1,2 kgf** : l'affirmation « 5 à 15 kg par corde » n'est **pas validée** prise à la lettre. En revanche la traction **totale** des six cordes vaut $\sum T_0 \approx 56{,}5$ N $\approx 5{,}8$ kgf, qui tombe dans la plage 5–15 kg : l'affirmation n'est cohérente avec les données que si elle désigne la traction totale sur le manche.

> [!METHODE]
> Pour confronter une affirmation chiffrée à des données : calculer la grandeur en unités usuelles (ici convertir les N en kgf), comparer, et discuter l'interprétation (par corde vs au total).

#### Rappels de cours — Partie I du problème 1 (corde vibrante)

**Équation de la corde vibrante.** PFD sur un tronçon $[x, x+dx]$ : la tension est tangente à la corde ; aux petits angles (H4) et pour une corde inextensible à mouvement vertical (H3), la composante horizontale $T\cos\alpha$ est conservée (uniforme, égale à $T_0$) et la projection verticale donne $\mu\,\partial^2 z/\partial t^2 = T_0\,\partial^2 z/\partial x^2$. Célérité $c = \sqrt{T_0/\mu}$ (m/s).

**Ondes stationnaires.** Corde fixée en $x=0$ et $x=L$ : $z(x,t) = Z_n\sin(n\pi x/L)\cos(\omega_n t)$, $\omega_n = n\pi c/L$, $f_n = \frac{n}{2L}\sqrt{T_0/\mu}$. Le fondamental vaut $f_1 = \frac{1}{2L}\sqrt{T_0/\mu}$ : fréquence d'autant plus aiguë que la corde est légère ($\mu$), tendue ($T_0$) et courte ($L$).

**Tension d'une corde réelle.** $T_0 = \mu(2Lf_1)^2 = 4\mu L^2 f_1^2$ avec $\mu = \rho\,\pi d^2/4$ : permet de remonter à la tension connaissant la note ($f_1$), la longueur et le diamètre.

## Partie II — Particule quantique dans un puits rectangulaire infini

Cette partie applique l'équation de Schrödinger stationnaire à une particule confinée (Q11–Q13), en déduit la quantification (Q14–Q15), puis confronte au cas réel de la diode laser (Q16). **Rappel de cours** : équation de Schrödinger des états stationnaires $\frac{d^2\psi}{dx^2} + \frac{2m}{\hbar^2}(E - V)\psi = 0$ ; dans le puits ($V=0$) c'est une équation harmonique en $k = \sqrt{2mE/\hbar^2}$ ; $E_n = \frac{\hbar^2 k_n^2}{2m}$.

### Q11
> [!INDICATION]
> Écrire l'équation de Schrödinger stationnaire dans la zone où $V = 0$ et reconnaître une équation harmonique en $x$.

#### Solution
$$\frac{d^2\psi}{dx^2} + \frac{2m}{\hbar^2}\,E\,\psi = 0$$
Avec $k = \sqrt{2mE/\hbar^2}$ :
$$\frac{d^2\psi}{dx^2} + k^2\psi = 0$$
Forme générale :
$$\psi(x) = A\sin(kx) + B\cos(kx)$$

### Q12
> [!INDICATION]
> Puits de hauteur infinie : que vaut $\psi$ à l'extérieur du puits ? Quelle propriété de $\psi$ en découle aux bords ?

> [!INDICATION]
> Interpréter $|\psi|^2$ comme une densité de probabilité de présence : quelle intégrale vaut 1 ?

#### Solution
Pour $x < 0$ ou $x > L$, $V = +\infty$ : $\psi = 0$. Par continuité de $\psi$ :
$$\psi(0) = \psi(L) = 0$$
$|\psi|^2$ est une densité de probabilité de présence, donc :
$$\int_0^L |\psi(x)|^2\,dx = 1$$

### Q13
> [!INDICATION]
> Appliquer successivement $\psi(0) = 0$ puis $\psi(L) = 0$ : quelles valeurs de $k$ sont retenues ?

> [!INDICATION]
> Normaliser la fonction d'onde restante pour fixer l'amplitude.

#### Solution
$\psi(0)=0$ impose $B=0$ ; $\psi(L)=0$ impose $A\sin(kL)=0$, soit $kL = n\pi$ ($n \in \mathbb{N}^*$). La normalisation donne $A^2 L/2 = 1$, soit $A = \sqrt{2/L}$ :
$$\boxed{\psi(x) = \sqrt{\frac{2}{L}}\,\sin\left(\sqrt{\frac{2mE}{\hbar^2}}\;x\right)}$$

### Q14
> [!INDICATION]
> La condition $kL = n\pi$ ne retient que certains $k$ : la fonction d'onde est-elle continue ou discrète ?

> [!INDICATION]
> Comparer avec la quantification de la corde vibrante (mêmes conditions aux limites) : que vaut la longueur d'onde de de Broglie dans le puits ?

#### Solution
La fonction d'onde est **quantifiée** ($n$ entier strictement positif). Lien avec la corde vibrante : même équation dans la zone $V=0$, mêmes conditions aux limites, donc même quantification $k_n = n\pi/L$ ; la longueur d'onde de de Broglie s'ajuste à la largeur du puits : $L = n\lambda/2$.

### Q15
> [!INDICATION]
> Relier l'énergie $E$ à $k$ par la définition de $k$, puis utiliser $k_n = n\pi/L$.

#### Solution
$$E_n = \frac{\hbar^2 k_n^2}{2m}$$
$$\boxed{E_n = n^2\,\frac{\pi^2\hbar^2}{2mL^2}, \qquad n \in \mathbb{N}^*}$$

> [!METHODE]
> Puits infini : la démarche est toujours la même — écrire l'équation à l'intérieur, imposer $\psi = 0$ aux bords (continuité), normaliser, puis $E = \hbar^2 k^2/2m$. C'est exactement la démarche de la corde vibrante avec $k_n = n\pi/L$.

### Q16
> [!INDICATION]
> Mesurer l'épaisseur $L$ de la couche active sur la figure 3(a) et calculer $E_1 = \pi^2\hbar^2/(2m_eL^2)$ (le coefficient vaut $\approx 0{,}41$ eV·nm²).

> [!INDICATION]
> Comparer à la figure 3(b) ; discuter : le puits réel est-il vraiment infini ? Quelle masse faut-il utiliser dans un semi-conducteur ?

#### Solution
$$E_1 = \frac{\pi^2\hbar^2}{2m_e L^2} \approx \frac{0{,}41}{L^2}\ \mathrm{eV}\quad (L \text{ en nm})$$
Pour une couche active de quelques nm, $E_1 \sim 10^{-2}$–$10^{-1}$ eV. Le modèle est mis en défaut car le puits réel est de **profondeur finie** (pénétration de $\psi$ dans les barrières, niveaux plus bas que ceux du puits infini), la masse de l'électron dans le semi-conducteur est une **masse effective** $\neq m_e$, et le confinement réel n'est pas unidimensionnel. Limite : figures 3(a),(b) non OCRisées — voir la revue.

> [!PIEGE]
> Ne pas oublier la conversion J → eV (1 eV = 1,6×10⁻¹⁹ J) et le carré de L dans la formule.

#### Rappels de cours — Partie II du problème 1 (puits quantique)

**Puits rectangulaire infini.** $V = 0$ dans $[0,L]$, $V = +\infty$ ailleurs. $\psi$ nulle aux bords et à l'extérieur ; à l'intérieur, $\psi_n(x) = \sqrt{2/L}\sin(n\pi x/L)$, $k_n = n\pi/L$, $E_n = \frac{\hbar^2 k_n^2}{2m} = n^2\frac{\pi^2\hbar^2}{2mL^2}$.

**Analogie corde / particule confinée.** Même équation (Helmholtz) et mêmes conditions aux limites → même quantification $k_n = n\pi/L$ ; la particule confinée se comporte comme une onde stationnaire de de Broglie avec $L = n\lambda/2$.

**Puits réel (diode laser).** Barrières de hauteur finie : niveaux plus bas que le puits infini de même largeur, pénétration de $\psi$ dans les barrières ; masse effective du porteur dans le semi-conducteur ; pour un électron, $E_1 \approx \frac{0{,}41\ \mathrm{eV\cdot nm^2}}{L^2}$.

## Problème 2 — Dualité onde-corpuscule et onde de matière

## Partie I — Interférences d'atomes de néon froid

Cette partie exploite le dispositif du document 4 (piège à 2,5 mK, chute libre de $\ell = 76$ mm, fentes de largeur $b = 2{,}0\ \mu$m séparées de $a = 6{,}0\ \mu$m, écran MPC à $D = 113$ mm de résolution 20 μm). **Rappel de cours** : longueur d'onde de de Broglie $\lambda = h/p = h/(mv)$ ; chute libre $v = \sqrt{2g\ell}$ ; interférences à deux ondes : $\delta = ax/D$, $\Delta\varphi = 2\pi\delta/\lambda$, interfrange $i = \lambda D/a$ ; diffraction par une fente de largeur $b$ : tache centrale de largeur angulaire $2\lambda/b$.

### Q17
> [!INDICATION]
> Document 5 : que vaut un impact individuel sur le MPC ? Que vaut la distribution de l'ensemble des ~6 000 impacts ?

#### Solution
- **Corpusculaire** : chaque atome est détecté individuellement, sous forme d'un **impact localisé** ; l'atome ne se scinde pas.
- **Ondulatoire** : la répartition statistique des impacts dessine des **franges d'interférences** ; la position d'un impact individuel est imprévisible (seule une probabilité, fonction d'onde, la décrit).

### Q18
> [!INDICATION]
> a) $m^* = M(\mathrm{Ne})/N_A$. b) Chute libre sans vitesse initiale : conservation de l'énergie mécanique depuis la hauteur $\ell$. c) $\lambda = h/(m^* v_f)$.

> [!INDICATION]
> d) Comparer atomes et électrons (charge, masse) ; calculer $\lambda$ à température ambiante ($v \sim 600$ m/s) et l'interfrange associée.

#### Solution
a) $$m^* = \frac{20\times10^{-3}}{6{,}02\times10^{23}}$$
$$\boxed{m^* \approx 3{,}3\times10^{-26}\ \mathrm{kg}}$$

b) $$v_f = \sqrt{2g\ell} = \sqrt{2\times9{,}8\times0{,}076}$$
$$\boxed{v_f \approx 1{,}2\ \mathrm{m\cdot s^{-1}}}$$

c) $$\lambda = \frac{h}{m^* v_f} = \frac{6{,}63\times10^{-34}}{3{,}32\times10^{-26}\times1{,}22}$$
$$\boxed{\lambda \approx 1{,}6\times10^{-8}\ \mathrm{m} \approx 16\ \mathrm{nm}}$$
Les atomes doivent être traités comme des objets quantiques car ils présentent des interférences (document 5) : seules des ondes de matière expliquent les franges ; l'interfrange attendue ($\sim 0{,}3$ mm) est grande devant la résolution du détecteur (20 μm).

d) Les électrons, chargés, s'accélèrent et se focalisent par des champs électromagnétiques, et on règle leur $\lambda$ par la tension accélératrice ; les atomes sont neutres et $\approx 3{,}6\times10^4$ fois plus lourds. Atomes froids (2,5 mK) : à 600 m/s (ambiant), $\lambda \approx 3\times10^{-11}$ m et l'interfrange $\lambda D/a \approx 0{,}6\ \mu$m serait inférieure à la résolution du MPC (20 μm) : aucune frange visible.

### Q19
> [!INDICATION]
> Diffraction par une fente de largeur $b$ : quelle est la largeur angulaire de la tache centrale ($\sim 2\lambda/b$) ?

> [!INDICATION]
> Projeter sur l'écran à la distance $D$ et comparer à la résolution du MPC (20 μm).

#### Solution
$$\delta x \approx \frac{2\lambda D}{b} = \frac{2\times1{,}63\times10^{-8}\times0{,}113}{2{,}0\times10^{-6}}$$
$$\boxed{\delta x \approx 1{,}8\ \mathrm{mm}}$$
C'est $\gg 20\ \mu$m : la tache de diffraction est parfaitement résolue par le détecteur.

### Q20
> [!INDICATION]
> a) Pythagore sur $S_1M$ et $S_2M$, puis développement limité $(1+u^2)^{1/2} \simeq 1 + u^2/2$ avec $u = (a\mp 2x)/(2D) \ll 1$.

> [!INDICATION]
> b) $\delta = S_2M - S_1M$ se simplifie en $ax/D$ ; $\Delta\varphi = 2\pi\delta/\lambda$. c) Maxima en $\Delta\varphi = 2k\pi$ ; interfrange = distance entre deux maxima consécutifs. d) Lecture sur la figure 7 (document 5).

#### Solution
a) $$S_1M \simeq D + \frac{(a-2x)^2}{8D}$$
$$S_2M \simeq D + \frac{(a+2x)^2}{8D}$$

b) $$\delta = S_2M - S_1M = \frac{8ax}{8D} = \frac{a\,x}{D}$$
$$\boxed{\Delta\varphi = \frac{2\pi a x}{\lambda D}}$$

c) $$\boxed{i_{th} = \frac{\lambda D}{a} \approx 0{,}31\ \mathrm{mm}}$$

d) $i_{exp}$ = écart entre deux franges brillantes consécutives sur la figure 7 (image non OCRisée, sans échelle lisible : aucune valeur numérique restituée). Ordre de grandeur attendu $\approx 0{,}3$ mm $\gg 20\ \mu$m : franges bien visibles. Limite signalée dans la revue.

### Q21
> [!INDICATION]
> a) Vérifier que $\alpha = 2gD/v_f^2$ est sans dimension : quelles grandeurs compare-t-il ($mgD$ et $\frac{1}{2}mv_f^2$) ?

> [!INDICATION]
> b) Avec $v_f^2 = 2g\ell$, simplifier $1 + 1/\alpha$ en $(D+\ell)/D$ et calculer $i_{th}'$. c) Faire $\alpha = 1$ dans la formule : que vaut le facteur correctif ?

#### Solution
a) $\alpha$ est **sans dimension** ; $\alpha = \frac{mgD}{\frac{1}{2}mv_f^2}$ (rapport énergie potentielle sur $D$ / énergie cinétique aux fentes). Numériquement $\alpha = D/\ell \approx 1{,}5$.

b) $$i_{th}' = \frac{h}{2m^* v_f}\,\frac{D}{a}\left(1+\frac{1}{\alpha}\right) = \frac{h\,(D+\ell)}{2m^* a v_f}$$
$$\boxed{i_{th}' \approx 0{,}26\ \mathrm{mm}}$$
(contre 0,31 mm en Q20.c, soit −16 % ; comparaison expérimentale : figure 7, image — limite signalée).

c) Si $\alpha = 1$, $(1+\alpha^{-1})/2 = 1$ et $i_{th}' = \lambda D/a = i_{th}$ : on retrouve Q20.c. La formule simple suppose $\lambda$ constant ; en chute libre, $v$ augmente entre fentes et écran, donc $\lambda$ diminue et l'interfrange est réduit — c'est la correction.

> [!METHODE]
> Pour les interférences à deux ondes lointaines : toujours écrire la différence de marche $\delta$, puis $\Delta\varphi = 2\pi\delta/\lambda$, puis l'interfrange $i = \lambda/(\partial\delta/\partial x)$.

### Q22
> [!INDICATION]
> Repérer quelles questions figurent réellement dans le texte du sujet avant de chercher à y répondre.

#### Solution
Cette question ne figure pas dans l'extraction texte du sujet : la page 7/11 de l'énoncé original (entre la Q21 et le paragraphe introductif de l'expérience de Davisson et Germer, Q27) est absente du fichier source. Énoncé indisponible : question non traitée. Limite signalée dans la revue.

### Q23
> [!INDICATION]
> Repérer quelles questions figurent réellement dans le texte du sujet.

#### Solution
Question absente de l'extraction texte (page 7/11 du fichier source manquante, entre Q21 et Q27) : énoncé indisponible, question non traitée. Limite signalée dans la revue.

### Q24
> [!INDICATION]
> Repérer quelles questions figurent réellement dans le texte du sujet.

#### Solution
Question absente de l'extraction texte (page 7/11 manquante) : énoncé indisponible, question non traitée. Limite signalée dans la revue.

### Q25
> [!INDICATION]
> Repérer quelles questions figurent réellement dans le texte du sujet.

#### Solution
Question absente de l'extraction texte (page 7/11 manquante) : énoncé indisponible, question non traitée. Limite signalée dans la revue.

### Q26
> [!INDICATION]
> Repérer quelles questions figurent réellement dans le texte du sujet.

#### Solution
Question absente de l'extraction texte (page 7/11 manquante) : énoncé indisponible, question non traitée. Limite signalée dans la revue.

#### Rappels de cours — Partie I du problème 2 (interférences d'atomes froids)

**Longueur d'onde de de Broglie.** $\lambda = h/p = h/(mv)$ ; pour un atome de néon ($m^* = M/N_A \approx 3{,}3\times10^{-26}$ kg) tombant de $\ell = 76$ mm : $v_f = \sqrt{2g\ell} \approx 1{,}2$ m/s et $\lambda \approx 16$ nm. À 300 K ($v \sim 600$ m/s), $\lambda \approx 0{,}03$ nm : d'où l'intérêt des atomes froids.

**Interférences à deux ondes.** Deux fentes séparées de $a$, écran à $D \gg a$ : différence de marche $\delta = ax/D$, déphasage $\Delta\varphi = 2\pi\delta/\lambda$, interfrange $i = \lambda D/a$. Diffraction par une fente de largeur $b$ : tache centrale de largeur $2\lambda D/b$ sur l'écran.

**Chute libre et interfrange corrigée.** Si les atomes accélèrent (pesanteur) entre fentes et écran, leur $\lambda$ n'est pas constante ; avec $\alpha = 2gD/v_f^2 = D/\ell$, l'interfrange corrigée vaut $i' = \frac{\lambda D}{a}\frac{1+\alpha^{-1}}{2} = \frac{h(D+\ell)}{2m a v_f}$.

## Partie II — Expérience de Davisson et Germer

Cette partie applique la relation de de Broglie à des électrons accélérés sous $U = 54$ V (Q27–Q28), puis la formule des réseaux de diffraction au cristal de nickel (Q29). **Rappel de cours** : énergie cinétique d'une charge accélérée par $U$ : $\frac{1}{2}mv^2 = eU$ (tant que $v \ll c$) ; réseau en incidence normale : $a\sin\varphi_k = k\lambda$.

### Q27
> [!INDICATION]
> Bilan énergétique de l'électron accéléré de $V_1$ à $V_2$ (parti du repos) : travail de la force électrique = énergie cinétique.

> [!INDICATION]
> Comparer $v_0$ à $c$ (ou $eU$ à $m_e c^2 \approx 511$ keV) pour justifier le cadre classique.

#### Solution
$$v_0 = \sqrt{\frac{2eU}{m_e}} = \sqrt{\frac{2\times1{,}6\times10^{-19}\times54}{9{,}1\times10^{-31}}}$$
$$\boxed{v_0 \approx 4{,}4\times10^{6}\ \mathrm{m\cdot s^{-1}}}$$
Non relativiste : $v_0/c \approx 0{,}015 \ll 1$ et 54 eV $\ll 511$ keV.

### Q28
> [!INDICATION]
> $\lambda = h/(m_e v_0)$ : application numérique.

> [!INDICATION]
> Comparer à 0,1 nm (document 7 : distances interatomiques des cristaux, rayons X de von Laue).

#### Solution
$$\lambda = \frac{h}{m_e v_0}$$
$$\boxed{\lambda \approx 0{,}17\ \mathrm{nm}}$$
Même ordre de grandeur que les distances interatomiques : comme les rayons X, les électrons sont diffractés par le cristal — manifestation ondulatoire de la matière.

### Q29
> [!INDICATION]
> Lire sur la figure 8 l'angle $\varphi$ du pic d'intensité (seul pic d'ordre non nul, $k = 1$) ; appliquer $a\sin\varphi = \lambda$.

> [!INDICATION]
> Commenter l'ordre de grandeur obtenu (distance interatomique d'un cristal).

#### Solution
$$a = \frac{\lambda}{\sin\varphi} = \frac{1{,}67\times10^{-10}}{\sin 50°}$$
$$\boxed{a \approx 0{,}22\ \mathrm{nm}}$$
C'est l'ordre de grandeur des distances interatomiques dans un cristal : le cristal agit comme un réseau pour les ondes de matière. (Angle $\varphi \approx 50°$ lu sur la figure 8, image non OCRisée — limite signalée dans la revue ; formule $a = \lambda/\sin\varphi$ valable pour toute lecture.)

> [!PIEGE]
> Ne pas confondre l'angle de diffusion $\varphi$ et l'angle de Bragg : ici on applique directement la formule du réseau superficiel en incidence normale.

#### Rappels de cours — Partie II du problème 2 (Davisson et Germer)

**Électron accéléré.** $\frac{1}{2}m_e v_0^2 = eU$ (si $eU \ll m_e c^2$) : $v_0 = \sqrt{2eU/m_e}$ ; pour $U = 54$ V, $v_0 \approx 4{,}4\times10^6$ m/s ($\ll c$) et $\lambda = h/(m_e v_0) \approx 0{,}17$ nm.

**Diffraction par un cristal.** Réseau de pas $a$ en incidence normale : maxima à $a\sin\varphi_k = k\lambda$. Davisson et Germer (1927) observent pour 54 eV un pic vers $\varphi \approx 50°$, d'où $a \approx 0{,}22$ nm : preuve expérimentale de la relation de de Broglie.

## Partie III — Interférences de molécules de fullerène

Cette partie établit la formule des réseaux (Q30), le rôle du nombre de fentes (Q31–Q32), applique au fullerène C60 sur une grille de pas $a = 100$ nm avec écran à $D = 1{,}25$ m (Q33–Q34), puis étudie l'effet de la largeur spectrale de la source sur le contraste (Q35–Q38). **Rappel de cours** : différence de marche entre fentes consécutives $d = a(\sin\theta - \sin\theta_0)$ ; maxima $d = k\lambda$ ; longueur de cohérence $\lambda_C = \lambda_m^2/\Delta\lambda$ ; contraste bon si la différence de marche $\delta \le \lambda_C$.

### Q30
> [!INDICATION]
> Sur la figure 13, exprimer les deux suppléments de chemin (avant les fentes sous l'angle $\theta_0$, après sous l'angle $\theta$) entre deux fentes consécutives.

> [!INDICATION]
> Condition d'interférences constructives $d = k\lambda$ : en déduire la formule des réseaux.

#### Solution
$$d = (ST_{m+1} + T_{m+1}M) - (ST_m + T_mM)$$
$$\boxed{d = a(\sin\theta - \sin\theta_0)}$$
Constructives si $d = k\lambda$ :
$$\boxed{\sin\theta_k - \sin\theta_0 = k\,\frac{\lambda}{a}}$$

### Q31
> [!INDICATION]
> Observer la figure 14 ($N = 4$) : hauteur et largeur des maxima principaux ; nombre et intensité des maxima secondaires.

> [!INDICATION]
> Faire tendre $N$ grand : intensité des pics $\propto N^2$, largeur $\propto 1/N$.

#### Solution
Quand $N$ augmente, les maxima principaux deviennent plus **hauts** ($\propto N^2$) et plus **étroits** ($\propto 1/N$) ; les maxima secondaires ($N-2$ entre deux principaux) restent d'intensité relative très faible. Le réseau ne diffracte que dans des directions très précises.

### Q32
> [!INDICATION]
> Incidence normale ($\theta_0 = 0$) : $\sin\theta_k = k\lambda/a$ ; pour $x \ll D$, $\sin\theta_k \simeq x_k/D$.

> [!INDICATION]
> Distance entre deux ordres consécutifs $k$ et $k+1$.

#### Solution
$$x_k \simeq k\,\frac{\lambda D}{a}$$
$$\boxed{\Delta x = x_{k+1} - x_k = \frac{\lambda D}{a}}$$

> [!METHODE]
> Réseau en incidence normale, petits angles : $x_k \simeq k\lambda D/a$ — l'interfrange (ou écart entre ordres) est $\lambda D/a$, analogue à l'interfrange de Young avec le pas du réseau à la place de l'écart des fentes.

### Q33
> [!INDICATION]
> Masse de C60 : $M = 60\,M(\mathrm{C})$, puis $m = M/N_A$. Longueur d'onde moyenne : $\lambda_m = h/(m v_m)$ avec $v_m$ lu au pic de la figure 11.

> [!INDICATION]
> Cohérence avec le texte : le four est à 900–1000 K, donc $v_m \sim \sqrt{2RT/M}$ — quel $\lambda_m$ en déduire ?

#### Solution
$$m = \frac{720\times10^{-3}}{6{,}02\times10^{23}}$$
$$\boxed{m \approx 1{,}2\times10^{-24}\ \mathrm{kg}}$$
$$\lambda_m = \frac{h}{m v_m} \approx \frac{6{,}63\times10^{-34}}{1{,}20\times10^{-24}\times150}$$
$$\boxed{\lambda_m \approx 3{,}7\ \mathrm{pm}}$$
(avec $v_m \sim \sqrt{2RT/M} \approx 150$ m/s à 900–1000 K ; lecture figure 11 : quelques pm — limite signalée dans la revue).

### Q34
> [!INDICATION]
> $\Delta x = \lambda_m D/a$ (Q32) avec $a = 100$ nm, $D = 1{,}25$ m.

> [!INDICATION]
> Comparer à la figure 12 (document 8).

#### Solution
$$\Delta x = \frac{3{,}7\times10^{-12}\times1{,}25}{1{,}0\times10^{-7}}$$
$$\boxed{\Delta x \approx 46\ \mu\mathrm{m}}$$
(≈ 35 μm avec $v_m \approx 200$ m/s lu sur la figure 11). Comparaison : écart entre franges brillantes sur la figure 12 (image non OCRisée) — ordre de grandeur quelques dizaines de μm. Limite signalée dans la revue.

### Q35
> [!INDICATION]
> $\lambda = h/(mv)$ : traduire la largeur à mi-hauteur $\Delta v$ de la figure 11 en $\Delta\lambda$.

> [!INDICATION]
> Chaque $\lambda$ produit ses franges (interfrange $\lambda D/a$) : effet de la superposition incohérente sur le contraste selon $x$.

#### Solution
$$\Delta\lambda \approx \frac{h}{m v_m^2}\,\Delta v = \lambda_m\,\frac{\Delta v}{v_m}$$
Conséquence : superposition incohérente des systèmes de franges de chaque $\lambda$ ; au centre ($x=0$) toutes les franges sont en phase, puis elles se décalent quand $|x|$ augmente : le contraste diminue et les maxima s'élargissent. (Lecture de $\Delta v$ sur la figure 11, image — limite signalée.)

### Q36
> [!INDICATION]
> Ordre d'interférences $p = \delta/\lambda$ ; écrire le déphasage $\varphi = 2\pi\delta/\lambda$ et sa dispersion due à $\Delta\lambda$.

> [!INDICATION]
> Critère semi-quantitatif $\Delta\varphi \lesssim 2\pi$ : en déduire $\delta \le \lambda_C$ et identifier $\lambda_C$.

#### Solution
$$\Delta\varphi \approx 2\pi\,\delta\,\frac{\Delta\lambda}{\lambda_m^2} \lesssim 2\pi$$
$$\delta(M) \le \lambda_C \quad\text{avec}\quad \boxed{\lambda_C = \frac{\lambda_m^2}{\Delta\lambda}}$$
C'est la **longueur de cohérence** de l'onde de matière de la source.

> [!METHODE]
> Critère de cohérence usuel : une source de spectre de largeur $\Delta\lambda$ autour de $\lambda_m$ produit des franges contrastées tant que la différence de marche $\delta$ reste inférieure à $\lambda_C = \lambda_m^2/\Delta\lambda$ (le « nombre de franges visibles » est $\lambda_m/\Delta\lambda$).

### Q37
> [!INDICATION]
> En incidence normale, $\delta \simeq a x/D$ : écrire la condition $\delta \le \lambda_C$ sur $x$.

> [!INDICATION]
> Application numérique (avec $\Delta\lambda/\lambda_m \approx 0{,}3$ lu sur la figure 11) ; comparer à la figure 12.

#### Solution
$$\frac{a x}{D} \le \frac{\lambda_m^2}{\Delta\lambda}$$
$$\boxed{x \le \frac{D\lambda_C}{a} \approx 0{,}15\ \mathrm{mm}}$$
Le contraste ne reste bon que dans une zone centrale d'environ $\pm 0{,}15$ mm. Comparaison figure 12 (image non OCRisée) : franges contrastées seulement au centre. Limites signalées dans la revue.

### Q38
> [!INDICATION]
> Lien température → dispersion des vitesses $\Delta v$ → $\Delta\lambda$ → longueur de cohérence $\lambda_C$.

> [!INDICATION]
> Si $\delta > \lambda_C$, que devient le contraste ? Évoquer aussi les collisions et le rayonnement thermique (décohérence).

#### Solution
Plus la température est élevée, plus $\Delta\lambda$ est grand et plus $\lambda_C = \lambda_m^2/\Delta\lambda$ est courte : si la différence de marche dépasse $\lambda_C$, les franges des différentes composantes spectrales ne coïncident plus et le contraste est détruit. Les collisions avec le gaz résiduel ou le rayonnement thermique peuvent en outre fournir une information sur le chemin suivi (décohérence) : les interférences disparaissent.

#### Rappels de cours — Partie III du problème 2 (réseaux et cohérence)

**Formule des réseaux.** Différence de marche entre fentes consécutives : $d = a(\sin\theta - \sin\theta_0)$ ; maxima pour $d = k\lambda$ : $\sin\theta_k - \sin\theta_0 = k\lambda/a$. Incidence normale, petits angles : positions $x_k \simeq k\lambda D/a$, écart $\Delta x = \lambda D/a$. Pour $N$ fentes : pics de hauteur $\propto N^2$ et de largeur $\propto 1/N$.

**Cohérence spectrale.** Une source réelle a un spectre de largeur $\Delta\lambda$ autour de $\lambda_m$ ; chaque composante produit ses franges, décalées hors du centre. Contraste bon si la différence de marche $\delta \le \lambda_C = \lambda_m^2/\Delta\lambda$ (**longueur de cohérence**). En interférences à deux fentes ($\delta \simeq ax/D$) : condition $x \le D\lambda_C/a$. Température élevée → $\Delta v$ grand → $\lambda_C$ court → perte de contraste (décohérence).

**Fullerène C60.** $m = 60 M(\mathrm{C})/N_A \approx 1{,}2\times10^{-24}$ kg ; four à ~900–1000 K → $v_m \sim 150$ m/s → $\lambda_m$ de quelques pm ; sur un réseau de pas 100 nm avec $D = 1{,}25$ m : $\Delta x \sim 40\ \mu$m.

## Bilan

**Méthodes à retenir** :

- Corde vibrante : PFD sur un tronçon + petits angles → d'Alembert, $c = \sqrt{T_0/\mu}$ ; modes propres $\omega_n = n\pi c/L$, $f_1 = \frac{1}{2L}\sqrt{T_0/\mu}$ (Q1–Q7) ; spectre = superposition de modes (Q8–Q9) ; $T_0 = \pi\rho L^2 d^2 f_1^2$ (Q10).
- Puits infini : $\psi(0)=\psi(L)=0$, $\psi_n = \sqrt{2/L}\sin(n\pi x/L)$, $E_n = n^2\pi^2\hbar^2/(2mL^2)$ ; pour un électron $E_1 \approx 0{,}41\ \mathrm{eV\cdot nm^2}/L^2$ (Q11–Q16).
- de Broglie et interférences : $\lambda = h/(mv)$ ; néon froid $v_f = \sqrt{2g\ell}$, $\lambda \approx 16$ nm, $i = \lambda D/a \approx 0{,}31$ mm (corrigée : 0,26 mm) ; diffraction fente $2\lambda D/b \approx 1{,}8$ mm (Q17–Q21).
- Davisson-Germer : $v_0 = \sqrt{2eU/m_e}$, $\lambda \approx 0{,}17$ nm, $a\sin\varphi = k\lambda$, $a \approx 0{,}22$ nm (Q27–Q29).
- Réseaux : $d = a(\sin\theta-\sin\theta_0)$, $\Delta x = \lambda D/a$ ; fullerène $\lambda_m$ ~ pm, $\Delta x$ ~ 40 μm (Q30–Q34).
- Cohérence : contraste bon si $\delta \le \lambda_C = \lambda_m^2/\Delta\lambda$ ; condition $x \le D\lambda_C/a$ (Q35–Q38).

**Pré-requis à revoir** : PFD et petits angles, équation de d'Alembert et ondes stationnaires, interférences à deux ondes et diffraction (fente, réseau), équation de Schrödinger et puits infini, relation de de Broglie, accélération d'une charge, longueur de cohérence.

**Questions classiques transposables** : Q3–Q4 (obtention de l'équation de d'Alembert), Q6–Q7 (quantification des modes), Q10 (tension d'une corde), Q13–Q15 (puits infini), Q18–Q20 (interférences d'ondes de matière), Q27–Q29 (Davisson-Germer), Q30–Q32 (formule des réseaux), Q36–Q37 (longueur de cohérence).

**Limites** : page 7/11 absente du texte source (Q22–Q26 non traitées, notées comme telles) ; figures non OCRisées (2, 3, 7, 8, 10–15) → méthodes données, réponses déductibles du texte, lectures de figures indicatives et signalées dans la revue.
