# X-ENS MP — Physique 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

**Optomécanique en cavité.** Le faisceau qui entre dans une cavité de Fabry-Pérot pousse le miroir du fond. En se déplaçant, ce miroir change la longueur de la cavité et donc la quantité de lumière qu’elle stocke. Comment une même puissance incidente peut-elle alors donner deux puissances transmises différentes ?

- **Q1 à Q19.** À longueur fixée, les interférences entre ondes réfléchies sélectionnent des pulsations. On relie la largeur d’un pic au temps de vie des photons, puis on passe d’une relation en fréquence à une équation différentielle.
- **Q20 à Q34.** Le miroir mobile décale la résonance. Un bilan de quantité de mouvement donne la force optique. La comparaison des temps de réponse permet de l’exprimer en fonction de la position.
- **Q35 à Q42.** L’équilibre entre le ressort et la lumière donne une équation non linéaire. L’étude graphique, puis celle d’une fonction cubique, permettent d’interpréter le cycle d’hystérésis.

**Organisation des quatre heures.** Une répartition possible est de consacrer 1 h 35 à la cavité fixe, 1 h 15 aux questions 20 à 34 et 55 min aux équilibres. Il reste 15 min pour vérifier les signes, les unités et les tracés. Sans calculatrice, effectuer les simplifications littérales avant d’arrondir à un chiffre significatif.

La difficulté se concentre dans la largeur de résonance, la normalisation des champs et l’étude des seuils. Les questions 11 à 14, 20 à 21 et 25 à 27 sont de bons points de reprise. Les équations (19), (22) et (26) sont données et permettent d’avancer même si leur démonstration a posé problème.

## 1. Cavité résonante de longueur fixée

**Rappel de cours sur les ondes planes.** Avec la convention $e^{i\omega t}$, une propagation sur la distance $z$ vers la droite multiplie l’amplitude par $e^{-ikz}$. On note $\mathcal E$ l’amplitude complexe à l’origine et $E(z,t)$ le champ complexe dépendant de l’espace et du temps. Pour calculer une moyenne quadratique, on revient au champ réel.

$$\left\langle\left(\operatorname{Re}[\mathcal E e^{i\omega t}]\right)^2\right\rangle_t=\frac{|\mathcal E|^2}{2}.$$

En un point où plusieurs ondes cohérentes se superposent, il faut d’abord additionner leurs amplitudes locales.

### Q1

> [!INDICATION]
> Comparer la puissance d’une onde progressive à son amplitude électrique. Quel milieu trouve-t-on de chaque côté du miroir ?

#### Solution

Pour une onde progressive dans le vide, l’intensité moyenne vaut

$$I=\frac{\varepsilon_0 c}{2}|\mathcal E|^2.$$

Les ondes de part et d’autre d’un miroir sont dans le même milieu. Les rapports des puissances réfléchie et transmise à la puissance incidente sont donc respectivement $R\equiv\rho^2$ et $T\equiv\tau^2$. La relation $R+T=1$ traduit la **conservation de la puissance sur chaque miroir**, sans absorption ni diffusion hors des deux faisceaux.

> [!PIEGE]
> Le signe du coefficient de réflexion disparaît dans le calcul des puissances. Il reste essentiel pour les interférences entre amplitudes en Q3 et Q7.

### Q2

> [!INDICATION]
> Pour chaque sens de propagation possible en zone III, remonter le trajet de l’onde vers sa source.

#### Solution

Aucune source ni surface réfléchissante n’est présente au-delà de $M_2$. Une onde se propageant vers les $z$ décroissants en zone III arriverait de la droite. La seule onde admise est donc **l’onde transmise, progressive vers les $z$ croissants**, de phase $\omega(t-z/c)$ à une constante près.

### Q3

> [!INDICATION]
> À chaque miroir, inventorier les ondes qui arrivent sur ses deux faces et celles qui en repartent.

> [!INDICATION]
> Au second miroir, évaluer les exponentielles au même point avant d’appliquer les coefficients.

#### Solution

Posons $k\equiv\omega/c$. En $z=0$, l’onde allant vers la droite résulte de la transmission de l’onde incidente et de la réflexion interne de l’onde de retour.

$$\boxed{\mathcal E_+=\tau\mathcal E_i-\rho\mathcal E_-}$$

En $z=L$, les amplitudes locales des ondes rétrograde et transmise vérifient respectivement

$$\boxed{\mathcal E_-e^{ikL}=-\rho\mathcal E_+e^{-ikL}}$$

$$\boxed{\mathcal E_te^{-ikL}=\tau\mathcal E_+e^{-ikL}}$$

> [!METHODE]
> Donner à chaque onde une flèche. En $M_1$, deux flèches arrivent, l’une de la gauche et l’autre de la cavité. En $M_2$, une seule flèche arrive. Le coefficient $-\rho$ s’applique aux deux réflexions qui maintiennent la lumière dans la cavité.

### Q4

> [!INDICATION]
> Éliminer l’onde de retour entre les deux relations de réflexion.

> [!INDICATION]
> Chercher le facteur qui multiplie une amplitude après un aller-retour complet.

#### Solution

La deuxième relation donne $\mathcal E_-=-\rho e^{-2ikL}\mathcal E_+$. Sa substitution dans la première conduit à

$$(1-Re^{-2ikL})\mathcal E_+=\tau\mathcal E_i.$$

Comme $\mathcal E_t=\tau\mathcal E_+$, le coefficient de transmission en amplitude de la cavité est

$$\boxed{\Theta(\omega)\equiv\frac{T}{1-R\exp(-2i\omega L/c)}}.$$

On en déduit les trois amplitudes demandées.

$$\boxed{\mathcal E_+=\frac{\Theta(\omega)}{\sqrt T}\mathcal E_i}$$

$$\boxed{\mathcal E_-=-\sqrt{\frac RT}\,\Theta(\omega)e^{-2i\omega L/c}\mathcal E_i}$$

$$\boxed{\mathcal E_t=\Theta(\omega)\mathcal E_i}$$

**Vérification par les trajets.** La première onde transmise a franchi deux miroirs et porte le facteur $\tau^2$. Chaque trajet supplémentaire ajoute deux réflexions internes et une propagation sur $2L$. En faisant parcourir à $j$ tous les entiers à partir de zéro, on obtient

$$\frac{\mathcal E_t}{\mathcal E_i}=T\sum_j\left(Re^{-2ikL}\right)^j.$$

Cette série géométrique converge pour $R<1$. Les phases restent référencées à l’origine, ce qui explique l’absence d’un facteur de simple traversée dans le premier terme.

### Q5

> [!INDICATION]
> Utiliser le produit du dénominateur par son conjugué.

> [!INDICATION]
> Faire apparaître le carré d’un sinus, puis repérer les extrema et les abscisses à mi-hauteur sur une période.

#### Solution

Avec $x\equiv\omega L/c$, le carré du module du dénominateur vaut

$$|1-Re^{-2ix}|^2=(1-R)^2+4R\sin^2 x.$$

Puisque $1-R=T$, on obtient la fonction d’Airy

$$\boxed{|\Theta(\omega)|^2=\frac{1}{1+(4R/T^2)\sin^2 x}}.$$

Pour $R=0{,}9$, le coefficient $4R/T^2$ vaut exactement $360$. La courbe, paire et de période $\pi$, décroît de $1$ à $1/361$ sur $[0,\pi/2]$, puis remonte symétriquement. Les minima valent environ $3\times10^{-3}$ et restent positifs. Voici l’allure de $|\Theta|^2$ sur deux périodes.

