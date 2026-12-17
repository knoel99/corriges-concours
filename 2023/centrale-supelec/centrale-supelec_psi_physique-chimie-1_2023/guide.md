# Centrale-Supélec PSI — Physique-chimie 1 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/30e2ef4b45be452281e775d5c0c9301b128b0cd2#diff-5ffa123e4c9aa75063f51243f3cd2d598b8895cb864e1e31e69be133d4f9d7c8) |

## Présentation du sujet

En quatre heures, calculatrice autorisée, il faut passer de la mole d’électrons à la cellule, puis de la cellule au pack et au véhicule. Les trois parties sont largement indépendantes.

- **Q1 à Q22 — Accumulateur.** Les points de départ sont la loi de Faraday, la lecture des potentiels et le premier principe. La difficulté est de choisir le bon état initial : charge ou décharge, avant ou après le préchauffage, début ou fin de réaction.
- **Q23 à Q35 — Contrôle thermique.** Deux systèmes sont à distinguer : une tranche solide qui produit de la chaleur et un courant d’air qui l’emporte. La géométrie intervient par un rapport périmètre/section dans le premier modèle, par la section libre et la surface mouillée dans le second.
- **Q36 à Q45 — Utilisation de panneaux solaires.** Une estimation de puissance précède l’étude d’un circuit à deux configurations. Les lois des mailles et la périodicité suffisent ; il n’est pas nécessaire de connaître à l’avance le gain d’un convertisseur Boost.

Une répartition possible est de consacrer environ 1 h 45 à la première partie, 1 h 15 à la deuxième, 50 min à la troisième et 10 min aux vérifications. Les Q3, Q11–Q12, Q18–Q19, Q32 et Q38 sont de bons points d’appui. Pour les lectures graphiques, commencer par identifier la grandeur à relever et l’unité de l’axe correspondant.

## Partie I — Étude d’un accumulateur Li-ion

Le lithium passe d’un solide hôte à l’autre. Pour compter les charges, on suit les électrons dans le circuit extérieur ; pour faire le bilan chimique, on suit les atomes entre les deux électrodes.

**I.A — Accumulateur lithium fer phosphate**

### Q1
> [!INDICATION]
> Repérer de quel côté de chaque demi-équation se trouve l’électron. Distinguer ensuite le sens de la flèche et le sens spontané déduit des potentiels.

#### Solution

L’anode est définie par l’**oxydation**, la cathode par la **réduction**. Dans (I.1) écrite vers la droite, le solide perd du lithium sous forme ionique et cède des électrons. Le phosphate joue donc le rôle d’anode. Dans (I.2) écrite vers la droite, l’insertion de $\mathrm{Li^+}$ dans le graphite nécessite un électron : le graphite joue le rôle de cathode.

Il faut préciser le mode de fonctionnement. Les potentiels standard de réduction sont $0{,}6\ \mathrm V$ côté phosphate et $-2{,}9\ \mathrm V$ côté graphite. C’est donc la réduction côté phosphate, couplée à l’oxydation côté graphite, qui fournit une tension de pile positive d’environ $3{,}5\ \mathrm V$. **Les flèches données décrivent la charge ; en décharge, l’anode est du côté graphite et la cathode du côté phosphate.**

> [!PIEGE]
> « Anode » ne signifie pas « borne négative dans tous les modes ». Quand on inverse la réaction d’un accumulateur, la même électrode physique change de rôle.

### Q2
> [!INDICATION]
> Choisir la multiplication de (I.2) qui fait disparaître exactement les électrons de (I.1). Vérifier ensuite le sens physique choisi pour le bilan.

#### Solution

Une mole de $\mathrm{LiFePO_4}$ ne libère que $0{,}6$ mole d’électrons. Il faut lui associer $0{,}6$ mole d’insertions décrites par (I.2). Les $0{,}6$ mole d’ions lithium disparaissent également de la somme. Le bilan, **dans le sens des deux flèches**, est

$$\mathrm{LiFePO_4}+3{,}6\,\mathrm C
\longrightarrow \mathrm{Li}_{0{,}4}\mathrm{FePO_4}+0{,}6\,\mathrm{LiC_6}.$$

En **fonctionnement en pile**, le graphite lithié restitue le lithium, et le phosphate le récupère :

$$\boxed{0{,}6\,\mathrm{LiC_6}+\mathrm{Li}_{0{,}4}\mathrm{FePO_4}
\longrightarrow 3{,}6\,\mathrm C+\mathrm{LiFePO_4}}.$$

Le bilan conserve bien une mole d’atomes de lithium de chaque côté. Aucun ion de l’électrolyte ne subsiste dans l’équation globale.

### Q3
> [!INDICATION]
> Que mesure un ampère-heure ? Passer de cette unité à la quantité d’électrons avant de calculer une masse.

> [!INDICATION]
> Compter séparément le phosphate et le graphite nécessaires au transfert de la même quantité d’électrons.

#### Solution

Malgré le terme « spécifique », la donnée $2600\ \mathrm{mA\,h}$ n’est pas divisée par une masse. C’est la charge totale échangeable :

$$Q=2{,}600\times3600\ \mathrm C=9360\ \mathrm C.$$

La constante de Faraday est la charge d’une mole d’électrons, en valeur absolue. Donc $n_e=Q/\mathcal F\simeq0{,}0970\ \mathrm{mol}$. On compte les masses dans l’état où le lithium est dans le phosphate :

- **Phosphate** $\mathrm{LiFePO_4}$ : $n_e/0{,}6$ mole, soit $25{,}5\ \mathrm g$.
- **Graphite** $\mathrm C$ : $6n_e$ moles, soit $7{,}0\ \mathrm g$.

En effet, une mole de phosphate pèse $157{,}7\ \mathrm g$ et n’échange que $0{,}6$ mole d’électrons. Une mole d’électrons correspond en revanche à six moles d’atomes de carbone. On en déduit

$$\boxed{m_{\rm actif}=\frac{Q}{\mathcal F}
\left(\frac{M(\mathrm{LiFePO_4})}{0{,}6}+6M(\mathrm C)\right)\simeq32{,}5\ \mathrm g}.$$

> [!METHODE]
> Compter les espèces dans **un seul** état de charge. Ajouter du graphite déjà lithié au phosphate entièrement lithié compterait deux fois une partie du lithium.

### Q4
> [!INDICATION]
> Imaginer ce que l’on pèse sur la balance, par opposition à ce que l’on compte dans l’équation bilan.

#### Solution

La balance donne $45{,}5\ \mathrm g$, soit **environ $13\ \mathrm g$ de plus** que l’estimation stœchiométrique. Ni le boîtier ni les collecteurs métalliques ne figurent dans l’équation bilan, alors qu’ils contribuent à la masse. Il en est de même du séparateur, de l’électrolyte et des connexions. Enfin, un dimensionnement réel n’impose pas que toute la matière des deux électrodes soit utilisée jusqu’à la limite du modèle. La valeur de Q3 constitue donc une borne inférieure raisonnable, non une prédiction de la masse totale.

