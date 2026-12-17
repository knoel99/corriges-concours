# Bac technologique STI2D — Corrigé — Bac STI2D 2I2D ITEC 2025 - Station de traitement des eaux usées 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/69dae2e6f6b7281e6a8c72c73a7b3eca96ba2e6e#diff-59148039c6c07dc06e904bf4822efbe52efbec37cd7943ce7549e2ddff64e9b1) |

## Présentation du sujet

La station de traitement des eaux usées (STEU) de la Feyssine reçoit une partie des effluents de la métropole de Lyon. À l’entrée, une grille retient les gros déchets. Plus loin, le traitement produit des boues dont la station peut tirer de l’énergie. L’épreuve du 10 septembre 2025 relie ces deux étapes à des choix de conception.

- **Partie commune, 2 h 30 et 12 points.** Les 19 questions portent sur l’implantation et le procédé de traitement, le bilan carbone, la surveillance des agents, la centrifugation et les appuis d’une torchère.
- **Partie ITEC, 1 h 30 et 8 points.** Les 15 questions concernent le matériau de la poche de raclage, le levage, le basculement et le contact avec la grille.

**Organisation des 4 heures.** Les deux parties sont indépendantes et se traitent sur des copies séparées. Les documents-réponses DR1 à DR3 et DRS1 à DRS2 sont à rendre, même vierges. La calculatrice est autorisée en mode examen actif ou sans mémoire, de type collège.

Les calculs de Q2.2, Q3.1, Q4.2 et QB.1 sont de bons points de départ. La difficulté tient aux changements de données entre deux questions. Souligner les valeurs imposées pour la suite et réserver du temps à la construction de QC.1.

## Partie commune — Analyse des performances de la station de traitement des eaux usées de la Feyssine avec unité de méthanisation

Les huit documents techniques (DT) donnent les éléments à exploiter sur les trois documents-réponses (DR) et sur la copie.

## Partie 1 — Comment la station de la Feyssine permet de répondre aux besoins de la métropole ?

**Rappel de cours.** La demande biochimique en oxygène sur cinq jours, ou DBO₅, mesure la quantité d’oxygène consommée pour dégrader biologiquement la matière organique dans des conditions données. Une station possède une charge nominale, c’est-à-dire la charge de pollution pour laquelle elle est dimensionnée. L’équivalent-habitant (EH) est une unité de charge polluante.

### Q1.1
> [!INDICATION]
> Repérer sur le DT1 ce qui varie d’une année à l’autre et ce qui représente la capacité de traitement de Saint-Fons.

> [!INDICATION]
> Examiner séparément les années avant et après la mise en service de la Feyssine, puis tenir compte de l’évolution de la population.

#### Solution

Les barres du DT1 représentent la charge entrante. Le trait horizontal donne la charge nominale. Les cinq barres de 2006 à 2010 dépassent ce trait. **La station de Saint-Fons était donc saturée en DBO₅ avant 2011.**

Dans la métropole, la population passe de 1 070 000 à 1 170 000 habitants entre 2011 et 2021. Il fallait déjà traiter la surcharge existante et pouvoir accueillir les effluents de 100 000 habitants supplémentaires. La nouvelle station devait délester Saint-Fons pour maintenir la conformité des rejets. Dès 2011, la charge à Saint-Fons repasse sous la charge nominale et y reste jusqu’en 2013, dernière année représentée.

> [!METHODE]
> Pour établir une saturation sur un graphique, comparer la grandeur mesurée à la limite sur la période demandée. Une hausse entre deux dates ne suffit pas à prouver un dépassement.

### Q1.2
> [!INDICATION]
> Lire les quatre exigences placées autour du bloc central du DT2. Associer à chacune un élément de la légende ou une indication du plan DT3.

#### Solution

Sur le DT3, le rectangle noir représente la station et le tracé discontinu le collecteur.

D’après le plan DT3, **le site satisfait aux quatre exigences d’implantation du DT2.**

- **Accès.** Le boulevard périphérique à deux fois deux voies permet l’accès des semi-remorques.
- **Milieu récepteur.** Le Rhône borde le terrain et peut recevoir les eaux traitées.
- **Collecte.** Le collecteur d’égout passe à proximité du site, ce qui facilite le raccordement. Une implantation en point bas favorise l’écoulement gravitaire.
- **Environnement direct.** La station se trouve entre les parcs de la Feyssine et de Crépieux-Charmilles, à l’écart des habitations. Cela limite les nuisances pour les riverains.

### Q1.3
> [!INDICATION]
> Repérer la colonne de chaque case vide du DR1. Les trois cases concernent trois procédés différents.

> [!INDICATION]
> Dans le DT4, lire ce qui figure au dénominateur de chaque unité. Cela permet de choisir entre la capacité en EH et la masse de pollution éliminée.

#### Solution

Les coefficients de surface et de coût du DT4 s’appliquent aux 300 000 équivalents-habitants de la station, notés $N$. Le coefficient d’énergie s’applique à la masse $M$ de pollution éliminée, soit 17 100 kg de DBO₅.

$$
\begin{aligned}
S_{\text{roseaux}} &= s_{\text{roseaux}}N \\
&= 10\times 300\,000\ \mathrm{m^2} \\
&= \boxed{3\,000\,000\ \mathrm{m^2}}.
\end{aligned}
$$

Cette surface représente 300 ha.

$$
\begin{aligned}
E_{\text{boues activées}} &= e_{\text{boues activées}}M \\
&= 3{,}2\times 17\,100\ \mathrm{kWh} \\
&= \boxed{54\,720\ \mathrm{kWh}}.
\end{aligned}
$$

$$
\begin{aligned}
I_{\text{biofiltre}} &= c_{\text{biofiltre}}N \\
&= 2\,142\times 300\,000\ \text{euros} \\
&= \boxed{642\,600\,000\ \text{euros}}.
\end{aligned}
$$

**DR1 complété**

```text
Procédé         Surface (m²)  Énergie (kWh)  Coût (M€)
--------------  ------------  -------------  ---------
Roseaux            3 000 000          8 550        540
Boues activées       318 000         54 720       68,4
Biofiltre             75 000         76 950      642,6
```

> [!PIEGE]
> Pour passer des euros aux millions d’euros, diviser par un million. Pour passer des mètres carrés aux hectares, diviser par dix mille.

