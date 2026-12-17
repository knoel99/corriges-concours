# CCINP PC — Modélisation de systèmes physiques ou chimiques 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/10b4edb077f5c290e26afde7c6a064a8ac45b081#diff-de1b842cdf8d3f59d7a408b181fad8acce68191247cd48be741b9d8f16a26945) |

## Présentation du sujet

Épreuve spécifique filière PC du concours CCINP, session 2024 (épreuve mutualisée avec E3A-Polytech, code PC7MO, durée 4 h, calculatrices autorisées). Le sujet, intitulé « En voiture ! », comporte **trois parties indépendantes**, **59 questions** au total et une annexe rappelant les commandes utiles des bibliothèques Python `numpy` et `matplotlib.pyplot`.

- **Partie I — Principe des capteurs pneumatiques** (Q1–Q17) : propagation d'ondes acoustiques linéarisées dans un tube en caoutchouc déformable (conservation de la masse, équation d'Euler, distensibilité, compressibilité isentropique, équation de d'Alembert et célérité), puis traitement de données de comptage sous Python (tableaux, boucles, recherche de maximum, diagramme à bâtons) ;
- **Partie II — Modélisation microscopique d'un embouteillage routier** (Q18–Q37) : modèle de poursuite à N véhicules $\dot x_n = f(X_n)$, résolution numérique par la méthode d'Euler, puis linéarisation autour de l'état uniforme et équation de transport de la perturbation ;
- **Partie III — Étude de la batterie d'une voiture électrique** (Q38–Q59) : électrochimie d'une cellule Li-ion à cathode NMC 811 modélisée par $\mathrm{LiNiO_2}$ et anode en graphite, cristallographie de $\mathrm{LiNiO_2}$ (réseau cfc des ions O²⁻), charge à courant constant puis à tension constante (montage à deux ALI idéaux), calcul de la charge maximale par la méthode des trapèzes.

## Partie I — Principe des capteurs pneumatiques

**I.1 — Propagation des ondes acoustiques dans un tube souple.** On pose $A(x,t)=A_0+a_1(x,t)$, $\rho(x,t)=\rho_0+\rho_1(x,t)$, $P(x,t)=P_0+p_1(x,t)$. La vitesse $\vec v=v(x,t)\,\vec u_x$ est du premier ordre, comme les perturbations de section, de masse volumique et de pression.

On note $\rho$ la masse volumique $\mu$ de l'énoncé, avec $\rho_0=\mu_0$ et $\rho_1=\mu_1$.

### Q1
#### Solution
La masse de la tranche d'air entre $x$ et $x+dx$ vaut, à l'instant $t$ :

$$dm(t)=\rho(x,t)\,A(x,t)\,dx$$

et à l'instant $t+dt$ :

$$dm(t+dt)=\rho(x,t+dt)\,A(x,t+dt)\,dx$$

### Q2
#### Solution
On compte les flux algébriquement dans le sens des $x$ croissants. Pour $v(x,t)>0$, le fluide qui entre en $x$ occupe le cylindre de section $A(x,t)$ et de longueur $v(x,t)\,dt$ ; la masse entrante est :

$$\delta m_e=\rho(x,t)\,v(x,t)\,A(x,t)\,dt$$

La masse sortante en $x+dx$ pendant la même durée est :

$$\delta m_s=\rho(x+dx,t)\,v(x+dx,t)\,A(x+dx,t)\,dt$$

### Q3
#### Solution
Bilan de masse sur la tranche : $dm(t+dt)-dm(t)=\delta m_e-\delta m_s$, soit

$$\bigl[(\rho A)(x,t+dt)-(\rho A)(x,t)\bigr]\,dx
=\bigl[(\rho A v)(x,t)-(\rho A v)(x+dx,t)\bigr]\,dt$$

En divisant par $dx\,dt$ et en passant à la limite $dx,dt\to 0$ :

$$\boxed{\frac{\partial(\rho A)}{\partial t}+\frac{\partial(\rho A v)}{\partial x}=0}$$

### Q4
#### Solution
À l'ordre 1 : $\rho A\approx \rho_0A_0+\rho_0 a_1+A_0\rho_1$ (le produit $\rho_1 a_1$ est d'ordre 2) et $\rho A v\approx \rho_0A_0 v$. L'équation de Q3 donne :

$$\boxed{\rho_0\frac{\partial a_1}{\partial t}+A_0\frac{\partial \rho_1}{\partial t}+\rho_0A_0\frac{\partial v}{\partial x}=0}\quad(1)$$

