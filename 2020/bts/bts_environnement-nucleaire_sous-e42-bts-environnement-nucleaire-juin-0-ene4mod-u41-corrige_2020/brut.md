# BTS Environnement nucléaire — sous e42 bts environnement nucleaire juin 0 — ene4mod u41 corrige 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2020/bts/bts_environnement-nucleaire_sous-e42-bts-environnement-nucleaire-juin-0-ene4mod-u41-corrige_2020/brut.md) |

## Présentation du sujet

L’unité **U4.1 — Pré-étude et modélisation** (ENE4MOD, session 2020, 4 h, coefficient 3) porte sur le refroidissement du réacteur à l’arrêt. La partie A étudie l’intervention sur le robinet 1 RRA 013 VP. La partie B traite de la décontamination des échangeurs RRA / RRI et d’un incident radiologique. La partie C vérifie les performances thermiques et le réglage du robinet.

Les douze pages fournies contiennent des éléments de correction chiffrés. Les 34 réponses ci-dessous conservent les repères du document. Les hypothèses nécessaires pour retrouver certains résultats sont explicitées.

## A — Intervention sur robinet 1 RRA 013 VP

## A.1 — Étude dosimétrique prévisionnelle

### Q1
#### Solution

**A.1.1 — EDP corps entier.** Pour une opération de durée $t$ au débit d’équivalent de dose $\dot H$, la contribution individuelle s’écrit

$$E=\dot H\,t\,w_T\,C_{\mathrm{expo}}.$$

Pour l’exposition uniforme du corps entier, la somme des pondérations tissulaires vaut 1. On prend donc $w_T=1$ dans cette formule globale. Le coefficient d’exposition vaut $0{,}7$. Au démontage de la partie haute, chacun reçoit $140\times 0{,}75\times 0{,}7$, soit **73,5 µSv**.

Tous sont en PT1 à l’opération 10. Ensuite, A reste en PT3 à 12 µSv/h. À l’ouverture du circuit par exemple, A reçoit 8,4 µSv pendant que B et C reçoivent chacun 336 µSv. Le tableau indique le poste et le débit de B et C, puis les doses individuelles avant arrondi.

| Opération | Durée (h) | Poste B et C | Débit B et C (µSv/h) | A (µSv) | B (µSv) | C (µSv) |
|---|---:|---|---:|---:|---:|---:|
| 10 · Démontage haut | 0,75 | PT1 | 140 | 73,5 | 73,5 | 73,5 |
| 20 · Démontage bas, ouverture | 1 | PT1 | 480 | 8,4 | 336 | 336 |
| 30 · Décontamination | 0,5 | PT2 | 480 | 4,2 | 168 | 168 |
| 40 · Expertise de l’obturateur | 1 | PT2 | 240 | 8,4 | 168 | 168 |
| 50 · Remontage bas, fermeture | 1 | PT1 | 240 | 8,4 | 168 | 168 |
| 60 · Remontage haut | 1,25 | PT1 | 70 | 10,5 | 61,25 | 61,25 |
| 70 · Requalification intrinsèque | 0,75 | PT1 | 70 | 6,3 | 36,75 | 36,75 |
| **Total** | **6,25** | | | **119,7** | **1 011,5** | **1 011,5** |

À l’unité près, **A reçoit 120 µSv, B et C reçoivent chacun 1 012 µSv**.

### Q2
#### Solution

**A.1.2 — Répartition initiale.** B et C cumulent les postes les plus exposés. Chacun reçoit environ 8,45 fois la dose de A. La dose collective est la somme des trois doses avant arrondi.

$$S=E_A+E_B+E_C$$

$$\boxed{S=2\,142{,}7\ \text{personnes}\cdot\mu\mathrm{Sv}}$$

Le partage égal donnerait, par personne,

$$\overline E=\frac{119{,}7+2\times1\,011{,}5}{3}.$$

On vise donc **environ 714 µSv par intervenant** pour une dose collective de **2 143 personnes·µSv**.

### Q3
#### Solution

**A.1.3 — EDP optimisée.** On alterne les affectations au poste PT3 en conservant les durées et les effectifs à chaque poste. Après l’opération 10, les deux autres intervenants occupent le poste indiqué en troisième colonne.

