# Mines-Ponts MP — Chimie 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

« Autour du silicium » comporte vingt questions à traiter en 1 h 30, sans calculatrice. Les cinq parties portent sur la structure du silicium, son diagramme potentiel-pH, la décharge d'une pile air-silicium, le dépôt électrolytique du silicium et la formation de couches d'oxyde sur le silicium ou son carbure.

## A) Structure électronique-cristallographie

### Q1
#### Solution

Dans la troisième période, la colonne 14 correspond à quatre électrons au-delà du cœur néon, soit quatorze électrons pour l'atome neutre. Le remplissage suit la règle de Klechkowski : ordre de $n+\ell$ croissant, puis de $n$ croissant en cas d'égalité. Le principe de Pauli limite chaque orbitale à deux électrons de spins opposés. Selon la règle de Hund, les deux électrons $3p$ occupent deux orbitales différentes avec des spins parallèles.

$$\boxed{1s^2\,2s^2\,2p^6\,3s^2\,3p^2}$$

La couche externe $n=3$ contient **quatre électrons de valence**.

### Q2
#### Solution

Dans les représentations condensées suivantes, chaque branche part de Si et $(\cdot\!\cdot)_3$ représente trois doublets non liants sur le fluor :

$$\boxed{\left[\mathrm{Si}\bigl({-}\mathrm{F}(\cdot\!\cdot)_3\bigr)_5\right]^-}$$

$$\boxed{\left[\mathrm{Si}\bigl({-}\mathrm{F}(\cdot\!\cdot)_3\bigr)_6\right]^{2-}}$$

Le premier ion a 40 électrons de valence : cinq doublets liants et quinze doublets non liants. Le second en a 48 : six doublets liants et dix-huit doublets non liants. **Si ne porte aucun doublet libre.** Dans cette écriture, sa charge formelle est respectivement $-1$ et $-2$ ; celle de chaque F est nulle.

### Q3
#### Solution

La coordinence est le nombre de plus proches voisins d'un atome. Dans la structure diamant, ces voisins forment un tétraèdre : **la coordinence vaut 4**.

Les sommets et les centres de faces donnent quatre atomes par maille conventionnelle cubique. Quatre des huit sites tétraédriques, intérieurs à la maille, sont occupés. La population est donc :

$$N=8\times\frac18+6\times\frac12+4=\boxed{8\ \text{atomes}}.$$

### Q4
#### Solution

Un atome de sommet et son voisin au site tétraédrique de coordonnées réduites $(1/4,1/4,1/4)$ sont distants du quart de la diagonale du cube. Le contact entre ces voisins impose :

$$\frac{\sqrt 3}{4}a=2r_{\mathrm{Si}}.$$

Avec $r_{\mathrm{Si}}=118\ \mathrm{pm}$, on obtient :

$$\boxed{a=\frac{8r_{\mathrm{Si}}}{\sqrt 3}\simeq 5{,}45\times10^{-10}\ \mathrm m}.$$

### Q5
#### Solution

La masse d'une maille est $8M(\mathrm{Si})/N_A$ et son volume est $a^3$. Ainsi :

$$
\begin{aligned}
\rho&=\frac{8M(\mathrm{Si})}{N_Aa^3}\\
&\simeq \frac{8\times 28\times10^{-3}}{6{,}0\times10^{23}\times(5{,}45\times10^{-10})^3}\ \mathrm{kg\,m^{-3}}\\
&\simeq \boxed{2{,}3\times10^3\ \mathrm{kg\,m^{-3}}}.
\end{aligned}
$$

## B) Diagramme potentiel-pH

### Q6
#### Solution

Le silicium solide, de nombre d'oxydation nul, est stable du côté des bas potentiels. Dans les trois espèces dissoutes, Si est au nombre d'oxydation $+\mathrm{IV}$ ; à potentiel suffisamment élevé, une augmentation du pH favorise leurs déprotonations successives.

| Domaine | Position | Espèce |
|---|---|---|
| 1 | Sous la frontière D–E–F–G | $\mathrm{Si(s)}$ |
| 2 | Au-dessus de DE, du côté acide | $\mathrm{H_4SiO_4}$ |
| 3 | Au-dessus de EF | $\mathrm{H_3SiO_4^-}$ |
| 4 | Au-dessus de FG, du côté le plus basique | $\mathrm{H_2SiO_4^{2-}}$ |

### Q7
#### Solution

Sur DE, la demi-équation de réduction est :

$$\mathrm{H_4SiO_4}+4\mathrm{H^+}+4e^-\rightleftharpoons \mathrm{Si(s)}+4\mathrm{H_2O}.$$

Les activités du solide pur et de l'eau solvant valent un. En assimilant l'activité du soluté à $C_2/C^\circ$, avec $C^\circ=1\ \mathrm{mol\,L^{-1}}$, la loi de Nernst donne :

$$E=E^\circ+\frac{0{,}060\ \mathrm V}{4}\log_{10}\!\left(\frac{C_2}{C^\circ}a_{\mathrm{H^+}}^4\right).$$

