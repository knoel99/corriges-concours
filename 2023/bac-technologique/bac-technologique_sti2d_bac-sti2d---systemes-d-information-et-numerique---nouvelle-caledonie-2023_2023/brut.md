# Bac technologique STI2D — Systèmes d’information et numérique — Nouvelle-Calédonie 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/bb85d76341d88cb2445094a87ad279ff9ddca38f#diff-ca3f4b272a3c894432ce22b0dac5232233931dc2b92aac4822cd91ceb32a242a) |

## Présentation du sujet

L’épreuve de quatre heures porte sur le centre de tri multiflux de Morsbach. La partie commune (12 points) étudie la collecte, la cadence des convoyeurs, la communication avec les trappes et la production photovoltaïque. La partie spécifique SIN (8 points) porte sur le temps de tri, la reconnaissance optique et le signalement d’un blocage de trappe. Les deux parties sont indépendantes et se traitent sur des copies séparées.

## Partie commune (12 points)

## Partie 1 — La collecte multiflux simultanée présente-t-elle un intérêt environnemental ?

### Q1.1

#### Solution

Le DT2 indique 5 jours de collecte par semaine pendant 52 semaines. La masse annuelle est le produit de la masse moyenne journalière par le nombre de jours de collecte.

$$M_{\text{an}} = m_{\text{jour}}\,n_{\text{jours}}$$

Le DR1 complété donne les résultats suivants.

| Déchets collectés | Détail du calcul | Taux | Masse (t/an) |
| --- | ---: | ---: | ---: |
| Total | $760 \times 5 \times 52$ | 100 % | **197 600** |
| Verts | $197\,600 \times 0{,}26$ | 26 % | **51 376** |
| Recyclables | $197\,600 \times 0{,}34$ | 34 % | **67 184** |
| Résiduels | $197\,600 \times 0{,}40$ | 40 % | **79 040** |

### Q1.2

#### Solution

Le camion de collecte est alimenté en **biométhane**, fourni par l’usine de méthanisation d’après le diagramme de contexte.

### Q1.3

#### Solution

Dans le DT3, on lit les barres au-dessus de zéro pour le transport et au-dessous de zéro pour la production. Le total est la somme algébrique des deux phases. Le DR1 donne la valeur de production du multiflux.

| Collecte | Transport | Production | Total sur le cycle de vie |
| --- | ---: | ---: | ---: |
| Classique | Environ $1{,}94 \times 10^6$ | $0$ | Environ **$1{,}94 \times 10^6$** |
| Multiflux simultanée | Environ $0{,}42 \times 10^6$ | $-1{,}25 \times 10^6$ | Environ **$-0{,}83 \times 10^6$** |

Les valeurs sont exprimées en équivalents-jours d’un Européen moyen, pour les 50 ans de la simulation.

### Q1.4

#### Solution

Sur le transport, la collecte simultanée au biométhane ramène l’indicateur d’énergie non renouvelable d’environ 1,94 million à 0,42 million d’équivalents-jours. La phase de production apporte en outre un crédit de $1{,}25 \times 10^6$ équivalents-jours. **La collecte multiflux simultanée présente un intérêt environnemental sur l’indicateur étudié**, avec un bilan net négatif dans la simulation.

## Partie 2 — L’exigence de cadence du centre de tri multiflux est-elle vérifiée ?

### Q2.1

#### Solution

Le diamètre de 50 cm donne un rayon de 0,25 m.

$$V = \frac{4\pi R^3}{3}$$

$$\boxed{V \approx 0{,}06545\ \mathrm{m^3}}$$

### Q2.2

#### Solution

On majore de 25 % le nombre théorique de 1 384 sacs donné dans l’énoncé.

$$N_{\text{réel}} = 1{,}25\,N_{\text{théorique}}$$

$$N_{\text{réel}} = 1{,}25 \times 1\,384$$

La remorque contient ainsi **environ 1 730 sacs** selon cette estimation. Pour la suite, l’énoncé fixe la capacité de calcul à 1 800 sacs.

