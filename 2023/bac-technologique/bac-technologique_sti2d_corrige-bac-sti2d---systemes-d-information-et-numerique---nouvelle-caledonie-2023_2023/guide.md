# Bac technologique STI2D — Systèmes d’information et numérique — Nouvelle-Calédonie 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/11eba4686d8f4c0c75a95b18fba142ffd3e37894#diff-fe88b074c0aa3490c8957d8cf4530c9f0ec04f8622f54e6327a9b7bcbb3282c5) |

## Présentation du sujet

Le centre de tri du Sydeme à Morsbach reçoit trois flux de déchets dans les mêmes camions. Les ménages utilisent des sacs verts pour les biodéchets, orange pour les recyclables et bleus pour les déchets résiduels. Comment diriger chaque sac vers la bonne filière sans ralentir le tri ? Ce problème relie l’étude des consommations d’énergie, la mécanique des convoyeurs et le traitement numérique de l’information.

L’épreuve de **4 heures** comprend **35 questions** en deux parties indépendantes. Chacune se traite sur une copie séparée, à rendre avec ses documents réponses.

- **Partie commune, 12 points en 2 h 30.** On compare deux modes de ramassage, on vérifie la vitesse de la vis d’Archimède, on décode les ordres Modbus et on évalue la production électrique du toit.
- **Partie spécifique SIN, 8 points en 1 h 30.** On suit le cycle d’un sac dans un diagramme d’états, on choisit la caméra, on interprète le code RVB et on étudie l’alarme de blocage.

Les calculs de flux, de vitesse et de fréquence sont courts. Les difficultés se concentrent dans l’ordre des bits du DR3, le décompte des passages dans la boucle du DRS1 et les négations de la question C.5. Il est utile de compléter chaque document réponse au fil des questions et de réserver quelques minutes par partie pour vérifier les unités et les conclusions.

## Partie commune — Le centre de tri multiflux

## Partie 1 — La collecte multiflux simultanée présente-t-elle un intérêt environnemental ?

On commence par quantifier ce qui arrive au centre chaque année. La comparaison des deux collectes porte ensuite sur un cycle de vie de 50 ans.

**Rappel de cours.** Une part de $p$ pour cent d’une masse $M$ vaut $M\times p/100$. Dans un bilan de consommation, une production qui évite de puiser dans une ressource peut être portée au crédit du système avec un signe négatif.

### Q1.1

> [!INDICATION]
> Relever dans le DT2 le nombre de jours de collecte par semaine et le nombre de semaines d’activité. Quelle est la masse commune à laquelle appliquer chaque pourcentage ?

> [!INDICATION]
> Utiliser la masse de sacs verts déjà inscrite sur le DR1 pour contrôler le calcul.

#### Solution

La collecte est organisée 5 jours par semaine pendant 52 semaines. Sur les 260 jours de collecte, le centre reçoit en moyenne 760 tonnes par jour. Si $m_j$ est la masse journalière et $n$ le nombre de jours, la masse annuelle s’écrit

$$M=n\,m_j$$

$$260\ \mathrm{j}\times760\ \mathrm{t/j}=\boxed{197\,600\ \mathrm{t}}$$

On applique à ce total les pourcentages de déchets recyclables et résiduels pour compléter le DR1.

```text
Flux                   Taux  Calcul          Masse (t/an)
────────────────────  ─────  ──────────────  ────────────
Total                 100 %  5 × 52 × 760         197 600
Biodéchets (vert)      26 %  Donnée du DR1         51 376
Recyclables (orange)   34 %  197 600 × 0,34        67 184
Résiduels (bleu)       40 %  197 600 × 0,40        79 040
```

On vérifie la valeur des biodéchets déjà inscrite sur le DR1 en prenant 26 % du total. Cela donne bien 51 376 tonnes. Un second contrôle consiste à reconstituer le total.

$$51\,376+67\,184+79\,040=197\,600$$

### Q1.2

> [!INDICATION]
> Sur la figure 1, suivre la flèche qui alimente le camion, puis chercher quels déchets alimentent l’installation d’où elle part.

#### Solution

La flèche part de l’usine de méthanisation et aboutit au camion de collecte. Le carburant est le **biométhane**. Les biodéchets des sacs verts alimentent l’usine qui le fournit. La valorisation de ce flux intervient donc dans le transport des déchets.

### Q1.3

> [!INDICATION]
> Repérer la ligne zéro du DT3. De quel côté de cette ligne se situe chaque barre ? Associer ensuite les numéros des scénarios à la légende.

> [!INDICATION]
> Pour chaque colonne du DR1, conserver l’unité de l’axe vertical. Additionner les contributions de même scénario en gardant leurs signes.

#### Solution

Le graphique cumule 50 années de fonctionnement. Une unité représente l’énergie non renouvelable consommée en moyenne par un Européen en une journée. Les hauteurs des barres de transport donnent des valeurs approximatives. Le DR1 fournit déjà le crédit de production du multiflux de −1 250 000 équivalents jours.

```text
Collecte      Transport  Production      Total
────────────  ─────────  ──────────  ─────────
1. Classique  1 950 000           0  1 950 000
2. Multiflux    400 000  −1 250 000   −850 000
```

Dans le scénario 2, la barre de production sous l’axe horizontal confirme le signe négatif du crédit. On additionne les deux contributions avec leurs signes.

$$400\,000-1\,250\,000=\boxed{-850\,000}$$

