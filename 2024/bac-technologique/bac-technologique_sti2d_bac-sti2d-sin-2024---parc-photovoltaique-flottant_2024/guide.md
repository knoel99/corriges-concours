# Bac technologique STI2D — Bac STI2D SIN 2024 - Parc photovoltaïque flottant 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7b511388ed3cc29aacedf02e8527397b9627dae0#diff-a07fb7feb4a9cd4c841ea79cffe00d834d7f96efa7e8a8dbd43679d945125f43) |

## Présentation du sujet

Le parc de Saint-Élix-le-Château relie des panneaux montés sur deux îlots à un réseau public de distribution. L’épreuve 24-2D2IDSINME3 du 12 septembre 2024 dure 4 h et comporte deux parties indépendantes, à rendre sur des copies séparées avec les documents réponses.

- **Partie commune, 12 points et 2 h 30 indicatives**. Les parties 1 et 2 évaluent les émissions, l’occupation du lac et la production électrique. Les parties 3 et 4 vérifient la flottaison et le dimensionnement de l’ancrage. La partie 5 étudie le réseau de la centrale.
- **Partie spécifique SIN, 8 points et 1 h 30 indicative**. Les parties A et B suivent le signal du pyranomètre, de sa réponse analogique à une mesure dans une trame Modbus. La partie C utilise l’irradiance et la température pour repérer une sous-production. La partie D vérifie les portées des caméras et leur durée d’enregistrement.

Pendant l’épreuve, repérez les questions où une valeur se lit directement dans un DT, puis celles où cette valeur sert à un calcul ou à une comparaison. Les conversions de surface, les unités du débit et l’ordre des bits demandent une attention particulière. Pour exploiter un tracé, gardez le document réponse et son document technique côte à côte. Les indications sont à consulter une par une avant d’ouvrir la solution.

## Partie commune — Parc photovoltaïque flottant

## Partie 1 — Le parc photovoltaïque flottant permet-il de réduire l’impact environnemental ?

On compare des productions électriques de même quantité. Un facteur d’émission en tonnes par MWh se multiplie par une énergie en MWh pour donner une masse en tonnes. Une part du mix exprimée en pourcentage devient un coefficient multiplicateur en étant divisée par 100.

### Q1.1

> [!INDICATION]
> Repérez dans le DT1 les lignes où le facteur d’émission est non nul.

#### Solution

Selon le DT1, les filières émettrices dans le modèle du sujet utilisent **le charbon, le fioul et le gaz**.

### Q1.2

> [!INDICATION]
> Reprenez le modèle de la ligne « Gaz » du DR1 pour les deux autres combustibles. Chaque ligne combine une part d’énergie et un facteur d’émission.

> [!INDICATION]
> Pour calculer la masse évitée, appliquez le même périmètre de calcul à l’électricité du mix et à l’électricité photovoltaïque qui la remplace.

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

> [!PIEGE]
> Le facteur d’émission est en tonnes par MWh. Une fois multiplié par une énergie annuelle, il donne des tonnes par an. Le DR1 affiche une unité de facteur dans la case remplie pour le gaz. Inscrivez des tonnes de CO₂ éq par an pour les masses. Arrondissez le total après l’addition.

### Q1.3

> [!INDICATION]
> Identifiez l’emprise complète des îlots au numérateur et la superficie du plan d’eau au dénominateur.

> [!INDICATION]
> Dans le DT3, cherchez l’exigence qui précise la part maximale du lac que la centrale peut occuper.

#### Solution

On rapporte l’emprise des deux îlots, panneaux et flotteurs compris, à la surface totale du lac.

$$r=\frac{S_{\text{îlots}}}{S_{\text{lac}}}$$

$$r=\frac{12}{27{,}6}$$

$$\boxed{r\approx 43{,}5\,\%}$$

Le DT3 exige une occupation strictement inférieure à 50 %. **L’exigence est satisfaite.** Environ 56,5 % du plan d’eau reste découvert, ce qui ménage une surface où la lumière solaire peut pénétrer et permettre la photosynthèse.

> [!METHODE]
> Le numérateur doit correspondre au périmètre de l’exigence. Ici, les 6,8 ha décrivent la seule surface des panneaux et l’exigence porte sur les deux îlots, flotteurs compris.

### Q1.4

> [!INDICATION]
> Supposez que la production annuelle d’un parc semblable à Cintegabelle croît proportionnellement à sa surface. Cherchez le coefficient de mise à l’échelle.

> [!INDICATION]
> Dans la dernière ligne du DR2, la surface demandée est celle de terres cultivables. Examinez sur quel milieu repose chacun des parcs.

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

> [!METHODE]
> Un tableau de proportionnalité permet de passer de 6 700 à 15 450 MWh/an. Le même coefficient multiplie les 7,19 ha du parc. Les 12 ha du parc flottant sont occupés sur le lac, de sorte qu’ils comptent pour zéro dans la ligne « terres cultivables ».

### Q1.5

> [!INDICATION]
> Pour chaque ligne, appuyez-vous sur le commentaire du DR3 et sur le résultat de Q1.4 pour juger l’effet de chaque implantation.

#### Solution

| Critère du DR3 | Parc flottant | Parc au sol | Justification |
|---|:---:|:---:|---|
| Influence de la température sur la production | + | − | Le refroidissement par l’eau atténue les pertes de puissance à chaud. |
| Occupation des surfaces cultivables | + | − | Pour 15 450 MWh/an, l’implantation sur le lac épargne environ 16,58 ha cultivables. |
| Faune et flore | 0 | 0 | Des mesures compensatoires sont prévues dans les deux cas pour des nuisances décrites comme limitées. |
| Impact visuel | + | − | Le parc flottant est limité à 44 cm au-dessus de l’eau. Les panneaux du parc au sol, inclinés à 30°, sont plus visibles. |
| Maintenance | − | + | Les passerelles flottantes et l’humidité compliquent l’accès et les interventions. |

