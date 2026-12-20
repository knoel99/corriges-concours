# BTS CIM — e4 bts cim juin 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e3afa55a17a2184a76896b2deb1cc9dc692b691a#diff-11063806ebd7b6c7485c88c427714491277cccc5b82a3f02b46527f6805cfb79) |

## Présentation du sujet

Pour imprimer une carte en couleur, il faut avancer la carte d’une distance précise à chaque ligne, transférer les pixels à la tête, chauffer le ruban puis relever la tête entre les passages. L’épreuve E4 de conception préliminaire d’un système microtechnique (4 h, coefficient 2) demande de vérifier que l’imprimante réalise ces opérations assez vite.

Les **25 questions** se répartissent entre la mécanique et l’électronique. Chacune de ces disciplines compte pour 30 points sur les 60 du barème proposé. Voici une répartition possible des quatre heures.

- **Q1 à Q7 · 45 min** pour relier la perception des points au choix de la transmission.
- **Q8 à Q13 · 45 min** pour vérifier l’interface de puissance et programmer le transfert d’une ligne.
- **Q14 à Q17 · 30 min** pour étudier la commande et le bilan thermique du régulateur.
- **Q18 à Q21 · 40 min** pour vérifier le moteur de relevage et calculer la durée de levée.
- **Q22 et Q23 · 20 min** pour reconstituer le cycle et vérifier la cadence.
- **Q24 et Q25 · 40 min** pour câbler le capteur et proposer un frein à friction.
- **Lecture et relecture · 20 min** pour repérer les documents utiles, contrôler unités et schémas.

Les relevés de Q8, Q15, Q18 et Q20 permettent de reprendre le travail après un calcul difficile. Les deux points délicats sont les bornes des tests de Q13 et le sens du rapport de transmission de Q19. Garder du temps pour le dessin de Q25, qui représente à lui seul 6 points.

Les références DT, TD et DR renvoient aux dossiers technique, de travail demandé et de documents-réponses du sujet officiel. Les regroupements ci-dessous conservent la numérotation des questions.

## Résolution et entraînement de la carte

**Rappel de cours.** Le nombre de points par pouce, exprimé en dpi, mesure une densité linéaire. Plus la densité est élevée, plus deux points voisins sont proches. Le passage de la résolution à une longueur permet de relier une contrainte visuelle au mouvement du rouleau.

### Q1
> [!INDICATION]
> Dessiner les deux rayons qui vont de l’œil aux centres de deux points voisins. Tracer la droite passant par le milieu de ces deux points.

> [!INDICATION]
> Dans l’un des triangles rectangles obtenus, exprimer le demi-écartement en fonction de la distance de visée. Convertir ensuite cet écartement en nombre de points par pouce.

#### Solution

L’œil se trouve à une distance $d$ de 300 mm. L’angle total $\alpha$ sous lequel les points deviennent juste discernables est d’une minute d’arc, soit un soixantième de degré. Dans chaque demi-triangle, le côté opposé à l’angle de visée est le demi-pas.

$$\tan\left(\frac{\alpha}{2}\right)=\frac{p_{\mathrm{lim}}/2}{d}$$

$$p_{\mathrm{lim}}=2d\tan\left(\frac{\alpha}{2}\right)$$

En mode degrés, le demi-angle à saisir est $1^\circ/120$. En mode radians, il vaut $\pi/21\,600$.

$$p_{\mathrm{lim}}=2\times 300\tan\left(\frac{1^\circ}{120}\right)\ \mathrm{mm}$$

$$p_{\mathrm{lim}}\simeq 0{,}0872665\ \mathrm{mm}$$

Un pouce mesure 25,4 mm. On cherche combien de fois ce pas tient dans un pouce.

$$D_{\mathrm{lim}}=\frac{25{,}4}{p_{\mathrm{lim}}}$$

$$\boxed{D_{\mathrm{lim}}\simeq 291{,}06\ \mathrm{dpi}}$$

Le seuil s’énonce **environ 291 dpi**. Si l’on spécifie une résolution entière qui garantit le franchissement du seuil, le premier entier suffisant est **292 dpi**. À 291 dpi, le pas serait encore de 0,087285 mm, légèrement au-dessus de la limite.

> [!PIEGE]
> La division par 60 convertit une minute d’arc en degrés. La division par deux vient de la géométrie du triangle. En oubliant l’une des deux, on change l’angle de visée.

