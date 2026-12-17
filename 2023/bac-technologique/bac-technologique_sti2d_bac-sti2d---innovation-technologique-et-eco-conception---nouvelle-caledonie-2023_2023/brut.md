# Bac technologique STI2D — Innovation technologique et éco-conception — Nouvelle-Calédonie 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a4047a04cf9fdfd1deff57feed76f998c0ed9885#diff-a89e09232a9447cecd7c0ba94bff4cdfbf30933caa1101c49907dcba1e0962d3) |

## Présentation du sujet

L’épreuve de 4 h porte sur le centre de tri multiflux de Morsbach. La partie commune (12 points) étudie la collecte, la cadence, l’aiguillage des sacs et la production photovoltaïque. La partie spécifique Innovation technologique et éco-conception (8 points) vérifie la conception de l’auge et le dimensionnement de l’entraînement à vis d’Archimède. Les deux parties sont indépendantes. Le sujet prévoit 2 h 30 pour la première et 1 h 30 pour la seconde.

## Partie commune

Les sacs verts alimentent la méthanisation, les sacs orange rejoignent la filière de recyclage et les sacs bleus vont au traitement des résiduels.

## Partie 1 — La collecte multiflux simultanée présente-t-elle un intérêt environnemental ?

### Q1.1

#### Solution

Le nombre de jours de collecte vaut $5\times52$, soit 260 par an. La masse annuelle se calcule en multipliant la masse moyenne collectée par jour par ce nombre. Chaque masse par type s’obtient en appliquant sa proportion à la masse totale.

| Désignation | Détail du calcul | Taux | Masse en tonnes par an |
| --- | --- | ---: | ---: |
| Tous déchets | $760\times5\times52$ | 100 % | **197 600** |
| Biodéchets, sacs verts | $197\,600\times0{,}26$ | 26 % | **51 376** |
| Recyclables, sacs orange | $197\,600\times0{,}34$ | 34 % | **67 184** |
| Résiduels, sacs bleus | $197\,600\times0{,}40$ | 40 % | **79 040** |

### Q1.2

#### Solution

La figure 1 indique que l’usine de méthanisation fournit au camion le **biométhane** utilisé comme carburant.

### Q1.3

#### Solution

Le DT3 donne les contributions sur 50 ans, en équivalents-jours d’un Européen moyen. Pour remplir la dernière colonne du DR1, on additionne les contributions en conservant leur signe.

$$B_{\mathrm{cycle}}=B_{\mathrm{transport}}+B_{\mathrm{production}}$$

| Collecte | Transport | Production | Total sur le cycle de vie |
| --- | ---: | ---: | ---: |
| Classique | $\approx 1{,}94\times10^6$ | $0$ | $\approx 1{,}94\times10^6$ |
| Multiflux simultanée | $\approx 0{,}42\times10^6$ | $-1{,}25\times10^6$ | $\approx -0{,}83\times10^6$ |

Les deux contributions de transport sont des lectures approchées du graphe. La valeur de production du multiflux est donnée dans le DR1.

### Q1.4

#### Solution

**La collecte multiflux simultanée est favorable pour l’indicateur étudié.** Une tournée hebdomadaire rassemble les trois types de sacs et les camions utilisent du biométhane. La consommation d’énergie non renouvelable du transport baisse d’environ 78 % dans la simulation. La valorisation des biodéchets en biométhane apporte un crédit de production supérieur à la consommation de transport du scénario multiflux. Le bilan sur les phases étudiées est donc négatif pour cet indicateur.

## Partie 2 — L’exigence de cadence du centre de tri multiflux est-elle vérifiée ?

### Q2.1

#### Solution

Le rayon vaut la moitié du diamètre, soit $R=0{,}25\,\mathrm{m}$. Le volume du sac assimilé à une sphère est donné par la relation suivante.

$$V_{\mathrm{sac}}=\frac{4\pi R^3}{3}$$

$$\boxed{V_{\mathrm{sac}}\approx 0{,}06545\,\mathrm{m^3}}$$

