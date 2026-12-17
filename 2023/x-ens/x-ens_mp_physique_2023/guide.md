# X-ENS MP — Physique 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3d13ba07ac7e595f8bd7ccb8cd3930c4c42aef2b#diff-d57d5b4fb5933c66c1c32ec03df170170d74f2c8ec76aa15fcbd2c5847167dd8) |

## Présentation du sujet

Pourquoi les protons qui fusionnent au cœur du Soleil ont-ils une énergie bien supérieure à l’énergie thermique caractéristique ? Et pourquoi un moteur réglé pour tirer le meilleur parti de chaque joule reçu ne fournit-il presque plus de puissance ? Dans chaque problème, deux effets évoluent en sens opposés. Le calcul d’un maximum permet d’identifier leur compromis.

- **Fusion solaire (Q1 à Q20).** La mécanique quantique donne une probabilité de traversée. La mécanique du point isole le mouvement relatif, puis la statistique de Boltzmann donne la fréquence des rencontres en fonction de l’énergie. Le pic obtenu permet de comparer trois réactions.
- **Machine thermique (Q21 à Q37).** Après les bilans d’énergie et d’entropie, on optimise la température d’un fluide, puis la durée d’un cycle. La discussion relie les deux calculs et les confronte aux données de Sizewell B.

**Organisation des quatre heures.** On peut consacrer environ 2 h 05 au premier problème, 1 h 40 au second et 15 min à la relecture. Les problèmes sont indépendants. Les Q1 à Q3, Q9, Q21 à Q24 et Q36 sont de bons points d’entrée. Si l’intégrale de Q7 résiste, la forme de la transmission donnée dans la question suffit pour poursuivre. Sans calculatrice, garder les rapports sous forme de fractions jusqu’aux estimations finales.

Les difficultés principales sont le changement de variable de Q12, l’interprétation du pic en Q18–Q20 et le choix de la grandeur fixée en Q32–Q35. Pour chaque question, chercher d’abord avec la première indication, puis consulter la suivante en cas de besoin.

## I – Fusion thermonucléaire au cœur du Soleil

On cherche la fréquence de fusion dans une tranche d’énergie. La première étape consiste à calculer la probabilité de traversée pour une paire dont on connaît déjà l’énergie relative.

**Rappel de cours.** L’énergie mécanique se conserve dans un potentiel indépendant du temps. Classiquement, la condition d’accessibilité d’une position est $E-V(x)\geq 0$. En mécanique quantique, la densité de présence $|\psi(x)|^2$ peut rester non nulle au-delà d’un point de rebroussement.

### Q1

> [!INDICATION]
> Comment appelle-t-on un gaz dont les charges positives et négatives peuvent se déplacer séparément ?

#### Solution

Les noyaux et les électrons libres constituent un **plasma**.

Le gaz peut être globalement neutre. L’ionisation signifie que les électrons ne sont plus liés individuellement aux noyaux.

### Q2

> [!INDICATION]
> Quelle propriété des ondes de matière permet de retrouver une particule de l’autre côté d’une région interdite par la mécanique classique ?

#### Solution

L’**effet tunnel** permet la traversée d’une barrière de potentiel à une énergie inférieure à sa hauteur.

Une onde incidente peut avoir une amplitude non nulle à la sortie de la région classiquement interdite. L’énergie totale reste la même au cours de la traversée.

### Q3

> [!INDICATION]
> Écrire l’équation stationnaire seulement dans la région où le potentiel vaut $V$.

> [!INDICATION]
> Examiner le comportement à grande distance des deux solutions, puis utiliser la valeur au bord.

#### Solution

**Rappel de cours.** Pour un état stationnaire, la fonction d’onde complète est $\Psi(x,t)=\psi(x)e^{-iEt/\hbar}$. Le facteur temporel, de module un, n’intervient pas dans le rapport demandé.

Pour $x>0$, l’équation de Schrödinger stationnaire s’écrit

$$-\frac{\hbar^2}{2m}\psi''+V\psi=E\psi.$$

Posons $\kappa=\sqrt{2m(V-E)}/\hbar$. L’équation se ramène à $\psi''=\kappa^2\psi$. Sa solution générale sur ce demi-axe est

$$\psi(x)=C e^{-\kappa x}+D e^{\kappa x}.$$

Des deux solutions exponentielles, seule celle en $e^{-\kappa x}$ reste bornée en $+\infty$. La continuité en zéro fixe son amplitude à $\psi(0)$. Ainsi

$$\boxed{t(x)=\exp\left(-\frac{x\sqrt{2m(V-E)}}{\hbar}\right).}$$

### Q4

> [!INDICATION]
> Distinguer une amplitude d’onde, une densité de probabilité et un flux.

> [!INDICATION]
> Comparer les conditions aux limites d’une marche qui se prolonge à l’infini et d’une barrière de largeur finie.

#### Solution

Le coefficient de transmission est le rapport du courant de probabilité transmis au courant incident, tous deux comptés vers la droite.

$$\Theta(E)=\frac{j_{\mathrm{tr}}}{j_{\mathrm{inc}}}.$$

Ici les potentiels à gauche et à droite sont identiques. Les ondes incidente et transmise ont donc le même nombre d’onde à énergie donnée. Le rapport des courants se réduit au rapport des modules carrés de leurs amplitudes.

Avec l’approximation proposée, $\Theta(E)\simeq e^{-2\kappa L}$. La condition de faible transmission s’écrit donc

$$\boxed{\frac{2L\sqrt{2m(V-E)}}{\hbar}\gg 1.}$$

Dans une barrière finie, les deux exponentielles sont admissibles. Le raccordement de $\psi$ et de $\psi'$ à la seconde interface impose aussi une composante croissante. De plus, $\psi(0)$ inclut l’onde réfléchie. La décroissance calculée sur la marche donne le facteur exponentiel dominant et omet les facteurs de raccordement.

> [!PIEGE]
> Une exponentielle réelle décroissante, même multipliée par une constante complexe, transporte un courant nul. Pour une marche qui s’étend à l’infini, la particule est totalement réfléchie. Il faut une seconde région de propagation pour avoir une onde transmise.

### Q5

> [!INDICATION]
> Partir de la force de Coulomb entre deux protons. Relier cette force à l’opposé de la dérivée de l’énergie potentielle par rapport à la séparation des charges.

#### Solution

Prenons l’énergie potentielle nulle à l’infini et posons $A=e^2/(4\pi\varepsilon_0)$. Les deux charges sont de même signe, d’où

$$\boxed{V(x)=\frac{A}{x}.}$$

C’est une **branche d’hyperbole positive, décroissante et convexe**, asymptote aux deux axes. On y porte le niveau d’énergie $E$.

