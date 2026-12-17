# X-ENS MP — Physique 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

**Optomécanique en cavité** étudie une cavité de Fabry-Pérot dont le second miroir peut se déplacer. Les questions 1 à 19 relient les interférences, la sélectivité en fréquence et la durée de stockage de la lumière. Les questions 20 à 42 couplent le champ à un oscillateur mécanique et expliquent un cycle d’hystérésis.

L’épreuve dure quatre heures, sans calculatrice. Les résultats numériques sont donnés à un chiffre significatif. On note $\mathcal E$ une amplitude complexe et $E(z,t)$ le champ complexe correspondant, avec la convention temporelle $e^{i\omega t}$.

## 1. Cavité résonante de longueur fixée

### Q1

#### Solution

Pour une onde progressive dans le vide, l’intensité moyenne vaut

$$I=\frac{\varepsilon_0 c}{2}|\mathcal E|^2.$$

Les ondes de part et d’autre d’un miroir sont dans le même milieu. Les rapports des puissances réfléchie et transmise à la puissance incidente sont donc respectivement $R\equiv\rho^2$ et $T\equiv\tau^2$. La relation $R+T=1$ traduit la **conservation de la puissance sur chaque miroir**, sans absorption ni diffusion hors des deux faisceaux.

### Q2

#### Solution

Aucune source ni surface réfléchissante n’est présente au-delà de $M_2$. Une onde se propageant vers les $z$ décroissants en zone III arriverait de la droite. La seule onde admise est donc **l’onde transmise, progressive vers les $z$ croissants**, de phase $\omega(t-z/c)$ à une constante près.

### Q3

#### Solution

Posons $k\equiv\omega/c$. En $z=0$, l’onde allant vers la droite résulte de la transmission de l’onde incidente et de la réflexion interne de l’onde de retour.

$$\boxed{\mathcal E_+=\tau\mathcal E_i-\rho\mathcal E_-}$$

En $z=L$, les amplitudes locales des ondes rétrograde et transmise vérifient respectivement

$$\boxed{\mathcal E_-e^{ikL}=-\rho\mathcal E_+e^{-ikL}}$$

$$\boxed{\mathcal E_te^{-ikL}=\tau\mathcal E_+e^{-ikL}}$$

### Q4

#### Solution

La deuxième relation donne $\mathcal E_-=-\rho e^{-2ikL}\mathcal E_+$. Sa substitution dans la première conduit à

$$(1-Re^{-2ikL})\mathcal E_+=\tau\mathcal E_i.$$

Comme $\mathcal E_t=\tau\mathcal E_+$, le coefficient de transmission en amplitude de la cavité est

$$\boxed{\Theta(\omega)\equiv\frac{T}{1-R\exp(-2i\omega L/c)}}.$$

On en déduit les trois amplitudes demandées.

$$\boxed{\mathcal E_+=\frac{\Theta(\omega)}{\sqrt T}\mathcal E_i}$$

$$\boxed{\mathcal E_-=-\sqrt{\frac RT}\,\Theta(\omega)e^{-2i\omega L/c}\mathcal E_i}$$

$$\boxed{\mathcal E_t=\Theta(\omega)\mathcal E_i}$$

### Q5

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

### Q6

#### Solution

Pour $0<R<1$, le dénominateur est minimal si $\sin x=0$. Les deux réflexions internes apportent ensemble un facteur réel positif et la propagation sur un aller-retour déphase alors de $2n\pi$. D’où

$$\boxed{\omega_n=\frac{n\pi c}{L}}.$$

La valeur $n=0$ est un maximum formel à fréquence nulle. Pour les modes optiques, $n\geqslant1$ et $2L=n\lambda_n$. À ces résonances, $\Theta(\omega_n)=1$. La cavité symétrique sans pertes réalise la **transmission intégrale** de la puissance incidente.

### Q7

#### Solution

L’intensité locale d’interférence est ici $I_{\mathrm{II}}(z)\equiv\varepsilon_0 c\langle\|\vec E_{\mathrm{II}}(z,t)\|^2\rangle_t$. L’amplitude électrique totale s’écrit

$$\mathcal E_{\mathrm{II}}(z)=\mathcal E_+e^{-ikz}\left(1-\sqrt R\,e^{2ik(z-L)}\right).$$

