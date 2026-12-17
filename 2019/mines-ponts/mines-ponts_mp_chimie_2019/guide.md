# Mines-Ponts MP — Chimie 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Pourquoi une batterie dont la cathode stocke beaucoup de charge par gramme peut-elle être difficile à recharger ? Le sujet « Les batteries lithium-soufre » fait remonter cette difficulté à la chimie du soufre : certains intermédiaires de sa réduction sont solubles et peuvent atteindre l’autre électrode.

L’épreuve comporte **20 questions en 1 h 30, sans calculatrice**. On peut la travailler en trois étapes, non numérotées dans l’énoncé :

- **Q1–Q10, décharge** : passer de la structure du soufre à une tension, une capacité et un bilan de volumes, puis relier la quantité d’électrons échangée à la composition d’un mélange.
- **Q11–Q14, recharge** : distinguer le courant du chargeur d’un transfert chimique local, puis écrire et résoudre un bilan cinétique.
- **Q15–Q20, électrolyte solide** : compter les sommets partagés d’un réseau, exploiter une dépendance en température et évaluer la stabilité d’une interface.

Une répartition possible est de consacrer 35 minutes à la décharge, 25 à la recharge, 25 à l’électrolyte et 5 aux vérifications. Les Q1, Q2, Q4, Q9 et Q15 sont accessibles indépendamment des lectures graphiques. Aux Q6, Q7, Q10 et Q18, l’extrait a perdu des tracés : on distinguera la lecture à faire sur l’original et ce que les bilans permettent d’établir sans elle.

## Partie I — Le soufre et la décharge

Deux bases de calcul seront utiles : **une mole d’atomes de soufre** pour les propriétés de la batterie, **une mole de chaînes** pour les réactions des polysulfures. Passer de l’une à l’autre sans changer le nombre d’électrons est la principale source de facteurs erronés.

### Q1
> [!INDICATION]
> Remplir les sous-couches jusqu’au seizième électron. Comparer ensuite la couche de valence obtenue à celle du gaz noble qui suit le soufre.

#### Solution

Les sous-couches $1s$, $2s$ et $2p$ contiennent ensemble dix électrons. Les six restants occupent $3s$ puis $3p$. La configuration fondamentale est donc

$$\boxed{1s^2\,2s^2\,2p^6\,3s^2\,3p^4}.$$

La couche de valence compte six électrons. En en gagnant deux, le soufre atteint la configuration $3s^2\,3p^6$ de la couche externe de l’argon. **L’anion monoatomique attendu est l’ion sulfure $\mathrm S^{2-}$.**

### Q2
> [!INDICATION]
> Calculer la masse d’une maille de deux façons : avec sa géométrie et sa masse volumique, puis avec son contenu atomique.

> [!INDICATION]
> Le nombre 16 compte les unités moléculaires, pas les atomes. Convertir les longueurs en centimètres avant de calculer le volume.

#### Solution

Dans le système orthorhombique, les trois arêtes sont perpendiculaires. Le volume $abc$ vaut $3{,}12\ \mathrm{nm^3}$ ; comme $1\ \mathrm{nm}=10^{-7}\ \mathrm{cm}$, cela représente $3{,}12\times10^{-21}\ \mathrm{cm^3}$. La masse d’un atome est $M(\mathrm S)/N_A$. Le cristal impose donc

$$\rho abc=16k\frac{M(\mathrm S)}{N_A}.$$

Il vient

$$\begin{aligned}
k&=\frac{\rho abcN_A}{16M(\mathrm S)}\\
&\simeq\frac{2{,}1\times3{,}12\times10^{-21}\times6{,}0\times10^{23}}{16\times32}\\
&\simeq7{,}7.
\end{aligned}$$

Le nombre d’atomes par molécule est entier, alors que les paramètres de maille et la masse volumique sont approchés. On retient **$k=8$**.

### Q3
> [!INDICATION]
> Identifier ce qui perd des électrons et ce qui en gagne. Écrire le bilan avec le produit solide, pas seulement avec les ions de l’électrolyte.

> [!INDICATION]
> Un seul potentiel de couple est donné. Chercher dans les données une autre voie d’accès au travail électrique réversible de la réaction complète.

#### Solution

À la décharge, le lithium s’oxyde en $\mathrm{Li}^+$ en libérant un électron par atome. Le soufre passe du nombre d’oxydation zéro à $-\mathrm{II}$ et fixe deux électrons par atome. Les ions lithium et sulfure forment le solide $\mathrm{Li}_2\mathrm S$. Le bilan, rapporté à une mole de produit, est

$$\boxed{2\,\mathrm{Li(s)}+\tfrac18\,\mathrm S_8\mathrm{(s)}\longrightarrow\mathrm{Li}_2\mathrm{S(s)}}.$$

