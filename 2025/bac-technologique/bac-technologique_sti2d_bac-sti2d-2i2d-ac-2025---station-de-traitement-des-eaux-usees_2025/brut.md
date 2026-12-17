# Bac technologique STI2D — Bac STI2D 2I2D AC 2025 - Station de traitement des eaux usées 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e887175a9f1c167164255445c3680534202e3e12#diff-258a1052a9425ef88bec335047d152d29cd0712737855640620ae88882a02fac) |

## Présentation du sujet

L'épreuve 25-2D2IDACME3 dure 4 heures. Elle étudie la station de traitement des eaux usées de la Feyssine et son unité de méthanisation. Les 19 questions de la partie commune portent sur l'implantation, le bilan carbone, la surveillance des personnels, la centrifugation et la torchère. Les 14 questions de la partie spécifique Architecture et Construction portent sur l'acoustique, la résistance d'une poutre et les déperditions thermiques du méthaniseur.

## Partie commune

La partie commune vaut 12 points pour une durée indicative de 2 h 30.

## Partie 1 — Comment la station de la Feyssine permet de répondre aux besoins de la métropole ?

### Q1.1

#### Solution

De 2006 à 2010, les barres de DBO5 entrante dépassent la charge nominale du DT1. **La station de Saint-Fons était saturée.** La station de la Feyssine permet de prendre en charge une partie des effluents, de délester Saint-Fons et d'accompagner l'augmentation de la population tout en contribuant au respect de la directive sur les eaux résiduaires urbaines. Dès 2011, les charges représentées pour Saint-Fons sont sous la valeur nominale.

### Q1.2

#### Solution

Le site remplit **les quatre exigences d'implantation du DT2**, comme le montre le DT3.

- **Accès** — Le boulevard périphérique à deux fois deux voies permet l'accès des semi-remorques.
- **Milieu récepteur** — Le terrain borde le Rhône, qui reçoit les eaux traitées.
- **Collecte de l'effluent** — Un collecteur d'égout passe à proximité du terrain.
- **Environnement direct** — Le terrain se trouve à l'écart des zones d'habitation indiquées sur le plan, ce qui réduit les nuisances pour les riverains.

### Q1.3

#### Solution

Le DT4 donne des valeurs unitaires. On multiplie la surface ou le coût unitaire par la capacité en équivalents-habitants et l'énergie unitaire par la masse de DBO5 éliminée.

Pour le filtre planté de roseaux, on note $C$ la capacité en équivalents-habitants et $s$ la surface par équivalent-habitant.

$$S=C\,s$$

$$S=300\,000\times 10\ \mathrm{m^2}$$

$$\boxed{S=3\,000\,000\ \mathrm{m^2}}$$

Pour les boues activées, $m_{\mathrm{DBO5}}$ désigne la masse éliminée et $e_u$ l'énergie par kilogramme éliminé.

$$E=m_{\mathrm{DBO5}}\,e_u$$

$$E=17\,100\times 3{,}2\ \mathrm{kWh}$$

$$\boxed{E=54\,720\ \mathrm{kWh}}$$

Pour le biofiltre, on note $c_u$ le coût par équivalent-habitant.

$$C_{\mathrm{inv}}=C\,c_u$$