**I.B — Courbe galvanostatique**

### Q5
> [!INDICATION]
> Séparer le circuit qui conduit le courant de celui qui sert de référence pour la mesure du potentiel.

#### Solution

On plonge dans l’électrolyte trois électrodes reliées à un potentiostat :

- l’**électrode de travail** est celle dont on étudie la réaction, ici à base de phosphate pour la figure 2 ;
- la **référence** est une électrode de potentiel connu et stable, adaptée au milieu. L’entrée de mesure a une grande impédance : elle ne fait pratiquement pas débiter la référence ;
- la **contre-électrode** ferme le circuit de courant avec l’électrode de travail.

Pour balayer le potentiel, le potentiostat ajuste le courant de telle sorte que la différence de potentiel travail–référence suive la consigne. On mesure le courant dans la branche de travail. En le divisant par la surface retenue pour l’électrode, on obtient la densité de courant $j$. **La tension est référencée à une électrode qui ne transporte pas le courant de l’expérience.**

### Q6
> [!INDICATION]
> Avant d’attribuer le courant, reporter le potentiel standard du phosphate sur l’axe effectivement utilisé en figure 2.

#### Solution

Les potentiels du tableau sont donnés sur une même échelle ; l’axe de la figure est décalé de $E^\circ_{\rm Li^+/Li}=-3{,}0\ \mathrm V$. À la concentration standard en lithium, l’équilibre du phosphate se situe donc vers

$$E'_{\rm phosphate}=0{,}6-(-3{,}0)=3{,}6\ \mathrm V.$$

La portion (a) débute vers $3{,}5\ \mathrm V$ sur la figure 2, au voisinage de ce potentiel. Le courant positif indique une **oxydation**. La désinsertion du lithium convient :

$$\boxed{\mathrm{LiFePO_4}\longrightarrow
\mathrm{Li}_{0{,}4}\mathrm{FePO_4}+0{,}6\,\mathrm{Li^+}+0{,}6\,e^-}.$$

Le potentiel d’équilibre permet d’identifier la réaction ; il ne fixe pas à lui seul l’abscisse du maximum de courant.

### Q7
> [!INDICATION]
> Une électrode passivée n’empêche pas nécessairement le milieu électrolytique de réagir. Où se termine le domaine d’inertie du solvant sur l’axe du graphe ?

#### Solution

L’EPC est inerte entre $-3{,}0$ et $2{,}1\ \mathrm V$ sur l’échelle du tableau. Sur celle de la figure, cela donne un domaine allant de $0$ à $5{,}1\ \mathrm V$. La portion (c) monte brutalement à partir d’environ $5{,}0\ \mathrm V$, près de cette limite supérieure. À ces potentiels, **le solvant lui-même peut être oxydé**. Sa présence en grande quantité explique le fort accroissement du courant de la portion (c). Il n’est pas nécessaire de supposer que la couche de passivation du phosphate a disparu.

### Q8
> [!INDICATION]
> Pour placer le point à courant nul, écrire Nernst pour le couple d’insertion. L’axe est rapporté au potentiel **standard** du lithium.

> [!INDICATION]
> Pour placer la branche, distinguer la cinétique du transfert électronique à l’interface et l’alimentation de cette interface en ions.

#### Solution

Pour la réaction $\mathrm{Li^+}+6\,\mathrm C+e^-\longrightarrow\mathrm{LiC_6}$, on traite les solides comme des phases d’activité unitaire. Le potentiel d’équilibre augmente avec l’activité en lithium. Dans l’approximation $a_{\mathrm{Li^+}}\simeq C_0/C^\circ$ :

$$E'_{\rm eq}=E^\circ_{\rm Li^+/LiC_6}-E^\circ_{\rm Li^+/Li}
+0{,}059\,\log_{10}(C_0/C^\circ)\ \mathrm V.$$

Le terme standard vaut $0{,}10\ \mathrm V$ ; la correction de concentration est d’environ $0{,}036\ \mathrm V$. **Le point à courant nul se trouve donc vers $0{,}14\ \mathrm V$.** En abaissant le potentiel, on favorise l’insertion : $j$ devient négatif. Comme le couple est rapide, il n’y a pas de large domaine de surtension d’activation à franchir.

```text
       j ↑
       0 ┼──────────────────────●────→ E′
         │                     ╱  0,14 V
         │                   ╭╯
  −|jlim|├───────────────────╯
```

Au palier, les ions $\mathrm{Li^+}$ sont consommés assez vite pour que leur concentration à la surface soit presque nulle. La loi de Fick donne alors un flux molaire d’ordre $DC_0/\delta$, avec $D$ le coefficient de diffusion et $\delta$ l’épaisseur de la couche de diffusion. Comme un électron est échangé par ion, la valeur absolue de la densité de courant limite est de l’ordre de $\mathcal F DC_0/\delta$. **À conditions de transport identiques, augmenter $C_0$ repousse cette limitation à des intensités plus élevées.** Sur une courbe totale, d’autres réductions peuvent masquer une partie de cette branche, notamment celle de l’EPC à la limite basse de son domaine.

**I.C — Échauffement d’un accumulateur**

**I.C.1) Thermodynamique physique**

### Q9
> [!INDICATION]
> Utiliser le modèle du générateur réel de tension. La capacité fournie par l’énoncé fixe une charge, non une énergie à diviser directement par le courant.

#### Solution

Un court-circuit idéal impose une tension extérieure nulle. Toute la force électromotrice se retrouve aux bornes de la résistance interne dans le modèle série. L’intensité estimée est donc

$$I_{\rm cc}=\frac{U}{r}\simeq4{,}8\times10^2\ \mathrm A.$$

En considérant cette intensité constante, on fait passer la charge $Q$ en une durée

$$\boxed{t_{\rm d}=\frac{Q}{I_{\rm cc}}=\frac{Qr}{U}\simeq19\ \mathrm s}.$$

C’est une échelle de temps : la tension à vide, la résistance et la capacité effectivement accessible ne resteraient pas nécessairement constantes à un tel débit.

### Q10
> [!INDICATION]
> Comparer deux énergies : celle que peut dissiper la résistance interne et celle que demande la hausse de température annoncée.

#### Solution

La puissance dissipée vaut $rI_{\rm cc}^2$. En la multipliant par le temps de Q9, on trouve l’énergie totale $W_J=UQ\simeq34{,}6\ \mathrm{kJ}$. L’intensité élevée explique la brièveté de l’événement ; pour l’énergie, c’est le produit tension–charge qui compte.

La capacité thermique de l’élément est $C_{\rm acc}=mc_p\simeq33{,}2\ \mathrm{J\,K^{-1}}$. Une hausse de $900\ \mathrm K$ demanderait, à capacité constante, environ $30\ \mathrm{kJ}$. Réciproquement, si toute l’énergie électrique était dissipée dans l’élément et conservée sous forme sensible,

$$\boxed{\Delta T_{\rm ad}=\frac{UQ}{C_{\rm acc}}\simeq1{,}0\times10^3\ \mathrm K}.$$