**Le parc flottant est le moins impactant selon les critères du DR3.** Il présente des avantages pour la production par temps chaud, la préservation des terres et l’insertion visuelle. L’accès pour la maintenance reste à l’avantage du parc au sol.

> [!METHODE]
> La notation est comparative. Le signe 0 pour les deux parcs sur la faune et la flore traduit une égalité au vu du DR3. Le commentaire de cette ligne conserve les nuisances locales et les mesures prévues.

### Q1.6

> [!INDICATION]
> Utilisez l’ordre de grandeur des émissions évitées et le résultat sur les terres agricoles. Tenez compte également des effets du recouvrement sur le lac.

#### Solution

**Le parc flottant réduit les émissions liées à la production électrique dans la comparaison avec le mix du DT1**, dont une partie est issue de combustibles fossiles. La réduction estimée dépasse, dans ce calcul, les 12 t/an demandées par le DT3. Le projet valorise aussi le plan d’eau tout en épargnant des terres cultivables.

Ce gain doit être apprécié avec les impacts locaux. L’ombre des îlots réduit la lumière reçue par une partie du lac, d’où la limite de recouvrement destinée à préserver le biotope. Le bilan du DT1 porte sur la production d’électricité. Un bilan de cycle de vie inclurait également la fabrication, le transport et la fin de vie des équipements.

## Partie 2 — Comment optimiser la production d’énergie électrique dans l’espace disponible du plan d’eau ?

Le watt-crête caractérise une puissance nominale dans des conditions de référence. Le kilowattheure mesure l’énergie produite sur une durée. La simulation et le dimensionnement mettent donc en jeu deux calculs différents. Suivez aussi les conversions électriques en repérant la nature du courant et le niveau de tension de chaque liaison.

### Q2.1

> [!INDICATION]
> Utilisez la colonne de la référence exacte du panneau. Passez de la puissance unitaire à celle de tous les panneaux installés.

#### Solution

Le DT5 donne une puissance nominale de 425 Wc par SPR-Max3-425. Avec $N$ panneaux de puissance crête unitaire $P_{\mathrm{un}}$,

$$P_c=N P_{\mathrm{un}}$$

$$P_c=34\,000\times 425\ \mathrm{Wc}$$

$$\boxed{P_c=14{,}45\ \mathrm{MWc}}$$

### Q2.2

> [!INDICATION]
> Repérez la valeur garantie au terme de la durée demandée et appliquez-la à la puissance obtenue en Q2.1.

> [!INDICATION]
> Recherchez dans le DT3 le seuil et l’échéance associés à l’exigence de production.

#### Solution

Le DT4 garantit une puissance minimale de 92,0 % de la puissance nominale à 25 ans.

$$P_{C25,\min}=0{,}92P_c$$

$$\boxed{P_{C25,\min}=13{,}294\ \mathrm{MWc}}$$

Le DT3 impose au moins 13 MWc après 25 ans de fonctionnement. **La puissance garantie satisfait cette exigence**, avec une marge d’environ 0,29 MWc.

> [!PIEGE]
> Prenez les 92,0 % garantis à 25 ans au DT4 et la puissance nominale calculée en Q2.1. Le seuil du DT3 sert pour la comparaison après application du taux de garantie.

### Q2.3

> [!INDICATION]
> Identifiez la source d’énergie de jour et le point où celle-ci est injectée vers l’extérieur. Suivez les connexions entre ces blocs.

> [!INDICATION]
> Le DR4 comporte aussi une branche pour la consommation des auxiliaires. Suivez-la depuis leur point d’alimentation.

#### Solution

Sur le DR4, en fonctionnement de jour, orienter les flèches dans le sens **chaîne de panneaux → onduleur → transformateur → poste de livraison → réseau de distribution**. Orienter également la dérivation **poste de livraison → auxiliaire** pour l’alimentation des auxiliaires.

> [!METHODE]
> La liaison entre le poste de livraison et le réseau transporte la production vers l’extérieur de jour et l’énergie prélevée sur le réseau la nuit. La branche vers l’auxiliaire l’alimente dans les deux cas.

### Q2.4

> [!INDICATION]
> Demandez-vous à quel endroit change la nature du courant, puis à quel endroit la tension change de niveau.

#### Solution

| Liaison de jour du DR4 | Identifiant du flux |
|---|---|
| Chaîne de panneaux → onduleur | Énergie électrique DC BT |
| Onduleur → transformateur | Énergie électrique AC BT |
| Transformateur → poste de livraison | Énergie électrique AC HTA |
| Poste de livraison → réseau de distribution | Énergie électrique AC HTA |
| Poste de livraison → auxiliaire | Énergie électrique AC BT, déjà indiqué |

**L’onduleur convertit le courant continu des panneaux en courant alternatif** compatible avec la chaîne d’injection. Le transformateur élève ensuite la tension alternative de 400 V à 20 kV.

> [!METHODE]
> L’étiquette d’un flux renseigne deux choses. DC ou AC qualifie le courant. BT ou HTA indique le domaine de tension. L’onduleur agit sur la première caractéristique et le transformateur sur la seconde.

### Q2.5

> [!INDICATION]
> Relevez la technologie des cellules au DT5 et déduisez la position de montage de l’installation sur le lac.

> [!INDICATION]
> Dans le DR5, la puissance à saisir est celle de la rangée simulée. Les deux angles viennent du texte et décrivent des orientations différentes.

#### Solution

Cocher **silicium monocristallin** d’après le DT5 et **à l’air libre** d’après le montage sur flotteurs. Pour la rangée, la puissance crête entrée dans le logiciel est la somme des puissances crêtes des 20 modules.

$$P_{\text{rangée}}=N_{\text{rangée}}P_{\mathrm{un}}$$

$$P_{\text{rangée}}=20\times 0{,}425\ \mathrm{kWc}$$

