# Bac technologique STI2D — Innovation technologique et éco-conception — Nouvelle-Calédonie 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a4047a04cf9fdfd1deff57feed76f998c0ed9885#diff-31a6ee624eb21f766643ea81a26273ad9914c166684ba4cecefb5506d4ba4285) |

## Présentation du sujet

L’épreuve de 4 h porte sur le centre de tri multiflux de Morsbach. La partie commune (12 points) étudie la collecte, la cadence, l’aiguillage des sacs et la production photovoltaïque. La partie spécifique Innovation technologique et éco-conception (8 points) vérifie la conception de l’auge et le dimensionnement de l’entraînement à vis d’Archimède. Les deux parties sont indépendantes. Le sujet prévoit 2 h 30 pour la première et 1 h 30 pour la seconde.

Le candidat traite les deux parties sur des copies séparées et rend les documents réponses. La calculatrice est autorisée dans les conditions précisées en page 1. Traitez d’abord les applications directes et gardez du temps pour le schéma cinématique, le chronogramme et les lectures graphiques.

## Partie commune

Dans le DT1, suivez les sacs depuis leur déversement en fosse jusqu’aux filières de traitement. Gardez en regard le document technique et le document réponse de chaque question.

## Partie 1 — La collecte multiflux simultanée présente-t-elle un intérêt environnemental ?

**Rappel de cours.** Une part exprimée en pourcentage se convertit en fraction avant de s’appliquer à un total. Dans un bilan de cycle de vie, les contributions de phase se cumulent algébriquement. Ici, un crédit de production vient diminuer le bilan de consommation d’énergie non renouvelable.

### Q1.1

> [!INDICATION]
> Calculez le nombre de jours de collecte avec le calendrier du DT2. Appliquez ensuite chacun des trois pourcentages à la masse annuelle.

#### Solution

Le nombre de jours de collecte vaut $5\times52$, soit 260 par an. La masse annuelle se calcule en multipliant la masse moyenne collectée par jour par ce nombre. Chaque masse par type s’obtient en appliquant sa proportion à la masse totale.

| Désignation | Détail du calcul | Taux | Masse en tonnes par an |
| --- | --- | ---: | ---: |
| Tous déchets | $760\times5\times52$ | 100 % | **197 600** |
| Biodéchets, sacs verts | $197\,600\times0{,}26$ | 26 % | **51 376** |
| Recyclables, sacs orange | $197\,600\times0{,}34$ | 34 % | **67 184** |
| Résiduels, sacs bleus | $197\,600\times0{,}40$ | 40 % | **79 040** |

> [!METHODE]
> La ligne déjà renseignée sur les sacs verts sert de contrôle. Une seconde vérification consiste à additionner les trois masses obtenues. Elles doivent reconstituer la masse annuelle, puisque les trois taux couvrent 100 % des déchets.

### Q1.2

> [!INDICATION]
> Suivez dans la figure 1 la flèche qui relie l’usine de méthanisation et le camion. Lisez le nom du flux qui alimente ce dernier.

#### Solution

La figure 1 indique que l’usine de méthanisation fournit au camion le **biométhane** utilisé comme carburant.

### Q1.3

> [!INDICATION]
> Repérez les scénarios 1 et 2, puis lisez les barres de transport sur l’axe vertical. Respectez le signe des barres de production.

> [!INDICATION]
> Pour chaque scénario, le DR1 demande le total des deux phases. Une barre absente correspond à une contribution nulle dans la simulation.

#### Solution

Le DT3 donne les contributions sur 50 ans, en équivalents-jours d’un Européen moyen. Pour remplir la dernière colonne du DR1, on additionne les contributions en conservant leur signe.

$$B_{\mathrm{cycle}}=B_{\mathrm{transport}}+B_{\mathrm{production}}$$

| Collecte | Transport | Production | Total sur le cycle de vie |
| --- | ---: | ---: | ---: |
| Classique | $\approx 1{,}94\times10^6$ | $0$ | $\approx 1{,}94\times10^6$ |
| Multiflux simultanée | $\approx 0{,}42\times10^6$ | $-1{,}25\times10^6$ | $\approx -0{,}83\times10^6$ |

Les deux contributions de transport sont des lectures approchées du graphe. La valeur de production du multiflux est donnée dans le DR1.

La barre du transport classique s’arrête juste sous le repère $2\times10^6$. Celle du transport multiflux atteint un peu plus de quatre dixièmes de la distance entre 0 et $10^6$.

$$B_{\mathrm{multiflux}}\approx(0{,}42-1{,}25)\times10^6$$

> [!PIEGE]
> Le signe de la barre sous l’axe compte dans le total. L’équivalent-jour est l’unité de l’indicateur énergétique, tandis que les 50 ans fixent l’horizon de l’étude.