La moyenne du carré du champ réel introduit un facteur $1/2$. Avec l’amplitude de Q4, il vient

$$\boxed{I_{\mathrm{II}}(z)=\frac{|\Theta(\omega)|^2}{T}\,\mathcal L(\omega,z)I_i}$$

$$\boxed{\mathcal L(\omega,z)=1+R-2\sqrt R\cos\!\left(\frac{2\omega(z-L)}{c}\right)}.$$

Le flux net moyen d’énergie suivant $Oz$ est, lui, la différence des intensités progressives. Il vaut $(1-R)I_i|\Theta|^2/T$, soit **$I_i|\Theta|^2$ indépendamment de $z$**.

### Q8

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

### Q9

#### Solution

Posons $\delta\equiv\omega-\omega_n$ et $s\equiv\delta L/c$. Pour $|s|\ll1$, la phase d’aller-retour se réduit à $2s$ modulo $2\pi$. On développe le dénominateur complexe.

$$1-Re^{-2is}=T+2iRs+2Rs^2+O(s^3).$$

À l’ordre un dans ce dénominateur,

$$\boxed{\Theta(\omega)\simeq\frac{T}{T+2iR(\omega-\omega_n)L/c}}.$$

Pour calculer le module carré à l’ordre deux, il faut conserver aussi le terme réel $2Rs^2$. On peut directement remplacer $\sin^2s$ par $s^2$ en Q5. On trouve le profil lorentzien

$$\boxed{|\Theta(\omega)|^2\simeq\frac{1}{1+4\left(\dfrac{\omega-\omega_n}{\Delta\omega_{1/2}}\right)^2}}$$

$$\boxed{\Delta\omega_{1/2}=\frac{cT}{L\sqrt R}}.$$

Les deux pulsations de demi-transmission sont à une distance $\Delta\omega_{1/2}/2$ du centre. Le paramètre est la **largeur totale à mi-hauteur du pic approché**. Ce calcul est pertinent sur toute la largeur si le pic est étroit. En prenant le module de la seule approximation d’ordre un, on trouverait $cT/(LR)$, équivalent à la largeur précédente dans la limite de forte réflectivité. Pour $T\ll1$,

$$\boxed{\Delta\omega_{1/2}\simeq\frac{cT}{L}}.$$

### Q10

#### Solution

Le courant d’un circuit RLC série excité en tension et la vitesse d’un oscillateur mécanique amorti soumis à une force périodique présentent aussi une résonance. Au voisinage d’un mode isolé, la puissance a la même allure lorentzienne. Par analogie, pour le mode $n$,

$$\boxed{Q_n\equiv\frac{\omega_n}{\Delta\omega_{1/2}}}$$

$$Q_n\simeq\frac{n\pi\sqrt R}{T}.$$

Le facteur de qualité est l’inverse de la largeur relative du pic. **Un grand facteur de qualité traduit une forte sélectivité et une faible perte relative d’énergie par période.**

### Q11

#### Solution

Le photon parcourt à la vitesse $c$ la distance séparant les deux miroirs. La durée d’une traversée est donc

$$\boxed{\Delta t=\frac Lc}.$$

### Q12

#### Solution

Deux rencontres successives avec les miroirs sont séparées par une traversée. Il y a donc **une seule rencontre** pendant $\Delta t$, soit un rebond si le photon est réfléchi, et une sortie s’il est transmis.

### Q13

#### Solution

Quel que soit le miroir rencontré, la probabilité de transmission est $T$. À l’unique rencontre de Q12, on a donc

$$\boxed{\mathbb P(\text{sortie pendant }\Delta t)=T}.$$

### Q14

#### Solution

Chacun des $n_{\mathrm{ph}}(t)$ photons présents initialement a la même probabilité de sortie. Le nombre moyen de photons sortis pendant la traversée vaut

$$\boxed{\langle N_{\mathrm{sortis}}\rangle=Tn_{\mathrm{ph}}(t)}.$$

Lorsque ce nombre est grand et les sorties indépendantes, les fluctuations relatives sont négligeables.

### Q15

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

### Q16

#### Solution