### Q2
> [!INDICATION]
> Lorsque la résolution augmente, dans quel sens varie l’écartement des points sur la carte ?

#### Solution

Pour la fonction FP1 (DT2), on retient une résolution standard de **300 dpi**, supérieure au seuil de 291,06 dpi. La tête KPE-57-12GBH2-STA offre 300 dpi d’après DT14. L’écartement réel est donc inférieur à l’écartement limite. **À 300 mm, l’œil ne distingue plus deux points voisins** selon le critère retenu.

### Q3
> [!INDICATION]
> Repartir de la longueur d’un pouce et du nombre de points imprimés sur cette longueur en mode standard.

#### Solution

On assimile la dimension du point au pas d’impression. Pour une résolution $D$ exprimée en dpi, le pas en millimètres vaut

$$p=\frac{25{,}4}{D}$$

$$p=\frac{25{,}4}{300}\ \mathrm{mm}$$

$$\boxed{p\simeq 0{,}0847\ \mathrm{mm}}$$

Chaque nouvelle ligne exige donc **84,7 µm d’avance**. C’est bien un peu moins que les 87,3 µm du seuil de perception.

> [!METHODE]
> Distinguer la limite issue du besoin et la valeur correspondant au matériel choisi. Pour le calcul du mécanisme, garder la valeur du pas réellement produit par l’imprimante.

### Q4
> [!INDICATION]
> Repérer le diamètre du rouleau de tête dans TD1. Quelle longueur parcourt un point de sa périphérie quand le rouleau tourne d’un angle donné ?

#### Solution

Un tour de rouleau fait avancer la carte d’une circonférence si le contact est sans glissement. Pour une fraction de tour, la relation entre l’avance et l’angle en radians reste proportionnelle.

$$p=R\theta_{\mathrm{tambour}}$$

Le diamètre indiqué est de 19,8 mm. Le rayon $R$ est donc de 9,9 mm. Il vient

$$\theta_{\mathrm{tambour}}=\frac{p}{R}$$

$$\theta_{\mathrm{tambour}}=\frac{25{,}4}{300\times 9{,}9}\ \mathrm{rad}$$

$$\boxed{\theta_{\mathrm{tambour}}\simeq 0{,}00855\ \mathrm{rad}}$$

Le galet tourne d’environ **0,490° par ligne**. Ce petit angle correspond à une avance de moins de 0,1 mm sur une circonférence de plus de 60 mm.

### Q5
> [!INDICATION]
> Relever le déplacement angulaire du rotor pour un pas entier et l’exprimer dans l’unité utilisée pour le rouleau.

#### Solution

Le pas entier du moteur est de **1,8°**. Comme 180° correspondent à $\pi$ radians, on multiplie l’angle en degrés par $\pi/180$.

$$\theta_{\mathrm{moteur}}=1{,}8\,\frac{\pi}{180}\ \mathrm{rad}$$

$$\boxed{\theta_{\mathrm{moteur}}\simeq 0{,}0314\ \mathrm{rad}}$$

Le moteur effectue ainsi 200 pas entiers par tour. Le réglage électronique des micropas interviendra en Q11.

### Q6
> [!INDICATION]
> Pour une avance d’une ligne, comparer l’angle d’entrée de la transmission à l’angle de sortie. Repérer lequel des deux organes doit tourner le plus lentement.

> [!INDICATION]
> Écrire le rapport sortie sur entrée avec deux angles dans la même unité. Distinguer ce rapport de son inverse.

#### Solution

L’entrée est le moteur et la sortie le rouleau. La transmission doit transformer un pas entier du moteur en l’avance d’une ligne. Comme les deux angles sont parcourus pendant le même intervalle de temps, le rapport des vitesses en valeur absolue s’écrit aussi avec les angles.

$$r=\frac{\omega_{\mathrm{tambour}}}{\omega_{\mathrm{moteur}}}$$

$$r=\frac{\theta_{\mathrm{tambour}}}{\theta_{\mathrm{moteur}}}$$

Avec les résultats arrondis des Q4 et Q5, on trouve

$$r\simeq\frac{0{,}00855}{0{,}0314}$$

$$\boxed{r\simeq 0{,}2723}$$

Le facteur de réduction $i$ donne le nombre de tours d’entrée pour un tour de sortie.

$$i=\frac{1}{r}$$

$$\boxed{i\simeq 3{,}67}$$