La ligne $\mathrm{S(s)}$ de la table est rapportée à une mole d’atomes : elle s’emploie directement pour ce bilan. Les enthalpies standard de formation des éléments dans leur état standard de référence sont nulles ; **leurs entropies standard ne le sont pas**. On trouve

$$\begin{aligned}
\Delta_\mathrm r H^\circ&=-441\ \mathrm{kJ\,mol^{-1}},\\
\Delta_\mathrm r S^\circ&=63-2\times29{,}1-32{,}1\ \mathrm{J\,K^{-1}\,mol^{-1}}\\
&=-27{,}3\ \mathrm{J\,K^{-1}\,mol^{-1}}.
\end{aligned}$$

Le terme $T\Delta_\mathrm r S^\circ$ vaut environ $-8{,}1\ \mathrm{kJ\,mol^{-1}}$ à 298 K. L’enthalpie libre de réaction est ainsi proche de $-433\ \mathrm{kJ\,mol^{-1}}$. La relation $\Delta_\mathrm r G^\circ=-nFU^\circ$, avec $n=2$, fournit

$$\boxed{U^\circ\simeq\frac{433\,000}{2\times96\,500}\ \mathrm V\simeq2{,}24\ \mathrm V}.$$

La tension standard est plus basse que les $3{,}6\ \mathrm V$ annoncés pour le Li-ion. Cela ne préjuge pas de la capacité massique : tension et charge stockée sont deux grandeurs distinctes.

> [!METHODE]
> Si l’on écrit la réaction pour une mole entière de $\mathrm S_8$, il faut multiplier **à la fois** l’enthalpie libre et le nombre de moles d’électrons par huit. La tension, grandeur intensive, ne change pas.

### Q4
> [!INDICATION]
> Partir de la charge d’une mole d’électrons. Identifier la masse à mettre au dénominateur, puis convertir des coulombs en ampères-heures.

#### Solution

La réduction complète d’une mole d’atomes de soufre mobilise deux moles d’électrons, donc une charge $2F$. Cette mole de soufre pèse $32\ \mathrm g$. Comme $1\ \mathrm{Ah}=3600\ \mathrm C$,

$$\boxed{q_\mathrm{th}=\frac{2F}{3600\,M(\mathrm S)}\simeq1{,}68\ \mathrm{Ah\,g^{-1}}}.$$

Pour comparer, il faut écrire la valeur Li-ion dans la même unité : $300\ \mathrm{mAh\,g^{-1}}=0{,}300\ \mathrm{Ah\,g^{-1}}$. Le rapport est voisin de **5,6 en faveur du soufre**.

> [!PIEGE]
> La masse de $\mathrm{Li}_2\mathrm S$ inclut le lithium venu de l’autre électrode. L’utiliser ici ne donnerait pas la capacité spécifique du soufre de cathode. La masse du carbone conducteur n’est pas fournie non plus.

### Q5
> [!INDICATION]
> Choisir le même stock d’atomes aux deux états. Faire l’inventaire des solides des deux électrodes avant de sommer leurs volumes.

#### Solution

Prenons le stock qui forme exactement une mole de $\mathrm{Li}_2\mathrm S$. Pour chaque solide pur, $V=m/\rho$ :

| État | Solide | Masse | Volume |
|---|---|---:|---:|
| Chargé | Lithium | $14\ \mathrm g$ | $14/0{,}53\simeq26{,}4\ \mathrm{cm^3}$ |
| Chargé | Soufre | $32\ \mathrm g$ | $32/2{,}1\simeq15{,}2\ \mathrm{cm^3}$ |
| Déchargé | Sulfure de lithium | $46\ \mathrm g$ | $46/1{,}7\simeq27{,}1\ \mathrm{cm^3}$ |

Le volume initial total est voisin de $41{,}7\ \mathrm{cm^3}$. En prenant cet état comme référence, on obtient

$$\boxed{\frac{\Delta V}{V_\mathrm{chargé}}=\frac{V_\mathrm{déchargé}-V_\mathrm{chargé}}{V_\mathrm{chargé}}\simeq-0{,}35}.$$

La **contraction totale de 35 %** masque une expansion d’environ $78\,\%$ du solide actif du côté soufre. À la décharge, du lithium métallique disparaît d’un côté tandis que le produit de réaction occupe de la place de l’autre. La répétition du processus peut faire perdre le contact entre matériau actif et carbone conducteur. Le calcul ne prédit pas une contraction de 35 % du boîtier : ni les pores ni l’électrolyte n’y sont comptés.

### Q6
> [!INDICATION]
> La capacité est une charge : chercher l’information sur l’axe horizontal, et non dans la hauteur des plateaux de tension.

#### Solution

