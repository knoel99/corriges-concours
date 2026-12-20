# BTS CIM — e4 bts cim juin — e4 corrige 2019 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/181bcf6bf270d9b42117005ed78f6bde900b73b0#diff-9dbbd6c5e7d42bbb79b9a9b561b660fe4df54d1b79692f956c150d328ed0de4d) |

## Présentation du sujet

L’épreuve E4 de conception préliminaire d’un système microtechnique dure **4 heures** et a pour coefficient **2**. Elle porte sur un accessoire de jeu d’un minidrone qui éjecte des billes de 0,12 g. Il faut vérifier une exigence d’énergie, choisir un mécanisme, étudier sa commande et disposer les composants dans le volume disponible.

Les **30 questions** se répartissent en huit activités. Les repères DT, TD et DR désignent respectivement le dossier technique, le travail demandé et les documents réponses.

## Activité 1 — Validation de la fonction FC6 « Respecter les normes »

### Q1.1

#### Solution

La fonction FP1 du DT3 impose une distance $d=6\,\mathrm{m}$ pour une hauteur $y_0=1\,\mathrm{m}$. Sur DR1, l’horizontale d’ordonnée 6 coupe les quatre courbes. L’intersection la plus à droite correspond à **l’angle de $0^\circ$**. En projetant ce point sur l’axe des abscisses, on lit

$$
\boxed{v_{\max}\simeq 13{,}2\,\mathrm{m\,s^{-1}}}
$$

Pour cet angle, la relation du DT9 se réduit à

$$
v=d\sqrt{\frac{g}{2y_0}}
$$

Avec $g=9{,}81\,\mathrm{m\,s^{-2}}$, elle donne 13,29 m/s, en accord avec la lecture graphique.

### Q1.2

#### Solution

La masse d’une bille vaut $m=0{,}12\times10^{-3}\,\mathrm{kg}$. Avec la vitesse lue sur DR1, son énergie cinétique vaut

$$
E_c=\frac{1}{2}mv_{\max}^2
$$

$$
E_c=\frac{1}{2}\times0{,}12\times10^{-3}\times13{,}2^2\,\mathrm{J}
$$

$$
\boxed{E_c\simeq 0{,}01045\,\mathrm{J}}
$$

### Q1.3

#### Solution

Le DT4 fixe une limite stricte de $0{,}08\,\mathrm{J}$. L’énergie calculée, environ 10,5 mJ, est inférieure à 80 mJ. **Le critère énergétique de FC6 est satisfait dans le cas étudié.**

## Activité 2 — Choix d’une solution pour la fonction FT2 « Lancer une bille »

### Q2.1

#### Solution

Sur DR1, chaque critère reçoit une note de 0 à 3, la note 3 étant la plus favorable.

```text
Solution                Masse  Simplicité  Réaction  Précision  Total
1. Canon mobile           3        3          1          1        8
2. Percussion             3        3          1          2        9
3. Avec doigt motorisé    1        1          3          2        7
```

Les solutions 1 et 2 n’ont qu’un actionneur. Après la commande, il faut attendre la compression du ressort dans la première et son extension dans la seconde. La solution 2 garde le canon fixe, ce qui réduit la masse en mouvement et améliore la précision. La solution 3 réagit plus vite puisque son ressort est déjà tendu, au prix d’un actionneur supplémentaire et d’une motorisation réversible.

**La solution 2 est retenue.** Elle égale la première sur les trois premiers critères et la dépasse en précision.

## Activité 3 — Choix et description de la solution microprogrammée

### Q3.1

#### Solution

D’après DT7, il faut **deux entrées** pour la commande CDE et la fin de cycle Fc, et **trois sorties** pour le moteur Fm, la DEL rouge Lr et la DEL verte Lv.

Les PIC 10(L)F320 et 10(L)F322 n’offrent que quatre entrées-sorties. La tension maximale du PIC 16LF1554 est de 3,6 V.

**Le PIC 12F675** du DT13 dispose de six entrées-sorties et accepte une alimentation de 2 à 5 V. Il convient aux cinq signaux sous 3,7 V.

### Q3.2

#### Solution

L’algorigramme du DR2 se complète ainsi, hors fonction de visualisation.

