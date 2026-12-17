# Agro-Véto BCPST — Physique-chimie, analyse de documents scientifiques 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

49 questions ou rubriques repérées, dont 48 traitées intégralement. Réponses partielles : 2.15.

## 1.1 à 1.9 · Caractériser et titrer le monomère

> [!INDICATION]
> Comparer les deux hydrogènes vinyliques en les situant par rapport au carboxyle. Pour le titrage, choisir trois repères : départ, demi-équivalence et équivalence.

> [!METHODE]
> Écrire le bilan de matière avant les calculs de pH. Pour une incertitude sur un quotient, propager les incertitudes relatives des grandeurs indépendantes.

**1.1.** La formule $\mathrm{CH_2=C(CH_3)-COOH}$ porte un groupe carboxyle et une double liaison carbone-carbone. Il s’agit de l’acide 2-méthylprop-2-énoïque.

**1.2.** Le carbone terminal de la double liaison porte deux H identiques, ce qui exclut l’isomérie $E/Z$. La molécule ne possède ni carbone asymétrique ni autre élément de chiralité.

**1.3.** Dans $\mathrm{H_2C=C_1(CH_3)-C_2(=O)-OH}$, les trois liaisons autour de chacun des carbones $C_1$ et $C_2$ sont dans un plan, avec des angles proches de 120°. Dans la conformation conjuguée, les deux triangles ont le même plan, les trois liaisons C–H du méthyle gardent leur disposition tétraédrique autour de son carbone. Le recouvrement des orbitales $p$ sur $\mathrm{C=C-C=O}$ confère à la liaison $C_1-C_2$ un caractère double partiel qui la raccourcit.

**1.4.** Du champ faible vers le champ fort, on lit environ 11,4 ppm pour le H acide (1 H), 6,2 et 5,7 ppm pour les deux H de $\mathrm{=CH_2}$ (1 H chacun), 1,9 ppm pour le méthyle (3 H). L’un des H vinyliques est du côté du carboxyle et l’autre du côté opposé. L’intégration donne le rapport $1:1:1:3$.

**1.5.** La soude titrante est dans la burette. Le bécher contient l’acide à doser et un barreau aimanté. La sonde du pH-mètre associe l’électrode indicatrice de verre, sensible à l’activité de $\mathrm{H_3O^+}$, et une électrode de référence de potentiel stable. La réaction est $\mathrm{AH+OH^-\to A^-+H_2O}$. Le pH croît à partir d’environ 3, vaut 4,7 à la demi-équivalence puis présente un saut à l’équivalence basique.

![Montage du titrage et courbe de pH](figures/titrage.svg)

**1.6.** À l’équivalence le méthacrylate, base faible de concentration proche de $0{,}100\times11/31=0{,}0355$ mol/L, produit $[\mathrm{OH^-}]\simeq\sqrt{(K_e/K_a)C}=4{,}2\times10^{-6}$ mol/L avec les constantes de l’annexe. On attend $\mathrm{pH}\simeq8{,}6$. La zone 8,2–10,0 de la phénolphtaléine recouvre le pH d’équivalence dans le saut.

**1.7.** À l’équivalence $C_aV_a=C_bV_e$, donc $C_a=0{,}1000\times11{,}3/20{,}0=0{,}0565$ mol/L.

**1.8.** Dans la solution initiale, si $h=[\mathrm{H_3O^+}]$, l’électroneutralité et la conservation de la matière donnent $K_a\simeq h^2/(C_a-h)$. L’approximation $h\ll C_a$ donne $h=1{,}06\times10^{-3}$ mol/L et $\mathrm{pH}=2{,}97$ (2,98 avec le second degré). La fraction dissociée est de 1,9 %, et l’autoprotolyse de l’eau est négligeable à cette acidité.

**1.9.** On suppose les incertitudes de type B indépendantes et le volume délivré égal à la différence de deux lectures. Avec les volumes en mL, $u(V_e)=\sqrt{0{,}05^2/3+2\times0{,}1^2/12}=0{,}050$, $u(V_a)=0{,}03/\sqrt3=0{,}0173$ et $u(C_b)=0{,}0005/\sqrt3=2{,}89\times10^{-4}$ mol/L. On obtient

$$
\frac{u(C_a)}{C_a}=\sqrt{\left(\frac{u(C_b)}{C_b}\right)^2+\left(\frac{u(V_e)}{V_e}\right)^2+\left(\frac{u(V_a)}{V_a}\right)^2}=0{,}00535.
$$

