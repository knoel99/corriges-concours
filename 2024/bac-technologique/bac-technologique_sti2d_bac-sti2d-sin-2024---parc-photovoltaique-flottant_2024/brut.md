# Bac technologique STI2D — Bac STI2D SIN 2024 - Parc photovoltaïque flottant 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7b511388ed3cc29aacedf02e8527397b9627dae0#diff-e1a2a9db8b11cfed8f529ffec1f37a5cafb33c0b813ec360cee47ed1e7d0b749) |

## Présentation du sujet

L’épreuve de spécialité du 12 septembre 2024 (24-2D2IDSINME3) étudie le parc photovoltaïque flottant de Saint-Élix-le-Château. Elle dure 4 h. La partie commune (12 points, 2 h 30 indicatives) traite des impacts environnementaux, de la production, de la flottaison, des ancrages et du réseau de communication. La partie spécifique SIN (8 points, 1 h 30 indicative) porte sur l’acquisition de l’irradiance, la liaison Modbus, le diagnostic de production et la vidéosurveillance. Les deux parties sont indépendantes et sont à rendre sur des copies séparées, avec tous les documents réponses.

## Partie commune — Parc photovoltaïque flottant

## Partie 1 — Le parc photovoltaïque flottant permet-il de réduire l’impact environnemental ?

### Q1.1

#### Solution

Selon le DT1, les filières émettrices dans le modèle du sujet utilisent **le charbon, le fioul et le gaz**.

### Q1.2

#### Solution

Pour la production annuelle du parc $P$, l’énergie imputée à une filière est $W_i=p_iP$, avec $p_i$ sa part dans le mix électrique. En multipliant $W_i$ par le facteur d’émission $f_i$ de la filière, on obtient $M_i=f_iW_i$.

| Filière | Part du mix | $W_i$ (MWh/an) | $f_i$ (t de CO₂ éq/MWh) | $M_i$ (t de CO₂ éq/an) |
|---|---:|---:|---:|---:|
| Gaz | 6,3 % | 973,35 | 0,429 | 417,567 |
| Charbon | 0,7 % | 108,15 | 0,986 | 106,636 |
| Fioul | 0,4 % | 61,80 | 0,777 | 48,019 |

La somme des masses avant arrondi donne le total à reporter au DR1.

$$\boxed{M_{\mathrm{tot}}\approx 572{,}22\ \mathrm{t/an}}$$

Le DT1 attribue un facteur d’émission nul à la production solaire. Si les 15 450 MWh/an de la centrale se substituent à la même quantité d’électricité du mix DT1, **la masse évitée est d’environ 572,22 t de CO₂ éq par an**.

### Q1.3

#### Solution

On rapporte l’emprise des deux îlots, panneaux et flotteurs compris, à la surface totale du lac.

$$r=\frac{S_{\text{îlots}}}{S_{\text{lac}}}$$

$$r=\frac{12}{27{,}6}$$

$$\boxed{r\approx 43{,}5\,\%}$$

Le DT3 exige une occupation strictement inférieure à 50 %. **L’exigence est satisfaite.** Environ 56,5 % du plan d’eau reste découvert, ce qui ménage une surface où la lumière solaire peut pénétrer et permettre la photosynthèse.

### Q1.4

#### Solution

À production par hectare identique à celle de Cintegabelle, la surface au sol pour une production annuelle $E_{\mathrm{cible}}$ est proportionnelle à cette production.

$$S_{\mathrm{sol,cible}}=S_{\mathrm{Cintegabelle}}\frac{E_{\mathrm{cible}}}{E_{\mathrm{Cintegabelle}}}$$

$$S_{\mathrm{sol,cible}}=7{,}19\,\frac{15\,450}{6\,700}\ \mathrm{ha}$$

| Donnée du DR2 | Parc au sol de Cintegabelle | Parc flottant de Saint-Élix |
|---|---:|---:|
| Surface occupée par le parc étudié | 7,19 ha | 12 ha de plan d’eau |
| Production annuelle du parc étudié | 6 700 MWh | 15 450 MWh |
| Surface cultivable utilisée pour produire 15 450 MWh/an | 16,58 ha | 0 ha |

