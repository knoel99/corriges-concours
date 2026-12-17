# Mines-Ponts PSI — Chimie 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Pourquoi une électrode de soufre, capable de stocker beaucoup de charge par gramme, ne restitue-t-elle pas toute cette charge cycle après cycle ? Les 20 questions de cette épreuve de 1 h 30 suivent le soufre depuis le cristal initial jusqu'aux intermédiaires dissous, puis examinent un moyen de les empêcher de circuler.

Quatre repères pour organiser le travail, sans changer la numérotation du sujet :

- **Q1–Q5, bilan idéal** : structure électronique, masse d'une maille, thermodynamique d'une pile, charge et volume des matériaux actifs. Prévoir environ 20 minutes.
- **Q6–Q10, première décharge** : relier une abscisse électrochimique à une stœchiométrie, puis à un signal optique. Prévoir 20 minutes.
- **Q11–Q14, recharge** : distinguer un courant utile d'un cycle parasite, puis traduire cette concurrence par un bilan cinétique. Réserver 25 minutes à cette partie plus délicate.
- **Q15–Q20, électrolyte solide** : géométrie, partage de sommets, transport activé et stabilité d'une interface. Garder environ 20 minutes, puis 5 minutes pour vérifier les bilans et les unités.

Sans calculatrice, les ordres de grandeur suffisent pour les comparaisons. Q1, Q4, Q9, Q16 et le bilan chimique de Q20 peuvent être abordés sans lecture de figure. Pour les graphiques dont le tracé a disparu du texte fourni, on indiquera **ce qu'il faut lire** et **ce qu'on peut conclure sans cette lecture**.

## Soufre et décharge théorique

Le choix qui simplifie les cinq premières questions est de compter les atomes de soufre. Une molécule du cristal en contient plusieurs, mais la quantité d'électricité et les données thermodynamiques se rapportent facilement à **une mole d'atomes**.

### Q1
> [!INDICATION]
> Remplir les sous-couches jusqu'à placer les 16 électrons. Examiner ensuite combien de places restent libres dans la couche de valence.

#### Solution

Le remplissage suit ici l'ordre $1s$, $2s$, $2p$, $3s$, $3p$. Après le cœur de néon, il reste six électrons à placer sur la couche de nombre quantique principal 3 :

$$\boxed{\mathrm S:\ 1s^2\,2s^2\,2p^6\,3s^2\,3p^4}$$

Il manque deux électrons pour obtenir $3p^6$. L'atome peut donc former **l'anion sulfure $\mathrm S^{2-}$**, qui possède 18 électrons. Cette réduction de deux unités de charge est aussi celle qui fixe la capacité théorique de la batterie.

### Q2
> [!INDICATION]
> Calculer la masse d'une maille par deux voies : d'une part avec son volume, d'autre part en comptant ses molécules.

> [!INDICATION]
> Choisir le centimètre avant de calculer le volume : la conversion de longueur intervient trois fois.

#### Solution

La maille est un parallélépipède rectangle. Comme $1\ \mathrm{nm}=10^{-7}\ \mathrm{cm}$, on obtient :

$$V_{\rm maille}=1{,}0\times1{,}3\times2{,}4\times10^{-21}\ \mathrm{cm^3}.$$

La masse correspondante est environ $6{,}55\times10^{-21}\ \mathrm g$. Une molécule $\mathrm S_k$ a pour masse $kM(\mathrm S)/N_A$ et il y a **16 molécules** dans cette masse de cristal. Ainsi :

$$
\begin{aligned}
k&=\frac{\rho V_{\rm maille}N_A}{16M(\mathrm S)}\\
&\simeq\frac{6{,}55\times10^{-21}\times6{,}0\times10^{23}}{16\times32}\\
&\simeq7{,}7.
\end{aligned}
$$

Le nombre d'atomes par molécule est entier ; la précision de la masse volumique et des dimensions conduit à **$\mathrm S_8$**, soit **128 atomes par maille**.

### Q3
> [!INDICATION]
> Identifier le produit solide de décharge. Écrire le bilan pour une mole de ce produit, puis compter les électrons qui ont circulé entre les électrodes.

> [!INDICATION]
> La tension réversible donne accès au travail électrique maximal. Quelle fonction thermodynamique mesure ce travail à température et pression fixées ?

#### Solution

À l'électrode de lithium, deux atomes de lithium fournissent deux ions $\mathrm{Li}^+$ et deux électrons. À l'autre électrode, un atome de soufre capte les deux électrons et donne un sulfure qui s'associe aux ions lithium. Le bilan est :

$$2\,\mathrm{Li(s)}+\tfrac18\,\mathrm{S_8(s)}\longrightarrow\mathrm{Li_2S(s)}.$$

Les éléments dans leur état standard ont une enthalpie standard de formation nulle. On obtient donc directement $\Delta_{\mathrm r}H^\circ=-441\ \mathrm{kJ\,mol^{-1}}$. En revanche, **les entropies standard des éléments ne sont pas nulles**. En prenant la donnée $\mathrm{S(s)}$ pour une mole d'atomes :