```text
  1 │*                             *                             *
    │|                             |                             |
    │|                             |                             |
    │|                             |                             |
    │|                             |                             |
    │|                             |                             |
    │ *                           * *                           *
    │ |                           | |                           |
  0 │  ***************************   ***************************
    └┬──────────────┬──────────────┬──────────────┬──────────────┬→ x
     0             π/2             π            3π/2            2π
```

Les points à mi-hauteur vérifient $\sin^2 x=1/360$. Ils se trouvent à environ $5\times10^{-2}$ de chaque sommet en abscisse réduite.

> [!METHODE]
> Pour dessiner un pic aussi étroit, placer d’abord le minimum à mi-distance des sommets. À cette échelle, la base du pic paraît presque confondue avec l’axe. Un agrandissement horizontal autour d’un sommet ferait apparaître les deux points de demi-transmission.

### Q6

> [!INDICATION]
> Rechercher les déphasages pour lesquels les contributions de deux tours successifs s’ajoutent en phase.

#### Solution

Pour $0<R<1$, le dénominateur est minimal si $\sin x=0$. Les deux réflexions internes apportent ensemble un facteur réel positif et la propagation sur un aller-retour déphase alors de $2n\pi$. D’où

$$\boxed{\omega_n=\frac{n\pi c}{L}}.$$

La valeur $n=0$ est un maximum formel à fréquence nulle. Pour les modes optiques, $n\geqslant1$ et $2L=n\lambda_n$. À ces résonances, $\Theta(\omega_n)=1$. La cavité symétrique sans pertes réalise la **transmission intégrale** de la puissance incidente.

**Contrôle sur l’onde réfléchie.** Les deux contributions qui repartent vers la gauche au premier miroir vérifient

$$\mathcal E_r=\rho\mathcal E_i+\tau\mathcal E_-.$$

À résonance, l’expression de Q4 donne $\tau\mathcal E_-=-\rho\mathcal E_i$. La réflexion directe est donc annulée par le champ ressortant de la cavité. Cela explique pourquoi deux miroirs très réfléchissants peuvent ensemble laisser passer toute la lumière.

### Q7

> [!INDICATION]
> Former l’amplitude électrique en un même point de la cavité avec les deux sens de propagation.

> [!INDICATION]
> Factoriser l’onde allant vers la droite avant de calculer le module.

#### Solution

L’intensité locale d’interférence est ici $I_{\mathrm{II}}(z)\equiv\varepsilon_0 c\langle\|\vec E_{\mathrm{II}}(z,t)\|^2\rangle_t$. L’amplitude électrique totale s’écrit

$$\mathcal E_{\mathrm{II}}(z)=\mathcal E_+e^{-ikz}\left(1-\sqrt R\,e^{2ik(z-L)}\right).$$

La moyenne du carré du champ réel introduit un facteur $1/2$. Avec l’amplitude de Q4, il vient

$$\boxed{I_{\mathrm{II}}(z)=\frac{|\Theta(\omega)|^2}{T}\,\mathcal L(\omega,z)I_i}$$

$$\boxed{\mathcal L(\omega,z)=1+R-2\sqrt R\cos\!\left(\frac{2\omega(z-L)}{c}\right)}.$$

Le flux net moyen d’énergie suivant $Oz$ est, lui, la différence des intensités progressives. Il vaut $(1-R)I_i|\Theta|^2/T$, soit **$I_i|\Theta|^2$ indépendamment de $z$**.

**Rappel de cours sur le vecteur de Poynting.** Notons $U$ et $V$ les amplitudes électriques locales des deux ondes, avec leurs phases spatiales. Leurs contributions au champ magnétique ont des signes opposés. On a

$$\mathcal E_x=U+V$$

$$c\mathcal B_y=U-V.$$

La moyenne du flux fait donc apparaître la partie réelle de $(U+V)(U^*-V^*)$. Les deux termes croisés ont une somme imaginaire pure. Ils disparaissent du flux moyen, alors qu’ils restent dans $|U+V|^2$.

> [!PIEGE]
> Les franges de la question suivante sont celles du champ électrique. L’absence de perte dans le vide impose simultanément que le flux d’énergie net traversant une section soit constant.

### Q8

> [!INDICATION]
> Introduire la coordonnée réduite et utiliser la condition de résonance.

> [!INDICATION]
> Placer d’abord les positions où les deux champs sont en opposition, puis celles où ils sont en phase.

#### Solution

Pour $u\equiv z/L$, la périodicité du cosinus donne

$$\boxed{\mathcal L(\omega_n,z)=(1-\sqrt R)^2+4\sqrt R\sin^2(n\pi u)}.$$

Les minima sont en $u=j/n$ pour les entiers de $0$ à $n$. Entre deux minima consécutifs, le maximum est en $u=(2j+1)/(2n)$.

Le minimum vaut $(1-\sqrt R)^2$ et le maximum $(1+\sqrt R)^2$. Les trois profils ci-dessous se lisent avec les deux échelles verticales suivantes.

- **Pour $R=0{,}9$**, le minimum vaut $T^2/(1+\sqrt R)^2$, soit environ $3\times10^{-3}$. Le maximum vaut environ $4$.
- **Pour $R=1$**, les deux valeurs extrêmes sont exactement $0$ et $4$.

```text
n = 1
max │                    *********
    │                ****         ****
    │            ****                 ****
    │         ***                         ***
    │     ****                               ****
min │*****                                       *****
    └┬───────────────────────┬───────────────────────┬→ u
     0                      1/2                      1

n = 2
max │          *****                   *****
    │        **     **               **     **
    │      **         **           **         **
    │     *             *         *             *
    │   **               **     **               **
min │***                   *****                   ***
    └┬───────────┬───────────┬───────────┬───────────┬→ u
     0          1/4         1/2         3/4          1

n = 3
max │       ***             ***             ***
    │      *   *           *   *           *   *
    │    **     **       **     **       **     **
    │   *         *     *         *     *         *
    │  *           *   *           *   *           *
min │**             ***             ***             **
    └┬───────┬───────┬───────┬───────┬───────┬───────┬→ u
     0      1/6     1/3     1/2     2/3     5/6      1
```

Pour $R=1$, les ondes opposées sont d’égale amplitude et $\mathcal L$ se réduit à $4\sin^2(n\pi u)$. C’est une **onde stationnaire** avec des nœuds électriques aux deux miroirs. Ce cas décrit un mode libre de la cavité fermée. À transmission nulle, le champ extérieur ne peut l’alimenter et la formule de Q7 en $1/T$ ne s’applique plus.

> [!METHODE]
> La petite valeur au minimum est sensible aux arrondis. Écrire $1-\sqrt R=T/(1+\sqrt R)$ avant d’utiliser l’approximation numérique proposée pour la racine carrée. On évite ainsi de soustraire deux nombres voisins.

### Q9

> [!INDICATION]
> Mesurer l’écart au sommet du pic par une phase sans dimension.

> [!INDICATION]
> Pour l’amplitude, développer le dénominateur complexe. Pour la puissance, repartir du résultat exact de Q5.

> [!INDICATION]
> Repérer les deux abscisses pour lesquelles la puissance vaut la moitié de son maximum.

#### Solution

Posons $\delta\equiv\omega-\omega_n$ et $s\equiv\delta L/c$. Pour $|s|\ll1$, la phase d’aller-retour se réduit à $2s$ modulo $2\pi$. On développe le dénominateur complexe.

$$1-Re^{-2is}=T+2iRs+2Rs^2+O(s^3).$$

À l’ordre un dans ce dénominateur,

$$\boxed{\Theta(\omega)\simeq\frac{T}{T+2iR(\omega-\omega_n)L/c}}.$$

Pour calculer le module carré à l’ordre deux, il faut conserver aussi le terme réel $2Rs^2$. On peut directement remplacer $\sin^2s$ par $s^2$ en Q5. On trouve le profil lorentzien