```text
Début
  Initialisation
  Tant que vrai
    Répéter
      Lire CDE
    Jusqu’à CDE = 1
    Fm ← 1
    Répéter
      Lire Fc
    Jusqu’à Fc = 1
    Fm ← 0
  Fin tant que
Fin
```

Chaque branche « non » revient à la lecture qui précède le test. Sur DT8, Fc passe à 0 au démarrage. **Son retour à 1 marque la fin du cycle et entraîne la remise à 0 de Fm.**

## Activité 4 — Choix et validation des composants mécaniques pour la fonction FT2

### Q4.1

#### Solution

Pour le stockage sans pertes, le TD3 impose $E_c=0{,}01\,\mathrm{J}$ et une déformation $x=12{,}5\,\mathrm{mm}$. Avec la loi du DT11,

$$
E_c=\frac{1}{2}k_{\min}x^2
$$

$$
k_{\min}=\frac{2E_c}{x^2}
$$

$$
k_{\min}=\frac{2\times0{,}01}{(12{,}5\times10^{-3})^2}\,\mathrm{N\,m^{-1}}
$$

On obtient $128\,\mathrm{N\,m^{-1}}$, soit **une raideur minimale de 0,128 N/mm**.

### Q4.2

#### Solution

Il faut une course maximale $S_n$ d’au moins 12,5 mm et une raideur d’au moins 0,128 N/mm. Le premier ressort est limité à 11,69 mm. À partir du quatrième, la raideur ne dépasse pas 0,11 N/mm. Avec $F=kx$, il reste deux références du DT11.

```text
Référence       Course max.    Raideur     Effort à 12,5 mm
E00940100440M     14,98 mm    0,16 N/mm        2,00 N
E00940100500M     18,54 mm    0,14 N/mm        1,75 N
```

Les deux efforts restent inférieurs aux 2,67 N admis. Pour la suite, le TD3 retient **le 440M et un effort maximal de 2 N**.

### Q4.3

#### Solution

Un tour complet du cercle primitif de diamètre $D_p$ correspond à un déplacement $\pi D_p$. Pour la course $x$,

$$
\alpha=360^\circ\,\frac{x}{\pi D_p}
$$

$$
\alpha=360^\circ\,\frac{12{,}5}{6\pi}
$$

$$
\boxed{\alpha\simeq239^\circ}
$$

### Q4.4

#### Solution

Le diamètre primitif et le module $m$ du secteur définissent le nombre de dents de la roue complète.

$$
Z_f=\frac{D_p}{m}
$$

Avec 6 mm et 0,5 mm, il vient $Z_f=12$. Le nombre de pas nécessaires est

$$
Z_a^*=Z_f\frac{\alpha}{360^\circ}
$$

On trouve 7,96 pas. Il faut donc **8 dents apparentes sur 12**. Au pas angulaire de 30°, la partie dentée couvre **240° d’entraînement** et la partie lisse **120° d’échappement**. La course correspondante vaut $8\pi m$, soit environ 12,57 mm.

### Q4.5

#### Solution

À vitesse constante, pour un temps maximal $t_{\max}=2\,\mathrm{s}$,

$$
v_{\text{crém},\min}=\frac{x}{t_{\max}}
$$

$$
\boxed{v_{\text{crém},\min}=6{,}25\,\mathrm{mm\,s^{-1}}}
$$

### Q4.6

#### Solution

Le rayon primitif du secteur vaut $R_p=3\,\mathrm{mm}$. Sa vitesse angulaire minimale est

$$
\omega_{\mathrm{roue},\min}=\frac{v_{\text{crém},\min}}{R_p}
$$

$$
\omega_{\mathrm{roue},\min}\simeq2{,}083\,\mathrm{rad\,s^{-1}}
$$

Le réducteur divise la vitesse par 26, puis la vis à un filet et la roue de 49 dents la divisent par 49. La roue de 49 dents et le secteur sont solidaires. Le rapport des vitesses vaut donc

$$
\frac{\omega_{\mathrm{roue}}}{\omega_m}=\frac{1}{26\times49}
$$

En remontant au moteur, on obtient

$$
\omega_{m,\min}=26\times49\,\frac{v_{\text{crém},\min}}{R_p}
$$

$$
\boxed{\omega_{m,\min}\simeq2\,654\,\mathrm{rad\,s^{-1}}}
$$