### Q1.4
> [!INDICATION]
> Commencer par la contrainte de surface. Comparer ensuite l’énergie et l’investissement des seules solutions qui tiennent sur le terrain.

#### Solution

Les 400 000 m² disponibles représentent 40 ha. Les roseaux demanderaient 300 ha. Les boues activées demandent 31,8 ha et le biofiltre 7,5 ha. Ces deux derniers procédés sont réalisables sur le site.

La différence de consommation pour la même masse de DBO₅ éliminée vaut

$$
\begin{aligned}
\Delta E &= E_{\text{biofiltre}}-E_{\text{boues activées}} \\
&= (76\,950-54\,720)\ \mathrm{kWh} \\
&= 22\,230\ \mathrm{kWh}.
\end{aligned}
$$

**Les boues activées à aération prolongée constituent le meilleur choix parmi les trois procédés étudiés.** Elles tiennent sur le terrain et consomment moins que le biofiltre. Leur investissement est également moins élevé, 68,4 M€ contre 642,6 M€.

## Partie 2 — Comment la digestion des boues permet d’améliorer les performances d’une STEU dans une démarche de développement durable ?

**Rappel de cours.** La digestion décompose une partie de la matière organique et produit du biogaz. La siccité est la part de matière sèche dans la masse totale des boues. Le bilan carbone tient compte des consommations, du transport et des valorisations possibles.

### Q2.1
> [!INDICATION]
> Dans chaque schéma du DT5, suivre uniquement les traits qui représentent de l’énergie. Observer le sens des flèches à la frontière de la STEU.

#### Solution

Les traits pleins du DT5 représentent l’énergie et les pointillés les flux de matière. Les boues sortantes comptent ici comme matière, même si elles peuvent ensuite servir de combustible.

- **Type 1, sans digestion.** La station reçoit de l’énergie électrique. Le schéma ne représente aucun flux énergétique sortant.
- **Type 2, avec digestion.** La station reçoit de l’énergie électrique et l’énergie chimique du gaz naturel fourni par GRDF. Elle livre au réseau l’énergie chimique du méthane issu du biogaz. En cas de surpression, la torchère dissipe une partie de l’énergie sous forme de chaleur.

La part de biogaz qui chauffe le digesteur circule à l’intérieur de la station.

> [!METHODE]
> Pour compter les échanges avec l’extérieur, suivre le contour du système. Une boucle entièrement comprise dans le contour traduit une réutilisation interne de l’énergie.

### Q2.2
> [!INDICATION]
> Partir de la consommation annuelle de la station de type 1. Chercher l’opération qui fait disparaître les kWh de l’unité du résultat.

#### Solution

Chaque kWh consommé entraîne l’émission de 0,1 kg éq. CO₂. En multipliant ce facteur par les kWh consommés en un an, on obtient l’impact annuel à reporter à la ligne (1) du DR2 pour le type 1.

$$
\begin{aligned}
B_{\text{élec},1} &= E_{\text{élec},1}\,f_{\text{élec}} \\
&= 6\,160\,000\times 0{,}1 \\
&= \boxed{616\,000\ \text{kg éq. CO}_2\,\text{an}^{-1}}.
\end{aligned}
$$

### Q2.3
> [!INDICATION]
> Distinguer, dans la ligne (4) du DR2, la quantité d’énergie livrée au réseau et sa contribution au bilan carbone. Quel signe traduit une émission évitée ?

#### Solution

Chaque kWh réinjecté évite l’émission de 0,2 kg éq. CO₂ selon la convention du sujet. L’énergie livrée est positive et son impact est négatif. L’énergie réinjectée de 5 296 000 kWh par an figure déjà à la ligne (4) du DR2. Pour reporter l’impact du type 2, inscrire **1 059 200** après le signe moins imprimé dans la case.

$$
\begin{aligned}
B_{\text{biogaz},2} &= E_{\text{réinjectée}}\,f_{\text{biogaz}} \\
&= 5\,296\,000\times(-0{,}2) \\
&= \boxed{-1\,059\,200\ \text{kg éq. CO}_2\,\text{an}^{-1}}.
\end{aligned}
$$

> [!PIEGE]
> La case du DR2 comporte déjà le signe moins. Il doit apparaître une seule fois dans la somme.

### Q2.4
> [!INDICATION]
> Pour chaque type de station, additionner uniquement les cases exprimées en équivalent CO₂. Conserver les signes des deux dernières lignes.

> [!INDICATION]
> Pour conclure, examiner l’effet du procédé sur les émissions, sur les ressources que la station peut vendre ou réutiliser, et sur les conditions de vie à proximité.

#### Solution

On note $B_1$ et $B_2$ les deux bilans annuels. Pour chaque type, le total est la somme des contributions des cinq postes. Les kilowattheures et les nombres de trajets ont déjà servi à déterminer certaines contributions.

$$
\begin{aligned}
B_1 &= 616\,000+0+89\,005+0+575\,600 \\
&= 1\,280\,605\ \text{kg éq. CO}_2\,\text{an}^{-1} \\
B_2 &= 760\,000+1\,284\,700+9\,767-1\,059\,200-106\,000 \\
&= 889\,267\ \text{kg éq. CO}_2\,\text{an}^{-1}.
\end{aligned}
$$

**DR2 complété en kg éq. CO₂ par an**

```text
Poste                         Type 1      Type 2
-------------------------  ---------  ----------
(1) Électricité consommée    616 000     760 000
(2) Gaz naturel consommé           0   1 284 700
(3) Transport des boues       89 005       9 767
(4) Gaz réinjecté                  0  −1 059 200
(5) Fin de vie des boues     575 600    −106 000
-------------------------  ---------  ----------
Total annuel               1 280 605     889 267
```

$$
\begin{aligned}
\Delta B &= B_1-B_2 \\
&= 391\,338\ \text{kg éq. CO}_2\,\text{an}^{-1} \\
g &= \frac{\Delta B}{B_1}\times 100 \\
&\approx 30{,}6\,\%.
\end{aligned}
$$

La référence du pourcentage est la station sans digestion. L’écart se comprend en examinant les trois dimensions du développement durable.