**Le rouleau tourne environ 3,67 fois moins vite que le moteur.** Un calcul conservant les angles non arrondis donne 0,2722 pour le rapport, avec le même facteur de réduction à trois chiffres significatifs.

> [!METHODE]
> Contrôler le résultat en repartant du moteur. Diviser ses 1,8° par le facteur de réduction, convertir en radians puis multiplier par le rayon. L’avance obtenue doit retrouver le pas de Q3.

### Q7
> [!INDICATION]
> Repérer les critères qui pèsent le plus dans le choix. Pour chaque solution, multiplier chaque note par le poids de sa ligne avant de faire la somme.

> [!INDICATION]
> Comparer les deux meilleures colonnes ligne par ligne afin d’identifier le critère qui explique leur écart.

#### Solution

On pondère la note $n_{kj}$ de la solution $j$ pour le critère $k$ par le coefficient $K_k$. Le score total est

$$S_j=K_1 n_{1j}+K_2 n_{2j}+K_3 n_{3j}+K_4 n_{4j}$$

Les solutions sont l’engrenage à denture droite (S1), les poulies avec courroie crantée (S2) et les poulies avec courroie poly-V (S3). Le critère C4 évalue la simplicité de la chaîne pour le rapport de transmission recherché. Dans le tableau, la flèche va de la note à la contribution au score.

```text
Critère                    K      S1       S2       S3
C1  Précision              3     1 → 3    4 → 12   2 → 6
C2  Silence                2     1 → 2    4 → 8    4 → 8
C3  Facilité de réglages   1     4 → 4    3 → 3    3 → 3
C4  Simplicité             1     4 → 4    3 → 3    3 → 3
Total pondéré                       13        26      20
```

S2 et S3 ont les mêmes notes en silence, facilité de réglages et simplicité. Les deux points d’écart en précision sont multipliés par trois. S2 gagne donc six points sur S3. S1 facilite le montage et simplifie la chaîne, mais perd trop de points sur les deux critères les plus importants.

On retient **S2, les poulies et la courroie crantées, avec 26 points**. Les dents imposent la synchronisation des poulies. Cet avantage est déterminant lorsqu’il faut répéter la même petite avance à chaque ligne.

## Commande du moteur pas à pas et de la tête d’impression

**Rappel de cours.** La partie commande produit les signaux logiques. La partie puissance établit les courants dans les bobines. Pour commander la tête, il faut aussi respecter la chronologie des impulsions.

### Q8
> [!INDICATION]
> Identifier le mode de raccordement demandé et l’unité associée au courant d’un seul enroulement.

#### Solution

En mode bipolaire, l’interface peut inverser le courant de chaque enroulement. La valeur à retenir pour une voie est de **420 mA par phase**, soit **0,42 A**.

### Q9
> [!INDICATION]
> Comparer le besoin d’une phase à la capacité d’une seule broche de sortie. Exprimer les deux courants dans la même unité.

#### Solution

Une broche du microcontrôleur peut fournir au maximum 30 mA. Pour chiffrer l’écart, on forme le rapport $k_I$ du courant d’une phase au courant maximal d’une sortie.

$$k_I=\frac{I_{\mathrm{phase}}}{I_{\mathrm{sortie,max}}}$$

$$k_I=\frac{420}{30}$$

$$\boxed{k_I=14}$$

Le courant demandé atteint quatorze fois la limite de la broche. **Il faut intercaler une interface de puissance.** Elle fournit aux bobines le courant nécessaire en suivant les ordres du microcontrôleur.

### Q10
> [!INDICATION]
> Tester séparément la compatibilité en courant et en tension. Pour chaque grandeur, mettre en regard le besoin réel et la limite du composant.

#### Solution

```text
Grandeur                 Besoin      Limite absolue (DT18)
Courant par phase        0,42 A            2,0 A
Tension d’alimentation     24 V             36 V
```

Le circuit BD63847EFV fonctionne entre 19 et 28 V, avec un courant de sortie limité à 1,7 A par phase dans les conditions thermiques prévues par le constructeur. L’alimentation de 24 V et le courant de 0,42 A par phase se situent dans ce domaine. **Les deux conditions sont satisfaites.**

> [!PIEGE]
> Les valeurs maximales admissibles sont des limites du composant. Le courant de fonctionnement se choisit à partir de la caractéristique du moteur.