### Q2.2

#### Solution

L’énoncé retient 1 384 sacs dans la remorque de $90\,\mathrm{m^3}$. Une majoration de 25 % donne un facteur multiplicatif de 1,25.

$$N_{\text{estimé}}=1\,384\times1{,}25$$

$$\boxed{N_{\text{estimé}}=1\,730\ \text{sacs}}$$

L’énoncé fixe ensuite la capacité de calcul à **1 800 sacs par remorque** pour l’étude de cadence.

### Q2.3

#### Solution

La figure 2 donne une distance axiale de $1{,}5\,\mathrm{m}$ entre deux sacs orange consécutifs. À vitesse constante, cette distance doit être parcourue en cinq secondes au plus.

$$v_{\min}=\frac{d}{\Delta t}$$

$$\boxed{v_{\min}=0{,}30\,\mathrm{m\,s^{-1}}}$$

### Q2.4

#### Solution

Le motoréducteur représenté figure 2 est le modèle 1 du DT5. Avec un pas $p=0{,}510\,\mathrm{m}$ et une vitesse de sortie $N=37\,\mathrm{tr\,min^{-1}}$, la vitesse d’avance s’obtient à partir du déplacement d’un pas par tour.

$$v=\frac{pN}{60}$$

$$\boxed{v=0{,}3145\,\mathrm{m\,s^{-1}}}$$

Cette vitesse dépasse le minimum de $0{,}30\,\mathrm{m\,s^{-1}}$. Deux sacs orange espacés de $1{,}5\,\mathrm{m}$ passent ainsi à environ 4,77 s d’intervalle. **Le modèle 1 satisfait l’exigence de vitesse.** Le modèle 2 fournit $0{,}2295\,\mathrm{m\,s^{-1}}$, en dessous du seuil.

## Partie 3 — La communication avec les chaînes de tri est-elle vérifiée ?

### Q3.1

#### Solution

Chaque trappe ouverte laisse tomber les sacs sur le convoyeur de la destination associée. La commande commune de fermeture place les cinq chaînes dans un état initial connu. Les sacs peuvent alors avancer et seule l’ouverture commandée après reconnaissance de leur couleur provoque leur aiguillage. **La fermeture initiale évite une chute prématurée dans un mauvais bac.**

### Q3.2

#### Solution

Le DT6 attribue l’adresse de diffusion **`0x00`** au message destiné à toutes les chaînes. La trame du DR2 se complète ainsi.

| Début | Adresse | Fonction | Donnée | Contrôle | Fin |
| --- | --- | --- | --- | --- | --- |
| Start | **`0x00`** | `0x10` | `0x15` | XX | End |

La donnée `0x15` commande la fermeture de toutes les trappes.

### Q3.3

#### Solution

Dans le DT6, l’adresse `0x30` désigne la chaîne nº 3. Sur cette chaîne, la donnée `0x01` commande l’ouverture de la trappe des sacs orange (bloc 3.1).

| Rubrique du DR2 | Réponse |
| --- | --- |
| Nº de chaîne de tri concerné | **3** |
| Trappe associée | **Trappe des sacs orange** |
| Sens de manœuvre | **Ouverture** |
| Objectif de tri atteint | **Oui**, l’ordre dirige le sac orange vers sa filière. |

### Q3.4

#### Solution

Le caractère transmis comporte un bit de start, huit bits de données, un bit de parité et un bit de stop.

$$N_{\mathrm{bits}}=1+8+1+1$$

$$\boxed{N_{\mathrm{bits}}=11}$$

Sur le DR3, entourer les huit cases allant de $b_0$ à $b_7$, juste après le start et juste avant la parité. De gauche à droite, ce sont **1 0 0 0 1 0 0 0**. Le bus au repos est hors du caractère.

### Q3.5

#### Solution

Le DR3 cote un bit à $T_b=104{,}16\,\mathrm{\mu s}$. Le débit binaire est l’inverse de cette durée exprimée en secondes.