À 95 % avec $k=2$, $U(C_a)\simeq0{,}0006$ mol/L, soit $[0{,}0559\,;\,0{,}0571]$ mol/L.

> [!JURY]
> Le rapport souligne la nécessité de placer le pKa à la demi-équivalence et de justifier le pH basique à l’équivalence.

## 1.10 à 1.15 · Empreinte covalente et équilibre liquide-vapeur

> [!INDICATION]
> Identifier les deux substituants sur le carbone acétalique. Dans le diagramme binaire, distinguer la composition globale de la composition de la vapeur.

> [!METHODE]
> Suivre verticalement la composition globale fixée. Les quantités des phases peuvent changer pendant un palier de température.

**1.10.** Le carbone issu de l’acétophénone porte Ph et $\mathrm{CH_3}$. Dans le dessin de la figure 2, Ph est axial et le vinylphényle est équatorial. Dans l’autre configuration les deux groupes aromatiques sont trans, tous deux équatoriaux dans la chaise favorable. Le méthyle est alors axial. Un retournement de chaise mettrait les deux groupes volumineux en axial. Le produit représenté ci-dessous et celui de la figure 2 sont des diastéréoisomères.

![Autre diastéréoisomère du 1,3-dioxane, en chaise](figures/chaise.svg)

**1.11.** Il s’agit de l’acétalisation de l’acétophénone par le 1,3-diol du monomère, catalysée par un acide. Le carbonyle est protoné sur O. Un O du diol attaque le carbone du carbonyle, la liaison $\pi$ se déplace vers O et une déprotonation donne l’hémicétal. La protonation du OH issu du carbonyle, suivie du départ d’eau, donne un oxocarbenium. Le deuxième O du diol attaque ce carbone intramoléculairement et la déprotonation forme le cétal cyclique à six chaînons. La liaison covalente fixe l’orientation du gabarit pendant la polymérisation. Son hydrolyse ultérieure libère le gabarit et restaure les OH dans l’empreinte.

**1.12.** Sous 1 bar, les liquides purs bouillent à 110,6 °C (toluène, à gauche) et 100 °C (eau, à droite). Les deux branches de rosée se rejoignent en H, à 84,1 °C et à la fraction molaire d’eau de la vapeur $y_H=0{,}444$. Pour toute composition globale intérieure comportant les deux liquides, l’ébullition commence sur le segment horizontal rouge.

![Diagramme binaire et échauffement isobare schématiques](figures/binaire.svg)

**1.13.** Sous le segment, eau liquide et toluène liquide coexistent, supposés non miscibles. Entre segment et courbe de rosée, on trouve vapeur et toluène liquide à gauche de H, vapeur et eau liquide à droite. Au-dessus des deux branches, tout est vapeur. Au palier, deux composants et trois phases donnent $v=2+2-3=1$ avant fixation de la pression, soit $v_P=0$ sous 1 bar. Les quantités respectives peuvent varier, mais la température et les compositions de phases sont imposées.

**1.14.** À $x_{\rm eau}=0{,}10$, les deux liquides chauffent jusqu’à 84,1 °C. À cette température la vapeur formée contient 44,4 % d’eau et le liquide aqueux s’épuise en premier. La température remonte alors, en présence de toluène liquide et de vapeur, jusqu’au point de rosée pour $y_{\rm eau}=0{,}10$, de l’ordre de 105–110 °C sur le tracé (environ 107 °C). Après disparition de la dernière goutte, seule la vapeur se réchauffe. L’estimation intermédiaire dépend de la courbe, dont l’annexe ne donne que les points remarquables.

**1.15.** La vapeur hétéroazéotropique entraîne l’eau produite. Après condensation, les deux phases se séparent, ce qui permet de retirer l’eau et de renvoyer le solvant dans le milieu. Le quotient de réaction baisse, l’acétalisation progresse. À nombre de moles de vapeur égal, le toluène entraîne davantage d’eau que les trois autres solvants cités (44,4 % contre 22,1 à 30,0 %). Son hétéroazéotrope bout aussi à plus haute température, ce qui peut accélérer la réaction mais requiert plus de chauffage.

## 1.16 à 1.21 · Amorçage radicalaire et dosage en retour

> [!INDICATION]
> Reconnaître l’ordre de l’acte de décomposition et exprimer les temps dans une même unité. Repérer les deux groupes nitro du dinoterbe.

