# Centrale-Supélec MP — Physique-chimie 2 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

Comment enregistrer la hauteur des vagues avec un capteur qui, comme la bouée, risque de basculer ? Le sujet distingue deux problèmes : maintenir **un axe de mesure vertical** et connaître **l'orientation de la coque par rapport à cet axe**. Ils sont traités par des dispositifs différents.

| Partie | Questions | Travail principal |
|---|---:|---|
| I. Prévention de la corrosion | 1–13 | Passer d'une prédiction thermodynamique à un courant de corrosion, puis à une perte d'épaisseur |
| II. La plateforme stabilisatrice | 14–30 | Modéliser les forces en immersion ; distinguer le réglage statique de la réponse dynamique |
| III. Traitement du signal | 31–35 | Choisir un passe-bas et raisonner sur des fréquences échantillonnées |
| IV. Mesure de l'inclinaison de la bouée | 36–47 | Exploiter une carte de champ, puis traduire un flux en tension mesurable |

**Organisation des quatre heures.** Une répartition possible est de réserver 55 minutes à I, 75 à II, 30 à III, 65 à IV et 15 à la relecture. Les raisonnements de Q14–Q19, les fonctions de transfert de Q27–Q29 et les équations de Q44–Q47 sont accessibles sans réussir toutes les lectures graphiques. La partie IV.A demande surtout de bien choisir les axes, les profils et les surfaces ; sur le sujet original, il n'est pas demandé de calculer le champ d'une spire.

**Utilisation de ce guide.** Essayer d'abord la question avec sa première indication. Les valeurs magnétiques données en solution sont recalculées à partir des paramètres du sujet : les courbes elles-mêmes ne sont pas rendues dans l'extraction. À l'inverse, une courbe de polarisation expérimentale ne peut pas être reconstruite à partir des seules dimensions de ses axes.

## Partie I — Prévention de la corrosion

Le diagramme potentiel-pH dit **quelles transformations sont possibles**. Pour connaître leur vitesse ou dimensionner une protection, il faut ensuite utiliser les courbes courant-potentiel.

### I.A — Thermodynamique de la corrosion du fer

### Q1
> [!INDICATION]
> Classer les six espèces par degré d'oxydation du fer. Ne pas confondre la charge de l'ion entier avec le degré d'oxydation de son atome de fer.

> [!INDICATION]
> Dans chaque famille, rechercher quelle forme est favorisée par l'addition de base à une solution acide.

#### Solution

Le métal est au degré 0. Dans $\mathrm{Fe(OH)_2}$, les deux ions hydroxyde correspondent au degré II. Dans $\mathrm{HFeO_2^-}$, le bilan des degrés d'oxydation donne aussi II : à celui du fer s'ajoutent $+1$ pour H et $-4$ pour les deux O. Enfin, $\mathrm{FeOOH}$ contient le fer au degré III.

Les formes réduites sont stables vers les potentiels négatifs. On complète donc la figure A ainsi :

- **En bas :** $\mathrm{Fe(s)}$.
- **Entre le métal et les formes ferriques :** $\mathrm{Fe^{2+}(aq)}$ du côté acide, $\mathrm{Fe(OH)_2(s)}$ en milieu alcalin, puis $\mathrm{HFeO_2^-(aq)}$ à l'extrémité très basique.
- **En haut :** $\mathrm{Fe^{3+}(aq)}$ très à gauche, $\mathrm{FeOOH(s)}$ à droite de son domaine.

> [!METHODE]
> Une frontière verticale sépare des espèces dont la transformation ne met pas en jeu d'électrons. Elle peut séparer un ion d'un précipité : « verticale » n'est pas synonyme de « frontière entre deux ions ».

### Q2
> [!INDICATION]
> Pour la frontière métal/ion, la concentration de tracé est-elle la concentration standard ? Pour l'autre frontière, écrire l'équilibre de dissolution du solide.

#### Solution

Repérons par $E_f$ le palier séparant le fer métallique de $\mathrm{Fe^{2+}}$. La réduction met en jeu deux électrons et l'activité du métal pur vaut 1. En assimilant l'activité de l'ion à $C_{\rm tra}/c^\circ$, il vient
$$E_f=E^\circ+\frac{0{,}06\ \mathrm V}{2}\log_{10}(C_{\rm tra}/c^\circ).$$
Le logarithme vaut $-6$ : le potentiel lu est inférieur de $0{,}18\ \mathrm V$ au potentiel standard. Le résultat à appliquer à l'ordonnée lue est donc
$$\boxed{E^\circ=E_f+0{,}18\ \mathrm V}.$$

Notons $p$ le pH où l'on passe de l'ion ferreux à l'hydroxyde solide. À la limite de précipitation,
$$K_s=a_{\mathrm{Fe^{2+}}}a_{\mathrm{OH^-}}^2.$$
Or $-\log_{10}a_{\mathrm{Fe^{2+}}}=6$ et $\mathrm{pOH}=14-p$. On en déduit
$$\boxed{\mathrm pK_s=6+2(14-p)=34-2p}.$$
Les positions du palier et de la verticale ne figurent pas dans le texte extrait. Un potentiel standard tabulé ou le produit de solubilité d'une autre table ne serait pas une détermination à partir de A.

### Q3
> [!INDICATION]
> Équilibrer la réduction de l'oxyhydroxyde en milieu acide. Dans Nernst, compter les protons par électron échangé.

#### Solution

Les deux oxygènes de $\mathrm{FeOOH}$ donnent deux molécules d'eau. Il manque donc trois protons du côté du solide. Le fer ferrique gagne un électron :
$$\mathrm{FeOOH(s)}+3\mathrm{H^+}+e^-\rightleftharpoons\mathrm{Fe^{2+}}+2\mathrm{H_2O}.$$
La relation de Nernst s'écrit
$$E=E^\circ+0{,}06\ \mathrm V\,\log_{10}\!\left(\frac{a_{\mathrm{H^+}}^3}{a_{\mathrm{Fe^{2+}}}}\right).$$
Le dénominateur est fixé sur la frontière ; $\log_{10}a_{\mathrm{H^+}}=-\mathrm{pH}$. La **pente est $-0{,}18\ \mathrm V$ par unité de pH**. Le signe se vérifie physiquement : ajouter des protons favorise la réduction, donc augmente le potentiel du couple.

### Q4
> [!INDICATION]
> Se placer au pH imposé près de la frontière supérieure de stabilité de l'eau. Identifier le produit final contenant le fer avant d'équilibrer la réaction.

#### Solution

À pH 7, le dioxygène est un oxydant pour le fer métallique. Au potentiel élevé associé au couple $\mathrm{O_2/H_2O}$, la forme stable du fer est le solide ferrique $\mathrm{FeOOH}$. Chaque fer cède trois électrons et chaque dioxygène en accepte quatre. Il faut donc quatre fers pour trois dioxygènes. L'ajustement des hydrogènes conduit à
$$\boxed{4\mathrm{Fe(s)}+3\mathrm{O_2}+2\mathrm{H_2O}\longrightarrow4\mathrm{FeOOH(s)}}.$$
C'est le bilan vers le produit thermodynamiquement stable, pas nécessairement la description d'une unique étape sur le métal.

### I.B — Cinétique de la corrosion de l'acier

### Q5
> [!INDICATION]
> Distinguer la paire de bornes entre lesquelles on impose une tension et la paire d'électrodes entre lesquelles on fait passer le courant.

#### Solution

On utilise un potentiostat. Les trois connexions sont les suivantes :

```text
Borne travail         ── acier de surface exposée S
Borne référence       ── ECS, jonction au voisinage de l'acier
Borne contre-électrode ── platine
          Les trois électrodes plongent dans le même bain salin.
```

Le bain est à pH 8,2 et saturé en dioxygène. Le potentiostat compare la différence de potentiel **acier moins ECS** à une consigne variable. Pour obtenir cette valeur, il fait passer un courant dans le circuit **acier–bain–platine**. Le courant mesuré dans ce circuit est celui de l'électrode de travail ; le courant prélevé par la borne de référence est pratiquement nul.

On enregistre $I$ et le potentiel imposé, puis on divise $I$ par $S$. L'ordonnée obtenue est positive quand le bilan à l'électrode de travail est une oxydation.

