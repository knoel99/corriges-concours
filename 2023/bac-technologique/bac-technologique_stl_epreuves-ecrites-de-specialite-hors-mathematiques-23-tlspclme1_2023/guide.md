# Bac technologique STL — Épreuves écrites de spécialité hors mathématiques — 23-TLSPCLME1 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/555c9b6c663df2ddf32623c95b25ef6d08bd99c6#diff-c98491bf5430c6594f5c14adf33fa553635048f1cefb7e4d0adcab8a13b11b51) |

## Présentation du sujet

L’épreuve de sciences physiques et chimiques en laboratoire dure trois heures. Elle suit la transformation du jus de raisin, de l’étude de la maturité jusqu’aux contrôles liés à la fermentation et à la qualité du vin. Les quatre exercices sont obligatoires et indépendants. Le document réponse de la page 13 est à rendre avec la copie.

- **Exercice 1 — La piqûre acétique, 6 points.** On choisit un montage de distillation, puis on exploite un titrage pH-métrique pour retrouver la teneur initiale en acide éthanoïque.
- **Exercice 2 — Le raisin est-il arrivé à maturité ?, 5 points.** On inverse une droite d’étalonnage, on complète une fonction Python et on interprète une distribution de concentrations simulées.
- **Exercice 3 — Fermentation du jus de raisin, 5 points.** On suit l’information de la thermistance jusqu’aux DEL, puis on identifie les grandeurs d’une boucle de régulation.
- **Exercice 4 — Un jus de raisin limpide ?, 4 points.** On relie le pouvoir séparateur de l’œil à une taille et on compare deux mesures de la largeur d’une ouverture.

Les questions de stœchiométrie, de codage binaire et de moyenne mobilisent des relations directes. Les lectures de courbes et de photographies demandent davantage de temps. Une répartition possible est de consacrer environ 50 minutes au premier exercice, 40 minutes à chacun des deux suivants et 30 minutes au dernier, puis de garder 20 minutes pour relire les unités et les conclusions.

## Exercice 1 — La piqûre acétique

Le volume repéré sur la courbe donne accès à la quantité d’acide que la distillation a entraînée. Il faut ensuite tenir compte du rendement de récupération pour conclure sur le vin.

**Rappel de cours.** Dans un titrage, l’équivalence correspond aux proportions stœchiométriques entre l’espèce titrée et le réactif titrant ajouté. Avec une solution titrante de concentration connue, le volume à l’équivalence suffit pour calculer la quantité de titrant versée.

### Q1

> [!INDICATION]
> Identifier le danger signalé par les deux pictogrammes, puis associer chaque équipement à la zone du corps qu’il protège.

#### Solution

Le pictogramme de corrosion figure sous l’acide tartrique et sous l’hydroxyde de sodium dans le document 3. Le risque de projection lors des manipulations justifie des **lunettes de protection** pour les yeux et une **blouse fermée** pour la peau et les vêtements. Des **gants adaptés aux réactifs manipulés** protègent les mains lors des transferts et du dosage.

### Q2

> [!INDICATION]
> Relever le nom de la colonne imposée dans le protocole et suivre le trajet des vapeurs depuis le ballon jusqu’au récipient collecteur.

#### Solution

Le **montage 2** réunit les éléments demandés. La colonne de Vigreux, reconnaissable à ses pointes, est verticale au-dessus du ballon chauffé. Elle favorise la séparation des constituants par des condensations et des vaporisations successives. Le réfrigérant incliné qui lui succède condense les vapeurs sortantes. Le liquide s’écoule jusqu’au récipient de collecte en contrebas, où l’on récupère le distillat destiné au titrage.

> [!METHODE]
> Pour reconnaître une distillation, repérer le ballon où le liquide est chauffé, le trajet des vapeurs, puis le récipient où le condensat arrive. La colonne est située sur le trajet des vapeurs en amont du réfrigérant.

### Q3

> [!INDICATION]
> Dans chaque couple acide-base fourni, repérer l’espèce qui est présente au départ. Écrire le produit formé par chacune après le transfert d’un proton.

#### Solution

$\mathrm{CH_3COOH}$ est le donneur de proton et devient l’ion éthanoate $\mathrm{CH_3COO^-}$. $\mathrm{HO^-}$ capte ce proton et forme de l’eau.