$$
\begin{aligned}
\Delta_{\mathrm r}S^\circ&=S_m^\circ(\mathrm{Li_2S})-2S_m^\circ(\mathrm{Li})-S_m^\circ(\mathrm S)\\
&=-27{,}3\ \mathrm{J\,mol^{-1}\,K^{-1}}.
\end{aligned}
$$

Le terme $T\Delta_{\mathrm r}S^\circ$ vaut environ $-8{,}1\ \mathrm{kJ\,mol^{-1}}$. On en déduit :

$$
\begin{aligned}
\Delta_{\mathrm r}G^\circ&=\Delta_{\mathrm r}H^\circ-T\Delta_{\mathrm r}S^\circ\\
&\simeq-432{,}9\ \mathrm{kJ\,mol^{-1}}.
\end{aligned}
$$

Pour une mole de réaction **telle qu'écrite**, la charge transférée est $2F$. La relation $\Delta_{\mathrm r}G^\circ=-2FU^\circ$ donne :

$$\boxed{U^\circ\simeq2{,}24\ \mathrm V}$$

La batterie lithium-soufre fournit moins d'énergie **par coulomb** que la batterie Li-ion à $3{,}6\ \mathrm V$. Reste à savoir combien de coulombs elle peut fournir **par gramme**.

> [!METHODE]
> Si l'on écrit le bilan avec une molécule entière de $\mathrm S_8$, l'énergie de réaction et le nombre d'électrons sont tous deux multipliés par huit. La tension, qui est leur quotient au facteur $F$ près, ne change pas.

### Q4
> [!INDICATION]
> Partir de la charge associée à une mole de soufre. Choisir ensuite la masse au dénominateur et convertir les coulombs en ampères-heures.

#### Solution

La comparaison demandée porte sur le **matériau actif de cathode**. Il ne faut donc inclure dans le dénominateur ni le lithium de l'électrode opposée ni la masse de $\mathrm{Li_2S}$ après décharge.

Les $32\ \mathrm g$ d'une mole de soufre échangent $2F$ coulombs. Comme $1\ \mathrm{Ah}=3600\ \mathrm C$ :

$$
\begin{aligned}
q_{\mathrm{th}}&=\frac{2F}{3600M(\mathrm S)}\\
&\simeq \frac{193\,000}{3600\times32}\ \mathrm{Ah\,g^{-1}}\\
&\simeq1{,}68\ \mathrm{Ah\,g^{-1}}.
\end{aligned}
$$

La référence Li-ion est $0{,}300\ \mathrm{Ah\,g^{-1}}$. **Le soufre offre environ 5,6 fois cette capacité massique théorique.** C'est ce gain qui peut compenser une tension de décharge plus faible. Il ne faut pas en déduire le même gain pour une batterie entière, qui inclut aussi l'électrolyte, le carbone et les autres constituants.

### Q5
> [!INDICATION]
> Faire un inventaire des phases présentes aux deux extrémités de la décharge. La masse se conserve, mais les masses volumiques changent.

#### Solution

Pour la même quantité de soufre qu'en Q3–Q4, l'état chargé contient $32\ \mathrm g$ de soufre **et** $14\ \mathrm g$ de lithium. À l'état totalement déchargé, ces deux solides ont fait place à $46\ \mathrm g$ de sulfure de lithium.

| État ou phase | Volume pour la quantité choisie |
|---|---:|
| Soufre initial | $32/2{,}1\simeq15{,}2\ \mathrm{cm^3}$ |
| Lithium initial | $14/0{,}53\simeq26{,}4\ \mathrm{cm^3}$ |
| $\mathrm{Li_2S}$ final | $46/1{,}7\simeq27{,}1\ \mathrm{cm^3}$ |

En prenant l'état chargé pour référence et en gardant les valeurs non arrondies dans le quotient :

$$\boxed{\frac{\Delta V}{V_{\mathrm{chargé}}}=\frac{46/1{,}7}{32/2{,}1+14/0{,}53}-1\simeq-0{,}35}$$

Les phases actives subissent donc une **contraction totale d'environ 35 %**. À l'électrode positive seule, c'est l'inverse : le sulfure occupe environ $1{,}78$ fois le volume initial du soufre. Cette redistribution du volume à chaque cycle peut fissurer un matériau ou interrompre son contact avec le carbone conducteur.

> [!PIEGE]
> Comparer seulement le soufre à $\mathrm{Li_2S}$ répond à une question locale sur l'électrode positive. Ce n'est pas le volume **total** demandé.

## Première décharge et espèces dissoutes

L'abscisse de la courbe de tension compte des électrons **cumulés** depuis le début de la décharge. Le spectrophotomètre, lui, mesure quelles espèces sont présentes **à l'instant** de la mesure. La stœchiométrie permet de passer de l'une à l'autre.