> [!PIEGE]
> Faire débiter l'ECS à la place du platine compromettrait sa fonction de référence. Brancher simplement un générateur entre l'acier et le platine ne contrôlerait pas, à lui seul, le potentiel de l'acier par rapport à l'ECS.

### Q6
> [!INDICATION]
> Partir du signe de $j$. Du côté cathodique, chercher un réactif dissous peu concentré, puis un réactif qui ne risque pas de manquer au voisinage du métal.

#### Solution

**En (a)**, l'acier fournit des électrons : $\mathrm{Fe(s)}\longrightarrow\mathrm{Fe^{2+}}+2e^-$. Il s'agit de la branche anodique de l'acier.

**En (b)**, le dioxygène consomme les électrons :
$$\mathrm{O_2}+2\mathrm{H_2O}+4e^-\longrightarrow4\mathrm{OH^-}.$$
Lorsque sa concentration à la surface devient très faible, augmenter la polarisation cathodique ne le fait pas arriver plus vite. On observe un palier.

**En (c)**, une autre réduction devient importante :
$$2\mathrm{H_2O}+2e^-\longrightarrow\mathrm{H_2}+2\mathrm{OH^-}.$$
L'écriture avec l'eau convient à pH 8,2 ; c'est bien le couple usuellement noté $\mathrm{H^+/H_2}$. La réduction du dioxygène ne s'est pas arrêtée : les courants partiels s'ajoutent.

### Q7
> [!INDICATION]
> Écrire d'abord le potentiel d'équilibre du couple hydrogène. Avant de le soustraire au potentiel expérimental, mettre les deux potentiels sur la même échelle.

#### Solution

Pour une pression d'hydrogène égale à la pression standard, Nernst donne, par rapport à l'ESH,
$$E_{\rm eq}=-0{,}06\ \mathrm V\times8{,}2=-0{,}492\ \mathrm V.$$
L'ECS est à $+0{,}25\ \mathrm V$ sur cette même échelle. Le potentiel d'équilibre exprimé comme l'abscisse de la figure 2 est donc **$-0{,}742\ \mathrm V$**.

Soit $U_H$ l'abscisse où l'on repère expérimentalement l'apparition d'un courant d'hydrogène appréciable, au départ du palier de dioxygène. La surtension signée est
$$\boxed{\eta_c=U_H-(-0{,}742\ \mathrm V)}.$$
Par exemple, à l'abscisse voisine de $-0{,}90\ \mathrm V$ qu'indique la région (c), $\eta_c\simeq-0{,}16\ \mathrm V$. Cela situe l'échelle de surtension à un dixième de volt. Le repère de la branche n'est pas une mesure précise de son seuil ; le trait expérimental serait nécessaire pour affiner ce dernier.

> [!PIEGE]
> Une surtension cathodique est négative avec la convention $E-E_{\rm eq}$. Sa valeur absolue est parfois annoncée comme une « surtension de dégagement » positive : préciser la convention.

### Q8
> [!INDICATION]
> Sur chaque courbe, rechercher où une modification du potentiel n'entraîne presque plus de modification du courant de réduction.

#### Solution

Il faut entourer la **partie quasi horizontale à courant négatif**. En allant du potentiel de corrosion vers les potentiels décroissants, on atteint ce palier avant la plongée liée à l'hydrogène. On répète la construction pour les trois vitesses, même si la hauteur et l'étendue du palier changent.

Le niveau le moins négatif correspond à l'eau au repos ; le plus négatif, à $5\ \mathrm{m\,s^{-1}}$. Il n'y a pas à entourer le passage de chaque courbe par $j=0$ : ce passage exprime une compensation de courants, pas une limitation de transport.

### Q9
> [!INDICATION]
> Comparer deux expériences à même concentration en dioxygène au loin mais avec des renouvellements différents de la solution au contact de l'électrode.

#### Solution

À la surface où la réduction est rapide, le dioxygène est appauvri. Une couche de liquide sépare cette surface de la solution non appauvrie. En augmentant la vitesse d'écoulement, on réduit l'épaisseur sur laquelle s'établit la différence de concentration. Le gradient de concentration et le flux de dioxygène vers le métal augmentent.

Chaque molécule de dioxygène peut accepter quatre électrons. Le courant partiel cathodique accessible augmente donc en valeur absolue. En corrosion libre, les électrons ne quittent pas la pièce par un circuit extérieur : l'oxydation du fer doit les fournir au même rythme. **Le courant de corrosion et la vitesse de dissolution augmentent**, comme dans le tableau 1.

### I.C — Protection par anode sacrificielle

### Q10
> [!INDICATION]
> Suivre un électron depuis l'atome qui le cède jusqu'à l'espèce qui le capte. Séparer son trajet dans le métal des trajets des espèces dans l'eau.

#### Solution

Du côté **aluminium**, le métal $\mathrm{Al(s)}$ se transforme en $\mathrm{Al^{3+}(aq)}$, ion qui s'éloigne de la surface dans l'eau. L'oxydation libère trois électrons par atome.

Sur la **liaison métallique**, inscrire $e^-$ dans le sens aluminium $\to$ acier. Du côté **acier**, le dioxygène dissous arrive à la surface et reçoit des électrons. Avec l'eau, il produit des ions $\mathrm{OH^-}$ qui repartent dans la solution. Les étiquettes correspondant aux réactifs cathodiques sont donc $\mathrm{O_2(aq)}$ et, si elle est représentée, $\mathrm{H_2O}$ ; l'étiquette du produit cathodique est $\mathrm{OH^-(aq)}$.

Le dessin exact des cadres manque, mais ces sens de transfert fixent leur affectation physique. Le mécanisme protège l'acier non en empêchant tout courant à sa surface, mais en lui faisant jouer le rôle de **cathode**.

### Q11
> [!INDICATION]
> Les deux métaux en contact ont un potentiel commun. Écrire la conservation de la charge pour l'ensemble, sans supposer que chaque métal est individuellement au potentiel de corrosion libre.

> [!INDICATION]
> Pour obtenir une intersection lisible sur un même demi-plan, changer le signe d'une des deux courbes.

#### Solution

Soit $U_*$ le potentiel du couple. À l'abandon, aucun courant ne sort de l'ensemble ; les intensités vérifient $I_{\rm Al}+I_{\rm acier}=0$. Les deux surfaces étant ici égales, on peut diviser par leur valeur commune et écrire
$$\boxed{j_{\rm Al}(U_*)=-j_{\rm acier}(U_*)=j_{\rm corr}>0}.$$
On trace donc le symétrique de la partie négative de la courbe de l'acier par rapport à l'axe horizontal. Son intersection avec la branche anodique de l'aluminium donne **en abscisse** le potentiel du couple et **en ordonnée** la densité cherchée.

Le trait de la figure 2 manque. On peut proposer une échelle numérique en explicitant une hypothèse : si l'acier couplé réduit le dioxygène sur son palier et si, en eau immobile, c'est déjà ce transport qui fixe sensiblement le courant de corrosion libre, la valeur $1{,}79\times10^{-5}\ \mathrm{A\,cm^{-2}}$ du tableau situe le courant cherché **vers $2\times10^{-5}\ \mathrm{A\,cm^{-2}}$**. Sans ces hypothèses, le tableau ne remplace pas la construction.

> [!PIEGE]
> Chercher l'intersection des deux courbes **signées** sans en retourner une revient à égaler les courants au lieu d'annuler leur somme.

### Q12
> [!INDICATION]
> Relier la charge transférée au nombre de moles d'électrons, puis à la masse de métal. La surface figure aussi dans l'expression du volume perdu.

#### Solution

Pendant $\Delta t$, la charge fournie est $j_{\rm corr}S\Delta t$. La réaction de l'anode libère trois moles d'électrons par mole d'aluminium, donc
$$n_{\rm Al}=\frac{j_{\rm corr}S\Delta t}{3\mathcal F}.$$
Le volume disparu vaut $n_{\rm Al}M_{\rm Al}/\rho_{\rm Al}$. En le divisant par $S$, on trouve l'épaisseur moyenne consommée :
$$\boxed{\Delta e_{\rm Al}=\frac{M_{\rm Al}}{3\mathcal F\rho_{\rm Al}}\,j_{\rm corr}\Delta t}.$$