### Q1.4

> [!INDICATION]
> Comparez d’abord les deux valeurs de transport. Expliquez ensuite le signe du total du scénario multiflux en revenant à la destination des sacs verts.

#### Solution

**La collecte multiflux simultanée est favorable pour l’indicateur étudié.** Une tournée hebdomadaire rassemble les trois types de sacs et les camions utilisent du biométhane. La consommation d’énergie non renouvelable du transport baisse d’environ 78 % dans la simulation. La valorisation des biodéchets en biométhane apporte un crédit de production supérieur à la consommation de transport du scénario multiflux. Le bilan sur les phases étudiées est donc négatif pour cet indicateur.

La baisse relative du transport s’évalue à partir de la valeur du scénario classique.

$$r\approx\frac{1{,}94-0{,}42}{1{,}94}$$

Le DT3 fait varier à la fois l’organisation de la collecte et le carburant. La réduction calculée porte sur l’effet combiné de ces deux choix.

## Partie 2 — L’exigence de cadence du centre de tri multiflux est-elle vérifiée ?

**Rappel de cours.** Le débit compte des sacs par unité de temps. À espacement constant, la vitesse de translation et le débit sont reliés par la distance entre deux sacs successifs. Le pas de l’hélice est, lui, l’avance théorique obtenue en un tour de vis.

### Q2.1

> [!INDICATION]
> Convertissez le diamètre en mètres, puis cherchez la longueur à élever au cube dans la formule de la sphère.

#### Solution

Le rayon vaut la moitié du diamètre, soit $R=0{,}25\,\mathrm{m}$. Le volume du sac assimilé à une sphère est donné par la relation suivante.

$$V_{\mathrm{sac}}=\frac{4\pi R^3}{3}$$

$$\boxed{V_{\mathrm{sac}}\approx 0{,}06545\,\mathrm{m^3}}$$

> [!PIEGE]
> La donnée de 50 cm correspond au diamètre. Si on la place directement à la place du rayon dans le volume de la sphère, le résultat est multiplié par huit. Le calcul correct donne environ 65,45 litres, puisque $1\,\mathrm{m^3}$ vaut 1 000 litres.

### Q2.2

> [!INDICATION]
> Partez du nombre théorique fourni page 4. Une augmentation de 25 % conserve l’effectif de départ et lui ajoute un quart de cet effectif.

#### Solution

L’énoncé retient 1 384 sacs dans la remorque de $90\,\mathrm{m^3}$. Une majoration de 25 % donne un facteur multiplicatif de 1,25.

$$N_{\text{estimé}}=1\,384\times1{,}25$$

$$\boxed{N_{\text{estimé}}=1\,730\ \text{sacs}}$$

L’énoncé fixe ensuite la capacité de calcul à **1 800 sacs par remorque** pour l’étude de cadence.

En divisant $90\,\mathrm{m^3}$ par le volume de Q2.1, on trouve environ 1 375 sacs. En arrondissant d’abord le volume à $0{,}065\,\mathrm{m^3}$, la partie entière du quotient donne les 1 384 sacs annoncés.

### Q2.3

> [!INDICATION]
> Repérez sur la figure 2 l’écart entre deux sacs consécutifs de la couleur étudiée. Reliez cet écart à l’intervalle de passage devant un point fixe.

#### Solution

La figure 2 donne une distance axiale de $1{,}5\,\mathrm{m}$ entre deux sacs orange consécutifs. À vitesse constante, cette distance doit être parcourue en cinq secondes au plus.

$$v_{\min}=\frac{d}{\Delta t}$$

$$\boxed{v_{\min}=0{,}30\,\mathrm{m\,s^{-1}}}$$

> [!METHODE]
> Pour un espacement $d$ constant, on peut aussi partir du débit $q$ et utiliser $v=d\,q$. Exprimez alors $q$ en sacs par seconde pour obtenir $v$ en mètres par seconde.

### Q2.4

> [!INDICATION]
> Identifiez la référence du motoréducteur sur la figure 2. Dans le DT5, choisissez la vitesse de l’arbre auquel la vis est accouplée.

> [!INDICATION]
> Utilisez le pas pour passer des tours à une distance d’avance. Comparez ensuite la vitesse à celle exigée en Q2.3.

#### Solution

Le motoréducteur représenté figure 2 est le modèle 1 du DT5. Avec un pas $p=0{,}510\,\mathrm{m}$ et une vitesse de sortie $N=37\,\mathrm{tr\,min^{-1}}$, la vitesse d’avance s’obtient à partir du déplacement d’un pas par tour.

$$v=\frac{pN}{60}$$

$$\boxed{v=0{,}3145\,\mathrm{m\,s^{-1}}}$$