**Le court-circuit n’est donc pas exclu par le bilan énergétique.** On ne calcule pas pour autant une température locale réelle : la répartition de la chaleur, les pertes et les réactions chimiques sont absentes du modèle.

> [!METHODE]
> À la question « est-ce possible ? », un budget d’énergie suffit souvent pour conclure à la compatibilité ou à l’impossibilité. Il ne démontre pas le mécanisme effectif.

**I.C.2) Influence de l’électrolyte**

### Q11
> [!INDICATION]
> Revenir à la définition d’une enthalpie standard de formation, plutôt qu’à l’énergie d’une liaison chimique.

#### Solution

L’enthalpie standard de formation correspond à la formation d’une mole du composé à partir des éléments pris dans leurs états standard de référence. À $298\ \mathrm K$ et sous la pression standard, l’état de référence de l’oxygène est précisément le dioxygène gazeux. La transformation de formation est alors l’identité. **$\Delta_fH^\circ(\mathrm{O_2(g)})=0$ par convention.** Cela n’attribue pas une enthalpie absolue nulle à toute quantité de dioxygène.

### Q12
> [!INDICATION]
> Utiliser l’état physique de l’eau dans (I.3) et conserver les signes des données de formation.

#### Solution

Pour une mole d’avancement de l’équation telle qu’elle est écrite, on forme trois moles de dioxyde de carbone et deux moles de vapeur d’eau. On soustrait l’enthalpie de formation d’une mole d’acide et celle, nulle, du dioxygène consommé. La loi de Hess donne

$$\Delta_rH^\circ=3\Delta_fH^\circ(\mathrm{CO_2(g)})
+2\Delta_fH^\circ(\mathrm{H_2O(g)})-\Delta_fH^\circ(\mathrm{C_3H_4O_3(l)}).$$

En $\mathrm{kJ\,mol^{-1}}$, le calcul est $3(-393{,}5)+2(-241{,}8)-(-1165{,}30)$. Ainsi,

$$\boxed{\Delta_rH^\circ=-498{,}8\ \mathrm{kJ\,mol^{-1}}}.$$

À température et pression constantes, le système chimique cède de la chaleur. On notera $q=-\Delta_rH^\circ$ l’énergie positive libérée par mole d’acide dans l’approximation de l’énoncé.

### Q13
> [!INDICATION]
> Séparer la phase où une puissance est fournie ou produite de celle qui suit la fin de la réaction.

#### Solution

La montée en température, à elle seule, ne permet pas de conclure sur le calorifugeage : elle est compatible avec une libération interne de chaleur. La figure 4 montre ensuite un **retour progressif vers la température ambiante**. Après la fin du dégagement de chaleur, le système perd de l’énergie au profit de son environnement. **Il n’est donc pas parfaitement calorifugé.**

### Q14
> [!INDICATION]
> Mesurer une durée sur l’excès de température au-dessus de l’ambiante, et non sur la température en degrés Celsius prise à partir de zéro.

> [!INDICATION]
> Une paroi peut être considérée comme adiabatique pour un phénomène bref alors qu’elle laisse refroidir le contenu sur une durée bien plus longue.

#### Solution

Notons $T_m$ le maximum, $t_m$ son instant et $T_\infty$ la température ambiante. Si le flux de perte est proportionnel à $T-T_\infty$, le refroidissement après la réaction est décrit approximativement par

$$T(t)-T_\infty=(T_m-T_\infty)e^{-(t-t_m)/\tau}.$$

Sur la figure 4, on lit un pic à $T_m\simeq900\ ^\circ\mathrm C$ vers $t_m\simeq138\ \mathrm{min}$. Pour une température ambiante voisine de $25\ ^\circ\mathrm C$, l’horizontale d’ordonnée $T_\infty+(T_m-T_\infty)/e$ se trouve vers $347\ ^\circ\mathrm C$.

Elle coupe la branche descendante vers $t_{1/e}\simeq156\ \mathrm{min}$. On estime donc **$\tau=t_{1/e}-t_m\simeq18\ \mathrm{min}$**.

La brusque montée paraît verticale à l’échelle de la figure et dure bien moins que ce temps caractéristique. La chaleur perdue au cours de l’explosion représente donc une petite fraction de l’énergie dégagée. **L’explosion peut être assimilée à une transformation adiabatique.**

### Q15
> [!INDICATION]
> Construire le bilan entre deux instants entourant la seule explosion. La batterie a déjà été chauffée au premier de ces instants.

#### Solution

Au début de la réaction rapide, la batterie est à $\theta_0=129\ ^\circ\mathrm C$, donc à $T_0=402{,}15\ \mathrm K$. Elle n’est plus à $298\ \mathrm K$. Si $T_m$ est la température au pic, l’énergie reçue sous forme sensible par la batterie est $mc_p(T_m-T_0)$. On néglige la capacité du calorimètre et celle des gaz.

D’après l’approximation imposée, une quantité $n$ d’acide libère $nq$ lors de la combustion. Le bilan adiabatique donne donc

$$\boxed{n=\frac{mc_p(T_m-T_0)}{q}}.$$

Le pic de la figure 4 atteint environ $900\ ^\circ\mathrm C$. L’élévation pertinente est donc $900-129=771\ \mathrm K$. Avec une capacité thermique d’environ $33{,}2\ \mathrm{J\,K^{-1}}$, cela représente environ $25{,}6\ \mathrm{kJ}$. En divisant cette énergie par $q=498{,}8\ \mathrm{kJ\,mol^{-1}}$, on obtient **$n\simeq5{,}1\times10^{-2}\ \mathrm{mol}$**.

> [!PIEGE]
> Une température maximale en degrés Celsius et une élévation de température sont deux données différentes. Pour la calorimétrie, c’est la différence « maximum moins température au déclenchement » qui intervient.

### Q16
> [!INDICATION]
> Faire l’inventaire des gaz au départ et à l’arrivée. D’où vient le dioxygène consommé ?

> [!INDICATION]
> Distinguer la pression évaluée à une température mesurée et la pression prédite lorsque la quantité brûlée fixe elle-même la température.

#### Solution

L’air enfermé au départ représente la quantité

$$n_i=\frac{P_iV_0}{RT_i}\simeq6{,}06\times10^{-3}\ \mathrm{mol}.$$

Le préchauffage ne change pas cette quantité. Puis l’oxygène nécessaire à la combustion est fourni juste en quantité suffisante **par l’accumulateur**, et non prélevé sur le stock $n_i$. Pour une mole d’acide consommée, trois moles de $\mathrm{CO_2}$ et deux moles de vapeur d’eau apparaissent. Le gaz final contient donc $n_i+5n$ moles.

**À température finale donnée**, on isole directement $n$ dans la loi des gaz parfaits :

$$\boxed{n_{\rm lim}(T_f)=\frac15\left(\frac{p_{\rm lim}V_0}{RT_f}-\frac{P_iV_0}{RT_i}\right)}.$$

