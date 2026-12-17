# Centrale-Supélec MP — Physique-chimie 2 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |

## Présentation du sujet

Une étoile dont le disque est beaucoup plus petit qu’un pixel peut-elle livrer son rayon et la masse d’une planète invisible sur la photographie ? Dans **Proxima du Centaure**, on détermine ce que l’on peut apprendre par l’intensité reçue, par la position d’une image, par des interférences et par un décalage spectral.

L’épreuve dure **quatre heures**, avec calculatrice. Ses **46 questions** forment quatre parties indépendantes. Les questions signalées par une barre en marge demandent de préciser les hypothèses et de justifier les estimations.

| Partie | Travail demandé | Temps indicatif |
|---|---|---|
| I, Q1 à Q12 | Passer des structures de Lewis à la thermodynamique puis à la cinétique de l’ozone | 45 min |
| II, Q13 à Q32 | Construire les images, compter les photoélectrons, puis exploiter parallaxe et interférences | 95 min |
| III, Q33 à Q40 | Suivre l’énergie et la quantité de mouvement de la lumière au voisinage d’une voile | 45 min |
| IV, Q41 à Q46 | Déduire les masses d’un mouvement orbital et d’une vitesse projetée | 40 min |

Les 15 minutes restantes permettent de contrôler les unités et les schémas. Les Q3 à Q5, Q13 à Q15, Q33 à Q35 et Q41 offrent des entrées directes. Les difficultés principales sont le signe des distances en Q16, l’ordre d’interférence en Q29 et l’interprétation du graphique en Q39. En cas de blocage en Q20, la mesure de parallaxe peut être abordée séparément.

L’exemplaire disponible est tronqué avant la courbe de la figure 8 et la dernière page de données. Les valeurs de remplacement et les estimations conditionnelles sont identifiées aux questions concernées.

## Partie I — Ozone et atmosphère

Une même molécule intervient dans trois raisonnements. La structure électronique explique sa polarité, l’équilibre chimique fournit une teneur de référence et la cinétique explique pourquoi l’ensoleillement modifie la situation.

**Rappel de cours.** Une absorption transfère au système l’énergie d’un photon. Selon les niveaux d’énergie accessibles, elle peut exciter la molécule, briser une liaison ou arracher un électron. La nature des produits permet de distinguer ces processus.

**I.A — De l’importance de l’ozone**

### Q1

> [!INDICATION]
> Comparer les bornes en longueur d’onde de la figure 2 à la limite du visible du côté du violet.

> [!INDICATION]
> Convertir les longueurs d’onde extrêmes en énergies. Pour juger du mot « ionisant », rechercher ce qui doit quitter la molécule.

#### Solution

Les longueurs d’onde de la figure 2 vont de 200 à 350 nm. Elles sont inférieures à celles du violet visible, dont la limite est voisine de 400 nm. **Il s’agit d’ultraviolets.**

L’énergie d’un photon vaut

$$
E_\gamma=\frac{hc}{\lambda}.
$$

Avec $hc\simeq1{,}24\times10^3\,\mathrm{eV\,nm}$, on obtient

$$
E_\gamma(200\,\mathrm{nm})\simeq6{,}2\,\mathrm{eV}.
$$

$$
E_\gamma(350\,\mathrm{nm})\simeq3{,}5\,\mathrm{eV}.
$$

Un photon peut arracher un électron si son énergie atteint le seuil d’ionisation de l’espèce. Le qualificatif « ionisant » vise donc les UV assez énergétiques pour l’espèce considérée. **On ne peut pas le généraliser à toute la bande représentée.** La dissociation de $\mathrm{O_2}$ en deux atomes neutres citée dans l’énoncé illustre une rupture de liaison sans ionisation.

> [!PIEGE]
> Une molécule peut donner deux radicaux neutres. La présence d’un électron célibataire dans un radical ne suffit pas à en faire un ion.

### Q2

> [!INDICATION]
> Repérer la bande où un photon transporte le plus d’énergie. Comparer, dans cette bande, ce qui atteint le sommet de l’atmosphère et ce qui atteint le sol.

#### Solution

D’après la figure 2, la couche d’ozone absorbe en moyenne 100 % des UV-C, 90 % des UV-B et 50 % des UV-A dans les bandes représentées. **Elle arrête en priorité les photons les plus énergétiques.** Elle réduit ainsi les réactions photochimiques susceptibles d’endommager les molécules du vivant, notamment l’ADN.

**I.B — Atome et molécule de l’oxygène**

### Q3

> [!INDICATION]
> Partir du numéro atomique. Remplir successivement les sous-couches par énergie croissante, en tenant compte de leurs capacités.

#### Solution

L’atome neutre d’oxygène possède huit électrons. Dans son état fondamental, sa configuration est

$$
\boxed{1s^2\,2s^2\,2p^4}.
$$

La dernière couche occupée a pour nombre quantique principal 2. Ses six électrons sont les électrons de valence utilisés dans les deux questions suivantes.

### Q4

> [!INDICATION]
> Compter les électrons externes des deux atomes. Essayer de compléter les deux octets en conservant ce total.

#### Solution

Les deux atomes apportent douze électrons de valence. Deux doublets liants et quatre doublets non liants permettent de satisfaire les deux octets.

```text
  ..   ..
  O  = O
  ..   ..
```

Chaque oxygène porte **deux doublets libres et une charge formelle nulle**.

> [!METHODE]
> Un trait de liaison contient deux électrons. Pour l’octet, ces deux électrons comptent autour de chacun des voisins. Pour le bilan de la molécule, on les compte une seule fois.

### Q5

> [!INDICATION]
> Dessiner d’abord le squelette imposé par l’absence de cycle. Comparer le nombre de doublets disponibles à celui qu’exigent trois octets.

> [!INDICATION]
> Essayer les deux positions possibles de la liaison supplémentaire. Vérifier la charge de chaque atome en lui attribuant ses électrons non liants et la moitié des électrons liants.

#### Solution

Il faut répartir neuf doublets sur les trois atomes en chaîne. Les trois octets comptent douze doublets en comptant deux fois chaque doublet partagé. Il y a donc trois doublets liants. On obtient **deux formes mésomères équivalentes**.

```text
  ..    ..    ..              ..    ..    ..
  O  =  O⁺ —  O⁻ :    ↔    : O⁻ —  O⁺ =  O
  ..          ..              ..          ..
```

L’oxygène central possède un doublet libre. Le terminal lié par une liaison simple en possède trois et celui lié par une liaison double en possède deux. La délocalisation rend les deux liaisons équivalentes, en accord avec la longueur de 128 pm de la figure 3.

**Vérification des charges formelles.** Un oxygène neutre fournit six électrons de valence. On lui compare le nombre d’électrons attribués dans la formule de Lewis.

| Position dans une forme | Électrons libres | Électrons attribués par les liaisons | Charge formelle |
|---|---|---|---|
| Terminal doublement lié | 4 | 2 | 0 |
| Central | 2 | 3 | $+1$ |
| Terminal simplement lié | 6 | 1 | $-1$ |

Le total des charges est nul. Le changement de forme échange les rôles des deux atomes terminaux.

> [!PIEGE]
> Attribuer simplement trois doublets libres à chaque extrémité d’une chaîne de deux liaisons simples laisserait l’atome central avec un octet incomplet pour les 18 électrons disponibles.

### Q6

> [!INDICATION]
> Raisonner sur les deux formes de Lewis simultanément. Où se trouvent les centres des charges de signes opposés ?

> [!INDICATION]
> Placer au milieu des deux atomes terminaux la charge équivalente à leurs deux charges partielles, puis utiliser la convention physique du moment dipolaire.

#### Solution

Les atomes terminaux équivalents portent chacun une charge partielle négative et le centre une charge partielle positive. Avec un angle de $117^\circ$, le milieu $N$ des deux extrémités est distinct de l’oxygène central $O_c$.

```text
             O_c (+2q)
           /    ↑    \
         /      │ p    \
   O (−q) · · · N · · · O (−q)
```

Pour $q>0$, le moment dipolaire dans la convention physique est

$$
\boxed{\vec p=2q\,\overrightarrow{NO_c}}.
$$

Il est **non nul, dirigé suivant la bissectrice vers l’oxygène central**.

Si l’on ouvrait l’angle jusqu’à $180^\circ$ sans changer les charges, $N$ viendrait se confondre avec $O_c$ et le moment s’annulerait. L’angle mesuré laisse une composante sur la bissectrice. Les composantes perpendiculaires à celle-ci s’annulent par symétrie.

**I.C — Thermodynamique de la formation de l’ozone**

### Q7

> [!INDICATION]
> Écrire le bilan standard pour les coefficients de l’équation telle qu’elle est donnée. Distinguer une énergie de formation par mole de produit et une énergie de réaction.

> [!INDICATION]
> Utiliser l’annulation de l’enthalpie libre de réaction à l’équilibre. Examiner le signe attendu de l’exposant avant le calcul numérique.

#### Solution

Pour la réaction $3\,\mathrm{O_2(g)}\rightleftharpoons2\,\mathrm{O_3(g)}$, le dioxygène est le corps simple de référence. À $T=298{,}15\,\mathrm K$,