- **Environnement.** Malgré la hausse des consommations d’électricité et de gaz, la valorisation du gaz et des boues et la réduction des transports diminuent le bilan annuel de **30,6 %**.
- **Économie.** La vente du biogaz injecté apporte une recette. Avec 89 % de matière sèche après digestion et séchage, contre 21,6 % sans digestion, les boues peuvent remplacer une partie du combustible fossile.
- **Vie des riverains.** La digestion atténue les odeurs. Le transport des boues passe de 2 665 à 91 allers-retours, ce qui réduit le trafic lié à cette activité.

## Partie 3 — Comment la maîtrise de l’information permet de garantir la sécurité des personnes ?

**Rappel de cours.** Une adresse IPv4 contient quatre octets de huit bits. Les bits à 1 du masque indiquent la partie réseau, ceux à 0 laissent place au numéro d’hôte. L’administrateur peut réserver à une famille d’appareils une plage plus restreinte à l’intérieur du réseau.

### Q3.1
> [!INDICATION]
> À l’aide du masque, déterminer combien d’octets de l’adresse peuvent varier d’un hôte à l’autre. Penser aux deux adresses particulières du réseau.

> [!INDICATION]
> Recommencer la conversion binaire à chaque point. Dans un octet, les poids des bits vont de 128 à 1 de gauche à droite.

#### Solution

Le masque `255.255.0.0` réserve 16 bits au réseau et laisse 16 bits pour les hôtes. On retire l’adresse du réseau `172.16.0.0` et celle de diffusion `172.16.255.255`.

$$
\begin{aligned}
N_{\text{hôtes}} &= 2^{16}-2 \\
&= \boxed{65\,534}.
\end{aligned}
$$

Pour chaque octet, on additionne les poids des bits à 1. Le tableau permet de vérifier les quatre conversions séparément.

```text
Octet du DT6  Poids des bits à 1  Décimal
------------  ------------------  -------
10101100      128 + 32 + 8 + 4        172
00010000      16                       16
00110010      32 + 16 + 2              50
11001000      128 + 64 + 8            200
```

La borne n° 1 a pour adresse **`172.16.50.200`**.

### Q3.2
> [!INDICATION]
> Vérifier successivement le préfixe du réseau, les bornes de la plage réservée au Wi-Fi dans le DT6 et les adresses déjà utilisées sur le schéma.

#### Solution

On peut attribuer **`172.16.50.201`** à la borne n° 2. Cette adresse appartient au réseau `172.16.0.0/16` et à la plage Wi-Fi du DT6, de `172.16.50.0` à `172.16.50.255`. Elle diffère de celle de la première borne et aucune autre affectation de cette adresse ne figure sur le schéma.

> [!PIEGE]
> La plage réservée aux bornes n’est pas un sous-réseau distinct. Le masque reste `255.255.0.0`. Les adresses de réseau et de diffusion se déterminent sur les deux derniers octets réunis.

### Q3.3
> [!INDICATION]
> Comparer la taille de la plage réservée au nombre de bornes, puis expliquer le rôle de la mesure et de sa transmission pour un agent exposé.

#### Solution

Le dernier octet de la plage des bornes prend toutes les valeurs de 0 à 255 incluses. Les deux adresses exclues en Q3.1 se trouvent en dehors de cette plage.

La plage réservée offre 256 adresses pour les 150 bornes installées. Leur couverture permet aux détecteurs multigaz portés par les agents de transmettre leurs mesures à la supervision. **Le suivi en temps réel des expositions aux gaz nocifs permet d’alerter rapidement les personnels en danger.**

## Partie 4 — Comment justifier l’utilisation d’un séparateur de boues biologiques ?

**Rappel de cours.** Dans une chaîne de puissance, un modulateur règle l’alimentation et un convertisseur change la nature de l’énergie. Un mécanisme de transmission peut modifier la vitesse et le couple tout en conservant la nature mécanique de la puissance transmise.

### Q4.1
> [!INDICATION]
> Partir de la case déjà renseignée à l’entrée du variateur. Repérer le composant à partir duquel un arbre tourne.

#### Solution

Sur le DR3, le moteur convertit l’énergie reçue du variateur. Le multiplicateur transmet la rotation au bol et à la vis, qui tourne plus vite que le bol.

1. Du variateur de vitesse au moteur, l’énergie est **électrique**.
2. Du moteur au multiplicateur à arbres parallèles, l’énergie est **mécanique de rotation**.
3. Du multiplicateur au bol et à la vis conique, l’énergie est **mécanique de rotation**.

### Q4.2
> [!INDICATION]
> Décomposer la conversion en deux étapes, des tours aux radians puis des minutes aux secondes.

#### Solution

Un tour correspond à $2\pi$ radians et une minute à 60 secondes. Avec $n$ en tours par minute, la vitesse angulaire vaut

$$
\begin{aligned}
\Omega_{\text{bol}} &= \frac{2\pi n}{60} \\
&= \frac{2\pi\times 2\,600}{60}\ \mathrm{rad\,s^{-1}} \\
&\approx \boxed{272\ \mathrm{rad\,s^{-1}}}.
\end{aligned}
$$

> [!METHODE]
> Pour vérifier l’ordre de grandeur, 2 600 tours par minute représentent un peu plus de 43 tours par seconde. Chaque tour correspond à un peu plus de 6 radians.

### Q4.3
> [!INDICATION]
> Relire la phrase située entre Q4.2 et Q4.3. Relever dans le DT7 les données qui permettent de calculer la masse contenue dans le bol.

> [!INDICATION]
> Dans l’expression de la force, identifier le seul facteur élevé au carré. Vérifier l’unité demandée avant de conclure.

#### Solution

Dans le référentiel du bol, le modèle du DT7 attribue à une masse $m$ située à la distance $R$ de l’axe une force centrifuge de valeur $mR\Omega^2$. Un mètre cube de boues représente ici 1 200 kg.

Pour ce calcul, le sujet fixe la vitesse angulaire à $300\ \mathrm{rad\,s^{-1}}$. On remplace la masse par le produit de la masse volumique et du volume.

$$
\begin{aligned}
F_{cb} &= \rho_{\text{boues}}V_{\text{bol}}R_{\text{bol}}\Omega_{\text{bol}}^2 \\
&= 1\,200\times 1\times 0{,}335\times 300^2\ \mathrm{N} \\
&= 36\,180\,000\ \mathrm{N} \\
&= \boxed{36\,180\ \mathrm{kN}}.
\end{aligned}
$$