Notons $z$ le nombre cumulé d’électrons échangés par atome de soufre. Pour $n_\mathrm S$ moles d’atomes, la charge écoulée est $zFn_\mathrm S$. À la limite théorique, chaque atome est réduit en sulfure simple : la charge serait $2Fn_\mathrm S$. Les masses et la constante de Faraday se simplifient dans le rapport :

$$\boxed{\eta=\frac{z_f}{2}},$$

où $z_f$ se lit à l’extrémité de la courbe. Si cette extrémité est à la graduation $1{,}5$, cela donne **$\eta=0{,}75$, soit 75 %**. Sur l’extrait, on reconnaît la graduation mais pas le trait qui permettrait de certifier la lecture.

> [!PIEGE]
> L’aire sous une courbe tension–charge renseigne sur l’**énergie**. Pour une fraction de **capacité**, seule compte la charge atteinte.

### Q7
> [!INDICATION]
> Pour le premier plateau, raisonner sur la charge d’une chaîne entière, puis la rapporter à un atome.

> [!INDICATION]
> Pour le second, distinguer la fraction d’atomes arrivés dans chaque produit et le nombre d’ions formés. Un ion disulfure contient deux atomes.

#### Solution

Le soufre de départ est neutre. Pour former une chaîne $\mathrm S_p^{2-}$, il faut lui fournir deux électrons. À la fin du premier plateau, le modèle donne donc $z_1=2/p$. La transition à la graduation $0{,}5$ conduirait à **$p=4$**, identification précisément testée ensuite par la spectroscopie à 425 nm. Le tracé de la transition manque dans l’extraction. Avec cet intermédiaire, on a

$$\boxed{\mathrm S_8^0+4e^-\longrightarrow2\,\mathrm S_4^{2-}}.$$

Pour interpréter le second plateau, comptons les électrons **depuis le soufre neutre**. Un atome dans $\mathrm S^{2-}$ a gagné deux électrons ; un atome dans $\mathrm S_2^{2-}$ en a gagné un en moyenne. Si $\theta$ est la fraction finale d’atomes sous forme de sulfure simple,

$$z_f=2\theta+(1-\theta).$$

Ainsi $\theta=z_f-1$. À partir d’une chaîne de quatre atomes, on produit donc $4\theta$ ions sulfure et $2(1-\theta)$ ions disulfure en moyenne. La charge déjà apportée au premier plateau est de deux électrons **par chaîne de quatre** : le second plateau en apporte $4z_f-2$ de plus.

Pour la lecture conditionnelle $z_f=1{,}5$, la moitié des atomes se retrouve dans chaque forme, ce qui donne

$$\boxed{\mathrm S_4^{2-}+4e^-\longrightarrow2\,\mathrm S^{2-}+\mathrm S_2^{2-}}.$$

**Vérification :** il y a quatre atomes de part et d’autre, et une charge totale $-6$ de part et d’autre. Si l’abscisse finale diffère, la première demi-équation ne change pas, mais la proportion des deux produits de la seconde change.

### Q8
> [!INDICATION]
> Une longueur d’onde de maximum aide à identifier une espèce. Quelle information supplémentaire transforme une absorbance en concentration ?

> [!INDICATION]
> Ne pas supposer que les autres composés sont transparents à cette longueur d’onde. Exploiter plusieurs mesures du même mélange.

#### Solution

On peut procéder comme suit :

1. **Étalonnage.** Mesurer le blanc de l’électrolyte et, autant que possible, les spectres d’étalons de concentrations connues dans le même milieu. Utiliser une cuve de trajet optique connu, transparente jusque dans l’UV. En déduire les coefficients $\varepsilon_j(\lambda)$, pas seulement les positions des pics.
2. **Acquisition pendant la décharge.** Relever la charge passée et les spectres aux mêmes instants, par exemple dans une cellule permettant une observation directe de la solution. Des prélèvements sont aussi envisageables si leur volume et leur manipulation ne modifient pas sensiblement la composition.
3. **Dosage.** Après correction du blanc, appliquer à chaque spectre la loi de Beer-Lambert additive :
   
   $$A(\lambda_i)=\ell\sum_j\varepsilon_j(\lambda_i)c_j.$$

   Si une bande est sélective, on en tire directement la concentration. Sinon, choisir au moins autant de longueurs d’onde indépendantes qu’il y a d’espèces et résoudre le système pour les $c_j$.

La proximité de certains maxima, par exemple 425 et 435 nm, peut rendre deux spectres difficiles à distinguer. Des étalons qui s’interconvertissent donnent eux-mêmes un étalonnage incertain. Il faut rester dans le domaine linéaire d’absorbance et limiter la diffusion par des particules de soufre, de carbone ou de sulfure. **Le résultat porte sur les espèces dissoutes et discernables**, pas sur tout le soufre de l’électrode.