Le coefficient vaut $3{,}43\times10^{-11}\ \mathrm{m^3\,C^{-1}}$ pour $M_{\rm Al}=0{,}0270\ \mathrm{kg\,mol^{-1}}$. Une année représente environ $3{,}16\times10^7\ \mathrm s$ et $10^{-5}\ \mathrm{A\,cm^{-2}}$ représente $0{,}10\ \mathrm{A\,m^{-2}}$. On obtient donc **$0{,}108\ \mathrm{mm}$ par an pour chaque tranche de $10^{-5}\ \mathrm{A\,cm^{-2}}$**. L'estimation de Q11 donne environ **$0{,}2\ \mathrm{mm}$ en une année** ; la règle de conversion reste utilisable avec toute lecture plus précise de la courbe.

### Q13
> [!INDICATION]
> Comparer les épaisseurs sur une même durée. Revenir ensuite à la seule hypothèse géométrique qui autorisait le passage des intensités aux densités en Q11.

#### Solution

Le modèle à surfaces égales donne environ $0{,}6\ \mathrm{mm}$ en trois ans, à comparer à $3\ \mathrm{cm}$, non à $3\ \mathrm{mm}$. Inversement, user $30\ \mathrm{mm}$ en trois ans demanderait une perte de $10\ \mathrm{mm}$ par an. D'après Q12, la densité anodique équivalente serait d'environ **$9{,}2\times10^{-4}\ \mathrm{A\,cm^{-2}}$**.

Pour un diamètre de $0{,}70\ \mathrm m$, la sphère entière présente une surface $\pi D^2\simeq1{,}54\ \mathrm{m^2}$, alors que $30\ \mathrm{cm^2}$ ne représentent que $0{,}0030\ \mathrm{m^2}$. Le rapport à la surface d'une anode est de l'ordre de 500. Le bilan correct est
$$j_{\rm Al}=\frac{S_{\rm acier,actif}}{S_{\rm anodes}}\,|j_{\rm acier}|.$$
Un même courant total est concentré sur une surface anodique bien plus faible que la surface de coque qu'elle protège. La densité anodique peut donc être bien supérieure à celle du modèle.

On ne doit pas multiplier aveuglément la perte de Q12 par 500 : une partie de la sphère émerge, la surface réellement active n'est pas connue, il peut y avoir plusieurs anodes et le potentiel commun lui-même s'ajuste. Enfin, une échéance d'entretien n'est pas une date mesurée de disparition complète de l'aluminium.

## Partie II — La plateforme stabilisatrice

Il y a deux modèles successifs. Dans le premier, on règle **l'orientation statique du disque** grâce à la répartition des masses. Dans le second, on étudie **l'angle du fil** comme celui d'un pendule soumis aux accélérations de la bouée.

### II.A — Flottabilité

### Q14
> [!INDICATION]
> Comparer le poids du solide au poids du volume de liquide qu'il remplace. Commencer lorsque le solide est entièrement sous la surface.

#### Solution

Le poids $\rho V\vec g$ est dirigé vers le bas. La poussée d'Archimède $-\rho_\ell V\vec g$ est dirigée vers le haut. Pour un solide homogène dans un liquide homogène, le centre de masse du solide et celui du liquide déplacé ont la même position. Le bilan initial est donc une force
$$\vec F=(\rho-\rho_\ell)V\vec g.$$

- **$\rho>\rho_\ell$ :** le solide lâché au repos descend.
- **$\rho<\rho_\ell$ :** il remonte. Une fois partiellement émergé, le volume déplacé diminue jusqu'à ce que $\rho_\ell V_{\rm immergé}=\rho V$ à l'équilibre.
- **$\rho=\rho_\ell$ :** il n'existe pas de tendance à monter ou à descendre ; le solide peut rester au repos entièrement immergé.

### Q15
> [!INDICATION]
> Écrire l'équilibre d'une petite masse de liquide dans le nouveau référentiel. Quel champ uniforme joue maintenant le rôle de la pesanteur ?

#### Solution

Dans $\mathcal R$, référentiel en translation d'accélération $\vec a_e$, il faut ajouter la force d'inertie $-\mathrm dm\,\vec a_e$ à la pesanteur subie par une parcelle de masse $\mathrm dm$. Comme la parcelle y est au repos, le bilan de ses forces donne
$$\nabla p=\rho_\ell(\vec g-\vec a_e).$$

Pour trouver la résultante de pression sur le solide, on peut imaginer remplir son volume avec le liquide : les pressions sur la frontière sont les mêmes, et elles équilibreraient exactement le poids et la force d'inertie de ce liquide. Par conséquent,
$$\boxed{\vec\Pi=-m_{\rm déplacé}(\vec g-\vec a_e)}.$$
La ligne d'action passe par le centre de masse du fluide remplacé. Il n'est pas nécessaire que $\vec a_e$ soit verticale : la poussée n'est alors pas verticale non plus.

### II.B — Horizontalité statique de la plateforme

### Q16
> [!INDICATION]
> Pour chaque partie homogène, regrouper le poids et la poussée en une seule force avant de calculer les moments.

#### Solution

En $G_i$, la somme des deux forces vaut $(\rho_i-\rho_\ell)V_i\vec g$. Il est utile d'introduire une masse apparente **algébrique**
$$\delta m_i=(\rho_i-\rho_\ell)V_i.$$
La partie 0 a ici exactement la densité du liquide ; sa masse apparente est nulle, quelle que soit la position de $G_0$. La partie 1 a une masse apparente négative et la partie 2 une masse apparente positive. On obtient
$$\boxed{\vec R=(\delta m_1+\delta m_2)\vec g}.$$
Le moment de chaque force est le produit vectoriel du bras de levier allant de $C$ à son point d'application par la force :
$$\boxed{\vec\Gamma_C=(\delta m_1\overrightarrow{CG_1}+\delta m_2\overrightarrow{CG_2})\wedge\vec g}.$$
La question porte sur la pression et la pesanteur. Même si l'on ajoute la tension dans le calcul du moment, elle n'apporte aucun terme puisqu'elle est appliquée en $C$.

### Q17
> [!INDICATION]
> La question porte sur la flottabilité d'ensemble, pas encore sur l'orientation. Faut-il annuler une force ou un moment ?

#### Solution

Il ne doit subsister ni tendance globale à monter ni tendance globale à descendre : la résultante pression plus poids doit s'annuler. À partir de Q16, on trouve $\delta m_1=-\delta m_2$, soit
$$\boxed{(\rho_\ell-\rho_1)V_1=(\rho_2-\rho_\ell)V_2}.$$
Les deux membres sont positifs : le défaut de masse de la partie légère compense l'excès de masse de la partie lourde par rapport aux volumes de liquide correspondants. Cela ne dit pas que leurs forces ont la même droite d'action.

### Q18
> [!INDICATION]
> Substituer la condition de Q17 dans le moment. Regrouper les deux vecteurs position avant de prendre le produit vectoriel.

#### Solution

Posons $M_m=(\rho_2-\rho_\ell)V_2$. La force en $G_2$ vaut $M_m\vec g$ ; celle en $G_1$ vaut $-M_m\vec g$. Le moment en $C$ est donc proportionnel à $\overrightarrow{CG_2}-\overrightarrow{CG_1}$, qui n'est autre que $\overrightarrow{G_1G_2}$ :
$$\boxed{\vec\Gamma_C=M_m\overrightarrow{G_1G_2}\wedge\vec g}.$$
La masse $M_m$ est **positive**. Le point $C$ n'intervient plus dans l'expression finale, comme il se doit pour un couple de deux forces opposées.

### Q19
> [!INDICATION]
> Chercher un système électrostatique globalement neutre mais sensible à l'orientation d'un champ uniforme.

#### Solution

Prenons deux charges solidaires $-q$ et $+q$, disposées respectivement en $G_1$ et $G_2$. Dans un champ électrique uniforme, elles subissent $-q\vec E$ et $+q\vec E$. La somme est nulle mais le couple est $\vec p\wedge\vec E$, avec $\vec p=q\overrightarrow{G_1G_2}$.

| Dipôle électrostatique | Plateforme compensée |
|---|---|
| Charge négative en $G_1$ | Masse apparente négative en $G_1$ |
| Charge positive en $G_2$ | Masse apparente positive en $G_2$ |
| $q$ | $M_m$ |
| Champ extérieur $\vec E$ | Champ de pesanteur $\vec g$ |
| Moment dipolaire $\vec p$ | $M_m\overrightarrow{G_1G_2}$ |

