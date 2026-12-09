# Centrale-Supélec PC — Chimie 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

Comment empêcher un alcool d'agir pendant son transport, puis le libérer à l'endroit choisi ? Le sujet fait intervenir deux sélectivités différentes. L'optique détermine **où** l'excitation est appréciable. La structure du protecteur détermine **quelle liaison** peut ensuite être rompue. La fluorescence sert à lire le résultat, non à provoquer la coupure.

- **I, Q1–Q10.** Passer de l'énergie d'un photon au diagramme d'OM d'un complexe, puis de l'énergie à la probabilité d'excitation dans un faisceau.
- **II, Q11–Q35.** Construire une liaison C=C, choisir des protections compatibles et expliquer une lactonisation. Exploiter ensuite trois mesures différentes : couplages RMN, absorbance en fonction du pH, fluorescence en fonction du temps.
- **III, Q36–Q51.** Raisonner sur une synthèse organique à partir du produit attendu, lire un protocole d'extraction, puis distinguer trois questions : où le nucléophile attaque-t-il, comment le cycle s'ouvre-t-il et quel tautomère est favorisé ?
- **IV, Q52.** Rassembler les conditions nécessaires à l'utilisation *in vivo*, sans confondre une preuve de principe en solution avec une validation biologique.

**Gestion des 4 h.** Avec 52 questions, les calculs courts comptent. Une répartition possible est de consacrer 35 min à I, 100 min à II, 80 min à III, 5 min à IV et 20 min aux vérifications. Les bilans électroniques, la puissance moyenne, l'arrondi d'incertitude, la loi de Beer–Lambert et le rendement isolé sont accessibles indépendamment de la réussite des mécanismes. Pour ceux-ci, repérer dès le brouillon le carbone du futur carbonyle et l'oxygène qui restera lié à l'alcool.

Les tableaux numériques et le programme du document réponse sont exploitables dans le texte fourni. En revanche, une graduation d'axe sans courbe ni raies ne constitue pas une mesure : les solutions indiquent comment terminer les lectures concernées sur un exemplaire graphique.

## Partie I — Comparaison des excitations mono et biphotonique

On cherche d'abord combien d'énergie l'entité doit recevoir. On examine ensuite la manière de lui fournir cette énergie : à énergie totale identique, absorber deux photons simultanément n'a pas la même probabilité qu'en absorber un seul.

### I.A – Excitation monophotonique

### Q1
> [!INDICATION]
> Partir de la fréquence du rayonnement, puis utiliser la relation de propagation dans le vide.

#### Solution
Un photon de fréquence $\nu$ transporte l'énergie $h\nu$. L'absorption fait monter l'entité du niveau fondamental au niveau excité ; l'énergie gagnée est donc positive. En substituant $c/\lambda_1$ à la fréquence :
$$\boxed{\Delta E=E_{\rm exc}-E_{\rm fond}=\frac{hc}{\lambda_1}}.$$
Il s'agit de l'énergie **par entité** : il n'y a pas de facteur $N_A$.

### Q2
> [!INDICATION]
> Quel réactif peut fournir l'électron qui manque pour passer du degré d'oxydation IV au degré III ?

> [!INDICATION]
> Équilibrer d'abord le transfert électronique, puis réintroduire les eaux de coordination et les chlorures.

#### Solution
Dans le chlorure, le titane est au degré IV. Les deux demi-équations utiles, en notation d'ions hydratés, sont :
$$\begin{aligned}
\mathrm{Ti^{4+}}+\mathrm e^-&\longrightarrow\mathrm{Ti^{3+}},\\
\mathrm{Zn}&\longrightarrow\mathrm{Zn^{2+}}+2\,\mathrm e^- .
\end{aligned}$$
Un zinc peut donc réduire deux titanes. Le réducteur appartient bien au couple de plus faible potentiel standard. En écrivant la réaction à partir du composé introduit et avec le complexe effectivement étudié, on obtient :
$$\boxed{2\,\mathrm{TiCl_4}+\mathrm{Zn}+12\,\mathrm{H_2O}\longrightarrow2\,[\mathrm{Ti(H_2O)_6}]^{3+}+\mathrm{Zn^{2+}}+8\,\mathrm{Cl^-}}.$$
Les charges du membre de droite se compensent. Le milieu est acide, mais aucun proton n'est nécessaire dans ce bilan particulier.

### Q3
> [!INDICATION]
> Après filtration du zinc en excès, chercher dans les données un oxydant apporté par l'air.

#### Solution
Le dioxygène peut être réduit en eau en milieu acide. Son potentiel standard, 1,23 V, dépasse nettement les 0,06 V de Ti(IV)/Ti(III). Il peut donc prendre des électrons à l'espèce que l'on souhaite observer :
$$4\,\mathrm{Ti^{3+}}+\mathrm{O_2}+4\,\mathrm{H^+}\longrightarrow4\,\mathrm{Ti^{4+}}+2\,\mathrm{H_2O}.$$
La concentration de l'absorbeur Ti(III) diminuerait au cours du temps. **L'argon protège l'échantillon de l'oxygène ; il ne réduit pas lui-même le titane.**

### Q4
> [!INDICATION]
> Écrire d'abord la configuration de l'atome neutre ; distinguer l'ordre de remplissage de l'ordre d'ionisation.

#### Solution
Avec 22 électrons, l'atome de titane a un cœur $[\mathrm{Ar}]$ et quatre électrons de valence, $3d^24s^2$. Pour former le cation, on enlève d'abord les électrons de la couche $n=4$. Le troisième électron enlevé est donc un $3d$. Il reste **$[\mathrm{Ar}]\,3d^1$**, soit un seul électron dans les orbitales de valence à placer côté métal.

### Q5
> [!INDICATION]
> Compter uniquement les doublets de l'eau qui interviennent dans le diagramme de donation $\sigma$.

> [!INDICATION]
> Avec des ligands situés sur les axes, quelles orbitales $d$ du métal pointent entre les ligands ?

#### Solution
Une eau intervient par **un doublet** donneur. Les six combinaisons appropriées des orbitales de ligand contiennent donc 12 électrons. Avec l'électron $3d$ du métal, il y en a 13 à répartir au centre du diagramme.

1. Remplir par des paires les **six OM liantes** issues des interactions $\sigma$ : une $a_{1g}$, trois $t_{1u}$ et deux $e_g$.
2. Placer le dernier électron, célibataire, dans l'une des trois **$t_{2g}$ non liantes**. Les orbitales métalliques $d_{xy},d_{xz},d_{yz}$ sont orientées entre les directions métal–ligand.
3. Ne rien placer dans les deux **$e_g^*$** à caractère $d_{z^2},d_{x^2-y^2}$ ni dans les autres niveaux antiliants.

Sur les fragments isolés, inscrire un électron sur le groupe des $3d$ et six doublets du côté des ligands. Le choix d'une case particulière parmi les trois $t_{2g}$ dégénérées est arbitraire.

> [!PIEGE]
> Le remplissage $t_{2g}^1$ décrit les électrons du bloc $d$, pas tous les électrons représentés dans le diagramme d'OM.

### Q6
> [!INDICATION]
> Identifier la promotion de plus basse énergie à l'intérieur du bloc issu des orbitales $d$.

> [!INDICATION]
> Une fois le maximum d'absorption repéré, calculer une énergie en joules, puis la convertir en électron-volts.