Cette vitesse dépasse le minimum de $0{,}30\,\mathrm{m\,s^{-1}}$. Deux sacs orange espacés de $1{,}5\,\mathrm{m}$ passent ainsi à environ 4,77 s d’intervalle. **Le modèle 1 satisfait l’exigence de vitesse.** Le modèle 2 fournit $0{,}2295\,\mathrm{m\,s^{-1}}$, en dessous du seuil.

> [!METHODE]
> Les cinq lignes délivrent ensemble un sac orange par seconde au seuil imposé. Il faut alors neuf heures nettes de tri pour remplir 18 remorques de 1 800 sacs. La réalisation de l’objectif quotidien dépend donc aussi du temps de tri disponible.

## Partie 3 — La communication avec les chaînes de tri est-elle vérifiée ?

**Rappel de cours.** L’adresse d’un message désigne son destinataire et la donnée porte ici l’ordre d’aiguillage. La liaison RS 485 transporte les signaux. En Modbus RTU, le start marque le début d’un caractère, le stop en marque la fin et la parité porte sur les bits de données. Sur le DR3, les créneaux se lisent de gauche à droite sur l’axe du temps.

### Q3.1

> [!INDICATION]
> Imaginez le passage d’un sac sur une trappe laissée ouverte avant le démarrage. Que peut-il se passer à cet endroit si la couleur du sac diffère de celle de la trappe ?

#### Solution

Chaque trappe ouverte laisse tomber les sacs sur le convoyeur de la destination associée. La commande commune de fermeture place les cinq chaînes dans un état initial connu. Les sacs peuvent alors avancer et seule l’ouverture commandée après reconnaissance de leur couleur provoque leur aiguillage. **La fermeture initiale évite une chute prématurée dans un mauvais bac.**

Le DT6 prévoit aussi une trappe pour les sacs non reconnus. L’ordre général la ferme avec les trappes sélectives.

### Q3.2

> [!INDICATION]
> Cherchez dans le bloc « poste de contrôle » du DT6 l’information de destination commune. Le DR2 fournit déjà la donnée et la fonction.

#### Solution

Le DT6 attribue l’adresse de diffusion **`0x00`** au message destiné à toutes les chaînes. La trame du DR2 se complète ainsi.

| Début | Adresse | Fonction | Donnée | Contrôle | Fin |
| --- | --- | --- | --- | --- | --- |
| Start | **`0x00`** | `0x10` | `0x15` | XX | End |

La donnée `0x15` commande la fermeture de toutes les trappes.

### Q3.3

> [!INDICATION]
> Décodez l’adresse pour choisir une colonne du DT6. Dans cette colonne, retrouvez le bloc qui associe la donnée à une trappe et à une manœuvre.

> [!INDICATION]
> Comparez cette manœuvre à ce qu’il faut faire pour évacuer un sac orange.

#### Solution

Dans le DT6, l’adresse `0x30` désigne la chaîne nº 3. Sur cette chaîne, la donnée `0x01` commande l’ouverture de la trappe des sacs orange (bloc 3.1).

| Rubrique du DR2 | Réponse |
| --- | --- |
| Nº de chaîne de tri concerné | **3** |
| Trappe associée | **Trappe des sacs orange** |
| Sens de manœuvre | **Ouverture** |
| Objectif de tri atteint | **Oui**, l’ordre dirige le sac orange vers sa filière. |

### Q3.4

> [!INDICATION]
> Délimitez un caractère de son start à son stop. À l’intérieur, utilisez la figure 4 pour séparer les bits utiles des autres bits.

#### Solution

Le caractère transmis comporte un bit de start, huit bits de données, un bit de parité et un bit de stop.

$$N_{\mathrm{bits}}=1+8+1+1$$

$$\boxed{N_{\mathrm{bits}}=11}$$

Sur le DR3, entourer les huit cases allant de $b_0$ à $b_7$, juste après le start et juste avant la parité. De gauche à droite, ce sont **1 0 0 0 1 0 0 0**. Le bus au repos est hors du caractère.

Le décompte porte sur des cases de durée constante, y compris quand deux cases consécutives restent au même niveau logique.

### Q3.5

> [!INDICATION]
> Lisez la durée indiquée au-dessus d’une case du chronogramme. Exprimez-la en secondes avant de calculer le nombre de bits transmis en une seconde.

#### Solution

Le DR3 cote un bit à $T_b=104{,}16\,\mathrm{\mu s}$. Le débit binaire est l’inverse de cette durée exprimée en secondes.

$$D=\frac{1}{T_b}$$

$$\boxed{D\approx 9\,600\,\mathrm{bit\,s^{-1}}}$$

**Le débit est conforme** aux 9 600 bauds configurés, avec un bit par symbole dans cette transmission.

La valeur lue en microsecondes se convertit ainsi.

