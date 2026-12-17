# Bac général Terminale — Physique-chimie (spécialité) — 26-PYCJ1ME1 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/eb0f952107f28366006ea2ce89be15be33d831e7#diff-0c1155d6b721f0393cd34013b3749ecd9b819367ec99703d98e4b9da01125ab9) |

## Présentation du sujet

L’épreuve du mardi 16 juin 2026 dure 3 h 30. La calculatrice est autorisée en mode examen actif ou sans mémoire, de type collège. Il faut rendre la page 13 avec la copie. Elle contient la courbe à compléter de l’annexe A1 et le mécanisme à annoter de l’annexe A2.

- **Étude d’un lave-linge (11 points, Q1 à Q20)** — Le pressostat met en relation la loi des gaz parfaits et la statique des fluides. Le circuit RC mobilise les lois électriques, une équation différentielle et une lecture de constante de temps. Le chauffage demande un bilan d’énergie, puis la comparaison de deux simulations.
- **L’odeur de Jasmin (4 points, Q1 à Q10)** — Le dosage de l’acide restant permet de suivre l’apparition de l’ester. L’essentiel consiste à passer d’une quantité de matière à une lecture de durée ou de vitesse sur un graphique.
- **Coloration de la laine (5 points, Q1 à Q11)** — Il faut d’abord lire les structures de Lewis, exploiter une stœchiométrie et interpréter un spectre. Le dosage du vinaigre se termine par une étude de la dispersion des mesures.

Un découpage possible est de consacrer environ 1 h 45, 40 min et 50 min aux trois exercices, puis 15 min aux annexes et aux vérifications. Les relations débit–volume, masse–quantité de matière et équivalence donnent des points de départ abordables. Pour les lectures graphiques, repérer d’abord la grandeur portée en ordonnée et l’unité de l’axe des temps.

## Exercice 1 – Étude d’un lave-linge (11 points)

### 1. Remplissage de la cuve

Le pressostat mesure la pression d’un gaz. Dans la loi des gaz parfaits, $P$ est la pression absolue et $T$ la température en kelvins. Dans un liquide au repos, c’est la différence d’altitude qui fixe la différence de pression entre deux points. Une surpression est un écart à une pression de référence.

### Q1

> [!INDICATION]
> Écrire le volume visé à partir de la géométrie de la cuve, puis le relier au débit d’arrivée de l’eau.

#### Solution

En négligeant le faible volume d’eau qui entre dans la chambre de compression, le volume à admettre est $a^3/2$. Le débit est constant, d’où

$$
\Delta t_1 = \frac{a^3}{2D_v}
$$

Avec $a = 0{,}600\,\mathrm{m}$ et $D_v = 12\times10^{-3}\,\mathrm{m^3\,min^{-1}}$, on obtient

$$
\boxed{\Delta t_1 = 9{,}0\,\mathrm{min}}
$$

> [!METHODE]
> Garder l’unité de temps du débit. Une division d’un volume en $\mathrm{m^3}$ par un débit en $\mathrm{m^3\,min^{-1}}$ donne une durée en minutes.

### Q2

> [!INDICATION]
> Suivre ce qui arrive au volume de l’air enfermé, puis repérer dans la loi des gaz parfaits les grandeurs maintenues fixes.

#### Solution

L’eau qui pénètre dans la chambre réduit le volume $V$ de l’air enfermé. Pour ce gaz parfait, $PV=nRT$. La quantité de matière $n$ et la température absolue $T$ restent constantes. **La pression augmente quand le volume diminue.**

### Q3

> [!INDICATION]
> Identifier la forme et les dimensions du volume que l’eau prend dans la chambre. Retrancher ce volume de celui disponible avant remplissage.

#### Solution

L’eau occupe un cylindre de rayon $r$ et de hauteur $h$ dans le volume initialement occupé par l’air. Le volume d’air restant est

$$
\boxed{V_2 = V_0-\pi r^2 h}
$$

### Q4

> [!INDICATION]
> Appliquer la loi des gaz parfaits à l’état initial et à l’état final. Comparer les membres qui dépendent de la quantité de matière et de la température.

> [!INDICATION]
> Isoler la pression finale et mettre au même dénominateur après avoir soustrait la pression atmosphérique.

#### Solution

À quantité de matière et température constantes, la loi des gaz parfaits donne

$$
P_2 V_2 = P_0 V_0
$$

En remplaçant $V_2$, on obtient

$$
\boxed{P_2 = \frac{P_0 V_0}{V_0-\pi r^2 h}}
$$

On soustrait ensuite $P_0$.

$$
\Delta P = P_0\left(\frac{V_0}{V_0-\pi r^2h}-1\right)
$$

La réduction au même dénominateur donne

$$
\boxed{\Delta P = P_0\frac{\pi r^2h}{V_0-\pi r^2h}}
$$

### Q5

> [!INDICATION]
> Convertir le volume initial et les deux longueurs dans un même système d’unités. Une fois la surpression calculée, estimer le rapport au seuil normal.

#### Solution

Avec $r = 3{,}0\times10^{-2}\,\mathrm{m}$ et $h = 5{,}0\times10^{-3}\,\mathrm{m}$, le volume d’eau entré dans la chambre est

$$
\pi r^2h \simeq 1{,}41\times10^{-5}\,\mathrm{m^3}
$$

On utilise $V_0 = 5{,}0\times10^{-4}\,\mathrm{m^3}$ et $P_0 = 1{,}01\times10^5\,\mathrm{Pa}$ dans l’expression de Q4.