### Q11
> [!INDICATION]
> Séparer, dans la table de commande, les entrées qui fixent la subdivision du pas et celle qui sélectionne le sens de rotation.

#### Solution

Un seizième du pas entier de 1,8° représente 0,1125° au rotor. La configuration qui réalise cette subdivision est commune aux deux rotations. NL1 désigne un niveau logique haut, NL0 un niveau logique bas.

```text
Sens de rotation    Mode 0    Mode 1    CW_CCW
Horaire              NL1       NL1        NL0
Trigonométrique      NL1       NL1        NL1
```

**Mode 0 et Mode 1 restent à NL1.** L’entrée `CW_CCW` passe de NL0 à NL1 pour inverser la rotation du sens horaire au sens trigonométrique.

> [!METHODE]
> Avec la réduction de Q6, le rotor doit toujours parcourir un pas entier pour faire avancer la carte d’une ligne. En mode fractionné, il faut donc compter seize micropas pour retrouver cette avance.

### Q12
> [!INDICATION]
> Dans le chronogramme de DT15, repérer le niveau actif de chaque signal. Chercher la largeur de l’impulsion de `LATCH` dans le tableau et la durée de chauffe dans DT14.

#### Solution

Les signaux `LATCH` et `STROBE` démarrent à 1. Pour chacun, la séquence est un passage à 0, une attente, puis un retour à 1. Ils sont donc **actifs à l’état bas**.

- **`LATCH` reste à 0 pendant au moins 70 ns** (DT15). Cette impulsion transfère les données de la ligne vers les sorties parallèles.
- **`STROBE` reste à 0 pendant 2 ms en durée typique** (DT14). L’impulsion commande le chauffage des points sélectionnés pour la sublimation.

L’attente de 50 ns après la remontée de `LATCH` sépare les deux impulsions. Pendant cette attente, les deux signaux sont à l’état haut.

### Q13
> [!INDICATION]
> Découper l’organigramme en trois opérations successives. Distinguer ce qui doit être répété pour chaque pixel de ce qui n’a lieu qu’une fois par ligne.

> [!INDICATION]
> Suivre la branche « Non » de chaque test. Vérifier à la main le dernier indice de la première plage, le premier de la seconde et la première valeur qui fait sortir de la boucle.

#### Solution

**Transfert série.** Le compteur $n$ désigne le pixel à écrire et commence à 0. Dans le DR2, le test $n>289$ conduit à `DATA IN 2` s’il est faux. Lorsqu’il est vrai, on teste $n>673$ pour savoir s’il reste un pixel à envoyer sur `DATA IN 1`. Les deux chemins de transfert se rejoignent avant l’impulsion d’horloge.

**Validation puis impression.** Après le chargement de tous les pixels, `LATCH` commande leur transfert en parallèle. Une fois le délai de séparation écoulé, `STROBE` déclenche la sublimation.

```text
Début gestion_impression
    LATCH ← 1
    STROBE ← 1
    CLOCK ← 0
    n ← 0

    Tant que n ≤ 673 faire
        Si n ≤ 289 alors
            DATA IN 2 ← pixel[n]
        Sinon
            DATA IN 1 ← pixel[n]
        Fin si
        Attendre 20 ns
        CLOCK ← 1
        Attendre 10 ns
        CLOCK ← 0
        n ← n + 1
    Fin tant que

    LATCH ← 0
    Attendre 70 ns
    LATCH ← 1
    Attendre 50 ns
    STROBE ← 0
    Attendre 2 ms
    STROBE ← 1
Fin gestion_impression
```

Le DR2 reprend les minima de DT15 pour préparer la donnée avant le front montant de `CLOCK` ($t_1=20\ \mathrm{ns}$) et la maintenir après ce front ($t_2=10\ \mathrm{ns}$). En fin de ligne, le DR2 retient 70 ns pour `LATCH` puis 50 ns avant la chauffe.

- De 0 à 289 inclus, on écrit **290 pixels** sur `DATA IN 2`.
- De 290 à 673 inclus, on écrit **384 pixels** sur `DATA IN 1`.
- À 674, on sort de la boucle sans écrire de pixel supplémentaire.

Le DR2 compte donc **674 pixels et 674 impulsions d’horloge**. La validation et le chauffage n’interviennent qu’une fois par ligne.

