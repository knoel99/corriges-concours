# Bac général Terminale — Sciences de l'ingénieur (spécialité) — jour 1 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7801d1db87788241725b52d30a0dead6c8606411#diff-a14979a5a36771f469724a907541a630f6ae34cdde755ca1995c4614b6f91910) |

## Présentation du sujet

L’épreuve du 19 juin 2024 dure quatre heures, avec une copie par partie. La partie sciences de l’ingénieur vaut 20 points, a un coefficient de 12 et une durée indicative de trois heures. La partie sciences physiques vaut 20 points, a un coefficient de 4 et une durée indicative d’une heure. Les documents réponses DR1 à DR3 sont à rendre avec la première copie. L’usage d’une calculatrice en mode examen ou d’une calculatrice sans mémoire de type collège est autorisé.

Le siège de relevage sert de support à trois études. La statique et la transmission mécanique permettent de vérifier le levage à pleine charge. Les courbes de courant donnent l’autonomie à mi-charge. Le pont diviseur, le convertisseur analogique numérique et la logique Python servent à étudier l’affichage et les conditions de montée. Les deux exercices de physique, de même barème, traitent ensuite du décalage Doppler d’une raie lumineuse et de l’effet du frottement sur une pierre de curling.

Les changements de modèle demandent plus d’attention que les calculs. En sciences de l’ingénieur, noter à chaque lecture si le courant concerne un moteur ou la batterie entière, et si la durée concerne la levée de la personne ou le fonctionnement complet. Reporter directement les tracés et les paramètres sur les documents réponses. Pour l’heure de physique, répartir le temps entre les deux exercices et garder quelques minutes pour contrôler le signe du décalage Doppler et les unités.

## Partie 1 — Sciences de l’ingénieur · Siège de relevage

## Sous-partie 1 — Capacité de levage du siège à sa charge maximale

On calcule d’abord les réactions du sol sur l’ensemble du dispositif. Une seconde étude, limitée aux pieds arrière, donne le couple de sortie à ramener à l’arbre moteur. En statique plane, le moment d’une force a pour valeur absolue sa norme multipliée par la distance perpendiculaire entre le point de calcul et sa ligne d’action.

### Q1.1

> [!INDICATION]
> Repérer sur la figure 4 la case qui fixe la masse admissible et relever son identifiant.

#### Solution

L’exigence **1.1 « Masse de la personne soulevée »** impose **150 kg au maximum**. C’est la masse $M$ retenue dans l’étude statique qui suit.

### Q1.2

> [!INDICATION]
> Entourer mentalement l’ensemble $S$ et repérer, dans le texte, les actions dont l’origine est extérieure à cet ensemble.

> [!INDICATION]
> Repérer dans chaque torseur la direction de la résultante. Pour déterminer le sens des réactions, se demander si le sol peut tirer les pieds vers lui. Faire partir chaque flèche du point indiqué.

#### Solution

L’ensemble isolé contient le siège entier et la personne. La pesanteur et les deux réactions du sol sont les actions extérieures. On porte sur le premier schéma du DR1 les trois flèches suivantes.

| Point d’application | Force | Direction et sens |
| --- | --- | --- |
| $G$ | Poids de la personne $\vec P$ | Verticale vers le bas, sens $-\vec y$ |
| $A$ | Réaction du sol sur les deux pieds arrière $\vec A_{0\to2}$ | Verticale vers le haut, sens $+\vec y$ |
| $B$ | Réaction du sol sur les pieds avant $\vec B_{0\to1}$ | Verticale vers le haut, sens $+\vec y$ |

> [!METHODE]
> Écrire le système isolé avant de tracer les forces. Le couple entre l’assise et les pieds arrière est interne à $S$. Il devient extérieur lorsqu’on isole les pieds arrière seuls en Q1.5.

### Q1.3

> [!INDICATION]
> Projeter la somme des forces sur l’axe vertical. Pour la seconde équation, prendre $A$ comme point de calcul des moments.

> [!INDICATION]
> Les forces sont verticales. Sur le DR1, chercher les distances horizontales de $A$ aux lignes d’action du poids et de la réaction en $B$.

#### Solution

La montée est modélisée par une succession de positions d’équilibre. Dans le sens positif de $\vec y$, les deux réactions du sol ont une composante positive et le poids a la composante $-P$.

$$\boxed{Y_A+Y_B-P=0}$$

La ligne d’action de la réaction en $A$ passe par le point où l’on calcule le moment. Son moment y est nul. À droite de $A$, la force en $B$ tend à faire tourner le système dans le sens trigonométrique. Le poids, appliqué lui aussi à droite de $A$, tend à le faire tourner dans le sens horaire. En projetant sur $\vec z$, on obtient

$$\boxed{(x_B-x_A)Y_B-(x_G-x_A)P=0}$$

> [!METHODE]
> Un calcul de moment en un point par lequel passe une force inconnue élimine cette force de l’équation de moment. Ici, on résout d’abord cette équation pour $Y_B$, puis on revient à l’équilibre des forces pour obtenir $Y_A$.

### Q1.4

> [!INDICATION]
> Lire sur le DR1 les abscisses de $A$, $B$ et $G$ à partir de $O$. Reconstituer les deux bras de levier à partir de $A$.

> [!INDICATION]
> Après le calcul des forces, utiliser l’échelle graphique comme une conversion de newtons en centimètres.

#### Solution

Les cotes du DR1 donnent $x_A=-403\,\mathrm{mm}$, $x_B=360\,\mathrm{mm}$ et $x_G=-74\,\mathrm{mm}$. Les points $A$ et $G$ se trouvent à gauche de $O$. Les différences d’abscisses valent

