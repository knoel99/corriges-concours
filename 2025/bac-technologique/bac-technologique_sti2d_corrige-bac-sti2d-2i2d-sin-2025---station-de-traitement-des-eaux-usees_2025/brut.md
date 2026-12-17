# Bac technologique STI2D — Corrigé — Bac STI2D 2I2D SIN 2025 - Station de traitement des eaux usées 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/87bc18185ac978e5b748cdc6b561e6cc2012cdb3#diff-faab6d4c7e4b384a79fb94c39080680222a9d354b0617f01f638b54d64e2a860) |

## Présentation du sujet

La station de traitement des eaux usées (STEU) de la Feyssine déleste celle de Saint-Fons et valorise les boues par méthanisation. L’épreuve du 10 septembre 2025 dure **4 heures** et comporte **35 questions** réparties en deux parties indépendantes, toutes deux obligatoires.

- La **partie commune** (2 h 30, 12 points) porte sur le choix du traitement, le bilan carbone, la protection du personnel, la centrifugation et l’implantation d’une torchère.
- L’**enseignement spécifique SIN** (1 h 30, 8 points) suit une mesure de température depuis la sonde du digesteur jusqu’à la supervision, en passant par la conversion numérique et la transmission sur bus de terrain.

## Partie commune — Analyse des performances de la station de traitement des eaux usées de la Feyssine avec unité de méthanisation

La station mise en service en 2011 doit traiter les effluents du bassin versant tout en réduisant la quantité de boues à évacuer.

## Partie 1 — Comment la station de la Feyssine permet-elle de répondre aux besoins de la métropole ?

### Q1.1

#### Solution

De 2006 à 2010, la charge entrante en DBO₅ dépasse chaque année la charge nominale (DT1). **Saint-Fons était donc saturée avant 2011.** La population de la métropole augmente de 100 000 habitants entre 2011 et 2021. Il fallait une nouvelle capacité de traitement pour délester Saint-Fons et maintenir la conformité des rejets. Dès 2011, la charge à Saint-Fons repasse sous le seuil nominal.

### Q1.2

#### Solution

**Le site répond aux quatre exigences d’implantation** des DT2 et DT3.

| Exigence | Justification |
|---|---|
| Accès des semi-remorques | Le boulevard périphérique à deux fois deux voies passe à proximité. |
| Rejet des eaux traitées | Le Rhône borde le site et sert de milieu récepteur. |
| Collecte des effluents | Le collecteur d’égout passe près du terrain. Le point bas mentionné dans le barème favorise l’écoulement gravitaire. |
| Limitation des nuisances | Les parcs de la Feyssine et de Crépieux-Charmilles entourent le site, à l’écart des habitations. |

### Q1.3

#### Solution

Soient $N$ la capacité en équivalents-habitants et $M$ la masse de DBO₅ éliminée en kilogrammes. Le DT4 donne la surface $s$ et le coût $c$ par équivalent-habitant, ainsi que l’énergie $e$ par kilogramme de DBO₅ éliminée.

$$
\begin{aligned}
S_{\text{roseaux}} &= s_{\text{roseaux}} N \\
&= 10 \times 300\,000\ \mathrm{m^2} \\
&= \boxed{3\,000\,000\ \mathrm{m^2}}
\end{aligned}
$$

$$
\begin{aligned}
E_{\text{boues activées}} &= e_{\text{boues activées}} M \\
&= 3{,}2 \times 17\,100\ \mathrm{kWh} \\
&= \boxed{54\,720\ \mathrm{kWh}}
\end{aligned}
$$