$$
\boxed{\Delta P \simeq 2{,}9\times10^3\,\mathrm{Pa}}
$$

La surpression au seuil du test est **environ vingt fois celle d’un cycle normal**, qui vaut $150\,\mathrm{Pa}$.

> [!PIEGE]
> La conversion du rayon intervient avant de le mettre au carré. Convertir aussi le litre en $\mathrm{m^3}$ pour pouvoir soustraire le volume du cylindre au volume initial.

### Q6

> [!INDICATION]
> Sur la figure 1, repérer quelle poche d’air est au contact de chacun des points.

> [!INDICATION]
> Choisir le fond comme référence commune et écrire la relation hydrostatique dans l’eau entre les altitudes de A et B.

#### Solution

Les points A et B sont aux interfaces entre l’eau et l’air. En A, l’eau est à la pression $P_0$. En B, elle est à la pression $P_2$. Par rapport au fond commun pris comme origine des altitudes, A est à $a/2$ et B à $h$. La statique de l’eau entre ces deux points donne

$$
P_0+\rho_{\mathrm{eau}}g\frac{a}{2} = P_2+\rho_{\mathrm{eau}}gh
$$

La surpression vaut donc

$$
\Delta P = \rho_{\mathrm{eau}} g\left(\frac{a}{2}-h\right)
$$

La différence d’altitude est de $0{,}295\,\mathrm{m}$. On retrouve

$$
\boxed{\Delta P \simeq 2{,}9\times10^3\,\mathrm{Pa}}
$$

> [!METHODE]
> Contrôler le signe en comparant les altitudes. Dans une même eau au repos, le point le plus bas est à la pression la plus élevée.

### Q7

> [!INDICATION]
> Introduire la hauteur d’eau dans la cuve. Simplifier la différence des altitudes lorsque la hauteur dans la chambre est négligeable, puis passer de la hauteur au volume.

#### Solution

Si $H$ est la hauteur d’eau dans la cuve, l’écart d’altitude entre les interfaces est approximativement $H$, puisque $h$ est négligeable. La loi hydrostatique donne

$$
H \simeq \frac{\Delta P}{\rho_{\mathrm{eau}}g}
$$

Avec $150\,\mathrm{Pa}$, on trouve $H \simeq 1{,}53\times10^{-2}\,\mathrm{m}$. La surface du fond vaut $a^2$.

$$
V_{\mathrm{eau}} \simeq \frac{a^2\Delta P}{\rho_{\mathrm{eau}}g}
$$

Le volume obtenu est d’environ $5{,}5\times10^{-3}\,\mathrm{m^3}$, soit **$5{,}5\,\mathrm{L}$**.

### 2. Durée de temporisation

La loi des mailles s’écrit avec des tensions orientées. Pour le condensateur, $q=Cu_C$ sur l’armature où entre le courant en convention récepteur. La dérivée temporelle de cette charge donne le courant. Le produit $RC$ a la dimension d’une durée. En suivant une exponentielle décroissante, un intervalle d’une constante de temps divise son amplitude par $\mathrm e$.

### Q8

> [!INDICATION]
> Suivre la maille qui contient le générateur lorsque K est en position 1. Choisir le sens du courant de charge.

> [!INDICATION]
> Exprimer les deux tensions de la maille à l’aide des lois des dipôles, puis éliminer le courant.

#### Solution

En position 1, avec le courant $i$ orienté dans le sens de la charge, la loi des mailles donne

$$
E = u_R(t)+u_C(t)
$$

En convention récepteur pour les deux dipôles, on a

$$
u_R(t) = Ri(t)
$$

$$
i(t) = C\frac{\mathrm d u_C}{\mathrm dt}(t)
$$

Par substitution, il vient

$$
\boxed{u_C(t)+RC\frac{\mathrm d u_C}{\mathrm dt}(t) = E}
$$

### Q9

> [!INDICATION]
> Dériver la forme proposée et la substituer dans l’équation différentielle, en utilisant la valeur donnée de la constante de temps.

#### Solution

Pour la forme proposée, les deux contributions au membre de gauche sont

$$
u_C(t) = A(1-\mathrm e^{-t/\tau})
$$

$$
RC\frac{\mathrm d u_C}{\mathrm dt}(t) = A\,\mathrm e^{-t/\tau}
$$

Leur somme vaut $A$, puisque $\tau=RC$. L’équation de Q8 donne **$A=E$**.

On pouvait aussi lire $A$ comme la tension limite. Lorsque la charge est achevée, le courant est nul et la chute de tension dans le conducteur ohmique s’annule. Le condensateur a alors la tension du générateur.

### Q10

> [!INDICATION]
> Reprendre la loi des mailles en charge et remplacer la tension du condensateur par l’expression obtenue.

#### Solution

Par la loi des mailles, $u_R$ est la différence entre la tension d’alimentation et celle du condensateur. Avec la valeur de $A$ trouvée en Q9,

$$
u_R(t) = E-E(1-\mathrm e^{-t/\tau})
$$

$$
\boxed{u_R(t) = E\,\mathrm e^{-t/\tau}}
$$

### Q11

> [!INDICATION]
> Écrire le seuil sur la tension aux bornes du conducteur ohmique. Après simplification, utiliser l’opération qui permet de retrouver l’exposant d’une exponentielle.

#### Solution

Au seuil, $u_R(t_{\mathrm{seuil}})$ vaut $E/3$. Après division par $E$, il reste

