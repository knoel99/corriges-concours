# CCINP TPC — Modélisation de systèmes physiques ou chimiques 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Modélisation de systèmes physiques ou chimiques du concours CCINP, filière TPC, session 2024 (TPC7MO, durée 4 h, calculatrices autorisées, bibliothèques Python numpy et matplotlib supposées chargées). Sujet de 16 pages : **trois parties indépendantes** et une annexe (rappels des commandes numpy/matplotlib), **59 questions**, titré « En voiture ! ».

- **Partie I — Principe des capteurs pneumatiques (Q1–Q17)** : propagation des ondes acoustiques dans un tube souple (bilan de masse, équation d'Euler, distensibilité et compressibilité isentropique, équation de d'Alembert), puis traitement Python de données de comptage (algorithme 1) ;
- **Partie II — Modélisation microscopique d'un embouteillage routier (Q18–Q37)** : modèle de poursuite $f(X) = V_{max}(1-e^{-(X-X_{min})/20})$, trafic stationnaire, schéma d'Euler (algorithme 2), puis équation de transport du ralentissement en milieu continu ;
- **Partie III — Étude de la batterie d'une voiture électrique (Q38–Q59)** : électrochimie d'une cellule Li-ion NMC (demi-équations, capacité massique), cristallographie de LiNiO₂ (maille cfc), dispositif de charge à deux ALI, intégration numérique de la charge par la méthode des trapèzes et programme Python.

**Limite de la source** : le fichier `sujet.txt` de la filière TPC ne contient que la page de garde (PDF scanné, non OCRisé) ; le texte intégral retenu est celui de la même épreuve côté PC (PC7MO 2024, épreuve identique — constaté sur la session 2019 où PCMS006 et TPCMO06 ont le même contenu page pour page). Les figures 1 à 13 sont des images sans texte : pour les questions qui s'y appuient (Q31, Q17), la méthode est donnée et la réponse déductible du texte est indiquée, la limite étant signalée dans la revue.

## Partie I — Principe des capteurs pneumatiques

**I.1 — Propagation des ondes acoustiques dans un tube souple**

### Q1
#### Solution
La tranche d'air entre $x$ et $x+\mathrm{d}x$ a pour volume $A(x,t)\,\mathrm{d}x$, donc :

$$\mathrm{d}m(t) = \mu(x,t)\,A(x,t)\,\mathrm{d}x$$

$$\mathrm{d}m(t+\mathrm{d}t) = \mu(x,t+\mathrm{d}t)\,A(x,t+\mathrm{d}t)\,\mathrm{d}x$$

### Q2
#### Solution
Pendant $\mathrm{d}t$, le fluide entrant en $x$ (vitesse $v(x,t)$) apporte la masse contenue dans le volume $A(x,t)\,v(x,t)\,\mathrm{d}t$ :

$$\delta m_e = \mu(x,t)\,v(x,t)\,A(x,t)\,\mathrm{d}t$$

De même, en $x+\mathrm{d}x$ :

$$\delta m_s = \mu(x+\mathrm{d}x,t)\,v(x+\mathrm{d}x,t)\,A(x+\mathrm{d}x,t)\,\mathrm{d}t$$

### Q3
#### Solution
Bilan de masse sur la tranche entre $t$ et $t+\mathrm{d}t$ : $\mathrm{d}m(t+\mathrm{d}t) - \mathrm{d}m(t) = \delta m_e - \delta m_s$. En divisant par $\mathrm{d}x\,\mathrm{d}t$ et à la limite $\mathrm{d}x \to 0$ :

$$\boxed{\frac{\partial}{\partial t}\bigl[\mu(x,t)A(x,t)\bigr] + \frac{\partial}{\partial x}\bigl[\mu(x,t)A(x,t)v(x,t)\bigr] = 0}$$

### Q4
#### Solution
À l'ordre 1 : $\mu A = \mu_0 A_0 + \mu_0 a_1 + \mu_1 A_0$ et $\mu A v = \mu_0 A_0 v$ (les produits de petites perturbations avec $v$ sont d'ordre 2). L'équation de Q3 donne :