### Q6
> [!INDICATION]
> Sur le graphique original, chercher l'abscisse du dernier point de la décharge, et non la tension du dernier plateau. Comparer cette abscisse au nombre d'électrons de la réduction complète.

#### Solution

Notons $\nu$ le rapport entre la quantité d'électrons échangés et la quantité initiale d'atomes de soufre. La capacité massique est proportionnelle à $\nu$, puisque :

$$q(\nu)=\frac{\nu F}{3600 M(\mathrm S)}.$$

Si $\nu_f$ désigne l'abscisse terminale, le quotient par la capacité théorique élimine toutes les constantes :

$$\boxed{\eta=\frac{\nu_f}{2}}$$

**Pour une fin de décharge à $1{,}5$ électron par atome, on récupère les trois quarts de la capacité**, soit environ $1{,}26\ \mathrm{Ah\,g^{-1}}$ de soufre. Dans le texte fourni, $1{,}5$ est la dernière graduation lisible ; le tracé ne permet pas de vérifier que l'extrémité est bien à cette abscisse.

### Q7
> [!INDICATION]
> Au changement de plateau, tout le soufre du modèle est sous une même forme. Combien d'électrons porte un ion de cette forme, en excès par rapport aux atomes neutres ?

> [!INDICATION]
> Pour le second plateau, conserver séparément les atomes et la charge. Ne pas imposer l'égalité des nombres d'ions sulfure et disulfure.

#### Solution

Former une mole de $\mathrm S_p^{2-}$ à partir du soufre neutre exige deux moles d'électrons pour $p$ moles d'atomes. Par conséquent :

$$p=\frac{2}{\nu_1},$$

où $\nu_1$ est l'abscisse de la rupture entre plateaux. L'espèce dont l'accumulation est testée en Q10 absorbe à 425 nm : le tableau l'identifie à **$\mathrm S_4^{2-}$**. C'est l'intermédiaire du modèle, correspondant à une rupture à $\nu_1=0{,}5$ ; cette rupture n'est pas directement visible dans l'extraction.

Une molécule dissoute de soufre donne deux ions tétrasulfure. Pour équilibrer la charge, il faut quatre électrons :

$$\boxed{\mathrm S_8^0+4e^-\longrightarrow 2\,\mathrm S_4^{2-}}$$

Pour le plateau suivant, la conversion d'un tétrasulfure en disulfures seulement consommerait deux électrons ; sa conversion en sulfures seulement en consommerait six :

$$
\begin{aligned}
\mathrm S_4^{2-}+2e^-&\longrightarrow2\,\mathrm S_2^{2-},\\
\mathrm S_4^{2-}+6e^-&\longrightarrow4\,\mathrm S^{2-}.
\end{aligned}
$$

La pondération de ces deux bilans dépend de $\nu_f$. Pour la déterminer, notons $u$ et $v$ les nombres respectifs de sulfures et de disulfures obtenus par tétrasulfure. La conservation des quatre atomes et la charge finale acquise **depuis le soufre neutre** imposent :

$$
\begin{aligned}
u+2v&=4,\\
2(u+v)&=4\nu_f.
\end{aligned}
$$

Si $\nu_f=1{,}5$, on obtient $u=2$ et $v=1$. Il reste à apporter $4(\nu_f-\nu_1)=4$ électrons au deuxième plateau :

$$\boxed{\mathrm S_4^{2-}+4e^-\longrightarrow2\,\mathrm S^{2-}+\mathrm S_2^{2-}}$$

> [!METHODE]
> La dernière abscisse donne la charge **totale**. Pour équilibrer une réaction qui ne se produit qu'au deuxième plateau, utiliser la **différence** entre les abscisses finale et intermédiaire.

### Q8
> [!INDICATION]
> Prévoir trois éléments : des spectres de référence, un repérage de la charge débitée, et une mesure optique qui perturbe le moins possible l'électrolyte.

> [!INDICATION]
> À une longueur d'onde donnée, plusieurs espèces peuvent absorber. Quelle est alors la forme de la loi de Beer-Lambert ?

#### Solution

1. **Étalonner.** Utiliser le même solvant, le même électrolyte et une épaisseur optique $\ell$ connue. Enregistrer un blanc sans soufre, puis les spectres d'étalons de concentrations connues, dans la mesure où les espèces peuvent être préparées et stabilisées. On détermine les coefficients $\varepsilon_i(\lambda)$, et pas seulement la position des maxima.
2. **Suivre la décharge.** Employer une cellule permettant d'observer l'électrolyte entre les électrodes sans intercepter un solide opaque. Enregistrer un spectre à intervalles de charge connus ; à courant constant, un intervalle de temps suffit à repérer la charge débitée. À défaut, prélever de petits échantillons, les analyser rapidement dans les mêmes conditions et tenir compte d'une éventuelle dilution.
3. **Calculer les concentrations.** Après soustraction du blanc, la loi additive s'écrit :
   
   $$A(\lambda_j)=\ell\sum_i\varepsilon_i(\lambda_j)c_i.$$

   Utiliser les longueurs d'onde du tableau, ou le spectre entier. Si neuf concentrations sont inconnues, il faut au moins neuf informations **indépendantes** : deux spectres indiscernables ne permettent pas de séparer les deux espèces correspondantes.