$$
\mathrm e^{-t_{\mathrm{seuil}}/\tau} = \frac{1}{3}
$$

En prenant le logarithme népérien,

$$
-\frac{t_{\mathrm{seuil}}}{\tau} = -\ln 3
$$

On en déduit

$$
\boxed{t_{\mathrm{seuil}} = \tau\ln 3}
$$

> [!PIEGE]
> Vérifier la tension suivie par le comparateur. Ici, il surveille $u_R$, dont la valeur décroît de $E$ vers zéro pendant la charge.

### Q12

> [!INDICATION]
> Isoler la résistance dans l’expression de la durée. Convertir les millifarads en farads avant de comparer aux composants proposés.

#### Solution

La résistance idéale pour la durée visée s’obtient avec

$$
R_{\mathrm{cible}} = \frac{\Delta t_2}{C\ln 3}
$$

Pour $30\,\mathrm{s}$ et $4{,}70\times10^{-3}\,\mathrm{F}$, elle vaut environ $5{,}8\,\mathrm{k}\Omega$. Les durées calculées avec $\Delta t_2=RC\ln 3$ sont

$$
\begin{array}{c|c}
\text{Résistance} & \text{Durée} \\
\hline
470\,\Omega & 2{,}4\,\mathrm{s} \\
5{,}0\,\mathrm{k}\Omega & 26\,\mathrm{s} \\
100\,\mathrm{k}\Omega & 5{,}2\times10^2\,\mathrm{s}
\end{array}
$$

On choisit **$R_2=5{,}0\,\mathrm{k}\Omega$**, qui donne la durée la plus proche de $30\,\mathrm{s}$.

> [!METHODE]
> Calculer la durée pour la résistance retenue permet de dire à quel point elle approche la consigne de 30 s.

### Q13

> [!INDICATION]
> Lire l’ordonnée du début de la courbe. Pour le calcul, reconstituer la nouvelle maille après le basculement.

> [!INDICATION]
> Utiliser la continuité de la tension du condensateur. Comparer la polarité de la tension fléchée et celle que suggère le graphe.

#### Solution

Sur la figure 3, la tension initiale est **d’environ $4{,}5\,\mathrm{V}$**. Le condensateur a été chargé à la tension $E$ et conserve cette tension à l’instant du basculement. En position 2, la maille de décharge contient $R$ et $C$. Avec la flèche de $u_R$ de la figure 2, la loi des mailles à l’instant du basculement donne

$$
u_R(0^+)+u_C(0^+) = 0
$$

Dans cette convention, $u_R(0^+)=-4{,}5\,\mathrm{V}$. Le graphe positif est en accord avec le module de cette tension, qui correspond ici à une mesure avec la polarité inverse.

En prenant le conducteur inférieur comme référence, en position 2 la borne supérieure de $R$ est à cette référence. Sa borne inférieure, commune avec l’armature haute de $C$, est encore au potentiel $E$ juste après le basculement. La flèche du schéma mesure la différence du potentiel du haut et de celui du bas.

### Q14

> [!INDICATION]
> Utiliser le rapport entre une tension exponentielle décroissante et sa valeur initiale au bout d’une constante de temps. Transformer ce rapport en un niveau à tracer sur la figure.

#### Solution

La figure 3 représente la valeur absolue de la tension de décharge. Elle décroît exponentiellement et vérifie

$$
|u_R(\tau_{\mathrm{exp}})| = \frac{|u_R(0^+)|}{\mathrm e}
$$

Le niveau à repérer vaut donc environ $1{,}66\,\mathrm{V}$. L’horizontale à cette tension coupe le tracé à une abscisse **$\tau_{\mathrm{exp}}\simeq 24\,\mathrm{s}$**. La valeur théorique $\tau=RC$ est de $23{,}5\,\mathrm{s}$ avec les valeurs nominales. Les deux estimations concordent à la précision de la lecture graphique.

> [!METHODE]
> Pour une décroissance exponentielle vers zéro, lire le passage à environ $37\,\%$ de la tension initiale. La construction par la tangente à l’origine et son intersection avec l’axe des temps constitue une autre lecture de $\tau$.

### 3. Chauffage de l’eau

Le transfert thermique sur une durée donnée est une énergie en joules. Le flux thermique mesure l’énergie transférée par seconde et s’exprime en watts. Pour une même puissance, une durée de chauffe plus longue correspond à davantage d’énergie consommée. Un écart de température a la même valeur numérique en kelvins et en degrés Celsius.

### Q15

> [!INDICATION]
> Faire l’inventaire des échanges par contact, par déplacement de matière et par onde électromagnétique. Repérer ceux qui dominent pour une résistance immergée.

#### Solution

Les trois modes sont **la conduction, la convection et le rayonnement**. Le **rayonnement** est négligeable ici devant les échanges par contact avec l’eau et par mise en mouvement de celle-ci.

### Q16

> [!INDICATION]
> Convertir le volume d’eau en masse. Utiliser ensuite la capacité thermique massique et l’écart entre la température finale et la température initiale.

#### Solution

Avec $m_{\mathrm{eau}}=\rho_{\mathrm{eau}}V_{\mathrm{eau}}$, le transfert thermique reçu par l’eau vaut

$$
Q = \rho_{\mathrm{eau}} V_{\mathrm{eau}} c_{\mathrm{eau}}(\theta_f-\theta_0)
$$

Le volume donné pour cette partie est $5{,}7\times10^{-3}\,\mathrm{m^3}$. L’écart de température vaut $10\,\mathrm{K}$. On obtient

