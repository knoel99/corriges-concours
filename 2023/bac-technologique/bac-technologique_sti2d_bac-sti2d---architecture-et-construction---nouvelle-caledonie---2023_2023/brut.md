# Bac technologique STI2D — Architecture et construction — Nouvelle-Calédonie 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3d717e436f11b3f42631b3807f36dfb37cbf5ab3#diff-39ba8f80895592fff5aded22f59c38d85516a8d5f473eaacf1329ad9a3fc96e2) |

## Présentation du sujet

L'épreuve 2I2D d'architecture et construction dure 4 heures. Elle étudie le centre de tri multiflux de Morsbach. La partie commune, sur 12 points, porte sur la collecte, la cadence de tri, la communication des automates et la production photovoltaïque. La partie spécifique, sur 8 points, vérifie une poutre de la structure porteuse des convoyeurs et dimensionne l'appui d'un poteau. Les deux parties sont indépendantes.

## Partie commune — Le centre de tri multiflux

## Partie 1 — La collecte multiflux simultanée présente-t-elle un intérêt environnemental ?

### Q1.1

#### Solution

D'après DT2, la masse annuelle est le produit de la masse quotidienne $m_j$, du nombre $d$ de jours de collecte par semaine et du nombre $s$ de semaines. La masse de chaque catégorie est le produit du total par son taux $t_i$.

$$
M_{\mathrm{an}} = m_j d s
$$

$$
M_i = t_i M_{\mathrm{an}}
$$

| Désignation sur le DR1 | Détail du calcul | Taux | Masse annuelle |
|---|---:|---:|---:|
| Total | $760 \times 5 \times 52$ | 100 % | **197 600 t/an** |
| Déchets verts | $197\,600 \times 0{,}26$ | 26 % | **51 376 t/an** |
| Déchets recyclables | $197\,600 \times 0{,}34$ | 34 % | **67 184 t/an** |
| Déchets résiduels | $197\,600 \times 0{,}40$ | 40 % | **79 040 t/an** |

### Q1.2

#### Solution

Dans le diagramme de contexte, la liaison de l'usine de méthanisation vers le camion est libellée « alimente en biométhane ». **Le carburant du camion de collecte multiflux est le biométhane.**

### Q1.3

#### Solution

On lit les hauteurs des barres 1 et 2 de DT3 de part et d'autre de l'axe zéro. Le total est la somme algébrique des contributions du transport et de la production. Les valeurs de transport sont des lectures graphiques.

| Collecte | Phase de transport | Phase de production | Total sur le cycle de vie |
|---|---:|---:|---:|
| Classique (1) | $\simeq 1{,}95 \times 10^6$ | $0$ | **$\simeq 1{,}95 \times 10^6$** |
| Multiflux (2) | $\simeq 0{,}42 \times 10^6$ | $-1{,}25 \times 10^6$ | **$\simeq -0{,}83 \times 10^6$** |

Toutes les valeurs sont exprimées en équivalents jours d'un Européen moyen pour les 50 ans de la simulation. La contribution de la production multiflux est fournie dans le DR1.

### Q1.4

#### Solution

**La collecte multiflux est avantageuse pour l'indicateur d'énergie non renouvelable étudié.** La simulation donne environ 0,42 million d'équivalents jours pour le transport multiflux, contre 1,95 million pour le transport classique. Le regroupement des trois flux en une tournée et l'utilisation d'un carburant renouvelable font partie du scénario multiflux. Le crédit attribué à sa phase de production rend son bilan net négatif dans le modèle.

## Partie 2 — L'exigence de cadence du centre de tri multiflux est-elle vérifiée ?

### Q2.1

#### Solution

Le rayon $R$ est la moitié du diamètre de $0{,}50\ \mathrm{m}$, soit $0{,}25\ \mathrm{m}$. Le volume du modèle sphérique est donné par

$$
V = \frac{4\pi R^3}{3}
$$

$$
V = \frac{4\pi(0{,}25\ \mathrm{m})^3}{3}
$$

$$
\boxed{V \simeq 0{,}065\ \mathrm{m^3}}
$$

### Q2.2

