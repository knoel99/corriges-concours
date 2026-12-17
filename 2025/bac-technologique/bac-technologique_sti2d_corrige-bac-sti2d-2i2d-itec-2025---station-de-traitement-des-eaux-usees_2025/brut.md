# Bac technologique STI2D — Corrigé — Bac STI2D 2I2D ITEC 2025 - Station de traitement des eaux usées 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/69dae2e6f6b7281e6a8c72c73a7b3eca96ba2e6e#diff-b47f94ed4aa0634f8bf1cdb54e779a08566807e655f00653a290ab728dab3e61) |

## Présentation du sujet

La station de traitement des eaux usées (STEU) de la Feyssine doit soulager celle de Saint-Fons et valoriser les boues produites. La partie commune étudie le choix du procédé, le bilan carbone, la surveillance des personnels, la centrifugation et l’implantation d’une torchère. La partie ITEC porte sur le dégrilleur qui retient les déchets de plus de 5 cm à l’entrée de la station.

Les deux parties sont indépendantes. Sur les 4 h de l’épreuve, 2 h 30 sont prévues pour les 19 questions communes (12 points) et 1 h 30 pour les 15 questions spécifiques (8 points).

## Partie commune — Analyse des performances de la station de traitement des eaux usées de la Feyssine avec unité de méthanisation

## Partie 1 — Comment la station de la Feyssine permet de répondre aux besoins de la métropole ?

### Q1.1
#### Solution

De 2006 à 2010, la charge entrante en demande biochimique en oxygène sur cinq jours (DBO₅) dépasse chaque année la charge nominale du DT1. **Saint-Fons était saturée avant 2011.**

La métropole a gagné 100 000 habitants entre 2011 et 2021. Il fallait accroître la capacité de traitement pour absorber cette croissance et maintenir la conformité des rejets. Après la mise en service de la Feyssine en 2011, la charge reçue à Saint-Fons repasse sous le seuil nominal.

### Q1.2
#### Solution

D’après le plan DT3, **le site satisfait aux quatre exigences d’implantation du DT2.**

- **Accès.** Le boulevard périphérique à deux fois deux voies permet l’accès des semi-remorques.
- **Milieu récepteur.** Le Rhône borde le terrain et peut recevoir les eaux traitées.
- **Collecte.** Le collecteur d’égout passe à proximité du site, ce qui facilite le raccordement. Une implantation en point bas favorise l’écoulement gravitaire.
- **Environnement direct.** La station se trouve entre les parcs de la Feyssine et de Crépieux-Charmilles, à l’écart des habitations. Cela limite les nuisances pour les riverains.

### Q1.3
#### Solution

Avec la capacité $N$ de 300 000 équivalents-habitants et la masse $M$ de 17 100 kg de DBO₅ éliminée, on applique les coefficients unitaires du DT4.

$$
\begin{aligned}
S_{\text{roseaux}} &= s_{\text{roseaux}}N \\
&= 10\times 300\,000\ \mathrm{m^2} \\
&= \boxed{3\,000\,000\ \mathrm{m^2}}.
\end{aligned}
$$

Cette surface représente 300 ha.

$$
\begin{aligned}
E_{\text{boues activées}} &= e_{\text{boues activées}}M \\
&= 3{,}2\times 17\,100\ \mathrm{kWh} \\
&= \boxed{54\,720\ \mathrm{kWh}}.
\end{aligned}
$$

$$
\begin{aligned}
I_{\text{biofiltre}} &= c_{\text{biofiltre}}N \\
&= 2\,142\times 300\,000\ \text{euros} \\
&= \boxed{642\,600\,000\ \text{euros}}.
\end{aligned}
$$

**DR1 complété**

```text
Procédé         Surface (m²)  Énergie (kWh)  Coût (M€)
--------------  ------------  -------------  ---------
Roseaux            3 000 000          8 550        540
Boues activées       318 000         54 720       68,4
Biofiltre             75 000         76 950      642,6
```

### Q1.4
#### Solution

Le terrain offre 400 000 m². Le lit de roseaux demanderait 7,5 fois cette surface. Les deux autres procédés tiennent sur le site.