$$\boxed{|\Theta(\omega)|^2\simeq\frac{1}{1+4\left(\dfrac{\omega-\omega_n}{\Delta\omega_{1/2}}\right)^2}}$$

$$\boxed{\Delta\omega_{1/2}=\frac{cT}{L\sqrt R}}.$$

Les deux pulsations de demi-transmission sont à une distance $\Delta\omega_{1/2}/2$ du centre. Le paramètre est la **largeur totale à mi-hauteur du pic approché**. Ce calcul est pertinent sur toute la largeur si le pic est étroit. Pour $T\ll1$,

$$\boxed{\Delta\omega_{1/2}\simeq\frac{cT}{L}}.$$

**Pourquoi garder deux ordres différents ?** Le carré du terme imaginaire du dénominateur fournit $4R^2s^2$. Le double produit du terme constant par le terme réel du second ordre apporte aussi une contribution, $4TRs^2$. Leur somme est $4Rs^2$ puisque $R+T=1$. La seule approximation complexe d’ordre un conduirait à une largeur de $cT/(LR)$, équivalente seulement dans la limite de forte réflectivité.

On peut vérifier le domaine de l’approximation avec la courbe exacte. À mi-hauteur, $|\sin s|=T/(2\sqrt R)$. Si le membre de droite ne dépasse pas l’unité, la largeur exacte est donc

$$\Delta\omega_{\mathrm{exacte}}=\frac{2c}{L}\arcsin\!\left(\frac{T}{2\sqrt R}\right).$$

Le développement de l’arc sinus redonne la largeur de Q9. Pour des miroirs très peu réfléchissants, le minimum de transmission peut même rester au-dessus de la demi-hauteur.

### Q10

> [!INDICATION]
> Penser à la courbe de résonance en intensité d’un circuit électrique série. Quelle grandeur sans dimension permet de comparer deux pics centrés à des fréquences très différentes ?

#### Solution

Le courant d’un circuit RLC série excité en tension et la vitesse d’un oscillateur mécanique amorti soumis à une force périodique présentent aussi une résonance. Au voisinage d’un mode isolé, la puissance a la même allure lorentzienne. Par analogie, pour le mode $n$,

$$\boxed{Q_n\equiv\frac{\omega_n}{\Delta\omega_{1/2}}}$$

$$Q_n\simeq\frac{n\pi\sqrt R}{T}.$$

Le facteur de qualité est l’inverse de la largeur relative du pic. **Un grand facteur de qualité traduit une forte sélectivité et une faible perte relative d’énergie par période.**

**Rappel de cours sur la résonance en courant.** Dans un circuit série de résistance $r$, inductance $L_e$ et capacité $C_e$, la puissance dissipée à tension imposée, rapportée à son maximum, s’écrit

$$\frac{P(\omega)}{P_{\max}}=\frac{1}{1+\left[(L_e\omega-1/(C_e\omega))/r\right]^2}.$$

À la résonance $\omega_0=1/\sqrt{L_e C_e}$, la réactance s’annule et sa dérivée vaut $2L_e$. Le développement local donne une largeur $r/L_e$, donc un facteur de qualité $L_e\omega_0/r$. En optique, on applique le même raisonnement autour de chaque mode.

> [!PIEGE]
> Le rapport de l’espacement entre deux pics à leur largeur est la finesse. Il diffère du facteur de qualité du mode $n$ par un facteur $n$, car le centre du mode est à $n$ fois cet espacement.

### Q11

> [!INDICATION]
> Identifier la distance et la vitesse pour une traversée simple.

#### Solution

Le photon parcourt à la vitesse $c$ la distance séparant les deux miroirs. La durée d’une traversée est donc

$$\boxed{\Delta t=\frac Lc}.$$

### Q12

> [!INDICATION]
> Suivre un photon qui commence entre les deux miroirs. Après sa première rencontre, quelle distance reste-t-il à parcourir avant la suivante ?

#### Solution

Deux rencontres successives avec les miroirs sont séparées par une traversée. Il y a donc **une seule rencontre** pendant $\Delta t$, soit un rebond si le photon est réfléchi, et une sortie s’il est transmis.

> [!PIEGE]
> Pendant un aller-retour, il y a deux occasions de sortie, mais la durée est aussi deux fois plus grande. Mélanger le nombre de rencontres d’un aller-retour et la durée d’une traversée doublerait le taux de perte.

### Q13

> [!INDICATION]
> Associer à la rencontre de Q12 les deux issues du modèle probabiliste.

#### Solution

Quel que soit le miroir rencontré, la probabilité de transmission est $T$. À l’unique rencontre de Q12, on a donc

$$\boxed{\mathbb P(\text{sortie pendant }\Delta t)=T}.$$

### Q14

> [!INDICATION]
> Pour chaque photon initial, attribuer la valeur un s’il sort et zéro sinon. Prendre la moyenne de la somme.

#### Solution

Chacun des $n_{\mathrm{ph}}(t)$ photons présents initialement a la même probabilité de sortie. Le nombre moyen de photons sortis pendant la traversée vaut

$$\boxed{\langle N_{\mathrm{sortis}}\rangle=Tn_{\mathrm{ph}}(t)}.$$

Lorsque ce nombre est grand et les sorties indépendantes, les fluctuations relatives sont négligeables.

Pour quantifier l’approximation, la variance du nombre de sorties indépendantes est $n_{\mathrm{ph}}T(1-T)$. Le rapport de l’écart type à la moyenne vaut donc

$$\frac{\sigma_N}{\langle N_{\mathrm{sortis}}\rangle}=\sqrt{\frac{1-T}{n_{\mathrm{ph}}T}}.$$

C’est le nombre attendu de sorties qui doit être grand pour obtenir une bonne précision relative lorsque $T$ est petit.

### Q15

> [!INDICATION]
> Convertir un nombre de photons perdus en une variation signée d’énergie.

> [!INDICATION]
> Comparer la perte relative par unité de temps au résultat spectral de Q9 dans leur domaine commun de validité.

#### Solution

Chaque photon porte l’énergie $\hbar\omega$. En isolant les pertes, on obtient

$$\boxed{E_{\mathrm{em}}(t)=n_{\mathrm{ph}}(t)\hbar\omega}$$

$$\boxed{(\Delta E_{\mathrm{em}})_{\mathrm{pertes}}\simeq-T E_{\mathrm{em}}(t)}.$$

Pour une faible perte par traversée, la division par $L/c$ donne, dans l’approximation continue,

$$\left(\frac{dE_{\mathrm{em}}}{dt}\right)_{\mathrm{pertes}}\simeq-\frac{cT}{L}E_{\mathrm{em}}.$$

Avec la définition du taux de perte de l’énoncé,

$$\boxed{\gamma\simeq\frac{cT}{L}}.$$

On retrouve donc, pour $T\ll1$,

$$\boxed{\gamma\simeq\Delta\omega_{1/2}}.$$

L’énergie de la cavité non alimentée décroît alors exponentiellement, avec un temps caractéristique $1/\gamma$.

**Contrôle sans passage immédiat à la dérivée.** En l’absence d’apport extérieur, l’énergie moyenne restante est multipliée par $R$ à chaque traversée. Après $j$ traversées,

$$E_{\mathrm{em}}(jL/c)=R^jE_{\mathrm{em}}(0).$$

L’exponentielle qui passe par ces valeurs a pour taux de décroissance

$$\gamma_{\mathrm{discret}}=-\frac{c}{L}\ln R.$$

Avec $R=1-T$, le développement de $-\ln(1-T)$ commence par $T$. Cela justifie l’approximation continue. Sur une période optique, la fraction d’énergie perdue est alors voisine de $2\pi/Q_n$.