```text
   V
    ↑     •
    │      •
    │      •
    │       •
    │        ••
    │          ••
  E │· · · · · · •●••
    │             ┆  ••••••
    │             ┆        ••••••••••••••••
    │             ┆
    └─────────────┬─────────────────────────→ x
   0              L
```

On peut vérifier le signe par la force associée à la coordonnée de séparation. La quantité $-\mathrm dV/\mathrm dx$ vaut $A/x^2$ et est positive. La force tend donc bien à augmenter la distance entre les protons.

### Q6

> [!INDICATION]
> Sur le graphe précédent, identifier les distances auxquelles l’énergie cinétique relative serait négative. Où commence cette zone pour une paire qui se rapproche ?

#### Solution

L’énergie mécanique relative vaut $E$ puisque les protons sont initialement très éloignés. Au point de rebroussement classique, l’énergie cinétique s’annule, donc $V(L)=E$. La zone interdite s’étend de ce point jusqu’au contact à l’origine.

$$\boxed{L=\frac{e^2}{4\pi\varepsilon_0 E}.}$$

> [!METHODE]
> Lire $L$ sur le graphe de Q5 revient à tracer l’horizontale d’ordonnée $E$ puis à projeter l’intersection sur l’axe des distances. Une énergie deux fois plus grande divise ainsi la largeur à traverser par deux.

### Q7

> [!INDICATION]
> Reprendre le logarithme de la transmission de Q4 avant d’appliquer la substitution (1).

> [!INDICATION]
> Ramener l’intervalle de traversée à $[0,1]$ et utiliser la relation de Q6 pour faire apparaître l’intégrale donnée.

#### Solution

La substitution (1) donne

$$\ln\Theta(E)\simeq-\frac{2\sqrt{2m}}{\hbar}\int_0^L\sqrt{\frac{A}{x}-E}\,\mathrm dx.$$

Près de zéro, l’intégrande se comporte comme $\sqrt{A/x}$, dont l’intégrale converge. Le fait que $V$ diverge au contact n’empêche donc pas d’obtenir une transmission non nulle. Avec $u=x/L$ et $A=EL$, on a

$$\frac{A}{x}-E=E\left(\frac{1}{u}-1\right).$$

Le changement de variable introduit aussi $\mathrm dx=L\,\mathrm du$. L’intégrale vaut alors, d’après (2),

$$
\begin{aligned}
I&=L\sqrt E\int_0^1\sqrt{\frac1u-1}\,\mathrm du\\
&=\frac{\pi A}{2\sqrt E}.
\end{aligned}
$$

Il vient $\ln\Theta(E)\simeq-\pi A\sqrt{2m}/(\hbar\sqrt E)$. Pour identifier $E_G$, on élève au carré le coefficient de $1/\sqrt E$. Dans le modèle adopté,

$$\boxed{\Theta(E)=\exp\left(-\sqrt{\frac{E_G}{E}}\right)}$$

avec

$$\boxed{E_G=\frac{2\pi^2m}{\hbar^2}\left(\frac{e^2}{4\pi\varepsilon_0}\right)^2.}$$

> [!PIEGE]
> C’est l’amplitude qui décroît en $e^{-\kappa L}$ à la Q3. La transmission de Q4 contient le carré de ce facteur. Oublier le 2 devant l’intégrale diviserait l’énergie de Gamow par quatre.

### Q8

> [!INDICATION]
> Examiner d’abord les limites en énergie nulle et en énergie infinie.

> [!INDICATION]
> Pour préciser la courbure, dériver en gardant la racine dans l’exponentielle comme variable auxiliaire.

#### Solution

En posant $y=\sqrt{E_G/E}$, on trouve

$$
\begin{aligned}
\Theta'(E)&=\frac{y}{2E}e^{-y}\\
\Theta''(E)&=\frac{y(y-3)}{4E^2}e^{-y}.
\end{aligned}
$$

La courbe **croît de 0 à 1**. Elle part avec une tangente horizontale, passe de convexe à concave au point $I$ d’abscisse $E_G/9$ et d’ordonnée $e^{-3}$, puis tend vers l’asymptote horizontale d’ordonnée 1. Cette dernière limite extrapole la formule au-delà du régime de faible transmission.

Allure d’ensemble de la courbe du modèle.

```text
  Θ
  ↑
1 ├· · · · · · · · · · · · · · · · · · · · ·
  │                            •••••••••••••
  │                   •••••••••
  │              •••••
  │           •••
  │         ••
  │       ••
  │    •••
  ●─────────────────────────────────────────→ E
  0
```

Le second croquis agrandit le début de la courbe pour faire apparaître $I$.

```text
      Θ
 0,25 ↑· · · · · · · · · · · · · · · · · · ••
      │                               •••••
      │                           ••••
      │                       ••••
      │                   ••••
      │               ••••
      │            •••
      │         •••
 0,05 │· · · · I•
      │    ••••┆
      ●••••────┬─────────────────────────────┬─→ E
     0       E_G/9                         E_G/2
```

> [!METHODE]
> Pour justifier la tangente à l’origine, écrire $E=E_G/y^2$. La dérivée est alors proportionnelle à $y^3 e^{-y}$, qui tend vers zéro lorsque $y$ tend vers l’infini.

### Q9

> [!INDICATION]
> Le milieu du segment joignant les protons se déplace à la vitesse $v_G$. Reconstituer les deux vitesses à partir de la moyenne et de la différence.

> [!INDICATION]
> Développer les carrés avant d’identifier la masse associée à la seule vitesse relative.

#### Solution

**Rappel de cours.** La translation commune n’aide pas les protons à se rapprocher. Passer dans le référentiel du centre de masse permet d’enlever cette contribution à l’énergie cinétique.

Les deux masses étant égales, $v_G=(v_1+v_2)/2$. On a $v_1=v_G+v/2$ et $v_2=v_G-v/2$. Les termes croisés s’annulent, d’où

$$\boxed{\frac{m_p}{2}(v_1^2+v_2^2)=m_pv_G^2+\frac{m_p}{4}v^2.}$$

Le premier terme est l’énergie de translation de la masse $2m_p$. Le second est l’énergie relative $E=\mu v^2/2$ avec

$$\boxed{\mu=\frac{m_p}{2}.}$$

C’est cette masse qui remplace $m$ dans $E_G$.

Deux cas limites contrôlent le calcul. Si les protons ont la même vitesse à un instant donné, leur énergie cinétique relative est alors nulle. S’ils vont en sens opposés avec la même célérité, le centre de masse est immobile et toute l’énergie cinétique appartient au mouvement relatif.

### Q10

> [!INDICATION]
> Quelle énergie faut-il mettre dans le facteur de Boltzmann pour décrire simultanément deux particules indépendantes ?

#### Solution