Les valeurs à inscrire au DR5 sont **8,50 kWc**, **11° d’inclinaison** et **15° d’azimut**. Le DT8 situe l’orientation du côté est du sud. Avec une saisie comptée positivement du sud vers l’ouest, cette orientation se note −15°.

### Q2.6

> [!INDICATION]
> Lisez la ligne du total dans la colonne d’énergie produite. La légende du DT8 donne la signification et l’unité de chacune des colonnes.

#### Solution

Au DT8, la case « Total » de la colonne $E_m$ donne l’énergie à reporter dans la colonne 11° du DR6.

$$\boxed{E_{\mathrm{an}}=10\,002{,}5\ \mathrm{kWh}}$$

> [!PIEGE]
> La somme des douze valeurs mensuelles imprimées dans le DT8 donne 11 967,5 kWh. Le DR6 demande le relevé du total affiché. C’est cette valeur imprimée qui est reprise dans Q2.7.

### Q2.7

> [!INDICATION]
> Comparez les indications d’unité de la figure 4 et du DR6 avant de remplir la ligne du ratio.

> [!INDICATION]
> Le ratio présente la production d’une rangée rapportée à un mètre d’emprise dans la direction de l’espacement.

#### Solution

La figure 4 cote $D_p$ en centimètres. On lit donc les valeurs 158, 205 et 251 du DR6 comme des centimètres et on les convertit en mètres pour calculer le ratio demandé.

$$R_A=\frac{E_{\mathrm{an}}}{D_p}$$

| Inclinaison | $D_p$ (m) | $E_{\mathrm{an}}$ (kWh) | $R_A$ (kWh·m⁻¹) |
|---|---:|---:|---:|
| 11° | 1,58 | 10 002,5 | **6 330,7** |
| 22° | 2,05 | 12 673 | **6 182,0** |
| 35° | 2,51 | 13 053 | **5 200,4** |

La ligne du DR6 porte toutefois le libellé « m ». L’application littérale de ce libellé donnerait 63,31, 61,82 et 52,00 kWh·m⁻¹, dans le même ordre.

> [!METHODE]
> Sur une largeur d’implantation donnée, le nombre de rangées est approximativement inversement proportionnel à leur pas. Le quotient $E_{\mathrm{an}}/D_p$ permet ainsi de comparer les configurations à largeur égale. L’interprétation en centimètres suit la figure et l’ordre de grandeur de modules de taille métrique.

### Q2.8

> [!INDICATION]
> Comparez l’énergie par rangée et le ratio de la dernière ligne du DR6. Le parc dispose d’une surface limitée.

> [!INDICATION]
> Expliquez l’effet du pas entre rangées sur la place occupée et sur leur ombrage mutuel.

#### Solution

L’inclinaison et l’azimut modifient l’irradiation reçue par chaque rangée. L’espacement influe sur les ombres entre rangées et sur le nombre de rangées implantables. **Parmi les configurations du DR6, l’inclinaison de 11° associée au plus faible espacement maximise l’énergie annuelle par mètre de plan d’eau mesuré perpendiculairement aux rangées.** La rangée à 35° donne le plus d’énergie isolément et demande davantage d’espace.

## Partie 3 — Comment maintenir des modules photovoltaïques en surface d’un plan d’eau en toute sécurité et en minimisant les impacts environnementaux ?

Les trois montages transfèrent la charge des panneaux à leur support par des chemins différents. Pour le parc effectivement installé, le calcul géométrique donne d’abord une surface qui fait ombre, puis une surface d’appui utilisée pour calculer le volume immergé. Le principe d’Archimède relie ce volume à la masse d’eau déplacée et à la force verticale qui équilibre le poids.

### Q3.1

> [!INDICATION]
> Au DT9, suivez le transfert de la charge depuis les panneaux jusqu’au sol ou aux rives. Reportez les éléments qui manquent sur ce chemin dans le DR7.

#### Solution

- **Solution 2, sur pilotis** — sous le plancher, inscrire **Pilotis**, puis **Fond de l’étang** dans le bloc extérieur.
- **Solution 3, suspendue** — sous les fixations, inscrire **Plancher**. Entre les câbles et les rives, inscrire **Piliers**.

> [!METHODE]
> Le DR7 montre à la fois un flux électrique et une chaîne d’actions mécaniques. Les cases à compléter se trouvent sur le chemin qui porte les panneaux. Identifiez le support immédiatement relié au bloc précédent, puis l’élément extérieur qui reprend la charge.

### Q3.2

> [!INDICATION]
> Dans le dessin du DT10, repérez les deux cotes qui, ensemble, forment la largeur du rectangle.

> [!INDICATION]
> Comptez les ouvertures de chaque type marqué par des hachures, puis soustrayez leurs surfaces. Mettez toutes les aires dans la même unité.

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

> [!PIEGE]
> Le carré intervient dans la conversion. Un millimètre carré vaut $10^{-6}\ \mathrm{m^2}$. Les deux valeurs de l’énoncé désignent les aires unitaires des motifs que les flèches pointent au DT10.

### Q3.3

> [!INDICATION]
> Parmi les facteurs donnés, cherchez ceux que les panneaux et les flotteurs modifient directement.

#### Solution

L’ombre des panneaux limite le réchauffement de l’eau sur la portion couverte. Les flotteurs réduisent la surface d’échange entre l’eau et l’air. **Ces effets limitent l’évaporation du plan d’eau.**

### Q3.4

> [!INDICATION]
> Repérez le rectangle extérieur et le contour de l’ouverture intérieure. Les pointillés délimitent la partie à côtés parallèles de l’ouverture.

> [!INDICATION]
> Les deux extrémités arrondies de l’ouverture peuvent être réunies pour appliquer une formule d’aire usuelle.

#### Solution

La surface d’appui est le rectangle extérieur de dimensions $L$ et $l$, diminué de l’ouverture. Celle-ci est constituée d’un rectangle de côtés $a$ et $d$ et de deux demi-disques de diamètre $d$.

$$S_a=Ll-ad-\pi\left(\frac d2\right)^2$$