### Q2.3

#### Solution

La figure 2 donne une distance de 1,5 m entre deux sacs orange successifs. La vis doit les faire avancer de cette distance en 5 s.

$$v_{\min} = \frac{d}{\Delta t}$$

$$\boxed{v_{\min} = 0{,}30\ \mathrm{m\,s^{-1}}}$$

### Q2.4

#### Solution

Le motoréducteur de la figure 2 est le **NORD SK 9052.1 AZBH 132 LH/4 TF** (modèle 1 du DT5). Sa sortie tourne à $n=37\ \mathrm{tr\,min^{-1}}$ et la vis a un pas $p=0{,}510\ \mathrm{m}$.

$$v = \frac{n\,p}{60}$$

$$v = 0{,}3145\ \mathrm{m\,s^{-1}}$$

Cette vitesse dépasse les $0{,}30\ \mathrm{m\,s^{-1}}$ exigés. **Le modèle 1 est conforme en vitesse.** Le modèle 2 fournit $0{,}2295\ \mathrm{m\,s^{-1}}$, valeur inférieure au minimum requis.

## Partie 3 — La communication avec les chaînes de tri est-elle vérifiée ?

### Q3.1

#### Solution

Les sacs arrivent mélangés et leur couleur commande l’ouverture de la trappe correspondante (DT1, DT6). Une trappe restée ouverte ferait tomber un sac avant son aiguillage normal. **Fermer toutes les trappes à l’initialisation impose un état de départ connu et évite un aiguillage prématuré.**

### Q3.2

#### Solution

D’après le DT6, l’adresse de diffusion à toutes les chaînes est **`00` en hexadécimal**. On inscrit `$00` dans le champ « adresse » du DR2. Les champs « fonction » et « donnée » portent respectivement `$10` et `$15`, cette dernière valeur commandant la fermeture de toutes les trappes.

### Q3.3

#### Solution

| Champ demandé sur le DR2 | Réponse |
| --- | --- |
| Chaîne concernée | **N° 3**, d’adresse `$30` |
| Trappe associée | **Sacs orange** (bloc 3.1 du DT6) |
| Sens de manœuvre | **Ouverture**, d’après la donnée `$01` |
| Objectif de tri atteint | **Oui**, la trappe ouverte correspond au sac orange reconnu |

### Q3.4

#### Solution

L’octet utile comporte 8 bits. Le format RTU utilisé ajoute un bit de start, un bit de parité et un bit de stop.

$$N_{\text{bits}} = 1 + 8 + 1 + 1$$

Il faut **11 bits** au total. Sur le DR3, entourer les huit cases juste après le start et avant la parité, du bit 0 au bit 7 dans l’ordre de transmission.

### Q3.5

#### Solution

Le DR3 donne **104,16 µs par bit**. La vitesse de transmission vaut l’inverse de cette durée.

$$D = \frac{1}{T_b}$$

$$D \approx 9\,600{,}6\ \mathrm{bit\,s^{-1}}$$

Compte tenu de la précision de la durée lue, **le débit est conforme aux 9 600 bauds** configurés, puisque chaque symbole transporte ici un bit.

### Q3.6

#### Solution

On compte la durée des 11 bits nécessaires à l’émission d’un octet.

$$T_{\text{octet}} = 11\,T_b$$

$$T_{\text{octet}} = 1\,145{,}76\ \mathrm{\mu s}$$

Le temps d’émission vaut **environ 1,146 ms**.

### Q3.7

#### Solution

Les huit bits utiles lus de gauche à droite sont `1 0 0 0 1 0 0 0`. Ils contiennent deux bits à 1. Pour conserver un nombre pair de bits à 1, **le bit de parité vaut 0**. Sur le DR3, prolonger le niveau bas pendant la case « parité », puis remonter au niveau haut pour le stop.

### Q3.8

#### Solution

Le bit 0 est transmis en premier. On reporte la donnée dans le DR3 en plaçant le bit 7 à gauche.