**On retient les boues activées à aération prolongée.** Elles occupent 318 000 m², consomment 22 230 kWh de moins que le biofiltre pour la même charge éliminée et demandent un investissement de 68,4 M€ contre 642,6 M€.

## Partie 2 — Comment la digestion des boues permet d’améliorer les performances d’une STEU dans une démarche de développement durable ?

### Q2.1
#### Solution

Le DT5 distingue les flux d’énergie qui franchissent la limite de chaque station.

- **Type 1, sans digestion.** La station reçoit de l’énergie électrique. Le schéma ne représente aucun flux énergétique sortant.
- **Type 2, avec digestion.** La station reçoit de l’énergie électrique et l’énergie chimique du gaz naturel fourni par GRDF. Elle livre au réseau l’énergie chimique du méthane issu du biogaz. En cas de surpression, la torchère dissipe une partie de l’énergie sous forme de chaleur.

La part de biogaz qui chauffe le digesteur circule à l’intérieur de la station.

### Q2.2
#### Solution

L’impact annuel de l’électricité est le produit de l’énergie consommée par le facteur d’émission. Pour le type 1, ligne (1) du DR2, on obtient

$$
\begin{aligned}
B_{\text{élec},1} &= E_{\text{élec},1}\,f_{\text{élec}} \\
&= 6\,160\,000\times 0{,}1 \\
&= \boxed{616\,000\ \text{kg éq. CO}_2\,\text{an}^{-1}}.
\end{aligned}
$$

### Q2.3
#### Solution

La production réinjectée évite des émissions comptées avec un signe négatif. L’énergie réinjectée de 5 296 000 kWh par an figure déjà à la ligne (4) du DR2. Pour reporter l’impact du type 2, inscrire **1 059 200** après le signe moins imprimé dans la case.

$$
\begin{aligned}
B_{\text{biogaz},2} &= E_{\text{réinjectée}}\,f_{\text{biogaz}} \\
&= 5\,296\,000\times(-0{,}2) \\
&= \boxed{-1\,059\,200\ \text{kg éq. CO}_2\,\text{an}^{-1}}.
\end{aligned}
$$

### Q2.4
#### Solution

Pour chaque station, on additionne les cinq impacts avec leur signe. Le DR2 donne les bilans en kilogrammes équivalent CO₂ par an.

```text
Poste                         Type 1      Type 2
-------------------------  ---------  ----------
(1) Électricité consommée    616 000     760 000
(2) Gaz naturel consommé           0   1 284 700
(3) Transport des boues       89 005       9 767
(4) Gaz réinjecté                  0  −1 059 200
(5) Fin de vie des boues     575 600    −106 000
-------------------------  ---------  ----------
Total annuel               1 280 605     889 267
```

$$
\begin{aligned}
\Delta B &= B_1-B_2 \\
&= 391\,338\ \text{kg éq. CO}_2\,\text{an}^{-1} \\
g &= \frac{\Delta B}{B_1}\times 100 \\
&\approx 30{,}6\,\%.
\end{aligned}
$$

**La digestion associée au séchage réduit le bilan carbone annuel de 30,6 %.** Sur le plan économique, la station peut vendre le biogaz et valoriser les boues séchées comme combustible. Pour les riverains, la digestion réduit les odeurs et le nombre d’allers-retours pour transporter les boues passe de 2 665 à 91.

## Partie 3 — Comment la maîtrise de l’information permet de garantir la sécurité des personnes ?

### Q3.1
#### Solution

Le masque `255.255.0.0` réserve 16 bits au réseau et laisse 16 bits pour les hôtes. On retire l’adresse du réseau `172.16.0.0` et celle de diffusion `172.16.255.255`.

$$
\begin{aligned}
N_{\text{hôtes}} &= 2^{16}-2 \\
&= \boxed{65\,534}.
\end{aligned}
$$

```text
Octet du DT6  Poids des bits à 1  Décimal
------------  ------------------  -------
10101100      128 + 32 + 8 + 4        172
00010000      16                       16
00110010      32 + 16 + 2              50
11001000      128 + 64 + 8            200
```

