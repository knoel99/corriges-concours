# Bac technologique STI2D — 3 - Ombrière de parking - AC 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/df669c6cdacf9a862fa191e8d519317abfc307cf#diff-73903ec5414de100ce588b83545943b717982121a0d632ef8aa7342fd44d8bd1) |

## Présentation du sujet

Cet oral de contrôle d’ingénierie, innovation et développement durable (2024-30-AC) prévoit une heure de préparation et vingt minutes d’interrogation, dont dix minutes d’exposé. Les enseignements communs abordent la couverture du parking, l’énergie photovoltaïque, les émissions de CO₂ et l’adressage du réseau. La partie Architecture et construction vérifie la résistance d’un poteau et se termine par un bilan de l’aménagement.

## Partie relative aux enseignements communs

### Q1

#### Solution

L’ombrière **abrite les véhicules du soleil et des intempéries**. Les **panneaux photovoltaïques** convertissent l’énergie lumineuse en électricité pour le supermarché. Ils reposent sur une **charpente métallique**, qui transmet les charges aux **poteaux en béton** (DTR1).

### Q2

#### Solution

Le plan de masse (DTR2) comporte quatre rectangles de stationnement de $24{,}10\ \mathrm{m}\times 11{,}20\ \mathrm{m}$ et deux de $21{,}70\ \mathrm{m}\times 11{,}20\ \mathrm{m}$.

En notant $L$ et $\ell$ les deux longueurs et $b$ la largeur commune, la surface totale est donnée par

$$S_{\mathrm{parking}}=b(4L+2\ell)$$

$$S_{\mathrm{parking}}=11{,}20(4\times24{,}10+2\times21{,}70)\ \mathrm{m^2}$$

$$\boxed{S_{\mathrm{parking}}=1\,565{,}76\ \mathrm{m^2}}$$

Cette surface dépasse le seuil de $1\,500\ \mathrm{m^2}$ de l’article 40 reproduit dans le DTR3. Le dossier ne signale aucun des cas d’exemption prévus au II de cet article. **Le parking est concerné par l’obligation dans le cas étudié.** Les ombrières intégrant un procédé de production d’énergies renouvelables doivent couvrir au moins la moitié de la surface.

$$S_{\min}=\frac{S_{\mathrm{parking}}}{2}$$

$$\boxed{S_{\min}=782{,}88\ \mathrm{m^2}}$$

### Q3

#### Solution

La colonne « Année » du DTR4 donne l’irradiation solaire dans le plan étudié au Mans.

$$\boxed{\mathrm{IGP}=1\,358\ \mathrm{kWh\,m^{-2}}}$$

L’énergie solaire reçue en un an par la surface $S_{\mathrm{omb}}$ s’obtient en multipliant l’irradiation par cette surface.

$$E_{\mathrm{sol}}=\mathrm{IGP}\,S_{\mathrm{omb}}$$

$$E_{\mathrm{sol}}=1\,358\times1\,200\ \mathrm{kWh}$$

$$\boxed{E_{\mathrm{sol}}=1\,629\,600\ \mathrm{kWh}\ \text{en un an}}$$

### Q4

#### Solution

Le DTR1 spécifie une puissance crête de $390\ \mathrm{Wc}$ par panneau. La colonne correspondante du DTR5 donne **un rendement de 20,40 %**. Avec la surface de captage de la Q3, la production annuelle estimée vaut

$$E_{\mathrm{elec}}=\eta E_{\mathrm{sol}}$$

$$E_{\mathrm{elec}}=0{,}2040\times1\,629\,600\ \mathrm{kWh}$$

$$\boxed{E_{\mathrm{elec}}\approx332\,400\ \mathrm{kWh}\ \text{en un an}}$$

### Q5

#### Solution

Pour les $327\,000\ \mathrm{kWh}$ imposés à cette question, la masse annuelle d’émissions est le produit de l’énergie par le facteur d’émission $f$.

$$m=Ef$$

Le DTR6 donne $60\ \mathrm{g/kWh}$ pour l’électricité du réseau et $45\ \mathrm{g/kWh}$ pour l’électricité photovoltaïque. La conversion des grammes en tonnes donne

$$m_{\mathrm{reseau}}=\frac{327\,000\times60}{10^6}\ \mathrm{t}$$

$$\boxed{m_{\mathrm{reseau}}=19{,}62\ \mathrm{t}}$$

$$m_{\mathrm{solaire}}=\frac{327\,000\times45}{10^6}\ \mathrm{t}$$