| Bit 7 | Bit 6 | Bit 5 | Bit 4 | Bit 3 | Bit 2 | Bit 1 | Bit 0 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |

Les deux groupes `0001` et `0001` donnent chacun le chiffre hexadécimal 1. L’octet est **`00010001` en binaire, soit `$11` en hexadécimal**.

### Q3.9

#### Solution

Le DT6 associe `$11` à la **fermeture de la trappe orange**, alors que `$01` l’ouvrirait. Pour l’arrivée d’un sac bleu en chaîne n° 3, cette commande maintient fermé l’accès au bac orange. L’ouverture de la trappe bleue correspond à une commande distincte, de donnée `$03`.

Le message étudié est cohérent avec l’objectif de tri et son octet satisfait le contrôle de parité paire. Ce contrôle détecte notamment une erreur sur un bit. Deux inversions de bits peuvent conserver une parité paire.

## Partie 4 — Les intérêts économiques et environnementaux des panneaux photovoltaïques sont-ils justifiés ?

### Q4.1

#### Solution

| Emplacement sur le DR4 | Complément |
| --- | --- |
| Flèche d’entrée | **Énergie solaire rayonnante** |
| Premier bloc, panneaux photovoltaïques standard | Conversion de l’énergie solaire en énergie électrique continue (DC), rendement **15 %** (DT7) |
| Second bloc, **onduleur** | Conversion de l’énergie électrique du continu (DC) vers l’alternatif (AC), rendement **96 %** (DR4) |
| Sortie vers le réseau Enedis | Le compteur mesure en kWh l’énergie alternative injectée pour facturer sa revente. |

Les deux convertisseurs étant en série, leurs rendements se multiplient.

$$\eta_{\text{global}} = \eta_{\text{panneaux}}\,\eta_{\text{onduleur}}$$

$$\boxed{\eta_{\text{global}} = 14{,}4\ \%}$$

### Q4.2

#### Solution

Le tableau DT8 donne, à la ligne « Annual » de la colonne « AC Energy », **48 575 kWh/an** injectés et revendus dans le modèle de l’énoncé. Pour un tarif $p$ de 0,19 €/kWh, la recette annuelle est

$$G_{\text{an}} = E_{\text{an}}\,p$$

$$\boxed{G_{\text{an}} = 9\,229{,}25\ \text{euros/an}}$$

Le retour simple sur l’investissement initial $C_0$ de 150 000 € vaut

$$t_{\text{retour}} = \frac{C_0}{G_{\text{an}}}$$

$$\boxed{t_{\text{retour}} \approx 16{,}3\ \mathrm{ans}}$$

### Q4.3

#### Solution

Avec un facteur d’émission $e$ de 80 g de CO₂ par kWh, la masse évitée annuellement s’obtient par le produit de l’énergie produite et du facteur d’émission.

$$m_{\mathrm{CO_2}} = E_{\text{an}}\,e$$

$$m_{\mathrm{CO_2}} = 3\,886\,000\ \mathrm{g/an}$$

Cela représente **environ 3,9 tonnes de CO₂ évitées par an** selon l’hypothèse de l’énoncé.

### Q4.4

#### Solution

La toiture produit une énergie renouvelable dont la revente rapporte environ **9 229 € par an**. À production et tarif constants, l’investissement est couvert au bout d’environ **16,3 ans**, dans un calcul hors frais. La production solaire évite environ **3,9 t de CO₂ par an** par substitution à la production électrique de référence. Ce calcul porte sur la phase de production d’électricité.

## Partie spécifique — Systèmes d’information et numérique (8 points)

## Partie A — Quel est le temps mis pour trier un sac ?

### QA.1

#### Solution

Chemin à tracer en vert sur le DRS1, du début à la fin.

```text
Début → présence sac → prise de vue → traitement image
      → sac vert reconnu → ouverture trappe vert → fin
```

On compte deux décisions de 0,1 ms, une prise de vue de 20 ms, un traitement d’image de 30 ms et une ouverture de 600 ms.