> [!METHODE]
> Lorsqu’une énergie est proportionnelle au carré d’une amplitude, sa constante de décroissance exponentielle est le double de celle de l’amplitude. Ce point fixe le coefficient du champ en Q17 et Q18.

### Q16

> [!INDICATION]
> Vérifier la relation de dispersion pour chaque onde et invoquer une propriété des équations de Maxwell dans le vide.

#### Solution

À chaque composante électrique transverse se propageant vers les $z$ croissants on associe le champ magnétique $\vec e_z\wedge\vec E/c$. Cette paire satisfait les équations de Maxwell dans le vide puisque $k=\omega/c$. Ces équations sont **linéaires**. La superposition intégrale des paires, puis la prise de la partie réelle, fournissent encore une solution.

### Q17

> [!INDICATION]
> Repérer le mode couvert par le paquet, puis éliminer le dénominateur du coefficient reliant les amplitudes de Q4.

> [!INDICATION]
> Faire apparaître le taux de perte de Q15 dans le terme indépendant du désaccord.

#### Solution

La bande du paquet est étroite devant l’espacement $\pi c/L$ des modes. Sur cette bande, on applique Q4 et Q9 autour de $\omega_c$.

$$\left[T+2iR\frac Lc(\omega-\omega_c)\right]\mathcal E_+(\omega)\simeq\sqrt T\,\mathcal E_i(\omega).$$

En prenant $R\simeq1$ dans le terme de désaccord et en multipliant par $c/(2L)$, la relation devient

$$\boxed{\left[\frac{\gamma}{2}+i(\omega-\omega_c)\right]\mathcal E_+(\omega)\simeq\sqrt{\frac{\gamma c}{4L}}\,\mathcal E_i(\omega)}.$$

L’identité utilisée pour le second membre se vérifie en remplaçant $\gamma$ par $cT/L$.

$$\frac{c\sqrt T}{2L}=\sqrt{\frac{(cT/L)c}{4L}}.$$

> [!PIEGE]
> Dans le terme constant $1-R$, conserver le petit écart à l’unité. Le supprimer reviendrait à effacer toute perte dans la cavité, précisément l’effet dont on cherche le taux.

### Q18

> [!INDICATION]
> Effectuer la même superposition que dans les équations (17) et (18). À quelle opération sur le champ correspond une multiplication du spectre par $i\omega$ ?

#### Solution

On multiplie la relation spectrale par $e^{i\omega(t-z/c)}/\sigma$ et on intègre en $\omega$. À $z$ fixé, le terme en $i\omega$ donne

$$\frac{1}{\sigma}\int i\omega\mathcal E_+(\omega)e^{i\omega(t-z/c)}\,d\omega=\frac{\partial E_+}{\partial t}.$$

Les autres termes sont proportionnels aux champs. On obtient bien l’équation (19).

$$\boxed{\frac{\partial E_+}{\partial t}\simeq-\left(\frac{\gamma}{2}-i\omega_c\right)E_++\sqrt{\frac{\gamma c}{4L}}\,E_i}$$

**Vérification du signe.** Si l’on coupe l’injection, le champ complexe libre à position fixée s’écrit

$$E_+(z,t)=E_+(z,0)e^{-\gamma t/2}e^{i\omega_ct}.$$

On retrouve la convention de phase choisie dans le sujet et la décroissance en $e^{-\gamma t}$ du carré du module.

### Q19

> [!INDICATION]
> Utiliser le nombre de demi-longueurs d’onde qui tiennent entre les miroirs.

> [!INDICATION]
> Simplifier le rapport qui définit le facteur de qualité avant de remplacer les lettres par des nombres.

#### Solution

Pour $n=3000$, la résonance de Q6 et la condition sur le nombre de demi-longueurs d’onde donnent

$$\omega_{3000}=\frac{3000\pi c}{L}$$

$$\boxed{\omega_{3000}\simeq3\times10^{15}\ \mathrm{rad\,s^{-1}}}$$

$$\lambda_{3000}=\frac{2L}{3000}$$

$$\boxed{\lambda_{3000}\simeq6\times10^{-7}\ \mathrm m}.$$

Il s’agit de **lumière visible, dans l’orangé**. Avec $T=10^{-2}$, les expressions de Q9 et Q10 conduisent à

$$\Delta\omega_{1/2}\simeq\frac{cT}{L}$$

$$\boxed{\Delta\omega_{1/2}\simeq3\times10^9\ \mathrm{rad\,s^{-1}}}$$

$$Q_{3000}\simeq\frac{3000\pi}{T}$$

$$\boxed{Q_{3000}\simeq9\times10^5}.$$

Malgré une largeur absolue de l’ordre de $10^9\ \mathrm{rad\,s^{-1}}$, la largeur relative n’est que de l’ordre du millionième. La sélectivité est bien supérieure à celle de circuits RLC usuels de travaux pratiques, dont le facteur de qualité est souvent de l’ordre de quelques dizaines.

> [!METHODE]
> Pour le calcul mental, écrire $L=9\times10^{-4}\ \mathrm m$. Avec les approximations de l’énoncé, l’intervalle $\pi c/L$ vaut environ $10^{12}\ \mathrm{rad\,s^{-1}}$. Le multiplier par l’indice donne la pulsation recherchée. Calculer directement $Q_n$ évite de diviser deux valeurs déjà arrondies.

## 2. Cavité résonante à miroir mobile

**Rappel de cours sur le couplage.** Le théorème de la quantité de mouvement relie la force moyenne à l’impulsion reçue par unité de temps. Pour la mécanique, on projette toutes les forces sur l’axe du mouvement. À une position d’équilibre, une petite perturbation est rappelée vers l’équilibre si la force totale a une pente strictement négative.

Trois durées interviennent ici. La lumière met $2L/c$ pour revenir au même miroir. L’énergie accumulée relaxe en $1/\gamma$. Enfin, le temps d’évolution du miroir est de l’ordre de l’inverse de sa pulsation mécanique. Les questions 22 et 32 font intervenir des comparaisons différentes.

### Q20

> [!INDICATION]
> Repérer sur la figure 2 le sens positif du déplacement de la face mobile.

#### Solution

Le miroir $M_1$ reste en $z=0$. Le déplacement $\xi$ de $M_2$ est compté positivement vers la droite, d’où la longueur instantanée

$$\boxed{\ell(t)=L+\xi(t)}.$$

### Q21

> [!INDICATION]
> Conserver le même indice longitudinal et remplacer la longueur dans la condition de Q6.

> [!INDICATION]
> Isoler la petite quantité sans dimension avant de développer l’inverse.

#### Solution

Pour le même indice longitudinal $n$, la condition de résonance devient

$$\boxed{\omega_c(t)=\frac{n\pi c}{L+\xi(t)}}.$$

Avec $\bar\omega_c\equiv n\pi c/L$ et $G_c\equiv\bar\omega_c/L$, le développement de $(1+\xi/L)^{-1}$ au premier ordre donne

$$\boxed{\omega_c(t)\simeq\bar\omega_c-G_c\xi(t)}.$$

Un allongement de la cavité abaisse la pulsation de résonance.

> [!METHODE]
> Le coefficient $G_c$ est positif et s’exprime en $\mathrm{rad\,s^{-1}\,m^{-1}}$. Pour contrôler le signe de la variation, imaginer une cavité plus longue à nombre de ventres fixé. Chaque ventre s’étale, la longueur d’onde augmente et la fréquence baisse.

### Q22

> [!INDICATION]
> Se demander pendant quelle durée il faut pouvoir négliger le mouvement pour calculer la phase d’un aller-retour.

#### Solution

Soit $\tau_\xi$ le temps caractéristique de variation de la position. Il faut pouvoir considérer la géométrie comme **pratiquement fixe pendant un aller-retour de la lumière**, en restant au voisinage du même mode.