Puisque $\log_{10}a_{\mathrm{H^+}}=-\mathrm{pH}$, les coefficients cherchés, pour $E$ en volts et $C_2$ exprimée en $\mathrm{mol\,L^{-1}}$, sont :

$$
\begin{aligned}
a&=\boxed{-0{,}951\ \mathrm V},\\
b&=\boxed{-0{,}060\ \mathrm V},\\
c&=\boxed{+0{,}015\ \mathrm V}.
\end{aligned}
$$

### Q8
#### Solution

Au point D, le terme en pH est nul. Il reste :

$$\log_{10}\!\left(\frac{C_2}{C^\circ}\right)=\frac{-0{,}996-(-0{,}951)}{0{,}015}=-3.$$

La **concentration de tracé** est donc :

$$\boxed{C_{\mathrm{tr}}=10^{-3}\ \mathrm{mol\,L^{-1}}}.$$

### Q9
#### Solution

À la frontière de prédominance de deux formes acido-basiques successives, leurs activités sont égales, donc $\mathrm{pH}=\mathrm pK_a$. Ces frontières sont verticales puisqu'aucun électron n'intervient. Leurs abscisses sont celles de E et de F :

| Couple acide/base | $\mathrm pK_a$ |
|---|---:|
| $\mathrm{H_4SiO_4/H_3SiO_4^-}$ | **9,8** |
| $\mathrm{H_3SiO_4^-/H_2SiO_4^{2-}}$ | **13,1** |

### Q10
#### Solution

On calcule les variations de potentiel par unité de pH :

$$
\begin{aligned}
m_{EF}&=\frac{-1{,}832-(-1{,}584)}{13{,}1-9{,}8}\\
&\simeq\boxed{-0{,}075\ \mathrm V\ \text{par unité de pH}},\\
m_{FG}&=\frac{-1{,}913-(-1{,}832)}{14{,}0-13{,}1}\\
&=\boxed{-0{,}090\ \mathrm V\ \text{par unité de pH}}.
\end{aligned}
$$

Ces pentes correspondent respectivement à cinq et six protons consommés pour quatre électrons dans le sens de la réduction en silicium.

## C) Batterie air-silicium

### Q11
#### Solution

Notons $X^-=[(\mathrm{HF})_2\mathrm F]^-$ et $Y^-=[(\mathrm{HF})_3\mathrm F]^-$.

**À l'anode de silicium** (pôle négatif en décharge), Si est oxydé en fluorure neutre de silicium(IV) :

$$\boxed{\mathrm{Si(s)}+12X^-\longrightarrow \mathrm{SiF_4}+8Y^-+4e^-}.$$

**À la cathode de carbone poreux** (pôle positif), le dioxygène est réduit ; l'hydrogène nécessaire provient des anions du liquide ionique :

$$\boxed{\mathrm{O_2(g)}+12Y^-+4e^-\longrightarrow 2\mathrm{H_2O}+16X^-}.$$

L'eau est ici un **produit** de la réduction, non le solvant. Les coefficients conservent H, F et la charge sans introduire d'autre anion.

### Q12
#### Solution

L'hydrolyse de $\mathrm{SiF_4}$ par l'eau formée donne de la silice. Les quatre unités HF libérées convertissent quatre $X^-$ en quatre $Y^-$. L'équation de précipitation est :

$$\boxed{\mathrm{SiF_4}+2\mathrm{H_2O}+4X^-\longrightarrow\mathrm{SiO_2(s)}+4Y^-}.$$

En ajoutant cette réaction aux deux demi-équations, on élimine les électrons, les anions du liquide et les intermédiaires. Le bilan de décharge est :

$$\boxed{\mathrm{Si(s)}+\mathrm{O_2(g)}\longrightarrow\mathrm{SiO_2(s)}}.$$

### Q13
#### Solution

Une couche de silice continue qui masque le carbone ou bouche les pores entrave la réduction du dioxygène. Un dépôt discontinu laissant du carbone accessible et des chemins ouverts au dioxygène est moins pénalisant. **À charge passée égale, le dépôt qui préserve le mieux cette surface active est le plus favorable.**

Pour un courant constant et le bilan de Q12, la quantité de silice formée par unité de temps vaut $|I|/(4F)$. **À même quantité de silice nécessaire au blocage, le cas a), à faible courant, dure donc plus longtemps.** Le dessin des dépôts n'est pas lisible dans l'extrait : on ne peut pas attribuer à a) ou b) une morphologie observée, ni affirmer que le seuil de blocage est identique.

## D) Électrodéposition de silicium en sels fondus

### Q14
#### Solution

Le chlorure est plus facilement oxydable que le fluorure. Dans le bain fondu, le gaz attendu à l'anode est **le dichlore** :

$$\boxed{2\mathrm{Cl^-}\longrightarrow\mathrm{Cl_2(g)}+2e^-}.$$

Ce dégagement est cohérent avec l'alimentation en $\mathrm{SiCl_4}$ : sa conversion en $\mathrm{SiF_6^{2-}}$ libère quatre chlorures par Si, tandis que les six fluorures complexants sont restitués lors de la réduction cathodique.

### Q15
#### Solution

La réaction cathodique est :