soit, après division par $\rho_0A_0$ :

$$\frac{1}{A_0}\frac{\partial a_1}{\partial t}+\frac{1}{\rho_0}\frac{\partial \rho_1}{\partial t}+\frac{\partial v}{\partial x}=0$$

### Q5
#### Solution
Équation d'Euler d'un fluide parfait, sans viscosité ni pesanteur, en écoulement unidirectionnel :

$$\rho\left(\frac{\partial v}{\partial t}+v\frac{\partial v}{\partial x}\right)=-\frac{\partial P}{\partial x}$$

La dérivée particulaire $\frac{Dv}{Dt}=\frac{\partial v}{\partial t}+v\frac{\partial v}{\partial x}$ comporte le **terme local** $\frac{\partial v}{\partial t}$ et le **terme convectif** $v\frac{\partial v}{\partial x}$.

### Q6
#### Solution
Linéarisation au premier ordre ($\rho\approx\rho_0$, $P=P_0+p_1$, et $v\frac{\partial v}{\partial x}$ est d'ordre 2) :

$$\boxed{\rho_0\frac{\partial v}{\partial t}=-\frac{\partial p_1}{\partial x}}\quad(2)$$

### Q7
#### Solution
À l'équilibre, la définition de $D$ donne $\left(\frac{\partial A}{\partial P}\right)_{S,0}=A_0D$. En développant $A(P_0+p_1)$ au premier ordre autour de $P_0$ et en retranchant $A_0$, on obtient

$$\boxed{a_1=A_0D\,p_1}\quad(3)$$

### Q8
#### Solution
De même, $\left(\frac{\partial\rho}{\partial P}\right)_{S,0}=\rho_0\chi_s$. Le développement de $\rho(P_0+p_1)$ au premier ordre donne

$$\boxed{\rho_1=\rho_0\chi_s\,p_1}\quad(4)$$

### Q9
#### Solution
En portant (3) et (4) dans (1) divisée par $\rho_0 A_0$ : $\frac{1}{A_0}\frac{\partial a_1}{\partial t}=D\frac{\partial p_1}{\partial t}$ et $\frac{1}{\rho_0}\frac{\partial\rho_1}{\partial t}=\chi_s\frac{\partial p_1}{\partial t}$, donc :

$$\boxed{(\chi_s+D)\frac{\partial p_1}{\partial t}+\frac{\partial v}{\partial x}=0}\quad(5)$$

### Q10
#### Solution
En dérivant (5) par rapport à $t$ :

$$(\chi_s+D)\frac{\partial^2 p_1}{\partial t^2}+\frac{\partial^2 v}{\partial x\,\partial t}=0$$

et (2) par rapport à $x$ :

$$\rho_0\frac{\partial^2 v}{\partial x\,\partial t}=-\frac{\partial^2 p_1}{\partial x^2}$$

En éliminant $\frac{\partial^2 v}{\partial x\partial t}$ :

$$\frac{\partial^2 p_1}{\partial t^2}=c^2\frac{\partial^2 p_1}{\partial x^2}$$

$$\boxed{c=\frac{1}{\sqrt{\rho_0(\chi_s+D)}}}$$

C'est l'équation de d'Alembert. Unités : $[\rho_0\chi_s]=\mathrm{kg\,m^{-3}}\cdot\mathrm{m\,s^2\,kg^{-1}}=\mathrm{s^2\,m^{-2}}$, donc $[c]=\mathrm{m\,s^{-1}}$.

### Q11
#### Solution

$$c=\frac{1}{\sqrt{1{,}3\times(5{,}1+6{,}6)\times10^{-6}}}=\frac{1}{\sqrt{1{,}521\times10^{-5}}}$$

$$\boxed{c\approx 256\ \mathrm{m\,s^{-1}}\approx 2{,}6\times10^{2}\ \mathrm{m\,s^{-1}}}$$

C'est moins que la célérité du son dans l'air libre ($1/\sqrt{\rho_0\chi_s}\approx 341\ \mathrm{m\,s^{-1}}$) : la distensibilité $D$ du tube ralentit l'onde.

### Q12
#### Solution
Les écrasements répétés peuvent modifier la distensibilité $D$ du caoutchouc et provoquer des fuites. La surpression risque alors de devenir trop faible pour que le compteur détecte chaque passage. Le remplacement préventif limite ce risque. Le délai de 15 jours est une recommandation pratique que le modèle ne permet pas de calculer.

**I.2 — Traitement des données numériques.** Le tableau `mesures` a 10 lignes de 24 valeurs (une ligne = un jour, une colonne = une heure).

Dans l'algorithme 1, `file.readlines()` renvoie des chaînes de caractères. On suppose les lignes déjà converties en un tableau numérique `mesures`, comme le précise le texte du sujet.

### Q13
#### Solution
Chaque ligne représente 24 h, donc un jour ; le tableau comporte 10 lignes :

$$\boxed{\text{l'enregistrement a duré } 10 \text{ jours}}$$

### Q14
#### Solution
Les tableaux Python sont indicés à partir de 0 : le 5ᵉ jour est la ligne d'indice 4, et le créneau 13 h–14 h est la colonne d'indice 13 (la colonne 0 correspond à 0 h–1 h) :

```python
print(mesures[4][13])
```

### Q15
#### Solution
L'instruction 2.1 est `range(1, 11)` puisque le programme affiche `i` comme numéro du jour. L'instruction 2.2 est `np.sum(mesures[i-1])`.

```python
for i in range(1, 11):
    print('nombre de véhicules détectés le', i, 'ème jour :', np.sum(mesures[i-1]))
```

### Q16
#### Solution
Instructions 3 : 3.1 = `range(10)`, 3.2 = `range(24)`, 3.3 = `mesures[i][j] >= max`, 3.4 = `mesures[i][j]`, 3.5 = `i+1, j`, 3.6 = `jour`, 3.7 = `heure`, 3.8 = `heure+1` :

```python
max = 0
for i in range(10):
    for j in range(24):
        if mesures[i][j] >= max:
            max = mesures[i][j]
            jour, heure = i+1, j
print('le pic vaut', max, 'véhicules/heure')
print('pic atteint le', jour, 'ème jour entre', heure, 'et', heure+1, 'heures')
```

Le test `>=` retient le dernier maximum et définit `jour` et `heure` même si tous les comptages sont nuls.

### Q17
#### Solution
Les six instructions 4.1 à 4.6 se lisent dans l'ordre dans les appels à `plt` ci-dessous. Les hauteurs sont les 24 valeurs du premier jour.

```python
heure = [k for k in range(1, 25)]
plt.bar(heure, mesures[0])
plt.grid()
plt.xlabel('Heure')
plt.ylabel('Nombre de véhicules')
plt.title('Nombre de véhicules détectés le premier jour')
```

Pour afficher chaque graduation de 1 à 24 comme sur la figure 4, on peut ajouter `plt.xticks(heure)`.

## Partie II — Modélisation microscopique d'un embouteillage routier

**II.1 — Description du modèle.** Pour chaque suiveur, $\dot x_n=f(X_n)$ avec $X_n=x_{n-1}-x_n$. On prend $V_{max}=30\ \mathrm{m\,s^{-1}}$ et $X_{min}=7$ m.

La loi s'écrit $f(X)=V_{max}(1-e^{-(X-X_{min})/20})$ pour $X\ge X_{min}$ et $f=0$ sinon, les distances étant exprimées en mètres.

### Q18
#### Solution
La courbe est confondue avec l'axe des abscisses jusqu'à $X=7$ m. Pour $X>7$ m, la dérivée $f'(X)=1{,}5\,e^{-(X-7)/20}$ est positive et décroissante. La courbe est donc croissante et concave sur cette branche.

À 7 m, la pente à gauche est nulle et la pente à droite vaut $1{,}5\ \mathrm{s^{-1}}$. Il y a un **point anguleux**. La droite $f=30\ \mathrm{m\,s^{-1}}$ est asymptote horizontale.

```text
      f(X) (m/s)
      ^
 30   | - - - - - - - - - - - - - - - - - - - - - - - - - - -
      |                                       ****************
      |                                *******
      |                           *****
      |                       ****
 20   |                    ***
      |                 ***
      |               **
      |             **
      |            *
 10   |          **
      |         *
      |       **
      |      *
      |     *
  0   +====*--------------+--------------+--------------+-----> X (m)
      0    7             27             47             67
```

On a $f(7)=0$, $f(27)=30(1-e^{-1})\approx 19{,}0$ et $f(47)=30(1-e^{-2})\approx 25{,}9$ en $\mathrm{m\,s^{-1}}$.

La fonction est conforme au modèle. Elle est **croissante au sens large**, **comprise entre 0 et $V_{max}$** et **nulle pour $X\le X_{min}$**.

### Q19
#### Solution
En trafic stationnaire, tous les véhicules roulent à la même vitesse $V$, donc :

$$\begin{aligned}
\frac{dX_n}{dt}&=\dot x_{n-1}-\dot x_n\\
&=V-V\\
&=0.
\end{aligned}$$

$X$ est constante. D'après (6), $V=f(X)$ avec $f$ croissante, donc $X$ **augmente lorsque $V$ augmente**.

Comme $f(X)<V_{max}$ pour tout $X$ fini (asymptote), on ne peut pas dépasser $V_{max}$ :

$$\boxed{V<V_{max}\ \text{toujours}}$$

### Q20
#### Solution
Si $X\le X_{min}$, $f(X)=0$ : les véhicules sont à l'arrêt, le trafic est **embouteillé (bouchon)**.

### Q21
#### Solution
$V=f(d)$ avec $V=20\ \mathrm{m\,s^{-1}}$ :

$$20=30\left(1-e^{-(d-7)/20}\right)$$

$$e^{-(d-7)/20}=\frac{1}{3}$$

$$\boxed{d=7+20\ln 3\approx 29{,}0\ \mathrm{m}}$$

### Q22
#### Solution
La règle des deux secondes à $V=20\ \mathrm{m\,s^{-1}}$ donne une distance de $2\times 20=40$ m, **supérieure** à $d\approx 29$ m. Le modèle conduit donc à une distance intervéhiculaire plus faible que la distance de sécurité recommandée : à 40 m, le modèle imposerait $f(40)\approx 24\ \mathrm{m\,s^{-1}}>20\ \mathrm{m\,s^{-1}}$. La règle des deux secondes est plus prudente que le modèle.

**II.2 — Résolution numérique.** La matrice $L$ (N lignes, M colonnes) contient les positions : $L[n,m]=x_n(t_m)$.

### Q23
#### Solution
Dans l'algorithme 2, `file.readlines()` renvoie des chaînes. On suppose, comme le prévoit l'énoncé, que `resultat` a déjà été converti en deux listes numériques, positions puis instants. Le nombre de positions donne `M`.

```python
N, M = 10, len(resultat[0])    # 5.1 correspond à len(resultat[0])
```

### Q24
#### Solution
Instruction 5.2 (matrice N×M initialisée à 0, annexe A) :

```python
L = np.zeros((N, M))
```

### Q25
#### Solution
Instruction 5.3 = `range(N)` ; instruction 5.4 = `L[n, 0]`. Le membre de droite `= -d*n` figure déjà dans le programme.

```python
for n in range(N):
    L[n, 0] = -d*n
```

### Q26
#### Solution
Instruction 5.5 : recopier la première sous-liste de `resultat` (positions du véhicule de tête) dans la ligne 0 :

```python
L[0, :] = resultat[0]
```

### Q27
#### Solution
Instructions 6 : 6.1 = `X >= Xmin`, 6.2 = `Vmax*(1-np.exp(-(X-Xmin)/20))`, 6.3 = `return 0` :

```python
Vmax, Xmin = 30, 7
def f(X):
    if X >= Xmin:
        return Vmax*(1-np.exp(-(X-Xmin)/20))
    else:
        return 0
```

### Q28
#### Solution
La relation (6) s'écrit $\dot x_n=f(x_{n-1}-x_n)$. La méthode d'Euler explicite au pas $t_{m+1}-t_m$ donne la relation de récurrence :

$$\boxed{x_n^{m+1}=x_n^{m}+\left(t_{m+1}-t_m\right)f\!\left(x_{n-1}^{m}-x_n^{m}\right)}$$

### Q29
#### Solution
Instruction 7.1 : la liste `T` récupère la seconde sous-liste de `resultat` :

```python
T = resultat[1]
```

### Q30
#### Solution
Les blancs 7.2 et 7.3 sont respectivement `1, M` et `(1, N)`. Seule la première paire de parenthèses est déjà imprimée. L'instruction 7.4 applique la récurrence de Q28.

```python
for m in range(1, M):
    for n in range(1, N):
        L[n, m] = L[n, m-1] + (T[m]-T[m-1])*f(L[n-1, m-1] - L[n, m-1])
```

### Q31
#### Solution
Sur la figure 7, le milieu du couple le plus resserré passe d'environ 90 m à 6 s à environ 60 m à 17 s.  
Le ralentissement se propage donc vers les **$x$ décroissants** à la vitesse algébrique $(60-90)/(17-6)\approx -2{,}7\ \mathrm{m\,s^{-1}}$ par rapport à la route.

**II.3 — Étude de la propagation d'un ralentissement.** On linéarise autour de l'état uniforme $(V,d)$ avec $\dot y_n=\dot x_n-V$.

### Q32
#### Solution
D'après (6), $\dot x_n=f(X_n)$, donc :

$$\boxed{\dot y_n(t)=f(X_n(t))-f(d)}$$

### Q33
#### Solution
DL de $f$ à l'ordre 1 autour de $d$ (formule (7)) : $f(X_n)\approx f(d)+(X_n-d)f'(d)$. En reportant dans Q32 :

$$\boxed{\dot y_n=f'(d)\,(X_n-d)}\quad(8)$$

### Q34
#### Solution
Pour $n\ge 2$, les deux véhicules suivent (6), d'où $\dot X_n=\dot x_{n-1}-\dot x_n=f(X_{n-1})-f(X_n)$. Avec (8) appliqué aux véhicules $n-1$ et $n$ :

$$\dot X_n=f'(d)(X_{n-1}-d)-f'(d)(X_n-d)$$

$$\boxed{\dot X_n=f'(d)\,(X_{n-1}-X_n)}$$

### Q35
#### Solution
L'abscisse de référence $x=-nd$ du véhicule $n$ reste fixe au cours du temps. Ainsi $X_n(t)=X(x,t)$ et $\dot X_n(t)=\partial_t X(x,t)$ à $x$ fixé. Le véhicule précédent a pour abscisse de référence $x+d$.

Si $X$ varie peu sur la distance $d$, le développement au premier ordre donne

$$X_{n-1}(t)=X(x+d,t)\approx X(x,t)+d\,\partial_x X(x,t).$$

Par Q34, on obtient

$$\frac{\partial X}{\partial t}=f'(d)\,d\,\frac{\partial X}{\partial x}$$

$$\boxed{\frac{\partial X}{\partial t}-c\,\frac{\partial X}{\partial x}=0}\quad(9)$$

$$\boxed{c=d\,f'(d)}$$

### Q36
#### Solution
À $c$ fixé, remplacer $t$ par $-t$ ou $x$ par $-x$ change le signe d'une seule des deux dérivées. On obtient dans chaque cas $\partial_t X+c\,\partial_x X=0$. La propagation n'est donc **invariante ni par renversement du temps seul ni par réflexion de l'espace seule**.

L'inversion simultanée de $x$ et $t$ conserve (9). Cette absence de symétrie séparée n'empêche pas de retrouver un profil antérieur par translation.

### Q37
#### Solution
Pour $X(x,t)=g(x+ct)$ : $\frac{\partial X}{\partial t}=c\,g'$ et $\frac{\partial X}{\partial x}=g'$, donc $\frac{\partial X}{\partial t}-c\frac{\partial X}{\partial x}=cg'-cg'=0$ : ce sont des solutions de (9).

C'est une **onde progressive** qui se propage vers les $x$ **décroissants** à la vitesse $c$ (car $x+ct=\text{cste}\Rightarrow x=\text{cste}-ct$).

$c=d\,f'(d)$ est la **vitesse de remontée du ralentissement dans la file**. Numériquement, $f'(d)=\frac{V_{max}}{20}e^{-(d-7)/20}=\frac{30}{20}\times\frac{1}{3}=0{,}5\ \mathrm{s^{-1}}$, donc :

$$\boxed{c\approx 29\times 0{,}5\approx 14{,}5\ \mathrm{m\,s^{-1}}}$$

Le profil se déplace donc à $-14{,}5\ \mathrm{m\,s^{-1}}$ dans la **file de référence**, vers les véhicules de numéro croissant. La figure 7 montre bien cette remontée de la file.

Pour comparer les vitesses, il faut revenir à la **route**. Dans l'état uniforme, le véhicule repéré par $x=-nd$ se trouve en $x+Vt$. Au premier ordre, un point du profil pour lequel $x+ct$ reste constant a donc pour position sur la route $\text{cste}+(V-c)t$. Sa vitesse prévue est

$$V-c\approx +5{,}5\ \mathrm{m\,s^{-1}}.$$

Le modèle linéarisé ne reproduit donc pas le sens de propagation sur la route observé en Q31. Sur la figure 7, certains espacements tombent à environ 10 m, loin des 29 m de l'état uniforme. L'hypothèse de petite perturbation n'est plus vérifiée.

## Partie III — Étude de la batterie d'une voiture électrique

**III.1 — Cellule Li-ion (NMC 811).** La batterie étudiée comprend 196 modules en série, chacun réunissant 46 cellules en parallèle. En décharge, le graphite lithié constitue l'anode et l'oxyde la cathode. Pour les calculs, l'énoncé modélise l'oxyde NMC 811 par $\mathrm{LiNiO_2}$.

### Q38
#### Solution
Li (Z = 3) a pour configuration $1s^2 2s^1$ : il appartient à la **2ᵉ ligne (période 2)** et à la **1ʳᵉ colonne (groupe 1, alcalins)** de la classification périodique.

### Q39
#### Solution
L'ion Li+ a la configuration $1s^2$, identique à celle de l'hélium : la règle du **duet** est saturée, d'où la grande stabilité de Li+.

### Q40
#### Solution
**Remarque sur l'énoncé.** La page 11 parle de « décharge », mais la réduction de $\mathrm{Li^+}$ et son insertion dans le graphite décrivent la **charge**. On suit le sens demandé aux Q40 à Q42.

Réduction des ions lithium :

$$\mathrm{Li^+ + e^- \to Li}$$

Insertion dans la structure graphite :

$$\mathrm{Li + C_6 \to LiC_6}$$

### Q41
#### Solution
En combinant les deux étapes :

$$\boxed{\mathrm{Li^+ + e^- + C_6 \to LiC_6}}$$

### Q42
#### Solution
Dans LiNiO2, Li est à +I (comme Li+) et O à −II ; la neutralité $1+x+2\times(-2)=0$ donne :

$$\boxed{\mathrm{d.o.(Ni)=+III\ dans\ LiNiO_2}}$$

Dans NiO2 : $x+2\times(-2)=0$ :

$$\boxed{\mathrm{d.o.(Ni)=+IV\ dans\ NiO_2}}$$

En charge, la désinsertion de $\mathrm{Li^+}$ s'accompagne de l'oxydation du nickel.

$$\mathrm{LiNiO_2 \to NiO_2 + Li^+ + e^-}$$

### Q43
#### Solution
En additionnant Q41 et Q42, les ions $\mathrm{Li^+}$ et les électrons se simplifient. On obtient en **charge**

$$\boxed{\mathrm{LiNiO_2 + C_6 \to NiO_2 + LiC_6}}$$

En **décharge**, les deux demi-équations s'inversent et le nickel passe de $+\mathrm{IV}$ à $+\mathrm{III}$.

À l'anode (graphite), oxydation $\mathrm{LiC_6\to C_6+Li^++e^-}$ ; à la cathode, réduction $\mathrm{NiO_2+Li^++e^-\to LiNiO_2}$. Bilan :

$$\boxed{\mathrm{LiC_6 + NiO_2 \to C_6 + LiNiO_2}}$$

### Q44
#### Solution
Une mole de LiNiO2 échange une mole d'électrons (Q42), donc la capacité par gramme vaut :

$$q=\frac{F}{M}=\frac{96\,500}{98}\ \mathrm{C\,g^{-1}}\approx 985\ \mathrm{C\,g^{-1}}$$

Comme $1\ \mathrm{A\,h}=3600\ \mathrm{C}$, la capacité massique vaut

$$\boxed{Q=\frac{F}{3600\,M}\approx 0{,}274\ \mathrm{A\,h\,g^{-1}}=274\ \mathrm{mA\,h\,g^{-1}}}$$

### Q45
#### Solution
Les 46 cellules en parallèle d'un module délivrent la tension d'une seule cellule ; les 196 modules en série additionnent les tensions :

$$\boxed{U_{bat}=196\times 3{,}7=725{,}2\ \mathrm{V}\approx 725\ \mathrm{V}}$$

**Cristallographie de LiNiO2.** Les ions O²⁻ forment un réseau cfc ; Ni et Li+ occupent des sites interstitiels.

### Q46
#### Solution
Les ions O²⁻ occupent les **8 sommets et les centres des 6 faces** de la maille cfc. Les **sites tétraédriques** (8 par maille) sont situés au centre des 8 petits cubes, aux positions du type $(\frac14,\frac14,\frac14)a$ et équivalents ; les **sites octaédriques** (4 par maille) sont au **centre de la maille** $(\frac12,\frac12,\frac12)$ et au **milieu des 12 arêtes**.

### Q47
#### Solution

$$Z(\mathrm{O^{2-}})=8\times\frac18+6\times\frac12=4$$

$$\boxed{4\ \text{ions } \mathrm{O^{2-}} \text{ par maille}}$$

### Q48
#### Solution
Les quatre anions $\mathrm{O^{2-}}$ de la maille représentent $4/2=2$ unités de formule $\mathrm{LiNiO_2}$. On a donc

$$\boxed{2\ \mathrm{Ni}\ \text{et}\ 2\ \mathrm{Li^+}\ \text{par maille}}$$

Les huit sites tétraédriques sont intérieurs à la maille. Pour les sites octaédriques, le centre compte pour un et chaque milieu d'arête est partagé entre quatre mailles, soit $1+12/4=4$ sites.

Taux d'occupation des sites octaédriques par Ni (4 sites par maille) :

$$\boxed{\frac{2}{4}=50\ \%}$$

Taux d'occupation des sites tétraédriques par Li+ (8 sites par maille) :

$$\boxed{\frac{2}{8}=25\ \%}$$

### Q49
#### Solution
Dans un site octaédrique central, le cation est tangent aux anions des faces suivant la demi-arête de la maille : $r_++r_-=\frac{a}{2}$. Donc :

$$a=2\,(r(\mathrm{Ni})+r(\mathrm{O^{2-}}))=2\times(64+140)\ \mathrm{pm}$$

$$\boxed{a=408\ \mathrm{pm}=4{,}08\times10^{-10}\ \mathrm{m}}$$

### Q50
#### Solution
Du sommet au site tétraédrique voisin, les trois déplacements sont égaux à $a/4$. La distance entre ces deux points vaut donc $\sqrt{3(a/4)^2}=\frac{\sqrt3}{4}a$. Le plus gros cation insérable sans déformer la maille vérifie $r_{max}+r(\mathrm{O^{2-}})=\frac{\sqrt3}{4}a$ :

$$r_{max}=\frac{\sqrt3}{4}\times 408-140\approx 36{,}7\ \mathrm{pm}$$

$$\boxed{r_{max}\approx 37\ \mathrm{pm}}$$

Si les anions étaient jointifs le long des diagonales des faces, on aurait $a\sqrt2=4r_{\mathrm{O}}$ et donc $r_{max}=(\frac{\sqrt6}{2}-1)r_{\mathrm{O}}\approx 31$ pm. Ici, c'est la valeur de 37 pm obtenue avec la maille de Q49 qu'il faut comparer aux 60 pm de $\mathrm{Li^+}$.

$$\boxed{\text{oui, le cristal est déformé par la présence de } \mathrm{Li^+}}$$

**III.2 — Charge d'une cellule.** Charge en deux phases : courant constant $I=2{,}8$ A jusqu'à $U=3{,}7$ V, puis tension constante $U=3{,}7$ V.

Le dispositif de la figure 12 comporte deux générateurs $V_1$, $V_2$, des résistances $R$, une résistance $R_1$ et deux ALI idéaux en régime linéaire.

### Q51
#### Solution
Aucun courant ne pénètre dans l'entrée − de ALI1 (ALI idéal) : le nœud A est le point milieu de deux résistances $R$ montées entre les potentiels $V_1$ et $V_C$, donc (diviseur de tension) :

$$\boxed{V_A=\frac{V_1+V_C}{2}}$$

### Q52
#### Solution
ALI2 est monté en suiveur : son entrée + est au potentiel $U$ (borne de la cellule) et sa sortie est rebouclée sur son entrée − (point D). Le court-circuit virtuel ($V_+=V_-$) donne :

$$\boxed{V_D=U}$$

### Q53
#### Solution
Même raisonnement qu'en Q51 au nœud B, point milieu de deux résistances $R$ entre $V_2$ et $V_D=U$ (entrée + de ALI1, sans courant) :

$$\boxed{V_B=\frac{V_2+U}{2}}$$

### Q54
#### Solution
La résistance $R_1$ est branchée entre le point C et la cellule (tension $U$) et parcourue par le courant $I$ ; loi d'Ohm :

$$V_C=U+R_1 I$$

Court-circuit virtuel de ALI1 ($V_A=V_B$), avec Q51 et Q53 :

$$\frac{V_1+V_C}{2}=\frac{V_2+U}{2}$$

$$V_1+U+R_1 I=V_2+U$$

$$\boxed{I=\frac{V_2-V_1}{R_1}}$$

À $R_1$ fixée, $I$ est constante si et seulement si **$V_2-V_1$ est constante**. Pour la première phase, on peut par exemple fixer les deux tensions de façon que $V_2-V_1=R_1\times 2{,}8\ \mathrm{A}$.

### Q55
#### Solution
L'intensité est le débit de charge :

$$I=\frac{dQ}{dt}$$

La cellule étant initialement déchargée ($Q(0)=0$) :

$$\boxed{Q(t)=\int_0^t I(t')\,dt'}$$

### Q56
#### Solution
Par la relation de Chasles sur l'intégrale :

$$\boxed{Q_{k+1}=Q_k+\int_{t_k}^{t_{k+1}} I(t)\,dt}$$

### Q57
#### Solution
Méthode des trapèzes sur $[t_k,t_{k+1}]$ (formule rappelée dans l'énoncé) :

$$\int_{t_k}^{t_{k+1}}I(t)\,dt\approx \frac{t_{k+1}-t_k}{2}\,(I_k+I_{k+1})$$

Donc :

$$\boxed{Q_{k+1}\approx Q_k+\frac{t_{k+1}-t_k}{2}\,(I_k+I_{k+1})}$$

### Q58
#### Solution
Programme Python (listes `intensite` en A et `temps` en h) :

```python
charge = [0]
for k in range(len(intensite)-1):
    charge.append(charge[k] + (temps[k+1]-temps[k])*(intensite[k]+intensite[k+1])/2)
Qmax = charge[-1]
print('Qmax =', Qmax, 'A.h')
```

### Q59
#### Solution
D'après Q44, la capacité massique de LiNiO2 vaut $\frac{F}{3600\,M}$ en A·h·g⁻¹. Avec $Q_{max}=3{,}9$ A·h :

$$m=\frac{Q_{max}\times 3600\times M}{F}=\frac{3{,}9\times 3600\times 98}{96\,500}$$

$$\boxed{m\approx 14{,}3\ \mathrm{g}\approx 14\ \mathrm{g}\ \text{de } \mathrm{LiNiO_2}}$$

## Bilan

- **Partie I (capteur pneumatique)** : bilan de masse sur une tranche + équation d'Euler linéarisée + lois de comportement ($a_1=A_0Dp_1$, $\rho_1=\rho_0\chi_sp_1$) → équation (5) puis d'Alembert, célérité $c=1/\sqrt{\rho_0(\chi_s+D)}\approx 256\ \mathrm{m\,s^{-1}}$ (le tube souple ralentit l'onde par rapport à l'air libre) ; en Python : indexation à partir de 0, `np.sum`, doubles boucles avec mémorisation du maximum, `plt.bar`/`grid`/`xlabel`/`ylabel`/`title`.
- **Partie II (embouteillage)** : modèle de poursuite $V=f(X)$ ; état uniforme $V=f(d)$ avec $d=7+20\ln 3\approx 29$ m à 20 m/s (inférieur aux 40 m de la règle des deux secondes) ; Euler explicite $x_n^{m+1}=x_n^m+\Delta t\,f(x_{n-1}^m-x_n^m)$.
  La linéarisation donne l'équation de transport $\partial_t X-c\,\partial_x X=0$ avec $c=d\,f'(d)\approx 14{,}5\ \mathrm{m\,s^{-1}}$. L'onde remonte la file à cette vitesse dans la coordonnée de référence. Sur la route, la figure 7 donne environ $-3\ \mathrm{m\,s^{-1}}$.
- **Partie III (batterie Li-ion)** : en décharge, $\mathrm{LiC_6+NiO_2\to C_6+LiNiO_2}$ (Ni +IV → +III), capacité $Q\approx 0{,}274\ \mathrm{A\,h\,g^{-1}}$, tension batterie $196\times 3{,}7\approx 725$ V.
  La maille cfc contient 4 O²⁻, 2 Ni (50 % des sites octaédriques) et 2 Li+ (25 % des sites tétraédriques). Avec $a=408$ pm, le rayon maximal du site tétraédrique vaut environ 37 pm, inférieur à 60 pm. Li+ déforme donc le cristal.
  En phase de charge à courant constant, $I=(V_2-V_1)/R_1$ reste constante si $V_2-V_1$ est constante. La méthode des trapèzes donne $Q_{k+1}\approx Q_k+\frac{\Delta t_k}{2}(I_k+I_{k+1})$. On obtient $Q_{max}=3{,}9$ A·h soit $m\approx 14$ g de LiNiO2.