#### Solution
La flèche part de la case $t_{2g}$ occupée et arrive dans une case $e_g^*$ vide. Elle représente l'excitation de l'électron $d$ ; elle ne représente pas la rupture d'une liaison Ti–O. Pour chiffrer la séparation, on utilise la longueur d'onde au sommet de la bande :
$$\Delta_o\,(\mathrm{eV})=\frac{hc}{e\,\lambda_{\max}}\simeq\frac{1240}{\lambda_{\max}\,(\mathrm{nm})}.$$
Les repères 400 et 700 nm correspondent respectivement à 3,1 et 1,8 eV. Une absorption vers 500 nm donne **environ 2,5 eV**, ce qui situe l'écart cherché. Le tracé de la figure 3 manque dans l'extraction ; 500 nm est ici un repère d'ordre de grandeur, pas une lecture précise du maximum.

### I.B – Excitation biphotonique

### Q7
> [!INDICATION]
> Conserver les mêmes niveaux initial et final. Ce sont les énergies des photons qui s'ajoutent.

#### Solution
Dans la seconde expérience, chaque photon apporte $hc/\lambda_2$ et il en faut deux pour franchir $\Delta E$. La comparaison avec Q1 donne :
$$\frac{2hc}{\lambda_2}=\frac{hc}{\lambda_1}.$$
La longueur d'onde, inversement proportionnelle à l'énergie d'un photon, est donc **deux fois plus grande**. En doublant les longueurs d'onde visibles de la bande du titane, on atteint le **proche infrarouge**, typiquement autour du micromètre.

### Q8
> [!INDICATION]
> Comparer le nombre de photons par unité de surface et par unité de temps au foyer et de part et d'autre du foyer.

#### Solution
Pour une absorption à un photon, le taux d'excitation est proportionnel au flux photonique. Pour une absorption simultanée à deux photons, il faut que deux photons soient disponibles au voisinage de la même entité dans un intervalle extrêmement court. Le taux varie comme le **carré** du flux.

La focalisation diminue la section du faisceau et l'impulsion concentre l'énergie dans le temps. C'est donc près du foyer que le taux à deux photons devient appréciable. Dès que la section augmente de nouveau, il chute beaucoup plus vite qu'un taux à un photon. La zone excitée est un **petit volume**, et non un point géométrique de volume nul.

### Q9
> [!INDICATION]
> Calculer d'abord l'énergie délivrée pendant une seule impulsion. Combien de telles impulsions sont envoyées par seconde ?

#### Solution
Pour l'impulsion assimilée à un créneau, l'aire sous la courbe puissance–temps est l'énergie :
$$E_{\rm imp}=P_{\rm crête}\tau\simeq1{,}5\times10^{-8}\ \mathrm J.$$
La fréquence de répétition est $76\times10^6\ \mathrm{s^{-1}}$. Il en résulte :
$$\begin{aligned}
P_{\rm moy}&=fE_{\rm imp}\\
&\simeq 1{,}14\ \mathrm W .
\end{aligned}$$
Le rapport $P_{\rm moy}/P_{\rm crête}$ vaut $\tau f=3{,}8\times10^{-6}$ : la puissance de crête est environ $2{,}6\times10^5$ fois plus élevée. **L'effet recherché dépend du flux instantané**, alors que la quantité d'énergie déposée pendant une longue irradiation dépend de la puissance moyenne. Le caractère pulsé contribue ainsi à ménager les tissus, sans impliquer une absence absolue de dommages au foyer.

> [!METHODE]
> Pour un train d'impulsions, distinguer trois unités : le watt pour une puissance, le joule pour l'aire d'une impulsion, la seconde inverse pour la fréquence de répétition.

### Q10
> [!INDICATION]
> Comparer ce que les constituants du tissu absorbent à $\lambda_2$ et ce qu'ils absorberaient à $\lambda_2/2$.

#### Solution
Pour un laser de 700 à 980 nm, l'excitation à un seul photon de même énergie totale se ferait de 350 à 490 nm. Dans cette région UV-visible, plusieurs pigments et autres constituants cellulaires absorbent fortement. Il existe dans le proche infrarouge une fenêtre où l'absorption d'ensemble est plus faible ; cela ne signifie pas que l'eau soit transparente à tout l'infrarouge.

À épaisseur égale, une absorbance moindre correspond à une transmission $10^{-A}$ plus grande. **Des photons atteignent donc plus facilement un foyer profond** avant d'être absorbés par les espèces non ciblées. Cet argument de propagation est distinct de l'argument de localisation en $I^2$ de Q8.

## Partie II — Photolibération d'un alcool protégé sous forme d'ester cinnamique

Le squelette à suivre est $\mathrm{Ar{-}CH{=}CH{-}CO_2Et}$. Il contient trois fonctions utiles : C=C pour changer la géométrie, un OH aromatique pour attaquer, un ester pour restituer l'alcool.

### II.A – Synthèse d'un alcool protégé

### Q11
> [!INDICATION]
> Les deux réactifs peuvent bromer le substrat. Comparer plutôt leurs états physiques et l'exposition de l'opérateur.

#### Solution
À 20 °C, le dibrome est liquide et sa pression de vapeur saturante est déjà de 23,3 kPa. Une quantité importante de vapeurs corrosives, mortelles par inhalation, peut être émise pendant son transfert. Le tribromure de pyridinium fond au-dessus de 130 °C : c'est un sel solide que l'on peut peser, beaucoup moins volatil.

L'ion tribromure peut libérer du dibrome selon $\mathrm{Br_3^-\rightleftharpoons Br_2+Br^-}$. Le remplacement conserve donc la réactivité recherchée tout en **réduisant le risque d'exposition aux vapeurs de dibrome** ; il ne rend pas la manipulation inoffensive.

### Q12
> [!INDICATION]
> Faire la coupure rétrosynthétique de la liaison C=C : quel carbone vient de l'aldéhyde ?

> [!INDICATION]
> Revenir de l'autre carbone vinylique au sel de phosphonium, puis à l'halogénure qui a réagi avec la phosphine.

#### Solution
Dans E, le carbone vinylique lié à Ar provient de $\mathrm{ArCHO}$. Le réactif de Wittig doit donc livrer le fragment $\mathrm{{=}CHCO_2Et}$. D est **$\mathrm{Ph_3P{=}CHCO_2Et}$**, un ylure stabilisé par le groupe ester.

Avant l'action de la base, le carbone de l'ylure porte un H de plus : le sel est $[\mathrm{Ph_3P^+CH_2CO_2Et}]\mathrm{Br^-}$. Il s'obtient par attaque de la phosphine sur le carbone bromé de **$\mathrm{BrCH_2CO_2Et}$**, C. Cette structure a bien quatre carbones, sept hydrogènes, un brome et deux oxygènes. Lors de l'oléfination, l'oxygène de l'aldéhyde est éliminé sous forme de $\mathrm{Ph_3P{=}O}$.

### Q13
> [!INDICATION]
> Comparer la charge et le nombre d'hydrogènes du carbone voisin de P avant et après l'action de la soude.

#### Solution
Le phosphonium possède un $\mathrm{CH_2}$ placé entre $\mathrm{PPh_3^+}$ et le carbonyle de l'ester. Cet environnement rend ses hydrogènes acides. L'ion $\mathrm{HO^-}$ en arrache un, se transforme en eau et laisse le doublet sur le carbone. L'écriture à charges séparées de D est $\mathrm{Ph_3P^+{-}CH^-{-}CO_2Et}$. **La soude forme l'ylure par réaction acido-basique** ; ce n'est pas le réactif qui forme la double liaison avec l'aldéhyde.

### Q14
> [!INDICATION]
> Avant de prévoir une addition sur le carbonyle, examiner la rencontre entre un ylure et un substrat porteur de protons acides.

