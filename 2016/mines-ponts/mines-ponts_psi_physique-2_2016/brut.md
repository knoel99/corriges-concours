# Mines-Ponts PSI — Physique 2 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve, d'une durée de 4 h avec calculatrice autorisée, étudie quatre méthodes de mesure d'un champ magnétique : la compensation d'une force de Laplace (Q1–Q4), les oscillations d'une boussole étalonnée (Q5–Q10), l'effet Hall et sa chaîne de mesure (Q11–Q22), puis la magnétorésistance d'une couronne conductrice (Q23–Q25).

## Partie I — La balance de Cotton

### Q1
#### Solution

À vide, les seules actions extérieures sur l'ensemble mobile sont son poids et l'action du pivot, dont le moment suivant $Oz$ est nul. Notons $m_b$ la masse de cet ensemble et $x_G$ l'abscisse horizontale de $G$ dans le plan de la figure, comptée depuis $O$. Le bras de levier algébrique du poids est, au signe près, $x_G$. L'équilibre impose donc

$$m_b g x_G=0.$$

**On établit que, dans le modèle plan, $G$ est sur la verticale de $O$, mais pas nécessairement en $O$.** Par exemple, un centre de masse situé à la verticale sous $O$ convient. Pour conclure $G=O$, il faudrait savoir en outre que $G$ appartient à l'horizontale $CD$, ou que l'équilibre à vide est indifférent. Pour la suite, il suffit que le moment du poids à vide soit nul dans la position de mesure.

### Q2
#### Solution

En un point $P$ d'un arc plongé dans le champ, la force élémentaire est $\mathrm d\vec F=i\,\mathrm d\vec\ell\times\vec B$. Le champ est normal au plan du circuit et $\mathrm d\vec\ell$ est tangent au cercle de centre $O$. La force est donc radiale. Ainsi $\overrightarrow{OP}\times\mathrm d\vec F=\vec 0$ en chaque point ; hors du champ, la force est nulle. Par intégration,

$$\boxed{\vec{\mathcal M}_O(\text{arcs})=\vec 0}$$

### Q3
#### Solution

Sur le segment $A_3A_4$, le champ est uniforme. La force résultante $i\,\overrightarrow{A_3A_4}\times\vec B$, de norme $i\ell B$, est verticale vers le bas et s'applique au milieu $C$. Les autres portions rectilignes sont hors du champ. En orientant la normale $\hat n$ au dessin dans le sens de rotation qui abaisse le fléau gauche, il vient

$$\boxed{\vec{\mathcal M}_O(\text{Laplace})=d_1 i\ell B\,\hat n}$$

Les parties mobiles à vide ont retrouvé leur position initiale : leur poids n'apporte aucun moment suivant l'axe. Les masses ajoutées exercent par le plateau un moment opposé de norme $mgd_2$. L'équilibre donne $d_1 i\ell B=mgd_2$, soit

$$\boxed{B=\frac{mgd_2}{i\ell d_1}}$$

### Q4
#### Solution

La plus petite masse détectable est $\delta m=5\times10^{-5}\,\mathrm{kg}$. Pour des bras égaux,

$$\boxed{B_{\min}=\frac{\delta m\,g}{i\ell}=1\times10^{-3}\,\mathrm T}$$

Ce seuil de **1 mT** dépasse le champ terrestre, de l'ordre de quelques dizaines de microteslas. La balance convient en revanche à des champs de laboratoire, par exemple de l'ordre de $0{,}1\,\mathrm T$ dans l'entrefer d'un électroaimant.

## Partie II — Utilisation d’une boussole

### II.A — Étude générale

### Q5
#### Solution

Orientons $\alpha$ du champ vers le moment magnétique et notons $\hat n$ la normale positive au plan du mouvement. Le couple magnétique est $\vec\Gamma=-M_mB\sin\alpha\,\hat n$. Le poids passe par le pivot et celui-ci n'exerce pas de moment selon l'axe libre. Le théorème du moment cinétique donne