La borne n° 1 a pour adresse **`172.16.50.200`**.

### Q3.2
#### Solution

On peut attribuer **`172.16.50.201`** à la borne n° 2. Cette adresse appartient au réseau `172.16.0.0/16` et à la plage Wi-Fi du DT6, de `172.16.50.0` à `172.16.50.255`. Elle diffère de celle de la première borne et aucune autre affectation de cette adresse ne figure sur le schéma.

### Q3.3
#### Solution

La plage réservée offre 256 adresses pour les 150 bornes installées. Leur couverture permet aux détecteurs multigaz portés par les agents de transmettre leurs mesures à la supervision. **Le suivi en temps réel des expositions aux gaz nocifs permet d’alerter rapidement les personnels en danger.**

## Partie 4 — Comment justifier l’utilisation d’un séparateur de boues biologiques ?

### Q4.1
#### Solution

Les trois cases du DR3 se complètent dans le sens du transfert de puissance.

1. Du variateur de vitesse au moteur, l’énergie est **électrique**.
2. Du moteur au multiplicateur à arbres parallèles, l’énergie est **mécanique de rotation**.
3. Du multiplicateur au bol et à la vis conique, l’énergie est **mécanique de rotation**.

### Q4.2
#### Solution

Un tour correspond à $2\pi$ radians et une minute à 60 secondes. Avec $n$ en tours par minute, la vitesse angulaire vaut

$$
\begin{aligned}
\Omega_{\text{bol}} &= \frac{2\pi n}{60} \\
&= \frac{2\pi\times 2\,600}{60}\ \mathrm{rad\,s^{-1}} \\
&\approx \boxed{272\ \mathrm{rad\,s^{-1}}}.
\end{aligned}
$$

### Q4.3
#### Solution

Pour ce calcul, le sujet fixe la vitesse angulaire à $300\ \mathrm{rad\,s^{-1}}$. La masse des boues est le produit de leur masse volumique par le volume du bol. D’après le DT7,

$$
\begin{aligned}
F_{cb} &= \rho_{\text{boues}}V_{\text{bol}}R_{\text{bol}}\Omega_{\text{bol}}^2 \\
&= 1\,200\times 1\times 0{,}335\times 300^2\ \mathrm{N} \\
&= 36\,180\,000\ \mathrm{N} \\
&= \boxed{36\,180\ \mathrm{kN}}.
\end{aligned}
$$

### Q4.4
#### Solution

À volume égal, les boues subissent une force centrifuge de 36 180 kN contre 30 200 kN pour l’eau, soit 5 980 kN de plus. **Les particules plus denses que l’eau se concentrent contre la paroi du bol.** La vis conique racle et évacue les boues épaissies tandis que l’eau sort à l’autre extrémité. La siccité des boues augmente.

## Partie 5 — Peut-on valider l’implantation d’une torchère ?

### Q5.1
#### Solution

D’après le DT8, le fût a une hauteur de 7 m, un diamètre extérieur de 1,500 m et une épaisseur de 0,010 m. Les rayons extérieur et intérieur valent

$$
\begin{aligned}
R &= \frac{D}{2} \\
&= 0{,}750\ \mathrm{m} \\
r &= R-e \\
&= 0{,}740\ \mathrm{m}.
\end{aligned}
$$

On soustrait du volume du cylindre extérieur celui du cylindre intérieur.

$$
\begin{aligned}
V &= \pi H(R^2-r^2) \\
&= 7\pi(0{,}750^2-0{,}740^2)\ \mathrm{m^3} \\
&\approx \boxed{0{,}328\ \mathrm{m^3}}.
\end{aligned}
$$

### Q5.2
#### Solution

La masse volumique de l’inox 316 vaut $8\,000\ \mathrm{kg\,m^{-3}}$. Avec le volume arrondi de Q5.1, la masse du fût vaut

$$
\begin{aligned}
m_{\text{fût}} &= \rho V \\
&\approx 8\,000\times 0{,}328\ \mathrm{kg} \\
&= \boxed{2\,624\ \mathrm{kg}}.
\end{aligned}
$$