### Q9
> [!INDICATION]
> Compter les électrons de valence, installer le squelette non ramifié et compléter les octets. Vérifier ensuite où se trouvent les charges formelles.

#### Solution

Les quatre atomes apportent 24 électrons ; la charge $2-$ en apporte deux de plus. Sur les treize doublets disponibles, trois forment les liaisons simples de la chaîne :

$$\boxed{{}^{-}\mathrm S{-}\mathrm S{-}\mathrm S{-}\mathrm S^{-}}.$$

Il reste dix doublets non liants. On en place **trois sur chacun des deux atomes terminaux** et **deux sur chacun des deux internes**. Chaque atome respecte l’octet. En attribuant à chaque atome ses électrons non liants et un électron par liaison, on en compte sept sur un soufre terminal, contre six pour l’atome neutre : sa charge formelle est $-1$. Le même calcul donne zéro sur un soufre interne.

> [!PIEGE]
> « Linéaire » décrit ici l’enchaînement non ramifié des atomes. Le trait de Lewis n’impose pas des angles de liaison de 180°.

### Q10
> [!INDICATION]
> Suivre le sort de l’espèce qui absorbe préférentiellement à 425 nm lors de chacune des deux étapes. Où doit se situer son maximum par rapport à la transition électrochimique ?

#### Solution

Le tableau attribue le maximum à 425 nm à $\mathrm S_4^{2-}$. Dans le modèle à deux réactions successives, cet ion est absent avant le début de la décharge, s’accumule au premier plateau et est consommé au second. À volume constant, si sa contribution est isolée, son absorbance est proportionnelle à sa concentration. Le modèle prévoit donc **une montée, un maximum à la transition et une descente jusqu’à disparition**. Avec des bilans fixes sur chaque plateau, les quantités varient linéairement par morceaux avec la charge écoulée.

Pour localiser le maximum, il faut connaître la convention de l’axe en pourcentage. Si $100\,\%$ est la décharge expérimentale complète, la fraction attendue est $z_1/z_f$, soit environ **un tiers** pour les lectures $0{,}5$ et $1{,}5$. Si $100\,\%$ est la capacité théorique, cette même transition est à **25 %**.

Une apparition suivie d’une disparition serait cohérente avec le rôle d’intermédiaire, sans prouver qu’un seul polysulfure existe. Un maximum décalé, une évolution étalée ou un signal résiduel peuvent traduire des réductions simultanées ou l’absorption d’autres espèces à 425 nm. **Les graduations extraites ne donnent ni la position du maximum mesuré ni la valeur finale** : on peut énoncer le test, mais pas son verdict expérimental.

## Partie II — Recharge et navette des polysulfures

En recharge, le générateur force les réactions utiles en sens inverse. Il ne bloque pas pour autant une réaction spontanée entre un polysulfure dissous et le métal. Le bilan cinétique devra tenir compte des deux phénomènes.

### Q11
> [!INDICATION]
> Dessiner séparément le trajet des électrons dans les fils et celui des espèces dans l’électrolyte. Identifier l’électrode où le chargeur dépose du lithium.

> [!INDICATION]
> À l’arrivée d’une chaîne longue sur le métal, chercher le donneur local d’électrons. Suivre ensuite la chaîne raccourcie jusqu’à l’autre électrode.

#### Solution

Pendant la charge utile, l’électrode de soufre est l’**anode** positive : les espèces soufrées y sont oxydées. L’électrode de lithium est la **cathode** négative : $\mathrm{Li}^+$ y est réduit. Un schéma des transferts est

```text
             électrons vers le chargeur, puis vers le lithium
       soufre (+) ─────────> chargeur ─────────> lithium (−)

                        électrolyte
       soufre (+) ─────────── Li⁺ ─────────────> lithium (−)
       soufre (+) ─────── chaînes longues ─────> lithium (−)
       soufre (+) <────── chaînes courtes ────── lithium (−)
```

Les bilans utiles, écrits en partant du sulfure simple, sont

$$\begin{aligned}
\mathrm{Li}_2\mathrm S&\longrightarrow \tfrac18\mathrm S_8+2\,\mathrm{Li}^++2e^- &&\text{(côté soufre)},\\
\mathrm{Li}^++e^-&\longrightarrow\mathrm{Li(s)} &&\text{(côté lithium)}.
\end{aligned}$$

Pour expliciter les flèches de la navette sans perdre d’atomes, choisissons une longueur représentative $L$ pour les chaînes longues et $c<L$ pour les courtes. Au contact du métal, la réduction des chaînes s’accompagne de l’oxydation du lithium :

$$c\,\mathrm S_L^{2-}+2(L-c)\,\mathrm{Li(s)}\longrightarrow L\,\mathrm S_c^{2-}+2(L-c)\,\mathrm{Li}^+.$$

