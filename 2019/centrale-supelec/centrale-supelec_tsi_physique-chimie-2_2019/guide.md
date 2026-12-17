# Centrale-Supélec TSI — Physique-chimie 2 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve (4 heures, calculatrice autorisée) étudie trois mesures ou dimensionnements dont il faut expliquer le mécanisme physique. Les parties sont indépendantes.

- **Accordeur de guitare, Q1 à Q36.** On suit une fréquence depuis la corde jusqu'au signal logique. Les outils sont la décomposition en harmoniques, les impédances complexes, les ALI en régime linéaire ou saturé et la charge d'un condensateur.
- **Chauffage d'une voiture de TGV, Q37 à Q52.** Le bilan local d'énergie conduit à la résistance thermique d'une paroi. La difficulté se déplace ensuite vers la modélisation : quelles surfaces perdent de la chaleur, et le renouvellement de l'air est-il déjà compté dans ces pertes ?
- **Effet Hall, Q53 à Q66.** On passe de la déviation d'un porteur à une tension mesurable. Un dessin avec le sens du courant, distinct de celui de la vitesse, permet de traiter les deux signes de charge sans apprendre deux formules.

Une répartition possible est de consacrer 1 h 50 à la première partie, 1 h 10 à la deuxième, 45 min à la troisième et 15 min aux vérifications. Les filtres simples, le bilan sur la tranche de solide et la relation courant-vitesse sont de bons points d'entrée. Garder du temps pour Q50–Q52 : l'estimation repose autant sur le choix du modèle que sur les calculs.

**Lecture des documents.** L'extraction ne conserve pas les courbes des figures 2, 5, 6 et 7 ni celles du document réponse. Pour ces lectures, les solutions donnent le critère à appliquer et séparent la valeur prévue par le modèle d'une valeur effectivement mesurée.

## Partie I — Accordeur de guitare

Les étages linéaires modifient l'amplitude et la phase de chaque composante sans changer sa fréquence. Le comparateur, au contraire, déforme volontairement le signal : ce sont les dates de ses fronts qui serviront à la mesure.

**I.A — Le signal**

### Q1
> [!INDICATION]
> Chercher le niveau autour duquel les aires algébriques s'équilibrent, sur un motif complet.

#### Solution
Sur un intervalle de durée $T$ égale à une période, on cherche le niveau constant qui donnerait la même aire que la courbe :
$$\overline{u_e}=\frac{1}{T}\int_{t_0}^{t_0+T}u_e(t)\,\mathrm dt.$$
Graphiquement, on ajuste une droite horizontale jusqu'à ce que les aires comprises entre la droite et la courbe se compensent. C'est la composante continue, que l'on peut aussi retrouver à fréquence nulle dans un spectre d'amplitude convenablement étalonné. **Aucune moyenne numérique ne peut être lue dans l'extraction** : il reste les graduations 0, 10 et 20 mV mais pas le dessin du signal.

> [!PIEGE]
> Le milieu de l'échelle verticale n'est pas une mesure. Même la demi-somme du maximum et du minimum ne donne la moyenne que pour certaines formes de signaux.

### Q2
> [!INDICATION]
> Sur une courbe qui comporte plusieurs bosses différentes, chercher le retour du motif entier plutôt que l'écart entre deux bosses quelconques.

#### Solution
On choisit deux occurrences d'un même détail, à la même phase, et on compte $N$ périodes entre leurs dates $t_1$ et $t_2$. On obtient
$$T\simeq\frac{t_2-t_1}{N}.$$
Si les dates ont été lues en millisecondes, la conversion directe en hertz est
$$\boxed{f_{co}(\mathrm{Hz})\simeq\frac{1000N}{(t_2-t_1)(\mathrm{ms})}}$$
Mesurer sur plusieurs périodes réduit l'influence de l'erreur de lecture des abscisses. Sans le tracé, on ne peut pas compter les motifs : 10 ms est la durée affichée, pas une période indiquée.

### Q3
> [!INDICATION]
> L'hypothèse « légèrement désaccordée » permet de comparer une mesure à des valeurs de référence qui, elles, sont distinctes.

#### Solution
On convertit la période en fréquence, puis on cherche la valeur voisine dans le tableau 1. Pour le **Mi aigu** retenu plus loin, la fréquence nominale $329{,}6\,\mathrm{Hz}$ correspond à
$$T_{ac}=\frac{1}{329{,}6\,\mathrm{Hz}}\simeq 3{,}03\,\mathrm{ms}.$$
Un motif se répétant à peu près toutes les 3 ms indiquerait donc le Mi aigu. C'est cohérent avec le choix fait en I.D ; sans la courbe, on ne peut pas identifier indépendamment la corde de la figure 2.

### Q4
> [!INDICATION]
> Que resterait-il du signal si son spectre ne contenait que le continu et une seule fréquence non nulle ?

#### Solution
Avec ces seules composantes, on aurait une sinusoïde éventuellement décalée verticalement. Un motif périodique de corde qui n'a pas cette forme nécessite **des harmoniques supérieurs**, aux fréquences $2f_{co},3f_{co},\ldots$ ; certains peuvent avoir une amplitude nulle. Ils rendent compte de la forme du motif. Une raie en zéro traduit seulement la moyenne, et ne suffit pas à prouver que le motif, une fois recentré, n'est pas sinusoïdal.

**I.B — Premier filtre**

### Q5
> [!INDICATION]
> Écrire un diviseur de tension en identifiant le composant aux bornes duquel on observe la sortie.

#### Solution
En régime sinusoïdal permanent, $\underline U_e$ et $\underline U_1$ sont les amplitudes complexes à la même pulsation. On définit $H_1=\underline U_1/\underline U_e$. Dans le circuit série, la tension de sortie est celle de $R_1$ et l'impédance du condensateur est $1/(j\omega C_1)$. D'où
$$\begin{aligned}
H_1(j\omega)&=\frac{R_1}{R_1+1/(j\omega C_1)}\\
&=\frac{j\omega R_1C_1}{1+j\omega R_1C_1}.
\end{aligned}$$
Le rapport est sans dimension, comme le produit $\omega R_1C_1$.

### Q6
> [!INDICATION]
> Examiner d'abord les fréquences extrêmes, puis chercher le module au point où les deux termes du dénominateur ont même module.

#### Solution
À fréquence nulle, le condensateur est ouvert et la sortie sur la résistance est nulle. À très haute fréquence, le condensateur est assimilable à un fil et toute la tension d'entrée se retrouve en sortie. On reconnaît un **passe-haut du premier ordre**.

Pour $\omega_1=1/(R_1C_1)$, le numérateur de $H_1$ vaut $j$ et le dénominateur $1+j$. Le module vaut donc $1/\sqrt 2$. C'est la **pulsation de coupure à $-3\,\mathrm{dB}$**, par rapport au module maximal égal à 1.

### Q7
> [!INDICATION]
> Sur l'échelle logarithmique, placer d'abord le plateau de la bande passante, puis la pente due au premier ordre.

#### Solution
Le gain en tension est $20\log_{10}|H_1|$. À gauche de $\omega_1$, le module asymptotique est proportionnel à $\omega$ : la droite monte de 20 dB chaque fois que la pulsation est multipliée par dix. À droite, le module asymptotique est constant et égal à 1. Les points suivants, à placer à intervalles égaux en abscisse, définissent le tracé :

| $\omega/\omega_1$ | $0{,}01$ | $0{,}1$ | $1$ | $10$ |
|---|---:|---:|---:|---:|
| Gain asymptotique (dB) | $-40$ | $-20$ | $0$ | $0$ |

