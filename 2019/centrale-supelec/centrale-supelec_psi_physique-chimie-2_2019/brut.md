# Centrale-Supélec PSI — Physique-chimie 2 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve confronte plusieurs scènes de *Seul sur Mars* à des modèles physiques et chimiques. Les 45 questions portent successivement sur la planète Mars, la tempête, le chauffage d’un habitat, le rendez-vous spatial, la production d’eau et la cinétique du peroxyde d’hydrogène. Durée : 4 h ; calculatrice autorisée.

Les pressions de la figure 1 sont reprises dans l’énoncé, mais pas ses températures ni son indication de dioxygène. On conserve donc la température extérieure $T_e$ comme paramètre. Pour rendre les applications numériques exploitables, on utilise parfois le repère $T_* = 213{,}15\ \mathrm K$ : $-60\,^\circ\mathrm C$ est une entrée de la table fournie, **pas une lecture de l’écran**.

## Partie I — La planète Mars

### Q1
#### Solution

Les temps sont des temps de propagation simple. Les distances Terre–Mars extrêmes indiquées par l’article sont donc $d_{\min}=c(5\times60\ \mathrm s)=90\times10^6\ \mathrm{km}$ et $d_{\max}=c(22\times60\ \mathrm s)=396\times10^6\ \mathrm{km}$.

En assimilant le premier cas à une opposition au périhélie de Mars et le second à une conjonction à son aphélie, on estime les distances extrêmes **au Soleil** par $r_p\simeq a_T+d_{\min}$ et $r_a\simeq d_{\max}-a_T$. Ainsi :

$$240\times10^6\ \mathrm{km}\ \lesssim r_M\lesssim 246\times10^6\ \mathrm{km}.$$

Le grand axe vaut $r_p+r_a$, d’où $\boxed{a_M\simeq243\times10^6\ \mathrm{km}}$. Il s’agit d’un encadrement estimatif : les délais arrondis ne déterminent pas rigoureusement les apsides.

### Q2
#### Solution

La troisième loi de Kepler donne $a_M^3/T_M^2=a_T^3/T_T^2$. Avec $T_T\simeq365\ \mathrm j$ :

$$\boxed{a_M=a_T\left(\frac{T_M}{T_T}\right)^{2/3}\simeq2{,}29\times10^8\ \mathrm{km}}.$$

Cette valeur est hors du petit intervalle de Q1, mais ne diffère que d’environ 6 % de son estimation du demi-grand axe : **accord d’ordre de grandeur, pas accord précis**. La forme newtonienne de la même loi donne, en unités SI :

$$\boxed{M_\odot=\frac{4\pi^2a_T^3}{G T_T^2}\simeq2{,}0\times10^{30}\ \mathrm{kg}}.$$

### Q3
#### Solution

Dans le modèle sphérique, en négligeant la rotation, la masse de Mars vaut $4\pi R_M^3\rho_M/3$, avec $\rho_M=3{,}9\times10^3\ \mathrm{kg\,m^{-3}}$. À la surface, le champ est dirigé vers le centre et a pour norme :

$$\boxed{g_M=\frac{4\pi}{3}G\rho_M R_M\simeq3{,}7\ \mathrm{m\,s^{-2}}}.$$

## Partie II — Tempête sur Mars

**II.A — L’atmosphère martienne**

### Q4
#### Solution

La pression du scaphandre est $P_{\mathrm{sc}}=4{,}75\times0{,}0689\simeq0{,}327\ \mathrm{bar}$. C’est la **pression partielle** $p_{\mathrm O_2}=x_{\mathrm O_2}P_{\mathrm{sc}}$, et non le pourcentage seul, qui importe. Un mélange à 21 % comme l’air terrestre ne donnerait que $0{,}069\ \mathrm{bar}$ de dioxygène, très insuffisant. Pour retrouver $0{,}21\ \mathrm{bar}$, il faudrait :

$$\boxed{x_{\mathrm O_2}=\frac{0{,}21}{0{,}327}\simeq64\,\%}.$$

Une atmosphère de scaphandre à basse pression doit donc être enrichie en dioxygène. Le pourcentage effectivement affiché ne peut pas être transcrit depuis l’extrait.

### Q5
#### Solution