Les maxima à 425 et 435 nm, par exemple, ne sont séparés que de 10 nm. Diviser directement l'absorbance à 425 nm par le coefficient du seul tétrasulfure serait injustifié si le pentasulfure y absorbe aussi. Des équilibres entre chaînes peuvent compliquer l'étalonnage, une suspension solide peut diffuser la lumière et la méthode ne comptabilise pas le soufre précipité. **Il s'agit d'un dosage des espèces dissoutes, dépendant de la qualité des étalons.**

### Q9
> [!INDICATION]
> Tracer le squelette à quatre atomes sans ramification. Répartir les électrons restant après formation des liaisons, puis calculer les charges formelles aux extrémités.

#### Solution

Les quatre atomes apportent 24 électrons de valence. La charge doublement négative en apporte deux de plus, soit 13 doublets. Trois doublets sont engagés dans les trois liaisons simples de la chaîne. Les dix autres se répartissent pour compléter les octets :

$$\boxed{{}^{-}\mathrm S{-}\mathrm S{-}\mathrm S{-}\mathrm S^{-}}$$

- À chaque extrémité : trois doublets libres et une liaison. Le soufre se voit attribuer sept électrons dans le calcul de charge formelle, soit une charge $-1$.
- À l'intérieur : deux doublets libres et deux liaisons. Les six électrons attribués donnent une charge formelle nulle.

« Linéaire » décrit ici **l'enchaînement non ramifié**. Le schéma de Lewis n'impose pas des angles de liaison de $180^\circ$.

### Q10
> [!INDICATION]
> Suivre un ion tétrasulfure : à quel plateau peut-il apparaître, puis à quel plateau peut-il disparaître ? En déduire où chercher un extremum.

> [!INDICATION]
> Avant de proposer un pourcentage, préciser quelle capacité correspond à 100 % de décharge.

#### Solution

Dans le modèle simplifié, le tétrasulfure est absent au départ, se forme à partir du soufre neutre, puis est réduit en ions plus courts. Si l'absorption à 425 nm lui est attribuable et si le volume observé reste représentatif, on attend :

| Moment | Évolution attendue de la contribution de $\mathrm S_4^{2-}$ à l'absorbance |
|---|---|
| Premier plateau | Croissance |
| Transition entre les plateaux | Maximum |
| Deuxième plateau | Décroissance, puis disparition si la conversion est complète |

La prédiction porte aussi sur la **position** du maximum. Si 100 % est la capacité de la première décharge mesurée, la fraction correspondante est $\nu_1/\nu_f$. Avec les abscisses $0{,}5$ et $1{,}5$, elle vaut environ **33 %**. Si l'on compte en pourcentage de la capacité théorique à deux électrons, la même transition est à **25 %**.

Une croissance puis une décroissance avec un maximum proche de la transition soutiendraient l'identification d'un intermédiaire ; elles ne démontreraient pas qu'il est le **seul** polysulfure présent. Un maximum très décalé, une absorption persistante ou une évolution sur plusieurs plateaux inciteraient à examiner les conversions simultanées et les recouvrements de bandes. **Les axes seuls subsistent dans le texte fourni : on dispose du test de cohérence, mais pas de son verdict expérimental.**

## Recharge et navette des polysulfures

Une batterie en recharge effectue la réaction utile en sens inverse de la décharge. Mais une espèce dissoute peut aussi aller chercher des électrons directement au contact du lithium. Les deux transformations ne correspondent pas au même trajet des électrons.

### Q11
> [!INDICATION]
> Commencer le schéma par la réaction utile : durant la recharge, de quel côté faut-il extraire des électrons et de quel côté faut-il en apporter ?

> [!INDICATION]
> Ajouter ensuite deux flèches de matière de sens opposés dans l'électrolyte. Équilibrer les réactions en conservant le nombre d'atomes de soufre, pas le nombre de chaînes.

#### Solution

L'électrode positive de soufre est le siège de l'oxydation en recharge ; elle joue alors le rôle d'anode au sens réactionnel. L'électrode négative de lithium est le siège de la réduction utile. Le chargeur impose ces transformations :

```text
Soufre (+) : oxydation                 Lithium (−) : dépôt métallique

                   Dans l'électrolyte
           longs S_L²⁻  ───────────────────→
           courts S_c²⁻ ←───────────────────
           Li⁺ utile    ───────────────────→

                   Dans le circuit externe
Soufre ── e⁻ → borne (+) du chargeur
               borne (−) du chargeur ── e⁻ → lithium
```

Pour la **charge utile**, le bilan à l'électrode positive, écrit depuis le sulfure simple, et le dépôt à l'électrode négative sont :