> [!METHODE]
> Employer des flèches à un électron pour les ruptures homolytiques. Pour un bilan redox, faire disparaître les électrons en additionnant les demi-équations.

**1.16.** L’amorceur se scinde selon $\mathrm{AIBN\to N_2(g)+2\,(CH_3)_2C^{\bullet}CN}$. Chaque rupture de liaison C–N laisse un électron sur le carbone.

**1.17.** Un acte élémentaire est un événement moléculaire unique sans intermédiaire. Pour cette décomposition unimoléculaire, $-\mathrm d C/\mathrm dt=kC$ et $C(t)=C^0\exp(-kt)$ à température et volume constants.

**1.18.** À 60 °C, $k=\ln2/(22{,}6\ \mathrm h)=0{,}0307\ \mathrm{h^{-1}}$. Après 50 min, $100[1-\exp(-k\,50/60)]=2{,}52$ %. Cela représente environ 1,0 mg sur 40 mg. Le pourcentage est indépendant de la masse initiale et l’amorceur se consomme progressivement.

**1.19.** La loi d’Arrhenius donne $k_{20}/k_{60}=\exp[-(123000/8{,}31)(1/293{,}15-1/333{,}15)]$. Ainsi $k_{20}\simeq7{,}1\times10^{-5}\ \mathrm{h^{-1}}$, environ 430 fois plus petit. À température ambiante, la production de radicaux pendant la durée de l’expérience serait beaucoup plus lente.

**1.20.** Pour $R^{\bullet}=\mathrm{(CH_3)_2C^{\bullet}CN}$, on obtient $R-\mathrm{CH_2-C^{\bullet}(CH_3)-COOH}$. Un électron de la liaison $\pi$ et celui de $R^{\bullet}$ forment la liaison au carbone terminal. L’autre électron $\pi$ reste sur le carbone substitué, conduisant au radical tertiaire stabilisé par rapport au radical primaire de l’autre orientation.

**1.21.** En notant Ar le reste du dinoterbe, la réaction est
$$
\mathrm{Ar(NO_2)_2+14H^++6Sn^{2+}\to Ar(NH_3^+)_2+4H_2O+6Sn^{4+}}.
$$
L’étain(II) restant vérifie $\mathrm{Cr_2O_7^{2-}+14H^++3Sn^{2+}\to2Cr^{3+}+7H_2O+3Sn^{4+}}$. Six électrons sont échangés, d’où $\log_{10}K\simeq6(1{,}33-0{,}14)/0{,}06=119$ à 298 K. La différence entre l’étain(II) introduit et trois fois la quantité de dichromate à l’équivalence donne l’étain consommé, égal à six fois la quantité de dinoterbe. L’atrazine ne porte aucun groupe nitro et ce bilan de dosage ne s’y applique pas.

> [!JURY]
> Le jury relève que les deux groupes nitro doivent être pris en compte et que le bilan doit être équilibré en charges.

## 2.1 à 2.10 · Extraire le gabarit et mesurer la fixation

> [!INDICATION]
> Retrouver les deux esters entre la matrice et le gabarit. Repérer ensuite les unités des axes avant de comparer les ajustements.

> [!METHODE]
> Le modèle de Scatchard se lit sur une pente et une intersection avec l’axe des abscisses. Pour Freundlich, transformer les deux axes en logarithmes et utiliser les neuf points.

**2.1.** Soit $B$ le squelette binaphtalène et $P$ un segment du réseau. Le précurseur peut être figuré par $P-\mathrm{C(O)-O}-B-\mathrm{O-C(O)}-P$. L’hydrolyse basique rompt les deux liaisons ester. Le réseau conserve deux carboxylates, $P-\mathrm{COO^-}$, orientés vers la cavité. Le gabarit dihydroxylé est détaché et se trouve essentiellement sous forme diphénolate dans le milieu fortement basique.

**2.2.** Sur chacun des esters, le doublet de $\mathrm{OH^-}$ attaque le carbone carbonylé, tandis que le doublet $\pi$ passe sur O. L’intermédiaire tétraédrique reforme le carbonyle en expulsant l’aryloxyde. Le carboxyle ainsi formé cède un proton à une base et reste fixé sous forme carboxylate. L’excès de base déprotone aussi les deux phénols du gabarit.