$$\boxed{\mathrm{CH_3COOH_{(aq)}}+\mathrm{HO^-_{(aq)}}\longrightarrow\mathrm{CH_3COO^-_{(aq)}}+\mathrm{H_2O_{(l)}}}$$

La charge totale vaut $-1$ de chaque côté et tous les atomes sont conservés. Les coefficients de l’acide et de la base valent tous deux 1.

### Q4

> [!INDICATION]
> Écrire la dissociation de l’acide dans l’eau. Chercher ensuite une réaction qui consomme à la fois l’ion oxonium ainsi produit et l’ion hydroxyde du titrant.

> [!INDICATION]
> Utiliser l’autoprotolyse de l’eau dans le sens qui fait disparaître l’ion oxonium. Inverser la constante pour ce sens de réaction.

#### Solution

La dissociation de l’acide dans l’eau est associée à $K_A$.

$$\mathrm{CH_3COOH}+\mathrm{H_2O}\rightleftharpoons\mathrm{CH_3COO^-}+\mathrm{H_3O^+}$$

La réaction inverse de l’autoprotolyse de l’eau est associée à $1/K_e$.

$$\mathrm{H_3O^+}+\mathrm{HO^-}\rightleftharpoons2\,\mathrm{H_2O}$$

On additionne ces deux équations. Après simplification de l’ion oxonium et d’une molécule d’eau, on retrouve l’équation de Q3. La constante de cette réaction est le produit des deux constantes.

$$K=\frac{K_A}{K_e}$$

$$K=\frac{10^{-4{,}8}}{1{,}0\times10^{-14}}$$

$$\boxed{K\simeq1{,}6\times10^9}$$

Cette constante dépasse largement $10^4$. **La transformation est suffisamment favorisée dans le sens direct pour le titrage selon le critère de l’énoncé.**

### Q5

> [!INDICATION]
> Chercher la zone où un petit ajout de titrant produit la plus forte variation de pH. Lire ensuite la grandeur portée sur l’axe des volumes.

> [!INDICATION]
> Tracer deux tangentes parallèles sur les deux épaules du saut de pH. La parallèle située à mi-distance permet de repérer le point à projeter sur l’axe des volumes.

#### Solution

Sur la courbe de la page 13, le saut de pH se situe dans le voisinage de $17\,\mathrm{mL}$. Une fois les deux tangentes tracées, on construit la droite parallèle à égale distance des deux. Son intersection avec la courbe se trouve dans la partie la plus raide du saut. La projection de ce point sur l’axe des volumes donne

$$\boxed{V_e\simeq16{,}8\,\mathrm{mL}}$$

> [!PIEGE]
> Le pH à l’équivalence dépend des espèces en solution. Le repère graphique est la zone du saut. La présence de l’ion éthanoate explique que le pH au point d’équivalence puisse être supérieur à 7.

### Q6

> [!INDICATION]
> Reprendre les coefficients de l’équation de Q3 et calculer le nombre de moles d’ions hydroxyde versé au volume de Q5.

#### Solution

À l’équivalence, une mole d’ions hydroxyde a réagi pour chaque mole d’acide éthanoïque présente dans le distillat. La solution de soude a pour concentration $c_B$ et le volume versé à l’équivalence est $V_e$.

$$n_{\text{distillat}}=c_BV_e$$

Le volume doit être exprimé en litres pour que son produit par la concentration donne des moles.

$$n_{\text{distillat}}=1{,}50\times10^{-1}\times16{,}8\times10^{-3}\,\mathrm{mol}$$

$$\boxed{n_{\text{distillat}}\simeq2{,}52\times10^{-3}\,\mathrm{mol}}$$

Cette quantité correspond à l’acide effectivement transféré dans le distillat puis dosé.

### Q7

> [!INDICATION]
> Associer la quantité mesurée au volume de vin d’où elle provient. Identifier ce volume dans le protocole.

#### Solution

Le prélèvement de vin a un volume $V_{\text{vin}}$ de $20{,}0\,\mathrm{mL}$. La quantité d’acide obtenue en Q6 provient de ce prélèvement. En la rapportant à son volume, on trouve la concentration qui correspond à l’acide récupéré.

$$C_{\text{dosée}}=\frac{n_{\text{distillat}}}{V_{\text{vin}}}$$

$$C_{\text{dosée}}\simeq\frac{2{,}52\times10^{-3}}{20{,}0\times10^{-3}}\,\mathrm{mol\,L^{-1}}$$