Les électrons de ce transfert viennent **du métal au contact**, et non d’un fil traversant l’électrolyte. De retour au côté soufre, les chaînes courtes subissent l’oxydation

$$L\,\mathrm S_c^{2-}\longrightarrow c\,\mathrm S_L^{2-}+2(L-c)e^-.$$

Les chaînes longues régénérées peuvent recommencer le trajet. Le chargeur fournit du travail, mais une partie du lithium déposé est consommée et une partie des espèces oxydées est à nouveau réduite **sans que cette réduction fournisse de charge utile au circuit extérieur**. Le rendement coulombique baisse ; la réaction spontanée avec le lithium est aussi un mécanisme d’autodécharge.

### Q12
> [!INDICATION]
> Pendant $\mathrm dt$, le chargeur fait passer la charge $I\,\mathrm dt$. La convertir d’abord en quantité de soufre transformée, puis en augmentation de concentration en $\mathrm S_8^0$.

> [!INDICATION]
> Ajouter séparément la perte du premier ordre. La capacité à utiliser est celle de l’étape qui produit l’espèce suivie, non celle de toutes les étapes précédentes.

#### Solution

Notons $C=[\mathrm S_8^0]$, représentant dans le modèle le stock des espèces longues. Le plateau 1 garde son numéro de **décharge** : à la recharge, il est parcouru en sens inverse **après** le plateau 2. C’est l’oxydation de l’intermédiaire du plateau 1 qui produit le soufre neutre comptabilisé dans $C$.

Considérons $N_\mathrm S$ atomes de soufre actifs dans le système et un volume $V$ d’électrolyte. Si tout le soufre était sous la forme suivie, on aurait

$$C_T=\frac{N_\mathrm S}{8N_A V}.$$

Si $q_1$ est la charge du plateau 1 par atome, la charge idéale de l’ensemble de ce plateau vaut $Q_1=N_\mathrm S q_1$. Sans perte, passer une fraction $I\,\mathrm dt/Q_1$ de cette charge produirait la même fraction de $C_T$. Le taux de production est donc

$$P=\frac{C_T I}{Q_1}.$$

En posant $a=C_T/N_\mathrm S$, ce terme s’écrit $aI/q_1$. La réaction parasite soustrait le terme $k_s C$, d’où le bilan demandé :

$$\boxed{\frac{\mathrm dC}{\mathrm dt}=\frac{aI}{q_1}-k_s C}.$$

La dimension de $a$ se vérifie par la normalisation de la capacité. Les conventions équivalentes suivantes donnent toutes le même $P$ :

| Expression de $q_1$ | Coefficient $a$ | Unité SI de $a$ |
|---|---|---|
| Charge par atome compté | $1/(8N_A V)$ | $\mathrm{mol\,m^{-3}}$ |
| Charge par mole d’atomes | $1/(8V)$ | $\mathrm{m^{-3}}$ |
| Charge par masse de soufre | $1/[8M(\mathrm S)V]$ | $\mathrm{mol\,kg^{-1}\,m^{-3}}$ |

Dans le premier cas, un nombre d’atomes est sans dimension. Dans le dernier cas, la masse molaire est exprimée en $\mathrm{kg\,mol^{-1}}$. Pour $p=4$, un contrôle indépendant est possible : la réaction inverse du plateau 1 délivre quatre moles d’électrons pour une mole de $\mathrm S_8^0$ produite, si bien que le terme source doit être $I/(4FV)$.

> [!METHODE]
> Chaque terme du bilan doit avoir l’unité d’une concentration par temps. Le $k_s$ qui multiplie directement $C$ est donc une constante effective en temps inverse. Si une vitesse hétérogène est d’abord écrite comme un flux par unité de surface, le rapport surface réactive/volume intervient lors du passage au bilan de concentration.

### Q13
> [!INDICATION]
> Chercher la concentration qui annule le second membre de l’équation différentielle, puis étudier l’écart à cette concentration.

#### Solution

Avec $P=aI/q_1$, l’équation s’écrit $\dot C=P-k_s C$. La concentration stationnaire mathématique est $P/k_s$. En retranchant cette constante à $C$, on obtient une décroissance exponentielle :

$$C(t)-\frac{P}{k_s}=\left(C(0)-\frac{P}{k_s}\right)e^{-k_s t}.$$

Le zéro des temps est pris au **début du plateau 1 de charge** et $C(0)=0$. La définition de l’énoncé se reconstitue comme le rapport du taux de perte à la cible au taux de production :

$$f=\frac{k_s C_T q_1}{aI}.$$

Il vient, pour $0<f<1$,

$$\boxed{[\mathrm S_8^0](t)=\frac{C_T}{f}\left(1-e^{-k_s t}\right)}.$$