> [!PIEGE]
> Le graphique couvre déjà la totalité de la période. Multiplier ses valeurs par 50 compterait cinquante fois le même cycle.

### Q1.4

> [!INDICATION]
> Comparer d’abord les deux transports seuls. Examiner ensuite l’effet de la production de carburant sur le signe du total.

#### Solution

La collecte classique nécessite des tournées distinctes. Le ramassage simultané réunit les trois couleurs en un passage par semaine et par commune. Pour mesurer la baisse relative de consommation du transport, on prend comme référence la collecte classique.

$$r=\frac{C_{\mathrm{classique}}-C_{\mathrm{multiflux}}}{C_{\mathrm{classique}}}$$

$$\frac{1\,950\,000-400\,000}{1\,950\,000}\approx79\,\%$$

La production de biométhane compense en outre les 400 000 équivalents jours du transport et laisse un crédit de 850 000 équivalents jours. **La collecte simultanée est donc favorable sur le critère d’énergie non renouvelable.** Le bilan net négatif traduit un excédent sur le périmètre retenu par le DT3.

## Partie 2 — L’exigence de cadence du centre de tri multiflux est-elle vérifiée ?

Le centre doit remplir au moins 18 remorques de recyclables par jour sur cinq lignes en parallèle. La figure 2 permet de passer d’un débit de sacs orange à la vitesse linéaire que doit fournir une ligne.

**Rappel de cours.** Si deux objets successifs sont distants de $d$ et franchissent le même repère à un intervalle $T$, le premier a parcouru $d$ pendant $T$. Un tour de vis fait avancer les sacs d’une longueur égale au pas dans le modèle du DT5.

### Q2.1

> [!INDICATION]
> À partir du diamètre fourni, retrouver la longueur à mettre au cube et la convertir en mètres avant le calcul.

#### Solution

La sphère a un diamètre de 0,50 m. Son rayon est donc de 0,25 m. La formule du volume d’une sphère donne

$$V_{\mathrm{sac}}=\frac{4\pi R^3}{3}$$

$$\frac{4\pi(0{,}25\ \mathrm{m})^3}{3}\approx\boxed{0{,}0654\ \mathrm{m^3}}$$

Un mètre cube contenant 1 000 litres, le volume maximal est d’environ **65 L**.

> [!PIEGE]
> Utiliser le diamètre à la place du rayon multiplie la longueur par deux, donc le volume par huit.

### Q2.2

> [!INDICATION]
> La base du calcul figure dans le paragraphe sur la remorque de 90 m³. Sur quelle grandeur s’applique la majoration ?

#### Solution

Le nombre de sacs augmente car ils peuvent se déformer et occupent moins de place quand ils sont partiellement remplis. Le sujet fournit directement la capacité théorique de 1 384 sacs. Majorer cette quantité d’un quart revient à la multiplier par 1,25.

$$N_{\text{réel}}=N_{\mathrm{th}}\left(1+\frac{25}{100}\right)$$

$$1\,384\times1{,}25=\boxed{1\,730\ \text{sacs}}$$

Les 346 sacs supplémentaires représentent bien un quart de 1 384.

> [!METHODE]
> Distinguer l’estimation obtenue ici et la valeur de dimensionnement de 1 800 sacs fixée pour la suite. Recalculer la capacité théorique avec le volume arrondi d’un sac introduirait un écart inutile.

### Q2.3

> [!INDICATION]
> Sur le croquis du convoyeur, rechercher les deux sacs auxquels se rapporte la cote. Quelle durée sépare leurs passages sur une même ligne ?

#### Solution

La cote de 1,5 m sépare deux sacs orange successifs, même si des sacs bleus ou verts se trouvent entre eux. Pour obtenir au moins un sac orange en 5 secondes par ligne, le convoyeur doit parcourir cette distance en 5 secondes au plus.

$$v_{\min}=\frac{d}{T}$$

$$\frac{1{,}5\ \mathrm{m}}{5\ \mathrm{s}}=\boxed{0{,}30\ \mathrm{m\,s^{-1}}}$$

Les cinq lignes réunies délivrent alors en moyenne un sac orange par seconde. À ce débit minimal et sans interruption, les 18 remorques de 1 800 sacs correspondent à 32 400 secondes, soit 9 h de tri.

### Q2.4

> [!INDICATION]
> Repérer la référence inscrite sous la figure 2 et sa ligne dans le DT5. Quelle colonne s’exprime dans l’unité du résultat précédent ?

> [!INDICATION]
> Pour retrouver la vitesse, utiliser le régime de sortie du réducteur et la distance parcourue à chaque tour de vis.

#### Solution

Le convoyeur est équipé du **NORD SK 9052.1 AZBH 132 LH/4 TF**, modèle 1. Le pas de 510 mm correspond à 0,510 m par tour. La sortie du réducteur tourne à 37 tr/min. En divisant ce régime $N$ par 60, on obtient des tours par seconde.

$$v=p\frac{N}{60}$$

$$0{,}510\ \mathrm{m}\times\frac{37}{60}\ \mathrm{s^{-1}}=\boxed{0{,}3145\ \mathrm{m\,s^{-1}}}$$

On retrouve la vitesse du DT5. Elle dépasse le minimum de 0,30 m/s et correspond à un sac orange toutes les 4,77 s environ. **L’ensemble motoréducteur et vis satisfait à l’exigence de vitesse.** Avec le modèle 2, le même pas et seulement 27 tr/min donneraient 0,2295 m/s.

