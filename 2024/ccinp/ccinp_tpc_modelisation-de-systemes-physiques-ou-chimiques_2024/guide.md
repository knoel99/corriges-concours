# CCINP TPC — Modélisation de systèmes physiques ou chimiques 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Modélisation de systèmes physiques ou chimiques du concours CCINP, filière TPC, session 2024 (TPC7MO, durée 4 h, **calculatrices autorisées**, Python utilisable : numpy et matplotlib supposés chargés, annexe de rappels). Sujet de 16 pages, titré « En voiture ! » : **trois parties indépendantes** et **59 questions** (Q1–Q59).

**Thèmes et notions mobilisées** :

- **Partie I — Principe des capteurs pneumatiques (Q1–Q17)** : acoustique linéaire dans un tube déformable (conservation de la masse, équation d'Euler, distensibilité, compressibilité isentropique, équation de d'Alembert), puis **Python** sur un tableau de comptage (indexation, sommes, maximum, diagramme à bâtons) ;
- **Partie II — Modélisation microscopique d'un embouteillage routier (Q18–Q37)** : modèle de poursuite (fonction $f$ exponentielle), trafic stationnaire, **schéma d'Euler explicite** sur un système couplé, puis passage au milieu continu et **équation de transport** ;
- **Partie III — Étude de la batterie d'une voiture électrique (Q38–Q59)** : électrochimie (cellule Li-ion NMC, demi-équations, capacité massique), **cristallographie** (maille cfc de LiNiO₂, sites interstitiels), électronique (montage à deux ALI, source de courant constant), **intégration numérique** (méthode des trapèzes) et programme Python.

**Difficulté et gestion du temps** : 4 h pour 59 questions, environ 4 minutes par question. Les trois parties sont indépendantes : en cas de blocage, changer de partie. **Questions rapides à ne pas manquer** : Q1–Q2 (définitions), Q5–Q8 (cours), Q11 (calcul direct), Q13–Q17 (code court), Q18–Q22 (étude de fonction), Q28 (Euler), Q32–Q35 (calculs guidés), Q38–Q45 (cours de chimie), Q46–Q50 (cfc classique), Q51–Q54 (millman), Q55–Q57 (intégration), Q59 (calcul final). Les questions de code (Q14–Q17, Q23–Q30, Q58) se préparent au brouillon.

**Limite de la source** : le `sujet.txt` de la filière TPC ne contient que la page de garde (PDF scanné, non OCRisé) ; le texte intégral retenu est celui de la même épreuve côté PC (PC7MO 2024, épreuve identique — constaté sur la session 2019 où PCMS006 et TPCMO06 ont le même contenu page pour page). Les figures 1 à 13 sont des images sans texte : pour les questions qui s'y appuient (Q17, Q31), la méthode est donnée et la réponse déductible du texte, la limite étant signalée dans la revue.

## Partie I — Principe des capteurs pneumatiques

Cette partie enchaîne l'établissement de l'équation de propagation dans le tube souple (I.1, Q1–Q11) et le traitement informatique des comptages (I.2, Q12–Q17). **Rappels de cours** : bilan de masse sur un système ouvert $\mathrm{d}m = \delta m_e - \delta m_s$ ; équation d'Euler $\mu\frac{Dv}{Dt} = -\frac{\partial P}{\partial x}$ avec $\frac{Dv}{Dt} = \frac{\partial v}{\partial t} + v\frac{\partial v}{\partial x}$ ; linéarisation à l'ordre 1 (on néglige les produits de perturbations) ; équation de d'Alembert $\frac{\partial^2 u}{\partial t^2} = c^2\frac{\partial^2 u}{\partial x^2}$ ; en Python, les tableaux sont indicés à partir de 0 et `np.sum(a)` somme les éléments de `a`.

**I.1 — Propagation des ondes acoustiques dans un tube souple**

### Q1
> [!INDICATION]
> Le système est la tranche d'air d'épaisseur $\mathrm{d}x$ entre $x$ et $x+\mathrm{d}x$ : sa masse est le produit masse volumique × volume de la tranche.

#### Solution
Le volume de la tranche à l'instant $t$ est $A(x,t)\,\mathrm{d}x$, donc :

$$\mathrm{d}m(t) = \mu(x,t)\,A(x,t)\,\mathrm{d}x$$

et à l'instant $t+\mathrm{d}t$ :

$$\mathrm{d}m(t+\mathrm{d}t) = \mu(x,t+\mathrm{d}t)\,A(x,t+\mathrm{d}t)\,\mathrm{d}x$$

### Q2
> [!INDICATION]
> Pendant $\mathrm{d}t$, le fluide qui entre en $x$ occupe le cylindre de section $A(x,t)$ et de longueur $v(x,t)\,\mathrm{d}t$.

> [!INDICATION]
> Même raisonnement en $x+\mathrm{d}x$ pour la masse sortante.

#### Solution
Masse entrante pendant $\mathrm{d}t$ :

$$\delta m_e = \mu(x,t)\,v(x,t)\,A(x,t)\,\mathrm{d}t$$

Masse sortante pendant $\mathrm{d}t$ :

