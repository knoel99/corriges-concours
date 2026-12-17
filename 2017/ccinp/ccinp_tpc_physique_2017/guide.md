# CCINP TPC — Physique 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/513de5ba70f5d1d9fbb70b2b2424b5500cb88483#diff-89467ffad4280d3cebe360bb84ce9fe755df480b449a073dd81b22c9b3b71431) |

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière TPC, session 2017 (mercredi 3 mai, 8 h – 12 h, **durée 4 h**, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants** à questions (Q1 à Q38) :

- **Problème 1 — De la guitare à la diode laser** : Partie I (Q1–Q10), corde de guitare vibrante modélisée (équation de d'Alembert, ondes stationnaires, fréquences propres), puis confrontée aux documents (spectre de Fourier, accordage, tensions des cordes) ; Partie II (Q11–Q16), particule quantique dans un puits rectangulaire infini, appliquée à la zone active d'une diode laser.
- **Problème 2 — Dualité onde-corpuscule et onde de matière** : Partie I (Q17–Q21), interférences d'atomes de néon froids par des fentes de Young (chute libre) ; Partie II (Q22–Q29), expérience de Davisson et Germer (champ électrostatique du canon à électrons, puis diffraction d'électrons accélérés sous 54 V par un cristal de nickel) ; Partie III (Q30–Q38), interférences de molécules de fullerène C60 sur un réseau de fentes (formule des réseaux, cohérence spectrale).

**Notions du programme mobilisées** : mécanique du point (PFD) et ondes mécaniques à une dimension (équation de d'Alembert, ondes stationnaires, interférences à deux ondes, diffraction par une fente et par un réseau), mécanique quantique (équation de Schrödinger, puits infini, longueur d'onde de de Broglie), électrostatique (symétries, théorème de Gauss, condensateur plan), cohérence d'une source réelle (longueur de cohérence).

**Difficulté et gestion du temps** : 4 h pour deux problèmes, soit environ 2 h par problème. Les questions de cours pures (Q4–Q7, Q11–Q15, Q27–Q28, Q30, Q32) rapportent vite des points : les faire d'abord. Les applications numériques directes (Q10, Q18, Q19, Q20.c, Q21.b, Q33–Q34, Q37) suivent. Ne pas bloquer sur les lectures de figures (Q8, Q9, Q16, Q20.d, Q29, Q33–Q37) : la méthode suffit. **Questions abordables à ne pas manquer** : Q1–Q7 (corde), Q11–Q15 (puits), Q18–Q20 (néon), Q27–Q28 (électrons), Q30–Q32 (réseau), Q36 (cohérence).

**Déroulé conseillé** : commencer par le problème 1, partie I (Q1–Q7, ~45 min), enchaîner sur la partie II (Q11–Q15, ~30 min) qui ne dépend que du cours, puis Q8–Q10 (documents, ~30 min). Problème 2 : Q17–Q21 (~45 min, calculs guidés par le document 4), Q22–Q29 (~40 min, électrostatique de cours puis de Broglie), Q30–Q38 (~35 min, la partie III enchaîne naturellement : formule des réseaux puis cohérence). Garder 15 min de relecture (unités, chiffres significatifs, encadrement des résultats).

**Lectures de figures** : plusieurs réponses reposent sur une lecture graphique des documents (spectre de la figure 2, échelle de la figure 3(a), franges de la figure 7, courbes des figures 11 et 12). Ces lectures sont faites à l'œil : les valeurs qui en découlent sont des ordres de grandeur, donnés avec deux chiffres significatifs au plus.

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
> Linéariser avec (H4) ($\cos\alpha \simeq 1$, $\sin\alpha \simeq \alpha$) ; utiliser le mouvement strictement vertical (H3) pour montrer que la composante horizontale de la tension se conserve.

#### Solution
Notons $\alpha(x,t)$ l'angle local de la corde avec l'horizontale ($\tan\alpha = \partial z/\partial x$), $T_g$ et $T_d$ les normes des tensions, $\vec{u}_x$ et $\vec{u}_z$ les vecteurs unitaires horizontal et vertical. De façon exacte :
$$\vec{T_g} = -T_g\left(\cos\alpha(x,t)\,\vec{u}_x + \sin\alpha(x,t)\,\vec{u}_z\right)$$
$$\vec{T_d} = T_d\left(\cos\alpha(x+dx,t)\,\vec{u}_x + \sin\alpha(x+dx,t)\,\vec{u}_z\right)$$
Le mouvement étant strictement vertical (H3), la projection horizontale du PFD donne $T_d\cos\alpha(x+dx,t) = T_g\cos\alpha(x,t)$ : la composante horizontale $T\cos\alpha$ est uniforme et vaut $T_0$, sa valeur au repos. Avec (H4), $\cos\alpha \simeq 1$ et $\sin\alpha \simeq \alpha$ à l'ordre 1 :
$$\vec{T_g} \simeq -T_0\left(\vec{u}_x + \alpha(x,t)\,\vec{u}_z\right)$$
$$\vec{T_d} \simeq T_0\left(\vec{u}_x + \alpha(x+dx,t)\,\vec{u}_z\right)$$
et, la norme valant $T_0/\cos\alpha \simeq T_0$ à cet ordre :
$$\boxed{\|\vec{T_g}\| = \|\vec{T_d}\| = T_0}$$

> [!PIEGE]
> Ne pas oublier que c'est la projection **horizontale** du PFD (mouvement vertical nul) qui impose l'uniformité de la tension, pas la composante verticale.

### Q3
> [!INDICATION]
> Appliquer le PFD au tronçon $[x, x+dx]$ de masse $dm = \mu\,dx$ et projeter sur la verticale (H3).

> [!INDICATION]
> Linéariser $\sin\alpha$ avec (H4) et faire apparaître $\partial\alpha/\partial x$ au premier ordre en $dx$ (le passage à $\partial^2 z/\partial x^2$ est l'objet de Q4). Préciser les hypothèses employées.

#### Solution
Bilan des forces sur le tronçon : $\vec{T_g}$ et $\vec{T_d}$ (poids négligé, H1 ; pas de dissipation, H2). Projection sur $\vec{u}_z$ :
$$\mu\,dx\,\frac{\partial^2 z}{\partial t^2} = T_0\,\alpha(x+dx,t) - T_0\,\alpha(x,t)$$
À l'ordre 1 en $dx$, $\alpha(x+dx,t) - \alpha(x,t) = \frac{\partial\alpha}{\partial x}\,dx$ :
$$\boxed{\mu\,\frac{\partial^2 z}{\partial t^2} = T_0\,\frac{\partial\alpha(x,t)}{\partial x}}$$
Hypothèses employées : (H1) pour négliger le poids, (H2) pour n'avoir que les deux tensions, (H3) pour une accélération purement verticale (d'où $T\cos\alpha = T_0$ et la projection sur $\vec{u}_z$), (H4) pour linéariser $\sin\alpha$ et $\cos\alpha$.

### Q4
> [!INDICATION]
> Mettre l'équation sous la forme canonique $\partial^2 z/\partial t^2 = c^2\partial^2 z/\partial x^2$ et identifier $c$ ; nommer l'équation.

> [!INDICATION]
> Vérifier l'unité SI de $c$ par analyse dimensionnelle ; quel est le sens physique de $c$ ?

#### Solution
Avec (H4), $\alpha \simeq \tan\alpha = \frac{\partial z}{\partial x}$, donc $\frac{\partial\alpha}{\partial x} = \frac{\partial^2 z}{\partial x^2}$ et l'équation de Q3 devient :
$$\frac{\partial^2 z}{\partial t^2} = c^2\,\frac{\partial^2 z}{\partial x^2}$$
avec
$$\boxed{c = \sqrt{\frac{T_0}{\mu}}}$$
C'est l'**équation de d'Alembert**. $c$ est la **célérité des ondes transversales** le long de la corde. Unité SI : $\sqrt{\mathrm{N}/(\mathrm{kg\cdot m^{-1}})} = \mathrm{m\cdot s^{-1}}$.

### Q5
> [!INDICATION]
> Reconnaître la structure de la solution proposée $z(x,t) = Z_n\sin(\omega_n x/c)\cos(\omega_n t)$ : dépendance séparée en $x$ et $t$, amplitude spatiale fixe.

#### Solution
C'est une **onde stationnaire** (mode propre de vibration) : les variables $x$ et $t$ sont séparées, tous les points vibrent en phase ou en opposition de phase, avec une amplitude $Z_n\left|\sin(\omega_n x/c)\right|$ qui ne dépend que de $x$ (nœuds et ventres fixes).

### Q6
> [!INDICATION]
> Quelles sont les conditions aux limites ? (La corde est fixée en ses extrémités.)

> [!INDICATION]
> Écrire que $z(L,t) = 0$ à tout instant : quelle condition porte sur $\omega_n L/c$ ?

#### Solution
Conditions aux limites : $z(0,t) = 0$ et $z(L,t) = 0$. La forme proposée satisfait $z(0,t)=0$ à tout instant ; en $x=L$, il faut $\sin(\omega_n L/c) = 0$ (car $Z_n \neq 0$), soit $\omega_n L/c = n\pi$ avec $n$ entier strictement positif, d'où :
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
Lecture de la figure 2 : les pics sont régulièrement espacés d'environ 250 Hz, ce sont les harmoniques $f_n = nf_1$ de $f_1 \approx 250$ Hz. Parmi les modes impairs (≈ 250, 750, 1 250, 1 750 et 2 250 Hz), les trois plus grands sont $n = 3$ (presque aussi haut que le pic maximal, à 1 000 Hz), puis $n = 1$ et $n = 7$, de hauteurs voisines (environ un tiers de celle de $n = 3$) ; $n = 5$ et $n = 9$ sont beaucoup plus petits. À un instant où $\cos(\omega_n t) = 1$ :
$$z_n(x) = Z_n\sin\left(\frac{n\pi x}{L}\right)$$

| Mode | Fréquence | Allure entre $x = 0$ et $x = L$ | Amplitude relative lue |
|---|---|---|---|
| $n = 1$ | ≈ 250 Hz | 1 fuseau, ventre en $L/2$ | ≈ 0,35 |
| $n = 3$ | ≈ 750 Hz | 3 fuseaux, nœuds en $L/3$ et $2L/3$ | 1 (référence) |
| $n = 7$ | ≈ 1 750 Hz | 7 fuseaux, nœuds en $kL/7$ ($k = 1$ à $6$) | ≈ 0,35 |

On trace trois sinusoïdes nulles en $x = 0$ et $x = L$, deux fuseaux voisins étant de signes opposés, celle du mode 3 environ trois fois plus haute que les deux autres (hauteurs lues à l'œil : seul le classement compte).

> [!PIEGE]
> Ne pas retenir $n = 1, 3, 5$ par habitude : sur ce spectre, l'harmonique 5 est presque absent et l'harmonique 7 est aussi haut que le fondamental.

### Q9
> [!INDICATION]
> La fréquence fondamentale du son enregistré se lit sur la figure 2 comme le premier pic du spectre.

> [!INDICATION]
> Comparer cette fréquence au tableau d'accordage du document 1 ; recouper avec le diamètre de la corde du document 2 via $\mu = \rho\pi d^2/4$ et $f_1 = \frac{1}{2L}\sqrt{T_0/\mu}$.

#### Solution
Le pic de plus basse fréquence est le fondamental $f_1$ ; les autres sont ses harmoniques $nf_1$. Le premier pic est à environ 250 Hz et le dixième juste en dessous de 2 500 Hz : $f_1$ est légèrement inférieure à 250 Hz. Dans le tableau d'accordage du document 1 (82,40 ; 110,0 ; 146,8 ; 196,0 ; 246,9 ; 329,6 Hz), seule la corde 5 convient, les fréquences voisines étant exclues sans ambiguïté :
$$\boxed{\text{corde excitée : corde 5 (Si}_2\text{), } f_1 = 246{,}9\ \mathrm{Hz}}$$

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

Cette partie applique l'équation de Schrödinger stationnaire à une particule confinée (Q11–Q13), en déduit la quantification (Q14–Q15), puis confronte au cas réel de la diode laser (Q16). **Rappel de cours** : équation de Schrödinger des états stationnaires $\frac{d^2\varphi}{dx^2} + \frac{2m}{\hbar^2}(E - V)\varphi = 0$ ; dans le puits ($V=0$) c'est une équation harmonique en $k = \sqrt{2mE/\hbar^2}$ ; $E_n = \frac{\hbar^2 k_n^2}{2m}$.

### Q11
> [!INDICATION]
> Écrire l'équation de Schrödinger stationnaire dans la zone où $V = 0$ et reconnaître une équation harmonique en $x$.

#### Solution
$$\frac{d^2\varphi}{dx^2} + \frac{2m}{\hbar^2}\,E\,\varphi = 0$$
Avec $k = \sqrt{2mE/\hbar^2}$ :
$$\frac{d^2\varphi}{dx^2} + k^2\varphi = 0$$
Forme générale :
$$\varphi(x) = A\sin(kx) + B\cos(kx)$$

### Q12
> [!INDICATION]
> Puits de hauteur infinie : que vaut $\varphi$ à l'extérieur du puits ? Quelle propriété de $\varphi$ en découle aux bords ?

> [!INDICATION]
> Interpréter $|\varphi|^2$ comme une densité de probabilité de présence : quelle intégrale vaut 1 ?

#### Solution
Pour $x < 0$ ou $x > L$, $V = +\infty$ : $\varphi = 0$. Par continuité de $\varphi$ :
$$\varphi(0) = \varphi(L) = 0$$
$|\varphi|^2$ est une densité de probabilité de présence, donc :
$$\int_0^L |\varphi(x)|^2\,dx = 1$$

### Q13
> [!INDICATION]
> Appliquer successivement $\varphi(0) = 0$ puis $\varphi(L) = 0$ : quelles valeurs de $k$ sont retenues ?

> [!INDICATION]
> Normaliser la fonction d'onde restante pour fixer l'amplitude.

#### Solution
$\varphi(0)=0$ impose $B=0$ ; $\varphi(L)=0$ impose $A\sin(kL)=0$, soit $kL = n\pi$ ($n \in \mathbb{N}^*$). La normalisation donne $A^2 L/2 = 1$, soit $A = \sqrt{2/L}$ :
$$\boxed{\varphi(x) = \sqrt{\frac{2}{L}}\,\sin\left(\sqrt{\frac{2mE}{\hbar^2}}\;x\right)}$$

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
> Puits infini : la démarche est toujours la même — écrire l'équation à l'intérieur, imposer $\varphi = 0$ aux bords (continuité), normaliser, puis $E = \hbar^2 k^2/2m$. C'est exactement la démarche de la corde vibrante avec $k_n = n\pi/L$.

### Q16
> [!INDICATION]
> Mesurer l'épaisseur $L$ de la couche active sur la figure 3(a) et calculer $E_1 = \pi^2\hbar^2/(2m_eL^2)$ (le coefficient vaut $\approx 0{,}41$ eV·nm²).

> [!INDICATION]
> Comparer à la figure 3(b) ; discuter : le puits réel est-il vraiment infini ? Quelle masse faut-il utiliser dans un semi-conducteur ?

#### Solution
Sur la figure 3(a), la couche active (bande sombre entre les repères $0$ et $L$) occupe un peu moins de 40 % de la flèche d'échelle de 5,0 nm :
$$\boxed{L \approx 1{,}9\ \mathrm{nm}}$$
$$E_1 = \frac{\pi^2\hbar^2}{2m_e L^2} \approx \frac{0{,}41}{1{,}9^2}\ \mathrm{eV}$$
$$\boxed{E_1 \approx 1{,}8\times10^{-20}\ \mathrm{J} \approx 0{,}11\ \mathrm{eV}}$$
La figure 3(b) donne $E_1 = 68$ meV (puis 263, 585 et 949 meV) : le modèle fournit le bon ordre de grandeur mais surestime $E_1$ d'un facteur ≈ 1,7, et les rapports $E_n/E_1$ (3,9 ; 8,6 ; 14,0) s'écartent de plus en plus de $n^2$. Le modèle est mis en défaut car le puits réel est de **profondeur finie** : la fonction d'onde ne s'annule pas aux bords et pénètre dans les barrières (onde évanescente), la particule est moins confinée et ses niveaux sont plus bas, surtout les plus élevés. De plus, dans le semi-conducteur, le porteur de charge n'a pas la masse de l'électron libre.

> [!PIEGE]
> Ne pas oublier la conversion J → eV (1 eV = 1,6×10⁻¹⁹ J) et le carré de L dans la formule.

#### Rappels de cours — Partie II du problème 1 (puits quantique)

**Puits rectangulaire infini.** $V = 0$ dans $[0,L]$, $V = +\infty$ ailleurs. $\varphi$ nulle aux bords et à l'extérieur ; à l'intérieur, $\varphi_n(x) = \sqrt{2/L}\sin(n\pi x/L)$, $k_n = n\pi/L$, $E_n = \frac{\hbar^2 k_n^2}{2m} = n^2\frac{\pi^2\hbar^2}{2mL^2}$.

**Analogie corde / particule confinée.** Même équation différentielle spatiale et mêmes conditions aux limites → même quantification $k_n = n\pi/L$ ; la particule confinée se comporte comme une onde stationnaire de de Broglie avec $L = n\lambda/2$.

**Puits réel (diode laser).** Barrières de hauteur finie : niveaux plus bas que le puits infini de même largeur, pénétration de $\varphi$ dans les barrières ; masse effective du porteur dans le semi-conducteur ; pour un électron, $E_1 \approx \frac{0{,}41\ \mathrm{eV\cdot nm^2}}{L^2}$.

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

d) Sur la figure 7, les franges sont les bandes verticales où s'accumulent les impacts ; on en compte quatre à cinq sur une largeur voisine de la barre d'échelle (1 mm) :
$$\boxed{i_{exp} \approx 0{,}2\ \text{à}\ 0{,}25\ \mathrm{mm}}$$
(lecture grossière). Même ordre de grandeur que $i_{th}$ et $\gg 20\ \mu$m (franges observables), mais nettement plus faible que 0,31 mm : le modèle à longueur d'onde constante surestime l'interfrange (Q21).

### Q21
> [!INDICATION]
> a) Vérifier que $\alpha = 2gD/v_f^2$ est sans dimension : quelles grandeurs compare-t-il ($mgD$ et $\frac{1}{2}mv_f^2$) ?