Avec le pic expérimental $T_f\simeq1173\ \mathrm K$, la formule donne **$n_{\rm lim}(T_f)\simeq2{,}2\times10^{-2}\ \mathrm{mol}$**.

**Pour prédire la quantité conduisant au seuil à partir de $129\ ^\circ\mathrm C$** lorsque la quantité brûlée détermine aussi la température, on utilise le bilan de Q15. Posons $b=q/(mc_p)$, de sorte que $T_f=T_0+bn$. La condition sur la pression devient

$$5b n^2+(5T_0+b n_i)n+n_iT_0-\frac{p_{\rm lim}V_0}{R}=0.$$

La pression croît avec $n$, à la fois parce qu’on produit du gaz et parce qu’on le chauffe. Il n’y a qu’une racine positive. Avec $b\simeq1{,}50\times10^4\ \mathrm{K\,mol^{-1}}$, $V_0=1{,}50\times10^{-4}\ \mathrm{m^3}$ et $p_{\rm lim}=7{,}5\times10^6\ \mathrm{Pa}$, on trouve

$$\boxed{n_{\rm lim,ad}\simeq3{,}0\times10^{-2}\ \mathrm{mol}}.$$

La température correspondante est d’environ $858\ \mathrm K$. Cette température est celle que prédit le modèle au seuil de pression.

### Q17
> [!INDICATION]
> Quel organe de la figure 3 peut agir sur la quantité de gaz enfermée et non simplement enregistrer un signal ?

#### Solution

La quantité d’acide consommée estimée en Q15 dépasse les seuils calculés en Q16. À la température du pic, avec la quantité de gaz produite correspondante, la loi des gaz parfaits donnerait environ $170\ \mathrm{bar}$ dans une enceinte restée fermée. Cette pression excède les $75\ \mathrm{bar}$ admissibles. **La vanne de sécurité** permet de libérer du gaz pour limiter la pression et éviter une rupture de l’enceinte. Dès son ouverture, la quantité de gaz présente dépend aussi de la quantité évacuée.

**I.D — Emballement thermique**

### Q18
> [!INDICATION]
> Écrire d’abord la quantité restante en fonction de la fraction consommée. Faire attention à la différence entre débit molaire et vitesse volumique.

#### Solution

Par définition, $\alpha_{\rm diss}$ vaut zéro avant réaction et croît vers l’unité. La quantité consommée à la date $t$ est $n_0\alpha_{\rm diss}(t)$ et la quantité encore présente est $n_0(1-\alpha_{\rm diss})$. La loi d’ordre un s’applique à la concentration **restante**. Elle s’écrit

$$\boxed{v_{\rm disp}=-\frac1V\frac{dn}{dt}
=k\frac{n_0}{V}(1-\alpha_{\rm diss})}.$$

Comme $V$ est constant, le membre de gauche est aussi $(n_0/V)\,d\alpha_{\rm diss}/dt$. On retiendra pour la suite la loi sur la fraction : $\dot\alpha_{\rm diss}=k(1-\alpha_{\rm diss})$. Le débit molaire de disparition, si on le veut en $\mathrm{mol\,s^{-1}}$, est $Vv_{\rm disp}$.

### Q19
> [!INDICATION]
> Examiner le signe de l’exposant et son évolution quand la température absolue augmente.

#### Solution

La constante de vitesse obéit à

$$\boxed{k=Ae^{-E_a/(RT)}}.$$

$E_a$ est l’énergie d’activation molaire, $A$ le facteur préexponentiel. Pour une réaction d’ordre un, $A$ a comme $k$ la dimension de l’inverse d’un temps.

Si $E_a>0$, augmenter $T$ rend l’exposant moins négatif. En effet, $d\ln k/dT=E_a/(RT^2)>0$. **La réaction s’accélère à concentration égale.** Il faut cette dernière précision, car la diminution de la concentration au cours d’un essai a l’effet opposé.

### Q20
> [!INDICATION]
> L’enthalpie est une fonction d’état. Pour les deux étapes proposées, distinguer la variation de composition et la variation de température.

> [!INDICATION]
> Relier l’avancement infinitésimal à la fraction d’acide consommée, puis utiliser la loi temporelle de Q18.

#### Solution

Le coefficient stœchiométrique de l’acide étant $-1$, on a $d\xi=n_0\,d\alpha_{\rm diss}$. La transformation chimique fictive, isotherme et isobare, apporte la variation

$$dH_{\rm chim}=\Delta_rH\,n_0\,d\alpha_{\rm diss}.$$

Le second trajet, à composition fixée et à pression constante, donne $dH_{\rm th}=C\,dT$. On suppose $C$ et $\Delta_rH$ constants sur l’intervalle étudié. Dans la modélisation **isobare et adiabatique** de cette question, sans travail autre que celui des forces de pression, $dH_{\rm chim}+dH_{\rm th}=0$. Ainsi, l’élévation de température compense la baisse d’enthalpie chimique :

$$C\frac{dT}{dt}=-n_0\Delta_rH\frac{d\alpha_{\rm diss}}{dt}.$$

En substituant la loi d’ordre un et la loi d’Arrhénius, on obtient l’équation demandée,

$$\boxed{\frac{dT}{dt}=\beta(1-\alpha_{\rm diss})e^{-E_a/(RT)}}.$$

Le coefficient **$\beta=-n_0\Delta_rH\,A/C$ est positif** puisque la combustion est exothermique. Le rapport $-n_0\Delta_rH/C$ est une température ; multiplié par $A$, il donne bien une vitesse d’échauffement.

> [!PIEGE]
> « Adiabatique » seul ne signifie pas « enthalpie constante ». L’isobaricité est une hypothèse du modèle demandé ici ; pour une enceinte rigide adiabatique sans autre travail, le bilan exact porterait sur l’énergie interne.

### Q21
> [!INDICATION]
> Examiner le couplage dans les deux sens : de la réaction vers la température, puis de la température vers la réaction.

#### Solution

Tant que $\alpha_{\rm diss}\ll1$, la quantité d’acide encore disponible varie peu en proportion. Le facteur qui change fortement dans la vitesse est alors le terme d’Arrhénius. La réaction libère de la chaleur et augmente $T$ ; la nouvelle température augmente $k$, donc la chaleur libérée par unité de temps. **La réaction accélère son propre échauffement : c’est l’emballement thermique.** Cette rétroaction n’implique pas une température infinie : le réactif disponible est fini, et des pertes peuvent aussi intervenir.

### Q22
> [!INDICATION]
> Linéariser l’équation de Q20 à faible avancement. Avant d’interpréter la pente, vérifier le facteur multiplicatif de l’abscisse.

#### Solution

Posons $u=1\ \mathrm{K\,min^{-1}}$, unité numérique utilisée pour l’ordonnée ; un degré Celsius de variation vaut un kelvin de variation. Quand $\alpha_{\rm diss}\ll1$,

$$\ln\left(\frac{\dot T}{u}\right)\simeq
\ln\left(\frac{\beta}{u}\right)-\frac{E_a}{RT}.$$