$$t_{\min} = t_{\text{présence}} + t_{\text{photo}} + t_{\text{image}} + t_{\text{test vert}} + t_{\text{trappe}}$$

$$\boxed{t_{\min} = 650{,}2\ \mathrm{ms}}$$

### QA.2

#### Solution

Le test de présence est effectué une fois. Pour chacune des dix prises de vue, le système prend la photo, traite l’image et passe par quatre décisions de 0,1 ms (vert, orange, bleu, dixième prise de vue). La branche « non » ramène à la prise de vue pour les neuf premiers essais. Au dixième essai, la branche « oui » commande l’ouverture de la trappe des sacs non reconnus en 600 ms. Cette trappe renvoie le sac en début de tri.

$$t_{\max} = t_{\text{présence}} + 10\bigl(t_{\text{photo}} + t_{\text{image}} + 4\,t_{\text{décision}}\bigr) + t_{\text{trappe}}$$

$$t_{\max} = \bigl(0{,}1 + 10(20 + 30 + 4 \times 0{,}1) + 600\bigr)\ \mathrm{ms}$$

$$\boxed{t_{\max} = 1\,104{,}1\ \mathrm{ms}}$$

### QA.3

#### Solution

Le DTS1 impose un tri en moins de 1,5 s. Le cas le plus long, après détection du sac, reste dans ce délai.

$$1\,104{,}1\ \mathrm{ms} < 1\,500\ \mathrm{ms}$$

**L’exigence « Trier les sacs » est satisfaite** avec une marge de 395,9 ms.

## Partie B — Comment reconnaitre la couleur d’un sac ?

### QB.1

#### Solution

Le DRS1 donne une durée de **20 ms** par prise de vue. Le nombre de photographies par seconde est l’inverse de cette durée exprimée en secondes.

$$f_{\text{photo}} = \frac{1}{t_{\text{photo}}}$$

$$\boxed{f_{\text{photo}} = 50\ \mathrm{images\,s^{-1}}}$$

La cadence de prise de vue est conforme aux **50 images par seconde** exigées par le DTS1.

### QB.2

#### Solution

| Critère du DTS1 | Caméra LXG-20CP (DTS2) | Vérification |
| --- | --- | --- |
| Cadence de 50 images par seconde | 50 images par seconde | Conforme |
| Reconnaissance couleur de type Raw Bayer | Raw Bayer | Conforme |
| Format de 2 048 × 1 048 pixels | 2 048 × 1 088 pixels | Écart de 40 lignes |

La **LXG-20CP** est le seul modèle qui réunit le type de reconnaissance couleur et la cadence demandés. La LXG-20C est limitée à 26 images par seconde, et les deux autres caméras sont monochromes. **Au format exact écrit dans le DTS1, aucune caméra du tableau ne satisfait les trois critères.** La LXG-20CP conviendrait si un format de 2 048 × 1 088 pixels était accepté ou si un recadrage au format exigé était possible.

### QB.3

#### Solution

En base 16, le chiffre de gauche est pondéré par 16. Les chiffres A, B, D et E valent respectivement 10, 11, 13 et 14.

$$R = 1 \times 16 + 10$$

$$V = 11 \times 16 + 14$$

$$B = 2 \times 16 + 13$$

Le triplet décimal **(26, 190, 45)** est dominé par la composante **verte**.

### QB.4

#### Solution

Le DTS1 impose une composante verte comprise entre 80 et 200. Les composantes rouge et bleue doivent chacune rester sous 30 % de la composante verte. Pour l’image étudiée, ce seuil vaut

$$0{,}30\,V = 57$$

| Composante moyenne | Niveau relevé | Vérification |
| --- | ---: | --- |
| Rouge | 26 | Inférieur à 57 |
| Vert | 190 | Compris entre 80 et 200 |
| Bleu | 45 | Inférieur à 57 |

**Le triplet RVB moyen satisfait les trois critères de la nuance verte.**

### QB.5

#### Solution

**Le temps de tri est conforme** et le triplet moyen de l’image est compatible avec la couleur verte. L’exigence de reconnaissance fixe un effectif minimal de pixels classés dans la même couleur autorisée.