### Q4.7

#### Solution

Les quatre rendements du TD2 se multiplient.

$$
\eta_g=\eta_1\eta_2\eta_3\eta_4
$$

$$
\eta_g=0{,}6\times0{,}4\times0{,}7\times0{,}5
$$

Le rendement global est de **0,084, soit 8,4 %**. À l’effort maximal, la puissance utile vaut $P_u=F_{\text{crém}}v_{\text{crém},\min}$, soit 12,5 mW. La puissance mécanique nécessaire en sortie du moteur est

$$
P_m=\frac{P_u}{\eta_g}
$$

$$
P_m=\frac{2\times6{,}25\times10^{-3}}{0{,}084}\,\mathrm{W}
$$

$$
\boxed{P_m\simeq148{,}8\,\mathrm{mW}}
$$

### Q4.8

#### Solution

Pour l’arbre moteur en rotation,

$$
C_m=\frac{P_m}{\omega_{m,\min}}
$$

$$
C_m\simeq\frac{148{,}8\times10^{-3}}{2\,654}\,\mathrm{N\,m}
$$

$$
\boxed{C_m\simeq0{,}056\,\mathrm{mN\,m}}
$$

### Q4.9

#### Solution

Sur DR2, la verticale d’abscisse $0{,}056\,\mathrm{mN\,m}$ coupe la droite décroissante $N(C_m)$. En reportant le point sur l’axe de gauche, on lit

$$
\boxed{N_m\simeq47\,000\,\mathrm{tr/min}}
$$

La courbe en pointillés donne un rendement du moteur voisin de **37 %** au même couple. Ce rendement caractérise la conversion électromécanique. Les 8,4 % de Q4.7 caractérisent la transmission en aval du moteur.

### Q4.10

#### Solution

La courbe donne à vide $N_0\simeq56\,000\,\mathrm{tr/min}$. La moyenne prescrite par le TD4 vaut

$$
\overline{N}_m=\frac{N_0+N_m}{2}
$$

$$
\boxed{\overline{N}_m\simeq51\,500\,\mathrm{tr/min}}
$$

La conversion en radians par seconde puis la réduction donnent les vitesses angulaires du moteur et de la roue.

$$
\overline{\omega}_m=\frac{2\pi\overline{N}_m}{60}
$$

$$
\overline{\omega}_m\simeq5\,393\,\mathrm{rad\,s^{-1}}
$$

$$
\overline{\omega}_{\mathrm{roue}}=\frac{\overline{\omega}_m}{26\times49}
$$

$$
\overline{\omega}_{\mathrm{roue}}\simeq4{,}23\,\mathrm{rad\,s^{-1}}
$$

La vitesse moyenne de la crémaillère s’en déduit avec le rayon primitif de 3 mm.

$$
\overline{v}_{\text{crém}}=R_p\overline{\omega}_{\mathrm{roue}}
$$

$$
\overline{v}_{\text{crém}}\simeq12{,}7\,\mathrm{mm\,s^{-1}}
$$

La durée effective de l’armement vaut donc

$$
t_a=\frac{x}{\overline{v}_{\text{crém}}}
$$

$$
t_a\simeq\frac{12{,}5}{12{,}7}\,\mathrm{s}
$$

$$
\boxed{t_a\simeq0{,}98\,\mathrm{s}}
$$

### Q4.11

#### Solution

La fonction FP1 prévoit une bille toutes les 2 s. L’armement dure environ 0,98 s, ce qui laisse 1,02 s pour le reste du cycle. **La chaîne cinématique satisfait le critère de temps d’armement du modèle proposé.**

## Activité 5 — Choix de l’interface de commande permettant le pilotage du moteur

### Q5.1

#### Solution

Sur DR2, à l’abscisse $0{,}056\,\mathrm{mN\,m}$, l’intersection avec la courbe croissante $I(C_m)$ se lit sur l’échelle de droite graduée en milliampères. Pour la charge considérée,

$$
\boxed{I_{\max}\simeq200\,\mathrm{mA}}
$$

### Q5.2

#### Solution

Dans le modèle du DR3, le courant d’entrée de FS52 est nul et l’on assimile le courant dans R20 au courant moteur. La loi d’Ohm donne