> [!METHODE]
> Pour contrôler le résultat, diviser l’espacement des sacs par la vitesse obtenue et comparer le temps de passage à l’intervalle maximal autorisé.

## Partie 3 — La communication avec les chaînes de tri est-elle vérifiée ?

**Étude de la technologie de communication**

Le poste de contrôle envoie des ordres aux cinq chaînes sur une liaison RS 485. Le DR2 présente des trames simplifiées. Le DT6 indique le sens que le système de tri attribue aux codes.

**Rappel de cours.** L’adresse précise le destinataire. Le champ de fonction indique l’opération de communication et la donnée porte ici l’ordre de manœuvre. Dans ce corrigé, le préfixe `0x` signale une valeur hexadécimale.

### Q3.1

> [!INDICATION]
> Suivre sur le DT4 le trajet d’un sac bleu qui arriverait alors que la première trappe serait encore ouverte.

#### Solution

La trappe des sacs orange est placée en amont de celle des sacs bleus. Si la première reste ouverte au démarrage, un sac bleu peut y tomber avant d’atteindre sa propre trappe. Le poste demande donc la **fermeture de toutes les trappes sur les cinq chaînes**. Même si certaines sont déjà fermées, cet ordre commun assure un état de départ connu et évite une erreur d’aiguillage.

### Q3.2

> [!INDICATION]
> Chercher dans le bloc « poste de contrôle » du DT6 la mention d’un message destiné à toutes les chaînes. Distinguer le destinataire de l’ordre à exécuter.

#### Solution

L’ordre doit être reçu simultanément par les cinq chaînes. Le poste utilise l’**adresse de diffusion `0x00`**. La donnée `0x15` signifie « fermer toutes les trappes ». Les autres cases sont déjà fournies dans le DR2.

```text
Début   Adresse   Fonction   Donnée   Contrôle   Fin
start    0x00       0x10      0x15       XX      end
```

> [!PIEGE]
> La signification d’une valeur dépend du champ où elle apparaît. Ainsi, `0x10` dans le champ « fonction » de cette trame ne désigne aucune chaîne particulière.

### Q3.3

> [!INDICATION]
> Lire d’abord l’adresse dans le DR2. Dans la colonne correspondante du DT6, chercher ensuite la donnée parmi les codes d’ouverture et de fermeture.

#### Solution

La trame comporte successivement `0x30`, `0x06` et `0x01` avant le contrôle. L’adresse `0x30` correspond au bloc de la troisième chaîne. Dans ce bloc, la donnée `0x01` figure en face de l’ordre d’ouverture de la trappe orange.

- **Numéro de chaîne** — 3.
- **Trappe associée** — sacs orange.
- **Sens de manœuvre** — ouvrir.
- **Objectif de tri atteint** — cocher « Oui ».

Le système vient de reconnaître un sac orange. L’ouverture commandée l’évacue vers le bac de stockage des recyclables, conformément au tri recherché.

## Partie 3 (suite) — Étude de la fiabilité de la communication et décodage d’une trame Modbus

On observe maintenant un caractère transmis à l’arrivée d’un sac bleu sur la chaîne n° 3. Il faut repérer l’octet dans le signal avant d’interpréter sa valeur.

**Rappel de cours.** Un octet contient huit bits de données. En transmission série asynchrone, le récepteur s’appuie sur le bit de départ pour repérer les intervalles de lecture. Le format de la figure 4 transmet le bit de poids faible en premier. La parité paire s’applique aux données et au bit de parité.

### Q3.4

> [!INDICATION]
> Partir du premier front descendant après le repos. Compter les cases jusqu’à la fin du bit d’arrêt, puis isoler les seules cases numérotées sur la figure 4.

#### Solution

Le bus au repos est à 1. Le premier passage à 0 marque le départ. La figure 4 permet d’identifier les champs successifs du DR3.

```text
Rang   Champ               Valeurs successives
─────  ──────────────────  ───────────────────
1      Départ              0
2 à 9  Données de b0 à b7  1 0 0 0 1 0 0 0
10     Parité              À compléter en Q3.7
11     Arrêt               1
```

Il faut entourer les huit intervalles de rangs 2 à 9. Le nombre total d’intervalles nécessaires à l’émission est

$$n=1+8+1+1$$

$$\boxed{n=11\ \text{bits}}$$

> [!PIEGE]
> Une portion horizontale du signal peut couvrir plusieurs bits identiques. Pour les compter, utiliser la durée d’une case, même quand la tension ne change pas.

### Q3.5

> [!INDICATION]
> La double flèche du DR3 couvre un seul bit. Convertir sa durée en secondes avant de chercher combien de fois elle tient dans une seconde.

#### Solution

La durée lue est **104,16 µs**. Une microseconde vaut un millionième de seconde. Le débit binaire est donc

$$D=\frac{1}{T_b}$$

$$D=\frac{1\ \mathrm{bit}}{104{,}16\times10^{-6}\ \mathrm{s}}$$

$$\boxed{D\approx9{,}60\times10^3\ \mathrm{bit\,s^{-1}}}$$

Le baud mesure le nombre de symboles transmis par seconde. Avec cette liaison binaire, chaque symbole représente un bit. **Le débit mesuré est conforme au réglage de 9 600 bauds**, à la précision de la durée indiquée.

### Q3.6

> [!INDICATION]
> Quelle durée occupe le caractère complet sur le bus ? Réutiliser le nombre d’intervalles de Q3.4.

#### Solution

Le temps d’émission va du début du bit de départ à la fin du bit d’arrêt. Tous les intervalles ont la même durée.

