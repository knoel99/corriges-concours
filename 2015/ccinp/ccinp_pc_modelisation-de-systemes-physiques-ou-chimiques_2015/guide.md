# CCINP PC — Modélisation de systèmes physiques ou chimiques 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Simulation numérique (Python ou Scilab) du transfert thermique transitoire dans un mur, ~30 sous-questions. **Partie I** : équation de la chaleur 1D, conditions aux limites, profils permanents. **Partie II** : discrétisation, schéma explicite (condition de stabilité $r\le1/2$), schéma implicite (matrice tridiagonale, algorithme de Thomas), programmes complets, analyse des résultats. Durée : 4 h.

---

# Partie I — Étude préliminaire

## I.A — Équation

### I.A.1

> [!INDICATION]
> Invariance par translation selon y et z (mur très étendu).

#### Solution

$T=T(x,t)$ si le mur est très large et haut devant son épaisseur (effets de bord négligeables).

### I.A.2

> [!INDICATION]
> Bilan thermique sur une tranche, loi de Fourier.

#### Solution

$\rho C_p\frac{\partial T}{\partial t}=\lambda\frac{\partial^2T}{\partial x^2}$ (équation de la chaleur 1D, sans source).

## I.B — Conditions aux limites

### I.B.1

> [!INDICATION]
> Dirichlet vs Neumann.

#### Solution

(i) $T(0,t)=T_{int}$, $T(e,t)=T_{ext}$ (Dirichlet). (ii) $\frac{\partial T}{\partial x}(e,t)=0$ (flux nul, paroi isolée).

## I.C — Régime permanent

### I.C.1

> [!INDICATION]
> $T''=0$ → droite ; conditions aux limites.

#### Solution

$t_1<0$ : $T(x)=20+\frac{12}{e}x$ ; $t_2>0$ : $T(x)=20-\frac{52}{e}x$.

### I.C.2

> [!INDICATION]
> Allure des profils permanents.

#### Solution

Deux droites : 20→32 °C, puis 20→−32 °C.

### I.C.3

> [!INDICATION]
> Diffusion progressive.

#### Solution

Profils intermédiaires entre les deux droites, de plus en plus proches de la droite finale.

---

# Partie II — Résolution numérique

## II.A

### II.A.1

> [!INDICATION]
> $\alpha=\lambda/\rho C_p$.

#### Solution

$\alpha=\frac{0{,}875}{2370\times950}\approx3{,}9\cdot10^{-7}$ m²/s.

### II.A.2

> [!INDICATION]
> $T(x,0)=ax+b$, $T(0)=T_{int}$, $T(e)=T_{ext1}$.

#### Solution

$b=20$, $a=\frac{32-20}{0{,}32}=37{,}5$ °C/m.

## II.B.1 — Discrétisation

### II.B.1.a–b

> [!INDICATION]
> $N+2$ points régulièrement espacés sur $[0,e]$.

#### Solution

$\Delta x=\frac e{N+1}$ ; $x_i=i\Delta x$.

## II.B.2 — Schéma explicite

### II.B.2.a–c

> [!INDICATION]
> DL de $T(x\pm\Delta x)$ ; somme pour éliminer les dérivées odd.

#### Solution

$\frac{\partial^2T}{\partial x^2}(x_i,t_k)\approx\frac{T_{i+1}^k-2T_i^k+T_{i-1}^k}{\Delta x^2}$.

### II.B.2.d–f

> [!INDICATION]
> DL en temps ; schéma décentré amont.

#### Solution

$\frac{\partial T}{\partial t}(x_i,t_k)\approx\frac{T_i^{k+1}-T_i^k}{\Delta t}$.

### II.B.2.g–h

> [!INDICATION]
> Égaliser les deux expressions de l'équation (1).

#### Solution

$T_i^{k+1}=rT_{i-1}^k+(1-2r)T_i^k+rT_{i+1}^k$, $r=\frac{\alpha\Delta t}{\Delta x^2}$.

### II.B.2.i

> [!INDICATION]
> Les bords sont imposés.

#### Solution

Non, $1\le i\le N$ seulement ; $T_0^k=T_{int}$, $T_{N+1}^k=T_{ext2}$.

### II.B.2.j

> [!INDICATION]
> Structure de la fonction : en-tête, test $r\le1/2$, ItMax, boucle, norme 2.

#### Solution

Programme Python `schema_explicite` donné dans le corrigé brut (test de stabilité, boucle temporelle, critère $\|T^k-T^{k-1}\|_2<10^{-6}$, sorties nbIter et T_tous_k).