On ajoute les 1 250 kg d’équipements. En supposant une répartition uniforme du poids entre les quatre cornières,

$$
\begin{aligned}
P &= (m_{\text{fût}}+m_{\text{éq}})g \\
&\approx (2\,624+1\,250)\times 9{,}81\ \mathrm{N} \\
&\approx 38\,004\ \mathrm{N} \\
P_c &= \frac{P}{4} \\
&\approx \boxed{9\,501\ \mathrm{N}\ \text{par cornière}}.
\end{aligned}
$$

### Q5.3
#### Solution

Le sol reçoit le poids de toute la dalle équipée, soit 200 000 N. Les dimensions hors tout du DT8 donnent la surface d’appui, puis la contrainte moyenne.

$$
\begin{aligned}
S &= L\ell \\
&= 4{,}00\times 2{,}50\ \mathrm{m^2} \\
&= \boxed{10\ \mathrm{m^2}} \\
\sigma_{\text{sol}} &= \frac{P_{\text{dalle équipée}}}{S} \\
&= \frac{200\,000}{10}\ \mathrm{Pa} \\
&= 20\,000\ \mathrm{Pa} \\
&= \boxed{0{,}020\ \mathrm{MPa}}.
\end{aligned}
$$

La contrainte moyenne représente un cinquième de la contrainte admissible de 0,10 MPa. **Le sol peut supporter la dalle équipée.**

### Q5.4
#### Solution

En cas de surproduction, brûler le méthane excédentaire le transforme principalement en CO₂ et en eau. Le méthane ayant un pouvoir de réchauffement supérieur à celui du CO₂, **le torchage réduit l’impact climatique par rapport au rejet direct**.

**L’implantation sur la dalle existante est retenue dans le cadre de l’étude.** Le sol supporte la charge totale. La dalle doit reprendre environ 9,5 kN à chaque appui. Sa résistance locale sous les cornières reste une hypothèse, faute de valeur admissible fournie pour la dalle.

## Enseignement spécifique — Innovation technologique et éco-conception

## Partie A — Comment minimiser l’impact écologique du matériau choisi ?

### QA.1
#### Solution

**L’acier inoxydable présente la plus faible empreinte carbone.** Le DTS3 indique, par rapport à l’inox, un surcroît de 59 % pour l’alliage nickel-chrome et de 54 % pour le superalliage à base de nickel.

Le transport et l’élimination sont négligeables. Hors recyclage, l’impact de la poche en inox vaut

$$
\begin{aligned}
I_0 &= I_{\text{matériau}}+I_{\text{fabrication}}+I_{\text{utilisation}} \\
&= (580+112+753)\ \text{kg de CO}_2 \\
&= \boxed{1\,445\ \text{kg de CO}_2}.
\end{aligned}
$$

Le recyclage permet d’éviter 393 kg de CO₂. L’impact net tombe à 1 052 kg de CO₂.

$$
\begin{aligned}
g_{\text{recyclage}} &= \frac{I_0-I_{\text{net}}}{I_0}\times 100 \\
&= \frac{393}{1\,445}\times 100 \\
&\approx \boxed{27{,}2\,\%}.
\end{aligned}
$$

### QA.2
#### Solution

Pour comparer les contraintes maximales du DTS5, on calcule la contrainte admissible avec le coefficient de sécurité du DTS4.

$$
\begin{aligned}
R_{pe} &= \frac{R_e}{C_s} \\
&= \frac{170}{2}\ \mathrm{MPa} \\
&= 85\ \mathrm{MPa}.
\end{aligned}
$$

```text
Épaisseur  Maximum de von Mises  Décision
---------  --------------------  --------
     5 mm               227 MPa  Refusée
     7 mm               117 MPa  Refusée
     9 mm              74,9 MPa  Admise
    12 mm              50,2 MPa  Admise
```

**On choisit 9 mm.** C’est la plus faible épaisseur testée qui respecte le seuil de 85 MPa. Elle économise de la matière par rapport à la tôle de 12 mm.

### QA.3
#### Solution

La poche passe de 150 à 120 kg. Le gain relatif de masse est