$$
\boxed{Q \simeq 2{,}4\times10^5\,\mathrm{J}}
$$

Cela représente **$0{,}24\,\mathrm{MJ}$**.

> [!PIEGE]
> Dans le bilan de chauffage, prendre le volume donné au début de la partie 3. En associant les unités $\mathrm{kg}$, $\mathrm{J\,kg^{-1}\,K^{-1}}$ et $\mathrm K$, le résultat est en joules.

### Q17

> [!INDICATION]
> Écrire le lien entre énergie transférée, flux thermique constant et durée. Prévoir une conversion du résultat si la puissance est entrée en watts.

#### Solution

Le thermoplongeur cède à l’eau un flux thermique constant égal à $P_{\text{él}}$. La durée de chauffe vaut

$$
\Delta t_3 = \frac{Q}{P_{\text{él}}}
$$

Pour $P_{\text{él}}=2\,000\,\mathrm{W}$, on trouve environ $119\,\mathrm{s}$, soit **$\Delta t_3\simeq 2{,}0\,\mathrm{min}$**.

### Q18

> [!INDICATION]
> Dans la loi de transfert, déterminer d’abord l’écart de température requis pour fournir le flux imposé. Refaire ce calcul avec chacun des coefficients.

#### Solution

À la fin de la chauffe, $\theta_{\mathrm{eau}}=\theta_f$. En isolant la température du thermoplongeur dans la relation donnée, avec $\Phi=P_{\text{él}}$, on obtient

$$
\theta_{\mathrm{thermo}} = \theta_f+\frac{P_{\text{él}}}{h_c S}
$$

Avec le coefficient $h_{c,0}$, l’écart de température vaut $100\,\mathrm{K}$. **Sans brassage, le thermoplongeur atteint environ $130\,^\circ\mathrm C$.**

Avec le coefficient $h'_{c,0}$, l’écart vaut $25\,\mathrm{K}$. **Avec brassage, il atteint environ $55\,^\circ\mathrm C$.**

Le brassage rend le transfert plus efficace. À flux et surface fixés, multiplier le coefficient de transfert par quatre divise l’écart de température requis par quatre.

### Q19

> [!INDICATION]
> Lire sur la figure 4 le temps où l’eau atteint la température cible. Reporter cette abscisse sur la figure 5 et suivre la courbe du même scénario.

#### Solution

Sur la figure 4, l’horizontale à $30\,^\circ\mathrm C$ rencontre la courbe en trait plein vers **$120\,\mathrm{s}$**, entre les graduations 100 et 150 s. À cette date, la courbe en trait plein de la figure 5 donne **environ $56\,^\circ\mathrm C$** pour le thermoplongeur. C’est proche des $55\,^\circ\mathrm C$ calculés en Q18 pour le cas avec brassage.

> [!METHODE]
> Les ordonnées des figures 4 et 5 désignent deux corps différents. C’est l’abscisse qui se reporte d’un graphique à l’autre. Pour la lecture sur la figure 4, s’appuyer sur les repères réguliers entre 100 et 150 s.

### Q20

> [!INDICATION]
> Tracer la même horizontale jusqu’aux deux courbes de la figure 4. Lire les deux temps sur la même échelle.

> [!INDICATION]
> Exprimer les deux énergies avec la même puissance et former l’augmentation relative avec le cycle sans tartre comme référence.

#### Solution

Sur la figure 4, l’horizontale à $30\,^\circ\mathrm C$ donne environ $120\,\mathrm{s}$ sans tartre et $135\,\mathrm{s}$ pour la courbe en pointillés, avec tartre. À puissance électrique constante, l’énergie consommée vaut $E_{\text{él}}=P_{\text{él}}t$. L’augmentation relative vaut donc

$$
\frac{E_{\mathrm{avec}}-E_{\mathrm{sans}}}{E_{\mathrm{sans}}} = \frac{t_{\mathrm{avec}}-t_{\mathrm{sans}}}{t_{\mathrm{sans}}}
$$

Avec ces lectures arrondies, on trouve $15/120$, soit $12{,}5\,\%$. Une hausse de $15\,\%$ correspondrait à une durée de $1{,}15\times120=138\,\mathrm{s}$ avec tartre. L’écart de $3\,\mathrm{s}$ avec la lecture représente moins d’un demi-carreau, puisque cinq carreaux séparent 100 et 150 s. **Le graphique est donc compatible avec la hausse d’environ $15\,\%$ annoncée.**

La lecture des durées est arrondie. La conclusion physique est que le tartre ralentit l’élévation de température de l’eau. Le thermoplongeur fonctionne donc plus longtemps pour atteindre la même température de consigne.

## Exercice 2 - L’odeur de Jasmin (4 points)

L’estérification fait intervenir un acide carboxylique et un alcool. Le suivi expérimental est indirect. On dose l’acide restant dans des tubes de même volume arrêtés à différentes dates, puis on exploite les coefficients de la réaction pour remonter à la quantité d’ester formée. L’annexe A1 fournit la quantité en moles et le temps en minutes.

### Q1

> [!INDICATION]
> Repérer le carbone du carbonyle et l’atome qui lui est lié par une liaison simple du côté du groupe benzyle. Comparer cet enchaînement aux groupes caractéristiques du cours.

#### Solution

La formule semi-développée, avec le groupe caractéristique encadré, s’écrit

