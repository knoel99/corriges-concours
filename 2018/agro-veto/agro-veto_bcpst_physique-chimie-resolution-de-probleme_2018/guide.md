# Agro-Véto BCPST — Physique-chimie, résolution de problème 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |
| Retouches | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |
| Retouches | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

**Couverture.** B12 identifie la liaison et les fonctions qui réagissent. C5 explique le critère de complexation sans application au mélange radioactif.

## A. Stéréochimie du pentapeptide

### A1. Centre marqué

Au carbone étoilé de l’arginine, l’ordre CIP est azote du squelette, carbone carbonylé, carbone de la chaîne latérale, hydrogène. Pour départager les deux carbones, on compare les listes d’atomes qui leur sont liés, soit $(O,O,N)$ et $(C,H,H)$. Avec H vers l’arrière, le parcours $1\to2\to3$ se fait dans le sens antihoraire. Le descripteur est **S**.

![Figure 1 — Lecture des priorités CIP avec l’hydrogène en arrière.](figures/centre-cip.svg)

### A2. Nombre de stéréoisomères

Quatre carbones $\alpha$ sont stéréogènes. Celui de la glycine porte deux H. Les résidus sont différents et le cycle n’a pas de symétrie qui identifie deux configurations. Il existe donc $2^4=16$ stéréoisomères de configuration.

### A3. Résidus standards

On reconnaît la guanidine de l’arginine, l’amine terminale de la lysine, le carboxyle latéral de l’aspartate et le noyau phénol de la tyrosine. Le cinquième résidu est la glycine. L’arginine, la glycine, l’aspartate et la lysine ont ici la forme standard. La tyrosine représentée a la configuration D, inverse de la L-tyrosine représentée dans la planche.

### A4. Séquence

En partant de l’arginine et en suivant les liaisons $\mathrm{C(O)-N}$ dans le sens de lecture du squelette, on trouve **cyclo-RGDyK**. Le $y$ minuscule représente la D-tyrosine. La chaîne latérale de la lysine reste extérieure au squelette cyclique.

> Sur un peptide cyclique, choisir d’abord le point de départ imposé puis suivre le même sens à chaque liaison peptidique.

## B. Analyse du macrocycle

### B1. Nature de la substitution

Un azote amine du cyclène porte un doublet qui attaque le carbone primaire lié à Br. La liaison C–Br se rompt dans le même acte et $\mathrm{Br^-}$ part. Il s’agit d’une substitution nucléophile bimoléculaire, compatible avec un carbone primaire peu encombré. L’intermédiaire alkylammonium perd ensuite un proton au profit du carbonate, ce qui donne l’amine tertiaire et l’hydrogénocarbonate. Une déprotonation initiale de l’amine neutre par le carbonate serait défavorable.

### B2. Attribution RMN

> Partir du couple triplet–quadruplet qui partage la même constante de couplage. Comparer ensuite les intégrations 9 et 18 aux positions équivalentes par symétrie sur la figure 4.

| Signal en ppm | Protons de la figure 4 | Attribution |
|---|---|---|
| 4,17, quadruplet, 2 H | 22 | $\mathrm{OCH_2}$ de l’éthyle, couplé aux trois H de 23 |
| 1,16, triplet, 3 H | 23 | Méthyle de l’éthyle, couplé aux deux H de 22 |
| 3,80–1,80, multiplet, 24 H | 1 à 12 | Douze méthylènes voisins d’un azote |
| 1,47, singulet, 9 H | 19 à 21 | Groupe tert-butyle du bras opposé au bras éthyle |
| 1,45, singulet, 18 H | 13 à 18 | Deux groupes tert-butyle portés par les bras équivalents |

Les deux signaux de l’éthyle ont le même couplage, $J=7,2\ \mathrm{Hz}$. Dans chaque tert-butyle, les méthyles jouxtent un carbone sans H. La symétrie du macrocycle rend les deux bras adjacents au bras éthyle équivalents.

### B3. Structure de 4