$$\boxed{C_{\text{dosée}}\simeq1{,}26\times10^{-1}\,\mathrm{mol\,L^{-1}}}$$

> [!METHODE]
> À chaque étape, nommer le volume utilisé. Le volume versé par la burette sert à obtenir la quantité d’acide dosée. Le volume de vin prélevé sert à convertir cette quantité en concentration rapportée au vin.

### Q8

> [!INDICATION]
> Introduire la quantité d’acide initialement présente dans le prélèvement. Écrire la fraction de cette quantité que représente le distillat.

> [!INDICATION]
> Comparer des concentrations exprimées dans la même unité. La masse molaire permet de passer des moles aux grammes.

#### Solution

Le document 2 indique que la quantité dosée représente $80\,\%$ de la quantité présente dans le vin avant distillation. Comme les deux concentrations sont rapportées au même volume de vin,

$$C_{\text{dosée}}=0{,}80\,C_{\text{vin}}$$

$$C_{\text{vin}}=\frac{C_{\text{dosée}}}{0{,}80}$$

On multiplie ensuite la concentration molaire du vin par la masse molaire de l’acide éthanoïque.

$$C_{\text{massique, vin}}=M\,C_{\text{vin}}$$

$$C_{\text{massique, vin}}\simeq\frac{60{,}1\times0{,}126}{0{,}80}\,\mathrm{g\,L^{-1}}$$

$$\boxed{C_{\text{massique, vin}}\simeq9{,}5\,\mathrm{g\,L^{-1}}}$$

**Le vin a subi la piqûre acétique** selon le document 1, qui fixe la limite à $0{,}9\,\mathrm{g\,L^{-1}}$.

## Exercice 2 — Le raisin est-il arrivé à maturité ?

On mesure l’indice du jus pour remonter à sa concentration en sucre. La simulation exploite l’incertitude des grandeurs d’entrée pour apprécier la dispersion du résultat.

**Rappel de cours.** La droite d’étalonnage relie une grandeur mesurée à une concentration. Une fois cette relation inversée, chaque jeu de valeurs simulées de la mesure et des paramètres donne une concentration. La distribution des concentrations obtenues renseigne à la fois sur la valeur centrale et sur l’incertitude.

### Q1

> [!INDICATION]
> Traiter l’équation du document 2 comme une équation à résoudre pour la variable recherchée. Vérifier l’unité avec celle du coefficient directeur.

#### Solution

Dans l’équation de la droite, $n$ dépend de $C_m$. On retranche l’ordonnée à l’origine des deux côtés.

$$n-b=aC_m$$

Le coefficient directeur $a$ est non nul. En divisant par ce coefficient, on obtient la relation utilisée par la ligne 35.

$$\boxed{C_m=\frac{n-b}{a}}$$

La ligne 35 applique donc la relation d’étalonnage inversée aux valeurs tirées dans les lignes 32 à 34. Le numérateur est sans unité. La division par $a$, exprimé en $\mathrm{L\,g^{-1}}$, donne bien des $\mathrm{g\,L^{-1}}$.

### Q2

> [!INDICATION]
> Reprendre le principe de `a_mes()`. Relever dans le document 2 la valeur centrale et l’incertitude-type de l’ordonnée à l’origine.

#### Solution

Les lignes 18 à 21 ont la même structure que celles de la fonction qui simule $a$. On part cette fois de la valeur centrale de $b$ et de son incertitude-type.

```python
def b_mes():
    b_th = 1.3334
    u_b = 2e-4
    tirage = np.random.normal()
    return b_th + u_b * tirage
```

`np.random.normal()` fournit un tirage de moyenne nulle et d’écart-type 1. Après multiplication par `u_b`, l’écart-type des variations de $b$ vaut `u_b`. L’addition de `b_th` centre les tirages sur l’ordonnée à l’origine mesurée.

### Q3

> [!INDICATION]
> Placer le seuil du document 1 sur l’axe horizontal de l’histogramme. Repérer la zone qui contient la majorité des tirages.

> [!INDICATION]
> Comparer le seuil à la moyenne après avoir retranché une ou deux incertitudes-types. Observer aussi les queues de la distribution.

#### Solution

