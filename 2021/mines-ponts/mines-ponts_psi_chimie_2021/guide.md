# Mines-Ponts PSI — Chimie 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Chimie du concours Mines-Ponts, filière PSI, session 2021 : **1 h 30, calculatrice interdite**, énoncé de 5 pages en 5 parties indépendantes et **23 questions**, toutes centrées sur l'élément **strontium** (un même fil conducteur : structure de l'atome, du cristal et des espèces en solution, désintégration du ⁹⁰Sr, thermodynamique de SrCO₃, et une application électrochimique originale, la « batterie nucléaire à eau »).

**Découpage et notions mobilisées** :

- **A) Structure électronique (Q1–Q3)** : configuration électronique (règle de Klechkowski, cœur de gaz noble), énergies d'ionisation, schéma de Lewis et formes de résonance ;
- **B) Cristallographie (Q4–Q6)** : réseau CFC, sites tétraédriques, coordinence, contact ionique et rayon ionique ;
- **C) Cinétique (Q7–Q9)** : désintégration β⁻, loi de décroissance d'ordre 1, demi-vie, activité en Bq ;
- **D) Thermodynamique du carbonate de strontium (Q10–Q16)** : diagramme de prédominance acide/base, $\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ$ et $\ln K = -\Delta_r G^\circ/RT$, produit de solubilité, loi de Henry, relation de Van't Hoff, combinaison de constantes d'équilibre ;
- **E) Batterie nucléaire à base d'eau (Q17–Q23)** : montage à trois électrodes et potentiostat, pile à combustible alcaline, équilibrage en milieu basique, formule de Nernst, surtensions, courbes intensité–potentiel, loi de Faraday.