$$T_b=104{,}16\times10^{-6}\,\mathrm{s}$$

Le calcul donne environ $9\,600{,}6\,\mathrm{bit\,s^{-1}}$ avec cette durée. L’écart avec le réglage est compatible avec la précision de la durée inscrite sur le DR3.

### Q3.6

> [!INDICATION]
> Utilisez la durée d’une case et le nombre total de cases d’un caractère trouvé en Q3.4.

#### Solution

La transmission complète d’un octet en mode RTU inclut les bits d’encadrement et de contrôle. Avec la durée d’un bit relevée sur le DR3, on obtient la durée suivante, hors temps de repos entre trames.

$$T_{\mathrm{octet}}=11\,T_b$$

$$\boxed{T_{\mathrm{octet}}\approx 1{,}146\,\mathrm{ms}}$$

On compte du début du start à la fin du stop. Le produit avec la durée exprimée en microsecondes donne $1\,145{,}76\,\mathrm{\mu s}$. La présentation en millisecondes s’obtient en divisant cette valeur par 1 000.

### Q3.7

> [!INDICATION]
> Comptez les niveaux hauts dans la zone de données. Choisissez ensuite le niveau qui rend pair le compte « données plus parité ».

#### Solution

Les huit bits de données contiennent deux bits à 1. Ce nombre est déjà pair. **Le bit de parité vaut 0.** Sur le DR3, prolonger le niveau bas pendant la case de parité, puis remonter au niveau 1 au début du bit de stop.

> [!PIEGE]
> Le contrôle s’applique aux huit données accompagnées du bit de parité. En parité paire, on ajoute un niveau haut uniquement quand les données contiennent déjà un nombre impair de 1. Les niveaux de start, de stop et de repos sont fixés par l’encadrement du caractère.

### Q3.8

> [!INDICATION]
> Le chronogramme donne un ordre temporel. Vérifiez quel poids est transmis en premier, puis rangez les bits dans l’ordre du tableau.

> [!INDICATION]
> Pour passer en base seize, lisez les deux groupes de quatre bits séparément.

#### Solution

La figure 4 donne l’ordre de transmission, du bit de poids faible $b_0$ au bit de poids fort $b_7$. Pour le DR3, on reporte les valeurs dans l’ordre des colonnes demandé.

| Bit | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Valeur binaire | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |

$$\boxed{(0001\,0001)_2=(11)_{16}}$$

Chaque groupe de quatre bits se lit dans l’ordre des poids 8, 4, 2 et 1. Les deux groupes portent leur bit de poids 1 à l’état haut. On écrit donc un chiffre hexadécimal 1 dans chacune des deux cases du DR3.

### Q3.9

> [!INDICATION]
> Retrouvez dans le DT6 la manœuvre portée par la donnée décodée, puis déduisez ce qui arrive au sac bleu au niveau de la trappe orange.

> [!INDICATION]
> Considérez l’effet d’une inversion de bit sur la parité. Que devient ce contrôle si deux bits basculent ?

#### Solution

Le DT6 associe la donnée **`0x11` à la fermeture de la trappe orange**. Le passage du sac bleu devant cette trappe est donc possible sans chute dans le bac orange. L’ouverture de la trappe bleue relève d’un autre ordre, `0x03`.

Le contrôle de parité valide cet octet et détecte une inversion d’un seul bit. Une inversion d’un nombre pair de bits peut conserver la parité. **L’octet observé est cohérent avec l’aiguillage voulu et la parité contrôle une partie des erreurs de transmission.**

Si le seul bit $b_4$ (poids 16) basculait de 1 à 0, la donnée deviendrait `0x01`, l’ordre d’ouverture de la trappe orange. Le bit de parité étant resté à 0, le compte des 1 serait impair et le contrôle signalerait l’erreur.

## Partie 4 — Les intérêts économiques et environnementaux des panneaux photovoltaïques sont-ils justifiés ?

**Rappel de cours.** Le rendement d’un convertisseur est le rapport de l’énergie utile en sortie à l’énergie reçue en entrée. Dans une chaîne à deux convertisseurs, la sortie du premier est l’entrée du second. Le kilowattheure mesure une énergie. Le kilowatt-crête indique une puissance nominale des modules.

### Q4.1

> [!INDICATION]
> Repérez le phénomène qui produit du courant continu, puis l’appareil qui rend l’électricité compatible avec le réseau. Lisez au DT7 le rendement du type de module cité dans le DR4.

> [!INDICATION]
> Écrivez les deux rapports de rendement avec leur entrée et leur sortie, puis simplifiez le flux intermédiaire dans leur produit.

#### Solution

L’entrée du DR4 est l’**énergie solaire rayonnante**. Les modules photovoltaïques standard la convertissent en énergie électrique continue (DC), avec un rendement de **15 %** (DT7). Le bloc suivant, l’**onduleur**, convertit cette énergie électrique en alternatif (AC) compatible avec le réseau, avec un rendement de **96 %**.

