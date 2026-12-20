# BTS Environnement nucléaire — sous e41 bts environnement nucleaire juin 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b88e1ae6eef77372540971c2ac2895b6bbbf2e4b#diff-1d387cba26bc27dfc157ba5ffee56b462572929e68a55862ddd3612d0893a015) |

## Présentation du sujet

L’épreuve U4.1 « Pré-étude et modélisation » du BTS Environnement nucléaire dure 4 h et a pour coefficient 3. Elle porte sur le robinet 1 RRA 013 VP, les interventions sur les échangeurs RRA / RRI et la vérification de leur fonction de refroidissement.

Le document de la session 2020, code ENE4MOD, est un corrigé de douze pages. Les 34 solutions qui suivent développent ses résultats. Chaque numéro Q renvoie au repère du document indiqué en gras.

## A — Intervention sur robinet 1 RRA 013 VP

## A.1 — Étude dosimétrique prévisionnelle

### Q1

#### Solution

**A.1.1 — EDP corps entier**

À chaque phase de l’étude dosimétrique prévisionnelle (EDP), on calcule la dose efficace individuelle à partir du débit d’équivalent de dose $\dot H$ au poste et de la durée $t$.

$$E=\dot H\,t\,W_T\,C_{\mathrm{expo}}$$

Pour le corps entier, le calcul prend $W_T=1$ et $C_{\mathrm{expo}}=0{,}7$. Lors du démontage de la partie haute, chacun reçoit $140\times0{,}75\times0{,}7$, soit **73,5 µSv**.

Dans le tableau, chaque débit suit le nom du poste et s’exprime en µSv/h. Les trois dernières colonnes donnent les doses en µSv.

| Phase et opération | Durée (h) | Poste de A | Poste de B et C | A | B | C |
|---|---:|---|---|---:|---:|---:|
| 10 · Démontage haut | 0,75 | PT1 à 140 | PT1 à 140 | 73,5 | 73,5 | 73,5 |
| 20 · Démontage bas et ouverture | 1 | PT3 à 12 | PT1 à 480 | 8,4 | 336 | 336 |
| 30 · Décontamination | 0,5 | PT3 à 12 | PT2 à 480 | 4,2 | 168 | 168 |
| 40 · Expertise de l’obturateur | 1 | PT3 à 12 | PT2 à 240 | 8,4 | 168 | 168 |
| 50 · Remontage bas et fermeture | 1 | PT3 à 12 | PT1 à 240 | 8,4 | 168 | 168 |
| 60 · Remontage haut | 1,25 | PT3 à 12 | PT1 à 70 | 10,5 | 61,25 | 61,25 |
| 70 · Requalification intrinsèque | 0,75 | PT3 à 12 | PT1 à 70 | 6,3 | 36,75 | 36,75 |
| **Total** | | | | **119,7** | **1 011,5** | **1 011,5** |

Après arrondi, **A reçoit 120 µSv, B et C reçoivent chacun 1 012 µSv**.

### Q2

#### Solution

**A.1.2 — Dose collective et répartition**

B et C cumulent les postes les plus exposés. Chacun reçoit environ 8,45 fois la dose de A. La dose collective se calcule sur les valeurs non arrondies.

$$S=E_A+E_B+E_C$$

$$S=(119{,}7+1\,011{,}5+1\,011{,}5)\ \mathrm{H\cdot\mu Sv}$$

$$\boxed{S\simeq2\,143\ \mathrm{H\cdot\mu Sv}}$$

La moyenne est la dose que recevrait chaque intervenant en cas de partage égal.

$$\overline E=\frac{S}{3}$$

$$\boxed{\overline E\simeq714\ \mathrm{\mu Sv}}$$

Une rotation au poste PT3 permet de rapprocher les doses individuelles de cette moyenne. À elle seule, la phase 20 crée un écart de 327,6 µSv entre A et B.

### Q3

#### Solution