**Le parc flottant épargne environ 16,58 ha de terres cultivables** dans la comparaison du DR2.

### Q1.5

#### Solution

| Critère du DR3 | Parc flottant | Parc au sol | Justification |
|---|:---:|:---:|---|
| Influence de la température sur la production | + | − | Le refroidissement par l’eau atténue les pertes de puissance à chaud. |
| Occupation des surfaces cultivables | + | − | Pour 15 450 MWh/an, l’implantation sur le lac épargne environ 16,58 ha cultivables. |
| Faune et flore | 0 | 0 | Des mesures compensatoires sont prévues dans les deux cas pour des nuisances décrites comme limitées. |
| Impact visuel | + | − | Le parc flottant est limité à 44 cm au-dessus de l’eau. Les panneaux du parc au sol, inclinés à 30°, sont plus visibles. |
| Maintenance | − | + | Les passerelles flottantes et l’humidité compliquent l’accès et les interventions. |

**Le parc flottant est le moins impactant selon les critères du DR3.** Il présente des avantages pour la production par temps chaud, la préservation des terres et l’insertion visuelle. L’accès pour la maintenance reste à l’avantage du parc au sol.

### Q1.6

#### Solution

**Le parc flottant réduit les émissions liées à la production électrique dans la comparaison avec le mix du DT1**, dont une partie est issue de combustibles fossiles. La réduction estimée dépasse, dans ce calcul, les 12 t/an demandées par le DT3. Le projet valorise aussi le plan d’eau tout en épargnant des terres cultivables.

Ce gain doit être apprécié avec les impacts locaux. L’ombre des îlots réduit la lumière reçue par une partie du lac, d’où la limite de recouvrement destinée à préserver le biotope. Le bilan du DT1 porte sur la production d’électricité. Un bilan de cycle de vie inclurait également la fabrication, le transport et la fin de vie des équipements.

## Partie 2 — Comment optimiser la production d’énergie électrique dans l’espace disponible du plan d’eau ?

### Q2.1

#### Solution

Le DT5 donne une puissance nominale de 425 Wc par SPR-Max3-425. Avec $N$ panneaux de puissance crête unitaire $P_{\mathrm{un}}$,

$$P_c=N P_{\mathrm{un}}$$

$$P_c=34\,000\times 425\ \mathrm{Wc}$$

$$\boxed{P_c=14{,}45\ \mathrm{MWc}}$$

### Q2.2

#### Solution

Le DT4 garantit une puissance minimale de 92,0 % de la puissance nominale à 25 ans.

$$P_{C25,\min}=0{,}92P_c$$

$$\boxed{P_{C25,\min}=13{,}294\ \mathrm{MWc}}$$

Le DT3 impose au moins 13 MWc après 25 ans de fonctionnement. **La puissance garantie satisfait cette exigence**, avec une marge d’environ 0,29 MWc.

### Q2.3

#### Solution

Sur le DR4, en fonctionnement de jour, orienter les flèches dans le sens **chaîne de panneaux → onduleur → transformateur → poste de livraison → réseau de distribution**. Orienter également la dérivation **poste de livraison → auxiliaire** pour l’alimentation des auxiliaires.

### Q2.4

#### Solution

| Liaison de jour du DR4 | Identifiant du flux |
|---|---|
| Chaîne de panneaux → onduleur | Énergie électrique DC BT |
| Onduleur → transformateur | Énergie électrique AC BT |
| Transformateur → poste de livraison | Énergie électrique AC HTA |
| Poste de livraison → réseau de distribution | Énergie électrique AC HTA |
| Poste de livraison → auxiliaire | Énergie électrique AC BT, déjà indiqué |

**L’onduleur convertit le courant continu des panneaux en courant alternatif** compatible avec la chaîne d’injection. Le transformateur élève ensuite la tension alternative de 400 V à 20 kV.

### Q2.5

#### Solution

Cocher **silicium monocristallin** d’après le DT5 et **à l’air libre** d’après le montage sur flotteurs. Pour la rangée, la puissance crête entrée dans le logiciel est la somme des puissances crêtes des 20 modules.

$$P_{\text{rangée}}=N_{\text{rangée}}P_{\mathrm{un}}$$