$$\mathrm{SiF_6^{2-}}+4e^-\longrightarrow\mathrm{Si(s)}+6\mathrm{F^-}.$$

Pour une surface $S$ et une épaisseur déposée $h$, la masse du dépôt compact est $\rho Sh$. Si tout le courant sert au dépôt, la loi de Faraday impose :

$$\rho S\frac{\mathrm dh}{\mathrm dt}=\frac{M(\mathrm{Si})}{4F}|j_c|S.$$

Avec $|j_c|=1{,}0\times10^3\ \mathrm{A\,m^{-2}}$ et la masse volumique de Q5 :

$$\boxed{\frac{\mathrm dh}{\mathrm dt}=\frac{M(\mathrm{Si})|j_c|}{4F\rho}\simeq 3{,}2\times10^{-8}\ \mathrm{m\,s^{-1}}}.$$

Cela représente environ **$1{,}9\ \mathrm{\mu m}$ par minute**.

## E) Oxydation du silicium

### Q16
#### Solution

Pour $\mathrm{Si(s)}+\mathrm{O_2(g)}\longrightarrow\mathrm{SiO_2(s)}$, les données à 298 K donnent :

$$
\begin{aligned}
\Delta_{\mathrm r}H^\circ&=-904\ \mathrm{kJ\,mol^{-1}},\\
\Delta_{\mathrm r}S^\circ&=(47-19-205)\ \mathrm{J\,K^{-1}\,mol^{-1}}\\
&=-177\ \mathrm{J\,K^{-1}\,mol^{-1}},\\
\Delta_{\mathrm r}G^\circ&=\Delta_{\mathrm r}H^\circ-T\Delta_{\mathrm r}S^\circ\\
&\simeq-851\ \mathrm{kJ\,mol^{-1}}.
\end{aligned}
$$

Comme $\Delta_{\mathrm r}G^\circ=-RT\ln K^\circ$ :

$$\log_{10}K^\circ=-\frac{\Delta_{\mathrm r}G^\circ}{RT\ln 10}\simeq 149{,}5.$$

**$K^\circ$ est de l'ordre de quelques $10^{149}$** : sous une pression usuelle de dioxygène, la formation de silice est très favorisée thermodynamiquement. Cela ne préjuge pas de sa vitesse. D'après la loi de van 't Hoff :

$$\frac{\mathrm d\ln K^\circ}{\mathrm dT}=\frac{\Delta_{\mathrm r}H^\circ}{RT^2}.$$

L'oxydation étant exothermique, **$K^\circ$ diminue quand la température augmente** dans le domaine où la réaction reste exothermique.

### Q17
#### Solution

La dérivation de $x^2+Ax=Bt$ donne :

$$\frac{\mathrm dx}{\mathrm dt}=\frac{B}{2x+A}.$$

- **Couche mince, $x\ll A$ :** $x\simeq (B/A)t$. La croissance est linéaire. La traversée de l'oxyde oppose peu de résistance ; la réaction à l'interface silicium/silice contrôle alors la croissance dans le modèle usuel.
- **Couche épaisse, $x\gg A$ :** $x\simeq\sqrt{Bt}$. La loi est parabolique : le dioxygène doit diffuser à travers la silice jusqu'au silicium. La vitesse décroît comme $1/x$.

### Q18
#### Solution

**La réaction (2) correspond à l'oxydation passive.** Elle forme de la silice solide qui, en couche continue et adhérente, isole progressivement le carbure de l'atmosphère oxydante. La réaction (1) ne forme que des produits gazeux, SiO et CO : elle consomme le carbure sans laisser de couche protectrice.

### Q19
#### Solution

Les deux paramètres principaux sont **la température** et **la pression partielle de dioxygène au voisinage du matériau**. En retranchant (1) de (2), on obtient :

$$\mathrm{SiO(g)}+\tfrac12\mathrm{O_2(g)}\rightleftharpoons\mathrm{SiO_2(s)}.$$

La température agit sur la constante d'équilibre. À température et pression de SiO fixées, une pression de dioxygène plus élevée favorise la silice solide, donc la passivation.

### Q20
#### Solution

```text
                Atmosphère
              O₂ ↓     ↑ CO
        ── interface gaz / SiO₂ ──
           Couche de silice solide
              O₂ ↓     ↑ CO
        ── interface SiO₂ / SiC ──  front de réaction
               SiC massif
```

Le dioxygène diffuse vers l'interface interne, où le carbure est consommé et la silice formée. Le monoxyde de carbone produit diffuse en sens inverse vers l'atmosphère. **Par mole de SiC consommée, il entre $3/2$ mole de dioxygène et il sort une mole de CO.**

## Bilan

Le silicium diamant a quatre voisins par atome mais huit atomes par maille cubique. Son passage du degré d'oxydation $0$ à $+\mathrm{IV}$ met en jeu quatre électrons, aussi bien dans le diagramme potentiel-pH que dans le bilan de la pile. La silice formée a deux effets distincts : son dépôt peut bloquer la cathode de la pile, tandis qu'une couche adhérente protège le carbure en freinant le transport de l'oxygène.