$P_e=0{,}11\times0{,}0689\ \mathrm{bar}=758\ \mathrm{Pa}$. En assimilant l’atmosphère martienne à un gaz parfait de masse molaire voisine de celle du $\mathrm{CO_2}$ :

$$\boxed{\rho=\frac{P_e M_{\mathrm{CO_2}}}{\mathcal R T_e}\simeq1{,}88\times10^{-2}\frac{T_*}{T_e}\ \mathrm{kg\,m^{-3}}}.$$

Au voisinage de $T_*$, cela représente environ **un soixantième** de la masse volumique de l’air terrestre au sol, de l’ordre de $1{,}2\ \mathrm{kg\,m^{-3}}$ à $1\ \mathrm{bar}$ et $15\,^\circ\mathrm C$.

### Q6
#### Solution

Diagramme de l’eau pure, non à l’échelle :

```text
P
↑       \                           ● C
| solide \         liquide       .´
|         \                   .´
|          \               .´
|           \           .´
|            \       .´          vapeur
|             ● Tr
|          .´
|       .´
+--------------------------------------→ T
```

La courbe de sublimation rejoint le point triple $\mathrm{Tr}$ ; la courbe de fusion en repart avec une pente négative pour la glace ordinaire. La courbe de vaporisation joint $\mathrm{Tr}$ à $\mathrm C$.

- **Point triple** : à $611\ \mathrm{Pa}$ et $0{,}01\,^\circ\mathrm C$, solide, liquide et vapeur coexistent à l’équilibre.
- **Point critique** : à $22\ \mathrm{MPa}$ et $374\,^\circ\mathrm C$, liquide et vapeur deviennent indiscernables. La courbe de coexistence liquide–vapeur s’y termine.

### Q7
#### Solution

À $758\ \mathrm{Pa}$, pression légèrement **supérieure** à celle du point triple, l’eau pure est **solide si la température est négative et sensiblement inférieure à $0\,^\circ\mathrm C$**. C’est la réponse pour un sol martien froid. De la vapeur d’eau peut aussi être présente dans l’atmosphère : sa pression partielle, et non la pression totale de $\mathrm{CO_2}$, règle l’équilibre avec la glace.

La pression seule n’exclut pas tout liquide : à $758\ \mathrm{Pa}$, le domaine liquide de l’eau pure va d’environ $0\,^\circ\mathrm C$ à la température d’ébullition telle que $P_s(T)=758\ \mathrm{Pa}$, située entre 0 et $5\,^\circ\mathrm C$ (environ $3\,^\circ\mathrm C$).

### Q8
#### Solution

1. **Hypoxie** : après dépressurisation, même la pression *totale* disponible, $758\ \mathrm{Pa}$, est très inférieure à la pression partielle respirable de dioxygène ; l’atmosphère martienne est de surcroît principalement constituée de $\mathrm{CO_2}$.
2. **Vaporisation de l’eau des liquides exposés** : à température corporelle, la pression de vapeur saturante de l’eau dépasse largement la pression ambiante finale (déjà $5627\ \mathrm{Pa}$ à $35\,^\circ\mathrm C$). La décompression peut donc provoquer une ébullition des liquides exposés, sans qu’il soit nécessaire de supposer un refroidissement du scaphandre.

**II.B — Une tempête martienne peut-elle faire basculer le VAM ?**

### Q9
#### Solution

Pour $m=10^4\ \mathrm{kg}$, le poids est vertical, vers le sol, de norme $\boxed{P=mg_M\simeq3{,}7\times10^4\ \mathrm N}$.

### Q10
#### Solution

Le maître-couple est $S=2RH=200\ \mathrm{m^2}$. À $V=33{,}3\ \mathrm{m\,s^{-1}}$, le nombre de Reynolds fondé sur le diamètre vaut $\mathrm{Re}=\rho V(2R)/\eta\simeq5{,}9\times10^5(T_*/T_e)$. Le coefficient $c_{D,M}$ est à lire à cette abscisse sur la figure 9 ; la courbe elle-même n’est pas lisible dans l’extraction.

$$\boxed{F_D=\tfrac12\rho V^2 S c_{D,M}\simeq2{,}1\times10^3\,c_{D,M}\frac{T_*}{T_e}\ \mathrm N}.$$