**A.1.3 — Exemple d’EDP optimisée**

On conserve les durées et les débits par poste. A occupe PT3 à l’ouverture, B pendant la décontamination et la fermeture, C pendant l’expertise et les deux dernières phases. Les trois dernières colonnes donnent les doses individuelles en µSv.

| Phase | PT1 | PT2 | PT3 | A | B | C |
|---|---|---|---|---:|---:|---:|
| 10 | A, B, C | — | — | 73,5 | 73,5 | 73,5 |
| 20 | B, C | — | A | 8,4 | 336 | 336 |
| 30 | — | A, C | B | 168 | 4,2 | 168 |
| 40 | — | A, B | C | 168 | 168 | 8,4 |
| 50 | A, C | — | B | 168 | 8,4 | 168 |
| 60 | A, B | — | C | 61,25 | 61,25 | 10,5 |
| 70 | A, B | — | C | 36,75 | 36,75 | 6,3 |
| **Total** | | | | **683,9** | **688,1** | **770,7** |

L’écart entre les doses extrêmes passe de 891,8 à **86,8 µSv**. Les changements d’affectation conservent la somme de chaque ligne.

$$S_{\mathrm{opt}}=(683{,}9+688{,}1+770{,}7)\ \mathrm{H\cdot\mu Sv}$$

**La dose collective reste de 2 142,7 H·µSv.**

### Q4

#### Solution

**A.1.4 — Bilan prévisionnel de la robinetterie**

| Intervenant | EDP initiale (µSv) | EDP optimisée (µSv) |
|---|---:|---:|
| A | 120 | 684 |
| B | 1 012 | 688 |
| C | 1 012 | 771 |

La diminution relative de la dose maximale par intervention est

$$g=\frac{E_{\max,\mathrm{initiale}}-E_{\max,\text{optimisée}}}{E_{\max,\mathrm{initiale}}}$$

$$g=\frac{1\,011{,}5-770{,}7}{1\,011{,}5}$$

La rotation réduit donc le maximum de **240,8 µSv, soit environ 24 %**. La dose collective reste de 2 143 H·µSv, et l’écart entre intervenants tombe à 86,8 µSv : la disparité devient minime. À raison de douze interventions identiques avec cette répartition, C cumulerait déjà $12\times770{,}7$ µSv, soit **9,25 mSv**. Le dossier retient **au plus une intervention de ce type par mois** et des travaux très peu exposants le reste du temps.

## A.2 — Expertise de l’obturateur

### Q5

#### Solution

**A.2.1 — Épaisseur**

L’onde ultrasonore parcourt deux fois l’épaisseur $e$ entre l’émission et la réception de l’écho de fond. À la célérité de 5 900 m/s, pour un aller-retour de 4,80 µs,

$$e=\frac{v\,t}{2}$$

$$e=\frac{5\,900\times4{,}80\times10^{-6}}{2}\ \mathrm{m}$$

$$\boxed{e=14{,}16\ \mathrm{mm}}$$

### Q6

#### Solution

**A.2.2 — Champ proche de la sonde**

Pour une sonde circulaire de diamètre $D$, la longueur approchée du champ proche est

$$N\simeq\frac{D^2}{4\lambda}$$

La longueur d’onde $\lambda=v/f$ vaut 1,475 mm à 4,00 MHz. Avec un diamètre de 10 mm,

$$N\simeq\frac{10^2}{4\times1{,}475}\ \mathrm{mm}$$

$$\boxed{N\simeq16{,}9\ \mathrm{mm}}$$

**La condition $N>e$ est vérifiée** puisque l’épaisseur vaut 14,16 mm.

### Q7

#### Solution

**A.2.3 — Graduation en profondeur**

La célérité est de 5,90 mm/µs. La profondeur $x$ correspond au demi-trajet. Pour $t$ en µs et $x$ en mm,

$$\boxed{x=2{,}95\,t}$$

On aligne les deux origines et on porte les graduations suivantes l’une sous l’autre.