Avec $X=(1000\,\mathrm K)/T$, la pente $s$ de la droite est $-E_a/[(1000\,\mathrm K)R]$. Sur la figure 5, deux points éloignés proches de la droite moyenne sont $(1{,}90\,;\,6{,}1)$ et $(2{,}15\,;\,0{,}9)$. La pente vaut alors environ

$$s\simeq\frac{0{,}9-6{,}1}{2{,}15-1{,}90}\simeq-21.$$

En multipliant par $-(1000\,\mathrm K)R$, on obtient une énergie d’activation positive.

$$\boxed{E_a\simeq1{,}7\times10^2\ \mathrm{kJ\,mol^{-1}}}.$$

> [!METHODE]
> Passer des minutes aux secondes translate l’ordonnée logarithmique d’une constante et ne change pas la pente. En revanche, passer de $1/T$ à $1000/T$ change le coefficient directeur.

## Partie II — Contrôle thermique d’un ensemble d’éléments

On cherche d’abord une température locale dans le solide, puis une puissance globale transportée par l’air. Le premier bilan porte sur une tranche infinitésimale, le second sur le volume entier traversé par le débit.

**II.A — Diffusion thermique**

### Q23
> [!INDICATION]
> Dessiner mentalement une tranche entre $x$ et $x+dx$. Par quelles surfaces entre ou sort chacune des puissances thermiques ?

> [!INDICATION]
> La loi de Newton donne une puissance par unité de surface latérale ; $p_J$ est au contraire défini par unité de volume.

#### Solution

Notons $S=\pi a^2$ l’aire d’une base et $P=2\pi a$ le périmètre. La tranche stocke de l’énergie à la vitesse $\mu c S\,dx\,\partial_tT$. Les contributions au bilan sont :

- **conduction axiale** : la puissance nette entrante est $S[j_x(x)-j_x(x+dx)]$, avec $j_x=-\lambda\,\partial_xT$ ;
- **échange latéral** : la puissance sortante est $h_{cc}(T-T_{\rm ext})P\,dx$ ;
- **production interne** : la puissance créée est $p_JS\,dx$.

Au premier ordre en $dx$, la contribution conductrice vaut $\lambda S\,dx\,\partial_{xx}T$. On égalise la puissance stockée à la somme algébrique des trois contributions et on divise par le volume de la tranche. Le rapport $P/S$ vaut $2/a$, d’où

$$\boxed{\mu c\,\partial_tT
=\lambda\,\partial_{xx}T+\frac{2h_{cc}}a(T_{\rm ext}-T)+p_J}.$$

> [!METHODE]
> Vérifier à la fois l’unité et le signe : tous les termes sont des $\mathrm{W\,m^{-3}}$, et l’air refroidit la tranche lorsque $T>T_{\rm ext}$.

### Q24
> [!INDICATION]
> Chercher d’abord la température particulière qui permettrait un équilibre sans flux axial, puis soustraire cette solution constante.

#### Solution

En stationnaire, le terme de stockage s’annule, mais le flux axial n’a aucune raison de s’annuler. S’il n’y avait localement que la production et la perte latérale, elles s’équilibreraient pour

$$T_l=T_{\rm ext}+\frac{p_Ja}{2h_{cc}}.$$

Le terme source constant s’absorbe donc en travaillant sur $T-T_l$. Avec $H^2=a\lambda/(2h_{cc})$, l’équation s’écrit

$$\boxed{\frac{d^2}{dx^2}(T-T_l)=\frac{T-T_l}{H^2}}.$$

Le signe positif à droite est important : on obtiendra des exponentielles spatiales, non des fonctions sinusoïdales.

### Q25
> [!INDICATION]
> Quelle distance intervient dans l’argument des solutions exponentielles de l’équation homogène ?

#### Solution

Les solutions élémentaires sont proportionnelles à $e^{x/H}$ ou $e^{-x/H}$. Dans un bloc très long, un écart imposé à une extrémité décroît vers l’intérieur sur une distance de l’ordre de **$H$**. C’est donc la **longueur d’influence de la condition d’extrémité**, ou encore la longueur sur laquelle la conduction axiale concurrence efficacement l’échange latéral.

Si $L\gg H$, une zone centrale peut rester proche de $T_l$. Si $L\ll H$, les conditions aux extrémités influencent le bloc entier. Il ne s’agit pas d’une longueur parcourue par la chaleur pendant un temps prescrit : l’équation considérée est stationnaire.

### Q26
> [!INDICATION]
> Distinguer une solution paire et une solution impaire. Que donnent la somme et la différence des deux conditions aux limites ?

#### Solution

La solution générale est de la forme

$$T(x)=T_l+A\cosh(x/H)+D\sinh(x/H).$$

En soustrayant les conditions en $+L$ et $-L$, le terme en cosinus hyperbolique disparaît. Il reste $2D\sinh(L/H)=0$, donc $D=0$. Le profil pair traduit l’équivalence thermique des deux extrémités. On impose ensuite $T(L)=T_{\rm ext}$, ce qui donne

$$\boxed{T(x)=T_l+(T_{\rm ext}-T_l)\frac{\cosh(x/H)}{\cosh(L/H)}}.$$

Dans la notation demandée, **$B=T_l$ et $A=(T_{\rm ext}-T_l)/\cosh(L/H)$**. Lorsque $p_J>0$, $A$ est négatif : la température décroît du centre vers le bord droit. Cette vérification du signe évite de prédire un centre plus froid que les extrémités malgré la production interne.

### Q27
> [!INDICATION]
> Comparer les paramètres par séries : qu’est-ce qui reste constant en faisant varier seulement $\lambda$ ? Et que modifie-t-on simultanément en faisant varier $h_{cc}$ ?

#### Solution

La quantité la plus simple à comparer est l’échauffement central, qui est aussi l’écart maximal entre deux positions du modèle :

$$\Delta T_{\max}=(T_l-T_{\rm ext})\left(1-\frac{1}{\cosh(L/H)}\right).$$

**À échange latéral fixé**, $T_l$ ne change pas. Une meilleure conductivité augmente $H$, donc diminue $L/H$ et le facteur entre parenthèses. Physiquement, la chaleur atteint plus facilement les extrémités maintenues à $T_{\rm ext}$. Le maximum baisse et le profil est plus uniforme.

Dans la première série, on préfère donc **$\lambda=10\ \mathrm{W\,m^{-1}K^{-1}}$** à $1$ ou $0{,}4$.

**À conductivité fixée**, renforcer l’échange latéral permet d’évacuer la même production avec un excès de température moindre. $T_l-T_{\rm ext}$ diminue comme $1/h_{cc}$. En même temps, $H$ décroît : la zone où une extrémité infléchit le profil devient plus courte. C’est cohérent avec une zone intérieure mieux refroidie par ses propres parois. Dans cette série, **$h_{cc}=100\ \mathrm{W\,m^{-2}K^{-1}}$** est le plus favorable pour éviter la surchauffe.