$$
\begin{aligned}
C_{\text{biofiltre}} &= c_{\text{biofiltre}} N \\
&= 2\,142 \times 300\,000\ \text{euros} \\
&= \boxed{642{,}6\ \text{millions d'euros}}
\end{aligned}
$$

**DR1 complété**

| Grandeur | Filtre planté de roseaux | Boues activées à aération prolongée | Biofiltre |
|---|---:|---:|---:|
| Surface (m²) | **3 000 000** | 318 000 | 75 000 |
| Énergie (kWh) | 8 550 | **54 720** | 76 950 |
| Investissement (M€) | 540 | 68,4 | **642,6** |

### Q1.4

#### Solution

Le terrain offre 400 000 m², soit 40 ha. Les roseaux exigeraient 300 ha. Les deux autres procédés tiennent sur le site. Avec les boues activées, il reste 82 000 m² libres. Pour une même masse de pollution éliminée, l’économie d’énergie par rapport au biofiltre vaut

$$
\begin{aligned}
\Delta E &= E_{\text{biofiltre}}-E_{\text{boues activées}} \\
&= (76\,950-54\,720)\ \mathrm{kWh} \\
&= 22\,230\ \mathrm{kWh}
\end{aligned}
$$

L’investissement est aussi plus faible, 68,4 M€ contre 642,6 M€. **On retient les boues activées à aération prolongée.**

## Partie 2 — Comment la digestion des boues permet-elle d’améliorer les performances d’une STEU dans une démarche de développement durable ?

### Q2.1

#### Solution

Les flux d’énergie qui franchissent la frontière de chaque station dans le DT5 sont les suivants.

| Station | Entrées | Sorties |
|---|---|---|
| Type 1, sans digestion | Énergie électrique | Aucune sortie énergétique représentée |
| Type 2, avec digestion | Énergie électrique et énergie chimique du gaz naturel fourni par le réseau GRDF | Énergie chimique du biométhane réinjecté dans le réseau et énergie thermique dissipée par la torchère |

La fraction du biogaz utilisée pour chauffer le digesteur constitue un **flux interne**.

### Q2.2

#### Solution

Le bilan annuel d’un poste est le produit de l’énergie annuelle par son facteur d’émission. Pour l’électricité du type 1, le facteur est de 0,1 kg éq. CO₂ par kWh.

$$
\begin{aligned}
B_{\text{élec},1} &= E_{\text{élec},1}\,f_{\text{élec}} \\
&= 6\,160\,000 \times 0{,}1\ \text{kg éq. CO}_2/\text{an} \\
&= \boxed{616\,000\ \text{kg éq. CO}_2/\text{an}}
\end{aligned}
$$

Cette valeur positive complète la **ligne (1) du DR2, type 1**.

### Q2.3

#### Solution

Le biogaz réinjecté se substitue à du gaz naturel. Le bilan lui attribue un crédit de 0,2 kg éq. CO₂ par kWh produit.

$$
\begin{aligned}
B_{\text{gaz produit},2} &= E_{\text{injectée}}\,f_{\text{substitution}} \\
&= 5\,296\,000 \times (-0{,}2)\ \text{kg éq. CO}_2/\text{an} \\
&= \boxed{-1\,059\,200\ \text{kg éq. CO}_2/\text{an}}
\end{aligned}
$$

À la **ligne (4) du DR2**, le type 1 ne produit pas de gaz. Le type 2 injecte **5 296 000 kWh/an** en 2022.

### Q2.4

#### Solution

Pour chaque type, on additionne les cinq postes avec leur signe.

$$
B_{\text{total}}=B_1+B_2+B_3+B_4+B_5
$$

**DR2 complété, en kg éq. CO₂ par an**

| Poste | Type 1, sans digestion | Type 2, avec digestion |
|---|---:|---:|
| (1) Électricité consommée | 616 000 | 760 000 |
| (2) Gaz naturel consommé | 0 | 1 284 700 |
| (3) Transport des boues | 89 005 | 9 767 |
| (4) Gaz produit | 0 | −1 059 200 |
| (5) Fin de vie des boues | 575 600 | −106 000 |
| **Total** | **1 280 605** | **889 267** |

La réduction annuelle des émissions se calcule par rapport à la station sans digestion.

$$
\begin{aligned}
\Delta B &= B_{\text{sans}}-B_{\text{avec}} \\
&= (1\,280\,605-889\,267)\ \text{kg éq. CO}_2/\text{an} \\
&= \boxed{391\,338\ \text{kg éq. CO}_2/\text{an}} \\
p &= \frac{\Delta B}{B_{\text{sans}}} \\
&\approx \boxed{30{,}6\ \%}
\end{aligned}
$$

**La digestion présente un intérêt pour les trois dimensions du développement durable.**

- **Environnement.** Les émissions nettes diminuent malgré les consommations supplémentaires d’électricité et de gaz. Le transport passe de 2 665 à 91 allers-retours.
- **Économie.** Le biométhane peut être vendu. Avec une siccité de 89 % après séchage, contre 21,6 % pour le type 1, les boues peuvent aussi remplacer une partie des combustibles fossiles.
- **Cadre de vie.** La digestion réduit les nuisances olfactives pour les riverains.

## Partie 3 — Comment la maîtrise de l’information permet-elle de garantir la sécurité des personnes ?

### Q3.1

#### Solution

Le masque `255.255.0.0` réserve 16 bits au réseau et laisse 16 bits aux hôtes. On exclut l’adresse du réseau `172.16.0.0` et celle de diffusion `172.16.255.255`.

$$
\begin{aligned}
N_{\text{hôtes}} &= 2^{32-16}-2 \\
&= \boxed{65\,534}
\end{aligned}
$$

La conversion de l’adresse du DT6 s’effectue octet par octet.

| Binaire | Poids des bits à 1 | Décimal |
|---|---|---:|
| `10101100` | 128 + 32 + 8 + 4 | 172 |
| `00010000` | 16 | 16 |
| `00110010` | 32 + 16 + 2 | 50 |
| `11001000` | 128 + 64 + 8 | 200 |

Les deux derniers octets, `50.200`, identifient l’hôte. La borne n° 1 a pour adresse **`172.16.50.200`**.

### Q3.2

#### Solution

On propose **`172.16.50.201`** pour la borne n° 2. Cette adresse appartient au réseau `172.16.0.0/16` et à la plage Wi-Fi réservée de `172.16.50.0` à `172.16.50.255`. Elle diffère de celle de la borne n° 1 et aucune autre affectation de cette adresse ne figure sur le DT6.

### Q3.3

#### Solution

Les **détecteurs multigaz individuels** mesurent l’exposition des agents aux gaz nocifs. Les 150 points d’accès Wi-Fi couvrent les installations et relaient ces informations vers le réseau Ethernet. **La supervision peut ainsi suivre les expositions en temps réel et permettre une intervention rapide en cas d’alerte.**

## Partie 4 — Comment justifier l’utilisation d’un séparateur de boues biologiques ?

### Q4.1

#### Solution

**DR3, dans le sens du transfert de puissance**

| Liaison | Nature de l’énergie |
|---|---|
| Variateur de vitesse vers moteur | **Électrique** |
| Moteur vers multiplicateur à arbres parallèles | **Mécanique de rotation** |
| Multiplicateur vers bol et vis conique | **Mécanique de rotation** |

Le moteur convertit l’énergie électrique. Le multiplicateur adapte la vitesse de rotation et entraîne la vis plus vite que le bol.

### Q4.2

#### Solution

Un tour vaut $2\pi$ radians et une minute dure 60 secondes. Pour une fréquence de rotation $n$ exprimée en tours par minute,

$$
\begin{aligned}
\Omega_{\text{bol}} &= \frac{2\pi n}{60} \\
&= \frac{2\pi\times 2\,600}{60}\ \mathrm{rad\,s^{-1}} \\
&\approx \boxed{272\ \mathrm{rad\,s^{-1}}}
\end{aligned}
$$

### Q4.3

#### Solution

On adopte pour la suite la valeur imposée de **300 rad/s**. La masse de boues contenue dans le volume du bol vaut $\rho_{\text{boues}}V_{\text{bol}}$. D’après le DT7,

$$
\begin{aligned}
F_{\mathrm{cb}} &= \rho_{\text{boues}}V_{\text{bol}}R_{\text{bol}}\Omega_{\text{bol}}^2 \\
&= 1\,200\times 1\times 0{,}335\times 300^2\ \mathrm{N} \\
&= 36\,180\,000\ \mathrm{N} \\
&= \boxed{36\,180\ \mathrm{kN}}
\end{aligned}
$$

### Q4.4

#### Solution

Pour le même volume, la force centrifuge sur les boues atteint **36 180 kN**, contre **30 200 kN** sur l’eau. L’écart est de 5 980 kN. Les particules plus denses que l’eau se concentrent contre la paroi du bol. La vis les racle et les évacue tandis que l’eau sort à l’autre extrémité. **La centrifugation augmente la siccité des boues.**

## Partie 5 — Peut-on valider l’implantation d’une torchère ?

### Q5.1

#### Solution

D’après le DT8, le rayon extérieur $R=D/2$ vaut 0,750 m. L’épaisseur de 0,010 m donne un rayon intérieur $r=R-E_p$ de 0,740 m. Le volume d’inox est la différence des volumes des deux cylindres de hauteur 7 m.

$$
\begin{aligned}
V &= \pi H(R^2-r^2) \\
&= 7\pi(0{,}750^2-0{,}740^2)\ \mathrm{m^3} \\
&\approx \boxed{0{,}328\ \mathrm{m^3}}
\end{aligned}
$$

### Q5.2

#### Solution

Avec le volume arrondi au millième de mètre cube et la masse volumique de l’inox 316,

$$
\begin{aligned}
m_{\text{fût}} &= \rho_{\text{inox}}V \\
&\approx 8\,000\times 0{,}328\ \mathrm{kg} \\
&= \boxed{2\,624\ \mathrm{kg}}
\end{aligned}
$$

On ajoute les 1 250 kg d’équipements. En supposant une répartition uniforme du poids entre les quatre cornières,

$$
\begin{aligned}
P_c &= \frac{(m_{\text{fût}}+m_{\text{équipements}})g}{4} \\
&\approx \frac{(2\,624+1\,250)\times 9{,}81}{4}\ \mathrm{N} \\
&\approx \boxed{9\,501\ \mathrm{N}}
\end{aligned}
$$

La dalle reçoit donc environ **38,0 kN** de la torchère équipée.

### Q5.3

#### Solution

La dalle rectangulaire transmet au sol le poids total de l’installation, dalle comprise.

$$
\begin{aligned}
S &= L\ell \\
&= 4{,}00\times 2{,}50\ \mathrm{m^2} \\
&= \boxed{10\ \mathrm{m^2}}
\end{aligned}
$$

$$
\begin{aligned}
\sigma_{\text{sol}} &= \frac{P_{\text{total}}}{S} \\
&= \frac{200\,000}{10}\ \mathrm{Pa} \\
&= 20\,000\ \mathrm{Pa} \\
&= \boxed{0{,}020\ \mathrm{MPa}}
\end{aligned}
$$

La contrainte moyenne représente un cinquième de la contrainte admissible de 0,10 MPa. **Le sol supporte donc la charge.**

### Q5.4

#### Solution

En cas d’excédent que le stockage et la réinjection ne peuvent absorber, la combustion du méthane produit du CO₂ et de l’eau. Elle réduit l’impact climatique par rapport au rejet direct du méthane, gaz à effet de serre plus puissant à masse égale.

**L’implantation sur la dalle existante est retenue dans le cadre de l’étude.** Le sol satisfait au critère de compression. La capacité de la dalle à reprendre les quatre charges d’environ 9,5 kN est admise dans le corrigé fourni. Aucune résistance admissible de la dalle elle-même n’est donnée pour la vérifier séparément.

## Partie enseignement spécifique — Systèmes d’information et numérique

La production de biogaz dépend de la température du digesteur. La plage de fonctionnement recherchée va de 35 à 37 °C. La mesure de la sonde est affichée sur place et transmise à la supervision.

## Partie A — Comment maîtriser la température au sein du digesteur pour garantir son bon fonctionnement ?

### QA.1

#### Solution

Sur le DRS1, les trois fonctions sont **acquérir** (sonde PT100), **traiter** (pont de Wheatstone, amplification, filtrage et conversion analogique-numérique) et **communiquer** (transmission sur le bus et affichage local).

| Flux | Emplacement | Nature de l’information |
|---|---|---|
| F1 | Entrée de la PT100 | Grandeur physique, température du digesteur |
| F2 | De la PT100 au pont | Information analogique portée par la résistance de la sonde |
| F3 | Du filtre au convertisseur analogique-numérique (CAN) | Tension analogique conditionnée |
| F4 | Sortie du CAN | Information numérique sur 15 bits |

Le DRS1 corrigé porte la mention « tension analogique » en F2. **Au repère F2, placé avant le pont, le DRS2 demande une résistance en ohms.** La tension analogique qui traduit sa variation apparaît en sortie du pont.

### QA.2

#### Solution

Les extrémités des caractéristiques du DTS2 donnent les valeurs suivantes pour le **DRS2**.

| Flux | Minimum | Maximum | Unité |
|---|---:|---:|---|
| F1 | −50 | 400 | °C |
| F2 | ≈ 80 | ≈ 255 | Ω |
| F3 | 0 | 5 | V |
| F4 | 0 | 32 767 | Sans unité |

Les 15 bits offrent 32 768 codes à partir de zéro. Le code maximal est donc

$$
\begin{aligned}
C_{\max} &= 2^N-1 \\
&= 2^{15}-1 \\
&= \boxed{32\,767}
\end{aligned}
$$

### QA.3

#### Solution

**DRS3 complété à partir du DTS3**

| Composant | Entrée | Sortie |
|---|---|---|
| Amplificateur | Relevé n° 3 | Relevé n° 1 |
| Filtre **passe-bas** | Relevé n° 1 | Relevé n° 2 |

Le signal passe de quelques millivolts à quelques volts en conservant ses fluctuations. Le filtre atténue ensuite les variations rapides tout en conservant l’évolution lente de la tension.

### QA.4

#### Solution

Le DTS2 répartit l’étendue de tension du CAN entre les codes extrêmes.

$$
\begin{aligned}
q &= \frac{U_{\max}-U_{\min}}{2^N-1} \\
&= \frac{5\,000}{32\,767}\ \mathrm{mV} \\
&\approx \boxed{0{,}1526\ \mathrm{mV}}
\end{aligned}
$$

### QA.5

#### Solution

La suite de l’énoncé fixe $q$ à 0,16 mV, soit $1{,}6\times10^{-4}\ \mathrm{V}$. L’étendue de température vaut 450 °C pour une variation de tension de 5 V.

$$
\begin{aligned}
R &= q\,\frac{T_{\max}-T_{\min}}{U_{\max}-U_{\min}} \\
&= 1{,}6\times10^{-4}\times\frac{400-(-50)}{5-0}\ {}^\circ\mathrm{C} \\
&= \boxed{0{,}0144\ {}^\circ\mathrm{C}}
\end{aligned}
$$

La valeur de 0,018 °C du corrigé fourni correspond à un quantum de 0,20 mV.

### QA.6

#### Solution

**Les deux exigences du DTS4 sont satisfaites.** La résolution de 0,0144 °C est plus fine que les 0,02 °C demandés. Le temps de réponse à 90 % de la sonde (DTS1) est de 21 s, inférieur aux 30 s exigées.

## Partie B — Comment garantir la transmission des informations et la sécurité du site ?

### QB.1

#### Solution

Le DTS4 exige un débit **strictement supérieur à 10 kbit/s**. L’installation doit couvrir au moins 200 m et convenir à la zone ATEX 0. La colonne PROFIBUS-PA du DTS5 indique une portée maximale de **1 900 m**, un débit de **31,2 kbit/s** et la mention **zone 0, II 1G**. Ce choix satisfait les trois critères du dossier.

### QB.2

#### Solution

La décomposition de 89 en puissances de deux est $64+16+8+1$. Sur sept bits,

$$
\boxed{(89)_{10}=(1011001)_2}
$$

Le DRS4 place le poids faible à gauche.

| Poids du commutateur | 1 | 2 | 4 | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|---|---|
| Position | ON | OFF | OFF | ON | ON | OFF | ON |

Il faut aussi sélectionner **HW** (position basse de SW/HW) et **ADDR ACTIVE sur ON** (position haute).

### QB.3

#### Solution

Au débit $D$ de 31,25 kbit/s indiqué sur le DTS6, la durée d’un bit est

$$
\begin{aligned}
t_b &= \frac{1}{D} \\
&= \frac{1}{31\,250}\ \mathrm{s} \\
&= \boxed{32\ \mu\mathrm{s}}
\end{aligned}
$$

Un bit de départ, huit bits de données, un bit de parité et un bit d’arrêt occupent **11 temps de bit par octet**. Pour les 14 octets du DTS7 transmis à la suite,

$$
\begin{aligned}
N_{\text{bits}} &= 14\times(1+8+1+1) \\
&= 154 \\
t_{\text{trame}} &= N_{\text{bits}}\,t_b \\
&= 154\times32\ \mu\mathrm{s} \\
&= \boxed{4{,}928\ \mathrm{ms}}
\end{aligned}
$$

Les 13 bits par octet du barème proviennent d’une erreur d’addition. Le chronogramme du DRS5 confirme le décompte de 11.

### QB.4

#### Solution

Le capteur émet la réponse. Le troisième octet, **SA**, contient donc son adresse `0x59`, soit `01011001` en binaire sur huit bits. Le bit de poids faible part en premier. Les quatre bits à 1 donnent une parité paire avec un bit de parité nul.

| Départ | D0 | D1 | D2 | D3 | D4 | D5 | D6 | D7 | Parité | Arrêt |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 0 | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 1 |

Sur le DRS5, **D0, D3, D4 et D6** sont au niveau haut. Les quatre autres cases de données sont au niveau bas.

### QB.5

#### Solution

Les octets 5 à 12 forment le champ de données PDU. La table du DTS8 donne la correspondance suivante.

| Hexadécimal | 30 | 33 | 36 | 2C | 31 | 34 | B0 | 43 |
|---|---|---|---|---|---|---|---|---|
| Caractère | 0 | 3 | 6 | , | 1 | 4 | ° | C |

La chaîne `036,14°C` indique une température de **36,14 °C**.

### QB.6

#### Solution

**La liaison PROFIBUS-PA convient à la transmission des mesures du digesteur.** Sa portée et son débit couvrent les besoins. La trame identifie le capteur et restitue une température comprise entre 35 et 37 °C. Le matériel prévu pour la zone ATEX 0 répond à l’exigence de sécurité du site indiquée dans le DTS4.

## Partie C — Comment le traitement des informations délivrées par les capteurs permet-il d’optimiser la surveillance ?

### QC.1

#### Solution

**DRS6, correspondance avec le diagramme de séquence du DTS9**

| Ligne | Instruction Python | Messages | Rôle |
|---|---|---|---|
| 12 | `alarmes = [0, 0, 0, 0]` | 1 | Initialisation des quatre états |
| 134 | `read_data_digesteur()` | 2, 3 et 4 | Lecture des relevés de la dernière heure et calcul des variations de température |
| 135 | `check_alarms()` | 5, 6, 7 et 8 | Tests et mise à jour des quatre alarmes |
| 136 | `write_data_alarmes_digesteur()` | 9 | Écriture des états dans la table `alarmes_digesteur` |

Le barème attribue le message 4 à la ligne 135. Le commentaire du script imprimé sur le DRS6 attribue le calcul des variations à la ligne 134.

### QC.2

#### Solution

Dans `check_alarms()`, l’alarme basse `alarm_Tinf` occupe le deuxième élément de la liste, d’indice 1. Le bloc du DRS7, avec la ligne 86 déjà fournie, devient

```python
if T < T_sinf:
    alarmes[1] = 1
else:
    alarmes[1] = 0
```

**L’alarme est active strictement en dessous de 35,1 °C.** Elle vaut zéro dès que la mesure atteint ce seuil.

### QC.3

#### Solution

À raison d’un enregistrement toutes les 5 minutes, chaque capteur fournit 12 relevés par heure. On note $f$ cette fréquence horaire et $d$ la durée en jours. Pour $n$ capteurs et $b$ octets par relevé, le volume utile est

$$
\begin{aligned}
V &= n\,b\,f\times 24\,d \\
&= 320\times 10\times 12\times 24\times 30\ \text{octets} \\
&= 27\,648\,000\ \text{octets} \\
&= \boxed{27{,}648\ \mathrm{Mo}}
\end{aligned}
$$

On compte un million d’octets par Mo, hors espace de gestion de la base.

### QC.4

#### Solution

La supervision relève la température, la hauteur de boues et la pression toutes les 10 s. Chaque minute, le script contrôle les seuils de température de 35,1 et 36,9 °C ainsi que les variations absolues sur 5 min et sur 1 h, limitées respectivement à 0,2 et 0,8 °C. Les quatre états d’alarme sont enregistrés et peuvent être affichés à l’opérateur.

**L’installation permet de détecter les dépassements et les dérives de température.** La conservation locale des relevés de l’ensemble des capteurs toutes les 5 min ne demande qu’environ **28 Mo** sur 30 jours avant archivage externe.

## Bilan

Les boues activées tiennent sur le terrain de la Feyssine. La digestion et la valorisation des boues abaissent le bilan annuel de **391 338 kg éq. CO₂**. La centrifugation sépare les phases et le sol peut supporter la dalle équipée.

La chaîne de température satisfait aux exigences de résolution et de rapidité. La trame du capteur d’adresse 89 transmet **36,14 °C**. La supervision complète cette mesure ponctuelle par le suivi de son évolution et par l’enregistrement des alarmes.