**2.3.** Le rinçage emporte la base et des espèces solubles. L’acidification régénère les fonctions $P-\mathrm{COOH}$ et les phénols de l’empreinte. L’extraction à chaud par l’acétonitrile dissout et entraîne le gabarit organique qui pourrait rester dans le réseau réticulé insoluble. Ce solvant organique polaire, aprotique et miscible à l’eau, peut solvater la molécule et concurrencer certaines interactions avec la cavité. Un gabarit résiduel, remis en solution ensuite, pourrait fausser un dosage.

**2.4.** Le solvant de synthèse a déterminé le gonflement du réseau et les équilibres d’association du monomère et du gabarit. Le réemployer rapproche la cavité de sa géométrie initiale et reproduit la compétition du solvant pour les sites. Une autre polarité ou un autre pouvoir de liaison hydrogène modifierait la fixation mesurée.

**2.5.** À faible concentration, davantage de molécules disponibles occupent davantage de sites. À forte concentration, les sites accessibles sont presque tous occupés. Le plateau de la figure 6 donne environ $0{,}45\ \mathrm{\mu mol}$ pour 10 mg de PEM, soit environ $45\ \mathrm{\mu mol\,g^{-1}}$.

**2.6.** Pour une seule famille homogène, le graphe $n/[\mathrm{ME}]$ en fonction de $n$ serait une droite de pente $-K$. Le changement de pente de la figure 7 suggère au moins deux populations d’affinités différentes. Les premiers sites occupés, minoritaires, fixent plus fortement la cible.

**2.7.** La lecture des pentes en valeur absolue donne $K_1=3{,}1\times10^{-2}$ et $K_2=5{,}8\times10^{-4}$ mL/nmol. Puisque $1\ \mathrm{mL/nmol}=10^6\ \mathrm{L/mol}$, ces valeurs sont $3{,}1\times10^4$ et $5{,}8\times10^2$ L/mol. Les sites de la portion initiale ont une affinité environ 53 fois supérieure.

**2.8.** L’intersection avec l’axe horizontal vaut $b/K$. On trouve $3{,}0/0{,}031=97$ nmol et $0{,}37/(5{,}8\times10^{-4})=638$ nmol, soit environ 0,097 et 0,64 µmol. Les sites à forte affinité ont une moindre capacité apparente. La lecture directe du plateau (0,45 µmol) est comprise entre ces extrapolations. Leur somme ne constitue pas un bilan de sites mesuré : chaque droite est un ajustement local d’une même courbe.

**2.9.** En prenant les valeurs numériques dans les unités du tableau 2, l’ajustement des neuf points donne
$$
\log_{10}n=4{,}829+0{,}652\log_{10}[\mathrm{ME}],\qquad R^2=0{,}9982.
$$
Ainsi $n=a[\mathrm{ME}]^m$ avec $a\simeq6{,}74\times10^4$ en $\mathrm{nmol}\,(\mathrm{mol\,L^{-1}})^{-m}$ et $m=0{,}652$ sans unité. La linéarité en coordonnées logarithmiques rend le modèle cohérent sur le domaine mesuré. L’exposant inférieur à un révèle une hétérogénéité des sites.

**2.10.** Le PNI donne $m=0{,}722$, plus proche de 1. L’impression ajoute à des environnements de fixation non spécifique des cavités plus affines organisées autour du gabarit. La distribution des affinités devient plus large dans le PEM.

> [!JURY]
> Le rapport insiste sur l’unité des constantes de fixation et la discussion de l’indice d’hétérogénéité.

## 2.11 à 2.21 · Suivre le tensioactif phosphoré

> [!INDICATION]
> Suivre séparément la chaîne longue protégée et la chaîne allylique portée par P. Le groupement noté Ar dans l’énoncé comprend un méthylène benzylique.

> [!METHODE]
> Identifier la liaison modifiée à chaque flèche de la figure 8. Distinguer une addition de radical, une substitution nucléophile sur un dérivé d’acide, une oxydation et une réaction acide-base.

**2.11.** $\mathrm P$ a pour configuration $[\mathrm{Ne}]3s^23p^3$, en troisième période et groupe 15. Avec cinq électrons de valence, les extrêmes usuels sont $-\mathrm{III}$ (trois électrons attribués en plus) et $+\mathrm V$ (cinq attribués en moins).