$$\delta m_s = \mu(x+\mathrm{d}x,t)\,v(x+\mathrm{d}x,t)\,A(x+\mathrm{d}x,t)\,\mathrm{d}t$$

### Q3
> [!INDICATION]
> Écrire le bilan de masse $\mathrm{d}m(t+\mathrm{d}t) - \mathrm{d}m(t) = \delta m_e - \delta m_s$, développer à l'ordre 1 en $\mathrm{d}x$ et $\mathrm{d}t$, puis passer à la limite.

#### Solution
Le bilan donne $\frac{\partial(\mu A)}{\partial t}\mathrm{d}x\,\mathrm{d}t = -\frac{\partial(\mu A v)}{\partial x}\mathrm{d}x\,\mathrm{d}t$, d'où :

$$\boxed{\frac{\partial}{\partial t}\bigl[\mu A\bigr] + \frac{\partial}{\partial x}\bigl[\mu A v\bigr] = 0}$$

> [!METHODE]
> Bilan de masse sur une tranche fixe : toujours écrire « variation de masse = masse entrante − masse sortante », puis identifier les dérivées partielles.

### Q4
> [!INDICATION]
> Développer $\mu A$ et $\mu A v$ à l'ordre 1 en utilisant $\mu = \mu_0+\mu_1$, $A = A_0+a_1$ : un produit de deux petites perturbations est d'ordre 2.

#### Solution
$\mu A = \mu_0 A_0 + \mu_0 a_1 + \mu_1 A_0$ à l'ordre 1, et $\mu A v = \mu_0 A_0 v$ (car $v$ est d'ordre 1). D'où :

$$A_0\frac{\partial \mu_1}{\partial t} + \mu_0\frac{\partial a_1}{\partial t} + \mu_0 A_0\frac{\partial v}{\partial x} = 0$$

soit la relation (1) après division par $\mu_0 A_0$ :

$$\boxed{\frac{1}{\mu_0}\frac{\partial \mu_1}{\partial t} + \frac{1}{A_0}\frac{\partial a_1}{\partial t} + \frac{\partial v}{\partial x} = 0 \quad (1)}$$

### Q5
> [!INDICATION]
> Rappeler l'équation d'Euler d'un fluide parfait ; en écoulement unidirectionnel sans pesanteur, seul le gradient de pression selon $x$ subsiste.

> [!INDICATION]
> La dérivée particulaire se décompose en deux termes : lequel est la variation temporelle en un point fixe, lequel est lié au déplacement du fluide ?

#### Solution
$$\mu\left(\frac{\partial v}{\partial t} + v\frac{\partial v}{\partial x}\right) = -\frac{\partial P}{\partial x}$$