$$
\begin{aligned}
g_m &= \frac{\Delta m}{m_0}\times 100 \\
&= \frac{30}{150}\times 100 \\
&= \boxed{20\,\%}.
\end{aligned}
$$

L’utilisation est indépendante de la masse. Seuls le matériau et la fabrication contribuent de façon notable à l’économie de CO₂.

$$
\begin{aligned}
\Delta I &= \frac{\Delta m}{m_0}(I_{\text{matériau}}+I_{\text{fabrication}}) \\
&= 0{,}20\times(580+112)\ \text{kg de CO}_2 \\
&= \boxed{138{,}4\ \text{kg de CO}_2}.
\end{aligned}
$$

Pour cette question, l’énoncé fixe l’impact initial hors recyclage à 1 400 kg de CO₂.

$$
\begin{aligned}
g_I &= \frac{\Delta I}{I_{\text{initial}}}\times 100 \\
&= \frac{138{,}4}{1\,400}\times 100 \\
&\approx \boxed{9{,}9\,\%}.
\end{aligned}
$$

### QA.4
#### Solution

**On retient une poche en inox de 9 mm et une filière de recyclage en fin de vie.** L’inox minimise l’empreinte carbone parmi les trois matériaux. L’allègement réduit cette empreinte de 9,9 % tout en respectant le critère de résistance. Le recyclage de la poche de référence procure un gain potentiel de 27,2 %. Ces gains portent sur des bases différentes et ne s’additionnent pas directement.

## Partie B — Comment valider l’efficacité du dégrilleur ?

### QB.1
#### Solution

Les rendements des trois organes en série se multiplient. En notant $\eta_{\text{tr}}$ le rendement du treuil, le rendement global vaut

$$
\begin{aligned}
\eta_t &= \eta_m\eta_r\eta_{\text{tr}} \\
&= 0{,}72\times 0{,}96\times 1 \\
&= 0{,}6912.
\end{aligned}
$$

À partir de la puissance électrique $P_e$ de 2 200 W, on obtient les puissances successives.

$$
\begin{aligned}
P_m &= \eta_m P_e \\
&= 0{,}72\times 2\,200\ \mathrm{W} \\
&= 1\,584\ \mathrm{W} \\
P_r &= \eta_r P_m \\
&= 0{,}96\times 1\,584\ \mathrm{W} \\
&= 1\,520{,}64\ \mathrm{W} \\
P_t &= \eta_{\text{tr}}P_r \\
&= 1\,520{,}64\ \mathrm{W}.
\end{aligned}
$$

**DRS1 complété au watt près, pour un rendement global de 0,69**

```text
Organe      Entrée  Rendement   Sortie
---------  -------  ---------  -------
Moteur     2 200 W       0,72  1 584 W
Réducteur  1 584 W       0,96  1 521 W
Treuil     1 521 W          1  1 521 W
---------  -------  ---------  -------
Ensemble   2 200 W       0,69  1 521 W
```

### QB.2
#### Solution

La puissance mécanique de l’arbre moteur est le produit du couple par la vitesse angulaire. Le couple moteur vaut $10\ \mathrm{N\,m}$ et le rapport du réducteur vaut $1/75$.

$$
\begin{aligned}
\omega_m &= \frac{P_m}{C_m} \\
&= \frac{1\,584}{10}\ \mathrm{rad\,s^{-1}} \\
&= \boxed{158{,}4\ \mathrm{rad\,s^{-1}}} \\
\omega_r &= R_{\text{réd}}\omega_m \\
&= \frac{158{,}4}{75}\ \mathrm{rad\,s^{-1}} \\
&= \boxed{2{,}112\ \mathrm{rad\,s^{-1}}}.
\end{aligned}
$$

### QB.3
#### Solution

Le câble s’enroule sur une seule couche. Pour atteindre l’axe du câble, on ajoute le rayon du câble à celui du tambour.

$$
\begin{aligned}
R &= \frac{D_{\text{treuil}}+d_{\text{câble}}}{2} \\
&= \frac{220+8}{2}\ \mathrm{mm} \\
&= \boxed{114\ \mathrm{mm}}.
\end{aligned}
$$