Pour les 50 000 concentrations simulées, le document 4 donne une moyenne de $224{,}2\,\mathrm{g\,L^{-1}}$ et une incertitude-type de $14{,}3\,\mathrm{g\,L^{-1}}$. Le maximum de l’histogramme est proche de $225\,\mathrm{g\,L^{-1}}$. Le seuil de $180\,\mathrm{g\,L^{-1}}$ se situe à l’extrémité de la queue gauche.

$$\overline{C_m}-2u(\overline{C_m})=195{,}6\,\mathrm{g\,L^{-1}}$$

Même cette valeur, située sous la moyenne, garde une marge de $15{,}6\,\mathrm{g\,L^{-1}}$ par rapport au seuil. **Le raisin peut être considéré comme suffisamment mûr au vu de la distribution et de l’incertitude.**

> [!METHODE]
> La moyenne donne le centre des tirages. La largeur de la distribution indique si l’écart au seuil est grand devant l’incertitude. Ici la majeure partie de la distribution est clairement du côté favorable.

### Q4

> [!INDICATION]
> Écrire une proportion entre le degré alcoolique et la masse de sucre par litre. Comparer ensuite le résultat au seuil du document 1, exprimé dans la même grandeur.

#### Solution

Par hypothèse, $17{,}0\,\mathrm{g\,L^{-1}}$ de sucre correspondent à un degré alcoolique de $1{,}00\,\%$. Avec la moyenne de Q3,

$$D_{\mathrm{alc}}=\frac{\overline{C_m}}{17{,}0\,\mathrm{g\,L^{-1}}}\times1{,}00\,\%$$

$$D_{\mathrm{alc}}\simeq\frac{224{,}2}{17{,}0}\times1{,}00\,\%$$

$$\boxed{D_{\mathrm{alc}}\simeq13{,}2\,\%}$$

Ce résultat est **supérieur au degré minimal de $10{,}5\,\%$** indiqué pour l’AOC Cahors. Même la concentration de $195{,}6\,\mathrm{g\,L^{-1}}$ utilisée comme repère bas en Q3 conduirait à environ $11{,}5\,\%$ dans ce modèle.

## Exercice 3 — Fermentation du jus de raisin

Le capteur transforme une variation de température en variation de résistance. Le montage convertit cette résistance en tension. Le microcontrôleur code la tension et commande la DEL correspondante. La boucle de régulation étudiée ensuite agit sur la puissance de chauffe.

**Rappel de cours.** La tension prélevée aux bornes d’une résistance dans un diviseur dépend de la fraction de résistance qu’elle représente dans le circuit série. Un convertisseur analogique-numérique associe un code entier à cette tension. Son quantum correspond à l’écart de tension entre deux codes successifs dans le modèle du document 4.

### Q1

> [!INDICATION]
> Sur la caractéristique, repérer les deux températures limites de la fermentation. Suivre l’évolution de la résistance quand on passe de l’une à l’autre.

#### Solution

Le document 1 place la température en ordonnée et la résistance en abscisse. On trace une horizontale à $30\,^\circ\mathrm{C}$, puis une autre à $28\,^\circ\mathrm{C}$. Pour chacune, on projette l’intersection avec la courbe sur l’axe des résistances. La CTN a sa plus faible résistance à la température la plus élevée de la plage.

$$\boxed{R_{\min}\simeq720\,\Omega}$$

À $28\,^\circ\mathrm{C}$, on lit la résistance maximale de la plage.

$$\boxed{R_{\max}\simeq780\,\Omega}$$

### Q2

> [!INDICATION]
> Repérer dans le programme le nom de la broche passée à `analogRead` et vérifier sa configuration dans `setup`.

#### Solution

`pinMode(A0, INPUT)` configure **A0 en entrée**. Le programme acquiert ensuite la tension par `analogRead(A0)`. Sur le montage, cette entrée est reliée au point milieu du diviseur de tension. L’autre borne de la CTN est reliée à la masse, ce qui permet de mesurer la tension de la CTN par rapport à cette référence.

### Q3

> [!INDICATION]
> Compter le nombre de choix pour chacun des dix bits. Inclure le mot binaire composé uniquement de zéros.

#### Solution

Chaque bit a deux états possibles. Les dix choix donnent

$$N_{\text{états}}=2^{10}$$

$$\boxed{N_{\text{états}}=1\,024}$$

Avec le code du zéro, le plus grand entier représenté est $1\,023$.

### Q4

> [!INDICATION]
> Utiliser la plage de conversion du document 4. Compter les intervalles entre les deux codes extrêmes.