$$S_a=\left(1{,}890\times0{,}980-0{,}631\times0{,}315-\pi\left(\frac{0{,}315}{2}\right)^2\right)\mathrm{m^2}$$

$$\boxed{S_a\approx 1{,}58\ \mathrm{m^2}}$$

> [!METHODE]
> Les deux demi-disques de l’ouverture se combinent en un disque de rayon $d/2$. La cote $a$ correspond à la longueur de sa seule partie rectangulaire, entre les pointillés.

### Q3.5

> [!INDICATION]
> Remplacez le poids par le produit de la masse par l’accélération de la pesanteur.

> [!INDICATION]
> Le volume déplacé vaut aire d’appui fois hauteur immergée. Isolez cette hauteur dans l’égalité d’équilibre.

#### Solution

À l’équilibre, la poussée de l’eau compense le poids de l’ensemble. Le volume d’eau déplacé est $S_a h_i$.

$$mg=\rho g S_a h_i$$

$$h_i=\frac{m}{\rho S_a}$$

Avec $m$ de 34,4 kg, $\rho$ de 1 000 kg·m⁻³ et $S_a$ de 1,60 m² comme demandé, on obtient

$$\boxed{h_i=21{,}5\ \mathrm{mm}}$$

> [!PIEGE]
> Utilisez les 1,60 m² imposés par la question. Dans la relation imprimée sous la figure 6, le symbole $S_1$ représente ici l’aire d’appui $S_a$ du flotteur. Les surfaces hachurées $S_1$ du DT10 interviennent dans le calcul de masque.

### Q3.6

> [!INDICATION]
> Comparez la hauteur immergée à la hauteur totale du flotteur sur la figure 6.

#### Solution

L’immersion de 21,5 mm est inférieure à l’épaisseur de 150 mm du flotteur. La hauteur émergée est

$$h_{\text{émergée}}=(150-21{,}5)\ \mathrm{mm}$$

$$\boxed{h_{\text{émergée}}=128{,}5\ \mathrm{mm}}$$

**La structure reste en surface dans les conditions de l’équilibre étudié.**

> [!METHODE]
> La hauteur émergée est une vérification de flottaison statique pour la charge considérée. La partie suivante traite de la tenue de la position sous un effort horizontal.

## Partie 4 — Comment stabiliser la position de la centrale sur le lac ?

Le raisonnement suit les documents dans l’ordre. La fiche climatologique fournit une vitesse, l’essai en soufflerie fournit une force et le tableau des pieux fournit une capacité par ancrage. La force du vent étant horizontale, exprimez aussi la capacité des pieux dans cette direction avant de comparer les efforts.

### Q4.1

> [!INDICATION]
> Dans le DT11, cherchez le maximum sur l’ensemble de l’année à la ligne des rafales.

#### Solution

La ligne « rafale maximale de vent » du DT11, dans la colonne « Année », donne **33,7 m·s⁻¹**, soit environ 121 km·h⁻¹.

### Q4.2

> [!INDICATION]
> Placez sur l’axe horizontal du DT12 la vitesse obtenue en Q4.1. Projetez sur l’axe vertical le point de la courbe ainsi trouvé.

#### Solution

Dans le DT12, on reporte 33,7 m·s⁻¹ en abscisse, puis on lit l’ordonnée du point de la courbe correspondant à cette vitesse. Pour l’îlot Sud sollicité suivant la direction Nord-Ouest, la lecture donne

$$\boxed{F_v\approx 210\ \mathrm{kN}}$$

> [!METHODE]
> Sur un graphique, annoncez une valeur dont la précision est compatible avec le quadrillage. La lecture à 33,7 m·s⁻¹ se situe un peu au-dessus de la ligne de 200 kN.

### Q4.3

> [!INDICATION]
> Encadrez le couple mesuré par les deux valeurs voisines du tableau. Choisissez la ligne dont la capacité est acquise avec le couple d’essai.

#### Solution

**6 404 N·m est la plus grande valeur tabulée inférieure au couple d’essai de 6 700 N·m.** Employer cette ligne donne une résistance prudente. La ligne suivante suppose un couple de pose de 7 294 N·m.

### Q4.4

> [!INDICATION]
> L’arrachement sollicite le pieu suivant son axe en traction. Parmi les unités de cette colonne, retenez celle qui correspond à l’unité de la force du vent.

#### Solution

Dans le DT13, à la ligne 6 404 N·m et dans la colonne de capacité en tension du modèle L5K-200, on relève

$$\boxed{T_{\mathrm{A\,L5K}}=47{,}3\ \mathrm{kN}}$$

> [!PIEGE]
> À la même ligne, le tableau donne aussi une capacité en compression de 94,5 kN. Pour un filin qui tire le pieu, le dimensionnement se fait avec la capacité en tension.

### Q4.5

> [!INDICATION]
> Projetez l’effort axial d’un pieu sur l’horizontale. Repérez cette composante par rapport à l’angle donné.

> [!INDICATION]
> Cherchez le plus petit nombre entier de pieux dont la résistance totale est au moins égale à l’effort du vent.

#### Solution

Pour un pieu incliné de 12° par rapport à l’horizontale, on projette la résistance axiale dans la direction horizontale.

$$T_{\mathrm{H\,L5K}}=T_{\mathrm{A\,L5K}}\cos(12^\circ)$$

$$\boxed{T_{\mathrm{H\,L5K}}\approx 46{,}27\ \mathrm{kN}}$$

Le nombre entier $n$ de pieux doit vérifier

$$n T_{\mathrm{H\,L5K}}\geq F_v$$

Le quotient $F_v/T_{\mathrm{H\,L5K}}$ vaut environ 4,54. Quatre pieux reprennent environ 185 kN et cinq environ 231 kN. **Il faut au minimum 5 pieux L5K-200** dans la configuration étudiée.