$$\boxed{\frac{2L}{c}\ll\tau_\xi}$$

La phase de retour doit varier peu pendant ce trajet. Une variation de longueur $\delta\ell$ modifie cette phase en valeur absolue de $2\bar\omega_c|\delta\ell|/c$. Pour une vitesse presque constante sur un aller-retour, on demande donc

$$\frac{2\bar\omega_c}{c}|\dot\xi|\frac{2L}{c}\ll1.$$

On néglige les corrections d’amplitude liées à la vitesse du miroir et les variations relatives en $\xi/L$ des coefficients de perte et d’injection. On conserve le décalage de $\omega_c$, qui peut être comparable à la largeur du pic. La condition plus forte $\tau_\xi\gg1/\gamma$ permet en outre d’envisager un suivi quasi statique du champ.

**Deux approximations à séparer.** Décrire le champ par une équation d’évolution permet de conserver un retard de sa réponse sur le déplacement du miroir. En Q33, on négligera ce retard en comparant le temps mécanique au temps nécessaire pour que le champ atteigne son régime permanent. Avec des miroirs très réfléchissants, ce temps peut représenter un grand nombre d’allers-retours.

### Q23

> [!INDICATION]
> Distinguer les oscillations de la source des variations de l’interférence dans la cavité.

#### Solution

Le déplacement du miroir fait varier le déphasage d’aller-retour et donc les interférences entre le champ injecté et le champ déjà présent. **L’amplitude et la phase de l’enveloppe $\mathcal E_+(t)$ peuvent varier**, même si le laser est parfaitement monochromatique.

La géométrie varie lentement à l’échelle de $2\pi/\omega_L$. De plus, le taux de perte et le désaccord en valeur absolue restent petits devant $\omega_L$. Après extraction de la porteuse, la variation de l’enveloppe sur une période optique est donc négligeable.

### Q24

> [!INDICATION]
> Dériver le produit de l’enveloppe et de la porteuse à position fixée.

> [!INDICATION]
> Regrouper les pulsations du laser et du mode avant d’introduire le déplacement.

#### Solution

À $z$ fixé, la dérivation de l’expression (21) donne

$$\partial_t E_+=\left(\dot{\mathcal E}_++i\omega_L\mathcal E_+\right)e^{i\omega_L(t-z/c)}.$$

On simplifie l’équation (19) par l’exponentielle commune aux deux champs. D’après Q21, le désaccord instantané $\omega_L-\omega_c(t)$ vaut au premier ordre $\Delta+G_c\xi(t)$. On obtient ainsi

$$\boxed{\dot{\mathcal E}_+\simeq-\left[\frac{\gamma}{2}+i(\Delta+G_c\xi)\right]\mathcal E_++\sqrt{\frac{\gamma c}{4L}}\,\mathcal E_i}.$$

> [!PIEGE]
> Si le laser a une pulsation plus petite que celle de la cavité au repos, $\Delta$ est négatif. Un allongement rapproche alors la cavité de la résonance jusqu’à l’annulation de $\Delta+G_c\xi$. Ce test physique permet de détecter une erreur de signe dans le changement de porteuse.

### Q25

> [!INDICATION]
> Dessiner les vecteurs quantité de mouvement du photon avant et après la réflexion. Faire ensuite le bilan pour l’ensemble photon-miroir.

#### Solution

La quantité de mouvement du photon passe de $p\vec e_z$ à $-p\vec e_z$, avec $p=\hbar\omega_L/c$. Par conservation de la quantité de mouvement du système photon-miroir, l’impulsion fournie au miroir vaut

$$\boxed{\Delta\vec p_{M_2}=\frac{2\hbar\omega_L}{c}\vec e_z}.$$

> [!METHODE]
> Un photon réfléchi conserve ici la norme de sa quantité de mouvement. En projection sur l’axe du faisceau, la variation pour la lumière est négative. Le miroir reçoit l’impulsion opposée. L’approximation néglige la petite variation de fréquence due au mouvement du miroir.

### Q26

> [!INDICATION]
> Parmi les photons arrivés pendant $dt$, lesquels ont modifié leur quantité de mouvement ?

#### Solution

Parmi les $\pi_{\mathrm{ph}}(t)\,dt$ photons arrivant sur $M_2$, une fraction $R$ est réfléchie. Les photons transmis conservent leur quantité de mouvement. En divisant l’impulsion reçue par $dt$, on trouve une force suivant $+\vec e_z$ de composante

$$\boxed{F_{\mathrm{pr}}(t)=\frac{2R\hbar\omega_L}{c}\pi_{\mathrm{ph}}(t)}.$$

### Q27

> [!INDICATION]
> Compter l’énergie qui repart vers le premier miroir pendant le même intervalle.

#### Solution

Les photons réfléchis emportent chacun l’énergie $\hbar\omega_L$. La puissance réfléchie, moyennée sur une période de la porteuse, vaut donc

$$\boxed{P_{\text{réfl}}(t)=R\hbar\omega_L\pi_{\mathrm{ph}}(t)}.$$

Il en résulte la relation de pression de radiation

$$\boxed{F_{\mathrm{pr}}(t)=\frac{2P_{\text{réfl}}(t)}{c}}.$$

> [!PIEGE]
> Le débit $\pi_{\mathrm{ph}}$ de l’énoncé compte les photons qui atteignent le miroir. Si l’on part directement de la puissance réfléchie, la sélection par $R$ est déjà faite. Introduire une seconde fois $R$ sous-estimerait la force.

### Q28

> [!INDICATION]
> Exprimer la puissance de l’onde progressive arrivant sur la face interne, puis appliquer le coefficient de réflexion en puissance.

#### Solution

Soit $\mathcal S$ la surface éclairée sur le miroir. L’onde allant vers $M_2$ transporte la puissance moyenne

$$P_+(t)=\frac{\varepsilon_0 c\mathcal S}{2}|\mathcal E_+(t)|^2.$$

Avec $P_{\text{réfl}}=RP_+$, la force vaut $R\varepsilon_0\mathcal S|\mathcal E_+|^2$. À la limite $R\simeq1$,

$$\boxed{F_{\mathrm{pr}}(t)\simeq\varepsilon_0\mathcal S|\mathcal E_+(t)|^2}.$$

Cette force est instantanée à l’échelle du mouvement du miroir, après moyenne sur les oscillations optiques.

La cohérence dimensionnelle se lit de deux façons. Le quotient d’une puissance par une vitesse a la dimension d’une force. D’autre part, $\varepsilon_0|\mathcal E_+|^2$ a la dimension d’une densité d’énergie, donc d’une pression. La multiplication par la surface éclairée donne bien une force.

### Q29

> [!INDICATION]
> Chercher quelle grandeur énergétique on obtient en multipliant une densité d’énergie par un volume ou par une surface et une vitesse.

> [!INDICATION]
> Pour l’énergie stockée, compter les deux sens de propagation. Pour la puissance incidente, considérer la seule onde d’entrée.

#### Solution

La définition (25) donne $P_i=\hbar\omega_L|a_i|^2$. Ainsi

$$\boxed{|a_i|^2=\frac{P_i}{\hbar\omega_L}}.$$

C’est le **nombre de photons incidents par unité de temps**. L’amplitude $a_i$ s’exprime en $\mathrm{s}^{-1/2}$.

Dans la cavité, les termes d’interférence des énergies électrique et magnétique se compensent car les deux ondes ont des sens de propagation opposés. Chaque onde transporte une énergie égale à sa puissance multipliée par $L/c$ dans le volume considéré. À l’ordre retenu en $\xi/L$,