À titre d’estimation, le coefficient $0{,}4$ proposé en Q11 donne $0{,}84\ \mathrm{kN}$ au repère $T_*$ : **ordre du kilonewton**. Sur Terre, à force égale :

$$V_T=V\sqrt{\frac{\rho c_{D,M}}{\rho_T c_{D,T}}}.$$

Pour des coefficients comparables, cela donne **quelques mètres par seconde**, soit environ $15\ \mathrm{km\,h^{-1}}$ au repère choisi.

### Q11
#### Solution

Au seuil de basculement, le poids a pour bras de levier $R$ par rapport au bord d’appui $O$. La traînée, supposée répartie uniformément en hauteur, a pour bras de levier $H/2$. La réaction en $O$ n’a pas de moment en $O$. L’égalité des moments s’écrit $F_D H/2=mg_M R$. En y portant la traînée de Q10 avec $c_D=0{,}4$ :

$$\boxed{V_c=\sqrt{\frac{2mg_M}{\rho c_D H^2}}\simeq1{,}57\times10^2\sqrt{\frac{T_e}{T_*}}\ \mathrm{m\,s^{-1}}}.$$

Cela représente environ $560\ \mathrm{km\,h^{-1}}$ au repère $T_*$. **Le vent martien de $120\ \mathrm{km\,h^{-1}}$ ne renverse pas le VAM dans ce modèle.**

## Partie III — Dimensionnement des panneaux solaires

### Q12
#### Solution

Soient $Q_h<0$ et $Q_f>0$ les chaleurs reçues par le fluide de la pompe depuis l’habitat et l’extérieur, et $W>0$ le travail reçu par cycle. L’efficacité de chauffage est $\varepsilon=-Q_h/W$. Les deux principes donnent :

$$\begin{aligned}
W&=|Q_h|-Q_f,\\
\frac{Q_f}{T_e}-\frac{|Q_h|}{T_i}&\le 0.
\end{aligned}$$

Ainsi $W\ge |Q_h|(1-T_e/T_i)$, avec égalité en fonctionnement réversible. En notant $\Delta T=T_i-T_e$ et $T_i=293{,}15\ \mathrm K$ :

$$\boxed{\varepsilon_{\max}=\frac{T_i}{T_i-T_e}=3{,}66\,\frac{80\ \mathrm K}{\Delta T}}.$$

La valeur $3{,}66$ correspond à $T_e=T_*$ ; la température de l’écran est nécessaire pour l’application propre à la scène.

### Q13
#### Solution

En régime stationnaire radial, la puissance sortante $\Phi=-2\pi rL\lambda\,\mathrm dT/\mathrm dr$ est indépendante de $r$. En prenant $R$ pour rayon intérieur et en intégrant de $R$ à $R+e$ :

$$\boxed{R_{\mathrm{th}}=\frac{\Delta T}{\Phi}=\frac{\ln(1+e/R)}{2\pi\lambda L}\simeq0{,}247\ \mathrm{K\,W^{-1}}}.$$

L’approximation de paroi plane $e/(2\pi R L\lambda)$ donne une estimation proche, $0{,}265\ \mathrm{K\,W^{-1}}$.

### Q14
#### Solution

À température constante, la puissance thermique fournie compense la fuite $\Delta T/R_{\mathrm{th}}$. Il faut diviser cette puissance par l’efficacité réelle $0{,}34\,T_i/\Delta T$ :

$$\boxed{\mathcal P_M=\frac{(\Delta T)^2}{0{,}34\,R_{\mathrm{th}}T_i}\simeq260\left(\frac{\Delta T}{80\ \mathrm K}\right)^2\ \mathrm W}.$$

### Q15
#### Solution

Les panneaux fournissent $0{,}20P_S=98\ \mathrm{W\,m^{-2}}$ de puissance électrique. La surface nécessaire au chauffage seul est :

$$\boxed{S_{\mathrm{PV}}=\frac{\mathcal P_M}{0{,}20P_S}\simeq2{,}65\left(\frac{\Delta T}{80\ \mathrm K}\right)^2\ \mathrm{m^2}}.$$

Quelques mètres carrés, au repère retenu, sont peu devant la surface latérale du module ($38\ \mathrm{m^2}$). Il s’agit d’une surface sous l’éclairement annoncé, sans nuit, poussière, stockage ni autres consommations. La figure 3 extraite ne permet pas de mesurer la surface représentée.

