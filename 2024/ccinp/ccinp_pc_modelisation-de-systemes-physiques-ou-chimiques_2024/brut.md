# CCINP PC — Modélisation de systèmes physiques ou chimiques 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique filière PC du concours CCINP, session 2024 (épreuve mutualisée avec E3A-Politech, code PC7MO, durée 4 h, calculatrices autorisées). Le sujet, intitulé « En voiture ! », comporte **trois parties indépendantes**, **59 questions** au total et une annexe rappelant les commandes utiles des bibliothèques Python `numpy` et `matplotlib.pyplot`.

- **Partie I — Principe des capteurs pneumatiques** (Q1–Q17) : propagation d'ondes acoustiques linéarisées dans un tube en caoutchouc déformable (conservation de la masse, équation d'Euler, distensibilité, compressibilité isentropique, équation de d'Alembert et célérité), puis traitement de données de comptage sous Python (tableaux, boucles, recherche de maximum, diagramme à bâtons) ;
- **Partie II — Modélisation microscopique d'un embouteillage routier** (Q18–Q37) : modèle de poursuite à N véhicules $\dot x_n = f(X_n)$, résolution numérique par la méthode d'Euler, puis linéarisation autour de l'état uniforme et équation de transport de la perturbation ;
- **Partie III — Étude de la batterie d'une voiture électrique** (Q38–Q59) : électrochimie d'une cellule Li-ion à cathode LiNiO2 (NMC 811) et anode graphite, cristallographie de LiNiO2 (réseau cfc des ions O²⁻), charge à courant constant puis à tension constante (montage à deux ALI idéaux), calcul de la charge maximale par la méthode des trapèzes.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures (schémas du tube, du trafic, de la cellule, du montage à ALI, courbes de charge, diagramme de trafic simulé) sont des images sans texte. Lorsqu'une question s'appuie sur une figure, la méthode est donnée et la réponse déductible du texte ou de la théorie est indiquée, avec la limite signalée (voir la revue).

## Partie I — Principe des capteurs pneumatiques

**I.1 — Propagation des ondes acoustiques dans un tube souple.** On pose $A(x,t)=A_0+a_1(x,t)$, $\rho(x,t)=\rho_0+\rho_1(x,t)$, $P(x,t)=P_0+p_1(x,t)$, $\vec v = v(x,t)\,\vec u_x$, avec des perturbations petites devant les valeurs d'équilibre.

### Q1
#### Solution
La masse de la tranche d'air entre $x$ et $x+dx$ vaut, à l'instant $t$ :

$$dm(t)=\rho(x,t)\,A(x,t)\,dx$$

et à l'instant $t+dt$ :

$$dm(t+dt)=\rho(x,t+dt)\,A(x,t+dt)\,dx$$

### Q2
#### Solution
Pendant $dt$, le fluide qui entre en $x$ occupe le cylindre de section $A(x,t)$ et de longueur $v(x,t)\,dt$ ; la masse entrante est :

$$\delta m_e=\rho(x,t)\,v(x,t)\,A(x,t)\,dt$$

La masse sortante en $x+dx$ pendant la même durée est :

$$\delta m_s=\rho(x+dx,t)\,v(x+dx,t)\,A(x+dx,t)\,dt$$

### Q3
#### Solution
Bilan de masse sur la tranche : $dm(t+dt)-dm(t)=\delta m_e-\delta m_s$, soit

$$\bigl[\rho A\bigr](x,t+dt)-\bigl[\rho A\bigr](x,t)=\bigl[\rho A v\bigr](x,t)-\bigl[\rho A v\bigr](x+dx,t)$$

En divisant par $dx\,dt$ et en passant à la limite $dx,dt\to 0$ :

$$\boxed{\frac{\partial(\rho A)}{\partial t}+\frac{\partial(\rho A v)}{\partial x}=0}$$

### Q4
#### Solution
À l'ordre 1 : $\rho A\approx \rho_0A_0+\rho_0 a_1+A_0\rho_1$ (le produit $\rho_1 a_1$ est d'ordre 2) et $\rho A v\approx \rho_0A_0 v$. L'équation de Q3 donne :

$$\rho_0\frac{\partial a_1}{\partial t}+A_0\frac{\partial \rho_1}{\partial t}+\rho_0A_0\frac{\partial v}{\partial x}=0$$