$$
\begin{aligned}
\mathrm{Li_2S(s)}&\longrightarrow\tfrac18\,\mathrm{S_8(s)}+2\,\mathrm{Li}^++2e^-,\\
\mathrm{Li}^++e^-&\longrightarrow\mathrm{Li(s)}.
\end{aligned}
$$

Pour la **navette**, prenons deux longueurs de chaîne représentatives $L>c$. Du côté lithium, le métal s'oxyde **localement** au contact des longs : les électrons libérés réduisent ces derniers en courts. Le bilan chimique local est :

$$c\,\mathrm S_L^{2-}+2(L-c)\,\mathrm{Li(s)}\longrightarrow L\,\mathrm S_c^{2-}+2(L-c)\,\mathrm{Li}^+.$$

Les courts repartent vers l'électrode positive où le chargeur permet leur oxydation :

$$L\,\mathrm S_c^{2-}\longrightarrow c\,\mathrm S_L^{2-}+2(L-c)e^-.$$

Les polysulfures ont fait un aller-retour et retrouvé leur forme initiale. Du lithium a été consommé ; la charge passée dans le circuit peut servir simplement à le redéposer. **Un courant peut ainsi circuler sans augmentation correspondante de la charge stockée.** D'où une baisse du rendement coulombique, une recharge allongée et, si la navette est assez intense, l'impossibilité de finir la charge.

> [!PIEGE]
> À l'électrode de lithium coexistent un dépôt électrochimique utile et une attaque chimique parasite du métal. Ne pas inverser la flèche des électrons du chargeur pour représenter cette attaque locale.

### Q12
> [!INDICATION]
> Séparer le bilan en un terme de production imposé par le courant et un terme de disparition. Pour le premier, raisonner d'abord en charge **totale** nécessaire au plateau pertinent.

> [!INDICATION]
> Imaginer une batterie sans navette. Quelle fraction du stock de soufre serait convertie pendant le passage de la charge $I\,dt$ ?

#### Solution

Notons $C=[\mathrm S_8^0]$ la concentration représentant le stock d'espèces longues dans le modèle, et $C_T$ la concentration maximale si tout le soufre était sous cette forme. Appelons $Q_1$ la charge qu'il faudrait, **sans navette**, pour passer de $C=0$ à $C=C_T$.

1. **Production.** Dans le sens de la recharge, le plateau 2 ramène les espèces courtes vers $\mathrm S_4^{2-}$. C'est seulement au plateau 1 que le modèle fait apparaître $\mathrm S_8^0$ par la réaction inverse de Q7. La fraction produite pendant $dt$ serait $I\,dt/Q_1$. La vitesse de production en concentration est donc $C_T I/Q_1$.
2. **Disparition.** L'ordre un donne une vitesse de perte $k_s C$. Dans le bilan en concentration, $k_s$ est la constante effective en temps inverse : si la cinétique est d'abord exprimée par unité de surface, le passage au bilan volumique incorpore le rapport surface/volume.

Posons $a=C_Tq_1/Q_1$. Le bilan demandé est alors :

$$\boxed{\frac{d[\mathrm S_8^0]}{dt}=\frac{aI}{q_1}-k_s[\mathrm S_8^0]}$$

**Dimension de $a$.** Il faut préciser à quelle quantité de soufre la capacité spécifique $q_1$ est rapportée. Soient $V$ le volume d'électrolyte et $N_{\mathrm S}$ le nombre d'atomes de soufre ; on a $C_T=N_{\mathrm S}/(8N_A V)$.

| Convention pour $q_1$ | Charge totale $Q_1$ | Constante $a$ et unité possible |
|---|---|---|
| Charge en C par atome compté | $N_{\mathrm S}q_1$ | $1/(8N_A V)$, en $\mathrm{mol\,L^{-1}}$ pour un comptage sans dimension |
| Charge en $\mathrm{C\,mol^{-1}}$ d'atomes S | $n_{\mathrm S}q_1$ | $1/(8V)$, en $\mathrm{L^{-1}}$ |
| Capacité en $\mathrm{C\,g^{-1}}$ de S, convention massique de Q4 | $m_{\mathrm S}q_1$ | $1/[8M(\mathrm S)V]$, en $\mathrm{mol\,L^{-1}\,g^{-1}}$ |

Le sens physique ne dépend pas de cette convention. **Vérification par la loi de Faraday :** le plateau 1 produit une mole de $\mathrm S_8^0$ pour quatre moles d'électrons transférés. Le terme $aI/q_1$ doit donc être égal à $I/(4FV)$. Utiliser la capacité des **deux** plateaux introduirait un nombre d'électrons incorrect.

> [!METHODE]
> L'abscisse en « électrons par atome » est un rapport de nombres. Pour en faire une charge par atome, la multiplier par la charge élémentaire ; pour une charge par mole d'atomes, par $F$. Si le temps est en secondes et le courant en ampères, convertir les Ah en C.