## Partie IV — Sauvetage de Mark Watney par le vaisseau Hermès

**IV.A — Trajectoire du vaisseau Hermès**

### Q16
#### Solution

Le Soleil est un foyer de l’ellipse. Les deux distances extrêmes au foyer sont $a_T$ et $a_M$, dont la somme vaut le grand axe :

$$\boxed{a=\frac{a_T+a_M}{2}=189\times10^6\ \mathrm{km}}.$$

### Q17
#### Solution

Le transfert parcourt une demi-ellipse. Par la troisième loi de Kepler :

$$\boxed{\tau=\frac{T_T}{2}\left(\frac{a}{a_T}\right)^{3/2}\simeq258\ \mathrm j}.$$

Prenons la longitude de $T_0$ nulle et le sens du mouvement positif. Notons $n_T=2\pi/T_T$ et $n_M=2\pi/T_M$. La longitude de $M_1$ est $180^\circ$. Mars parcourt $n_M\tau\simeq135{,}3^\circ$ pendant l’aller : **$M_0$ est en avance de $44{,}7^\circ$ sur $T_0$**. La Terre parcourt $n_T\tau\simeq254{,}6^\circ$ : **$T_1$ est en avance de $74{,}6^\circ$ sur $M_1$**.

### Q18
#### Solution

Il faut retrouver la même longitude relative. La Terre gagne un tour sur Mars en une période synodique :

$$\boxed{T_{\mathrm{syn}}=\frac{2\pi}{n_T-n_M}=\frac{T_TT_M}{T_M-T_T}\simeq779\ \mathrm j\simeq780\ \mathrm j}.$$

### Q19
#### Solution

Posons $\beta=n_T\tau-\pi\simeq74{,}6^\circ$. À l’arrivée de l’aller, la différence $\lambda_T-\lambda_M$ vaut $+\beta$. Au départ du retour, la Terre doit atteindre, après la durée $\tau$, le point diamétralement opposé à $M_2$. Il faut donc $\lambda_{T_2}-\lambda_{M_2}\equiv-\beta\pmod{2\pi}$.

Comme $\lambda_T-\lambda_M$ augmente, sa prochaine valeur convenable est $2\pi-\beta$. La première attente est :

$$\boxed{t_a=\frac{2\pi-2\beta}{n_T-n_M}\simeq456\ \mathrm j}.$$

### Q20
#### Solution

Schéma en coordonnées polaires, de centre $S$, sens direct, direction $ST_0$ prise pour origine :

| Instant | Cercle terrestre, rayon $a_T$ | Cercle martien, rayon $a_M$ |
|---|---|---|
| Départ de l’aller | $T_0:0^\circ$ | $M_0:44{,}7^\circ$ |
| Arrivée de l’aller | $T_1:254{,}6^\circ$ | $M_1:180^\circ$ |
| Départ du retour | $T_2:344{,}4^\circ$ | $M_2:59{,}0^\circ$ |

Les deux dernières longitudes s’obtiennent en ajoutant $n_Tt_a$ et $n_Mt_a$ aux longitudes d’arrivée, modulo un tour.

```text
                           M2
                                M0

 M1                 S          T0
                              T2

             T3
                 T1
```

**Aller** : demi-ellipse de foyer $S$, de $T_0$ (périhélie) à $M_1$ (aphélie), dans le sens des longitudes croissantes. **Retour** : demi-ellipse de même taille, de $M_2$ (aphélie) au point $T_3$ du cercle terrestre de longitude $239{,}0^\circ$ (périhélie). Les arcs sont tangents aux cercles à leurs extrémités. $T_2$ n’est pas le point d’arrivée.

### Q21
#### Solution

La première mission Terre–Mars–Terre avec ces deux transferts dure :

$$\boxed{t_{\min}=2\tau+t_a\simeq2\times258+456=972\ \mathrm j}.$$

Les 549 jours du film concernent le parcours **Mars–Terre–Mars**, pas un départ terrestre. Ils ne laissent qu’environ 33 jours entre deux demi-ellipses de 258 jours. Cela ne convient pas non plus au phasage dans ce sens : à l’arrivée sur Terre, la Terre est en avance de $44{,}7^\circ$ sur Mars et doit retrouver un retard de $44{,}7^\circ$, ce qui demande environ 585 jours d’attente. **La chronologie du film ne s’explique pas par deux transferts de Hohmann ainsi raccordés** ; 972 jours n’est pas une borne pour toute trajectoire possible.