**Difficulté et gestion du temps** : 23 questions en 90 minutes, soit environ 4 minutes par question — il faut avancer sans se bloquer. Les questions rapides et sûres : Q1–Q3, Q4, Q7, Q10, Q12, Q14, Q18, Q20 (calcul direct), Q23. Les questions qui demandent plus de soin : Q11 (calcul thermodynamique complet), Q15–Q16 (combinaison d'équilibres, puis racine cubique), Q21 (allure des courbes). **Questions abordables à ne pas laisser passer** : Q1–Q3, Q7–Q8, Q10, Q12, Q14, Q18, Q20, Q22.

**Limite de la source** : les documents 1 et 2 (schéma du dispositif nucléaire et schéma de la pile AFC) sont des images non lisibles dans l'extraction texte. Pour Q17 et Q19, la méthode et les conclusions indépendantes de la lecture de la figure sont données ; aucun détail propre à l'image n'est inventé (voir la revue).

## A) Structure électronique

Cette partie fixe les espèces chimiques de tout le sujet. **Rappel de cours** : la règle de Klechkowski remplit les sous-couches par $n+\ell$ croissants, et à $n+\ell$ égal par $n$ croissant ; un cœur de gaz noble (dernière couche pleine) est particulièrement stable ; les éléments d'une même colonne ont la même configuration de valence et des propriétés chimiques voisines.

### Q1
> [!INDICATION]
> Lire $Z$ sur la position dans la classification (5ᵉ ligne, 2ᵉ colonne), puis remplir jusqu'à $Z$ en partant du cœur $[\mathrm{Kr}]$.

> [!INDICATION]
> L'élément juste au-dessus appartient à la même colonne, une période plus haut : lequel, et quelle configuration ?

> [!INDICATION]
> Pour la substitution Sr/Ca : comparer les configurations de valence, les charges des ions formés et les rayons ioniques ; penser au minéral de l'os (hydroxyapatite).

#### Solution
$Z = 38$ : après le cœur $[\mathrm{Kr}]$ (36 électrons), il reste 2 électrons placés dans $5s$ :

$$\boxed{\mathrm{Sr} : [\mathrm{Kr}]\,5s^2}$$

L'élément au-dessus est le **calcium** ($Z = 20$) :

$$\boxed{\mathrm{Ca} : [\mathrm{Ar}]\,4s^2}$$

Même colonne donc même valence $ns^2$ et mêmes ions $\mathrm{M^{2+}}$ ; les rayons ioniques sont voisins ($\mathrm{Sr^{2+}} \approx 118$ pm, $\mathrm{Ca^{2+}} \approx 100$ pm en coordinence 6). Dans l'os, $\mathrm{Sr^{2+}}$ occupe les sites de $\mathrm{Ca^{2+}}$ (même charge) et y est retenu par les métabolismes du calcium : il s'y substitue et provoque des troubles osseux.

### Q2
> [!INDICATION]
> Quels électrons partent le plus facilement ? Quelle configuration reste-t-il alors ?

> [!INDICATION]
> Comparer l'énergie à fournir pour arracher un 3ᵉ électron (cœur $4p$ plein) à celle des deux premiers.

#### Solution
Perdre les deux électrons $5s$ laisse le cœur $[\mathrm{Kr}]$ (gaz noble, très stable) ; la troisième ionisation casserait ce cœur plein et coûte beaucoup plus cher. D'où :

$$\boxed{\mathrm{Sr^{2+}} : [\mathrm{Kr}]}$$

le degré $+2$ est quasi exclusif.

> [!METHODE]
> Pour prévoir l'ion stable d'un élément : compter les électrons de valence et chercher la configuration de gaz noble la plus proche.

### Q3
> [!INDICATION]
> Dénombrer les électrons de valence de $\mathrm{CO_3^{2-}}$ (4 pour C, 6 par O, + 2 pour la charge).

> [!INDICATION]
> Placer C au centre, répartir les doublets pour satisfaire l'octet de chaque atome, puis calculer les charges formelles de chaque structure limite.

> [!INDICATION]
> La double liaison peut être placée sur chacun des trois oxygènes : écrire les trois formes et conclure sur l'hybride de résonance (géométrie, ordre de liaison).

#### Solution
24 électrons de valence = 12 doublets. Trois formes de résonance équivalentes, la double liaison $\mathrm{C=O}$ passant successivement sur chaque oxygène :

```text
     O               O⁻              O⁻
     ‖               |               |
  ⁻O—C—O⁻   ⇄   O═C—O⁻   ⇄   ⁻O—C═O
```

Charges formelles : C = 0, O doublement lié = 0, O simplement lié = $-1$ (total $-2$ ✓). L'hybride de résonance est **plan** (angles 120°) avec trois liaisons $\mathrm{C-O}$ équivalentes d'ordre $\frac{4}{3}$.

> [!PIEGE]
> Ne pas oublier les 2 électrons de la charge dans le décompte, et ne pas laisser une forme avec un carbone à 10 électrons : l'octet du carbone impose exactement une double liaison.

## B) Cristallographie

Le fluorure de strontium adopte la structure « fluorine » $\mathrm{CaF_2}$. **Rappel de cours** : dans un réseau CFC, il y a 4 entités par maille et 8 sites tétraédriques (positions $(\frac14,\frac14,\frac14)$ et translations) ; la coordinence d'un ion est le nombre de ses plus proches voisins de charge opposée ; deux ions sont au contact lorsque la distance qui les sépare vaut la somme de leurs rayons.

### Q4
> [!INDICATION]
> Combien de $\mathrm{Sr^{2+}}$ dans une maille CFC (coins et faces) ? Combien de sites tétraédriques offre un réseau CFC ?

> [!INDICATION]
> Quelle stœchiométrie impose $\mathrm{SrF_2}$ ? La neutralité de la maille est-elle alors assurée ?

#### Solution
Maille CFC de cations : $8\times\frac18 + 6\times\frac12 = 4$ ions $\mathrm{Sr^{2+}}$ ; le réseau CFC offre **8 sites tétraédriques**. $\mathrm{SrF_2}$ exige 8 $\mathrm{F^-}$ par maille, et $4\times(+2) + 8\times(-1) = 0$ : **les 8 sites tétraédriques sont tous occupés** (les sites octaédriques restent vides).

### Q5
> [!INDICATION]
> Écrire les coordonnées des $\mathrm{Sr^{2+}}$ (CFC) puis des 8 sites tétraédriques de type $(\frac14,\frac14,\frac14)$.

> [!INDICATION]
> Coordinence de $\mathrm{Sr^{2+}}$ : combien de $\mathrm{F^-}$ aux sommets du cube dont le $\mathrm{Sr^{2+}}$ est le centre ? Et pour $\mathrm{F^-}$ ?

#### Solution
```text
Sr²⁺ (réseau CFC) : coins (0,0,0) et centres de faces
                   (½,½,0), (½,0,½), (0,½,½), + translations du réseau
F⁻ (8 sites tétraédriques) :
   (¼,¼,¼), (¾,¾,¼), (¾,¼,¾), (¼,¾,¾),
   (¾,¾,¾), (¼,¼,¾), (¼,¾,¼), (¾,¼,¼)
```

Coordinence de $\mathrm{Sr^{2+}}$ : **8** (cubique, les 8 $\mathrm{F^-}$ des huitièmes de cube) ; coordinence de $\mathrm{F^-}$ : **4** (tétraédrique, les 4 $\mathrm{Sr^{2+}}$ les plus proches).

> [!METHODE]
> Dans une structure ionique, la coordinence se lit directement sur la maille : compter les voisins de charge opposée à distance minimale.

### Q6
> [!INDICATION]
> Où se trouve le contact $\mathrm{Sr^{2+}}$–$\mathrm{F^-}$ dans la maille ? (indice : coin $(0,0,0)$ et site $(\frac14,\frac14,\frac14)$)

> [!INDICATION]
> Exprimer cette distance en fonction de $a$, égaler à $r + R$, et isoler $r$.

#### Solution
Le contact se fait le long de la diagonale du huitième de cube, de longueur $\frac{\sqrt3}{4}a$ :

$$r + R = \frac{\sqrt{3}}{4}\,a$$

$$r = \frac{\sqrt{3}\times 576}{4} - 132 = 144\sqrt{3} - 132 \approx 249{,}4 - 132$$

$$\boxed{r \approx 117\ \mathrm{pm}}$$

> [!PIEGE]
> Le contact n'est pas sur l'arête (où les $\mathrm{F^-}$ ne se touchent pas le cation) mais sur la diagonale du petit cube : c'est $\frac{\sqrt3}{4}a$, pas $\frac{a}{2}$.

## C) Cinétique

Le ⁹⁰Sr se désintègre par émission $\beta^-$ avec une demi-vie de 30 ans. **Rappel de cours** : pour une réaction nucléaire d'ordre 1, $A(t) = A_0 e^{-\lambda t}$ avec $\lambda = \ln 2/t_{1/2}$ ; l'activité s'exprime en becquerels (1 Bq = 1 désintégration par seconde) ; $A(t) = A_0/2$ après une demi-vie.

### Q7
> [!INDICATION]
> Une désintégration $\beta^-$ conserve le nombre de masse $A$ et augmente $Z$ de 1 : quelles particules sont émises (électron, antineutrino) ?

#### Solution
$Z(\mathrm{Sr}) = 38$ et $A = 90$ (52 neutrons) ; l'yttrium a $Z = 39$ :

$$\boxed{{}^{90}_{38}\mathrm{Sr} \longrightarrow {}^{90}_{39}\mathrm{Y} + {}^{0}_{-1}\mathrm{e}^{-} + \bar{\nu}}$$

### Q8
> [!INDICATION]
> Écrire $A(t) = A_0 e^{-\lambda t}$ avec $\lambda = \ln2/t_{1/2}$.

> [!INDICATION]
> Combien d'années entre 1986 et 2016 ? Combien de demi-vies cela représente-t-il ?

#### Solution
$2016 - 1986 = 30$ ans $= t_{1/2}$ : l'activité est divisée par 2.

$$A(2016) = \frac{A_0}{2} = \frac{8\,000\ \mathrm{TBq}}{2}$$

$$\boxed{A(2016) \approx 4\,000\ \mathrm{TBq} = 4\times 10^{15}\ \mathrm{Bq}}$$

### Q9
> [!INDICATION]
> Exprimer $t$ en fonction de $\ln(A_0/A)$ et de $\lambda$ ; poser le rapport $A_0/A$ avec $A_0 = 8\times10^{15}$ Bq et $A = 8\times10^3$ Bq.

> [!INDICATION]
> Utiliser $\ln 10 \approx 2{,}3$ pour évaluer $\ln(10^{12})$, puis $t = \ln(A_0/A)/\lambda$.

#### Solution
$$e^{-\lambda t} = \frac{8\times10^3}{8\times10^{15}} = 10^{-12} \quad\Rightarrow\quad \lambda t = 12\ln 10 \approx 27{,}6$$

$$t = \frac{27{,}6\times 30}{\ln 2} \approx \frac{27{,}6\times 30}{0{,}69}$$

$$\boxed{t \approx 1{,}2\times 10^{3}\ \mathrm{ans}}$$

soit vers l'an $1986 + 1200 \approx 3200$ (environ 40 demi-vies : $t = t_{1/2}\log_2(10^{12})$).

> [!METHODE]
> Nombre de demi-vies pour passer de $A_0$ à $A$ : $n = \log_2(A_0/A)$, et $t = n\,t_{1/2}$ — souvent plus rapide que de repasser par $\lambda$.

## D) Thermodynamique du carbonate de strontium

Cette partie enchaîne diagramme de prédominance, calcul de constante d'équilibre par la thermodynamique, puis solubilité en eau pure et en milieu $\mathrm{CO_2}$. **Rappel de cours** : frontière acide/base à $\mathrm{pH} = \mathrm{p}K_a$ ; $\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ$ et $\ln K = -\Delta_r G^\circ/(RT)$ ; produit de solubilité $K_s$ de $\mathrm{SrCO_3(s) \rightleftharpoons Sr^{2+} + CO_3^{2-}}$ ; loi de Henry $[\mathrm{gaz\ dissous}] = K\,P_{gaz}$ ; Van't Hoff $\frac{d\ln K}{dT} = \frac{\Delta_r H^\circ}{RT^2}$ ; combinaison d'équilibres : les constantes se multiplient.

### Q10
> [!INDICATION]
> À quelle condition deux espèces acide/base conjuguées ont-elles même concentration ?

> [!INDICATION]
> Placer les deux $\mathrm{p}K_a$ (6,4 et 10,4) sur un axe des pH et conclure sur les zones de prédominance.

#### Solution
À la frontière, $\mathrm{pH} = \mathrm{p}K_a$ :

```text
pH :   0        6,4         10,4        14
       ├─────────┼────────────┼──────────┤
       CO₂,H₂O    HCO₃⁻        CO₃²⁻
```

$\mathrm{CO_2,H_2O}$ prédomine pour $\mathrm{pH} < 6{,}4$, $\mathrm{HCO_3^-}$ pour $6{,}4 < \mathrm{pH} < 10{,}4$, $\mathrm{CO_3^{2-}}$ pour $\mathrm{pH} > 10{,}4$.

### Q11
> [!INDICATION]
> Calculer $\Delta_r H^\circ$ puis $\Delta_r S^\circ$ de la dissolution à partir des données (attention aux signes : produits moins réactif).

> [!INDICATION]
> En déduire $\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ$ à 298 K, puis $\ln K_s = -\Delta_r G^\circ/(RT)$.

> [!INDICATION]
> Le rapport $\Delta_r G^\circ/(RT)$ vaut environ 21 : conclure avec l'approximation $\exp(-21) \approx 7{,}6\times10^{-10}$.

#### Solution
$$\Delta_r H^\circ = -546 - 677 + 1219 = -4\ \mathrm{kJ\cdot mol^{-1}}$$

$$\Delta_r S^\circ = -33 - 57 - 97 = -187\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$$

$$\Delta_r G^\circ = -4\,000 + 298\times 187 \approx +51\,700\ \mathrm{J\cdot mol^{-1}}$$

$$\ln K_s = -\frac{51\,700}{8{,}3\times 298} \approx -21$$

$$\boxed{K_s = e^{-21} \approx 7{,}6\times 10^{-10}\ \text{à } 298\ \mathrm{K}}$$

> [!PIEGE]
> $\Delta_r S^\circ$ est **négative** (un solide se dissout en deux ions aqueux, plus ordonné que le solide ? non : ici le bilan entropique global est négatif à cause du terme solide) — c'est $\Delta_r H^\circ - T\Delta_r S^\circ$ avec le signe de $-T\Delta_r S^\circ$ **positif** qui rend $\Delta_r G^\circ > 0$ et $K_s \ll 1$. Ne pas oublier le signe moins dans $\ln K = -\Delta_r G^\circ/RT$.

### Q12
> [!INDICATION]
> En eau pure, quelles égalités de concentrations la stœchiométrie de la dissolution impose-t-elle ?

> [!INDICATION]
> Exprimer $K_s$ en fonction de $s$ et conclure.

#### Solution
$[\mathrm{Sr^{2+}}] = [\mathrm{CO_3^{2-}}] = s$, donc $K_s = s^2$ :

$$s = \sqrt{K_s} = \sqrt{7{,}6\times10^{-10}}$$

$$\boxed{s \approx 2{,}8\times10^{-5}\ \mathrm{mol\cdot L^{-1}}}$$

(soit environ $4\times10^{-3}\ \mathrm{g\cdot L^{-1}}$).

### Q13
> [!INDICATION]
> Écrire la relation de Van't Hoff et donner le signe de $\Delta_r H^\circ$ de la dissolution (Q11).

#### Solution
$$\frac{d\ln K_s}{dT} = \frac{\Delta_r H^\circ}{RT^2} < 0$$

puisque $\Delta_r H^\circ = -4\ \mathrm{kJ\cdot mol^{-1}}$ : $K_s$ décroît quand $T$ augmente, donc **la solubilité diminue si on augmente la température** (dissolution exothermique ; Le Chatelier).

### Q14
> [!INDICATION]
> Appliquer la loi de Henry à l'équilibre $\mathrm{CO_2(g) \rightleftharpoons CO_2(aq)}$ : $[\mathrm{CO_2(aq)}] = K\,P_{\mathrm{CO_2}}$.

#### Solution
$$[\mathrm{CO_2,H_2O}] = 0{,}024\times 1{,}0\ \mathrm{bar}$$

$$\boxed{[\mathrm{CO_2,H_2O}] = 2{,}4\times10^{-2}\ \mathrm{mol\cdot L^{-1}}}$$

### Q15
> [!INDICATION]
> Quelle réaction faut-il ajouter à la dissolution pour obtenir $\mathrm{SrCO_3 + CO_2,H_2O \rightleftharpoons Sr^{2+} + 2HCO_3^-}$ ? Exprimer sa constante avec $K_{a1}$ et $K_{a2}$.

> [!INDICATION]
> Écrire $K'$ en fonction des concentrations à l'équilibre, puis exprimer $[\mathrm{HCO_3^-}]$ en fonction de $s' = [\mathrm{Sr^{2+}}]$.

#### Solution
On ajoute $\mathrm{CO_3^{2-} + CO_2,H_2O \rightleftharpoons 2HCO_3^-}$, de constante $\frac{K_{a1}}{K_{a2}} = 10^{10{,}4-6{,}4} = 10^4$ (car $K_{a1} = [\mathrm{H^+}][\mathrm{HCO_3^-}]/[\mathrm{CO_2}]$ et $K_{a2} = [\mathrm{H^+}][\mathrm{CO_3^{2-}}]/[\mathrm{HCO_3^-}]$) :

$$K' = K_s\times\frac{K_{a1}}{K_{a2}} = 7{,}6\times10^{-10}\times10^4$$

$$\boxed{K' = 7{,}6\times10^{-6}}$$

Avec $[\mathrm{Sr^{2+}}] = s'$ et $[\mathrm{HCO_3^-}] = 2s'$ :

$$K' = \frac{[\mathrm{Sr^{2+}}]\,[\mathrm{HCO_3^-}]^2}{[\mathrm{CO_2,H_2O}]} = \frac{4s'^3}{[\mathrm{CO_2,H_2O}]}$$

> [!METHODE]
> Pour combiner des équilibres : écrire la réaction visée comme somme d'autres, et multiplier les constantes. Ici la constante de la réaction « carbonate + CO₂ » vaut $K_{a1}/K_{a2}$, sans $K_e$ car l'eau n'apparaît pas.

### Q16
> [!INDICATION]
> Isoler $s'$ dans $K' = 4s'^3/[\mathrm{CO_2,H_2O}]$ avec $[\mathrm{CO_2,H_2O}]$ de Q14.

> [!INDICATION]
> Calculer la racine cubique de $4{,}56\times10^{-8}$, puis comparer $s'$ à $s$ de Q12 et interpréter (rôle du $\mathrm{CO_2}$ dissous, Le Chatelier).

#### Solution
$$s'^3 = \frac{K'\,[\mathrm{CO_2,H_2O}]}{4} = \frac{7{,}6\times10^{-6}\times2{,}4\times10^{-2}}{4} = 4{,}56\times10^{-8}$$