$$t_{\mathrm{car}}=n\,T_b$$

$$11\times104{,}16\ \mu\mathrm{s}=\boxed{1\,145{,}76\ \mu\mathrm{s}}$$

Un octet de données occupe donc le bus environ **1,146 ms** dans ce format. Un calcul fondé sur les huit bits utiles seuls omettrait le départ, la parité et l’arrêt.

### Q3.7

> [!INDICATION]
> Compter les 1 dans la zone entourée en Q3.4. Quelle valeur faut-il ajouter pour que le nombre de 1 reste ou devienne pair ?

#### Solution

On trouve deux bits à 1, aux positions $b_0$ et $b_4$. En ajoutant un bit nul, le total reste pair. Le bit d’arrêt, qui vaut 1, est extérieur à ce calcul.

$$\boxed{p=0}$$

Sur le chronogramme, prolonger le dernier niveau bas sur toute la case de parité, puis tracer un front montant à la limite entre la parité et l’arrêt. Le caractère complet se lit ainsi de gauche à droite.

```text
Départ   b0 b1 b2 b3 b4 b5 b6 b7   Parité   Arrêt
   0      1  0  0  0  1  0  0  0      0       1
```

### Q3.8

> [!INDICATION]
> Comparer l’ordre des indices dans la figure 4 avec celui du tableau à remplir sur le DR3. Puis former deux groupes de quatre bits.

#### Solution

Le premier bit de données reçu est $b_0$. Dans l’écriture usuelle d’un nombre binaire, il occupe la place de droite. En reportant chaque bit sous son indice, on obtient

```text
Bit       7  6  5  4     3  2  1  0
Valeur    0  0  0  1     0  0  0  1
Hexa          1              1
```

Le groupe de poids fort `0001` correspond au chiffre hexadécimal 1. Le groupe de poids faible est identique. Le DR3 porte donc **`0001 0001` en binaire et `0x11` en hexadécimal**.

On peut vérifier la lecture avec les poids des deux bits actifs. Le bit 4 apporte 16 et le bit 0 apporte 1. Le résultat vaut 17 en décimal, ce qui correspond à une seizaine et une unité.

### Q3.9

> [!INDICATION]
> Rechercher le code décodé parmi les deux ordres de la trappe orange. Pour apprécier la portée du contrôle, imaginer l’inversion d’un bit, puis celle de deux bits.

#### Solution

Sur la chaîne n° 3, l’ordre `0x01` ouvre la trappe orange et l’ordre `0x11` la ferme. Le caractère reçu commande donc **la fermeture de la trappe orange au passage du sac bleu**. L’aiguillage demandé protège bien le bac orange. Cet octet ne donne à lui seul aucun ordre d’ouverture de la trappe bleue.

Le contrôle de parité accepte l’octet étudié. Une inversion isolée change la parité, tout comme un nombre impair d’inversions parmi les neuf bits contrôlés. Si deux bits changent, la parité reste paire. **L’ordre reçu est conforme et le contrôle détecte les erreurs simples**, sans garantir l’absence de toute erreur.

## Partie 4 — Les intérêts économiques et environnementaux des panneaux photovoltaïques sont-ils justifiés ?

La toiture produit de l’électricité qui est vendue au réseau. On suit le trajet de l’énergie pour savoir où elle est mesurée et quelle valeur utiliser pour calculer la recette et les émissions évitées.

**Rappel de cours.** Le rendement d’une conversion est le rapport de l’énergie utile à l’énergie reçue. Lorsque la sortie d’un convertisseur alimente directement le suivant, les rendements se multiplient. La puissance se mesure en kW et l’énergie en kWh.

### Q4.1

> [!INDICATION]
> Partir du rayonnement reçu par le toit. Examiner la nature du courant à la sortie des panneaux puis à l’entrée du réseau. Quelles indications du DT7 complètent les cases du DR4 ?

> [!INDICATION]
> Imaginer que le toit reçoit 100 unités d’énergie. Déterminer ce que reçoit le deuxième convertisseur, puis ce qu’il délivre.

#### Solution

Le DR4 précise que les modules sont du type standard. Le DT7 donne pour ce type un rendement de 15 %. L’onduleur convertit ensuite le courant continu des panneaux en courant alternatif adapté au réseau.

```text
Énergie solaire
    ↓
Panneaux photovoltaïques standard (15 %)
    ↓  Convertir l’énergie
    ↓  Énergie électrique en courant continu (DC)
Onduleur (96 %)
    ↓  Adapter l’énergie
    ↓  Énergie électrique en courant alternatif (AC)
    ↓  400 V, 50 Hz
Compteur d’énergie
    ↓  Mesurer l’énergie livrée
Réseau Enedis
```

Le compteur placé après l’onduleur enregistre les **kWh effectivement livrés**. Cette mesure sert à établir le montant de la vente au bénéfice du Sydeme.

Sur 100 unités d’énergie solaire reçues, 15 deviennent de l’électricité continue. L’onduleur en restitue 96 % au réseau.

$$\eta_{\mathrm{global}}=\eta_{\mathrm{PV}}\times\eta_{\mathrm{ond}}$$

$$0{,}15\times0{,}96=0{,}144$$

$$\boxed{\eta_{\mathrm{global}}=14{,}4\,\%}$$

### Q4.2

> [!INDICATION]
> Rechercher la ligne annuelle du DT8 et la colonne qui correspond à l’emplacement du compteur. Quelle unité du tableau se simplifie avec le tarif de vente ?