**IV.B — La récupération de Mark Watney**

### Q22
#### Solution

Pour freiner, il faut éjecter l’air **vers l’avant**. En négligeant l’impulsion des forces extérieures pendant la vidange et au premier ordre en $\Delta v/u$, la conservation de la quantité de mouvement donne $m_{\mathrm{éj}}u\simeq M_H\Delta v$. Avec $u\simeq500\ \mathrm{m\,s^{-1}}$ :

$$\boxed{m_{\mathrm{éj}}\simeq3{,}0\times10^4\ \mathrm{kg}}.$$

Le volume de cabine correspondant est $V=m_{\mathrm{éj}}/\rho_{\mathrm{cab}}$. Pour de l’air à pression terrestre et température ambiante, il faudrait **environ $2{,}5\times10^4\ \mathrm{m^3}$**, soit un cube de près de 30 m de côté. C’est considérable pour des modules de service et suppose une éjection bien dirigée ; leurs volumes ne sont pas chiffrés.

### Q23
#### Solution

L’indication « diamètre de l’ordre de $1\ \mathrm{cm^2}$ » est dimensionnellement incohérente ; on retient une **section** $A\simeq10^{-4}\ \mathrm{m^2}$. Dans le vide, l’échelle de force de pression est $P_{\mathrm{sc}}A\simeq3{,}3\ \mathrm N$. Une estimation par le flux de quantité de mouvement, $F\sim\rho_{\mathrm{jet}} A u^2$, donne environ $10\ \mathrm N$ si l’on utilise $500\ \mathrm{m\,s^{-1}}$ et la masse volumique *avant* détente (environ $0{,}4\ \mathrm{kg\,m^{-3}}$). La densité du jet détendu n’est pas connue.

**La poussée est de l’ordre de quelques newtons**, opposée au jet, et décroît avec la pression. Elle peut modifier la vitesse en apesanteur, mais, si sa droite d’action ne passe pas par le centre de masse, elle fait aussi tourner l’astronaute. Une translation bien dirigée n’a donc rien d’automatique. La photo n’est pas lisible ; un éventuel panache visible ne s’expliquerait pas par la seule présence d’air sec et transparent dans le vide.

## Partie V — Fabrication d’eau sur Mars

### Q24
#### Solution

- **Hydrazine** : $\mathrm{H_2N{-}NH_2}$, avec une liaison simple $\mathrm{N{-}N}$ et un doublet non liant sur chaque N.
- **Ammoniac** : $\mathrm{NH_3}$, avec trois liaisons simples $\mathrm{N{-}H}$ et un doublet non liant sur N.
- **Diazote** : $\mathrm{{:}N{\equiv}N{:}}$, un doublet non liant sur chaque N.

### Q25
#### Solution

Si tout l’ammoniac intermédiaire est consommé, le bilan de décomposition est $\mathrm{N_2H_4\to N_2+2H_2}$, directement ou par addition des première et troisième équations puis division par quatre. Une mole d’hydrazine fournit donc de quoi former deux moles d’eau.

Avec $600\ \mathrm{kg}$ d’eau, il faut $600/(2\times0{,}018)\simeq1{,}67\times10^4\ \mathrm{mol}$ d’hydrazine, de masse molaire $32\ \mathrm{g\,mol^{-1}}$. Au rendement idéal :

$$\boxed{V_{\mathrm{N_2H_4}}=\frac{n_{\mathrm{N_2H_4}}M_{\mathrm{N_2H_4}}}{\rho_{\mathrm{N_2H_4}}}\simeq\frac{533\ \mathrm{kg}}{1{,}02\ \mathrm{kg\,L^{-1}}}\simeq5{,}2\times10^2\ \mathrm L}.$$

### Q26
#### Solution

**Non.** À température fixée, le catalyseur ne modifie ni l’enthalpie libre standard de réaction ni la constante d’équilibre. Il accélère l’établissement de l’équilibre en offrant un autre chemin réactionnel.

### Q27
#### Solution

