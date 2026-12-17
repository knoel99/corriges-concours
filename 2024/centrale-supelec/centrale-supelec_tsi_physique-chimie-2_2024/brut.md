# Centrale-Supélec TSI — Physique-chimie 2 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c62d0c4d8490903cbcec65e378622738ca770bbf#diff-edcc7993bc935f0ca723fdcc049bd9233fe92e6f5458979f1f58d1ffe19ac1f3) |

## Présentation du sujet

L’épreuve dure 4 heures, calculatrice autorisée. Ses 35 questions se répartissent en trois parties indépendantes : hydraulique de la vidange et du captage d’eau de mer (Q1–Q12), dosage du dioxygène dissous par la méthode de Winkler (Q13–Q23), diffusion thermique et puissance de chauffage d’un aquarium (Q24–Q35).

## Partie I — Vidange et approvisionnement en eau de mer d’un aquarium

### I.A — Vidange d’un aquarium

### Q1
#### Solution

On suppose l’aquarium initialement plein, ouvert à l’air, et la sortie à la pression atmosphérique, sensiblement au niveau du fond. On néglige les pertes de charge. La section du bac est $S=a^2$, très supérieure à celle de la sortie, $s=1{,}0\times10^{-3}\,\mathrm{m^2}$. La vitesse de descente de la surface est donc négligeable devant la vitesse de sortie. À la hauteur d’eau $h$, la relation de Bernoulli en régime quasi stationnaire donne $v_s=\sqrt{2gh}$. Le bilan de volume s’écrit

$$S\frac{\mathrm dh}{\mathrm dt}=-s\sqrt{2gh}.$$

En intégrant de $h=a$ à $h=0$, on obtient

$$\tau=\frac{S}{s}\sqrt{\frac{2a}{g}}.$$

$$\boxed{\tau\simeq 4{,}5\times10^2\,\mathrm s\ \text{, soit environ }7{,}5\,\mathrm{min}}$$

Il s’agit d’une estimation pour une évacuation idéale ; le débit diminue au cours de la vidange.

### I.B — Pompage de l’eau de mer

### Q2
#### Solution

Même en négligeant vitesse et pertes, la pression absolue à l’aspiration d’une pompe placée à l’altitude $z_E$ ne pourrait dépasser $P_0-\rho g(z_E-z_O)$. La hauteur maximale théorique d’aspiration, obtenue en prenant une pression nulle à l’entrée, serait

$$H_{\max}=\frac{P_0}{\rho g}\simeq 10\,\mathrm m.$$

**Non : le point E est à 25 m au-dessus de la surface libre de la mer.** La limite pratique est même inférieure à la limite théorique, notamment à cause de la vaporisation de l’eau à basse pression. La profondeur du captage ne change pas ce bilan depuis la surface libre.

### Q3
#### Solution

Le débit vaut $Q_V=40/3600\,\mathrm{m^3\,s^{-1}}$. Les deux tuyaux ayant le même diamètre $D$, leur vitesse débitante est la même :

$$v=\frac{4Q_V}{\pi D^2}.$$

$$\boxed{v\simeq 0{,}35\,\mathrm{m\,s^{-1}}}$$

### Q4
#### Solution

Le nombre de Reynolds est calculé avec le diamètre intérieur et la viscosité dynamique :

$$\mathrm{Re}=\frac{\rho vD}{\eta}.$$

$$\boxed{\mathrm{Re}\simeq 7{,}1\times10^4}$$

Cette valeur est très supérieure à $4\,000$ : **le régime est turbulent**.

### Q5
#### Solution

La rugosité relative vaut $\varepsilon=k/D=0{,}0060$. Sur le diagramme de Moody de la figure 7, on prend la verticale d’abscisse $\mathrm{Re}\simeq 7{,}1\times10^4$, on cherche son intersection avec la courbe de rugosité relative $0{,}006$, puis on reporte l’intersection sur l’axe de gauche. On lit pour le coefficient de Darcy

$$\boxed{\lambda\simeq 0{,}033}.$$

### Q6
#### Solution