$$A_0\frac{\partial \mu_1}{\partial t} + \mu_0\frac{\partial a_1}{\partial t} + \mu_0 A_0\frac{\partial v}{\partial x} = 0$$

soit, après division par $\mu_0 A_0$, la relation (1) :

$$\boxed{\frac{1}{\mu_0}\frac{\partial \mu_1}{\partial t} + \frac{1}{A_0}\frac{\partial a_1}{\partial t} + \frac{\partial v}{\partial x} = 0 \quad (1)}$$

### Q5
#### Solution
Équation d'Euler pour un fluide parfait, sans pesanteur, en écoulement unidirectionnel selon $x$ :

$$\mu\left(\frac{\partial v}{\partial t} + v\frac{\partial v}{\partial x}\right) = -\frac{\partial P}{\partial x}$$

La dérivée particulaire $\frac{Dv}{Dt} = \frac{\partial v}{\partial t} + v\frac{\partial v}{\partial x}$ comporte le **terme local** $\frac{\partial v}{\partial t}$ (variation temporelle en un point fixe) et le **terme convectif** $v\frac{\partial v}{\partial x}$ (variation spatiale le long de la trajectoire).

### Q6
#### Solution
À l'ordre 1 ($P = P_0 + p_1$, $v$ petit, $\mu \simeq \mu_0$) : le terme convectif $v\partial v/\partial x$ est d'ordre 2, $\partial P_0/\partial x = 0$, d'où la relation (2) :

$$\boxed{\mu_0\frac{\partial v}{\partial t} = -\frac{\partial p_1}{\partial x} \quad (2)}$$

### Q7
#### Solution
Par définition $D = \frac{1}{A}\left(\frac{\partial A}{\partial P}\right)_S$, constante. Donc $\partial A = A\,D\,\partial P$ ; à l'ordre 1, avec $A = A_0 + a_1$ et $P = P_0 + p_1$ :

$$\boxed{a_1 = A_0\,D\,p_1 \quad (3)}$$

$a_1$ est bien proportionnel à $p_1$.

### Q8
#### Solution
Par définition $\chi_s = \frac{1}{\mu}\left(\frac{\partial \mu}{\partial P}\right)_S$, constante. À l'ordre 1, avec $\mu = \mu_0 + \mu_1$ :

$$\boxed{\mu_1 = \mu_0\,\chi_s\,p_1 \quad (4)}$$

$\mu_1$ est bien proportionnel à $p_1$.

### Q9
#### Solution
En reportant (3) et (4) dans (1) : $\frac{1}{A_0}\frac{\partial a_1}{\partial t} = D\frac{\partial p_1}{\partial t}$ et $\frac{1}{\mu_0}\frac{\partial \mu_1}{\partial t} = \chi_s\frac{\partial p_1}{\partial t}$, d'où la relation (5) :

$$\boxed{(\chi_s + D)\frac{\partial p_1}{\partial t} + \frac{\partial v}{\partial x} = 0 \quad (5)}$$

### Q10
#### Solution
En dérivant (5) par rapport à $t$ et en utilisant (2) dérivée par rapport à $x$ ($\frac{\partial^2 v}{\partial x\partial t} = -\frac{1}{\mu_0}\frac{\partial^2 p_1}{\partial x^2}$) :

$$(\chi_s+D)\frac{\partial^2 p_1}{\partial t^2} = \frac{1}{\mu_0}\frac{\partial^2 p_1}{\partial x^2}$$

soit l'équation de d'Alembert :

$$\boxed{\frac{\partial^2 p_1}{\partial t^2} = c^2\,\frac{\partial^2 p_1}{\partial x^2}}$$

$$\boxed{c = \frac{1}{\sqrt{\mu_0(\chi_s+D)}}}$$

Vérification de l'unité : $[\mu_0][\chi_s] = \mathrm{kg\cdot m^{-3}\cdot Pa^{-1}} = \mathrm{kg\cdot m^{-3}\cdot m\cdot s^2\cdot kg^{-1}} = \mathrm{s^2\cdot m^{-2}}$, donc $[c] = \mathrm{m\cdot s^{-1}}$. ✓