> [!PIEGE]
> Le DT7 donne une force en newtons. Pour passer aux kilonewtons, diviser par 1 000 après avoir effectué le produit. Doubler la vitesse angulaire multiplierait la force par quatre.

### Q4.4
> [!INDICATION]
> Placer mentalement l’eau et les particules dans le même bol. Relier la différence de masse volumique à la position de chaque phase et aux deux sorties de la machine.

#### Solution

À volume égal, les boues subissent une force centrifuge de 36 180 kN contre 30 200 kN pour l’eau, soit 5 980 kN de plus. **Les particules plus denses que l’eau se concentrent contre la paroi du bol.** La vis conique racle et évacue les boues épaissies tandis que l’eau sort à l’autre extrémité. La siccité des boues augmente.

À rayon et vitesse angulaire identiques, la force par unité de volume est proportionnelle à la masse volumique.

## Partie 5 — Peut-on valider l’implantation d’une torchère ?

**Rappel de cours.** Pour un matériau homogène, la masse dépend du volume et de la masse volumique. Le poids est la force de pesanteur exercée sur cette masse. Une pression moyenne s’obtient en divisant l’effort normal par l’aire sur laquelle il se répartit. L’aire à retenir dépend des deux solides en contact.

### Q5.1
> [!INDICATION]
> Imaginer une coupe horizontale du fût. Identifier la forme de la section métallique et exprimer les deux rayons dans la même unité.

> [!INDICATION]
> L’épaisseur est mesurée dans la direction radiale. La hauteur est commune aux deux cylindres.

#### Solution

D’après le DT8, le fût a une hauteur de 7 m, un diamètre extérieur de 1,500 m et une épaisseur de 0,010 m. Les rayons extérieur et intérieur valent

$$
\begin{aligned}
R &= \frac{D}{2} \\
&= 0{,}750\ \mathrm{m} \\
r &= R-e \\
&= 0{,}740\ \mathrm{m}.
\end{aligned}
$$

On soustrait du volume du cylindre extérieur celui du cylindre intérieur.

$$
\begin{aligned}
V &= \pi H(R^2-r^2) \\
&= 7\pi(0{,}750^2-0{,}740^2)\ \mathrm{m^3} \\
&\approx \boxed{0{,}328\ \mathrm{m^3}}.
\end{aligned}
$$

> [!PIEGE]
> Le diamètre intérieur perd deux épaisseurs. Le rayon intérieur en perd une. Si toutes les cotes sont prises en millimètres, le résultat est en mm³ et il faut le diviser par un milliard pour obtenir des m³.

### Q5.2
> [!INDICATION]
> Séparer la masse de l’inox de celle des équipements. Déterminer ce que supportent ensemble les quatre cornières avant de calculer la charge d’une seule.

#### Solution

La masse volumique de l’inox 316 vaut $8\,000\ \mathrm{kg\,m^{-3}}$. Avec le volume arrondi de Q5.1, la masse du fût vaut

$$
\begin{aligned}
m_{\text{fût}} &= \rho V \\
&\approx 8\,000\times 0{,}328\ \mathrm{kg} \\
&= \boxed{2\,624\ \mathrm{kg}}.
\end{aligned}
$$

On ajoute les 1 250 kg d’équipements. En supposant une répartition uniforme du poids entre les quatre cornières,

$$
\begin{aligned}
P &= (m_{\text{fût}}+m_{\text{éq}})g \\
&\approx (2\,624+1\,250)\times 9{,}81\ \mathrm{N} \\
&\approx 38\,004\ \mathrm{N} \\
P_c &= \frac{P}{4} \\
&\approx \boxed{9\,501\ \mathrm{N}\ \text{par cornière}}.
\end{aligned}
$$

En gardant toutes les décimales du volume, on trouverait environ 2 621 kg et 9 494 N par appui. Les deux calculs conduisent à une charge d’environ **9,5 kN par cornière**.

### Q5.3
> [!INDICATION]
> Isoler cette fois l’ensemble posé sur le sol. Sur la vue de dessus, relever la longueur et la largeur totales du rectangle d’appui.

> [!INDICATION]
> Avec une force en newtons et une surface en mètres carrés, la contrainte est obtenue en pascals. Lire l’unité de la contrainte admissible.

#### Solution

Sur le DT8, les deux longueurs de 3 m et 1 m s’additionnent, de même que les deux demi-largeurs de 1,25 m.

Le sol reçoit le poids de toute la dalle équipée, soit 200 000 N. Les dimensions hors tout du DT8 donnent la surface d’appui, puis la contrainte moyenne.

$$
\begin{aligned}
S &= L\ell \\
&= 4{,}00\times 2{,}50\ \mathrm{m^2} \\
&= \boxed{10\ \mathrm{m^2}} \\
\sigma_{\text{sol}} &= \frac{P_{\text{dalle équipée}}}{S} \\
&= \frac{200\,000}{10}\ \mathrm{Pa} \\
&= 20\,000\ \mathrm{Pa} \\
&= \boxed{0{,}020\ \mathrm{MPa}}.
\end{aligned}
$$

La contrainte moyenne représente un cinquième de la contrainte admissible de 0,10 MPa. **Le sol peut supporter la dalle équipée.**

### Q5.4
> [!INDICATION]
> Examiner les deux possibilités pour le surplus de méthane. Distinguer ensuite la charge sur les appuis et la contrainte calculée dans le sol.

#### Solution

En cas de surproduction, brûler le méthane excédentaire le transforme principalement en CO₂ et en eau. Le méthane ayant un pouvoir de réchauffement supérieur à celui du CO₂, **le torchage réduit l’impact climatique par rapport au rejet direct**.

**L’implantation sur la dalle existante est retenue dans le cadre de l’étude.** Le sol supporte la charge totale. La dalle doit reprendre environ 9,5 kN à chaque appui. Sa résistance locale sous les cornières reste une hypothèse, faute de valeur admissible fournie pour la dalle.

> [!PIEGE]
> La limite de 0,10 MPa concerne le sol. Pour contrôler la compression du béton sous une cornière, il faudrait connaître l’aire de contact de sa platine et la limite admissible du béton.