| Temps (µs) | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Profondeur (mm) | 0 | 2,95 | 5,90 | 8,85 | 11,80 | 14,75 | 17,70 |

Chaque subdivision de 0,2 µs représente 0,59 mm.

### Q8

#### Solution

**A.2.4 — Position du réflecteur**

Pour le temps d’écho de 1,60 µs, la profondeur depuis la face de sondage est

$$x=2{,}95\times1{,}60\ \mathrm{mm}$$

$$\boxed{x=4{,}72\ \mathrm{mm}}$$

### Q9

#### Solution

**A.2.5 — Visibilité du défaut**

Dans la première configuration, **l’écho de l’axe masque celui du défaut**. En plaçant la sonde sur **la face inférieure**, on change le trajet des ultrasons et l’écho du défaut devient discernable.

## A.3 — Requalification intrinsèque

### Q10

#### Solution

**A.3.1.1 — Effort maximal du ressort**

Le ressort linéaire, supposé sans précharge, oppose en fin de course une force de valeur

$$F_{\max}=k\,h_{\max}$$

La raideur de 33,1 daN/mm vaut 331 000 N/m et la course de 84,0 mm vaut 0,0840 m.

$$F_{\max}=331\,000\times0{,}0840\ \mathrm{N}$$

$$\boxed{F_{\max}=27\,804\ \mathrm{N}}$$

Il faut donc fournir environ **2 780 daN**.

### Q11

#### Solution

**A.3.1.2 — Couple de manœuvre**

Pour une rotation élémentaire de la vis, l’avance est proportionnelle au pas $p$.

$$\mathrm dx=\frac{p}{2\pi}\,\mathrm d\theta$$

Au point de charge maximale, le rendement est le rapport des travaux utile et moteur.

$$\eta=\frac{F_{\max}\,\mathrm dx}{C\,\mathrm d\theta}$$

On en déduit le couple au volant. Pour un pas de 4,0 mm et un rendement de 90 %,

$$C=\frac{F_{\max}p}{2\pi\eta}$$

$$C=\frac{27\,804\times0{,}0040}{2\pi\times0{,}90}\ \mathrm{N\cdot m}$$

$$\boxed{C\simeq19{,}7\ \mathrm{N\cdot m}}$$

### Q12

#### Solution

**A.3.1.3 — Effort au volant**

Deux forces tangentielles opposées de même intensité, exercées aux extrémités d’un diamètre $D_V$, forment un couple de moment $F_M D_V$. Avec un volant de 0,350 m de diamètre,

$$F_M=\frac{C}{D_V}$$

$$\boxed{F_M\simeq56\ \mathrm{N}}$$

L’effort est faible, de l’ordre de **5,6 daN par main** dans cette hypothèse.

### Q13

#### Solution

**A.3.2 — Nombre de tours**

Chaque tour fait avancer la vis d’un pas. Pour la course totale,

$$n=\frac{h_{\max}}{p}$$

$$\boxed{n=21\ \text{tours}}$$

### Q14

#### Solution

**A.3.3 — Pression nécessaire**

Le piston de diamètre $D_P=0{,}280\ \mathrm{m}$ présente une surface utile

$$S_P=\frac{\pi D_P^2}{4}$$

$$S_P\simeq0{,}061575\ \mathrm{m^2}$$

En fin de course, la force exercée par la pression sur le piston équilibre l’effort maximal du ressort.

$$p_{\max}=\frac{F_{\max}}{S_P}$$

$$p_{\max}\simeq451\,545\ \mathrm{Pa}$$

**La pression requise d’environ 4,5 bar est inférieure aux 6 bar du réseau.** Dans ce modèle sans pertes, le réseau convient.

### Q15

#### Solution

**A.3.4.1 — Travail de compression**

La force croît linéairement de zéro à $F_{\max}$. Le travail de compression est l’aire du triangle sous la courbe de l’effort en fonction de la course.