À chaque composante électrique transverse se propageant vers les $z$ croissants on associe le champ magnétique $\vec e_z\wedge\vec E/c$. Cette paire satisfait les équations de Maxwell dans le vide puisque $k=\omega/c$. Ces équations sont **linéaires**. La superposition intégrale des paires, puis la prise de la partie réelle, fournissent encore une solution.

### Q17

#### Solution

La bande du paquet est étroite devant l’espacement $\pi c/L$ des modes. Sur cette bande, on applique Q4 et Q9 autour de $\omega_c$.

$$\left[T+2iR\frac Lc(\omega-\omega_c)\right]\mathcal E_+(\omega)\simeq\sqrt T\,\mathcal E_i(\omega).$$

En prenant $R\simeq1$ dans le terme de désaccord et en multipliant par $c/(2L)$, la relation devient

$$\boxed{\left[\frac{\gamma}{2}+i(\omega-\omega_c)\right]\mathcal E_+(\omega)\simeq\sqrt{\frac{\gamma c}{4L}}\,\mathcal E_i(\omega)}.$$

### Q18

#### Solution

On multiplie la relation spectrale par $e^{i\omega(t-z/c)}/\sigma$ et on intègre en $\omega$. À $z$ fixé, le terme en $i\omega$ donne

$$\frac{1}{\sigma}\int i\omega\mathcal E_+(\omega)e^{i\omega(t-z/c)}\,d\omega=\frac{\partial E_+}{\partial t}.$$

Les autres termes sont proportionnels aux champs. On obtient bien l’équation (19).

$$\boxed{\frac{\partial E_+}{\partial t}\simeq-\left(\frac{\gamma}{2}-i\omega_c\right)E_++\sqrt{\frac{\gamma c}{4L}}\,E_i}$$

### Q19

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

## 2. Cavité résonante à miroir mobile

### Q20

#### Solution

Le miroir $M_1$ reste en $z=0$. Le déplacement $\xi$ de $M_2$ est compté positivement vers la droite, d’où la longueur instantanée

$$\boxed{\ell(t)=L+\xi(t)}.$$

### Q21

#### Solution

Pour le même indice longitudinal $n$, la condition de résonance devient

$$\boxed{\omega_c(t)=\frac{n\pi c}{L+\xi(t)}}.$$

Avec $\bar\omega_c\equiv n\pi c/L$ et $G_c\equiv\bar\omega_c/L$, le développement de $(1+\xi/L)^{-1}$ au premier ordre donne

$$\boxed{\omega_c(t)\simeq\bar\omega_c-G_c\xi(t)}.$$

Un allongement de la cavité abaisse la pulsation de résonance.

### Q22

#### Solution

Soit $\tau_\xi$ le temps caractéristique de variation de la position. Il faut pouvoir considérer la géométrie comme **pratiquement fixe pendant un aller-retour de la lumière**, en restant au voisinage du même mode.

$$\boxed{\frac{2L}{c}\ll\tau_\xi}$$

La phase de retour doit varier peu pendant ce trajet. Une variation de longueur $\delta\ell$ modifie cette phase en valeur absolue de $2\bar\omega_c|\delta\ell|/c$. Pour une vitesse presque constante sur un aller-retour, on demande donc

$$\frac{2\bar\omega_c}{c}|\dot\xi|\frac{2L}{c}\ll1.$$

On néglige les corrections d’amplitude liées à la vitesse du miroir et les variations relatives en $\xi/L$ des coefficients de perte et d’injection. On conserve le décalage de $\omega_c$, qui peut être comparable à la largeur du pic. La condition plus forte $\tau_\xi\gg1/\gamma$ permet en outre d’envisager un suivi quasi statique du champ.

### Q23

#### Solution

Le déplacement du miroir fait varier le déphasage d’aller-retour et donc les interférences entre le champ injecté et le champ déjà présent. **L’amplitude et la phase de l’enveloppe $\mathcal E_+(t)$ peuvent varier**, même si le laser est parfaitement monochromatique.

La géométrie varie lentement à l’échelle de $2\pi/\omega_L$. De plus, le taux de perte et le désaccord en valeur absolue restent petits devant $\omega_L$. Après extraction de la porteuse, la variation de l’enveloppe sur une période optique est donc négligeable.

### Q24

#### Solution

À $z$ fixé, la dérivation de l’expression (21) donne