L'analogie concerne les **masses apparentes**, non les masses matérielles : aucune partie de la plateforme n'a une masse réelle négative.

### Q20
> [!INDICATION]
> Le couple nul donne deux sens possibles. Déplacer légèrement la partie lourde vers la droite puis vers la gauche pour départager les deux équilibres.

#### Solution

À l'équilibre, $\overrightarrow{G_1G_2}$ est colinéaire à $\vec g$. La partie légère est poussée vers le haut et la partie lourde vers le bas. Autour de la position où $G_2$ est **sous** $G_1$, voici les deux perturbations :

```text
Décalage de G2 vers la droite     Décalage de G2 vers la gauche
G1 ↑                                        ↑ G1
    ╲                                       ╱
     G2 ↓                              ↓ G2
couple dans le sens horaire       couple dans le sens antihoraire
```

Chaque couple tend à réaligner $G_2$ sous $G_1$. On peut le contrôler aussi avec l'énergie potentielle
$$E_p=-M_m G_1G_2\,g\cos\alpha+\mathrm{constante},$$
où $\alpha$ est l'angle entre le vecteur allant de $G_1$ à $G_2$ et la pesanteur. Le minimum est obtenu pour $\alpha=0$. **Le vecteur stable a la même direction et le même sens que $\vec g$** ; la configuration inversée est un maximum d'énergie.

### Q21
> [!INDICATION]
> Quand on enfonce la vis, modifie-t-on surtout la quantité totale de métal ou l'endroit où il se trouve ?

#### Solution

Le déplacement de la vis redistribue latéralement la masse métallique. Il déplace ainsi le centre de la contribution lourde par rapport à celui de la contribution légère. Le couple de Q18 tend toujours à placer la droite joignant ces centres à la verticale ; en revanche, **l'orientation du disque pour laquelle cette condition est réalisée** dépend du réglage de la vis.

On règle donc la vis jusqu'à ce que, disque horizontal, le centre lourd soit à l'aplomb et au-dessous du centre léger. C'est un réglage de niveau statique de la plateforme et de l'axe sensible de l'accéléromètre.

### II.C — Oscillations du pendule et longueur effective

### Q22
> [!INDICATION]
> Faire deux colonnes : ce qui intervient dans le moment cinétique et ce qui intervient dans le moment des forces. Les masses à utiliser ne sont pas les mêmes.

#### Solution

Dans ce nouveau modèle, la masse $\rho_0V_0$ est un peu plus grande que la masse de liquide déplacé ; le poids apparent vaut $m_{\rm app}g$ et ramène le pendule vers la verticale basse. L'entraînement du fluide modifie, lui, l'inertie : le moment cinétique autour de l'axe de rotation est $m_{\rm eff}\ell^2\dot\theta$.

Le moment de la tension en $O$ est nul et celui du poids apparent est un moment de rappel. Le théorème du moment cinétique donne
$$m_{\rm eff}\ell^2\ddot\theta=-m_{\rm app}g\ell\sin\theta.$$
Pour $|\theta|\ll1$ radian, $\sin\theta\simeq\theta$. En divisant par l'inertie,
$$\boxed{\ddot\theta+\frac{m_{\rm app}g}{m_{\rm eff}\ell}\theta=0}.$$
L'écriture $\omega_0^2=g/\ell_{\rm eff}$ identifie
$$\boxed{\ell_{\rm eff}=\ell\,\frac{m_{\rm eff}}{m_{\rm app}}}.$$

> [!PIEGE]
> Affecter $m_{\rm eff}$ au poids ferait disparaître une partie essentielle de l'effet recherché. Le liquide entraîné augmente le coût cinétique du mouvement ; il n'alourdit pas le pendule suspendu dans le bilan du poids.

### Q23
> [!INDICATION]
> Exprimer les deux masses comme des multiples de $\rho_0V_0$. Comparer ensuite des périodes, et non des pulsations au carré.

#### Solution

Comme $\rho_\ell=0{,}99\rho_0$, la masse apparente n'est que $0{,}01\rho_0V_0$. En revanche,
$$m_{\rm eff}=(1+20\times0{,}99)\rho_0V_0=20{,}8\rho_0V_0.$$
La longueur effective est donc 2080 fois la longueur réelle. Dans le vide, le pendule de longueur $\ell$ aurait pour période $2\pi\sqrt{\ell/g}$. Comme la période varie comme la **racine carrée** de la longueur,
$$\boxed{\frac{T_0}{T_{0\,\rm vide}}=\sqrt{2080}\simeq45{,}6}.$$
Le ralentissement résulte de deux effets qui vont dans le même sens : une inertie augmentée et une force de rappel diminuée.

### Q24
> [!INDICATION]
> Inverser la formule de la période du pendule simple. Se demander ensuite à quelle longueur s'applique le résultat obtenu.

#### Solution

Si la période est de $40\ \mathrm s$, un pendule simple dans le vide devrait mesurer
$$g\left(\frac{40\ \mathrm s}{2\pi}\right)^2\simeq398\ \mathrm m.$$
L'équivalence annoncée est donc correcte : elle porte sur la **période**, pas sur les dimensions de la sphère. Pour la plateforme immergée, cette longueur est $\ell_{\rm eff}$. La longueur réelle s'en déduit si l'on admet l'estimation de masse entraînée de Q23 :
$$\boxed{\ell\simeq\frac{398}{2080}\ \mathrm m\simeq19\ \mathrm{cm}}.$$
La valeur de la période ne suffirait pas, à elle seule, à connaître la longueur du fil sans connaître le rapport des masses.

### II.D — Effet stabilisateur

### Q25
> [!INDICATION]
> Appliquer Q15 au liquide, puis écrire séparément la force d'inertie sur le solide. Leurs contributions horizontales sont-elles de même sens ?

#### Solution

Le champ de pesanteur apparent du référentiel lié au centre de la sphère est $\vec g-\vec a$. En utilisant ce champ pour le liquide déplacé,
$$\boxed{\vec\Pi=-\rho_\ell V_0(\vec g-\vec a)}.$$
Il faut encore ajouter sur le solide, de masse **réelle** $\rho_0V_0$, la force d'inertie d'entraînement
$$\boxed{\vec F_{\rm ie}=-\rho_0V_0\vec a}.$$
Il n'y a pas de force de Coriolis car les axes choisis sont parallèles aux axes terrestres. En additionnant ces deux forces et le poids $\rho_0V_0\vec g$, on vérifie que tout se regroupe en $m_{\rm app}(\vec g-\vec a)$. C'est la petite masse apparente qui multiplie aussi la perturbation horizontale.

### Q26
> [!INDICATION]
> Pour éviter une erreur de signe, écrire le vecteur allant du pivot à la masse et le dériver par rapport à $\theta$. Projeter ensuite les forces sur la tangente.

#### Solution

L'angle de la figure est positif quand le pendule se porte vers les $x$ négatifs. Avec $\vec u_z$ vers le haut, le vecteur position du solide est
$$\vec r=-\ell(\sin\theta\,\vec u_x+\cos\theta\,\vec u_z).$$
La tangente unitaire orientée vers les $\theta$ croissants est donc $-\cos\theta\,\vec u_x+\sin\theta\,\vec u_z$. La tension est normale à cette tangente. Le frottement a pour composante tangentielle $-\beta\ell\dot\theta$.

La projection de la force de Q25 fournit l'équation avant approximation :
$$m_{\rm eff}\ell\ddot\theta=m_{\rm app}(a\cos\theta-g\sin\theta)-\beta\ell\dot\theta.$$
Au premier ordre en $\theta$, on remplace le cosinus par 1 et le sinus par l'angle. La division par $m_{\rm eff}\ell$ permet de reconnaître $1/\ell_{\rm eff}$ dans la commande et $\omega_0^2$ dans le rappel :
$$\boxed{\ddot\theta+\frac{\omega_0}{Q}\dot\theta+\omega_0^2\theta=\frac{a(t)}{\ell_{\rm eff}}}.$$
Le coefficient d'amortissement vérifie $\omega_0/Q=\beta/m_{\rm eff}$, donc
$$\boxed{Q=\frac{m_{\rm eff}\omega_0}{\beta}}.$$