Pour la vitesse imposée de $2\ \mathrm{rad\,s^{-1}}$, le boggie (5) avance par rapport au bâti (1) à la vitesse du câble.

$$
\begin{aligned}
V_{5/1} &= \omega_r R \\
&= 2\times 114\ \mathrm{mm\,s^{-1}} \\
&= 228\ \mathrm{mm\,s^{-1}} \\
&\approx \boxed{0{,}23\ \mathrm{m\,s^{-1}}}.
\end{aligned}
$$

### QB.4
#### Solution

Le DTS7 donne les altitudes de l’écrêtement et du radier. La vitesse est désormais fixée à $0{,}25\ \mathrm{m\,s^{-1}}$.

$$
\begin{aligned}
d &= z_{\text{écrêtement}}-z_{\text{radier}} \\
&= (176{,}22-165{,}82)\ \mathrm{m} \\
&= 10{,}40\ \mathrm{m} \\
t_2 &= \frac{d}{V_{5/1}} \\
&= \frac{10{,}40}{0{,}25}\ \mathrm{s} \\
&= \boxed{41{,}6\ \mathrm{s}}.
\end{aligned}
$$

La remontée dure autant que la descente. L’ouverture et la fermeture prennent chacune 5 s.

$$
\begin{aligned}
T &= t_1+t_2+t_3+t_4 \\
&= (5+41{,}6+5+41{,}6)\ \mathrm{s} \\
&= \boxed{93{,}2\ \mathrm{s}}.
\end{aligned}
$$

**Le cycle respecte la limite de 2 min** du DTS8, avec une marge de 26,8 s.

### QB.5
#### Solution

À vitesse constante, avec la puissance utile imposée de 1,5 kW, l’effort disponible au levage vaut

$$
\begin{aligned}
F_t &= \frac{P_t}{V_{5/1}} \\
&= \frac{1\,500}{0{,}25}\ \mathrm{N} \\
&= \boxed{6\,000\ \mathrm{N}}.
\end{aligned}
$$

La masse totale soulevable est d’environ 612 kg. On déduit les masses de la poche et des autres éléments suspendus.

$$
\begin{aligned}
m_{\text{déchets,max}} &= \frac{F_t}{g}-m_{\text{poche}}-m_{\text{autres}} \\
&= \left(\frac{6\,000}{9{,}81}-150-50\right)\mathrm{kg} \\
&\approx \boxed{412\ \mathrm{kg}}.
\end{aligned}
$$

**Le treuil peut donc remonter les 300 kg de déchets prévus en fonctionnement normal.**

## Partie C — Comment valider le fonctionnement de la poche de raclage ?

### QC.1
#### Solution

Le palonnier (9) pivote autour de $C$ par rapport au bâti (1). **La trajectoire de $B$ est un arc du cercle de centre $C$ et de rayon $CB$.**

Sur le DRS2, on trace ce cercle puis on prolonge la droite $(AB)$ au-delà de $B$. Le second point d’intersection est $B'$, car la tige est sortie en position ouverte.

Tracé schématique du DRS2, hors échelle.

```text
                        .-----------.
                     .-'             '-.
                    /                   \
                   |          C          |
                   |          ●          |
                    \                   /
A ●------------------●-----------------●---------- (AB)
                     B \             / B'
                        '-----------'
```

La corde $BB'$ mesure environ 45 mm sur le dessin, à 2 mm près. À l’échelle 1:3, la course réelle vaut