$$
\Delta_{\mathrm r} G^\circ=2\Delta_{\mathrm f} G^\circ(\mathrm{O_3,g}).
$$

Si les données sont fournies en enthalpies de formation et entropies molaires, la même grandeur s’écrit

$$
\Delta_{\mathrm r} G^\circ=2\Delta_{\mathrm f} H^\circ(\mathrm{O_3,g})-T\big[2S_{\mathrm m}^\circ(\mathrm{O_3,g})-3S_{\mathrm m}^\circ(\mathrm{O_2,g})\big].
$$

La page de données manque dans l’exemplaire disponible. Avec la valeur usuelle $\Delta_{\mathrm f} G^\circ(\mathrm{O_3,g})\simeq163{,}2\,\mathrm{kJ\,mol^{-1}}$, on obtient environ $326{,}4\,\mathrm{kJ\,mol^{-1}}$ pour la réaction écrite.

$$
K^\circ=\exp\!\left(-\frac{\Delta_{\mathrm r} G^\circ}{RT}\right).
$$

Avec $R\simeq8{,}314\,\mathrm{J\,mol^{-1}\,K^{-1}}$, il vient

$$
\boxed{K^\circ(25\,^\circ\mathrm C)\simeq6{,}5\times10^{-58}}.
$$

**Rappel de cours.** À température fixée, le quotient réactionnel $Q_{\mathrm r}$ intervient dans

$$
\Delta_{\mathrm r} G=\Delta_{\mathrm r} G^\circ+RT\ln Q_{\mathrm r}.
$$

À l’équilibre, le membre de gauche s’annule et le quotient vaut $K^\circ$. On peut contrôler la puissance de dix sans calculer d’abord l’exponentielle.

$$
\log_{10}K^\circ=-\frac{\Delta_{\mathrm r} G^\circ}{RT\ln 10}.
$$

On trouve environ $-57{,}19$. Employer les kilojoules par mole avec un $R$ en joules par mole et par kelvin changerait l’exposant d’un facteur mille.

> [!PIEGE]
> L’enthalpie libre standard de formation d’un corps simple de référence est nulle. Son entropie molaire standard à 298 K ne l’est pas.

### Q8

> [!INDICATION]
> Exprimer chaque activité en fonction de la pression partielle et de la pression standard. Isoler la pression recherchée avant de remplacer les autres grandeurs.

> [!INDICATION]
> Pour comparer au profil mesuré, identifier ce que signifie une partie par million pour un mélange idéal.

#### Solution

Pour des gaz parfaits, avec $p^\circ=1\,\mathrm{bar}$, la loi d’action de masse donne à l’équilibre

$$
K^\circ=\frac{(p_{\mathrm{O_3}}/p^\circ)^2}{(p_{\mathrm{O_2}}/p^\circ)^3}.
$$

La pression partielle recherchée est donc

$$
p_{\mathrm{O_3},\mathrm{eq}}=p^\circ\sqrt{K^\circ\left(\frac{p_{\mathrm{O_2}}}{p^\circ}\right)^3}.
$$

Dans l’air au sol à 1 bar, on prend une fraction molaire de dioxygène de 0,21. À la température de Q7, on trouve

$$
\boxed{p_{\mathrm{O_3},\mathrm{eq}}\simeq2{,}5\times10^{-30}\,\mathrm{bar}}.
$$

Le profil de la figure 1 correspond plutôt à 15 °C au sol. Pour estimer l’effet de cet écart, on suppose l’enthalpie standard de réaction constante sur dix kelvins, de valeur usuelle $+285\,\mathrm{kJ\,mol^{-1}}$. Entre $T_0=298{,}15\,\mathrm K$ et $T=288{,}15\,\mathrm K$, la loi de van ’t Hoff intégrée donne

$$
\ln\frac{K^\circ(T)}{K^\circ(T_0)}=\frac{\Delta_{\mathrm r}H^\circ}{R}\left(\frac1{T_0}-\frac1T\right).
$$

On obtient $K^\circ(T)\simeq1{,}2\times10^{-59}$ et, à même pression de dioxygène,

$$
p_{\mathrm{O_3},\mathrm{eq}}(15\,^\circ\mathrm C)\simeq3{,}3\times10^{-31}\,\mathrm{bar}.
$$

La figure 1 suggère au sol une teneur réelle de l’ordre de $0{,}1$ partie par million, soit une pression de l’ordre de $10^{-7}\,\mathrm{bar}$. **La quantité observée excède de très loin la prévision d’équilibre.**

Dans un mélange idéal, la fraction molaire est aussi le rapport de la pression partielle à la pression totale. Le dixième de partie par million lu approximativement à l’origine de la figure 1 représente donc une fraction de l’ordre de $10^{-7}$. Ce point du profil est très près de l’axe et ne justifie pas de chiffre supplémentaire.

Le passage de 25 à 15 °C divise la pression d’équilibre par sept environ. Il subsiste un écart de plus de vingt ordres de grandeur avec la pression observée. Une incertitude de lecture de quelques degrés ne peut pas expliquer cet écart.

> [!METHODE]
> Il est légitime d’utiliser ici la teneur habituelle en dioxygène de l’air sans la corriger de l’avancement calculé. L’ordre de grandeur obtenu confirme après coup que la transformation à l’équilibre consomme une fraction négligeable du dioxygène disponible.

### Q9

> [!INDICATION]
> Se déplacer verticalement sur la figure 1 en utilisant la graduation supérieure pour la température. Étudier séparément la pression et la température.

> [!INDICATION]
> À température constante, imaginer que toutes les pressions partielles sont multipliées par un même facteur inférieur à un. Comparer le nouveau quotient réactionnel à la constante.

#### Solution

La synthèse de l’ozone est endothermique, avec une enthalpie standard de réaction voisine de $+285\,\mathrm{kJ\,mol^{-1}}$. La loi de van ’t Hoff montre que $K^\circ$ croît avec la température. De plus, le sens direct fait passer de trois à deux moles de gaz. Une détente à température fixée favorise donc le sens inverse.

- Dans la **troposphère**, pression et température diminuent avec l’altitude. Les deux effets favorisent la formation de **dioxygène**.
- À la base de la **stratosphère**, presque isotherme sur la figure 1, la diminution de pression favorise encore le dioxygène. Plus haut, le réchauffement favorise l’ozone tandis que la diminution de pression favorise le dioxygène. **Les seuls sens de variation ne suffisent plus pour conclure.**

**Contrôle avec le quotient de réaction.** Lors de la détente, chaque pression partielle est multipliée par un même facteur $b$ compris entre zéro et un. Le numérateur du quotient est multiplié par $b^2$ et le dénominateur par $b^3$. Partant de l’équilibre, on trouve juste après la détente isotherme

$$
Q_{\mathrm r,\text{après}}=\frac{K^\circ}{b}.
$$

Ce quotient est supérieur à $K^\circ$, donc le système évolue dans le sens inverse. L’effet thermique se déduit indépendamment de

$$
\frac{\mathrm d\ln K^\circ}{\mathrm dT}=\frac{\Delta_{\mathrm r} H^\circ}{RT^2}.
$$

**I.D — Cinétique de la formation de l’ozone**

### Q10

> [!INDICATION]
> Suivre un photon dissociant qui descend du sommet de l’atmosphère. Examiner ensuite la fréquence des rencontres entre particules lorsqu’on monte.

#### Solution

À basse altitude, le dioxygène abonde mais l’atmosphère sus-jacente a déjà absorbé l’essentiel des UV de longueur d’onde inférieure à 240 nm. La production de radicaux par (I.1) est faible. À très haute altitude, ces photons sont disponibles mais l’air est raréfié, ce qui limite les rencontres entre $\mathrm O^\bullet$ et $\mathrm{O_2}$ nécessaires à (I.2).

**Une zone intermédiaire réunit les deux conditions de formation.** La figure 1 situe le maximum vers 30 à 35 km, à environ 8 parties par million. Les deux étapes de production seules ne fixent pas quantitativement ce profil.

> [!PIEGE]
> La figure indique une fraction en parties par million. La position exacte du maximum de cette fraction ne se déduit pas d’une seule loi de production locale. Il faudrait également décrire les pertes et le transport.

### Q11

> [!INDICATION]
> Appliquer la loi d’action de masse à la seule étape rapide. Vérifier l’homogénéité de la racine obtenue.

#### Solution

En notant $p_\bullet$ la pression partielle du radical, le prééquilibre (I.1) impose

$$
K_R^\circ=\frac{(p_\bullet/p^\circ)^2}{p_{\mathrm{O_2}}/p^\circ}.
$$

La pression est positive, d’où

$$
\boxed{p_\bullet=\sqrt{K_R^\circ p^\circ p_{\mathrm{O_2}}}}.
$$

Le quotient des activités contient deux facteurs au numérateur et un au dénominateur. Il reste donc une pression standard sous la racine. Le radicand a la dimension d’une pression au carré, puisque $K_R^\circ$ est sans dimension.

### Q12

> [!INDICATION]
> Écrire la loi de vitesse de l’étape simple, puis éliminer la concentration de l’intermédiaire à l’aide de Q11.