$$W=\frac{1}{2}k h_{\max}^2$$

$$W=\frac{331\,000\times0{,}0840^2}{2}\ \mathrm{J}$$

$$\boxed{W\simeq1\,168\ \mathrm{J}}$$

### Q16

#### Solution

**A.3.4.2 — Puissance**

Le débit de 105 L/min correspond à $Q_V=1{,}75\times10^{-3}\ \mathrm{m^3/s}$. À la pression de fin de course,

$$P_{\max}=p_{\max}Q_V$$

$$P_{\max}\simeq451\,545\times1{,}75\times10^{-3}\ \mathrm{W}$$

$$\boxed{P_{\max}\simeq790\ \mathrm{W}}$$

### Q17

#### Solution

**A.3.4.3 — Durée de manœuvre**

En supposant la puissance de 790 W constamment disponible pour comprimer le ressort, le bilan énergétique donne

$$t=\frac{W}{P_{\max}}$$

$$\boxed{t\simeq1{,}5\ \mathrm{s}}$$

Si le débit volumique au piston est constant, le volume balayé vaut $S_P h_{\max}$, soit 5,17 L. Le temps de balayage est alors

$$t_{Q_V}=\frac{S_P h_{\max}}{Q_V}$$

$$t_{Q_V}\simeq2{,}96\ \mathrm{s}$$

Dans ce second modèle, la puissance utile croît avec l’effort et vaut en moyenne la moitié de la puissance de fin de course.

## B — Interventions sur les échangeurs RRA / RRI

## B.1 — Décontamination chimique en TEV

### Q18

#### Solution

**B.1.1 — Réserve d’air**

Le bilan de la réserve correspond à deux contributions de volume $V$ sous les pressions utiles $p_1$ et $p_2$. À température constante, on les ramène à une pression de référence $p_0$ prise égale à 1 bar. Le volume exprimé en normolitres (NL) est alors

$$V'=V\frac{p_1+p_2}{p_0}$$

Pour 6,0 L à 300 bar et 6,0 L à 220 bar, les contributions valent respectivement 1 800 NL et 1 320 NL.

$$V'=6{,}0\times\frac{300+220}{1}\ \mathrm{NL}$$