#### Solution
Dans B, les deux hydroxyles sont ceux de phénols, et le noyau porte de surcroît des bromes attracteurs par induction. L'ylure a un carbone basique. Au lieu d'attaquer $\mathrm{ArCHO}$, il peut capter un proton phénolique : on formerait un phénolate et on reviendrait à un phosphonium. L'aldéhyde resterait alors non transformé malgré la consommation d'ylure. **Protéger les OH évite cette perte de réactif.** C'est une précaution envisageable, non une preuve que l'oléfination sans protection est impossible.

### Q15
> [!INDICATION]
> Reconnaître un éther benzylique. La coupure usuelle n'est pas une hydrolyse de tous les éthers.

#### Solution
Une **hydrogénolyse catalytique**, par $\mathrm{H_2}$ sur Pd/C par exemple, rompt la liaison entre O et le carbone benzylique. Le phénol $\mathrm{ArOH}$ est régénéré et la partie benzyle devient du toluène. La déprotection convient à un phénol benzylique pris isolément ; il faudra vérifier à la Q17 que la molécule ne porte pas une autre fonction sensible à l'hydrogénation.

### Q16
> [!INDICATION]
> Identifier successivement une réaction acide-base, un carbone primaire électrophile et, dans le produit, un carbone lié à deux groupes OR.

#### Solution
1. L'ion hydrure arrache le proton de $\mathrm{ROH}$ ; les électrons de la liaison O–H restent sur O. On forme $\mathrm{RO^-}$ et du dihydrogène.
2. L'alcoolate attaque le **$\mathrm{CH_2}$ portant le chlore** dans $\mathrm{ClCH_2OCH_3}$. Le départ simultané de $\mathrm{Cl^-}$ donne l'éther méthoxyméthylique $\mathrm{R{-}O{-}CH_2{-}O{-}CH_3}$.
3. Le $\mathrm{CH_2}$ central est le carbone d'un **acétal du méthanal**. En milieu acide, la protonation d'un oxygène permet le départ d'un alcool et la formation d'un intermédiaire stabilisé par l'oxygène voisin. L'eau l'attaque ; les échanges de proton et la décomposition de l'hémiacétal achèvent l'hydrolyse.

Le bilan de déprotection est la restitution de **$\mathrm{ROH}$**, avec formation de méthanol et de méthanal en milieu aqueux. L'acide catalyse la réaction ; l'eau intervient dans son bilan.

### Q17
> [!INDICATION]
> Faire le choix en partant de la molécule à la fin de la synthèse. Quels traitements risquent de détruire C=C ou l'ester ?

#### Solution
Trois conditions de déprotection présentent un conflit :

| Protecteur | Fonction du produit mise en danger |
|---|---|
| Benzyle | La double liaison pourrait être hydrogénée lors de l'hydrogénolyse. |
| Méthoxyméthyle | L'ester pourrait être hydrolysé en milieu aqueux acide. |
| *o*-Nitrobenzyle | La lumière UV peut aussi déclencher l'isomérisation du cinnamate. |

Le meilleur choix proposé est donc la **protection par $\mathrm{Me_3SiCl}$ en présence de pyridine**. Après la réaction avec D, $\mathrm{Bu_4NF}$ fournit du fluorure, qui attaque le silicium et permet de régénérer les deux phénols. Aucune des deux fonctions constitutives de l'ester cinnamique n'est la cible de cette déprotection.

> [!METHODE]
> Une protection se choisit autant par les conditions qui l'enlèvent que par celles qui la posent.

### II.B – Mécanisme de la photo-déprotection de l'éthanol

### Q18
> [!INDICATION]
> Garder tous les atomes et toutes les connexions de E. Changer seulement la disposition autour de la double liaison latérale.

#### Solution
Sur un carbone vinylique, Ar est prioritaire sur H ; sur l'autre, $\mathrm{CO_2Et}$ est prioritaire sur H. Ar est ici le noyau **3,5-dibromo-2,4-dihydroxyphényle**. Pour Z, la représentation est :
```text
   Ar     CO2Et
     \   /
      C=C
     /   \
    H     H
```
Dans E, Ar et $\mathrm{CO_2Et}$ se trouvent de part et d'autre de l'axe C=C. On ne passe pas d'un dessin à l'autre par rotation autour d'une liaison simple. Les deux formes ont la même constitution, ne sont pas images l'une de l'autre dans un miroir et sont **diastéréoisomères de configuration**.

### Q19
> [!INDICATION]
> Dans F, remonter de l'oxygène du cycle à l'oxygène du précurseur dont il provient.

> [!INDICATION]
> Compter les chaînons du cycle obtenu si cet oxygène attaque le carbone acyle de l'ester.

#### Solution
C'est le phénol **voisin de la chaîne**, et non celui qui lui est para, qui fournit l'oxygène intracyclique. La photo-isomérisation place le carbone acyle à sa portée. On peut écrire une substitution nucléophile d'acyle intramoléculaire :

1. Le doublet de l'oxygène ortho, particulièrement nucléophile sous forme phénolate, attaque le carbone de C=O. La liaison $\pi$ bascule sur l'oxygène carbonylé : le cycle à six chaînons est constitué.
2. L'oxygène carbonylé reforme la liaison C=O ; la liaison entre le carbone acyle et l'oxygène éthylique se rompt. Les transferts de proton avec le milieu permettent de faire partir ou d'obtenir finalement **$\mathrm{EtOH}$**.
3. Le carbonyle appartient désormais à un ester cyclique conjugué : **la coumarine F**.

Dans E, faire la même fermeture **sans isomériser C=C** imposerait une géométrie trans à l'intérieur du cycle à six chaînons. Le blocage est géométrique : l'ester n'a pas perdu son électrophilie dans l'isomère E.

### II.C – Suivi de la photo-déprotection de l'alcool par spectroscopie de RMN du proton

### Q20
> [!INDICATION]
> Traiter séparément les protons échangeables, le groupe éthyle, le proton aromatique et la paire vinylique.

> [!INDICATION]
> Pour distinguer les signaux de 1 H les plus à gauche, chercher lequel possède le même couplage que le proton vinylique plus à champ fort.

#### Solution
Le mélange contient $\mathrm{D_2O}$. Les protons phénoliques $H_a,H_b$ sont échangeables et ne donnent pas de signal attribuable dans ce spectre. Les deux signaux de plus grande intégration se traitent en bloc : les trois $H_g$ du méthyle donnent un triplet (e), les deux $H_f$ du méthylène lié à O un quadruplet (d), plus déblindé.

Il reste trois protons de 1 H. $H_c$ est le seul H du noyau et donne un singulet, aux faibles couplages à longue distance près. $H_d$, sur le carbone vinylique lié à l'aryle, et $H_e$, sur celui voisin de $\mathrm{CO_2Et}$, sont les deux partenaires d'un grand couplage trans. $H_e$ correspond au doublet c, vers 6 ppm. L'attribution proposée est donc :

| | $H_a$ | $H_b$ | $H_c$ | $H_d$ | $H_e$ | $H_f$ | $H_g$ |
|---|---|---|---|---|---|---|---|
| Tableau A | ⌀ | ⌀ | b | a | c | d | e |

**Vérification graphique :** parmi a et b, le singulet revient à $H_c$ et le doublet à $H_d$. Le tableau suppose a doublet et b singulet ; la seule intégration, égale à 1 pour chacun, ne fixe pas leur ordre et le multiplet fin a disparu de l'extraction.

### Q21
> [!INDICATION]
> Choisir une résonance propre au réactif plutôt qu'une région où les signaux du réactif et des produits se superposent.