> [!INDICATION]
> À température fixée, quelle puissance de la pression de dioxygène subsiste après cette substitution ?

#### Solution

La réaction simple (I.2) est d’ordre un en chacun des deux réactifs. Dans le modèle des gaz parfaits, sa vitesse volumique vaut

$$
v=k[\mathrm{O_2}][\mathrm O^\bullet].
$$

En utilisant la relation entre concentration et pression partielle puis Q11, on obtient

$$
v=\frac{k\sqrt{K_R^\circ p^\circ}}{(RT)^2}\,p_{\mathrm{O_2}}^{3/2}.
$$

À température et conditions d’irradiation fixées, **l’ordre apparent en pression partielle de dioxygène est $3/2$**.

> [!METHODE]
> Les coefficients stœchiométriques déterminent ici les ordres de l’étape élémentaire parce que l’énoncé le précise. L’ordre observable du mécanisme se lit seulement après élimination du radical.

## Partie II — Découverte de Proxima du Centaure

Les Q13 à Q21 demandent ce que l’instrument peut former puis enregistrer. La parallaxe exploite le déplacement du centre de l’image. L’interférométrie exploite le contraste des franges. Les deux mesures se complètent pour donner le rayon de l’étoile.

**Rappel de cours.** Dans les conditions de Gauss, les rayons incidents parallèles entre eux convergent dans le plan focal image d’un objectif convergent. Le rayon qui passe par le centre optique d’une lentille mince conserve sa direction. Pour une lentille de projection, il faut donner un signe aux distances de conjugaison avant d’appliquer la formule de Descartes.

**II.A — Première observation de l’étoile**

### Q13

> [!INDICATION]
> Les deux distances à comparer ont une extrémité commune, Proxima. Chercher une borne de leur différence à l’aide du triangle Terre–Soleil–Proxima.

#### Solution

Notons $d$ la distance Terre–Proxima et $d_\odot$ la distance Terre–Soleil, voisine de $1{,}50\times10^8\,\mathrm{km}$. L’inégalité triangulaire donne

$$
|d-D_E|\leq d_\odot.
$$

Or, pour $D_E=3{,}99\times10^{13}\,\mathrm{km}$,

$$
\frac{d_\odot}{D_E}\simeq3{,}8\times10^{-6}.
$$

L’écart relatif est de quelques millionièmes au plus. **La distance Terre–Proxima vaut donc elle aussi 4,22 années-lumière à la précision indiquée.**

> [!PIEGE]
> Convertir en années-lumière la distance Soleil–Proxima vérifie une conversion d’unités. Pour justifier le changement de point d’observation, il faut aussi faire intervenir le rayon de l’orbite terrestre.

### Q14

> [!INDICATION]
> Considérer séparément les deux bords de l’étoile. Pour chacun, tracer un rayon particulier qui traverse la lentille sans déviation.

#### Solution

Chaque point de l’étoile envoie sur l’objectif un faisceau pratiquement parallèle. L’image se forme **dans le plan focal image de $L_1$, à 8 m de $O_1$, centrée sur $F'_1$**. Les rayons passant par le centre optique et issus des deux bords opposés du disque se croisent sans déviation.

```text
                              L₁        plan focal
                              ↑              │
  bord supérieur  ↘           │              B₁
                      ╲       │         ╱    │
                          ╲   │    ╱         │
  axe ─────────────────────── O₁ ─────────── F′₁
                          ╱   │    ╲         │
                      ╱       │         ╲    │
  bord inférieur  ↗           │              A₁
                              ↓              │
                              |<--- 8 m ---->|
```

**Pourquoi les rayons passant par le centre suffisent-ils ici ?** Pour un point à l’infini, le plan de l’image est déjà connu. L’intersection d’un seul rayon caractéristique avec ce plan donne son image. Les deux rayons du schéma sont donc issus de deux points différents de l’étoile.

### Q15

> [!INDICATION]
> Tracer le triangle dont le sommet est le centre de l’objectif et dont un côté est le rayon du disque apparent. Examiner la grandeur représentée par le segment entier sur le schéma de Q14.

#### Solution

Le demi-angle apparent $\beta$ du disque vérifie $\sin\beta=R_E/D_E$. Dans le plan focal, le rayon de l’image vaut $f'_1\tan\beta$. Aux petits angles, le **diamètre** est donc