On établit un débit constant dans une conduite **rectiligne, horizontale et de diamètre uniforme**. On place plusieurs prises de pression statique, éloignées de l’entrée et de toute singularité, et on y raccorde des tubes piézométriques ouverts à l’air. Les niveaux, égaux au repos, décroissent vers l’aval en écoulement. Entre deux prises séparées de $L$ et dont les niveaux diffèrent de $\Delta h$, la chute de pression vaut $\rho g\Delta h$. **À débit fixé, cette chute croît proportionnellement à $L$ : elle met en évidence la perte de charge régulière.**

### Q7
#### Solution

Notons $q=\rho v^2/2$ la pression dynamique ; avec la vitesse non arrondie, $q\simeq 62{,}5\,\mathrm{Pa}$. Pour la conduite $j$, la définition donnée conduit à

$$\Delta P_{\mathrm{reg},j}=\lambda\frac{L_j}{D}\,q.$$

Les rapports $L_a/D$ et $L_r/D$ valent respectivement $1000$ et $500$. Ainsi,

$$\boxed{\Delta P_{\mathrm{reg},a}\simeq 2{,}1\times10^3\,\mathrm{Pa}}$$

$$\boxed{\Delta P_{\mathrm{reg},r}\simeq 1{,}0\times10^3\,\mathrm{Pa}}$$

### Q8
#### Solution

Pour chaque circuit, $\Delta P_{\mathrm{sing},j}=\alpha_j q$. Les coefficients sont donnés pour l’ensemble des singularités de chaque tuyau. Avec $\alpha_a=1{,}0$ et $\alpha_r=2{,}0$ :

$$\boxed{\Delta P_{\mathrm{sing},a}\simeq 63\,\mathrm{Pa}}$$

$$\boxed{\Delta P_{\mathrm{sing},r}\simeq 1{,}3\times10^2\,\mathrm{Pa}}$$

### Q9
#### Solution

Dans un référentiel galiléen, pour un écoulement **stationnaire, incompressible, sans dissipation visqueuse**, soumis à la seule pesanteur et sans échange de travail avec une machine entre les points considérés, on a **le long d’une ligne de courant** :

$$\boxed{P+\rho gz+\frac12\rho v^2=\text{constante}}.$$

Dans les conduites réelles, on emploie le bilan d’énergie mécanique avec pertes de charge ; au passage de la pompe, il faut en outre compter l’énergie fournie au fluide.

### Q10
#### Solution

On adopte pour Q10 et Q11 la convention **pression statique amont moins pression statique aval**. Notons $\ell_j=\Delta P_{\mathrm{reg},j}+\Delta P_{\mathrm{sing},j}$, en pascals. La surface libre de la mer est pratiquement immobile. Entre O et B, le bilan avec pertes donne

$$P_O+\rho gz_O=P_B+\rho gz_B+q+\ell_a.$$

Par conséquent,

$$\boxed{\Delta P_a=P_O-P_B=\rho g(z_B-z_O)+q+\ell_a}.$$

On trouve environ $-4{,}58\times10^5\,\mathrm{Pa}$ : la pression statique est plus forte en B qu’en O, car B est en profondeur.

### Q11
#### Solution

Entre C et la surface libre E, de vitesse négligeable,

$$P_C+\rho gz_C+q=P_E+\rho gz_E+\ell_r.$$

Avec la même convention qu’à la question précédente,

$$\boxed{\Delta P_r=P_C-P_E=\rho g(z_E-z_C)-q+\ell_r}.$$

La différence vaut environ $7{,}07\times10^5\,\mathrm{Pa}$. C’est la surface **E**, et non l’entrée immergée D, qui est à la pression atmosphérique.

### Q12
#### Solution

La vitesse et l’altitude sont identiques en B et C. La puissance mécanique utile fournie à l’eau est donc $P_m=Q_V(P_C-P_B)$. Comme $P_E=P_O$, le saut de pression dans la pompe est la somme des différences de Q10 et Q11 :

$$P_C-P_B=\rho g(z_E-z_O)+\ell_a+\ell_r.$$

$$\boxed{P_m=Q_V\big[\rho g(z_E-z_O)+\ell_a+\ell_r\big]}$$

$$\boxed{P_m\simeq 2{,}8\,\mathrm{kW}}$$