$$\partial_t E_+=\left(\dot{\mathcal E}_++i\omega_L\mathcal E_+\right)e^{i\omega_L(t-z/c)}.$$

On simplifie l’équation (19) par l’exponentielle commune aux deux champs. D’après Q21, le désaccord instantané $\omega_L-\omega_c(t)$ vaut au premier ordre $\Delta+G_c\xi(t)$. On obtient ainsi

$$\boxed{\dot{\mathcal E}_+\simeq-\left[\frac{\gamma}{2}+i(\Delta+G_c\xi)\right]\mathcal E_++\sqrt{\frac{\gamma c}{4L}}\,\mathcal E_i}.$$

### Q25

#### Solution

La quantité de mouvement du photon passe de $p\vec e_z$ à $-p\vec e_z$, avec $p=\hbar\omega_L/c$. Par conservation de la quantité de mouvement du système photon-miroir, l’impulsion fournie au miroir vaut

$$\boxed{\Delta\vec p_{M_2}=\frac{2\hbar\omega_L}{c}\vec e_z}.$$

### Q26

#### Solution

Parmi les $\pi_{\mathrm{ph}}(t)\,dt$ photons arrivant sur $M_2$, une fraction $R$ est réfléchie. Les photons transmis conservent leur quantité de mouvement. En divisant l’impulsion reçue par $dt$, on trouve une force suivant $+\vec e_z$ de composante

$$\boxed{F_{\mathrm{pr}}(t)=\frac{2R\hbar\omega_L}{c}\pi_{\mathrm{ph}}(t)}.$$

### Q27

#### Solution

Les photons réfléchis emportent chacun l’énergie $\hbar\omega_L$. La puissance réfléchie, moyennée sur une période de la porteuse, vaut donc

$$\boxed{P_{\text{réfl}}(t)=R\hbar\omega_L\pi_{\mathrm{ph}}(t)}.$$

Il en résulte la relation de pression de radiation

$$\boxed{F_{\mathrm{pr}}(t)=\frac{2P_{\text{réfl}}(t)}{c}}.$$

### Q28

#### Solution

Soit $\mathcal S$ la surface éclairée sur le miroir. L’onde allant vers $M_2$ transporte la puissance moyenne

$$P_+(t)=\frac{\varepsilon_0 c\mathcal S}{2}|\mathcal E_+(t)|^2.$$

Avec $P_{\text{réfl}}=RP_+$, la force vaut $R\varepsilon_0\mathcal S|\mathcal E_+|^2$. À la limite $R\simeq1$,

$$\boxed{F_{\mathrm{pr}}(t)\simeq\varepsilon_0\mathcal S|\mathcal E_+(t)|^2}.$$

Cette force est instantanée à l’échelle du mouvement du miroir, après moyenne sur les oscillations optiques.

### Q29

#### Solution

La définition (25) donne $P_i=\hbar\omega_L|a_i|^2$. Ainsi

$$\boxed{|a_i|^2=\frac{P_i}{\hbar\omega_L}}.$$

C’est le **nombre de photons incidents par unité de temps**. L’amplitude $a_i$ s’exprime en $\mathrm{s}^{-1/2}$.

Dans la cavité, les termes d’interférence des énergies électrique et magnétique se compensent car les deux ondes ont des sens de propagation opposés. Chaque onde transporte une énergie égale à sa puissance multipliée par $L/c$ dans le volume considéré. À l’ordre retenu en $\xi/L$,

$$E_{\mathrm{em}}\simeq\frac{\varepsilon_0\mathcal S L}{2}(1+R)|\mathcal E_+|^2.$$

Pour $R\simeq1$, la définition (24) donne donc

$$\boxed{|a|^2\simeq\frac{E_{\mathrm{em}}}{\hbar\omega_L}}.$$

C’est le **nombre moyen de photons stockés**. L’amplitude $a$ est sans dimension.

### Q30

#### Solution

Les facteurs de conversion des champs en amplitudes photoniques sont constants. Dans l’équation de Q24, le coefficient d’injection après division par le facteur de (24) devient

$$\sqrt{\frac{\gamma c}{4L}}\sqrt{\frac{2L}{c}}=\sqrt{\frac{\gamma}{2}}.$$