> [!METHODE]
> Le quotient donne le nombre théorique de pieux. Vérifiez les capacités pour les deux entiers qui l’encadrent et retenez le premier qui reprend tout l’effort. L’inclinaison et l’orientation du vent sont celles du modèle de l’îlot Sud.

## Partie 5 — Comment structurer le réseau de communication ?

Dans une adresse IPv4, le préfixe après la barre oblique indique le nombre de bits du sous-réseau sur un total de 32. Les bits restants numérotent les interfaces, avec deux combinaisons réservées pour l’adresse du réseau et celle de diffusion. Le routeur relie des sous-réseaux différents.

### Q5.1

> [!INDICATION]
> Suivez le message de la centrale vers le logiciel dans le DT7. Que récupère le logiciel après la conversion d’énergie ?

#### Solution

D’après le DT7, la centrale transmet au SCADA **un flux d’informations numérisées sur la production électrique** destiné à la supervision de l’installation.

### Q5.2

> [!INDICATION]
> Déduisez le préfixe de la partie LAN du routeur ou de l’adresse de la station météo.

> [!INDICATION]
> Utilisez les bits d’hôte pour proposer une adresse dans la plage attribuable. Vérifiez les adresses déjà visibles sur le schéma.

#### Solution

Les équipements locaux appartiennent au sous-réseau **172.16.64.0/27**. Les adresses attribuables vont de 172.16.64.1 à 172.16.64.30, avec l’adresse de diffusion en 172.16.64.31. On peut attribuer **172.16.64.5/27** à la caméra 2 si cette adresse est libre sur le site. Le DNS est en .2, la station météo en .6 et la passerelle du LAN en .30.

> [!METHODE]
> Le masque /27 s’écrit 255.255.255.224. Ici, les cinq bits de poids faible numérotent les adresses de .0 à .31. L’une sert à désigner le réseau, l’autre au message de diffusion. Le choix de l’adresse de la caméra dépend aussi de celles qui sont déjà attribuées, notamment à la caméra 1.

### Q5.3

> [!INDICATION]
> Comptez les équipements désignés comme clients sur la figure et calculez la capacité du sous-réseau à partir des bits d’hôte.

> [!INDICATION]
> Pour nommer les réseaux, repérez la liaison interne au site et celle qui permet d’accéder à Internet.

#### Solution

La figure 8 représente **trois clients** du LAN, les deux caméras et la station météo. On y voit aussi un serveur DNS et une interface de routeur, soit cinq équipements reliés au LAN sur le dessin. Le schéma est partiel. Le préfixe /27 laisse cinq bits d’hôte et permet $2^5-2$ adresses attribuables, soit **30 hôtes au total** ou **28 adresses pour des clients** si le DNS et la passerelle sont les seules autres adresses réservées.

- Le **LAN** est le réseau local Ethernet reliant les équipements sur le site de la centrale.
- Le **WAN** est le réseau étendu relié à Internet du côté externe du routeur. L’interface indiquée en 203.0.113.1/30 appartient à un sous-réseau distinct.

> [!PIEGE]
> Compter les clients du schéma, compter les équipements avec une interface LAN et calculer le nombre d’adresses possibles sont trois opérations. Le repère « schéma partiel » conditionne les deux premiers décomptes.

## Partie enseignement spécifique — Systèmes d’information et numérique

## Partie A — Le choix du capteur d’irradiance est-il judicieux ?

Un courant de mesure peut coder une grandeur par une loi affine. Sa valeur minimale sert à représenter le bas de l’échelle. Une résistance de mesure transforme ce courant en tension selon la loi d’Ohm. Dans le circuit du DTS1, le voltmètre est branché aux bornes de cette résistance.

### QA.1

> [!INDICATION]
> Au DTS1, relevez les informations transmises par chacune des deux sorties et la plage d’irradiance associée à la boucle de courant.

#### Solution

L’entrée physique du SR20-D2 est l’irradiance reçue dans le plan du capteur. Le DTS1 indique une **sortie analogique en courant de 4 à 20 mA pour une irradiance de 0 à 1 600 W·m⁻²**. La sortie **numérique Modbus RTU sur RS-485** transmet l’irradiance et la température du boîtier.

### QA.2

> [!INDICATION]
> Utilisez les deux extrémités de la plage du transmetteur. L’ordonnée à l’origine correspond au courant de bas d’échelle.

#### Solution

Sur le DRS1, placer les deux points suivants et les relier par un segment croissant.

| Irradiance $E$ (W·m⁻²) | Courant $I_c$ (mA) |
|---:|---:|
| 0 | 4 |
| 1 600 | 20 |

Sur la plage de mesure, l’expression numérique avec $I_c$ en mA et $E$ en W·m⁻² est

$$\boxed{I_c(E)=4+\frac{20-4}{1\,600}E}$$

> [!PIEGE]
> Le repère 2 000 W·m⁻² du DRS1 est une graduation de l’axe. Le DTS1 fixe la borne de la réponse analogique à 1 600 W·m⁻². On trace le segment entre les deux points de la plage documentée.

### QA.3

> [!INDICATION]
> Pour 825 W·m⁻², déterminez le courant par interpolation, puis convertissez-le en ampères avant d’appliquer la loi d’Ohm.

> [!INDICATION]
> Pour chercher la tension maximale, utilisez le courant de haut d’échelle.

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

> [!METHODE]
> La boucle de courant comporte un décalage de 4 mA. L’étendue qui suit la variation d’irradiance vaut 16 mA. Pour la tension, chaque milliampère donne 0,120 V dans la résistance de 120 Ω.

### QA.4

> [!INDICATION]
> Vérifiez que la grandeur mesurée est bien celle reçue par le module. Indiquez ce qui permet au voltmètre de l’acquérir et à quoi elle sert pour la supervision.

#### Solution

**Le capteur convient pour mesurer l’irradiance reçue par un module**, lorsqu’il est placé dans son plan et que l’irradiance est dans la plage du capteur. Avec la résistance de 120 Ω, la chaîne fournit, de 0 à 1 600 W·m⁻², une tension de 0,48 à 2,40 V qu’un voltmètre de calibre adapté peut acquérir. L’irradiance ainsi mesurée donne une référence pour apprécier si la production du module est cohérente.