L’élévation entre surfaces libres représente $245\,\mathrm{kPa}$, contre environ $3{,}3\,\mathrm{kPa}$ de pertes de charge. La puissance sert donc essentiellement à élever l’eau de **25 m**, et non de 75 m. La puissance à fournir à une pompe de rendement inférieur à un serait supérieure à cette puissance utile.

## Partie II — Contrôle de la qualité de l’eau de l’aquarium

### II.A — Étude préliminaire de diagrammes E-pH superposés

### Q13
#### Solution

- Frontière haute : $\mathrm{O_2}+4\mathrm{H^+}+4e^-\rightleftharpoons 2\mathrm{H_2O}$. **L’oxydant est le dioxygène, le réducteur est l’eau.**
- Frontière basse : $2\mathrm{H^+}+2e^-\rightleftharpoons\mathrm{H_2}$. **L’oxydant est le proton hydraté en milieu acide, le réducteur est le dihydrogène.** En écriture basique, $2\mathrm{H_2O}+2e^-\rightleftharpoons\mathrm{H_2}+2\mathrm{OH^-}$ : l’eau joue alors le rôle d’oxydant.

### Q14
#### Solution

Dans l’hydroxyde neutre, chaque groupe hydroxyde porte la charge $-1$ ; le manganèse est donc au nombre d’oxydation **$+\mathrm{II}$**. Dans l’iodate, la somme des nombres d’oxydation vaut $-1$. L’oxygène étant à $-\mathrm{II}$, l’iode vérifie $n_{\mathrm I}+3(-2)=-1$ : son nombre d’oxydation est **$+\mathrm{V}$**.

### Q15
#### Solution

À pH fixé, les états les plus oxydés sont du côté des potentiels élevés. À nombre d’oxydation donné, un pH élevé favorise la précipitation de l’hydroxyde plutôt que l’existence de l’ion dissous. D’où l’attribution :

| Domaine | Espèce | Nombre d’oxydation de Mn |
|---|---|---|
| A | $\mathrm{Mn^{3+}(aq)}$ | $+\mathrm{III}$ |
| B | $\mathrm{Mn(OH)_3(s)}$ | $+\mathrm{III}$ |
| C | $\mathrm{Mn^{2+}(aq)}$ | $+\mathrm{II}$ |
| D | $\mathrm{Mn(OH)_2(s)}$ | $+\mathrm{II}$ |
| E | $\mathrm{Mn(s)}$ | $0$ |

### Q16
#### Solution

On suit la frontière $\mathrm{O_2/H_2O}$, où eau et dioxygène peuvent coexister. Sur la figure 2, elle passe du domaine C au domaine B vers $\mathrm{pH}\simeq 6$. Les formes thermodynamiquement stables dans l’eau oxygénée sont donc **$\mathrm{Mn^{2+}(aq)}$ en dessous de ce pH et $\mathrm{Mn(OH)_3(s)}$ au-dessus**. En particulier, en milieu fortement basique, le dioxygène peut oxyder $\mathrm{Mn(OH)_2}$.

### II.B — Dosage du dioxygène dissous dans l’eau par la méthode de Winkler

### Q17
#### Solution

La soude fait précipiter le manganèse(II) :

$$\mathrm{Mn^{2+}}+2\mathrm{OH^-}\longrightarrow\mathrm{Mn(OH)_2(s)}.$$

En milieu fortement basique, le domaine de cet hydroxyde est sous la frontière $\mathrm{O_2/H_2O}$. **Le dioxygène dissous peut donc être fixé quantitativement par oxydation du manganèse(II) en manganèse(III)**, le manganèse(II) étant en excès. En milieu très acide, au contraire, le dioxygène peut coexister avec $\mathrm{Mn^{2+}}$.

### Q18
#### Solution

Dans le modèle de l’énoncé, le précipité brun est **l’hydroxyde de manganèse(III)**. Son équation de formation à partir de l’hydroxyde de manganèse(II) est

$$\boxed{4\mathrm{Mn(OH)_2(s)}+\mathrm{O_2(aq)}+2\mathrm{H_2O}\longrightarrow4\mathrm{Mn(OH)_3(s)}}.$$