## II.B.3 — Schéma implicite

### II.B.3.a–b

> [!INDICATION]
> Dérivée spatiale à $k+1$, temporelle à $k$.

#### Solution

$-rT_{i-1}^{k+1}+(1+2r)T_i^{k+1}-rT_{i+1}^{k+1}=T_i^k$.

### II.B.3.c

> [!INDICATION]
> Système matriciel $MT^{k+1}=T^k+v$.

#### Solution

$M$ tridiagonale ($1+2r$ sur la diagonale, $-r$ ailleurs) ; $v$ = second membre avec CL aux bords.

### II.B.3.d

> [!INDICATION]
> Algorithme de Thomas (balayage aller-retour).

#### Solution

Fonction `CalcTkp1(M,b)` : coefficients $c_i'$, $d_i'$ à la descente, remontée $y_i=d_i'-c_i'y_{i+1}$.

### II.B.3.e

> [!INDICATION]
> Même structure que schema_explicite.

#### Solution

`schema_implicite` : résolution de $MT^{k+1}=T^k+v$ par Thomas à chaque pas, mêmes critères d'arrêt.

## II.C — Programme principal

### II.C.1.a–e

> [!INDICATION]
> Valeurs numériques de l'énoncé.

#### Solution

epais=0,32 ; conduc=0,875 ; rho=2370 ; Cp=950 ; Tint=20 ; Text1=32 ; Text2=−32 ; N=60 ; Dt=27 s ; a=37,5 ; b=20 ; dx=e/61 ; x_i ; T0=ax+b ; alpha≈3,9e-7 ; r=alpha*Dt/dx²≈0,42.

### II.C.2.a

> [!INDICATION]
> input + appel conditionnel.

#### Solution

Choix utilisateur, appel de la fonction choisie.

### II.C.3.a–b

> [!INDICATION]
> plt.plot tous les 100 pas ; temps en heures.

#### Solution

Tracé des profils ; temps permanent = nbIter×Dt/3600 h.

---

## Compléments

- Stabilité de l'explicite : $r=\frac{\alpha\Delta t}{\Delta x^2}\le\frac12$ ; ici $r\approx0{,}42$ OK. Le schéma implicite est inconditionnellement stable (plus robuste pour de grands $\Delta t$).
- Ordres de grandeur : $\alpha\approx3{,}9\cdot10^{-7}$ m²/s ; temps caractéristique de diffusion sur $e=0{,}32$ m : $\tau\sim e^2/\alpha\approx2{,}6\cdot10^5$ s ≈ 73 h — cohérent avec un régime permanent atteint en quelques dizaines d'heures.
- Condition initiale : profil permanent à $t<0$ ($T=20+37{,}5x$), puis choc à $T_{ext2}=-32$ °C à $t=0$.

---

## Bilan

- Partie I : $\frac{\partial T}{\partial t}=\alpha\frac{\partial^2T}{\partial x^2}$, $\alpha=\frac{\lambda}{\rho C_p}\approx3{,}9\cdot10^{-7}$ m²/s ; CL Dirichlet ; permanent linéaire.
- Partie II : $\Delta x=\frac e{N+1}$ ; explicite $T_i^{k+1}=rT_{i-1}^k+(1-2r)T_i^k+rT_{i+1}^k$ avec $r\le1/2$ ; implicite $-rT_{i-1}^{k+1}+(1+2r)T_i^{k+1}-rT_{i+1}^{k+1}=T_i^k$ (Thomas) ; programmes ItMax=2000, arrêt norme 2 < 1e-6 ; N=60, Dt=27 s, r≈0,42.
- Pièges : $r\le1/2$ (stabilité explicite) ; bords imposés hors schéma ; implicite inconditionnellement stable.

---

## Développements supplémentaires

### Partie I — thermique du mur

- I.A : le bilan thermique sur une tranche d'épaisseur $dx$ (loi de Fourier $j=-\lambda\partial T/\partial x$, conservation de l'énergie) donne $\rho C_p\frac{\partial T}{\partial t}=\lambda\frac{\partial^2T}{\partial x^2}$ en l'absence de source volumique. La constante $\alpha=\frac{\lambda}{\rho C_p}$ est la **diffusivité thermique** (m²/s) ; elle caractérise la vitesse de propagation d'une perturbation thermique.
- I.C : en régime permanent, le profil est linéaire entre les deux températures imposées. Avant le choc ($T_{ext}=32$ °C) : $T(x)=20+37{,}5x$ ; après ($T_{ext}=-32$ °C) : $T(x)=20-162{,}5x$ (avec $e=0{,}32$ m). Les profils transitoires passent continûment de la première droite à la seconde, avec une pente qui s'accentue côté extérieur.

