# Bac technologique STI2D — 2023-EE - Avion électrique à décollage et atterrissage vertical 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2edf4a378ebfc9501b0bfa6315a07e1a770f3626#diff-b88e5ecd270ba783bb41ae53b129bb6c7cc9e8f1eb28ed4f04984080d6f54a8a) |

## Présentation du sujet

Cet oral de contrôle de STI2D, spécialité Énergies et environnement (2023-22-EE), étudie l’avion électrique à décollage et atterrissage vertical e-hang 216 lors d’une mission de secours. Les questions 1 à 5 portent sur le développement durable, la sustentation, le dimensionnement des moteurs et la transmission vidéo. Les questions 6 à 10 exploitent une simulation pour déterminer l’autonomie du retour avec une personne secourue à bord.

## Partie relative aux enseignements communs

### Q1

#### Solution

| Pilier | Avantages annoncés dans le dossier de présentation |
| --- | --- |
| Environnemental | Réduction des nuisances sonores grâce aux moteurs électriques et aux hélices de petites dimensions. Réduction des émissions de gaz à effet de serre. |
| Social | Amélioration de la sécurité des passagers grâce aux couples de moteurs coaxiaux commandés indépendamment et à la gestion autonome du vol. |
| Économique | Réduction des coûts d’exploitation liée à l’alimentation électrique et à la baisse de la consommation d’énergie. Réduction des coûts de production et de maintenance. |

La diminution du bruit améliore aussi le cadre de vie des riverains.

### Q2

#### Solution

En vol stationnaire, la force de sustentation totale exercée par les hélices est verticale vers le haut et équilibre le poids (DTR1). Avec la masse du véhicule et la charge maximale du DTR2, la masse totale est de 480 kg.

$$T = (m_{\text{véhicule}} + m_{\text{charge max}})g$$

$$T = (260 + 220)\times 9{,}81\,\mathrm{N}$$

$$\boxed{T \approx 4{,}71\,\mathrm{kN}}$$

### Q3

#### Solution

L’extrémité des pales décrit un cercle de diamètre $D = 1{,}6\,\mathrm{m}$ (DTR2). La surface balayée par une hélice est l’aire du disque correspondant.

$$S = \frac{\pi D^2}{4}$$

$$\boxed{S \approx 2{,}01\,\mathrm{m^2}}$$

### Q4

#### Solution

Dans chaque couple coaxial, le moteur resté en service fournit la poussée du couple (DTR3). Les huit moteurs actifs se partagent la sustentation imposée de $4\,800\,\mathrm N$, soit $600\,\mathrm N$ par moteur dans le modèle. La puissance induite par moteur se calcule avec la masse volumique et la surface fixées par l’énoncé.

$$P = \sqrt{\frac{(T/N)^3}{2\rho S}}$$

$$P = \sqrt{\frac{600^3}{2\times 1{,}225\times 2}}\,\mathrm{W}$$

$$\boxed{P \approx 6{,}64\,\mathrm{kW}}$$

Chaque moteur peut fournir 19 kW d’après le DTR2. **Les moteurs choisis satisfont donc le critère de puissance en vol stationnaire dans le scénario étudié.**

### Q5

#### Solution

L’exigence 3.1.3 « Débit » de la figure 6 (DTR5) fixe le débit de transmission vidéo à **38 Mbit/s**. D’après le DTR4, le débit moyen de la 4G ordinaire est de 25 Mbit/s, ce qui est insuffisant. **La 4G LTE Advanced convient sur le critère du débit moyen**, avec 75 Mbit/s, si ce réseau est disponible.

## Partie relative à l'enseignement spécifique

### Q6

#### Solution

Le **bloc A** transforme le diamètre de l’hélice en surface balayée. On exprime $D$ en mètres pour obtenir $S$ en mètres carrés. Le signal de diamètre indiqué en millimètres sur la figure 7 (DTR6) doit donc être converti.

$$S = \frac{\pi D^2}{4}$$

Le **bloc B** convertit la vitesse de rotation $N$ en tours par minute en vitesse angulaire $\omega$ en radians par seconde.

$$\omega = \frac{2\pi N}{60}$$

Le **bloc C** reçoit la puissance mécanique $P$ et la vitesse angulaire $\omega$ pour en déduire le couple $C$ en newtons-mètres.

$$C = \frac{P}{\omega}$$

### Q7

#### Solution

Dans la figure 8 (DTR8), les plateaux du cas 2 donnent les puissances suivantes pour un moteur.

| Case du tableau 3 | Grandeur | Lecture graphique |
| --- | --- | --- |
| **1** | Puissance mécanique en sortie du moteur, courbe bleue à ronds | **Environ 6 850 W** |
| **2** | Puissance en sortie de la batterie pour alimenter un moteur, courbe rouge à losanges | **Environ 8 250 W** |

Le rendement de la chaîne de puissance est le quotient de la puissance délivrée par le moteur par celle fournie par la batterie pour ce moteur.

$$\eta_2 = \frac{P_{\mathrm{moteur},2}}{P_{\mathrm{batterie},2}}$$

$$\eta_2 \approx \frac{6\,850}{8\,250}$$

La **case 3** vaut donc **environ 0,83, soit 83 %**.

### Q8

#### Solution

La batterie chargée à 100 % contient **14,4 kWh** (case **4**). Après une consommation de 20 % à l’aller, il reste 80 % de cette énergie.

$$E_{80} = 0{,}80\,E_{100}$$

$$\boxed{E_{80} = 11{,}52\,\mathrm{kWh}}$$

La **case 5** vaut **11,52 kWh**. Les cases 4 et 5 sont communes aux deux cas du tableau 4 (DTR9).

### Q9

#### Solution

Pour les huit moteurs en fonctionnement au retour, la puissance totale en sortie de batterie vaut

$$P_{\mathrm{batterie\ totale}} = N\,P_{\mathrm{batterie},2}$$

$$P_{\mathrm{batterie\ totale}} \approx 8\times 8\,250\,\mathrm W$$

La **case 6** vaut donc **environ 66 000 W**, soit 66 kW. À cette puissance constante, la durée de vol restante est

$$t_{\mathrm{retour}} = \frac{E_{80}}{P_{\mathrm{batterie\ totale}}}$$

$$t_{\mathrm{retour}} \approx \frac{11{,}52}{66}\,\mathrm h$$

$$t_{\mathrm{retour}} \approx 10{,}47\,\mathrm{min}$$

La **case 7** donne **`00:10`** au format hh:mm, après arrondi à la minute la plus proche.

### Q10

#### Solution

Avec la même énergie restante, la puissance demandée augmente lorsque la personne secourue monte à bord. L’autonomie au retour passe d’environ 15 min avec le pilote seul à environ 10 min et demie avec la personne supplémentaire. **L’ADAV peut convenir à une intervention de proximité** si le trajet de retour, manœuvres comprises, laisse une marge par rapport à cette autonomie.

## Bilan

À charge maximale, la sustentation requise est d’environ 4,71 kN. Dans le calcul à huit moteurs, les 19 kW disponibles par moteur couvrent les 6,64 kW de puissance induite demandés. La 4G LTE Advanced satisfait l’exigence vidéo de 38 Mbit/s sur le critère du débit moyen. Dans le scénario de secours, le supplément de masse accroît la puissance nécessaire et réduit l’autonomie à énergie disponible identique.