$$D=\frac{1}{T_b}$$

$$\boxed{D\approx 9\,600\,\mathrm{bit\,s^{-1}}}$$

**Le débit est conforme** aux 9 600 bauds configurés, avec un bit par symbole dans cette transmission.

### Q3.6

#### Solution

La transmission complète d’un octet en mode RTU inclut les bits d’encadrement et de contrôle. Avec la durée d’un bit relevée sur le DR3, on obtient la durée suivante, hors temps de repos entre trames.

$$T_{\mathrm{octet}}=11\,T_b$$

$$\boxed{T_{\mathrm{octet}}\approx 1{,}146\,\mathrm{ms}}$$

### Q3.7

#### Solution

Les huit bits de données contiennent deux bits à 1. Ce nombre est déjà pair. **Le bit de parité vaut 0.** Sur le DR3, prolonger le niveau bas pendant la case de parité, puis remonter au niveau 1 au début du bit de stop.

### Q3.8

#### Solution

La figure 4 donne l’ordre de transmission, du bit de poids faible $b_0$ au bit de poids fort $b_7$. Pour le DR3, on reporte les valeurs dans l’ordre des colonnes demandé.

| Bit | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Valeur binaire | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |

$$\boxed{(0001\,0001)_2=(11)_{16}}$$

### Q3.9

#### Solution

Le DT6 associe la donnée **`0x11` à la fermeture de la trappe orange**. Le passage du sac bleu devant cette trappe est donc possible sans chute dans le bac orange. L’ouverture de la trappe bleue relève d’un autre ordre, `0x03`.

Le contrôle de parité valide cet octet et détecte une inversion d’un seul bit. Une inversion d’un nombre pair de bits peut conserver la parité. **L’octet observé est cohérent avec l’aiguillage voulu et la parité contrôle une partie des erreurs de transmission.**

## Partie 4 — Les intérêts économiques et environnementaux des panneaux photovoltaïques sont-ils justifiés ?

### Q4.1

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

### Q4.2

#### Solution

La colonne « AC Energy » du DT8 donne **48 575 kWh par an**. La recette annuelle $G$ s’obtient en multipliant cette énergie par le tarif d’achat $t$ de 0,19 €/kWh.

$$G=E_{\mathrm{annuelle}}\,t$$

$$\boxed{G=9\,229{,}25\,\text{euros par an}}$$

En rapportant l’investissement initial $I_0$ de 150 000 € à la recette annuelle, on obtient le temps de retour simple.

$$T_{\mathrm{retour}}=\frac{I_0}{G}$$

$$\boxed{T_{\mathrm{retour}}\approx 16{,}3\,\mathrm{ans}}$$

### Q4.3

#### Solution

On calcule la masse de $\mathrm{CO_2}$ évitée en appliquant à l’énergie annuelle le facteur d’émission de référence $e_{\mathrm{CO_2}}$, soit $0{,}080\,\mathrm{kg}$ par kWh.

$$m_{\mathrm{CO_2}}=E_{\mathrm{annuelle}}\,e_{\mathrm{CO_2}}$$

$$\boxed{m_{\mathrm{CO_2}}=3\,886\,\text{kg par an}}$$

Cela représente environ **3,9 tonnes de $\mathrm{CO_2}$ évitées par an** selon l’hypothèse de substitution de l’énoncé.

### Q4.4

#### Solution

- **Économie.** À production et tarif constants, les recettes estimées compensent l’investissement initial au bout d’environ 16,3 ans. L’opération présente donc un intérêt économique si l’installation fonctionne au-delà de cette durée dans les conditions du calcul.
- **Environnement.** L’installation exploite une toiture et produit une électricité renouvelable. La substitution à la production électrique de référence évite environ 3,9 t de $\mathrm{CO_2}$ par an en fonctionnement.

## Partie spécifique — Innovation technologique et éco-conception

La vis d’Archimède est entraînée à une extrémité. La seconde reste libre et la vis frotte sur le fond de l’auge.