$$E_{\mathrm{em}}\simeq\frac{\varepsilon_0\mathcal S L}{2}(1+R)|\mathcal E_+|^2.$$

Pour $R\simeq1$, la définition (24) donne donc

$$\boxed{|a|^2\simeq\frac{E_{\mathrm{em}}}{\hbar\omega_L}}.$$

C’est le **nombre moyen de photons stockés**. L’amplitude $a$ est sans dimension.

**Rappel de cours sur l’énergie électromagnétique.** La densité instantanée d’énergie dans le vide est

$$u_{\mathrm{em}}=\frac{\varepsilon_0}{2}\left(\|\vec E\|^2+c^2\|\vec B\|^2\right).$$

Avec les amplitudes locales de Q7, la moyenne fait intervenir l’identité

$$|U+V|^2+|U-V|^2=2\left(|U|^2+|V|^2\right).$$

Ainsi, même dans une onde stationnaire, on peut additionner les énergies des deux ondes progressives. La densité d’énergie moyenne de l’ensemble est uniforme.

> [!METHODE]
> Pour distinguer les deux normalisations, demander combien de photons sont présents dans le volume, puis combien franchissent la section d’entrée en une seconde. Ce sont les deux quantités que l’on pourra comparer en multipliant le débit par une durée.

### Q30

> [!INDICATION]
> Insérer les deux normalisations dans l’équation (22). Seul le rapport des deux facteurs de conversion intervient dans le terme source.

#### Solution

Les facteurs de conversion des champs en amplitudes photoniques sont constants. Dans l’équation de Q24, le coefficient d’injection après division par le facteur de (24) devient

$$\sqrt{\frac{\gamma c}{4L}}\sqrt{\frac{2L}{c}}=\sqrt{\frac{\gamma}{2}}.$$

L’évolution du champ normalisé est ainsi régie par

$$\boxed{\dot a\simeq-\left[\frac{\gamma}{2}+i(\Delta+G_c\xi)\right]a+\sqrt{\frac{\gamma}{2}}\,a_i}.$$

Une vérification par les unités est immédiate. Le terme source et $\dot a$ ont tous deux la dimension d’un inverse de temps, car $\sqrt{\gamma/2}$ et $a_i$ portent chacun une puissance $-1/2$ du temps.

### Q31

> [!INDICATION]
> Faire le bilan des forces suivant $Oz$ et utiliser la normalisation du champ.

> [!INDICATION]
> Identifier le coefficient de la position dans l’équation libre divisée par la masse.

#### Solution

La force de rappel suivant $Oz$ est $-K\xi$. La combinaison de Q28 et (24) donne une force de pression $F_{\mathrm{pr}}\simeq(\hbar\omega_L/L)|a|^2$. Le principe fondamental de la dynamique appliqué au miroir donne

$$\boxed{\ddot\xi+\Omega^2\xi\simeq\frac{\hbar\omega_L}{mL}|a|^2}$$

$$\boxed{\Omega=\sqrt{\frac Km}}.$$

La pulsation $\Omega$ est celle des oscillations libres du miroir en l’absence de lumière.

**Vérification par un photon.** Pour deux miroirs presque parfaits, un photon frappe $M_2$ une fois par aller-retour. L’impulsion de Q25 divisée par cette durée donne

$$\frac{2\hbar\omega_L/c}{2L/c}=\frac{\hbar\omega_L}{L}.$$

On retrouve la force par photon stocké. Au voisinage de la résonance, on peut aussi écrire $\hbar\omega_L/L\simeq\hbar G_c$ si le désaccord est négligeable devant la pulsation optique.

### Q32

> [!INDICATION]
> Comparer les durées associées aux deux grandeurs de l’inégalité en étudiant une cavité que l’on cesse d’alimenter.

#### Solution

À position fixée, l’énergie optique libre décroît sur la durée $1/\gamma$ et l’amplitude sur la durée $2/\gamma$. Si $\gamma\gg\Omega$, ces deux temps sont courts devant le temps mécanique $1/\Omega$. **La cavité peut se vider et se remplir avant que le miroir ne se déplace sensiblement.**

### Q33

> [!INDICATION]
> Résoudre d’abord l’équation du premier ordre en imaginant le miroir immobilisé à une position quelconque.

> [!INDICATION]
> Identifier le terme qui conserve la mémoire de la condition initiale. Que devient-il à l’échelle des temps mécaniques ?

#### Solution

Notons $b\equiv\gamma/2$ et $d(\xi)\equiv\Delta+G_c\xi$. Pour une position figée, la solution de Q30 est la somme d’une solution constante et d’un transitoire proportionnel à $\exp[-(b+i d)t]$. Ce dernier disparaît pour $t\gg1/\gamma$. Le miroir évoluant lentement, on prend la solution stationnaire à sa position instantanée.

$$\boxed{a(t)\simeq\frac{\sqrt{\gamma/2}}{\gamma/2+i[\Delta+G_c\xi(t)]}\,a_i}$$

Cette approximation suppose que la solution stationnaire varie peu en un temps de réponse optique, notamment lors du franchissement de la résonance.

**Calcul du transitoire et test de l’approximation.** Pour une position fixée, notons $a_{\mathrm{st}}$ la solution obtenue en annulant le membre de gauche de Q30. L’écart à cette solution vérifie l’équation homogène, d’où

$$a(t)=a_{\mathrm{st}}+\left[a(0)-a_{\mathrm{st}}\right]e^{-(b+i d)t}.$$

Lorsque le miroir se déplace, la valeur stationnaire devient elle-même fonction du temps. Pour tester la précision du suivi, on peut comparer $|\dot a_{\mathrm{st}}|$ au module du terme source $\sqrt b\,|a_i|$. En dérivant le quotient de Q33 à injection constante, on obtient

$$\frac{|\dot a_{\mathrm{st}}|}{\sqrt b\,|a_i|}=\frac{|G_c\dot\xi|}{b^2+d^2}.$$

Ce rapport doit rester petit devant un. Le test est particulièrement utile si l’amplitude du mouvement est grande devant la largeur spatiale de la résonance. Une faible fréquence mécanique peut alors s’accompagner d’un passage rapide au voisinage du sommet.

### Q34

> [!INDICATION]
> Reprendre le terme de force de Q31 et calculer le carré du module de la réponse de Q33.

#### Solution

Posons $J\equiv|a_i|^2$ et $D(\xi)\equiv b^2+d(\xi)^2$. En prenant le carré du module en Q33, on obtient $|a|^2\simeq bJ/D(\xi)$. La pression de radiation exerce donc la force

$$\boxed{F_{\mathrm{pr}}(\xi)\simeq\frac{\hbar\omega_L}{L}\frac{bJ}{b^2+(\Delta+G_c\xi)^2}}.$$

Avec $P_i=\hbar\omega_LJ$, elle est maximale à résonance et sa valeur maximale est $P_i/(Lb)$.

> [!METHODE]
> Pour vérifier l’expression de la force maximale, revenir à la cavité fixe. À résonance, la puissance de l’onde allant vers $M_2$ est amplifiée d’un facteur $1/T$. La force est donc voisine de $2P_i/(cT)$, ce qui coïncide avec le résultat obtenu à partir de $b$.

### Q35

> [!INDICATION]
> Écrire la condition d’annulation de l’accélération pour un miroir qui reste immobile. Éliminer ensuite le dénominateur optique.

#### Solution

À l’équilibre, le rappel élastique compense la pression de radiation. En utilisant Q34, on obtient, dans l’approximation quasi statique,

$$\boxed{K\xi\left[b^2+(\Delta+G_c\xi)^2\right]=\frac{\hbar\omega_L b}{L}|a_i|^2}.$$

Le facteur entre crochets étant strictement positif, tout équilibre sous éclairage non nul se situe en $\xi>0$.