> [!INDICATION]
> Supposer la recette identique chaque année. Au bout de combien d’années les recettes cumulées atteignent-elles le coût initial ?

#### Solution

La ligne « Annual » de la colonne « AC Energy » donne **48 575 kWh par an**. Cette énergie tient déjà compte de la conversion en courant alternatif. Elle est intégralement revendue à 0,19 € par kWh. Pour un tarif $p$ et une production annuelle $E_{\mathrm{an}}$, la recette vaut

$$G=p\,E_{\mathrm{an}}$$

$$0{,}19\ \text{euro/kWh}\times48\,575\ \mathrm{kWh/an}=\boxed{9\,229{,}25\ \text{euros/an}}$$

Le temps de retour simple se calcule en divisant l’investissement de départ par cette recette, sous l’hypothèse d’une production et d’un tarif constants, hors frais.

$$t_{\mathrm{retour}}=\frac{C_0}{G}$$

$$\frac{150\,000\ \text{euros}}{9\,229{,}25\ \text{euros/an}}\approx16{,}25\ \text{ans}$$

Un quart d’année correspond à trois mois. **L’investissement est récupéré en environ 16 ans et 3 mois.**

> [!PIEGE]
> Appliquer le rendement de Q4.1 aux 48 575 kWh ferait subir une seconde fois les conversions à l’énergie déjà disponible en sortie d’onduleur.

### Q4.3

> [!INDICATION]
> Un kWh injecté se substitue, dans le modèle du sujet, à un kWh de production moyenne. Convertir le facteur d’émission en kilogrammes par kWh avant de multiplier.

#### Solution

Le facteur d’émission de 80 g de CO₂ par kWh correspond à 0,080 kg par kWh. L’économie sur une année vaut

$$m_{\mathrm{CO_2}}=E_{\mathrm{an}}\,f_{\mathrm{CO_2}}$$

$$48\,575\ \mathrm{kWh}\times0{,}080\ \mathrm{kg/kWh}=\boxed{3\,886\ \mathrm{kg}}$$

On évite donc **3,886 tonnes de CO₂ par an** en remplaçant la production électrique moyenne prise comme référence.

### Q4.4

> [!INDICATION]
> Rédiger deux conclusions distinctes. La première peut s’appuyer sur les émissions annuelles. Pour la seconde, comparer la durée de récupération des dépenses avec ce qu’on sait de la durée d’exploitation.

#### Solution

**Sur le plan environnemental**, les panneaux utilisent 420 m² de toiture pour produire de l’électricité. Avec un rendement global de 14,4 %, ils fournissent près de 48,6 MWh par an. Dans les conditions de l’étude, cette production permet d’éviter près de 3,9 tonnes de CO₂ par an.

**Sur le plan économique**, la revente rapporte environ 9 229 € par an. Au bout de 16 années entières, les recettes cumulées atteignent 147 668 €, encore en dessous des 150 000 € investis. Le retour simple intervient au cours de la dix-septième année. La rentabilité dépend donc d’une exploitation assez longue et des éventuels frais d’entretien ou de remplacement. Le dossier ne fournit pas de durée de vie permettant de la garantir.

## Partie spécifique — Systèmes d’information et numérique

## Partie A — Quel est le temps mis pour trier un sac ?

On mesure la durée d’un passage sur une chaîne à partir de la présence du sac. La quatrième trappe renvoie en début de tri les sacs qui restent non reconnus après plusieurs essais.

**Rappel de cours.** Dans un diagramme d’états, les durées des tâches successives s’additionnent. À un embranchement, seule la branche effectivement suivie compte. Dans une boucle, on multiplie la durée d’un passage par le nombre réel d’exécutions.

### QA.1

> [!INDICATION]
> Sur le DRS1, partir du point initial avec un sac déjà présent. À quel losange peut-on quitter la série de tests dans le cas demandé ?

> [!INDICATION]
> Relever les durées des décisions aussi bien que celles des tâches. Ramener l’ensemble en millisecondes.

#### Solution

Le sac est vert et la première image suffit. Voici le trajet à tracer en vert sur le DRS1, dans le sens des flèches.

```text
Début
  ↓
Présence du sac → branche de gauche       0,1 ms
  ↓
Prise de vue                               20 ms
  ↓
Traitement de l’image                      30 ms
  ↓
Sac vert reconnu → branche de droite      0,1 ms
  ↓
Ouverture de la trappe verte              600 ms
  ↓
Barre commune puis fin
```

L’ouverture dure 0,6 s, soit 600 ms. On ne passe ni par les deux autres tests de couleur ni par le compteur de prises.

$$t_{\min}=2t_{\text{décision}}+t_{\mathrm{vue}}+t_{\mathrm{traitement}}+t_{\mathrm{ouverture}}$$

$$(0{,}1+20+30+0{,}1+600)\ \mathrm{ms}=\boxed{650{,}2\ \mathrm{ms}}$$

### QA.2

> [!INDICATION]
> Suivre les branches « sac non reconnu » jusqu’au test du numéro de prise. Repérer le point exact où revient la flèche de répétition.

> [!INDICATION]
> Séparer ce qui est fait une seule fois avant et après la boucle de ce qui est répété à chaque cliché.

#### Solution

Le premier test de présence précède la boucle. Après une prise infructueuse, le système réalise les tests du vert, de l’orange et du bleu, puis vérifie si la dixième prise vient d’avoir lieu. Ces quatre décisions s’ajoutent à la prise de vue et au traitement.