## Enseignement spécifique — Innovation technologique et éco-conception

Le dégrilleur retient les déchets de plus de 5 cm. Quand le niveau d’eau monte en amont de la grille, la poche s’ouvre, descend jusqu’au fond du canal, se ferme pour engager le râteau puis remonte les déchets. Les parties A, B et C étudient successivement la poche, son levage et son pivotement.

## Partie A — Comment minimiser l’impact écologique du matériau choisi ?

**Rappel de cours.** Une analyse du cycle de vie (ACV) attribue des impacts à chaque étape de la vie du produit. L’étude ne retient ici que l’indicateur CO₂. Les trois matériaux ont déjà été sélectionnés selon les exigences d’usage, notamment la tenue en milieu corrosif.

### QA.1
> [!INDICATION]
> Utiliser la légende du DTS3 pour suivre le même matériau d’une étape à l’autre. Repérer ce que mesure le graphique des variations.

> [!INDICATION]
> Calculer d’abord le total avant recyclage. Pour un gain relatif, diviser l’économie par la valeur de départ.

#### Solution

**L’acier inoxydable présente la plus faible empreinte carbone.** Le DTS3 indique, par rapport à l’inox, un surcroît de 59 % pour l’alliage nickel-chrome et de 54 % pour le superalliage à base de nickel.

Le transport et l’élimination sont négligeables. Hors recyclage, l’impact de la poche en inox vaut

$$
\begin{aligned}
I_0 &= I_{\text{matériau}}+I_{\text{fabrication}}+I_{\text{utilisation}} \\
&= (580+112+753)\ \text{kg de CO}_2 \\
&= \boxed{1\,445\ \text{kg de CO}_2}.
\end{aligned}
$$

Le recyclage permet d’éviter 393 kg de CO₂. L’impact net tombe à 1 052 kg de CO₂.

$$
\begin{aligned}
g_{\text{recyclage}} &= \frac{I_0-I_{\text{net}}}{I_0}\times 100 \\
&= \frac{393}{1\,445}\times 100 \\
&\approx \boxed{27{,}2\,\%}.
\end{aligned}
$$

> [!METHODE]
> On peut contrôler le classement en additionnant les postes des autres matériaux hors recyclage. L’alliage nickel-chrome totalise 2 300 kg de CO₂ et le superalliage 2 236 kg. Les valeurs en pourcentage du DTS3 sont des écarts par rapport à la solution de référence.

### QA.2
> [!INDICATION]
> Le DTS4 fournit une limite d’élasticité et un coefficient de sécurité. Calculer la limite à respecter après prise en compte de la sécurité.

> [!INDICATION]
> Lire la valeur supérieure de chaque légende du DTS5. Classer les épaisseurs acceptables par quantité de matière utilisée.

#### Solution

La simulation prend en compte le poids de la pièce et une charge de 3 000 N due aux déchets. Pour conserver la marge de sécurité demandée, la contrainte maximale de von Mises doit rester inférieure ou égale à la résistance pratique à l’élasticité $R_{pe}$.

Pour comparer les contraintes maximales du DTS5, on calcule la contrainte admissible avec le coefficient de sécurité du DTS4.

$$
\begin{aligned}
R_{pe} &= \frac{R_e}{C_s} \\
&= \frac{170}{2}\ \mathrm{MPa} \\
&= 85\ \mathrm{MPa}.
\end{aligned}
$$

```text
Épaisseur  Maximum de von Mises  Décision
---------  --------------------  --------
     5 mm               227 MPa  Refusée
     7 mm               117 MPa  Refusée
     9 mm              74,9 MPa  Admise
    12 mm              50,2 MPa  Admise
```

**On choisit 9 mm.** C’est la plus faible épaisseur testée qui respecte le seuil de 85 MPa. Elle économise de la matière par rapport à la tôle de 12 mm.

> [!PIEGE]
> Les quatre échelles de couleurs du DTS5 ont des maxima différents. Deux zones de même couleur sur deux simulations peuvent correspondre à des contraintes très différentes. Il faut lire les valeurs en MPa sur chacune.

### QA.3
> [!INDICATION]
> Dresser deux listes de postes à partir du texte qui suit QA.2. Dans la première, placer les postes proportionnels à la masse et, dans la seconde, ceux qui restent constants.

> [!INDICATION]
> Appliquer le taux d’allègement aux seuls postes qui varient. Pour le dernier pourcentage, retrouver la valeur de référence fixée en tête de la page 22.

#### Solution

La poche passe de 150 à 120 kg. Le gain relatif de masse est

$$
\begin{aligned}
g_m &= \frac{\Delta m}{m_0}\times 100 \\
&= \frac{30}{150}\times 100 \\
&= \boxed{20\,\%}.
\end{aligned}
$$

L’utilisation est indépendante de la masse. Seuls le matériau et la fabrication contribuent de façon notable à l’économie de CO₂.

$$
\begin{aligned}
\Delta I &= \frac{\Delta m}{m_0}(I_{\text{matériau}}+I_{\text{fabrication}}) \\
&= 0{,}20\times(580+112)\ \text{kg de CO}_2 \\
&= \boxed{138{,}4\ \text{kg de CO}_2}.
\end{aligned}
$$

Pour cette question, l’énoncé fixe l’impact initial hors recyclage à 1 400 kg de CO₂.

$$
\begin{aligned}
g_I &= \frac{\Delta I}{I_{\text{initial}}}\times 100 \\
&= \frac{138{,}4}{1\,400}\times 100 \\
&\approx \boxed{9{,}9\,\%}.
\end{aligned}
$$

> [!METHODE]
> Le matériau et la fabrication représentent ensemble 692 kg de CO₂, soit à peu près la moitié du total de référence. Il est cohérent que le pourcentage de baisse de l’empreinte totale soit voisin de la moitié du pourcentage d’allègement.

### QA.4
> [!INDICATION]
> Formuler une décision qui réponde à trois questions. Quel matériau retenir, quelle épaisseur supporte les efforts et que prévoir en fin de vie ?

#### Solution

**On retient une poche en inox de 9 mm et une filière de recyclage en fin de vie.** L’inox minimise l’empreinte carbone parmi les trois matériaux. L’allègement réduit cette empreinte de 9,9 % tout en respectant le critère de résistance. Le recyclage de la poche de référence procure un gain potentiel de 27,2 %. Ces gains portent sur des bases différentes et ne s’additionnent pas directement.