$$P_{\text{rangée}}=20\times 0{,}425\ \mathrm{kWc}$$

Les valeurs à inscrire au DR5 sont **8,50 kWc**, **11° d’inclinaison** et **15° d’azimut**. Le DT8 situe l’orientation du côté est du sud. Avec une saisie comptée positivement du sud vers l’ouest, cette orientation se note −15°.

### Q2.6

#### Solution

Au DT8, la case « Total » de la colonne $E_m$ donne l’énergie à reporter dans la colonne 11° du DR6.

$$\boxed{E_{\mathrm{an}}=10\,002{,}5\ \mathrm{kWh}}$$

### Q2.7

#### Solution

La figure 4 cote $D_p$ en centimètres. On lit donc les valeurs 158, 205 et 251 du DR6 comme des centimètres et on les convertit en mètres pour calculer le ratio demandé.

$$R_A=\frac{E_{\mathrm{an}}}{D_p}$$

| Inclinaison | $D_p$ (m) | $E_{\mathrm{an}}$ (kWh) | $R_A$ (kWh·m⁻¹) |
|---|---:|---:|---:|
| 11° | 1,58 | 10 002,5 | **6 330,7** |
| 22° | 2,05 | 12 673 | **6 182,0** |
| 35° | 2,51 | 13 053 | **5 200,4** |

La ligne du DR6 porte toutefois le libellé « m ». L’application littérale de ce libellé donnerait 63,31, 61,82 et 52,00 kWh·m⁻¹, dans le même ordre.

### Q2.8

#### Solution

L’inclinaison et l’azimut modifient l’irradiation reçue par chaque rangée. L’espacement influe sur les ombres entre rangées et sur le nombre de rangées implantables. **Parmi les configurations du DR6, l’inclinaison de 11° associée au plus faible espacement maximise l’énergie annuelle par mètre de plan d’eau mesuré perpendiculairement aux rangées.** La rangée à 35° donne le plus d’énergie isolément et demande davantage d’espace.

## Partie 3 — Comment maintenir des modules photovoltaïques en surface d’un plan d’eau en toute sécurité et en minimisant les impacts environnementaux ?

### Q3.1

#### Solution

- **Solution 2, sur pilotis** — sous le plancher, inscrire **Pilotis**, puis **Fond de l’étang** dans le bloc extérieur.
- **Solution 3, suspendue** — sous les fixations, inscrire **Plancher**. Entre les câbles et les rives, inscrire **Piliers**.

### Q3.2

#### Solution

Le rectangle du DT10 a pour longueur 1,812 m. Sa largeur est la somme des cotes de 1,046 m et 0,758 m.

$$S=L_{\mathrm{rect}}\,l_{\mathrm{rect}}$$

$$S=1{,}812(1{,}046+0{,}758)\ \mathrm{m^2}$$

$$\boxed{S=3{,}268848\ \mathrm{m^2}}$$

Le dessin comporte deux ouvertures du type $S_1$ et quatre du type $S_2$. Leurs aires unitaires valent respectivement $0{,}063248\ \mathrm{m^2}$ et $0{,}035140\ \mathrm{m^2}$.

$$S_m=S-2S_1-4S_2$$

$$\boxed{S_m=3{,}001792\ \mathrm{m^2}}$$

$$S_{mt}=34\,000S_m$$

$$\boxed{S_{mt}\approx 102\,061\ \mathrm{m^2}}$$

La surface de masque totale vaut environ **10,21 ha**.

### Q3.3

#### Solution

L’ombre des panneaux limite le réchauffement de l’eau sur la portion couverte. Les flotteurs réduisent la surface d’échange entre l’eau et l’air. **Ces effets limitent l’évaporation du plan d’eau.**

### Q3.4

#### Solution

La surface d’appui est le rectangle extérieur de dimensions $L$ et $l$, diminué de l’ouverture. Celle-ci est constituée d’un rectangle de côtés $a$ et $d$ et de deux demi-disques de diamètre $d$.

$$S_a=Ll-ad-\pi\left(\frac d2\right)^2$$

$$S_a=\left(1{,}890\times0{,}980-0{,}631\times0{,}315-\pi\left(\frac{0{,}315}{2}\right)^2\right)\mathrm{m^2}$$