> [!INDICATION]
> b) Avec $v_f^2 = 2g\ell$, $\alpha = D/\ell$ : calculer le facteur correctif $2(\sqrt{1+\alpha}-1)/\alpha$ qui multiplie $i_{th}$. c) Utiliser $\sqrt{1+\alpha} \simeq 1 + \alpha/2$ (formulaire) ; $\alpha$ est-il petit ici ?

#### Solution
a) $\alpha$ est **sans dimension** ; $\alpha = \frac{mgD}{\frac{1}{2}mv_f^2}$ (rapport énergie potentielle sur $D$ / énergie cinétique aux fentes). Numériquement $\alpha = D/\ell \approx 1{,}5$.

b) L'énoncé donne $i_{th}' = i_{th}\times\frac{2(\sqrt{1+\alpha}-1)}{\alpha}$ :
$$\frac{2\left(\sqrt{1+\alpha}-1\right)}{\alpha} = \frac{2\times(1{,}577-1)}{1{,}487} \approx 0{,}776$$
$$\boxed{i_{th}' = 0{,}776\times i_{th} \approx 0{,}24\ \mathrm{mm}}$$
(22 % de moins qu'en Q20.c, en accord avec $i_{exp} \approx 0{,}2$ à $0{,}25$ mm).

c) Si $\alpha \ll 1$, $\sqrt{1+\alpha} \simeq 1 + \alpha/2$ : le facteur correctif tend vers 1 et $i_{th}' \simeq \lambda D/a = i_{th}$, on retrouve Q20.c. Cela suppose $D \ll \ell$ : la vitesse, donc $\lambda$, reste constante après les fentes. Ici $\alpha \approx 1{,}5$ : l'approximation n'est pas justifiée ; les atomes accélèrent encore entre les fentes et l'écran, $\lambda$ diminue pendant la chute et les franges sont plus serrées — c'est la raison de la correction.

> [!PIEGE]
> L'énoncé demande la limite $\alpha \ll 1$ (développement limité du formulaire), pas le cas $\alpha = 1$.

> [!METHODE]
> Pour les interférences à deux ondes lointaines : toujours écrire la différence de marche $\delta$, puis $\Delta\varphi = 2\pi\delta/\lambda$, puis l'interfrange $i = \lambda/(\partial\delta/\partial x)$.

#### Rappels de cours — Partie I du problème 2 (interférences d'atomes froids)

**Longueur d'onde de de Broglie.** $\lambda = h/p = h/(mv)$ ; pour un atome de néon ($m^* = M/N_A \approx 3{,}3\times10^{-26}$ kg) tombant de $\ell = 76$ mm : $v_f = \sqrt{2g\ell} \approx 1{,}2$ m/s et $\lambda \approx 16$ nm. À 300 K ($v \sim 600$ m/s), $\lambda \approx 0{,}03$ nm : d'où l'intérêt des atomes froids.

**Interférences à deux ondes.** Deux fentes séparées de $a$, écran à $D \gg a$ : différence de marche $\delta = ax/D$, déphasage $\Delta\varphi = 2\pi\delta/\lambda$, interfrange $i = \lambda D/a$. Diffraction par une fente de largeur $b$ : tache centrale de largeur $2\lambda D/b$ sur l'écran.

**Chute libre et interfrange corrigée.** Si les atomes accélèrent (pesanteur) entre fentes et écran, leur $\lambda$ n'est pas constante ; avec $\alpha = 2gD/v_f^2 = D/\ell$, l'interfrange corrigé vaut $i' = \frac{\lambda D}{a}\times\frac{2(\sqrt{1+\alpha}-1)}{\alpha}$, inférieur à $\lambda D/a$ (facteur 0,78 ici) ; on retrouve $\lambda D/a$ si $\alpha \ll 1$.

## Partie II — Expérience de Davisson et Germer

Cette partie étudie le champ électrostatique du canon à électrons (Q22–Q26 : plan chargé, puis deux plans de charges opposées), applique la relation de de Broglie à des électrons accélérés sous $U = 54$ V (Q27–Q28), puis la formule des réseaux de diffraction au cristal de nickel (Q29). **Rappel de cours** : énergie cinétique d'une charge accélérée par $U$ : $\frac{1}{2}mv^2 = eU$ (tant que $v \ll c$) ; réseau en incidence normale : $a\sin\theta_k = k\lambda$.

### Q22
> [!INDICATION]
> Chercher les plans de symétrie de la distribution de charges qui passent par $M$ : le champ appartient à chacun d'eux.

> [!INDICATION]
> Chercher les translations qui laissent la distribution invariante : de quelles coordonnées le champ ne dépend-il pas ?

#### Solution
Tout plan contenant $M$ et perpendiculaire au plan chargé $(xOy)$ est un plan de symétrie des charges : $\vec{E}(M)$ appartient à tous ces plans, donc à leur intersection, la droite passant par $M$ et parallèle à $(Oz)$. La distribution est invariante par toute translation selon $x$ ou $y$ : le champ ne dépend que de $z$.
$$\boxed{\vec{E}(M) = E_z(z)\,\vec{u}_z}$$

### Q23
> [!INDICATION]
> Le plan chargé est lui-même un plan de symétrie : comparer le champ en $M$ et en son symétrique $M'$.

#### Solution
Le champ en $M'$, symétrique de $M$ par rapport au plan $(xOy)$, est le symétrique du champ en $M$ : sa composante normale au plan change de signe. $E_z$ est une fonction impaire :
$$\boxed{E_z(-z) = -E_z(z)}$$

### Q24
> [!INDICATION]
> Théorème de Gauss : choisir une surface fermée adaptée aux symétries, par exemple un cylindre d'axe parallèle à $(Oz)$ dont les bases sont aux cotes $z$ et $-z$.

> [!INDICATION]
> Le flux latéral est nul ; les flux à travers les deux bases s'ajoutent grâce à Q23. Charge intérieure : $\sigma S$.

#### Solution
Cylindre fermé d'axe parallèle à $(Oz)$, de section $S$, de bases aux cotes $z > 0$ et $-z$. Le flux latéral est nul ($\vec{E}$ parallèle à $\vec{u}_z$) ; le flux sortant vaut $E_z(z)\,S$ par la base supérieure et $-E_z(-z)\,S = E_z(z)\,S$ par la base inférieure. La charge intérieure est $\sigma S$ :
$$2E_z(z)\,S = \frac{\sigma S}{\varepsilon_0}$$
$$\boxed{\vec{E} = \frac{\sigma}{2\varepsilon_0}\,\vec{u}_z\ \text{si}\ z > 0, \qquad \vec{E} = -\frac{\sigma}{2\varepsilon_0}\,\vec{u}_z\ \text{si}\ z < 0}$$

> [!PIEGE]
> Le cylindre doit traverser le plan chargé et être symétrique par rapport à lui : sinon la charge intérieure est nulle, ou l'imparité de $E_z$ ne permet pas de conclure.

### Q25
> [!INDICATION]
> Théorème de superposition : ajouter, zone par zone, les champs des deux plans donnés par Q24 (attention au signe de la charge et à la position de chaque plan).

#### Solution
| Zone | Plan $+\sigma$ (cote $d/2$) | Plan $-\sigma$ (cote $-d/2$) | Champ total |
|---|---|---|---|
| $z > d/2$ | $+\frac{\sigma}{2\varepsilon_0}\vec{u}_z$ | $-\frac{\sigma}{2\varepsilon_0}\vec{u}_z$ | $\vec{0}$ |
| $-d/2 < z < d/2$ | $-\frac{\sigma}{2\varepsilon_0}\vec{u}_z$ | $-\frac{\sigma}{2\varepsilon_0}\vec{u}_z$ | $-\frac{\sigma}{\varepsilon_0}\vec{u}_z$ |
| $z < -d/2$ | $-\frac{\sigma}{2\varepsilon_0}\vec{u}_z$ | $+\frac{\sigma}{2\varepsilon_0}\vec{u}_z$ | $\vec{0}$ |

$$\boxed{\vec{E} = -\frac{\sigma}{\varepsilon_0}\,\vec{u}_z\ \text{entre les armatures}, \qquad \vec{E} = \vec{0}\ \text{à l'extérieur}}$$
Le champ est uniforme entre les armatures, dirigé de la positive vers la négative, comme sur le schéma de l'énoncé.

### Q26
> [!INDICATION]
> Écrire la force $\vec{F} = q\vec{E}$ avec $\vec{E} = -\overrightarrow{\mathrm{grad}}\,V$, puis son travail élémentaire.

> [!INDICATION]
> Une force est conservative si son travail élémentaire s'écrit $-d\mathcal{E}_p$.

#### Solution
Avec $\vec{E} = -\frac{dV}{dz}\,\vec{u}_z$, le travail élémentaire de la force $\vec{F} = q\vec{E}$ vaut
$$\delta W = qE_z\,dz = -q\,\frac{dV}{dz}\,dz = -d(qV)$$
La force est conservative et dérive de l'énergie potentielle telle que $\delta W = -d\mathcal{E}_p$, définie à une constante additive près :
$$\boxed{\mathcal{E}_p = qV(z) + K}$$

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
> Lire sur la figure 8 l'angle $\theta_{max}$ du pic d'intensité (seul pic d'ordre non nul, $k = 1$) ; appliquer $a\sin\theta = \lambda$.

> [!INDICATION]
> Commenter l'ordre de grandeur obtenu (distance interatomique d'un cristal).

#### Solution
$$a = \frac{\lambda}{\sin\theta} = \frac{1{,}67\times10^{-10}}{\sin 50°}$$
$$\boxed{a \approx 0{,}22\ \mathrm{nm}}$$
C'est l'ordre de grandeur des distances interatomiques dans un cristal : le cristal agit comme un réseau pour les ondes de matière. L'angle $\theta_{max} = 50°$ est indiqué sur la figure 8 ; l'ordre 2 exigerait $\sin\theta_2 = 2\lambda/a \approx 1{,}5 > 1$ : il n'existe pas, ce qui est cohérent avec l'unicité du pic.

> [!PIEGE]
> Ne pas confondre l'angle de diffusion $\theta$ et l'angle de Bragg : ici on applique directement la formule du réseau superficiel en incidence normale.

#### Rappels de cours — Partie II du problème 2 (Davisson et Germer)

**Électron accéléré.** $\frac{1}{2}m_e v_0^2 = eU$ (si $eU \ll m_e c^2$) : $v_0 = \sqrt{2eU/m_e}$ ; pour $U = 54$ V, $v_0 \approx 4{,}4\times10^6$ m/s ($\ll c$) et $\lambda = h/(m_e v_0) \approx 0{,}17$ nm.

**Diffraction par un cristal.** Réseau de pas $a$ en incidence normale : maxima à $a\sin\theta_k = k\lambda$. Davisson et Germer (1927) observent pour 54 eV un pic à $\theta_{max} = 50°$, d'où $a \approx 0{,}22$ nm : preuve expérimentale de la relation de de Broglie.

## Partie III — Interférences de molécules de fullerène

Cette partie établit la formule des réseaux (Q30), le rôle du nombre de fentes (Q31–Q32), applique au fullerène C60 sur une grille de pas $a = 100$ nm avec écran à $D = 1{,}25$ m (Q33–Q34), puis étudie l'effet de la largeur spectrale de la source sur le contraste (Q35–Q38). **Rappel de cours** : différence de marche entre fentes consécutives $\delta = a(\sin\theta - \sin\theta_0)$ ; maxima $\delta = k\lambda$ ; longueur de cohérence $l_C = \lambda_m^2/\Delta\lambda$ ; contraste bon si la différence de marche $\delta \le l_C$.

### Q30
> [!INDICATION]
> Sur la figure 13, exprimer les deux suppléments de chemin (avant les fentes sous l'angle $\theta_0$, après sous l'angle $\theta$) entre deux fentes consécutives.

> [!INDICATION]
> Condition d'interférences constructives $\delta = k\lambda$ : en déduire la formule des réseaux.

#### Solution
Soit $H$ le projeté de $T_{m+1}$ sur le rayon incident arrivant en $T_m$, et $K$ le projeté de $T_m$ sur le rayon émergeant de $T_{m+1}$ : $T_{m+1}H$ et $T_mK$ sont des surfaces d'onde (théorème de Malus, source et point $M$ à l'infini). Le rayon passant par $T_m$ parcourt en plus $HT_m = a\sin\theta_0$ avant le réseau, l'autre $T_{m+1}K = a\sin\theta$ après :
$$\delta = (ST_{m+1}M) - (ST_mM) = T_{m+1}K - HT_m$$
$$\boxed{\delta = a(\sin\theta - \sin\theta_0)}$$
Constructives si $\delta = k\lambda$ :
$$\boxed{\sin\theta_k - \sin\theta_0 = k\,\frac{\lambda}{a}}$$

### Q31
> [!INDICATION]
> Observer la figure 14 ($N = 4$) : hauteur et largeur des maxima principaux ; nombre et intensité des maxima secondaires.

> [!INDICATION]
> Faire tendre $N$ grand : intensité des pics $\propto N^2$, largeur $\propto 1/N$.

#### Solution
Quand $N$ augmente, les maxima principaux restent aux mêmes positions ($\varphi = 2k\pi$), deviennent plus **étroits** ($\propto 1/N$) et, en valeur absolue, plus **intenses** ($\propto N^2$ ; sur la figure, normalisée, leur hauteur reste égale à 1) ; les maxima secondaires ($N-2$ entre deux principaux) restent d'intensité relative très faible. Le réseau ne diffracte que dans des directions très précises.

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
> Repérer sur la figure 11 l'abscisse du maximum de la distribution : c'est la vitesse la plus probable $v_m$.

#### Solution
$$m = \frac{720\times10^{-3}}{6{,}02\times10^{23}}$$
$$\boxed{m \approx 1{,}2\times10^{-24}\ \mathrm{kg}}$$
Sur la figure 11, la distribution des vitesses est maximale pour $v_m \approx 200$ m/s :
$$\lambda_m = \frac{h}{m v_m} = \frac{6{,}63\times10^{-34}}{1{,}20\times10^{-24}\times200}$$
$$\boxed{\lambda_m \approx 2{,}8\times10^{-12}\ \mathrm{m} \approx 2{,}8\ \mathrm{pm}}$$

### Q34
> [!INDICATION]
> $\Delta x = \lambda_m D/a$ (Q32) avec $a = 100$ nm, $D = 1{,}25$ m.

> [!INDICATION]
> Comparer à la figure 12 (document 8).

#### Solution
$$\Delta x = \frac{2{,}8\times10^{-12}\times1{,}25}{1{,}0\times10^{-7}}$$
$$\boxed{\Delta x \approx 35\ \mu\mathrm{m}}$$
Sur la figure 12, les deux pics latéraux qui encadrent le pic central sont à environ $\pm 30\ \mu$m : l'accord est correct (écart d'environ 15 %), compte tenu de l'incertitude sur $v_m$ (une vitesse de 230 m/s donnerait 30 μm).

### Q35
> [!INDICATION]
> $\lambda = h/(mv)$ : traduire la largeur à mi-hauteur $\Delta v$ de la figure 11 en $\Delta\lambda$.

> [!INDICATION]
> Chaque $\lambda$ produit ses franges (interfrange $\lambda D/a$) : effet de la superposition incohérente sur le contraste selon $x$.

#### Solution
$$\Delta\lambda \approx \frac{h}{m v_m^2}\,\Delta v = \lambda_m\,\frac{\Delta v}{v_m}$$
Conséquence : superposition incohérente des systèmes de franges de chaque $\lambda$ ; au centre ($x=0$) toutes les franges sont en phase, puis elles se décalent quand $|x|$ augmente : le contraste diminue et les maxima s'élargissent. Lecture de la figure 11 : la courbe est à mi-hauteur pour $v_1 \approx 140$ m/s et $v_2 \approx 270$ m/s, soit $\Delta v \approx 130$ m/s et $\Delta\lambda \approx 2{,}8\times130/200 \approx 2$ pm.

### Q36
> [!INDICATION]
> Ordre d'interférences $p = \delta/\lambda$ ; de combien $p$ varie-t-il entre le centre du spectre ($\lambda_m$) et son bord ($\lambda_m \pm \Delta\lambda/2$) ?

> [!INDICATION]
> Critère semi-quantitatif de brouillage : les franges restent contrastées si $|\Delta p| \le 1/2$ ; en déduire $\delta \le l_C$ et identifier $l_C$.

#### Solution
L'ordre $p = \delta/\lambda$ dépend de $\lambda$ : entre le centre du spectre et son bord ($\lambda_m \pm \Delta\lambda/2$), il varie de $|\Delta p| = \frac{\delta}{\lambda_m^2}\,\frac{\Delta\lambda}{2}$. Les franges restent contrastées tant que cette variation reste inférieure à $1/2$ (au-delà, les franges brillantes d'une composante tombent sur les franges sombres d'une autre) :
$$\frac{\delta(M)}{\lambda_m^2}\,\frac{\Delta\lambda}{2} \le \frac{1}{2}$$
$$\delta(M) \le l_C \quad\text{avec}\quad \boxed{l_C = \frac{\lambda_m^2}{\Delta\lambda}}$$
C'est la **longueur de cohérence** (temporelle) de la source ; ici $l_C \approx 2{,}8^2/2 \approx 4$ pm.

> [!METHODE]
> Critère de cohérence usuel : une source de spectre de largeur $\Delta\lambda$ autour de $\lambda_m$ produit des franges contrastées tant que la différence de marche $\delta$ reste inférieure à $l_C = \lambda_m^2/\Delta\lambda$ (le « nombre de franges visibles » est $\lambda_m/\Delta\lambda$).

### Q37
> [!INDICATION]
> En incidence normale, $\delta \simeq a x/D$ : écrire la condition $\delta \le l_C$ sur $x$.

> [!INDICATION]
> Application numérique (avec $\lambda_m \approx 2{,}8$ pm et $\Delta\lambda \approx 2$ pm) ; comparer à la figure 12.

#### Solution
$$\frac{a\,|x|}{D} \le \frac{\lambda_m^2}{\Delta\lambda}$$
$$\boxed{|x| \le \frac{D\,l_C}{a} = \frac{1{,}25\times4\times10^{-12}}{1{,}0\times10^{-7}} \approx 50\ \mu\mathrm{m}}$$
Autrement dit $|p| \le \lambda_m/\Delta\lambda \approx 1{,}4$ : seuls l'ordre 0 et les ordres $\pm 1$ (à $\pm 35\ \mu$m) restent contrastés, les ordres $\pm 2$ (à $\pm 70\ \mu$m) sont brouillés. La figure 12 le confirme : un pic central, deux pics latéraux vers $\pm 30\ \mu$m, puis une décroissance sans autre pic.

### Q38
> [!INDICATION]
> Lien température → vitesses des molécules → $\lambda_m$ → longueur de cohérence $l_C = \lambda_m^2/\Delta\lambda \simeq \lambda_m v_m/\Delta v$.

> [!INDICATION]
> Si $\delta > l_C$, que devient le contraste ? Évoquer aussi les collisions et le rayonnement thermique (décohérence).

#### Solution
Plus la température est élevée, plus les molécules sont rapides (vitesses en $\sqrt{T}$, largeur relative $\Delta v/v_m$ à peu près inchangée) : $\lambda_m$ diminue, et avec elle $l_C = \lambda_m^2/\Delta\lambda \simeq \lambda_m v_m/\Delta v$. Les pics se resserrent ($\Delta x = \lambda_m D/a$) et la zone de bon contraste $|x| \le D\,l_C/a$ se réduit, jusqu'à ne plus être résolue par le détecteur : si la différence de marche dépasse $l_C$, les franges des différentes composantes spectrales ne coïncident plus et le contraste est détruit. Les collisions avec le gaz résiduel ou le rayonnement thermique peuvent en outre fournir une information sur le chemin suivi (décohérence) : les interférences disparaissent.

#### Rappels de cours — Partie III du problème 2 (réseaux et cohérence)

**Formule des réseaux.** Différence de marche entre fentes consécutives : $\delta = a(\sin\theta - \sin\theta_0)$ ; maxima pour $\delta = k\lambda$ : $\sin\theta_k - \sin\theta_0 = k\lambda/a$. Incidence normale, petits angles : positions $x_k \simeq k\lambda D/a$, écart $\Delta x = \lambda D/a$. Pour $N$ fentes : pics de hauteur $\propto N^2$ et de largeur $\propto 1/N$.

**Cohérence spectrale.** Une source réelle a un spectre de largeur $\Delta\lambda$ autour de $\lambda_m$ ; chaque composante produit ses franges, décalées hors du centre. Contraste bon si la différence de marche $\delta \le l_C = \lambda_m^2/\Delta\lambda$ (**longueur de cohérence**). En interférences à deux fentes ($\delta \simeq ax/D$) : condition $x \le Dl_C/a$. Température élevée → molécules plus rapides → $\lambda_m$ et $l_C$ plus petits → franges resserrées, perte de contraste (et décohérence par interaction avec l'environnement).

**Fullerène C60.** $m = 60 M(\mathrm{C})/N_A \approx 1{,}2\times10^{-24}$ kg ; $v_m \approx 200$ m/s (figure 11) → $\lambda_m \approx 2{,}8$ pm ; sur un réseau de pas 100 nm avec $D = 1{,}25$ m : $\Delta x \approx 35\ \mu$m ; $\Delta\lambda \approx 2$ pm → $l_C \approx 4$ pm, seuls les ordres 0 et $\pm 1$ sont visibles.

## Bilan

**Méthodes à retenir** :

- Corde vibrante : PFD sur un tronçon + petits angles → d'Alembert, $c = \sqrt{T_0/\mu}$ ; modes propres $\omega_n = n\pi c/L$, $f_1 = \frac{1}{2L}\sqrt{T_0/\mu}$ (Q1–Q7) ; spectre : harmoniques de $f_1 \approx 247$ Hz, donc corde 5, modes impairs dominants $n = 3$, $1$ et $7$ (Q8–Q9) ; $T_0 = \pi\rho L^2 d^2 f_1^2$ (Q10).
- Puits infini : $\varphi(0)=\varphi(L)=0$, $\varphi_n = \sqrt{2/L}\sin(n\pi x/L)$, $E_n = n^2\pi^2\hbar^2/(2mL^2)$ ; pour un électron et $L \approx 1{,}9$ nm, $E_1 \approx 0{,}11$ eV contre 68 meV sur la figure 3(b) : puits réel de profondeur finie (Q11–Q16).
- de Broglie et interférences : $\lambda = h/(mv)$ ; néon froid $v_f = \sqrt{2g\ell}$, $\lambda \approx 16$ nm, $i = \lambda D/a \approx 0{,}31$ mm (0,24 mm avec la correction de chute libre, en accord avec $i_{exp} \approx 0{,}2$ à $0{,}25$ mm) ; diffraction fente $2\lambda D/b \approx 1{,}8$ mm (Q17–Q21).
- Électrostatique du canon à électrons : symétries + théorème de Gauss, plan chargé $\vec{E} = \pm\frac{\sigma}{2\varepsilon_0}\vec{u}_z$, deux plans opposés $\vec{E} = -\frac{\sigma}{\varepsilon_0}\vec{u}_z$ entre les armatures, $\mathcal{E}_p = qV + K$ (Q22–Q26).
- Davisson-Germer : $v_0 = \sqrt{2eU/m_e}$, $\lambda \approx 0{,}17$ nm, $a\sin\theta = k\lambda$, $a \approx 0{,}22$ nm (Q27–Q29).
- Réseaux : $\delta = a(\sin\theta-\sin\theta_0)$, $\Delta x = \lambda D/a$ ; fullerène $\lambda_m \approx 2{,}8$ pm, $\Delta x \approx 35$ μm pour environ 30 μm mesurés (Q30–Q34).
- Cohérence : contraste bon si $\delta \le l_C = \lambda_m^2/\Delta\lambda$ ; condition $x \le Dl_C/a$ (Q35–Q38).

**Pré-requis à revoir** : PFD et petits angles, équation de d'Alembert et ondes stationnaires, interférences à deux ondes et diffraction (fente, réseau), équation de Schrödinger et puits infini, relation de de Broglie, accélération d'une charge, longueur de cohérence.

**Questions classiques transposables** : Q3–Q4 (obtention de l'équation de d'Alembert), Q6–Q7 (quantification des modes), Q10 (tension d'une corde), Q13–Q15 (puits infini), Q18–Q20 (interférences d'ondes de matière), Q27–Q29 (Davisson-Germer), Q30–Q32 (formule des réseaux), Q36–Q37 (longueur de cohérence).

**Lectures de figures** : les valeurs tirées des figures 2, 3(a), 7, 11 et 12 sont lues à l'œil ; seul leur ordre de grandeur est significatif.