$$
\mathrm{CH_3{-}}\boxed{\mathrm{C({=}O){-}O}}\mathrm{{-}CH_2{-}}\hspace{-1.25em}
\begin{array}{c}
\mathrm{HC{=}CH} \\[-0.18em]
/\qquad\backslash \\[-0.15em]
\phantom{\mathrm H}\mathrm{C}\hspace{2.55em}\mathrm{CH} \\[-0.18em]
\backslash\!\!\backslash\hspace{1.65em}/\!\!/ \\[-0.18em]
\mathrm{HC{-}CH}
\end{array}
$$

Le fragment $\mathrm{C_6H_5}$ représente le cycle benzénique relié au $\mathrm{CH_2}$. La famille fonctionnelle est celle des **esters**.

### Q2

> [!INDICATION]
> Demander à quelle date la quantité d’acide doit être mesurée. Quel est l’effet de l’eau glacée sur les conditions de la transformation pendant le dosage ?

#### Solution

L’étape C est une **trempe**. Le refroidissement et la dilution provoqués par l’eau glacée ralentissent fortement l’estérification. La quantité d’acide dosée représente ainsi celle présente à la date de la trempe.

> [!METHODE]
> Dans un suivi par prélèvements, la trempe permet d’associer chaque mesure à sa date de prélèvement. Les quantités de matière à doser sont ainsi conservées à l’approximation de la trempe.

### Q3

> [!INDICATION]
> Lire les coefficients de l’acide et de l’ester. Écrire leurs quantités à la date considérée à l’aide d’une même variable d’avancement.

#### Solution

On note $x(t)$ l’avancement dans un tube à la date $t$. L’équation indique que chaque mole d’acide consommée forme une mole d’ester. Comme il y a initialement zéro mole d’ester, on a

$$
n_{\mathrm{EB}}(t) = x(t)
$$

La quantité d’acide restante vaut

$$
n_{\mathrm{ac}}(t) = n_{0,\mathrm{ac}}-x(t)
$$

D’où

$$
\boxed{n_{\mathrm{ac}}(t) = n_{0,\mathrm{ac}}-n_{\mathrm{EB}}(t)}
$$

### Q4

> [!INDICATION]
> Calculer la part volumique de l’acide dans un tube. Passer du volume à la masse avec la masse volumique, puis de la masse à la quantité de matière.

#### Solution

Le tube contient un volume d’acide $V_{\mathrm{ac}}=0{,}25 V$, soit $0{,}50\,\mathrm{mL}$. La quantité de matière initiale vaut

$$
n_{0,\mathrm{ac}} = \frac{\rho_{\mathrm{ac}} V_{\mathrm{ac}}}{M_{\mathrm{ac}}}
$$

Avec $\rho_{\mathrm{ac}}=1{,}05\,\mathrm{g\,mL^{-1}}$ et $M_{\mathrm{ac}}=60{,}1\,\mathrm{g\,mol^{-1}}$, on obtient **$n_{0,\mathrm{ac}}\simeq 8{,}7\times10^{-3}\,\mathrm{mol}$**, soit la valeur `0.0087` du programme.

> [!METHODE]
> Adapter les unités à la donnée utilisée. Ici, une masse volumique en grammes par millilitre combinée à un volume en millilitres donne directement des grammes.

### Q5

> [!INDICATION]
> Repérer la grandeur fixée une fois pour toutes et celle stockée dans une liste. Traduire dans la boucle la différence de quantités établie en Q3.

#### Solution

D’après Q3, pour chaque indice `i`, la quantité d’ester est la différence entre la quantité d’acide initiale et celle qui reste à la date correspondante.

```python
n_EB[i] = n_0ac - n_ac[i]
```

Les listes sont indexées à partir de zéro en Python. Le premier remplissage du tableau d’ester porte donc sur la date initiale, pour laquelle `n_ac[0]` vaut `n_0ac`.

### Q6

> [!INDICATION]
> Estimer l’avancement final sur la partie du tracé proche du palier. Construire le niveau correspondant à la moitié de cet avancement.

> [!INDICATION]
> Utiliser l’axe des temps après avoir repéré l’intersection avec la courbe. Les premiers points sont les plus utiles pour encadrer la lecture.

#### Solution

Le **temps de demi-réaction** est la durée au bout de laquelle l’avancement atteint la moitié de sa valeur finale. Ici $x(t)=n_{\mathrm{EB}}(t)$. La fin du tracé de l’annexe A1 donne une quantité finale voisine de $5{,}8\times10^{-3}\,\mathrm{mol}$.

On trace l’horizontale à $2{,}9\times10^{-3}\,\mathrm{mol}$ sur l’annexe et on projette l’intersection avec la courbe sur l’axe des temps. Le point recherché est entre les deux premiers points mesurés. Une interpolation donne **$t_{1/2}\simeq 2{,}5\,\mathrm{min}$**.

Le niveau de demi-réaction est encadré par les points à $2{,}0\,\mathrm{min}$ et $5{,}5\,\mathrm{min}$. Sur le segment qui les joint, il faut parcourir environ $0{,}3/2{,}0$ de l’intervalle de temps à partir du premier point. Un tracé lissé peut déplacer légèrement l’intersection.

> [!PIEGE]
> La référence pour cette lecture est la quantité d’ester en fin de transformation. La transformation peut s’arrêter à un avancement inférieur à l’avancement maximal théorique.

### Q7

> [!INDICATION]
> Écrire la concentration en ester à partir de sa quantité et du volume. Dériver par rapport au temps en identifiant le facteur constant.

#### Solution