$$x_B-x_A=763\,\mathrm{mm}$$

$$x_G-x_A=329\,\mathrm{mm}$$

Avec $P=Mg$, on trouve $P=1\,500\,\mathrm N$. L’équilibre des moments et celui des forces conduisent respectivement à

$$Y_B=P\frac{x_G-x_A}{x_B-x_A}$$

$$\boxed{Y_B\simeq647\,\mathrm N}$$

$$Y_A=P-Y_B$$

$$\boxed{Y_A\simeq853\,\mathrm N}$$

Les deux réactions sont positives, ce qui confirme le sens représenté sur le premier schéma. Sur le deuxième schéma du DR1, la longueur $\ell$ de la flèche et la norme de la réaction en $A$ sont liées par l’échelle de $200\,\mathrm{N\,cm^{-1}}$.

$$\ell=\frac{Y_A}{200\,\mathrm{N\,cm^{-1}}}$$

On trace **une flèche verticale montante de $4{,}27\,\mathrm{cm}$ à partir de $A$** et on la légende $\vec A_{0\to2}$.

### Q1.5

> [!INDICATION]
> Isoler les pieds arrière et recenser les actions du sol et de l’assise. Examiner ce qui subsiste dans le moment en $O$ projeté sur l’axe de la liaison.

#### Solution

L’action de la liaison pivot en $O$ ne transmet aucun moment selon $\vec z$. Le couple moteur transmis par l’assise aux pieds arrière est dirigé suivant $+\vec z$. La réaction du sol en $A$, à gauche de $O$, a pour moment selon cet axe

$$M_{O,z}(\vec A_{0\to2})=(x_A-x_O)Y_A$$

Le moment de la réaction est négatif. Pour l’équilibrer, il faut le couple

$$C_{\mathrm{pm}}=(x_O-x_A)Y_A$$

Le bras de levier vaut $0{,}403\,\mathrm m$. Avec $Y_A\simeq853\,\mathrm N$, on obtient

$$\boxed{C_{\mathrm{pm}}\simeq344\,\mathrm{N\,m}}$$

Par symétrie, chaque chaîne fournit la moitié de ce couple. On retrouve **$C_{\mathrm{pm1}}\simeq172\,\mathrm{N\,m}$**.

> [!PIEGE]
> Le calcul précédent porte sur les deux pieds arrière réunis. Pour dimensionner un seul moteur, utiliser le couple de sortie d’une seule chaîne.

### Q1.6

> [!INDICATION]
> Relier les puissances d’entrée et de sortie avec le rendement. En rotation, exprimer chacune en fonction du couple et de la vitesse angulaire.

> [!INDICATION]
> Définir le rapport global comme la vitesse de sortie divisée par la vitesse du moteur. Éliminer ensuite les vitesses dans l’égalité des puissances.

#### Solution

Chaque rapport $R_i$ est le quotient de la vitesse de sortie de l’étage $i$ par sa vitesse d’entrée. Les vitesses intermédiaires se simplifient dans le produit des rapports.

$$R_{\mathrm{global}}=R_1R_2R_3$$

$$R_{\mathrm{global}}\simeq3{,}158\times10^{-4}$$

De même, la puissance de sortie de chaque étage vaut son rendement multiplié par sa puissance d’entrée. Le rendement de la chaîne vaut

$$\eta_{\mathrm{global}}=\eta_1\eta_2\eta_3$$

$$\eta_{\mathrm{global}}=0{,}5238$$

La puissance mécanique d’un arbre en rotation est le produit $C\omega$. On applique le rendement à la puissance qui entre dans la transmission.

$$C_{\mathrm{pm1}}\omega_{\mathrm{pm1}}=\eta_{\mathrm{global}}C_{\mathrm{moteur}}\omega_{\mathrm{moteur}}$$

La vitesse du pied s’écrit $\omega_{\mathrm{pm1}}=R_{\mathrm{global}}\omega_{\mathrm{moteur}}$. Après substitution, on isole le couple à l’arbre moteur.

$$\boxed{C_{\mathrm{moteur}}=\frac{C_{\mathrm{pm1}}R_{\mathrm{global}}}{\eta_{\mathrm{global}}}}$$

Avec $C_{\mathrm{pm1}}=172\,\mathrm{N\,m}$,

$$\boxed{C_{\mathrm{moteur}}\simeq0{,}104\,\mathrm{N\,m}}$$

> [!METHODE]
> Vérifier le rôle du rendement en imaginant une transmission plus dissipative. À couple de sortie fixé, une baisse de rendement augmente le couple que doit fournir le moteur.

### Q1.7

> [!INDICATION]
> Dans la fiche technique, choisir la grandeur qui s’exprime dans la même unité que le résultat de Q1.6. Les deux valeurs doivent se rapporter au même arbre.

#### Solution

Le couple nécessaire par moteur vaut $0{,}104\,\mathrm{N\,m}$ selon l’énoncé. La fiche du moteur EC035.12E donne un couple nominal de $0{,}11\,\mathrm{N\,m}$. Il reste une marge de couple de l’ordre de $0{,}006\,\mathrm{N\,m}$ à l’arbre de chaque moteur. **La motorisation peut assurer la montée d’une personne de $150\,\mathrm{kg}$ dans la configuration étudiée.**

## Sous-partie 2 — Analyse de l’autonomie de la batterie pour une utilisation à mi-charge