L’oxydation met en jeu un solide et du dioxygène dissous ; elle n’est pas instantanée. L’attente sous bouchon permet d’achever la consommation du dioxygène initial sans apport de l’air.

### Q19
#### Solution

L’acide neutralise l’excès de soude et permet la dissolution des hydroxydes :

$$\mathrm{H^+}+\mathrm{OH^-}\longrightarrow\mathrm{H_2O},$$

$$\mathrm{Mn(OH)_3(s)}+3\mathrm{H^+}\longrightarrow\mathrm{Mn^{3+}}+3\mathrm{H_2O},$$

$$\mathrm{Mn(OH)_2(s)}+2\mathrm{H^+}\longrightarrow\mathrm{Mn^{2+}}+2\mathrm{H_2O}.$$

À pH voisin de 1, le manganèse(III) est assez oxydant pour oxyder l’iodure, le potentiel du couple $\mathrm{Mn^{3+}/Mn^{2+}}$ étant supérieur à celui de $\mathrm{I_2/I^-}$. La réaction qui libère l’iode titrable est

$$\boxed{2\mathrm{Mn^{3+}}+2\mathrm{I^-}\longrightarrow 2\mathrm{Mn^{2+}}+\mathrm{I_2(aq)}}.$$

### Q20
#### Solution

**L’iodure ne doit pas être limitant** : tout le manganèse(III) formé par le dioxygène doit être réduit, faute de quoi on sous-estimerait la teneur en dioxygène. L’excès d’iodure favorise aussi le maintien de l’iode en solution par formation de triiodure, $\mathrm{I_2}+\mathrm{I^-}\rightleftharpoons\mathrm{I_3^-}$, sans changer la quantité d’iode titrable.

### Q21
#### Solution

Une mole de $\mathrm{O_2}$ forme quatre moles de manganèse(III) (Q18), qui libèrent deux moles de $\mathrm{I_2}$ (Q19). Ces deux moles consomment quatre moles de thiosulfate d’après la réaction (II.1). Pour le prélèvement homogène de volume $V_0$, on a donc à l’équivalence

$$c_1V_1=4c(\mathrm{O_2})V_0.$$

$$\boxed{c(\mathrm{O_2})=\frac{c_1V_1}{4V_0}}$$

Cette relation suppose, conformément à (II.2), que la variation de volume due aux réactifs est négligeable devant le volume d’eau analysé.

### Q22
#### Solution

Avec $V_1=8{,}3\,\mathrm{mL}$ et $V_0=50\,\mathrm{mL}$, on obtient avant arrondi $c(\mathrm{O_2})=2{,}075\times10^{-4}\,\mathrm{mol\,L^{-1}}$. La masse volumique donnée est $1{,}0\,\mathrm{kg\,L^{-1}}$. En divisant la concentration volumique par cette masse volumique, puis en convertissant les moles en micromoles, on trouve

$$\boxed{\frac{n(\mathrm{O_2})}{m_{\mathrm{eau}}}\simeq 2{,}1\times10^2\,\mu\mathrm{mol\,kg^{-1}}}.$$

### Q23
#### Solution

Sur la figure 3, la valeur obtenue, environ $208\,\mu\mathrm{mol\,kg^{-1}}$, correspond aux teintes vertes proches des contours de $200$ à $225\,\mu\mathrm{mol\,kg^{-1}}$, fréquentes dans les eaux de surface intertropicales. Elle vaut environ **2,3 fois le seuil de $90\,\mu\mathrm{mol\,kg^{-1}}$**. L’échantillon est suffisamment oxygéné au regard de ce critère.

## Partie III — Déperditions thermiques à travers les parois de l’aquarium

### III.A — Renouvellement de l’eau

### Q24
#### Solution

L’épaisseur de la vitre est petite devant son côté. On néglige les effets de bord et l’on modélise les conditions sur chaque face comme uniformes parallèlement à celle-ci. Dans ce modèle de paroi plane homogène, $T$ ne dépend spatialement que de $x$. La loi de Fourier donne

$$\boxed{\vec j_{\mathrm{th}}(x,t)=-\lambda_v\frac{\partial T}{\partial x}(x,t)\,\vec u_x}.$$