L’évolution du champ normalisé est ainsi régie par

$$\boxed{\dot a\simeq-\left[\frac{\gamma}{2}+i(\Delta+G_c\xi)\right]a+\sqrt{\frac{\gamma}{2}}\,a_i}.$$

### Q31

#### Solution

La force de rappel suivant $Oz$ est $-K\xi$. La combinaison de Q28 et (24) donne une force de pression $F_{\mathrm{pr}}\simeq(\hbar\omega_L/L)|a|^2$. Le principe fondamental de la dynamique appliqué au miroir donne

$$\boxed{\ddot\xi+\Omega^2\xi\simeq\frac{\hbar\omega_L}{mL}|a|^2}$$

$$\boxed{\Omega=\sqrt{\frac Km}}.$$

La pulsation $\Omega$ est celle des oscillations libres du miroir en l’absence de lumière.

### Q32

#### Solution

À position fixée, l’énergie optique libre décroît sur la durée $1/\gamma$ et l’amplitude sur la durée $2/\gamma$. Si $\gamma\gg\Omega$, ces deux temps sont courts devant le temps mécanique $1/\Omega$. **La cavité peut se vider et se remplir avant que le miroir ne se déplace sensiblement.**

### Q33

#### Solution

Notons $b\equiv\gamma/2$ et $d(\xi)\equiv\Delta+G_c\xi$. Pour une position figée, la solution de Q30 est la somme d’une solution constante et d’un transitoire proportionnel à $\exp[-(b+i d)t]$. Ce dernier disparaît pour $t\gg1/\gamma$. Le miroir évoluant lentement, on prend la solution stationnaire à sa position instantanée.

$$\boxed{a(t)\simeq\frac{\sqrt{\gamma/2}}{\gamma/2+i[\Delta+G_c\xi(t)]}\,a_i}$$

Cette approximation suppose que la solution stationnaire varie peu en un temps de réponse optique, notamment lors du franchissement de la résonance.

### Q34

#### Solution

Posons $J\equiv|a_i|^2$ et $D(\xi)\equiv b^2+d(\xi)^2$. En prenant le carré du module en Q33, on obtient $|a|^2\simeq bJ/D(\xi)$. La pression de radiation exerce donc la force

$$\boxed{F_{\mathrm{pr}}(\xi)\simeq\frac{\hbar\omega_L}{L}\frac{bJ}{b^2+(\Delta+G_c\xi)^2}}.$$

Avec $P_i=\hbar\omega_LJ$, elle est maximale à résonance et sa valeur maximale est $P_i/(Lb)$.

### Q35

#### Solution

À l’équilibre, le rappel élastique compense la pression de radiation. En utilisant Q34, on obtient, dans l’approximation quasi statique,

$$\boxed{K\xi\left[b^2+(\Delta+G_c\xi)^2\right]=\frac{\hbar\omega_L b}{L}|a_i|^2}.$$

Le facteur entre crochets étant strictement positif, tout équilibre sous éclairage non nul se situe en $\xi>0$.

### Q36

#### Solution

Si $a_i=0$, l’équation de Q35 se réduit à $K\xi=0$. L’énergie potentielle élastique $K\xi^2/2$ a un minimum strict à l’origine. Il existe **un unique équilibre stable en $\xi=0$**. En l’absence d’amortissement, une petite perturbation donne des oscillations de pulsation $\Omega$.

### Q37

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

### Q38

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

### Q39

#### Solution

Introduisons la fonction $H(\xi)\equiv\xi D(\xi)$. D’après Q35, les équilibres sont les intersections de son graphe avec une horizontale de hauteur positive. Sa dérivée est

$$H'(\xi)=3G_c^2\xi^2+4\Delta G_c\xi+\Delta^2+b^2.$$

Pour $\Delta\geqslant0$, cette dérivée est strictement positive sur le demi-axe physique. Pour $\Delta<0$, son minimum est atteint en $\xi=-2\Delta/(3G_c)$ et vaut

$$H'_{\min}=b^2-\frac{\Delta^2}{3}.$$

Si ce minimum est nul, $H$ reste strictement croissante car sa dérivée ne s’annule qu’en un point. Pour avoir plusieurs intersections, il faut donc un minimum strictement négatif, d’où la condition nécessaire