Le courant simulé concerne une seule chaîne. Le courant mesuré sur l’appareil provient de la batterie qui alimente les deux chaînes. Pour comparer deux courbes, choisir d’abord la même grandeur et la même phase. Pour estimer l’autonomie, utiliser la charge électrique prélevée pendant le cycle complet.

### Q1.8

> [!INDICATION]
> Lire l’ordonnée du sommet de la courbe de couple. Pour le DR2, suivre les flèches des cases et identifier la fonction du bloc pointé par chacune.

#### Solution

La courbe de la figure 10 culmine vers $13\,\mathrm s$. L’ordonnée de ce sommet donne **$C_{\mathrm{pm1,max}}\simeq86\,\mathrm{N\,m}$** pour un pied lors de la levée de $75\,\mathrm{kg}$.

Sur le DR2, la batterie alimente le moteur et la transmission se lit de gauche à droite. Le couple de frottement est injecté dans une branche distincte sur l’arbre moteur.

| Case du DR2 | Valeurs à reporter |
| --- | --- |
| Batterie à l’extrémité gauche, deux lignes | $U_{\mathrm{batt}}=12\,\mathrm V$ et $Q_{\mathrm{batt}}=5\,\mathrm{A\,h}$ |
| Case pointant vers le moteur | $K_c=0{,}021\,\mathrm{N\,m\,A^{-1}}$ |
| Premier réducteur, planétaire | $R_1=1/190$ et $\eta_1=60\,\%$ |
| Deuxième réducteur, à chaîne | $R_2=12/40$ et $\eta_2=97\,\%$ |
| Troisième réducteur, à engrenage | $R_3=10/50$ et $\eta_3=90\,\%$ |
| Case inférieure gauche, entrée du bloc de frottement | $C_{\text{frottement moteur}}=6\times10^{-4}\,\mathrm{N\,m}$ |

La valeur du couple de frottement est donnée en norme. Le gain $-1$ déjà présent dans sa branche impose le sens opposé à la rotation modélisée.

### Q1.9

> [!INDICATION]
> Utiliser deux points différents sur la courbe de la figure 12. Son point le plus haut donne une ordonnée et son dernier point donne une abscisse.

#### Solution

Le maximum est à peu près à mi-hauteur entre les graduations $2{,}5\,\mathrm A$ et $3{,}0\,\mathrm A$. La courbe démarre à $0\,\mathrm s$ et finit un peu après $25\,\mathrm s$. Par lecture graphique,

$$\boxed{I_{\mathrm{moteur1,sim,max}}\simeq2{,}75\,\mathrm A}$$

$$\boxed{t_{\text{montée,sim}}\simeq27\,\mathrm s}$$

La simulation porte sur le courant d’un moteur pendant la levée de la charge de $75\,\mathrm{kg}$.

### Q1.10

> [!INDICATION]
> Prendre la courbe de montée de la figure 13 et lire sa plus grande ordonnée pendant la levée.

> [!INDICATION]
> Écrire le bilan du courant fourni aux deux chaînes. Utiliser leur symétrie pour remonter au courant d’une chaîne.

#### Solution

Le maximum de la mesure batterie est voisin de **$5{,}7\,\mathrm A$**. Il se situe sur la partie élevée de la trace grise. Le trait horizontal en pointillés marque la moyenne de montée, utile à partir de Q1.13.

Dans le modèle du sujet, le courant de la carte de commande est négligé et les deux chaînes identiques absorbent le même courant.

$$I_{\mathrm{batt}}=I_{\mathrm{moteur1}}+I_{\mathrm{moteur2}}$$

$$I_{\text{moteur1,réel,max}}=\frac{I_{\mathrm{batt,max}}}{2}$$

$$\boxed{I_{\text{moteur1,réel,max}}\simeq2{,}85\,\mathrm A}$$

Les derniers chiffres dépendent de la lecture du maximum sur une courbe bruitée.

### Q1.11

> [!INDICATION]
> Identifier le commencement de la levée à l’aide de la flèche de la figure 13. Soustraire cette date de la date d’arrêt.

> [!INDICATION]
> Comparer séparément les deux maxima par moteur, puis les deux durées de levée. Diviser chaque écart absolu par la valeur mesurée qui lui correspond.

#### Solution

Après le démarrage des moteurs, les pieds pivotent jusqu’au contact avec le sol. La levée commence lorsque la trace se remet à monter, vers $2{,}5\,\mathrm s$. Elle se termine à la coupure du courant, vers $30\,\mathrm s$.

$$t_{\text{montée,réel}}=t_{\mathrm{fin}}-t_{\text{début de levée}}$$

$$\boxed{t_{\text{montée,réel}}\simeq27{,}5\,\mathrm s}$$

Le courant simulé par moteur vaut au maximum $2{,}75\,\mathrm A$. La mesure à comparer est celle obtenue pour un moteur en Q1.10.

$$e_I=\frac{\lvert I_{\mathrm{moteur1,sim,max}}-I_{\text{moteur1,réel,max}}\rvert}{I_{\text{moteur1,réel,max}}}$$

$$e_I\simeq3{,}5\,\%$$

La durée simulée vaut environ $27\,\mathrm s$. On applique la même définition d’écart relatif aux durées.

$$e_t=\frac{\lvert t_{\text{montée,sim}}-t_{\text{montée,réel}}\rvert}{t_{\text{montée,réel}}}$$

$$e_t\simeq1{,}8\,\%$$

**Les écarts de quelques pour cent sont faibles. Ils justifient l’utilisation du modèle pour ces deux grandeurs à mi-charge.**

### Q1.12