$$
V_{R20}=R_{20}I_{\max}
$$

Pour $R_{20}=1\,\Omega$ et $I_{\max}=0{,}200\,\mathrm{A}$,

$$
\boxed{V_{R20}=200\,\mathrm{mV}}
$$

### Q5.3

#### Solution

Sur DR3, Q1 est un transistor bipolaire NPN dont le collecteur est relié au moteur et l’émetteur à R20. Le BC857 et le MMBT2907A sont des PNP. Le BC847 est limité à 100 mA. **Le MMBT2222A** est un NPN qui admet 1 000 mA au collecteur et 40 V entre collecteur et émetteur d’après DT14. Il convient pour 200 mA sous 3,7 V.

### Q5.4

#### Solution

À l’état haut, la sortie fournit 3,7 V et débite un courant de base à travers R10. La saturation de Q1 s’obtient donc pour **Fm au niveau 1**, à inscrire sous Q1 sur DR3, avec une résistance de base adaptée. À l’état bas, Q1 est bloqué.

### Q5.5

#### Solution

Avec le gain $\beta=100$ du DT14, le courant de base au seuil de saturation du modèle vaut

$$
I_{B,\min}=\frac{I_{\max}}{\beta}
$$

Il faut donc au moins 2 mA, et Fm peut fournir au plus 10 mA en valeur absolue. L’émetteur est porté à 0,2 V et DT14 donne $V_{BE,\mathrm{sat}}=1{,}2\,\mathrm{V}$.

$$
U_{R10}=V_O-V_{BE,\mathrm{sat}}-V_{R20}
$$

$$
U_{R10}=3{,}7\,\mathrm{V}-1{,}2\,\mathrm{V}-0{,}2\,\mathrm{V}
$$

Les 2,3 V disponibles donnent les deux bornes de $R_{10}=U_{R10}/I_B$.

- Pour fournir 10 mA au plus, il faut une résistance d’au moins **230 Ω**.
- Pour fournir 2 mA au moins, il faut une résistance d’au plus **1,15 kΩ**.

**On retient $R_{10}=270\,\Omega$ en série E12** pour privilégier la saturation. Le courant de base est alors

$$
I_B=\frac{U_{R10}}{R_{10}}
$$

$$
I_B\simeq8{,}52\,\mathrm{mA}
$$

Il reste sous la limite de 10 mA et dépasse le seuil de 2 mA. Pour réduire la consommation, **$1\,\mathrm{k}\Omega$** donne 2,30 mA et convient aussi dans ce modèle. À $1{,}2\,\mathrm{k}\Omega$, le courant de 1,92 mA est insuffisant au regard du seuil calculé.

### Q5.6

#### Solution

À tension donnée, une résistance R10 plus faible augmente le courant de base pendant la commande. Le passage de 1 kΩ à 270 Ω demande environ 6,2 mA supplémentaires à la sortie Fm. **La consommation augmente et l’autonomie du minidrone diminue**, à durée et fréquence de fonctionnement identiques.

## Activité 6 — Choix des composants de la fonction « Transformer »

### Q6.1

#### Solution

On choisit **un amplificateur non inverseur**. Sur DR3, la borne supérieure de R20 rejoint l’entrée $+$ de l’amplificateur. R1 relie l’entrée $-$ à la masse et R2 relie cette même entrée à la sortie. Celle-ci alimente FS51.

```text
                   ┌───────────┐
   VR20 ───────────┤ +         │
                   │           ├──────┬── Uamp vers FS51
             ┌─────┤ −         │      │
             │     └───────────┘      │
Masse ── R1 ─┴───────── R2 ───────────┘
```

En régime linéaire idéal, les entrées sont au même potentiel. La tension au point commun de R1 et R2 est donc celle de R20.

$$
V_{R20}=\frac{R_1}{R_1+R_2}U_{\mathrm{amp}}
$$

On en déduit la relation de transfert de FS52.

$$
U_{\mathrm{amp}}=\left(1+\frac{R_2}{R_1}\right)V_{R20}
$$

Pour un gain d’au moins 10, il faut **$R_2\geq9R_1$**. Au gain minimal, les 200 mV de Q5.2 donnent **2 V** en sortie.

### Q6.2

#### Solution