**2.12.** Dans $\mathrm{Ph-P(=O)(H)-OEt}$, les deux O comptent chacun $-\mathrm{II}$ et Ph, H et Et chacun $+\mathrm I$ selon la convention demandée. On trouve $+\mathrm I$ pour P. Dans la molécule finale, P porte trois groupes carbonés et un O doublement lié, d’où $-\mathrm I$ pour P avec la même convention.

**2.13.** Un radical initiateur arrache H du phosphinate et donne $Q^{\bullet}=\mathrm{PhP^{\bullet}(=O)(OEt)}$. Avec $\mathrm{CH_2=CH}-L$, le radical phosphoré s’ajoute au carbone terminal, donnant $Q-\mathrm{CH_2-CH^{\bullet}}-L$. Le seul électron restant de la liaison $\pi$ est sur le carbone secondaire. Celui-ci prélève un H sur une seconde molécule de phosphinate. On forme $A=Q-\mathrm{CH_2-CH_2}-L$ et on régénère $Q^{\bullet}$. Le radical primaire de l’autre orientation est moins stable.

**2.14.** $B=\mathrm{CH_2=CH-CH_2MgBr}$ est le bromure d’allylmagnésium. Son carbone nucléophile remplace le groupe éthoxy sur P, avec conservation du groupe allyle à trois carbones.

**2.15.** La transformation de principe est l’insertion de Mg dans la liaison C–Br du bromure d’allyle, donnant B. Un solvant donneur de doublet coordonne le magnésium. L’eau détruit B par protonation en propène, l’oxygène peut l’oxyder et un couplage avec le bromure d’allyle donne l’hexa-1,5-diène. Cette réponse couvre le principe et les réactions parasites. La mise en œuvre expérimentale est laissée de côté.

**2.16.** Sur le fragment $P-\mathrm{CH_2-CH=CH_2}$ de C, la protonation du carbone terminal donne préférentiellement le carbocation secondaire $P-\mathrm{CH_2-CH^+-CH_3}$. L’eau l’attaque puis l’oxonium se déprotone, d’où $P-\mathrm{CH_2-CH(OH)-CH_3}$. Cette hydratation selon Markovnikov place OH au milieu, tandis que D porte l’alcool primaire terminal $P-\mathrm{CH_2-CH_2-CH_2OH}$.

**2.17.** Dans le spectre RMN du proton de D, les trois H vinyliques vers 5–6 ppm disparaissent. Le nouveau $\mathrm{CH_2OH}$ (2 H) résonne typiquement vers 3,4–3,8 ppm et le proton OH est échangeable. En IR, on attend une nouvelle bande O–H large vers 3200–3600 $\mathrm{cm^{-1}}$ et la perte des bandes de l’alcène terminal. Les signaux aromatiques subsistent dans C et D.

**2.18.** L’anhydride méthacrylique est le dérivé d’acide dessiné. Dans E, le fragment court de D devient $P-\mathrm{(CH_2)_3-O-C(O)-C(CH_3)=CH_2}$, la chaîne longue restant protégée. C’est une estérification par substitution nucléophile acyle. Le doublet de l’alcool attaque un carbonyle de l’anhydride, le doublet $\pi$ va sur O. Le tétraèdre reforme le carbonyle avec départ du méthacrylate, puis une base déprotone l’ester protoné. La DMAP peut d’abord donner un acylpyridinium plus réactif et est régénérée ; la triéthylamine capte l’acide.

**2.19.** Soit $Ar'=p$-méthoxyphényle et $R$ le reste de E jusqu’à l’O de l’éther. Le bilan vers l’hémiacétal est
$$
R-\mathrm{O-CH_2}-Ar'+\mathrm{DDQ+H_2O}\to R-\mathrm{O-CH(OH)}-Ar'+\mathrm{DDQH_2}.
$$
L’éther est le réducteur, la quinone DDQ est l’oxydant. L’hémiacétal se scinde en $R-\mathrm{OH}$ (F) et $Ar'-\mathrm{CHO}$. F est donc E avec un OH à l’extrémité de la chaîne longue, le méthacrylate restant sur la courte. Le groupe $p$-méthoxybenzyle a protégé l’alcool long, empêchant notamment sa réaction avec l’organomagnésien puis son estérification simultanée.

**2.20.** Dans la pyridine, N donne son doublet au S déficient en électrons de $\mathrm{SO_3}$. Une écriture de l’adduit est $\mathrm{Py^+-S(=O)_2-O^-}$, avec délocalisation sur les O. Le soufre présente quatre directions de liaison et aucun doublet libre ($AX_4$), donc une géométrie tétraédrique.