Sur la figure 7, le meilleur profil de la première série présente un écart centre-bords d’environ $1{,}5\ \mathrm K$, sous l’objectif de $10\ \mathrm K$. Le meilleur profil de la seconde série atteint encore environ $20\ \mathrm K$. Pour comparer les profils à la plage cible de 25 à $30\ ^\circ\mathrm C$ en moyenne, il faudrait aussi connaître $T_{\rm ext}$.

**II.B — Étude sur banc d’essai**

### Q28
> [!INDICATION]
> Dans une maille carrée formée par les axes de quatre cylindres voisins, chercher la distance libre sur la diagonale, et non la distance entre deux axes.

#### Solution

On adopte l’interprétation géométrique suivante de l’agencement : rangées carrées, éléments tangents de diamètre $d$, canal d’air entre quatre éléments. Deux centres voisins horizontalement sont séparés de $d$ ; deux centres opposés sur la diagonale sont séparés de $d\sqrt2$. Sur cette diagonale, la partie occupée par les deux solides vaut deux rayons, soit $d$. Le diamètre inscriptible dans l’espace restant vaut donc

$$\boxed{d_{\text{écoulement}}=d(\sqrt2-1)\simeq7{,}5\ \mathrm{mm}}.$$

Le diamètre ainsi obtenu correspond à la cote tracée sur la diagonale dans la figure 9. L’interstice réel a des bords courbes ; il ne faut pas en déduire que son aire est exactement celle d’un disque de ce diamètre.

### Q29
> [!INDICATION]
> Appliquer la conservation du débit à la section effectivement traversée par l’air. Les éléments successifs dans le sens de l’écoulement ne doivent pas être comptés dans la même section.

#### Solution

On prend $6\times6$ éléments en section frontale et quatre en profondeur. La section totale vaut $(6d)^2$ ; on en retranche l’aire de 36 disques. Une autre façon de compter consiste à associer à chaque disque une maille carrée d’aire $d^2$. La section libre vaut donc

$$S_{\rm libre}=36d^2(1-\pi/4)\simeq2{,}50\times10^{-3}\ \mathrm{m^2}.$$

Seule une fraction $1-\pi/4$, soit environ 21 %, de la section frontale laisse passer l’air. Son débit volumique, constant pour l’écoulement incompressible, vaut $2{,}22\times10^{-2}\ \mathrm{m^3\,s^{-1}}$. La vitesse moyenne recherchée est

$$\boxed{v=\frac{Q_{V,e}}{S_{\rm libre}}\simeq8{,}9\ \mathrm{m\,s^{-1}}}.$$

> [!PIEGE]
> Diviser le débit par toute la section du caisson donne une vitesse rapportée à la face totale du pack, nettement inférieure à celle de l’air dans les passages.

### Q30
> [!INDICATION]
> La viscosité donnée est cinématique. Associer la vitesse de Q29 à une longueur transversale du passage, pas à la longueur du pack.

#### Solution

Le nombre de Reynolds compare les effets inertiels aux effets visqueux. Avec le choix de longueur de l’énoncé,

$$\mathrm{Re}=\frac{v d_{\text{écoulement}}}{\nu}.$$

En utilisant $d_{\text{écoulement}}\simeq7{,}46\times10^{-3}\ \mathrm m$ avant arrondi, on obtient **$\mathrm{Re}\simeq4{,}1\times10^3$**. Cette valeur est du côté turbulent des repères habituels de transition en conduite, mais pas très au-dessus de la zone de transition. **On s’attend plutôt à un écoulement turbulent qu’à un régime laminaire bien établi.** Les passages ne sont pas des tubes circulaires : un seuil universel précis ne serait pas justifié.

### Q31
> [!INDICATION]
> Choisir une frontière qui contient l’air au contact du pack mais ne contient pas le ventilateur.

> [!INDICATION]
> Si l’on part de l’énergie interne transportée par la masse entrante et sortante, il reste à faire apparaître le travail des forces de pression.

#### Solution

Considérons le volume traversé par l’air entre les deux sections de mesure. En régime stationnaire, son contenu ne stocke pas d’énergie en moyenne et la masse qui entre pendant $dt$ est égale à celle qui sort : $dm=D_m\,dt$.

Pour appliquer le premier principe sous forme fermée, on suit le contenu du volume augmenté, à l’instant initial, de la petite masse qui va entrer. À l’instant final, on retrouve le contenu du volume et la masse qui en est sortie. La différence d’énergie interne est $dm(u_s-u_e)$. On néglige les différences d’énergie cinétique et de pesanteur entre sections. La pression amont fournit le travail $P_e\,dm/\rho_e$ ; la pression aval reçoit le travail $P_s\,dm/\rho_s$. Il n’y a pas d’arbre moteur dans le volume choisi. La chaleur reçue par l’air vient du pack, les autres parois étant calorifugées.

Le bilan est donc

$$dm(u_s-u_e)=\mathcal P\,dt+\frac{P_e}{\rho_e}dm-\frac{P_s}{\rho_s}dm.$$

En regroupant, on reconnaît l’enthalpie massique $h=u+P/\rho$. Il reste

$$\boxed{\mathcal P=D_m(h_s-h_e)}.$$

> [!METHODE]
> L’apparition de l’enthalpie ne suppose pas que les pressions d’entrée et de sortie soient identiques. Elle vient du travail nécessaire pour introduire et évacuer de la matière.

### Q32
> [!INDICATION]
> Pour un gaz parfait, de quelle variable dépend l’enthalpie massique ? Convertir le débit d’air avant d’utiliser les températures.

#### Solution

L’enthalpie d’un gaz parfait ne dépend que de la température. Sur le petit intervalle étudié, $c_p(\mathrm{air})$ est constant, donc $h_s-h_e=c_p(\mathrm{air})(T_s-T_e)$. Une différence de $5{,}5\ ^\circ\mathrm C$ représente une différence de $5{,}5\ \mathrm K$.

Le débit massique vaut $\rho_{\rm air}Q_{V,e}\simeq0{,}0267\ \mathrm{kg\,s^{-1}}$. Chaque kilogramme gagne environ $5{,}5\ \mathrm{kJ}$. D’où

$$\boxed{\mathcal P=\rho_{\rm air}Q_{V,e}c_p(\mathrm{air})(T_s-T_e)\simeq147\ \mathrm W}.$$

Soit, à deux chiffres significatifs, **$1{,}5\times10^2\ \mathrm W$**. Le signe est positif pour la puissance reçue par l’air, ce qui concorde avec la hausse de température vers la sortie.

### Q33
> [!INDICATION]
> La différence de température qui mesure le réchauffement de l’air en Q32 n’est pas celle qui pilote l’échange à la surface des cylindres.

#### Solution

La loi de Newton compare la température de paroi à celle de l’air qui la balaie. Avec la prescription du sujet, la température représentative de l’air est $\bar\theta=(\theta_e+\theta_s)/2=22{,}75\ ^\circ\mathrm C$. L’écart moteur est donc de $7{,}25\ \mathrm K$.