soit, après division par $\rho_0A_0$ :

$$\boxed{\frac{1}{A_0}\frac{\partial a_1}{\partial t}+\frac{1}{\rho_0}\frac{\partial \rho_1}{\partial t}+\frac{\partial v}{\partial x}=0}\quad(1)$$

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
$D=\frac{1}{A}\left(\frac{\partial A}{\partial P}\right)_S$ ; à l'ordre 1, $A\approx A_0$ et $\frac{\partial A}{\partial P}\approx\frac{\partial a_1}{\partial p_1}$, donc $D=\frac{1}{A_0}\frac{\partial a_1}{\partial p_1}$, d'où :

$$\boxed{a_1=A_0D\,p_1}\quad(3)$$

### Q8
#### Solution
De même, $\chi_s=\frac{1}{\rho}\left(\frac{\partial\rho}{\partial P}\right)_S\approx\frac{1}{\rho_0}\frac{\partial\rho_1}{\partial p_1}$, d'où :

$$\boxed{\rho_1=\rho_0\chi_s\,p_1}\quad(4)$$

### Q9
#### Solution
En portant (3) et (4) dans (1) : $\frac{1}{A_0}\frac{\partial a_1}{\partial t}=D\frac{\partial p_1}{\partial t}$ et $\frac{1}{\rho_0}\frac{\partial\rho_1}{\partial t}=\chi_s\frac{\partial p_1}{\partial t}$, donc :

$$\boxed{(\chi_s+D)\frac{\partial p_1}{\partial t}+\frac{\partial v}{\partial x}=0}\quad(5)$$

### Q10
#### Solution
En dérivant (5) par rapport à $t$ :

$$(\chi_s+D)\frac{\partial^2 p_1}{\partial t^2}+\frac{\partial^2 v}{\partial x\,\partial t}=0$$

et (2) par rapport à $x$ :

$$\rho_0\frac{\partial^2 v}{\partial x\,\partial t}=-\frac{\partial^2 p_1}{\partial x^2}$$

En éliminant $\frac{\partial^2 v}{\partial x\partial t}$ :

$$\frac{\partial^2 p_1}{\partial t^2}=c^2\frac{\partial^2 p_1}{\partial x^2},\qquad \boxed{c=\frac{1}{\sqrt{\rho_0(\chi_s+D)}}}$$

C'est l'équation de d'Alembert. Unités : $[\rho_0\chi_s]=\mathrm{kg\,m^{-3}}\cdot\mathrm{m\,s^2\,kg^{-1}}=\mathrm{s^2\,m^{-2}}$, donc $[c]=\mathrm{m\,s^{-1}}$.

### Q11
#### Solution

$$c=\frac{1}{\sqrt{1{,}3\times(5{,}1+6{,}6)\times10^{-6}}}=\frac{1}{\sqrt{1{,}521\times10^{-5}}}$$

$$\boxed{c\approx 256\ \mathrm{m\,s^{-1}}\approx 2{,}6\times10^{2}\ \mathrm{m\,s^{-1}}}$$

C'est moins que la célérité du son dans l'air libre ($1/\sqrt{\rho_0\chi_s}\approx 341\ \mathrm{m\,s^{-1}}$) : la distensibilité $D$ du tube ralentit l'onde.