```text
Rayonnement solaire → panneaux photovoltaïques → électricité continue (DC)
Électricité continue (DC) → onduleur → électricité alternative (AC)
Électricité alternative (AC) → réseau Enedis, injection mesurée par le compteur
```

Le compteur enregistre l’énergie injectée en kWh pour facturer la vente. Les rendements des deux conversions en série se multiplient.

$$\eta_{\mathrm{globale}}=\eta_{\mathrm{panneaux}}\eta_{\mathrm{onduleur}}$$

$$\boxed{\eta_{\mathrm{globale}}=14{,}4\,\%}$$

La sortie de l’onduleur est à 50 Hz et 400 V. Les 15 % utilisés pour le DR4 viennent de la ligne « Standard ». L’autre mention de 15 % dans le DT7 rapporte la production estimée à la consommation du tri optique.

$$\eta_{\mathrm{globale}}=0{,}15\times0{,}96$$

> [!METHODE]
> Dans le produit des deux rapports de rendement, l’énergie électrique continue apparaît au numérateur et au dénominateur. Sa simplification donne directement le rapport de la sortie AC sur l’entrée solaire.

### Q4.2

> [!INDICATION]
> Lisez la dernière ligne du tableau DT8 dans la colonne de l’énergie livrée en alternatif. Utilisez le prix d’achat pour transformer les kWh annuels en euros annuels.

> [!INDICATION]
> Pour le temps de retour, cherchez au bout de combien d’années les recettes cumulées atteignent la mise de départ.

#### Solution

La colonne « AC Energy » du DT8 donne **48 575 kWh par an**. La recette annuelle $G$ s’obtient en multipliant cette énergie par le tarif d’achat $t$ de 0,19 €/kWh.

$$G=E_{\mathrm{annuelle}}\,t$$

$$\boxed{G=9\,229{,}25\,\text{euros par an}}$$

En rapportant l’investissement initial $I_0$ de 150 000 € à la recette annuelle, on obtient le temps de retour simple.

$$T_{\mathrm{retour}}=\frac{I_0}{G}$$

$$\boxed{T_{\mathrm{retour}}\approx 16{,}3\,\mathrm{ans}}$$

> [!PIEGE]
> La ligne annuelle du DT8 fournit une énergie en sortie AC après simulation. On applique directement le tarif à cette énergie. Le temps de retour simple repose sur cette recette de vente et sur l’investissement initial.

### Q4.3

> [!INDICATION]
> Multipliez l’énergie substituée par la masse de CO₂ émise pour un kWh. Surveillez l’unité du résultat avant de le présenter en tonnes.

#### Solution

On calcule la masse de $\mathrm{CO_2}$ évitée en appliquant à l’énergie annuelle le facteur d’émission de référence $e_{\mathrm{CO_2}}$, soit $0{,}080\,\mathrm{kg}$ par kWh.

$$m_{\mathrm{CO_2}}=E_{\mathrm{annuelle}}\,e_{\mathrm{CO_2}}$$

$$\boxed{m_{\mathrm{CO_2}}=3\,886\,\text{kg par an}}$$

Cela représente environ **3,9 tonnes de $\mathrm{CO_2}$ évitées par an** selon l’hypothèse de substitution de l’énoncé.

On peut aussi calculer $48\,575\times80$ en grammes de $\mathrm{CO_2}$, puis diviser par un million pour obtenir des tonnes. Les deux calculs donnent $3{,}886\,\mathrm{t}$ sur une année de production simulée.

### Q4.4

> [!INDICATION]
> Formulez une conclusion pour chacun des deux critères. Associez au critère économique une durée et au critère environnemental une masse rapportée à l’année.

#### Solution

- **Économie.** À production et tarif constants, les recettes estimées compensent l’investissement initial au bout d’environ 16,3 ans. L’opération présente donc un intérêt économique si l’installation fonctionne au-delà de cette durée dans les conditions du calcul.
- **Environnement.** L’installation exploite une toiture et produit une électricité renouvelable. La substitution à la production électrique de référence évite environ 3,9 t de $\mathrm{CO_2}$ par an en fonctionnement.

Le temps de retour simple compare les seules recettes de vente à l’investissement initial. Le calcul du $\mathrm{CO_2}$ porte sur l’électricité substituée pendant le fonctionnement, avec le facteur d’émission fourni.

## Partie spécifique — Innovation technologique et éco-conception

Le DTS5 décrit la cinématique du convoyage et le DTS7 fixe la géométrie du modèle de charge sur une pente.

## Partie A — La forme de la structure de l’auge est-elle validée au regard du matériau choisi et des contraintes mécaniques ?