La dépendance temporelle subsiste pendant le régime transitoire.

### Q25
#### Solution

Le coefficient est la **diffusivité thermique du verre** :

$$\boxed{D_{\mathrm{th}}=\frac{\lambda_v}{\rho_v c_v}}.$$

Le rapport d’une conductivité en $\mathrm{W\,m^{-1}\,K^{-1}}$ à une capacité thermique volumique en $\mathrm{J\,m^{-3}\,K^{-1}}$ s’exprime en **$\mathrm{m^2\,s^{-1}}$**. Ici $D_{\mathrm{th}}\simeq 6{,}1\times10^{-7}\,\mathrm{m^2\,s^{-1}}$.

### Q26
#### Solution

Dans l’équation de la chaleur, on compare $\Delta T/\tau$ à $D_{\mathrm{th}}\Delta T/e_v^2$. Le temps caractéristique de diffusion à travers la vitre est donc

$$\tau\sim\frac{\rho_v c_v e_v^2}{\lambda_v}.$$

$$\boxed{\tau\sim 1{,}6\times10^2\,\mathrm s\ \text{, soit environ }2{,}7\,\mathrm{min}}$$

C’est un ordre de grandeur : le régime stationnaire est une limite asymptotique, et aucun seuil de proximité n’est fixé.

### III.B — Régime stationnaire

### Q27
#### Solution

En régime stationnaire, $\mathrm d^2T/\mathrm dx^2=0$. Le profil est affine. Les deux températures de surface imposées donnent, pour $0\leq x\leq e_v$,

$$\boxed{T(x)=T_{e,i}+(T_a-T_{e,i})\frac{x}{e_v}}.$$

Le gradient vaut $-6{,}0\times10^2\,\mathrm{K\,m^{-1}}$.

### Q28
#### Solution

Le graphe est le **segment de droite** joignant la surface côté eau à $18\,^\circ\mathrm C$ à la surface côté air à $12\,^\circ\mathrm C$ :

```text
T (°C)
18 |●
   |  ╲
   |    ╲
15 |      ●
   |        ╲
   |          ╲
12 |            ●
   +------+-----+----> x (cm)
    0    0,5   1,0
```

### III.C — Pertes de puissance thermique

On retient la consigne du texte, $T_e=18\,^\circ\mathrm C$, pour l’ensemble de cette section. L’indication $28\,^\circ\mathrm C$ sur la figure 6 est en contradiction avec cette consigne.

### III.C.1) Pertes par conduction thermique

### Q29
#### Solution

La puissance thermique $\Phi$ joue le rôle de l’intensité, la différence de température celui de la tension. Pour une plaque plane en régime stationnaire, la loi de Fourier donne $\Phi=\lambda S(T_{\mathrm{chaud}}-T_{\mathrm{froid}})/e$. On identifie la résistance dans la relation $T_{\mathrm{chaud}}-T_{\mathrm{froid}}=R_{\mathrm{cond}}\Phi$ :

$$\boxed{R_{\mathrm{cond}}=\frac{e}{\lambda S}\quad\text{en }\mathrm{K\,W^{-1}}}.$$

### Q30
#### Solution

Une même puissance traverse successivement le tartre et le béton : les résistances sont en série. Pour **une face** de surface $S=a^2$,

$$R_{\mathrm{cond}}=\frac{e_t}{\lambda_t S}+\frac{e_b}{\lambda_b S}.$$

Avec $e_t=0{,}0010\,\mathrm m$ et $e_b=0{,}10\,\mathrm m$ :

$$\boxed{R_{\mathrm{cond}}\simeq 6{,}0\times10^{-2}\,\mathrm{K\,W^{-1}}}.$$

### III.C.2) Prise en compte de pertes convectives et du rayonnement

### Q31
#### Solution

Chaque loi de transfert s’écrit $\Phi=hS[T(x_2)-T_a]$, d’où $R=1/(hS)$. Avec $T_a=285{,}15\,\mathrm K$ dans l’expression $h_{\mathrm{ray}}=4\varepsilon\sigma T_a^3$, on obtient $h_{\mathrm{ray}}\simeq4{,}76\,\mathrm{W\,m^{-2}\,K^{-1}}$. Pour une face,