$$t_{\mathrm{essai}}=t_{\mathrm{vue}}+t_{\mathrm{traitement}}+4t_{\text{décision}}$$

$$(20+30+4\times0{,}1)\ \mathrm{ms}=50{,}4\ \mathrm{ms}$$

Les neuf premiers échecs renvoient directement à la prise de vue. Au dixième, la branche « oui » mène à l’ouverture de la trappe des sacs non reconnus. On compte une seule ouverture.

$$t_{\max}=t_{\text{présence}}+10t_{\mathrm{essai}}+t_{\mathrm{ouverture}}$$

$$(0{,}1+10\times50{,}4+600)\ \mathrm{ms}=\boxed{1\,104{,}1\ \mathrm{ms}}$$

> [!PIEGE]
> Neuf retours en arrière donnent dix clichés avec le premier. La durée calculée s’arrête à la sortie par la quatrième trappe. Un éventuel nouveau passage du sac donnera lieu à un autre cycle.

### QA.3

> [!INDICATION]
> Pour vérifier une durée maximale imposée, quel parcours du DRS1 faut-il comparer à l’intervalle entre deux arrivées ?

#### Solution

Le DTS1 impose de finir le tri en moins de 1,5 s, soit 1 500 ms. Même le sac qui mobilise les dix prises de vue quitte la chaîne en 1 104,1 ms. Le temps encore disponible avant le sac suivant est

$$\Delta t=t_{\mathrm{limite}}-t_{\max}$$

$$(1\,500-1\,104{,}1)\ \mathrm{ms}=\boxed{395{,}9\ \mathrm{ms}}$$

**L’exigence globale « Trier les sacs » est satisfaite.** Aux durées et à l’intervalle d’arrivée prévus, le traitement d’un sac se termine avant l’arrivée du suivant. Cette étape ne provoque donc pas d’accumulation.

> [!METHODE]
> Comparer les durées qui ont le même point de départ et le même point d’arrivée. La cadence globale concerne ici les sacs de toutes les couleurs. La période de 5 s de la partie 2 concernait uniquement les sacs orange d’une ligne.

## Partie B — Comment reconnaître la couleur d’un sac ?

Le système photographie le sac, en trace le contour puis analyse les pixels situés à l’intérieur. Le choix de la caméra détermine les images disponibles. La décision du logiciel dépend ensuite des niveaux de couleur et de leur répartition.

**Rappel de cours.** En RVB, un pixel est décrit par trois composantes dans l’ordre rouge, vert, bleu. Chacune occupe ici un octet et prend une valeur de 0 à 255. Deux chiffres hexadécimaux suffisent pour écrire un octet. Le chiffre de gauche compte les groupes de seize, celui de droite les unités restantes.

### QB.1

> [!INDICATION]
> Sur le DRS1, repérer la durée de la seule acquisition. Combien de ces intervalles peut-on placer dans une seconde ?

#### Solution

La caméra met **20 ms**, soit 0,020 s, à prendre une image. La fréquence d’acquisition $f$ est l’inverse du temps de prise de vue.

$$f=\frac{1}{t_{\mathrm{vue}}}$$

$$\frac{1\ \text{image}}{0{,}020\ \mathrm{s}}=\boxed{50\ \text{images par seconde}}$$

Le DTS1 impose que la caméra soit capable de prendre 50 images en une seconde. **L’exigence de vitesse est satisfaite.**

> [!PIEGE]
> Les 30 ms de traitement interviennent dans le temps de tri de la partie A. Pour caractériser la caméra seule, on s’arrête à la fin de la prise de vue.

### QB.2

> [!INDICATION]
> Relever les trois exigences rattachées à « Photographier le sac ». Éliminer d’abord les capteurs incapables de fournir l’information de couleur.

> [!INDICATION]
> Pour les modèles qui restent, comparer la cadence, puis la largeur et la hauteur des images chiffre par chiffre dans le DTS1 et le DTS2.

#### Solution

Les modèles LXG-20M et LXG-20M3D sont monochromes. Le modèle couleur LXG-20C plafonne à 26 images par seconde avec un format de 1 280 × 1 024 pixels. On retient donc la **LXG-20CP** du DTS2.

```text
Critère          Exigence du DTS1  LXG-20CP du DTS2
───────────────  ────────────────  ────────────────
Taille (pixels)  2 048 × 1 048     2 048 × 1 088
Couleur          Raw Bayer         Raw Bayer
Cadence          50 images/s       50 images/s
```

**La technique Raw Bayer permet la reconnaissance des couleurs en RVB et la vitesse convient.** La largeur demandée est respectée. La hauteur dépasse celle du DTS1 de 40 lignes. Pour obtenir le format exact, il faudrait pouvoir les retirer par recadrage. Cette possibilité n’est pas documentée. Aucune des références proposées ne correspond exactement aux trois indications imprimées.

### QB.3

> [!INDICATION]
> Traiter séparément les trois octets dans l’ordre RVB. Dans chaque octet, attribuer à chaque lettre sa valeur en base 16 puis tenir compte de sa position.

#### Solution

Un octet dont les chiffres hexadécimaux ont pour valeurs $a$ et $b$ s’écrit en décimal

$$N=16a+b$$

Après 9, les chiffres A, B, C, D, E et F représentent respectivement 10, 11, 12, 13, 14 et 15. On convertit chaque composante séparément.

```text
Composante  Code        Calcul  Décimal
──────────  ────  ────────────  ───────
Rouge       0x1A   1 × 16 + 10       26
Vert        0xBE  11 × 16 + 14      190
Bleu        0x2D   2 × 16 + 13       45
```

