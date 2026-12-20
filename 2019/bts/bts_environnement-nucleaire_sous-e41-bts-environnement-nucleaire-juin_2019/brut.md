# BTS Environnement nucléaire — sous e41 bts environnement nucleaire juin 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d56c08aa3ba5e8597e58b4692b06043cc91264e7#diff-b1448cfa1ecae0d44139a27fea17414baeea87416df4ede6d1e6912e657924f5) |

## Présentation du sujet

La sous-épreuve U4.1 « Pré-étude et modélisation » dure quatre heures et a un coefficient de 3. Elle étudie le remplacement d’un générateur de vapeur dans un centre nucléaire de production d’électricité. Une machine orbitale et un sas ventilé sont prévus pour chacune des deux branches du circuit primaire à découper. Les sept parties portent sur le transformateur d’appoint, la distribution triphasée, la protection contre un point chaud, la dosimétrie, le bruit, la ventilation du sas et les contrôles de contamination.

## Partie 1 — Contrôle de dimensionnement du transformateur d’appoint

### Q1.1

#### Solution

Au réseau de tension composée $U=400\ \mathrm V$, le courant de ligne du déprimogène est $I=3{,}30\ \mathrm A$ et son facteur de puissance vaut $0{,}83$ (annexe 1).

$$P_d=\sqrt{3}\,UI\cos\varphi$$

$$\boxed{P_d\simeq 1{,}90\ \mathrm{kW}}$$

Le moteur est une charge inductive. Sa puissance réactive absorbée vaut

$$Q_d=\sqrt{3}\,UI\sqrt{1-\cos^2\varphi}$$

$$\boxed{Q_d\simeq 1{,}28\ \mathrm{kVAr}}$$

### Q1.2

#### Solution

Avec la puissance utile $P_u=1{,}50\ \mathrm{kW}$ donnée par la plaque, le rendement vaut

$$\eta_d=\frac{P_u}{P_d}$$

$$\boxed{\eta_d\simeq 79{,}0\ \%}$$

### Q1.3

#### Solution

L’annexe 3 indique une « puissance moteur » de $55\ \mathrm{kW}$. On la prend ici comme puissance active absorbée, la lecture qui redonne les $116\ \mathrm{kW}$ de la question 1.5. Le facteur de puissance vaut $\cos\varphi_m=0{,}92$.

$$\boxed{P_m=55\ \mathrm{kW}}$$

$$Q_m=P_m\tan\varphi_m$$

$$\boxed{Q_m\simeq 23{,}4\ \mathrm{kVAr}}$$

### Q1.4

#### Solution

L’éclairage est purement résistif. Son facteur de puissance est unitaire et son déphasage est nul.

$$\boxed{P_e=1{,}0\ \mathrm{kW}}$$

$$\boxed{Q_e=0\ \mathrm{kVAr}}$$

### Q1.5

#### Solution

Les deux chantiers sont identiques et tous leurs appareils fonctionnent simultanément. Les puissances actives s’ajoutent entre elles, de même que les puissances réactives.

$$P_t=2(P_d+P_m+P_e)$$

$$P_t\simeq2(1{,}898+55+1)\ \mathrm{kW}$$

$$\boxed{P_t\simeq116\ \mathrm{kW}}$$

$$Q_t=2(Q_d+Q_m+Q_e)$$

$$Q_t\simeq2(1{,}275+23{,}430)\ \mathrm{kVAr}$$

$$\boxed{Q_t\simeq49\ \mathrm{kVAr}}$$

$$S_t=\sqrt{P_t^2+Q_t^2}$$

$$\boxed{S_t\simeq126\ \mathrm{kVA}}$$

### Q1.6

#### Solution

L’énoncé exprime cette part en besoin énergétique. On la traite ici comme une part du besoin apparent total, hypothèse de dimensionnement non écrite dans le sujet : les deux chantiers représentent 60 % du besoin apparent total. La puissance nominale minimale, coefficient de sécurité compris, est donc

$$S_{\min}=1{,}5\,\frac{S_t}{0{,}60}$$

