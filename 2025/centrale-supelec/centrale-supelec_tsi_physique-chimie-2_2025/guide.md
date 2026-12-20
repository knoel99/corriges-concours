# Centrale-Supélec TSI — Physique-chimie 2 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/10c1f88648243804b26168137c4b15037f588a04#diff-dd4053cf111bde5a058b00e9b8c928fbdcf7efae641f34bfbe270722a8082ff2) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/24afcb34277a75efe2a5139741cd2cf3cb5554a0#diff-dd4053cf111bde5a058b00e9b8c928fbdcf7efae641f34bfbe270722a8082ff2) |

## Présentation du sujet

Comment un appareil autonome peut-il descendre à 4 000 m, mesurer la salinité, revenir transmettre ses données et recommencer pendant plusieurs années ? L’épreuve construit une réponse en quatre parties indépendantes.

- **A — Flottabilité (Q1–Q7)**. Relier la pression à la masse volumique, puis celle-ci au volume d’eau à déplacer.
- **B — Conductimètre (Q8–Q28)**. Suivre le signal depuis un oscillateur jusqu’à une tension étalonnée, en passant par deux transformateurs.
- **C — Énergie (Q29–Q42)**. Passer de l’atome au métal, puis du bilan thermodynamique de la pile à une masse de lithium.
- **D — Localisation (Q43–Q48)**. Relier la géométrie du survol à une variation de distance, puis à une variation de fréquence.

**Gestion des 4 h.** On peut réserver 30 min à A, 95 min à B, 55 min à C, 40 min à D et garder 20 min pour la lecture et les vérifications. B est la partie la plus longue : si un signe de mutuelle bloque le calcul, utiliser l’admittance fournie en Q21 pour poursuivre. Les questions d’atomistique et de cristallographie ainsi que le calcul d’orbite restent accessibles sans avoir abouti en électrocinétique. La calculatrice est autorisée ; conserver les valeurs non arrondies, particulièrement pour la différence de volumes en Q6.

## Partie A — Flottabilité des flotteurs Argo

On travaille d’abord sur **l’eau seule** pour connaître sa masse volumique à chaque profondeur. On isole ensuite **le flotteur** : sa masse ne change pas quand de l’huile passe du cylindre à la vessie, mais le volume d’eau déplacé change.

### I – Modèle de l’océan isotherme compressible

### Q1
> [!INDICATION]
> Isoler un petit cylindre vertical d’eau. Quelles forces sur sa frontière ont une projection verticale ?

#### Solution

Prenons deux faces horizontales de section $S$, aux altitudes $z$ et $z+\mathrm dz$. La pression sur la face inférieure pousse la tranche vers le haut ; celle sur la face supérieure la pousse vers le bas. Les forces sur les parois verticales sont horizontales. Enfin, le poids de la tranche vaut $\rho_0 S\,\mathrm dz\,g$.

L’équilibre selon la verticale ascendante s’écrit

$$P(z)S-P(z+\mathrm dz)S-\rho_0 S\,\mathrm dz\,g=0.$$

Le quotient des accroissements de $P$ tend vers sa dérivée :

$$\boxed{\frac{\mathrm dP}{\mathrm dz}=-\rho_0g}.$$

> [!METHODE]
> Le signe se vérifie sans calcul : quand on monte dans une eau au repos, on a moins d’eau au-dessus de soi, donc la pression diminue.

### Q2
> [!INDICATION]
> Intégrer depuis la surface, où la pression est connue. Distinguer l’altitude signée de la profondeur annoncée.

#### Solution

Comme $\rho_0$ et $g$ sont constants, le profil de pression est affine. Sa valeur à l’origine est la pression atmosphérique, et non zéro :

$$P(z)=P_{\rm atm}-\rho_0gz.$$

Le point situé à 4 000 m sous la surface a pour **altitude** $-H$. La surpression est $\rho_0gH\simeq4{,}022\times10^7\ \mathrm{Pa}$. Pour la pression absolue, on ajoute $P_{\rm atm}$ :

$$\boxed{P_{4000}\simeq4{,}03\times10^7\ \mathrm{Pa}}.$$

Cela représente environ 403 bar : l’ordre de grandeur est bien celui d’un accroissement d’un bar par dizaine de mètres.

### Q3
> [!INDICATION]
> Quel terme du bilan de la tranche d’eau doit être modifié quand le liquide devient compressible ?

> [!INDICATION]
> Chercher une fonction affine de $P$ dont la dérivée soit proportionnelle à cette fonction elle-même.

#### Solution

La pression sur les faces s’écrit comme précédemment. Seule la masse de la tranche change : elle vaut maintenant $\rho_e(P) S\,\mathrm dz$. Il en résulte

$$\frac{\mathrm dP}{\mathrm dz}=-\rho_0g[1+\chi_e(P-P_{\rm atm})].$$

Posons $q(z)=1+\chi_e(P(z)-P_{\rm atm})$. L’équation devient $q'=-\chi_e\rho_0gq$. La condition $P(0)=P_{\rm atm}$ se traduit par $q(0)=1$. La solution est une exponentielle, d’où

$$\boxed{P(z)=P_{\rm atm}+\frac{\exp(-\chi_e\rho_0gz)-1}{\chi_e}}.$$