#### Solution

Avec le nombre théorique $N_{\mathrm{th}}$ de 1 384 sacs fourni par le sujet, le nombre de sacs après une majoration de taux $t$ vaut

$$
N = N_{\mathrm{th}}(1+t)
$$

$$
N = 1\,384 \times 1{,}25
$$

$$
\boxed{N = 1\,730\ \text{sacs}}
$$

Pour le calcul de cadence, l'énoncé fixe ensuite la capacité de référence à 1 800 sacs.

### Q2.3

#### Solution

Sur la figure 2, deux sacs orange successifs sont espacés de $d=1{,}5\ \mathrm{m}$. Pour faire passer un sac orange toutes les 5 secondes sur une ligne, il faut parcourir cette distance pendant l'intervalle $\Delta t$ entre deux passages.

$$
v_{\min} = \frac{d}{\Delta t}
$$

$$
v_{\min} = \frac{1{,}5\ \mathrm{m}}{5\ \mathrm{s}}
$$

$$
\boxed{v_{\min} = 0{,}30\ \mathrm{m\cdot s^{-1}}}
$$

### Q2.4

#### Solution

Le modèle 1 de DT5, NORD SK 9052.1 AZBH 132 LH/4 TF, est celui indiqué sur la figure 2. Pour un pas $p$ de $0{,}510\ \mathrm{m}$ et une vitesse de sortie $n$ en tours par minute, la vitesse d'avance en mètres par seconde s'obtient par

$$
v = \frac{pn}{60}
$$

Pour 37 tours par minute, le modèle 1 donne la vitesse annoncée par DT5.

$$
v_1 = \frac{0{,}510 \times 37}{60}\ \mathrm{m\cdot s^{-1}}
$$

$$
v_1 = 0{,}3145\ \mathrm{m\cdot s^{-1}}
$$

Il dépasse la vitesse minimale de $0{,}30\ \mathrm{m\cdot s^{-1}}$. **Le modèle 1 est conforme.** Le modèle 2, à $0{,}2295\ \mathrm{m\cdot s^{-1}}$, est sous le seuil.

## Partie 3 — La communication avec les chaînes de tri est-elle vérifiée ?

### Q3.1

#### Solution

Une trappe ouverte laisse tomber le sac qui passe à son aplomb vers son convoyeur de réception. **La fermeture générale place les cinq chaînes dans un état initial connu et évite une chute prématurée vers un mauvais bac.** Après détection, la trappe voulue s'ouvre sur commande.

### Q3.2

#### Solution

Le bloc du poste de contrôle du DT6 attribue l'adresse de diffusion générale à toutes les chaînes. **Inscrire 00 dans le champ « adresse » du DR2**, soit 0x00 en hexadécimal. La donnée 0x15 commande la fermeture générale.

### Q3.3

#### Solution

Dans DT6, l'adresse 0x30 désigne la chaîne 3 et la donnée 0x01 commande l'ouverture de la trappe orange. Le tableau du DR2 se remplit ainsi.

| Champ | Réponse |
|---|---|
| N° de chaîne de tri concerné | **3** |
| Trappe associée | **Trappe des sacs orange** |
| Sens de manœuvre de la trappe | **Ouverture** |
| Objectif de tri atteint | **Oui**, le sac détecté est orange. |

### Q3.4

#### Solution

L'envoi comprend un bit de départ, huit bits de données, un bit de parité et un bit d'arrêt.

$$
N_{\mathrm{bits}} = 1+8+1+1
$$

$$
\boxed{N_{\mathrm{bits}} = 11}
$$

Sur le DR3, **entourer les huit cases de l'« octet à transmettre (donnée) »**, du bit 0 au bit 7, immédiatement après le bit de départ et avant la parité.

### Q3.5

#### Solution

La durée d'émission d'un bit lue sur le DR3 est **104,16 µs**. Chaque intervalle transmet un bit, donc le débit $D$ est l'inverse de cette durée $T_b$.

$$
D = \frac{1}{T_b}
$$

$$
D = \frac{1}{104{,}16\times 10^{-6}\ \mathrm{s}}
$$