$$N_{\min} = 0{,}80\,N_{\text{pixels}}$$

Sur 182 000 pixels, **il faut au moins 145 600 pixels classés dans cette couleur**. La moyenne RVB laisse cet effectif indéterminé. Il faut le comptage par couleur pour valider la détection de ce sac.

## Partie C — Comment générer l’alarme d’une trappe bloquée ?

### QC.1

#### Solution

Les tensions de mesure et de référence sont analogiques. Les états de position, de dépassement de seuil et d’alarme sont binaires.

| Information du DRS3 | To | Tf | Vref | Vim | Imax | Alarme |
| --- | --- | --- | --- | --- | --- | --- |
| Nature | Logique | Logique | Analogique | Analogique | Logique | Logique |

### QC.2

#### Solution

Reporter sur le DRS2 les sens suivants.

| Information | Origine | Destination |
| --- | --- | --- |
| To, trappe ouverte | Capteur de position ouverte | Traitement |
| Tf, trappe fermée | Capteur de position fermée | Traitement |
| Vim, tension image du courant moteur | Mesure du courant moteur | Détection courant |
| Vref, tension de seuil | Référence courant | Détection courant |
| Imax, courant moteur maximal dépassé | Détection courant | Traitement |
| Alarme, défaut trappe | Traitement | Sortie d’alarme |

### QC.3

#### Solution

Le curseur du potentiomètre délivre 0 V en butée côté masse. À l’autre butée, la tension maximale vaut celle aux bornes de $P$. Pour imposer une limite de 3 V, on isole $R_d$ dans la relation du diviseur.

$$R_d = P\left(\frac{V_{\mathrm{cc}}}{V_{\text{ref,max}}} - 1\right)$$

$$R_d = 33\ \mathrm{k\Omega}\left(\frac{5}{3} - 1\right)$$

$$\boxed{R_d = 22\ \mathrm{k\Omega}}$$

### QC.4

#### Solution

Le DRS4 se complète en activant Imax uniquement au-dessus du seuil.

| Comparaison | Imax |
| --- | ---: |
| $V_{\mathrm{im}} \le V_{\mathrm{ref}}$ | **0** |
| $V_{\mathrm{im}} > V_{\mathrm{ref}}$ | **1** |

### QC.5

#### Solution

L’équation donnée sur la page 23 du sujet porte une négation sur $T_o$ et sur $T_f$ séparément.

$$D = \bigl(\overline{T_o} + \overline{T_f}\bigr)\cdot I_{\max}$$

Le terme entre parenthèses vaut 1 pour les trois couples de positions du DRS5. La colonne à compléter est donc celle-ci.

| To | Tf | Imax | Défaut trappe |
| ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | **0** |
| 0 | 0 | 1 | **1** |
| 0 | 1 | 0 | **0** |
| 0 | 1 | 1 | **1** |
| 1 | 0 | 0 | **0** |
| 1 | 0 | 1 | **1** |

### QC.6

#### Solution

Une trappe bloquée entre ses deux positions extrêmes donne To et Tf à 0. Si le courant moteur dépasse le seuil, Imax passe à 1 et le bloc « Traitement » active la sortie « Alarme ». **Le système peut donc signaler à l’opérateur un blocage qui provoque un dépassement du seuil de courant.**

## Bilan

Le biométhane et la collecte simultanée réduisent l’impact en énergie non renouvelable dans le scénario du DT3. La vis entraînée par le modèle 1 respecte la vitesse minimale. La trame étudiée commande la fermeture de la trappe orange, et la revente photovoltaïque couvre l’investissement en environ 16,3 ans dans le modèle retenu.

Le délai de tri maximal de 1 104,1 ms respecte l’exigence de 1,5 s. Les valeurs RVB moyennes sont compatibles avec le vert. La validation complète de la reconnaissance demande un comptage des pixels et la vérification du format d’image. Un blocage qui entraîne une surintensité déclenche l’alarme selon la logique du sujet.