> [!INDICATION]
> Cette fois, repérer tout l’intervalle pendant lequel la batterie débite en montée, puis celui de la descente. Exprimer l’exigence 1.3 dans la même unité.

#### Solution

La montée complète commence au démarrage des moteurs à $t\simeq0\,\mathrm s$. Elle comprend la rotation des pieds avant le contact avec le sol, puis la levée de la personne. La durée lue sur la figure 13 est d’environ $30\,\mathrm s$. La courbe de descente à vide donne environ $25\,\mathrm s$.

$$t_{\mathrm{total}}=t_{\text{montée complète}}+t_{\mathrm{descente}}$$

$$\boxed{t_{\mathrm{total}}\simeq55\,\mathrm s}$$

Si la minute de l’exigence 1.3 est comptée du début d’un cycle au début du suivant, il reste environ $5\,\mathrm s$ après la descente. **La cadence d’un cycle par minute est donc compatible avec les durées mesurées à mi-charge.** Si l’intervalle désigne un temps de repos après la descente, il faudrait connaître la date du démarrage suivant pour le vérifier.

### Q1.13

> [!INDICATION]
> Sur chaque tracé de la figure 13, remplacer le courant variable par le courant moyen indiqué. Utiliser la durée totale de la phase correspondante.

> [!INDICATION]
> Pour convertir, partir de la charge fournie par un courant d’un ampère pendant une heure.

#### Solution

La quantité d’électricité consommée est l’aire sous la courbe du courant. Sur un intervalle de durée $\Delta t$, le rectangle de hauteur $I_{\mathrm{moy}}$ a la même aire que la courbe sur cet intervalle.

$$Q=I_{\mathrm{moy}}\,\Delta t$$

On lit $4{,}5\,\mathrm A$ pour la montée à mi-charge et $0{,}6\,\mathrm A$ pour la descente à vide. En les multipliant par les durées respectives de $30\,\mathrm s$ et $25\,\mathrm s$, on obtient

$$Q_{\text{montée}}\simeq135\,\mathrm{A\,s}$$

$$Q_{\mathrm{descente}}\simeq15\,\mathrm{A\,s}$$

Une heure dure $3\,600\,\mathrm s$. Il faut donc diviser les valeurs en ampères-secondes par $3\,600$.

$$Q_{\text{montée}}\simeq0{,}0375\,\mathrm{A\,h}$$

$$Q_{\mathrm{descente}}\simeq0{,}00417\,\mathrm{A\,h}$$

Le cycle réunit les deux phases. Il consomme environ $150\,\mathrm{A\,s}$.

$$\boxed{Q_{\mathrm{totale}}\simeq0{,}042\,\mathrm{A\,h}}$$

> [!PIEGE]
> Pour l’autonomie, utiliser le courant moyen débité par la batterie. Cette mesure tient déjà compte des deux moteurs. Le courant maximal sert à la comparaison de Q1.11.

### Q1.14

> [!INDICATION]
> Calculer la fraction utilisable de la capacité nominale. Chercher ensuite combien de charges d’un cycle tiennent dans cette réserve.

#### Solution

La batterie entièrement chargée stocke $5\,\mathrm{A\,h}$. L’énoncé autorise une décharge correspondant à 90 % de cette quantité.

$$Q_{\mathrm{disponible}}=0{,}90\,Q_{\mathrm{batterie}}$$

$$Q_{\mathrm{disponible}}=4{,}5\,\mathrm{A\,h}$$

Le quotient par la charge d’un cycle est sans unité. On retient l’entier inférieur, car on compte les cycles complets.

$$N_{\mathrm{cycles}}=\left\lfloor\frac{Q_{\mathrm{disponible}}}{Q_{\mathrm{totale}}}\right\rfloor$$

En utilisant $0{,}042\,\mathrm{A\,h}$, on obtient **107 cycles complets**. En gardant $150\,\mathrm{A\,s}$ jusqu’à la division finale, le calcul donne $108$ cycles. Cet écart d’un cycle vient de l’arrondi d’une charge elle-même estimée à partir des courbes.

**L’autonomie estimée dépasse les 80 cycles exigés à $75\,\mathrm{kg}$ par le critère 4.1.**

## Sous-partie 3 — Analyse de l’affichage de l’état de charge de la batterie et des conditions de montée

Le pont diviseur produit une tension compatible avec le CAN du microcontrôleur. Le CAN lui associe un code entier. L’affichage dépend de ce code. L’autorisation de monter dépend des états logiques transmis par les capteurs et les commandes.

### Q1.15

> [!INDICATION]
> Dans la formule du pont diviseur, simplifier par la tension de la batterie. Comparer le rapport obtenu à celui demandé.

> [!INDICATION]
> Lire les tensions batterie à 60 % et 20 % dans le DR3. Regarder comment ses autres tensions de test sont présentées.

#### Solution

Le CAN prélève un courant négligeable à l’entrée indiquée sur la figure 17. Le facteur du pont est donc fixé par les deux résistances. Pour obtenir le tiers de la tension batterie, il faut

$$\frac{R_2}{R_1+R_2}=\frac13$$

Le dénominateur doit valoir trois fois le numérateur. On en déduit

$$R_1=2R_2$$

$$\boxed{R_1=24\,\mathrm{k\Omega}}$$

La tension à inscrire se calcule par $U_{\mathrm{test}}=U_{\mathrm{batt}}/3$. Les exemples du DR3 coupent les décimales après le centième de volt. On peut présenter les deux cases de la même façon.