### Partie II — schémas numériques

- II.B.2 : le schéma explicite (FTCS : Forward Time, Centered Space) s'écrit $T_i^{k+1}=rT_{i-1}^k+(1-2r)T_i^k+rT_{i+1}^k$. L'analyse de stabilité (von Neumann) impose $r=\frac{\alpha\Delta t}{\Delta x^2}\le\frac12$. Avec $N=60$, $\Delta x=0{,}32/61\approx5{,}25\cdot10^{-3}$ m et $\Delta t=27$ s : $r=\frac{3{,}9\cdot10^{-7}\times27}{(5{,}25\cdot10^{-3})^2}\approx0{,}42<0{,}5$ : le schéma est stable.
- II.B.2.j : la fonction `schema_explicite` parcourt les pas de temps, applique (2) aux points intérieurs $1\le i\le N$ (les bords $T_0=T_{int}$ et $T_{N+1}=T_{ext2}$ restent imposés), et s'arrête quand $\|T^k-T^{k-1}\|_2<10^{-6}$ (régime permanent atteint) ou après ItMax=2000 itérations.
- II.B.3 : le schéma implicite (BTCS : Backward Time, Centered Space) évalue la dérivée spatiale à l'instant $k+1$ : $-rT_{i-1}^{k+1}+(1+2r)T_i^{k+1}-rT_{i+1}^{k+1}=T_i^k$. Il est **inconditionnellement stable** (pas de limite sur $r$), au prix d'une résolution matricielle à chaque pas : matrice tridiagonale $M$ (diagonale $1+2r$, sous/sur-diagonales $-r$) résolue efficacement par l'algorithme de Thomas en $O(N)$.
- II.C : le programme principal fixe les constantes, construit le maillage `x = np.linspace(dx, e-dx, N)`, le profil initial `T0 = a*x + b`, puis appelle le schéma choisi et trace les profils tous les 100 pas de temps. Le régime permanent est atteint quand la norme 2 de la différence entre deux profils successifs devient inférieure à $10^{-6}$ ; le temps correspondant (en heures) s'obtient par `nbIter*Dt/3600`.

---

## Compléments de programmation (Scilab)

- En Scilab, la fonction `schema_explicite` s'écrit de façon analogue :

```scilab
function [nbIter, T_tous_k] = schema_explicite(T0, N, Dt, ItMax, r, Tint, Text2)
    if r > 0.5 then disp("Attention : r > 1/2, schema instable"); end
    T_tous_k = zeros(N, Dt);
    T_tous_k(:,1) = T0;
    T = T0;
    for k = 1:Dt-2
        T_new = zeros(N,1);
        T_new(1) = r*Tint + (1-2*r)*T(1) + r*T(2);
        for i = 2:N-1
            T_new(i) = r*T(i-1) + (1-2*r)*T(i) + r*T(i+1);
        end
        T_new(N) = r*T(N-1) + (1-2*r)*T(N) + r*Text2;
        nbIter = k+1;
        T_tous_k(:,k+1) = T_new;
        if norm(T_new - T, 2) < 1e-6 then break; end
        T = T_new;
    end
endfunction
```

- `calc_norme` en Scilab : `function n = calc_norme(v), n = sqrt(sum(v.^2)); endfunction` (en Python : `np.sqrt(np.sum(v**2))`).
- Le schéma implicite se programme en résolvant à chaque pas le système tridiagonal par l'algorithme de Thomas : coefficients $c_i'=\frac{c_i}{b_i-a_ic_{i-1}'}$ et $d_i'=\frac{d_i-a_id_{i-1}'}{b_i-a_ic_{i-1}'}$ à la descente, puis $y_N=d_N'$ et $y_i=d_i'-c_i'y_{i+1}$ à la remontée. Complexité $O(N)$ au lieu de $O(N^3)$ pour une inversion matricielle pleine.
- Le critère d'arrêt sur la norme 2 ($10^{-6}$) traduit le fait que le profil ne varie pratiquement plus : le régime permanent est atteint. Le temps correspondant, exprimé en heures (`nbIter*Dt/3600`), est de l'ordre de quelques dizaines d'heures, cohérent avec le temps de diffusion $e^2/\alpha\approx73$ h.