$$C_{\mathrm{inv}}=\frac{300\,000\times 2\,142}{10^6}\ \text{millions d'euros}$$

$$\boxed{C_{\mathrm{inv}}=642{,}6\ \text{millions d'euros}}$$

### Q1.4

#### Solution

Les $400\,000\ \mathrm{m^2}$ disponibles permettent d'implanter les boues activées ($318\,000\ \mathrm{m^2}$) ou le biofiltre ($75\,000\ \mathrm{m^2}$). Le filtre planté de roseaux exige $3\,000\,000\ \mathrm{m^2}$. **Le traitement par boues activées à aération prolongée est le plus adapté.** Parmi les solutions qui tiennent sur le terrain, il consomme le moins d'énergie et coûte le moins cher à l'investissement. Il demande $54\,720\ \mathrm{kWh}$ et 68,4 M€, contre $76\,950\ \mathrm{kWh}$ et 642,6 M€ pour le biofiltre.

## Partie 2 — Comment la digestion des boues permet d’améliorer les performances d’une STEU dans une démarche de développement durable ?

### Q2.1

#### Solution

Les traits continus du DT5 indiquent les flux d'énergie.

**Type 1, sans digestion**

- Entrée — Énergie électrique pour les traitements de l'eau et des boues.
- Sortie d'énergie représentée — Aucune.

**Type 2, avec digestion**

- Entrées — Énergie électrique pour les deux traitements et énergie chimique du gaz fourni par le réseau GRDF.
- Sorties — Énergie chimique du biogaz réinjecté sur le réseau GRDF et énergie thermique perdue via la torchère en cas de surpression du gazomètre.

Dans la STEU de type 2, **une partie du biogaz est utilisée en interne pour chauffer le digesteur**.

### Q2.2

#### Solution

On multiplie l'énergie électrique annuelle $E_{\mathrm{el}}$ par le facteur d'émission $a_{\mathrm{el}}$.

$$I_{\mathrm{el}}=a_{\mathrm{el}}E_{\mathrm{el}}$$

$$I_{\mathrm{el}}=6\,160\,000\times 0{,}1$$

La ligne (1) du DR2 pour le type 1 reçoit **$616\,000$ kg éq. CO₂ par an**.

### Q2.3

#### Solution

Avec le facteur d'émissions évitées $a_{\mathrm{gaz}}$ et l'énergie annuelle du biogaz réinjecté $E_{\mathrm{gaz}}$, la contribution au bilan est négative.

$$I_{\mathrm{gaz}}=-a_{\mathrm{gaz}}E_{\mathrm{gaz}}$$

$$I_{\mathrm{gaz}}=-5\,296\,000\times 0{,}2$$

La ligne (4) du DR2 donne **$-1\,059\,200$ kg éq. CO₂ par an pour le type 2**. Le signe moins est déjà imprimé dans la case. Pour le type 1, cette ligne vaut **0**.

### Q2.4

#### Solution

L'impact total de chaque type est la somme algébrique des cinq postes du DR2. Les calculs sont exprimés en kilogrammes équivalent CO₂ par an.

$$I_1=616\,000+0+89\,005+0+575\,600$$

$$\boxed{I_1=1\,280\,605\ \mathrm{kg}\,\text{éq.}\,\mathrm{CO_2\cdot an^{-1}}}$$

$$I_2=760\,000+1\,284\,700+9\,767-1\,059\,200-106\,000$$

$$\boxed{I_2=889\,267\ \mathrm{kg}\,\text{éq.}\,\mathrm{CO_2\cdot an^{-1}}}$$

L'écart $I_1-I_2$ représente $391\,338$ kg éq. CO₂ par an, soit environ 31 % de $I_1$. **La digestion des boues réduit l'impact du bilan étudié.** La valorisation du biogaz et des boues séchées et la baisse des émissions liées au transport compensent la hausse des postes de consommation d'électricité et de gaz.

## Partie 3 — Comment la maîtrise de l'information permet de garantir la sécurité des personnes ?

### Q3.1

#### Solution

Le masque $255.255.0.0$ fixe les 16 premiers bits du réseau. Les 16 bits restants permettent $2^{16}$ combinaisons. L'adresse de réseau $172.16.0.0$ et l'adresse de diffusion $172.16.255.255$ sont réservées.

$$\boxed{N_{\max}=2^{16}-2}$$

Le réseau peut donc adresser **65 534 hôtes**. La conversion de la première borne se fait octet par octet.

$$
\begin{array}{c|c|c}
\text{Octet binaire} & \text{Somme des poids actifs} & \text{Octet décimal}\\ \hline
\mathtt{10101100} & 128+32+8+4 & 172\\
\mathtt{00010000} & 16 & 16\\
\mathtt{00110010} & 32+16+2 & 50\\
\mathtt{11001000} & 128+64+8 & 200
\end{array}
$$

L'adresse de la borne nº 1 est **172.16.50.200**.

### Q3.2

#### Solution

On peut attribuer **172.16.50.201** à la borne nº 2 si cette adresse est libre. Elle appartient au réseau $172.16.0.0/16$ et à la plage réservée aux bornes par le DT6, de 172.16.50.0 à 172.16.50.255. Elle est distincte de celle de la borne nº 1.

### Q3.3

#### Solution

La plage du DT6 comprend **256 adresses** dans le réseau $/16$, de quoi adresser les 150 bornes. Celles-ci assurent la couverture Wi-Fi prévue sur le site. Les détecteurs multigaz peuvent ainsi transmettre en temps réel les alertes à la supervision par le réseau de la station. **Le personnel peut être prévenu et secouru rapidement en cas de détection de gaz nocif.**

## Partie 4 — Comment justifier l'utilisation d'un séparateur de boues biologiques ?

### Q4.1

#### Solution

Sur la chaîne de puissance du DR3, les flux sont les suivants.

- Alimentation → variateur de vitesse — Énergie électrique, déjà indiquée.
- Variateur de vitesse → moteur — **Énergie électrique.**
- Moteur → multiplicateur à arbres parallèles — **Énergie mécanique de rotation.**
- Multiplicateur → bol et vis conique — **Énergie mécanique de rotation.**

### Q4.2

#### Solution

Avec $n$ en tours par minute, on utilise $2\pi$ radians par tour et 60 secondes par minute.

$$\Omega_{\mathrm{bol}}=\frac{2\pi n}{60}$$

$$\boxed{\Omega_{\mathrm{bol}}\approx 272\ \mathrm{rad\cdot s^{-1}}}$$

### Q4.3

#### Solution

On applique le DT7 avec la vitesse de $300\ \mathrm{rad\cdot s^{-1}}$ imposée pour la suite.

$$F_{\mathrm{cb}}=\rho_{\mathrm{boues}}V_{\mathrm{bol}}R_{\mathrm{bol}}\Omega_{\mathrm{bol}}^2$$

$$F_{\mathrm{cb}}=\frac{1\,200\times 1\times 0{,}335\times 300^2}{1\,000}\ \mathrm{kN}$$

$$\boxed{F_{\mathrm{cb}}=36\,180\ \mathrm{kN}}$$

### Q4.4

#### Solution

$$\boxed{F_{\mathrm{cb}}>F_{\mathrm{ce}}}$$

Dans les conditions du modèle, la force vaut $36\,180\ \mathrm{kN}$ pour les boues et $30\,200\ \mathrm{kN}$ pour l'eau. **La centrifugation permet de séparer les deux phases.** Les solides, plus denses, se concentrent près de la paroi du bol et sont convoyés par la vis. La phase liquide, plus proche de l'axe, est évacuée à l'autre extrémité.

## Partie 5 — Peut-on valider l’implantation d’une torchère ?

### Q5.1

#### Solution

Le fût est un cylindre creux. Son diamètre intérieur $D_i$ s'obtient à partir du diamètre extérieur $D$ et de l'épaisseur $e$ du DT8.

$$D_i=D-2e$$

Avec $D=1{,}50\ \mathrm{m}$ et $e=0{,}010\ \mathrm{m}$, le diamètre intérieur est de $1{,}48\ \mathrm{m}$. Le volume de matière est la différence des deux volumes cylindriques de hauteur $H$.

$$V_f=\frac{\pi H}{4}\bigl(D^2-D_i^2\bigr)$$

$$V_f=\frac{7\pi}{4}(1{,}50^2-1{,}48^2)\ \mathrm{m^3}$$

$$\boxed{V_f\approx 0{,}328\ \mathrm{m^3}}$$

### Q5.2

#### Solution

Le fût est en inox 316, de masse volumique $\rho_{\mathrm{inox}}=8\,000\ \mathrm{kg\cdot m^{-3}}$.

$$m_f=\rho_{\mathrm{inox}}V_f$$

On utilise le volume avant arrondi pour déterminer la masse du fût.

$$\boxed{m_f\approx 2\,621\ \mathrm{kg}}$$

Le poids du fût et des équipements de masse $m_{\mathrm{eq}}$ est supposé réparti également sur les quatre cornières.

$$P_c=\frac{(m_f+m_{\mathrm{eq}})g}{4}$$

Avec les $1\,250\ \mathrm{kg}$ d'équipements, **chaque cornière supporte environ $9{,}49\ \mathrm{kN}$**.

### Q5.3

#### Solution

Le DT8 cote la dalle rectangulaire à $4{,}00\ \mathrm{m}$ par $2{,}50\ \mathrm{m}$.

$$S_{\mathrm{dalle}}=L\,l$$

$$\boxed{S_{\mathrm{dalle}}=10{,}0\ \mathrm{m^2}}$$

La contrainte de compression moyenne résulte du poids $P$ de la dalle équipée.

$$\sigma_{\mathrm{sol}}=\frac{P}{S_{\mathrm{dalle}}}$$

$$\sigma_{\mathrm{sol}}=\frac{200\,000}{10{,}0}\ \mathrm{Pa}$$

$$\boxed{\sigma_{\mathrm{sol}}=0{,}020\ \mathrm{MPa}}$$

Cette valeur est inférieure à la contrainte admissible de $0{,}10\ \mathrm{MPa}$. **Le sol peut supporter la dalle équipée selon le modèle de compression de l'énoncé.**

### Q5.4

#### Solution

**La torchère est pertinente pour traiter un excédent de méthane.** La combustion du méthane produit du dioxyde de carbone et de l'eau. Du fait du fort pouvoir de réchauffement du méthane, le rejet direct de cet excédent contribuerait davantage à l'effet de serre que le CO₂ issu de sa combustion. La contrainte calculée sous la dalle étant admissible, **l'implantation est possible au regard de la portance du sol étudiée**.

## Partie spécifique — Architecture et construction

La partie spécifique vaut 8 points pour une durée indicative de 1 h 30.

## Partie A — Comment réduire les nuisances issues du local compresseur biogaz pour le voisinage ?

### QA.1

#### Solution

Le DTS2 fixe **$L_{p,\max}=45\ \mathrm{dB}$**, avec un niveau extérieur exigé strictement inférieur à cette valeur. Le niveau sonore émis par les compresseurs est **$L_w=95\ \mathrm{dB}$**, donné dans l'énoncé.

### QA.2

#### Solution

Le DTS1 indique une épaisseur de béton armé de **$e=0{,}16\ \mathrm{m}$**. La masse surfacique s'obtient en multipliant la masse volumique par cette épaisseur.

$$m_s=\rho e$$

$$m_s=2\,500\times 0{,}16\ \mathrm{kg\cdot m^{-2}}$$

$$\boxed{m_s=400\ \mathrm{kg\cdot m^{-2}}}$$

### QA.3

#### Solution

Sur la courbe du DTS3, à $400\ \mathrm{kg\cdot m^{-2}}$, on lit **$R_w\approx 46\ \mathrm{dB}$**. La relation fournie donne le niveau sonore perçu à l'extérieur.

$$L_p=L_w-R_w$$

$$L_p\approx (95-46)\ \mathrm{dB}$$

$$\boxed{L_p\approx 49\ \mathrm{dB}}$$

### QA.4

#### Solution

Le niveau extérieur estimé est supérieur à $45\ \mathrm{dB}$. **Le mur nu ne satisfait pas l'exigence acoustique.** Pour respecter le seuil strict, il faut dépasser un affaiblissement de $50\ \mathrm{dB}$.

D'après le tableau du DTS3, un **doublage collé en laine minérale de type 10 + 100 mm** sur le mur en béton de 160 mm porte l'affaiblissement à $54\ \mathrm{dB}$.

$$L_{p,\text{doublage}}=(95-54)\ \mathrm{dB}$$

Avec **$41\ \mathrm{dB}$** à l'extérieur, le mur doublé satisfait le seuil dans le modèle du sujet.

## Partie B — Comment valider l'intégrité structurale du local de déshydratation ?

### QB.1

#### Solution

La dalle porte dans le sens des $8{,}00\ \mathrm{m}$ entre la poutre IPE450 et le mur. Sur le DRS1, tracer la médiane parallèle à ces appuis, à $4{,}00\ \mathrm{m}$ de la poutre. **Hachurer la bande du côté de l'IPE450**, sur toute la longueur de $8{,}30\ \mathrm{m}$.

$$S_i=L\,\frac{b}{2}$$

Avec $L$ la longueur de la poutre et $b$ la largeur entre la poutre et le mur, on obtient **$S_i=33{,}2\ \mathrm{m^2}$**.

### QB.2

#### Solution

La portion de dalle a pour volume $S_i e$, avec $e=0{,}16\ \mathrm{m}$. On note $g_0$ l'accélération de la pesanteur et $g$ la charge linéique permanente demandée.

$$P_i=\rho S_i e g_0$$

$$P_i=\frac{1\,500\times 33{,}2\times 0{,}16\times 9{,}81}{10}\ \mathrm{daN}$$

$$\boxed{P_i\approx 7\,817\ \mathrm{daN}}$$

Ce poids est réparti uniformément sur la longueur de la poutre.

$$g=\frac{P_i}{L}$$

$$\boxed{g\approx 942\ \mathrm{daN\cdot m^{-1}}}$$

### QB.3

#### Solution

Représenter **un appui simple à chaque extrémité**, conformément au DTS4. Tracer les flèches verticales descendantes de la **charge uniformément répartie de la dalle** sur toute la portée et **deux charges ponctuelles descendantes** pour les actions de la centrifugeuse sur la poutre.

Pour placer ces deux flèches, reprendre les abscisses $2{,}95\ \mathrm{m}$ et $5{,}35\ \mathrm{m}$ mesurées depuis l'appui gauche sur le DTS4. Laisser le schéma du DRS1 sans valeurs.

```text
 ↓   ↓   ↓   ↓   ↓   ↓   ↓   ↓   ↓   ↓   ↓   Charge de la dalle
               ↓           ↓                 Charges de la centrifugeuse
 ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━   Poutre IPE450
 △                                       △
○ ○                                     ○ ○  Appuis simples
```

### QB.4

#### Solution

Sur le diagramme à l'ELU du DTS4, on relève **$M_{\max}=4{,}092\cdot 10^8\ \mathrm{N\cdot mm}$**. Le module de section $W_{\mathrm{el},z}$ est donné en $\mathrm{cm^3}$ dans le DTS5.

$$\boxed{W_{\mathrm{el},z}=1\,499{,}69\times 10^3\ \mathrm{mm^3}}$$

Le DTS5 adopte la convention de signe $M_f=-R_e W_{\mathrm{el},z}$. La limite élastique vaut $R_e=250\ \mathrm{N\cdot mm^{-2}}$.

$$M_f=-250\times 1\,499\,690\ \mathrm{N\cdot mm}$$

$$\boxed{M_f=-374\,922\,500\ \mathrm{N\cdot mm}}$$

On compare les valeurs absolues. Le moment maximal vaut $409{,}2\ \mathrm{kN\cdot m}$ pour un moment admissible d'environ $374{,}9\ \mathrm{kN\cdot m}$. **La poutre IPE450 est insuffisante vis-à-vis de la contrainte de flexion à l'ELU.**

### QB.5

#### Solution

Le DTS4 indique une flèche de $-29\ \mathrm{mm}$ au point le plus déformé à l'ELS, soit **$29\ \mathrm{mm}$ en valeur absolue**. La portée $L$ est de $8\,300\ \mathrm{mm}$.

$$f_{\mathrm{adm}}=\frac{L}{250}$$

$$\boxed{f_{\mathrm{adm}}=33{,}2\ \mathrm{mm}}$$

L'amplitude de $29\ \mathrm{mm}$ est inférieure à la limite. **Le critère de flèche est satisfait à l'ELS.**

### QB.6

#### Solution

**L'IPE450 doit être écartée pour ce chargement.** La flèche est admissible à l'ELS et le moment de flexion dépasse la limite à l'ELU. Le profil retenu doit satisfaire les deux critères.

## Partie C — Comment réduire la consommation d’énergie du méthaniseur ?

### QC.1

#### Solution

La paroi latérale est verticale, donc le flux qui la traverse est horizontal. Le DTS6 donne **$R_{\mathrm{si}}=0{,}13\ \mathrm{m^2\cdot K\cdot W^{-1}}$** et **$R_{\mathrm{se}}=0{,}04\ \mathrm{m^2\cdot K\cdot W^{-1}}$**.

$$
\begin{array}{l|c|c}
\text{Couche} & \text{Épaisseur }e & \text{Conductivité }\lambda\\
 & \mathrm{m} & \mathrm{W\cdot m^{-1}\cdot K^{-1}}\\ \hline
\text{Béton} & 0{,}200 & 1{,}75\\
\text{Polystyrène expansé} & 0{,}100 & 0{,}043\\
\text{Air} & 0{,}010 & 0{,}024\\
\text{Aluminium} & 0{,}002 & 230
\end{array}
$$

$$R_t=R_{\mathrm{si}}+\sum_i\frac{e_i}{\lambda_i}+R_{\mathrm{se}}$$

$$R_t=\left(0{,}13+\frac{0{,}200}{1{,}75}+\frac{0{,}100}{0{,}043}+\frac{0{,}010}{0{,}024}+\frac{0{,}002}{230}+0{,}04\right)\mathrm{m^2\cdot K\cdot W^{-1}}$$

$$\boxed{R_t\approx 3{,}03\ \mathrm{m^2\cdot K\cdot W^{-1}}}$$

$$U=\frac{1}{R_t}$$

$$\boxed{U\approx 0{,}330\ \mathrm{W\cdot m^{-2}\cdot K^{-1}}}$$

### QC.2

#### Solution

L'intérieur est à $37\,^\circ\mathrm C$ et l'extérieur à $-10\,^\circ\mathrm C$. On utilise la valeur imposée pour la suite de $R_t$, soit $3{,}15\ \mathrm{m^2\cdot K\cdot W^{-1}}$.

$$\Delta T=T_{\mathrm{int}}-T_{\mathrm{ext}}$$

L'écart est de $47\ \mathrm K$. Le flux traverse la paroi de l'intérieur vers l'extérieur.

$$\Phi_{\mathrm{sortant}}=\frac{S\Delta T}{R_t}$$

$$\Phi_{\mathrm{sortant}}=\frac{574\times 47}{3{,}15}\ \mathrm W$$

$$\boxed{\Phi_{\mathrm{sortant}}\approx 8\,564\ \mathrm W}$$

### QC.3

#### Solution

On prend le flux apporté par les boues comme un apport et le flux traversant la paroi comme une perte.

$$\Delta\Phi=\Phi_{\mathrm{entrant}}-\Phi_{\mathrm{sortant}}$$

$$\Delta\Phi\approx (5\,787-8\,564)\ \mathrm W$$

$$\boxed{\Delta\Phi\approx -2\,777\ \mathrm W}$$

### QC.4

#### Solution

**Les apports thermiques des boues sont insuffisants pour maintenir $37\,^\circ\mathrm C$.** On peut apporter environ **$2{,}8\ \mathrm{kW}$ de chaleur** avec un échangeur alimenté par un circuit d'eau chaude, par exemple avec de la chaleur récupérée sur l'installation. Une régulation permet d'ajuster l'apport au déficit thermique.

## Bilan

La Feyssine déleste Saint-Fons. Sur l'ensemble des cinq postes du DR2, la digestion réduit d'environ 31 % les émissions annuelles nettes de la station. Le plan d'adressage permet de déployer les 150 bornes et la compression sous la dalle est compatible avec l'implantation de la torchère.

Le local des compresseurs demande un doublage acoustique. La poutre IPE450 satisfait le contrôle de flèche et échoue au contrôle de résistance. Le bilan des parois latérales du méthaniseur appelle un apport de chaleur d'environ $2{,}8\ \mathrm{kW}$ dans les conditions du sujet.