> [!METHODE]
> Vérifier le signe à très basse fréquence : si la sphère accélère vers la droite, la verticale apparente du pendule s'incline vers la gauche. Avec l'orientation du sujet, cela correspond bien à $\theta>0$.

### Q27
> [!INDICATION]
> Une fois le transitoire amorti, remplacer dans l'équation différentielle chaque dérivée temporelle par son multiplicateur complexe.

#### Solution

On écrit $\theta(t)=\operatorname{Re}(\theta_m e^{j\omega t})$. Dans l'équation de Q26, la dérivée première contribue par $j\omega\theta_m$ et la dérivée seconde par $-\omega^2\theta_m$. Le second membre a pour amplitude complexe $a_0/\ell_{\rm eff}$. Après factorisation,
$$\boxed{\theta_m=\frac{a_0/\ell_{\rm eff}}{\omega_0^2-\omega^2+j\omega\omega_0/Q}}.$$
Cette quantité est complexe : son module est l'amplitude des oscillations, son argument le déphasage si $a_0$ est choisi réel positif.

### Q28
> [!INDICATION]
> Calculer la réponse statique avant de normaliser. Pour identifier le filtre, comparer les limites à fréquence nulle et à très haute fréquence.

#### Solution

À $\omega=0$, le second membre de l'équation compense simplement le rappel. La déviation vaut $\theta_0=a_0/(\ell_{\rm eff}\omega_0^2)=a_0/g$. En divisant Q27 par cette valeur,
$$\boxed{H(j\omega)=\frac{1}{1-(\omega/\omega_0)^2+j\omega/(Q\omega_0)}}.$$
Le gain à fréquence nulle vaut 1. À haute fréquence, le module décroît comme $(\omega_0/\omega)^2$. Il s'agit donc d'un **passe-bas du second ordre**, éventuellement résonant selon $Q$. La grandeur que l'on filtre ici est la déviation angulaire produite par une accélération horizontale, pas la tension délivrée par l'accéléromètre.

### Q29
> [!INDICATION]
> Dans l'air, reprendre la même équation avec la longueur et l'inertie d'un pendule simple. Que devient le terme proportionnel à la vitesse ?

#### Solution

Dans le modèle sans liquide, on néglige l'effet mécanique de l'air : masse inertielle et masse pesante sont égales. La longueur effective redevient $\ell$, et la dissipation est nulle. En conservant la même normalisation statique, on obtient
$$\boxed{H_1(j\omega)=\frac{1}{1-\ell\omega^2/g}}.$$
La pulsation $\omega_1=\sqrt{g/\ell}$ est particulière : le dénominateur s'annule. Ce n'est pas une amplification physiquement infinie en régime réel ; c'est l'absence de régime harmonique établi borné à la résonance du modèle non amorti.

### Q30
> [!INDICATION]
> Placer les deux fréquences propres par rapport à la bande utile. Pour la valeur maximale, chercher une ordonnée en décibels seulement **dans cette bande**.

> [!INDICATION]
> Le gain porte sur un rapport d'amplitudes. Après conversion du gain, il reste à convertir l'amplitude angulaire de référence des radians en degrés.

#### Solution

Avec le liquide, la fréquence propre vaut environ $0{,}025\ \mathrm{Hz}$. Sans liquide, la longueur trouvée en Q24 donne environ $1{,}1\ \mathrm{Hz}$. Les deux courbes ont un gain statique de $0\ \mathrm{dB}$, mais le décalage des fréquences propres est décisif : le pendule dans l'air suit les perturbations lentes et s'approche de sa résonance au bord supérieur de la bande. Le pendule immergé fonctionne au-dessus de sa fréquence propre dans la bande de houle. L'amortissement régularise sa réponse ; dans la partie haute de la bande, son gain est fortement atténué. L'asymptote à haute fréquence d'un passe-bas du second ordre a pour pente $-40\ \mathrm{dB}$ par décade.

Pour la plateforme immergée, posons $x=f/f_0$. Le carré de l'inverse du module est
$$|H|^{-2}=(1-x^2)^2+(x/Q)^2.$$
Les deux termes sont croissants pour $x\ge1$. Le module est donc maximal sur la bande à $0{,}03\ \mathrm{Hz}$. Si le gain en décibels y vaut $G_{\max}$, le module vaut $10^{G_{\max}/20}$. Avec $a_0=1\ \mathrm{m\,s^{-2}}$, l'amplitude statique est $1/9{,}81$ radian, soit $5{,}84^\circ$. Ainsi,
$$\boxed{|\theta|_{\max}=5{,}84^\circ\,10^{G_{\max}/20}}.$$
Pour $T_0=40\ \mathrm s$, on peut aussi écrire
$$|\theta|_{\max}\simeq\frac{5{,}84^\circ}{\sqrt{0{,}44^2+(1{,}2/Q)^2}}.$$
La courbe de gain n'est pas restituée et $\beta$, donc $Q$, n'est pas chiffré. **$5{,}84^\circ$ est la référence statique, pas la réponse numérique dans la bande.**

## Partie III — Traitement du signal

On change d'objet : il ne s'agit plus de filtrer une perturbation mécanique, mais de supprimer des composantes de la **tension mesurée**. Deux étapes doivent rester distinctes : limiter la bande et choisir une fréquence d'échantillonnage.

### Q31
> [!INDICATION]
> Tester les schémas aux deux extrêmes en remplaçant les condensateurs par leurs modèles à fréquence nulle puis à très haute fréquence.

#### Solution

Il faut laisser passer les fréquences de la houle, inférieures ou égales à environ $1\ \mathrm{Hz}$, et atténuer les fréquences plus hautes : c'est un **passe-bas**. Le schéma correspondant au filtre donné ensuite est le suivant :

```text
Entrée ── R ── nœud A ── R ── sortie
                 │               │
                 C               C
                 │               │
Masse ───────────┴───────────────┴──
```

À fréquence nulle, aucun des condensateurs ne débite. À sortie non chargée, il n'y a pas de chute de tension dans les résistances, donc la sortie reproduit l'entrée. À très haute fréquence, le condensateur entre sortie et masse impose une tension de sortie très faible. **Il faut choisir le dessin présentant cette disposition** ; les symboles ayant disparu, les seuls intitulés « Filtre A », « Filtre B » et « Filtre C » ne permettent pas d'en donner la lettre.

### Q32
> [!INDICATION]
> Calculer l'impédance vue depuis le nœud intermédiaire en regardant vers la masse. La seconde cellule débite-t-elle un courant au travers de la première résistance ?

#### Solution

L'impédance de chaque condensateur est $Z_C=1/(j\omega C)$. Depuis le nœud A, deux chemins rejoignent la masse : le premier condensateur seul et la seconde résistance en série avec le second condensateur. Leur association est
$$Z_p=\left(\frac{1}{Z_C}+\frac{1}{R+Z_C}\right)^{-1}.$$
La tension du nœud A est obtenue par un diviseur entre $R$ et $Z_p$. Puis la sortie est prise aux bornes du second condensateur, alimenté depuis A à travers $R$. Le produit des deux rapports est donc
$$\boxed{H_F=\frac{Z_p}{R+Z_p}\frac{Z_C}{R+Z_C}}.$$
C'est l'expression non simplifiée demandée. Sa simplification donne bien un dénominateur $1+3jRC\omega+(jRC\omega)^2$.

> [!PIEGE]
> Mettre au carré la fonction d'une cellule RC isolée donnerait un coefficient 2 au lieu de 3. Le second étage charge le premier ; il n'y a pas de suiveur entre eux.

### Q33
> [!INDICATION]
> Fixer un critère mesurable pour la coupure. Le coefficient du terme quadratique donne une fréquence propre, pas nécessairement la fréquence à demi-puissance.

#### Solution