Pour chiffrer un scénario combinant les deux améliorations, il faudrait connaître le crédit de recyclage de la poche allégée. Le DTS3 chiffre celui de la poche initiale.

## Partie B — Comment valider l’efficacité du dégrilleur ?

**Rappel de cours.** Le rendement est le quotient de la puissance utile par la puissance reçue. Une puissance mécanique en rotation est le produit du couple par la vitesse angulaire. En translation, quand la force est parallèle au mouvement, elle est le produit de la force par la vitesse. Le treuil assure le passage de la rotation à la translation du câble.

### QB.1
> [!INDICATION]
> Placer la puissance électrique à l’entrée du DRS1 et le rendement de chaque composant sous le bloc correspondant. Convertir les pourcentages en nombres compris entre 0 et 1.

> [!INDICATION]
> La puissance de sortie d’un organe est celle que reçoit le suivant. Contrôler le résultat en comparant la puissance finale à celle du départ.

#### Solution

Les rendements des trois organes en série se multiplient. En notant $\eta_{\text{tr}}$ le rendement du treuil, le rendement global vaut

$$
\begin{aligned}
\eta_t &= \eta_m\eta_r\eta_{\text{tr}} \\
&= 0{,}72\times 0{,}96\times 1 \\
&= 0{,}6912.
\end{aligned}
$$

À partir de la puissance électrique $P_e$ de 2 200 W, on obtient les puissances successives.

$$
\begin{aligned}
P_m &= \eta_m P_e \\
&= 0{,}72\times 2\,200\ \mathrm{W} \\
&= 1\,584\ \mathrm{W} \\
P_r &= \eta_r P_m \\
&= 0{,}96\times 1\,584\ \mathrm{W} \\
&= 1\,520{,}64\ \mathrm{W} \\
P_t &= \eta_{\text{tr}}P_r \\
&= 1\,520{,}64\ \mathrm{W}.
\end{aligned}
$$

**DRS1 complété au watt près, pour un rendement global de 0,69**

```text
Organe      Entrée  Rendement   Sortie
---------  -------  ---------  -------
Moteur     2 200 W       0,72  1 584 W
Réducteur  1 584 W       0,96  1 521 W
Treuil     1 521 W          1  1 521 W
---------  -------  ---------  -------
Ensemble   2 200 W       0,69  1 521 W
```

Le quotient de la puissance en sortie de treuil par la puissance électrique vaut bien 0,6912 avant arrondi. L’écart de 679 W environ correspond aux pertes dans l’ensemble moteur-réducteur.

> [!METHODE]
> Un contrôle rapide consiste à vérifier que la puissance ne croît jamais le long de cette chaîne. Elle reste constante en traversant un organe de rendement unitaire.

### QB.2
> [!INDICATION]
> Choisir la puissance et le couple sur le même arbre. Puis repérer, dans le DTS6, la grandeur qui relie les vitesses d’entrée et de sortie du réducteur.

#### Solution

Sur l’arbre moteur, la puissance mécanique vérifie $P_m=C_m\omega_m$. Le couple vaut $10\ \mathrm{N\,m}$ et le rapport du réducteur vaut $1/75$.

$$
\begin{aligned}
\omega_m &= \frac{P_m}{C_m} \\
&= \frac{1\,584}{10}\ \mathrm{rad\,s^{-1}} \\
&= \boxed{158{,}4\ \mathrm{rad\,s^{-1}}} \\
\omega_r &= R_{\text{réd}}\omega_m \\
&= \frac{158{,}4}{75}\ \mathrm{rad\,s^{-1}} \\
&= \boxed{2{,}112\ \mathrm{rad\,s^{-1}}}.
\end{aligned}
$$

> [!PIEGE]
> Le rendement du réducteur relie deux puissances. Le rapport de réduction relie deux vitesses. Un réducteur peut ralentir considérablement l’arbre de sortie en conservant presque toute la puissance grâce à l’augmentation du couple.

### QB.3
> [!INDICATION]
> Représenter une coupe du tambour et du câble. Mesurer la distance de l’axe du tambour jusqu’au centre de la section du câble.

> [!INDICATION]
> Utiliser la vitesse angulaire indiquée après QB.2. La vitesse du câble est la vitesse tangentielle à son rayon d’enroulement.

#### Solution

Le câble s’enroule sur une seule couche. Pour atteindre l’axe du câble, on ajoute le rayon du câble à celui du tambour.

$$
\begin{aligned}
R &= \frac{D_{\text{treuil}}+d_{\text{câble}}}{2} \\
&= \frac{220+8}{2}\ \mathrm{mm} \\
&= \boxed{114\ \mathrm{mm}}.
\end{aligned}
$$

Pour la vitesse imposée de $2\ \mathrm{rad\,s^{-1}}$, le boggie (5) avance par rapport au bâti (1) à la vitesse du câble.

$$
\begin{aligned}
V_{5/1} &= \omega_r R \\
&= 2\times 114\ \mathrm{mm\,s^{-1}} \\
&= 228\ \mathrm{mm\,s^{-1}} \\
&\approx \boxed{0{,}23\ \mathrm{m\,s^{-1}}}.
\end{aligned}
$$

Comme les spires se placent côte à côte, le rayon utile reste constant tout au long de l’enroulement.

### QB.4
> [!INDICATION]
> Identifier dans le DTS7 les deux altitudes atteintes par la poche. Le plan de pose est un niveau intermédiaire.

> [!INDICATION]
> Reprendre le cycle du DTS1 en quatre étapes. Pour chaque étape, décider si la durée est donnée ou si elle se calcule à partir du déplacement vertical.

#### Solution

Le DTS7 donne les altitudes de l’écrêtement et du radier. La vitesse est désormais fixée à $0{,}25\ \mathrm{m\,s^{-1}}$.

$$
\begin{aligned}
d &= z_{\text{écrêtement}}-z_{\text{radier}} \\
&= (176{,}22-165{,}82)\ \mathrm{m} \\
&= 10{,}40\ \mathrm{m} \\
t_2 &= \frac{d}{V_{5/1}} \\
&= \frac{10{,}40}{0{,}25}\ \mathrm{s} \\
&= \boxed{41{,}6\ \mathrm{s}}.
\end{aligned}
$$