À volume constant, la vitesse volumique d’apparition est la dérivée temporelle de la concentration en ester.

$$
\boxed{v_{\mathrm{EB}}(t) = \frac{1}{V}\frac{\mathrm d n_{\mathrm{EB}}}{\mathrm dt}(t)}
$$

### Q8

> [!INDICATION]
> Dans l’annexe A1, la grandeur portée en ordonnée est la quantité de matière. Identifier la construction qui permet de lire sa dérivée à l’origine.

> [!INDICATION]
> Choisir deux points sur la droite obtenue pour calculer sa pente, puis utiliser le volume du mélange en litres.

#### Solution

Sur l’annexe A1, on trace une courbe lisse passant par l’origine et suivant les premiers points, puis sa tangente à l’origine. Pour estimer cette tangente, on peut calculer la pente de la sécante entre l’origine et le point à $2{,}0\,\mathrm{min}$. Elle vaut $1{,}30\,\mathrm{mmol\,min^{-1}}$. Entre ce point et celui à $5{,}5\,\mathrm{min}$, la pente vaut $0{,}57\,\mathrm{mmol\,min^{-1}}$.

En extrapolant linéairement ces pentes depuis les milieux des intervalles jusqu’à $t=0$, on estime la pente initiale à environ $1{,}6\,\mathrm{mmol\,min^{-1}}$.

La tangente ainsi estimée se trace de l’origine au point d’abscisse $3{,}0\,\mathrm{min}$ et d’ordonnée proche de $4{,}7\times10^{-3}\,\mathrm{mol}$. On divise sa pente par $V=2{,}0\times10^{-3}\,\mathrm L$.

$$
\boxed{v_{\mathrm{EB}}(0) \simeq 0{,}8\,\mathrm{mol\,L^{-1}\,min^{-1}}}
$$

Les milieux des deux premiers intervalles sont à $1{,}0\,\mathrm{min}$ et $3{,}75\,\mathrm{min}$. En supposant la variation de pente à peu près linéaire autour des premières dates, on gagne environ $0{,}27\,\mathrm{mmol\,min^{-1}}$ entre le premier milieu et l’origine. Les points permettent plusieurs lissages et imposent de garder une précision modeste.

> [!PIEGE]
> Le segment de l’origine au premier point donne une vitesse moyenne sur deux minutes. Le calcul de la vitesse initiale porte sur la tangente au tracé lissé à l’origine.

### Q9

> [!INDICATION]
> Comparer la pente initiale à celle observée plus tard. Relier cette évolution à ce que deviennent les réactifs pendant l’estérification.

#### Solution

À $20\,\mathrm{min}$, la vitesse donnée est nettement inférieure à la vitesse initiale. **La concentration des réactifs** est un facteur cinétique. Au cours de la réaction, les réactifs sont consommés et leurs concentrations diminuent, ce qui contribue au ralentissement.

La température est maintenue par le bain thermostaté. L’évolution de la composition au cours du temps fournit ici l’explication du ralentissement.

### Q10

> [!INDICATION]
> Observer le sens inverse de la réaction. Quelle modification de la composition peut favoriser le sens de formation de l’ester ?

#### Solution

On peut **retirer l’eau formée au fur et à mesure**. Cette élimination d’un produit favorise le sens de formation de l’ester et permet d’augmenter la quantité finale d’éthanoate de benzyle.

> [!METHODE]
> Le rendement dépend de la quantité finale obtenue. Le catalyseur accélère l’approche de l’équilibre. Une modification de composition peut déplacer cet équilibre.

## Exercice 3 – Coloration de la laine (5 points)

### 1. Synthèse d’un « colorant acide »

Un mécanisme décrit la formation et la rupture des liaisons à l’échelle des espèces. Une flèche courbe représente le déplacement d’un doublet d’électrons. Le bilan de matière de la synthèse, lui, s’étudie à partir de l’équation globale et des quantités introduites.

### Q1

> [!INDICATION]
> Suivre une même espèce à travers plusieurs étapes. À quels endroits doit-elle apparaître pour faire partie du mécanisme tout en disparaissant de son bilan ?

#### Solution

Un **intermédiaire réactionnel** est une espèce formée lors d’une étape d’un mécanisme et consommée lors d’une étape ultérieure. Elle disparaît du bilan global.

### Q2

> [!INDICATION]
> Comparer les espèces à droite de chaque flèche avec les réactifs des étapes suivantes. Tenir compte du changement de charge après protonation.

#### Solution

Pour les trois étapes de l’annexe A2, on souligne **l’acide nitreux $\mathrm{HO{-}N{=}O}$**, produit à l’étape 1 et consommé à l’étape 2, puis **l’acide nitreux protoné $\mathrm{H_2O^{+}{-}N{=}O}$**, produit à l’étape 2 et consommé à l’étape 3.

Cette identification dépend du bilan considéré. Dans l’équation de la synthèse complète (p. 11), $\mathrm{HNO_2}$ figure parmi les réactifs. À cette échelle, les intermédiaires visibles sur l’annexe sont $\mathrm{H_2NO_2^+}$ et $\mathrm{NO^+}$, ce dernier étant formé à l’étape 3 puis consommé dans la suite de la synthèse.

### Q3

> [!INDICATION]
> Lire les doublets non liants et les charges sur la structure de départ. Chercher quel partenaire peut recevoir un doublet pour former une liaison O–H.

#### Solution