### Q13
> [!INDICATION]
> Chercher la concentration pour laquelle les deux termes du bilan se compensent. L'écart entre la concentration et cette valeur vérifie une équation homogène.

#### Solution

Notons $j_0=aI/q_1$ la vitesse constante de production. Le paramètre du sujet est le rapport entre la vitesse de disparition qui régnerait à pleine charge et $j_0$ :

$$f=\frac{k_s C_T}{j_0}.$$

Pour $k_s>0$, le bilan se réécrit $dC/dt=-k_s(C-C_\infty)$, où $C_\infty=j_0/k_s$. L'écart à $C_\infty$ est multiplié par $e^{-k_s t}$ entre les instants 0 et $t$. Avec $C(0)=0$ :

$$
\begin{aligned}
C(t)&=C_\infty\big(1-e^{-k_s t}\big),\\
C_\infty&=\frac{C_T}{f}.
\end{aligned}
$$

D'où l'expression sur le plateau de recharge :

$$\boxed{[\mathrm S_8^0](t)=\frac{[\mathrm S_8^0]_T}{f}\big(1-e^{-k_s t}\big)}$$

Pour $0<f<1$, l'asymptote mathématique serait **au-dessus** de $C_T$. Le modèle de ce plateau cesse donc de s'appliquer avant l'asymptote, à l'instant où tout le soufre disponible a été converti. En posant $C(t_{\rm fin})=C_T$, on trouve :

$$t_{\rm fin}=-\frac{\ln(1-f)}{k_s}.$$

Pour $k_s=0$, on revient directement au bilan $dC/dt=j_0$ : la montée est alors linéaire et le plateau dure $Q_1/I$.

### Q14
> [!INDICATION]
> Comparer la concentration stationnaire à la concentration nécessaire pour que tout le soufre soit sous forme longue.

#### Solution

Si $f>1$, la concentration maximale approchée à courant constant est :

$$C_\infty=\frac{C_T}{f}<C_T.$$

À $C_\infty$, toute production supplémentaire d'espèces longues est compensée par leur réduction parasite au lithium. **Attendre davantage ne suffit donc pas pour atteindre l'état complètement chargé.** À la frontière $f=1$, la concentration cible coïncide avec l'asymptote mais n'est atteinte en aucun temps fini.

> [!METHODE]
> On peut décider de l'accessibilité de la pleine charge sans intégrer : à $C_T$, le bilan donnerait $dC/dt=j_0(1-f)$. Si ce terme est négatif, le système parti de zéro a déjà rencontré un équilibre avant d'atteindre la cible.

## Électrolytes solides

L'électrolyte étudié doit immobiliser les espèces soufrées tout en laissant passer les ions $\mathrm{Li}^+$. Trois questions distinctes se posent : quelle est sa structure locale, à quelle vitesse les ions s'y déplacent-ils et le solide reste-t-il intact au contact du lithium ?

### Q15
> [!INDICATION]
> Dans le tétraèdre proposé, attribuer une distance au couple centre–sommet et l'autre à deux sommets. Situer le centre sur la hauteur avant d'utiliser la formule de l'énoncé.

#### Solution

La petite distance, $r_1=0{,}21\ \mathrm{nm}$, correspond à un contact P–S ; elle est aussi de l'ordre des longueurs P–S indiquées pour $\mathrm{P_4S_{10}}$. Si les quatre S entourent un P central, deux S voisins du même tétraèdre sont distants d'une arête $c$.

Sur une hauteur d'un tétraèdre régulier, le centre de gravité est à $3h/4$ du sommet : les trois autres sommets sont dans le plan de base. Avec $h=c\sqrt{2/3}$, on obtient :

$$\frac{r_{\mathrm{P-S}}}{c}=\sqrt{\frac38}.$$

L'identification $r_{\mathrm{P-S}}=r_1$ prévoit donc :

$$\boxed{r_{\mathrm{S-S}}=\sqrt{\tfrac83}\,r_1\simeq0{,}34\ \mathrm{nm}}$$

On mesure $0{,}33\ \mathrm{nm}$, soit un écart de l'ordre de 4 %. **L'accord est satisfaisant pour une géométrie locale approchée dans un verre.** Il n'établit ni une régularité géométrique exacte ni l'existence d'un cristal périodique.

### Q16
> [!INDICATION]
> Assembler mentalement deux tétraèdres par un sommet : combien de soufres distincts le deuxième ajoute-t-il ? Généraliser à une chaîne ouverte.

> [!INDICATION]
> Comparer le rapport Li/P exigé par la neutralité de la chaîne au même rapport calculé dans le mélange initial.

#### Solution

Pour $n$ tétraèdres, il y a $4n$ sommets avant mise en commun. Chacune des $n-1$ jonctions fait compter deux fois **un** soufre ; le nombre réel d'atomes de soufre est donc :

$$N_{\mathrm S}=4n-(n-1)=3n+1.$$