## Partie B — Comment transmettre l’information de température dans la zone photovoltaïque ?

RS-485 décrit le support électrique des signaux. Modbus RTU décrit les échanges de requêtes et de réponses, notamment l’adresse de l’appareil et l’organisation des octets. La liaison série transmet chaque octet de la trame avec des bits de service qui assurent le repérage des caractères et le contrôle de parité.

### QB.1

> [!INDICATION]
> Reliez chaque sortie de l’alimentation aux bornes de même polarité sur les deux capteurs.

> [!INDICATION]
> Sur la paire de données, suivez le repérage des polarités et la référence de potentiel commune. Ces conducteurs sont partagés par le maître et les capteurs.

#### Solution

Sur le DRS2, les deux capteurs se raccordent en dérivation sur les mêmes conducteurs et sont alimentés en parallèle.

| Borne du maître, du bus ou de l’alimentation | Bornes des deux pyranomètres |
|---|---|
| RS-485 B/B′ | Donnée + de chaque capteur |
| RS-485 A/A′ | Donnée − de chaque capteur |
| +10 V | Alimentation + de chaque capteur |
| 0 V, relié à « Commun » | Alimentation − de chaque capteur |

Prolonger le blindage représenté au DRS2 jusqu’à la borne « écran » du deuxième capteur. Le « Commun » est la référence de potentiel du bus, raccordée à la terre en un point côté maître selon le DTS2a.

> [!METHODE]
> Une paire différentielle se prolonge en bus. Le DTS2a prévoit une terminaison à chacune des deux extrémités et une polarisation en un seul emplacement. Sur le DRS2, les deux capteurs se branchent sur les lignes existantes avec les mêmes polarités.

### QB.2

> [!INDICATION]
> Appliquez les définitions du DTS2b en examinant qui émet pendant la requête, puis pendant la réponse, sur la même paire.

#### Solution

**La transmission est half-duplex.** Le maître émet la requête et libère la paire. L’esclave adressé émet ensuite sa réponse sur les deux mêmes fils. Les deux sens de communication sont utilisés à tour de rôle.

### QB.3

> [!INDICATION]
> Repérez l’adresse de l’appareil visé dans le texte du sujet. La réponse doit permettre au maître de savoir quel appareil répond.

> [!INDICATION]
> Lisez combien de registres sont demandés et observez combien d’octets de données occupent un registre dans le DRS3.

#### Solution

L’esclave interrogé est le pyranomètre n° 2, d’adresse **[40]H** dans la requête et dans la réponse. La lecture d’un registre renvoie deux octets de données, donc le champ « nombre d’octets renvoyés » vaut **[02]H**.

On obtient les lignes suivantes en reportant les trois valeurs dans le DRS3, dont les CRC sont reproduits tels qu’imprimés.

```text
Requête    [40] [03] [00] [06] [00] [01] [6B] [1A]
Réponse    [40] [03] [02] [08] [C2] [44] [FF]
```

### QB.4

> [!INDICATION]
> Décomposez C2 en deux groupes de quatre bits, puis rangez les bits dans l’ordre où ils partent sur la ligne.

> [!INDICATION]
> Comptez les 1 dans l’octet de données. Le bit de parité doit rendre pair le total des 1 du champ de données et de parité.

#### Solution

L’octet C2 s’écrit 1100 0010 en binaire, poids fort à gauche. Le poids faible passe en premier sur la liaison. Les données contiennent trois bits à 1, donc le bit de parité paire vaut 1.

| Temps de gauche à droite | Repos | Start | b₀ | b₁ | b₂ | b₃ | b₄ | b₅ | b₆ | b₇ | Parité | Stop |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Niveau logique | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 |

Sur le DRS4, maintenir chaque niveau pendant une durée de bit et faire les transitions aux limites des cases. La ligne reste à 1 après le stop jusqu’au prochain start.

> [!METHODE]
> Le chronogramme fixe l’ordre temporel. Écrivez le mot binaire avec les indices $b_7$ à $b_0$, puis lisez les indices à partir de $b_0$ pour tracer les huit intervalles de données. Le start et le stop encadrent les données et leur bit de parité.

### QB.5

> [!INDICATION]
> Calculez le temps d’un caractère sur la ligne en ajoutant à ses bits de données chacun des bits de service.

> [!INDICATION]
> Pour la réponse entière, comptez tous les octets du DRS3, y compris les octets de contrôle.

#### Solution

Un octet de données est transmis avec un bit de start, huit bits de données, un bit de parité et un bit de stop, soit **11 bits transmis**. Au débit $v_b$ de 19 200 bit/s, la durée d’émission d’un octet est

$$T=\frac{N}{v_b}$$

$$\boxed{T\approx0{,}573\ \mathrm{ms}}$$

La réponse compte sept octets (adresse, fonction, nombre d’octets, deux octets de données et deux de CRC), soit 77 bits sur la liaison.

$$D_R=\frac{7N}{v_b}$$

$$\boxed{D_R\approx4{,}01\ \mathrm{ms}}$$

> [!METHODE]
> Un débit de 19 200 bit/s correspond à environ 52,1 µs par bit. Chaque caractère occupe onze de ces intervalles. La durée calculée porte sur les bits effectivement émis dans la réponse.

### QB.6

> [!INDICATION]
> Reconstituez le mot de 16 bits en pondérant l’octet de poids fort, puis convertissez le comptage en degrés avec la résolution indiquée.

#### Solution

L’octet de poids fort vaut 8 en décimal. L’octet de poids faible C2 vaut 194 en décimal. Le registre se lit donc 08C2 en hexadécimal.

$$n=8\times256+194$$

$$n=2\,242$$

Avec une résolution de 0,01 °C par unité du registre,

$$T_B=n\times0{,}01\ ^\circ\mathrm{C}$$