$$
\boxed{D \simeq 9{,}60\times 10^3\ \mathrm{bit\cdot s^{-1}}}
$$

**Le résultat est conforme aux 9 600 bauds configurés**, à la précision de lecture près, puisqu'ici un symbole transporte un bit.

### Q3.6

#### Solution

La durée d'émission de l'octet avec ses bits d'encadrement vaut

$$
T_{\mathrm{octet}} = N_{\mathrm{bits}} T_b
$$

$$
T_{\mathrm{octet}} = 11 \times 104{,}16\ \mathrm{\mu s}
$$

$$
\boxed{T_{\mathrm{octet}} \simeq 1{,}146\ \mathrm{ms}}
$$

### Q3.7

#### Solution

Sur le DR3, les deux seuls bits de données à 1 sont les bits 0 et 4. Le nombre de 1 est déjà pair. **Le bit de parité vaut 0.** Prolonger le niveau bas jusqu'à la fin de son intervalle et passer au niveau haut au début du bit d'arrêt.

### Q3.8

#### Solution

La figure 4 donne l'ordre d'émission du bit 0 au bit 7. Le tableau du DR3 demande l'ordre inverse, du poids fort au poids faible.

| Bit 7 | Bit 6 | Bit 5 | Bit 4 | Bit 3 | Bit 2 | Bit 1 | Bit 0 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |

Chaque groupe de quatre bits 0001 donne le chiffre hexadécimal 1.

$$
\boxed{(0001\,0001)_2 = (11)_{16}}
$$

### Q3.9

#### Solution

**La donnée 0x11 commande la fermeture de la trappe des sacs orange** d'après DT6. Pour la chaîne 3, cela correspond au bloc 3.1. Cette fermeture empêche le sac bleu de tomber dans le bac orange. L'ordre d'ouverture de la trappe bleue serait 0x03.

Le débit est conforme et l'octet décodé correspond à une commande attendue. **La transmission est cohérente sur l'exemple étudié.** Le DR3 permet de calculer le bit de parité attendu, mais laisse sa valeur reçue inconnue. La parité permet de détecter une altération isolée parmi les bits de données et de parité. Un nombre pair d'inversions dans ces bits conserve la parité.

## Partie 4 — Les intérêts économiques et environnementaux des panneaux photovoltaïques sont-ils justifiés ?

### Q4.1

#### Solution

Le DR4 se complète dans l'ordre suivant.

| Emplacement | Réponse |
|---|---|
| Énergie d'entrée | Rayonnement solaire (énergie lumineuse) |
| Premier convertisseur | Panneaux photovoltaïques standard, rendement **15 %** d'après DT7 |
| Flux en sortie des panneaux | Énergie électrique en courant continu (DC) |
| Deuxième conversion | Convertir l'énergie électrique du continu en alternatif |
| Deuxième convertisseur | **Onduleur**, rendement **96 %** |
| Flux en sortie de l'onduleur | Énergie électrique en courant alternatif (AC) vers le réseau Enedis |

**Le compteur mesure l'énergie électrique injectée sur le réseau en kWh**, ce qui permet de facturer la revente. Les deux convertisseurs sont en série.

$$
\eta_{\mathrm{global}} = \eta_{\mathrm{PV}}\eta_{\mathrm{ond}}
$$

$$
\eta_{\mathrm{global}} = 0{,}15 \times 0{,}96
$$

$$
\boxed{\eta_{\mathrm{global}} \simeq 14{,}4\ \%}
$$

### Q4.2

#### Solution

La ligne « Annual » de la colonne « AC Energy » de DT8 donne **48 575 kWh par an**. Avec le prix de vente unitaire $p$, la recette annuelle $R_{\mathrm{an}}$ vaut

$$
R_{\mathrm{an}} = E_{\mathrm{AC,an}}p
$$

$$
R_{\mathrm{an}} = 48\,575 \times 0{,}19\,\text{EUR/an}
$$

**La recette annuelle est de 9 229,25 €.** Le retour simple sur l'investissement initial $I_0$ se calcule par

$$
t_{\mathrm{retour}} = \frac{I_0}{R_{\mathrm{an}}}
$$