On conserve la structure de 3 en remplaçant son seul bras $\mathrm{-CH_2CO_2CH_2CH_3}$ par $\mathrm{-CH_2CO_2H}$ dans la forme non chargée demandée. Le quadruplet et le triplet ont disparu, alors que les singulets totalisent encore 27 H et que les douze méthylènes sont présents. L’échange rapide dans le solvant deutéré explique qu’un signal de proton acide ne soit pas nécessairement observable.

### B4. Nom de la réaction

Il s’agit de la saponification de l’ester éthylique, c’est-à-dire de son hydrolyse basique.

### B5. Sens inverse et étape rapide

L’étape III est un transfert de proton entre l’acide carboxylique D et l’alcoolate E. Sa faible barrière cinétique explique qu’il soit rapide. Il consomme D et E ensemble, maintenant leurs concentrations faibles. Pour l’étape II inverse, le flux $k_{-2}c_Dc_E$ reste alors faible devant $k_2c_C$. La faveur thermodynamique du transfert acido-basique contribue à la consommation de D et E, mais elle ne donnerait pas à elle seule une constante de vitesse.

### B6. Bilans des espèces

> Pour chaque transformation élémentaire, écrire un seul flux de réaction puis le reporter avec son signe dans le bilan de chaque espèce. Le flux de retour compte une seule fois.

Posons $j_1=k_1c_Ac_B-k_{-1}c_C$, $j_2=k_2c_C$ après l’approximation sur le retour, et $j_3=k_3c_Dc_E$. La stœchiométrie du schéma donne
$$
\dot c_A=\dot c_B=-j_1,\qquad \dot c_C=j_1-j_2,\qquad
\dot c_F=\dot c_G=j_3.
$$
Les deux intermédiaires D et E vérifient également $\dot c_D=\dot c_E=j_2-j_3$.

### B7. Loi de vitesse

Après le bref régime d’établissement, les intermédiaires C, D et E sont formés puis consommés sans accumulation appréciable. On pose leurs dérivées proches de zéro. Ainsi $j_1\simeq j_2\simeq j_3$ et $c_C\simeq k_1c_Ac_B/(k_{-1}+k_2)$. Finalement
$$
v=\dot c_F\simeq\frac{k_1k_2}{k_{-1}+k_2}\,c_Ac_B.
$$
La réaction est d’ordre un par rapport à chaque réactif et d’ordre global deux. Ce résultat découle du mécanisme et des approximations.

### B8. Conductivité

> Sur l’axe horizontal figure l’avancement. La conductivité peut être affine en avancement sans être affine en temps. Une conductivité nulle à la fin serait incompatible avec les ions restant en solution.

Chaque mole d’avancement consomme une mole de B, ion hydroxyde, et forme une mole de F, ion carboxylate. Les contre-ions spectateurs gardent la même concentration. À volume constant,
$$
\sigma(\xi)=\sigma(0)+(\lambda_F-\lambda_B)\xi/V.
$$
Le tracé en fonction de l’avancement est une droite décroissante jusqu’à l’avancement final. Sa pente vaut $(4-20)\ \mathrm{mS\,m^2\,mol^{-1}}/V$ lorsque les unités de $\xi/V$ sont cohérentes. La conductivité finale reste positive.

![Figure 2 — Évolution de la conductivité et décroissance de l’activité radioactive.](figures/lectures-graphiques.svg)

### B9. Excès d’ester

B est introduit en large défaut, donc $c_A$ reste pratiquement égale à $c_{A0}$ sur un essai. La loi devient $v=k_{\rm app}c_B^n$ avec $k_{\rm app}=k c_{A0}^m$. La comparaison de plusieurs essais permet de retrouver $m$. Il faut une cellule conductimétrique raccordée à un conductimètre en courant alternatif, une mesure du temps et un milieu homogène dont la température reste constante.

### B10. Exploitation des demi-vies