$$\boxed{T_B=22{,}42\ ^\circ\mathrm{C}}$$

> [!METHODE]
> Deux octets adjacents forment un entier en base 256. Le poids de l’octet de gauche est 256 et celui de l’octet de droite est 1. La résolution convertit ensuite le comptage brut en une grandeur physique.

### QB.7

> [!INDICATION]
> Dans votre conclusion, renseignez le support physique, la règle de dialogue, le sens des échanges et les paramètres qui permettent de configurer la liaison série.

#### Solution

Il s’agit d’une **transmission série asynchrone Modbus RTU, sur un bus RS-485 à paire différentielle partagée, en half-duplex à 19 200 bit/s**. Le maître lance des requêtes adressées auxquelles répond le capteur concerné. Le format est 8E1 (huit bits de données, parité paire, un bit de stop) avec un bit de start. Le CRC sert au contrôle de la trame.

## Partie C — Comment identifier un problème de production électrique sur un module photovoltaïque ?

Pour un module de tension $U_p$ et de courant $I_p$, la puissance électrique se calcule par leur produit. La puissance maximale attendue se lit ou se modélise à partir des conditions de fonctionnement. Les questions C.1 et C.3 introduisent les corrections liées à l’irradiance et à la température.

### QC.1

> [!INDICATION]
> Utilisez les courbes puissance-tension du DTS3. Chaque courbe à irradiance fixée fournit l’ordonnée d’un point à reporter sur le DRS5.

> [!INDICATION]
> Lisez le sommet de chaque courbe, puis observez la forme du nuage de points dans le repère puissance-irradiance.

#### Solution

Pour chaque niveau d’irradiance du DTS3, relever l’ordonnée au maximum de la courbe puissance-tension et placer le point correspondant sur le DRS5.

| $E$ (W·m⁻²) | 0 | 200 | 400 | 600 | 800 | 1 000 |
|---|---:|---:|---:|---:|---:|---:|
| $P_a$ (W), lecture approchée | 0 | 75 | 160 | 235 | 320 | 395 |

Les points sont proches d’une droite passant par l’origine. On trace cette droite d’ajustement. **Dans ce modèle, $P_a$ est approximativement proportionnelle à $E$**.

$$P_a\approx kE$$

$$k\approx0{,}395\ \mathrm{m^2}$$

> [!METHODE]
> Pour estimer la pente, un point éloigné de l’origine réduit l’effet de l’incertitude de lecture sur le rapport puissance-irradiance. Avec le point à 1 000 W·m⁻², on obtient environ 0,395 W par W·m⁻².

### QC.2

> [!INDICATION]
> Suivez le diagramme DTS4 pour retrouver la mesure située entre l’acquisition de l’irradiance et celle de la tension.

> [!INDICATION]
> L’algorithme doit calculer la puissance produite et tester si elle tombe en dessous d’une fraction de la puissance attendue.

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

> [!PIEGE]
> Le test est strict. Une production égale à 90 % de la puissance attendue atteint le seuil et conduit directement à la fin de l’algorithme.

### QC.3

> [!INDICATION]
> Appliquez le coefficient de température à l’écart entre la température des cellules et la température de référence.

> [!INDICATION]
> Calculez le seuil à partir de la puissance attendue aux nouvelles conditions.

#### Solution

Pour un écart de température $\Delta T$ de 10 °C à irradiance identique, la perte relative est de 3,6 %. La valeur absolue du coefficient de température, par degré, vaut 0,0036.

$$\Delta P_{\mathrm{perdue}}=P_{a25}\times0{,}0036\times\Delta T$$

$$\boxed{\Delta P_{\mathrm{perdue}}=14{,}22\ \mathrm{W}}$$

$$P_{a35}=P_{a25}-\Delta P_{\mathrm{perdue}}$$

$$\boxed{P_{a35}=380{,}78\ \mathrm{W}}$$

$$P_{\mathrm{seuil},35}=0{,}90P_{a35}$$

$$\boxed{P_{\mathrm{seuil},35}\approx342{,}70\ \mathrm{W}}$$

> [!METHODE]
> Multipliez le coefficient par un écart de température. Une hausse de 10 °C entraîne ici une variation relative de −3,6 %. L’expression « puissance perdue » désigne la valeur positive de cette diminution.

### QC.4

> [!INDICATION]
> Imaginez un module en bon état pendant une baisse d’ensoleillement ou une hausse de température. Quelle comparaison permet de conclure à une sous-production ?

#### Solution

La puissance d’un module en bon état varie avec l’irradiance et la température de ses cellules. Une irradiance faible ou des cellules plus chaudes peuvent donc expliquer une faible puissance. **Pour détecter une sous-production, on compare la mesure à la puissance attendue dans les conditions réelles d’irradiance et de température.**

Par exemple, à 1 000 W·m⁻², une puissance mesurée de 350 W déclenche l’alerte à 25 °C car le seuil est de 355,5 W. À 35 °C, la même mesure dépasse le seuil de 342,70 W. Le diagnostic dépend des conditions dans lesquelles on a mesuré ces 350 W.

## Partie D — Comment surveiller le site 24h sur 24 ?

Le plan fixe les portées à atteindre. Le tableau DTS5 permet d’associer chacune des tâches à une distance maximale. Pour vérifier l’enregistrement, calculez ensuite le volume de données d’une seule caméra, de l’image au flux comprimé, puis comparez-le à la capacité de sa carte.

### QD.1

> [!INDICATION]
> Mesurez sur le même plan une longueur correspondant à la barre d’échelle et une longueur centre-bord pour chaque cercle.

> [!INDICATION]
> Vous pouvez prendre la moitié d’un diamètre mesuré dans la direction de la barre. Utilisez la proportionnalité entre longueur sur le plan et distance réelle.

#### Solution

On mesure les demi-diamètres horizontaux des cercles de portée et la barre d’échelle sur le même agrandissement. Pour un rendu où la barre de 500 m mesure environ 137 pixels, les demi-diamètres valent environ 145 pixels pour la caméra 1 et 218 pixels pour la caméra 2.