La dérivée particulaire $\frac{Dv}{Dt}$ comporte le **terme local** $\frac{\partial v}{\partial t}$ (variation en un point fixe de l'espace) et le **terme convectif** $v\frac{\partial v}{\partial x}$ (variation le long de la trajectoire du fluide).

### Q6
> [!INDICATION]
> Linéariser Euler à l'ordre 1 : $\mu \simeq \mu_0$, $P = P_0 + p_1$ avec $\partial P_0/\partial x = 0$, et le terme convectif est d'ordre 2.

#### Solution
Il reste la relation (2) :

$$\boxed{\mu_0\frac{\partial v}{\partial t} = -\frac{\partial p_1}{\partial x} \quad (2)}$$

### Q7
> [!INDICATION]
> $D = \frac{1}{A}(\partial A/\partial P)_S$ constante signifie $\partial A = A\,D\,\partial P$ : linéariser cette différentielle en remplaçant $A$ par $A_0$ au premier ordre et $P$ par $P_0 + p_1$.

#### Solution
$$a_1 = A_0\,D\,p_1$$

$$\boxed{a_1 = A_0\,D\,p_1 \quad (3)}$$

$a_1$ est proportionnel à $p_1$, de constante de proportionnalité $A_0 D$.

### Q8
> [!INDICATION]
> Même démarche avec $\chi_s = \frac{1}{\mu}(\partial\mu/\partial P)_S$.

#### Solution
$$\mu_1 = \mu_0\,\chi_s\,p_1$$

$$\boxed{\mu_1 = \mu_0\,\chi_s\,p_1 \quad (4)}$$

### Q9
> [!INDICATION]
> Reporter (3) et (4) dans (1) : chaque dérivée temporelle de $a_1$ ou $\mu_1$ fait apparaître une dérivée temporelle de $p_1$.

#### Solution
$\frac{1}{A_0}\partial_t a_1 = D\,\partial_t p_1$ et $\frac{1}{\mu_0}\partial_t\mu_1 = \chi_s\,\partial_t p_1$, donc (1) devient la relation (5) :

$$\boxed{(\chi_s + D)\frac{\partial p_1}{\partial t} + \frac{\partial v}{\partial x} = 0 \quad (5)}$$

### Q10
> [!INDICATION]
> Dériver (5) par rapport au temps, et éliminer $\partial^2 v/\partial x\partial t$ grâce à (2) dérivée par rapport à $x$. On obtient une équation aux dérivées partielles du second ordre en $p_1$ seule.

> [!INDICATION]
> Vérifier l'unité de la célérité à partir de $[\mu_0] = \mathrm{kg\cdot m^{-3}}$ et $[\chi_s] = [D] = \mathrm{Pa^{-1}}$.

#### Solution
$$(\chi_s+D)\frac{\partial^2 p_1}{\partial t^2} = \frac{1}{\mu_0}\frac{\partial^2 p_1}{\partial x^2}$$

C'est l'équation de d'Alembert :

$$\boxed{\frac{\partial^2 p_1}{\partial t^2} = c^2\,\frac{\partial^2 p_1}{\partial x^2}}$$

$$\boxed{c = \frac{1}{\sqrt{\mu_0(\chi_s+D)}}}$$

Unité : $[\mu_0(\chi_s+D)] = \mathrm{kg\cdot m^{-3}\cdot Pa^{-1}} = \mathrm{s^2\cdot m^{-2}}$, donc $[c] = \mathrm{m\cdot s^{-1}}$. ✓

> [!METHODE]
> Pour passer d'une équation couplant $p_1$ et $v$ à une équation en $p_1$ seule : dériver l'équation de bilan par rapport à la variable qui n'apparaît que par dérivée première dans l'autre équation.

### Q11
> [!INDICATION]
> Application numérique directe de la formule de Q10 avec les trois données.

#### Solution
$$c = \frac{1}{\sqrt{1{,}3 \times (6{,}6+5{,}1)\times 10^{-6}}} = \frac{1}{\sqrt{1{,}521\times 10^{-5}}} = \frac{1}{3{,}90\times 10^{-3}}$$

$$\boxed{c \approx 2{,}6\times 10^{2}\ \mathrm{m\cdot s^{-1}} \; (256\ \mathrm{m/s})}$$

Célérité inférieure à celle du son dans l'air libre ($\approx 340$ m/s) : la souplesse du tube ajoute une compressibilité (terme $D$).

**I.2 — Traitement des données numériques**

### Q12
> [!INDICATION]
> Quel phénomène mécanique subit le tube à chaque passage d'un véhicule ? Combien d'heures de comptage représentent 15 jours, et combien de passages cela fait-il avec les ordres de grandeur du tableau ?

#### Solution
Chaque passage écrase le tube : fatigue du caoutchouc sous des cycles de compression répétés. 15 jours = $15 \times 24 = 360$ heures de comptage ; avec plusieurs centaines de véhicules par heure aux pics, cela fait de l'ordre de $5\times 10^4$ écrasements cumulés. Au-delà, le tube perd son élasticité (fissuration), la surpression transmise s'atténue et le comptage devient défectueux : d'où le remplacement conseillé après 15 jours.

### Q13
> [!INDICATION]
> Relire la définition du tableau `mesures` : chaque ligne représente combien de temps ?

#### Solution
Chaque ligne = 24 h = un jour, donc 10 lignes :

$$\boxed{10\ \text{jours}}$$

### Q14
> [!INDICATION]
> Attention à l'indexation Python (à partir de 0) : 5ᵉ jour et créneau 13 h–14 h.

#### Solution
```python
print(mesures[4][13])
```

### Q15
> [!INDICATION]
> Parcourir les lignes du tableau et sommer chaque ligne avec `np.sum`.

#### Solution
```python
for i in range(10):
    print('nombre de véhicules détectés le', i, 'ème jour :', np.sum(mesures[i]))
```

Instruction 2.1 : `range(10)` ; instruction 2.2 : `np.sum(mesures[i])`.

### Q16
> [!INDICATION]
> Deux boucles emboîtées sur les lignes et les colonnes ; tester si la valeur dépasse le maximum courant, et mémoriser alors la valeur, le jour et l'heure.

> [!INDICATION]
> Pour l'affichage final « entre ... et ... heures », le créneau d'indice $j$ va de $j$ à $j+1$ heures ; le jour d'indice $i$ est le $(i+1)$-ème jour.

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

> [!PIEGE]
> Ne pas oublier le `+1` sur le jour (indice 0 = 1ᵉʳ jour) ni le `heure+1` dans l'affichage du créneau.

### Q17
> [!INDICATION]
> Relire l'annexe matplotlib : `plt.bar(x, hauteur)` pour un diagramme à bâtons, `plt.grid()`, `plt.xlabel`, `plt.ylabel`, `plt.title`. La figure 4 montre le premier jour.

#### Solution
```python
heure = [k for k in range(1,25)]
plt.bar(heure, mesures[0])          # 4.1 : bar ; 4.2 : mesures[0]
plt.grid()                          # 4.3
plt.xlabel('Heures')                # 4.4
plt.ylabel('Nombre de véhicules')   # 4.5
plt.title('Véhicules détectés par heure le premier jour')  # 4.6
```

- 4.1 : `bar` ; 4.2 : `mesures[0]` ; 4.3 : `grid()` ; 4.4 : `xlabel(...)` ; 4.5 : `ylabel(...)` ; 4.6 : `title(...)`.

(Figure 4 en image non OCRisée : le contenu attendu est le diagramme à bâtons décrit par l'énoncé.)

## Partie II — Modélisation microscopique d'un embouteillage routier

Cette partie propose un modèle de poursuite microscopique (II.1, Q18–Q22), sa résolution numérique par Euler (II.2, Q23–Q31), puis son passage au continu (II.3, Q32–Q37). **Rappels de cours** : trafic stationnaire = toutes les vitesses égales ; développement limité à l'ordre 1 $f(x) \simeq f(a) + (x-a)f'(a)$ ; schéma d'Euler explicite $y_{m+1} = y_m + \Delta t\, f(t_m, y_m)$ ; équation de transport $\partial_t u - c\,\partial_x u = 0$, solution $u(x,t) = u_0(x+ct)$, onde progressive vers les $x$ décroissants à la vitesse $c$ ; en Python, `np.zeros((N,M))` crée une matrice nulle, `L[n,m]` est l'élément d'indices $(n,m)$.

**II.1 — Description du modèle**

### Q18
> [!INDICATION]
> Étudier le signe, la monotonie et la limite de $f$ sur chaque morceau ; tracer l'allure (origine en $X = X_{min}$, asymptote horizontale).

> [!INDICATION]
> Le modèle exige : vitesse nulle en dessous d'une distance de sécurité, vitesse maximale autorisée jamais dépassée. Vérifier ces deux points.

#### Solution
$f(X) = 0$ pour $X \le 7$ m ; pour $X \ge 7$ m, $f(X) = 30(1-e^{-(X-7)/20})$, strictement croissante ($f' > 0$), concave, avec $f(7) = 0$ et $f(X) \to 30$ m/s par valeurs inférieures.

```text
f (m/s)
 30 | - - - - - - - - - - - - -  asymptote Vmax = 30
    |              _______-----...
    |        ___--
    |     _-
  0 |____|______________________ X (m)
         7
```

**Conforme au modèle** : vitesse nulle tant que $X \le X_{min}$ (sécurité), puis croissance progressive vers $V_{max}$ sans jamais la dépasser.

### Q19
> [!INDICATION]
> En régime stationnaire, $\dot{x}_n = V$ pour tout $n$ : que vaut $f(X_n)$ ? $f$ étant strictement croissante, que peut-on en conclure sur les $X_n$ ?

> [!INDICATION]
> Inverser la relation $V = f(X)$ (penser au logarithme) ; en déduire le sens de variation de $X$ avec $V$, et la position de $V$ par rapport à $V_{max}$.

#### Solution
$f(X_n) = V$ pour tout $n$ ; $f$ bijective strictement croissante de $[X_{min},+\infty[$ sur $[0,V_{max}[$ : tous les $X_n$ valent la même constante $X = f^{-1}(V)$. Donc **$X$ est constante**.

$$X = X_{min} - 20\ln\!\left(1-\frac{V}{V_{max}}\right)$$

$X$ **augmente quand $V$ augmente**. Comme $f(X) < V_{max}$ pour $X$ fini, **$V < V_{max}$ strictement** : $V$ ne peut pas dépasser $V_{max}$.

### Q20
> [!INDICATION]
> Que vaut $f(X)$ quand $X \le X_{min}$ ?

#### Solution
$f(X) = 0$ : tous les véhicules sont à l'arrêt. Le trafic est **bloqué** (bouchon).

### Q21
> [!INDICATION]
> Résoudre $20 = 30(1 - e^{-(d-7)/20})$ : isoler l'exponentielle, passer au logarithme.

#### Solution
$$e^{-(d-7)/20} = 1 - \frac{20}{30} = \frac13$$

$$\boxed{d = 7 + 20\ln 3 \approx 29\ \mathrm{m}}$$

### Q22
> [!INDICATION]
> Deux secondes de trajet à 20 m/s représentent quelle distance ? Comparer à $d$.

#### Solution
Distance des « deux secondes » : $2 \times 20 = 40$ m. Or $d \approx 29$ m (environ 1,45 s à 20 m/s) : la distance du modèle est **inférieure** à la distance réglementaire des 40 m. La règle des deux secondes est donc plus prudente que le modèle (marge de sécurité).

**II.2 — Résolution numérique : étude de l'effet d'un ralentissement**

### Q23
> [!INDICATION]
> `resultat` contient deux sous-listes : la première regroupe les positions du véhicule de tête. La taille $M$ est la longueur de cette sous-liste.

#### Solution
```python
M = len(resultat[0])
```

### Q24
> [!INDICATION]
> Annexe numpy : `np.zeros((n,m))` crée une matrice $n \times m$ de zéros. Ici $N \times M$.

#### Solution
```python
L = np.zeros((N, M))
```

### Q25
> [!INDICATION]
> À $t=0$, $x_n(0) = -n d$ : remplir la première colonne de $L$ (indice 0) dans une boucle sur les véhicules.

#### Solution
```python
for n in range(N):
    L[n,0] = -d*n
```

Instructions 5.3 : `range(N)` ; 5.4 : `L[n,0]`.

### Q26
> [!INDICATION]
> La première ligne de $L$ (indice 0) reçoit toutes les positions du véhicule de tête, c'est-à-dire la première sous-liste de `resultat`.

#### Solution
```python
L[0,:] = resultat[0]
```

### Q27
> [!INDICATION]
> Recopier la définition de $f$ du II.1 dans le corps de la fonction : test sur $X$ par rapport à $X_{min}$, puis les deux expressions.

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
> [!INDICATION]
> Appliquer le schéma d'Euler explicite à $\dot{x}_n(t) = f(x_{n-1}(t)-x_n(t))$ entre $t_m$ et $t_{m+1}$.

#### Solution
$$\boxed{x_n^{m+1} = x_n^{m} + (t_{m+1}-t_m)\, f\!\left(x_{n-1}^{m} - x_n^{m}\right)}$$

### Q29
> [!INDICATION]
> La seconde sous-liste de `resultat` contient les instants : la récupérer dans la liste `T`.

#### Solution
```python
T = resultat[1]
```

### Q30
> [!INDICATION]
> Double boucle : sur les instants $m$ à partir de 1 (la colonne 0 est initialisée) et sur les véhicules $n$ à partir de 1 (la ligne 0 est le véhicule de tête) ; appliquer la récurrence de Q28 avec les éléments de $L$ et de $T$.

#### Solution
```python
for m in range(1, M):
    for n in range(1, N):
        L[n,m] = L[n,m-1] + (T[m]-T[m-1])*f(L[n-1,m-1]-L[n,m-1])
```

Instructions 7.2 : `1, M` ; 7.3 : `1, N` ; 7.4 : `L[n,m] = L[n,m-1] + (T[m]-T[m-1])*f(L[n-1,m-1]-L[n,m-1])`.

> [!PIEGE]
> Ne pas oublier que $f$ s'applique à la distance intervéhiculaire $x_{n-1} - x_n$, et que les indices de $L$ commencent à 0.

### Q31
> [!INDICATION]
> Sur la figure 7 (image), repérer le front de ralentissement et son déplacement au cours du temps : vers quels véhicules se propage-t-il ? Estimer la vitesse par la pente du front dans le plan $(x,t)$.

> [!INDICATION]
> Valeur théorique de comparaison, déduite du modèle en Q35 : $c = d\,f'(d)$ avec $d$ de Q21.

#### Solution
Le front de ralentissement se propage vers les **$x$ décroissants** : il remonte la file, du véhicule de tête vers les derniers véhicules (propagation vers l'amont). Vitesse estimée sur la figure à la pente du front ; valeur théorique (Q35) :

$$f'(d) = \frac{V_{max}}{20}\,e^{-(d-X_{min})/20} = \frac{30}{20}\times\frac13 = 0{,}5\ \mathrm{s^{-1}}$$

$$c = d\,f'(d) \approx 29 \times 0{,}5 \approx 14\ \mathrm{m/s} \; (\approx 50\ \mathrm{km/h})$$

(Figure 7 en image non OCRisée : la lecture graphique directe n'est pas faite ; la valeur ci-dessus est déduite du modèle.)

**II.3 — Étude de la propagation d'un ralentissement**

### Q32
> [!INDICATION]
> Par définition $\dot{y}_n = \dot{x}_n - V$ ; utiliser la relation (6) et le fait que dans l'état uniforme $V = f(d)$.

#### Solution
$$\boxed{\dot{y}_n(t) = f(X_n(t)) - f(d)}$$

### Q33
> [!INDICATION]
> Développement limité de (7) appliqué à $f(X_n)$ autour de $d$, dans le résultat de Q32.

#### Solution
$$f(X_n) \simeq f(d) + f'(d)(X_n-d)$$

d'où la relation (8) :

$$\boxed{\dot{y}_n(t) = f'(d)\,(X_n(t)-d) \quad (8)}$$

### Q34
> [!INDICATION]
> Exprimer $\dot{X}_n = \dot{x}_{n-1} - \dot{x}_n$ à l'aide des $\dot{y}$ (la vitesse uniforme $V$ s'élimine), puis utiliser (8) pour $n-1$ et pour $n$.

#### Solution
$\dot{X}_n = \dot{y}_{n-1} - \dot{y}_n = f'(d)(X_{n-1}-d) - f'(d)(X_n-d)$, donc :

$$\boxed{\dot{X}_n(t) = f'(d)\,\bigl(X_{n-1}(t) - X_n(t)\bigr)}$$

### Q35
> [!INDICATION]
> En posant $x = x_n$, remarquer que $X_{n-1}(t) = X(x+d,t)$ ; faire un développement limité à l'ordre 1 en espace de $X(x+d,t)$.

> [!INDICATION]
> Injecter dans Q34 : $\partial_t X$ s'exprime en fonction de $\partial_x X$. Identifier la constante $c$.

#### Solution
$$X(x+d,t) \simeq X(x,t) + d\,\frac{\partial X}{\partial x}$$

donc $\frac{\partial X}{\partial t} = f'(d)\,d\,\frac{\partial X}{\partial x}$, soit l'équation de transport (9) :

$$\boxed{\frac{\partial X}{\partial t} - c\,\frac{\partial X}{\partial x} = 0 \quad (9)}$$

$$\boxed{c = d\,f'(d)}$$

### Q36
> [!INDICATION]
> Tester les symétries de l'équation (9) : que deviennent les deux dérivées partielles si l'on change $t$ en $-t$, puis $x$ en $-x$ ?

#### Solution
Changement $t \to -t$ : $\partial_t X \to -\partial_t X$, l'équation devient $\partial_t X + c\,\partial_x X = 0$ : **non réversible en temps**. Changement $x \to -x$ : $\partial_x X \to -\partial_x X$ : **non réversible en $x$** non plus. Équation de transport unidirectionnelle.

### Q37
> [!INDICATION]
> Vérifier par dérivation directe que $X(x,t) = X_0(x+ct)$ satisfait (9) ; déterminer le sens de propagation (une perturbation située en $x_0$ à $t=0$ est où à l'instant $t$ ?) et la signification de $c$. Confronter à la figure 7.

#### Solution
Pour $X(x,t) = X_0(x+ct)$ : $\partial_t X = cX_0'$ et $\partial_x X = X_0'$, donc $\partial_t X - c\,\partial_x X = 0$. ✓ C'est une **onde progressive** (profil translaté sans déformation) qui se propage vers les **$x$ décroissants** à la vitesse $c$ : une perturbation en $x_0$ à $t=0$ est en $x_0 - ct$ à l'instant $t$. $c = d\,f'(d) > 0$ est la **célérité de remontée du ralentissement vers l'amont**. Conforme à la figure 7 (front qui remonte la file ; figure en image non lue directement).

> [!METHODE]
> Équation de transport $\partial_t u - c\partial_x u = 0$ : la solution $u(x,t) = u_0(x+ct)$ se propage vers les $x$ décroissants à la vitesse $c$ — retenir ce sens, source d'erreurs fréquentes.

## Partie III — Étude de la batterie d'une voiture électrique

Cette partie enchaîne l'étude redox et cristallographique d'une cellule Li-ion NMC (III.1, Q38–Q50) et la détermination expérimentale de sa charge maximale (III.2, Q51–Q59). **Rappels de cours** : configuration électronique et ions stables (structure de gaz noble) ; degrés d'oxydation et demi-équations redox ; capacité massique $q = zF/M$ ; maille cfc : 4 atomes par maille, sites octaédriques (centre + milieux d'arêtes) et tétraédriques (8 positions $(\pm\frac14,\pm\frac14,\pm\frac14)$), condition de tangence $a/2 = r^+ + r^-$ en site octaédrique et $\frac{a\sqrt3}{4} = r^+ + r^-$ en site tétraédrique ; ALI idéal en régime linéaire : $V_+ = V_-$, aucun courant dans les entrées ; millman au nœud ; $I = \mathrm{d}Q/\mathrm{d}t$ ; méthode des trapèzes $\int_a^b f \approx (b-a)\frac{f(a)+f(b)}{2}$.

**III.1 — Étude d'une cellule électrochimique d'une batterie de type lithium ion**

### Q38
> [!INDICATION]
> $Z = 3$ : compter les électrons pour trouver la période (ligne) et le groupe (colonne) dans la classification.

#### Solution
$1s^2 2s^1$ : **2ᵉ ligne (période 2)**, **1ʳᵉ colonne** (groupe 1, alcalins).

### Q39
> [!INDICATION]
> Quelle configuration obtient-on en ôtant l'électron de valence de Li ? Laquelle est celle d'un gaz noble ?

#### Solution
Li⁺ : $1s^2$ — couche saturée (duet), structure de l'hélium (gaz noble) : configuration très stable, d'où Li⁺ ion le plus stable.

### Q40
> [!INDICATION]
> Réduction de Li⁺ en Li (électron consommé), puis insertion de l'atome Li dans le graphite C₆.

#### Solution
$$\mathrm{Li^+ + e^- \rightarrow Li}$$

$$\mathrm{Li + C_6 \rightarrow LiC_6}$$

### Q41
> [!INDICATION]
> Sommer les deux équations de Q40.

#### Solution
$$\boxed{\mathrm{Li^+ + e^- + C_6 \rightarrow LiC_6}}$$

### Q42
> [!INDICATION]
> Écrire la neutralité électrique de LiNiO₂ et de NiO₂ avec Li à +I et O à −II pour trouver le degré d'oxydation de Ni.

> [!INDICATION]
> Demi-équation de désinsertion : LiNiO₂ cède Li⁺ et un électron et devient NiO₂.

#### Solution
Dans LiNiO₂ : $1 + x - 4 = 0$ donc

$$\boxed{x_{\mathrm{Ni}} = +\mathrm{III}}$$

Dans NiO₂ : $x - 4 = 0$ donc

$$\boxed{x_{\mathrm{Ni}} = +\mathrm{IV}}$$

$$\boxed{\mathrm{LiNiO_2 \rightarrow NiO_2 + Li^+ + e^-}}$$

### Q43
> [!INDICATION]
> En décharge, à l'anode (graphite) se lit la réciproque de Q41 ; à la cathode, la réciproque de Q42. Sommer pour éliminer Li⁺ et e⁻.

#### Solution
Anode : $\mathrm{LiC_6 \rightarrow C_6 + Li^+ + e^-}$ ; cathode : $\mathrm{NiO_2 + Li^+ + e^- \rightarrow LiNiO_2}$. Bilan :

$$\boxed{\mathrm{LiC_6 + NiO_2 \rightarrow C_6 + LiNiO_2}}$$

### Q44
> [!INDICATION]
> Une mole de LiNiO₂ échange combien d'électrons ? Capacité massique = charge par gramme, avec $F = 96\,500$ C·mol⁻¹ et $M = 98$ g·mol⁻¹ ; convertir en A·h (1 A·h = 3600 C).

#### Solution
$z = 1$ électron par formule : $q = \frac{F}{M} = \frac{96\,500}{98} \approx 985$ C·g⁻¹, soit :

$$\boxed{q \approx \frac{985}{3600} \approx 0{,}27\ \mathrm{A\cdot h\cdot g^{-1}}}$$

### Q45
> [!INDICATION]
> Les modules en série additionnent les tensions ; les cellules en parallèle d'un module ne changent pas la tension.

#### Solution
$$\boxed{U_{bat} = 196 \times 3{,}7 = 725{,}2\ \mathrm{V} \approx 7{,}3\times 10^{2}\ \mathrm{V}}$$

**Étude cristalline de l'électrode LiNiO₂**

### Q46
> [!INDICATION]
> Dans une maille cfc, où sont les anions ? Quels sites interstitiels existe-t-il (noms et positions) ?

#### Solution
O²⁻ aux **nœuds et centres des faces** (positions 4a). Sites **octaédriques** : centre de la maille et milieux des arêtes (4b). Sites **tétraédriques** : les 8 positions $(\pm\frac14,\pm\frac14,\pm\frac14)$ (8c).

### Q47
> [!INDICATION]
> Compter les contributions : 8 nœuds à 1/8, 6 faces à 1/2.

#### Solution
$$N_{\mathrm{O^{2-}}} = 8\times\frac18 + 6\times\frac12$$

$$\boxed{N_{\mathrm{O^{2-}}} = 4}$$

### Q48
> [!INDICATION]
> 4 O²⁻ par maille = Z = 4 formules LiNiO₂, donc 4 Ni et 4 Li⁺. Comparer aux nombres de sites octaédriques (4) et tétraédriques (8).

#### Solution
Ni dans les sites octaédriques : $\frac{4}{4} = 100\ \%$ ;

Li⁺ dans les sites tétraédriques : $\frac{4}{8} = 50\ \%$ :

$$\boxed{100\ \%\ \text{des sites octaédriques}}$$

$$\boxed{50\ \%\ \text{des sites tétraédriques}}$$

### Q49
> [!INDICATION]
> Hypothèse de tangence : dans le site octaédrique, le cation touche les anions selon une arête, à la distance $a/2$ du centre.

#### Solution
$$\frac{a}{2} = r(\mathrm{Ni}) + r(\mathrm{O^{2-}}) = 64 + 140\ \mathrm{pm}$$

$$\boxed{a = 408\ \mathrm{pm} = 4{,}08\ \text{\AA}}$$

### Q50
> [!INDICATION]
> Dans un site tétraédrique, la distance centre–sommet vaut $a\sqrt3/4$ : écrire la condition de tangence pour le plus gros cation possible, puis comparer à $r(\mathrm{Li^+}) = 60$ pm.

#### Solution
$$\frac{a\sqrt3}{4} = r_{max} + r(\mathrm{O^{2-}})$$

$$r_{max} = \frac{408\times\sqrt3}{4} - 140 = 176{,}7 - 140 \approx 37\ \mathrm{pm}$$

$$\boxed{r_{max} \approx 37\ \mathrm{pm}}$$

Comme $r(\mathrm{Li^+}) = 60$ pm $> 37$ pm : **le cristal est déformé** par l'insertion de Li⁺ dans le site tétraédrique (dilatation locale).

> [!PIEGE]
> Ne pas confondre site octaédrique ($a/2$) et site tétraédrique ($a\sqrt3/4$) dans la condition de tangence.

**III.2 — Détermination de la charge maximale d'une cellule**

### Q51
> [!INDICATION]
> Aucun courant dans l'entrée − de l'ALI1 : appliquer Millman au nœud A entre les deux résistances $R$ (vers $V_1$ et vers $V_C$).

#### Solution
$$\boxed{V_A = \frac{V_1 + V_C}{2}}$$

### Q52
> [!INDICATION]
> ALI2 idéal en régime linéaire : $V_+ = V_-$ ; repérer à quels potentiels sont les entrées $+$ (point D) et − (sortie, potentiel $U$).

#### Solution
$$\boxed{V_D = U}$$

### Q53
> [!INDICATION]
> Millman au nœud B entre les deux résistances $R$ (vers $V_2$ et vers D), puis remplacer $V_D$ par sa valeur de Q52.

#### Solution
$$V_B = \frac{V_2 + V_D}{2}$$

$$\boxed{V_B = \frac{V_2 + U}{2}}$$

### Q54
> [!INDICATION]
> ALI1 linéaire : $V_A = V_B$ ; exprimer $V_C$ en fonction de $V_1, V_2, U$. D'autre part, la loi des mailles dans la branche C → cellule donne $V_C$ en fonction de $U$, $I$, $R_1$. Égaler.

#### Solution
$V_A = V_B$ donne $V_C = V_2 + U - V_1$ ; la branche avec $R_1$ donne $V_C = U + R_1 I$. D'où :

$$\boxed{I = \frac{V_1 - V_2}{R_1}}$$

$I$ est **constante si $V_1$ et $V_2$ sont constantes** (ALI en régime linéaire, non saturés).

> [!METHODE]
> Montage à deux ALI = source de courant : le courant ne dépend que des générateurs $V_1, V_2$ et de $R_1$, pas de la charge (tant que les ALI restent linéaires).

### Q55
> [!INDICATION]
> L'intensité est le débit de charge : dériver $Q(t) = \int I$ ; avec $Q(0) = 0$, intégrer de 0 à $t$.

#### Solution
$I = \frac{\mathrm{d}Q}{\mathrm{d}t}$ donc :

$$\boxed{Q(t) = \int_{0}^{t} I(t')\,\mathrm{d}t'}$$

### Q56
> [!INDICATION]
> Intégrer la relation de Q55 entre deux instants de mesure consécutifs.

#### Solution
$$\boxed{Q_{k+1} = Q_k + \int_{t_k}^{t_{k+1}} I(t)\,\mathrm{d}t}$$

### Q57
> [!INDICATION]
> Appliquer la formule des trapèzes rappelée dans l'énoncé à $I$ sur $[t_k, t_{k+1}]$, puis reporter dans Q56.

#### Solution
$$\int_{t_k}^{t_{k+1}} I(t)\,\mathrm{d}t \approx (t_{k+1}-t_k)\frac{I_k+I_{k+1}}{2}$$

$$\boxed{Q_{k+1} \approx Q_k + (t_{k+1}-t_k)\frac{I_k+I_{k+1}}{2}}$$

### Q58
> [!INDICATION]
> Initialiser une liste `charge` et un accumulateur ; boucler sur les intervalles $[t_k, t_{k+1}]$ avec la formule de Q57 (temps en heures pour obtenir des A·h) ; afficher la dernière valeur.

#### Solution
```python
charge = []
Q = 0
for k in range(len(temps)-1):
    Q = Q + (temps[k+1]-temps[k]) * (intensite[k]+intensite[k+1]) / 2
    charge.append(Q)
Qmax = charge[-1]
print(Qmax)          # en A·h (temps en heures) : Qmax = 3,9 A·h
```

### Q59
> [!INDICATION]
> Relier la charge maximale à la masse de LiNiO₂ via la capacité massique de Q44 ($Q_{max} = q\,m$ avec $q = F/M$) ; convertir $Q_{max} = 3{,}9$ A·h en coulombs.

#### Solution
$$m = \frac{Q_{max}\,M}{F} = \frac{3{,}9 \times 3600 \times 98}{96\,500}$$

$$\boxed{m \approx 14{,}3\ \mathrm{g}\ \text{de LiNiO}_2}$$

## Bilan

- **Méthodes à retenir** : linéarisation à l'ordre 1 d'un bilan de fluide (Q3–Q9) puis élimination pour obtenir l'équation de d'Alembert ; équation de transport et sens de propagation de $u(x,t) = u_0(x+ct)$ vers les $x$ décroissants (Q35–Q37) ; schéma d'Euler explicite sur un système couplé (Q28–Q30) ; millman et ALI idéal pour la source de courant $I = (V_1-V_2)/R_1$ (Q51–Q54) ; méthode des trapèzes pour intégrer un relevé (Q56–Q58).
- **Calculs numériques clés** : $c \approx 256$ m/s (Q11) ; $d = 7 + 20\ln 3 \approx 29$ m à $V = 20$ m/s (Q21) ; $c_{transport} = d\,f'(d) \approx 14$ m/s (Q31, Q35) ; $q = F/M \approx 0{,}27$ A·h/g (Q44) ; $U_{bat} = 196 \times 3{,}7 \approx 725$ V (Q45) ; $a = 408$ pm, $r_{max,t\acute{e}tra} \approx 37$ pm $< r(\mathrm{Li^+})$ (Q49–Q50) ; $m \approx 14{,}3$ g (Q59).
- **Python à revoir** : indexation à partir de 0, `np.zeros`, `np.sum`, boucles emboîtées et recherche de maximum, `plt.bar`/`grid`/`xlabel`/`ylabel`/`title` (annexe), schéma d'Euler sur une matrice.
- **Pré-requis à revoir** : mécanique des fluides (Euler, dérivée particulaire), ondes (d'Alembert), équations de transport, électrochimie (redox, Faraday), cristallographie (cfc, sites interstitiels), électronique (ALI, millman), intégration numérique (trapèzes).
- **Questions transposables** : capteur pneumatique → toute propagation d'onde dans un tuyau souple (capteurs industriels) ; embouteillage → tout modèle de poursuite et équation de transport (feux rouges, files d'attente) ; batterie Li-ion → toute cellule électrochimique et tout montage de charge à courant constant.
- **Limites** : `sujet.txt` TPC = page de garde seule (PDF scanné), texte PC7MO 2024 retenu (épreuve identique, cf. revue) ; figures 1 à 13 en images non OCRisées (notamment figure 7 pour Q31 et figure 4 pour Q17) : méthodes données, valeurs déduites du texte ou du modèle, rien d'inventé (voir revue). Aucun bloc `[!JURY]` : la filière TPC ne publie pas de rapport de jury pour cette épreuve, aucune citation de rapport n'a été inventée.