Le triplet moyen est **(26, 190, 45)**. Sa composante verte est la plus élevée, ce qui indique une **dominante verte pour le code moyen**. La proportion de pixels verts reste à vérifier en QB.5.

### QB.4

> [!INDICATION]
> Lire les trois contraintes du DTS1 reliées à la reconnaissance du vert. Pour les deux pourcentages, quelle composante donne la valeur de référence ?

#### Solution

Le DTS1 demande de vérifier à la fois le niveau absolu du vert et la faible contribution du rouge et du bleu. La valeur de référence est le niveau vert de l’image, ici 190. On en calcule 30 %.

$$S=0{,}30\,V$$

$$0{,}30\times190=57$$

- **Vert** — 190 appartient bien à l’intervalle de 80 à 200.
- **Rouge** — le test $26<57$ est vérifié.
- **Bleu** — le test $45<57$ est également vérifié.

**Les trois tests sont satisfaits pour le triplet moyen.** Le logiciel peut associer cette nuance au vert.

> [!PIEGE]
> Les deux comparaisons sont indépendantes. On compare tour à tour le rouge et le bleu au seuil. Additionner leurs niveaux conduirait ici à rejeter à tort la nuance.

### QB.5

> [!INDICATION]
> Rassembler les résultats de la partie A et les tests de couleur. Quelle donnée supplémentaire permettrait de passer d’un code moyen à une proportion de pixels reconnus ?

#### Solution

Le temps maximal d’un cycle est de 1 104,1 ms, pour 1 500 ms disponibles. **Le délai est tenu.** Le code moyen vérifie les trois critères du vert, qui est une des couleurs admises.

Le cahier des charges demande aussi qu’au moins 80 % des pixels de la zone correspondent à une même couleur. Le nombre minimal à reconnaître en vert est donc

$$N_{\min}=0{,}80\,N_{\mathrm{zone}}$$

$$0{,}80\times182\,000=\boxed{145\,600\ \text{pixels}}$$

**Le sac sera validé comme vert si au moins 145 600 pixels remplissent ces critères.** Le dossier fournit la moyenne des composantes et le nombre total de pixels. Il manque le nombre de pixels individuellement reconnus en vert pour conclure sans réserve.

> [!METHODE]
> Pour comprendre la limite d’une moyenne, imaginer deux groupes de même taille, l’un de code (26, 190, 0), l’autre de code (26, 190, 90). La moyenne reste (26, 190, 45), mais seul le premier groupe respecte la limite sur le bleu. Cette image fictive aurait 50 % de pixels verts malgré une moyenne conforme.

## Partie C — Comment générer l’alarme d’une trappe bloquée ?

Une tension représente le courant moteur. Un comparateur la confronte à un seuil réglable, puis le bloc de traitement exploite le résultat avec les informations de position.

**Rappel de cours.** Un signal analogique peut varier continûment dans une plage. Un signal logique indique l’un de deux états. Un comparateur relie ces deux modes de représentation en traduisant une comparaison de tensions en information binaire.

### QC.1

> [!INDICATION]
> Pour chaque liaison du DRS2, se demander si elle transmet une grandeur mesurée ou la réponse à une question de type oui ou non.

#### Solution

To et Tf indiquent respectivement si la trappe est ouverte ou fermée. Vim est la tension image du courant et Vref celle qui fixe le seuil. Le comparateur indique par Imax si ce seuil est dépassé. La commande d’alarme est active ou inactive.

```text
Information  Nature
───────────  ──────────
To           Logique
Tf           Logique
Vref         Analogique
Vim          Analogique
Imax         Logique
Alarme       Logique
```

> [!PIEGE]
> Le nom Imax pourrait faire penser à une intensité mesurée en ampères. Sur le DRS2, cette liaison transporte le résultat d’une comparaison, donc un état logique.

### QC.2

> [!INDICATION]
> Pour chaque information, déterminer quel bloc la produit et quel bloc en a besoin. Repérer en particulier le bloc qui réalise la comparaison et celui qui prend la décision finale.

#### Solution

Les deux tensions arrivent au bloc « Détection courant ». Il produit une information qui rejoint le bloc « Traitement », où elle est combinée aux indications de position. Le DRS2 se complète dans les sens suivants.

```text
Trappe ouverte    ── To ─────→ Traitement
Trappe fermée     ── Tf ─────→ Traitement
Mesure du courant ── Vim ────→ Détection courant
Référence courant ── Vref ───→ Détection courant
Détection courant ── Imax ───→ Traitement
Traitement        ── Alarme ─→ Sortie « Défaut trappe »
```

Sur le schéma, **To, Tf, Vim et Vref entrent par la gauche** de leurs blocs. **Imax sort à droite du bloc Détection courant**, remonte, puis entre dans le bloc Traitement par sa droite, avec une flèche vers la gauche. **Alarme sort vers la droite** du bloc Traitement.

### QC.3

> [!INDICATION]
> Examiner les deux positions extrêmes du curseur du potentiomètre. Dans quelle position la tension de référence est-elle égale à la tension aux bornes de toute la piste ?

> [!INDICATION]
> Appliquer la relation du pont diviseur à cette extrémité. Isoler la résistance totale en série puis retrancher celle du potentiomètre.

#### Solution