$$\boxed{J\ddot\alpha=-M_m B\sin\alpha}$$

Les équilibres sont $\alpha=k\pi$. L'alignement dans le sens du champ, $\alpha=2k\pi$, est stable ; l'alignement en sens contraire est instable. Près de zéro, on obtient $\ddot\alpha+\kappa B\alpha=0$, avec $\kappa=M_m/J$. Pour un lâcher sans vitesse à $\alpha(0)=\alpha_0$,

$$\boxed{\alpha(t)=\alpha_0\cos\!\left(\sqrt{\kappa B}\,t\right)}$$

La période est $T=2\pi/\sqrt{\kappa B}$. Un lâcher à $-\alpha_0$ donne l'opposé de la solution écrite.

### Q6
#### Solution

Le champ d'un fil rectiligne infini, à la distance $r$, a pour norme $\mu_0 I/(2\pi r)$. Ainsi $\mu_0 I$ a la dimension d'un champ multiplié par une longueur. Le champ recherché est linéaire en $I$ et la longueur caractéristique est $R$. Une seule des expressions proposées a la bonne dimension :

$$\boxed{B_0=\frac{\mu_0 I}{2R}}$$

### Q7
#### Solution

Posons $B_c=B(0)$ et $X=x/R$. À l'origine les deux bobines contribuent également :

$$\boxed{B_c=\left(\frac45\right)^{3/2}\frac{\mu_0 NI}{R}\simeq1{,}20\,\mathrm{mT}}$$

Les termes impairs des développements fournis s'annulent, et il n'y a pas de terme quadratique. Il reste

$$\frac{B(x)}{B_c}=1-\frac{144}{125}X^4+o(X^4).$$

À l'ordre quatre, une variation relative inférieure à $2\,\%$ par rapport au centre correspond à

$$|x|<R\left(\frac{125\times0{,}02}{144}\right)^{1/4}\simeq5{,}4\,\mathrm{cm}.$$

**La zone estimée par le développement limité s'étend à environ $5{,}4\,\mathrm{cm}$ de part et d'autre de $O$.** Si l'on utilise directement le champ non développé, la frontière $B(x)=0{,}98 B_c$ est à $|x|\simeq5{,}67\,\mathrm{cm}$.

### Q8
#### Solution

La boussole est étalonnée dans le champ central $B_c$. La loi de la période donne

$$\boxed{\kappa=\frac{4\pi^2}{B_cT^2}\simeq3{,}7\times10^5\,\mathrm{T^{-1}\,s^{-2}}}$$

Cette unité est aussi l'ampère par kilogramme, puisque $M_m$ s'exprime en $\mathrm{A\,m^2}$ et $J$ en $\mathrm{kg\,m^2}$.

### II.B — Applications au champ magnétique terrestre

### Q9
#### Solution

Schéma dans le méridien magnétique, avec détail du repère local :

```text
Au centre de la Terre               À Paris, dans le repère local
             M                      verticale sortante ↑ u_r
            /                                          |
           / rayon OM                                  M ─────→ u_θ (nord)
          O  ) θ                                        \ i
          ↓ +u_z, M_T                                    ↘ B
            sud magnétique
```

L'angle $\theta$ se mesure depuis l'axe dirigé vers le sud magnétique jusqu'au rayon $OM$ ; $i$ se mesure sous l'horizontale locale. À Paris, $B_r<0$ et $B_\theta>0$. D'après le champ dipolaire,

$$\tan i=\frac{-B_r}{B_\theta}=-2\cot\theta.$$

La branche correspondant à l'hémisphère nord magnétique donne

$$\boxed{\theta=90^\circ+\arctan\!\left(\frac{\tan i}{2}\right)\simeq135{,}7^\circ}$$

Si les axes coïncidaient, l'angle mesuré depuis le sud géographique serait $90^\circ+\lambda=138^\circ52'$. **L'axe du dipôle et l'axe de rotation terrestre ne coïncident donc pas dans ce modèle.**

### Q10
#### Solution