Le site **donneur** est l’oxygène chargé négativement sur la structure de l’ion nitrite donnée à l’étape 1. Il porte des doublets non liants et utilise l’un d’eux pour former une liaison. Le site **accepteur** est le proton $\mathrm H^+$, dont la lacune électronique est représentée par un rectangle vide sur l’annexe A2. Elle peut accueillir ce doublet.

### Q4

> [!INDICATION]
> Pour les deux premières étapes, chercher sur quel atome apparaît une nouvelle liaison à H. Partir d’un doublet de cet atome.

> [!INDICATION]
> Dans la dernière étape, suivre les électrons de la liaison rompue et repérer la liaison dont l’ordre augmente.

#### Solution

On reporte les flèches courbes suivantes sur les structures de l’annexe A2.

1. **Étape 1.** Un doublet non liant de l’oxygène $\mathrm O^-$ du nitrite pointe vers $\mathrm H^+$ pour former la liaison O–H.
2. **Étape 2.** Un doublet non liant de l’oxygène du groupe hydroxyle de $\mathrm{HO{-}N{=}O}$ pointe vers le second $\mathrm H^+$. Cet oxygène porte alors les deux hydrogènes et la charge positive.
3. **Étape 3.** Le doublet de la liaison entre N et l’oxygène protoné pointe vers cet oxygène, qui part sous forme d’eau. Simultanément, un doublet non liant de l’autre oxygène pointe vers la liaison N=O pour la transformer en liaison triple dans $\mathrm{N{\equiv}O^+}$.

> [!METHODE]
> Une modification de structure indique où aboutit une flèche. Pour former une liaison, partir du doublet qui la crée. Pour rompre une liaison en donnant le doublet à un seul atome, partir de la liaison et pointer sur cet atome.

### Q5

> [!INDICATION]
> Lire les coefficients sur l’équation et convertir chaque masse de réactif en quantité de matière.

> [!INDICATION]
> Comparer les quantités disponibles rapportées aux coefficients. Garder quelques chiffres au cours de cette comparaison, puis convertir la quantité maximale de colorant en masse.

#### Solution

L’équation indique des coefficients stœchiométriques unitaires pour l’acide sulfanilique, le β-naphtol, l’acide nitreux et le colorant. L’acide nitreux est en excès. En utilisant $n=m/M$, on trouve environ $5{,}02\,\mathrm{mmol}$ d’acide sulfanilique et $4{,}99\,\mathrm{mmol}$ de β-naphtol. Ces valeurs intermédiaires montrent qu’avec les données nominales le β-naphtol fixe $x_{\max}$. L’acide sulfanilique et le β-naphtol sont donc en proportions pratiquement stœchiométriques.

$$
m_{\max} = \frac{m_{\beta\text{-naphtol}}}{M_{\beta\text{-naphtol}}}\,M_{\mathrm{colorant}}
$$

Avec $M_{\mathrm{colorant}}=328{,}3\,\mathrm{g\,mol^{-1}}$, on obtient **$m_{\max}\simeq 1{,}64\,\mathrm{g}$**, soit environ $1{,}6\,\mathrm{g}$ à deux chiffres significatifs.

À deux chiffres significatifs, l’acide sulfanilique et le β-naphtol donnent chacun $5{,}0\,\mathrm{mmol}$. Le calcul à chiffres de garde sert à désigner le réactif limitant pour les valeurs nominales. L’acide nitreux reste en excès.

### Q6

> [!INDICATION]
> Identifier la masse de produit recueillie puis la masse qui serait obtenue en atteignant l’avancement maximal. Former le rapport dans le sens qui donne une fraction du maximum.

#### Solution

Le rendement est le rapport de la masse obtenue à la masse maximale théorique.

$$
\eta = \frac{m}{m_{\max}}
$$

Avec $m=1{,}53\,\mathrm{g}$ et la valeur de Q5 avant arrondi, on trouve **$\eta\simeq 93\,\%$**.

> [!PIEGE]
> Conserver les chiffres de garde de la masse maximale jusqu’au calcul du rendement. Arrondir le pourcentage à la fin.

### Q7

> [!INDICATION]
> Repérer la longueur d’onde du maximum d’absorption. Localiser la couleur correspondante dans le cercle puis chercher le secteur qui lui fait face.

#### Solution

Le maximum d’absorbance se situe vers $485\,\mathrm{nm}$, dans le domaine du bleu d’après le cercle chromatique fourni. La solution est donc de la couleur complémentaire du bleu, **orange**.

Une solution éclairée en lumière blanche transmet davantage les autres composantes du spectre que celles qu’elle absorbe fortement. Le cercle permet d’estimer la teinte qui en résulte.

### 2. Étude du bain de teinture

Au point d’équivalence d’un titrage, les réactifs ont été introduits dans les proportions de l’équation. L’écart-type décrit la dispersion des mesures répétées. L’incertitude-type sur la moyenne estime la précision de la valeur moyenne obtenue avec la série.

### Q8

> [!INDICATION]
> Écrire l’équation de la réaction entre l’acide éthanoïque et les ions hydroxyde. Relier les deux quantités de matière à l’équivalence.

> [!INDICATION]
> Identifier la solution présente dans le prélèvement et appliquer le facteur de dilution après avoir calculé sa concentration.

#### Solution

La réaction de titrage est

$$
\mathrm{CH_3COOH\,(aq)}+\mathrm{HO^-\,(aq)} \longrightarrow \mathrm{CH_3COO^-\,(aq)}+\mathrm{H_2O}\,(\ell)
$$