Le sujet laisse libre le choix des composants. Un critère raisonnable est de placer l'atténuation de $3\ \mathrm{dB}$ à $1\ \mathrm{Hz}$. Le gain statique vaut 1, donc il faut $|H_F|=1/\sqrt{2}$ à cette fréquence. Avec $x=2\pi fRC$, le dénominateur complexe est $1-x^2+3jx$, d'où
$$|H_F|^{-2}=(1-x^2)^2+9x^2=1+7x^2+x^4.$$
L'équation de coupure est une équation du second degré pour $x_c^2$, dont on garde la racine positive :
$$x_c=\sqrt{\frac{\sqrt{53}-7}{2}}\simeq0{,}374.$$
Il faut donc $RC=x_c/(2\pi f_c)\simeq59{,}6\ \mathrm{ms}$. **Deux résistances de $60\ \mathrm{k\Omega}$ et deux condensateurs de $1{,}0\ \mathrm{\mu F}$** conviennent à cet ordre de précision.

Choisir à la place $2\pi RCf_c=1$ placerait la pulsation propre, mais donnerait un module égal à $1/3$ au sommet de la bande utile. La distinction a ici une conséquence appréciable.

### Q34
> [!INDICATION]
> Une proposition est demandée, pas l'unique équivalent numérique du montage RC. Penser à une opération simple à spécifier sur le spectre d'un bloc d'échantillons réels.

> [!INDICATION]
> Pour transformer ensuite le spectre filtré en un signal réel, traiter de manière symétrique les fréquences positives et négatives.

#### Solution

Choisissons explicitement des blocs de $N=1024$ échantillons. À $10{,}24\ \mathrm{Hz}$, un bloc représente $100\ \mathrm s$ et les fréquences de la transformée discrète sont espacées de $0{,}010\ \mathrm{Hz}$. Il est alors facile de fixer le seuil à $1\ \mathrm{Hz}$ exactement sur une case.

Pour le bloc $b$, calculer, par exemple par FFT,
$$X_m=\sum_{k=0}^{N-1}U_{bN+k}\exp(-2\pi jmk/N).$$
La composante continue est la case 0 et la fréquence $+1\ \mathrm{Hz}$ est la case 100. Une fréquence négative d'indice $-m$ se range en case $N-m$ : la fréquence $-1\ \mathrm{Hz}$ correspond donc à la case 924.

On définit $Y_m$ en recopiant $X_m$ pour $0\le m\le100$ et pour $924\le m\le1023$, et en écrivant zéro pour $101\le m\le923$. Enfin on effectue la transformée inverse :
$$\boxed{U_{S,bN+k}=\frac{1}{1024}\sum_{m=0}^{1023}Y_m\exp(2\pi jmk/1024)}.$$
La symétrie conjuguée du spectre est conservée, donc les valeurs reconstruites sont réelles, aux arrondis près. Le choix de 1024 est un choix de traitement, non une donnée imposée.

> [!METHODE]
> Un masque sur une transformée discrète filtre le prolongement périodique d'un bloc. Pour limiter les effets de bord d'un traitement par blocs d'un signal continu, on peut utiliser des fenêtres et des blocs recouvrants. Il ne faut pas confondre ces effets avec le repliement : si du bruit au-dessus de $5{,}12\ \mathrm{Hz}$ s'est déjà replié dans la bande utile avant le calcul, ce filtre ne peut pas l'y distinguer de la houle.

### Q35
> [!INDICATION]
> Utiliser cette fois la fréquence d'échantillonnage finale. Distinguer l'étendue fréquentielle accessible et le pas entre deux cases du spectre.

#### Solution

Le spectre discret est périodique de période $f_e=2{,}56\ \mathrm{Hz}$. Pour un signal réel, les valeurs aux fréquences opposées sont conjuguées ; pour afficher les amplitudes, la moitié positive suffit. L'intervalle non redondant est donc
$$\boxed{[0\,;\,1{,}28]\ \mathrm{Hz}}.$$
Les 512 échantillons représentent 200 secondes. Le pas entre fréquences est $1/(200\ \mathrm s)=0{,}005\ \mathrm{Hz}$ : les indices de l'intervalle affiché vont de 0 à 256. Dans cet intervalle, on peut faire un zoom de $0{,}03$ à $1\ \mathrm{Hz}$ si l'affichage est uniquement destiné à décrire la houle.

## Partie IV — Mesure de l'inclinaison de la bouée

La paire de bobines produit un champ de direction connue **dans la bouée**. La bobine-sonde mesure la projection de ce champ sur une normale connue **par rapport à la verticale**. C'est cette différence de repères qui rend l'angle accessible.

### IV.A — Champ magnétique produit par des bobines de Helmholtz

### Q36
> [!INDICATION]
> Faire tourner la distribution de courants autour de son axe. Utiliser ensuite un plan méridien et le plan équidistant des deux bobines ; ils n'ont pas la même propriété vis-à-vis des courants.

#### Solution

La rotation autour de l'axe commun transforme la distribution de courants en elle-même. Les composantes cylindriques du champ ne dépendent donc pas de l'azimut. De plus, dans tout plan contenant l'axe, la réflexion inverse le sens de la distribution de courants : c'est un **plan d'antisymétrie des courants**. Le champ magnétique, vecteur axial, est dans ce plan. Il n'y a donc pas une composante azimutale cachée sur la coupe. En faisant tourner toute la carte méridienne et ses flèches, on reconstitue la carte tridimensionnelle.

**Sur l'axe**, aucune direction transversale ne peut être privilégiée : le champ y est axial. Le sens s'obtient en enroulant les doigts de la main droite comme le courant ; le pouce donne ici $+\vec u_3$. **Dans le plan médian** $x_3=0$, la réflexion échange les bobines sans inverser les courants correspondants. Le champ est perpendiculaire à ce plan, donc encore axial.

Pour la construction, placer par exemple une flèche vers $+\vec u_3$ en $\Omega$ et en deux points voisins de l'axe sur celui-ci. Dans le plan médian, les flèches proches de $\Omega$ ont ce même sens ; très loin de l'axe, on est sur le retour du champ et le sens est opposé. La symétrie seule fixe une **direction**, pas le sens en tout point du plan médian.

### Q37
> [!INDICATION]
> Construire un tube dont la paroi latérale est faite de lignes de champ. En faisant tourner une ligne proche de l'axe autour de cet axe, quelle est la forme des sections utiles ?

> [!INDICATION]
> Pour un contrôle numérique, comparer les champs sur deux sections où le tube est mince. L'aire d'une section varie-t-elle comme le rayon ou comme son carré ?

#### Solution

L'équation de Maxwell utilisée est
$$\boxed{\operatorname{div}\vec B=0}.$$
Le flux sortant à travers une surface fermée est nul. Sur la paroi latérale du tube, le champ est tangent ; le flux y est nul. Le flux entrant par une section est donc égal au flux sortant par l'autre. Sur D, on doit observer un tube plus étroit là où le champ est plus fort.

**Construction à faire sur le document.** Choisir la ligne bordant un petit tube autour de l'axe. Mesurer ses distances à l'axe, par exemple dans les plans $z=0$ et $z=0{,}20\ \mathrm m$, avec $z=x_3$. Sur E, relever les valeurs correspondantes de $B_{\rm axe}$. Le produit à comparer entre les deux sections est $B_{\rm axe}\pi h^2$, où $h$ est le rayon local du tube.

**Calcul de secours pour le document extrait.** Pour distinguer les valeurs déductibles de lectures qui seraient fictives, on peut recalculer les champs demandés dans cette partie. Voici une seule quadrature utilisable pour Q37 à Q43. Notons $K=N_1i_1$, $R=R_1$ et $h_\sigma=z-\sigma R/2$ pour chacune des bobines. Le carré de la distance du point $(r,0,z)$ à un élément de cercle repéré par son azimut $t$ est
$$D_\sigma=R^2+r^2-2Rr\cos t+h_\sigma^2.$$

Pour obtenir le champ à partir des équations de Maxwell, on peut construire trois intégrales de type potentiel coulombien, regroupées dans le vecteur auxiliaire
$$\vec P(\vec x)=\frac{\mu_0 K}{4\pi}\sum_{\rm cercles}\oint\frac{\mathrm d\vec\ell'}{|\vec x-\vec x'|}.$$
Composante par composante, l'équation de Poisson donne $-\Delta\vec P=\mu_0\vec J$, de même que pour le potentiel électrostatique d'une distribution donnée. La divergence de $\vec P$ est nulle : l'intégrale qui l'exprime est proportionnelle à l'intégrale de la différentielle de $1/|\vec x-\vec x'|$ sur un tour complet. Alors $\vec B=\operatorname{rot}\vec P$ a une divergence nulle et vérifie $\operatorname{rot}\vec B=\mu_0\vec J$. Il décroît bien loin des circuits.