> [!PIEGE]
> Au raccord, les asymptotes passent à 0 dB ; c'est la courbe réelle qui passe à environ $-3\,\mathrm{dB}$.

### Q8
> [!INDICATION]
> Convertir le produit $R_1C_1$ en secondes et situer la coupure par rapport à la plus grave des six notes.

#### Solution
La constante de temps vaut $100\times10^3\times100\times10^{-9}\,\mathrm s$, soit $0{,}010\,\mathrm s$. La fréquence de coupure vaut donc
$$\boxed{f_1=\frac{1}{2\pi R_1C_1}\simeq 15{,}9\,\mathrm{Hz}}$$
Le continu est entièrement bloqué. Même pour la fondamentale la plus basse, $82{,}4\,\mathrm{Hz}$, le module est déjà voisin de $0{,}98$ ; il est encore plus proche de 1 pour le Mi aigu. Ce premier étage **recentre le signal sans en isoler la fondamentale** : les harmoniques sont eux aussi transmis.

**I.C — Deuxième filtre · I.C.1 — Préambule**

### Q9
> [!INDICATION]
> Utiliser la règle de l'ALI idéal en régime linéaire au nœud commun aux deux impédances.

#### Solution
L'entrée non inverseuse est portée à la tension $\underline e$. La contre-réaction sur l'entrée inverseuse, dans le régime linéaire imposé, permet d'écrire $V^-=\underline e$. Aucun courant ne pénètre dans l'ALI. Le courant allant de la sortie à la masse traverse donc successivement $Z'$ puis $Z$. Le potentiel du point milieu est
$$V^-=\frac{Z}{Z+Z'}\underline s.$$
En égalant les deux expressions de $V^-$, on trouve la fonction de transfert du non-inverseur :
$$\boxed{H=1+\frac{Z'}{Z}}$$

### Q10
> [!INDICATION]
> Distinguer ce qui fixe le gain et ce qui détermine la charge imposée au capteur.

#### Solution
Avec deux résistances, la fonction de transfert est le réel positif $1+R'/R$. Une sinusoïde est amplifiée sans inversion de signe, dans le rapport fixé par les composants. Comme ce rapport ne dépend pas de la pulsation, toutes les composantes d'un signal sont amplifiées de même dans le modèle linéaire idéal. **L'intérêt est d'augmenter l'amplitude sans prélever de courant à la source de signal.**

**I.C.2 — Amplification (légèrement) sélective**

### Q11
> [!INDICATION]
> En parallèle, choisir la grandeur électrique qui s'additionne directement.

#### Solution
La résistance et le condensateur ont la même tension ; leurs courants s'ajoutent. L'admittance équivalente vaut donc $1/R_2+j\omega C_2$. En l'inversant :
$$\boxed{Z_{\mathrm{eq}}=\frac{R_2}{1+j\omega R_2C_2}}$$
Vérification : à haute fréquence le condensateur court-circuite la branche et l'impédance équivalente tend vers zéro, pas vers $R_2$.

### Q12
> [!INDICATION]
> Reprendre le non-inverseur en repérant quelle branche est du côté de la sortie.

#### Solution
$R_3$ relie l'entrée inverseuse à la masse ; c'est $Z$ dans la formule de Q9. La branche parallèle de Q11 assure le retour de la sortie ; c'est $Z'$. Par conséquent
$$\boxed{\frac{\underline U_2}{\underline U_1}=1+\frac{R_2/R_3}{1+j\omega R_2C_2}}$$
Le terme 1 appartient à la fonction de transfert du non-inverseur ; le condensateur n'agit que sur le terme supplémentaire.

### Q13
> [!INDICATION]
> Identifier séparément le coefficient sans dimension au numérateur et le temps qui multiplie la pulsation.

#### Solution
On compare le terme ajouté à 1 à $G_0/(1+j\omega/\omega_2)$. Le rapport résistif donne **$G_0=R_2/R_3$**. La constante de temps $R_2 C_2$ doit être l'inverse de la pulsation caractéristique, donc **$\omega_2=1/(R_2 C_2)$**. C'est bien $R_2$ qui intervient dans cette pulsation, car elle est en parallèle avec le condensateur.

### Q14
> [!INDICATION]
> Dans chaque limite, revenir au montage résistif obtenu si le condensateur est ouvert ou remplacé par un fil.

#### Solution
À basse fréquence le condensateur est ouvert. On retrouve le gain non inverseur **$1+R_2/R_3=1+G_0$**. À haute fréquence, la sortie est reliée directement à l'entrée inverseuse par l'impédance devenue nulle : le montage se comporte en suiveur, de **gain 1**. Ces deux gains étant positifs, ils donnent directement les limites du module.

### Q15
> [!INDICATION]
> Comparer l'intervalle des fondamentales à la fréquence trouvée, sans confondre gain du plateau et paramètre $G_0$.

#### Solution
Le produit $R_2C_2$ vaut $3{,}196\times10^{-4}\,\mathrm s$. On obtient
$$f_2=\frac{1}{2\pi R_2C_2}\simeq 4{,}98\times10^2\,\mathrm{Hz}.$$
Le rapport $G_0=680/6$ vaut environ 113, donc le gain des basses fréquences vaut environ 114. Les six fondamentales, de $82{,}4$ à $329{,}6\,\mathrm{Hz}$, bénéficient d'une forte amplification. Par exemple le module vers 330 Hz vaut encore environ 95. Les composantes de fréquences plus élevées sont moins amplifiées. Ce filtre **préamplifie en favorisant la fondamentale**, sans assurer la sélection étroite demandée à l'étage suivant.

> [!PIEGE]
> Un gain de tension égal à 1 en haute fréquence signifie « pas d'amplification », non pas « pas de signal ».

**I.D — Filtrage (très) sélectif commandé · I.D.1 — Diagramme de Bode**

### Q16
> [!INDICATION]
> Se demander de chaque côté de quelle fréquence la transmission doit redevenir faible.

#### Solution
Il faut conserver un petit intervalle de fréquences autour de la fréquence attendue de la corde. Un simple passe-bas ne rejetterait pas une note plus grave ; un simple passe-haut laisserait passer les harmoniques. Le filtre est donc un **passe-bande sélectif**, dont le diagramme doit présenter un maximum étroit. Le sélecteur étant sur le Mi aigu, le centre prévu est $f_0\simeq329{,}6\,\mathrm{Hz}$, soit environ 330 Hz. Le rôle de l'horloge permet de prévoir ce résultat même si le pic de la figure 5 ne peut pas être lu.

### Q17
> [!INDICATION]
> Le niveau de référence des deux coupures est celui du maximum, pas nécessairement le zéro de l'axe vertical.

#### Solution
Sur l'échelle agrandie, on lit le gain maximal $G_{\max}$, puis on trace une horizontale 3 dB en dessous. Les deux intersections ont pour abscisses $f_-$ et $f_+$. À ces fréquences, le module est environ égal au module maximal divisé par $\sqrt{2}$. **La bande passante est $[f_-,f_+]$ ; sa largeur est $f_+-f_-$ en Hz.** Ni les intersections ni leur écart ne sont disponibles dans l'extraction. La fréquence centrale seule ne fixe pas la largeur.

### Q18
> [!INDICATION]
> Chercher une ordonnée à l'abscisse imposée, et non la distance en hertz au sommet.

> [!INDICATION]
> Revenir à la définition du décibel pour un rapport de tensions.

#### Solution
Soit $G_{315}=20\log_{10}|H_c(j2\pi\,315)|$ la valeur du gain de $F_c$ à cette abscisse. Une composante d'amplitude $A_2$ à l'entrée du filtre en ressort avec l'amplitude
$$A_3=A_2\,10^{G_{315}/20}.$$
Si $G_{315}<0$, le **facteur de division** est donc $10^{-G_{315}/20}$, supérieur à 1. Si l'on veut l'affaiblissement **par rapport au sommet** plutôt que de l'entrée à la sortie, le facteur de division est $10^{(G_{\max}-G_{315})/20}$. Sans l'ordonnée, le fait que $315\,\mathrm{Hz}$ soit en dessous de $329{,}6\,\mathrm{Hz}$ ne donne pas de facteur numérique.

**I.D.2 — Analyse spectrale**

### Q19
> [!INDICATION]
> Relier séparément l'offset, la répétition du motif et sa forme à trois propriétés du spectre.

#### Solution
Trois vérifications permettent de confronter les deux figures :

1. Si le signal oscille autour d'une valeur moyenne non nulle, il doit y avoir une composante continue, en $f=0$.
2. La raie fondamentale doit avoir pour fréquence l'inverse de la période du motif. Un signal proche du Mi aigu aurait sa fondamentale aux environs de $330\,\mathrm{Hz}$.
3. La forme autre qu'une sinusoïde se traduit par des raies supérieures, placées à des multiples entiers de la fondamentale et non à des fréquences quelconques.

Ces caractères constituent la justification de cohérence recherchée. Les tracés des figures 2 et 6 ne permettent pas, dans le texte transmis, d'y joindre les lectures de période et de fréquences.

### Q20
> [!INDICATION]
> Comparer d'abord les raies en zéro ; pour départager des spectres restants, examiner les amplitudes avec leurs unités.

#### Solution
Le module de $F_a$ est nul en zéro. À la fondamentale et à ses multiples, il vaut
$$|H_1(j2\pi f)|=\frac{1}{\sqrt{1+(f_1/f)^2}}.$$
Pour le Mi aigu l'écart à 1 est déjà très faible à la fondamentale et il diminue encore pour les harmoniques. Le bon spectre est donc **la réplique du spectre d'entrée privée de son continu**, aux très faibles modifications de hauteurs près. Les abscisses ne changent pas. La lettre parmi (a) à (d) demande la figure 7 complète.

### Q21
> [!INDICATION]
> Repartir du spectre de Q20, pas de celui du micro. Comparer l'amplification d'une raie basse à celle d'une raie plus haute.

#### Solution
Chaque amplitude est multipliée par le module du deuxième filtre à la fréquence de la raie. Pour $x=f/f_2$, mettre $H_2$ au même dénominateur donne
$$H_2=\frac{1+G_0+jx}{1+jx}.$$
Son module est
$$|H_2|=\sqrt{\frac{(1+G_0)^2+x^2}{1+x^2}}.$$
Il décroît du plateau $1+G_0$ vers 1. **Il faut donc une fondamentale beaucoup plus grande en valeur absolue qu'avant $F_b$, et des harmoniques moins grands relativement à cette fondamentale.** Il n'y a toujours pas de continu. On doit comparer les échelles (mV ou V), et non la seule hauteur des traits imprimés. Impossible d'attribuer une lettre sans les spectres.

### Q22
> [!INDICATION]
> Quelle forme temporelle correspond à une seule raie de fréquence non nulle dans un spectre unilatéral ?

#### Solution
Le passe-bande sélectionne la composante dont la fréquence est **déjà présente** près du maximum. Le spectre unilatéral de sortie comporte essentiellement une raie d'amplitude $A_3$ en $f_{co}$ ; les raies en $2f_{co},3f_{co},\ldots$ sont négligeables. On dessine donc une sinusoïde centrée sur zéro. Pour un passage montant par zéro choisi comme origine $t_0$ et $T=1/f_{co}$, les points repères du tracé sont :

| $t-t_0$ | $0$ | $T/4$ | $T/2$ | $3T/4$ | $T$ |
|---|---:|---:|---:|---:|---:|
| $u_3(t)$ | $0$ | $A_3$ | $0$ | $-A_3$ | $0$ |

Entre ces points, $u_3(t)\simeq A_3\sin(2\pi f_{co}(t-t_0))$. L'amplitude est de l'ordre du volt dans les conditions de l'énoncé.

> [!PIEGE]
> Placer la raie en $f_{ac}$ même pour une corde fausse ferait perdre l'information à mesurer. Le filtre règle la transmission, pas la fréquence de la corde.

**I.E — Mise en forme**

### Q23
> [!INDICATION]
> Suivre le fil de retour de la sortie et identifier le signe de l'entrée à laquelle il aboutit.

#### Solution
Le retour est **positif** : une hausse de $u_s$ relève $V^+$, ce qui tend à faire monter $u_s$ davantage. Sans contre-réaction sur $V^-$, un équilibre linéaire ne se maintient pas. Les états stables sont les deux saturations.

Les courants d'entrée d'un ALI idéal sont nuls, même en saturation. Avec $\epsilon=V^+-V^-$, la sortie vaut $+U_{\mathrm{sat}}$ pour $\epsilon>0$, et $-U_{\mathrm{sat}}$ pour $\epsilon<0$. L'égalité des potentiels d'entrée n'est plus une règle de fonctionnement ; on l'utilisera seulement pour localiser la limite d'une branche, juste avant basculement.

### Q24
> [!INDICATION]
> Dans le diviseur qui alimente $V^+$, repérer la résistance comprise entre le point milieu et la référence de potentiel.

#### Solution
Il n'entre pas de courant en $V^+$. Entre la sortie et la masse, $R_5$ et $R_4$ forment donc un diviseur non chargé. La tension mesurée par rapport à la masse est celle aux bornes de $R_4$. Posons
$$\beta=\frac{R_4}{R_4+R_5}.$$
Alors $V^+=\beta u_s$, tandis que l'entrée inverseuse est portée à $V^-=u_3$. Il vient
$$\boxed{\epsilon=\beta u_s-u_3}$$

### Q25
> [!INDICATION]
> Sur une branche du cycle, l'un des deux termes de la différence de potentiels est constant.

#### Solution
Tant qu'il n'y a pas de basculement, la sortie est fixée sur un niveau de saturation. Une variation $\Delta u_3$ entraîne donc $\Delta\epsilon=-\Delta u_3$. Si l'entrée monte, **$\epsilon$ diminue d'autant** ; si l'entrée descend, $\epsilon$ augmente. Cette relation ne s'applique pas à travers le saut de sortie lui-même.

### Q26
> [!INDICATION]
> Fixer d'abord la sortie compatible avec le signe initial, puis aller jusqu'à la limite de compatibilité de cet état.

#### Solution
Au départ, $\epsilon>0$, donc $u_s=+U_{\mathrm{sat}}$. Sur ce palier, $\epsilon=\beta U_{\mathrm{sat}}-u_3$. Lorsque $u_3$ augmente et franchit
$$\boxed{U_{\mathrm{seuil}}=\beta U_{\mathrm{sat}}},$$
$\epsilon$ devient négatif et la sortie saute à $-U_{\mathrm{sat}}$. Il faut alors changer le terme de retour dans la formule de Q24 :
$$\epsilon=-U_{\mathrm{seuil}}-u_3.$$
Juste après le saut, pour $u_3$ voisin de $+U_{\mathrm{seuil}}$, cette différence est franchement négative : le retour positif stabilise le nouvel état.

### Q27
> [!INDICATION]
> Ne pas repartir de la première expression de $\epsilon$ : la sortie a changé de signe.

#### Solution
Avec $u_s=-U_{\mathrm{sat}}$, la sortie reste basse tant que $-U_{\mathrm{seuil}}-u_3<0$. En diminuant, $u_3$ doit atteindre puis franchir **$-U_{\mathrm{seuil}}$** pour que $\epsilon$ devienne positif. La sortie saute alors vers $+U_{\mathrm{sat}}$ ; l'expression sur la nouvelle branche est $\epsilon=U_{\mathrm{seuil}}-u_3$. Il ne suffit donc pas de redescendre sous le seuil positif pour annuler le premier basculement.

### Q28
> [!INDICATION]
> Pour orienter le cycle, partir d'une entrée très négative et la faire croître, puis revenir en arrière.

#### Solution
Pour $u_3<-U_{\mathrm{seuil}}$, la sortie est nécessairement haute. En allant vers la droite sur le graphe, elle ne descend qu'au seuil positif. Au retour depuis une entrée très positive, elle reste basse jusqu'au seuil négatif. Cela donne le tracé suivant :

```text
u_s
+U_sat ─────────┬─────────→────────┐
                ↑                  ↓
−U_sat          └─────────←────────┴─────────
             −U_seuil           +U_seuil       u_3 →
```

C'est un comparateur **inverseur à hystérésis**. À l'intérieur de l'intervalle des seuils, une même valeur instantanée de $u_3$ peut donner deux valeurs de $u_s$ : il faut connaître la branche suivie.

### Q29
> [!INDICATION]
> Tracer les deux horizontales de seuil sur le signal d'entrée avant de commencer le signal de sortie.

> [!INDICATION]
> Une rencontre avec une horizontale ne suffit pas : vérifier le sens du franchissement et l'état de la sortie juste avant.

#### Solution
Avec les résistances indiquées, $\beta=1/11$. On place les deux horizontales à $\pm5/11\,\mathrm V$, soit $\pm0{,}455\,\mathrm V$. La sortie ne connaît que les niveaux $+5\,\mathrm V$ et $-5\,\mathrm V$.

| Événement sur $u_3$ | Construction sur $u_s$ |
|---|---|
| Franchissement du seuil positif à la montée | basculer à $-5\,\mathrm V$ si la sortie est haute |
| Franchissement du seuil négatif à la descente | basculer à $+5\,\mathrm V$ si la sortie est basse |
| Entre deux événements de ce type | prolonger le palier précédent |

On peut préciser le tracé pour la sinusoïde annoncée, d'amplitude $A=1\,\mathrm V$. Posons l'origine des temps à son passage par zéro à la montée. La saturation haute prend fin lorsque la phase atteint $\alpha=\arcsin(U_{\mathrm{seuil}}/A)$. La saturation basse prend fin à la phase $\pi+\alpha$. Sur une période en régime établi, le chronogramme correspondant est donc :

| Fraction de période depuis l'origine choisie | $0$ à $0{,}075$ | $0{,}075$ à $0{,}575$ | $0{,}575$ à $1$ |
|---|---:|---:|---:|
| Palier $u_s$ | $+5\,\mathrm V$ | $-5\,\mathrm V$ | $+5\,\mathrm V$ |

Si le signal d'un exemple reste entre les deux seuils, il faut au contraire **garder le même palier**, dont le signe dépend alors de l'état initial. Les deux entrées du document réponse n'étant pas restituées, on ne peut pas placer leurs fronts sur leurs axes respectifs.

### Q30
> [!INDICATION]
> Relier la sélectivité en fréquence de l'étage précédent à la condition d'amplitude nécessaire au comparateur.

#### Solution
Une corde très désaccordée donne une fondamentale hors de la bande utile de $F_c$. Elle reste à la fréquence $f_{co}$ mais son amplitude peut être si faible que $u_3$ ne franchit plus les seuils. **Le créneau disparaît ; le calculateur ne dispose plus de passages périodiques à compter.** Si c'est au contraire un harmonique qui tombe dans la bande sélectionnée, les fronts éventuels peuvent indiquer cet harmonique au lieu de la fondamentale.

**I.F — Retour sur le filtre sélectif commandé · I.F.1 — Capacité commutée**

### Q31
> [!INDICATION]
> Nommer l'armature dont on compte la charge avant de choisir le sens de la tension.

#### Solution
Prenons $q$ sur l'armature $P$ et le courant $i$ entrant par la borne $P$. La tension orientée vers $P$ est $u_C=V_P-V_N$ :

```text
             i →
P ────────── (+q) | | (−q) ────────── N
                 ←── u_C ──
```

La loi du condensateur s'écrit **$q=C u_C$** ; l'autre armature porte $-q$. Les signes du schéma sont des références algébriques : si $V_P<V_N$, le nombre $q$ est négatif. Pour une variation de tension, la charge reçue par $P$ est la variation de $q$, soit $C\,\Delta u_C$.

### Q32
> [!INDICATION]
> Garder la même armature dans les deux calculs. Nommer $X$ le nœud de l'armature qui n'est pas reliée en permanence à $B$.

> [!INDICATION]
> Redessiner successivement le circuit en remplaçant un interrupteur fermé par un fil et un interrupteur ouvert par une coupure.

#### Solution
La charge demandée est celle du côté $B$, donc la différence de potentiel à former est **$V_B-V_X$**.

- Première demi-période : $K_A$ relie $X$ à $A$ et $K_B$ est ouvert. Après la charge, $q_1=C_k(V_B-V_A)$.
- Deuxième demi-période : $A$ est déconnecté et $K_B$ relie $X$ à $B$. La tension entre armatures est nulle ; $q_2=0$.

La convention de transfert de l'énoncé donne
$$\boxed{\delta q=q_2-q_1=C_k(V_A-V_B)}$$
Pour $V_A>V_B$, la charge transférée dans le sens entrée-sortie est bien positive. On ne doit pas écrire $C_k V_B$ pour la deuxième charge : les **deux** armatures sont alors au potentiel $V_B$.

### Q33
> [!INDICATION]
> Compter les commutations complètes en distinguant une demi-période d'un cycle entier de transfert.

#### Solution
La séquence « charger puis décharger » revient une fois par période $T_k$. Si les tensions sont constantes, $N$ périodes transfèrent $N\delta q$. Pour $t\gg T_k$, les fractions de période aux extrémités sont négligeables :
$$Q\simeq \frac{t}{T_k}C_k(V_A-V_B).$$
Si les tensions évoluent sur un temps beaucoup plus long que $T_k$, on applique le même calcul cycle par cycle avec la différence $V_A-V_B$ du cycle considéré.

### Q34
> [!INDICATION]
> Passer d'une quantité par cycle à une quantité par seconde.

#### Solution
La moyenne sur une période complète est $I_m=\delta q/T_k$. Comme $1/T_k=f_k$, cela donne
$$\boxed{I_m=C_k f_k(V_A-V_B)}$$
L'unité est le coulomb par seconde. On n'affirme pas que le courant instantané a cette valeur : le courant s'écoule au moment des changements d'état, mais l'étage lent répond au transfert moyen.

### Q35
> [!INDICATION]
> Comparer la caractéristique moyenne du dipôle à une loi courant-tension connue, avec la même orientation.

#### Solution
La différence de potentiel $V_A-V_B$ et le courant orienté de $A$ vers $B$ sont proportionnels et de même signe. On peut donc écrire $V_A-V_B=R_k I_m$ avec
$$\boxed{R_k=\frac{1}{C_k f_k}}$$
Augmenter la fréquence de commutation augmente le nombre de transferts par seconde et **diminue** la résistance équivalente. C'est le sens physique de la dépendance en $1/f_k$.

### Q36
> [!INDICATION]
> Repérer où intervient une résistance dans la fréquence caractéristique d'une cellule. Distinguer le réglage de la fréquence et le choix du type de filtre.

#### Solution
Dans une cellule dont la constante de temps est $R C_f$, remplacer $R$ par le dipôle de Q35 rend la constante de temps proportionnelle à $1/f_k$. Par exemple,
$$\frac{1}{2\pi R_k C_f}=\frac{C_k}{2\pi C_f}f_k.$$
Une cellule du premier ordre seule ne donnerait pas le pic étroit recherché. On part d'un **montage passe-bande sélectif** dont les résistances règlent les constantes de temps. On commande les résistances équivalentes correspondantes par la même horloge : les rapports de résistances peuvent rester fixes pendant que le centre du filtre se déplace. Les rapports de capacités et la relation d'horloge sont choisis pour placer ce centre en $f_{ac}$.

> [!METHODE]
> « Commandé par la référence » n'oblige pas à commuter une seule fois par période de la note. Une horloge asservie à un multiple fixe de $f_{ac}$ permet de conserver un centre proportionnel à $f_{ac}$ tout en justifiant le modèle moyenné.

## Partie II — Dimensionnement du chauffage d'une voiture de TGV

On construit d'abord un élément de résistance thermique, puis le réseau de l'enveloppe. Le débit d'air neuf représente un transfert de matière : sa contribution énergétique se calcule séparément.

**II.A — Équation de la diffusion thermique dans une paroi solide**

### Q37
> [!INDICATION]
> Écrire deux énergies traversant chacune une face. Distinguer le sens $+x$ du sens entrant dans la tranche.

#### Solution
Le flux est compté positivement suivant $+x$. À gauche, $j(x,t)S\,\mathrm dt$ entre dans la tranche ; à droite, $j(x+\mathrm dx,t)S\,\mathrm dt$ en sort. Le transfert algébrique **net entrant** est leur différence. En développant la densité de flux de la face droite au premier ordre :
$$\begin{aligned}
\delta Q_{\mathrm{in}}&=S[j(x,t)-j(x+\mathrm dx,t)]\,\mathrm dt\\
&=-S\,\frac{\partial j}{\partial x}\,\mathrm dx\,\mathrm dt .
\end{aligned}$$
Un flux croissant avec $x$ fait perdre de l'énergie à la tranche : le signe négatif a donc le sens attendu.

### Q38
> [!INDICATION]
> Calculer la masse de matière qui emmagasine de l'énergie, et non la masse de la paroi entière.

#### Solution
Le volume est $S\,\mathrm dx$ et la masse $\rho S\,\mathrm dx$. À cette masse correspond la capacité thermique $\rho c S\,\mathrm dx$. La variation d'énergie interne de la tranche de solide est
$$\mathrm dU=\rho c S\,\mathrm dx\,\mathrm dT.$$
La température considérée est celle de la matière **au même endroit**, à deux instants voisins : on remplacera donc $\mathrm dT$ par $(\partial T/\partial t)\,\mathrm dt$, pas par $(\partial T/\partial x)\,\mathrm dx$.

### Q39
> [!INDICATION]
> Quel bilan fait intervenir à la fois l'énergie accumulée de Q38 et la chaleur reçue de Q37 ?

#### Solution
Le premier principe exprime la conservation de l'énergie. Pour cette tranche solide immobile dont l'énergie mécanique ne varie pas, il n'y a ni travail échangé ni source volumique de chaleur : $\mathrm dU=\delta Q_{\mathrm{in}}$. En divisant les deux expressions par $S\,\mathrm dx\,\mathrm dt$, on obtient
$$\boxed{\rho c\frac{\partial T}{\partial t}=-\frac{\partial j}{\partial x}}$$
Si autant de chaleur entre qu'il en sort, le second membre est nul : la température locale n'évolue pas.

### Q40
> [!INDICATION]
> Examiner la direction spontanée du transfert pour fixer le signe de la loi constitutive.

#### Solution
La loi de Fourier relie la densité de flux thermique au gradient de température. Dans le modèle unidimensionnel :
$$\boxed{j(x,t)=-\lambda\frac{\partial T}{\partial x}}$$
Le vecteur correspondant est $j\vec u_x$. Avec une température qui décroît vers la droite, le gradient est négatif et la chaleur s'écoule vers la droite, conformément au signe de la formule.

### Q41
> [!INDICATION]
> Injecter la loi constitutive dans le bilan de conservation et identifier le coefficient de la dérivée spatiale seconde.

#### Solution
À conductivité uniforme, la dérivée spatiale de $j$ vaut $-\lambda\partial_x^2T$. Les signes négatifs de Q39 et de la loi de Fourier se compensent :
$$\frac{\partial T}{\partial t}=\frac{\lambda}{\rho c}\frac{\partial^2 T}{\partial x^2}.$$
On identifie **$D=\lambda/(\rho c)$**, de dimension longueur au carré divisée par temps. Une forte conductivité favorise l'uniformisation ; une grande capacité thermique volumique $\rho c$ la ralentit.

**II.B — Régime stationnaire**

### Q42
> [!INDICATION]
> Supprimer le terme d'évolution temporelle, intégrer en $x$, puis utiliser les deux conditions aux limites.

#### Solution
Le régime stationnaire impose $\partial_tT=0$, pas nécessairement $\partial_xT=0$. L'équation de diffusion dans la paroi homogène impose donc $T''(x)=0$. Le profil est $T(x)=A x+B$ ; la face gauche fixe $B=T_1$, et la face droite donne $A=(T_2-T_1)/e$. Ainsi
$$\boxed{T(x)=T_1+(T_2-T_1)\frac{x}{e}}$$
C'est le segment reliant les températures des deux faces.

### Q43
> [!INDICATION]
> La pente du profil détermine une densité de flux ; la puissance s'obtient seulement après prise en compte de la section.

#### Solution
En introduisant la pente précédente dans la loi de Fourier, on trouve
$$j=\frac{\lambda}{e}(T_1-T_2).$$
La puissance traversant la section orientée vers la droite est alors
$$\boxed{\mathcal P_{\mathrm{th}}=\frac{\lambda S}{e}(T_1-T_2)}$$
Le champ vectoriel $\vec j=j\vec u_x$ est le même en tout point du volume. Il n'y a ni perte de puissance entre les deux faces ni accumulation dans la tranche. Si $T_2>T_1$, la puissance **orientée** est négative, ce qui indique simplement un transfert vers la gauche.

### Q44
> [!INDICATION]
> Faire l'analogie entre différence de température et différence de potentiel, puis entre puissance thermique et courant.

#### Solution
La loi du dipôle thermique en régime stationnaire est $T_1-T_2=R_{\mathrm{th}}\mathcal P_{\mathrm{th}}$. L'expression de Q43 donne
$$\boxed{R_{\mathrm{th}}=\frac{e}{\lambda S}}$$
Cette résistance s'exprime en kelvins par watt. Épaissir la paroi augmente la résistance ; augmenter sa section permet à une même différence de température de faire passer davantage de puissance.

**Loi de Newton**

### Q45
> [!INDICATION]
> La loi de Newton donnée dans le sujet porte sur une grandeur par unité de surface.

#### Solution
La densité de flux vers le fluide vaut $h(T_{2,p}-T_{2,f})$. Comme elle est uniforme sur la face d'aire $S$, sa puissance sortante vaut
$$\boxed{\mathcal P_{\mathrm{cc}}=hS(T_{2,p}-T_{2,f})}$$
Elle est positive si la paroi est plus chaude que le fluide. Les deux températures sont prises du même côté de la paroi solide, de part et d'autre de l'interface modélisée.

### Q46
> [!INDICATION]
> Chercher le rapport entre la chute de température à l'interface et la puissance qui la traverse.

#### Solution
En isolant la chute de température dans Q45, on trouve
$$T_{2,p}-T_{2,f}=\frac{1}{hS}\mathcal P_{\mathrm{cc}}.$$
La résistance de l'interface est donc **$R_{\mathrm{cc}}=1/(hS)$**. Il s'agit bien d'une résistance en série avec celle de la paroi : en stationnaire, un watt qui traverse la paroi doit aussi passer dans le fluide. Pour cette même puissance, on additionne la chute à travers le solide et celle à l'interface.

**II.C — Chauffage d'une voiture de TGV**

### Q47
> [!INDICATION]
> Ne pas confondre une conductivité propre au matériau et un coefficient d'échange avec un fluide en mouvement.

#### Solution
Même pour le même couple verre-air, le coefficient $h$ dépend de l'écoulement à proximité de la vitre. À l'extérieur du train en mouvement, l'air est renouvelé rapidement au voisinage du verre. L'échange étant plus intense que du côté de l'habitacle, **$h_e$ est plus grand que $h_i$**. Les valeurs $25$ et $8\,\mathrm{W\,m^{-2}\,K^{-1}}$ sont cohérentes avec cette différence de conditions d'écoulement.

### Q48
> [!INDICATION]
> Calculer l'énergie nécessaire par kilogramme d'air admis, puis la masse admise en une seconde.

#### Solution
Le chauffage fait passer un débit d'air de $T_{\mathrm{ext}}$ à $T_{\mathrm{int}}$. Le bilan d'un écoulement à pression sensiblement constante se fait avec l'enthalpie. À $c_p$ constant, l'accroissement d'enthalpie massique est $\Delta h=c_p(T_{\mathrm{int}}-T_{\mathrm{ext}})$. Le débit massique étant $D_m=\rho_{\mathrm{air}}D_V$, la puissance nécessaire, hors variations mécaniques, est
$$\boxed{\mathcal P_{\mathrm{air\ neuf}}=D_m\Delta h=D_m c_p(T_{\mathrm{int}}-T_{\mathrm{ext}})}$$
C'est une puissance à fournir en continu, même une fois la consigne atteinte : chaque seconde un nouveau lot d'air froid entre.

### Q49
> [!INDICATION]
> Comparer les deux situations sans modifier le débit de ventilation imposé par l'énoncé.

#### Solution
Fixer les températures fixe les pertes à travers les parois ; à débit imposé, la perte due à l'air neuf ne dépend pas non plus du nombre de passagers. Or les passagers fournissent eux-mêmes de la chaleur à l'habitacle. Le chauffage doit fournir la différence entre les pertes et cet apport. **C'est donc la voiture vide qui demande la puissance de chauffage la plus grande.**

### Q50
> [!INDICATION]
> Dessiner deux chemins entre l'air intérieur et l'air extérieur. Quelles couches un watt doit-il traverser s'il passe par une vitre ? S'il passe par un panneau opaque ?

> [!INDICATION]
> Calculer les résistances par unité d'aire sous la forme $r=RS$, puis utiliser les surfaces pour convertir ces résultats en conductances de la voiture.

#### Solution
**1. Choix des surfaces.** Pour une voiture entre deux autres voitures à température voisine, les surfaces exposées sont les grands flancs, le toit et le sol. L'aire totale correspondante est $2L(h+\ell)=219{,}60\,\mathrm{m^2}$. Il y a douze vitres pour l'ensemble de la voiture, et non douze par côté. Les aires à utiliser sont
$$\begin{aligned}
S_v&=12(2{,}000)(0{,}840)=20{,}16\,\mathrm{m^2},\\
S_p&=219{,}60-20{,}16=199{,}44\,\mathrm{m^2}.
\end{aligned}$$

**2. Traversée d'une vitre.** On rencontre successivement le film d'échange intérieur, le premier verre, la lame d'air, le deuxième verre et le film extérieur. Pour une couche solide ou la lame d'air immobile, $r=e/\lambda$ ; pour un film d'échange, $r=1/h$. Ainsi
$$\begin{aligned}
r_v&=\frac{1}{h_i}+\frac{e_{vi}}{\lambda_v}
+\frac{e_{\mathrm{air}}}{\lambda_{\mathrm{air}}}
+\frac{e_{ve}}{\lambda_v}+\frac{1}{h_e}\\
&=\left(\frac18+\frac{0{,}008}{1{,}15}+\frac{0{,}012}{0{,}03}+\frac1{25}\right)\mathrm{m^2\,K\,W^{-1}}\\
&\simeq 0{,}572\,\mathrm{m^2\,K\,W^{-1}} .
\end{aligned}$$

**3. Traversée d'une paroi opaque.** Le modèle ne demande ici que les trois couches conductrices :
$$\begin{aligned}
r_p&=\frac{e_{\mathrm{st}}}{\lambda_{\mathrm{st}}}
+\frac{e_{\mathrm{lv}}}{\lambda_{\mathrm{lv}}}
+\frac{e_{\mathrm{Al}}}{\lambda_{\mathrm{Al}}}\\
&=\left(\frac{0{,}004}{1}+\frac{0{,}024}{0{,}051}+\frac{0{,}004}{237}\right)\mathrm{m^2\,K\,W^{-1}}\\
&\simeq 0{,}475\,\mathrm{m^2\,K\,W^{-1}} .
\end{aligned}$$
C'est la laine de verre qui assure presque toute la résistance de ce chemin ; la forte conductivité du métal rend sa propre résistance très faible.

**4. Association des chemins.** Les deux branches relient les mêmes températures d'air. Ce sont donc leurs **puissances** qui s'ajoutent, et par conséquent leurs conductances :
$$\begin{aligned}
\frac{1}{R_{\mathrm{tot}}}
&=\frac{S_v}{r_v}+\frac{S_p}{r_p}\\
&\simeq (35{,}2+420{,}2)\,\mathrm{W\,K^{-1}}.
\end{aligned}$$
La résistance de l'enveloppe est
$$\boxed{R_{\mathrm{tot}}\simeq 2{,}20\times10^{-3}\,\mathrm{K\,W^{-1}}}$$

Si l'on modélise au contraire **six faces exposées**, les deux abouts ajoutent $2\ell h=11{,}68\,\mathrm{m^2}$ à la surface opaque, et non à la surface vitrée. La conductance devient environ $480\,\mathrm{W\,K^{-1}}$ et la résistance $2{,}08\times10^{-3}\,\mathrm{K\,W^{-1}}$.

> [!METHODE]
> Additionner les $e/\lambda$ le long d'un chemin, puis les $S/r$ entre chemins. L'unité change au passage : $\mathrm{m^2\,K\,W^{-1}}$ pour $r$, $\mathrm{W\,K^{-1}}$ pour $S/r$.

### Q51
> [!INDICATION]
> Faire un bilan sur l'habitacle entier. Quel terme disparaît lorsque sa température est constante ?

> [!INDICATION]
> Le débit est fourni en mètres cubes par heure ; vérifier l'unité avant de le multiplier par la masse volumique.

#### Solution
La température est maintenue : le bilan ne comporte pas de terme d'accumulation. La différence entre $20\,^\circ\mathrm C$ et $-4\,^\circ\mathrm C$ est $\Delta T=24\,\mathrm K$. Il y a deux contributions aux besoins.

- **Enveloppe :** la puissance transmise vaut $\Delta T/R_{\mathrm{tot}}\simeq10{,}9\,\mathrm{kW}$, avec les quatre grandes faces exposées.
- **Renouvellement d'air :** le débit volumique $2100/3600\,\mathrm{m^3\,s^{-1}}$ donne un débit massique $D_m=0{,}700\,\mathrm{kg\,s^{-1}}$. La puissance associée vaut $0{,}700\times1000\times24\,\mathrm W$, soit $16{,}8\,\mathrm{kW}$.

La voiture vide ne bénéficie pas des apports des passagers. On trouve
$$\boxed{\mathcal P_{\mathrm{ch,vide}}=\left(\frac{1}{R_{\mathrm{tot}}}+D_m c_p\right)\Delta T\simeq27{,}7\,\mathrm{kW}}$$
Compter aussi les abouts porterait la perte de l'enveloppe à $11{,}5\,\mathrm{kW}$ et la puissance de chauffage à $28{,}3\,\mathrm{kW}$.

> [!PIEGE]
> La lame d'air de la vitre et le renouvellement d'air de l'habitacle sont deux mécanismes différents. On peut définir une résistance globale incluant la ventilation : son inverse vaut $1/R_{\mathrm{tot}}+D_m c_p$, soit ici environ $1155\,\mathrm{W\,K^{-1}}$. Si on l'utilise, il ne faut pas ajouter ensuite une seconde fois la puissance d'air neuf.

### Q52
> [!INDICATION]
> Placer le terme dû aux voyageurs du bon côté du bilan de puissance.

#### Solution
Une voiture pleine contient 50 passagers. Leur puissance thermique cumulée est $50\times60\,\mathrm W=3{,}0\,\mathrm{kW}$. Le bilan dit que **chauffage plus passagers** compensent les mêmes pertes qu'en Q51. Il reste donc à fournir
$$\boxed{\mathcal P_{\mathrm{ch,pleine}}\simeq27{,}7-3{,}0=24{,}7\,\mathrm{kW}}$$
Avec les deux abouts exposés, on trouve $25{,}3\,\mathrm{kW}$. Dans les deux modèles, la consigne demande encore un chauffage important : la seule perte par ventilation dépasse largement l'apport des voyageurs.

## Partie III — Transferts de charges par effet Hall

On choisit le courant conventionnel vers $+x$, le champ imposé vers $+y$, et une base directe. Les signes des tensions ci-dessous se rapportent à ces orientations ; inverser le courant ou le champ inverse la polarité mesurée.

**III.A — Courant dans le conducteur**

### Q53
> [!INDICATION]
> Partir de la charge mobile par unité de volume. Quelle grandeur doit la multiplier pour obtenir une densité de courant ?

#### Solution
La densité volumique **de charge mobile** est $nq$, nombre de porteurs par unité de volume multiplié par leur charge algébrique. Le transport de cette charge à la vitesse de dérive $\vec v$ donne
$$\boxed{\vec j=nq\vec v}$$
L'unité obtenue est le $\mathrm{C\,m^{-2}\,s^{-1}}$, c'est-à-dire l'ampère par mètre carré. C'est une vitesse d'ensemble : l'agitation désordonnée ne produit pas ce courant moyen.

**III.B — Approche qualitative de l'effet Hall**

### Q54
> [!INDICATION]
> Fixer d'abord le sens du courant conventionnel, puis seulement celui du mouvement des particules.

#### Solution
La densité $\vec j$ est orientée dans le sens du courant, donc vers $+x$. Si les porteurs sont des électrons, $\vec j=-n_e e\,\vec v_e$. Comme $n_e$ et $e$ sont positifs, **les électrons dérivent vers $-x$**. Un transport de charge négative vers la gauche équivaut à un courant conventionnel vers la droite.

### Q55
> [!INDICATION]
> Dans le passage aux porteurs positifs, le générateur n'a pas inversé le courant.

#### Solution
La densité de courant reste vers $+x$. Avec $q=+e$, la relation de Q53 fait maintenant intervenir un facteur positif entre $\vec j$ et $\vec v_p$. **Les porteurs positifs vont donc eux aussi vers $+x$**, c'est-à-dire dans le même sens que le courant.

### Q56
> [!INDICATION]
> Dans la force magnétique, regrouper la charge et la vitesse avant d'appliquer la règle du produit vectoriel.

#### Solution
Pour une seule espèce de porteurs, le produit $q\vec v$ vaut $\vec j/n$. La force s'écrit ainsi
$$\vec F_m=\frac{\vec j}{n}\wedge\vec B.$$
Comme $\vec u_x\wedge\vec u_y=\vec u_z$, la force est dirigée vers la face $z=h$ dans les deux cas. Les porteurs mobiles ont tendance à s'y accumuler ; ils sont en déficit sur l'autre face. Cette séparation transversale de charges détruit l'équipotentialité entre les faces et **fait apparaître la tension de Hall**.

> [!PIEGE]
> En passant des électrons aux trous à courant imposé, la charge **et** la vitesse changent de signe. La force magnétique ne s'inverse pas ; c'est le signe de la charge accumulée qui change.

### Q57
> [!INDICATION]
> Sur la face vers laquelle arrivent les porteurs, inscrire leur charge réelle ; l'autre face présente le déficit complémentaire.

#### Solution
Voici les deux coupes schématiques, à courant et champ identiques :

```text
                   électrons mobiles       trous mobiles
face z = h           − − − −                 + + + +
                         ↑                       ↑
                    déviation               déviation
face z = 0           + + + +                 − − − −
```

Dans un matériau à électrons mobiles, la face basse positive correspond à un **manque d'électrons**, et non à la migration d'ions positifs vers le bas. De même, un déficit de trous se traduit par une charge nette négative dans le deuxième cas.

### Q58
> [!INDICATION]
> Préciser le branchement : un « signe de tension » sans mention des bornes est ambigu.

#### Solution
On relie la borne V du voltmètre à la face $z=h$ et COM à la face $z=0$. L'appareil mesure alors $V(h)-V(0)$. En présence d'électrons, la face haute chargée négativement est au potentiel le plus bas : la tension est négative. Pour des trous, c'est l'inverse, et la tension est positive. **À orientations connues du courant et du champ, le signe lu distingue donc les porteurs** dans le modèle à un seul type de porteur.

En pratique, retourner le champ magnétique est un contrôle utile : la contribution de Hall doit changer de signe, à la différence d'un décalage constant du voltmètre.

**III.C — Approche quantitative de l'effet Hall (cas des électrons porteurs)**

### Q59
> [!INDICATION]
> Tracer le champ électrique entre les deux faces chargées avant de chercher la force électrique sur un électron.

#### Solution
Pour des électrons, la face $z=0$ est positive et la face $z=h$ négative. Le champ va des charges positives aux charges négatives : **$\vec E_H$ est vers $+z$**. La force électrique sur un électron est donc vers $-z$, ce qui permettra de compenser la force magnétique dirigée vers le haut.

### Q60
> [!INDICATION]
> Quel est le bilan des forces suivant la direction où les porteurs ne dérivent plus en régime permanent ?

#### Solution
Pendant le transitoire, le champ électrique transversal grandit avec la séparation des charges. En régime établi, la dérive est purement longitudinale et son accélération transversale est nulle. Les deux forces transversales sont $q\vec E_H$ et $q\vec v_e\wedge\vec B$. Leur somme s'annule ; en divisant par la charge non nulle :
$$\boxed{\vec E_H=-\vec v_e\wedge\vec B}$$
Il s'agit d'un bilan transversal. On n'a pas besoin de supposer que le conducteur résiste ou non au courant longitudinal pour établir cette égalité.

### Q61
> [!INDICATION]
> Fixer la convention pour $v_e$ : norme positive ou composante algébrique ? Identifier ensuite la section effectivement traversée par le courant.

#### Solution
Choisissons $v_e=\|\vec v_e\|>0$, de sorte que $\vec v_e=-v_e\vec u_x$. Alors $\vec v_e\wedge\vec B=-v_eB_0\vec u_z$ et Q60 donne **$E_{H,z}=+v_eB_0$**. Si l'on travaille avec la composante signée, la même relation s'écrit $E_{H,z}=-v_{e,x}B_0$.

Le courant circule suivant la dimension $a$. Il traverse la section $bh$, perpendiculaire à $x$. Sa valeur est donc $I=n_e e v_e b h$, d'où
$$\boxed{E_{H,z}=\frac{I B_0}{n_e e b h}}$$
Le signe est bien celui prévu en Q59, qui sert ici de vérification indépendante du produit vectoriel.

### Q62
> [!INDICATION]
> Intégrer la relation champ-potentiel dans l'ordre exact des deux faces donné par la définition de $U_H$.

#### Solution
Le potentiel diminue dans la direction du champ. En allant de $0$ à $h$ avec le champ uniforme trouvé en Q61 :
$$\begin{aligned}
U_H&=-\int_0^h E_{H,z}\,\mathrm dz\\
&=-hE_{H,z}.
\end{aligned}$$
Après substitution,
$$\boxed{U_H=-\frac{I B_0}{n_e e b}}$$
La distance de mesure $h$ s'élimine : augmenter $h$ éloigne les faces, mais augmente aussi la section du conducteur, donc diminue la vitesse de dérive à courant fixé. Il reste $b$, la dimension parallèle au champ magnétique.

**III.D — Cas de porteurs positifs**

### Q63
> [!INDICATION]
> Redessiner la charge des faces et le mouvement des trous. Utiliser le dessin pour prévoir le signe de la tension avant de calculer.

#### Solution
Les trous vont vers $+x$. Leur force magnétique est vers $+z$ et leur charge positive s'accumule en haut :

```text
face z = h       + + + +     potentiel haut
                     ↑       force magnétique
                     ↓       champ et force électriques
face z = 0       − − − −     potentiel bas
```

Avec la norme $v_p=I/(n_p e b h)$, on a $\vec v_p=v_p\vec u_x$. La compensation transversale s'écrit encore $\vec E_H=-\vec v_p\wedge\vec B$, soit $E_{H,z}=-v_pB_0$. La tension vaut alors
$$\boxed{V(h)-V(0)=-h E_{H,z}=+\frac{I B_0}{n_p e b}}$$

> [!METHODE]
> Pour les orientations du problème, les deux résultats se résument en $U_H=I B_0/(nqb)$ avec $q$ **algébrique**. En cas de doute, retrouver le signe à partir de la face d'accumulation.

**III.E — Applications numériques**

### Q64
> [!INDICATION]
> Combien y a-t-il de moles, puis d'atomes de cuivre, dans un mètre cube ? Utiliser la masse molaire dans des unités cohérentes avec la masse volumique.

#### Solution
Un mètre cube contient une masse $\mu_{\mathrm{Cu}}\times1\,\mathrm{m^3}$ de cuivre. En divisant par $M_{\mathrm{Cu}}=63{,}5\times10^{-3}\,\mathrm{kg\,mol^{-1}}$, puis en multipliant par $\mathcal N_a$, on obtient le nombre d'atomes par mètre cube. Avec l'hypothèse d'un électron mobile par atome, c'est aussi la densité cherchée :
$$n_e=\frac{\mu_{\mathrm{Cu}}\mathcal N_a}{M_{\mathrm{Cu}}}\simeq 8{,}44\times10^{28}\,\mathrm{m^{-3}}.$$
Pour la tension, on utilise la dimension $b=0{,}2\,\mathrm{mm}$, soit $2{,}0\times10^{-4}\,\mathrm m$. On a
$$\begin{aligned}
U_H&=-\frac{I B_0}{n_e e b}\\
&\simeq-\frac{0{,}1\times0{,}1}{(8{,}44\times10^{28})(1{,}6\times10^{-19})(2{,}0\times10^{-4})}\,\mathrm V .
\end{aligned}$$
Ainsi **$U_H\simeq -3{,}7\,\mathrm{nV}$**. Le signe correspond à la borne V sur la face haute.

### Q65
> [!INDICATION]
> Exprimer le résultat dans une unité parlante pour une mesure électrique et revenir à la dépendance en densité.

#### Solution
La tension ne représente que quelques milliardièmes de volt. Une lecture directe avec un voltmètre ordinaire ne serait pas significative ; de petits décalages de tension risquent de masquer la polarité de Hall. Ce résultat n'indique pas un courant trop faible pour circuler dans le métal : **le courant est porté par tellement d'électrons que leur vitesse de dérive est très petite**, et il suffit d'un champ de Hall très faible pour équilibrer la force magnétique sur chacun.

### Q66
> [!INDICATION]
> À géométrie, courant et champ inchangés, chercher un rapport de tensions permettant de contrôler le nouveau calcul.

#### Solution
Le dopage N impose encore des porteurs électroniques. Il n'est pas nécessaire de repartir d'une masse molaire, puisque l'énoncé fournit directement $n_e=7\times10^{22}\,\mathrm{m^{-3}}$. Avec la même formule :
$$U_H\simeq-\frac{0{,}1\times0{,}1}{(7\times10^{22})(1{,}6\times10^{-19})(2{,}0\times10^{-4})}\,\mathrm V.$$
On trouve **$U_H\simeq-4{,}5\,\mathrm{mV}$**. Le rapport des modules est l'inverse du rapport des densités, soit ici environ $1{,}2\times10^6$ en faveur du germanium dopé. Le changement d'échelle rend la mesure bien plus accessible, tout en conservant la polarité électronique.

## Bilan

- **Traitement du signal.** Pour une chaîne linéaire, suivre chaque raie avec le module à sa propre fréquence. Pour un comparateur, abandonner ce raisonnement spectral au profit des franchissements de seuil dans le temps. C'est la distinction essentielle pour passer de la corde au créneau.
- **Transfert thermique.** Commencer par un bilan orienté, puis vérifier quelles puissances sont égales (couches en série) et quelles différences de température sont égales (chemins en parallèle). Un débit de matière se traite par son enthalpie : dans ce problème, oublier l'air neuf ferait manquer plus de la moitié de la puissance de chauffage à vide.
- **Effet Hall.** Fixer le sens du courant, utiliser $q\vec v$ pour la déviation, puis revenir au signe de $q$ pour la polarité des faces. La section de passage du courant et la distance entre les bornes de tension ont des rôles différents ; les identifier sur le dessin évite une erreur de dimension dans $U_H$.