L’air passe entre les cylindres, pas uniquement le long de l’enveloppe extérieure du pack. En comptant toute la surface latérale de chaque élément et en négligeant les bases et les zones de contact, on trouve

$$S_{\text{éch}}=N\pi dh\simeq0{,}529\ \mathrm{m^2}.$$

D’après la loi d’échange intégrée sur cette surface,

$$\boxed{h_{cc}=\frac{\mathcal P}{N\pi dh\,(\theta_{\rm pack}-\bar\theta)}
\simeq38\ \mathrm{W\,m^{-2}K^{-1}}}.$$

C’est un **coefficient moyen** pour le banc ventilé. Il n’a pas à être égal au coefficient $5\ \mathrm{W\,m^{-2}K^{-1}}$ adopté pour une série de simulations en II.A.

### Q34
> [!INDICATION]
> Comparer l’écoulement réel au modèle de fluide parfait entre deux sections de même altitude et de même vitesse moyenne.

#### Solution

Pour un écoulement parfait sans machine entre ces sections, la relation de Bernoulli ne prévoirait pas de chute de pression si les termes cinétique et de pesanteur sont identiques. Dans le pack réel, les contraintes visqueuses sur les parois dissipent de l’énergie mécanique. Les contractions, élargissements et éventuelles recirculations ajoutent des pertes. **La diminution de pression est la manifestation de ces pertes de charge.** Le ventilateur doit fournir en amont le gain de pression qui les compense.

### Q35
> [!INDICATION]
> Chercher le travail à fournir pour faire passer un volume élémentaire contre une différence de pression, puis prendre en compte le rendement dans le bon sens.

#### Solution

Pour mettre en mouvement un volume $dV$ contre la perte de charge, il faut fournir le travail $\Delta P\,dV$. La puissance utile au fluide est donc $\Delta P\,Q_{V,e}$. Or $10\ \mathrm{mbar}$ représentent $1000\ \mathrm{Pa}$, d’où une puissance mécanique d’environ $22\ \mathrm W$. Le ventilateur reçoit davantage en électricité :

$$\boxed{P_{\text{élec}}=\frac{\Delta P\,Q_{V,e}}{\eta}\simeq37\ \mathrm W}.$$

On dépense environ $37\ \mathrm W$ pour faire circuler l’air qui emporte $147\ \mathrm W$ de chaleur. Cette dépense, de l’ordre de **25 % de la puissance thermique évacuée**, n’est pas négligeable. Le rapport n’est pas un rendement de conversion de chaleur en électricité : le ventilateur transporte de la chaleur déjà produite par le pack.

## Partie III — Utilisation de panneaux solaires

Il s’agit d’abord d’égaler une puissance disponible à une puissance résistante. Le convertisseur étudié ensuite adapte les tensions : sa présence ne modifie pas le budget maximal d’énergie solaire.

**III.A — Puissance nécessaire pour une voiture**

### Q36
> [!INDICATION]
> Sans stockage, faut-il prendre une énergie solaire intégrée sur la journée ou une puissance instantanée ? Distinguer aussi les deux surfaces qui interviennent.

> [!INDICATION]
> À vitesse stabilisée, passer de la force de traînée à la puissance mécanique nécessaire pour la compenser.

#### Solution

Appelons $G_{\max}$ le sommet de la courbe d’éclairement énergétique de la journée type. Les panneaux d’aire $S_{\rm pv}=5\ \mathrm{m^2}$ fourniraient, avec le rendement de conversion de la figure 11, la puissance électrique $\eta_{\rm pv}S_{\rm pv}G_{\max}$, avec $\eta_{\rm pv}=0{,}2915$. On suppose cette puissance entièrement disponible pour la traction.

L’aire frontale, elle, est approximée par le rectangle largeur–hauteur, soit $S_f\simeq2{,}55\ \mathrm{m^2}$. La longueur de la voiture n’intervient pas. Sur sol horizontal, sans vent et à vitesse constante, la puissance de traction compense $Fv$, avec $F$ la norme de la traînée. Il vient

$$\eta_{\rm pv}S_{\rm pv}G_{\max}=\tfrac12 \rho_{\rm air}C_xS_fv_{\max}^3.$$

La réponse est donc

$$\boxed{v_{\max}=\left(\frac{2\eta_{\rm pv}S_{\rm pv}G_{\max}}{\rho_{\rm air}C_xS_f}\right)^{1/3}}.$$

La figure 12 donne un maximum d’environ $750\ \mathrm{W\,m^{-2}}$ vers $10\ \mathrm h\ 15$ UTC. Les panneaux fournissent alors environ $1{,}1\ \mathrm{kW}$ de puissance électrique. En reportant cette valeur dans le bilan, on trouve **$v_{\max}\simeq14{,}6\ \mathrm{m\,s^{-1}}$**, soit environ **$53\ \mathrm{km\,h^{-1}}$**.

> [!PIEGE]
> Une force proportionnelle à $v^2$ demande à vitesse constante une **puissance** proportionnelle à $v^3$. C’est la puissance, et non la force, qui est fournie par le calcul photovoltaïque.

**III.B — Conversion de puissance**

**III.B.1) Phase active : $0\leq t<\alpha T$**

### Q37
> [!INDICATION]
> Prendre le conducteur de retour comme origine des potentiels. Comparer le potentiel de chaque côté de la diode quand le transistor est fermé.

#### Solution

Notons A le nœud commun à la bobine, au transistor et à l’anode de la diode, et B le nœud de sortie, à la cathode. Le transistor idéal fermé relie A au retour : $V_A=0$. Comme $V_B=v_s>0$, la différence anode–cathode est négative. **La diode est polarisée en inverse et reste ouverte.**

```text
(+Vps) ── L ── A ── fil (Tr fermé) ── 0

                D ouverte entre A et B

 B (+vs) ──┬── C ── 0
           └── R ── 0
```

On distingue alors deux boucles : le panneau fait croître le courant de la bobine par le transistor ; pendant ce temps, la sortie n’est alimentée que par le condensateur.

### Q38
> [!INDICATION]
> Quelle tension constante est appliquée à la bobine dans le premier circuit équivalent ?

#### Solution

Avec $i_L$ compté du panneau vers A, la tension de la bobine en convention récepteur est $L\,di_L/dt$. La borne amont est à $V_{ps}$, la borne aval à zéro. L’intégration de la pente constante $V_{ps}/L$ entre 0 et $t$ donne

$$\boxed{i_L(t)=i_{L,\min}+\frac{V_{ps}}{L}\,t}.$$

Le courant croît linéairement ; il atteint son maximum à la fin de cette phase. Il ne repart pas nécessairement de zéro au début d’une période.

### Q39
> [!INDICATION]
> Pendant la coupure de la diode, écrire la loi des nœuds du côté sortie et comparer la durée de décharge à la constante de temps.

#### Solution

Aucun courant ne vient de l’entrée. En comptant positivement les courants de B vers le retour, la loi des nœuds s’écrit

$$C\frac{dv_s}{dt}+\frac{v_s}{R}=0.$$