| Opération | En PT3 | En PT1 ou PT2 | A (µSv) | B (µSv) | C (µSv) |
|---|---|---|---:|---:|---:|
| 10 | Personne | PT1 · A, B et C | 73,5 | 73,5 | 73,5 |
| 20 | A | PT1 · B et C | 8,4 | 336 | 336 |
| 30 | B | PT2 · A et C | 168 | 4,2 | 168 |
| 40 | C | PT2 · A et B | 168 | 168 | 8,4 |
| 50 | B | PT1 · A et C | 168 | 8,4 | 168 |
| 60 | C | PT1 · A et B | 61,25 | 61,25 | 10,5 |
| 70 | C | PT1 · A et B | 36,75 | 36,75 | 6,3 |
| **Total** | | | **683,9** | **688,1** | **770,7** |

Les trois contributions de chaque ligne sont simplement permutées. **La dose collective reste de 2 142,7 personnes·µSv** et l’écart entre les extrêmes passe de 891,8 à **86,8 µSv**.

### Q4
#### Solution

**A.1.4 — Bilan de l’intervention.** Les doses individuelles arrondies sont les suivantes.

| Intervenant | EDP initiale (µSv) | EDP optimisée (µSv) |
|---|---:|---:|
| A | 120 | 684 |
| B | 1 012 | 688 |
| C | 1 012 | 771 |

Dans les deux configurations, la dose collective arrondie vaut **2 143 personnes·µSv**. La rotation diminue le maximum individuel de 240,8 µSv. Sa réduction relative vaut

$$r=\frac{E_{\max,\mathrm{initial}}-E_{\max,\text{optimisé}}}{E_{\max,\mathrm{initial}}}.$$

$$\boxed{r\simeq 23{,}8\,\%}$$

L’intervention reste fortement exposante. Pour cette équipe, le dossier retient **au plus une intervention de ce type par mois**, avec des travaux très peu exposants le reste du temps.

## A.2 — Expertise de l’obturateur

### Q5
#### Solution

**A.2.1 — Épaisseur.** L’écho de fond revient après un aller-retour dans l’obturateur. La distance parcourue est $2e$. Avec une célérité de 5 900 m/s et un retard de 4,80 µs,

$$e=\frac{vt}{2}$$

$$e=\frac{5\,900\times4{,}80\times10^{-6}}{2}\ \mathrm m$$

$$\boxed{e=14{,}16\ \mathrm{mm}}$$

### Q6
#### Solution

**A.2.2 — Champ proche.** Pour le traducteur circulaire de diamètre $D$ et de fréquence $f$, la longueur approchée du champ proche est

$$N\simeq\frac{D^2f}{4v}.$$

$$N\simeq\frac{(10\times10^{-3})^2\times4{,}00\times10^6}{4\times5\,900}\ \mathrm m$$

On trouve **16,9 mm**. Cette longueur dépasse les 14,16 mm d’épaisseur. **La condition $N>e$ est vérifiée.**

### Q7
#### Solution

**A.2.3 — Étalonnage en profondeur.** La célérité vaut 5,90 mm/µs. Le trajet aller-retour donne la correspondance suivante, avec $t$ en µs et $x$ en mm.

$$\boxed{x=2{,}95\,t}$$

On place les deux zéros à la verticale l’un de l’autre et on reporte les graduations suivantes.

| Temps (µs) | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Profondeur (mm) | 0,00 | 2,95 | 5,90 | 8,85 | 11,80 | 14,75 | 17,70 |

### Q8
#### Solution

**A.2.4 — Position du défaut.** Pour l’écho reçu à 1,60 µs,

$$x=2{,}95\times1{,}60\ \mathrm{mm}.$$

Le défaut est à **4,72 mm de la face sondée**.

### Q9
#### Solution

**A.2.5 — Visibilité du défaut.** Depuis la face supérieure, l’écho de l’axe masque celui du défaut. **Le contrôle par la face inférieure** modifie le trajet acoustique et permet de distinguer l’écho du défaut.

## A.3 — Requalification intrinsèque

### Q10
#### Solution

**A.3.1.1 — Effort du ressort.** La raideur de 33,1 daN/mm correspond à 331 000 N/m. Pour une compression de 84,0 mm à partir de l’état libre, la loi de Hooke donne

$$F_{\max}=k h_{\max}$$

$$F_{\max}=331\,000\times0{,}0840\ \mathrm N.$$

L’effort maximal vaut **27 804 N**, soit environ **2 780 daN**.