Avec du phosphore au degré $+\mathrm V$ et du soufre au degré $-\mathrm{II}$, la charge de la chaîne, en unités élémentaires, vaut $5n-2(3n+1)=-(n+2)$. Il faut $n+2$ ions lithium. Le rapport Li/P recherché est $(n+2)/n$.

Le mélange de départ contient, sur une même base de quantité, $2x$ atomes de lithium pour $2(1-x)$ atomes de phosphore. On en déduit :

$$
\begin{aligned}
\frac{x}{1-x}&=\frac{n+2}{n},\\
x&=\frac{n+2}{2n+2}.
\end{aligned}
$$

- **Unité isolée, $n=1$ : $x=3/4$.** L'anion est $\mathrm{PS_4^{3-}}$, le solide $\mathrm{Li_3PS_4}$.
- **Paire, $n=2$ : $x=2/3$.** L'anion est $\mathrm{P_2S_7^{4-}}$, le solide $\mathrm{Li_4P_2S_7}$.
- **Chaîne infinie : $x\to1/2$.** Les extrémités deviennent négligeables et le motif neutre est $\mathrm{LiPS_3}$. Cette limite ne fait pas partie de l'intervalle $0{,}6<x<0{,}8$.

### Q17
> [!INDICATION]
> Pour relier une droite à une loi d'Arrhenius, identifier d'abord la grandeur prise en logarithme et la variable qui joue le rôle d'abscisse.

#### Solution

À composition fixée, dans le tracé d'Arrhenius usuel, une droite d'ordonnée $\ln(\sigma/\sigma_{\rm ref})$ et d'abscisse $1/T$ se décrit par :

$$\ln\!\left(\frac{\sigma}{\sigma_{\rm ref}}\right)=b-\frac{B}{T}.$$

La conductivité de référence sert à écrire le logarithme d'un rapport sans dimension. En revenant à la conductivité, et en posant $\sigma_0=\sigma_{\rm ref}e^b$, il reste deux constantes :

$$\boxed{\sigma(T)=\sigma_0\exp\!\left(-\frac{B}{T}\right)}$$

$\sigma_0$ a l'unité d'une conductivité ; $B$ a l'unité d'une température. L'analogie avec un facteur d'Arrhenius $\exp[-E_a/(RT)]$ donne **$E_a=RB$**, en $\mathrm{J\,mol^{-1}}$. Pour une barrière positive, la conductivité augmente lorsque la température augmente ; la droite en $1/T$ a donc une pente négative.

Deux précautions de lecture importent ici. Un axe décimal fournit une pente en $\log_{10}$, qu'il faut multiplier par $\ln 10$ pour revenir au logarithme naturel. En outre, l'ordonnée a disparu de l'extraction : si le graphique original représente le **produit** $\sigma T$ en échelle logarithmique, la même démarche donne $\sigma T=Ae^{-B/T}$, donc un préfacteur $A/T$ dans la loi de $\sigma$. C'est la légende de l'axe, non la seule abscisse $1/T$, qui distingue ces conventions.

### Q18
> [!INDICATION]
> Prendre deux points assez éloignés sur la seule droite $x=0{,}75$. Faire le quotient des conductivités pour éliminer le préfacteur.

> [!INDICATION]
> Une variation d'une unité sur l'axe horizontal imprimé n'est pas une variation de $1\ \mathrm{K^{-1}}$.

#### Solution

Pour une loi d'Arrhenius de la conductivité, les deux points doivent vérifier :

$$\ln\!\left(\frac{\sigma_2}{\sigma_1}\right)=-\frac{E_a}{R}\left(\frac1{T_2}-\frac1{T_1}\right).$$

Il n'est donc pas nécessaire de connaître $\sigma_0$. En notant $X=(1/T)/(10^{-3}\ \mathrm{K^{-1}})$ l'abscisse figurant dans le texte et $m_{\ln}$ la pente de l'ordonnée logarithmique naturelle par rapport à $X$ :

$$
\begin{aligned}
E_a&=-R(10^3\ \mathrm K)\,m_{\ln},\\
\frac{E_a}{\mathrm{kJ\,mol^{-1}}}&=-8{,}3\,m_{\ln}.
\end{aligned}
$$

Pour une pente décimale $m_{10}$, remplacer $m_{\ln}$ par $(\ln 10)m_{10}$. Si la grandeur représentée est $\sigma T$, prendre le rapport de ces produits pour calculer la pente.

**Comparaison exploitable :** une barrière de $30\ \mathrm{kJ\,mol^{-1}}$ correspond à un module de pente d'environ $3{,}6$ en logarithme naturel, ou $1{,}6$ en logarithme décimal, sur l'axe $X$. Une pente de plus grand module indiquerait une barrière plus élevée. **La droite et ses ordonnées ne sont pas disponibles dans l'extrait : on ne peut pas attribuer une énergie numérique à $x=0{,}75$.**

> [!PIEGE]
> Une conductivité plus faible que celle d'un liquide ne prouve pas que l'énergie d'activation est plus élevée : la conductivité dépend aussi du préfacteur. Il faut une pente, et non une mesure à une seule température.