### Q11
#### Solution
$$c = \frac{1}{\sqrt{1{,}3 \times (6{,}6+5{,}1)\times 10^{-6}}} = \frac{1}{\sqrt{1{,}521\times 10^{-5}}} = \frac{1}{3{,}90\times 10^{-3}}$$

$$\boxed{c \approx 2{,}6\times 10^{2}\ \mathrm{m\cdot s^{-1}} \; (256\ \mathrm{m/s})}$$

La célérité est inférieure à celle du son dans l'air libre ($\approx 340$ m/s) : la souplesse du tube (distensibilité $D$) augmente la compressibilité effective du milieu.

**I.2 — Traitement des données numériques**

### Q12
#### Solution
Chaque passage de véhicule écrase le tube : le caoutchouc subit des cycles de compression répétés qui le fatiguent (perte d'élasticité, fissuration). Avec 24 créneaux horaires par jour et plusieurs centaines de véhicules par heure aux pics (tableau `mesures`), 15 jours représentent 360 heures de comptage, soit de l'ordre de $5\times 10^4$ écrasements cumulés ; au-delà, la surpression transmise au compteur n'est plus fidèle et le comptage devient défectueux. D'où la recommandation de changer le tube après 15 jours d'utilisation.

### Q13
#### Solution
Chaque ligne du tableau représente 24 heures de comptage : 10 lignes correspondent à

$$\boxed{10\ \text{jours d'enregistrement}}$$

### Q14
#### Solution
Le cinquième jour est la ligne d'indice 4 et le créneau 13 h–14 h est la colonne d'indice 13 (les tableaux Python sont indicés à partir de 0) :

```python
print(mesures[4][13])
```

### Q15
#### Solution
```python
for i in range(10):
    print('nombre de véhicules détectés le', i, 'ème jour :', np.sum(mesures[i]))
```

Instruction 2.1 : `range(10)` (ou `range(len(mesures))`) ; instruction 2.2 : `np.sum(mesures[i])`.

### Q16
#### Solution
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

Instructions 3 : 3.1 `range(10)`, 3.2 `range(24)`, 3.3 `mesures[i][j] > max`, 3.4 `mesures[i][j]`, 3.5 `i+1, j`, 3.6 `jour`, 3.7 `heure`, 3.8 `heure+1`.

### Q17
#### Solution
Figure 4 : diagramme à bâtons du premier jour. Instructions 4 :

```python
heure = [k for k in range(1,25)]
plt.bar(heure, mesures[0])          # 4.1 : bar ; 4.2 : mesures[0]
plt.grid()                          # 4.3
plt.xlabel('Heures')                # 4.4
plt.ylabel('Nombre de véhicules')   # 4.5
plt.title('Véhicules détectés par heure le premier jour')  # 4.6
```

- 4.1 : `bar` (diagramme à bâtons) ;
- 4.2 : `mesures[0]` (premier jour, 24 valeurs, heures 1 à 24) ;
- 4.3 : `grid()` ;
- 4.4 : `xlabel(...)` ;
- 4.5 : `ylabel(...)` ;
- 4.6 : `title(...)`.

## Partie II — Modélisation microscopique d'un embouteillage routier

**II.1 — Description du modèle**

### Q18
#### Solution
Pour $X \ge X_{min} = 7$ m : $f(X) = 30\,(1 - e^{-(X-7)/20})$ ; pour $X \le 7$ m : $f(X) = 0$. Allure :

```text
f (m/s)
 30 | - - - - - - - - - - - - -  asymptote Vmax = 30
    |              _______-----...
    |        ___--
    |     _-
  0 |____|______________________ X (m)
         7
```

$f$ est nulle sur $[0, X_{min}]$, strictement croissante et concave sur $[X_{min}, +\infty[$, avec $f(X_{min}) = 0$ et $f(X) \to V_{max}$ quand $X \to +\infty$. **C'est conforme au modèle** : vitesse nulle en dessous de la distance de sécurité $X_{min}$, puis croissance progressive vers la vitesse maximale autorisée, atteinte seulement asymptotiquement.

### Q19
#### Solution
En trafic stationnaire, $\dot{x}_n = V$ pour tout $n$, donc $f(X_n) = V$ pour tout $n$ : comme $f$ est strictement croissante (bijection de $[X_{min},+\infty[$ sur $[0, V_{max}[$), tous les $X_n$ sont égaux à la même valeur $X$ : **la distance intervéhiculaire est constante**.

L'inverse de $f$ donne $X = X_{min} - 20\ln\!\left(1 - \frac{V}{V_{max}}\right)$ : **$X$ augmente quand $V$ augmente**. On a $V < V_{max}$ strictement (car $f(X) < V_{max}$ pour $X$ fini) : **$V$ ne peut pas dépasser $V_{max}$**.

### Q20
#### Solution
Si $X \le X_{min}$, alors $f(X) = 0$ : la vitesse de chaque véhicule est nulle. Le trafic est **bloqué** (embouteillage, « bouchon »).

### Q21
#### Solution
$V = f(d)$ avec $V = 20$ m/s :

$$20 = 30\left(1 - e^{-(d-7)/20}\right)$$

$$e^{-(d-7)/20} = \frac{1}{3}$$

$$\boxed{d = 7 + 20\ln 3 \approx 29\ \mathrm{m}}$$

### Q22
#### Solution
La distance de sécurité conseillée vaut deux secondes de trajet à 20 m/s, soit $2 \times 20 = 40$ m. La distance du modèle ($d \approx 29$ m, soit environ 1,45 s à 20 m/s) est **inférieure** à 40 m : le modèle de poursuite est plus « serré » que la règle des deux secondes ; la règle du code de la route apporte une marge de sécurité supplémentaire.

**II.2 — Résolution numérique : étude de l'effet d'un ralentissement**

### Q23
#### Solution
La première sous-liste de `resultat` regroupe les $M$ positions du véhicule de tête :

```python
M = len(resultat[0])
```

### Q24
#### Solution
Matrice $L$ de taille $N \times M$ initialisée à 0 :

```python
L = np.zeros((N, M))
```

### Q25
#### Solution
À $t = 0$, le véhicule $n$ est en $x_n(0) = -n\,d$ :

```python
for n in range(N):
    L[n,0] = -d*n
```

Instructions 5.3 : `range(N)` ; 5.4 : `L[n,0]`.

### Q26
#### Solution
La première ligne de $L$ reçoit les positions successives du véhicule de tête :

```python
L[0,:] = resultat[0]
```

### Q27
#### Solution
```python
def f(X):
    if X > Xmin:
        return Vmax*(1 - np.exp(-(X-Xmin)/20))
    else:
        return 0
```

Instructions 6.1 : `X > Xmin` ; 6.2 : `Vmax*(1-np.exp(-(X-Xmin)/20))` ; 6.3 : `return 0`.

### Q28
#### Solution
Schéma d'Euler explicite sur la relation (6) $\dot{x}_n(t) = f(x_{n-1}(t) - x_n(t))$ :

$$\boxed{x_n^{m+1} = x_n^{m} + (t_{m+1}-t_m)\, f\!\left(x_{n-1}^{m} - x_n^{m}\right)}$$

### Q29
#### Solution
La seconde sous-liste de `resultat` contient les instants correspondants :

```python
T = resultat[1]
```

### Q30
#### Solution
```python
for m in range(1, M):
    for n in range(1, N):
        L[n,m] = L[n,m-1] + (T[m]-T[m-1])*f(L[n-1,m-1]-L[n,m-1])
```

(la position du véhicule 0 est déjà remplie ; on itère sur les instants $m \ge 1$ et les véhicules $n \ge 1$). Instructions 7.2 : `1, M` ; 7.3 : `1, N` ; 7.4 : `L[n,m] = L[n,m-1] + (T[m]-T[m-1])*f(L[n-1,m-1]-L[n,m-1])`.

### Q31
#### Solution
Sur la figure 7 (image non OCRisée ; méthode donnée ici), le front de ralentissement — zone où $X$ varie fortement — **remonte la file vers les $x$ décroissants** (depuis le véhicule de tête vers les derniers véhicules de la file). La vitesse de propagation se mesure à la pente du front dans le plan $(x,t)$ (distance parcourue par le front entre deux instants). Valeur déductible du modèle (Q35) : $c = d\,f'(d) \approx 14$ m/s $\approx 50$ km/h. La limite de lecture sur la figure est signalée dans la revue.

**II.3 — Étude de la propagation d'un ralentissement**

### Q32
#### Solution
Par définition $\dot{y}_n(t) = \dot{x}_n(t) - V$ et $V = f(d)$ (état uniforme), donc d'après (6) :

$$\boxed{\dot{y}_n(t) = f(X_n(t)) - f(d)}$$

### Q33
#### Solution
Développement limité de (7) à l'ordre 1 en $X_n$ autour de $d$ : $f(X_n) \simeq f(d) + f'(d)(X_n - d)$, d'où la relation (8) :

$$\boxed{\dot{y}_n(t) = f'(d)\,(X_n(t) - d) \quad (8)}$$

### Q34
#### Solution
$\dot{X}_n = \dot{x}_{n-1} - \dot{x}_n = (V + \dot{y}_{n-1}) - (V + \dot{y}_n) = \dot{y}_{n-1} - \dot{y}_n$. Avec (8) appliqué à $n-1$ et à $n$ :

$$\boxed{\dot{X}_n(t) = f'(d)\,\bigl(X_{n-1}(t) - X_n(t)\bigr)}$$

### Q35
#### Solution
En posant $x = x_n = -n d$, on a $X_{n-1}(t) = X(x+d, t)$. Développement limité à l'ordre 1 en espace : $X(x+d,t) \simeq X(x,t) + d\,\frac{\partial X}{\partial x}$. Avec Q34, $\frac{\partial X}{\partial t} = f'(d)\,d\,\frac{\partial X}{\partial x}$, soit l'équation de transport (9) :

$$\boxed{\frac{\partial X}{\partial t} - c\,\frac{\partial X}{\partial x} = 0 \quad (9)}$$

$$\boxed{c = d\,f'(d)}$$

### Q36
#### Solution
L'équation (9) n'est **pas réversible en temps** : le changement $t \to -t$ change le signe de $\frac{\partial X}{\partial t}$ et transforme l'équation en $\frac{\partial X}{\partial t} + c\frac{\partial X}{\partial x} = 0$. Elle n'est **pas réversible en $x$** non plus : $x \to -x$ change le signe de $\frac{\partial X}{\partial x}$. C'est une équation de transport **unidirectionnelle**.

### Q37
#### Solution
Vérification directe : pour $X(x,t) = X_0(x+ct)$, $\frac{\partial X}{\partial t} = c\,X_0'(x+ct)$ et $\frac{\partial X}{\partial x} = X_0'(x+ct)$, donc $\frac{\partial X}{\partial t} - c\frac{\partial X}{\partial x} = 0$. ✓

C'est une **onde progressive** (profil $X_0$ translaté sans déformation) se propageant vers les **$x$ décroissants** à la vitesse $c$. Interprétation physique : $c = d\,f'(d)$ est la **célérité de remontée du ralentissement vers l'amont** du trafic (produit de la distance intervéhiculaire par la pente de la loi de poursuite). C'est conforme à la figure 7 (front qui remonte la file), figure en image non lue directement.

## Partie III — Étude de la batterie d'une voiture électrique

**III.1 — Étude d'une cellule électrochimique d'une batterie de type lithium ion**

### Q38
#### Solution
$Z = 3$ : le lithium appartient à la **2ᵉ ligne (période 2)** et à la **1ʳᵉ colonne** de la classification périodique (groupe 1, métaux alcalins).

### Q39
#### Solution
Li : $1s^2 2s^1$. En perdant son électron de valence, il forme Li⁺ : $1s^2$, configuration à couche saturée (duet) identique à celle du gaz noble hélium : structure très stable, d'où l'ion Li⁺ le plus stable.

### Q40
#### Solution
Réduction des ions lithium :

$$\mathrm{Li^+ + e^- \rightarrow Li}$$

Insertion dans le graphite :

$$\mathrm{Li + C_6 \rightarrow LiC_6}$$

### Q41
#### Solution
En combinant : la demi-équation à l'électrode carbonée (décharge) est

$$\boxed{\mathrm{Li^+ + e^- + C_6 \rightarrow LiC_6}}$$

### Q42
#### Solution
Dans LiNiO₂ : Li à +I, O à −II, donc $1 + x_{\mathrm{Ni}} + 2(-2) = 0$ :

$$\boxed{x_{\mathrm{Ni}}(\mathrm{LiNiO_2}) = +\mathrm{III}}$$

Dans NiO₂ : $x_{\mathrm{Ni}} + 2(-2) = 0$ :

$$\boxed{x_{\mathrm{Ni}}(\mathrm{NiO_2}) = +\mathrm{IV}}$$

Désinsertion du lithium (oxydation du nickel) à l'électrode LiNiO₂ :

$$\boxed{\mathrm{LiNiO_2 \rightarrow NiO_2 + Li^+ + e^-}}$$

### Q43
#### Solution
En décharge : à l'électrode de graphite (anode) $\mathrm{LiC_6 \rightarrow C_6 + Li^+ + e^-}$ ; à l'électrode LiNiO₂ (cathode) $\mathrm{NiO_2 + Li^+ + e^- \rightarrow LiNiO_2}$. Bilan :

$$\boxed{\mathrm{LiC_6 + NiO_2 \rightarrow C_6 + LiNiO_2}}$$

### Q44
#### Solution
Une mole de LiNiO₂ libère une mole d'électrons ($z = 1$) : pour une masse $m$, $Q = F\,\frac{m}{M}$. Par gramme :

$$q = \frac{F}{M} = \frac{96\,500}{98} \approx 985\ \mathrm{C\cdot g^{-1}}$$

$$\boxed{q = \frac{985}{3600} \approx 0{,}27\ \mathrm{A\cdot h\cdot g^{-1}} \; (\approx 273\ \mathrm{mA\cdot h\cdot g^{-1}})}$$

### Q45
#### Solution
Les 196 modules sont en série : les f.é.m. s'ajoutent. Les 46 cellules en parallèle d'un module ne changent pas la tension (elles augmentent la capacité et le courant maximal). Donc :

$$\boxed{U_{bat} = 196 \times 3{,}7 = 725{,}2\ \mathrm{V} \approx 7{,}3\times 10^{2}\ \mathrm{V}}$$

**Étude cristalline de l'électrode LiNiO₂**

### Q46
#### Solution
Les ions O²⁻ occupent les **nœuds et les centres des faces** de la maille cubique (positions 4a d'une maille cfc). Les **sites octaédriques** sont le **centre de la maille** et les **milieux des arêtes** (positions 4b) ; les **sites tétraédriques** sont les 8 positions de coordonnées $(\pm\frac14, \pm\frac14, \pm\frac14)$ (positions 8c).

### Q47
#### Solution
$$N_{\mathrm{O^{2-}}} = 8\times\frac18 + 6\times\frac12 = 1 + 3$$

$$\boxed{N_{\mathrm{O^{2-}}} = 4 \text{ ions par maille}}$$

### Q48
#### Solution
La maille contient $Z = 4$ formules LiNiO₂ (4 O²⁻), donc 4 Ni et 4 Li⁺ par maille, en proportion égale 1:1.

- Ions Ni dans les sites octaédriques : $\frac{4}{4}$ :

$$\boxed{\text{taux d'occupation des sites octaédriques} = 100\ \%}$$

- Ions Li⁺ dans les sites tétraédriques : $\frac{4}{8}$ :

$$\boxed{\text{taux d'occupation des sites tétraédriques} = 50\ \%}$$

### Q49
#### Solution
Dans l'hypothèse de tangence cation–anion, la distance centre du site octaédrique–anion vaut $\frac{a}{2}$ le long d'une arête :

$$\frac{a}{2} = r(\mathrm{Ni}) + r(\mathrm{O^{2-}})$$

$$\boxed{a = 2\,(64 + 140)\ \mathrm{pm} = 408\ \mathrm{pm} = 4{,}08\ \text{\AA}}$$

### Q50
#### Solution
Dans un site tétraédrique, la distance centre du site–sommet (anion) vaut $\frac{a\sqrt{3}}{4}$. Le plus gros cation insérable sans déformer vérifie :

$$
\frac{a\sqrt{3}}{4} = r_{max} + r(\mathrm{O^{2-}})$$

$$r_{max} = \frac{408\times\sqrt{3}}{4} - 140 = 176{,}7 - 140$$

$$\boxed{r_{max} \approx 37\ \mathrm{pm}}$$

Or $r(\mathrm{Li^+}) = 60$ pm $> 37$ pm : **oui, le cristal est déformé** (dilatation locale de la maille) par la présence de l'ion lithium dans le site tétraédrique.

**III.2 — Détermination de la charge maximale d'une cellule**

### Q51
#### Solution
Aucun courant ne rentre dans l'entrée − de l'ALI1 (ALI idéal) : le nœud A est relié à $V_1$ et à $V_C$ par deux résistances $R$ identiques. Millman :

$$\boxed{V_A = \frac{V_1 + V_C}{2}}$$

### Q52
#### Solution
ALI2 idéal en régime linéaire : $V_+ = V_-$. Son entrée $+$ est au potentiel $V_D$ et son entrée − est reliée à sa sortie, au potentiel $U$ (tension aux bornes de la cellule) :

$$\boxed{V_D = U}$$

### Q53
#### Solution
Millman au nœud B (deux résistances $R$ vers $V_2$ et vers D) :

$$V_B = \frac{V_2 + V_D}{2}$$

$$\boxed{V_B = \frac{V_2 + U}{2}}$$

### Q54
#### Solution
ALI1 idéal en régime linéaire : $V_A = V_- = V_+ = V_B$, donc $\frac{V_1+V_C}{2} = \frac{V_2+U}{2}$, soit $V_C = V_2 + U - V_1$. Par ailleurs la cellule, parcourue par $I$, est reliée à C par la résistance $R_1$ : $U = V_C - R_1 I$, donc $V_C = U + R_1 I$. En égalant :

$$U + R_1 I = V_2 + U - V_1$$

$$\boxed{I = \frac{V_1 - V_2}{R_1}}$$

**L'intensité $I$ est constante si $V_1$ et $V_2$ sont constantes** (générateurs de tension fixes, ALI non saturés donc en régime linéaire).

### Q55
#### Solution
L'intensité est le débit de charge : $I(t) = \frac{\mathrm{d}Q}{\mathrm{d}t}$. Avec $Q(0) = 0$ :

$$\boxed{Q(t) = \int_{0}^{t} I(t')\,\mathrm{d}t'}$$

### Q56
#### Solution
En intégrant entre $t_k$ et $t_{k+1}$ :

$$\boxed{Q_{k+1} = Q_k + \int_{t_k}^{t_{k+1}} I(t)\,\mathrm{d}t}$$

### Q57
#### Solution
Méthode des trapèzes sur $[t_k, t_{k+1}]$ :

$$\int_{t_k}^{t_{k+1}} I(t)\,\mathrm{d}t \approx (t_{k+1}-t_k)\,\frac{I_k + I_{k+1}}{2}$$

d'où :

$$\boxed{Q_{k+1} \approx Q_k + (t_{k+1}-t_k)\,\frac{I_k + I_{k+1}}{2}}$$

### Q58
#### Solution
```python
charge = []                                  # liste des charges successives
Q = 0                                        # cellule initialement déchargée
for k in range(len(temps)-1):
    Q = Q + (temps[k+1]-temps[k]) * (intensite[k]+intensite[k+1]) / 2
    charge.append(Q)
Qmax = charge[-1]                            # dernière valeur = charge maximale
print(Qmax)                                  # en A·h, temps exprimés en heures
```

On retrouve $Q_{max} = 3{,}9$ A·h.

### Q59
#### Solution
D'après Q44, $Q_{max} = \frac{F}{M}\,m$, donc :

$$m = \frac{Q_{max}\,M}{F} = \frac{3{,}9 \times 3600 \times 98}{96\,500} = \frac{14\,040 \times 98}{96\,500}$$

$$\boxed{m \approx 14{,}3\ \mathrm{g}\ \text{de LiNiO}_2}$$

## Bilan

- **Partie I (capteur pneumatique)** : bilan de masse sur une tranche de fluide $\partial(\mu A)/\partial t + \partial(\mu A v)/\partial x = 0$, linéarisé à l'ordre 1 (Q3–Q4) ; équation d'Euler linéarisée $\mu_0\partial v/\partial t = -\partial p_1/\partial x$ (Q6) ; lois d'état linéarisées $a_1 = A_0 D p_1$ et $\mu_1 = \mu_0\chi_s p_1$ (Q7–Q8) ; combinaison donnant l'équation de d'Alembert $\partial_t^2 p_1 = c^2\partial_x^2 p_1$ avec $c = 1/\sqrt{\mu_0(\chi_s+D)} \approx 256$ m/s (Q9–Q11). Traitement Python : indexation à partir de 0 (`mesures[4][13]`), sommes par ligne (`np.sum`), recherche de maximum à deux boucles, diagramme à bâtons `plt.bar` (Q12–Q17).
- **Partie II (embouteillage)** : loi de poursuite $f$ croissante, nulle sous $X_{min}$, majorée par $V_{max}$ ; trafic stationnaire $X = f^{-1}(V) = X_{min} - 20\ln(1-V/V_{max})$, à $V = 20$ m/s : $d = 7 + 20\ln 3 \approx 29$ m < 40 m (règle des 2 s) (Q18–Q22) ; schéma d'Euler $x_n^{m+1} = x_n^m + (t_{m+1}-t_m)f(x_{n-1}^m - x_n^m)$ et remplissage de la matrice $L$ (Q23–Q30) ; linéarisation de la poursuite et milieu continu : équation de transport $\partial_t X - c\partial_x X = 0$, $c = d\,f'(d) \approx 14$ m/s, onde progressive vers les $x$ décroissants (Q31–Q37).
- **Partie III (batterie Li-ion)** : demi-équations $\mathrm{Li^+ + e^- + C_6 \rightleftharpoons LiC_6}$ et $\mathrm{LiNiO_2 \rightleftharpoons NiO_2 + Li^+ + e^-}$, bilan $\mathrm{LiC_6 + NiO_2 \rightleftharpoons C_6 + LiNiO_2}$ ; capacité massique $q = F/M \approx 0{,}27$ A·h/g (Q38–Q44) ; tension batterie $196 \times 3{,}7 \approx 725$ V (Q45) ; maille cfc de LiNiO₂ : 4 O²⁻, 4 Ni (100 % des sites octaédriques), 4 Li⁺ (50 % des sites tétraédriques), $a = 2(r_{\mathrm{Ni}} + r_{\mathrm{O^{2-}}}) = 408$ pm, $r_{max,t\acute{e}tra} \approx 37$ pm $< r(\mathrm{Li^+})$ : maille déformée (Q46–Q50) ; charge à courant constant $I = (V_1-V_2)/R_1$ par le montage à deux ALI (Q51–Q54) ; intégration par trapèzes $Q_{k+1} = Q_k + (t_{k+1}-t_k)(I_k+I_{k+1})/2$, $Q_{max} = 3{,}9$ A·h, masse de LiNiO₂ $m = Q_{max}M/F \approx 14{,}3$ g (Q55–Q59).
- **Pré-requis à revoir** : mécanique des fluides (équation d'Euler, dérivée particulaire, ondes acoustiques), ondes (équation de d'Alembert), équations de transport, électrochimie (demi-équations, loi de Faraday), cristallographie (maille cfc, sites interstitiels), électronique (ALI idéal, millman), intégration numérique (Euler explicite, méthode des trapèzes), Python (numpy, matplotlib).
- **Limites** : le `sujet.txt` TPC ne contient que la page de garde (PDF scanné) — texte PC7MO 2024 retenu (épreuve identique, cf. revue) ; les figures 1 à 13 sont des images non OCRisées (notamment figure 7 pour Q31) : méthodes données, valeurs déduites du texte ou du modèle, rien d'inventé (voir revue).