$$S_{\min}\simeq315\ \mathrm{kVA}$$

Le transformateur de l’annexe 2 fournit nominalement $400\ \mathrm{kVA}$ sur un réseau secondaire 230/400 V. **Il convient dans ce modèle.**

## Partie 2 — Préparation du lieu d’installation du transformateur d’appoint

### 2.1 Description du point chaud

### Q2.1.1

#### Solution

Le cobalt a pour numéro atomique $Z=27$. Le noyau de cobalt 59 comporte $A=59$ nucléons. Son nombre de neutrons vaut $A-Z$, soit 32. Il contient donc **27 protons et 32 neutrons**.

### Q2.1.2

#### Solution

Le cobalt 59 capture un neutron. Le numéro atomique reste 27 et le nombre de masse augmente d’une unité. La désexcitation qui accompagne la capture émet un rayonnement gamma.

$$\boxed{{}^{59}_{27}\mathrm{Co}+{}^{1}_{0}\mathrm n\longrightarrow{}^{60}_{27}\mathrm{Co}+\gamma}$$

### Q2.1.3

#### Solution

Avec la valeur donnée comme masse du noyau, le défaut de masse vaut

$$\Delta m=27m_p+32m_n-m_{\mathrm{Co}}$$

$$\Delta m=(27\times1{,}007277+32\times1{,}008665-58{,}93319)\ \mathrm u$$

$$\boxed{\Delta m\simeq0{,}54057\ \mathrm u}$$

> [!PIEGE]
> Le sujet appelle $58{,}93319$ u « masse du noyau », mais cette valeur est en réalité celle de l’atome de $^{59}\mathrm{Co}$, électrons compris. Avec la masse nucléaire, soit $58{,}93319-27\times0{,}00054858\approx58{,}91838$ u, on obtient $\Delta m\approx0{,}55538$ u, $E_\ell\approx517$ MeV, soit environ $8{,}77$ MeV par nucléon. Le corrigé suit l’énoncé.

### Q2.1.4

#### Solution

L’énergie de liaison est l’équivalent énergétique du défaut de masse. Avec $1\ \mathrm u\,c^2=931{,}5\ \mathrm{MeV}$, on obtient

$$E_{\ell}=\Delta m\,c^2$$

$$\boxed{E_{\ell}\simeq503{,}5\ \mathrm{MeV}}$$

$$\overline{E}_{\ell}=\frac{E_{\ell}}{59}$$

$$\boxed{\overline{E}_{\ell}\simeq8{,}53\ \mathrm{MeV}\ \text{par nucléon}}$$

### Q2.1.5

#### Solution

L’annexe 4 donne une énergie maximale d’environ $317\ \mathrm{keV}$ pour la branche dominante de la désintégration $\beta^-$ du cobalt 60. Ces électrons sont peu pénétrants et la paroi métallique de la canalisation les arrête dans le modèle de l’épreuve. **On néglige la contribution bêta directe dans la zone de passage.**

### Q2.1.6

#### Solution

On retient la distance de référence de 1 m donnée pour le point chaud. Pour une source gamma ponctuelle non écrantée, l’approximation usuelle dans l’air s’écrit, avec $A$ en MBq, $d$ en m et les énergies $E_i$ en MeV,

$$\dot H_{\gamma}(d)\simeq 0{,}13\,\frac{A}{d^2}\sum_i f_i E_i$$

Le résultat est en $\mathrm{\mu Sv\,h^{-1}}$. Les fractions d’émission $f_i$ et les deux énergies principales de l’annexe 4 donnent

$$\sum_i f_i E_i\simeq (0{,}9985\times1{,}17323+0{,}999826\times1{,}33249)\ \mathrm{MeV}$$

$$\dot H_\gamma(1\ \mathrm m)\simeq0{,}13\times300\times2{,}504\ \mathrm{\mu Sv\,h^{-1}}$$

$$\boxed{\dot H_{\gamma}(1\ \mathrm m)\simeq 98\ \mathrm{\mu Sv\,h^{-1}}}$$