$$R_i=500\ \mathrm{m}\times\frac{\text{demi-diamètre mesuré du cercle }i}{\text{longueur mesurée de la barre}}$$

$$\boxed{R_1\approx530\ \mathrm{m}}$$

$$\boxed{R_2\approx800\ \mathrm{m}}$$

> [!METHODE]
> Mesurer la barre et les diamètres dans la même direction réduit l’effet d’une éventuelle déformation de la reproduction. Présentez les distances avec la précision permise par la carte.

### QD.2

> [!INDICATION]
> Avec deux caméras identiques, dimensionnez le modèle commun à partir du plus grand des deux rayons.

> [!INDICATION]
> Dans le tableau DRI, ne prenez que les deux combinaisons demandées de fonction et de cible. Reportez la focale convenable dans le tableau des références.

#### Solution

Les caméras étant identiques, chacune doit assurer les deux fonctions jusqu’au plus grand rayon, soit environ 800 m. Dans le DTS5, l’objectif de 35 mm reconnaît un véhicule jusqu’à 686 m. Celui de 50 mm détecte un humain jusqu’à 1 471 m et reconnaît un véhicule jusqu’à 980 m. Le 50 mm est la plus petite focale du tableau qui satisfait les deux exigences.

**Installer deux caméras de référence DH-TPC-BF8621P/N-B50Z45.**

> [!METHODE]
> Un modèle peut dépasser la portée pour la détection d’un humain et rester insuffisant pour la reconnaissance d’un véhicule. Pour l’objectif de 35 mm, le DTS5 annonce 1 029 m dans le premier cas et 686 m dans le second.

### QD.3

> [!INDICATION]
> Comptez d’abord les pixels d’une image entière. La profondeur du pixel est donnée en octets. Utilisez ensuite la définition décimale du Mo.

#### Solution

Pour une image de largeur $L$ et de hauteur $H$ exprimées en pixels, codée sur trois octets par pixel, le poids vaut

$$m_{\mathrm{image}}=3LH\ \mathrm{octets}$$

$$m_{\mathrm{image}}=3\times1\,280\times1\,024\ \mathrm{octets}$$

$$\boxed{m_{\mathrm{image}}=3{,}93216\ \mathrm{Mo}}$$

### QD.4

> [!INDICATION]
> Calculez le volume produit par les images d’une seconde avant de tenir compte de la compression.

> [!INDICATION]
> Le taux est un facteur qui rapporte le volume brut au volume comprimé.

#### Solution

À 25 images par seconde, le débit brut est de 98,304 Mo/s. Le débit comprimé s’obtient en divisant le débit brut par le facteur de compression $r$ de 110.

$$D_{\text{vidéo}}=\frac{m_{\mathrm{image}} f_{\mathrm{image}}}{r}$$

$$\boxed{D_{\text{vidéo}}\approx0{,}894\ \mathrm{Mo/s}}$$

> [!PIEGE]
> Le réglage à 50 Hz accompagne le flux à 25 images par seconde. Le débit de données se calcule avec les 25 images réellement produites chaque seconde.

### QD.5

> [!INDICATION]
> Exprimez la capacité dans la même unité que le débit, puis calculez combien de secondes la carte peut contenir et convertissez en heures.

#### Solution

Une carte de 256 Go contient 256 000 Mo. La durée d’enregistrement par caméra est le quotient de cette capacité par le débit vidéo comprimé de la caméra.

$$t_{\mathrm{enr}}=\frac{C}{D_{\text{vidéo}}}$$

$$t_{\mathrm{enr}}\approx286\,458\ \mathrm{s}$$

$$\boxed{t_{\mathrm{enr}}\approx79{,}6\ \mathrm{h}}$$

Une journée d’enregistrement utilise environ 77,2 Go par caméra. Ce calcul donne un contrôle de l’ordre de grandeur des quelque 3,3 jours que permet une carte de 256 Go.

### QD.6

> [!INDICATION]
> Rapprochez la durée obtenue en QD.5 des possibilités nocturnes et de détection d’incendie du DTS5.

#### Solution

**Les caméras permettent la surveillance de jour et de nuit dans les conditions de l’étude.** Le canal thermique fonctionne aussi de nuit et le DTS5 prévoit une fonction de détection d’incendie avec alarme. Chaque carte peut enregistrer environ 79,6 h en continu au débit calculé, ce qui couvre 24 h. Lorsque la carte est pleine, la surveillance en direct reste possible. Pour continuer à enregistrer, on peut transférer les vidéos vers un autre support ou enregistrer en boucle en remplaçant les vidéos les plus anciennes.

Les cercles portés sur le plan représentent la couverture retenue pour l’étude. Sur le terrain, la couverture dépend aussi du champ de vision et de l’orientation des caméras.

## Bilan

- **Comparer des installations**. Ramenez les productions à la même quantité d’énergie dans le bilan d’émissions et la comparaison des surfaces. À emprise limitée, Q2.7 et Q2.8 évaluent la production par mètre d’implantation.
- **Vérifier les contraintes mécaniques**. Q3.4 à Q3.6 partent de la surface d’appui pour calculer la hauteur immergée. Q4.2 à Q4.5 passent d’une lecture de courbe à une capacité d’ancrage horizontale, avec arrondi du nombre de pieux à l’entier supérieur.
- **Relier une mesure à sa représentation**. Reprenez QA.2 et QA.3 pour l’étalonnage de la boucle de courant, puis QB.4 à QB.6 pour l’ordre des bits, la durée des trames et la conversion d’un registre avec une résolution.
- **Poser un diagnostic et vérifier un stockage**. QC.1 à QC.4 associent la puissance attendue aux conditions de fonctionnement. QD.1 à QD.6 combinent la lecture d’échelle, les portées d’un appareil et la conversion d’un débit en durée d’enregistrement.