Dans ce cas, la valeur stationnaire mathématique est supérieure à $C_T$. Cela ne signifie pas que la cellule puisse produire plus de soufre qu’elle n’en contient : le plateau se termine lorsque $C(t)=C_T$, soit

$$t_\mathrm{fin}=-\frac{\ln(1-f)}{k_s}.$$

Cette durée est positive et finie. Dans le cas limite sans navette, on revient directement à $\dot C=P$, donc à une croissance linéaire $C=Pt$.

### Q14
> [!INDICATION]
> Comparer le taux de production au taux de perte que l’on aurait à pleine charge. Vérifier si la solution partie de zéro peut atteindre cette cible.

#### Solution

Le paramètre $f$ compare $k_s C_T$ à $P$. Si $f>1$, à pleine charge la perte serait **plus rapide** que la production. Partant de zéro, la concentration augmente d’abord, mais se rapproche de

$$\boxed{C_\infty=\frac{P}{k_s}=\frac{C_T}{f}<C_T}.$$

Le courant peut continuer à passer : il renouvelle le stock détruit par la réaction parasite sans permettre à $C$ d’atteindre la valeur de pleine charge. **Le blocage est cinétique, non une insuffisance de la quantité totale de soufre.** À la frontière $f=1$, la concentration cible est la limite à temps infini, et non une valeur atteinte à temps fini.

## Partie III — Électrolyte solide et interface avec le lithium

Bloquer le déplacement des chaînes soufrées ne suffit pas : il faut permettre celui de $\mathrm{Li}^+$. On étudie donc d’abord la structure locale du verre, ensuite sa conductivité, enfin sa réaction possible avec l’électrode négative.

### Q15
> [!INDICATION]
> Dans le tétraèdre proposé, quelle paire d’atomes définit une arête ? Où se situe le centre du tétraèdre sur la hauteur issue d’un sommet ?

#### Solution

Notons $A$ un sommet, $D$ le centre de la face opposée et $O$ le centre du tétraèdre. Le barycentre des trois sommets de la face est $D$ ; celui des quatre sommets est donc sur $AD$ avec $AO=3AD/4$. Pour une arête $c$, la hauteur vaut $AD=c\sqrt{2/3}$. En plaçant P en $O$ et les S aux sommets, on prévoit

$$\begin{aligned}
r_{\mathrm{P-S}}&=\frac34 c\sqrt{\frac23},\\
r_{\mathrm{S-S}}&=c.
\end{aligned}$$

La distance la plus courte doit donc être P–S. À partir de $r_1=0{,}21\ \mathrm{nm}$, l’arête prédite vaut

$$\boxed{c=\sqrt{\frac83}\,r_1\simeq0{,}34\ \mathrm{nm}}.$$

La seconde distance caractéristique est $0{,}33\ \mathrm{nm}$. L’écart relatif, voisin de $4\,\%$, est faible pour une description locale idéalisée d’un matériau amorphe. On conclut à une **compatibilité approchée**, et non à la preuve de tétraèdres tous parfaitement réguliers.

### Q16
> [!INDICATION]
> Dessiner deux tétraèdres qui partagent un sommet, puis ajouter un troisième. Combien d’atomes de soufre nouveaux apporte chaque tétraèdre après le premier ?

> [!INDICATION]
> Pour relier le motif à $x$, utiliser un rapport atomique, par exemple Li/P. Le coefficient $x$ porte sur les unités $\mathrm{Li}_2\mathrm S$, pas sur les atomes Li pris isolément.

#### Solution

Une chaîne ouverte de $m$ tétraèdres a $m$ centres P. Le premier tétraèdre a quatre sommets propres ; chacun des $m-1$ suivants ajoute trois sommets nouveaux. On compte donc $3m+1$ atomes de soufre. Avec les nombres d’oxydation usuels de ces thiophosphates, la charge algébrique du motif, en unités de charge élémentaire, est

$$5m-2(3m+1)=-(m+2).$$

La formule neutre contient ainsi $m+2$ lithium pour $m$ phosphores. Dans le mélange, $x$ mole de $\mathrm{Li}_2\mathrm S$ apporte $2x$ moles de Li, tandis que $1-x$ mole de $\mathrm P_2\mathrm S_5$ apporte $2(1-x)$ moles de P. L’identification des rapports donne

$$\frac{x}{1-x}=\frac{m+2}{m}.$$

On en déduit $x=(m+2)/(2m+2)$, d’où :

| Assemblage | Rapport Li/P | Fraction de $\mathrm{Li}_2\mathrm S$ |
|---|---:|---:|
| $\mathrm{PS}_4^{3-}$ isolé | $3$ | **$x=3/4$** |
| $\mathrm P_2\mathrm S_7^{4-}$, deux tétraèdres | $2$ | **$x=2/3$** |
| Chaîne infinie, motif limite $\mathrm{PS}_3^-$ | $1$ | **$x=1/2$** |