Pour $300\ \mathrm{MBq}$, l’estimation donne ainsi $0{,}098\ \mathrm{mSv\,h^{-1}}$ à 1 m, en accord avec la valeur fournie.

### 2.2 Traitement du point chaud

### Q2.2.1

#### Solution

On retient la plus énergétique des deux raies gamma principales de l’annexe 4, à $1{,}33249\ \mathrm{MeV}$. Dans la colonne « Plomb » de l’annexe 5, cette énergie est encadrée par $1{,}3$ et $1{,}4\ \mathrm{MeV}$. Les coefficients correspondants valent $0{,}602$ et $0{,}575\ \mathrm{cm^{-1}}$. L’interpolation linéaire donne

$$\mu\simeq\left(0{,}602+\frac{1{,}33249-1{,}3}{1{,}4-1{,}3}(0{,}575-0{,}602)\right)\mathrm{cm^{-1}}$$

$$\boxed{\mu\simeq0{,}593\ \mathrm{cm^{-1}}}$$

### Q2.2.2

#### Solution

L’épaisseur est $x=3{,}2\ \mathrm{cm}$ et le facteur d’accumulation vaut $B=1{,}72$. La fraction du débit de dose transmise à travers l’écran est

$$T=B\,\mathrm e^{-\mu x}$$

$$T\simeq0{,}258$$

Le facteur d’atténuation vaut $1/T$, soit **environ 3,88**, ce qui représente **une réduction d’environ 74 %**. À $1{,}173\ \mathrm{MeV}$, l’autre raie principale a un coefficient d’atténuation plus grand dans le plomb. Elle est davantage atténuée, ce qui augmente l’atténuation du rayonnement réel par rapport au calcul conservatif avec la seule raie la plus énergétique.

### Q2.2.3

#### Solution

Avec le modèle de la source ponctuelle, on applique la loi en inverse du carré de la distance à la mesure de $98\ \mathrm{\mu Sv\,h^{-1}}$ à 1 m, puis la transmission de l’écran calculée en Q2.2.2.

$$\dot H_{\max}(1{,}2\ \mathrm m)=\dot H_0(1\ \mathrm m)\left(\frac{1\ \mathrm m}{1{,}2\ \mathrm m}\right)^2T$$

$$\boxed{\dot H_{\max}(1{,}2\ \mathrm m)\simeq17{,}5\ \mathrm{\mu Sv\,h^{-1}}}$$

## Partie 3 — Préparation de la mise en service du transformateur et de ses récepteurs

### 3.1 Installation du transformateur triphasé

### Q3.1.1

#### Solution

Le secondaire est en étoile avec neutre sorti. Les valeurs mesurées correspondent à la tension simple et à la tension composée du réseau 230/400 V.

| Position du voltmètre | Lecture | Nom | Symbole |
|---|---:|---|---|
| $V_1$ | 236 V | **Tension simple**, entre phase et neutre | $V$ |
| $V_2$ | 409 V | **Tension composée**, entre deux phases | $U$ |

### Q3.1.2

#### Solution

Dans un réseau triphasé équilibré, une tension composée est la différence de deux tensions simples de même valeur efficace, déphasées de $120^\circ$.

$$\boxed{U=\sqrt{3}\,V}$$

On trouve bien environ 409 V pour une tension simple de 236 V.

### Q3.1.3

#### Solution

Sur le schéma de la page 6, la position 2 relie A et C. La mesure de 409 V les identifie comme deux phases. En position 1, A et D donnent 236 V. Puisque A est une phase, **D est le neutre**. A, B et C sont les trois phases.

### 3.2 Préparation des déprimogènes

### Q3.2.1

#### Solution

La plaque 230/400 V indique que chaque enroulement est prévu pour environ 230 V. Sur le réseau de tension composée 400 V, le couplage étoile donne à chaque enroulement la tension

$$U_{\mathrm{enr}}=\frac{U}{\sqrt{3}}$$

Elle vaut environ 231 V. **Le couplage retenu est l’étoile.**