Avec un pivot vertical, seule la composante horizontale $B_H$ crée un moment suivant le pivot. Pour la période terrestre $T_P=2{,}31\,\mathrm s$,

$$B_H=\frac{4\pi^2}{\kappa T_P^2}\simeq2{,}02\times10^{-5}\,\mathrm T.$$

L'inclinaison mesurée donne alors le champ total :

$$\boxed{B=\frac{B_H}{\cos i}\simeq4{,}6\times10^{-5}\,\mathrm T}$$

À la surface de la Terre, $B_H=B_\theta$. La composante tangentielle du champ dipolaire conduit à

$$\boxed{M_T=\frac{4\pi R_T^3 B_H}{\mu_0\sin\theta}\simeq7{,}6\times10^{22}\,\mathrm{A\,m^2}}$$

## Partie III — Utilisation d’une sonde à effet Hall

### Q11
#### Solution

Le courant circule suivant la longueur $b$ ; il traverse la section $ac$. La relation $\vec j=nq\vec v$ avec $q=-e$ donne

$$\boxed{\vec v=-\frac{I_0}{neac}\,\hat u_x}$$

Avec $ac=6{,}0\times10^{-7}\,\mathrm{m^2}$, la norme de la vitesse de dérive est **$3{,}16\times10^4\,\mathrm{m\,s^{-1}}$**.

### Q12
#### Solution

Posons $v=\|\vec v\|$. Pour $\vec B=B\hat u_y$ avec $B>0$, la force magnétique sur un électron est

$$\vec F_m=-e\,\vec v\times\vec B=evB\,\hat u_z.$$

Les électrons s'accumulent du côté des $z$ croissants. En repérant $+\hat u_z$ de la face 2 vers la face 4, **la face 4 porte un excès de charge négative et la face 2 un excès de charge positive** par déficit d'électrons.

### Q13
#### Solution

En régime permanent, la vitesse transverse est nulle. La projection des forces suivant $\hat u_z$ donne $-eE_h+evB=0$, d'où

$$\boxed{E_h=vB=\frac{I_0 B}{neac}}$$

Les contacts opposés sont distants de $a$ suivant $\hat u_z$. Le potentiel décroît dans le sens du champ électrique, donc $V_4-V_2=-aE_h$. Il vient

$$\boxed{u_h=\gamma B,\qquad \gamma=-\frac{I_0}{nec}\simeq-94{,}7\,\mathrm{V\,T^{-1}}}$$

### Q14
#### Solution

La broche $c$ est reliée au point $A$ et la résistance est entre $s$ et $A$. Le courant qui la traverse de $s$ vers $A$ est $u/R$. Une partie $I_c$ entre dans la broche $c$ ; le reste est fourni à la charge. La loi des nœuds donne $u/R=I_0+I_c$, d'où

$$\boxed{R=\frac{u}{I_0+I_c}\simeq500\,\Omega}$$

### Q15
#### Solution

Le montage non inverseur impose de relier la face 2 à sa masse $M$ pour que son entrée mesure $V_4-V_2$. Or $M$ est déjà le retour de la source de courant, relié à un contact longitudinal de la plaquette. **Avec une masse commune, on court-circuite ainsi deux contacts qui ne sont pas nécessairement au même potentiel**, ce qui perturbe les courants et la tension à mesurer.

### Q16
#### Solution

Prenons $M$ pour référence. Au nœud non inverseur, le pont diviseur impose $V_+=R_2V_4/(R_1+R_2)$. Au nœud inverseur, de potentiel $V_-=V_+$, on a

$$\frac{V_2-V_-}{R_1}+\frac{u_s-V_-}{R_2}=0.$$

En substituant $V_+$, on obtient

$$\boxed{u_s=\frac{R_2}{R_1}(V_4-V_2)=\frac{R_2}{R_1}u_h}$$

Aucun des deux contacts de Hall n'est directement mis à la masse. Seule leur différence de potentiel intervient dans la sortie. Il y a amplification en tension pour **$R_2>R_1$**.

### Q17
#### Solution