Les graphes de $\log_{10}(c_B/c_{B0})$ en fonction du temps sont des droites. Cela donne $n=1$, car $\ln(c_B/c_{B0})=-k_{\rm app}t$. À l’ordonnée $\log_{10}(1/2)$, on lit environ $2,0$, $0,80$ et $0,40\ \mathrm{min}$ pour $c_{A0}=0,040$, $0,100$ et $0,200\ \mathrm{mol\,L^{-1}}$. Les trois produits $c_{A0}t_{1/2}$ valent environ $0,080\ \mathrm{mol\,min\,L^{-1}}$. Ainsi $m=1$ et
$$
k=\frac{\ln2}{c_{A0}t_{1/2}}\simeq8,7\ \mathrm{L\,mol^{-1}\,min^{-1}}
\simeq0,14\ \mathrm{L\,mol^{-1}\,s^{-1}}.
$$
Les ordres concordent avec B7 dans la précision de la lecture graphique.

> Sur ce graphe, la graduation portée à hauteur de la demi-concentration est le logarithme de $1/2$. L’abscisse se lit directement en minutes.

### B11. Sélectivité

Les trois groupes tert-butyle encombrent davantage leurs fonctions ester que l’éthyle. La voie d’attaque conduisant à leur hydrolyse a une barrière d’activation plus élevée et contribue beaucoup moins à la vitesse dans le domaine étudié. Si plusieurs fonctions réagissaient à des vitesses comparables, il faudrait sommer des vitesses concurrentes et adapter le modèle de conductivité.

### B12. Liaison formée — réponse partielle

Le carboxyle libre du bras de 4 fournit le carbonyle de l’amide. L’amine $\varepsilon$ de la chaîne latérale de la lysine fournit son azote. Une activation du carboxyle est nécessaire pour favoriser le transfert d’acyle, car le simple contact d’une amine et d’un acide donne facilement un sel. Le choix des conditions opératoires du couplage ne figure pas dans cette édition.

### B13. Deux substitutions successives

La première étape vise un macrocycle portant trois bras identiques et conservant une amine secondaire. Une fois les trois bras encombrants installés, l’accès à l’azote restant est moins favorable. Introduire séparément le quatrième bras permet de lui donner une terminaison différente, destinée à l’hydrolyse sélective. Le groupe partant est le bromure dans les deux cas. Le second réactif porte un ester éthylique, moins volumineux et plus facile à hydrolyser que les trois esters tert-butyliques. L’apport thermique dans la seconde étape est cohérent avec l’accès plus difficile à la dernière amine.

## C. Décroissance radioactive et thermodynamique en solution

### C1. Composition de l’ion

Pour l’ion cuivre-64 divalent, on compte 29 protons, $64-29=35$ neutrons et $29-2=27$ électrons.

### C2. Émission de positrons

> Vérifier séparément la conservation du nombre de masse et de la charge dans l’équation nucléaire. Le positron émis et les photons enregistrés par le détecteur interviennent à deux moments distincts.

Dans la branche $\beta^+$, un proton se transforme en neutron. Le nombre de masse reste 64 et le numéro atomique passe de 29 à 28. L’équation nucléaire est $\,^{64}_{29}\mathrm{Cu}\to{}^{64}_{28}\mathrm{Ni}+{}^0_{+1}e+\nu_e$. Le positron s’annihile avec un électron du milieu, produisant les deux photons détectés en coïncidence en TEP. L’écriture de cette branche n’implique pas que toute désintégration de cuivre-64 émette un positron.

### C3. Quantité de noyaux déduite de l’activité

L’activité $A=\lambda N$ est le nombre de désintégrations par seconde. La constante de décroissance est $\lambda=\ln2/(12\times3600)\simeq1,60\times10^{-5}\ \mathrm{s^{-1}}$. Avec la valeur initiale donnée, $N=A/\lambda\simeq2,31\times10^{15}$ noyaux, soit $n=N/N_A\simeq3,8\times10^{-9}\ \mathrm{mol}$.

### C4. Courbe de décroissance

Pour $t$ en heures, $A(t)=37\times2^{-t/12}\ \mathrm{GBq}$. Aux temps 0, 12, 24 et 36 h, les valeurs sont respectivement $37$, $18,5$, $9,25$ et $4,63\ \mathrm{GBq}$. La courbe de la figure 2 décroît vers zéro.

### C5. Critère d’équilibre — réponse partielle