#### Solution
Les spectres pris à des temps croissants servent à suivre la consommation de E : ses résonances vinyliques doivent décroître tandis qu'apparaissent celles des espèces formées, notamment la coumarine F. En RMN quantitative, c'est **l'aire**, et non la hauteur maximale d'une raie, qui mesure le nombre de protons correspondants. Pour une résonance isolée de E normalisée à une référence commune :
$$X_E(t)=1-\frac{S_E(t)}{S_E(0)}.$$
On peut aussi comparer, dans un même spectre, les aires de signaux distincts correspondant chacun à un proton de E, Z et F : la fraction de E restant est alors $S_E/(S_E+S_Z+S_F)$.

Si, au dernier spectre, il ne subsiste que le jeu de F, la conversion est complète **à la précision de détection**. Cela est à distinguer de l'annonce par l'énoncé d'une libération quantitative en fin de transformation. Les simples dates 0, 10, 30 et 60 min ne donnent aucun pourcentage, et l'extraction ne conserve pas les aires de la figure 12. Enfin, on suit ici la partie aromatique et vinylique, non les signaux aliphatiques de l'éthanol.

### Q22
> [!INDICATION]
> Ne pas mesurer l'écart entre les centres des deux doublets. Chercher la séparation interne des raies de l'un d'eux.

#### Solution
Noter $\delta_{\rm g}$ et $\delta_{\rm d}$ les deux abscisses d'un doublet. Le couplage vaut la différence en fréquence entre ces deux raies :
$$J=\nu_0\,|\delta_{\rm g}-\delta_{\rm d}|\times10^{-6},$$
avec $\nu_0$ en Hz et les déplacements en ppm. Puisque $\nu_0=250\times10^6\ \mathrm{Hz}$, **chaque centième de ppm correspond à 2,5 Hz**. Les deux doublets d'une même paire de protons doivent donner le même $J$.

- **À 0 min**, il faut tester le domaine du couplage trans de E : 11 à 18 Hz, soit un écart de 0,044 à 0,072 ppm.
- **À 60 min**, pour la coumarine F, les H vinyliques sont contraints en cis. Le domaine cis donné est de 6 à 14 Hz, soit 0,024 à 0,056 ppm.

On s'attend donc à passer d'un grand couplage trans à un couplage cis généralement plus faible. Les plages se recouvrent en partie : c'est un **argument de cohérence** avec la structure, non une preuve exclusive de formation de F plutôt que de Z. Les raies individuelles de la figure 12 ne subsistent pas dans le texte ; on ne peut pas transformer ces domaines en deux mesures expérimentales précises.

### II.D – Compromis hydrophile-lipophile de l'ester cinnamique E

### Q23
> [!INDICATION]
> Arrondir l'incertitude avant de choisir le dernier chiffre significatif du résultat.

#### Solution
L'incertitude fournie est déjà celle associée au niveau de confiance demandé : il n'y a pas lieu de la multiplier à nouveau par un facteur d'élargissement. À un chiffre significatif, $0{,}085329$ s'écrit $0{,}09$. Il faut donc arrondir $8{,}431478$ au centième :
$$\boxed{\mathrm pK_{a,2}=8{,}43\pm0{,}09\quad\text{au niveau de confiance de }95\,\%}.$$
Le $\mathrm pK_a$ est sans unité. Le graphe de droite correspond à la dissociation qui intervient au pH le plus élevé, d'où l'indice 2.

### Q24
> [!INDICATION]
> Ne pas transformer l'ester en acide carboxylique : repérer sur la molécule intacte deux protons pouvant être cédés.

> [!INDICATION]
> Pour proposer le monoanion principal, comparer l'environnement des deux phénols, en particulier leurs voisins immédiats sur le noyau.

#### Solution
Les deux sites de dissociation sont les hydroxyles phénoliques. Soit 1 la position de la chaîne cinnamique. La structure neutre **$\mathrm{AH_2}$** porte 2-OH et 4-OH. Une première déprotonation transforme l'un de ces phénols en phénolate. Les bromes des positions 3 et 5 encadrent 4-OH ; leur effet inductif attracteur stabilise une charge négative à proximité. On propose donc comme structure principale de **$\mathrm{AH^-}$** celle qui porte 2-OH et 4-$\mathrm{O^-}$. La seconde dissociation donne **$\mathrm{A^{2-}}$** avec 2-$\mathrm{O^-}$ et 4-$\mathrm{O^-}$.

La justification est structurale. Une mesure de deux constantes **macroscopiques** classe les états de protonation mais ne mesure pas séparément les proportions de 2-phénolate et de 4-phénolate dans l'ensemble $\mathrm{AH^-}$.

### Q25
> [!INDICATION]
> À concentration totale fixée, l'absorbance d'un mélange de deux formes est une moyenne pondérée de leurs absorbances limites.

> [!INDICATION]
> Éliminer la concentration totale en faisant le rapport de deux différences d'absorbance. Quelle est l'absorbance lorsque les deux formes sont équimolaires ?

#### Solution
Sur l'intervalle acide du tableau 2, on approxime le système par le seul couple $\mathrm{AH_2/AH^-}$. Notons $A_0$ l'absorbance limite de l'acide, $A_1$ celle du monoanion, et $x=[\mathrm{AH^-}]/c$ la fraction de monoanion. À 365 nm, les contributions s'ajoutent :
$$A=(1-x)A_0+xA_1.$$
Ainsi $(A-A_0)/(A_1-A)$ donne $x/(1-x)$, c'est-à-dire le rapport de la base à l'acide. La définition de la constante d'acidité, en prenant la valeur numérique des concentrations en $\mathrm{mol\,L^{-1}}$, devient :
$$[\mathrm{H_3O^+}](A-A_0)=K_{a,1}(A_1-A).$$
On assimile $A_0$ à $0{,}13$ et $A_1$ à $1{,}25$. Deux exploitations sont possibles :

- **Demi-somme des absorbances.** Elle vaut $0{,}69$. Le pH correspondant, interpolé entre 4,7 et 5,2, vaut environ $4{,}87$. À cet endroit $x=1/2$ et le pH vaut le $\mathrm pK_a$.
- **Point intermédiaire.** À pH 4,7, le rapport base/acide vaut $(0{,}60-0{,}13)/(1{,}25-0{,}60)$. La relation $\mathrm pK_{a,1}=\mathrm{pH}-\log_{10}([\mathrm{AH^-}]/[\mathrm{AH_2}])$ donne 4,84. À pH 5,2, le même calcul donne 4,91.

À la précision permise par ces données, **$\mathrm pK_{a,1}\simeq4{,}9$**.

> [!PIEGE]
> Près d'un plateau, l'une des différences d'absorbance est très petite. Son erreur relative peut être grande ; ces points sont mal adaptés au calcul d'un logarithme de rapport.

### Q26
> [!INDICATION]
> Construire un diagramme de prédominance, puis placer les deux bornes de l'intervalle de pH biologique.

#### Solution
En dessous d'environ 4,9, la forme la plus abondante est $\mathrm{AH_2}$. Entre environ 4,9 et 8,4, c'est $\mathrm{AH^-}$. Les deux situations sont donc accessibles dans l'intervalle considéré : à pH 4,5, la forme neutre peut se dissoudre dans un milieu lipidique ; à pH 7,4, les formes ioniques dominent, en particulier le monoanion. Le dianion n'est pas encore majoritaire : son rapport au monoanion y vaut environ $10^{7{,}4-8{,}43}\simeq0{,}09$.

**Le critère acido-basique est favorable** à une alternance entre transport en milieu aqueux et passage dans une membrane. Prédominance n'est cependant pas exclusivité, et un $\mathrm pK_a$ ne donne à lui seul ni un coefficient de partage ni une vitesse de traversée.