| Charge | $U_{\mathrm{batt}}$ | $U_{\mathrm{test}}$ issu du calcul | Présentation au centième du DR3 |
| --- | ---: | ---: | ---: |
| 60 % | 12,24 V | $4{,}08\,\mathrm V$ | **4,08 V** |
| 20 % | 11,66 V | $3{,}88666\ldots\,\mathrm V$ | **3,88 V** |

Garder en mémoire la valeur avant troncature pour la conversion numérique de Q1.17.

### Q1.16

> [!INDICATION]
> Calculer le nombre de codes possibles sur 10 bits et répartir la plage de 5 V en autant d’intervalles.

#### Solution

Sur 10 bits, le convertisseur dispose de $2^{10}$ codes, de 0 à 1023. Le quantum est la largeur de l’intervalle de tension associé à un code.

$$q=\frac{U_{\mathrm{ref}}}{2^n}$$

$$\boxed{q\simeq4{,}883\times10^{-3}\,\mathrm V}$$

La valeur utilisée pour les calculs de seuil est la fraction exacte $5/1024\,\mathrm V$. La tension d’entrée reste dans la plage de conversion, puisque même la batterie chargée à 100 % donne environ $4{,}24\,\mathrm V$ après le pont diviseur.

### Q1.17

> [!INDICATION]
> Chercher combien de quanta contient la tension à convertir. Appliquer ensuite la règle de la dernière colonne du DR3.

> [!INDICATION]
> Près d’un entier, garder les chiffres du calcul avant de choisir le code. Comparer aussi avec ce qui se passe si l’on reprend la tension tronquée du tableau.

#### Solution

La quatrième colonne contient le quotient de la tension de test par le quantum. La cinquième contient sa partie entière.

$$N_{\text{calculé}}=\frac{U_{\mathrm{test}}}{q}$$

$$N=\left\lfloor N_{\text{calculé}}\right\rfloor$$

Pour les deux lignes à compléter, le calcul à partir de $U_{\mathrm{batt}}/3$ donne

| Charge | $N_{\text{calculé}}$ | Code entier $N$ |
| --- | ---: | ---: |
| 60 % | $835{,}584$ | **835** |
| 20 % | $795{,}989\ldots$ | **795** |

> [!PIEGE]
> Arrondir $795{,}989\ldots$ avant d’en prendre la partie entière peut faire changer de code. Le DR3 mélange aussi les conventions. Ses trois exemples se retrouvent en utilisant les tensions déjà tronquées. À 20 %, partir de $3{,}88\,\mathrm V$ donne $N_{\text{calculé}}=794{,}624$, soit le code 794. Le seuil 795 imprimé dans le programme s’obtient avec le calcul à pleine précision.

### Q1.18

> [!INDICATION]
> Repérer la place de la LED rouge et l’ordre des cinq LED vertes dans la liste. Pour chaque case, allumer les LED vertes en partant de la première.

> [!INDICATION]
> Une période du clignotement comporte une durée d’allumage et une durée d’extinction. La première est déjà indiquée.

#### Solution

La liste d’états commence par la LED rouge, suivie des cinq LED vertes, du bas vers le haut de l’indicateur. La branche au-dessus du seuil de 60 % allume les quatre premières LED vertes. Celle au-dessus du seuil de 20 % en allume deux. Les comparaisons du DR3 sont rangées du seuil le plus élevé au plus bas. Une branche s’exécute si sa condition est vraie et que les conditions précédentes sont fausses.

Dans la dernière branche, le premier délai maintient la LED rouge allumée pendant une demi-seconde. Le second délai doit aussi être de $500\,\mathrm{ms}$ pour que les deux phases durent ensemble une seconde.

```python
while True:
    valeur = U_test_batt.read_analog()
    if valeur > 851:
        controle_leds([0, 1, 1, 1, 1, 1])
    elif valeur > 835:
        controle_leds([0, 1, 1, 1, 1, 0])
    elif valeur > 815:
        controle_leds([0, 1, 1, 1, 0, 0])
    elif valeur > 795:
        controle_leds([0, 1, 1, 0, 0, 0])
    elif valeur > 784:
        controle_leds([0, 1, 0, 0, 0, 0])
    else:
        controle_leds([1, 0, 0, 0, 0, 0])
        sleep(500)
        controle_leds([0, 0, 0, 0, 0, 0])
        sleep(500)
```

> [!METHODE]
> Tester les frontières en lisant le code. À la valeur brute 784, la dernière comparaison stricte échoue et le programme entre dans la branche de clignotement.

### Q1.19

> [!INDICATION]
> Traduire les conditions exigées simultanément par des conjonctions. Regrouper les deux origines possibles de l’ordre de montée avant de les combiner aux autres conditions.

#### Solution

Le montage, le cordon d’urgence et l’absence de position haute doivent être vérifiés simultanément. La demande de montée est vraie si au moins une des deux commandes est appuyée. La négation porte sur la variable qui signale que le siège a atteint la position haute.

```python
montee = (
    montage_correct
    and cordon_urgence
    and not position_haute
    and (cde_montee_siege or cde_montee_telecommande)
)
```

> [!PIEGE]
> Les parenthèses autour de l’alternative garantissent que les trois conditions d’autorisation s’appliquent à chacune des deux commandes.

### Q1.20

> [!INDICATION]
> Pour chaque identifiant, retrouver la fonction correspondante dans la figure 4. Appuyer la conclusion sur la logique de montée ou sur les états effectivement produits par le programme.

#### Solution