#### Solution

La tension varie de $0$ à $5{,}0\,\mathrm{V}$. Les 1 024 codes délimitent 1 023 intervalles dans le modèle proposé.

$$q=\frac{\Delta U}{2^N-1}$$

$$q=\frac{5{,}0\,\mathrm{V}}{1\,023}$$

$$\boxed{q\simeq4{,}9\,\mathrm{mV}}$$

> [!METHODE]
> Le nombre de codes sert à décrire les valeurs disponibles. Le nombre d’intervalles mesure le nombre de pas entre le code zéro et le code maximal.

### Q5

> [!INDICATION]
> Associer la bonne résistance à chaque température à l’aide de Q1, puis remplacer $R_{\mathrm{CTN}}$ dans la relation du document 3.

#### Solution

Les deux résistances du pont diviseur sont en série. La tension d’alimentation se répartit entre elles proportionnellement à leurs résistances. La tension aux bornes de la CTN s’écrit

$$U_{\mathrm{CTN}}=5\,\mathrm{V}\times\frac{R_{\mathrm{CTN}}}{1\,000\,\Omega+R_{\mathrm{CTN}}}$$

À $28\,^\circ\mathrm{C}$, on utilise la résistance de $780\,\Omega$ lue sur la courbe.

$$U_{\mathrm{CTN}}(28\,^\circ\mathrm{C})\simeq\frac{5\times780}{1\,000+780}\,\mathrm{V}$$

$$\boxed{U_{\mathrm{CTN}}(28\,^\circ\mathrm{C})\simeq2{,}19\,\mathrm{V}}$$

À $30\,^\circ\mathrm{C}$, la résistance est proche de $720\,\Omega$.

$$U_{\mathrm{CTN}}(30\,^\circ\mathrm{C})\simeq\frac{5\times720}{1\,000+720}\,\mathrm{V}$$

$$\boxed{U_{\mathrm{CTN}}(30\,^\circ\mathrm{C})\simeq2{,}09\,\mathrm{V}}$$

Le résultat suit le sens de variation attendu. Lorsque la CTN chauffe, sa résistance diminue et elle reçoit une fraction plus faible de la tension d’alimentation.

### Q6

> [!INDICATION]
> Lire la condition qui précède les trois lignes. Sur le schéma, suivre chaque fil depuis la broche indiquée jusqu’à la DEL qu’elle commande.

#### Solution

Lorsque l’état lu est supérieur à 447, le programme exécute la première branche.

- En ligne 14, `digitalWrite(12, HIGH)` met la sortie 12 à l’état haut et **allume la DEL bleue**.
- En ligne 15, `digitalWrite(4, LOW)` met la sortie 4 à l’état bas et éteint la DEL rouge.
- En ligne 16, `digitalWrite(8, LOW)` met la sortie 8 à l’état bas et éteint la DEL verte.

Un code supérieur au seuil haut correspond à une tension élevée, donc à une résistance élevée et à une température trop basse. La DEL bleue est cohérente avec ce rôle.

### Q7

> [!INDICATION]
> Tester les conditions du programme dans l’ordre. Repérer la broche qui reçoit l’état `HIGH` dans la branche retenue.

#### Solution

Pour un code de 400, la première condition échoue et la deuxième est vraie, car 400 est inférieur à 427. Les lignes 21 à 23 mettent la broche 4 à l’état haut et les deux autres sorties à l’état bas. **La DEL rouge s’allume.** Un code faible correspond à une tension et à une résistance faibles, donc à une température élevée.

### Q8

> [!INDICATION]
> Chercher combien de pas de tension séparent 0 V de la tension demandée. Rapprocher le code calculé des seuils du programme.

#### Solution

On divise la tension par le quantum de Q4 sans arrondi intermédiaire.

$$\frac{2{,}09\,\mathrm{V}}{5{,}0\,\mathrm{V}/1\,023}=427{,}614$$

L’arrondi à l’entier le plus proche donne **428**. Si le convertisseur conserve seulement la partie entière du quotient, on obtient **427**, le seuil bas de la plage verte dans le programme. L’énoncé ne précise pas la convention de conversion en entier. Les deux codes se trouvent dans la branche qui allume la DEL verte.

> [!PIEGE]
> Arrondir dès le départ le quantum à $4{,}9\,\mathrm{mV}$ donne un quotient voisin de $426{,}53$. L’arrondi au plus proche donne alors 427, soit un code de moins qu’avec le quantum conservé jusqu’au bout.