En prenant ce rotationnel et en paramétrant les deux cercles de rayon $R$, on obtient les composantes utiles :
$$
\begin{pmatrix} B_3\\ B_r\end{pmatrix}
=\frac{\mu_0 K R}{4\pi}\sum_{\sigma=\pm1}
\int_0^{2\pi}\frac{1}{D_\sigma^{3/2}}
\begin{pmatrix} R-r\cos t\\h_\sigma\cos t\end{pmatrix}\,\mathrm dt .
$$
Hors axe, on peut évaluer chaque intégrale en sommant l'intégrande sur un tour à azimuts régulièrement espacés, multiplié par le pas angulaire. **Sur l'axe**, $D_\sigma$ est constant sur chaque cercle et il reste simplement
$$B_{\rm axe}(z)=\frac{\mu_0 K R^2}{2}\sum_{\sigma=\pm1}(R^2+h_\sigma^2)^{-3/2}.$$

Avec $R=0{,}20\ \mathrm m$ et $K=1\ \mathrm A$, on trouve **$4{,}50\ \mathrm{\mu T}$ au centre** et **$2{,}78\ \mathrm{\mu T}$ à $z=0{,}20\ \mathrm m$**. La section du tube doit y être multipliée par environ $4{,}50/2{,}78\simeq1{,}62$, donc son rayon par **1,27**. Ce sont deux valeurs calculées et un rapport à contrôler sur D, pas trois mesures prétendument lues sur les traits absents.

> [!PIEGE]
> Sur une coupe plane d'un système de révolution, le simple écart entre deux traits ne mesure pas une aire. Pour un tube autour de l'axe, il faut faire tourner la coupe et utiliser la section du disque.

### Q38
> [!INDICATION]
> Cette fois, il ne s'agit pas d'un flux à travers une section. Chercher une relation entre un courant traversant une surface et une intégrale sur son bord.

#### Solution

Le théorème d'Ampère relie la **circulation** du champ au courant algébriquement enlacé :
$$\oint_{\mathcal C}\vec B\cdot\mathrm d\vec\ell=\mu_0 I_{\rm enlacé}.$$
Il faut suivre la ligne de champ et repérer la section de bobinage qu'elle entoure. Pour une section d'une bobine, les $N_1$ spires contribuent dans le même sens ; l'intensité enlacée en valeur absolue est $N_1i_1=1\ \mathrm A$. Sur une ligne orientée comme le champ, l'intégrande vaut $B\,\mathrm d\ell$.

On peut renverser le test : si l'essentiel de la circulation est acquis sur $12\ \mathrm{cm}$, **quel champ moyen faudrait-il sur ce tronçon ?** Il faudrait
$$B_{\rm fort}\sim\frac{4\pi\times10^{-7}\ \mathrm{T\,m}}{0{,}12\ \mathrm m}\simeq1{,}05\times10^{-5}\ \mathrm T.$$
Le haut de l'échelle de D est de l'ordre de $10\ \mathrm{\mu T}$. Réciproquement, $10\ \mathrm{\mu T}$ sur $12\ \mathrm{cm}$ apporteraient environ $1{,}2\times10^{-6}\ \mathrm{T\,m}$, pour $1{,}26\times10^{-6}\ \mathrm{T\,m}$ attendus. **Il n'y a pas de contradiction d'ordre de grandeur.** Une vérification plus précise devrait compter les traversées sur le contour dessiné et intégrer le champ ailleurs : petit champ n'implique pas nécessairement contribution nulle sur un long trajet.

### Q39
> [!INDICATION]
> Les deux graphiques de E n'ont pas la même abscisse. Sélectionner une courbe avec la coordonnée maintenue fixe, puis seulement lire l'autre coordonnée en abscisse.

#### Solution

Le point $A$ est dans le demi-plan $x_1>0$, donc $r=x_1$ et $\vec u_r=\vec u_1$. Pour déterminer les deux composantes :

1. Sur le second graphique de E, sélectionner la courbe à $x_3=0{,}20\ \mathrm m$ et y prendre $x_1=0{,}05\ \mathrm m$. On obtient $B_3(A)$.
2. Sur le premier, sélectionner $B_r$ pour $r_0=5\ \mathrm{cm}$ et y prendre $x_3=0{,}20\ \mathrm m$.

En remplaçant les lectures par la somme numérique de Q37 au même point, on trouve
$$B_3(A)\simeq2{,}76\ \mathrm{\mu T},$$
$$B_r(A)\simeq+0{,}45\ \mathrm{\mu T}.$$
Sur la carte D, tracer la tangente en $A$ et former un triangle dont les côtés sont parallèles aux deux axes. La pente physique, variations mesurées en mètres, doit être
$$\frac{\mathrm dx_1}{\mathrm dx_3}=\frac{B_1}{B_3}\simeq0{,}16.$$
Cela donne **environ $9^\circ$** avec l'axe $x_3$, vers les $x_1$ croissants. Le caractère légèrement divergent de la ligne est donc cohérent avec les valeurs des composantes.

### Q40
> [!INDICATION]
> Écrire la divergence en cylindriques. Intégrer l'équation à $x_3$ fixé sur la variable radiale, en utilisant la régularité sur l'axe.

#### Solution