La solution est exponentielle de constante de temps **$\tau=RC$**. À la fin de la phase active, la fraction de tension perdue est $1-\exp[-\alpha T/(RC)]$. Elle est très faible si $\alpha T/(RC)\ll1$.

En roue libre, le membre de droite de la loi des nœuds devient $i_D\geq0$. À tension égale, la décroissance est donc au plus celle de la décharge libre. Le minimum qui suit un maximum est atteint en au plus une période, ce qui borne la chute relative par $1-\exp[-T/(RC)]$. Une condition suffisante est

$$\boxed{RC\gg T\,,\qquad\text{soit }C\gg T/R}.$$

Le condensateur joue alors le rôle de réservoir de charge pour la sortie. La tension est modélisée comme quasi constante pendant une période, sans supposer que le courant du condensateur soit nul à tout instant.

**III.B.2) Phase de roue libre : $\alpha T\leq t<T$**

### Q40
> [!INDICATION]
> Remplacer chaque interrupteur idéal par un fil ou par une coupure. Suivre ensuite le chemin du courant qui sort de la bobine.

#### Solution

À l’ouverture du transistor, le courant de la bobine continue de circuler dans le sens panneau–sortie. Dans la phase spécifiée, la diode est passante et relie A à B. Le circuit équivalent est

```text
(+Vps) ── L ── A ── fil (D) ── B ──┬── C ── 0
                                   └── R ── 0
               Tr ouvert entre A et 0
```

**La sortie $R$ en parallèle avec $C$ reçoit le courant de la branche panneau–bobine.** La bobine voit maintenant la différence entre la tension d’entrée et la tension de sortie.

### Q41
> [!INDICATION]
> Reprendre la même orientation pour le courant de la bobine. Quelle est l’origine du temps de la seconde rampe ?

#### Solution

Dans cette configuration, A est au potentiel $v_s$. On a donc $L\,di_L/dt=V_{ps}-v_s$. La pente est négative puisque $v_s>V_{ps}$. En tenant $v_s$ pour constante grâce à la capacité de sortie et en partant du maximum atteint à l’instant $\alpha T$,

$$\boxed{i_L(t)=i_{L,\max}+\frac{V_{ps}-v_s}{L}(t-\alpha T)}.$$

Le facteur $t-\alpha T$ assure la continuité de $i_L$. Écrire simplement $t$ ici déplacerait le niveau de toute la seconde rampe.

**III.B.3) Valeurs moyennes sur une période**

### Q42
> [!INDICATION]
> L’ondulation crête-à-crête est positive. La calculer une fois sur la rampe montante, puis sur la rampe descendante en utilisant la périodicité.

#### Solution

En phase active, la variation « fin moins début » est positive. La pente est multipliée par $\alpha T$, d’où

$$\boxed{i_{L,\max}-i_{L,\min}=\frac{V_{ps}}{L}\alpha T}.$$

En roue libre, le courant retourne à $i_L(T)=i_L(0)=i_{L,\min}$. La variation algébrique est négative ; pour l’ondulation, on prend la perte de courant en valeur absolue. Cela donne une seconde expression :

$$\boxed{i_{L,\max}-i_{L,\min}=\frac{v_s-V_{ps}}{L}(1-\alpha)T}.$$

Ces égalités ne supposent pas que les deux durées soient égales. C’est l’amplitude parcourue, non la pente, qui doit être la même sur les deux rampes.

### Q43
> [!INDICATION]
> Placer les instants de commutation sur l’axe du temps avant de porter les extrema du courant.

#### Solution

Le chronogramme schématique sur deux périodes relie les extrema par des segments de droite.

```text
       iL ↑
  iL,max  │           ●                   ●
          │        ╱    ╲              ╱    ╲
          │     ╱          ╲        ╱          ╲
  iL,min  ●                   ●                   ●
          └───────────┬───────┬───────────┬───────┬──→ t
          0           αT      T           T+αT    2T
```

La pente de montée est $V_{ps}/L$, celle de descente $(V_{ps}-v_s)/L$. L’allure est triangulaire, généralement dissymétrique, sans saut aux commutations. Le signal rectangulaire est la **commande du transistor**, pas le courant dans la bobine.

### Q44
> [!INDICATION]
> Intégrer la tension d’une bobine idéale sur une période. Retrouver la même moyenne en pondérant les deux tensions de phase.

#### Solution

En convention récepteur, l’intégrale de $v_L$ vaut $L$ fois la variation de courant. Sur une période établie,

$$\boxed{\langle v_L\rangle=\frac{L}{T}\big[i_L(T)-i_L(0)\big]=0}.$$

Ce résultat est exact pour la bobine idéale. Sa tension est $V_{ps}$ pendant la fraction $\alpha$ du temps et $V_{ps}-v_s$ pendant le reste. Si l’ondulation de $v_s$ est négligeable, la moyenne de ces tensions donne

$$0=\alpha V_{ps}+(1-\alpha)(V_{ps}-v_s).$$

On obtient dans cette approximation

$$\boxed{\langle v_s\rangle=\frac{V_{ps}}{1-\alpha}}.$$

> [!METHODE]
> L’intégrale de la tension d’une bobine sur une période est nulle lorsque son courant est périodique. C’est une façon rapide de retrouver le gain de nombreux convertisseurs sans calculer le niveau moyen du courant.

### Q45
> [!INDICATION]
> Comparer le gain en tension à l’unité, puis isoler le rapport cyclique. Vérifier que la valeur trouvée est admissible.

#### Solution

Le gain est l’inverse de $1-\alpha$. Pour un rapport cyclique strictement compris entre zéro et un, ce gain dépasse l’unité : **la conversion est survoltrice**. Le transistor est fermé pendant une partie de chaque période, d’où le terme de hacheur.

Avec une tension de panneau de $72\ \mathrm V$ et une tension de sortie visée de $350\ \mathrm V$,

$$\boxed{\alpha=1-\frac{72}{350}\simeq0{,}794}.$$

On obtient **environ 79 % de temps de fermeture** et 21 % de temps de transfert par la diode. Ce calcul règle la tension idéale ; le contrôle d’un courant de charge réel demanderait aussi un modèle de la batterie autre que la seule résistance donnée ici.

## Bilan

- **Suivre une mole d’électrons** permet de passer des demi-équations à une capacité et à une masse. Énoncer le sens de fonctionnement évite de confondre charge et décharge.
- **Fixer les frontières et les instants du bilan** est déterminant en thermique : la hausse pendant l’explosion n’inclut pas le préchauffage ; la puissance prise par l’air se calcule entre son entrée et sa sortie.
- **Distinguer une grandeur calculée d’une lecture graphique** : un temps de relaxation se lit sur un écart à l’ambiante, une énergie d’activation sur une pente, une puissance de pointe sur le sommet d’une courbe.
- **En conversion de puissance**, les circuits équivalents donnent les pentes du courant et la périodicité fixe le gain en tension. Le contrôle le plus simple consiste à retrouver le même gain par l’égalité des ondulations et par la moyenne de la tension de la bobine.