**Rappel de cours.** Une liaison pivot autorise une seule rotation entre deux solides. Une liaison hélicoïdale couple une rotation et une translation sur le même axe. En résistance mécanique, la limite d’élasticité est une contrainte du matériau. Le déplacement maximal exprime la variation de position de la structure sous charge.

### QA.1

> [!INDICATION]
> Prenez successivement l’auge et les sacs comme références. Repérez les mouvements permis suivant l’axe du convoyeur et autour de cet axe.

> [!INDICATION]
> Observez la géométrie de la surface de la vis qui pousse sur les sacs.

#### Solution

| Mouvement relatif dans le modèle du DRS1 | Case à cocher |
| --- | --- |
| Vis d’Archimède par rapport à l’auge | **Rotation** autour de l’axe $x$. |
| Vis d’Archimède par rapport aux sacs | **Hélicoïdal** autour et le long de $x$. |
| Sacs par rapport à l’auge | **Translation** le long de $x$. |

La surface de poussée de la vis forme une **spirale hélicoïdale**. Sa rotation fait avancer les sacs dans l’auge suivant l’axe de la vis.

Un observateur lié à un sac voit la vis tourner et reculer par rapport à lui, puisque le sac avance tandis que la vis conserve sa position axiale dans l’auge.

### QA.2

> [!INDICATION]
> Regroupez les pièces qui gardent la même position relative. Repérez sur quel axe et à quelle extrémité de l’auge le mouvement de la vis est imposé.

> [!INDICATION]
> Dans le DTS8, choisissez le symbole correspondant au degré de liberté observé.

#### Solution

Le carter est solidaire de l’auge, qui forme le bâti. L’arbre de sortie du motoréducteur tourne dans son carter et entraîne la vis par l’accouplement. Le schéma cinématique en vue longitudinale montre le **pivot motorisé d’axe $x$** à l’extrémité entraînée (DTS8).

```text
            0 (auge et carter du motoréducteur)
            │
       ─────┴─────
     │             │   1 (arbre de sortie et vis)
─────┼─────────────┼───────────────────────────────     x →
     │             │                              ↑
       ───────────                        Extrémité libre
```

Les deux traits verticaux de part et d’autre du carter indiquent que la translation axiale de l’arbre est bloquée. L’autre extrémité de la vis est libre. Le contact frottant au fond de l’auge intervient dans l’étude des efforts.

### QA.3

> [!INDICATION]
> Pour une même famille de matériaux, lisez la plage de dureté et la masse volumique dans le DTS1, puis le prix dans le DTS2.

> [!INDICATION]
> Revenez à la situation de contact avec les déchets pour faire intervenir le critère de corrosion.

#### Solution

**Un acier inoxydable est un choix justifié pour une auge exposée aux déchets humides.** Il résiste à la corrosion et certaines nuances d’inox dépassent 500 HV d’après le DTS1, ce qui favorise la résistance à l’usure. Sa masse volumique est du même ordre que celle des autres aciers, autour de $7{,}8\times10^3\,\mathrm{kg\,m^{-3}}$. Son coût d’environ 5 €/kg d’après le DTS2 reste inférieur à celui des superalliages à base de nickel.

Pour les trois seuls critères portés sur les diagrammes, l’acier faiblement allié offre une dureté élevée pour un prix nettement plus faible et une masse volumique voisine. Son emploi demanderait de justifier en plus la tenue à la corrosion. La nuance exacte dépend des exigences d’usage.

> [!METHODE]
> Pour comparer des pièces de même volume, utilisez la masse volumique pour estimer la masse, puis le prix au kilogramme pour comparer le coût de matière. Les plages de dureté correspondent à des familles. La tenue à la corrosion et le choix de la nuance se justifient à partir du milieu d’emploi et des propriétés du matériau.

### QA.4

> [!INDICATION]
> Cherchez les valeurs maximales en haut des deux échelles de la simulation. La limite d’élasticité est indiquée séparément.

> [!INDICATION]
> Effectuez deux comparaisons, l’une en pascals et l’autre en millimètres.

#### Solution

Le DTS3 fournit la limite d’élasticité du matériau et le maximum de contrainte équivalente de von Mises sur l’auge.

$$\boxed{R_e=1{,}724\times10^8\,\mathrm{N\,m^{-2}}}$$

$$\boxed{\sigma_{\max}=2{,}083\times10^7\,\mathrm{N\,m^{-2}}}$$

Le maximum de déplacement se lit sur l’échelle du DTS4.

$$\boxed{u_{\max}\approx 0{,}657\,\mathrm{mm}}$$

La contrainte maximale est inférieure à la limite d’élasticité. Le déplacement reste inférieur aux 2 mm autorisés. **La conception de l’auge est validée pour le chargement simulé.**