L'invariance par rotation supprime le terme de dérivée en azimut. La conservation du flux s'écrit
$$\partial_r(rB_r)=-r\,\partial_{x_3}B_3.$$
En intégrant entre 0 et $r$ et en utilisant la finitude du champ sur l'axe,
$$rB_r(r,x_3)=-\int_0^r s\,\partial_{x_3}B_3(s,x_3)\,\mathrm ds.$$
Sur un petit disque proche de l'axe, $B_3$ est régulier et ne possède pas de terme linéaire en distance transverse par symétrie. Sa dérivée axiale vaut donc $B'_{\rm axe}(x_3)+O(s^2)$. L'intégrale du terme dominant vaut $r^2B'_{\rm axe}(x_3)/2$, ce qui donne
$$\boxed{B_r(r,x_3)=-\frac r2B'_{\rm axe}(x_3)+O(r^3)}.$$

Le résultat explique le lien annoncé : une faible variation axiale du champ impose une petite composante radiale près de l'axe. Le signe donne aussi une prédiction : lorsque le champ axial positif décroît suivant $x_3$, les lignes s'écartent de l'axe.

### Q41
> [!INDICATION]
> Évaluer une pente locale, et non le rapport de l'ordonnée à l'abscisse. Garder la même unité de longueur pour la pente et pour le rayon.

#### Solution

La construction graphique consiste à mener la tangente au profil axial au point d'abscisse $0{,}20\ \mathrm m$. Prendre deux points bien espacés **sur cette tangente**, puis diviser la différence de leurs ordonnées par celle de leurs abscisses.

Numériquement, la dérivée du profil calculé en Q37 donne $B'_{\rm axe}\simeq-17{,}2\ \mathrm{\mu T\,m^{-1}}$ en ce point. On retrouve presque le même résultat en utilisant une petite sécante entre $0{,}19$ et $0{,}21\ \mathrm m$. La relation de Q40 prévoit
$$B_r(A)\simeq-\frac{0{,}050\ \mathrm m}{2}(-17{,}2\ \mathrm{\mu T\,m^{-1}})\simeq+0{,}43\ \mathrm{\mu T}.$$
La valeur de Q39 est voisine de $+0{,}45\ \mathrm{\mu T}$. **Signe et amplitude sont cohérents**. L'écart de quelques pour cent est compatible avec une approximation au premier ordre : le rayon utilisé vaut déjà un quart du rayon des bobines.

### Q42
> [!INDICATION]
> Rechercher l'ordonnée à l'origine de la seule courbe axiale. Le coefficient demandé est-il une perméabilité ou le champ produit par un ampère-tour ?

#### Solution

Par définition, $\mu=B_{\rm axe}(0)/(N_1i_1)$. Le courant totalisé par bobine vaut ici numériquement $1\ \mathrm A$ ; une lecture en microteslas donnerait donc la même valeur numérique en microteslas par ampère pour $\mu$.

Au centre, les deux contributions de la formule axiale de Q37 sont égales ; chaque bobine se trouve à la distance axiale $R_1/2$. On en tire
$$B_{\rm axe}(0)=\left(\frac45\right)^{3/2}\frac{\mu_0N_1i_1}{R_1}.$$
D'où
$$\boxed{\mu\simeq4{,}5\ \mathrm{\mu T\,A^{-1}}}.$$
Il s'agit d'un coefficient **géométrique** : si l'on modifie le rayon des bobines à configuration semblable, il change. Son unité n'est pas celle de $\mu_0$.

### Q43
> [!INDICATION]
> Lire attentivement la cote axiale à laquelle s'applique le critère. Sur ce profil radial, chercher la première sortie de l'intervalle de tolérance en partant du centre.

#### Solution

Les limites axiales sont données : $x_3=\pm R_1/4$, soit $\pm0{,}050\ \mathrm m$. Pour le rayon, utiliser la courbe du second graphique de E correspondant à $x_3=0{,}050\ \mathrm m$, et non celle du plan médian. Tracer les deux niveaux correspondant aux écarts possibles :
- limite basse : $0{,}9B_{\rm axe}(0)\simeq4{,}05\ \mathrm{\mu T}$ ;
- limite haute : $1{,}1B_{\rm axe}(0)\simeq4{,}95\ \mathrm{\mu T}$.

L'abscisse positive de la première rencontre donne le rayon. On peut la retrouver avec la quadrature de Q37 : sur ce profil, le champ axial vaut encore environ $4{,}4\ \mathrm{\mu T}$ à $r=0{,}16\ \mathrm m$ et descend à environ $3{,}5\ \mathrm{\mu T}$ à $r=0{,}18\ \mathrm m$. C'est le franchissement de la limite **basse** qui fixe
$$\boxed{r_{\max}\simeq0{,}17\ \mathrm m}.$$

Sur D, porter $\pm0{,}050\ \mathrm m$ sur l'axe horizontal $x_3$ et $\pm0{,}17\ \mathrm m$ sur l'axe vertical $x_1$. Relier les quatre sommets du rectangle obtenu. La longueur axiale du cylindre est $0{,}10\ \mathrm m$, et son diamètre environ $0{,}34\ \mathrm m$.

### IV.B — Exploitation du couplage électromagnétique

### Q44
> [!INDICATION]
> Séparer le champ dû au primaire du champ propre de la sonde. Projeter le premier sur la **normale** à la sonde, puis totaliser les flux des spires.

#### Solution

Le coefficient mutuel relie le courant d'un circuit au flux que **ce courant** envoie à travers l'autre : $\Phi_{2\leftarrow1}=Mi_1$. Par réciprocité on a aussi $\Phi_{1\leftarrow2}=Mi_2$, avec les mêmes conventions d'orientation.

Le primaire crée un champ quasi uniforme $\mu N_1 i_1\vec u_3$. La surface orientée d'une spire de la sonde est $\pi R_2^2\vec u_z$. Les $N_2$ spires ont pratiquement le même flux, d'où
$$\boxed{M=\mu N_1N_2\pi R_2^2\,(\vec u_3\cdot\vec u_z)}.$$
À bouée droite, $\vec u_3$ est horizontal et le flux s'annule. Pour une inclinaison de $\varphi$ par rapport à l'horizontale, le couplage en module est donc
$$\boxed{|M|=\mu N_1N_2\pi R_2^2\,|\sin\varphi|}.$$
Avec $\vec u_3$ basculant vers le bas pour un angle positif, $M$ est négatif dans les orientations indiquées par les vecteurs. L'expression par produit scalaire reste valable si l'on change de convention pour l'angle.

> [!PIEGE]
> La formule du flux utilise bien un cosinus entre **deux normales**. Mais $\varphi$ n'est pas l'angle du champ avec la verticale : c'est l'inclinaison depuis l'horizontale. Le test à bouée droite départage sinus et cosinus sans ambiguïté.

### Q45
> [!INDICATION]
> Pour chaque circuit, former le flux total, propre plus mutuel. Distinguer ensuite la force électromotrice induite de la tension aux bornes en convention récepteur.

#### Solution

Le flux total au primaire est $L_1i_1+Mi_2$. Au secondaire, il est $Mi_1+L_2i_2$. Avec des résistances négligeables, la force électromotrice induite est l'opposée de la dérivée du flux, tandis que la tension de la bobine en convention récepteur est **la dérivée du flux**. Les deux équations sont donc
$$\boxed{u_1=\frac{\mathrm d}{\mathrm dt}(L_1i_1+Mi_2)}$$
et
$$\boxed{u_2=\frac{\mathrm d}{\mathrm dt}(Mi_1+L_2i_2)}.$$
À géométrie fixée, la première se lit $u_1=L_1\dot i_1+M\dot i_2$ et la seconde $u_2=M\dot i_1+L_2\dot i_2$. Le signe du coefficient mutuel tient compte du sens des enroulements. À ce stade, il serait prématuré de supprimer les termes qui contiennent $i_2$.

### Q46
> [!INDICATION]
> Que fait une impédance d'entrée très élevée au courant demandé à la sonde ? La même conclusion s'applique-t-elle à la tension mesurée ?

#### Solution

Un voltmètre de très grande impédance soutire un courant négligeable : le secondaire est pratiquement en circuit ouvert. On pose donc $i_2\simeq0$, mais **pas** $u_2=0$. Il existe un flux variable dû au primaire même en l'absence de courant secondaire.

À angle fixe pendant une mesure, on a
$$u_1=L_1\frac{\mathrm di_1}{\mathrm dt},$$
$$u_2=M\frac{\mathrm di_1}{\mathrm dt}.$$
L'élimination de la dérivée donne
$$\boxed{u_2=\frac{M}{L_1}u_1}.$$
Le rapport des amplitudes donne $|M|/L_1$. Si la position changeait rapidement sur une période d'excitation, il faudrait repartir de $\mathrm d(Mi_1)/\mathrm dt$ : le terme supplémentaire $i_1\dot M$ explique l'hypothèse d'angle pratiquement constant lors de la mesure d'amplitude.

### Q47
> [!INDICATION]
> Extraire d'abord $|M|$ du rapport des tensions. Avant d'inverser la fonction trigonométrique, comparer ce coefficient à celui que donnerait un champ normal à la sonde.

#### Solution

La tension secondaire a pour amplitude $0{,}170\ \mathrm V$. Le rapport des tensions vaut donc $0{,}170/5{,}00=0{,}0340$. Avec l'inductance primaire fournie,
$$|M|=3{,}6\times10^{-3}\ \mathrm H\times0{,}0340=1{,}224\times10^{-4}\ \mathrm H.$$
La surface d'une spire est $\pi(0{,}050\ \mathrm m)^2$. En tenant compte des deux nombres de spires et de la valeur de $\mu$ de Q42, le couplage maximal vaut
$$\mu N_1N_2\pi R_2^2\simeq3{,}53\times10^{-4}\ \mathrm H.$$
Le rapport est d'environ 0,347, inférieur à 1 comme requis. Pour l'inclinaison positive dans la plage physique de basculement,
$$\boxed{\varphi\simeq\arcsin(0{,}347)\simeq20^\circ}.$$
Le coefficient mutuel en valeur absolue est **environ $0{,}12\ \mathrm{mH}$**. Une mesure des seules amplitudes donne le module du sinus ; c'est l'hypothèse sur le sens de l'inclinaison qui permet ici de retenir l'angle positif.

## Bilan

- **En électrochimie**, commencer par fixer la référence de potentiel et le signe du courant. Une ordonnée nulle sur la courbe totale n'implique pas une corrosion nulle. Pour des métaux couplés, équilibrer les intensités avant de parler de densités.
- **En mécanique**, distinguer force de rappel et inertie. La petite différence de densités réduit la première, le liquide entraîné augmente la seconde. La comparaison des fréquences propres à la bande de houle donne le sens physique du diagramme de Bode.
- **En traitement du signal**, distinguer fréquence propre, fréquence de coupure, fréquence de Nyquist et résolution du spectre. Ces quatre nombres répondent à quatre questions différentes.
- **En électromagnétisme**, choisir le bon outil géométrique : section d'un tube pour le flux, contour fermé pour la circulation, tangente pour la direction du champ. Pour la sonde, faire en dernier le test à inclinaison nulle : un bon modèle doit alors prévoir une tension mutuelle nulle.