> [!METHODE]
> Pour exécuter cet organigramme, respecter aussi la limite de 16 MHz de DT15 et son rapport cyclique de 50 % ± 5 %. Par exemple, 40 ns à l’état bas et 40 ns à l’état haut donnent 12,5 MHz et laissent le temps de préparer puis de maintenir la donnée. Attendre au moins 50 ns entre le dernier front d’horloge et l’activation de `LATCH` ($t_3$).

> [!PIEGE]
> Le premier pixel porte l’indice 0. Si la boucle s’arrête dès que le compteur atteint le dernier indice, le dernier pixel manque à la ligne.

## Signal SLEEP et alimentation du ventilateur

**Rappel de cours.** La puissance perdue dans un régulateur linéaire se transforme en chaleur. La résistance thermique relie cette puissance à l’élévation de température de la jonction.

### Q14
> [!INDICATION]
> Sur les courbes de TD4, relever la tension d’alimentation du ventilateur quand `SLEEP` est à l’état haut, puis quand il est à l’état bas.

#### Solution

Sur les courbes de TD4, lorsque `SLEEP` est à 5 V (NL1), U32 est alimenté et fournit 12 V au ventilateur. Lorsque `SLEEP` passe à 0 V (NL0), les tensions à l’entrée du régulateur et aux bornes du ventilateur retombent à environ 0 V. **Il faut donc placer `SLEEP` à NL1 pour faire fonctionner le ventilateur.**

### Q15
> [!INDICATION]
> Rechercher la consommation du ventilateur dans les caractéristiques électriques et préparer sa conversion pour un calcul en watts.

#### Solution

La rubrique *Power current* donne **110 mA** pour le ventilateur. On divise par mille pour obtenir **0,110 A** dans le bilan de puissance.

### Q16
> [!INDICATION]
> Écrire la puissance reçue par le régulateur et celle qu’il transmet au ventilateur. Où se retrouve la différence ?

#### Solution

Pour la tension d’entrée de 24 V imposée en Q16, le régulateur U32 fournit 12 V en sortie. Son courant propre étant négligé, le même courant $I_{\mathrm{vent}}$ circule à l’entrée et à la sortie. En régime continu, la puissance électrique est le produit de la tension par l’intensité.

$$P_{\mathrm{U32}}=U_e I_{\mathrm{vent}}-U_s I_{\mathrm{vent}}$$

$$P_{\mathrm{U32}}=(U_e-U_s)I_{\mathrm{vent}}$$

$$P_{\mathrm{U32}}=(24-12)\times 0{,}110\ \mathrm{W}$$

$$\boxed{P_{\mathrm{U32}}=1{,}32\ \mathrm{W}}$$

L’alimentation délivre 2,64 W sur cette branche. Le ventilateur reçoit 1,32 W et le régulateur dissipe les 1,32 W restants.

> [!PIEGE]
> Les deux puissances sont égales ici parce que la tension de sortie est la moitié de la tension d’entrée. Pour dimensionner le refroidissement du régulateur, utiliser la chute de tension à ses bornes.

### Q17
> [!INDICATION]
> Sur la figure 11 de DT17, sélectionner la courbe correspondant au composant seul. À une température ambiante donnée, que représente son ordonnée ?

> [!INDICATION]
> Partir de la puissance calculée en Q16 et chercher la température ambiante limite. Les indications de résistance thermique et de température maximale de jonction permettent de préciser la lecture graphique.

#### Solution

La courbe *No Heatsink* donne la puissance maximale que le composant peut dissiper seul. Pour une température ambiante fixée, le point de fonctionnement doit rester en dessous de la courbe. La puissance admise diminue lorsque la température ambiante augmente.

La figure donne une résistance thermique jonction-air $\theta_{JA}$ de 65 °C/W et une température maximale de jonction $T_{j,\max}$ de 150 °C. En régime établi, l’élévation de température de la jonction par rapport à l’air ambiant vaut

$$\Delta T=\theta_{JA}P_{\mathrm{U32}}$$

$$\Delta T=85{,}8\,^\circ\mathrm{C}$$

En retranchant cette élévation à la température maximale de jonction, on obtient

$$T_{a,\mathrm{lim}}=T_{j,\max}-\Delta T$$

$$\boxed{T_{a,\mathrm{lim}}=64{,}2\,^\circ\mathrm{C}}$$

**Le régulateur se passe de dissipateur supplémentaire pour une ambiance inférieure à environ 64 °C**, dans les conditions de la figure. Par exemple, avec de l’air à 25 °C, la jonction atteindrait 110,8 °C.