Le courant $i_4$ fourni par la face 4 traverse successivement $R_1$ et $R_2$ vers la masse, sans entrer dans l'ALI. D'où

$$\boxed{R_{\mathrm{entrée},4}=\frac{V_4}{i_4}=R_1+R_2}$$

Cette résistance est finie : le montage prélève du courant sur un contact de Hall et risque de modifier la tension qu'il doit mesurer.

### Q18
#### Solution

L'entrée de la source de signal aboutit directement à l'entrée non inverseuse idéale : son courant est nul. La résistance d'entrée est donc **infinie**. En fonctionnement linéaire, la tension de la borne inverseuse, obtenue par division de la tension de sortie, vaut $u_e=Ru_s/(R+R')$. Ainsi

$$\boxed{A=\frac{u_s}{u_e}=1+\frac{R'}{R}}$$

### Q19
#### Solution

Pour recopier un potentiel sans prélever de courant, on choisit $R'/R\to0$. On peut supprimer $R$ (branche ouverte) et remplacer $R'$ par un fil entre sortie et entrée inverseuse. C'est un **suiveur de tension**, de gain unité et de résistance d'entrée infinie. On en interpose un sur chaque prise de Hall avant la soustraction.

### Q20
#### Solution

Voici le schéma de raccordement ; $S_4$ et $S_2$ sont les sorties des deux suiveurs et $S$ la sortie de l'ALI différentiel.

```text
Régulateur : e au +9 V ; s ─ R ─ A ; c reliée à A ; retour du 9 V en M.

                   B_H : normale à la plaquette, horizontale (sens −y)
                                  ↓
A ─ face 1 ──[ plaquette ; courant I0 suivant +x ]── face 3 ─ M
face 4 ─ entrée + du suiveur 4 ; S4 reliée à son entrée −
face 2 ─ entrée + du suiveur 2 ; S2 reliée à son entrée −

S4 ─ R1 ─ P ─ R2 ─ M
S2 ─ R1 ─ N ─ R2 ─ S
ALI différentiel : entrée + en P, entrée − en N, sortie en S.
Voltmètre : entre S et M.
```

On peut choisir $Ox$ vertical et $Oy$ horizontal suivant le méridien magnétique. La composante verticale du champ est alors parallèle au courant et ne crée pas de tension de Hall. Le sens $-\hat u_y$ pour $\vec B_H$ donne une sortie positive avec les conventions de Q13. Le montage emploie **cinq résistances** ($R$, deux $R_1$ et deux $R_2$) et **trois ALI**.

### Q21
#### Solution

Le gain différentiel vaut 10, d'où $u_h=2{,}00\,\mathrm{mV}$. La norme de la composante horizontale est

$$\boxed{B_H=\frac{R_1}{R_2}\frac{|u_s|}{|\gamma|}\simeq2{,}11\times10^{-5}\,\mathrm T=21{,}1\,\mathrm{\mu T}}$$

### Q22
#### Solution

Notons $\vec B'$ le champ propre. La nappe est invariante par translations suivant $x$ et $z$. Tout plan $z=\mathrm{constante}$ est un plan de symétrie des courants ; le champ magnétique, vecteur axial, lui est perpendiculaire en ses points. Ainsi $\vec B'=B'_z(y)\hat u_z$. La symétrie par rapport au plan médian $y=0$ impose que $B'_z$ soit impaire.

À l'intérieur, l'équation de Maxwell-Ampère se réduit à $\mathrm d B'_z/\mathrm dy=\mu_0 j$. Puisque $B'_z(0)=0$,

$$\boxed{\vec B'(y)=\mu_0\frac{I_0}{ac}\,y\,\hat u_z\qquad (|y|\le c/2)}$$

La norme est maximale aux faces $y=\pm c/2$ :

$$\boxed{B'_{\max}=\frac{\mu_0 I_0}{2a}\simeq2{,}1\,\mathrm{\mu T}}$$

Cela représente environ $10\,\%$ de $B_H$. Surtout, **ce champ propre n'a aucune composante suivant l'axe sensible $Oy$** : la force magnétique qu'il produit n'a pas de projection suivant $Oz$ et ne contribue pas à la tension de Hall mesurée dans ce modèle.

## Partie IV — Utilisation d’une magnétorésistance

### Q23
#### Solution

Dans le conducteur homogène en régime permanent, avant application du champ magnétique, $\vec j=\sigma\vec E$ avec $\sigma$ uniforme. La conservation du courant impose donc $\Delta V=0$. C'est aussi l'équation résultant d'une neutralité locale en volume ; la seule nullité de la charge *totale* ne suffirait pas à l'établir. Les rotations autour de $Oz$ et les translations suivant $Oz$ conservent le milieu et les potentiels imposés. Par unicité de la solution physique de l'équation de Laplace avec ces conditions aux limites, $V$ est invariant par ces transformations : **$V=V(r)$**.

On intègre $(rV')'=0$ et on utilise les valeurs aux deux rayons :

$$\boxed{V(r)=V_1+(V_2-V_1)\frac{\ln(r/r_1)}{\ln(r_2/r_1)}}$$

Le champ est $\vec E=E_r\hat u_r$, avec

$$\boxed{E_r=\frac{V_1-V_2}{r\ln(r_2/r_1)}}$$

L'intensité demandée est $E=|E_r|$.

### Q24
#### Solution

Le bilan stationnaire de Drude pour la vitesse de dérive est

$$\boxed{\lambda\vec v=-e(\vec E+\vec v\times\vec B)}$$

Comme $\vec B=B\hat u_z$, les trois projections donnent

$$\begin{aligned}
\lambda v_r&=-e(E_r+Bv_\theta),\\
\lambda v_\theta&=eBv_r,\\
v_z&=0.
\end{aligned}$$

Posons $\beta=eB/\lambda$. La résolution puis la relation $\vec j=-ne\vec v$ donnent

$$\boxed{\vec v=-\frac{eE_r}{\lambda(1+\beta^2)}\left(\hat u_r+\beta\hat u_\theta\right)}$$

$$\boxed{\vec j=\frac{ne^2E_r}{\lambda(1+\beta^2)}\left(\hat u_r+\beta\hat u_\theta\right)}$$

Les composantes axiales sont nulles ; pour un champ électrique sortant, $E_r=E$.

### Q25
#### Solution

Le courant à travers un cylindre orienté vers l'extérieur est le flux de la seule composante radiale :

$$I=2\pi rhj_r=\frac{2\pi hne^2}{\lambda(1+\beta^2)}\frac{V_1-V_2}{\ln(r_2/r_1)}.$$

Il est indépendant de $r$. Le rapport $(V_1-V_2)/I$ vaut

$$\boxed{R=\frac{\lambda\ln(r_2/r_1)}{2\pi hne^2}\left[1+\left(\frac{eB}{\lambda}\right)^2\right]}$$

Il en résulte

$$\boxed{R_0=\frac{\lambda\ln(r_2/r_1)}{2\pi hne^2}\simeq1{,}1\times10^2\,\Omega}$$

$$\boxed{\varepsilon=\left(\frac{eB}{\lambda}\right)^2\simeq7{,}9\times10^{-11}\quad\text{à }1{,}0\,\mathrm{mT}}$$

La variation de résistance est d'environ $9\,\mathrm{n\Omega}$. **Avec ces paramètres, l'effet est très peu sensible aux champs faibles.** Quadratique en $B$, il ne distingue pas les deux sens du champ.

## Bilan

La balance a un seuil de l'ordre du millitesla. Pour la Terre, la boussole donne un champ horizontal d'environ $20\,\mathrm{\mu T}$ et un champ total d'environ $46\,\mathrm{\mu T}$. La sonde de Hall, lue en différentiel sans charger les contacts, donne $21\,\mathrm{\mu T}$ pour la composante horizontale. Dans la couronne étudiée, même un champ de $1\,\mathrm{mT}$ ne produit qu'une variation relative de résistance de l'ordre de $10^{-10}$.