### Q3.2.2

#### Solution

Les trois extrémités W2, U2 et V2 sont reliées par les barrettes sur la rangée du haut du bornier de l’annexe 1. Les phases arrivent sur U1, V1 et W1. Le point étoile est formé par les barrettes et le neutre du réseau n’est pas raccordé.

```text
W2      U2      V2
 o=======o=======o   Barrettes du point étoile

 o       o       o
U1      V1      W1
 |       |       |
L1      L2      L3
```

## Partie 4 — Préparation de la découpe d’une branche de la boucle primaire

### Q4.1

#### Solution

Dans le modèle corps entier de l’énoncé, on assimile le débit indiqué au débit de dose efficace externe. Pour une personne, on additionne les contributions des deux périodes d’exposition. Le temps total vaut $t=8\ \mathrm h$ et la fraction passée près du circuit est $f=0{,}60$.

$$E_1=\dot H_pft+\dot H_a(1-f)t$$

$$E_1=(11\times0{,}60+2\times0{,}40)\times8\ \mathrm{\mu Sv}$$

$$\boxed{E_1=59{,}2\ \mathrm{\mu Sv}}$$

### Q4.2

#### Solution

Pour une personne, le débit de dose est pondéré par le coefficient d’exposition $k=0{,}7$ pendant les quatre heures de montage.

$$E_2=k\,\dot H\,t$$

$$\boxed{E_2=14\ \mathrm{\mu Sv}}$$

## Partie 5 — Découpe d’une branche de la boucle primaire

### 5.1 Contexte bruyant

### Q5.1.1

#### Solution

Le niveau sonore se mesure avec un **sonomètre**.

### Q5.1.2

#### Solution

En inversant le logarithme décimal pour $L=98\ \mathrm{dB}$ à la distance $D$, on obtient

$$\frac{I}{I_0}=10^{L/10}$$

$$\boxed{\frac{I}{I_0}\simeq6{,}31\times10^9}$$

### Q5.1.3

#### Solution

L’intensité est inversement proportionnelle au carré de la distance. Puisque $D'=4D$, on a

$$\frac{I'}{I_0}=\frac{I}{I_0}\left(\frac{D}{D'}\right)^2$$

$$\boxed{\frac{I'}{I_0}\simeq3{,}94\times10^8}$$

### Q5.1.4

#### Solution

À la distance $D'$, le niveau est

$$L'=10\log_{10}\left(\frac{I'}{I_0}\right)$$