$$\boxed{m_{\mathrm{solaire}}=14{,}715\ \mathrm{t}}$$

$$\Delta m=m_{\mathrm{reseau}}-m_{\mathrm{solaire}}$$

$$\boxed{\Delta m=4{,}905\ \mathrm{t}\ \text{de CO}_2\ \text{évitées par an}}$$

### Q6

#### Solution

Le DTR7 donne le réseau **192.168.200.0/24**. Le préfixe fixe 24 bits sur les 32 d’une adresse IPv4. Parmi les $2^8$ adresses possibles, 192.168.200.0 identifie le réseau et 192.168.200.255 sert à la diffusion. Il reste $2^8-2$ adresses utilisables. Le routeur côté LAN, les deux stations et la caméra du local en occupent quatre.

$$N_{\mathrm{ajout}}=(2^8-2)-4$$

$$\boxed{N_{\mathrm{ajout}}=250}$$

**L’adressage du réseau représenté permet d’ajouter les dix caméras.**

## Partie relative à l'enseignement spécifique

### Q7

#### Solution

Sur la figure 10 du DTR8, l’action en tête est dirigée vers le bas et la réaction en pied vers le haut. Les deux forces agissent dans l’axe du poteau et poussent ses extrémités vers l’intérieur. Le poteau subit une **compression axiale**.

### Q8

#### Solution

La surface de toiture reprise par le poteau est $S=26{,}16\ \mathrm{m^2}$. Pour l’action permanente, on applique la charge surfacique $g=0{,}64\ \mathrm{kN\,m^{-2}}$.

$$G=gS$$

$$\boxed{G\approx16{,}74\ \mathrm{kN}}$$

Pour l’action d’exploitation, on applique $q=1{,}50\ \mathrm{kN\,m^{-2}}$.

$$Q=qS$$

$$\boxed{Q=39{,}24\ \mathrm{kN}}$$

La combinaison pondérée prescrite par le DTR8 donne

$$F=1{,}35G+1{,}5Q$$

$$F=26{,}16(1{,}35\times0{,}64+1{,}5\times1{,}50)\ \mathrm{kN}$$

$$\boxed{F\approx81{,}46\ \mathrm{kN}}$$

### Q9

#### Solution

On prend l’effort prescrit de $81{,}50\ \mathrm{kN}$ et l’aire de la section du poteau $A_{\mathrm{p}}=70\,686\ \mathrm{mm^2}$. La valeur absolue de la contrainte de compression vaut

$$\sigma=\frac{F}{A_{\mathrm{p}}}$$

$$\sigma=\frac{81\,500}{70\,686}\ \mathrm{N\,mm^{-2}}$$

$$\boxed{\sigma\approx1{,}15\ \mathrm{MPa}}$$

Pour le béton armé C25/30, le DTR8 indique $R_{\mathrm{e}}=25\ \mathrm{MPa}$. Comme $\sigma<R_{\mathrm{e}}$, **le poteau satisfait au critère de résistance en compression** du sujet. Le coefficient de sécurité correspondant est sans unité.

$$c_{\mathrm{s}}=\frac{R_{\mathrm{e}}}{\sigma}$$

$$\boxed{c_{\mathrm{s}}\approx21{,}7}$$

### Q10

#### Solution

- **Pilier environnemental** — Les panneaux produisent de l’électricité renouvelable sur une surface de stationnement existante. Avec les facteurs du dossier, le gain est de l’ordre de **4,9 tonnes de CO₂ par an**.
- **Pilier sociétal** — La couverture améliore le confort des usagers en protégeant leurs véhicules du soleil et des intempéries. L’implantation doit préserver le nombre de places conformément au DTR1.
- **Pilier économique** — L’électricité consommée sur place réduit les achats au fournisseur. Les $1\,200\ \mathrm{m^2}$ envisagés dépassent le minimum de couverture calculé en Q2. Le coût de l’installation et de son entretien entre dans l’évaluation de la rentabilité.

**L’installation présente un intérêt pour le supermarché et ses usagers en associant protection du stationnement et production photovoltaïque.**

## Bilan

La conformité se vérifie à partir des surfaces cotées et du seuil donné par le dossier. Le calcul énergétique relie irradiation, surface et rendement, puis compare les émissions pour une même énergie. Le réseau se dimensionne en adresses disponibles et le poteau se vérifie en comparant la contrainte de compression à la limite du matériau.