$$\boxed{S_a\approx 1{,}58\ \mathrm{m^2}}$$

### Q3.5

#### Solution

À l’équilibre, la poussée de l’eau compense le poids de l’ensemble. Le volume d’eau déplacé est $S_a h_i$.

$$mg=\rho g S_a h_i$$

$$h_i=\frac{m}{\rho S_a}$$

Avec $m$ de 34,4 kg, $\rho$ de 1 000 kg·m⁻³ et $S_a$ de 1,60 m² comme demandé, on obtient

$$\boxed{h_i=21{,}5\ \mathrm{mm}}$$

### Q3.6

#### Solution

L’immersion de 21,5 mm est inférieure à l’épaisseur de 150 mm du flotteur. La hauteur émergée est

$$h_{\text{émergée}}=(150-21{,}5)\ \mathrm{mm}$$

$$\boxed{h_{\text{émergée}}=128{,}5\ \mathrm{mm}}$$

**La structure reste en surface dans les conditions de l’équilibre étudié.**

## Partie 4 — Comment stabiliser la position de la centrale sur le lac ?

### Q4.1

#### Solution

La ligne « rafale maximale de vent » du DT11, dans la colonne « Année », donne **33,7 m·s⁻¹**, soit environ 121 km·h⁻¹.

### Q4.2

#### Solution

Dans le DT12, on reporte 33,7 m·s⁻¹ en abscisse, puis on lit l’ordonnée du point de la courbe correspondant à cette vitesse. Pour l’îlot Sud sollicité suivant la direction Nord-Ouest, la lecture donne

$$\boxed{F_v\approx 210\ \mathrm{kN}}$$

### Q4.3

#### Solution

**6 404 N·m est la plus grande valeur tabulée inférieure au couple d’essai de 6 700 N·m.** Employer cette ligne donne une résistance prudente. La ligne suivante suppose un couple de pose de 7 294 N·m.

### Q4.4

#### Solution

Dans le DT13, à la ligne 6 404 N·m et dans la colonne de capacité en tension du modèle L5K-200, on relève

$$\boxed{T_{\mathrm{A\,L5K}}=47{,}3\ \mathrm{kN}}$$

### Q4.5

#### Solution

Pour un pieu incliné de 12° par rapport à l’horizontale, on projette la résistance axiale dans la direction horizontale.

$$T_{\mathrm{H\,L5K}}=T_{\mathrm{A\,L5K}}\cos(12^\circ)$$

$$\boxed{T_{\mathrm{H\,L5K}}\approx 46{,}27\ \mathrm{kN}}$$

Le nombre entier $n$ de pieux doit vérifier

$$n T_{\mathrm{H\,L5K}}\geq F_v$$

Le quotient $F_v/T_{\mathrm{H\,L5K}}$ vaut environ 4,54. Quatre pieux reprennent environ 185 kN et cinq environ 231 kN. **Il faut au minimum 5 pieux L5K-200** dans la configuration étudiée.

## Partie 5 — Comment structurer le réseau de communication ?

### Q5.1

#### Solution

D’après le DT7, la centrale transmet au SCADA **un flux d’informations numérisées sur la production électrique** destiné à la supervision de l’installation.

### Q5.2

#### Solution

Les équipements locaux appartiennent au sous-réseau **172.16.64.0/27**. Les adresses attribuables vont de 172.16.64.1 à 172.16.64.30, avec l’adresse de diffusion en 172.16.64.31. On peut attribuer **172.16.64.5/27** à la caméra 2 si cette adresse est libre sur le site. Le DNS est en .2, la station météo en .6 et la passerelle du LAN en .30.

### Q5.3

#### Solution

La figure 8 représente **trois clients** du LAN, les deux caméras et la station météo. On y voit aussi un serveur DNS et une interface de routeur, soit cinq équipements reliés au LAN sur le dessin. Le schéma est partiel. Le préfixe /27 laisse cinq bits d’hôte et permet $2^5-2$ adresses attribuables, soit **30 hôtes au total** ou **28 adresses pour des clients** si le DNS et la passerelle sont les seules autres adresses réservées.