À l’équilibre, la formation du complexe lie la concentration en métal libre à celles du ligand libre et du complexe. Il faut prendre en compte les protons libérés et la forme acido-basique du ligand. Pour conclure à une réaction quasi totale, il faut vérifier que la fraction de métal libre est négligeable au regard de la quantité totale. La seule valeur de $\log\beta$ ne démontre pas ce point. L’application au mélange de radiomarquage n’est pas développée ici.

### C6. Équations de complexation

Notons $M=[\mathrm{Cu(H_2O)_6}]^{2+}$ et en l’éthylènediamine neutre, bidentate. Les quatre échanges de ligands sont
$$
\begin{gathered}
M+2\mathrm{NH_3}\rightleftharpoons[\mathrm{Cu(H_2O)_4(NH_3)_2}]^{2+}+2\mathrm{H_2O}\\
M+\mathrm{en}\rightleftharpoons[\mathrm{Cu(H_2O)_4(en)}]^{2+}+2\mathrm{H_2O}\\
M+4\mathrm{NH_3}\rightleftharpoons[\mathrm{Cu(H_2O)_2(NH_3)_4}]^{2+}+4\mathrm{H_2O}\\
M+2\mathrm{en}\rightleftharpoons[\mathrm{Cu(H_2O)_2(en)_2}]^{2+}+4\mathrm{H_2O}.
\end{gathered}
$$

### C7. Constante de formation

De $\Delta_rG^\circ=\Delta_rH^\circ-T\Delta_rS^\circ=-RT\ln\beta$, il vient
$$
\log_{10}\beta=-\frac{\Delta_rH^\circ}{RT\ln10}+\frac{\Delta_rS^\circ}{R\ln10}.
$$

### C8. Effet chélate

> Former deux couples de comparaison qui conservent le nombre d’atomes d’azote autour du métal. Comparer ensuite les variations de chaque terme énergétique, avec la même unité.

Il faut comparer les complexes ayant le même environnement de coordination. De (a) à (b), $\Delta_rH^\circ$ gagne seulement $0,2\ \mathrm{kJ\,mol^{-1}}$ tandis que $-T\Delta_rS^\circ$ diminue de $4,7\ \mathrm{kJ\,mol^{-1}}$. De (c) à (d), les gains sont respectivement $2,5$ et $13,1\ \mathrm{kJ\,mol^{-1}}$. La contribution entropique domine donc l’avantage du ligand chélatant à 298 K.

### C9. Interprétation moléculaire

À environnement identique, les nombres de liaisons cuivre–azote formées et cuivre–eau rompues sont identiques. Les bilans enthalpiques sont proches. En revanche, pour occuper deux sites avec un bidentate, une seule molécule de ligand libre perd sa liberté de translation, contre deux pour les monodentates. Le coût entropique d’association est plus faible. Les réarrangements du solvant peuvent également contribuer.

### C10. Régression du tableau 5

> Tracer le logarithme décimal en ordonnée et l’inverse de la température absolue en abscisse. Conserver le facteur ln(10) dans le passage de la pente à l’enthalpie.

En supposant les grandeurs standard pratiquement constantes sur l’intervalle de température, l’ajustement des cinq points donne $\log_{10}\beta\simeq4945/T+7,94$ avec $T$ en kelvins. On lit la pente et l’ordonnée à l’origine en C7, d’où $\Delta_rH^\circ\simeq-94,7\ \mathrm{kJ\,mol^{-1}}$ et $\Delta_rS^\circ\simeq+152\ \mathrm{J\,mol^{-1}\,K^{-1}}$. À 298 K, cela donne $-T\Delta_rS^\circ\simeq-45,3\ \mathrm{kJ\,mol^{-1}}$.

### C11. Étape de coordination

Dans les deux cas, $M+L\rightleftharpoons[\mathrm{Cu(H_2O)_2L}]^{2+}+4\mathrm{H_2O}$. Une fois le ligand déjà réorganisé, quatre azotes se coordonnent et quatre molécules d’eau sont déplacées. Les types et nombres de liaisons ainsi que les nombres d’entités échangées sont voisins. Dans ce modèle, on attribue donc l’essentiel des différences à la réorganisation antérieure.