### Q9

> [!INDICATION]
> Imaginer une réponse expérimentale à un changement de consigne. Examiner sa convergence, le temps qu’elle prend et sa valeur finale.

#### Solution

- **Stabilité.** Après une perturbation, la température évolue vers un régime établi.
- **Rapidité.** Le temps de réponse mesure le délai nécessaire pour que la température entre dans la zone de tolérance autour de sa valeur finale et y reste.
- **Précision.** L’écart restant entre la température régulée et la consigne en régime permanent mesure la précision.

### Q10

> [!INDICATION]
> Parmi les grandeurs proposées, identifier ce que le bain doit maintenir, ce que le régulateur peut modifier et ce qui influe sur les pertes thermiques.

#### Solution

| Rôle | Grandeur | Justification |
|---|---|---|
| Grandeur réglée | Température du bain thermostaté | Le système cherche à la maintenir autour de la consigne. |
| Grandeur réglante | Puissance de la résistance chauffante | Le système agit dessus pour modifier l’apport de chaleur au bain. |
| Grandeur perturbatrice | Température ambiante | Elle influe sur les échanges de chaleur entre le bain et le laboratoire. |

La mesure indique au régulateur l’état thermique du bain. L’action du régulateur sur la résistance chauffante modifie ensuite l’énergie fournie au bain.

## Exercice 4 — Un jus de raisin limpide ?

Il faut d’abord convertir un pouvoir séparateur angulaire en taille à la distance d’observation donnée. Cette taille sert de seuil pour les ouvertures du tamis, mesurées par deux méthodes.

**Rappel de cours.** Dans l’approximation des petits angles, la tangente d’un angle en radians est proche de la valeur de l’angle. Pour des mesures répétées, l’incertitude-type de la moyenne s’obtient à partir de l’écart-type expérimental et de la racine du nombre de mesures.

### Q1

> [!INDICATION]
> Représenter par un triangle le rayon de visée et la largeur de la particule. Relier la distance et la largeur à l’angle minimal perceptible.

#### Solution

La distance d’observation est $D$ et la largeur minimale cherchée est $d$. On choisit un axe de visée passant par l’un des bords de la particule. La largeur forme le côté opposé à l’angle $\alpha$ dans le triangle rectangle, et la distance d’observation forme le côté adjacent.

$$\tan\alpha=\frac{d}{D}$$

L’angle est très petit et donné en radians. On remplace donc sa tangente par sa valeur.

$$d\simeq D\alpha$$

$$d\simeq0{,}25\times3{,}0\times10^{-4}\,\mathrm{m}$$

$$\boxed{d\simeq75\,\mu\mathrm{m}}$$

Le seuil est associé à une observation à $25\,\mathrm{cm}$. Il dépend de la distance à laquelle on regarde la particule.

### Q2

> [!INDICATION]
> Repérer les deux graduations dans les photographies. Se servir de la zone étalonnée pour convertir une division de la graduation commune en micromètres.

> [!INDICATION]
> Sur la photo du tamis, lire la distance entre les deux bords intérieurs d’une ouverture grâce à la graduation présente sur cette photo.

#### Solution

Sur la première photographie, la longueur étalonnée de $1{,}00\,\mathrm{mm}$ correspond à environ 40 petits intervalles de la graduation micrométrique. Compter sur toute cette longueur limite l’effet de l’imprécision de lecture. On en déduit la longueur $p$ d’un petit intervalle.

$$p\simeq\frac{1{,}00\,\mathrm{mm}}{40}$$

$$p\simeq25\,\mu\mathrm{m}$$

Sur la seconde photographie, on choisit une ouverture aux bords visibles et on reporte ces deux bords sur la graduation, suivant une direction de mesure parallèle à la largeur. La lecture donne environ 5,4 petits intervalles, en estimant la fraction d’intervalle entre deux traits.

$$c_1\simeq5{,}4\,p$$

$$\boxed{c_1\simeq135\,\mu\mathrm{m}}$$

La valeur est une lecture approchée. Les contours des fils du tamis et l’épaisseur des graduations limitent le repérage des bords.

> [!PIEGE]
> Les deux images ont des agrandissements différents. Le transfert de l’étalonnage se fait au moyen du nombre de divisions de la graduation commune.

### Q3