$$
t_{\mathrm{retour}} = \frac{150\,000}{9\,229{,}25}\,\text{ans}
$$

$$
\boxed{t_{\mathrm{retour}} \simeq 16{,}3\,\text{ans}}
$$

### Q4.3

#### Solution

Avec le facteur d'émission $f_{\mathrm{CO_2}}$ fourni de $0{,}080\ \mathrm{kg/kWh}$, l'économie annuelle estimée est

$$
m_{\mathrm{CO_2}} = E_{\mathrm{AC,an}} f_{\mathrm{CO_2}}
$$

$$
m_{\mathrm{CO_2}} = 48\,575 \times 0{,}080\ \mathrm{kg/an}
$$

$$
\boxed{m_{\mathrm{CO_2}} \simeq 3{,}89\ \mathrm{t/an}}
$$

### Q4.4

#### Solution

**Sur le plan économique, la revente couvre l'investissement au bout d'environ 16,3 ans** si la production et le tarif restent constants, avec les seules dépenses chiffrées par le sujet. L'intérêt économique dépend donc d'une durée d'exploitation suffisante. **Sur le plan environnemental, la production annuelle simulée évite environ 3,89 t de CO₂** selon le facteur d'émission donné.

## Partie spécifique — Architecture et construction

## Partie A — Le dimensionnement de la poutre métallique B2 est-il conforme aux conditions de sécurité ?

### QA.1

#### Solution

Le diagramme des moments de DTS1 et la ligne IPE 120 de DTS2 donnent

$$
|M_{fGz}|_{\max} = 1{,}71 \times 10^6\ \mathrm{N\cdot mm}
$$

$$
\mu_{Gz} = 43\,800\ \mathrm{mm^3}
$$

La contrainte maximale en flexion s'obtient par

$$
|\sigma_f|_{\max} = \frac{|M_{fGz}|_{\max}}{\mu_{Gz}}
$$

$$
|\sigma_f|_{\max} = \frac{1{,}71 \times 10^6}{43\,800}\ \mathrm{MPa}
$$

$$
\boxed{|\sigma_f|_{\max} \simeq 39{,}0\ \mathrm{MPa}}
$$

### QA.2

#### Solution

Le coefficient de sécurité $C_s$ est le rapport entre la limite élastique de l'acier et la plus grande contrainte de flexion calculée.

$$
C_s = \frac{R_e}{|\sigma_f|_{\max}}
$$

$$
C_s = \frac{235 \times 43\,800}{1{,}71 \times 10^6}
$$

$$
\boxed{C_s \simeq 6{,}02}
$$

**Le minimum de 3 est respecté.**

### QA.3

#### Solution

La portée $l$ vaut 8 000 mm. La flèche maximale admissible vaut

$$
f_{\mathrm{adm}} = \frac{l}{500}
$$

$$
f_{\mathrm{adm}} = \frac{8\,000}{500}\ \mathrm{mm}
$$

$$
\boxed{f_{\mathrm{adm}} = 16\ \mathrm{mm}}
$$

DTS1 indique une flèche maximale de **16,7 mm**. Elle dépasse 16 mm de 0,7 mm. **La poutre échoue au critère de déformation.**

### QA.4

#### Solution

**Remplacer l'IPE 120 par un profilé de plus grand moment quadratique selon l'axe $Gz$, par exemple un IPE 140.** D'après DTS2, ce profilé augmente la rigidité en flexion $EI_{Gz}$ et réduit la flèche à sollicitations comparables. Le choix définitif se vérifie en reprenant le modèle avec la nouvelle section.

## Partie B — Comment justifier une semelle isolée sous le poteau B3 ?

### QB.1

#### Solution

La demi-poutre représente 4 m de profilé. Pour une masse linéaire $m_\ell$ et une longueur $L$, le poids propre vaut

$$
P = m_\ell L g
$$

On reporte les résultats dans le DRS1 en prenant les 1 088 N de charges diverses déjà affectées à B3. Les charges d'exploitation sont nulles dans le modèle.