$$\boxed{V'=3\,120\ \mathrm{NL}}$$

### Q19

#### Solution

**B.1.2 — Autonomie d’une tenue étanche ventilée**

Pour une TEV consommant 950 NL/min, l’autonomie théorique est

$$t=\frac{V'}{Q_{\mathrm{TEV}}}$$

$$t=\frac{3\,120}{950}\ \mathrm{min}$$

$$\boxed{t\simeq3\ \mathrm{min}\ 17\ \mathrm{s}}$$

### Q20

#### Solution

**B.1.3 — Deux tenues et un heaume ventilé**

Les débits simultanés s’additionnent. Le heaume ventilé (HV) consomme 300 NL/min.

$$Q_{\mathrm{tot}}=2Q_{\mathrm{TEV}}+Q_{\mathrm{HV}}$$

$$Q_{\mathrm{tot}}=2\,200\ \mathrm{NL/min}$$

L’autonomie théorique devient

$$t=\frac{V'}{Q_{\mathrm{tot}}}$$

$$t=\frac{3\,120}{2\,200}\times60\ \mathrm{s}$$

$$\boxed{t\simeq1\ \mathrm{min}\ 25\ \mathrm{s}}$$

## B.2 — Incidence dosimétrique

### Q21

#### Solution

**B.2.1 — Exposition interne**

La limite dérivée de concentration dans l’air (LDCA) sert de repère. Pour 1 LDCA pendant 2 000 h, la dose interne de référence vaut 20 mSv. À conditions respiratoires identiques, la dose est proportionnelle au produit de l’activité volumique par la durée.

$$E_{\mathrm{int}}=E_{\text{réf}}\frac{A_V}{A_{V,\text{réf}}}\frac{t}{t_{\text{réf}}}$$

Pour 10 LDCA pendant une minute,

$$E_{\mathrm{int}}=20\,000\times10\times\frac{1}{60\times2\,000}\ \mathrm{\mu Sv}$$

$$\boxed{E_{\mathrm{int}}\simeq1{,}7\ \mathrm{\mu Sv}}$$

**Le raisonnement est correct** dans le modèle de proportionnalité retenu.

### Q22

#### Solution

**B.2.2 — Identification par spectrométrie gamma**

Les niveaux d’énergie du noyau sont discrets. Pour une transition gamma, l’énergie du photon émis est égale à la différence entre les énergies des deux niveaux. On identifie le radionucléide en comparant les raies mesurées aux énergies caractéristiques connues. **Les raies à 1 173 et 1 333 keV correspondent au cobalt 60.**

### Q23

#### Solution

**B.2.3 — Dose équivalente à la peau**

Le coefficient au contact est $k_{\mathrm{peau}}=0{,}22\ \mathrm{\mu Sv\,h^{-1}\,Bq^{-1}}$. L’activité vaut $A=3{,}4\times10^6\ \mathrm{Bq}$.

$$\dot H_{\mathrm{peau}}=k_{\mathrm{peau}}A$$

$$\dot H_{\mathrm{peau}}=0{,}22\times3{,}4\times10^6\ \mathrm{\mu Sv/h}$$

$$\dot H_{\mathrm{peau}}=748\ \mathrm{mSv/h}$$

Pour deux heures de contact à activité supposée constante,

$$H_{\mathrm{peau}}=\dot H_{\mathrm{peau}}\,t$$

$$\boxed{H_{\mathrm{peau}}=1\,496\ \mathrm{mSv}}$$

### Q24

#### Solution

**B.2.4 — Qualification de l’incident**

La dose équivalente locale représente $1\,496/500$, soit **environ trois fois la limite annuelle de 500 mSv pour la peau** retenue dans l’exercice. Le dossier de 2020 qualifie l’incident d’**événement significatif de radioprotection (ESR)** à déclarer à l’Autorité de sûreté nucléaire (ASN) et à évaluer sur l’échelle INES.

## B.3 — Analyse de l’incident par le PCRP

### Q25

#### Solution

**B.3.1 — Portée maximale des particules bêta dans l’air**

Le dossier ne donne pas de relation de portée : on en emploie une relation empirique, qui reproduit ses valeurs $n = 1{,}37$ et $R = 66$ cm. Dans cette relation, $u$ est la valeur numérique de l’énergie maximale en MeV. L’énergie de 318 keV donne $u=0{,}318$. L’exposant vaut

$$n=1{,}265-0{,}0954\ln u$$

$$n\simeq1{,}37$$

Avec $\rho=1{,}29\times10^{-3}\ \mathrm{g/cm^3}$, la portée en centimètres est

$$R=\frac{0{,}412\,u^n}{\rho}$$

$$R\simeq\frac{0{,}0853}{1{,}29\times10^{-3}}\ \mathrm{cm}$$

$$\boxed{R\simeq66\ \mathrm{cm}}$$

Les particules les plus énergétiques parcourent au plus 66 cm dans l’air : elles atteignent 10 cm, mais pas 1 m.

### Q26

#### Solution

**B.3.2 — Contribution bêta à 10 cm**

Pour une activité de 3,4 MBq et une intensité bêta de 100 %, le document donne un débit de dose absorbée de **3,1 mGy/h** à 10 cm. Le coefficient implicite à cette distance et pour cette émission est

$$k_{\beta,10}=\frac{\dot D_\beta(10\ \mathrm{cm})}{A}$$

$$k_{\beta,10}\simeq0{,}91\ \mathrm{mGy\,h^{-1}\,MBq^{-1}}$$

Le facteur de pondération radiologique des électrons vaut $w_{R,\beta}=1$.

$$\dot H_\beta=w_{R,\beta}\dot D_\beta$$

$$\boxed{\dot H_\beta(10\ \mathrm{cm})=3{,}1\ \mathrm{mSv/h}}$$

### Q27

#### Solution

**B.3.3 — Contribution gamma à 1 m et à 10 cm**

Pour chaque raie, le débit de dose absorbée est proportionnel à l’activité $A$, à l’énergie $E_i$ et à l’intensité $I_i$. Les valeurs à 1 m se retrouvent avec le coefficient approché 0,13 (non donné par le dossier, qui reproduit ainsi ses deux valeurs) pour $A$ en MBq, $E_i$ en MeV et le débit en µGy/h. Les intensités de 100 % entrent chacune pour l’unité.

$$\dot D_{\gamma i}(1\ \mathrm{m})\simeq0{,}13\,A\,E_i\,I_i$$

| Énergie (MeV) | Intensité | Débit à 1 m (µGy/h) |
|---:|---:|---:|
| 1,173 | 100 % | 0,52 |
| 1,333 | 100 % | 0,59 |

Les deux photons peuvent être émis dans une même cascade de désexcitation. On additionne leurs débits de dose absorbée et on applique $w_{R,\gamma}=1$.

$$\dot H_\gamma(1\ \mathrm{m})\simeq(0{,}52+0{,}59)\ \mathrm{\mu Sv/h}$$

$$\boxed{\dot H_\gamma(1\ \mathrm{m})\simeq1{,}1\ \mathrm{\mu Sv/h}}$$

Pour une source ponctuelle sans atténuation appréciable, le débit varie en raison inverse du carré de la distance.

$$\dot H_\gamma(d_2)=\dot H_\gamma(d_1)\left(\frac{d_1}{d_2}\right)^2$$

En passant de 1 m à 0,10 m, le facteur est 100. Avec la somme des deux raies avant arrondi final,

$$\boxed{\dot H_\gamma(10\ \mathrm{cm})\simeq111\ \mathrm{\mu Sv/h}}$$

### Q28

#### Solution

**B.3.4 — Débits de dose équivalente cumulés**

À 10 cm, la contribution gamma vaut 0,111 mSv/h.

$$\dot H_{\beta+\gamma}(10\ \mathrm{cm})=(3{,}1+0{,}111)\ \mathrm{mSv/h}$$

$$\boxed{\dot H_{\beta+\gamma}(10\ \mathrm{cm})\simeq3{,}2\ \mathrm{mSv/h}}$$

À 1 m, on est au-delà de la portée maximale des électrons. Seuls les photons contribuent.

$$\boxed{\dot H_{\beta+\gamma}(1\ \mathrm{m})\simeq1{,}1\ \mathrm{\mu Sv/h}}$$

### Q29

#### Solution

**B.3.5 — Détection et origine de la dose cutanée**

À 1 m, le supplément de 1,1 µSv/h représente seulement **2,2 %** de l’ambiance de 50 µSv/h. Il se confond avec le fond dans les conditions de contrôle du dossier. À 10 cm, les quelque 3 200 µSv/h représentent **64 fois le fond**. Un contaminamètre ou un radiamètre sensible aux rayonnements en cause peut alors mettre la contamination en évidence.

La fraction du débit due aux électrons à 10 cm est

$$f_\beta=\frac{\dot H_\beta}{\dot H_\beta+\dot H_\gamma}$$

$$f_\beta\simeq\frac{3{,}1}{3{,}1+0{,}111}$$

Les électrons contribuent ainsi pour environ **97 %** au débit calculé à 10 cm. **L’exposition cutanée au contact est principalement due aux bêta**, les photons gamma ayant une contribution bien plus faible.

## C — Requalification fonctionnelle

## C.1 — Performance des échangeurs RRA / RRI

### Q30

#### Solution

**C.1.1 — Surface d’échange**

Les diamètres intérieur et extérieur valent respectivement 18 et 21 mm. Le diamètre moyen de la paroi vaut

$$D_M=\frac{D_I+D_E}{2}$$

$$D_M=19{,}5\ \mathrm{mm}$$

Pour 479 tubes, une longueur active de 2,372 m par tube donne $N\pi D_M L$, soit 69,6 m². La surface totale du dossier correspond à **l’équivalent de deux longueurs actives par tube**, soit 4,744 m par tube. Cette équivalence fixe la longueur cumulée sans préjuger de la forme du faisceau.

$$S=2N\pi D_M L$$

$$S=2\times479\times\pi\times0{,}0195\times2{,}372\ \mathrm{m^2}$$

$$\boxed{S\simeq139{,}2\ \mathrm{m^2}}$$

### Q31

#### Solution

**C.1.2 — Puissance cédée pour une sortie à 142 °C**

Le débit volumique de 910 m³/h vaut environ 0,25278 m³/s. Pour une masse volumique de 917 kg/m³,

$$Q_M=\rho Q_V$$

$$Q_M\simeq231{,}8\ \mathrm{kg/s}$$

La puissance cédée par l’eau chaude est comptée positivement. Avec $c_p=4\,310\ \mathrm{J\,kg^{-1}\,K^{-1}}$ et une chute de température de 8 K,

$$\Phi=Q_M c_p(\theta_{CE}-\theta_{CS})$$

$$\Phi=917\times\frac{910}{3\,600}\times4\,310\times(150-142)\ \mathrm{W}$$

$$\boxed{\Phi\simeq7\,992\,368\ \mathrm{W}}$$

L’échangeur évacue donc **8,0 MW** environ.

### Q32

#### Solution

**C.1.3 — Puissance de référence pour une sortie à 140 °C**

À débit et capacité thermique massique inchangés, la chute de température atteint 10 K.

$$\Phi'=Q_M c_p(\theta_{CE}-\theta'_{CS})$$

$$\Phi'=917\times\frac{910}{3\,600}\times4\,310\times(150-140)\ \mathrm{W}$$

$$\boxed{\Phi'\simeq9\,990\,460\ \mathrm{W}}$$

La puissance de référence est d’environ **10,0 MW**.

### Q33

#### Solution

**C.1.4 — Perte de performance**

On rapporte la puissance perdue à la puissance de référence.

$$\delta=\frac{\Phi'-\Phi}{\Phi'}$$

$$\delta=\frac{10-8}{10}$$

$$\boxed{\delta=20\,\%}$$

L’échangeur évacue près de 2 MW de moins que prévu. **Le nettoyage est nécessaire pour rétablir les performances de refroidissement**, fonction fondamentale de sûreté.

## C.2 — Réglage du robinet RRA 013 VP

### Q34

#### Solution

**C.2 — Course pour le débit demandé**

La fraction du débit de contour demandée vaut

$$r_Q=\frac{Q_V}{Q_{V,\mathrm{contour}}}$$

$$r_Q=\frac{300}{910}$$

Sur la caractéristique du robinet, on reporte **33 % du débit** sur l’axe des débits et on projette le point de la courbe sur l’axe des courses. Le point fourni page 12 donne une **course relative de 10 %**. On applique cette fraction $r_h$ à la course maximale de 84,0 mm.

$$h=r_h h_{\max}$$

$$h=0{,}10\times84{,}0\ \mathrm{mm}$$

$$\boxed{h=8{,}4\ \mathrm{mm}}$$

## Bilan

La rotation des postes ramène le maximum individuel à **771 µSv** pour une dose collective inchangée. L’expertise situe le réflecteur à **4,72 mm** et le réseau de 6 bar couvre la pression requise. L’incident illustre l’importance de la dose locale à la peau malgré un faible signal à 1 m. La perte de **20 %** de puissance d’échange justifie le nettoyage. Le point de réglage du robinet correspond à **8,4 mm** de course.