La limite d’élasticité vaut environ 8,3 fois la contrainte maximale simulée. Le déplacement maximal représente environ un tiers des 2 mm autorisés. Vérifiez les deux conditions pour conclure sur la tenue mécanique et la géométrie en service.

## Partie B — Le choix des motoréducteurs d’entraînement de la spirale est-il validé ?

**Rappel de cours.** Le poids s’obtient en multipliant la masse par l’accélération de la pesanteur. Sur un plan incliné, seule sa projection suivant la pente s’oppose directement à la montée. La vis transforme une rotation en avance et le rapport entre l’avance et l’angle se retrouve dans la relation entre force axiale et couple.

### QB.1

> [!INDICATION]
> Relevez le diamètre et la longueur totale de la zone cylindrique dans le DTS7. Calculez successivement le volume, la masse et le poids.

#### Solution

Le cylindre de remplissage du DTS7 a un diamètre $d=0{,}60\,\mathrm{m}$ et une longueur $\ell=8\,\mathrm{m}$. On calcule son volume, puis on utilise la masse volumique des déchets $\rho=2\,000\,\mathrm{kg\,m^{-3}}$.

$$V=\frac{\pi d^2\ell}{4}$$

$$V\approx 2{,}262\,\mathrm{m^3}$$

$$m_{\text{déchets}}=\rho V$$

$$m_{\text{déchets}}\approx 4{,}52\times10^3\,\mathrm{kg}$$

On en déduit la norme du poids avec $g=9{,}81\,\mathrm{m\,s^{-2}}$.

$$P_{\text{déchets}}=m_{\text{déchets}}g$$

$$\boxed{P_{\text{déchets}}\approx 44{,}4\,\mathrm{kN}}$$

Les cotes de 2 m et 3 m du DTS7 repèrent les pieds. Le calcul de la charge porte sur le cylindre complet. Les unités successives sont le mètre cube, le kilogramme, puis le newton.

### QB.2

> [!INDICATION]
> Projetez le poids selon l’axe incliné du convoyeur. Regardez vers quel bout de l’auge pointe la composante avant de calculer sa norme.

#### Solution

La composante du poids parallèle à la vis est dirigée vers le bas de l’auge. Pour une pente de $30^\circ$, sa norme est la moitié de celle du poids.

$$F_{\mathrm{axiale}}=P_{\text{déchets}}\sin\alpha$$

$$\boxed{F_{\mathrm{axiale}}\approx 22{,}2\,\mathrm{kN}}$$

Sur le DTS7, l’axe $x$ est orienté vers le haut de la pente. La projection algébrique est donc négative dans ce sens.

$$\vec P_{\text{déchets}}\cdot\vec e_x=-P_{\text{déchets}}\sin\alpha$$

Pour dimensionner le couple de montée, on utilise la norme de cette composante résistante.

### QB.3

> [!INDICATION]
> Convertissez la vitesse de sortie trouvée dans le DTS9 en radians par seconde.

> [!INDICATION]
> Sur le DRS2, partez de cette abscisse, montez jusqu’à la droite, puis projetez le point sur l’axe des ordonnées.

#### Solution

Le modèle 1 entraîne directement la vis à sa vitesse de sortie nominale donnée par le DTS9, soit $N=37\,\mathrm{tr\,min^{-1}}$.

$$\omega=\frac{2\pi N}{60}$$

$$\boxed{\omega\approx 3{,}87\,\mathrm{rad\,s^{-1}}}$$

Sur le DRS2, l’intersection de la verticale d’abscisse 3,87 avec la droite se situe sous la graduation $0{,}30\,\mathrm{m\,s^{-1}}$. On reporte en colonne A du DRS3 la vitesse d’avance lue, que le DTS6 associe à la translation des sacs.

$$\boxed{v_{\mathrm{lue}}\approx 0{,}29\,\mathrm{m\,s^{-1}}}$$

Le calcul avec le pas nominal de $0{,}510\,\mathrm{m}$ et la relation $v=p\omega/(2\pi)$ donne $0{,}3145\,\mathrm{m\,s^{-1}}$. Le graphe donne donc une estimation inférieure à la valeur nominale.

Le DRS2 passe près du point d’abscisse $4\,\mathrm{rad\,s^{-1}}$ et d’ordonnée $0{,}30\,\mathrm{m\,s^{-1}}$. Cette lecture de contrôle donne une pente d’environ $0{,}075\,\mathrm{m\,rad^{-1}}$. La pente calculée avec le pas du DTS9 vaut environ $0{,}081\,\mathrm{m\,rad^{-1}}$, ce qui explique l’écart de vitesse.

### QB.4

> [!INDICATION]
> Dans le DTS6, repérez le facteur commun aux relations de vitesse et de couple. Comment le déterminer à partir des deux vitesses de la Q B.3 ?