$$
\begin{aligned}
c &= 3\,(BB')_{\text{dessin}} \\
&\approx 3\times 45\ \mathrm{mm} \\
&= \boxed{135\ \mathrm{mm}}.
\end{aligned}
$$

### QC.2
#### Solution

La tige sort à $30\ \mathrm{mm\,s^{-1}}$. La durée d’ouverture vaut

$$
\begin{aligned}
t &= \frac{c}{V} \\
&\approx \frac{135}{30}\ \mathrm{s} \\
&= \boxed{4{,}5\ \mathrm{s}}.
\end{aligned}
$$

**L’ouverture respecte les 5 s maximales du DTS8.** La même conclusion vaut pour la fermeture à vitesse identique.

### QC.3
#### Solution

D’après le DTS10, les longueurs totales des cinq fragments valent successivement 1 512 mm, 2 002 mm et 1 512 mm.

$$
\begin{aligned}
\Delta L_1 &= L_2-L_1 \\
&= (2\,002-1\,512)\ \mathrm{mm} \\
&= \boxed{+490\ \mathrm{mm}}.
\end{aligned}
$$

De 1 à 2, la poche reste fermée. Le rouleau du palonnier dévie le câble central et **allonge le trajet nécessaire** de 490 mm.

$$
\begin{aligned}
\Delta L_2 &= L_3-L_2 \\
&= (1\,512-2\,002)\ \mathrm{mm} \\
&= \boxed{-490\ \mathrm{mm}}.
\end{aligned}
$$

De 2 à 3, le rouleau reste en place et **le pivotement de la poche raccourcit le trajet** de 490 mm. Les variations se compensent. Le trajet total a la même longueur dans les configurations 1 et 3.

### QC.4
#### Solution

Le point d’attache passe de $E$ à $E'$ sur un cercle de centre $D$ et de rayon 470 mm. La corde mesure 490 mm. La relation fournie donne

$$
\begin{aligned}
\cos\alpha &= 1-\frac{1}{2}\left(\frac{\Delta L}{R}\right)^2 \\
&= 1-\frac{1}{2}\left(\frac{490}{470}\right)^2 \\
&\approx \boxed{0{,}4565} \\
\alpha &\approx \arccos(0{,}4565) \\
&\approx \boxed{62{,}8^\circ}.
\end{aligned}
$$

**L’angle de basculement est conforme** à l’intervalle de 60° à 75° du DTS8.

### QC.5
#### Solution

Le poids du contrepoids agit verticalement vers le bas en $G$.

$$
\begin{aligned}
P &= mg \\
&= 65\times 9{,}81\ \mathrm{N} \\
&= 637{,}65\ \mathrm{N} \\
&\approx \boxed{638\ \mathrm{N}}.
\end{aligned}
$$

La poche étant initialement équilibrée, les moments du poids et de la réaction de la grille se compensent en $H$. Les bras de levier valent respectivement 300 mm et 25 mm.

$$
\begin{aligned}
P L_h &= F L_v \\
F &= \frac{P L_h}{L_v} \\
&= 637{,}65\times\frac{300}{25}\ \mathrm{N} \\
&\approx \boxed{7\,652\ \mathrm{N}}.
\end{aligned}
$$

La réaction en $K$ est horizontale et dirigée vers la gauche sur le schéma.

### QC.6
#### Solution

Les 36 zones de contact ont chacune une aire de 420 mm². La poche exerce sur la grille une force de même intensité que la réaction calculée en QC.5.

$$
\begin{aligned}
S &= nS_1 \\
&= 36\times 420\ \mathrm{mm^2} \\
&= \boxed{15\,120\ \mathrm{mm^2}} \\
p &= \frac{F}{S} \\
&\approx \frac{7\,652}{15\,120}\ \mathrm{N\,mm^{-2}} \\
&\approx \boxed{0{,}51\ \mathrm{MPa}}.
\end{aligned}
$$

**La pression est comprise entre 0,4 et 1 MPa.** L’appui de la poche fermée est suffisant pour racler la grille tout en limitant les frottements.

## Bilan

Les boues activées conviennent au terrain de la Feyssine. La filière avec digestion et séchage ramène le bilan annuel à **889 267 kg éq. CO₂**. La centrifugation facilite la séparation de l’eau et des boues, les détecteurs connectés permettent le suivi des agents et le sol supporte la dalle équipée de la torchère.

Pour le dégrilleur, **l’inox de 9 mm** satisfait au critère de résistance. Le cycle de **93,2 s** et la capacité théorique de **412 kg de déchets** répondent au besoin. Le basculement en **4,5 s**, l’angle de **62,8°** et la pression de **0,51 MPa** respectent les exigences de fonctionnement de la poche.