La valeur $1/2$ décrit la limite de chaînes sans effet d’extrémité. Elle n’a pas à appartenir à l’intervalle expérimental annoncé.

### Q17
> [!INDICATION]
> Chercher quelle transformation de la conductivité donne une droite en fonction de la température inverse. Distinguer la pente de la droite et son ordonnée à l’origine.

#### Solution

Pour une grandeur activée thermiquement, c’est son **logarithme** qui est affine en $1/T$. À composition fixée, l’interprétation arrhénienne du graphe de conductivité consiste donc à écrire

$$\ln\!\left(\frac{\sigma}{\sigma_\mathrm{ref}}\right)=b-\frac{B}{T},$$

où l’introduction de $\sigma_\mathrm{ref}$ rend l’argument du logarithme sans dimension. En revenant à la conductivité et en posant $\sigma_0=\sigma_\mathrm{ref}e^b$, on obtient la forme à deux constantes

$$\boxed{\sigma(T)=\sigma_0 e^{-B/T}}.$$

$\sigma_0$ a l’unité d’une conductivité et $B$ celle d’une température. Par identification avec le facteur d’Arrhenius $\exp[-E_a/(RT)]$, l’énergie d’activation molaire est **$E_a=RB$**. Pour $B>0$, chauffer augmente $\sigma$. Les paramètres peuvent dépendre de $x$ ; la loi n’est demandée que dans le domaine de température étudié.

> [!PIEGE]
> La pente est $-E_a/R$ seulement pour une **ordonnée en logarithme népérien** et une **abscisse $1/T$ en $\mathrm{K^{-1}}$**. Un axe logarithmique gradué en puissances de dix ou une abscisse mise à l’échelle changent le facteur de conversion. L’ordonnée originale n’apparaît pas dans le texte extrait.

### Q18
> [!INDICATION]
> Prendre deux points éloignés sur la seule droite de composition $0{,}75$. Former un rapport de conductivités pour éliminer le préfacteur.

> [!INDICATION]
> Une unité de l’abscisse imprimée correspond à $10^{-3}\ \mathrm{K^{-1}}$, pas à $1\ \mathrm{K^{-1}}$.

#### Solution

Notons $\sigma_1$ et $\sigma_2$ les conductivités lues aux températures $T_1$ et $T_2$. La différence des logarithmes élimine $\ln\sigma_0$ et fournit directement

$$\boxed{E_a=R\,\frac{\ln(\sigma_2/\sigma_1)}{1/T_1-1/T_2}}.$$

Si $T_2>T_1$, la conductivité activée est plus élevée au point 2 : numérateur et dénominateur sont alors tous deux positifs. On peut aussi exploiter directement l’abscisse réduite $u=(1/T)/(10^{-3}\ \mathrm{K^{-1}})$. Pour une pente $m_{10}$ calculée en **décades** de conductivité par unité de $u$,

$$\frac{E_a}{\mathrm{kJ\,mol^{-1}}}\simeq-19{,}1\,m_{10}.$$

Le facteur $19{,}1$ provient de $R\ln 10$, la mise à l’échelle de l’abscisse compensant numériquement le passage des joules aux kilojoules. Si la pente $m$ est calculée en logarithme népérien, le facteur est $8{,}3$ au lieu de $19{,}1$.

**Critère de comparaison :** une chute de $1{,}57$ décade par unité de $u$ correspond à environ $30\ \mathrm{kJ\,mol^{-1}}$. Une chute plus forte implique une énergie d’activation supérieure à la référence liquide ; une chute plus faible, une énergie inférieure. La figure extraite ne fournit pas deux points exploitables pour $x=0{,}75$, donc **aucune valeur expérimentale ni aucun classement ne peut être certifié**. Le simple fait qu’un solide conduise moins bien qu’un liquide ne permet pas de conclure sur $E_a$ : le préfacteur joue aussi.

### Q19
> [!INDICATION]
> Distinguer le nombre d’ions susceptibles de transporter la charge de leur facilité de déplacement. Examiner la structure attendue de part et d’autre de $x=0{,}75$.

#### Solution

La conductivité d’un type de porteurs s’écrit $\sigma=n|q|\mu$, avec $n$ leur densité et $\mu$ leur mobilité. Davantage de lithium **total** ne signifie donc pas nécessairement davantage de conductivité.