- **3.1 — Condition de mise en marche.** La variable `montage_correct` est vraie quand les quatre pieds et les deux demi-dossiers sont tous détectés. L’équation de montée exige cette variable et les voyants de la figure 3 signalent l’assemblage correct. La condition de montage est donc prise en compte.
- **3.2 — Arrêt d’urgence.** Le retrait du cordon met `cordon_urgence` à faux, ce qui rend `montee` fausse même si une commande reste appuyée. La fonction d’arrêt est ainsi vérifiée pour la montée commandée par l’équation.
- **4.3 — Indication du niveau de charge.** La combinaison du pont diviseur, du CAN et du programme fournit cinq niveaux à LED vertes et un clignotement rouge au seuil bas. Sur le DR3, le rouge clignote pour les codes entiers inférieurs ou égaux à 784. Le scénario demande le rouge dès 10 % et l’exigence de la figure 4 formule une limite strictement inférieure à 10 %.

Avec la tension $U_{\mathrm{batt}}/3$ non tronquée, on peut tester directement les seuils du programme.

- À 80 %, le code 853 dépasse 851. Cinq LED vertes s’allument au lieu de quatre.
- À 40 %, le code 816 dépasse 815. Trois LED vertes s’allument au lieu de deux.
- À 10 %, le code 785 dépasse 784. Une LED verte reste allumée et la LED rouge reste éteinte.

**Les états d’affichage demandés sont disponibles, mais les seuils imprimés ne reproduisent pas exactement le scénario de la page 15 à ces trois bornes.**

## Partie 2 — Sciences physiques

## Exercice A — Galaxie d’Andromède

On relie le mouvement de la source à l’intervalle entre l’arrivée de deux fronts d’onde. La fréquence est l’inverse de la période. Dans le vide, le produit de la fréquence par la longueur d’onde vaut $c$.

### Q1

> [!INDICATION]
> Comparer ce que mesure un observateur quand la distance à la source diminue ou augmente au cours du temps.

#### Solution

L’effet Doppler est **la variation de la fréquence reçue par rapport à la fréquence émise liée au mouvement relatif de la source et de l’observateur**. Quand la distance diminue, les fronts d’onde successifs arrivent plus rapprochés dans le temps et la fréquence reçue augmente. Quand la distance augmente, ils arrivent plus espacés dans le temps et la fréquence reçue diminue.

### Q2

> [!INDICATION]
> Suivre deux fronts émis à une période d’intervalle. Pour chacun, écrire la date de réception comme la somme de la date d’émission et de la durée du trajet.

> [!INDICATION]
> Calculer de combien la distance source-récepteur a diminué à la seconde émission. Soustraire ensuite les deux dates de réception.

#### Solution

On se place dans le référentiel du récepteur et on adopte le modèle de l’énoncé, dans lequel deux émissions successives sont espacées de $T_{\mathrm e}$, période de la source. Le premier front est émis à la date zéro alors que la source est à la distance $L$. Il arrive à la date

$$t_1=\frac Lc$$

Le second front est émis à la date $T_{\mathrm e}$. Durant ce temps, la source a parcouru $vT_{\mathrm e}$ vers le récepteur. Le front parcourt donc la distance $L-vT_{\mathrm e}$ et arrive à la date

$$t_2=T_{\mathrm e}+\frac{L-vT_{\mathrm e}}c$$

La période reçue $T_{\mathrm r}$ est l’intervalle entre ces arrivées.

$$T_{\mathrm r}=t_2-t_1$$

$$T_{\mathrm r}=T_{\mathrm e}\left(1-\frac vc\right)$$

En utilisant $f_{\mathrm e}=1/T_{\mathrm e}$ et $f_{\mathrm r}=1/T_{\mathrm r}$, on obtient

$$\boxed{f_{\mathrm r}=\frac{f_{\mathrm e}}{1-v/c}}$$

> [!METHODE]
> Vérifier le signe sur le dessin mental des trajets. Au rapprochement, le second trajet est plus court. La période reçue diminue et la fréquence augmente, conformément à Q1.

### Q3

> [!INDICATION]
> Exprimer les deux vitesses dans la même unité, puis calculer leur rapport.

#### Solution

La vitesse radiale estimée par Slipher est d’environ $300\,\mathrm{km\,s^{-1}}$, soit $3{,}0\times10^5\,\mathrm{m\,s^{-1}}$. La célérité de la lumière vaut $3{,}0\times10^8\,\mathrm{m\,s^{-1}}$.

$$\frac vc\simeq1{,}0\times10^{-3}$$

Ce nombre sans unité vaut un millième. **Le rapport $v/c$ est suffisamment petit devant 1 pour utiliser l’approximation proposée.**

### Q4

> [!INDICATION]
> Appliquer l’approximation au facteur qui multiplie la fréquence émise dans la relation de Q2. Soustraire ensuite la fréquence de référence.

#### Solution

Pour $x=v/c$, la relation donnée permet d’écrire

$$f_{\mathrm r}\simeq f_{\mathrm e}\left(1+\frac vc\right)$$

En développant, le terme constant est $f_{\mathrm e}$. Il disparaît dans la différence $\delta f=f_{\mathrm r}-f_{\mathrm e}$. Il reste

$$\boxed{\delta f\simeq f_{\mathrm e}\frac vc}$$

Comme le rapport $v/c$ est positif dans le cas étudié, le décalage de fréquence est positif.

### Q5

> [!INDICATION]
> Associer la longueur d’onde de référence à la fréquence émise à l’aide de la célérité dans le vide. Convertir la longueur d’onde en mètres avant l’application numérique.

#### Solution

Pour la raie de référence, on a

$$f_{\mathrm e}=\frac c{\lambda_0}$$