### C12. Effet macrocycle

Le ligand linéaire ten doit sélectionner une géométrie appropriée parmi davantage de conformations et se replier. Les azotes du cyclène sont déjà rapprochés par le cycle, ce qui limite la perte de liberté conformationnelle et diminue le coût énergétique de la réorganisation. Le tableau donne pour ten $\Delta_rH^\circ=-62,2$ et $-T\Delta_rS^\circ=-23,1\ \mathrm{kJ\,mol^{-1}}$. Pour le cyclène ces termes sont $-94,7$ et $-45,3\ \mathrm{kJ\,mol^{-1}}$. Les deux contributions favorisent donc le cycle, à hauteur d’environ $32,5$ et $22,2\ \mathrm{kJ\,mol^{-1}}$.

## D. Structure du glucide et lecture des diagrammes

### D1. Transfert d’acyle

Pour un alcool générique $\mathrm{ROH}$, l’intermédiaire tétraédrique déjà dessiné s’effondre avec départ de l’acétate et formation d’un acétylpyridinium. Le doublet de l’oxygène de ROH attaque le carbonyle de celui-ci, dont les électrons $\pi$ sont déplacés vers O. Le nouvel intermédiaire tétraédrique redonne le carbonyle avec départ de la DMAP. Une base retire le proton de l’ester protoné et l’on obtient $\mathrm{ROCOCH_3}$. Ces transferts ne modifient pas les liaisons du carbone asymétrique portant ROH.

### D2. Catalyse nucléophile

La DMAP intervient par le doublet de l’azote pyridinique et forme transitoirement une liaison avec le groupe acétyle. L’acétylpyridinium est plus réactif vis-à-vis de l’alcool. La DMAP est régénérée au cours du cycle. Cette voie modifie la cinétique de l’acylation sans changer son bilan.

### D3. Conformation du pentaacétate

Dans la chaise $\,^4C_1$ du dérivé du $\beta$-D-glucopyranose, les OAc de C1, C2, C3 et C4 sont équatoriaux. Ils sont orientés, dans l’ordre, vers le haut, le bas, le haut et le bas. À C5, le substituant équatorial vers le haut est $\mathrm{CH_2OAc}$. Cette disposition limite les interactions 1,3-diaxiales. L’acétylation se fait sur les oxygènes et conserve les configurations des centres du sucre pour la forme représentée.

![Figure 3 — Chaise du pentaacétate, dont les cinq substituants sont équatoriaux.](figures/chaise.svg)

### D4. Substitution anomérique

La protonation du groupe acétoxy anomérique permet le départ de l’acide acétique. Il se forme un ion oxocarbénium stabilisé par l’oxygène du cycle. La capture par le bromure sur la face qui restitue l’orientation portée sur 7 donne le produit représenté. Un mécanisme concerté de substitution avec inversion systématique ne rendrait pas compte de la rétention indiquée.

### D5. Identification du couple rédox

Le zinc est le réducteur, car $\mathrm{Zn}\to\mathrm{Zn^{2+}}+2e^-$. Le dérivé organique 7 est l’oxydant. L’élimination de deux substituants forme la double liaison de 8 et correspond au bilan $7+2e^-\to8+\mathrm{Br^-}+\mathrm{AcO^-}$.

### D6. Signature infrarouge

> Chercher une bande qui disparaît et une autre qui apparaît. Une bande commune aux deux spectres aide à identifier la famille des composés et est moins utile pour suivre leur interconversion.

La bande à $554\ \mathrm{cm^{-1}}$, compatible avec C–Br dans 7, disparaît. Une bande à $1651\ \mathrm{cm^{-1}}$ compatible avec C=C apparaît dans 8. Le signal carbonyle proche de $1747\ \mathrm{cm^{-1}}$ demeure dans les deux molécules et ne permet pas, à lui seul, de les distinguer.

### D7. Addition sur l’alcène

> [!INDICATION]
> Colorier mentalement les deux faces de la double liaison. Le pont bromonium et le doublet de l’eau se présentent sur deux faces opposées. Pour identifier l’anomère formé, comparer ensuite OH en C1 au bras porté par C5.