Le produit $\chi_e\rho_0gH$ est sans dimension et vaut $0{,}01810$. On utilise l’exponentielle avec un exposant **positif** au fond et l’on trouve $\boxed{P'_{4000}\simeq4{,}07\times10^7\ \mathrm{Pa}}$. L’augmentation par rapport à Q2 est d’environ 0,9 %. Elle est de signe attendu : les couches profondes, comprimées, pèsent davantage à volume égal.

> [!METHODE]
> Tester le modèle dans la limite de faible compressibilité : en remplaçant $\exp(x)-1$ par $x$ au premier ordre, on retrouve la loi affine de Q2.

### Q4
> [!INDICATION]
> Réutiliser la variable intermédiaire de Q3 plutôt que la pression numérique arrondie.

#### Solution

La quantité $q$ a une interprétation directe : c’est le rapport $\rho_e/\rho_0$. La masse volumique en fonction de l’altitude s’écrit donc

$$\rho_e(z)=\rho_0\exp(-\chi_e\rho_0gz).$$

En profondeur, le facteur multiplicatif vaut environ $1{,}01826$. Ainsi,

$$\boxed{\rho_{e,4000}\simeq1\,044\ \mathrm{kg\,m^{-3}}}.$$

Une hausse de densité de 1,8 % au fond est compatible avec une correction de pression d’environ 0,9 % : la pression résulte du poids de **toutes** les couches, dont les premières sont très peu comprimées.

### II – Contrôle de la dérive en profondeur

### Q5
> [!INDICATION]
> Écrire la condition de flottabilité neutre avec la masse volumique de l’eau entourant effectivement l’appareil.

#### Solution

En l’absence de mouvement, le poids et la poussée d’Archimède doivent se compenser. La masse volumique de l’eau varie à l’échelle des kilomètres ; on peut la prendre égale à $\rho_{e,4000}$ sur la hauteur du flotteur. Avec la vessie vide, le volume immergé est précisément $V_0$.

$$\rho_{e,4000} gV_0=m_fg.$$

On obtient

$$\boxed{V_0=\frac{m_f}{\rho_{e,4000}}\simeq2{,}491\times10^{-2}\ \mathrm{m^3}}.$$

Le cylindre occupe donc **24,9 L**. Sa masse volumique moyenne, vessie vide, est supérieure à celle de l’eau de surface : sans gonflage, il ne pourrait pas y flotter en équilibre.

### Q6
> [!INDICATION]
> Faire l’inventaire des volumes situés sous la surface : une partie du cylindre et la vessie entière.

#### Solution

La poussée ne dépend pas du volume total du flotteur, mais du volume de la partie **immergée**. Ici, les 2,0 % portent sur $V_0$ et non sur le volume de l’ensemble gonflé. Le volume immergé à l’équilibre vaut par ailleurs $m_f/\rho_0$, soit $25{,}366\ \mathrm L$ avant arrondi.

Le bilan est donc

$$0{,}980 V_0+V_{p,\max}=\frac{m_f}{\rho_0}.$$

On peut décomposer le volume à injecter :

$$V_{p,\max}=\left(\frac{m_f}{\rho_0}-V_0\right)+0{,}020V_0.$$

Le premier terme, environ $0{,}455\ \mathrm L$, compense la différence de densité entre fond et surface. Le second, environ $0{,}498\ \mathrm L$, permet l’émersion demandée. D’où $\boxed{V_{p,\max}\simeq0{,}95\ \mathrm L}$.

> [!PIEGE]
> Prendre simplement 2 % de $V_0$ oublie que la même masse d’eau occupe plus de volume en surface qu’au fond.

### Q7
> [!INDICATION]
> Identifier ce que fait mécaniquement le vérin : soulève-t-il directement le flotteur, ou refoule-t-il un volume d’huile contre une pression ?

> [!INDICATION]
> Choisir une manière de gonfler la vessie et l’annoncer. Une injection effectuée au fond et une injection près de la surface n’ont pas le même coût.

#### Solution

Pour un piston de surface $S$ avançant de $\mathrm dx$, la force utile vaut $\Delta P\,S$ et le volume refoulé vaut $S\,\mathrm dx$. Le travail élémentaire est donc $\mathrm dW_{\rm hyd}=\Delta P\,\mathrm dV_p$, où $\Delta P$ est la pression de refoulement moins celle du réservoir.

**Première estimation : gonflage au fond.** Supposons le réservoir proche de la pression atmosphérique, les pertes négligeables et la vessie gonflée en une seule fois. La surpression vaut alors environ $4{,}06\times10^7\ \mathrm{Pa}$ pendant l’injection de $9{,}53\times10^{-4}\ \mathrm{m^3}$. D’où

$$\boxed{W_{\rm hyd}\simeq(P'_{4000}-P_{\rm atm})V_{p,\max}\simeq39\ \mathrm{kJ}}.$$

**Influence du pilotage.** Si le flotteur remonte très lentement, on peut se placer juste au-dessus du volume de flottabilité neutre,

$$V_{p,\rm neutre}(P)=\frac{m_f}{\rho_e(P)}-V_0.$$

Ce volume passe de zéro à environ $0{,}455\ \mathrm L$ au niveau de la surface. Comme $\chi_e(P-P_{\rm atm})$ est petit, il varie presque linéairement avec la pression. Une estimation du travail consiste alors à multiplier ces $0{,}455\ \mathrm L$ par la moitié de la surpression de fond, soit **environ 9 kJ**. Le complément pour émerger est injecté près de la pression atmosphérique.

On trouve donc une échelle de **dizaines de kilojoules**, et non le travail $m_fgH$ d’un treuil soulevant le flotteur dans le vide. Le travail réellement prélevé sur la réserve d’énergie dépend de la loi de gonflage et du rendement du vérin.

## Partie B — Conductimètre embarqué

La chaîne à suivre est la suivante : tension alternative connue → courant dans une boucle d’eau de mer → courant dans la bobine de mesure → tension lisible. L’excitation fixe la fréquence ; la conductivité détermine l’amplitude du signal utile.

### Q8
> [!INDICATION]
> Distinguer le rôle de la solution, celui de la géométrie de la cellule et celui des interfaces métal–solution.

#### Solution

Dans une cellule usuelle, deux électrodes, souvent en platine platiné, sont plongées dans le liquide. Une petite tension alternative fait circuler un courant ionique dans la solution ; on mesure le rapport $I_{\rm eff}/U_{\rm eff}$. L’usage d’un signal alternatif limite les phénomènes d’électrolyse et de polarisation qui perturberaient une mesure en continu.

Pour un trajet uniforme de longueur $d$ et de section $S$, la résistance vaut $d/(\sigma S)$. La conductivité s’en déduit en multipliant la conductance par une constante géométrique, idéalement $d/S$.

**Limite en mer :** une modification de la surface active des électrodes ou l’apparition d’un dépôt modifie la réponse sans que la salinité ait changé. Il est difficile d’entretenir et de réétalonner ces surfaces pendant des années. Dans le montage inductif, l’eau joue elle-même le rôle de circuit conducteur, sans contact galvanique avec les bobinages.

### I – Étude du circuit d’alimentation

### Q9
> [!INDICATION]
> Séparer les propriétés des bornes d’un ALI idéal de la condition supplémentaire qui caractérise le fonctionnement linéaire.

#### Solution

L’impédance d’entrée infinie impose **$i_+=i_-=0$** dans tous les régimes du modèle. La sortie est une source de tension d’impédance interne nulle ; le modèle idéal ne présente pas de retard ni de limite de bande passante.

Le gain en tension différentiel en boucle ouverte est infini. Pour obtenir une tension de sortie finie en régime linéaire, il faut donc **$v_+-v_-=0$**. Dans le montage étudié, la tension reste alors dans l’intervalle des tensions de saturation. En saturation, le signe de la tension différentielle détermine la limite atteinte. La sortie vaut $+V_{\rm sat}$ si $v_+>v_-$ et $-V_{\rm sat}$ si $v_+<v_-$.

> [!PIEGE]
> Le courant de **sortie** peut être non nul. Les deux propriétés « courant nul » et « potentiels égaux » concernent les entrées et n’ont pas les mêmes conditions de validité.

### Q10
> [!INDICATION]
> Au nœud A, appeler $i$ le courant qui arrive par la branche série. Dans quelles branches peut-il repartir ?

> [!INDICATION]
> Écrire la tension aux bornes de la branche série, puis la dériver pour éliminer la tension inconnue de son condensateur.

#### Solution

Les deux éléments entre A et la masse sont en parallèle ; ils ont la même tension $u_0$. Les courants qui les traversent vers la masse sont respectivement $u_0/R$ et $C\dot u_0$. L’ALI ne prélève aucun courant en A, donc

$$i=\frac{u_0}{R}+C\dot u_0.$$

De la sortie à A, en revanche, les deux éléments sont en série. En notant $u_C$ la chute de tension dans ce second condensateur, on écrit $u_1-u_0=Ri+u_C$. Sa loi de comportement donne $\dot u_C=i/C$. On en déduit

$$\begin{aligned}
\dot u_1-\dot u_0&=R\dot i+\frac{i}{C}\\
&=RC\ddot u_0+2\dot u_0+\frac{u_0}{RC}.
\end{aligned}$$

Le troisième terme en $\dot u_0$ vient du passage de $-\dot u_0$ au second membre. Ainsi,

$$\boxed{\dot u_1=\frac{\ddot u_0}{\omega_0}+3\dot u_0+\omega_0u_0},$$

où $\boxed{\omega_0=1/(RC)}$ est une pulsation, en $\mathrm{rad\,s^{-1}}$.

### Q11
> [!INDICATION]
> Examiner maintenant l’autre entrée de l’ALI : pourquoi les deux résistances $R_a$ et $R_b$ constituent-elles un pont diviseur non chargé ?

#### Solution

L’entrée inverseuse est reliée à la sortie par $R_b$ et à la masse par $R_a$. Comme elle ne prélève pas de courant, les deux résistances sont parcourues par le même courant. La tension de l’entrée inverseuse vaut donc la fraction $R_a/(R_a+R_b)$ de la tension $u_1$.

En régime linéaire, cette tension est aussi celle de l’entrée non inverseuse, c’est-à-dire $u_0$. On obtient le montage amplificateur non inverseur :

$$\boxed{u_1=\left(1+\frac{R_b}{R_a}\right)u_0}.$$

Le gain $G$ est positif et supérieur à 1 ; permuter $R_a$ et $R_b$ reviendrait à changer la résistance reliée à la masse.

### Q12
> [!INDICATION]
> Reconnaître une équation d’oscillateur du second ordre. Quel terme fait varier l’enveloppe des oscillations ?

#### Solution

La relation algébrique de Q11 implique $\dot u_1=G\dot u_0$. Reportée dans Q10, elle donne l’équation homogène

$$\ddot u_0+(3-G)\omega_0\dot u_0+\omega_0^2u_0=0.$$

Pour une oscillation sinusoïdale **entretenue** dans ce modèle linéaire, le terme d’amortissement doit être nul. Cela impose $\boxed{G=3}$, donc $\boxed{R_b=2R_a}$. L’équation restante est celle de l’oscillateur harmonique de pulsation $\omega_0$. La fréquence en hertz est

$$\boxed{f_0=\frac{1}{2\pi RC}}.$$

> [!METHODE]
> Distinguer entretien et démarrage. Au gain critique, une oscillation initiale peut se maintenir, mais l’état rigoureusement nul reste nul. Un gain légèrement supérieur peut amorcer une oscillation réelle ; une limitation d’amplitude doit ensuite intervenir.

### II – Préliminaire : inductance propre et inductance mutuelle entre deux circuits

### Q13
> [!INDICATION]
> Pour chaque flux, préciser le circuit qui crée le champ et le circuit dont les spires sont traversées.

#### Solution

Le flux **enlacé** par un bobinage est la somme des flux sur ses spires orientées. Dans un milieu linéaire, le flux dû à un courant est proportionnel à ce courant. À géométrie fixe :

- si le circuit $a$ crée le champ et enlace le flux correspondant, $\Phi_{a\leftarrow a}=L_ai_a$ définit son inductance **propre** ;
- si $a$ crée le champ et que l’on compte le flux sur $b$, $\Phi_{b\leftarrow a}=M_{ba}i_a$ définit une inductance **mutuelle**.

La réciprocité donne $M_{ab}=M_{ba}$, noté $M$. L’unité est le henry, soit le weber par ampère. Retourner la convention d’un seul bobinage change le signe de la mutuelle, pas celui de son inductance propre.

### Q14
> [!INDICATION]
> Calculer d’abord le flux d’une spire. Pourquoi le nombre de spires intervient-il une seconde fois lorsqu’on calcule l’inductance ?

#### Solution

Dans $S_a$, le champ vaut $B_a=\mu_0 N_ai_a/\ell$. Il est uniforme et normal au disque d’aire $\pi r_a^2$ bordé par une spire. Une spire enlace donc le flux $B_a\pi r_a^2$. Pour le solénoïde entier :

$$\Phi_{a\leftarrow a}=N_a B_a\pi r_a^2.$$

En divisant par $i_a$ et en appliquant le même calcul à $S_b$, on obtient

$$\boxed{L_a=\frac{\mu_0N_a^2\pi r_a^2}{\ell}}.$$

$$\boxed{L_b=\frac{\mu_0N_b^2\pi r_b^2}{\ell}}.$$

Des deux facteurs $N_a$ de $L_a$, l’un vient du **champ créé**, l’autre du **nombre de spires traversées**.

### Q15
> [!INDICATION]
> Une grande spire entoure toute la petite bobine. Le champ de la petite bobine occupe-t-il pour autant toute la surface de la grande spire ?

#### Solution

Prenons $r_a\le r_b$. Le champ créé par $S_a$ est nul dans la couronne comprise entre $r_a$ et $r_b$.

Une spire de $S_b$ enlace donc le flux $B_a\pi r_a^2$, et non $B_a\pi r_b^2$. Le flux total sur $S_b$ vaut

$$\Phi_{b\leftarrow a}=N_b\frac{\mu_0 N_ai_a}{\ell}\pi r_a^2.$$

Par identification avec $M i_a$,

$$\boxed{M=\frac{\mu_0N_aN_b\pi r_a^2}{\ell}}.$$

On peut vérifier la réciprocité en inversant source et récepteur : le champ de la grande bobine remplit toute la petite, mais la spire qui le reçoit n’a alors que l’aire $\pi r_a^2$. On retrouve bien le même coefficient positif avec les orientations de l’énoncé.

### Q16
> [!INDICATION]
> Former le quotient de la mutuelle par la moyenne géométrique des deux inductances propres. Repérer ce qui subsiste de la géométrie.

#### Solution

La racine du produit des expressions de Q14 vaut

$$\sqrt{L_aL_b}=\frac{\mu_0 N_a N_b\pi r_ar_b}{\ell}.$$

Au numérateur de $M$, le facteur géométrique est $r_a^2$ pour $r_a\le r_b$. Il vient

$$\boxed{\frac{M}{\sqrt{L_aL_b}}=k=\frac{r_a}{r_b}}.$$

Le coefficient de couplage est sans dimension et au plus égal à 1. Si les noms des solénoïdes sont permutés, il faut prendre le petit rayon divisé par le grand.

> [!PIEGE]
> L’absence de dissipation ne suffit pas à rendre le couplage parfait. Une partie du flux propre de la grande bobine peut ne pas être enlacée par la petite.

### Q17
> [!INDICATION]
> À rayons égaux, isoler la partie de chaque inductance qui ne dépend pas du nombre de spires.

#### Solution

Les deux bobinages de rayon $r$ ont la même longueur et la même section. Ils partagent donc le facteur $\mathcal L=\mu_0\pi r^2/\ell$. Leurs inductances propres sont respectivement $\mathcal L N_a^2$ et $\mathcal L N_b^2$, d’où

$$\boxed{\frac{L_a}{N_a^2}=\frac{L_b}{N_b^2}}.$$

C’est l’inductance rapportée au **carré** du nombre de spires qui est commune ; les inductances elles-mêmes peuvent être très différentes.

### Q18
> [!INDICATION]
> La tension d’une bobine dépend de la dérivée de son flux total. Écrire les deux contributions au flux avant de comparer les tensions.

#### Solution

Les résistances de bobinage étant négligées, la tension en convention récepteur vaut la dérivée du flux enlacé. Avec les orientations utilisées pour $M>0$,

$$\begin{aligned}
u_a&=L_a\dot i_a+M\dot i_b,\\
u_b&=M\dot i_a+L_b\dot i_b.
\end{aligned}$$

D’après Q15 et Q17, $M=\mathcal L N_aN_b$. La première ligne se factorise par $\mathcal L N_a$, la seconde par $\mathcal L N_b$. Dans les deux cas, le facteur restant est $N_a\dot i_a+N_b\dot i_b$. Ainsi,

$$\boxed{\frac{u_a(t)}{N_a}=\frac{u_b(t)}{N_b}}.$$

Cette égalité des **tensions par spire** servira deux fois dans le capteur. Elle n’oblige pas à négliger le courant nécessaire pour créer le champ magnétique.

### III – Étude de la partie terminale du circuit de mesure

### Q19
> [!INDICATION]
> Reprendre la première équation de Q18 en identifiant les bobinages 3 et 4. Passer ensuite aux amplitudes complexes.

#### Solution

On note $\underline u$ et $\underline i$ les amplitudes complexes avec la convention temporelle $\exp(j\omega_0t)$. Le courant primaire $i_e$ et le courant secondaire $i_4$ sont repérés entrants aux bornes homologues des bobines pour écrire une mutuelle positive. Le flux enlacé au primaire est alors $L_3 i_e+M i_4$.

En régime sinusoïdal, on dérive en multipliant par $j\omega_0$ :

$$\boxed{\underline u_3=j\omega_0(L_3\underline i_e+M\underline i_4)}.$$

> [!METHODE]
> Choisir une fois les courants de bobinage. Le courant entrant dans une bobine ne peut pas être aussi le courant entrant dans sa charge par la même borne du montage.

### Q20
> [!INDICATION]
> Pour éliminer le courant secondaire, exprimer la même tension de deux façons : par le rapport de spires et par la loi d’Ohm sur la charge.

#### Solution

Le transformateur a une spire au primaire et $N_4$ au secondaire, donc $\underline u_4=N_4\underline u_3$ avec les tensions homologues. Le courant dans la charge, pris en convention récepteur pour cette tension, est $-\underline i_4$. On en tire

$$\underline i_4=-\frac{N_4}{R_m}\underline u_3.$$

Résolvons maintenant Q19 par rapport à $\underline i_e$ :

$$\underline i_e=\frac{\underline u_3}{j\omega_0L_3}-\frac{M}{L_3}\underline i_4.$$

En remplaçant le courant secondaire, le rapport $\underline i_e/\underline u_3$ devient

$$\boxed{Y=\frac{1}{j\omega_0L_3}+\frac{MN_4}{L_3R_m}}.$$

Le terme réel est positif, comme il se doit pour une résistance de charge passive vue du primaire.

### Q21
> [!INDICATION]
> Utiliser successivement la loi en nombre de spires pour les inductances propres et la valeur du coefficient de couplage.

#### Solution

À une spire au primaire correspondent $N_4$ spires au secondaire. L’inductance propre étant proportionnelle au carré de ce nombre, $L_4=N_4^2L_3$. En couplage parfait, la mutuelle est la racine du produit $L_3L_4$, donc $M=N_4L_3$. La substitution dans Q20 conduit à

$$\boxed{Y=\frac{1}{jL_3\omega_0}+\frac{N_4^2}{R_m}}.$$

**Interprétation :** comme les admittances s’ajoutent en parallèle, le primaire voit son inductance $L_3$ en parallèle avec la résistance ramenée $R_m/N_4^2$. C’est ce dipôle que l’on peut remplacer par $Z=1/Y$.

### IV – Étude du circuit de mesure complet

### Q22
> [!INDICATION]
> Une fois la partie terminale remplacée par son impédance, faire une seule loi de maille dans la boucle d’eau.

#### Solution

La bobine 2 fournit la tension $\underline u_2$ à deux éléments en série : la résistance de l’eau et le dipôle équivalent, de tension $\underline u_3$. Le même courant $\underline i_e$ traverse les deux. Ainsi,

$$\underline u_2=R_e\underline i_e+\underline u_3.$$

Comme l’admittance de la partie terminale donne $\underline i_e=Y\underline u_3$, il vient

$$\boxed{\underline u_2=(1+R_eY)\underline u_3}.$$

Le produit $R_eY$ est sans dimension : il peut bien être ajouté à 1.

### Q23
> [!INDICATION]
> Remonter de la résistance de sortie à la source : tension au secondaire de mesure, tension au primaire de mesure, tension de la boucle d’eau, puis tension d’excitation.

#### Solution

En partant de la charge et avec le repérage de Q20, on a $\underline u_4=-R_m\underline i_4$. Pour passer de la bobine 4 à la bobine 3, il faut **diviser** par $N_4$. Pour passer de la bobine 2 à la bobine 1, il faut au contraire **multiplier** par $N_1$. Entre 3 et 2 intervient le facteur $1+R_eY$ de Q22.

On obtient donc

$$\boxed{\underline u_1=-\frac{N_1}{N_4}(1+R_eY)R_m\underline i_4}.$$

Le signe moins traduit le repérage du courant secondaire. Il disparaîtra lorsque l’on s’intéressera seulement à l’amplitude de mesure.

### Q24
> [!INDICATION]
> Ne pas remplacer immédiatement $R_m$ par zéro : quelle partie de $Y$ devient alors infinie ?

#### Solution

Le facteur à simplifier est le **produit** $R_m(1+R_eY)$. Le terme réel de $Y$ varie comme $1/R_m$. En développant avant de passer à la limite :

$$R_m(1+R_eY)=R_m+R_m\frac{R_e}{jL_3\omega_0}+R_eN_4^2.$$

Seul le dernier terme subsiste lorsque $R_m$ tend vers zéro. La relation de Q23 se réduit donc à $\underline u_1=-N_1N_4R_e\underline i_{4,\lim}$. Le coefficient étant réel, on peut écrire immédiatement

$$\boxed{i_{4,\lim}(t)=-\frac{u_1(t)}{N_1N_4R_e}}.$$

À excitation donnée, diminuer la résistance de l’eau augmente le courant mesuré. Comme $R_e$ est inversement proportionnelle à $\sigma$, **on dispose d’un signal d’amplitude proportionnelle à la conductivité**. La difficulté restante est de mesurer ce courant sans cesser d’imposer une tension presque nulle au secondaire.

### V – Étude du convertisseur courant-tension

### Q25
> [!INDICATION]
> Déterminer le potentiel des deux extrémités de $R_M$. Avant d’appliquer la loi d’Ohm, préciser dans quel sens est compté le courant.

#### Solution

L’entrée $+$ est à la masse. En régime linéaire, le nœud de l’entrée $-$ est donc également à zéro volt. C’est une **masse virtuelle** : elle a le potentiel de la masse mais n’y est pas reliée par un fil.

Appelons $i_{\rm ent}$ le courant venant de la bobine et entrant dans le nœud inverseur. Comme aucun courant ne pénètre dans l’entrée de l’ALI, $i_{\rm ent}$ traverse entièrement la résistance $R_M$ du nœud vers la sortie. La chute de tension dans ce sens vaut $0-v_m$. Par conséquent,

$$\boxed{v_m=-R_M i_{\rm ent}}.$$

Sur le fil supérieur de la figure 8, la flèche de $i_{4,\lim}$ pointe du convertisseur vers le bobinage. On a donc $i_{\rm ent}=-i_{4,\lim}$. Avec le sens choisi par l’énoncé,

$$\boxed{v_m=R_M i_{4,\lim}}.$$

**L’amplitude de la tension est $R_M$ fois l’amplitude du courant.**

### Q26
> [!INDICATION]
> Pour trouver la résistance d’entrée du montage complet, calculer la tension entre le fil de signal et le fil de retour ; ne pas utiliser l’impédance de l’entrée isolée de l’ALI.

#### Solution

Le dispositif vu par la bobine présente une borne à la masse réelle et une borne à la masse virtuelle. Sa tension d’entrée $u_4$ est nulle, même si le courant imposé n’est pas nul. Le rapport tension/courant vaut donc

$$\boxed{R_{\text{entrée}}=0}.$$

Du point de vue du secondaire, on a réalisé précisément la condition $R_m\to0$ étudiée en Q24. Pourtant, la tension **de sortie** peut être non nulle et on peut adapter sa valeur mesurable en choisissant $R_M$, sous réserve de rester hors saturation.

> [!PIEGE]
> $R_m$ désigne la charge remplacée ; $R_M$ désigne la résistance de contre-réaction. Cette dernière est parcourue par le courant de la bobine, mais elle ne la charge pas : la tension aux bornes du secondaire reste nulle.

### Q27
> [!INDICATION]
> Isoler le bobinage secondaire avec ses deux bornes. Puis suivre le trajet du courant dans le montage actif, sans le faire passer dans une entrée de l’ALI.

#### Solution

Un courant qui entre dans le secondaire par une borne doit ressortir par l’autre. Sur la figure 8, $i_{4,\lim}$ entre dans la bobine par le fil supérieur et $i_m$ en sort par le fil inférieur vers la masse. Les deux flèches suivent la circulation dans la maille. En reprenant Q24, on obtient

$$\boxed{i_m=i_{4,\lim}=-\frac{u_1}{N_1N_4R_e}}.$$

Le courant ionique dans la boucle d’eau induit ce courant dans le secondaire. Du côté du convertisseur, son trajet se ferme par **l’étage de sortie de l’ALI, la résistance de contre-réaction et le commun de l’alimentation**. Cette alimentation peut fournir ou absorber le courant. Le fait que le courant de l’entrée non inverseuse soit nul n’impose nullement un courant nul dans le fil de masse.

### VI – Étalonnage du capteur

### Q28
> [!INDICATION]
> Pour chaque solide, écrire la dissolution puis le produit de solubilité. Compter les ions libérés à l’aide des coefficients stœchiométriques, pas de leur charge.

> [!INDICATION]
> La loi de Kohlrausch utilise ici des concentrations par mètre cube. Une fois les deux rapports d’étalonnage calculés, convertir la borne marine dans la même unité de conductivité.

#### Solution

Une mole de $\mathrm{CaSO_4}$ libère une mole de $\mathrm{Ca^{2+}}$ et une mole de $\mathrm{SO_4^{2-}}$. Une mole de $\mathrm{KMnO_4}$ libère également une mole de chacun de ses deux ions.

Dans le modèle où les activités sont assimilées à $s/c^\circ$, le produit de solubilité vaut donc $(s/c^\circ)^2$ dans les deux cas. Avec $c^\circ=1\ \mathrm{mol\,L^{-1}}$ :

$$\begin{aligned}
s_1&\simeq4{,}90\times10^{-3}\ \mathrm{mol\,L^{-1}},\\
s_2&\simeq0{,}480\ \mathrm{mol\,L^{-1}}.
\end{aligned}$$

À 25 °C et à pH neutre, $\mathrm{H_3O^+}$ et $\mathrm{OH^-}$ sont présents chacun à $10^{-4}\ \mathrm{mol\,m^{-3}}$. Leur contribution totale vaut environ $5{,}5\times10^{-6}\ \mathrm{S\,m^{-1}}$ ; elle est négligeable même pour le premier étalon.

Avec les conductivités molaires fournies, la loi de Kohlrausch donne, en unités SI :

$$\begin{aligned}
\sigma_1&\simeq (11{,}9+16{,}0)\times10^{-3}\times4{,}90\\
&\simeq0{,}137\ \mathrm{S\,m^{-1}},\\
\sigma_2&\simeq (7{,}35+6{,}13)\times10^{-3}\times479{,}6\\
&\simeq6{,}46\ \mathrm{S\,m^{-1}}.
\end{aligned}$$

Les rapports $\sigma_1/V_{m1}$ et $\sigma_2/V_{m2}$ sont respectivement voisins de 1,52 et 1,51 en $\mathrm{S\,m^{-1}\,V^{-1}}$. Compte tenu de la précision des tensions, ils sont compatibles :

$$\boxed{k_{\rm cell}\simeq 1{,}5\ \mathrm{S\,m^{-1}\,V^{-1}}}.$$

Comme $1\ \mathrm{S\,m^{-1}}=10\ \mathrm{mS\,cm^{-1}}$, le second étalon atteint environ $64{,}6\ \mathrm{mS\,cm^{-1}}$. La borne marine de $75\ \mathrm{mS\,cm^{-1}}$ donnerait une sortie d’environ **5 V**. Le choix des étalons est donc pertinent, sans valider expérimentalement toute la gamme jusqu’à cette borne. Le calcul est celui du modèle du sujet ; assimiler activités et concentrations est moins précis pour le second étalon, assez concentré.

## Partie C — Alimentation électrique des sondes

Deux comptages dominent cette partie : le nombre d’atomes par maille pour obtenir une masse volumique, puis le nombre d’électrons échangés par atome de lithium pour obtenir une autonomie. Il est utile de conserver la même normalisation de la réaction de pile de Q37 à Q42.

### I – Le lithium et ses propriétés

### Q29
> [!INDICATION]
> Dans l’écriture d’un nucléide, quel nombre caractérise l’élément chimique lui-même ?

#### Solution

Le numéro atomique $Z$, nombre de protons, définit l’élément. Des isotopes ont **le même $Z$ mais des nombres de masse $A$ différents** : la différence porte sur le nombre de neutrons. Changer le nombre d’électrons d’un atome ferait un ion, pas un autre isotope.

### Q30
> [!INDICATION]
> Le nombre de masse compte tous les nucléons et pas seulement les neutrons.

#### Solution

Dans ${}^{7}_{3}\mathrm{Li}$, l’indice 3 est le nombre de protons et l’exposant 7 le nombre total de nucléons. Il reste donc $7-3=4$ neutrons. Le noyau contient **3 protons et 4 neutrons** ; les électrons de l’atome n’en font pas partie.

### Q31
> [!INDICATION]
> La masse molaire naturelle est une moyenne pondérée. Calculer d’abord l’abondance de l’isotope minoritaire.

#### Solution

Il n’y a que deux isotopes : l’abondance minoritaire est $1-0{,}925=0{,}075$. Avec la masse molaire approchée des nucléons, un isotope de nombre de masse $A$ a une masse molaire proche de $A\ \mathrm{g\,mol^{-1}}$. En exprimant les masses molaires dans cette unité,

$$6{,}93\simeq0{,}925\times7+0{,}075 A.$$

On trouve $A\simeq6{,}07$. Le nombre de masse, qui compte des nucléons, est nécessairement entier : **le second isotope est ${}^{6}_{3}\mathrm{Li}$**. L’écart à 6 vient des approximations de masse et des arrondis ; il ne faut pas conserver un nombre de masse décimal.

### Q32
> [!INDICATION]
> Placer les trois électrons à l’état fondamental. Utiliser ensuite la couche la plus externe pour le classement et pour le symbole de Lewis.

#### Solution

Deux électrons remplissent la sous-couche $1s$ ; le troisième occupe $2s$. La configuration est donc $1s^2\,2s^1$. La couche externe a le numéro 2 et contient un seul électron $s$.

Il s’agit d’un élément de la **deuxième période, du premier groupe et du bloc $s$**. Le lithium appartient à la famille des **métaux alcalins**. Le schéma de Lewis ne montre que l’électron externe : $\boxed{\mathrm{Li}\boldsymbol{\cdot}}$.

### Q33
> [!INDICATION]
> Demander, pour chaque type de site, combien de mailles voisines se partagent l’atome.

#### Solution

Dans une maille cubique centrée, un atome occupe chacun des huit sommets. Huit cubes se rencontrant en un sommet, ces huit atomes ne comptent ensemble que pour un atome par maille. L’atome du centre, lui, n’est partagé avec aucune autre maille.

$$\boxed{N_{\rm maille}=8\times\frac18+1=2}.$$

### Q34
> [!INDICATION]
> Former le rapport « masse d’une maille / volume d’une maille ». Convertir le paramètre de maille avant de prendre le cube.

#### Solution

La masse d’un atome vaut $M_{\rm Li}/N_A$ ; il y en a deux par maille. Le paramètre $a$ est l’arête du cube, et non le rayon d’un atome. Le volume est donc $a^3$.

$$\rho_{\rm Li}=\frac{2M_{\rm Li}}{N_A a^3}.$$

Avec $a=3{,}51\times10^{-10}\ \mathrm m$, le volume est $4{,}32\times10^{-29}\ \mathrm{m^3}$. La masse de la maille est d’environ $2{,}30\times10^{-26}\ \mathrm{kg}$. Finalement,

$$\boxed{\rho_{\rm Li}\simeq532\ \mathrm{kg\,m^{-3}}}.$$

C’est environ la moitié de la masse volumique de l’eau. La faible masse volumique d’un métal ne dit toutefois rien de sa compatibilité chimique avec l’eau.

### II – La pile au lithium-chlorure de thionyle

### Q35
> [!INDICATION]
> L’électrolyte doit être compatible non seulement avec l’ion lithium, mais aussi avec l’électrode de lithium métallique.

#### Solution

Une solution aqueuse peut contenir des ions lithium. Ce n’est pas là le problème : c’est le contact de **l’eau avec le métal** qui est incompatible avec la pile. Le lithium, très réducteur, s’oxyde en réduisant l’eau :

$$2\mathrm{Li(s)}+2\mathrm{H_2O(l)}\longrightarrow 2\mathrm{Li^+(aq)}+2\mathrm{OH^-(aq)}+\mathrm{H_2(g)}.$$

Cette réaction parasite consommerait le lithium et dégagerait du dihydrogène sans faire passer les électrons par l’appareil à alimenter. **Il faut un milieu non aqueux.**

### Q36
> [!INDICATION]
> Une liaison polaire ne suffit pas à prouver qu’une molécule est polaire. Déterminer la géométrie autour de S avant de sommer les effets des liaisons.

#### Solution

Le soufre porte une liaison double avec O, deux liaisons simples avec Cl et un doublet non liant. La liaison double compte comme une seule direction de liaison. Il y a donc quatre domaines électroniques autour de S, dont trois seulement conduisent à des atomes voisins. La molécule a une **géométrie pyramidale**, et non plane et symétrique.

O et Cl attirent les électrons de liaison plus fortement que S. Dans cette géométrie, les dipôles des liaisons ne se compensent pas : **la molécule est polaire**. Un ion $\mathrm{Li^+}$ peut être stabilisé par des molécules de solvant présentant vers lui leur région partiellement négative, notamment du côté de l’oxygène. Cela favorise sa solvatation, sans permettre à soi seul de calculer une solubilité.

### Q37
> [!INDICATION]
> La demi-équation fournie consomme des électrons. Écrire celle qui les fournit, puis faire disparaître les espèces intermédiaires.

#### Solution

À l’électrode métallique, chaque atome de lithium fournit un électron selon

$$\mathrm{Li(s)}\longrightarrow\mathrm{Li^+}+e^-.$$

On multiplie cette oxydation par quatre pour compenser les quatre électrons consommés à l’autre électrode. Les quatre ions lithium produits sont eux aussi consommés dans la demi-équation donnée. Le bilan de décharge est

$$\boxed{4\mathrm{Li(s)}+2\mathrm{SOCl_2(l)}\longrightarrow\mathrm{S(s)}+\mathrm{SO_2(g)}+4\mathrm{LiCl(s)}}.$$

L’oxydation se déroule par définition à **l’anode**. Ici, dans une pile qui débite, c’est le pôle négatif ; l’électrode au carbone poreux est le siège de la réduction.

### Q38
> [!INDICATION]
> Revenir à la définition de la formation standard d’une espèce à partir des corps simples de référence.

#### Solution

À 25 °C, le lithium solide et le soufre solide considérés dans la table sont les formes de référence de leurs éléments. La réaction de formation d’un tel corps simple à partir de lui-même ne change pas l’état du système. **Les deux $\Delta_fH^\circ$ demandés valent donc zéro.**

> [!PIEGE]
> Ce sont des enthalpies **de formation** qui sont nulles par convention. Les entropies molaires standard de Li(s) et S(s) à 25 °C ne le sont pas ; il faut les conserver en Q39.

### Q39
> [!INDICATION]
> Préparer deux sommes « produits moins réactifs » avec les mêmes coefficients stœchiométriques. Contrôler les unités avant de les combiner.

#### Solution

On raisonne **pour une mole d’avancement de l’équation de Q37**, c’est-à-dire pour quatre moles de lithium consommées. La loi de Hess donne

$$\begin{aligned}
\Delta_rH^\circ
&=\Delta_fH^\circ(\mathrm{SO_2})+4\Delta_fH^\circ(\mathrm{LiCl})-2\Delta_fH^\circ(\mathrm{SOCl_2})\\
&=-1\,441{,}2\ \mathrm{kJ\,mol^{-1}}.
\end{aligned}$$

Pour l’entropie, même les corps simples apportent une contribution. Avec les valeurs de la table en $\mathrm{J\,mol^{-1}\,K^{-1}}$ :

$$\begin{aligned}
\Delta_r S^\circ
&=[32{,}1+248{,}2+4(59{,}31)]-[4(29{,}1)+2(221{,}8)]\\
&=-42{,}46\ \mathrm{J\,mol^{-1}\,K^{-1}}.
\end{aligned}$$

Le terme $T\Delta_rS^\circ$ est donc négatif et vaut environ $-12{,}66\ \mathrm{kJ\,mol^{-1}}$. À $298{,}15\ \mathrm K$, la combinaison $\Delta_rH^\circ-T\Delta_rS^\circ$ donne

$$\boxed{\Delta_rG^\circ\simeq-1\,428{,}5\ \mathrm{kJ\,mol^{-1}}}.$$

Le signe négatif est cohérent avec une réaction de décharge pouvant fournir du travail électrique dans les conditions standard.

### Q40
> [!INDICATION]
> Relier l’énergie disponible par mole d’avancement à la charge transportée pour ce même avancement.

#### Solution

Lors d’un fonctionnement réversible, le travail électrique maximal **fourni** par la pile pour une mole d’avancement en conditions standard est $-\Delta_rG^\circ$. Avec la réaction écrite, la charge correspondante est $4F$. Le travail électrique fourni est donc aussi $4Fe^\circ$.

$$\boxed{e^\circ=-\frac{\Delta_rG^\circ}{4F}\simeq3{,}70\ \mathrm V}.$$

Pour cette division, l’enthalpie libre doit être exprimée en **joules** par mole ; le rapport d’un joule à un coulomb est un volt.

### Q41
> [!INDICATION]
> Écrire la f.é.m. comme fonction affine de la température dans l’approximation d’Ellingham. La pente, et non la valeur à 25 °C, détermine la variation.

#### Solution

Sur la plage considérée, on garde $\Delta_rH^\circ$ et $\Delta_rS^\circ$ constants. La relation de Q40 devient

$$e^\circ(T)=\frac{-\Delta_rH^\circ+T\Delta_rS^\circ}{4F}.$$

La pente vaut $\Delta_rS^\circ/(4F)\simeq-1{,}10\times10^{-4}\ \mathrm{V\,K^{-1}}$. Un écart de température de 30 °C est un écart de 30 K. Pour un réchauffement,

$$\boxed{\Delta e^\circ\simeq-3{,}3\times10^{-3}\ \mathrm V}.$$

Pour un refroidissement, le signe change. La variation relative en valeur absolue est d’environ $9\times10^{-4}$, donc inférieure à 0,1 %. Cela concerne la **f.é.m. standard**, pas nécessairement toutes les performances d’une pile réelle, dont la cinétique peut aussi dépendre de la température.

### Q42
> [!INDICATION]
> Procéder dans l’ordre : nombre de cycles, énergie totale, charge électrique, quantité de lithium.

> [!INDICATION]
> Combien d’électrons un atome de lithium fournit-il, indépendamment de l’écriture de la réaction globale ?

#### Solution

Cinq ans représentent environ $5\times365$ jours. Pour un cycle de dix jours, l’énergie à fournir est

$$E_{\rm tot}=\frac{5\times365}{10}E_{\rm SOLO}\simeq4{,}91\times10^6\ \mathrm J.$$

Arrondir par excès à 183 cycles complets ne change pas sensiblement l’estimation. À défaut d’autres activités ou pression de gaz spécifiées, prenons la tension réversible égale à $e^\circ$ à 25 °C. La relation $E_{\rm tot}=e^\circ Q$ donne une charge d’environ $1{,}33\times10^6\ \mathrm C$.

Une mole de lithium fournit **une** mole d’électrons, donc une charge $F$. Il faut environ $13{,}7\ \mathrm{mol}$ de lithium. D’où

$$\boxed{m_{\rm Li,min}=\frac{E_{\rm tot}M_{\rm Li}}{e^\circ F}\simeq95\ \mathrm g}.$$

La masse active est remarquablement faible pour cette durée. La valeur est idéale : en pratique il faut une marge de capacité et tenir compte de la tension en charge. En outre, la masse du lithium ne comprend ni l’autre réactif ni les parties inactives de la pile.

> [!PIEGE]
> Le facteur 4 dans $4Fe^\circ$ concerne une mole **d’avancement**, laquelle consomme quatre moles de lithium. Il ne faut pas attribuer une charge $4F$ à une seule mole de métal.

## Partie D — Localisation par le système Argos

Trois vitesses interviennent : la vitesse orbitale du satellite, la vitesse d’entraînement du flotteur et la vitesse à laquelle varie leur distance. **Seule la troisième** commande directement le décalage de fréquence.

### I – Constellation Kinéis

### Q43
> [!INDICATION]
> Pour une Terre sphérique, utiliser la distance au centre et projeter la deuxième loi de Newton sur la normale au cercle.

#### Solution

La gravitation extérieure d’une Terre à répartition sphérique de masse est celle d’une masse $M_T$ placée en son centre. En notant $r=R_T+h_s$ et $\vec e_r$ le vecteur unitaire radial sortant,

$$\boxed{\vec F_{T\to s}=-\frac{GM_Tm_s}{r^2}\vec e_r}.$$

Il n’y a pas de force tangentielle : le mouvement circulaire est uniforme. L’accélération est dirigée vers le centre, de norme $v_s^2/r$. La masse du satellite se simplifie dans l’équation $m_sv_s^2/r=GM_Tm_s/r^2$. On trouve

$$\boxed{v_s=\sqrt{\frac{GM_T}{r}}\simeq7{,}53\times10^3\ \mathrm{m\,s^{-1}}}.$$

Il faut prendre $r=7{,}021\times10^6\ \mathrm m$ : l’altitude de 650 km n’est pas le rayon de l’orbite.

### Q44
> [!INDICATION]
> Pour un point pratiquement fixe à la surface terrestre, dans quelle région du globe la rotation engendre-t-elle la plus grande vitesse géocentrique ?

#### Solution

À la latitude $\lambda$, le cercle décrit par la rotation terrestre a pour rayon $R_T\cos\lambda$. La vitesse d’entraînement est maximale à l’équateur :

$$v_{\rm entr,max}=\frac{2\pi R_T}{T_T}\simeq465\ \mathrm{m\,s^{-1}}.$$

Même ce maximum ne représente qu’environ 6 % de la vitesse orbitale. La dérive du flotteur par rapport à l’eau ou son transport par les courants océaniques ne lui confèrent pas une vitesse comparable aux kilomètres par seconde du satellite. **Négliger son déplacement sur la durée du survol est donc une première approximation cohérente.** Si l’on néglige d’emblée la rotation comme dans le modèle simplifié, il ne reste que la dérive lente.

### II – Survol d’un flotteur par un satellite

### Q45
> [!INDICATION]
> Joindre le centre de la Terre à F et à S lorsque le satellite est à l’horizon. Localiser l’angle droit.

> [!INDICATION]
> L’instant initial est l’apparition à l’horizon, et non le passage à la verticale. Quelle fraction de l’arc visible est parcourue avant la verticale ?

#### Solution

Soit O le centre de la Terre. À l’horizon, $\mathrm{FS}$ est tangente à la surface en F, donc perpendiculaire à $\mathrm{OF}$. La vitesse du satellite est perpendiculaire à $\mathrm{OS}$. L’angle aigu entre vitesse et horizon est donc aussi l’angle entre les deux rayons. Dans le triangle rectangle OFS, son cosinus vaut $R_T/(R_T+h_s)$.

La vitesse angulaire est la vitesse linéaire divisée par le rayon orbital. De l’apparition à la disparition, le satellite balaie deux fois $\theta_h$ ; la durée est l’angle balayé divisé par la vitesse angulaire. Enfin, le script fournit deux coordonnées cartésiennes pour chaque point : il suffit d’appliquer la distance euclidienne, élément par élément. Avec les noms déjà définis dans le script :

```python
theta_h = np.arccos(RT / (RT + hs))       # ligne 11
omega = vs / (RT + hs)                    # ligne 12
T = 2 * theta_h / omega                   # ligne 13

# Ligne 23, une fois x_sat et y_sat construits :
distances = np.hypot(x_sat - x0, y_sat - y0)
```

Numériquement, $\theta_h\simeq0{,}434\ \mathrm{rad}$ et $\omega\simeq1{,}07\times10^{-3}\ \mathrm{rad\,s^{-1}}$. La **fenêtre géométrique de communication** vaut environ $\boxed{809\ \mathrm s}$, soit 13,5 min. Le milieu de cette fenêtre correspond au passage à la verticale dans ce modèle.

### Q46
> [!INDICATION]
> Que devient la distance à l’approche, au point le plus proche et après le passage ? Pour vérifier les valeurs extrêmes, projeter la vitesse sur la ligne de visée.

#### Solution

Le script ne dérive pas l’abscisse du satellite : il dérive **sa distance au flotteur**. Cette distance décroît dans la première moitié du survol, passe par un minimum égal à l’altitude, puis augmente. La vitesse radiale est donc négative, puis nulle à $T/2\simeq404\ \mathrm s$, puis positive.

Pour retrouver par le calcul les valeurs du tracé, posons $\theta(t)=\theta_h-\omega t$. Dans le triangle OFS, la loi des cosinus donne

$$d^2=r^2+R_T^2-2rR_T\cos\theta.$$

En dérivant, puisque $\dot\theta=-\omega$, on trouve

$$v_r=\dot d=-\frac{rR_T\omega\sin\theta}{d}.$$

À l’horizon, le triangle rectangle donne $d=r\sin\theta_h$. Les valeurs aux deux extrémités sont donc $-\omega R_T$ et $+\omega R_T$, soit environ **$-6{,}83$ et $+6{,}83\ \mathrm{km\,s^{-1}}$**. On retrouve les valeurs lues aux deux bords de la figure 12, dont l’axe des temps s’arrête vers 810 s et dont la courbe s’annule vers 400 s. La distance est symétrique autour de l’instant médian, sa dérivée est antisymétrique. La valeur nulle au milieu ne signifie pas que le satellite s’arrête : à cet instant, son déplacement est perpendiculaire à la ligne de visée.

> [!METHODE]
> Dans le script, `np.diff(distances)` fournit une variation entre deux instants. Diviser par `np.diff(t)` donne la vitesse moyenne sur cet intervalle ; `tder` la place au temps milieu.

### III – Communication et localisation du flotteur

### Q47
> [!INDICATION]
> L’antenne ne mesure pas le champ en un point d’abscisse constante. Substituer sa trajectoire dans la phase et identifier le coefficient de $t$.

#### Solution

Dans l’expression de l’onde progressive, remplaçons $x$ par $d_0+v_k t$. La partie de la phase dépendant du temps se factorise :

$$\vec E_r(t)=E_0\cos\left[\omega_c\left(1-\frac{v_k}{c}\right)t+\varphi-\frac{\omega_c d_0}{c}\right]\vec u.$$

La distance initiale ne contribue qu’à la phase constante. La pulsation reçue est

$$\boxed{\omega_c'=\omega_c(1-v_k/c)}.$$

Il s’agit de **l’effet Doppler** dans le modèle cinématique du sujet. Un satellite qui s’éloigne rencontre les fronts d’onde à un rythme plus faible que la fréquence émise. Pour une distance variable $d(t)$, on peut plus généralement dériver la phase $\omega_c(t-d(t)/c)+\varphi$ : c’est bien $\dot d(t)$ qui intervient dans la fréquence instantanée.

### Q48
> [!INDICATION]
> Relier le signe du décalage de fréquence au signe de la dérivée de distance. Une fréquence de référence choisie pour l’axe vertical est-elle nécessairement la porteuse émise ?

> [!INDICATION]
> Distinguer ce que donnerait la lecture d’un passage au plus près et ce qu’il faudrait connaître en plus pour en déduire une position géographique.

#### Solution

Notons $f_c$ la porteuse émise, supposée stable. La loi de Q47 s’applique avec la projection radiale de la vitesse. Elle permet d’interpréter l’enregistrement de deux façons complémentaires :

- **Sens du mouvement.** Si $f>f_c$, la distance diminue : le satellite s’approche. Si $f<f_c$, il s’éloigne. Entre ces phases, le passage à $f=f_c$ repère le minimum de distance. Cela n’exige pas que le satellite passe exactement à la verticale.
- **Valeur de la vitesse radiale.** On peut convertir chaque fréquence mesurée par $v_r=c(f_c-f)/f_c$. Si la référence $f_a=401{,}650\ \mathrm{MHz}$ est la porteuse, la conversion de l’ordonnée du graphique est

$$\boxed{\frac{v_r}{\mathrm{km\,s^{-1}}}\simeq-0{,}746\,\frac{f-f_a}{\mathrm{kHz}}}.$$

Si $f_a$ n’est qu’un décalage d’affichage, il faut repérer ou estimer $f_c$ avant de prendre le zéro des vitesses. Par exemple, dans un passage symétrique avec deux mesures à des instants symétriques, les contributions Doppler s’opposent : la moyenne des fréquences redonne la porteuse.

**Lecture de la figure 15.** La courbe est presque antisymétrique autour de son passage par zéro, ce qui justifie de prendre $f_c\simeq f_a$. Le satellite **passe au plus près vers $t_*=1\,465\ \mathrm s$**.

On lit un décalage de $+6{,}1\ \mathrm{kHz}$ vers 1 190 s et de $-6{,}1\ \mathrm{kHz}$ vers 1 740 s. La vitesse radiale passe donc d’environ $-4{,}6$ à $+4{,}6\ \mathrm{km\,s^{-1}}$.

**Le survol est-il vertical ?** Les quelque 550 s enregistrées peuvent ne couvrir qu’une partie du survol. Pour éviter de confondre les extrémités du tracé avec les passages à l’horizon, utilisons la pente au voisinage de $t_*$. On lit environ $+1{,}5\ \mathrm{kHz}$ à $t_*-50\ \mathrm s$ et $-1{,}5\ \mathrm{kHz}$ à $t_*+50\ \mathrm s$. On en déduit

$$\begin{aligned}
\dot f(t_*)&\simeq\frac{-3{,}0\times10^3\ \mathrm{Hz}}{100\ \mathrm s}=-30\ \mathrm{Hz\,s^{-1}},\\
\dot v_r(t_*)&\simeq-\frac{c}{f_a}\dot f(t_*)\simeq22\ \mathrm{m\,s^{-2}}.
\end{aligned}$$

Reprenons l’orbite circulaire de Q45, avec F fixe, en permettant au flotteur d’être hors du plan orbital. Soit P la projection orthogonale de F sur ce plan et $b=\mathrm{OP}$. Le produit scalaire $\overrightarrow{OF}\cdot\overrightarrow{OS}$ vaut $\overrightarrow{OP}\cdot\overrightarrow{OS}$ car $\overrightarrow{PF}$ est perpendiculaire au plan. Il est maximal lorsque S est au plus près de F, donc lorsque les rayons OP et OS sont de même sens.

L’angle balayé depuis cet instant vaut $\omega(t-t_*)$ en valeur algébrique. La formule de Q46 se généralise en écrivant $d^2=\|\overrightarrow{OS}-\overrightarrow{OF}\|^2$. On obtient successivement

$$\begin{aligned}
d^2&=r^2+R_T^2-2rb\cos\big(\omega(t-t_*)\big),\\
d\,v_r&=rb\omega\sin\big(\omega(t-t_*)\big),\\
v_r^2+d\,\dot v_r&=rb\omega^2\cos\big(\omega(t-t_*)\big).
\end{aligned}$$

À $t_*$, la vitesse radiale est nulle et le cosinus vaut 1. La dernière égalité donne $d_*\dot v_r(t_*)=rb\omega^2$, où $d_*$ est la distance minimale. En éliminant $rb$ grâce à la première égalité, il reste

$$d_*^2+\frac{2\dot v_r(t_*)}{\omega^2}d_*-(r^2+R_T^2)=0.$$

La racine positive donne **$d_*\simeq2\,200\ \mathrm{km}$**. Un passage à la verticale donnerait seulement $h_s=650\ \mathrm{km}$. **Le satellite ne passe donc pas à la verticale du flotteur.**

**Lien avec la localisation.** La position du satellite à $t_*$ donne la direction et le sens de $\overrightarrow{OP}$. La relation $b=d_*\dot v_r(t_*)/(r\omega^2)$ fixe alors P. La perpendiculaire au plan orbital en P coupe la surface terrestre en deux points symétriques. Dans ce modèle sans rotation, ils donnent la même courbe Doppler. Un autre survol dans un plan différent peut lever cette ambiguïté.

## Bilan

- **Choisir la bonne grandeur mécanique.** Pour le flotteur, c’est le volume *immergé* qui fixe la poussée ; pour le vérin, c’est le volume *refoulé sous pression* qui fixe le travail.
- **Conserver les orientations en électricité.** Une mutuelle concerne un flux enlacé, le rapport de spires concerne des tensions homologues, et le signe d’une transimpédance dépend du sens de référence du courant. Un contrôle utile est que la charge passive ramenée au primaire garde une conductance positive.
- **Normaliser les bilans chimiques.** Les coefficients de dissolution fixent les concentrations ioniques ; les coefficients de la réaction de pile fixent à la fois $\Delta_rG^\circ$ et la charge transférée. Conserver une seule base de calcul évite les erreurs de facteur quatre.
- **Relier un modèle à une mesure.** Une orbite donne une distance en fonction du temps ; le Doppler en mesure indirectement la dérivée. L’instant du passage au plus près, la verticalité du survol et la position géographique sont trois informations distinctes.