#### Solution

Le DTS6 donne $C=|\lambda|\,F_{\mathrm{axiale}}$ en valeur absolue. On utilise la force axiale calculée en Q B.2 et on déduit des deux vitesses de la Q B.3 le facteur $|\lambda|=v_{\mathrm{lue}}/\omega$.

$$C=F_{\mathrm{axiale}}\,\frac{v_{\mathrm{lue}}}{\omega}$$

$$\boxed{C\approx 1{,}66\times10^3\,\mathrm{N\,m}}$$

On reporte ce couple dans le DRS3 avec la vitesse lue sur le DRS2. Avec le pas nominal du DTS9, le facteur de transformation vaut $p/(2\pi)$. On obtient alors un couple nécessaire légèrement supérieur.

$$C_p=F_{\mathrm{axiale}}\,\frac{p}{2\pi}\approx 1\,801\,\mathrm{N\,m}$$

On peut retrouver la relation du DTS6 en égalant la puissance de rotation et la puissance de translation dans le modèle sans pertes.

$$C\,\omega=F_{\mathrm{axiale}}\,v$$

Le quotient $v/\omega$ est le facteur de transformation. Sa valeur nominale correspond à l’avance d’un pas pendant un tour complet.

### QB.5

> [!INDICATION]
> Comparez chaque grandeur dans la même unité. Interprétez l’écart de vitesse en tenant compte de la lecture graphique, puis vérifiez que le couple disponible couvre le couple demandé.

#### Solution

| Grandeur | A — Valeur lue ou calculée | B | C — Valeur constructeur (modèle 1) | D — Conforme ? |
| --- | ---: | :---: | ---: | --- |
| Vitesse d’avance | $\approx 0{,}29\,\mathrm{m\,s^{-1}}$ (DRS2) | $<$ | $0{,}3145\,\mathrm{m\,s^{-1}}$ | **Oui** au pas nominal du DTS9. |
| Couple sur la vis | $\approx 1\,660\,\mathrm{N\,m}$ (d’après le DRS2) | $<$ | $2\,407\,\mathrm{N\,m}$ | **Oui**, le couple disponible dépasse les deux estimations. |

**Le modèle 1 convient d’après les caractéristiques nominales du DTS9.** Le calcul au pas de $0{,}510\,\mathrm{m}$ retrouve la vitesse du constructeur. À la même vitesse de rotation, la droite du DRS2 donne une avance plus lente. Seule la valeur nominale dépasse le minimum calculé en Q2.3 et permet donc de valider la cadence.

$$0{,}29\,\mathrm{m\,s^{-1}} < 0{,}30\,\mathrm{m\,s^{-1}} < 0{,}3145\,\mathrm{m\,s^{-1}}$$

Le couple de sortie dépasse d’environ $606\,\mathrm{N\,m}$ le besoin calculé à partir du pas. Cette marge permet d’aborder les phénomènes négligés à la Q B.6.

### QB.6

> [!INDICATION]
> Listez les contacts pendant le déplacement et recherchez ce qui augmente le couple lors d’un démarrage ou d’un coincement.

#### Solution

Le calcul retient la seule composante axiale du poids des déchets. Les **frottements entre la vis et le fond de l’auge**, ainsi qu’entre les sacs et l’auge, augmentent le couple résistant. L’inertie des pièces et de la charge au démarrage, le tassement ou le coincement de sacs peuvent également accroître le couple demandé. Ces effets justifient de choisir un motoréducteur avec une réserve de couple.

## Bilan

Les méthodes suivantes s’appliquent à d’autres études de validation de systèmes.

- **Q1.1 à Q1.4.** Reconstituer une masse totale, calculer les parts et sommer les impacts de phases avec leur signe.
- **Q2.1 à Q2.4 et B.3.** Convertir un diamètre avant de calculer un volume, interpréter un débit, puis convertir une fréquence de rotation en vitesse d’avance.
- **Q3.2 à Q3.9.** Distinguer adresse et donnée, placer les bits d’encadrement sur le chronogramme, remettre les bits dans l’ordre des poids et contrôler la parité.
- **Q4.1 à Q4.4.** Multiplier les rendements, utiliser les kWh effectivement livrés par l’installation et séparer le temps de retour de l’effet environnemental en fonctionnement.
- **Q A.1 à Q B.6.** Choisir la référence d’un mouvement, schématiser les liaisons, comparer contrainte et déplacement à leurs limites respectives, puis projeter le poids et en déduire le couple à l’arbre.

Pour vous entraîner à la lecture graphique, reprenez le DT3 et le DRS2 sans les valeurs du corrigé. Faites ensuite le calcul nominal d’avance avec le pas du DTS9 et indiquez la provenance de chacune des deux vitesses.