**Rappel de cours sur l’équilibre.** Une vitesse nulle à un instant peut simplement correspondre à un point de rebroussement. Pour une position constante, vitesse et accélération sont toutes deux nulles. La force optique peut être calculée en régime permanent puisque le miroir reste immobile.

### Q36

> [!INDICATION]
> Revenir à l’équation du mouvement et chercher un minimum de l’énergie potentielle.

#### Solution

Si $a_i=0$, l’équation de Q35 se réduit à $K\xi=0$. L’énergie potentielle élastique $K\xi^2/2$ a un minimum strict à l’origine. Il existe **un unique équilibre stable en $\xi=0$**. En l’absence d’amortissement, une petite perturbation donne des oscillations de pulsation $\Omega$.

### Q37

> [!INDICATION]
> Choisir comme unité de force la plus grande pression de radiation accessible à puissance fixée, multipliée par la surface.

> [!INDICATION]
> Faire varier la puissance incidente et repérer celui des deux graphes qui change.

#### Solution

Pour $J>0$, divisons l’équation des forces par la valeur maximale $P_i/(Lb)$ de la force optique. Il vient

$$\boxed{A\xi=F(\xi)}$$

$$\boxed{A\equiv\frac{KLb}{\hbar\omega_L|a_i|^2}}$$

$$\boxed{F(\xi)\equiv\frac{b^2}{b^2+(\Delta+G_c\xi)^2}}.$$

La fonction $F$ est sans dimension et culmine à $1$ en $\xi=-\Delta/G_c$. Sa demi-largeur à mi-hauteur vaut $b/G_c$. On trace cette courbe et la droite passant par l’origine de pente $A$. **Les abscisses de leurs intersections sont les positions d’équilibre.**

Le croquis illustre un cas à trois intersections, repérées par 1, 2 et 3. Les étoiles dessinent la courbe de $F$ et les points dessinent la droite.

```text
  1 │                                           ****           ··
    │                                         **    **     ····
    │                                        *        *3···
    │                                       *      ···· *
    │                                     **   ····      *
    │                                    * ····           *
    │                                   2··                **
    │                              ····*                     *
    │                          ····  **                       **
    │                      ····    **                           *
    │                  ····     ***
    │              ····     ****
    │          ····    *****
    │       ···********
    │*****1****
  0 │·····
    └─────────────────────────────────────────────┬──────────────→ ξ
     0                                         −Δ/Gc
```

Quand on augmente la puissance incidente à désaccord fixé, la pente de la droite diminue.

Le maximum de la force est accessible pour un déplacement positif si le laser est initialement au-dessous de la résonance. Dans ce cas, la pente de la courbe optique est d’abord positive. La pression déplace le miroir dans un sens qui, à son tour, peut renforcer la pression. Au-delà du sommet, la force diminue lorsque la cavité continue de s’allonger.

> [!PIEGE]
> $F$ est une force ramenée à sa valeur maximale. La constante $A$ doit donc avoir la dimension de l’inverse d’une longueur. Vérifier ce point évite d’inverser le rapport des forces.

### Q38

> [!INDICATION]
> Relier la position relative des deux courbes au sens de l’accélération.

> [!INDICATION]
> Examiner la force de part et d’autre des intersections, y compris lorsqu’une droite devient tangente.

#### Solution

La droite et la courbe ont au plus trois intersections puisque la multiplication par $D(\xi)>0$ donne une équation de degré trois. La force totale suivant $Oz$ est

$$f(\xi)=\frac{P_i}{Lb}\left[F(\xi)-A\xi\right].$$

Elle est positive à l’origine et négative pour $\xi$ assez grand. Aux intersections simples, elle change de signe. Pour trois racines numérotées par ordre croissant, les flèches indiquent le sens de la force de part et d’autre de chaque équilibre.

```text
Position   0          ξ₁           ξ₂           ξ₃          +∞
Force            +     0      −     0      +     0      −
Sens             →     ●      ←     ●      →     ●      ←
Nature              stable       instable     stable
```

La force ramène le miroir vers $\xi_1$ ou $\xi_3$ et l’écarte de $\xi_2$. La coexistence de **deux positions stables pour un même éclairement** explique le terme de bistabilité.

Une unique intersection simple est stable. En cas de tangence ordinaire, la force garde le même signe de part et d’autre de la racine double, qui n’est donc pas stable. L’autre racine, simple, est stable. Si les trois racines se confondent, la force est de rappel cubique et l’unique équilibre est stable.

**Rappel de cours sur la stabilité.** Avec $\eta\equiv\xi-\xi_e$ au voisinage d’un équilibre simple, la linéarisation donne