La maille CFC est un cube avec un atome à chaque sommet et au centre de chaque face. Vue par couches parallèles à une face, les points pleins sont les centres des atomes :

```text
z = 0 ou a        z = a/2
● · ●             · ● ·
· ● ·             ● · ●
● · ●             · ● ·
```

Il y a $8/8+6/2=4$ atomes par maille. La masse volumique donne $a^3=4M_{\mathrm{Ir}}/(\rho_{\mathrm{Ir}}\mathcal N_A)$ et le contact suivant une diagonale de face impose $4r=\sqrt{2}\,a$. D’où :

$$\boxed{r=\frac{\sqrt{2}}{4}\left(\frac{4M_{\mathrm{Ir}}}{\rho_{\mathrm{Ir}}\mathcal N_A}\right)^{1/3}}.$$

La masse molaire de l’iridium manque dans l’annexe. Avec la valeur du tableau périodique, $M_{\mathrm{Ir}}\simeq192{,}2\ \mathrm{g\,mol^{-1}}$ **en complément externe**, on obtient $a\simeq384\ \mathrm{pm}$ et **$r\simeq136\ \mathrm{pm}$**.

### Q28
#### Solution

Pour la réaction écrite et avec les valeurs de la table :

$$\begin{aligned}
\Delta_r H^\circ&=2(-111)-2(-394)=566\ \mathrm{kJ\,mol^{-1}},\\
\Delta_r S^\circ&=237+2\times198-2\times214=205\ \mathrm{J\,mol^{-1}\,K^{-1}}.
\end{aligned}$$

À $1073\ \mathrm K$, l’approximation d’Ellingham donne $\Delta_r G^\circ=\Delta_r H^\circ-T\Delta_r S^\circ\simeq346\ \mathrm{kJ\,mol^{-1}}$. Ainsi :

$$\boxed{K^\circ=\exp\left(-\frac{\Delta_r G^\circ}{\mathcal R T}\right)\simeq1{,}4\times10^{-17}}.$$

**L’équilibre favorise très fortement le $\mathrm{CO_2}$** ; chauffer à $800\,^\circ\mathrm C$ ne suffit pas à en obtenir une conversion appréciable par simple équilibre à pression ordinaire.

### Q29
#### Solution

La réaction directe est endothermique. D’après la loi de van ’t Hoff, $\mathrm d\ln K^\circ/\mathrm dT=\Delta_r H^\circ/(\mathcal R T^2)>0$. **Une baisse de température diminue $K^\circ$ et favorise le retour vers $\mathrm{CO_2}$**, à pression fixée.

### Q30
#### Solution

On estime une température de flamme adiabatique à pression constante : réactifs purs en proportions stœchiométriques, initialement à $T_0$, sans dilution ni dissociation. Par mole de $\mathrm{H_2O(g)}$ produite, la chaleur de combustion échauffe la vapeur :

$$\Delta_r H^\circ(T_0)+C_{p,\mathrm{H_2O(g)}}(T_f-T_0)\simeq0.$$

En prenant l’état initial de référence à $25\,^\circ\mathrm C$ :

$$\boxed{T_f\simeq298+\frac{242\,000}{37}\simeq6{,}8\times10^3\ \mathrm K}.$$

C’est **le maximum formel de ce modèle**, non une prédiction de la température réelle : le résultat sort très largement du domaine de la table. Les capacités thermiques variables, la dissociation et les éventuels diluants abaissent la température ; l’état initial exact n’est pas précisé.

## Partie VI — Peut-on cultiver des pommes de terre sur Mars ?

**VI.A — Métabolisme de la bactérie**

**VI.A.1 — Diffusion à travers la paroi**

### Q31
#### Solution

| Domaine | Différence motrice | Débit orienté | Loi de résistance |
|---|---|---|---|
| Électrocinétique | $U_1-U_2$ | courant $I$ | $I=(U_1-U_2)/R_{\mathrm{él}}$ |
| Conduction thermique | $T_1-T_2$ | puissance thermique $\Phi$ | $\Phi=(T_1-T_2)/R_{\mathrm{th}}$ |
| Diffusion | $C_i-C_e$ | flux molaire sortant $\phi$ | $\phi=(C_i-C_e)/R_p$ |

Dans ces trois lois, un débit positif est associé à une décroissance de la grandeur motrice dans le sens choisi.