## Relevage de la tête d’impression

Le relevage fait intervenir un **moteur à courant continu** et une came. Cette transmission est distincte de celle qui fait avancer la carte.

**Rappel de cours.** En rotation, la puissance mécanique vaut le produit du couple par la vitesse angulaire. Dans une transmission à plusieurs étages, on multiplie les rapports de vitesses entre eux et les rendements entre eux. Les premiers décrivent le mouvement, les seconds les pertes de puissance.

### Q18
> [!INDICATION]
> Identifier l’arbre étudié dans la simulation. Pour vérifier que le mécanisme franchit toute la course, quelle valeur de l’effort résistant faut-il retenir ?

#### Solution

Il faut relever la plus grande valeur absolue du couple qui s’oppose à la rotation de la came. Le résultat de simulation indiqué est **310 N·mm sur la came**. La conversion du millimètre en mètre donne **0,310 N·m**. Ce couple est appliqué en sortie du réducteur.

### Q19
> [!INDICATION]
> Nommer les deux arbres de part et d’autre du réducteur. Écrire le rendement comme le rapport de la puissance mécanique disponible sur la came à celle fournie par le moteur.

> [!INDICATION]
> Remplacer le quotient des vitesses angulaires par le produit des rapports des deux réducteurs. Isoler le couple d’entrée et vérifier dans quelle zone du diagramme moteur il se situe.

#### Solution

On note $e$ l’entrée côté moteur et $s$ la sortie côté came. Chaque réducteur diminue la vitesse. Dans le sens moteur vers came, on a

$$r_{\mathrm{g}}=\frac{\omega_s}{\omega_e}$$

$$r_{\mathrm{g}}=\frac{1}{19{,}225}\times\frac{1}{5}$$

Le moteur effectue donc 96,125 tours pour un tour de came. Avec les rendements de 0,72 et de 0,80, le rendement global vaut

$$\eta_{\mathrm{g}}=\eta_1\eta_2$$

$$\eta_{\mathrm{g}}=0{,}576$$

Avec les couples et vitesses pris en valeur absolue, le bilan de puissance s’écrit

$$\eta_{\mathrm{g}}=\frac{C_s\omega_s}{C_e\omega_e}$$

$$\eta_{\mathrm{g}}=\frac{C_s}{C_e}r_{\mathrm{g}}$$

Au maximum de charge, on en déduit

$$C_{e,\mathrm{requis}}=\frac{C_{s,\max}r_{\mathrm{g}}}{\eta_{\mathrm{g}}}$$

$$C_{e,\mathrm{requis}}=\frac{310}{96{,}125\times 0{,}576}\ \mathrm{N\,mm}$$

$$\boxed{C_{e,\mathrm{requis}}\simeq 5{,}6\ \mathrm{N\,mm}}$$

Sur la courbe vitesse-couple de DT12, le point à 5,6 N·mm se situe dans la zone de fonctionnement continu. Il n’est pas trop éloigné du rendement optimal du moteur. **Le moteur peut donc assurer le relevage, y compris au couple résistant maximal.**

> [!METHODE]
> Sans pertes, 310 N·mm en sortie demanderaient environ 3,225 N·mm à l’entrée. Vérifier que la prise en compte des pertes augmente bien le couple moteur nécessaire.

### Q20
> [!INDICATION]
> Repérer le couple indiqué sur son axe, puis rejoindre la caractéristique et lire la vitesse correspondante sur l’autre axe.

#### Solution

Pour estimer le temps de parcours, on se place au **couple moteur moyen de 3,5 N·mm**. La courbe de vitesse $N$ de DT12 donne

$$\boxed{N_e\simeq 4\,700\ \mathrm{tr/min}}$$

La valeur de 5,6 N·mm de Q19 sert à vérifier le franchissement du point le plus résistant. Le temps de levée s’évalue ici à partir du fonctionnement moyen.

### Q21
> [!INDICATION]
> Calculer la vitesse de la came à partir de la vitesse du moteur. Exprimer l’angle de levée comme une fraction d’un tour.

> [!INDICATION]
> Calculer en secondes le temps d’un tour complet de la came, puis prendre la fraction utile.

#### Solution

On utilise le rapport de vitesses de Q19 et la vitesse moyenne relevée en Q20.

$$N_s=r_{\mathrm{g}}N_e$$