Les coefficients sont unitaires. À l’équivalence, si $C_{\mathrm d}$ est la concentration du vinaigre dilué,

$$
C_{\mathrm d}V_A = C_B V_{E1}
$$

Le vinaigre commercial est dix fois plus concentré. On en déduit

$$
C = 10\frac{C_BV_{E1}}{V_A}
$$

Le rapport des volumes vaut $1{,}35$ pour $V_{E1}=13{,}50\,\mathrm{mL}$ et $V_A=10{,}0\,\mathrm{mL}$. Avec $C_B=0{,}10\,\mathrm{mol\,L^{-1}}$, on retrouve **$C=1{,}350\,\mathrm{mol\,L^{-1}}$** dans le tableau.

> [!METHODE]
> La solution diluée est celle qui réagit dans l’erlenmeyer. Le volume équivalent donne accès à sa concentration. Le facteur dix permet ensuite de remonter à celle de la bouteille.

### Q9

> [!INDICATION]
> Entrer les douze concentrations dans les statistiques à une variable de la calculatrice. Situer aussi la moyenne et la dispersion à l’aide des valeurs extrêmes.

#### Solution

Pour les $n=12$ concentrations, on calcule la moyenne et l’écart-type expérimental.

$$
C_{\mathrm{moy}} = \frac{1}{n}\sum_i C_i
$$

$$
\sigma = \sqrt{\frac{\sum_i (C_i-C_{\mathrm{moy}})^2}{n-1}}
$$

Parmi les valeurs proposées, on retient **$C_{\mathrm{moy}}=1{,}3621\,\mathrm{mol\,L^{-1}}$** et **$\sigma=0{,}009\,\mathrm{mol\,L^{-1}}$**.

La moyenne doit se trouver entre $1{,}350$ et $1{,}375\,\mathrm{mol\,L^{-1}}$. La série occupe un intervalle large de $0{,}025\,\mathrm{mol\,L^{-1}}$, ce qui donne un moyen rapide d’écarter les dispersions proposées trop grandes. Le calcul donne un écart-type expérimental proche de $0{,}00865\,\mathrm{mol\,L^{-1}}$, affiché au millième dans les réponses proposées.

### Q10

> [!INDICATION]
> Appliquer la formule donnée avec l’écart-type choisi en Q9 et l’effectif de la série. Faire coïncider la dernière décimale de la moyenne affichée avec celle de l’incertitude.

#### Solution

On applique la relation fournie avec l’écart-type retenu en Q9.

$$
u(C_{\mathrm{moy}}) = \frac{\sigma}{\sqrt n}
$$

Avec $\sigma=0{,}009\,\mathrm{mol\,L^{-1}}$ et $n=12$, le calcul donne $2{,}6\times10^{-3}\,\mathrm{mol\,L^{-1}}$. À un chiffre significatif, cela donne **$u(C_{\mathrm{moy}})=0{,}003\,\mathrm{mol\,L^{-1}}$**. On arrondit la moyenne au millième.

$$
\boxed{C_{\mathrm{exp}} = (1{,}362\pm 0{,}003)\,\mathrm{mol\,L^{-1}}}
$$

> [!METHODE]
> Si les mesures sont réalisées dans les mêmes conditions, la contribution statistique à l’incertitude de la moyenne décroît comme $1/\sqrt n$. Le résultat doit être écrit avec l’unité de la concentration.

### Q11

> [!INDICATION]
> Former l’écart absolu entre la valeur centrale mesurée et la référence. Exprimer cet écart en nombre d’incertitudes-types avant de conclure.

#### Solution

L’écart normalisé par rapport à la valeur de l’étiquette est

$$
z = \frac{|C_{\mathrm{exp}}-C_0|}{u(C_{\mathrm{moy}})}
$$

Avec la valeur centrale $1{,}362\,\mathrm{mol\,L^{-1}}$ et $C_0=1{,}360\,\mathrm{mol\,L^{-1}}$, il vaut environ $0{,}67$. Il est inférieur à $2$. **La concentration mesurée est compatible avec celle de l’étiquette.**

Le quotient est sans unité. Ici, la distance à la référence est même inférieure à une incertitude-type. Le critère usuel de compatibilité à deux incertitudes-types est donc satisfait.

## Bilan

- **Relier un capteur à la grandeur recherchée.** La loi des gaz parfaits explique la montée en pression. La loi hydrostatique convertit l’écart de pression en différence de hauteur. Le point le plus bas est à la pression la plus élevée, quel que soit le sens de l’axe vertical.
- **Traiter un circuit RC.** Écrire la maille dans la position effective de l’interrupteur. Lors d’un basculement, conserver la tension du condensateur à l’instant initial et vérifier la polarité de la tension lue. Le seuil du comparateur donne une durée de temporisation. La constante de temps est un paramètre du circuit que l’on peut estimer sur la décharge.
- **Interpréter deux courbes de chauffage.** Fixer une même température cible pour comparer les durées, puis relier la durée à l’énergie à puissance constante.
- **Suivre une transformation chimique.** Passer de la quantité du réactif dosé à l’avancement par l’équation. Calculer un temps de demi-réaction avec un niveau d’ordonnée, et une vitesse par la pente d’une tangente. Convertir ensuite le volume en litres pour une vitesse en $\mathrm{mol\,L^{-1}\,min^{-1}}$.
- **Vérifier un dosage.** Identifier la solution effectivement titrée, remonter à la concentration commerciale, puis comparer l’écart à la référence à l’incertitude de la moyenne.