### Q32
#### Solution

En régime stationnaire sans production dans la paroi, la loi de Fick donne $\phi=-4\pi r^2D\,\mathrm dC/\mathrm dr$, indépendant de $r$. En intégrant entre $R-e$ et $R$ :

$$\boxed{R_p=\frac{C_i-C_e}{\phi}=\frac{1}{4\pi D}\left(\frac{1}{R-e}-\frac{1}{R}\right)=\frac{e}{4\pi D R(R-e)}}.$$

### Q33
#### Solution

Pour $e\ll R$, la surface de traversée est pratiquement constante :

$$\boxed{R_p\simeq\frac{e}{4\pi DR^2}}.$$

### Q34
#### Solution

$V_i=3{,}2\times10^{-18}\ \mathrm{m^3}$ donne $R=(3V_i/4\pi)^{1/3}\simeq9{,}1\times10^{-7}\ \mathrm m$. Le rapport $e/R$ est voisin de $1\,\%$. En utilisant Q33 :

$$\boxed{R_p\simeq4{,}3\times10^{15}\ \mathrm{s\,m^{-3}}}.$$

Cela correspond à $4{,}3\times10^{12}\ \mathrm{s\,L^{-1}}$ si les concentrations sont exprimées en $\mathrm{mol\,L^{-1}}$.

### Q35
#### Solution

Pour la diffusion seule, la perte de matière intérieure vaut le flux sortant. En assimilant le volume intérieur au volume $V_i$ de la bactérie à paroi mince :

$$V_i\frac{\mathrm dC_i}{\mathrm dt}=-\phi=-\frac{C_i-C_e}{R_p}.$$

On obtient la loi demandée, avec un coefficient de valeur absolue $1/(V_iR_p)$.

### Q36
#### Solution

Si $C_i>C_e$, la diffusion fait diminuer $C_i$ : il faut le **signe moins**. Avec le volume sphérique $V_i=4\pi R^3/3$ :

$$\boxed{k_d=\frac{1}{V_iR_p}=\frac{3D(R-e)}{eR^2}\simeq\frac{3D}{eR}\simeq7{,}3\times10^1\ \mathrm{s^{-1}}}.$$

**VI.A.2 — Cinétique michaelienne**

### Q37
#### Solution

$K_M$ a la **dimension d’une concentration**. À $[S]=K_M$, la vitesse vaut **$v_{\max}/2$**. Cette concentration caractérise le passage du régime approximativement linéaire au régime saturé.

**VI.A.3 — Dynamique du peroxyde d’hydrogène**

### Q38
#### Solution

Le nombre d’oxydation de O est **$-\mathrm I$ dans $\mathrm{H_2O_2}$, $-\mathrm{II}$ dans $\mathrm{H_2O}$ et 0 dans $\mathrm{O_2}$**. Le peroxyde est à la fois oxydé et réduit : c’est une **dismutation**.

### Q39
#### Solution

Les deux demi-réactions sont la réduction $\mathrm{H_2O_2+2H^++2e^-\to2H_2O}$ et l’oxydation $\mathrm{H_2O_2\to O_2+2H^++2e^-}$. Leur somme consomme **deux** moles de peroxyde pour deux moles d’électrons échangés. Pour la réaction du sujet, divisée par deux, $\Delta_r G^\circ=-F(1{,}77-0{,}69)$ :

$$\boxed{\log_{10}K^\circ=\frac{1{,}77-0{,}69}{(\mathcal R T/F)\ln10}\simeq18}.$$

La décomposition a donc $K^\circ\sim10^{18}$ ; elle est très favorisée thermodynamiquement, ce qui ne préjuge pas de sa vitesse.

### Q40
#### Solution

Posons $x=[\mathrm{H_2O_2}]_i$, $y=[\mathrm{H_2O_2}]_e$ et $v_j(x)=v_{\max}^j x/(K_M^j+x)$ pour chaque enzyme. Le milieu extérieur n’a pour source que le flux des $N$ bactéries :

$$\begin{aligned}
\dot x&=k_p-v_{\mathrm{Ahp}}(x)-v_{\mathrm{Cat}}(x)-k_d(x-y),\\
\dot y&=nV_i k_d(x-y).
\end{aligned}$$