- Le **LAN** est le réseau local Ethernet reliant les équipements sur le site de la centrale.
- Le **WAN** est le réseau étendu relié à Internet du côté externe du routeur. L’interface indiquée en 203.0.113.1/30 appartient à un sous-réseau distinct.

## Partie enseignement spécifique — Systèmes d’information et numérique

## Partie A — Le choix du capteur d’irradiance est-il judicieux ?

### QA.1

#### Solution

L’entrée physique du SR20-D2 est l’irradiance reçue dans le plan du capteur. Le DTS1 indique une **sortie analogique en courant de 4 à 20 mA pour une irradiance de 0 à 1 600 W·m⁻²**. La sortie **numérique Modbus RTU sur RS-485** transmet l’irradiance et la température du boîtier.

### QA.2

#### Solution

Sur le DRS1, placer les deux points suivants et les relier par un segment croissant.

| Irradiance $E$ (W·m⁻²) | Courant $I_c$ (mA) |
|---:|---:|
| 0 | 4 |
| 1 600 | 20 |

Sur la plage de mesure, l’expression numérique avec $I_c$ en mA et $E$ en W·m⁻² est

$$\boxed{I_c(E)=4+\frac{20-4}{1\,600}E}$$

### QA.3

#### Solution

Pour l’irradiance de 825 W·m⁻², la caractéristique donne

$$I_c(E_1)=\left(4+\frac{16}{1\,600}\times825\right)\mathrm{mA}$$

$$I_c(E_1)=12{,}25\ \mathrm{mA}$$

Le voltmètre mesure la tension aux bornes de la résistance de 120 Ω, donnée par la loi d’Ohm.

$$U_e=RI_c$$

$$\boxed{U_e=1{,}47\ \mathrm{V}}$$

Le courant maximal de la plage est de 20 mA, atteint pour 1 600 W·m⁻².

$$U_{e,\max}=R I_{c,\max}$$

$$\boxed{U_{e,\max}=2{,}40\ \mathrm{V}}$$

### QA.4

#### Solution

**Le capteur convient pour mesurer l’irradiance reçue par un module**, lorsqu’il est placé dans son plan et que l’irradiance est dans la plage du capteur. Avec la résistance de 120 Ω, la chaîne fournit, de 0 à 1 600 W·m⁻², une tension de 0,48 à 2,40 V qu’un voltmètre de calibre adapté peut acquérir. L’irradiance ainsi mesurée donne une référence pour apprécier si la production du module est cohérente.

## Partie B — Comment transmettre l’information de température dans la zone photovoltaïque ?

### QB.1

#### Solution

Sur le DRS2, les deux capteurs se raccordent en dérivation sur les mêmes conducteurs et sont alimentés en parallèle.

| Borne du maître, du bus ou de l’alimentation | Bornes des deux pyranomètres |
|---|---|
| RS-485 B/B′ | Donnée + de chaque capteur |
| RS-485 A/A′ | Donnée − de chaque capteur |
| +10 V | Alimentation + de chaque capteur |
| 0 V, relié à « Commun » | Alimentation − de chaque capteur |

Prolonger le blindage représenté au DRS2 jusqu’à la borne « écran » du deuxième capteur. Le « Commun » est la référence de potentiel du bus, raccordée à la terre en un point côté maître selon le DTS2a.

### QB.2

#### Solution

**La transmission est half-duplex.** Le maître émet la requête et libère la paire. L’esclave adressé émet ensuite sa réponse sur les deux mêmes fils. Les deux sens de communication sont utilisés à tour de rôle.

### QB.3

#### Solution

L’esclave interrogé est le pyranomètre n° 2, d’adresse **[40]H** dans la requête et dans la réponse. La lecture d’un registre renvoie deux octets de données, donc le champ « nombre d’octets renvoyés » vaut **[02]H**.

On obtient les lignes suivantes en reportant les trois valeurs dans le DRS3, dont les CRC sont reproduits tels qu’imprimés.

```text
Requête    [40] [03] [00] [06] [00] [01] [6B] [1A]
Réponse    [40] [03] [02] [08] [C2] [44] [FF]
```

### QB.4

#### Solution