$$\boxed{s' \approx 3{,}6\times10^{-3}\ \mathrm{mol\cdot L^{-1}}}$$

**Commentaire** : $s' \approx 130\,s$. Le $\mathrm{CO_2}$ dissous acidifie le milieu et transforme $\mathrm{CO_3^{2-}}$ en $\mathrm{HCO_3^-}$ ; l'équilibre de dissolution est déplacé vers la droite (Le Chatelier) : $\mathrm{SrCO_3}$ est beaucoup plus soluble en eau chargée en $\mathrm{CO_2}$.

## E) Une batterie nucléaire à base d'eau

Dernière partie, électrochimie : un montage de voltampérométrie (document 1) puis une pile à combustible alcaline classique (document 2). **Rappel de cours** : montage à 3 électrodes (travail ET, auxiliaire CE, référence ER) piloté par un potentiostat ; en milieu basique, on équilibre les demi-équations avec $\mathrm{OH^-}$ et $\mathrm{H_2O}$ ; Nernst : $E = E^\circ - \frac{0{,}06}{n}\log Q$ à 298 K (ici $\frac{RT}{F}\ln 10 \approx 0{,}06$ V) ; f.é.m. $= E_{cathode} - E_{anode}$ ; une pile réelle débite sous une tension inférieure à la f.é.m. à cause des surtensions (activation, ohmique, concentration) ; loi de Faraday : $Q = n_e F$.

### Q17
> [!INDICATION]
> Dans un montage à 3 électrodes, qui porte le courant, qui sert de référence de potentiel, et sur quelle électrode trace-t-on la courbe $j(E)$ ?

> [!INDICATION]
> Quel appareil impose le potentiel de ET par rapport à ER et mesure le courant ? Comment procède-t-on expérimentalement (balayage de potentiel, courant stationnaire) ?

> [!INDICATION]
> Quel est le rôle de la source de ⁹⁰Sr dans la solution de KOH 1 M ? (radiolyse de l'eau)

#### Solution
- **ET** = électrode de **travail** ($\mathrm{TiO_2}$ nanostructuré/Pt) : c'est elle dont on trace la courbe intensité–potentiel. Le **potentiostat** impose $E_{\mathrm{ET}}$ par rapport à ER en balayant lentement cette différence de potentiel, et on mesure le courant stationnaire $j = I/S$ qui traverse ET (et CE) à chaque pas ;
- **CE** = **contre-électrode** (auxiliaire) : elle ferme le circuit et assure le passage du courant ;
- **ER** = **électrode de référence** : potentiel fixe et stable, courant quasi nul, elle sert de zéro de potentiel.

La source de $\mathrm{^{90}Sr}$ irradie la solution de KOH 1 M : la radiolyse de l'eau y produit des électrons solvatés $e^-_{aq}$, $\mathrm{H_2}$, $\mathrm{H_2O_2}$ et des radicaux ; l'électrode plasmonique collecte les électrons.

> [!METHODE]
> Retenir les trois rôles : ER = référence de potentiel (pas de courant), CE = passage du courant, ET = électrode étudiée. C'est le potentiostat qui découple la mesure de potentiel (ET–ER) de la mesure de courant (ET–CE).

### Q18
> [!INDICATION]
> En milieu alcalin, qui est oxydé (donneur d'électrons) et qui est réduit ? Écrire les deux demi-équations en équilibrant avec $\mathrm{OH^-}$ et $\mathrm{H_2O}$.

> [!INDICATION]
> Multiplier la demi-équation de $\mathrm{H_2}$ par 2 pour égaliser les électrons, puis sommer.

#### Solution
- anode (oxydation) : $\mathrm{H_2(g) + 2OH^- \rightarrow 2H_2O + 2e^-}$ ;
- cathode (réduction) : $\mathrm{O_2(g) + 2H_2O + 4e^- \rightarrow 4OH^-}$ ;
- bilan :

$$\boxed{\mathrm{2H_2(g) + O_2(g) \longrightarrow 2H_2O(l)}}$$

### Q19
> [!INDICATION]
> Sur le schéma, repérer les deux entrées de gaz (combustible et comburant) et l'électrolyte au centre : quelles sont les 4 espèces (2 gaz, eau formée, ions $\mathrm{OH^-}$) ?

> [!INDICATION]
> L'électrode alimentée en $\mathrm{H_2}$ est le siège de l'oxydation : c'est l'anode (pôle $-$). Celle alimentée en $\mathrm{O_2}$ est la cathode (pôle $+$).

#### Solution
Les espèces 1 à 4 sont $\mathrm{H_2}$, $\mathrm{O_2}$, $\mathrm{H_2O}$ et $\mathrm{OH^-}$ (électrolyte KOH) — la numérotation exacte se lit sur la figure du sujet (image non lisible dans l'extraction texte). Dans la lecture usuelle du schéma : **a = anode** (arrivée de $\mathrm{H_2}$, pôle $-$) et **b = cathode** (arrivée de $\mathrm{O_2}$, pôle $+$).

> [!PIEGE]
> Dans une pile, l'anode est toujours le siège de l'oxydation (pôle $-$ en décharge) : c'est l'électrode alimentée en combustible, pas celle où arrive $\mathrm{O_2}$.

### Q20
> [!INDICATION]
> Écrire la loi de Nernst du couple $\mathrm{O_2/H_2O}$ ($\mathrm{O_2 + 4H^+ + 4e^- \rightleftharpoons 2H_2O}$) à $P_{\mathrm{O_2}} = 1$ bar ; faire apparaître le pH.

> [!INDICATION]
> Même démarche pour $\mathrm{H^+/H_2}$ à $P_{\mathrm{H_2}} = 1$ bar. Calculer les deux potentiels à pH = 14, puis la f.é.m. $E = E_c - E_a$.

> [!INDICATION]
> Pourquoi la valeur réelle est-elle plus faible ? (surtensions données sur Pt, chute ohmique, transport)

#### Solution
$$E_c = E^\circ(\mathrm{O_2/H_2O}) - 0{,}06\,\mathrm{pH} = 1{,}23 - 0{,}84 = 0{,}39\ \mathrm{V}$$

$$E_a = E^\circ(\mathrm{H^+/H_2}) - 0{,}06\,\mathrm{pH} = 0{,}00 - 0{,}84 = -0{,}84\ \mathrm{V}$$

$$\boxed{E = E_c - E_a = 0{,}39 - (-0{,}84) = 1{,}23\ \mathrm{V}}$$

En réalité plus faible à cause des **surtensions** (0,5 V pour $\mathrm{O_2/H_2O}$, 0,1 V pour $\mathrm{H^+/H_2}$ sur platine), de la **chute ohmique** et des **surtensions de concentration**.

> [!METHODE]
> À 298 K, tout couple contenant $\mathrm{H^+}$ (ou $\mathrm{OH^-}$) avec $n$ électrons et $n$ protons voit son potentiel varier de $-0{,}06\,\mathrm{pH}$ — ici les deux couples, donc la f.é.m. ne dépend pas du pH.

### Q21
> [!INDICATION]
> Allure de la courbe $j(E)$ d'une électrode : potentiel d'équilibre à $j=0$, surtension d'activation quand on fait débiter, puis plateau de diffusion (courant limite).

> [!INDICATION]
> Tracer $U(j) = E_{cathode}(j) - E_{anode}(j)$ : valeur à $j=0$, valeur avec les surtensions, valeur en court-circuit. Quelles sont les valeurs caractéristiques ?

#### Solution
```text
E (V)
 0,39 ─┬─ cathode : surtension d'activation (−0,5 V) puis plateau de diffusion de O₂
       │
       │   pile : U(j) = E_cathode(j) − E_anode(j)
       │   1,23 V à j = 0 → ≈ 0,63 V en charge → 0 V en court-circuit
       │
−0,84 ─┴─ anode : surtension (+0,1 V) puis plateau de diffusion de H₂
       └────────────→ j
```

Potentiels caractéristiques : $E_c(j=0) = 0{,}39$ V, $E_a(j=0) = -0{,}84$ V, f.é.m. $1{,}23$ V ; en charge avec les surtensions, $U \approx 1{,}23 - 0{,}5 - 0{,}1 \approx 0{,}63$ V, puis chute vers 0 aux courants limites.

### Q22
> [!INDICATION]
> La tension à vide, c'est la tension à courant nul : que vaut $U(j=0)$ ?

> [!INDICATION]
> Commenter : dépendance au pH ? comparaison à la valeur mesurée en pratique (potentiels mixtes, crossover de $\mathrm{H_2}$).

#### Solution
$$\boxed{U_0 = E = 1{,}23\ \mathrm{V}}$$

Cette valeur ne dépend pas du pH (les deux couples se décalent ensemble de $-0{,}06$ V par unité de pH) : c'est la f.é.m. standard de la pile $\mathrm{H_2/O_2}$. En pratique, la tension à vide mesurée est inférieure (≈ 1,0 V) à cause des potentiels mixtes (courants d'échange locaux, diffusion de $\mathrm{H_2}$ à travers la membrane) qui activent partiellement les surtensions même à courant nul.

### Q23
> [!INDICATION]
> La charge débitée en 8 ans vaut $Q = I\times t$ (convertir les années en secondes) ; la quantité d'électrons vaut $n_e = Q/F$.

> [!INDICATION]
> Combien de moles d'électrons par mole de $\mathrm{O_2}$ à la cathode ? En déduire $n(\mathrm{O_2})$ puis le volume $V = n\,V_m$.

> [!INDICATION]
> Le rendement de 50 % intervient-il dans le bilan de matière à courant imposé ?

#### Solution
$$Q = 20\times10^{-6}\times 8\times365\times24\times3600 \approx 5{,}0\times10^{3}\ \mathrm{C}$$

$$n_e = \frac{Q}{F} \approx 5{,}2\times10^{-2}\ \mathrm{mol}, \qquad n(\mathrm{O_2}) = \frac{n_e}{4} \approx 1{,}3\times10^{-2}\ \mathrm{mol}$$

$$V(\mathrm{O_2}) = n(\mathrm{O_2})\,V_m \approx 1{,}3\times10^{-2}\times 25$$

$$\boxed{V(\mathrm{O_2}) \approx 0{,}33\ \mathrm{L}}$$

Le rendement de 50 % joue sur l'énergie (la tension) délivrée, pas sur le bilan électronique à courant imposé.

> [!PIEGE]
> 8 ans en secondes : $8\times365\times24\times3600 \approx 2{,}52\times10^{8}$ s — l'erreur classique est d'oublier la conversion ans → secondes. Autre piège : 4 électrons par $\mathrm{O_2}$ (et non 2) à la cathode.

## Bilan

**Méthodes à retenir** :

- **Structure électronique** : configuration par Klechkowski, cœur de gaz noble = ion stable (Q1–Q2) ; Lewis avec décompte des électrons de valence incluant la charge, charges formelles, formes de résonance (Q3).
- **Cristallographie** : décompte des entités par maille CFC (4) et des sites tétraédriques (8) ; stœchiométrie + neutralité → occupation totale (Q4) ; coordinence = voisins de charge opposée (Q5) ; contact ionique le long de la diagonale $\frac{\sqrt3}{4}a$ (Q6).
- **Cinétique nucléaire** : $A = A_0 e^{-\lambda t}$, $\lambda = \ln2/t_{1/2}$ ; une demi-vie divise l'activité par 2 (Q8) ; $t = t_{1/2}\log_2(A_0/A)$ (Q9).
- **Thermodynamique des équilibres** : $\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ$, $\ln K = -\Delta_r G^\circ/RT$ (Q11) ; $K_s = s^2$ en eau pure (Q12) ; Van't Hoff : signe de $\Delta_r H^\circ$ dicte le sens de variation de $K$ avec $T$ (Q13) ; loi de Henry (Q14) ; combinaison d'équilibres (constantes qui se multiplient, $K' = K_s K_{a1}/K_{a2}$, Q15) puis $s' = (K'[\mathrm{CO_2}]/4)^{1/3}$ (Q16).
- **Électrochimie** : montage à 3 électrodes + potentiostat (Q17) ; équilibrage en milieu alcalin avec $\mathrm{OH^-}$ (Q18) ; Nernst : $E = E^\circ - 0{,}06\,\mathrm{pH}$ pour les couples de l'eau, f.é.m. indépendante du pH (Q20, Q22) ; allure $j(E)$ avec surtensions et plateaux de diffusion (Q21) ; loi de Faraday $Q = n_e F$, 4 e⁻ par $\mathrm{O_2}$ (Q23).

**Pré-requis à revoir** : règle de Klechkowski et énergies d'ionisation ; schémas de Lewis et résonance ; mailles CFC et sites interstitiels ; loi de décroissance radioactive ; relations $\Delta_r G^\circ$–$K$ et de Van't Hoff ; diagrammes de prédominance acide/base ; loi de Henry ; demi-équations redox en milieu basique, formule de Nernst, surtensions ; loi de Faraday.

**Questions classiques transposables à d'autres sujets** : Q6 (rayon ionique dans une structure fluorine — même calcul pour $\mathrm{CaF_2}$, $\mathrm{UO_2}$…), Q9 (temps pour atteindre un seuil d'activité), Q11 (constante d'équilibre par $\Delta_r G^\circ$), Q15–Q16 (solubilité en milieu acide/CO₂ — transposable aux carbonates de calcium, karsts), Q20 (potentiel de Nernst à pH imposé), Q23 (volume de gaz par la loi de Faraday).

**Limites** : les documents 1 et 2 étant des images non lisibles dans l'extraction texte, Q17 et Q19 ont été traitées par la méthode générale (rôles des trois électrodes, règle d'affectation anode/cathode) sans inventer la numérotation exacte de la figure ; la revue détaille ces points.