$$N_s\simeq\frac{4\,700}{19{,}225\times 5}\ \mathrm{tr/min}$$

$$N_s\simeq 48{,}9\ \mathrm{tr/min}$$

La came parcourt 90°, soit un quart de tour. La durée en secondes de ce déplacement est

$$T_4=\frac{90}{360}\,\frac{60}{N_s}$$

$$\boxed{T_4\simeq 0{,}307\ \mathrm{s}}$$

On peut vérifier le résultat par les vitesses angulaires. La conversion des tours par minute en radians par seconde donne

$$\omega_s=\frac{2\pi N_s}{60}$$

$$\omega_s\simeq 5{,}12\ \mathrm{rad/s}$$

En divisant l’angle de $\pi/2$ radians par cette vitesse, on retrouve environ **307 ms**.

> [!PIEGE]
> Appliquer le rapport de vitesses une seule fois. Le rendement affecte le couple disponible, sans changer le nombre de tours imposé par les deux réducteurs.

## Cadence d’impression en couleur simple face

**Rappel de cours.** Une durée maximale en secondes par carte correspond à une cadence minimale en cartes par heure.

### Q22
> [!INDICATION]
> Dans la chronologie, entourer les phases qui recommencent à chaque passage. Séparer les opérations effectuées une seule fois par carte.

> [!INDICATION]
> Reprendre la durée de levée calculée à la question 21, exprimée en secondes.

#### Solution

Pour chaque phase du cycle de DT7, on multiplie la durée unitaire par le nombre d’occurrences sur une carte. Les cinq panneaux Y, M, C, K et O suivent la même séquence, recul compris. La durée $T_4$ est celle calculée à la question 21, soit $0{,}307\ \mathrm{s}$.

```text
Durée    Temps unitaire    Occurrences    Total par carte
 T1          3,5 s              1             3,5 s
 T2          0,2 s              5             1,0 s
 T3          2,0 s              5            10,0 s
 T4          0,307 s            5             1,535 s
 T5          0,2 s              5             1,0 s
 T6          2,5 s              1             2,5 s
```

Les autres durées sont données dans DT7, dont 200 ms pour le recul $T_5$. Le bloc répété dure 2,707 s. Les opérations exécutées une fois totalisent 6 s.

$$T_{\mathrm{cycle}}=T_1+5(T_2+T_3+T_4+T_5)+T_6$$

$$T_{\mathrm{cycle}}=(6+5\times 2{,}707)\ \mathrm{s}$$

$$\boxed{T_{\mathrm{cycle}}=19{,}535\ \mathrm{s}}$$

### Q23
> [!INDICATION]
> Convertir une heure en secondes. Combien de cycles de la durée trouvée en Q22 peut-on achever pendant cette heure ?

#### Solution

Une carte sort par cycle. En gardant les durées en secondes, on obtient la cadence horaire

$$q=\frac{3\,600}{T_{\mathrm{cycle}}}$$

$$q=\frac{3\,600}{19{,}535}\ \mathrm{cartes/h}$$

$$\boxed{q\simeq 184{,}3\ \mathrm{cartes/h}}$$

On peut achever **184 cartes en une heure** de cycles successifs. L’écart à la cadence de 180 cartes par heure de DT2 est de +2,4 %, dans la tolérance de ±10 %. **L’exigence est satisfaite.**

> [!METHODE]
> Pour tenir la cadence nominale de 180 cartes par heure, on dispose de 20 s par carte, soit 0,465 s de marge. Si seule la levée s’allonge, on peut lui attribuer environ 0,09 s de plus, car elle intervient cinq fois par carte.

## Capteur photoélectrique et freinage du tambour

Les deux dernières questions demandent des schémas. Pour le capteur, suivre le trajet du courant dans chacun des deux états. Pour le frein, suivre la transmission du couple de la roue au bâti.

### Q24
> [!INDICATION]
> Distinguer la diode qui produit la lumière et le phototransistor qui la reçoit. Repérer anode, cathode, collecteur et émetteur sur le symbole.

> [!INDICATION]
> Imaginer le phototransistor bloqué. Quel composant peut alors fixer la tension de l’entrée PD3 ? Vérifier ensuite le trajet du courant lorsque le transistor conduit.

#### Solution

R24 limite le courant de la diode émettrice (DEL). Le phototransistor commande la tension au collecteur. La masse est commune au capteur et au microcontrôleur.