> [!INDICATION]
> Utiliser chacune des huit valeurs du tableau, y compris les deux occurrences de la même largeur.

#### Solution

La somme des huit largeurs est de $986\,\mu\mathrm{m}$. On la divise par le nombre de mesures.

$$\overline{c_2}=\frac{117+120+122+129+127+119+123+129}{8}\,\mu\mathrm{m}$$

$$\boxed{\overline{c_2}=123{,}25\,\mu\mathrm{m}}$$

On conserve les décimales pour le calcul de l’écart normalisé.

### Q4

> [!INDICATION]
> Repérer l’écart-type donné sous le tableau. Appliquer la formule d’incertitude-type de la moyenne en identifiant $n$.

#### Solution

L’écart-type expérimental $\sigma_{n-1}$ est de $4{,}62\,\mu\mathrm{m}$ et la moyenne porte sur huit mesures. L’écart-type caractérise la dispersion des valeurs individuelles. La dispersion associée à la moyenne est réduite par le facteur $\sqrt{n}$.

$$u(\overline{c_2})=\frac{\sigma_{n-1}}{\sqrt{n}}$$

$$u(\overline{c_2})=\frac{4{,}62}{\sqrt{8}}\,\mu\mathrm{m}$$

$$\boxed{u(\overline{c_2})\simeq1{,}63\,\mu\mathrm{m}}$$

### Q5

> [!INDICATION]
> Comparer les valeurs des deux incertitudes-types après les avoir exprimées dans la même unité. Choisir la méthode la plus précise.

#### Solution

La méthode 1 a une incertitude-type de $14\,\mu\mathrm{m}$. Celle de la méthode 2 est d’environ $1{,}63\,\mu\mathrm{m}$. La plus faible est donc celle de **la méthode 2**. On utilise la moyenne de ses huit mesures comme valeur de référence.

$$\boxed{c_{\text{référence}}=123{,}25\,\mu\mathrm{m}}$$

### Q6

> [!INDICATION]
> Dans la formule de l’énoncé, identifier la mesure à tester, la valeur de référence et l’incertitude placée au dénominateur.

> [!INDICATION]
> Prendre la valeur absolue de l’écart entre les deux résultats. Exprimer le numérateur et le dénominateur dans la même unité, par exemple en micromètres.

#### Solution

La valeur à tester est $c_1$ et le dénominateur est son incertitude-type $u(c_1)$. On emploie la formule donnée par le sujet.

$$z=\frac{|c_1-c_{\text{référence}}|}{u(c_1)}$$

$$z\simeq\frac{|135-123{,}25|}{14}$$

$$\boxed{z\simeq0{,}84}$$

L’écart normalisé est sans unité et inférieur à 2. **Les deux résultats sont compatibles au sens du critère fourni.** Une variation de quelques micromètres dans la lecture de $c_1$ laisse l’écart inférieur à la tolérance de $28\,\mu\mathrm{m}$ fixée par ce critère.

### Q7

> [!INDICATION]
> Comparer la largeur de référence au seuil de perception. Envisager le cas d’une particule visible dont la taille est comprise entre les deux valeurs.

#### Solution

La largeur de référence vaut environ $123\,\mu\mathrm{m}$ et une particule est perceptible à la distance considérée dès environ $75\,\mu\mathrm{m}$. Une particule dont la taille est comprise entre ces deux limites peut traverser le tamis tout en restant visible. **Le tamis est donc trop large pour satisfaire le critère de limpidité.** L’incertitude-type de la mesure de référence est faible devant cet écart.

## Bilan

- **Titrage pH-métrique.** Écrire l’équation de réaction, repérer l’équivalence, puis appliquer les coefficients stœchiométriques. Lorsque le protocole récupère une fraction connue de l’espèce, cette fraction intervient pour remonter à la quantité initiale.
- **Étalonnage et décision.** Isoler la grandeur recherchée, vérifier l’unité avec celle de la pente et comparer la marge au seuil à la largeur de la distribution des résultats.
- **Capteur et régulation.** Suivre les sens de variation entre température, résistance, tension et code. Distinguer le rôle de la mesure de celui de la puissance de chauffe dans la boucle.
- **Mesure et incertitude.** Exploiter l’échelle portée sur chaque image, calculer la moyenne et son incertitude-type, puis appliquer le critère de compatibilité donné avant de conclure sur le seuil physique.