La fréquence émise est donc d’environ $4{,}571\times10^{14}\,\mathrm{Hz}$. Dans l’expression du décalage, la célérité se simplifie.

$$\delta f\simeq\frac v{\lambda_0}$$

Avec $\lambda_0=656{,}3\times10^{-9}\,\mathrm m$ et $v\simeq3{,}0\times10^5\,\mathrm{m\,s^{-1}}$,

$$\boxed{\delta f\simeq+4{,}6\times10^{11}\,\mathrm{Hz}}$$

Le décalage absolu est de l’ordre de centaines de gigahertz. Il représente environ un millième de la fréquence de cette raie.

### Q6

> [!INDICATION]
> Reconstituer la fréquence reçue à partir de la fréquence émise et du décalage. En déduire la longueur d’onde correspondante.

#### Solution

La fréquence qu’il faut convertir en longueur d’onde est

$$f_{\mathrm r}=f_{\mathrm e}+\delta f$$

Dans le vide, $\lambda=c/f_{\mathrm r}$. En utilisant le décalage de Q4 pour garder la précision des calculs précédents, on trouve

$$\lambda\simeq\frac{\lambda_0}{1+v/c}$$

$$\boxed{\lambda\simeq655{,}6\,\mathrm{nm}}$$

La longueur d’onde de référence vaut $656{,}3\,\mathrm{nm}$. **La raie reçue est décalée d’environ $0{,}7\,\mathrm{nm}$ vers les longueurs d’onde plus courtes**, comme attendu pour une source qui se rapproche.

> [!PIEGE]
> Conserver des chiffres intermédiaires pour $f_{\mathrm e}$ et $\delta f$. La variation relative recherchée est de l’ordre de $10^{-3}$.

### Q7

> [!INDICATION]
> Reprendre le raisonnement sur les durées de trajet avec une source qui s’éloigne. Relier ensuite le signe du décalage en fréquence au sens de variation de la longueur d’onde.

#### Solution

Quand la source s’éloigne, le second front d’onde part de plus loin que le premier. Le temps qui sépare leurs arrivées est donc plus grand que la période d’émission. Comme la fréquence est l’inverse de la période, $f_{\mathrm r}$ devient inférieure à $f_{\mathrm e}$.

$$\boxed{\delta f<0}$$

La longueur d’onde augmente puisque la célérité est la même et que $\lambda=c/f$. Dans le spectre visible, le rouge se trouve à l’extrémité des grandes longueurs d’onde. **« Vers le rouge » désigne le sens du déplacement des raies dans le spectre** des galaxies qui s’éloignent.

## Exercice B — Le curling

Pendant le lancer, la deuxième loi de Newton relie la somme des forces à l’accélération. Après le lâcher, le théorème de l’énergie cinétique permet de relier directement la perte de vitesse à la distance parcourue sous l’effet du frottement.

### Q1

> [!INDICATION]
> Lister les interactions de la pierre avec la Terre, la glace et le joueur. Décomposer l’action de la glace en une composante verticale et une composante horizontale.

> [!INDICATION]
> Utiliser l’équilibre vertical avant de calculer la force de frottement.

#### Solution

Le poids se calcule à partir de la masse et de la pesanteur.

$$P=mg$$

La trajectoire est horizontale. La réaction normale de la glace a donc la même norme que le poids.

$$R_n=P$$

Le frottement a la norme $f=\mu R_n$. La poussée du joueur a la norme donnée par le sujet. On obtient le bilan suivant.

| Force exercée sur la pierre | Direction et sens | Norme calculée ou donnée |
| --- | --- | ---: |
| Poids $\vec P$ | Verticale descendante | $196\,\mathrm N$ |
| Réaction normale $\vec R_n$ | Verticale montante | $196\,\mathrm N$ |
| Poussée $\vec F$ | Horizontale vers les $x$ croissants | $35\,\mathrm N$ |
| Frottement $\vec f$ | Horizontale vers les $x$ décroissants | $3{,}92\,\mathrm N$ |

On garde les valeurs intermédiaires ci-dessus avec leurs chiffres de calcul pour les questions suivantes.

### Q2

> [!INDICATION]
> Sur la vue de profil, placer d’abord le poids au centre de gravité, puis les deux actions de la glace au contact. Terminer par l’action du joueur.

#### Solution

On note $H$ la poignée sur laquelle agit le joueur, $G$ le centre de gravité et $C$ le contact pierre-glace. L’axe $x$ est dirigé vers la droite, dans le sens du déplacement.

```text
                 H ●───→ F
                ┌───────────┐
                │ ● G   ↑ Rn│
                │ ↓ P   │   │     O
Piste ──────────┴───←───●───┴─────┼────→ x
                     f  C
```

Les flèches sont tracées sans échelle. La réaction normale est perpendiculaire à la glace et le frottement lui est tangent.

### Q3

> [!INDICATION]
> Appliquer la deuxième loi de Newton à la pierre. Réduire la somme vectorielle à sa composante suivant $\vec i$, puis examiner si elle varie au cours du lancer.

#### Solution

Dans le référentiel terrestre supposé galiléen, la deuxième loi de Newton s’écrit

$$m\vec a=\vec P+\vec R_n+\vec F+\vec f$$

Comme $\vec P$ et $\vec R_n$ se compensent, seules les composantes horizontales subsistent. La poussée a pour composante $F$ et le frottement a pour composante $-f$ sur $\vec i$.

$$\boxed{\vec a=\frac{F-f}{m}\,\vec i}$$