La remontée dure autant que la descente. L’ouverture et la fermeture prennent chacune 5 s.

$$
\begin{aligned}
T &= t_1+t_2+t_3+t_4 \\
&= (5+41{,}6+5+41{,}6)\ \mathrm{s} \\
&= \boxed{93{,}2\ \mathrm{s}}.
\end{aligned}
$$

**Le cycle respecte la limite de 2 min** du DTS8, avec une marge de 26,8 s.

> [!METHODE]
> On peut aussi partir du délai autorisé. Après les deux basculements de 5 s, il reste 110 s à partager entre les deux déplacements. Chacun doit donc durer au plus 55 s.

### QB.5
> [!INDICATION]
> La puissance donnée est celle qui arrive au câble. Rechercher la relation de puissance adaptée au mouvement vertical à vitesse constante.

> [!INDICATION]
> Écrire la composition de la masse totale suspendue avant de comparer la charge utile au cahier des charges.

#### Solution

À vitesse constante, avec la puissance utile imposée de 1,5 kW, l’effort disponible au levage vaut

$$
\begin{aligned}
F_t &= \frac{P_t}{V_{5/1}} \\
&= \frac{1\,500}{0{,}25}\ \mathrm{N} \\
&= \boxed{6\,000\ \mathrm{N}}.
\end{aligned}
$$

La masse totale soulevable est d’environ 612 kg. On déduit les masses de la poche et des autres éléments suspendus.

$$
\begin{aligned}
m_{\text{déchets,max}} &= \frac{F_t}{g}-m_{\text{poche}}-m_{\text{autres}} \\
&= \left(\frac{6\,000}{9{,}81}-150-50\right)\mathrm{kg} \\
&\approx \boxed{412\ \mathrm{kg}}.
\end{aligned}
$$

**Le treuil peut donc remonter les 300 kg de déchets prévus en fonctionnement normal.**

On peut faire la vérification directement à la charge d’exploitation demandée. Les 300 kg de déchets et les 200 kg de matériel représentent ensemble un poids de 4 905 N, inférieur à l’effort disponible.

> [!PIEGE]
> Pour le levage, l’énoncé redonne une poche de 150 kg. Les 120 kg calculés dans l’étude d’allègement ne s’appliquent pas ici. La capacité théorique du levage ne modifie pas la charge normale indiquée dans le DTS8.

## Partie C — Comment valider le fonctionnement de la poche de raclage ?

Le vérin fait pivoter le palonnier. Son rouleau dévie le câble central, qui ouvre la poche. Une fois la poche refermée, le contrepoids assure l’appui sur la grille. On vérifie successivement la durée de la manœuvre, son amplitude et la pression de contact.

### QC.1
> [!INDICATION]
> Identifier la liaison entre le palonnier et le bâti. Quel point du palonnier reste fixe, et quelle distance ce point conserve-t-il avec $B$ ?

> [!INDICATION]
> L’axe du vérin a la même orientation aux deux extrémités de la course. Exploiter cette condition pour placer $B'$ sur la trajectoire. Vérifier de quel côté la tige s’allonge.

#### Solution

Le palonnier (9) pivote autour de $C$ par rapport au bâti (1). **La trajectoire de $B$ est un arc du cercle de centre $C$ et de rayon $CB$.**

Sur le DRS2, on trace ce cercle puis on prolonge la droite $(AB)$ au-delà de $B$. Le second point d’intersection est $B'$, car la tige est sortie en position ouverte.

Tracé schématique du DRS2, hors échelle.

```text
                        .-----------.
                     .-'             '-.
                    /                   \
                   |          C          |
                   |          ●          |
                    \                   /
A ●------------------●-----------------●---------- (AB)
                     B \             / B'
                        '-----------'
```

La corde $BB'$ mesure environ 45 mm sur le dessin, à 2 mm près. À l’échelle 1:3, la course réelle vaut