### II.E – Application de la fluorescence moléculaire au suivi de la photo-déprotection

### Q27
> [!INDICATION]
> Partir de la transmittance et vérifier le signe en imaginant une cuve qui absorbe.

#### Solution
La transmittance est le rapport transmis/incident. L'absorbance en est l'opposé du logarithme décimal :
$$\boxed{A=-\log_{10}\!\left(\frac{I_t}{I_0}\right)}.$$
Elle est positive si $I_t<I_0$, et nulle pour un milieu entièrement transparent.

### Q28
> [!INDICATION]
> Le rendement quantique s'applique-t-il aux photons incidents, transmis ou effectivement absorbés ?

#### Solution
À partir de Q27, le flux transmis est $I_t=I_0\,10^{-A}$. La différence entre incident et transmis donne le flux absorbé dans le modèle de l'énoncé. En multipliant ce dernier par le nombre de photons fluorescents émis par photon absorbé, on trouve :
$$\boxed{I_F=\Phi_F I_0(1-10^{-A})}.$$
Les intensités sont ici comptées en flux de photons ou dans des unités proportionnelles adaptées. Le détecteur réel ne recueille qu'une partie de la lumière émise : à géométrie constante, ce facteur est incorporé à l'échelle en unités arbitraires.

### Q29
> [!INDICATION]
> À haute dilution, développer la fraction de lumière absorbée, puis appliquer Beer–Lambert à la longueur d'onde d'excitation.

#### Solution
Écrire $10^{-A}=\exp[-(\ln10)A]$ montre que $1-10^{-A}\simeq(\ln10)A$ lorsque $A$ est petit. Pour l'unique espèce absorbante, la loi de Beer–Lambert donne $A=\varepsilon\ell c$. On obtient alors :
$$I_F\simeq (\ln10)\Phi_F\varepsilon\ell I_0c.$$
Dans la normalisation de Q28, **$K=(\ln10)\Phi_F\varepsilon\ell$**. Pour un appareil fixé et un flux excitateur constant, mesurer $I_F$ revient donc à suivre $c$.

> [!PIEGE]
> La linéarité de l'absorbance en concentration ne suffit pas à rendre la fluorescence linéaire à toute concentration : c'est $1-10^{-A}$ qui intervient avant le développement limité.

### Q30
> [!INDICATION]
> Écrire une vitesse pour chaque flèche. Une même vitesse intervient avec des signes opposés pour l'espèce consommée et l'espèce produite.

#### Solution
Posons $x=[\mathrm E]$, $z=[\mathrm Z]$ et $p=[\mathrm F]$. Les vitesses de conversion E vers Z, Z vers E et Z vers les produits valent respectivement $k_1x$, $k_{-1}z$ et $k_2z$. D'où :
$$\begin{aligned}
x'&=-k_1x+k_{-1}z,\\
z'&=k_1x-k_{-1}z-k_2z,\\
p'&=k_2z.
\end{aligned}$$
Au départ, $x=c_0$ et $z=p=0$. Le contrôle immédiat est **$x'+z'+p'=0$** : chaque molécule de E apporte un squelette qui se retrouve soit dans E, soit dans Z, soit dans F. L'éthanol formé en même temps que F n'est pas un quatrième terme dans ce bilan de squelettes.

### Q31
> [!INDICATION]
> Séparer la quantité non encore convertie en produit de sa répartition entre E et Z.

> [!INDICATION]
> Utiliser le rapport imposé par l'équilibre pour n'exprimer qu'une fraction de cette quantité restante.