$$m\ddot\eta\simeq\frac{P_i}{Lb}\left[F'(\xi_e)-A\right]\eta.$$

La raideur effective du système est donc

$$K_{\mathrm{eff}}=\frac{P_i}{Lb}\left[A-F'(\xi_e)\right].$$

Une raideur positive correspond à de petites oscillations, une raideur négative à une solution qui peut croître exponentiellement. À raideur nulle, il faut revenir au signe de la force complète. C’est ce qui permet de distinguer une racine double d’une racine triple.

### Q39

> [!INDICATION]
> Isoler le flux incident dans la condition d’équilibre et étudier la fonction de la position qui lui est proportionnelle.

> [!INDICATION]
> Sur le demi-axe physique, à quelle condition sa dérivée peut-elle devenir négative ?

#### Solution

Introduisons la fonction $H(\xi)\equiv\xi D(\xi)$. D’après Q35, les équilibres sont les intersections de son graphe avec une horizontale de hauteur positive. Sa dérivée est

$$H'(\xi)=3G_c^2\xi^2+4\Delta G_c\xi+\Delta^2+b^2.$$

Pour $\Delta\geqslant0$, cette dérivée est strictement positive sur le demi-axe physique. Pour $\Delta<0$, son minimum est atteint en $\xi=-2\Delta/(3G_c)$ et vaut

$$H'_{\min}=b^2-\frac{\Delta^2}{3}.$$

Si ce minimum est nul, $H$ reste strictement croissante car sa dérivée ne s’annule qu’en un point. Pour avoir plusieurs intersections, il faut donc un minimum strictement négatif, d’où la condition nécessaire

$$\boxed{\Delta<-\frac{\sqrt3}{2}\gamma}.$$

**Détail du calcul.** En complétant le carré de la dérivée, on lit en même temps la position et la valeur de son minimum.

$$H'(\xi)=3G_c^2\left(\xi+\frac{2\Delta}{3G_c}\right)^2+b^2-\frac{\Delta^2}{3}.$$

> [!PIEGE]
> Le discriminant fournit une condition sur la valeur absolue du désaccord. Vérifier le signe des abscisses critiques est indispensable, car un point de retournement à déplacement négatif ne peut produire deux équilibres sous éclairement positif.

### Q40

> [!INDICATION]
> Résoudre l’équation d’annulation de la dérivée obtenue en Q39.

> [!INDICATION]
> Placer l’horizontale qui représente le flux à différentes hauteurs. Compter les points distincts quand elle passe exactement par un extremum.

#### Solution

Sous cette condition, les deux racines positives de $H'$ sont

$$\boxed{\xi_\pm=\frac{-2\Delta\pm\sqrt{\Delta^2-3b^2}}{3G_c}}.$$

La dérivée est positive avant $\xi_-$, négative entre les deux racines, puis positive après $\xi_+$. Ainsi $H(\xi_-)$ est un maximum local et $H(\xi_+)$ un minimum local. La hauteur de l’horizontale de Q39 est $\hbar\omega_L bJ/(KL)$. Posons

$$J_{\min}\equiv\frac{KL}{\hbar\omega_L b}\,\xi_+\left[b^2+(\Delta+G_c\xi_+)^2\right],$$

$$J_{\max}\equiv\frac{KL}{\hbar\omega_L b}\,\xi_-\left[b^2+(\Delta+G_c\xi_-)^2\right].$$

On obtient plus d’une position d’équilibre distincte exactement pour

$$\boxed{|a_i|^2\in[J_{\min},J_{\max}]}.$$

Il existe **trois positions distinctes à l’intérieur de l’intervalle et deux à chaque borne**, dont une double. La bistabilité stricte correspond à l’intervalle ouvert.

**Construction des deux seuils.** La fonction $H$ part de zéro et tend vers l’infini. Pour un flux strictement compris entre les seuils, une horizontale rencontre successivement les trois portions du graphe.

- Avant $\xi_-$, $H$ croît jusqu’à son maximum local. Le premier équilibre est stable.
- Entre $\xi_-$ et $\xi_+$, $H$ décroît jusqu’à son minimum local. Le deuxième équilibre est instable.
- Au-delà de $\xi_+$, $H$ croît sans borne. Le troisième équilibre est stable.

On retrouve le critère de Q38 avec la force totale écrite sous la forme

$$f(\xi)=\frac{\hbar\omega_L bJ/L-KH(\xi)}{D(\xi)}.$$

Au point d’équilibre, le numérateur s’annule. La dérivée du quotient s’y réduit à $-KH'(\xi_e)/D(\xi_e)$. Le signe positif de $H'$ sur les deux branches extérieures garantit donc leur stabilité.

> [!PIEGE]
> Le petit déplacement critique $\xi_-$ donne le **grand** seuil de puissance. C’est un maximum local de la puissance requise pour maintenir le miroir à cette position.

### Q41

> [!INDICATION]
> Partir de la fraction de puissance qui traverse le miroir du fond.

> [!INDICATION]
> Utiliser les deux normalisations pour passer des champs à la puissance, puis éliminer le nombre de photons grâce à l’équilibre.

#### Solution

La puissance sortant par $M_2$ vaut $TP_+$. Par (24) et Q28,

$$P_t=\frac{cT}{2L}\hbar\omega_L|a|^2.$$

Avec $cT/L\simeq\gamma$, puis Q33 et $P_i=\hbar\omega_L|a_i|^2$, on en déduit

$$\boxed{P_t\simeq\frac{P_i}{1+4(\Delta+G_c\xi)^2/\gamma^2}}.$$

À l’équilibre, Q35 permet aussi d’éliminer la puissance incidente.

$$\boxed{P_t\simeq KLb\,\xi}$$

La puissance transmise mesure alors directement le déplacement du miroir.

> [!METHODE]
> Pour tester le résultat, annuler le désaccord instantané. Le modèle symétrique sans absorption doit transmettre toute la puissance. Très loin du pic, la transmission décroît comme l’inverse du carré du désaccord.

### Q42

> [!INDICATION]
> Prendre la position du miroir comme paramètre pour tracer les deux puissances.

> [!INDICATION]
> Partir de chacune des extrémités du balayage et suivre la branche stable aussi longtemps qu’elle existe.

#### Solution

À l’équilibre, les deux puissances s’expriment en fonction de la position $\xi$ du miroir.

$$P_i(\xi)=\frac{KL}{b}H(\xi)$$

$$P_t(\xi)\simeq KLb\,\xi.$$

Ainsi la plus petite position stable donne le plateau de faible transmission et la plus grande le plateau de forte transmission. La branche intermédiaire est instable. Les deux branches stables peuvent être peu inclinées loin des points de retournement, puisque leur pente vaut $b^2/H'(\xi)$.

- **À puissance croissante**, le miroir suit la branche basse jusqu’au maximum local de $P_i(\xi)$ en $\xi_-$. L’équilibre bas disparaît au-delà de $P_i=\hbar\omega_LJ_{\max}$. Le miroir passe sur la branche haute.
- **À puissance décroissante**, il reste sur la branche haute jusqu’au minimum local de $P_i(\xi)$ en $\xi_+$. Il revient sur la branche basse en dessous de $P_i=\hbar\omega_LJ_{\min}$.

Les puissances de basculement sont différentes. **Dans la zone de bistabilité, la transmission dépend du sens du balayage.** C’est l’hystérésis observée sur la figure 3. Les niveaux moyens indiqués sont environ $0{,}2\ \mathrm{mW}$ à l’aller et $5\ \mathrm{mW}$ au retour. Les valeurs $1{,}1\ \mathrm W$ et $2{,}2\ \mathrm W$ délimitent le balayage.

Le modèle quasi statique explique les branches et leur disparition. La stabilisation après chaque saut suppose en pratique une dissipation, absente de l’équation mécanique idéale de Q31.

**Lecture du cycle.** À puissance fixée entre les seuils, une verticale coupe deux branches observables. On peut prévoir celle que l’on atteint sans calculer les trois racines de la cubique. Sur ce **croquis théorique**, les traits continus représentent les branches stables et les points espacés la branche instable. Les flèches verticales montrent les sauts à puissance incidente pratiquement constante.

```text
 P_t
  ↑
  │                ╭────────←──────┬────────←──────
  │              ╭─╯               ↑
  │              ●                 ↑
  │              ↓ · ·             ↑
  │              ↓     · · ·       ↑
  │              ↓           · ·   ↑
  │              ↓               · ↑
  │              ↓                 ●
  │              ↓               ╭─╯
  │ ──────→──────┴─────→─────────╯
  └──────────────┬─────────────────┬────────────────→ P_i
              seuil bas        seuil haut
```

Au seuil bas, la position de grand déplacement rejoint la position instable. Au seuil haut, c’est la position de petit déplacement qui la rejoint.

Pour obtenir la pente utilisée plus haut, diviser $dP_t/d\xi$ par $dP_i/d\xi$ sur chaque branche régulière. Aux points de retournement, la dérivée de la puissance incidente s’annule tandis que celle de la puissance transmise reste positive. La tangente devient verticale dans le modèle.

> [!PIEGE]
> Les plateaux indiquent des niveaux moyens. Leurs fluctuations et la durée des sauts ne se déduisent pas de la seule étude des équilibres. Les extrémités de la plage explorée ne donnent pas les deux seuils théoriques.

## Bilan

**Du champ à la mesure.** La transmission de la cavité fixe dépend de la phase accumulée sur un aller-retour. Lorsque le second miroir se déplace, cette même interférence dépend de la position. La lumière fournit la force qui fixe cette position. L’équation d’équilibre rassemble ces deux effets et la puissance transmise permet d’en observer les solutions stables.

**Trois méthodes à retenir**

- **Q3 à Q9.** Référencer d’abord les amplitudes à un même point. Pour la largeur d’une résonance, développer la grandeur qui sera effectivement mesurée et repérer les deux points à mi-hauteur.
- **Q15 à Q18 et Q32 à Q33.** Comparer les temps caractéristiques. Une perte faible par traversée conduit à une équation différentielle. Un transitoire court devant l’évolution mécanique permet ensuite d’utiliser une solution stationnaire à position variable.
- **Q37 à Q42.** Choisir une représentation adaptée à la question. La droite et la courbe de force donnent le sens des déplacements. La puissance nécessaire en fonction de la position fait apparaître les seuils. Une représentation paramétrique permet enfin de passer aux deux grandeurs mesurées.

**Pour vérifier ses acquis**, refaire la question 7 en calculant séparément le champ électrique et le flux de Poynting, puis retrouver la force par photon de Q31 à partir du temps d’aller-retour. Pour les équilibres, savoir expliquer pourquoi une pente négative de la force totale assure la stabilité et pourquoi le cas de pente nulle exige une étude supplémentaire.