$$\boxed{\Delta<-\frac{\sqrt3}{2}\gamma}.$$

### Q40

#### Solution

Sous cette condition, les deux racines positives de $H'$ sont

$$\boxed{\xi_\pm=\frac{-2\Delta\pm\sqrt{\Delta^2-3b^2}}{3G_c}}.$$

La dérivée est positive avant $\xi_-$, négative entre les deux racines, puis positive après $\xi_+$. Ainsi $H(\xi_-)$ est un maximum local et $H(\xi_+)$ un minimum local. La hauteur de l’horizontale de Q39 est $\hbar\omega_L bJ/(KL)$. Posons

$$J_{\min}\equiv\frac{KL}{\hbar\omega_L b}\,\xi_+\left[b^2+(\Delta+G_c\xi_+)^2\right],$$

$$J_{\max}\equiv\frac{KL}{\hbar\omega_L b}\,\xi_-\left[b^2+(\Delta+G_c\xi_-)^2\right].$$

On obtient plus d’une position d’équilibre distincte exactement pour

$$\boxed{|a_i|^2\in[J_{\min},J_{\max}]}.$$

Il existe **trois positions distinctes à l’intérieur de l’intervalle et deux à chaque borne**, dont une double. La bistabilité stricte correspond à l’intervalle ouvert.

### Q41

#### Solution

La puissance sortant par $M_2$ vaut $TP_+$. Par (24) et Q28,

$$P_t=\frac{cT}{2L}\hbar\omega_L|a|^2.$$

Avec $cT/L\simeq\gamma$, puis Q33 et $P_i=\hbar\omega_L|a_i|^2$, on en déduit

$$\boxed{P_t\simeq\frac{P_i}{1+4(\Delta+G_c\xi)^2/\gamma^2}}.$$

À l’équilibre, Q35 permet aussi d’éliminer la puissance incidente.

$$\boxed{P_t\simeq KLb\,\xi}$$

La puissance transmise mesure alors directement le déplacement du miroir.

### Q42

#### Solution

À l’équilibre, les deux puissances s’expriment en fonction de la position $\xi$ du miroir.

$$P_i(\xi)=\frac{KL}{b}H(\xi)$$

$$P_t(\xi)\simeq KLb\,\xi.$$

Ainsi la plus petite position stable donne le plateau de faible transmission et la plus grande le plateau de forte transmission. La branche intermédiaire est instable. Les deux branches stables peuvent être peu inclinées loin des points de retournement, puisque leur pente vaut $b^2/H'(\xi)$.

- **À puissance croissante**, le miroir suit la branche basse jusqu’au maximum local de $P_i(\xi)$ en $\xi_-$. L’équilibre bas disparaît au-delà de $P_i=\hbar\omega_LJ_{\max}$. Le miroir passe sur la branche haute.
- **À puissance décroissante**, il reste sur la branche haute jusqu’au minimum local de $P_i(\xi)$ en $\xi_+$. Il revient sur la branche basse en dessous de $P_i=\hbar\omega_LJ_{\min}$.

Les puissances de basculement sont différentes. **Dans la zone de bistabilité, la transmission dépend du sens du balayage.** C’est l’hystérésis observée sur la figure 3. Les niveaux moyens indiqués sont environ $0{,}2\ \mathrm{mW}$ à l’aller et $5\ \mathrm{mW}$ au retour. Les valeurs $1{,}1\ \mathrm W$ et $2{,}2\ \mathrm W$ délimitent le balayage.

Le modèle quasi statique explique les branches et leur disparition. La stabilisation après chaque saut suppose en pratique une dissipation, absente de l’équation mécanique idéale de Q31.

## Bilan

Dans une cavité symétrique sans absorption, la transmission est totale à résonance. Pour des miroirs très réfléchissants, la largeur à mi-hauteur est voisine du taux de perte d’énergie $\gamma$. Le mode 3000 atteint ici un facteur de qualité de l’ordre de $10^6$.

Le déplacement du miroir décale la résonance et modifie en retour la force lumineuse. Pour un laser suffisamment désaccordé vers les basses fréquences et un flux incident compris strictement entre les deux seuils de Q40, deux positions stables coexistent. Leur disparition à des puissances différentes explique le cycle de transmission.