### Q11
#### Solution

**A.3.1.2 — Couple de commande.** La vis avance d’un pas $p$ par tour. Le pas est de 4,0 mm et le rendement de 90 %. Pour un petit angle $\mathrm{d}\theta$, son avance vaut $\mathrm{d}h=p\,\mathrm{d}\theta/(2\pi)$. En fin de course, le travail utile $F_{\max}\,\mathrm{d}h$ vaut une fraction $\eta$ du travail du couple de commande. Après simplification,

$$F_{\max}p=\eta\,2\pi C$$

$$C=\frac{F_{\max}p}{2\pi\eta}$$

$$C=\frac{27\,804\times0{,}0040}{2\pi\times0{,}90}\ \mathrm{N\,m}$$

$$\boxed{C\simeq19{,}7\ \mathrm{N\,m}}$$

### Q12
#### Solution

**A.3.1.3 — Effort manuel.** Dans le modèle à deux mains, deux efforts tangentiels opposés s’exercent aux extrémités d’un diamètre du volant. Chaque force a pour bras de levier le rayon. Les moments de même sens s’ajoutent et donnent un couple de bras $D_V$. L’effort par main vaut alors

$$F_M=\frac{C}{D_V}.$$

Avec un diamètre de 0,350 m, on obtient **56 N par main**, soit **5,6 daN**. L’effort est faible dans cette configuration.

### Q13
#### Solution

**A.3.2 — Nombre de tours.** À raison de 4,0 mm par tour, la course complète de 84,0 mm demande

$$n=\frac{h_{\max}}{p}$$

$$\boxed{n=21\ \text{tours}}$$

### Q14
#### Solution

**A.3.3 — Pression requise.** Le piston de diamètre 280 mm a pour section utile

$$S_P=\frac{\pi D_P^2}{4}.$$

$$S_P\simeq0{,}061575\ \mathrm{m^2}$$

En fin de course, la force de pression sur la face du piston compense l’effort maximal du ressort. En négligeant les frottements, il faut donc une pression différentielle

$$p_{\max}=\frac{F_{\max}}{S_P}.$$

$$p_{\max}\simeq451\,545\ \mathrm{Pa}$$

La pression nécessaire est d’environ **4,52 bar**, soit **4,5 bar** au dixième près. **Le réseau à 6 bar suffit** dans le modèle, avec une marge d’environ 1,48 bar.

### Q15
#### Solution

**A.3.4.1 — Travail de compression.** L’effort croît linéairement de zéro à $F_{\max}$. Le travail fourni au ressort est l’aire du triangle sous la droite effort-course.

$$W=\frac12 k h_{\max}^2$$

$$W=\frac12\times331\,000\times0{,}0840^2\ \mathrm J$$

$$\boxed{W\simeq1\,168\ \mathrm J}$$

### Q16
#### Solution

**A.3.4.2 — Puissance du fluide.** Le débit de 105 L/min correspond à

$$Q_V=\frac{105\times10^{-3}}{60}\ \mathrm{m^3\,s^{-1}}.$$

Ce débit vaut **0,00175 m³/s**. À la pression de fin de course, la puissance est

$$P=p_{\max}Q_V$$

$$P\simeq451\,545\times0{,}00175\ \mathrm W$$

$$\boxed{P\simeq790\ \mathrm W}$$

### Q17
#### Solution

**A.3.4.3 — Durée de manœuvre.** Si les 790 W sont intégralement transmis au ressort à puissance constante, le bilan énergétique donne

$$t=\frac{W}{P}.$$

$$t\simeq\frac{1\,168}{790}\ \mathrm s$$

On retrouve l’estimation de **1,5 s** du dossier sous cette hypothèse. Elle dépend du modèle de puissance choisi. À débit effectif constant au piston, le rapport du volume balayé $S_P h_{\max}$ au débit $Q_V$ donnerait 2,96 s, car l’effort moyen ne vaut alors que la moitié de l’effort final.

## B — Interventions sur les échangeurs RRA / RRI

## B.1 — Décontamination chimique en TEV

### Q18
#### Solution

**B.1.1 — Volume d’air disponible.** Pour retrouver le volume annoncé, on interprète les deux pressions comme celles de deux réserves de 6,0 L, l’une à 300 bar et l’autre à 220 bar. Dans un modèle isotherme simplifié, que le dossier n’énonce pas, on ramène les deux quantités d’air à la pression de référence $p_0$ de 1 bar.