```text
       +5 V                         +5 V
         │                            │
        R24                      R25 (12 kΩ)
         │                            │
       1 (A)                          ├──── PD3
        DEL    ··· lumière ···>     4 (C)
       2 (K)                  phototransistor
         │                          3 (E)
         │                            │
         └─────────── 0 V ────────────┘
```

- **Côté diode**, relier l’anode A (broche 1) au +5 V par R24 et la cathode K (broche 2) au 0 V.
- **Côté récepteur**, relier l’émetteur E (broche 3) au 0 V et le collecteur C (broche 4) à PD3. R25 de 12 kΩ relie ce dernier point au +5 V.

**Faisceau reçu.** Sous un éclairement suffisant, le phototransistor est saturé. Le courant passe du +5 V dans R25 puis du collecteur vers l’émetteur. Le collecteur est proche de 0 V et **PD3 lit NL0**.

**Faisceau interrompu.** Le phototransistor est bloqué. L’entrée du microcontrôleur absorbe un courant négligeable. La chute de tension dans R25 est donc presque nulle et **PD3 lit NL1**.

> [!PIEGE]
> R25 est une résistance de rappel au niveau haut. Si on l’omet, la tension de PD3 peut rester indéterminée lorsque le transistor est bloqué.

### Q25
> [!INDICATION]
> Sur le trajet du ruban, identifier le tambour qui fournit le ruban neuf et la roue située dans la zone d’étude. Chercher comment s’opposer à son mouvement en autorisant la rotation.

> [!INDICATION]
> Faire apparaître sur le croquis la pièce tournante, la surface de frottement, l’origine de l’effort normal et la pièce qui transmet la réaction au bâti.

#### Solution

On veut maintenir le ruban légèrement tendu pendant son avance. Un **frein à friction axiale sur R1** crée un couple résistant tout en laissant le ruban se dérouler sous l’effet de la traction.

```text
              engrènement avec T1
                       │
bâti ┃ butée axiale ┃ R1 ║ patin ← ressort comprimé ┃ bâti
                       ↻      └─ guidage axial sur le bâti
```

- La roue dentée R1 tourne autour d’un axe fixe et engrène avec T1. Le frein agit ainsi sur le tambour sans modifier la cassette standard. Une butée reprend l’effort axial du côté opposé au patin.
- Un patin garni peut coulisser suivant cet axe. Un guidage solidaire du bâti empêche le patin de tourner avec R1.
- Un ressort de compression prend appui sur le bâti et presse le patin contre une face de la roue. La réaction tangentielle passe du patin au bâti par le guidage.

**Rappel de cours.** En glissement, pour un effort normal $F_N$ et un coefficient de frottement $\mu$, le module de l’effort tangentiel est

$$F_t=\mu F_N$$

À un rayon de frottement moyen $R_m$, le module du couple de freinage sur une face vaut

$$\boxed{C_f=\mu F_N R_m}$$

Le couple est dirigé en sens inverse de la rotation. Une précharge trop faible laisse le ruban se détendre à l’arrêt. Une précharge trop forte risque de bloquer le défilement. On règle donc la compression du ressort pour **garder le ruban tendu tout en autorisant son avance**.

> [!METHODE]
> Vérifier le croquis en imaginant que la roue entraîne le patin avec elle. La pièce qui s’oppose à cette rotation est indispensable pour que le bâti reprenne le couple de freinage.

## Bilan

Trois contrôles permettent de retrouver les résultats essentiels.

- **Revenir à une ligne imprimée.** Un pas entier de 1,8° réduit d’un facteur 3,67 donne environ 0,490° au galet. À 9,9 mm de rayon, on retrouve les 84,7 µm attendus à 300 dpi.
- **Suivre les changements d’état.** Pour une ligne, compter 674 fronts montants d’horloge dans le DR2 puis une validation et une chauffe. Pour le capteur, tester successivement le transistor bloqué et le transistor saturé.
- **Distinguer charge maximale et fonctionnement moyen.** Le couple de 5,6 N·mm valide le choix du moteur. La vitesse moyenne de 4 700 tr/min donne une levée d’environ 0,307 s. Avec cette durée, le cycle dure 19,535 s et la cadence atteint environ 184 cartes par heure.

Pour reprendre le sujet, refaire le bilan de puissance du régulateur et celui de la transmission. Dans les deux cas, commencer par identifier ce qui entre dans le composant, ce qui en sort et ce qui est perdu.