- **En dessous de $0{,}75$**, il y a moins de Li par P ; dans le modèle structural, une part des soufres est engagée dans des ponts entre tétraèdres. Le nombre de porteurs disponibles peut être moindre, et la connectivité du réseau peut rendre leurs déplacements plus difficiles.
- **À $0{,}75$**, le verre a la stœchiométrie $\mathrm{Li}_3\mathrm{PS}_4$. Les unités $\mathrm{PS}_4^{3-}$ peuvent être isolées, avec trois ions lithium par motif, sans qu’un excès de sulfure de lithium soit nécessaire.
- **Au-dessus de $0{,}75$**, on ne peut plus déconnecter davantage ces tétraèdres. L’excès de $\mathrm{Li}_2\mathrm S$ peut former des domaines peu conducteurs plutôt qu’accroître le nombre d’ions effectivement mobiles dans le verre.

**L’optimum est compatible avec un nombre élevé de porteurs dans un réseau favorable à leur déplacement, avant l’apparition d’un excès peu conducteur.** Ce sont des explications possibles ; une mesure globale de $\sigma$ ne sépare pas la densité des porteurs de leur mobilité.

### Q20
> [!INDICATION]
> Partir de la formule neutre trouvée en Q16. Conserver P et S en formant les deux produits annoncés, puis équilibrer le lithium.

> [!INDICATION]
> Calculer ce que permettent les enthalpies de formation. Pour juger la stabilité, évaluer ensuite quelle correction entropique pourrait changer le signe du critère thermodynamique.

#### Solution

L’électrolyte à $x=0{,}75$ est représenté par $\mathrm{Li}_3\mathrm{PS}_4$. Ses quatre soufres donnent quatre unités de sulfure de lithium ; son phosphore donne une unité de phosphure. Ces produits contiennent onze Li, dont trois étaient déjà présents dans l’électrolyte. Le bilan est donc

$$\boxed{\mathrm{Li}_3\mathrm{PS}_4\mathrm{(s)}+8\,\mathrm{Li(s)}\longrightarrow4\,\mathrm{Li}_2\mathrm{S(s)}+\mathrm{Li}_3\mathrm{P(s)}}.$$

Le transfert de huit électrons est cohérent : P passe de $+\mathrm V$ à $-\mathrm{III}$, et huit atomes du métal passent de zéro à $+\mathrm I$. Par différence des enthalpies standard de formation des produits et des réactifs,

$$\begin{aligned}
\Delta_\mathrm r H^\circ&=4\Delta_\mathrm f H^\circ(\mathrm{Li}_2\mathrm S)+\Delta_\mathrm f H^\circ(\mathrm{Li}_3\mathrm P)-\Delta_\mathrm f H^\circ(\mathrm{Li}_3\mathrm{PS}_4)\\
&=-1308\ \mathrm{kJ\,mol^{-1}}.
\end{aligned}$$

La réaction est fortement exothermique. Le critère à $T$ et $p$ fixées est toutefois $\Delta_\mathrm r G$, pas $\Delta_\mathrm r H$. Pour ces phases solides prises dans leur état standard, il faudrait, afin d’avoir $\Delta_\mathrm r G^\circ\geq0$ à 298 K,

$$\Delta_\mathrm r S^\circ\leq\frac{\Delta_\mathrm r H^\circ}{298\ \mathrm K}\simeq-4{,}4\times10^3\ \mathrm{J\,K^{-1}\,mol^{-1}}.$$

Une telle perte d’entropie est très peu plausible pour une réaction ne mettant en jeu que des solides. **La décomposition en sulfure et phosphure de lithium est donc très vraisemblablement favorisée : l’électrolyte n’est pas thermodynamiquement stable au contact du lithium.** Les entropies non fournies interdisent de donner une valeur exacte de $\Delta_\mathrm r G^\circ$. Par ailleurs, ce bilan ne donne pas la vitesse de dégradation ; une couche interfaciale de produits pourrait la ralentir.

## Bilan

- **Choisir la bonne base de calcul.** Une mole de $\mathrm S_8$, une mole d’atomes S et un gramme de soufre ne portent pas la même charge. Écrire la base avant les calculs sécurise aussi bien la tension que la capacité et le bilan cinétique.
- **Lire une courbe par la grandeur portée en abscisse.** Ici, la fin du tracé donne la capacité ; la transition donne la longueur d’une chaîne. En spectroscopie, le maximum de concentration d’un intermédiaire teste le modèle, mais la seule position de sa bande ne donne pas sa concentration.
- **Séparer production, transport et perte.** En recharge, le courant produit des espèces oxydées tandis qu’une réaction locale les détruit. Comparer les deux taux à la concentration cible mène directement au seuil $f=1$.
- **Distinguer les critères de choix d’un matériau.** Une bonne conductivité, une faible barrière de transport et une bonne stabilité chimique ne sont pas synonymes. Chacune exige un test différent : mesure de $\sigma$, pente d’Arrhenius ou bilan de réaction à l’interface.