$$V'=\frac{V(p_1+p_2)}{p_0}$$

$$V'=6{,}0\times\frac{300+220}{1}\ \mathrm{NL}$$

$$\boxed{V'=3\,120\ \mathrm{NL}}$$

### Q19
#### Solution

**B.1.2 — Une tenue étanche ventilée.** La tenue consomme 950 NL/min. Son autonomie théorique vaut

$$t_1=\frac{V'}{Q_{\mathrm{TEV}}}.$$

$$t_1=\frac{3\,120}{950}\ \mathrm{min}$$

On trouve **3,3 min**, soit **3 min 17 s** en convertissant le quotient avant arrondi.

### Q20
#### Solution

**B.1.3 — Deux tenues et un heaume ventilé.** Aux deux débits de 950 NL/min des tenues s’ajoutent les 300 NL/min du heaume.

$$Q_{\mathrm{total}}=2Q_{\mathrm{TEV}}+Q_{\mathrm{HV}}$$

$$Q_{\mathrm{total}}=(2\times950+300)\ \mathrm{NL\,min^{-1}}$$

Le débit total vaut **2 200 NL/min**. L’autonomie théorique devient

$$t_2=\frac{V'}{Q_{\mathrm{total}}}.$$

$$t_2=\frac{3\,120}{2\,200}\ \mathrm{min}$$

On dispose de **1,4 min**, soit environ **1 min 25 s**.

## B.2 — Incidence dosimétrique

### Q21
#### Solution

**B.2.1 — Exposition interne.** La référence du dossier associe 20 mSv à une exposition de 2 000 h à 1 LDCA. À conditions d’inhalation identiques, la dose est proportionnelle au produit de l’activité volumique par la durée.

$$E_{\mathrm{int}}=E_{\mathrm{ref}}\frac{A_V}{A_{V,\mathrm{ref}}}\frac{t}{t_{\mathrm{ref}}}$$

Pour une minute à 10 LDCA,

$$E_{\mathrm{int}}=20\,000\times10\times\frac{1}{60\times2\,000}\ \mu\mathrm{Sv}.$$

$$\boxed{E_{\mathrm{int}}\simeq1{,}7\ \mu\mathrm{Sv}}$$

Le raisonnement par proportionnalité est donc correct pour l’inhalation considérée.

### Q22
#### Solution

**B.2.2 — Identification du radionucléide.** Les niveaux d’énergie du noyau sont discrets. Lors d’une transition gamma, l’énergie du photon émis correspond, au recul près, à la différence entre les deux niveaux. Le spectre présente donc des **raies caractéristiques**. Les deux raies à 1 173 et 1 333 keV indiquées dans le dossier permettent d’identifier le **cobalt 60**.

### Q23
#### Solution

**B.2.3 — Dose à la peau.** Pour une activité de 3,4 MBq, on applique le coefficient de débit de dose au contact de $0{,}22\ \mu\mathrm{Sv\,h^{-1}\,Bq^{-1}}$.

$$\dot H_{\mathrm{peau}}=A\,\dot H_{\mathrm{ref}}$$

$$\dot H_{\mathrm{peau}}=3{,}4\times10^6\times0{,}22\ \mu\mathrm{Sv\,h^{-1}}$$

Le débit vaut **748 mSv/h**. Pour deux heures de présence au contact,

$$H_{\mathrm{peau}}=\dot H_{\mathrm{peau}}\,t$$

$$\boxed{H_{\mathrm{peau}}=1\,496\ \mathrm{mSv}}$$

### Q24
#### Solution

**B.2.4 — Qualification de l’événement.** Par rapport à la limite annuelle de dose équivalente à la peau de 500 mSv prise pour référence dans ce cas,

$$\frac{H_{\mathrm{peau}}}{H_{\mathrm{limite}}}=\frac{1\,496}{500}.$$

Le rapport vaut 2,992. Une seule exposition représente **près de trois fois la limite annuelle**. Dans le cadre de la session 2020, il s’agit d’un **événement significatif de radioprotection (ESR)** à déclarer à l’Autorité de sûreté nucléaire (ASN) et à évaluer sur l’échelle INES. Le dossier ne fixe aucun niveau INES.

## B.3 — Analyse de l’incident par le PCRP

### Q25
#### Solution

**B.3.1 — Portée des électrons dans l’air.** L’énergie maximale de l’émission $\beta^-$ retenue est de 318 keV. On note $u$ sa valeur numérique en MeV, soit 0,318. La relation empirique de Katz et Penfold donne l’exposant puis le parcours massique $R_m$.

$$n=1{,}265-0{,}0954\ln u$$

$$n\simeq1{,}374$$

$$R_m=0{,}412\,u^n\ \mathrm{g\,cm^{-2}}$$

$$R_m\simeq0{,}0853\ \mathrm{g\,cm^{-2}}$$

Pour une masse volumique de l’air de $1{,}29\times10^{-3}\ \mathrm{g\,cm^{-3}}$,

$$R=\frac{R_m}{\rho_{\mathrm{air}}}$$

$$\boxed{R\simeq66\ \mathrm{cm}}$$

Les électrons les plus énergétiques parcourent donc jusqu’à 66 cm : ils atteignent 10 cm, mais pas 1 m, où leur contribution est nulle.

### Q26
#### Solution

**B.3.2 — Contribution bêta à 10 cm.** Pour l’activité de 3,4 MBq et l’intensité $\beta^-$ prise égale à 100 %, le document donne un débit de dose absorbée de **3,1 mGy/h** à 10 cm. Le coefficient de débit de dose par unité d’activité correspondant à cette géométrie se déduit de la valeur fournie.

$$k_{\beta,10}=\frac{\dot D_\beta(10\ \mathrm{cm})}{A I_\beta}$$

$$k_{\beta,10}\simeq0{,}91\ \mathrm{mGy\,h^{-1}\,MBq^{-1}}$$

Le facteur de pondération des électrons vaut $w_{R,\beta}=1$.

$$\dot H_\beta=w_{R,\beta}\,\dot D_\beta$$

$$\boxed{\dot H_\beta(10\ \mathrm{cm})\simeq3{,}1\ \mathrm{mSv\,h^{-1}}}$$

### Q27
#### Solution

**B.3.3 — Contribution gamma.** Pour une source ponctuelle sans atténuation appréciable, on exprime $A$ en MBq, $E_i$ en MeV et $d$ en m. La relation approchée suivante donne le débit de dose absorbée de la raie $i$ en µGy/h.

$$\dot D_i(d)\simeq0{,}13\,\frac{A\,I_i E_i}{d^2}$$

Chaque raie a une intensité $I_i$ prise égale à 1.

| Raie | Énergie (MeV) | Calcul à 1 m | Débit absorbé (µGy/h) |
|---|---:|---:|---:|
| 1 | 1,173 | $0{,}13\times3{,}4\times1{,}173$ | 0,52 |
| 2 | 1,333 | $0{,}13\times3{,}4\times1{,}333$ | 0,59 |

La somme vaut environ **1,11 µGy/h à 1 m**. Pour les photons, $w_{R,\gamma}=1$. Le débit d’équivalent de dose vaut ainsi **1,1 µSv/h à 1 m**. La loi en inverse du carré de la distance donne

$$\dot H_\gamma(d_2)=\dot H_\gamma(d_1)\left(\frac{d_1}{d_2}\right)^2.$$

En passant de 1 m à 0,10 m, on multiplie la somme non arrondie par 100.

$$\boxed{\dot H_\gamma(10\ \mathrm{cm})\simeq111\ \mu\mathrm{Sv\,h^{-1}}}$$

### Q28
#### Solution

**B.3.4 — Débit total dû à la contamination.** À chaque distance, on additionne les contributions en les exprimant dans la même unité.

$$\dot H_{\beta+\gamma}=\dot H_\beta+\dot H_\gamma$$

| Distance | Bêta | Gamma | Débit total |
|---|---:|---:|---:|
| 10 cm | 3,1 mSv/h | 0,111 mSv/h | **3,2 mSv/h** |
| 1 m | Négligeable | 1,1 µSv/h | **1,1 µSv/h** |

### Q29
#### Solution

**B.3.5 — Détection et origine de la dose cutanée.** À 1 m, le supplément de 1,1 µSv/h représente 2,2 % du débit ambiant de 50 µSv/h. **La contamination se confond avec le fond** dans les conditions de contrôle du dossier.

À 10 cm, les 3 200 µSv/h dus à la contamination représentent environ 64 fois le fond. **La contamination est alors facilement décelable** avec un contaminamètre ou un radiamètre adapté. Au contact, **les électrons bêta dominent la dose à la peau**. La contribution des photons gamma y est comparativement faible.

## C — Requalification fonctionnelle

## C.1 — Performance des échangeurs RRA / RRI

### Q30
#### Solution

**C.1.1 — Surface d’échange.** Les diamètres intérieur et extérieur valent respectivement 18 et 21 mm. On utilise leur moyenne.

$$D_M=\frac{D_I+D_E}{2}$$

$$D_M=19{,}5\ \mathrm{mm}$$

Pour 479 tubes et une longueur de 2,372 m, la surface latérale correspondant à une longueur par tube vaut

$$S_L=N\pi D_M L.$$

$$S_L\simeq479\times\pi\times0{,}0195\times2{,}372\ \mathrm{m^2}$$

On obtient 69,6 m². La surface totale retenue dans le document correspond à **deux longueurs actives équivalentes** par tube compté. La géométrie qui justifie ce doublement n’est pas précisée.

$$S=2S_L$$

$$\boxed{S\simeq139{,}2\ \mathrm{m^2}}$$

### Q31
#### Solution

**C.1.2 — Puissance cédée pour une sortie à 142 °C.** Le débit volumique de 910 m³/h vaut environ 0,253 m³/s. Pour une masse volumique de 917 kg/m³, le débit massique est

$$Q_M=\rho Q_V$$

$$Q_M=917\times\frac{910}{3\,600}\ \mathrm{kg\,s^{-1}}.$$

Il vaut environ **232 kg/s**. On conserve la valeur non arrondie pour le bilan thermique. La capacité thermique massique vaut 4 310 J/(kg·K). Le fluide chaud se refroidit de 150 à 142 °C.

$$\Phi=Q_M c_p(\theta_{CE}-\theta_{CS})$$

$$\Phi=917\times\frac{910}{3\,600}\times4\,310\times8\ \mathrm W$$

$$\Phi\simeq7\,992\,368\ \mathrm W$$

La puissance évacuée est de **8,0 MW**.

### Q32
#### Solution

**C.1.3 — Puissance de référence pour une sortie à 140 °C.** À débit et capacité thermique massique inchangés, la chute de température passe à 10 K.

$$\Phi'=Q_M c_p(\theta_{CE}-\theta'_{CS})$$

$$\Phi'=917\times\frac{910}{3\,600}\times4\,310\times10\ \mathrm W$$

$$\Phi'\simeq9\,990\,460\ \mathrm W$$

La puissance de référence est de **10,0 MW**.

### Q33
#### Solution

**C.1.4 — Perte de performance.** Le déficit atteint environ 2,0 MW. Rapporté à la puissance de référence, il représente

$$\delta=\frac{\Phi'-\Phi}{\Phi'}.$$

$$\delta=\frac{10-8}{10}$$

La **perte de 20 %** justifie le nettoyage des échangeurs pour rétablir la capacité d’évacuation de la chaleur résiduelle. Cette capacité participe à la fonction fondamentale de sûreté **refroidissement**.

## C.2 — Réglage du robinet RRA 013 VP

### Q34
#### Solution

**C.2 — Course du robinet.** Pour un débit demandé de 300 m³/h et un débit de référence de 910 m³/h, le débit relatif vaut

$$q=\frac{Q_V}{Q_{V,\mathrm{contour}}}.$$

$$q=\frac{300}{910}$$

Le quotient vaut environ 0,3297. Le document associe **33 % du débit de référence** à **10 % de la course**. Le dossier donne directement cette correspondance, sans courbe ni interpolation. Pour une course totale de 84,0 mm,

$$h=0{,}10\,h_{\max}$$

$$\boxed{h=8{,}4\ \mathrm{mm}}$$

## Bilan

La rotation des postes ramène la dose individuelle maximale de **1 012 à 771 µSv** à dose collective inchangée. L’expertise situe le défaut à **4,72 mm** de la face sondée. La pression requise en fin de course atteint **4,52 bar**.

L’incident montre qu’un faible signal à 1 m peut accompagner une forte dose cutanée au contact. Les deux heures d’exposition représentent **1 496 mSv à la peau**. Le bilan thermique met en évidence un déficit de **2,0 MW**, soit **20 %** de la puissance de référence. Le point de réglage demandé correspond à **8,4 mm** de course.