### Q12
#### Solution
En vieillissant, le caoutchouc se microfissure (perte d'étanchéité : fuites) et perd de son élasticité (la distensibilité $D$ change). La surpression créée par l'écrasement du tube est alors amortie ou non transmise jusqu'au compteur, ce qui fausse le comptage (véhicules non détectés). Changer le tube après 15 jours garantit la fiabilité de la mesure (l'exemple d'archive du sujet couvre 10 jours, inférieur à 15 jours).

**I.2 — Traitement des données numériques.** Le tableau `mesures` a 10 lignes de 24 valeurs (une ligne = un jour, une colonne = une heure).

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
Instruction 2.1 : `range(10)` ; instruction 2.2 : `np.sum(mesures[i])` :

```python
for i in range(10):
    print('nombre de véhicules détectés le', i+1, 'ème jour :', np.sum(mesures[i]))
```

### Q16
#### Solution
Instructions 3 : 3.1 = `range(10)`, 3.2 = `range(24)`, 3.3 = `mesures[i][j] > max`, 3.4 = `mesures[i][j]`, 3.5 = `i+1, j`, 3.6 = `jour`, 3.7 = `heure`, 3.8 = `heure+1` :

```python
max = 0
for i in range(10):
    for j in range(24):
        if mesures[i][j] > max:
            max = mesures[i][j]
            jour, heure = i+1, j
print('le pic vaut', max, 'véhicules/heure')
print('pic atteint le', jour, 'ème jour entre', heure, 'et', heure+1, 'heures')
```

### Q17
#### Solution
4.1 = `bar`, 4.2 = `mesures[0]` (premier jour, d'après la légende de la figure 4), 4.3 = `grid()`, 4.4 = `xlabel('heure de la journée')`, 4.5 = `ylabel('nombre de véhicules')`, 4.6 = `title('nombre de véhicules détectés par heure le premier jour')` :

```python
heure = [k for k in range(1, 25)]
plt.bar(heure, mesures[0])
plt.grid()
plt.xlabel('heure de la journée')
plt.ylabel('nombre de véhicules')
plt.title('nombre de véhicules détectés par heure le premier jour')
```

## Partie II — Modélisation microscopique d'un embouteillage routier

**II.1 — Description du modèle.** N véhicules identiques, $\dot x_n=f(X_n)$ avec $X_n=x_{n-1}-x_n$, $f(X)=V_{max}(1-e^{-(X-X_{min})/20})$ pour $X\ge X_{min}$ et $f=0$ sinon, $V_{max}=30\ \mathrm{m\,s^{-1}}$, $X_{min}=7$ m.

### Q18
#### Solution
Allure : $f(X)=0$ pour $X\le 7$ m ; pour $X\ge 7$ m, $f$ part de 0 avec la pente $f'(7)=V_{max}/20=1{,}5\ \mathrm{s^{-1}}$, croît de façon concave et tend vers l'asymptote horizontale $V_{max}=30\ \mathrm{m\,s^{-1}}$. Valeurs : $f(7)=0$ ; $f(27)=30(1-e^{-1})\approx 19{,}0$ ; $f(47)=30(1-e^{-2})\approx 25{,}9\ \mathrm{m\,s^{-1}}$.

Oui, $f$ est conforme au modèle : elle est **croissante**, **comprise entre 0 et $V_{max}$**, et **nulle pour $X\le X_{min}$**.

### Q19
#### Solution
En trafic stationnaire, tous les véhicules roulent à la même vitesse $V$, donc :

$$\frac{dX_n}{dt}=\dot x_{n-1}-\dot x_n=V-V=0$$

$X$ est constante. D'après (6), $V=f(X)$ avec $f$ croissante, donc $X$ **augmente lorsque $V$ augmente**. Comme $f(X)<V_{max}$ pour tout $X$ fini (asymptote), on ne peut pas dépasser $V_{max}$ :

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
La règle des deux secondes à $V=20\ \mathrm{m\,s^{-1}}$ donne une distance de $2\times 20=40$ m, **supérieure** à $d\approx 29$ m. Le modèle conduit donc à une distance intervéhiculaire plus faible que la distance de sécurité recommandée : à 40 m, le modèle imposerait $f(40)\approx 24\ \mathrm{m\,s^{-1}}>20\ \mathrm{m\,s^{-1}}$. La règle des deux secondes est plus conservative que le modèle.

**II.2 — Résolution numérique.** La matrice $L$ (N lignes, M colonnes) contient les positions : $L[n,m]=x_n(t_m)$.

### Q23
#### Solution
`resultat` contient deux sous-listes (positions puis instants) ; M est le nombre de positions :

```python
M = len(resultat[0])    # instruction 5.1
```

### Q24
#### Solution
Instruction 5.2 (matrice N×M initialisée à 0, annexe A) :

```python
L = np.zeros((N, M))
```

### Q25
#### Solution
Instruction 5.3 = `range(N)` ; instruction 5.4 = `L[n, 0] = -d*n` :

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
Instructions 7 : 7.2 = `1, M` (ou `range(1, M)`), 7.3 = `1, N` (ou `range(1, N)`), 7.4 = la récurrence de Q28 appliquée à la matrice :

```python
for m in range(1, M):
    for n in range(1, N):
        L[n, m] = L[n, m-1] + (T[m]-T[m-1])*f(L[n-1, m-1] - L[n, m-1])
```

### Q31
#### Solution
Sur la figure 7, le front de ralentissement se propage vers les $x$ **décroissants** : la perturbation remonte la file depuis le véhicule de tête vers l'arrière, en sens contraire du déplacement des voitures. Sa vitesse de propagation vaut (théorie, Q35–Q37) :

$$\boxed{c=d\,f'(d)\approx 14{,}5\ \mathrm{m\,s^{-1}}\ \text{vers les } x \text{ décroissants}}$$

(la figure 7 étant une image non OCRisée, la valeur est celle, déductible, de la théorie ; l'ordre de grandeur attendu sur le graphique est bien d'une dizaine de m/s vers l'amont).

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
$\dot X_n=\dot x_{n-1}-\dot x_n=f(X_{n-1})-f(X_n)$. Avec (8) appliqué aux véhicules $n-1$ et $n$ :

$$\dot X_n=f'(d)(X_{n-1}-d)-f'(d)(X_n-d)$$

$$\boxed{\dot X_n=f'(d)\,(X_{n-1}-X_n)}$$

### Q35
#### Solution
$X_{n-1}(t)=X(x+d,t)$ avec $x=x_n$ ; DL à l'ordre 1 en espace : $X(x+d,t)\approx X(x,t)+d\frac{\partial X}{\partial x}$. Avec Q34 :

$$\frac{\partial X}{\partial t}=f'(d)\,d\,\frac{\partial X}{\partial x}$$

$$\boxed{\frac{\partial X}{\partial t}-c\,\frac{\partial X}{\partial x}=0}\quad(9),\qquad \boxed{c=d\,f'(d)}$$

### Q36
#### Solution
(9) est du premier ordre en $t$ et en $x$. Si $t\to -t$ (resp. $x\to -x$), elle devient $\frac{\partial X}{\partial t}+c\frac{\partial X}{\partial x}=0$, qui n'est pas (9) : l'équation est **irréversible dans le temps et selon $x$**. Elle sélectionne un unique sens de propagation.

### Q37
#### Solution
Pour $X(x,t)=g(x+ct)$ : $\frac{\partial X}{\partial t}=c\,g'$ et $\frac{\partial X}{\partial x}=g'$, donc $\frac{\partial X}{\partial t}-c\frac{\partial X}{\partial x}=cg'-cg'=0$ : ce sont des solutions de (9). C'est une **onde progressive** qui se propage vers les $x$ **décroissants** à la vitesse $c$ (car $x+ct=\text{cste}\Rightarrow x=\text{cste}-ct$).

$c=d\,f'(d)$ est la **vitesse de remontée du ralentissement dans la file**. Numériquement, $f'(d)=\frac{V_{max}}{20}e^{-(d-7)/20}=\frac{30}{20}\times\frac{1}{3}=0{,}5\ \mathrm{s^{-1}}$, donc :

$$\boxed{c\approx 29\times 0{,}5\approx 14{,}5\ \mathrm{m\,s^{-1}}}$$

C'est conforme à la figure 7 : le ralentissement remonte bien la file vers l'arrière (x décroissants).

## Partie III — Étude de la batterie d'une voiture électrique

**III.1 — Cellule Li-ion (NMC 811).** Batterie Tesla model 3 : 196 modules en série, 46 cellules en parallèle par module. Anode : graphite (insertion de Li dans C6) ; cathode : LiNiO2.

### Q38
#### Solution
Li (Z = 3) a pour configuration $1s^2 2s^1$ : il appartient à la **2ᵉ ligne (période 2)** et à la **1ʳᵉ colonne (groupe 1, alcalins)** de la classification périodique.

### Q39
#### Solution
L'ion Li+ a la configuration $1s^2$, identique à celle de l'hélium : la règle du **duet** est saturée, d'où la grande stabilité de Li+.

### Q40
#### Solution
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

Demi-équation à l'électrode LiNiO2 (désinsertion de Li+ pendant la décharge) :

$$\mathrm{LiNiO_2 \to NiO_2 + Li^+ + e^-}$$

### Q43
#### Solution
En décharge : à l'anode (graphite), oxydation $\mathrm{LiC_6\to C_6+Li^++e^-}$ ; à la cathode, réduction $\mathrm{NiO_2+Li^++e^-\to LiNiO_2}$. Bilan :

$$\boxed{\mathrm{LiC_6 + NiO_2 \to C_6 + LiNiO_2}}$$

### Q44
#### Solution
Une mole de LiNiO2 échange une mole d'électrons (Q42), donc la capacité par gramme vaut :

$$q=\frac{F}{M}=\frac{96\,500}{98}\approx 985\ \mathrm{C\,g^{-1}}$$

$$\boxed{Q=\frac{F}{3600\,M}\approx 0{,}27\ \mathrm{A\,h\,g^{-1}}\ (\approx 273\ \mathrm{mA\,h\,g^{-1}})}$$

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
La formule LiNiO2 et la neutralité électrique (4 O²⁻ par maille, charge totale −8) imposent 2 Ni et 2 Li+ par maille :

$$\boxed{2\ \mathrm{Ni}\ \text{et}\ 2\ \mathrm{Li^+}\ \text{par maille}}$$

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
Dans un site tétraédrique, la distance entre le centre du site et un sommet (anion) vaut $\frac{\sqrt3}{4}a$. Le plus gros cation insérable sans déformer la maille vérifie $r_{max}+r(\mathrm{O^{2-}})=\frac{\sqrt3}{4}a$ :

$$r_{max}=\frac{\sqrt3}{4}\times 408-140\approx 36{,}7\ \mathrm{pm}$$

$$\boxed{r_{max}\approx 37\ \mathrm{pm}}$$

(limite idéale d'un réseau cfc compact : $r_{max}=(\frac{\sqrt6}{2}-1)\,r_\mathrm{O}\approx 0{,}225\times 140\approx 31$ pm, même conclusion). Comme $r(\mathrm{Li^+})=60\ \mathrm{pm}>r_{max}$ :

$$\boxed{\text{oui, le cristal est déformé par la présence de } \mathrm{Li^+}}$$

**III.2 — Charge d'une cellule.** Charge en deux phases : courant constant $I=2{,}8$ A jusqu'à $U=3{,}7$ V, puis tension constante $U=3{,}7$ V. Dispositif à deux générateurs $V_1$, $V_2$, des résistances $R$, une résistance $R_1$ et deux ALI idéaux en régime linéaire (figure 12).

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

L'intensité est constante à condition que **$V_2-V_1$ soit constante** ($R_1$ étant fixée) — c'est le cas dans la première phase de la charge, où $V_1$ et $V_2$ sont maintenus fixes.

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
- **Partie II (embouteillage)** : modèle de poursuite $V=f(X)$ ; état uniforme $V=f(d)$ avec $d=7+20\ln 3\approx 29$ m à 20 m/s (inférieur aux 40 m de la règle des deux secondes) ; Euler explicite $x_n^{m+1}=x_n^m+\Delta t\,f(x_{n-1}^m-x_n^m)$ ; linéarisation → équation de transport $\partial_t X-c\,\partial_x X=0$ avec $c=d\,f'(d)\approx 14{,}5\ \mathrm{m\,s^{-1}}$, onde progressive irréversible remontant la file vers les $x$ décroissants.
- **Partie III (batterie Li-ion)** : redox $\mathrm{LiC_6+NiO_2\to C_6+LiNiO_2}$ (Ni +III → +IV), capacité $Q\approx 0{,}27\ \mathrm{A\,h\,g^{-1}}$, tension batterie $196\times 3{,}7\approx 725$ V ; maille cfc : 4 O²⁻, 2 Ni (50 % des sites octaédriques) et 2 Li+ (25 % des sites tétraédriques) par maille, $a=408$ pm, $r_{max}$ tétraédrique $\approx 37$ pm < 60 pm donc Li+ déforme le cristal ; charge CC-CV : $I=(V_2-V_1)/R_1$ constante si $V_2-V_1$ constante, $Q_{k+1}\approx Q_k+\frac{\Delta t_k}{2}(I_k+I_{k+1})$ (trapèzes), $Q_{max}=3{,}9$ A·h soit $m\approx 14$ g de LiNiO2.
- **Limites** : les figures du sujet sont des images non OCRisées (notamment les figures 7, 11 et 12) ; les questions concernées ont été traitées par la méthode et les réponses déductibles du texte ou de la théorie — détail dans la revue.