## Partie A — La forme de la structure de l’auge est-elle validée au regard du matériau choisi et des contraintes mécaniques ?

### QA.1

#### Solution

| Mouvement relatif dans le modèle du DRS1 | Case à cocher |
| --- | --- |
| Vis d’Archimède par rapport à l’auge | **Rotation** autour de l’axe $x$. |
| Vis d’Archimède par rapport aux sacs | **Hélicoïdal** autour et le long de $x$. |
| Sacs par rapport à l’auge | **Translation** le long de $x$. |

La surface de poussée de la vis forme une **spirale hélicoïdale**. Sa rotation fait avancer les sacs dans l’auge suivant l’axe de la vis.

### QA.2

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

Les deux traits verticaux de part et d’autre du carter indiquent que la translation axiale de l’arbre est bloquée. L’autre extrémité de la vis est libre.

### QA.3

#### Solution

**Un acier inoxydable est un choix justifié pour une auge exposée aux déchets humides.** Il résiste à la corrosion et certaines nuances d’inox dépassent 500 HV d’après le DTS1, ce qui favorise la résistance à l’usure. Sa masse volumique est du même ordre que celle des autres aciers, autour de $7{,}8\times10^3\,\mathrm{kg\,m^{-3}}$. Son coût d’environ 5 €/kg d’après le DTS2 reste inférieur à celui des superalliages à base de nickel.

Pour les trois seuls critères portés sur les diagrammes, l’acier faiblement allié offre une dureté élevée pour un prix nettement plus faible et une masse volumique voisine. Son emploi demanderait de justifier en plus la tenue à la corrosion. La nuance exacte dépend des exigences d’usage.

### QA.4

#### Solution

Le DTS3 fournit la limite d’élasticité du matériau et le maximum de contrainte équivalente de von Mises sur l’auge.

$$\boxed{R_e=1{,}724\times10^8\,\mathrm{N\,m^{-2}}}$$

$$\boxed{\sigma_{\max}=2{,}083\times10^7\,\mathrm{N\,m^{-2}}}$$

Le maximum de déplacement se lit sur l’échelle du DTS4.

$$\boxed{u_{\max}\approx 0{,}657\,\mathrm{mm}}$$

La contrainte maximale est inférieure à la limite d’élasticité. Le déplacement reste inférieur aux 2 mm autorisés. **La conception de l’auge est validée pour le chargement simulé.**

## Partie B — Le choix des motoréducteurs d’entraînement de la spirale est-il validé ?

### QB.1

#### Solution

Le cylindre de remplissage du DTS7 a un diamètre $d=0{,}60\,\mathrm{m}$ et une longueur $\ell=8\,\mathrm{m}$. On calcule son volume, puis on utilise la masse volumique des déchets $\rho=2\,000\,\mathrm{kg\,m^{-3}}$.

$$V=\frac{\pi d^2\ell}{4}$$

$$V\approx 2{,}262\,\mathrm{m^3}$$

$$m_{\text{déchets}}=\rho V$$

$$m_{\text{déchets}}\approx 4{,}52\times10^3\,\mathrm{kg}$$

On en déduit la norme du poids avec $g=9{,}81\,\mathrm{m\,s^{-2}}$.

$$P_{\text{déchets}}=m_{\text{déchets}}g$$

$$\boxed{P_{\text{déchets}}\approx 44{,}4\,\mathrm{kN}}$$

### QB.2

#### Solution

La composante du poids parallèle à la vis est dirigée vers le bas de l’auge. Pour une pente de $30^\circ$, sa norme est la moitié de celle du poids.

$$F_{\mathrm{axiale}}=P_{\text{déchets}}\sin\alpha$$

$$\boxed{F_{\mathrm{axiale}}\approx 22{,}2\,\mathrm{kN}}$$

### QB.3

#### Solution

Le modèle 1 entraîne directement la vis à sa vitesse de sortie nominale donnée par le DTS9, soit $N=37\,\mathrm{tr\,min^{-1}}$.