$$\boxed{L'\simeq86\ \mathrm{dB}}$$

### Q5.1.5

#### Solution

Le domaine « satisfaisant » du diagramme de l’annexe 6 s’étend de 75 à 80 dB. Pour un affaiblissement $a$, le niveau à l’oreille s’obtient par

$$L_{\mathrm{oreille}}=L'-a$$

Les bouchons sur mesure de 10 dB donnent **76 dB**, dans la plage recherchée. Les coquilles de 15 dB donnent 71 dB, niveau classé « acceptable » dans l’annexe. Les bouchons avec arceau et les bouchons standard portent le niveau à 64 et 61 dB, dans la plage de protection excessive. **On retient les bouchons moulés individualisés de 10 dB.**

### 5.2 Confinement dynamique par déprimogène

### Q5.2.1

#### Solution

Le débit de $1\,500\ \mathrm{m^3\,h^{-1}}$ correspond à $0{,}4167\ \mathrm{m^3\,s^{-1}}$. Avec un diamètre intérieur de $0{,}138\ \mathrm m$, la vitesse moyenne dans la gaine vaut

$$v=\frac{4Q_V}{\pi D^2}$$

$$\boxed{v\simeq27{,}9\ \mathrm{m\,s^{-1}}}$$

Cette vitesse est d’environ $100\ \mathrm{km\,h^{-1}}$, au-dessous du seuil de $350\ \mathrm{km\,h^{-1}}$. **L’air est assimilable à un fluide incompressible selon le critère donné.** On peut employer la relation de Bernoulli fournie.

### Q5.2.2

#### Solution

Le débit volumique est conservé et les sections en B et E sont égales. Les vitesses y sont donc égales.

$$\boxed{\frac12\rho(v_E^2-v_B^2)=0\ \mathrm{Pa}}$$

### Q5.2.3

#### Solution

La gaine est horizontale, donc $z_E=z_B$.

$$\boxed{\rho g(z_E-z_B)=0\ \mathrm{Pa}}$$

### Q5.2.4

#### Solution

Sur le schéma simplifié, B et E sont à la pression atmosphérique.

$$\boxed{p_E-p_B=0\ \mathrm{Pa}}$$

### Q5.2.5

#### Solution

Sur le nomogramme de l’annexe 7, on joint à la règle $Q_V=1\,500\ \mathrm{m^3\,h^{-1}}$ sur l’échelle des débits et $D=138\ \mathrm{mm}$ sur l’échelle des diamètres. Le prolongement coupe l’échelle des pertes linéiques à environ **$J=65\ \mathrm{Pa\,m^{-1}}$**, valeur cohérente avec l’ordre de grandeur annoncé pour 10 m.

$$\Delta p_{\mathrm{gaine}}=JL$$

$$\boxed{\Delta p_{\mathrm{gaine}}\simeq650\ \mathrm{Pa}}$$

### Q5.2.6

#### Solution

Le tube en U contient de l’eau. L’annexe 1 donne $\Delta h=136\ \mathrm{mm}$, soit $0{,}136\ \mathrm m$.

$$\Delta p_{\mathrm{filtre}}=\rho_Lg\,\Delta h$$

$$\boxed{\Delta p_{\mathrm{filtre}}\simeq1\,334\ \mathrm{Pa}}$$

À $1\,500\ \mathrm{m^3\,h^{-1}}$, la courbe « filtre colmaté » de l’annexe 8 se situe vers $940\ \mathrm{Pa}$. Le point mesuré est plus haut. **Le filtre est anormalement colmaté.**

### Q5.2.7

#### Solution

Les pertes internes au déprimogène sont celles du filtre et du ventilateur.

$$\Delta p_{\mathrm{dep}}=\Delta p_{\mathrm{filtre}}+\Delta p_{\mathrm{vent}}$$

$$\boxed{\Delta p_{\mathrm{dep}}\simeq1\,684\ \mathrm{Pa}}$$

Le bilan entre B et E inclut également la gaine.

$$\Delta p_{BE}=\Delta p_{\mathrm{gaine}}+\Delta p_{\mathrm{dep}}$$

$$\boxed{\Delta p_{BE}\simeq2\,334\ \mathrm{Pa}}$$

Les termes de vitesse, de pesanteur et de pression statique s’annulent. Le moteur fournit au fluide la puissance

$$P_{\mathrm{vent}}=Q_V\Delta p_{BE}$$

$$\boxed{P_{\mathrm{vent}}\simeq0{,}973\ \mathrm{kW}}$$

## Partie 6 — Analyse des conséquences du colmatage du filtre THE

### Q6.1

#### Solution

Un RCA est la concentration qui conduit, en une heure d’inhalation sans protection au débit respiratoire de référence $1{,}2\ \mathrm{m^3\,h^{-1}}$, à une dose efficace engagée de $25\ \mathrm{\mu Sv}$. Le volume d’air inhalé en une heure est alors $V_{\mathrm{inh}}=1{,}2\ \mathrm{m^3}$. La DPUI est la dose par unité d’incorporation.

$$\mathrm{RCA}_i=\frac{25\times10^{-6}\ \mathrm{Sv}}{V_{\mathrm{inh}}\mathrm{DPUI}_i}$$

| Radioélément | DPUI en $\mathrm{Sv\,Bq^{-1}}$ | **1 RCA en $\mathrm{kBq\,m^{-3}}$** |
|---|---:|---:|
| Cobalt 60 | $2{,}9\times10^{-8}$ | **0,718** |
| Iode 131 | $7{,}1\times10^{-9}$ | **2,93** |
| Césium 137 | $6{,}7\times10^{-9}$ | **3,11** |

### Q6.2

#### Solution

Avec les proportions données, on applique au mélange la somme pondérée des inverses des RCA individuels.

$$\mathrm{RCA}_{\text{mél}}=\left(\sum_i\frac{p_i}{\mathrm{RCA}_i}\right)^{-1}$$

$$\mathrm{RCA}_{\text{mél}}\simeq\left(\frac{0{,}180}{0{,}718}+\frac{0{,}168}{2{,}93}+\frac{0{,}652}{3{,}11}\right)^{-1}\mathrm{kBq\,m^{-3}}$$

$$\boxed{\mathrm{RCA}_{\text{mél}}\simeq1{,}93\ \mathrm{kBq\,m^{-3}}}$$

### Q6.3

#### Solution

On rapporte la concentration mesurée en fin de découpe au repère du mélange.

$$n_{\mathrm{RCA}}=\frac{A_{V,\mathrm{total}}}{\mathrm{RCA}_{\text{mél}}}$$

On trouve **environ 31,6 RCA** à partir de $61\ \mathrm{kBq\,m^{-3}}$.

### Q6.4

#### Solution

On suppose l’air du sas bien mélangé, l’air entrant non contaminé et les émissions arrêtées à la fin de la découpe. Avec le débit réduit de $850\ \mathrm{m^3\,h^{-1}}$, le bilan de l’activité volumique $C$ donne

$$V_{\mathrm{SAS}}\frac{\mathrm dC}{\mathrm dt}=-Q_V C$$

$$C(t)=C(0)\exp\!\left(-\frac{Q_Vt}{V_{\mathrm{SAS}}}\right)$$

Avec $C(0)=61\,000\ \mathrm{Bq\,m^{-3}}$ (mesure de fin de découpe) et $t=0{,}50\ \mathrm h$, le rapport $Q_Vt/V_{\mathrm{SAS}}$ vaut environ $7{,}08$.

$$C(0{,}50\ \mathrm h)\simeq61\,000\,\mathrm e^{-7{,}08}\ \mathrm{Bq\,m^{-3}}$$

$$\boxed{C(0{,}50\ \mathrm h)\simeq51\ \mathrm{Bq\,m^{-3}}}$$

Cela représente environ **0,0265 RCA**, au-dessous du repère de 1 RCA. La balise permet de vérifier cette baisse avant l’entrée dans le sas.

## Partie 7 — Traitement de la contamination surfacique

### Q7.1

#### Solution

On soustrait le bruit de fond du comptage brut et on applique le seuil de décision imprimé à la page 11 du sujet.

$$n_{\mathrm{net}}=n_{\mathrm{brut}}-n_{\mathrm{BdF}}$$

$$\mathrm{SD}=2\sqrt{n_{\mathrm{BdF}}}$$

$$\mathrm{LD}=2\,\mathrm{SD}$$

| Frottis | Net en $\mathrm{c\,s^{-1}}$ | SD en $\mathrm{c\,s^{-1}}$ | LD en $\mathrm{c\,s^{-1}}$ | Décision |
|---|---:|---:|---:|---|
| 1 | 638 | 7,75 | 15,49 | **Contamination labile détectée.** |
| 2 | 12 | 8,25 | 16,49 | **Contamination labile détectée.** Le net dépasse SD. |
| 3 | 6 | 6,93 | 13,86 | **Contamination labile non détectée.** Si elle est présente, son signal est considéré inférieur à la LD selon le critère du sujet. |

Les surfaces correspondant aux frottis 1 et 2 restent contaminées et sont à reprendre et à contrôler. Pour la zone 3, la conclusion est limitée à la sensibilité de la mesure.

## Bilan

La vérification du transformateur repose sur le bilan des puissances active et réactive. L’étude de protection externe combine distance, écran et temps de présence. Les deux derniers contrôles traitent des phénomènes distincts. Le renouvellement d’air réduit l’activité volumique calculée, tandis que les frottis révèlent encore une contamination labile sur deux zones.