$$R_{\mathrm{conv}}=\frac{1}{h_{\mathrm{conv}}S},$$

$$\boxed{R_{\mathrm{conv}}\simeq 7{,}1\times10^{-2}\,\mathrm{K\,W^{-1}}}.$$

Pour le rayonnement,

$$R_{\mathrm{ray}}=\frac{1}{4\varepsilon\sigma T_a^3 S},$$

$$\boxed{R_{\mathrm{ray}}\simeq 0{,}21\,\mathrm{K\,W^{-1}}}.$$

### Q32
#### Solution

Convection et rayonnement relient les **mêmes températures** $T_s=T(x_2)$ et $T_a$ : leurs résistances sont en parallèle. Le groupement est en série avec la conduction.

```text
                         ┌──[ Rconv ]──┐
Te ──[ Rcond ]── Ts ─────┤             ├── Ta
                         └──[ Rray  ]──┘
```

$$\boxed{R_{\mathrm{th}}=R_{\mathrm{cond}}+
\left(\frac{1}{R_{\mathrm{conv}}}+\frac{1}{R_{\mathrm{ray}}}\right)^{-1}}$$

La résistance extérieure équivalente vaut $R_{\mathrm{ext}}\simeq 0{,}0533\,\mathrm{K\,W^{-1}}$, d’où, pour une paroi tartre-béton,

$$\boxed{R_{\mathrm{th}}\simeq 0{,}113\,\mathrm{K\,W^{-1}}}.$$

### Q33
#### Solution

La puissance perdue par cette paroi est $\Phi=(T_e-T_a)/R_{\mathrm{th}}$. Entre la surface du béton et l’extérieur, $T_s-T_a=R_{\mathrm{ext}}\Phi$. Ainsi,

$$T(x_2)=T_a+\frac{R_{\mathrm{ext}}}{R_{\mathrm{th}}}(T_e-T_a).$$

$$\boxed{T(x_2)\simeq 14{,}8\,^\circ\mathrm C}$$

### III.C.3) Bilan des pertes thermiques

### Q34
#### Solution

Pour la vitre, la conduction est également en série avec l’association parallèle convection-rayonnement. L’émissivité étant la même que celle du béton, le coefficient radiatif est inchangé. Avec le coefficient convectif propre au verre,

$$R_1=\frac{e_v}{\lambda_v S}
+\frac{1}{S(h_{\mathrm{conv},v}+4\varepsilon_v\sigma T_a^3)}.$$

Les deux contributions valent respectivement $0{,}00909$ et $0{,}0288\,\mathrm{K\,W^{-1}}$. Il vient

$$\boxed{R_1\simeq 3{,}8\times10^{-2}\,\mathrm{K\,W^{-1}}}.$$

### Q35
#### Solution

Les six parois subissent le même écart de température ; leurs puissances s’ajoutent :

$$\Phi_{\mathrm{tot}}=(T_e-T_a)\left(\frac{1}{R_1}+\frac{5}{R_{\mathrm{th}}}\right).$$

La vitre perd environ $158\,\mathrm W$ et chacune des cinq autres faces environ $53\,\mathrm W$. Ainsi,

$$\boxed{\Phi_{\mathrm{tot}}\simeq 4{,}2\times10^2\,\mathrm W}.$$

**Un isolant de faible conductivité sur les faces opaques et un double vitrage pour la face avant** augmenteraient les résistances thermiques et réduiraient la puissance de chauffage nécessaire.

## Bilan

La vidange idéale du mètre cube d’eau prend environ **7,5 min**. Le pompage continu à $40\,\mathrm{m^3\,h^{-1}}$ demande **2,8 kW utiles**, essentiellement pour compenser le dénivelé entre surfaces libres. Le dosage donne **environ $210\,\mu\mathrm{mol\,kg^{-1}}$ de dioxygène**, au-dessus du seuil indiqué. À $18\,^\circ\mathrm C$ dans un air à $12\,^\circ\mathrm C$, les six parois perdent ensemble **environ 0,42 kW**.