Le facteur $nV_i=NV_i/V_e$ est un rapport de volumes ; les termes de diffusion s’annulent dans le bilan de matière total.

### Q41
#### Solution

À l’état stationnaire des deux compartiments, $\dot y=0$ impose $x=y$. Le flux diffusif est donc nul. En linéarisant les deux lois enzymatiques pour $x\ll K_M^j$, il vient :

$$\boxed{x_{\mathrm{st}}\simeq\frac{k_p}{v_{\max}^{\mathrm{Ahp}}/K_M^{\mathrm{Ahp}}+v_{\max}^{\mathrm{Cat}}/K_M^{\mathrm{Cat}}}}.$$

### Q42
#### Solution

Les coefficients de consommation linéarisés valent respectivement $550\ \mathrm{s^{-1}}$ pour Ahp et $83\ \mathrm{s^{-1}}$ pour Cat. D’où :

$$\boxed{x_{\mathrm{st}}\simeq2{,}4\times10^{-8}\ \mathrm{mol\,L^{-1}}\simeq24\ \mathrm{nmol\,L^{-1}}}.$$

Les rapports $x_{\mathrm{st}}/K_M^j$ valent environ $0{,}020$ pour Ahp et $4{,}0\times10^{-6}$ pour Cat. L’approximation est vérifiée ; **Ahp assure l’essentiel de la consommation à faible concentration**.

**VI.B — Situation de stress oxydant**

### Q43
#### Solution

À $x\simeq y$ de l’ordre de $1\ \mathrm{mol\,L^{-1}}$, les deux enzymes sont saturées. Posons $q=v_{\max}^{\mathrm{Cat}}+v_{\max}^{\mathrm{Ahp}}-k_p\simeq0{,}491\ \mathrm{mol\,L^{-1}\,s^{-1}}$. L’équation intérieure s’approxime par :

$$\boxed{\dot x\simeq-q+k_d(y-x)}.$$

La contribution **chimique** seule est donc pratiquement constante, $-q$. Pour suivre la décroissance commune $x\simeq y\simeq C$, on additionne les bilans pondérés en volume. Avec $b=nV_i$, on obtient $(1+b)\dot C\simeq-bq$. Des concentrations presque égales n’impliquent pas un flux nul : l’extérieur réapprovisionne la cellule.

### Q44
#### Solution

La quantité décomposée par unité de temps et par bactérie est la vitesse enzymatique volumique multipliée par le volume cellulaire :

$$\boxed{\dot n_{\mathrm{déc}}=V_i(v_{\max}^{\mathrm{Ahp}}+v_{\max}^{\mathrm{Cat}})\simeq1{,}6\times10^{-15}\ \mathrm{mol\,s^{-1}}}.$$

Le débit net $V_iq$, production métabolique retranchée, a la même valeur à la précision indiquée.

### Q45
#### Solution

Le volume intérieur cumulé est très petit devant le volume extérieur. La vitesse de disparition par litre de milieu est donc voisine de $nV_iq$. Jusqu’à $0{,}5\ \mathrm{mol\,L^{-1}}$, les enzymes restent saturées ; la décroissance est approximativement linéaire.

$$t_{1/2}\simeq\frac{0{,}5\ \mathrm{mol\,L^{-1}}}{nV_iq}.$$

| Densité | $n$ en $\mathrm{L^{-1}}$ | Temps de demi-décomposition |
|---|---:|---:|
| $10^7$ bactéries par mL | $10^{10}$ | **$3{,}2\times10^4\ \mathrm s$, soit $8{,}8\ \mathrm h$** |
| $10^9$ bactéries par mL | $10^{12}$ | **$3{,}2\times10^2\ \mathrm s$, soit $5{,}3\ \mathrm{min}$** |

Cent fois plus de bactéries divisent la durée par cent. Ce résultat suppose que le nombre de bactéries actives et leurs capacités enzymatiques se maintiennent malgré le stress ; il ne démontre pas leur survie dans un sol réel.

## Bilan

La faible pression martienne explique à la fois les risques de décompression et la faible traînée du vent. Pour le voyage, l’attente imposée par les positions relatives des planètes compte autant que le temps de vol. En chimie, trois distinctions sont décisives : bilan stœchiométrique et rendement réel, équilibre et vitesse, consommation par cellule et décroissance dans l’ensemble du milieu.