L’octet C2 s’écrit 1100 0010 en binaire, poids fort à gauche. Le poids faible passe en premier sur la liaison. Les données contiennent trois bits à 1, donc le bit de parité paire vaut 1.

| Temps de gauche à droite | Repos | Start | b₀ | b₁ | b₂ | b₃ | b₄ | b₅ | b₆ | b₇ | Parité | Stop |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Niveau logique | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 |

Sur le DRS4, maintenir chaque niveau pendant une durée de bit et faire les transitions aux limites des cases. La ligne reste à 1 après le stop jusqu’au prochain start.

### QB.5

#### Solution

Un octet de données est transmis avec un bit de start, huit bits de données, un bit de parité et un bit de stop, soit **11 bits transmis**. Au débit $v_b$ de 19 200 bit/s, la durée d’émission d’un octet est

$$T=\frac{N}{v_b}$$

$$\boxed{T\approx0{,}573\ \mathrm{ms}}$$

La réponse compte sept octets (adresse, fonction, nombre d’octets, deux octets de données et deux de CRC), soit 77 bits sur la liaison.

$$D_R=\frac{7N}{v_b}$$

$$\boxed{D_R\approx4{,}01\ \mathrm{ms}}$$

### QB.6

#### Solution

L’octet de poids fort vaut 8 en décimal. L’octet de poids faible C2 vaut 194 en décimal. Le registre se lit donc 08C2 en hexadécimal.

$$n=8\times256+194$$

$$n=2\,242$$

Avec une résolution de 0,01 °C par unité du registre,

$$T_B=n\times0{,}01\ ^\circ\mathrm{C}$$

$$\boxed{T_B=22{,}42\ ^\circ\mathrm{C}}$$

### QB.7

#### Solution

Il s’agit d’une **transmission série asynchrone Modbus RTU, sur un bus RS-485 à paire différentielle partagée, en half-duplex à 19 200 bit/s**. Le maître lance des requêtes adressées auxquelles répond le capteur concerné. Le format est 8E1 (huit bits de données, parité paire, un bit de stop) avec un bit de start. Le CRC sert au contrôle de la trame.

## Partie C — Comment identifier un problème de production électrique sur un module photovoltaïque ?

### QC.1

#### Solution

Pour chaque niveau d’irradiance du DTS3, relever l’ordonnée au maximum de la courbe puissance-tension et placer le point correspondant sur le DRS5.

| $E$ (W·m⁻²) | 0 | 200 | 400 | 600 | 800 | 1 000 |
|---|---:|---:|---:|---:|---:|---:|
| $P_a$ (W), lecture approchée | 0 | 75 | 160 | 235 | 320 | 395 |

Les points sont proches d’une droite passant par l’origine. On trace cette droite d’ajustement. **Dans ce modèle, $P_a$ est approximativement proportionnelle à $E$**.

$$P_a\approx kE$$

$$k\approx0{,}395\ \mathrm{m^2}$$

### QC.2

#### Solution

Les trois champs à compléter au DRS6 sont **« Mesurer $I_p$ »**, **« $U_p\times I_p$ »** et **« $P_p<0{,}90P_a$ »**. L’algorithme complet est le suivant.

```text
Lire Int
Tant que Int est différent de 1
    Lire Int
Fin tant que
Mesurer E
Mesurer Ip
Mesurer Up
Pa ← E × k
Pp ← Up × Ip
Si Pp < 0,90 × Pa
    Afficher « Production trop faible »
Fin si
```

### QC.3

#### Solution

Pour un écart de température $\Delta T$ de 10 °C à irradiance identique, la perte relative est de 3,6 %. La valeur absolue du coefficient de température, par degré, vaut 0,0036.

$$\Delta P_{\mathrm{perdue}}=P_{a25}\times0{,}0036\times\Delta T$$

$$\boxed{\Delta P_{\mathrm{perdue}}=14{,}22\ \mathrm{W}}$$

$$P_{a35}=P_{a25}-\Delta P_{\mathrm{perdue}}$$

$$\boxed{P_{a35}=380{,}78\ \mathrm{W}}$$

$$P_{\mathrm{seuil},35}=0{,}90P_{a35}$$