La sortie de FS52 varie proportionnellement à la tension mesurée. **Inscrire A pour analogique** sous $U_{\mathrm{amp}}$ sur DR3. La conversion en niveau logique intervient ensuite dans FS51.

## Activité 7 — Choix des composants de la fonction « Visualiser »

### Q7.1

#### Solution

La DEL rouge doit s’allumer lorsque Lr vaut 0. Sur DR3, **relier l’anode de D2 à $V_{CC}$ et sa cathode à R30, puis l’autre extrémité de R30 à Lr**.

```text
+3,7 V ─── anode de D2 ── cathode de D2 ─── R30 ─── Lr
```

À l’état bas, la sortie absorbe le courant. À l’état haut, la DEL est éteinte. Le clignotement à 10 Hz a une période de 100 ms.

### Q7.2

#### Solution

La ligne rouge du DT11, de longueur d’onde de crête 635 nm, correspond à **D2 de référence SML-LX1206IC-TR**. La tension directe typique est **$V_F=2\,\mathrm{V}$** et le courant de caractérisation est **$I_F=20\,\mathrm{mA}$**.

### Q7.3

#### Solution

On assimile le niveau bas de Lr à $V_{OL}=0\,\mathrm{V}$. La loi des mailles donne

$$
R_{30}=\frac{V_{CC}-V_F-V_{OL}}{I_F}
$$

$$
R_{30}=\frac{3{,}7-2-0}{20\times10^{-3}}\,\Omega
$$

$$
\boxed{R_{30}=85\,\Omega}
$$

### Q7.4

#### Solution

Les valeurs E12 qui encadrent 85 Ω sont 82 Ω et 100 Ω. **La plus proche est $R_{30}=82\,\Omega$**. Le courant théorique pendant l’allumage vaut alors

$$
I_F=\frac{V_{CC}-V_F-V_{OL}}{R_{30}}
$$

$$
I_F\simeq20{,}7\,\mathrm{mA}
$$

Les 20 mA correspondent au point de caractérisation de la DEL. Le tableau de TD4 caractérise la sortie Fm. Le courant admissible sur Lr n’est pas précisé.

## Activité 8 — Implantation des composants mécaniques

### Q8.1

#### Solution

Sur DR4, en position de repos, le sens d’éjection est vers la droite. L’implantation compacte à l’échelle 2:1 est la suivante.

1. **Crémaillère.** La denture est orientée vers le haut. L’extrémité coudée de droite vient en appui sur le côté gauche de la bille située dans le guide horizontal.
2. **Pignon double.** Son centre est au-dessus de la première dent à gauche de la crémaillère. Le petit secteur présente sa partie lisse vers le bas, face à la crémaillère. La grande roue est coaxiale, à l’arrière-plan.
3. **Motoréducteur et vis sans fin.** L’axe est horizontal sous la crémaillère. Le moteur est à gauche et la vis à droite, sous la grande roue de 49 dents avec laquelle elle engrène.
4. **Carte électronique.** Elle est à plat sous le motoréducteur et la vis, au-dessus des plots du support du drone. Le rectangle de 20 mm sur 3 mm mesure **40 mm sur 6 mm** sur le dessin.

**Vue de principe du DR4, sans échelle**

```text
                     Pignon double        Magasin incliné
                          (O)                    ╲
                           ·                      ╲
  ┌────────────────────────^^^^^^^^^^───────────────┐
  │                  Crémaillère                    └● ───→
    [ Motoréducteur ]──[ Vis ]                     Bille
                  [ Carte électronique ]
                 [_]     [_]     [_]
                  Support du minidrone
```

Le rayon primitif du petit secteur mesure 6 mm sur la feuille. La course de 12,5 mm correspond à **25 mm sur DR4**. Le débattement vers la gauche doit rester libre.

## Bilan

L’énergie calculée de **10,5 mJ** respecte le seuil de FC6. La **solution 2** emploie le ressort 440M et un secteur de huit dents. Au couple de **0,056 mN·m**, la lecture de la courbe moteur conduit à un temps d’armement de **0,98 s**. Le courant de **200 mA** donne **200 mV** sur R20, puis **2 V** au gain minimal. Fc indique la fin de cycle au microcontrôleur. La DEL rouge signale à l’utilisateur que l’armement est en cours.