Le bas du potentiomètre est relié à la masse. Lorsque le curseur y arrive, la référence vaut 0 V. En haut de piste, le curseur est au potentiel de la jonction entre $R_d$ et $P$. Le pont diviseur fournit alors la tension maximale.

$$V_{\mathrm{ref,max}}=V_{\mathrm{cc}}\frac{P}{P+R_d}$$

On multiplie par la résistance totale puis on divise par la tension maximale.

$$P+R_d=\frac{V_{\mathrm{cc}}\,P}{V_{\mathrm{ref,max}}}$$

$$R_d=P\left(\frac{V_{\mathrm{cc}}}{V_{\mathrm{ref,max}}}-1\right)$$

Pour une alimentation de 5 V, une référence maximale de 3 V et un potentiomètre de 33 kΩ, on obtient

$$R_d=33\left(\frac{5}{3}-1\right)\ \mathrm{k\Omega}$$

$$\boxed{R_d=22\ \mathrm{k\Omega}}$$

On vérifie en replaçant cette résistance dans le pont diviseur.

$$5\ \mathrm V\times\frac{33}{33+22}=3\ \mathrm V$$

Le déplacement du curseur permet donc bien un réglage continu **de 0 à 3 V**.

### QC.4

> [!INDICATION]
> Le signal indique un courant maximal « dépassé ». Dans quelle ligne du DRS4 se trouve le cas où les deux tensions sont exactement égales ?

#### Solution

Vim varie avec le courant du moteur et Vref matérialise la limite fixée. Le comparateur ne signale un dépassement que lorsque la tension de mesure est strictement supérieure à la tension de référence.

```text
Comparaison  Imax  État du courant
───────────  ────  ─────────────────────────
Vim ≤ Vref      0  À la limite ou en dessous
Vim > Vref      1  Au-dessus de la limite
```

À l’égalité, le signal reste donc à **0**.

### QC.5

> [!INDICATION]
> Dans l’équation de la page 23, repérer la portée de chaque barre de négation. Appliquer d’abord ces négations aux indications de position.

> [!INDICATION]
> Construire une colonne intermédiaire pour la fonction OU, puis appliquer la fonction ET avec Imax. Examiner les seuls couples de positions proposés par le DRS5.

#### Solution

En logique booléenne, la barre inverse une valeur, le signe $+$ représente la fonction OU et le produit représente la fonction ET. Le signal de défaut s’écrit

$$D=(\overline{T_o}+\overline{T_f})\cdot I_{\max}$$

Pour une trappe entre deux positions, To et Tf valent tous deux 0. Leurs compléments valent alors tous deux 1. Pour une trappe en fin de course, une seule des deux informations vaut 1, donc l’autre a pour complément 1. Dans chaque cas, la fonction OU vaut 1.

```text
To  Tf  Imax  OU des compléments  Défaut trappe
──  ──  ────  ──────────────────  ─────────────
 0   0     0                   1              0
 0   0     1                   1              1
 0   1     0                   1              0
 0   1     1                   1              1
 1   0     0                   1              0
 1   0     1                   1              1
```

Le DRS5 exclut le cas d’une trappe signalée à la fois ouverte et fermée. Sur ces six lignes seulement, l’équation se simplifie en

$$\boxed{D=I_{\max}}$$

> [!PIEGE]
> Les deux barres sont séparées. Si l’on inversait le résultat de la fonction OU au lieu d’inverser ses deux entrées, on changerait la réponse en fin de course lorsque Imax vaut 1.

### QC.6

> [!INDICATION]
> Supposer que la trappe se bloque entre ses deux positions extrêmes. Suivre la mesure du courant jusqu’à la sortie d’alarme et identifier la condition indispensable au déclenchement.

#### Solution

Lorsqu’un blocage fait monter le courant au-delà du seuil, Vim dépasse Vref. Le comparateur place Imax à 1. Si la trappe est immobilisée à mi-course, To et Tf valent 0 et la deuxième ligne du DRS5 donne un défaut à 1. Le bloc Traitement active alors l’alarme à destination de l’opérateur.

**Le système peut signaler une trappe bloquée dès que le courant dépasse le seuil réglé.** Les six lignes montrent aussi qu’une position intermédiaire seule ne suffit pas à donner l’alarme. Un blocage sans surintensité échapperait à cette détection.

## Bilan

Trois vérifications permettent de retrouver les conclusions de cette étude.

- **Associer chaque mesure au bon périmètre.** La masse de 197 600 tonnes concerne une année et le bilan de collecte porte sur 50 ans. Les 48 575 kWh correspondent déjà à la sortie de l’onduleur dans la simulation. Ils donnent environ 9 229 € de recettes et 3,89 tonnes de CO₂ évitées par an.
- **Distinguer les cadences.** Deux sacs orange espacés de 1,5 m doivent passer à 5 s d’intervalle au maximum. Pour le tri toutes couleurs confondues, le cycle le plus long laisse 395,9 ms avant le sac suivant. Les 50 images/s décrivent la prise de vue seule.
- **Préciser ce que démontre un contrôle.** La parité repère une inversion isolée. Le code RVB moyen identifie une nuance, tandis que le décompte de pixels décide de la validation du sac. La table de vérité montre que l’alarme dépend du dépassement du seuil pour toutes les positions prévues.

Pour refaire les questions les plus délicates, on peut masquer le tableau du DR3 et reconstruire l’octet en numérotant les bits, puis redessiner la boucle du DRS1 en indiquant combien de fois chaque tâche est réalisée. Pour le DRS5, une colonne intermédiaire suffit à vérifier l’effet des deux négations.