**Rappel de cours.** À l’équilibre thermique, le poids de Boltzmann d’un état d’énergie $\mathcal E$ est proportionnel à $e^{-\mathcal E/(k_BT)}$. En dimension un, la vitesse est un nombre algébrique et l’élément de vitesse est simplement $\mathrm dv$.

Les vitesses de deux protons du gaz parfait sont indépendantes. Le produit de leurs facteurs de Boltzmann donne

$$\boxed{P(v_1,v_2)\propto\exp\left[-\frac{m_p(v_1^2+v_2^2)}{2k_BT}\right].}$$

### Q11

> [!INDICATION]
> Dans une probabilité élémentaire, il faut transformer à la fois la densité et l’élément d’aire. Reprendre les relations de Q9.

> [!INDICATION]
> La séparation de l’énergie en deux termes a une conséquence directe sur l’exponentielle. Comparer chacun des facteurs avec la loi d’une seule particule.

#### Solution

La transformation de $(v_G,v)$ en $(v_1,v_2)$ a pour matrice

$$M=\begin{pmatrix}1&1/2\\1&-1/2\end{pmatrix}.$$

Son déterminant vaut $-1$, donc les éléments d’aire sont égaux. On peut substituer directement les nouvelles vitesses dans la densité. La décomposition obtenue en Q9 donne

$$P^*(v_G,v)\propto\exp\left(-\frac{m_pv_G^2+\mu v^2/2}{k_BT}\right).$$

L’exponentielle d’une somme est le produit des exponentielles. La loi se factorise en $P^*(v_G,v)=P_G(v_G)P^*(v)$ avec

$$\boxed{P_G(v_G)\propto\exp\left(-\frac{m_pv_G^2}{k_BT}\right)}$$

et

$$\boxed{P^*(v)\propto\exp\left(-\frac{\mu v^2}{2k_BT}\right).}$$

Les deux vitesses sont indépendantes. La vitesse relative suit la **loi gaussienne centrée d’une particule de masse $\mu$ à la température $T$**. Par équipartition, $\mu\langle v^2\rangle/2=k_BT/2$, ce qui donne la variance $k_BT/\mu$.

> [!METHODE]
> Une vérification indépendante consiste à additionner les variances de deux vitesses indépendantes dans leur différence. L’équipartition donne $k_BT/m_p$ pour chaque variance. Leur somme est bien $k_BT/\mu$.

### Q12

> [!INDICATION]
> Dessiner la parabole qui donne l’énergie en fonction de la vitesse algébrique. Combien d’intervalles de vitesse correspondent à une petite tranche d’énergie ?

> [!INDICATION]
> Calculer la longueur de chacun de ces intervalles en dérivant la fonction inverse sur la branche correspondante.

#### Solution

Il faut conserver la probabilité de la tranche entre $E$ et $E+\mathrm dE$. Sur la branche positive, cette probabilité est $P^*(v)\,\mathrm dv$. L’égalité $\mathrm dE=\mu v\,\mathrm dv$ permet d’exprimer la largeur de l’intervalle en vitesse.

Pour $E>0$, les deux antécédents $v_\pm=\pm\sqrt{2E/\mu}$ donnent des contributions égales. Sur chaque branche, $|\mathrm dv/\mathrm dE|=1/\sqrt{2\mu E}$. Ainsi

$$p(E)=\frac{2P^*(\sqrt{2E/\mu})}{\sqrt{2\mu E}},$$

soit

$$\boxed{p(E)\propto E^{-1/2}\exp\left(-\frac{E}{k_BT}\right).}$$

La divergence en zéro est intégrable. Pour une petite borne $\epsilon$, l’intégrale du facteur $E^{-1/2}$ de zéro à $\epsilon$ vaut $2\sqrt\epsilon$. La probabilité correspondante tend donc vers zéro avec la taille de l’intervalle.

> [!PIEGE]
> La loi de l’énergie cinétique d’un gaz à trois dimensions ferait intervenir le volume d’une couche sphérique dans l’espace des vitesses. Ici il n’y a que deux petits intervalles sur une droite.

### Q13

> [!INDICATION]
> Séparer le nombre de paires disponibles, la fréquence à laquelle elles se rencontrent et l’issue d’une rencontre.

> [!INDICATION]
> Que doit devenir le nombre de réactions si l’on échange les étiquettes 1 et 2 ?

#### Solution

La fraction des paires dans la tranche considérée est $p(E)\,\mathrm dE$. La fréquence de leurs rencontres est proportionnelle à la **vitesse d’approche**, donc à $|v|$ pour une énergie donnée. Chaque rencontre conduit à une fusion avec la probabilité $\Theta(E)$ dans ce modèle. Le produit des trois facteurs donne le nombre de fusions par unité de temps, à une constante près.

En effet, pendant $\mathrm dt$, une paire en rapprochement réduit sa séparation de $|v|\,\mathrm dt$. À densité donnée, le nombre de partenaires accessibles pendant ce temps est proportionnel à cette longueur. Le signe de $v$ dépend de la numérotation des protons et ne peut intervenir dans un décompte de réactions.

### Q14

> [!INDICATION]
> Regrouper d’abord les puissances de l’énergie qui multiplient les exponentielles, puis réunir les exposants.

#### Solution

Le facteur $|v|=\sqrt{2E/\mu}$ compense exactement le facteur $E^{-1/2}$ de Q12. Il reste

$$\boxed{\Gamma(E)=K\exp[-\varphi(E)]}$$

où $K$ est indépendant de $E$ et

$$\boxed{\varphi(E)=\frac{E}{k_BT}+\sqrt{\frac{E_G}{E}}.}$$

Les deux termes de $\varphi$ sont sans dimension. Le premier pénalise les paires très rapides, peu nombreuses dans le gaz. Le second pénalise les paires lentes qui ne franchissent que très rarement la barrière.

### Q15

> [!INDICATION]
> Quelle variation de $\varphi$ fait croître $\Gamma$ ? Étudier les limites de $\varphi$ et le signe de sa dérivée.

> [!INDICATION]
> Avant d’extraire une racine, isoler une puissance de $E$ dans l’équation de stationnarité.

#### Solution