#### Solution
Le bilan donne $x+z=c_0-p$. Dans l'hypothèse d'équilibration rapide de l'étape réversible, les formes non encore consommées restent dans le rapport $z/x=K^\circ$. La fraction de Z dans l'ensemble E + Z est donc $K^\circ/(1+K^\circ)$. Ainsi :
$$z=\frac{K^\circ}{1+K^\circ}(c_0-p).$$
Or seule Z fournit F. La dernière équation de Q30 devient :
$$\boxed{p'+\alpha p=\alpha c_0},\qquad \alpha=\frac{k_2K^\circ}{1+K^\circ}.$$
Le rapport des constantes aller et retour donne ici $K^\circ=k_1/k_{-1}\simeq0{,}56$, puis $\alpha\simeq7{,}9\times10^{-4}\ \mathrm{s^{-1}}$. La constante effective est inférieure à $k_2$ : seule une fraction du précurseur restant est dans la configuration réactive.

> [!METHODE]
> Un prééquilibre impose un **rapport** de concentrations. Il n'impose pas que chacune de ces concentrations reste constante pendant la formation du produit.

### Q32
> [!INDICATION]
> Au lieu d'intégrer une équation avec second membre, considérer la quantité qui manque encore pour atteindre le plateau.

#### Solution
Pour le reste à convertir $u=c_0-p$, l'équation de Q31 se réduit à $u'=-\alpha u$. Puisque $p(0)=0$, $u(0)=c_0$. La décroissance exponentielle du reste donne :
$$\boxed{[\mathrm F](t)=c_0\bigl(1-\exp(-\alpha t)\bigr)}.$$
On vérifie la limite $c_0$ aux temps longs, conforme à une molécule de coumarine produite par molécule initiale d'ester.

### Q33
> [!INDICATION]
> Comparer trois propriétés indépendantes : le sens de variation, la limite aux temps longs et la forme de la courbe tout au début.

#### Solution
Il n'y a pas de contribution fluorescente de E, de Z ou de l'éthanol dans le modèle considéré. La multiplication de $[\mathrm F](t)$ par $KI_0$ donne donc :
$$I_F(t)=I_\infty(1-\exp(-\alpha t)),$$
où **$I_\infty=KI_0c_0$**. La croissance du signal à partir de zéro et sa saturation sont les comportements attendus lorsque F se forme puis que le précurseur s'épuise.

La prédiction plus contraignante concerne la vitesse : $I_F'(0)=\alpha I_\infty>0$, et la dérivée décroît ensuite continûment. Un signal qui démarre lentement, puis accélère avant de ralentir, **invalide la forme monoexponentielle**, même si son plateau est le bon. C'est ce défaut de mise en route que corrige l'abandon du prééquilibre. Le tracé de la figure 15 n'étant pas conservé, on peut identifier ce critère, mais non mesurer ici une pente initiale expérimentale ni un écart d'ajustement.

### Q34
> [!INDICATION]
> Lire l'ordre des trois composantes dans `y0`. La fonction appelée par Euler doit renvoyer des dérivées, pas les concentrations au pas suivant.

#### Solution
La concentration initiale en E vaut $5{,}7\ \mathrm{\mu mol\,L^{-1}}$, soit $5{,}7\times10^{-6}\ \mathrm{mol\,L^{-1}}$. Z et F sont initialement absents. Les définitions allant des conditions initiales à la fonction dérivée s'écrivent :

```python
E0 = 5.7e-6
Z0 = 0.0
F0 = 0.0
y0 = np.array([E0, Z0, F0])

def f(Y: np.ndarray, t: float):
    E, Z, Finst = Y
    L1 = -k1 * E + km1 * Z
    L2 = k1 * E - (km1 + k2) * Z
    L3 = k2 * Z
    return np.array([L1, L2, L3])
```

Après la résolution par la fonction `euler` fournie, on termine le calcul demandé par :

```python
F = np.array([e[2] for e in Y])
IF = K * I0 * F
```

Le temps est en secondes comme l'exigent les constantes cinétiques. Le flux excitateur intervient comme **facteur d'échelle du signal** avec la convention de `K` de la figure C, pas comme un pas de temps supplémentaire dans la fonction `f`.

### Q35
> [!INDICATION]
> Calculer la première puis la seconde dérivée de la concentration en F à partir de l'état initial réel.

#### Solution
Au premier instant il n'existe que E. La troisième équation du système donne $p'(0)=k_2z(0)=0$. La seconde donne $z'(0)=k_1c_0$ ; par conséquent :
$$p''(0)=k_2k_1c_0>0.$$
La nouvelle courbe part avec une **tangente horizontale** et commence par croître comme $k_1k_2c_0t^2/2$. Après formation d'une réserve de Z, la vitesse augmente, puis la raréfaction du précurseur la fait diminuer. On conserve le plateau final, avec une allure initiale et une inflexion que le modèle de Q33 ne permettait pas.

Cette différence a un sens chimique. Le temps de relaxation du couple E/Z isolé est de l'ordre de $1/(k_1+k_{-1})=200\ \mathrm s$, contre environ 450 s pour $1/k_2$. L'équilibration n'est pas instantanée à l'échelle de la formation du produit. **La meilleure fidélité tient à la prise en compte de ce transitoire**, et non à une modification arbitraire de l'intensité finale. Une validation quantitative demanderait les points expérimentaux.

## Partie III — Photolibération d'un alcool protégé à partir d'une oxazolone

Dans la première voie, l'alcool fait déjà partie du réactif de Wittig. La seconde voie le fait intervenir plus tard, comme nucléophile. Avant d'étudier cette ouverture, on prépare séparément la coumarine qui servira de témoin fluorescent.

### III.A – Synthèse de la coumarine F’

### Q36
> [!INDICATION]
> Tester l'acidité en dessinant la base conjuguée de chaque site envisageable. Où peut-on placer la charge par mésomérie ?

#### Solution
L'arrachement d'un H du groupe $\mathrm{-CH_2-}$ entre $\mathrm{NO_2}$ et $\mathrm{CO_2Et}$ donne un carbanion conjugué aux deux groupements. D'un côté, on peut former une liaison C=C vers le carbone de l'ester en reportant la charge sur l'oxygène carbonylé. De l'autre, on peut former une liaison C=N vers le nitro et délocaliser la charge sur ses oxygènes. Cette stabilisation n'existe pas pour un proton du groupe éthyle.

Les **deux protons initialement équivalents de ce méthylène** correspondent donc au site de première déprotonation caractérisé par le $\mathrm pK_a$ de 5,8.

### Q37
> [!INDICATION]
> Vérifier que la base organique est assez forte, puis chercher une réaction indésirable des hydroxydes avec le substrat.

#### Solution
Pour la réaction du nitroacétate avec la pipéridine, l'ordre de grandeur de la constante est $10^{11{,}2-5{,}8}$ d'après les $\mathrm pK_a$ fournis. La pipéridine est donc bien capable de former le nucléophile carboné. Elle permet aussi des transferts de proton dans le milieu organique de réaction.

La soude n'apporterait pas d'avantage pour cette déprotonation ; elle introduirait un nucléophile capable d'hydrolyser irréversiblement l'ester en milieu basique. Une telle saponification compromettrait la formation de la lactone, elle-même sensible à l'ouverture basique. **La raison du choix est la compatibilité avec les fonctions acylées**, non un manque de basicité de la soude.

### Q38
> [!INDICATION]
> Repérer dans la coumarine la nouvelle liaison C–C formée entre l'ancien aldéhyde et le carbone acide du nitroacétate.

> [!INDICATION]
> Après cette addition, examiner deux transformations encore nécessaires : fermeture de la lactone et formation de la double liaison conjuguée.

#### Solution
Notons $\mathrm{ArCHO}$ le 4-diéthylaminosalicylaldéhyde, Ar conservant son OH ortho. Voici une voie permettant de suivre tous les atomes.

1. **Former la liaison C–C.** La pipéridine arrache un proton de $\mathrm{O_2NCH_2CO_2Et}$. Le carbone nucléophile attaque le carbone de l'aldéhyde, et la liaison $\pi$ du carbonyle se déplace sur O. La protonation de cet alcoolate par l'acide conjugué de la base fournit $\mathrm{Ar{-}CH(OH){-}CH(NO_2){-}CO_2Et}$.
2. **Former la liaison O–acyle.** Le phénol ortho est activé par déprotonation. Son oxygène attaque le carbonyle de l'ester éthylique. Le retour du doublet de l'oxyanion vers C=O chasse $\mathrm{EtO^-}$, qui peut reprendre un proton. On a une lactone à six chaînons, encore saturée entre C3 (portant H et $\mathrm{NO_2}$) et C4 (portant H et OH).
3. **Déshydrater.** Le H en C3 est rendu acide par le nitro et le carbonyle. Sa déprotonation, puis la formation de C3=C4 avec départ de $\mathrm{HO^-}$ en C4, conduisent au système conjugué. Après bilan des échanges de proton, cette étape correspond à la perte d'eau.

Le produit est **la 3-nitrocoumarine F1 substituée en 7 par $\mathrm{NEt_2}$**. On peut aussi envisager une condensation avec déshydratation avant la lactonisation, à condition que la géométrie de l'alcène permette la fermeture. Dans les deux écritures, c'est l'oxygène du phénol qui devient l'oxygène intracyclique, et le carbonyle de l'ester qui reste carbonyle.

### Q39
> [!INDICATION]
> Équilibrer la demi-équation du groupe nitro jusqu'à l'amine en milieu acide. Comparer le nombre d'électrons à ce que peut donner un ion étain(II).

#### Solution
La demi-équation de réduction, avec les fonctions organiques sous leur forme dessinée, est :
$$\mathrm{RNO_2}+6\,\mathrm{H^+}+6\,\mathrm e^-\longrightarrow\mathrm{RNH_2}+2\,\mathrm{H_2O}.$$
Le chlorure d'étain(II) fournit $\mathrm{Sn^{2+}}$, oxydé en $\mathrm{Sn^{4+}}$. Il faut trois ions étain pour fournir les six électrons :
$$\boxed{\mathrm{RNO_2}+6\,\mathrm{H^+}+3\,\mathrm{Sn^{2+}}\longrightarrow\mathrm{RNH_2}+2\,\mathrm{H_2O}+3\,\mathrm{Sn^{4+}}}.$$
Les chlorures ne figurent pas dans le bilan ionique. Si l'on écrit le produit sous forme $\mathrm{RNH_3^+}$ en milieu acide, il faut ajouter un proton de plus à gauche, sans changer le bilan électronique.

### Q40
> [!INDICATION]
> Comparer uniquement le substituant azoté qui change entre F2 et F’. Quel groupe a remplacé un H ?

#### Solution
On doit convertir l'amine primaire $\mathrm{-NH_2}$ en **acétamide $\mathrm{-NHCOCH_3}$**. On peut traiter F2 sous sa forme amine libre par l'anhydride acétique, par exemple en présence de pyridine. L'azote attaque un carbonyle de l'anhydride ; le départ d'acétate puis un transfert de proton donnent F’. Le chlorure d'acétyle avec une base piégeant HCl conviendrait également. Il ne s'agit pas d'acétyler le groupe diéthylamino, qui ne porte pas de N–H.

### III.B – Introduction du substrat alcool

### III.B.1 – Étude du protocole expérimental de la dernière étape

### Q41
> [!INDICATION]
> L'hydrure est mis en contact avec l'alcool avant même l'introduction de l'oxazolone. Quel gaz peut apparaître ?

#### Solution
L'hydrure $\mathrm{H^-}$ est une base très forte : son acide conjugué est $\mathrm{H_2}$, de $\mathrm pK_a$ donné voisin de 35. Il déprotone le butan-1-ol et le gaz formé s'échappe :
$$\boxed{\mathrm{BuOH+NaH\longrightarrow BuO^-Na^++H_2(g)}}.$$
Le rôle recherché est donc la **préparation du butanolate de sodium**, bien plus nucléophile que l'alcool neutre. Il ne faut pas décrire ici une réduction de l'oxazolone par NaH.

### Q42
> [!INDICATION]
> Mettre les trois quantités en millimoles, puis les rapporter toutes à la quantité d'Oxa.

> [!INDICATION]
> Comparer non seulement le cycle à cinq chaînons, mais aussi le substituant de l'oxygène phénolique avant et après la réaction.

#### Solution
À 0 °C, les $500\ \mathrm{\mu L}$ de butanol représentent $0{,}500\times0{,}83=0{,}415\ \mathrm g$. En appliquant le tableau de masses molaires :

| Espèce | Calcul de la quantité | Équivalents par Oxa |
|---|---|---:|
| NaH | $0{,}200/24=0{,}00833\ \mathrm{mol}$ | 3,09 |
| BuOH | $0{,}415/71=0{,}00585\ \mathrm{mol}$ | 2,17 |
| Oxa | $0{,}853/316=0{,}00270\ \mathrm{mol}$ | 1 |

Il y a assez d'hydrure pour transformer tout le butanol en alcoolate. L'alcoolate est lui-même introduit en **léger excès par rapport à deux équivalents**. L'un sert à ouvrir le cycle à cinq chaînons et à former l'ester butylique. L'autre peut prendre l'acétyle du groupe phénolique $\mathrm{ArOCOCH_3}$ d'Oxa : il se forme de l'acétate de butyle et un phénolate. Ce dernier sera protoné au traitement aqueux. Ainsi s'expliquent à la fois la présence de $\mathrm{COOBu}$ et la réapparition de OH dans E’. **Le calcul de rendement se fera par rapport à Oxa.**

La masse molaire 71 utilisée ici est celle imprimée pour BuOH. Avec la masse molaire déduite de $\mathrm{C_4H_{10}O}$, environ $74\ \mathrm{g\,mol^{-1}}$, on obtient encore un peu plus de deux équivalents et la même conclusion.

### Q43
> [!INDICATION]
> Faire l'inventaire après le traitement par l'eau et HCl : l'inventaire n'est plus celui du ballon de réaction anhydre.

> [!INDICATION]
> Distinguer les sels dissous, les produits organiques neutres et les cosolvants qui peuvent se partager.

#### Solution
L'eau détruit l'excès d'hydrure avec dégagement de dihydrogène et protonne le butanolate restant. La neutralisation permet de récupérer le produit organique sous une forme non ionique extractible. Le sodium apporté par NaH et les chlorures apportés par HCl restent principalement dans l'eau.

| Phase | Constituants attendus |
|---|---|
| Aqueuse | Eau, $\mathrm{Na^+}$, $\mathrm{Cl^-}$ ; une partie du THF et du BuOH résiduel. Des produits ioniques d'éventuelles hydrolyses peuvent aussi s'y trouver. |
| Organique | Dichlorométhane, E’ neutre, acétate de butyle formé par transfert d'acétyle, fraction du butanol résiduel et du THF ; éventuellement Oxa non consommée et impuretés organiques. |

Les phases ne sont pas des compartiments parfaitement sélectifs : en particulier le THF est miscible avec l'eau et soluble dans le solvant organique. On ne connaît pas ici les fractions extraites. Le sulfate de magnésium n'intervient qu'**après** la séparation, pour sécher la phase organique.

### Q44
> [!INDICATION]
> Examiner quatre points : formation de deux phases, affinité pour le soluté, récupération du soluté et sécurité.

#### Solution
Le dichlorométhane est suffisamment peu miscible à l'eau pour former une seconde phase. Le produit visé, qui présente un noyau aromatique et plusieurs fonctions polaires mais qui peut être récupéré neutre, y est soluble. Les sels minéraux restent dans la phase aqueuse. Le dichlorométhane étant plus dense que l'eau, on recueille normalement la **couche inférieure**.

Sa température d'ébullition de 40 °C facilite l'élimination à l'évaporateur rotatif sans chauffage important du produit. En contrepartie, sa forte volatilité accroît le risque d'inhalation. Les données signalent notamment irritation, somnolence ou vertiges et suspicion de cancérogénicité. **Bon choix pour la séparation et l'évaporation, mais avec travail sous hotte et filière de déchets halogénés.**

### Q45
> [!INDICATION]
> Partir de la masse de produit pur isolé, et non de la masse de l'huile avant recristallisation.

#### Solution
Le maximum théorique est une mole de E’ par mole d'Oxa limitante. Les $2{,}70\ \mathrm{mmol}$ d'Oxa pourraient donc donner environ $0{,}939\ \mathrm g$ de E’. Après purification, la quantité isolée est :
$$n_{\rm isolé}=\frac{0{,}695}{348}\ \mathrm{mol}\simeq2{,}00\ \mathrm{mmol}.$$
Par conséquent :
$$\boxed{\eta=\frac{n_{\rm isolé}}{n_{\rm Oxa,initial}}\simeq0{,}74=74\,\%}.$$
Le rapport direct $695/853$ serait un rapport de masses de deux espèces différentes, non le rendement de la réaction.

### III.B.2 – Mécanisme d'ouverture du cycle à 5 chaînons

### Q46
> [!INDICATION]
> Repérer les liaisons multiples polarisées, puis chercher si leur caractère électrophile peut être transmis par conjugaison.

#### Solution
Dans le cycle du modèle, **C6 est le carbone carbonylé** et **C4 est le carbone du motif $\mathrm{N3{=}C4{-}O5}$**. Dans les deux cas, le carbone est lié à des hétéroatomes plus électronégatifs et la polarisation appauvrit le carbone en électrons. Ce sont des sites d'addition directe possibles. C2 est lui aussi lié à l'azote, mais sa charge positive calculée est faible.

Il faut également envisager **C1** : la suite $\mathrm{C1{=}C2{-}C6{=}O7}$ forme un système carbonylé $\alpha,\beta$-insaturé. Une forme mésomère plaçant la charge négative sur O7 et la charge positive en C1 rend compte d'une possible addition conjuguée au carbone $\beta$. Cette possibilité ne veut pas dire que C1 porte la plus grande charge partielle positive dans la molécule réelle.

### Q47
> [!INDICATION]
> Lire sur E’ quel carbone a reçu le groupe butoxy. Comparer ensuite deux classements du tableau 4, l'un par charge, l'autre par valeur absolue du coefficient dans la BV.

#### Solution
Le groupe $\mathrm{OBu}$ est lié au carbone de $\mathrm{COOBu}$. C'est donc le **carbone carbonylé C6** de l'oxazolone qui a subi l'addition ouvrante. Le tableau fournit deux informations différentes :

- C6 a la charge $+0{,}30$, devant C4 à $+0{,}24$ et C2 à $+0{,}04$. C'est C6 qui attire le plus, selon ce critère, un nucléophile anionique.
- La BV porte son plus grand coefficient en valeur absolue sur C1 ($0{,}64$), et non sur C6 ($0{,}38$). Un simple critère de recouvrement avec la BV ne donnerait donc pas la régiosélectivité observée.

L'oxygène du butanolate est un centre nucléophile chargé, peu polarisable. L'attaque en C6 est ainsi **cohérente avec un contrôle de charge** plutôt qu'avec le seul contrôle par le plus grand coefficient orbitalaire.

> [!PIEGE]
> Le signe d'un coefficient d'OM désigne une phase de l'orbitale ; ce n'est pas le signe d'une charge atomique.

### Q48
> [!INDICATION]
> Après addition de l'alcoolate au carbonyle, quelle liaison de l'intermédiaire tétraédrique doit se rompre pour ouvrir le cycle tout en conservant le nouvel ester ?

> [!INDICATION]
> Suivre le doublet emporté par l'atome sortant : il peut se délocaliser jusqu'à l'azote.

#### Solution
1. Le doublet de $\mathrm{BuO^-}$ forme une liaison avec C6 et les électrons $\pi$ de C6=O7 vont sur O7. C6 est alors tétraédrique et porte à la fois OBu et l'oxygène cyclique O5.
2. O7 reforme le carbonyle. Si OBu repartait, on reviendrait au réactif ; la voie productive est la **rupture C6–O5**, le doublet allant sur O5. Le cycle est ouvert, le groupe $\mathrm{CO_2Bu}$ constitué.
3. L'extrémité ouverte est un anion délocalisé : $\mathrm{-N3{=}C4(Me){-}O5^-}$ peut s'écrire $\mathrm{-N3^-{-}C4(Me){=}O5}$. La protonation de N au traitement final donne **$\mathrm{-NH{-}C(=O)Me}$**. Une protonation sur O donnerait d'abord la forme imidique, dont on discutera la stabilité.

Ce mécanisme sur Oxa’ explique l'ouverture du cycle. Pour retrouver le produit complet à partir d'Oxa, il faut en outre inclure le transfert de l'acétyle phénolique à un deuxième butanolate, puis la restitution de l'OH phénolique.

### Q49
> [!INDICATION]
> Isoler le motif amide des deux dessins. Barrer toutes les liaisons qui ne changent ni de nature ni d'ordre.

#### Solution
Le passage de E’ à E’’ est une tautomérie :
$$\mathrm{-NH{-}C(=O)Me\ \rightleftharpoons\ -N{=}C(OH)Me}.$$
Seuls trois termes de chaque côté interviennent dans un cycle d'atomisation. Il faut **dépenser** les énergies de dissociation de N–H, N–C et C=O de l'amide, puis **retrancher** celles des liaisons O–H, N=C et C–O reformées dans l'acide imidique :
$$\begin{aligned}
\Delta_rH^\circ&\simeq (D_{\rm N-H}+D_{\rm N-C}+D_{\rm C=O})-(D_{\rm O-H}+D_{\rm N=C}+D_{\rm C-O})\\
&\simeq (1431-1345)\ \mathrm{kJ\,mol^{-1}}\\
&\simeq+86\ \mathrm{kJ\,mol^{-1}}.
\end{aligned}$$
**E’’ est plus haut en enthalpie que E’.** C'est une estimation par des énergies de liaison moyennes, et non une mesure d'enthalpie propre à ces deux molécules en solution.

### Q50
> [!INDICATION]
> La constante d'équilibre se déduit de l'enthalpie libre, pas de l'enthalpie seule. Quelle hypothèse permet ici le passage de l'une à l'autre ?

#### Solution
Les deux entropies standard étant supposées égales, le terme $T\Delta_rS^\circ$ est nul. On emploie donc $\Delta_rG^\circ\simeq+86\ \mathrm{kJ\,mol^{-1}}$ à 10 °C, en négligeant la variation de l'estimation enthalpique sur ce petit intervalle de température. Pour le sens E’ vers E’’ :
$$\begin{aligned}
\ln K^\circ&=-\frac{\Delta_rG^\circ}{RT}\\
&\simeq-\frac{86000}{8{,}314\times283{,}15}\\
&\simeq-36{,}5 .
\end{aligned}$$
Soit **$K^\circ\simeq1{,}4\times10^{-16}$**. Dans une même solution assimilée à idéale, cela représente le rapport $[\mathrm{E''}]/[\mathrm{E'}]$ à l'équilibre. Le signe du résultat est décisif : la forme **amide E’** domine très largement.

> [!PIEGE]
> Avec $R=8{,}314\ \mathrm{J\,K^{-1}\,mol^{-1}}$, convertir 86 kJ en 86 000 J et 10 °C en 283,15 K avant l'exponentielle.

### Q51
> [!INDICATION]
> Fixer le sens dans lequel est définie la constante avant d'utiliser la loi de van ’t Hoff.

#### Solution
Dans le sens E’ vers E’’, la réaction est endothermique. La démonstration du déplacement repose sur :
$$\frac{\mathrm d\ln K^\circ}{\mathrm dT}=\frac{\Delta_rH^\circ}{RT^2}>0.$$
En chauffant, on augmente donc $K^\circ$, c'est-à-dire le rapport de E’’ à E’. Pour **augmenter la proportion de E’**, il faut au contraire **refroidir**. Le choix de 10 °C est cohérent avec cette orientation.

Il importe néanmoins de regarder aussi l'ordre de grandeur : la constante de Q50 est déjà minuscule. La valeur précise de 10 °C ne découle pas du seul équilibre tautomérique ; en pratique, il faut également une vitesse de réaction convenable et limiter les réactions parasites. Un argument thermodynamique ne détermine pas à lui seul les conditions opératoires optimales.

## Partie IV — Conclusion

La dernière question demande de réunir les critères indépendants : transport du précurseur, localisation de l'excitation, chimie de libération et observation.

### Q52
> [!INDICATION]
> Suivre la molécule dans l'ordre chronologique : avant l'irradiation, pendant l'irradiation, puis après la coupure.

#### Solution
- **Avant l'irradiation**, le groupement doit rendre le principe actif inerte, rester stable dans l'obscurité en milieu biologique et être installable sur la fonction visée. Le précurseur doit être assez soluble en milieu aqueux, tout en ayant accès à une forme suffisamment lipophile pour pénétrer dans les cellules.
- **Pendant l'irradiation**, une absorption biphotonique efficace dans la fenêtre du proche infrarouge permet d'atteindre une cible en profondeur et de concentrer la réaction dans le petit volume focal. Un bon rendement de photolibération évite une exposition lumineuse excessive.
- **Après l'excitation**, la transformation chimique doit restituer rapidement et avec un bon rendement le principe actif **intact**, dans les conditions du milieu et sans réactif agressif supplémentaire. Le précurseur et les sous-produits ne doivent pas avoir d'effets indésirables significatifs.
- **Pour le suivi**, former en même quantité que l'alcool une coumarine fluorescente, alors que le précurseur ne fluoresce pas dans les conditions d'observation, fournit un indicateur de l'endroit et de l'avancement de la libération.

La préparation d'un ester d'éthanol ou de butanol démontre un principe chimique ; elle ne suffit pas à établir tous ces critères pour un médicament donné.

## Bilan

Trois raisonnements sont particulièrement transposables. **Pour relier structure et réactivité**, suivre les atomes : l'oxygène ortho entre dans la lactone, l'oxygène éthylique repart avec l'alcool, puis, dans l'autre voie, le butanolate entre sur le carbone qui deviendra celui de l'ester. **Pour exploiter un signal**, identifier ce qu'il mesure : l'écart interne d'un doublet donne $J$, un rapport de différences d'absorbance donne un rapport acide-base, et la fluorescence donne une concentration seulement sous des hypothèses précisées. **Pour départager des modèles cinétiques**, comparer leurs prédictions là où elles diffèrent : ici, une pente initiale nulle révèle le temps nécessaire à la formation de l'intermédiaire, alors que le plateau est commun aux deux descriptions.