$$
\begin{aligned}
c &= 3\,(BB')_{\text{dessin}} \\
&\approx 3\times 45\ \mathrm{mm} \\
&= \boxed{135\ \mathrm{mm}}.
\end{aligned}
$$

Pour contrôler la construction, abaisser de $C$ la perpendiculaire à $(AB)$ et appeler $M$ son pied. Le rayon perpendiculaire à une corde la partage en deux segments égaux. On doit donc retrouver $B'$ en reportant la longueur $BM$ au-delà de $M$ sur la droite.

> [!PIEGE]
> Le point $B$ décrit un arc pendant le mouvement, mais la course du vérin est la variation de sa longueur. Les points $A$, $B$ et $B'$ étant alignés dans cet ordre, cette variation se mesure sur le segment droit $BB'$.

### QC.2
> [!INDICATION]
> Prendre la course réelle et vérifier qu’elle est exprimée dans la même unité de longueur que la vitesse de la tige.

#### Solution

La tige sort à $30\ \mathrm{mm\,s^{-1}}$. La durée d’ouverture vaut

$$
\begin{aligned}
t &= \frac{c}{V} \\
&\approx \frac{135}{30}\ \mathrm{s} \\
&= \boxed{4{,}5\ \mathrm{s}}.
\end{aligned}
$$

**L’ouverture respecte les 5 s maximales du DTS8.** La fermeture respecte aussi cette limite si la vitesse est identique.

Même à la borne supérieure de la tolérance de lecture, 47 mm sur le dessin donnent 141 mm réels. La manœuvre durerait alors 4,7 s. L’incertitude de lecture ne change donc pas la décision.

### QC.3
> [!INDICATION]
> Comparer d’abord les configurations 1 et 2 du DTS10 en observant le rouleau et la poche. Refaire la comparaison entre 2 et 3.

> [!INDICATION]
> Repérer les lignes qui restent constantes dans le tableau des cinq fragments. Relier les autres variations au mouvement observé.

#### Solution

D’après le DTS10, les longueurs totales des cinq fragments valent successivement 1 512 mm, 2 002 mm et 1 512 mm.

$$
\begin{aligned}
\Delta L_1 &= L_2-L_1 \\
&= (2\,002-1\,512)\ \mathrm{mm} \\
&= \boxed{+490\ \mathrm{mm}}.
\end{aligned}
$$

De 1 à 2, la poche reste fermée. Le rouleau du palonnier dévie le câble central et **allonge le trajet nécessaire** de 490 mm.

$$
\begin{aligned}
\Delta L_2 &= L_3-L_2 \\
&= (1\,512-2\,002)\ \mathrm{mm} \\
&= \boxed{-490\ \mathrm{mm}}.
\end{aligned}
$$

De 2 à 3, le rouleau reste en place et **le pivotement de la poche raccourcit le trajet** de 490 mm. Les variations se compensent. Le trajet total a la même longueur dans les configurations 1 et 3.

Dans la deuxième comparaison, les trois premiers fragments ont conservé leurs longueurs. Le quatrième passe de 285 à 256 mm et le cinquième de 729 à 268 mm. Les diminutions de 29 et de 461 mm rendent compte de la totalité des 490 mm.

> [!METHODE]
> La configuration 2 sert à isoler l’effet du rouleau. Les écarts représentent des variations géométriques du chemin suivi. Le modèle n’exige aucun étirement élastique du câble.

### QC.4
> [!INDICATION]
> Dans le triangle isocèle $DEE'$, repérer les deux rayons et le segment opposé à l’angle recherché. Ne garder que la longueur positive de ce segment.

> [!INDICATION]
> Appliquer la relation de l’énoncé puis utiliser la fonction réciproque du cosinus en mode degrés.

#### Solution

Le point d’attache passe de $E$ à $E'$ sur un cercle de centre $D$ et de rayon 470 mm. La corde mesure 490 mm. La relation fournie donne

$$
\begin{aligned}
\cos\alpha &= 1-\frac{1}{2}\left(\frac{\Delta L}{R}\right)^2 \\
&= 1-\frac{1}{2}\left(\frac{490}{470}\right)^2 \\
&\approx \boxed{0{,}4565} \\
\alpha &\approx \arccos(0{,}4565) \\
&\approx \boxed{62{,}8^\circ}.
\end{aligned}
$$

**L’angle de basculement est conforme** à l’intervalle de 60° à 75° du DTS8.

> [!PIEGE]
> La grandeur $EE'$ mesure la corde entre les deux positions de l’attache. La relation entre longueur d’arc et angle en radians ne s’applique pas à cette longueur.

### QC.5
> [!INDICATION]
> Calculer le poids du contrepoids. Sur le schéma, repérer la cote qui donne la distance de $H$ à la droite d’action de chaque force.

> [!INDICATION]
> Les deux forces tendent à faire tourner la poche en sens opposés. Égaler les valeurs absolues de leurs moments, puis vérifier quelle force doit être la plus grande.

#### Solution

**Rappel de cours.** La valeur absolue du moment d’une force par rapport à un axe est ici le produit de son intensité par son bras de levier. Le bras de levier se mesure perpendiculairement à la droite d’action.

Le poids du contrepoids agit verticalement vers le bas en $G$.

$$
\begin{aligned}
P &= mg \\
&= 65\times 9{,}81\ \mathrm{N} \\
&= 637{,}65\ \mathrm{N} \\
&\approx \boxed{638\ \mathrm{N}}.
\end{aligned}
$$

La poche étant initialement équilibrée, les moments du poids et de la réaction de la grille se compensent en $H$. Les bras de levier valent respectivement 300 mm et 25 mm.

$$
\begin{aligned}
P L_h &= F L_v \\
F &= \frac{P L_h}{L_v} \\
&= 637{,}65\times\frac{300}{25}\ \mathrm{N} \\
&\approx \boxed{7\,652\ \mathrm{N}}.
\end{aligned}
$$

La réaction en $K$ est horizontale et dirigée vers la gauche sur le schéma.

La réaction est douze fois plus intense que le poids car son bras de levier est douze fois plus court. Le calcul conserve le poids non arrondi.

### QC.6
> [!INDICATION]
> Identifier la surface associée à la force totale. Combien de zones identiques supportent ensemble cette force ?

> [!INDICATION]
> Une pression de 1 N par mm² équivaut à 1 MPa. Comparer le résultat aux deux bornes du cahier des charges.

#### Solution

Les 36 zones de contact ont chacune une aire de 420 mm². La poche exerce sur la grille une force de même intensité que la réaction calculée en QC.5.

$$
\begin{aligned}
S &= nS_1 \\
&= 36\times 420\ \mathrm{mm^2} \\
&= \boxed{15\,120\ \mathrm{mm^2}} \\
p &= \frac{F}{S} \\
&\approx \frac{7\,652}{15\,120}\ \mathrm{N\,mm^{-2}} \\
&\approx \boxed{0{,}51\ \mathrm{MPa}}.
\end{aligned}
$$

**La pression est comprise entre 0,4 et 1 MPa.** L’appui de la poche fermée est suffisant pour racler la grille tout en limitant les frottements.

> [!METHODE]
> Avec une répartition uniforme, deux calculs sont possibles. Diviser la force totale par la surface totale ou la force portée par une zone par l’aire de cette seule zone. Les deux quotients doivent coïncider.

## Bilan

Pour justifier une décision technique, préciser la grandeur calculée, son unité, la valeur limite et la conséquence pour le système. Les cinq vérifications du DTS8 se résument ainsi.

```text
Fonction       Résultat  Exigence
-------------  --------  --------------
Cycle complet    93,2 s  120 s au plus
Levage           412 kg  Lever 300 kg
Ouverture         4,5 s  5 s au plus
Basculement       62,8°  De 60° à 75°
Raclage        0,51 MPa  De 0,4 à 1 MPa
```

**Les cinq critères sont satisfaits dans les conditions de calcul.** Pour la fermeture, le résultat temporel suppose la même vitesse que pour l’ouverture.

**Pour les prochaines études de systèmes**

- **Définir le périmètre.** En Q2.1, le biogaz réutilisé sur place reste interne. En QB.5, les masses déjà suspendues comptent dans la charge du treuil.
- **Identifier la référence.** La baisse du bilan carbone se rapporte à la station sans digestion. Le gain de recyclage et celui d’allègement concernent deux calculs distincts.
- **Contrôler les unités et les dimensions.** En Q5.3 et QC.6, le même quotient d’une force par une surface s’exprime en Pa avec des m² et en MPa avec des mm².