| Liste des charges | Calcul | Charges permanentes (N) | Charges d'exploitation (N) |
|---|---:|---:|---:|
| Charges diverses | Valeur du DRS1 | 1 088 | 0 |
| Poids propre de la demi-poutre B2 | $10{,}4 \times 4 \times 9{,}81$ | 408,10 | 0 |
| Poids propre du poteau B3 | $26{,}2 \times 1{,}5 \times 9{,}81$ | 385,53 | 0 |
| Somme | | **1 881,63** | **0** |

$$
N_u = 1{,}35G + 1{,}5Q
$$

$$
N_u \simeq 1{,}35 \times 1\,881{,}63\ \mathrm{N}
$$

$$
\boxed{N_u \simeq 2\,540\ \mathrm{N}}
$$

### QB.2

#### Solution

Pour cette question et la suite, on adopte **2 300 N**, la valeur fixée par l'énoncé en B.2. La section du profilé HE 120 B dans DTS3 vaut $34\ \mathrm{cm^2}$, soit $3\,400\ \mathrm{mm^2}$.

$$
\sigma_{\mathrm{pied\,B3}} = \frac{N_u}{S}
$$

$$
\sigma_{\mathrm{pied\,B3}} = \frac{2\,300}{3\,400}\ \mathrm{N/mm^2}
$$

$$
\boxed{\sigma_{\mathrm{pied\,B3}} \simeq 0{,}676\ \mathrm{MPa}}
$$

**L'appui direct dépasse la portance de $0{,}10\ \mathrm{MPa}$.** On peut répartir l'effort sur une surface plus grande avec une semelle isolée ou reprendre l'appui sur une couche de sol de portance suffisante.

### QB.3

#### Solution

La pression moyenne sous la semelle doit respecter

$$
\frac{N_u}{S} \le q_{\mathrm{sol}}
$$

La surface minimale est obtenue à l'égalité.

$$
S_{\min} = \frac{N_u}{q_{\mathrm{sol}}}
$$

$$
S_{\min} = \frac{2\,300\ \mathrm{N}}{0{,}10\ \mathrm{N/mm^2}}
$$

$$
\boxed{S_{\min} = 23\,000\ \mathrm{mm^2}}
$$

**Il faut une surface d'appui d'au moins $230\ \mathrm{cm^2}$.**

### QB.4

#### Solution

DTS3 donne une hauteur et une largeur extérieures de 120 mm pour le HE 120 B. Pour une semelle carrée de côté $a$, la surface vaut $a^2$.

$$
a_{\min} = \sqrt{S_{\min}}
$$

$$
a_{\min} = \sqrt{23\,000}\ \mathrm{mm}
$$

$$
\boxed{a_{\min} \simeq 151{,}7\ \mathrm{mm}}
$$

On peut retenir **une semelle carrée de 160 mm de côté**. Dans le modèle du sujet, la contrainte moyenne sous cette semelle vaut

$$
\sigma_{\mathrm{sol}} = \frac{N_u}{a^2}
$$

$$
\sigma_{\mathrm{sol}} = \frac{2\,300}{160^2}\ \mathrm{N/mm^2}
$$

$$
\sigma_{\mathrm{sol}} \simeq 0{,}090\ \mathrm{MPa}
$$

**La portance du sol de $0{,}10\ \mathrm{MPa}$ est respectée pour ces dimensions en plan.**

## Bilan

- La collecte multiflux réduit la consommation d'énergie non renouvelable dans les scénarios étudiés. Le motoréducteur de la figure 2 satisfait la vitesse imposée sur une ligne.
- Le décodage confirme l'ouverture de la trappe orange pour le sac orange et la fermeture de cette trappe dans l'exemple du sac bleu.
- L'installation photovoltaïque produit 48 575 kWh/an en simulation. La revente donne un retour simple d'environ 16,3 ans et la production correspond à environ 3,89 t de CO₂ évitées par an.
- L'IPE 120 satisfait le critère de résistance en flexion. Sa flèche dépasse la limite. Sous B3, l'appui direct dépasse la portance du sol et une semelle carrée de 160 mm de côté satisfait le critère de pression du modèle avec l'effort imposé en B.2.