Aux deux extrémités de l’intervalle $]0,+\infty[$, $\varphi$ tend vers $+\infty$. Sa dérivée

$$\varphi'(E)=\frac{1}{k_BT}-\frac{\sqrt{E_G}}{2E^{3/2}}$$

croît strictement de $-\infty$ à $1/(k_BT)$. Son annulation revient à résoudre

$$E^{3/2}=\frac{k_BT\sqrt{E_G}}{2}.$$

En élevant au carré, on obtient le cube de l’unique solution positive, d’où

$$\boxed{E_0=\left(\frac{E_G(k_BT)^2}{4}\right)^{1/3}.}$$

Ainsi $\varphi$ décroît puis croît, et **$\Gamma$ atteint son unique maximum en $E_0$**.

> [!METHODE]
> Le signe de $\Gamma'$ est l’opposé de celui de $\varphi'$ car $\Gamma'=-\varphi'\Gamma$ et $\Gamma$ est positive. Il suffit donc d’étudier l’exposant, même quand les valeurs de l’exponentielle sont extrêmement petites.

### Q16

> [!INDICATION]
> Comparer des énergies en formant deux rapports sans dimension. Élever chacun au cube facilite le passage à la limite.

> [!INDICATION]
> Pour le calcul mental, conserver le keV comme unité et essayer les cubes de deux entiers consécutifs.

#### Solution

Les deux rapports pertinents sont

$$
\begin{aligned}
\frac{E_0}{k_BT}&=\left(\frac{E_G}{4k_BT}\right)^{1/3}\\
\frac{E_0}{E_G}&=\left(\frac{k_BT}{2E_G}\right)^{2/3}.
\end{aligned}
$$

Lorsque $E_G\gg k_BT$, le premier est grand et le second petit. **L’énergie $E_0$ est très supérieure à $k_BT$ et très inférieure à $E_G$.**

Au cœur du Soleil, $E_0^3\simeq 281{,}25\,\mathrm{keV}^3$. Les cubes de $6{,}55$ et $6{,}6$ valent environ 281,01 et 287,50. La racine est donc légèrement supérieure à 6,55 et s’arrondit, à deux chiffres significatifs, à

$$\boxed{E_0\simeq 6{,}6\,\mathrm{keV}.}$$

Le rapport $E_0/(k_BT)$ est ici voisin de $4{,}4$. Les paires qui fusionnent le plus se trouvent dans la partie peu peuplée de la distribution thermique. Elles restent pourtant très loin de l’échelle de $500\,\mathrm{keV}$ fixée par la barrière.

### Q17

> [!INDICATION]
> Multiplier la condition de stationnarité par $E_0$. Quel lien obtient-on entre les deux contributions à l’exposant ?

#### Solution

La condition $\varphi'(E_0)=0$ entraîne $\sqrt{E_G/E_0}=2E_0/(k_BT)$. La somme des deux termes vaut donc

$$
\begin{aligned}
\varphi(E_0)&=\frac{3E_0}{k_BT}\\
&=3\left(\frac{E_G}{4k_BT}\right)^{1/3}.
\end{aligned}
$$

Avec les valeurs solaires,

$$\boxed{\varphi(E_0)\simeq 13.}$$

Au maximum, la transmission fournit deux tiers de l’exposant et la rareté thermique un tiers. Le facteur total $\Gamma(E_0)/K$ est de l’ordre de $2\times 10^{-6}$. Même au sommet du pic, la fusion est donc très fortement réduite par ces deux effets.

### Q18

> [!INDICATION]
> Commencer par expliquer ce qui limite la réaction à chacune des deux extrémités de l’axe des énergies.

> [!INDICATION]
> Pour apprécier la largeur du pic, chercher l’écart en énergie qui fait varier l’exposant d’environ une unité.

> [!INDICATION]
> Au voisinage de $E_0$, quel est le premier terme non constant du développement de $\varphi$ ?

#### Solution

La fonction $\Gamma$ part de zéro avec une tangente horizontale, croît jusqu’à $K e^{-\varphi(E_0)}$, puis décroît vers zéro. À basse énergie, la probabilité de traversée est très faible. À haute énergie, les paires rapides sont rares.

```text
   Γ
    ↑           •●•
    │          • ┆ •
    │         •  ┆  •
    │        •   ┆   •
    │        •   ┆    •
    │       •    ┆     •
    │       •    ┆      •
    │      •     ┆       ••
    │      •     ┆         ••
    │    ••      ┆           •••••
    │••••        ┆                ••••••••••
    ●────────────┬──────────────────────────→ E
   0            E₀
```

**Largeur du pic.** La différence des exposants donne la variation relative du nombre de réactions.

$$\ln\frac{\Gamma(E)}{\Gamma(E_0)}=-\bigl[\varphi(E)-\varphi(E_0)\bigr].$$

Le terme linéaire est nul au minimum de $\varphi$. En dérivant le résultat de Q15 et en utilisant la condition de stationnarité, on trouve

$$
\begin{aligned}
\varphi''(E_0)&=\frac{3\sqrt{E_G}}{4E_0^{5/2}}\\
&=\frac{3}{2E_0 k_BT}.
\end{aligned}
$$

Le terme quadratique vaut $\varphi''(E_0)(E-E_0)^2/2$. En revenant à la fréquence de réaction au voisinage du sommet, on obtient

$$\frac{\Gamma(E)}{\Gamma(E_0)}\simeq\exp\left[-\frac{3(E-E_0)^2}{4E_0k_BT}\right].$$

L’écart qui réduit cette expression d’un facteur $e$ vérifie

$$\frac{|\Delta E|}{E_0}\simeq\frac{2}{\sqrt3}\sqrt{\frac{k_BT}{E_0}}.$$

Ce rapport tend vers zéro lorsque $E_G/(k_BT)$ tend vers l’infini. **La largeur relative du pic de Gamow devient très petite.**

> [!PIEGE]
> La largeur absolue est de l’ordre de $\sqrt{E_0 k_BT}$. Si $E_G$ augmente à température fixe, cette largeur augmente aussi. C’est sa valeur rapportée à la position du maximum qui diminue. L’allure gaussienne ne décrit que le voisinage du sommet.

### Q19

> [!INDICATION]
> Remplacer la moyenne des vitesses par la vitesse du barycentre des deux masses. Refaire la décomposition de Q9.

> [!INDICATION]
> Dans le calcul de Q7, suivre séparément la masse de la particule fictive et le coefficient du potentiel coulombien.

#### Solution

Posons $M=m_1+m_2$ et $v_G=(m_1v_1+m_2v_2)/M$. En substituant $v_1=v_G+m_2v/M$ et $v_2=v_G-m_1v/M$, on obtient

$$\frac{m_1v_1^2+m_2v_2^2}{2}=\frac{Mv_G^2}{2}+\frac{\mu v^2}{2}$$

avec

$$\boxed{\mu=\frac{m_1m_2}{m_1+m_2}.}$$

L’énergie potentielle vaut désormais $Z_1Z_2A/x$, d’où $L=Z_1Z_2A/E$ et

$$\boxed{E_G=\frac{2\pi^2\mu}{\hbar^2}\left(\frac{Z_1Z_2e^2}{4\pi\varepsilon_0}\right)^2.}$$

Le changement de vitesses a pour déterminant $-(m_1+m_2)/M=-1$. La densité conjointe se factorise comme en Q11. La densité de la vitesse du barycentre vaut, à une constante près,

$$P_G(v_G)\propto\exp\left(-\frac{Mv_G^2}{2k_BT}\right).$$

La loi de $v$ reste celle de Q11 avec cette masse réduite. Les dépendances en énergie de $p$, $\Theta$ et $\Gamma$ gardent la même forme. Les expressions de $E_0$ et $\varphi(E_0)$ restent valables avec la nouvelle énergie de Gamow.

On retrouve $\mu=m_p/2$ pour deux protons. Si au contraire $m_2$ est très grande devant $m_1$, la masse réduite tend vers $m_1$. Le mouvement relatif devient alors celui du noyau léger face à un partenaire presque immobile dans le référentiel du centre de masse.

### Q20

> [!INDICATION]
> Le taux total rassemble les réactions à toutes les énergies. Quelle zone de l’intégrale impose sa dépendance exponentielle en température ?

> [!INDICATION]
> Comparer la forme de l’exposant obtenu en Q17 à celui de la loi fournie. Identifier la quantité qui joue le rôle d’une température.

> [!INDICATION]
> Pour chaque paire incidente, dresser une colonne de masses réduites et une colonne de produits de charges. Rapporter les prédictions à la première réaction.

#### Solution

Le pic étroit de Q18 conduit à retenir, dans le taux intégré sur les énergies, le facteur exponentiel dominant $e^{-\varphi(E_0)}$. Or

$$\varphi(E_0)=\left(\frac{27E_G}{4k_BT}\right)^{1/3}.$$

Près du maximum, seule une petite plage d’énergies contribue sensiblement. La hauteur du pic contient cette exponentielle, et la largeur estimée en Q18 apporte un facteur en puissance de la température. Le passage à trois dimensions modifie les pondérations en énergie, mais la répulsion coulombienne et le facteur de Boltzmann sont les mêmes.

En identifiant avec l’exponentielle du modèle tridimensionnel, on prévoit $b_i\simeq 27E_{G,i}/(4k_B)$ en kelvins. Dans les rapports, l’unité commune de $10^9\,\mathrm K$ s’élimine. Ainsi

$$\boxed{b_i\propto\mu_i(Z_1Z_2)^2.}$$

On assimile les masses de D et de ${}^3\mathrm{He}$ à $2m_p$ et $3m_p$.

- **Proton et proton.** La masse réduite vaut $m_p/2$ et le produit des numéros atomiques vaut 1. Cette réaction sert de référence.
- **Proton et deutéron.** La masse réduite vaut $2m_p/3$ pour le même produit de charges. On prévoit donc $b_2/b_1\simeq4/3$.
- **Deux noyaux d’hélium 3.** La masse réduite vaut $3m_p/2$ et le produit des numéros atomiques vaut 4. Le rapport prévu est $b_3/b_1\simeq48$.

On en déduit aussi $b_3/b_2\simeq36$. Avec $b_1=38{,}65$, dans l’unité du tableau,

$$
\begin{aligned}
\frac43 b_1&\simeq 51{,}53\\
48 b_1&=1\,855{,}2.
\end{aligned}
$$

Pour la dernière paire, le calcul mental peut se faire en retranchant $2b_1$ de $50b_1$. Les valeurs tabulées donnent aussi $b_3/b_2\simeq35{,}5$, proche de 36.

La table indique 51,52 et 1 828. **Le modèle reproduit $b_2$ à mieux que 0,1 % et surestime $b_3$ d’environ 1,5 %.** La comparaison porte sur l’exponentielle dominante et laisse indéterminés les préfacteurs $a_i$.

> [!METHODE]
> Dans la dernière réaction, le produit des numéros atomiques vaut 4. Il intervient au carré dans l’énergie de Gamow et la masse réduite est trois fois celle de la première paire. Cela explique le facteur 48. Les produits de la réaction n’interviennent pas dans le calcul de la barrière d’entrée.

## II – Rendement énergétique d’une machine thermique à sa puissance maximale

On utilisera les températures absolues, avec $T_1>T_2$. Pour comparer les modèles, on commence par établir une formule valable quelle que soit la cause d’irréversibilité.

**Rappel de cours.** Sur un cycle, les variations des fonctions d’état sont nulles. La chaleur et le travail sont des transferts et leur bilan peut comporter des termes non nuls. Une source idéale qui reçoit algébriquement la chaleur $q$ à la température constante $T$ voit son entropie varier de $q/T$.

### Q21

> [!INDICATION]
> Identifier ce que le moteur fournit à l’utilisateur et ce qu’il prélève à la source chaude pendant le même cycle.

#### Solution

On compte positivement la chaleur $Q$ reçue de la source chaude et le travail $W$ fourni à l’extérieur. Le rendement est la fraction de l’énergie thermique reçue convertie en travail utile.

$$\boxed{\eta=\frac{W}{Q}.}$$

Comme $W$ et $Q$ ont la même unité, $\eta$ est sans dimension. Si l’on adopte la convention thermodynamique du travail reçu par le système, ce travail reçu vaut ici $-W$.

### Q22

> [!INDICATION]
> Noter la chaleur rejetée en précisant son signe. Quelles fonctions d’état retrouvent leur valeur initiale à chaque cycle ?

> [!INDICATION]
> À chaleur reçue fixée, utiliser le second principe pour borner la chaleur rejetée.

#### Solution

Soit $Q_f$ la chaleur cédée à la source froide, comptée positivement. Sur un cycle, les variations d’énergie interne et d’entropie de la machine sont nulles. La source chaude cède $Q$ et son entropie diminue de $Q/T_1$. La source froide gagne $Q_f$ et son entropie augmente de $Q_f/T_2$. En incluant les sources, le seul échange avec l’extérieur est du travail, qui ne transfère pas d’entropie.

Le premier principe pour le moteur et le second pour l’ensemble machine et sources donnent

$$
\begin{aligned}
W&=Q-Q_f\\
S_c&=\frac{Q_f}{T_2}-\frac{Q}{T_1}.
\end{aligned}
$$

Comme $S_c\geq 0$, la chaleur rejetée est au moins $QT_2/T_1$. Le travail maximal à $Q$ fixé est atteint pour un cycle réversible.

$$\boxed{W_{\max}=Q\left(1-\frac{T_2}{T_1}\right)}$$

$$\boxed{\eta_0=1-\frac{T_2}{T_1}.}$$

> [!PIEGE]
> La machine retrouve son état initial même si elle est irréversible. La variation de son entropie est alors nulle, tandis que l’entropie de l’ensemble machine et sources augmente. La confusion entre ces deux systèmes conduirait à imposer d’emblée le rendement de Carnot.

## Premier modèle – Transfert thermique

Le dispositif comprend un contact thermique et un moteur réversible. On fait varier la température intermédiaire $T_3$. Elle détermine simultanément le débit de chaleur à l’entrée et la fraction de cette chaleur transformée en travail.

### Q23

> [!INDICATION]
> Vérifier l’unité de la conductance thermique. Comment passer du débit de chaleur à une énergie transférée ?

#### Solution

La puissance thermique $G_{\mathrm{th}}(T_1-T_3)$ est constante. Pendant un cycle, la source solide fournit donc

$$\boxed{Q=G_{\mathrm{th}}\tau(T_1-T_3).}$$

Le produit d’une conductance en $\mathrm{W\,K^{-1}}$ par une différence de température est en watts. La multiplication par la durée en secondes fournit bien une énergie en joules.

### Q24

> [!INDICATION]
> Identifier les deux températures effectivement vues par le moteur réversible.

#### Solution

Le moteur réversible reçoit $Q$ du fluide à $T_3$ et rejette de la chaleur à $T_2$. Son rendement de Carnot vaut $1-T_2/T_3$. Par suite,

$$\boxed{W=G_{\mathrm{th}}\tau(T_1-T_3)\left(1-\frac{T_2}{T_3}\right).}$$

> [!PIEGE]
> Le fluide reçoit du solide la chaleur qu’il transmet au moteur. L’énergie transportée est la même aux deux étapes, mais le moteur reçoit cette énergie à une température plus basse que celle du solide. Employer directement $\eta_0$ effacerait l’irréversibilité du contact.

### Q25

> [!INDICATION]
> Former la puissance moyenne sur un cycle. Examiner ses valeurs aux bornes du domaine moteur avant de dériver.

> [!INDICATION]
> Développer le produit pour séparer les termes constants, le terme linéaire et le terme inverse.

#### Solution

La puissance extraite $\mathcal P=W/\tau$ vaut

$$\mathcal P(T_3)=G_{\mathrm{th}}\left(T_1+T_2-T_3-\frac{T_1T_2}{T_3}\right).$$

Elle est positive entre $T_2$ et $T_1$ et nulle aux deux bornes. Ses dérivées sont

$$
\begin{aligned}
\mathcal P'(T_3)&=G_{\mathrm{th}}\left(\frac{T_1T_2}{T_3^2}-1\right)\\
\mathcal P''(T_3)&=-\frac{2G_{\mathrm{th}}T_1T_2}{T_3^3}.
\end{aligned}
$$

La courbe est **strictement concave, avec un unique maximum intérieur**.

```text
   Puissance
    ↑             •••●••••
    │           ••   ┆    •••
    │         ••     ┆       ••
    │        •       ┆         ••
    │       •        ┆           ••
    │      •         ┆             ••
    │     •          ┆               •
    │    •           ┆                •
    │   •            ┆                 ••
    │   •            ┆                   •
    └──●─────────────┬────────────────────●─→ T₃
      T₂            T₃*                  T₁
```

Les zéros ont deux origines distinctes. Pour $T_3=T_2$, le fluide reçoit de la chaleur, mais le rendement du moteur est nul. Pour $T_3=T_1$, c’est la puissance thermique qui s’annule. Entre les deux, la dérivée est d’abord positive, puis négative.

### Q26

> [!INDICATION]
> Suivre séparément le rendement du moteur réversible et le débit de chaleur apporté au fluide.

> [!INDICATION]
> Que devient chacun des termes du quotient $W/Q$ quand le solide et le fluide se rapprochent de l’équilibre thermique ?

#### Solution

Pour $T_3<T_1$ dans le domaine moteur,

$$\boxed{\eta(T_3)=1-\frac{T_2}{T_3}.}$$

La dérivée $T_2/T_3^2$ est positive et décroissante. Le rendement croît donc de zéro en $T_2$ vers $\eta_0$ en $T_1$, avec une courbe concave.

```text
   η
 η₀ ↑· · · · · · · · · · · · · · · · · •••○
    │                            ••••••
    │                        ••••
    │                   •••••
    │                •••
    │             •••
    │          •••
    │       •••
    │     ••
    │   ••
    └──●──────────────────────────────────┬─→ T₃
      T₂                                 T₁
```

Quand $T_3$ tend vers $T_1$, la puissance thermique reçue tend vers zéro. **Le rendement tend vers celui de Carnot à puissance nulle.** À égalité des températures, pour une durée finie, le quotient $W/Q$ est indéfini puisque les deux énergies sont nulles.

On peut également garder $Q$ fixé et laisser la durée s’adapter. Il faut alors attendre un temps $\tau=Q/[G_{\mathrm{th}}(T_1-T_3)]$ qui tend vers l’infini. Un travail non nul par cycle est ainsi compatible avec une puissance tendant vers zéro.

### Q27

> [!INDICATION]
> Exploiter le signe et le zéro de la dérivée calculée en Q25. Vérifier la position du point stationnaire par rapport aux températures des sources.

#### Solution

D’après Q25, l’annulation de la dérivée impose $(T_3^*)^2=T_1T_2$. La racine positive appartient à l’intervalle moteur et la concavité assure le maximum.

$$\boxed{T_3^*=\sqrt{T_1T_2}.}$$

La puissance correspondante vaut

$$\mathcal P_{\max}=G_{\mathrm{th}}\left(\sqrt{T_1}-\sqrt{T_2}\right)^2.$$

> [!METHODE]
> À l’optimum, les deux rapports $T_3^*/T_1$ et $T_2/T_3^*$ sont égaux. Cette propriété de la moyenne géométrique permet de simplifier le rendement de Q28 et l’écart thermique relatif de Q35.

### Q28

> [!INDICATION]
> Évaluer le rendement de Q26 à la température trouvée en Q27 en conservant les températures absolues.

#### Solution

En évaluant $1-T_2/T_3$ à la température optimale, on obtient

$$\boxed{\eta_1=1-\sqrt{\frac{T_2}{T_1}}.}$$

Le rapport $T_2/T_1$ est compris entre zéro et un. Sa racine carrée est donc plus grande que lui. En la retranchant de l’unité, on obtient bien un rendement strictement inférieur à $\eta_0$.

### Q29

> [!INDICATION]
> Éliminer le rapport des températures grâce à Q22. Étudier la pente de la courbe aux deux bornes.

> [!INDICATION]
> Pour obtenir l’équivalent en zéro, développer la racine carrée ou multiplier par l’expression conjuguée.

#### Solution

Puisque $T_2/T_1=1-\eta_0$,

$$\boxed{\eta_1=1-\sqrt{1-\eta_0}.}$$

La dérivée $1/(2\sqrt{1-\eta_0})$ croît de $1/2$ à $+\infty$. La courbe est croissante et convexe, sous la première bissectrice, avec une tangente verticale au point limite $(1,1)$.

```text
   η₁
  1 ↑· · · · · · · · · · · · · · · · · · ·○
    │                                     •
    │                                   ••
    │                                 ••
    │                              •••
    │                          ••••
    │                     •••••
    │                •••••
    │          ••••••
    │   •••••••
    ●•••──────────────────────────────────┬─→ η₀
   0                                      1
```

Au voisinage de zéro, le développement de la racine donne

$$\eta_1=\frac{\eta_0}{2}+\frac{\eta_0^2}{8}+O(\eta_0^3).$$

En particulier, **$\eta_1\sim\eta_0/2$** lorsque $\eta_0$ tend vers zéro.

On peut retrouver le premier terme sans développement limité. En multipliant par la quantité conjuguée, on obtient

$$\frac{\eta_1}{\eta_0}=\frac{1}{1+\sqrt{1-\eta_0}}.$$

Le dénominateur tend vers 2, ce qui confirme la pente de départ du tracé.

## Deuxième modèle – Création d’entropie

La grandeur réglable est désormais la durée $\tau$. À partir de Q32 on compare des cycles qui reçoivent tous la même énergie $Q$. Le débit de chaleur reçu change donc quand la durée change.

### Q30

> [!INDICATION]
> Distinguer l’entropie créée sur un cycle de l’entropie créée par unité de temps. Examiner des cycles de plus en plus lents.

#### Solution

La loi $S_c=\Sigma/\tau$ fait décroître l’entropie créée **par cycle** quand on ralentit le fonctionnement. Elle tend vers zéro dans la limite des cycles infiniment lents. Le second principe impose

$$\boxed{\Sigma\geq 0.}$$

L’unité de $\Sigma$ est $\mathrm{J\,s\,K^{-1}}$. Pour $\Sigma>0$, la divergence prédite aux temps très courts indique une limite du modèle.

**Rappel de cours.** La production moyenne d’entropie par unité de temps vaut $S_c/\tau$, donc $\Sigma/\tau^2$ ici. Le second principe en fixe le signe. La dépendance particulière en durée relève d’une hypothèse physique que Q35 permettra de tester.

### Q31

> [!INDICATION]
> Reprendre les deux bilans de Q22 en conservant le terme de création d’entropie. Éliminer la chaleur rejetée.

#### Solution

Le bilan d’entropie de Q22 donne $Q_f=T_2(Q/T_1+\Sigma/\tau)$. En retranchant cette chaleur de $Q$, on trouve

$$\boxed{W=Q\left(1-\frac{T_2}{T_1}\right)-\frac{T_2\Sigma}{\tau}.}$$

La création d’entropie réduit le travail disponible de $T_2S_c$.

Pourquoi la perte est-elle proportionnelle à la température froide ? À $Q$ fixé, l’entropie supplémentaire $S_c$ doit être évacuée vers la source froide pour retrouver l’état initial du moteur. Cela demande de lui céder une chaleur supplémentaire $T_2 S_c$, qui manque alors au travail fourni.

### Q32

> [!INDICATION]
> À énergie reçue fixée, former la puissance puis dériver par rapport à la durée. Quelle grandeur du numérateur dépend encore de cette durée ?

> [!INDICATION]
> Déterminer aussi la durée à laquelle le travail change de signe pour vérifier que le point stationnaire correspond à un moteur.

#### Solution

À $Q$ fixé, pour $\Sigma>0$ et $T_1>T_2$,

$$
\begin{aligned}
\mathcal P(\tau)&=\frac{Q\eta_0}{\tau}-\frac{T_2\Sigma}{\tau^2}\\
\mathcal P'(\tau)&=\frac{2T_2\Sigma-Q\eta_0\tau}{\tau^3}.
\end{aligned}
$$

La dérivée passe du signe positif au signe négatif en

$$\boxed{\tau_2=\frac{2T_2\Sigma}{Q\eta_0}.}$$

Cette durée est le double du seuil $T_2\Sigma/(Q\eta_0)$ au-delà duquel le travail est positif. Le maximum est donc bien dans le domaine moteur. Si $\Sigma=0$, la puissance décroît en $1/\tau$ sans maximum à durée finie.

Pour $\Sigma>0$, on peut contrôler le résultat en prenant la fréquence des cycles $f=1/\tau$ pour variable. La puissance s’écrit

$$\mathcal P(f)=Q\eta_0 f-T_2\Sigma f^2.$$

C’est une parabole tournée vers le bas. Son sommet est à mi-distance de ses deux zéros. On retrouve $f=1/\tau_2$ et la valeur maximale

$$\mathcal P_{\max}=\frac{(Q\eta_0)^2}{4T_2\Sigma}.$$

### Q33

> [!INDICATION]
> Évaluer la perte de travail en utilisant directement la condition qui annule la dérivée de la puissance.

#### Solution

À l’optimum, la perte $T_2\Sigma/\tau_2$ vaut $Q\eta_0/2$. Il reste la moitié du travail réversible, donc

$$\boxed{\eta_2=\frac{\eta_0}{2}.}$$

La valeur de $\Sigma$ règle la durée optimale. Si elle double, la machine doit mettre deux fois plus de temps à accomplir un cycle optimal. La perte par cycle à l’optimum reste alors inchangée, ce qui explique l’absence de $\Sigma$ dans $\eta_2$.

## Discussion

Les deux expressions du rendement à puissance maximale peuvent se comparer sans introduire de données numériques. Pour comprendre leur accord dans une certaine limite, on calculera ensuite l’entropie créée au contact du premier modèle.

### Q34

> [!INDICATION]
> Élever au carré la relation entre les deux rendements de Q29 après avoir isolé la racine.

> [!INDICATION]
> Pour qualifier l’irréversibilité, comparer l’entropie créée par cycle à l’entropie reçue de la source chaude.

#### Solution

De $1-\eta_0=(1-\eta_1)^2$ et de Q33, on déduit

$$\boxed{\eta_1-\eta_2=\frac{\eta_1^2}{2}.}$$

En effet, le développement du carré donne $\eta_0=2\eta_1-\eta_1^2$. Sa moitié est précisément $\eta_2$.

À puissance maximale, le premier modèle donne donc le rendement le plus élevé pour des sources de températures distinctes. Les deux prédictions coïncident au premier ordre lorsque $\eta_0\ll 1$, c’est-à-dire lorsque les températures sont proches en valeur relative.

Pour l’ensemble du dispositif, Q22 donne $T_2 S_c=Q(\eta_0-\eta)$. Pour rapporter l’entropie créée à l’entropie reçue, on en déduit

$$\frac{S_c}{Q/T_1}=\frac{\eta_0-\eta}{1-\eta_0}.$$

Aux deux optima, le numérateur tend vers zéro et le dénominateur vers l’unité. Il s’agit d’une **faible irréversibilité** à l’échelle de l’entropie reçue.

> [!PIEGE]
> Une faible entropie créée devant $Q/T_1$ peut coûter une part importante du travail disponible. Dans le second modèle, la moitié du travail réversible est perdue à l’optimum, même quand $\eta_0$ devient petit. Le travail réversible $Q\eta_0$ est alors lui-même très petit devant $Q$.

### Q35

> [!INDICATION]
> Localiser le seul transfert irréversible. Calculer les variations d’entropie associées à la même chaleur de part et d’autre du contact.

> [!INDICATION]
> Éliminer $T_3$ avec Q23. Faire apparaître l’écart relatif de température à l’interface.

> [!INDICATION]
> Pour discuter une dépendance en durée, reprendre la grandeur maintenue fixe en Q32.

#### Solution

Le moteur entre $T_3$ et $T_2$ est réversible. Seul le passage de la chaleur $Q$ du solide au fluide crée de l’entropie.

$$S_c=Q\left(\frac1{T_3}-\frac1{T_1}\right).$$

En remplaçant $T_3$ par $T_1-Q/(G_{\mathrm{th}}\tau)$, il vient

$$\boxed{S_c=\frac{Q^2}{G_{\mathrm{th}}\tau T_1^2}\left(1-\frac{Q}{G_{\mathrm{th}}\tau T_1}\right)^{-1}.}$$

La quantité qui mesure l’écart relatif des températures est

$$
\begin{aligned}
\epsilon&=\frac{T_1-T_3}{T_1}\\
&=\frac{Q}{G_{\mathrm{th}}\tau T_1}.
\end{aligned}
$$

À $Q$ fixé, il suffit de prendre $\tau\gg Q/(G_{\mathrm{th}}T_1)$ pour avoir $\epsilon\ll1$. Le facteur $(1-\epsilon)^{-1}$ est alors proche de l’unité. Ainsi

$$\boxed{S_c\simeq\frac{Q^2}{G_{\mathrm{th}}T_1^2}\frac1{\tau}.}$$

On retrouve le deuxième modèle avec $\Sigma=Q^2/(G_{\mathrm{th}}T_1^2)$. À l’optimum du premier, le petit paramètre vaut $1-T_3^*/T_1$, soit $\eta_1$. Cela explique l’accord de Q34 pour des sources proches.

> [!METHODE]
> Pour tester une loi en $1/\tau$, préciser ce qui reste fixé d’un cycle à l’autre. Si $T_3$ était maintenue fixe en même temps que $T_1$ et la conductance, la chaleur de Q23 serait proportionnelle à $\tau$. L’entropie créée par cycle serait alors elle aussi proportionnelle à $\tau$.

### Q36

> [!INDICATION]
> Comparer les deux dépenses nécessaires pour livrer une même énergie mécanique. Laquelle dépend de la durée de production ?

#### Solution

Si le combustible coûte $c$ par unité d’énergie thermique et si la construction amortie et le fonctionnement coûtent $F$ par unité de temps, le coût par unité d’énergie utile est

$$C=\frac{c}{\eta}+\frac{F}{\mathcal P}.$$

Si le combustible domine, on cherche à **maximiser le rendement** pour réduire la chaleur à fournir pour un travail donné. Si les coûts de construction et de fonctionnement dominent, on cherche à **maximiser la puissance** pour répartir ces coûts sur davantage d’énergie produite pendant la même durée.

Dans le cas d’un combustible très cher, la limite de Carnot à puissance nulle reste impropre à la production. Dès qu’un coût fixe subsiste, son montant par unité d’énergie devient très élevé au voisinage de cette limite. La réponse indique donc dans quel sens déplacer le point de fonctionnement.

### Q37

> [!INDICATION]
> Estimer le rapport des températures à l’aide d’une fraction simple, puis placer le rendement mesuré par rapport aux trois valeurs théoriques.

> [!INDICATION]
> Quelles conclusions dépendent de la validité d’un modèle particulier de pertes ?

#### Solution

Pour Sizewell B, $T_2/T_1=288/581$, soit un peu moins de $1/2$. Sans calculatrice, on écrit

$$\frac{288}{581}=\frac12\left(1-\frac5{581}\right).$$

La racine carrée est proche de $0{,}707(1-5/1162)$, soit $0{,}704$. Les expressions de Q22, Q28 et Q33 donnent

$$
\begin{aligned}
\eta_0&\simeq 0{,}504\\
\eta_1&\simeq 0{,}296\\
\eta_2&\simeq 0{,}252.
\end{aligned}
$$

Le rendement observé de 36 % **reste sous la borne de Carnot et dépasse les deux rendements calculés à puissance maximale**. Dans le premier modèle, il correspondrait à $T_3=T_2/(1-\eta)$, soit $450\,\mathrm K$, contre environ $409\,\mathrm K$ à puissance maximale. On serait sur la branche où augmenter le rendement réduit la puissance. Le seul rendement mesuré ne permet pas de situer l’optimum de la centrale réelle.

> [!METHODE]
> La borne de Carnot découle des deux principes et s’applique à toute machine ditherme entre ces températures. Les deux autres rendements dépendent de la loi de transfert ou de création d’entropie retenue. Pour établir expérimentalement un maximum de puissance, il faudrait comparer plusieurs régimes de marche.

## Bilan

**Du mouvement relatif au pic de Gamow.** Trois opérations successives expliquent le résultat. La décomposition de l’énergie cinétique fixe la masse de la particule fictive. Le changement de variable fait apparaître un facteur $1/\sqrt E$ dans la densité d’énergie. La vitesse de rencontre le compense en dimension un. Il reste la concurrence de deux exponentielles, qui sélectionne des protons d’énergie relative voisine de $6{,}6\,\mathrm{keV}$ dans le Soleil.

**Du bilan d’entropie à la puissance.** La formule $W=Q\eta_0-T_2S_c$ sépare le travail réversible et la perte liée aux irréversibilités. Pour optimiser la puissance, il faut encore diviser par la durée du cycle et préciser les paramètres indépendants. À chaleur fixée et pour un faible écart de température au contact, le premier modèle redonne la loi en $1/\tau$ du second. On comprend ainsi pourquoi les deux rendements coïncident au premier ordre.

**Pour s’entraîner à nouveau**, trois enchaînements suffisent à tester les points délicats.

- Q11 à Q14 — passer d’une distribution de vitesses à un nombre de rencontres par tranche d’énergie, en justifiant tous les facteurs.
- Q15 à Q18 — déduire d’une condition de stationnarité la position, la hauteur et la largeur relative d’un pic.
- Q31 à Q35 — isoler la perte de travail, trouver la durée optimale puis identifier le petit paramètre d’une approximation.

Un dernier contrôle consiste à expliquer sans dériver pourquoi $\Gamma$ s’annule aux deux extrémités du domaine des énergies et pourquoi la puissance du premier moteur s’annule aux deux températures limites. Dans chaque cas, c’est un facteur différent qui devient nul à chaque borne.