### Q19
> [!INDICATION]
> Raisonner séparément de part et d'autre de $x=0{,}75$. Demander d'abord si l'on peut encore casser un pont entre tétraèdres, puis sous quelle forme peut se trouver le lithium supplémentaire.

#### Solution

La conductivité ionique dépend à la fois de la concentration des ions **mobiles** et de leur mobilité. À champ électrique donné, davantage de porteurs, ou des porteurs qui dérivent plus vite, donnent un courant plus grand.

- **En dessous de $0{,}75$**, ajouter $\mathrm{Li_2S}$ accroît le nombre d'ions lithium par atome de phosphore. La proportion de sommets partagés décroît. Une structure moins connectée peut également faciliter certains déplacements des ions.
- **À $0{,}75$**, la stœchiométrie permet trois lithium par unité $\mathrm{PS_4^{3-}}$ isolée. Il n'est plus nécessaire de partager de sommet.
- **Au-dessus de $0{,}75$**, l'argument de déconnexion ne peut plus jouer. Du $\mathrm{Li_2S}$ en excès peut se trouver dans des environnements ou des domaines peu conducteurs. Augmenter la teneur totale en lithium n'augmente donc pas nécessairement le nombre de porteurs efficaces.

**L'optimum est compatible avec un compromis entre concentration et mobilité des porteurs.** La composition permet cette interprétation, mais ne suffit pas à démontrer une séparation de phases ou à calculer la mobilité.

### Q20
> [!INDICATION]
> Utiliser la formule de l'électrolyte obtenue en Q16. Conserver d'abord P et S pour fixer les quantités de produits, puis équilibrer le lithium métallique.

> [!INDICATION]
> Calculer la grandeur thermodynamique accessible avec la table. Pour juger de la stabilité, estimer ensuite la taille du terme manquant qu'il faudrait pour changer le signe de l'énergie libre de réaction.

#### Solution

Un phosphore impose une unité de $\mathrm{Li_3P}$ ; quatre soufres imposent quatre unités de $\mathrm{Li_2S}$. Les produits contiennent donc onze lithium, dont trois déjà présents dans l'électrolyte. La réaction interfaciale envisagée est :

$$\boxed{\mathrm{Li_3PS_4(s)}+8\,\mathrm{Li(s)}\longrightarrow\mathrm{Li_3P(s)}+4\,\mathrm{Li_2S(s)}}$$

Le bilan électronique est cohérent : le phosphore passe de $+\mathrm V$ à $-\mathrm{III}$, soit un gain de huit électrons fournis par huit atomes de lithium. Par additivité des enthalpies de formation :

$$
\begin{aligned}
\Delta_{\mathrm r}H^\circ&=\Delta_{\mathrm f}H^\circ(\mathrm{Li_3P})+4\Delta_{\mathrm f}H^\circ(\mathrm{Li_2S})-\Delta_{\mathrm f}H^\circ(\mathrm{Li_3PS_4})\\
&=-1\,308\ \mathrm{kJ\,mol^{-1}}.
\end{aligned}
$$

C'est **$\Delta_{\mathrm r}G^\circ$**, et non $\Delta_{\mathrm r}H^\circ$ seul, qui juge du sens thermodynamiquement favorable pour ces solides purs. On ne connaît pas toutes les entropies. On peut néanmoins tester ce qu'exigerait un renversement du verdict : à 298 K, il faudrait une entropie de réaction plus négative que

$$\frac{\Delta_{\mathrm r}H^\circ}{298\ \mathrm K}\simeq-4{,}4\times10^3\ \mathrm{J\,mol^{-1}\,K^{-1}}.$$

Un tel terme est hors d'échelle pour les quantités de solides en jeu. **La réduction de l'électrolyte par le lithium est donc thermodynamiquement très favorisée.** L'interface ne peut pas être supposée chimiquement inerte. Une couche de produits peut ralentir les échanges et augmenter la résistance interfaciale ; sa vitesse de formation et son aptitude à passiver ne se déduisent pas de la loi de Hess.

## Bilan

Trois réflexes sont transposables à d'autres problèmes de batteries :

1. **Fixer l'unité de comptage.** Atome S, molécule $\mathrm S_8$ et mole de $\mathrm{Li_2S}$ conduisent à des coefficients différents, mais à la même tension et à la même capacité si les dénominateurs sont cohérents.
2. **Relier chaque mesure à sa grandeur.** L'abscisse de décharge compte les électrons ; l'absorbance renseigne sur les concentrations dissoutes ; la pente logarithmique en température donne une énergie d'activation. Ni une graduation isolée ni une seule longueur d'onde ne remplace la mesure nécessaire.
3. **Distinguer bilan, cinétique et stabilité.** Une réaction parasite peut détourner un courant sans stocker de charge. Inversement, une interface thermodynamiquement instable peut évoluer lentement. Pour conclure, il faut identifier lequel de ces trois aspects la question permet réellement d'évaluer.