$$\omega=\frac{2\pi N}{60}$$

$$\boxed{\omega\approx 3{,}87\,\mathrm{rad\,s^{-1}}}$$

Sur le DRS2, l’intersection de la verticale d’abscisse 3,87 avec la droite se situe sous la graduation $0{,}30\,\mathrm{m\,s^{-1}}$. On reporte en colonne A du DRS3 la vitesse d’avance lue, que le DTS6 associe à la translation des sacs.

$$\boxed{v_{\mathrm{lue}}\approx 0{,}29\,\mathrm{m\,s^{-1}}}$$

Le calcul avec le pas nominal de $0{,}510\,\mathrm{m}$ et la relation $v=p\omega/(2\pi)$ donne $0{,}3145\,\mathrm{m\,s^{-1}}$. Le graphe donne donc une estimation inférieure à la valeur nominale.

### QB.4

#### Solution

Le DTS6 donne $C=|\lambda|\,F_{\mathrm{axiale}}$ en valeur absolue. On utilise la force axiale calculée en Q B.2 et on déduit des deux vitesses de la Q B.3 le facteur $|\lambda|=v_{\mathrm{lue}}/\omega$.

$$C=F_{\mathrm{axiale}}\,\frac{v_{\mathrm{lue}}}{\omega}$$

$$\boxed{C\approx 1{,}66\times10^3\,\mathrm{N\,m}}$$

On reporte ce couple dans le DRS3 avec la vitesse lue sur le DRS2. Avec le pas nominal du DTS9, le facteur de transformation vaut $p/(2\pi)$. On obtient alors un couple nécessaire légèrement supérieur.

$$C_p=F_{\mathrm{axiale}}\,\frac{p}{2\pi}\approx 1\,801\,\mathrm{N\,m}$$

### QB.5

#### Solution

| Grandeur | A — Valeur lue ou calculée | B | C — Valeur constructeur (modèle 1) | D — Conforme ? |
| --- | ---: | :---: | ---: | --- |
| Vitesse d’avance | $\approx 0{,}29\,\mathrm{m\,s^{-1}}$ (DRS2) | $<$ | $0{,}3145\,\mathrm{m\,s^{-1}}$ | **Oui** au pas nominal du DTS9. |
| Couple sur la vis | $\approx 1\,660\,\mathrm{N\,m}$ (d’après le DRS2) | $<$ | $2\,407\,\mathrm{N\,m}$ | **Oui**, le couple disponible dépasse les deux estimations. |

**Le modèle 1 convient d’après les caractéristiques nominales du DTS9.** Le calcul au pas de $0{,}510\,\mathrm{m}$ retrouve la vitesse du constructeur. À la même vitesse de rotation, la droite du DRS2 donne une avance plus lente. Seule la valeur nominale dépasse le minimum calculé en Q2.3 et permet donc de valider la cadence.

$$0{,}29\,\mathrm{m\,s^{-1}} < 0{,}30\,\mathrm{m\,s^{-1}} < 0{,}3145\,\mathrm{m\,s^{-1}}$$

### QB.6

#### Solution

Le calcul retient la seule composante axiale du poids des déchets. Les **frottements entre la vis et le fond de l’auge**, ainsi qu’entre les sacs et l’auge, augmentent le couple résistant. L’inertie des pièces et de la charge au démarrage, le tassement ou le coincement de sacs peuvent également accroître le couple demandé. Ces effets justifient de choisir un motoréducteur avec une réserve de couple.

## Bilan

Le tri multiflux réduit la consommation d’énergie non renouvelable dans le scénario étudié. Le débit par ligne est compatible avec la vitesse nominale du modèle 1. Les commandes d’aiguillage examinées adressent correctement la chaîne et la trappe concernées, et la parité paire valide l’octet lu. L’installation photovoltaïque présente un temps de retour simple d’environ 16,3 ans. L’auge satisfait les deux critères mécaniques du cas simulé et le couple nominal du motoréducteur couvre le besoin calculé.