$$
\boxed{A_1B_1\simeq\frac{2f'_1R_E}{D_E}}.
$$

Avec $R_E=9{,}81\times10^4\,\mathrm{km}$, on obtient

$$
\boxed{A_1B_1\simeq3{,}93\times10^{-8}\,\mathrm m}.
$$

La taille angulaire du disque est $2\beta\simeq4{,}92\times10^{-9}\,\mathrm{rad}$. Un angle aussi petit justifie de confondre sinus, tangente et angle en radians. La focale traduit alors directement l’angle en une longueur.

### Q16

> [!INDICATION]
> Choisir le signe du grandissement demandé en prenant l’image intermédiaire comme objet pour la seconde lentille.

> [!INDICATION]
> Reporter la relation de grandissement dans la formule de conjugaison. Le signe obtenu pour la position de l’objet indique de quel côté de la lentille le placer.

#### Solution

L’axe est orienté dans le sens de la lumière. On note $s$ et $s'$ les distances algébriques depuis $O_2$ aux plans intermédiaire et définitif. L’image doit être droite par rapport à l’image intermédiaire, donc $s'=4s$. La relation de Descartes devient

$$
\frac{1}{4s}-\frac{1}{s}=\frac{1}{f'_2}.
$$

On en déduit

$$
s=-\frac{3}{4}f'_2.
$$

Avec $f'_2=-2{,}0\,\mathrm{cm}$, on trouve $s=+1{,}5\,\mathrm{cm}$ puis $s'=+6{,}0\,\mathrm{cm}$. L’objet pour la lentille divergente est virtuel et l’image définitive réelle. Il faut intercepter le faisceau avant sa convergence en $F'_1$.

$$
O_1O_2=f'_1-s.
$$

$$
\boxed{O_1O_2=7{,}985\,\mathrm m}.
$$

**Contrôle de la construction.** La position de l’image s’obtient aussi en isolant la distance image dans la relation de Descartes.

$$
s'=\frac{sf'_2}{s+f'_2}.
$$

Pour $0<s<|f'_2|$, numérateur et dénominateur sont négatifs. L’image est réelle et le rapport $s'/s$ est supérieur à un. Lorsque $s$ tend vers $|f'_2|$ par valeurs inférieures, la distance image tend vers l’infini. La position choisie appartient bien à cet intervalle.

> [!PIEGE]
> Un faisceau peut parvenir à une lentille divergente en étant déjà convergent. L’adjectif « divergente » indique une diminution de la convergence, sans déterminer à lui seul la nature de l’image.

### Q17

> [!INDICATION]
> Placer les deux foyers de la divergente avant de placer les images. Construire le rayon qui passe par le centre optique et celui qui arrive parallèlement à l’axe.

#### Solution

Voici la disposition autour de la seule lentille de projection. Les cotes sont en centimètres, comptées depuis $O_2$.

```text
                 L₂                                      B′
                 ↓                                       │
                 │                                       │
                 │         B₁                            │
  ─── F′₂ ────── O₂ ────── F′₁ ── F₂ ────────────────────┼──→
                 │         A₁                            │
                 │                                       │
                 ↑                                       │
                                                         A′
       −2        0        1,5    2                       6
```

$B_1$ et $B'$ sont alignés avec $O_2$. Un rayon incident parallèle à l’axe, à la hauteur de $B_1$, ressort suivant la droite joignant $F'_2$ au point d’incidence. Il coupe la droite $O_2B_1$ en $B'$. La construction de $A'$ est symétrique. **L’objet virtuel $A_1B_1$ se situe entre la lentille et $F_2$.**

Sur le dessin, les rayons incidents se dirigeraient vers $B_1$ si l’on retirait la lentille. Pour montrer l’objet virtuel, prolonger ces rayons en pointillés après $L_2$ jusqu’à $B_1$. Représenter en traits pleins les trajets réellement suivis jusqu’à $B'$.

### Q18

> [!INDICATION]
> Comparer deux longueurs dans le même plan. Quel diamètre d’image faut-il retenir une fois la lentille de projection installée ?

#### Solution

Le diamètre géométrique définitif vaut

$$
A'B'=4A_1B_1.
$$

$$
A'B'\simeq0{,}157\,\mathrm{\mu m}.
$$

Un cristal de chlorure d’argent de $10\,\mathrm{\mu m}$ est plus de soixante fois plus grand. **L’étoile est vue comme ponctuelle sur la plaque** dans le modèle géométrique.

### Q19

> [!INDICATION]
> Partager la surface du capteur entre les pixels. Passer d’une aire à une taille linéaire avant de comparer.

#### Solution

Pour $N_{\mathrm{pix}}$ pixels carrés jointifs répartis sur une surface de côtés $L$ et $l$, le pas est

$$
d_{\mathrm{pix}}=\sqrt{\frac{Ll}{N_{\mathrm{pix}}}}.
$$

La surface de $24\times36\,\mathrm{mm^2}$ est partagée entre $10^8$ pixels. Il vient

$$
d_{\mathrm{pix}}\simeq2{,}94\,\mathrm{\mu m}.
$$

Le diamètre géométrique vaut environ un dix-neuvième de ce pas. **Le disque stellaire reste non résolu sur le CCD.**

> [!PIEGE]
> Le nombre de pixels annoncé concerne toute la surface. Diviser la largeur du capteur par ce nombre reviendrait à ranger tous les pixels sur une seule ligne.

### Q20

> [!INDICATION]
> Distinguer la puissance émise par un astre, la puissance reçue par mètre carré au niveau de la Terre et celle qui entre dans l’objectif.

> [!INDICATION]
> Répartir la puissance de chaque astre sur une sphère centrée sur lui. Former un rapport pour utiliser la mesure solaire dans la bonne bande spectrale.

> [!INDICATION]
> Quelle énergie faut-il attribuer à un photon ? À quelle étape intervient la probabilité qu’il crée un électron ?

#### Solution

Notons $\ell$ le rapport des puissances totales **dans le visible** émises par Proxima et par le Soleil. Pour deux émissions isotropes, les éclairements énergétiques décroissent comme l’inverse du carré de la distance. Avec l’éclairement solaire $I_\odot=600\,\mathrm{W\,m^{-2}}$,

$$
I_E=I_\odot\,\ell\left(\frac{d_\odot}{D_E}\right)^2.
$$

L’objectif intercepte une aire $S_1=\pi D_1^2/4$. En négligeant les pertes optiques et en représentant le visible par $\lambda_{\mathrm{obs}}$, le nombre moyen d’électrons collectés vaut

$$
N_e=\mathrm{QE}\,\frac{I_E S_1\Delta t\,\lambda_{\mathrm{obs}}}{hc}.
$$

Pour $D_1=0{,}50\,\mathrm m$ et $\Delta t=720\,\mathrm s$, l’aire vaut environ $0{,}196\,\mathrm{m^2}$. À 600 nm, l’énergie d’un photon vaut $3{,}31\times10^{-19}\,\mathrm J$. Avec un rendement quantique de 30 %,

$$
\boxed{N_e\simeq1{,}08\times10^{12}\,\ell}.
$$

La charge des électrons est $q=-eN_e$, d’où

$$
\boxed{q\simeq-1{,}73\times10^{-7}\,\ell\,\mathrm C}.
$$

La valeur de $\ell$ ne figure pas dans les pages disponibles. À titre d’estimation, **si les deux astres émettaient la même puissance visible par unité de surface**, on aurait $\ell=(R_E/R_\odot)^2$. Pour un rayon solaire usuel de $6{,}96\times10^5\,\mathrm{km}$, cela donnerait environ $2{,}1\times10^{10}$ électrons et une charge de module $3{,}4\,\mathrm{nC}$. Cette hypothèse surestime vraisemblablement le signal d’une naine rouge plus froide que le Soleil.

**Du flux au comptage.** La puissance visible $L_{\mathrm{vis}}$ d’une source isotrope se répartit sur une surface sphérique. À la distance $d$, chaque mètre carré perpendiculaire aux rayons reçoit

$$
I(d)=\frac{L_{\mathrm{vis}}}{4\pi d^2}.
$$

Le rapport des deux éclairements fait disparaître le facteur géométrique $4\pi$. Pour adapter le calcul à une donnée d’éclairement disponible directement sur Terre, on peut aussi conserver la forme

$$
N_e\simeq1{,}28\times10^{20}\,\frac{I_E}{1\,\mathrm{W\,m^{-2}}}.
$$

Le comptage porte sur l’ensemble du signal collecté. Les lentilles modifient la répartition des photons entre pixels. À transmission unité, le grandissement disparaît du bilan sur tout le capteur.

> [!PIEGE]
> Une température ou une puissance rayonnée toutes longueurs d’onde confondues ne fixe pas à elle seule la fraction de la puissance dans le visible. Le rapport des luminosités à employer doit porter sur la bande détectée.

### Q21

> [!INDICATION]
> Comparer d’abord deux angles vus depuis l’instrument. Puis propager la dimension de la tache focale jusqu’au détecteur.

> [!INDICATION]
> Séparer deux objectifs expérimentaux. Peut-on repérer la présence d’une source ? Peut-on distinguer ses deux bords ?

#### Solution

Pour une ouverture circulaire, on estime le rayon angulaire de la tache centrale de diffraction par

$$
\theta_{\mathrm d}\simeq1{,}22\frac{\lambda_{\mathrm{obs}}}{D_1}.
$$

$$
\theta_{\mathrm d}\simeq1{,}46\times10^{-6}\,\mathrm{rad}.
$$

Le diamètre apparent de l’étoile, voisin de $4{,}9\times10^{-9}\,\mathrm{rad}$, est bien inférieur à cet angle. Le rayon de la tache intermédiaire $f'_1\theta_{\mathrm d}$ vaut environ $12\,\mathrm{\mu m}$. Au grandissement 4, le diamètre de la tache définitive vaut

$$
d_{\mathrm{tache}}\simeq 8f'_1\theta_{\mathrm d}.
$$

$$
d_{\mathrm{tache}}\simeq94\,\mathrm{\mu m}.
$$

**La diffraction empêche de résoudre le disque et étale le signal** sur environ 32 pas de pixels en diamètre. Elle n’interdit pas de détecter l’étoile ou de repérer le centre de la tache.

La taille du disque géométrique et celle de la tache de diffraction sont toutes deux multipliées par quatre. Leur rapport reste donc inchangé. Un grossissement permet de mieux échantillonner la tache. Il ne permet pas de retrouver les détails du disque perdus à cause de l’ouverture limitée.

**II.B — Mesure de la distance entre la Terre et l’étoile**

### Q22

> [!INDICATION]
> Dessiner le triangle formé par les deux positions d’observation et l’étoile. Le partager en deux triangles rectangles en passant par le Soleil.

> [!INDICATION]
> Quelle partie de l’angle mesuré est associée à une base d’une unité astronomique ?

#### Solution

La valeur donnée correspond au déplacement angulaire **total** entre les deux positions opposées de la figure 4. La base de mesure est donc le diamètre de l’orbite terrestre, assimilée à un cercle. Avec $1\,\mathrm{mas}=\pi/(180\times3600\times10^3)\,\mathrm{rad}$,

$$
P_E\simeq7{,}49\times10^{-6}\,\mathrm{rad}.
$$

Chaque demi-triangle rectangle donne

$$
D_E=\frac{d_\odot}{\tan(P_E/2)}.
$$

En prenant $d_\odot\simeq1{,}496\times10^{11}\,\mathrm m$ et en linéarisant la tangente,

$$
\boxed{D_E\simeq3{,}99\times10^{16}\,\mathrm m}.
$$

Une année-lumière valant environ $9{,}46\times10^{15}\,\mathrm m$, on retrouve **4,22 années-lumière**, en accord avec l’énoncé.

**Rappel de cours.** Un degré contient 3 600 secondes d’arc et une seconde d’arc contient 1 000 millisecondes d’arc. Ici les $1\,545\,\mathrm{mas}$ donnent $1{,}545$ seconde d’arc pour le déplacement total, soit environ $0{,}773$ seconde d’arc pour le demi-angle. À une telle distance, la différence entre la tangente et l’angle en radians est négligeable.

> [!PIEGE]
> La parallaxe stellaire usuelle est la moitié du déplacement total considéré ici. Une distance deux fois trop faible signale que l’angle et la base ont été empruntés à deux conventions différentes.

### Q23

> [!INDICATION]
> Situer le Soleil sur la trajectoire képlérienne de la Terre. Distinguer le centre géométrique de l’orbite et son foyer.

#### Solution

D’après la première loi de Kepler, **la Terre parcourt une ellipse de faible excentricité dont le Soleil occupe un foyer**. Notons $a_\oplus$ le demi-grand axe et $e_\oplus$ l’excentricité, non nulle. La distance varie de $a_\oplus(1-e_\oplus)$ au périhélie à $a_\oplus(1+e_\oplus)$ à l’aphélie.

**II.C — Mesure du rayon de l’étoile**

**II.C.1) Source ponctuelle sur l’axe**

### Q24

> [!INDICATION]
> Partir de M et faire traverser la lentille aux rayons en sens inverse. Quelle est la forme de l’onde obtenue juste avant de rencontrer les trous en remontant le trajet ?

> [!INDICATION]
> Tracer le plan perpendiculaire aux rayons parallèles qui passe par le trou supérieur. Marquer son intersection avec l’autre rayon.

#### Solution

On oriente l’axe des $x$ vers le haut, du côté de $T_1$ sur la figure 5. On retranche du chemin par $T_2$ celui par $T_1$. Les deux trous sont sur un même front d’onde incident. Après diffraction, les deux rayons qui aboutissent en $M$ sont parallèles à $O_1M$ avant la lentille.

```text
                            L₁
                            U₁
                      ↗     │  ╲
  S →───── T₁   ↗           │     ╲
            ·               │        ╲
             ·              │           ● M
  axe ────────·──────────── O₁ ──────╱──┼ F′₁
               ·            │     ╱
                ·           U₂ ╱
                 H    ↗
  S →───── T₂  ↗
```

Les points $U_1$ et $U_2$ sont sur la lentille. On projette $T_1$ orthogonalement en $H$ sur le rayon $T_2U_2$. Par retour inverse de la lumière, les chemins optiques de $M$ à $T_1$ et à $H$ sont égaux, car ces deux points sont dans le même plan d’onde. Pour $x>0$, **le supplément de marche est le segment $T_2H$** dans l’air d’indice assimilé à 1.

> [!METHODE]
> Pour comparer deux chemins qui traversent une lentille, s’arrêter sur un même front d’onde permet d’éliminer la partie commune en chemin optique, y compris la traversée du verre.

### Q25

> [!INDICATION]
> Dans le triangle rectangle formé par les deux trous et le projeté, relier le supplément de trajet à l’inclinaison des rayons. Utiliser ensuite la géométrie du plan focal.

#### Solution

Soit $\theta$ l’angle orienté de $O_1M$ avec l’axe. La projection de Q24 donne $\delta_S=a\sin\theta$. Dans le plan focal, $\tan\theta=x/f'_1$. Dans les conditions de Gauss, en divisant la différence de marche par la longueur d’onde, on obtient

$$
\boxed{p_S(M)\simeq\frac{a x}{\lambda_{\mathrm{obs}}f'_1}}.
$$

L’ordre est sans dimension. Son signe est lié au chemin pris pour référence. Échanger les trous le change en son opposé, ce qui laisse l’intensité inchangée. Le même échange doit être fait pour toutes les directions incidentes.

### Q26

> [!INDICATION]
> Repérer les lieux d’ordre entier. Faire varier l’ordre d’une unité pour passer d’un maximum à son voisin.

#### Solution

Les franges brillantes correspondent aux ordres entiers, les sombres aux ordres demi-entiers non entiers. Les lieux d’ordre fixé sont des droites d’abscisse constante. Les franges sont **rectilignes, perpendiculaires à $T_1T_2$ et équidistantes**. L’interfrange, qui correspond à une variation d’ordre de un, vaut

$$
\boxed{i_{\mathrm f}=\frac{\lambda_{\mathrm{obs}}f'_1}{a}}.
$$

La frange passant par $F'_1$ est brillante. L’enveloppe de diffraction de chaque trou limite l’étendue visible de la figure.

Dans le plan d’observation, le déplacement parallèle aux franges ne change pas $x$. À l’inverse, partir de $F'_1$ et se déplacer d’un demi-interfrange suivant l’axe des $x$ conduit à la première extinction. Doubler l’écartement des trous divise la distance entre deux franges par deux.

### Q27

> [!INDICATION]
> Utiliser l’expression de Fresnel pour deux ondes de même intensité. Vérifier à quelle grandeur correspond la moyenne demandée.

#### Solution

Pour deux trous également éclairés, en notant $I_0$ l’intensité moyenne sur un interfrange,

$$
\boxed{I(M)=I_0\left[1+\cos\!\left(\frac{2\pi a x}{\lambda_{\mathrm{obs}}f'_1}\right)\right]}.
$$

L’intensité varie entre zéro et $2I_0$. Si chaque trou ouvert séparément produit l’intensité $I_1$, la moyenne à deux trous vaut $2I_1$. On évite ainsi un facteur deux superflu dans la formule demandée.

**II.C.2) Source étendue**

### Q28

> [!INDICATION]
> Examiner de quel côté se trouve le bord de l’étoile choisi en figure 5. Tracer un premier front d’onde avant les trous puis reprendre le front construit en Q24.

> [!INDICATION]
> Déterminer lequel des deux trous est atteint en premier par le front incident. Faire le même bilan de chemin après les trous.

#### Solution

Le point $S'$ est au-dessus de l’axe. Les deux rayons incidents parallèles descendent sous l’angle $\alpha/2$. Les directions sélectionnées après les trous sont les mêmes qu’en Q24 pour le même point $M$.

```text
    depuis S′                L₁
      ↘                      U₁
          ↘            ↗     │  ╲
              T₁  ↗          │     ╲
             ·  ·            │        ╲
            ·    ·           │           ● M
  ─────────·──────·───────── O₁ ──────╱──┼ F′₁
    ↘     ·        ·         │     ╱
        J           ·        U₂ ╱
           ↘         H  ↗
              T₂  ↗
```

$J$ est le projeté orthogonal de $T_1$ sur le rayon incident arrivant en $T_2$. Le front d’onde incident passe par $T_1$ et $J$. Le front associé à $M$ passe par $T_1$ et $H$. Pour $x>0$, **le chemin par le trou inférieur comporte les deux suppléments $JT_2$ et $T_2H$**.

### Q29

> [!INDICATION]
> Conserver le même ordre de soustraction pour les deux portions des trajets. Vérifier le signe en situant la frange centrale de la source hors axe.

#### Solution

Le premier supplément vaut $a\sin(\alpha/2)$. Le second est celui de Q25. Avec la même convention de signe,

$$
\delta_{S'}=a\left[\sin(\alpha/2)+\sin\theta\right].
$$

Au premier ordre en angles,

$$
\boxed{p_{S'}(M)\simeq\frac{a}{\lambda_{\mathrm{obs}}}\left(\frac{x}{f'_1}+\frac{\alpha}{2}\right)}.
$$

La frange centrale de $S'$ est décalée vers les $x$ négatifs, conformément au renversement de l’image par l’objectif.

La condition de marche nulle dans l’expression précédente donne

$$
x_{\mathrm{central},S'}\simeq-\frac{f'_1\alpha}{2}.
$$

Cette position ne dépend pas de l’écartement des trous. Quand on écarte les trous, l’interfrange diminue et le même décalage spatial se traduit par un décalage plus grand en nombre de franges.

### Q30

> [!INDICATION]
> Écrire les deux intensités avec des phases différentes et les additionner. Utiliser une identité trigonométrique pour isoler le facteur qui commande l’amplitude des franges.

> [!INDICATION]
> Chercher le premier zéro de ce facteur lorsque la séparation des trous croît à partir de zéro. Quelle hypothèse doit-on faire pour que la compensation soit exacte ?

#### Solution

Les deux sources étant incohérentes entre elles, leurs intensités s’ajoutent. Le décalage en nombre de franges est indépendant de $M$.

$$
\Delta p=p_{S'}-p_S.
$$

$$
\Delta p\simeq\frac{a\alpha}{2\lambda_{\mathrm{obs}}}.
$$

Pour deux contributions de même intensité moyenne, l’addition des deux cosinus donne une modulation proportionnelle à $\cos(\pi\Delta p)$. Le premier zéro est atteint pour $\Delta p=1/2$, donc

$$
\boxed{a_{\min}=\frac{\lambda_{\mathrm{obs}}}{\alpha}}.
$$

Si les intensités moyennes diffèrent, le contraste est minimal mais ne s’annule pas complètement.

**Détail de l’addition.** Notons $\varphi=2\pi p_S$ et $\psi=2\pi\Delta p$. Chacun des deux points fournit à lui seul la même intensité moyenne $I_0$. La somme des deux contributions vaut

$$
I_{\mathrm{tot}}=2I_0\left[1+\cos(\psi/2)\cos(\varphi+\psi/2)\right].
$$

Le contraste, défini par le rapport de la différence des intensités extrêmes à leur somme, s’en déduit.

$$
\mathcal V=|\cos(\pi\Delta p)|.
$$

À intensités différentes, une compensation en opposition de phase laisse une modulation de module égal à la différence des deux amplitudes de modulation.

> [!PIEGE]
> Les deux rayons provenant d’un même élément de l’étoile peuvent interférer. En revanche, les intensités dues à des éléments indépendants s’additionnent. Incohérence entre sources et disparition des franges sont deux notions distinctes.

### Q31

> [!INDICATION]
> Convertir le diamètre apparent en radians avant d’effectuer le calcul. Comparer la longueur obtenue à celle disponible sur la pupille de l’instrument de la partie II.A.

> [!INDICATION]
> Exploiter aussi la distance trouvée par parallaxe. À quelle dimension physique de l’étoile le produit de cette distance par l’angle correspond-il ?

#### Solution

Le diamètre angulaire de $1{,}02\pm0{,}08\,\mathrm{mas}$ donne

$$
\alpha\simeq(4{,}95\pm0{,}39)\times10^{-9}\,\mathrm{rad}.
$$

À 600 nm, la base du modèle à deux points vaut

$$
\boxed{a_{\min}\simeq121\,\mathrm m}.
$$

Les bornes angulaires donnent des bases comprises entre 113 et 132 m. Cet écartement est très supérieur aux 50 cm du diamètre de l’objectif. **Il faut combiner des faisceaux collectés par des instruments distants.**

On peut ainsi retrouver le rayon stellaire en utilisant Q22.

$$
R_E\simeq\frac{D_E\alpha}{2}.
$$

$$
\boxed{R_E\simeq(9{,}9\pm0{,}8)\times10^4\,\mathrm{km}}.
$$

L’intervalle, calculé à distance fixée, contient la valeur annoncée.

Pour encadrer la base, il faut tenir compte du caractère décroissant de la fonction qui associe la base à l’angle. C’est la borne haute du diamètre angulaire qui conduit à la base la plus courte. La demi-largeur relative est voisine de 8 %, aussi bien pour le rayon que pour la base.

### Q32

> [!INDICATION]
> Remplacer le disque par une multitude de bandes étroites parallèles aux franges. Pour chaque bande, s’intéresser au décalage de la figure en nombre d’interfranges.

#### Solution

Chaque élément du disque stellaire donne un système de même interfrange, décalé selon sa direction apparente. Les éléments sont incohérents entre eux. Pour une petite base, les maxima se superposent presque. Lorsque $a\alpha$ devient de l’ordre de $\lambda_{\mathrm{obs}}$, les décalages couvrent environ une frange du bord inférieur au bord supérieur. De nombreux maxima compensent alors des minima.

**Le modèle à deux points donne l’échelle de la perte de contraste.** La répartition de luminosité sur le disque détermine la position exacte d’un éventuel zéro de visibilité.

Au premier brouillage du modèle à deux points, le bord supérieur se décale d’un demi-interfrange par rapport au centre, tout comme le bord inférieur dans l’autre sens. Entre les deux bords, toutes les phases d’une période sont ainsi représentées. Le poids de chacune dépend de la longueur de la bande émettrice et de sa brillance.

> [!METHODE]
> Un modèle à deux points est utile pour prévoir un ordre de grandeur. Pour déduire un diamètre précis d’une courbe de contraste, il faut préciser comment la lumière se répartit sur le disque.

## Partie III — Voyager vers Proxima du Centaure

Les Q33 à Q35 fixent la puissance qui arrive sur la voile. Les Q36 à Q39 étudient ce qui pénètre dans le métal. La dernière question utilise la quantité de mouvement des photons.

**Rappel de cours.** Le champ mesurable est la partie réelle du champ complexe. Avec le choix $\exp[j(\omega t-kx)]$, une dérivation temporelle multiplie le champ par $j\omega$. Une dérivation suivant $x$ le multiplie par $-jk$. Les produits de champs réels demandent un calcul de moyenne distinct.

### Q33

> [!INDICATION]
> Appliquer l’équation de propagation à une exponentielle harmonique. Comparer ensuite la vitesse de phase de deux composantes de pulsations différentes.

#### Solution

Dans le vide sans charge ni courant, le champ électrique vérifie l’équation de d’Alembert

$$
\Delta\vec E-\frac{1}{c^2}\frac{\partial^2\vec E}{\partial t^2}=\vec 0.
$$

Pour la dépendance $\exp[j(\omega t-kx)]$, on obtient $k^2=\omega^2/c^2$. Pour une propagation vers les $x$ croissants,

$$
\boxed{k=\frac{\omega}{c}}.
$$

La propagation de cette onde plane dans le vide est **non dispersive et sans atténuation**. La vitesse de phase est indépendante de la fréquence et le nombre d’onde est réel.

L’onde à considérer se déplace depuis les abscisses négatives. Pour une phase constante, une augmentation du temps doit être accompagnée d’une augmentation de $x$. C’est ce qui justifie de prendre le signe positif pour $k$ à pulsation positive.

### Q34

> [!INDICATION]
> Partir de l’équation locale qui relie la variation temporelle du champ magnétique au rotationnel du champ électrique.

> [!INDICATION]
> Dans la convention du sujet, repérer les deux facteurs complexes de dérivation. Utiliser la base orthonormée directe pour fixer le sens du champ.

#### Solution

On souligne les champs complexes. L’équation de Maxwell-Faraday s’écrit pour l’onde incidente

$$
-jk\,\vec u_x\times\underline{\vec E}_i=-j\omega\,\underline{\vec B}_i.
$$

Puisque $\vec u_x\times\vec u_y=\vec u_z$, Q33 donne

$$
\boxed{\underline{\vec B}_i=\frac{E_0}{c}\exp[j(\omega t-kx)]\,\vec u_z}.
$$

Les deux champs sont en phase et transversaux.

**Contrôle géométrique.** Le produit vectoriel du champ électrique par le champ magnétique doit pointer vers la voile. Une fois les champs projetés sur les axes, le produit $\vec u_y\times\vec u_z$ est bien orienté dans ce sens.

### Q35

> [!INDICATION]
> Revenir aux champs réels. Calculer le produit vectoriel à une date quelconque avant de moyenner sur une période.

#### Solution

Pour les champs réels, le vecteur de Poynting incident s’écrit

$$
\vec\Pi_i=\frac{E_0^2}{\mu_0c}\cos^2(\omega t-kx)\,\vec u_x.
$$

La moyenne temporelle du carré du cosinus vaut $1/2$. Avec $\mu_0\varepsilon_0 c^2=1$,

$$
\boxed{\langle\vec\Pi_i\rangle=\frac{\varepsilon_0 c E_0^2}{2}\,\vec u_x}.
$$

> [!PIEGE]
> Le produit des valeurs moyennes des deux champs serait nul. Les deux oscillations sont corrélées, ce qui rend la valeur moyenne de leur produit non nulle.

### Q36

> [!INDICATION]
> Comparer les modules des deux termes du membre de droite de (III.1). Former un rapport sans dimension.

> [!INDICATION]
> Remplacer chaque dérivée temporelle par le facteur correspondant et tester la comparaison pour les pulsations les plus élevées du domaine étudié.

#### Solution

Le rapport des amplitudes du terme de déplacement et du terme de conduction de (III.1) vaut

$$
\eta=\frac{\varepsilon_0\omega}{\gamma}.
$$

À 600 nm, la pulsation $\omega=2\pi c/\lambda_{\mathrm{obs}}$ vaut environ $3{,}14\times10^{15}\,\mathrm{rad\,s^{-1}}$. Avec la conductivité imposée $\gamma=4{,}5\times10^7\,\mathrm{S\,m^{-1}}$ et $\varepsilon_0\simeq8{,}85\times10^{-12}\,\mathrm{F\,m^{-1}}$,

$$
\eta\simeq6{,}2\times10^{-4}.
$$

Ce rapport reste de l’ordre de $10^{-3}$ ou moins dans le visible et diminue dans l’infrarouge. On néglige le terme de déplacement, d’où l’**équation de diffusion**

$$
\boxed{\Delta\vec E_t\simeq\mu_0\gamma\frac{\partial\vec E_t}{\partial t}}.
$$

La comparaison porte sur les termes complets, qui ont les mêmes dimensions. Comparer directement $\varepsilon_0$ à $\gamma$ serait dépourvu de sens. La conductivité réelle indépendante de la fréquence est une hypothèse de l’énoncé. Le test de petitesse effectué ici porte sur les deux termes de cette équation à conductivité donnée.

### Q37

> [!INDICATION]
> Substituer l’onde monochromatique dans l’équation simplifiée. Chercher les deux racines complexes du carré du nombre d’onde.

> [!INDICATION]
> Écrire le module du facteur spatial pour chaque racine. Que doit-il devenir très loin dans le métal, en l’absence de source à droite ?

#### Solution

En reportant la dépendance $\exp[j(\omega t-k_mx)]$ dans l’équation simplifiée,

$$
k_m^2=-j\mu_0\gamma\omega.
$$

Comme $(1-j)^2=-2j$, on introduit la longueur

$$
\boxed{\delta=\sqrt{\frac{2}{\mu_0\gamma\omega}}}.
$$

La solution admissible dans le demi-espace doit décroître lorsque $x$ augmente. On retient

$$
\boxed{\vec k_m=\frac{1-j}{\delta}\,\vec u_x}.
$$

En effet,

$$
\exp[j(\omega t-k_mx)]=\exp(-x/\delta)\exp[j(\omega t-x/\delta)].
$$

L’**épaisseur de peau** $\delta$ est la distance sur laquelle l’amplitude est divisée par $\mathrm e$.

En posant $k_m=k'+jk''$, le facteur spatial s’écrit

$$
\exp(-jk_mx)=\exp(k''x)\exp(-jk'x).
$$

Il faut donc $k''<0$ dans le métal occupant les abscisses positives. Le facteur de décroissance de la puissance d’une seule onde progressive amortie est $\exp(-2x/\delta)$, car la puissance est quadratique en champ.

> [!PIEGE]
> Avec le choix temporel opposé, le signe de la partie imaginaire de la racine physique serait inversé. C’est le retour à l’exponentielle réelle qui permet de départager les deux signes.

### Q38

> [!INDICATION]
> Choisir le résidu d’amplitude jugé négligeable à la seconde face. En déduire un nombre d’épaisseurs de peau avant de calculer la masse.

#### Solution

Pour l’or du modèle, avec $\mu_0\simeq4\pi\times10^{-7}\,\mathrm{H\,m^{-1}}$ et la pulsation de Q36,

$$
\delta\simeq3{,}36\,\mathrm{nm}.
$$

On peut choisir **une épaisseur $a=20\,\mathrm{nm}$**, soit près de six épaisseurs de peau. Le facteur d’atténuation en amplitude à la face arrière est alors $\exp(-a/\delta)\simeq2{,}6\times10^{-3}$. L’effet en retour de cette face est négligeable.

Pour une couche uniforme de surface $S=100\,\mathrm{m^2}$ et de masse volumique $\rho=1{,}93\times10^4\,\mathrm{kg\,m^{-3}}$,

$$
m=\rho Sa.
$$

$$
\boxed{m\simeq3{,}9\times10^{-2}\,\mathrm{kg}}.
$$

Cette estimation concerne la couche d’or seule à la longueur d’onde retenue.

**Comment fixer un seuil ?** Pour imposer une amplitude résiduelle au plus égale à une fraction $\epsilon$ de la valeur d’entrée, il suffit que

$$
a\geq\delta\ln(1/\epsilon).
$$

Un seuil de 1 % demande donc un peu plus de quatre épaisseurs et demie. Le choix de 20 nm satisfait ce critère. Pour une autre longueur d’onde, il faudrait recalculer $\delta$, qui croît comme la racine carrée de la longueur d’onde dans ce modèle.

### Q39

> [!INDICATION]
> Distinguer trois régions sur la figure 6. Repérer où coexistent des ondes de sens opposés et où il subsiste une onde sortante.

> [!INDICATION]
> Écrire les composantes des champs totaux à gauche de la voile. Quel signe change dans la relation entre champs lors de la réflexion ?

> [!INDICATION]
> Pour tester la légende, considérer une tranche de vide entre deux abscisses négatives. Son énergie moyenne peut-elle augmenter ou diminuer en régime périodique ?

#### Solution

La figure 6 présente des oscillations dans le vide en amont, une décroissance dans le métal et un plateau non nul au-delà de la face arrière. Une partie de l’onde traverse la couche mince malgré la forte atténuation dans le métal. On retrouve l’analogie avec **l’effet tunnel à travers une barrière de largeur finie**.

Il faut préciser la grandeur tracée. Dans le vide en amont, les ondes incidente et réfléchie interfèrent. Pour une amplitude de réflexion complexe $r$ de module $\sqrt R$, le carré du champ électrique complexe normalisé vaut

$$
\frac{\lVert\underline{\vec E}_i+\underline{\vec E}_r\rVert^2}{E_0^2}=1+R+2\sqrt R\cos(2kx+\arg r).
$$

Cette grandeur oscille autour de $1+R$. En revanche, les termes croisés s’annulent dans le flux d’énergie moyen. Si $I$ est la puissance surfacique incidente,

$$
\boxed{\langle\vec\Pi\rangle_{\mathrm{amont}}=I(1-R)\,\vec u_x}.
$$

**Les oscillations ne peuvent donc pas représenter la norme du vecteur de Poynting moyen** annoncée par le texte de la figure 6. Dans le métal, le flux diminue par effet Joule. En aval, il vaut $\mathcal T I$ avec $\mathcal T=1-R-\mathcal A$, où $\mathcal A$ est la fraction absorbée. Le plateau normalisé $1-R$ correspond à une absorption négligée.

**Pourquoi les termes croisés disparaissent-ils ?** Notons $E_i$ et $E_r$ les composantes algébriques réelles suivant $y$. L’onde réfléchie se propage vers les $x$ décroissants. Son champ magnétique projeté sur $z$ a donc le signe opposé à celui de son champ électrique projeté sur $y$. En amont,

$$
E_y=E_i+E_r.
$$

$$
B_z=\frac{E_i-E_r}{c}.
$$

Il en résulte, avant même de moyenner,

$$
\Pi_x=\frac{E_i^2-E_r^2}{\mu_0 c}.
$$

Chacun des deux carrés a une moyenne indépendante de $x$. Pour une réflexion parfaite, le flux moyen serait nul partout à gauche, même aux ventres de champ électrique. Ce cas limite explique pourquoi une modulation du champ ne prouve pas que le flux oscille dans l’espace.

L’analogie avec le tunnel concerne la transmission à travers une couche où le champ est fortement atténué. Le milieu ohmique dissipe de l’énergie, ce qui limite l’analogie avec une barrière quantique sans pertes.

### Q40

> [!INDICATION]
> Sur une seconde, dresser un bilan des composantes normales des quantités de mouvement pour les photons incidents, réfléchis et transmis.

> [!INDICATION]
> Comparer la variation de quantité de mouvement d’un photon qui repart en arrière à celle d’un photon qui disparaît dans le métal.

#### Solution

À incidence normale, le nombre de photons reçus par seconde est $IS/(h\nu)$. Chaque photon a une quantité de mouvement de norme $h\nu/c$. Un photon réfléchi en cède le double à la voile, un photon absorbé en cède la totalité et un photon transmis sans déviation n’en cède aucune. Ainsi,

$$
\vec F=\frac{IS}{c}(2R+\mathcal A)\,\vec u_x.
$$

Pour une voile mince sans absorption, le facteur est $2R$. Pour la voile opaque de Q38, toute l’énergie non réfléchie est absorbée, donc

$$
\boxed{\vec F=\frac{IS}{c}(1+R)\,\vec u_x}.
$$

Avec $I\simeq1000\,\mathrm{W\,m^{-2}}$, une surface de $100\,\mathrm{m^2}$ et une réflexion presque totale,

$$
\boxed{F\simeq6{,}7\times10^{-4}\,\mathrm N}.
$$

La poussée s’éloigne du Soleil et reste inférieure au millinewton.

La force s’obtient aussi en retranchant le débit de quantité de mouvement sortant du débit entrant. En projection sur $x$, la lumière réfléchie contribue avec un signe négatif au débit sortant. On trouve

$$
F_x=\frac{IS}{c}\left(1+R-\mathcal T\right).
$$

Le résultat s’annule pour une transmission totale et vaut deux fois celui d’une surface absorbante pour une réflexion totale.

> [!METHODE]
> À incidence normale, un calcul en unités fournit un contrôle rapide. Une puissance divisée par une vitesse a la dimension d’une force. Un éclairement énergétique divisé par une vitesse a celle d’une pression.

## Partie IV — Une exoplanète : Proxima Centauri b

Le signal observé vient de l’étoile. Il faut donc déterminer quelle fraction du mouvement relatif est accomplie par l’étoile et quelle fraction de sa vitesse est accessible à l’observation.

**Rappel de cours.** En l’absence de force extérieure, le centre de masse a un mouvement rectiligne uniforme dans tout référentiel galiléen. Un repère d’origine $G$ dont les axes restent parallèles à des directions fixes est alors galiléen. Les forces gravitationnelles internes accélèrent chacun des deux corps.

**IV.A — Étude du mouvement du système {étoile + planète}**

### Q41

> [!INDICATION]
> Choisir dans la relation barycentrique le point qui fait disparaître la contribution de l’étoile. Utiliser ensuite la relation de Chasles.

#### Solution

Posons $M=M_E+M_P$. Dans la définition du centre de masse, on choisit $A=E$. Il vient

$$
M\overrightarrow{EG}=M_P\overrightarrow{EP}.
$$

Par différence avec $\overrightarrow{EP}$, on obtient

$$
\boxed{\overrightarrow{GP}=\frac{M_E}{M_E+M_P}\overrightarrow{EP}}.
$$

Pour une planète de masse négligeable, $G$ tend vers $E$. Inversement, si la planète est beaucoup plus massive, $G$ tend vers $P$. À masses égales, $G$ est au milieu du segment, comme attendu.

Les deux vecteurs de la relation demandée ont le même sens puisque le centre de masse se trouve entre les deux astres. Le coefficient est compris entre zéro et un. C’est aussi le rapport entre le rayon de l’orbite de la planète et la séparation des astres.

### Q42

> [!INDICATION]
> Identifier le vecteur position de la planète dans le référentiel d’origine G. Utiliser Q41 avant de remplacer l’accélération dans le principe fondamental.

#### Solution

On note $\mathcal G$ la constante gravitationnelle et $\vec r=\overrightarrow{EP}$. Dans le référentiel galiléen d’origine $G$, la seule force appliquée à la planète est l’attraction de l’étoile.

$$
M_P\frac{\mathrm d^2\overrightarrow{GP}}{\mathrm dt^2}=-\frac{\mathcal G M_E M_P}{r^3}\vec r.
$$

Les masses étant constantes, la dérivée seconde de la relation de Q41 donne

$$
\frac{\mathrm d^2\overrightarrow{GP}}{\mathrm dt^2}=\frac{M_E}{M}\ddot{\vec r}.
$$

Après simplification,

$$
\boxed{\ddot{\vec r}=-\frac{\mathcal G(M_E+M_P)}{r^3}\vec r}.
$$

On peut vérifier la présence de la masse totale en soustrayant les deux accélérations. La planète accélère vers l’étoile et l’étoile vers la planète. Leurs projections sur la direction de $\vec r$ sont de signes opposés. Leur différence a donc pour norme la somme de leurs normes.

> [!PIEGE]
> Le vecteur qui sépare l’étoile de la planète et le vecteur position de la planète n’ont pas la même dérivée seconde. L’étoile accélère elle aussi dans le référentiel d’étude.

### Q43

> [!INDICATION]
> Le rayon du cercle est fixé par hypothèse. Examiner la projection tangentielle de l’équation de Q42 avant de remplacer la vitesse par une distance parcourue en une période.

#### Solution

Le point $F$ défini par $\overrightarrow{GF}=\vec r$ décrit un cercle. Son accélération est radiale d’après Q42, donc sa composante tangentielle est nulle. Le mouvement est uniforme, de vitesse angulaire $2\pi/T$. En identifiant les normes des accélérations,

$$
\frac{4\pi^2r}{T^2}=\frac{\mathcal G(M_E+M_P)}{r^2}.
$$

On retrouve la **troisième loi de Kepler pour deux corps**.

$$
\boxed{\frac{r^3}{T^2}=\frac{\mathcal G(M_E+M_P)}{4\pi^2}}.
$$

Le point auxiliaire $F$ est construit de telle sorte que son rayon orbital soit la distance entre l’étoile et la planète. C’est cette longueur qui entre au cube dans la troisième loi de Kepler. Remplacer directement $r$ par $GP$ rendrait la relation inexacte pour des masses comparables.

### Q44

> [!INDICATION]
> Déduire de Q41 la position de l’étoile par rapport au centre de masse. Comment cette position se transforme-t-elle quand le rayon vecteur du point F tourne ?

#### Solution

D’après Q41,

$$
\overrightarrow{GE}=-\frac{M_P}{M_E+M_P}\overrightarrow{GF}.
$$

L’étoile décrit donc un **cercle à vitesse angulaire constante**, en opposition avec $F$, de même période $T$. En divisant la circonférence de son orbite par la période,

$$
\boxed{v_E=\frac{2\pi r}{T}\frac{M_P}{M_E+M_P}}.
$$

La planète et l’étoile effectuent un tour dans le même temps. Le rapport de leurs vitesses est celui des rayons orbitaux. Le plus massif des deux astres décrit donc le plus petit cercle et possède la vitesse la plus faible.

**IV.B — Résultats ayant conduit à la découverte de la planète Proxima Centauri b**

### Q45

> [!INDICATION]
> Décomposer la direction d’observation entre une composante normale au plan orbital et une composante dans le plan. Quelle partie contribue au produit scalaire avec la vitesse ?

> [!INDICATION]
> Éliminer la séparation des astres au moyen de la loi de Kepler. Comparer à la formule citée au moment où le décalage vers les basses fréquences est maximal.

#### Solution

La projection de la direction de visée dans le plan orbital a pour norme $\sin i$. Après retrait de la vitesse du centre de masse, la composante vers l’observateur est sinusoïdale. On choisit l’origine des temps à l’éloignement le plus rapide.

$$
V(t)=-v_E\sin i\cos\!\left(\frac{2\pi t}{T}\right).
$$

En éliminant $r$ entre Q43 et Q44, on obtient la demi-amplitude de vitesse radiale

$$
K=\left(\frac{2\pi\mathcal G}{T}\right)^{1/3}\frac{M_P\sin i}{(M_E+M_P)^{2/3}}.
$$

Avec la convention Doppler de l’énoncé,

$$
\boxed{\frac{f_{\mathrm{obs}}-f_{\mathrm{em}}}{f_{\mathrm{em}}}=-\frac{K}{c}\cos\!\left(\frac{2\pi t}{T}\right)}.
$$

Dans le cas le plus favorable, la ligne de visée est dans le plan orbital et $\sin i=1$. **À l’extrémum négatif, on retrouve la formule de Bouchy pour $e=0$.** Son facteur $1/\sqrt{1-e^2}$ tient compte de l’excentricité. La formule citée donne une amplitude avec un choix de signe, tandis que le décalage instantané change de signe au cours de la révolution.

**Détail de l’élimination de la distance.** En isolant la racine cubique en Q43,

$$
r=\left[\frac{\mathcal G(M_E+M_P)T^2}{4\pi^2}\right]^{1/3}.
$$

Dans Q44, la dépendance en période devient $T^{2/3}/T$, et celle en masse totale devient $M^{1/3}/M$. La multiplication par $\sin i$ correspond à la projection maximale de la vitesse, et la division par $c$ rend le décalage relatif sans dimension.

Si l’orbite est vue de face, la vitesse est toujours perpendiculaire à la ligne de visée. Si elle est vue par la tranche, la vitesse pointe deux fois par tour suivant cette ligne, avec des sens opposés.

### Q46

> [!INDICATION]
> Travailler sur la courbe périodique ajustée. Quels écarts horizontaux et verticaux sont insensibles à un changement d’origine des axes ?

> [!INDICATION]
> Élever au cube la relation entre l’amplitude et les masses, puis justifier la simplification de la somme des masses.

> [!INDICATION]
> Distinguer le cas favorable indiqué en IV.B du cas où l’inclinaison n’a pas été déterminée. Quelle borne sur la masse peut-on toujours déduire ?

#### Solution

Sur la courbe ajustée des vitesses, on détermine $T$ en divisant l’intervalle entre deux maxima éloignés par le nombre de périodes qui les séparent. La demi-amplitude est

$$
K=\frac{V_{\max}-V_{\min}}{2}.
$$

En élevant la relation de Q45 au cube,

$$
\frac{(M_P\sin i)^3}{(M_E+M_P)^2}=\frac{K^3T}{2\pi\mathcal G}.
$$

Pour $M_P\ll M_E$, on en déduit

$$
\boxed{M_P\sin i\simeq K\left(\frac{TM_E^2}{2\pi\mathcal G}\right)^{1/3}}.
$$

Avec $M_E=2{,}44\times10^{29}\,\mathrm{kg}$ et $\mathcal G\simeq6{,}67\times10^{-11}\,\mathrm{m^3\,kg^{-1}\,s^{-2}}$, le résultat directement exploitable est

$$
M_P\sin i\simeq2{,}31\times10^{24}\,\mathrm{kg}\,\frac{K}{1\,\mathrm{m\,s^{-1}}}\left(\frac{T}{1\,\mathrm{jour}}\right)^{1/3}.
$$

**La figure 8 est tronquée dans l’exemplaire disponible.** Pour un contrôle indépendant, la courbe ajustée du même système reproduite en figure 4 du sujet ENS PC, Physique C 2019, donne une période proche de 11,2 jours et une excursion crête à crête d’environ $2{,}8\,\mathrm{m\,s^{-1}}$. Ces valeurs conduisent, pour $K\simeq1{,}4\,\mathrm{m\,s^{-1}}$, à

$$
\boxed{M_P\sin i\simeq7{,}2\times10^{24}\,\mathrm{kg}}.
$$

C’est environ **1,2 masse terrestre**, compatible à la précision graphique avec les 1,3 annoncées. Le rapport de cette masse à celle de l’étoile est voisin de $3\times10^{-5}$. Pour une orbite vue par la tranche, la masse ainsi calculée est celle de la planète. Pour une inclinaison inconnue, la mesure fournit une **masse minimale**.

**Vérification indépendante de l’échelle de temps.** En utilisant la séparation arrondie à sept millions de kilomètres donnée au début de IV, Q43 prévoit dans la limite planétaire

$$
T\simeq2\pi\sqrt{\frac{r^3}{\mathcal G M_E}}.
$$

Avec $r\simeq7\times10^9\,\mathrm m$, on trouve une durée d’environ onze jours. Ce contrôle ne détermine pas l’amplitude de la vitesse radiale. Il confirme l’ordre de grandeur de la période. Sur l’autre graphique cité, l’axe des abscisses est une phase exprimée en jours. La largeur d’un cycle donne la période même si le relevé initial a duré de nombreuses années.

> [!PIEGE]
> Une excursion crête à crête utilisée comme amplitude doublerait la masse estimée dans l’approximation planétaire. Une période lue en jours doit être convertie en secondes si la constante gravitationnelle est utilisée en unités SI.

## Bilan

Les quatre parties montrent comment choisir une grandeur mesurable pour tester un modèle.

- **Chimie.** Refaire Q7 et Q8 en divisant tous les coefficients de la réaction par deux. La constante devient la racine carrée de la précédente. La pression d’équilibre, elle, reste inchangée. En Q12, le demi-ordre provient d’un équilibre rapide.
- **Optique.** Refaire Q16 en augmentant progressivement la distance entre la lentille divergente et son objet virtuel jusqu’à la distance focale en valeur absolue. Les rayons émergents deviennent parallèles. Pour Q24 à Q31, garder sur le dessin les deux fronts d’onde auxiliaires. Ils fixent le signe des deux suppléments de marche.
- **Électromagnétisme.** Après le calcul de $k_m$, réécrire le champ en séparant amplitude et phase. Après le calcul d’une force lumineuse, essayer successivement une voile transparente, une voile noire et un miroir. À incidence normale, les facteurs qui multiplient $IS/c$ sont alors 0, 1 et 2.
- **Mécanique.** Distinguer la séparation des astres, le rayon de l’orbite de l’étoile et sa projection sur la ligne de visée. Vérifier le résultat en plaçant l’observateur sur la normale au plan orbital. La vitesse radiale disparaît, même si la planète est massive.

Pour reprendre les applications numériques, les trois conversions essentielles sont le passage des millisecondes d’arc aux radians, des minutes ou des jours aux secondes et des énergies molaires aux joules par mole. Un contrôle final relie les mesures indépendantes du sujet. Le rayon déduit de la parallaxe et de l’interférométrie rend bien compte du diamètre géométrique d’environ 39 nm trouvé pour l’image intermédiaire.