$$\boxed{P_{\mathrm{seuil},35}\approx342{,}70\ \mathrm{W}}$$

### QC.4

#### Solution

La puissance d’un module en bon état varie avec l’irradiance et la température de ses cellules. Une irradiance faible ou des cellules plus chaudes peuvent donc expliquer une faible puissance. **Pour détecter une sous-production, on compare la mesure à la puissance attendue dans les conditions réelles d’irradiance et de température.**

## Partie D — Comment surveiller le site 24h sur 24 ?

### QD.1

#### Solution

On mesure les demi-diamètres horizontaux des cercles de portée et la barre d’échelle sur le même agrandissement. Pour un rendu où la barre de 500 m mesure environ 137 pixels, les demi-diamètres valent environ 145 pixels pour la caméra 1 et 218 pixels pour la caméra 2.

$$R_i=500\ \mathrm{m}\times\frac{\text{demi-diamètre mesuré du cercle }i}{\text{longueur mesurée de la barre}}$$

$$\boxed{R_1\approx530\ \mathrm{m}}$$

$$\boxed{R_2\approx800\ \mathrm{m}}$$

### QD.2

#### Solution

Les caméras étant identiques, chacune doit assurer les deux fonctions jusqu’au plus grand rayon, soit environ 800 m. Dans le DTS5, l’objectif de 35 mm reconnaît un véhicule jusqu’à 686 m. Celui de 50 mm détecte un humain jusqu’à 1 471 m et reconnaît un véhicule jusqu’à 980 m. Le 50 mm est la plus petite focale du tableau qui satisfait les deux exigences.

**Installer deux caméras de référence DH-TPC-BF8621P/N-B50Z45.**

### QD.3

#### Solution

Pour une image de largeur $L$ et de hauteur $H$ exprimées en pixels, codée sur trois octets par pixel, le poids vaut

$$m_{\mathrm{image}}=3LH\ \mathrm{octets}$$

$$m_{\mathrm{image}}=3\times1\,280\times1\,024\ \mathrm{octets}$$

$$\boxed{m_{\mathrm{image}}=3{,}93216\ \mathrm{Mo}}$$

### QD.4

#### Solution

À 25 images par seconde, le débit brut est de 98,304 Mo/s. Le débit comprimé s’obtient en divisant le débit brut par le facteur de compression $r$ de 110.

$$D_{\text{vidéo}}=\frac{m_{\mathrm{image}} f_{\mathrm{image}}}{r}$$

$$\boxed{D_{\text{vidéo}}\approx0{,}894\ \mathrm{Mo/s}}$$

### QD.5

#### Solution

Une carte de 256 Go contient 256 000 Mo. La durée d’enregistrement par caméra est le quotient de cette capacité par le débit vidéo comprimé de la caméra.

$$t_{\mathrm{enr}}=\frac{C}{D_{\text{vidéo}}}$$

$$t_{\mathrm{enr}}\approx286\,458\ \mathrm{s}$$

$$\boxed{t_{\mathrm{enr}}\approx79{,}6\ \mathrm{h}}$$

### QD.6

#### Solution

**Les caméras permettent la surveillance de jour et de nuit dans les conditions de l’étude.** Le canal thermique fonctionne aussi de nuit et le DTS5 prévoit une fonction de détection d’incendie avec alarme. Chaque carte peut enregistrer environ 79,6 h en continu au débit calculé, ce qui couvre 24 h. Lorsque la carte est pleine, la surveillance en direct reste possible. Pour continuer à enregistrer, on peut transférer les vidéos vers un autre support ou enregistrer en boucle en remplaçant les vidéos les plus anciennes.

## Bilan

Avec les hypothèses du sujet, le parc épargne environ 16,58 ha cultivables, recouvre 43,5 % du lac et satisfait l’exigence de 13 MWc à 25 ans. La configuration à 11° optimise le ratio de production des rangées, les flotteurs émergent à l’équilibre et cinq pieux suffisent pour la sollicitation étudiée sur l’îlot Sud.

La supervision compare la puissance mesurée à une référence liée à l’irradiance et à la température. Les trames Modbus RTU assurent la remontée des mesures et les caméras retenues disposent d’environ 79,6 h de stockage local chacune au débit estimé.