Les carbones de la double liaison sont C1, voisin de l’oxygène cyclique, et C2, voisin de C3–OAc. Le produit 10 est une **2-bromo-2-désoxyaldose** encore acétylée en O3, O4 et O6. Le nouveau OH est à C1 et Br à C2.

1. Le doublet $\pi$ de C1=C2 attaque le brome électrophile du NBS. Les électrons de la liaison N–Br reviennent sur N. Un doublet de Br ferme le pont à trois centres C1–Br$^+$–C2, accompagné de l’anion succinimidate.
2. Un doublet de l’eau attaque C1 par la face opposée au pont. La liaison C1–Br se rompt vers Br et la liaison C2–Br reste en place. L’oxygène du cycle stabilise le caractère oxocarbénium en C1 et favorise cette ouverture régiosélective. Le groupe introduit est d’abord $\mathrm{-OH_2^+}$.
3. Un transfert de proton vers le succinimidate donne le OH anomérique et le succinimide neutres. Les charges se compensent à chaque étape et **l’addition de Br et OH est anti**.

Dans la projection de la figure 7, le groupe $\mathrm{CH_2OAc}$ de C5 est en arrière du plan de la page. Si Br arrive de ce côté, Br en C2 se retrouve du même côté que ce groupe et OH en C1 du côté opposé : c’est la forme $\alpha$ de série D-manno, $(1S,2S)$. L’autre attaque faciale donne la forme $\beta$ de série D-gluco, $(1R,2R)$. Ce sont les produits directs d’ouverture. Les données sur le NBS fixent la relation trans, sans préciser la proportion entre les deux approches faciales.

![Figure 4 — Deux ouvertures anti possibles. Coin plein vers le lecteur, coin hachuré à l’arrière. Au-dessus et au-dessous se rapportent aux faces du sucre en convention de Haworth.](figures/bromhydrines.svg)

### D8. Classe mécanistique

La première interaction de la liaison $\pi$ avec l’électrophile, suivie de la capture d’une espèce nucléophile, correspond à une addition électrophile sur alcène.

### D9. Énergies des intermédiaires

La figure 10 classe les intermédiaires par énergie croissante dans l’ordre int3, int1, int2. Int2 a une conformation de type bateau croisé, plus haute en énergie que celle de type chaise de int1. Int1 et int3 présentent tous deux une géométrie de type chaise et conservent les mêmes orientations pour les groupes acétoxy et acétoxyméthyle. Le fluor porté par C2 est axial dans int1 et équatorial dans int3. La disposition équatoriale réduit les contacts 1,3-diaxiaux et concorde avec le niveau énergétique plus bas de int3.

### D10. Voie majoritaire

> Repartir du même niveau d’énergie pour comparer les hauteurs des deux premiers cols. Comparer les deux produits au bas du graphique répondrait à une question portant sur l’équilibre.

Les deux chemins partent du même niveau et la première barrière menant vers int2 est plus basse que celle qui mène à int1. Le passage par int2, puis int3, est donc cinétiquement favorisé dans le diagramme proposé et conduit au produit 9. L’écart d’énergie entre les produits finaux ne fixe pas le rapport d’un mélange sous contrôle cinétique.

### D11. Postulat de Hammond

Pour une étape élémentaire, l’état de transition ressemble davantage à l’espèce qui lui est la plus proche en énergie. Dans le diagramme, la première formation d’un intermédiaire est endoénergétique sur les deux voies. Un raisonnement fondé uniquement sur des états de transition tardifs et analogues à ces intermédiaires ferait attendre que le plus stable, int1, soit aussi le plus facilement atteint. Cela conduirait à prévoir épi9 majoritaire, contrairement au diagramme et à l’expérience. Le postulat porte sur les structures et n’impose pas une correspondance quantitative entre les énergies de deux barrières sur des chemins différents. L’approche des deux faces et les interactions stériques dans les états de transition interviennent aussi.

## Références

[Sujet du concours](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/rdp2018-physchim-sansinfo_0.pdf) · [Rapport du jury](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/pc_rdp_2018_0.pdf)