**2.21.** L’O de l’alcool terminal de F attaque le S électrophile de l’adduit, avec départ de la pyridine et transfert de proton. Le bilan est $R-\mathrm{OH}+\mathrm{Py\cdot SO_3}\to[R-\mathrm{O-SO_3}]^-\,[\mathrm{PyH}]^+$. C’est une substitution nucléophile au soufre, suivie d’une réaction acide-base. Le fragment méthacrylate est conservé.

## 3.1 à 3.7 · Capturer l’atrazine, y compris dans une eau naturelle

> [!INDICATION]
> Comparer le polymère imprimé au témoin à chacune des trois étapes. La rétention au dépôt et la récupération après élution sont deux mesures différentes.

> [!METHODE]
> Dessiner les donneurs et accepteurs de liaison hydrogène. Suivre ensuite la compétition avec le solvant, puis avec les espèces d’une eau minérale.

**3.1.** Dans le dichlorométhane peu compétiteur pour les liaisons hydrogène, une cavité de forme adaptée peut présenter simultanément $\mathrm{PEM-C(O)O-H\cdots N_{cycle}}$ et $\mathrm{PEM-C=O\cdots H-N_{atrazine}}$. La complémentarité spatiale de plusieurs contacts donne la sélectivité. Des contacts dispersifs entre parties carbonées et des liaisons H isolées peuvent aussi fixer l’atrazine ailleurs sur le réseau, y compris sur le PNI.

**3.2.** Le méthanol peut donner une liaison $\mathrm{CH_3O-H\cdots N_{atrazine}}$ ou en accepter une, $\mathrm{CH_3O(H)\cdots H-N_{atrazine}}$. Il concurrence donc la matrice. Avec seulement 1 % en volume dans le dichlorométhane, le lavage enlève les molécules faiblement retenues à la surface, tandis que les contacts multiples des cavités résistent majoritairement.

**3.3.** Le méthanol pur rompt suffisamment ces contacts pour éluer 95 % des 50 ng déposés sur le PEM (47,5 ng). Le PNI donne 0 % à cette dernière étape car il avait perdu l’atrazine au lavage. Le contraste de rendement atteste l’effet de l’impression dans ce milieu. La discrimination entre l’atrazine et d’autres triazines demanderait leurs propres essais.

**3.4.** L’eau forme des liaisons H qui concurrencent les contacts spécifiques de la cavité. Les parties peu polaires de l’atrazine s’adsorbent néanmoins sur la matrice hydrophobe. Lors du changement de solvant, la molécule peut migrer vers les cavités dont les interactions redeviennent favorables. En eau désionisée, le rendement final est de 90 % sur PEM et de 0 % sur PNI.

**3.5.** Les ions sont une cause plausible de l’échec en eau minérale. Les cations, en particulier $\mathrm{Ca^{2+}}$ et $\mathrm{Mg^{2+}}$, peuvent occuper les sites carboxylates, et des sels laissés après percolation peuvent gêner le contact entre atrazine et cavité. Le document montre un rendement nul en présence de ces ions, sans établir à lui seul quel mécanisme domine. Un lavage intermédiaire à l’eau désionisée après la percolation et avant le passage au solvant organique pourrait enlever les ions pendant la rétention hydrophobe de l’atrazine. Doser séparément le lavage aqueux et l’éluat, sur un échantillon dopé, vérifierait la récupération.

**3.6.** Une cartouche pourrait concentrer des traces d’atrazine avant leur dosage dans une eau de rivière ou de captage. L’étalonnage et un témoin PNI permettent d’estimer le rendement dans cette matrice. Pour une dépollution, il faudrait mesurer la capacité avant saturation et organiser le traitement de l’éluat.

**3.7.** Un gabarit adapté procure des sites de reconnaissance et une matrice solide qu’on peut séparer, éluer et éventuellement réutiliser. La capacité est finie, la spécificité pour des analogues doit être éprouvée et le rendement change avec le solvant et les sels. Le relargage du gabarit résiduel peut créer un faux positif. Les contrôles pertinents sont un blanc, un PNI, un échantillon dopé de même matrice et un essai d’interférents.

> [!JURY]
> Le rapport invite à expliquer le rôle propre de l’élution et à étayer les usages envisagés.

## Références

[Sujet officiel](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_ads-chimie.pdf) · [Rapport du jury](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_2016_pc_analyse_doc_sci_v_def.pdf)