La poussée et le frottement sont constants au cours de cette phase. Comme $F>f$, l’accélération est dirigée vers les $x$ croissants. La vitesse augmente à partir du repos, suivant l’axe de la piste. Le mouvement est **rectiligne uniformément accéléré**.

### Q4

> [!INDICATION]
> Exploiter l’accélération constante et la vitesse initiale nulle. Remplacer le frottement par son expression en fonction de la masse.

#### Solution

Au lâcher, le temps écoulé depuis le début de la poussée est $t_1$. Avec une accélération constante et un départ au repos, la variation de vitesse est le produit de l’accélération par cette durée. Une fois le frottement exprimé par $f=\mu mg$, on obtient

$$\boxed{V_0=\frac{F-\mu mg}{m}\,t_1}$$

En utilisant la poussée de $35\,\mathrm N$, le frottement calculé en Q1 et $t_1=2{,}0\,\mathrm s$, on trouve $3{,}108\,\mathrm{m\,s^{-1}}$ avant arrondi.

$$\boxed{V_0\simeq3{,}1\,\mathrm{m\,s^{-1}}}$$

La valeur de calcul sera élevée au carré à la question suivante.

### Q5

> [!INDICATION]
> Choisir comme états initial et final le lâcher et l’arrêt. Déterminer le travail de chacune des forces sur cette portion horizontale.

> [!INDICATION]
> Par le théorème de l’énergie cinétique, l’énergie perdue est liée au travail de la force qui s’oppose au déplacement.

#### Solution

Après le lâcher, la pierre se déplace sur une distance $d$ sous l’action de son poids, de la réaction normale et du frottement. Les deux forces verticales sont perpendiculaires au déplacement et leur travail est nul. Le frottement, constant et opposé au mouvement, fournit le travail

$$W(\vec f)=-\mu mgd$$

Entre le lâcher et l’arrêt, l’énergie cinétique passe de $mV_0^2/2$ à zéro. Le théorème de l’énergie cinétique donne

$$0-\frac12mV_0^2=-\mu mgd$$

Les deux signes négatifs et la masse se simplifient. Il vient

$$\boxed{d=\frac{V_0^2}{2\mu g}}$$

Avec la vitesse de Q4 avant arrondi, on trouve $24{,}6\,\mathrm m$, soit **environ $25\,\mathrm m$** à deux chiffres significatifs.

> [!METHODE]
> Si la grandeur demandée est une distance d’arrêt et que le frottement est constant, le bilan d’énergie donne directement cette distance à partir de la vitesse initiale.

### Q6

> [!INDICATION]
> Lire l’abscisse du dernier point, où la vitesse est presque nulle, sur la figure 5. Retrouver sur la figure 1 l’abscisse du centre de la cible.

#### Solution

La pierre part de $O$ avec une vitesse d’environ $3{,}1\,\mathrm{m\,s^{-1}}$ sur la figure 5. Le nuage de points atteint une vitesse presque nulle vers **$24{,}5\,\mathrm m$**. Cette lecture concorde avec les $24{,}6\,\mathrm m$ trouvés par le bilan d’énergie.

Le schéma de la piste situe le centre à $28{,}35\,\mathrm m$ de la hogline. La pierre s’arrête presque $4\,\mathrm m$ avant le centre. À vitesse de lâcher fixée, le balayage réduit localement le frottement. Pour une même distance parcourue, la pierre perd alors moins d’énergie cinétique et peut aller plus loin.

### Q7

> [!INDICATION]
> Chercher sur la figure 6 les zones où la vitesse change peu alors que la pierre avance. Relever ensuite l’abscisse d’arrêt et la comparer à celle du centre.

#### Solution

Le premier palier se lit vers $1{,}7\,\mathrm{m\,s^{-1}}$, le second vers $0{,}95\,\mathrm{m\,s^{-1}}$. Sur ces paliers, le frottement est très faible dans le modèle de la simulation. Ils correspondent aux zones balayées **vers $17$ à $19\,\mathrm m$, puis vers $24$ à $26\,\mathrm m$**.

La pierre s’arrête vers $28{,}1\,\mathrm m$. Le centre est à $28{,}35\,\mathrm m$, à quelques décimètres de la position finale estimée. **Le balayage a permis de placer la pierre tout près du centre**, ce qui correspond à l’objectif du jeu.

> [!METHODE]
> Les mesures sont espacées régulièrement en temps. Lorsque la pierre ralentit, les points se rapprochent horizontalement. Pour repérer le balayage, regarder la faible variation de l’ordonnée sur une portion où la pierre avance.

## Bilan

- En statique, écrire le système isolé pour chaque bilan. Choisir un point de calcul des moments qui élimine une réaction inconnue. Lorsqu’on change de solide, réexaminer les actions extérieures.
- Dans une chaîne de puissance, calculer séparément le rapport de vitesses et le rendement. Pour l’autonomie, associer à chaque phase son courant moyen et sa durée totale, puis additionner les charges dans une même unité.
- Pour un affichage à seuils, calculer le quotient du CAN avant d’appliquer la partie entière. En Python, regrouper les choix entre plusieurs commandes et vérifier les valeurs à la frontière des intervalles.
- Pour l’effet Doppler, contrôler le sens du décalage en suivant deux fronts d’onde. Le même rapprochement fait augmenter la fréquence reçue et diminuer la longueur d’onde.
- Pour un mobile qui glisse, utiliser la deuxième loi de Newton pour déterminer la vitesse acquise au lancer, puis le théorème de l’énergie cinétique pour la distance d’arrêt. Une cohérence avec la courbe se vérifie en lisant à la fois la vitesse et la position.
