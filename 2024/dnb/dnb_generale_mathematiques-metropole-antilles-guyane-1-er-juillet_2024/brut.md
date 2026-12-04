# DNB Série générale — Mathématiques 2024 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

Sujet 24GENMATMEAG1 (session 2024, série générale, 2 h, 100 points).

## Exercice 1 (20 points)

**1.** La roue porte tous les nombres entiers de 0 à 36, soit 37 numéros, et la bille a la même probabilité de s'arrêter sur chacun d'eux : c'est une situation d'équiprobabilité à 37 issues. Le numéro 7 correspond à une seule issue, donc

$$
P(\text{« 7 »}) = \frac{1}{37}.
$$

**2.** D'après la figure, les cases noires portent les numéros 2, 4, 6, 8, 10, 11, 13, 15, 17, 20, 22, 24, 26, 28, 29, 31, 33 et 35 (la case 0 n'est pas noire). Parmi elles, les numéros pairs sont 2, 4, 6, 8, 10, 20, 22, 24, 26 et 28 : il y en a 10. Par équiprobabilité :

$$
\boxed{P(\text{« noire et paire »}) = \frac{10}{37}}
$$

**3. a.** Les numéros inférieurs ou égaux à 6 sont 0, 1, 2, 3, 4, 5 et 6 : il y en a 7 (sans oublier le 0).

$$
\boxed{P(\text{« inférieur ou égal à 6 »}) = \frac{7}{37}}
$$

**b.** Un numéro entier est soit inférieur ou égal à 6, soit supérieur ou égal à 7 : ces deux événements sont contraires.

$$
\begin{aligned}
P(\text{« supérieur ou égal à 7 »}) &= 1 - \frac{7}{37} \\
&= \frac{30}{37}
\end{aligned}
$$

**c.** On compare $\dfrac{30}{37}$ et $\dfrac{3}{4}$ :

$$
\frac{30}{37} \approx 0{,}811
$$

$$
\frac{3}{4} = 0{,}75
$$

Comme $0{,}811 > 0{,}75$, on a bien $\dfrac{30}{37} > \dfrac{3}{4}$ : **le joueur a raison.**

## Exercice 2 (20 points)

**1. a.** Avec 5 au départ, programme A :

$$
\begin{aligned}
5^2 &= 25 \\
25 \times 2 &= 50 \\
50 + 2 \times 5 &= 60 \\
60 - 4 &= 56
\end{aligned}
$$

**On obtient bien 56.**

**b.** Le programme B calcule Résultat 1 $=$ nombre choisi $+ 2$ et Résultat 2 $=$ nombre choisi $- 1$, puis affiche leur produit. Avec $-9$ :

$$
\begin{aligned}
\text{Résultat 1} &= -9 + 2 = -7 \\
\text{Résultat 2} &= -9 - 1 = -10 \\
(-7) \times (-10) &= 70
\end{aligned}
$$

**Le programme B affiche « Le résultat est 70 ».**

**2. a.** Le programme B multiplie $x + 2$ par $x - 1$ : l'expression qui convient est

$$
\boxed{E_2 = (x + 2) \times (x - 1)}
$$

**b.** Programme A : $x \to x^2 \to 2x^2 \to 2x^2 + 2x \to 2x^2 + 2x - 4$.

$$
\boxed{A(x) = 2x^2 + 2x - 4}
$$

**3.** On développe le double du résultat du programme B :

$$
\begin{aligned}
2 \times (x + 2)(x - 1) &= 2 \times (x^2 - x + 2x - 2) \\
&= 2 \times (x^2 + x - 2) \\
&= 2x^2 + 2x - 4
\end{aligned}
$$

On retrouve exactement le résultat du programme A. Donc, **quel que soit le nombre choisi, le résultat du programme A est le double de celui du programme B.** (Contrôle : pour 5, B donne $7 \times 4 = 28$ et $2 \times 28 = 56$.)

## Exercice 3 (22 points)

**1.** [AB] est un diamètre du cercle de rayon 4,5 cm, donc

$$
AB = 2 \times 4{,}5 = 9 \text{ cm}.
$$

**2.** Dans le triangle ABD, le plus grand côté est [AB].

$$
AB^2 = 9^2 = 81
$$

$$
\begin{aligned}
BD^2 + DA^2 &= 5{,}4^2 + 7{,}2^2 \\
&= 29{,}16 + 51{,}84 \\
&= 81
\end{aligned}
$$

On a $AB^2 = BD^2 + DA^2$. D'après la réciproque du théorème de Pythagore, **le triangle ABD est rectangle en D.**

**3.** Les points A, E, B sont alignés, ainsi que A, F, D, et les droites (EF) et (BD) sont parallèles. D'après le théorème de Thalès :

$$
\frac{AE}{AB} = \frac{AF}{AD} = \frac{EF}{BD}
$$

D'où

$$
\begin{aligned}
AF &= \frac{AE \times AD}{AB} \\
&= \frac{2{,}7 \times 7{,}2}{9} \\
&= 2{,}16
\end{aligned}
$$

$$
\boxed{AF = 2{,}16 \text{ cm}}
$$

**4. a.** Le triangle ABD est rectangle en D, ses côtés de l'angle droit sont [BD] et [DA] :

$$
\begin{aligned}
\mathcal{A}_{ABD} &= \frac{BD \times DA}{2} \\
&= \frac{5{,}4 \times 7{,}2}{2} \\
&= 19{,}44 \text{ cm}^2
\end{aligned}
$$

**b.**

$$
\begin{aligned}
\mathcal{A}_{\text{disque}} &= \pi \times 4{,}5^2 \\
&= 20{,}25\pi \\
&\approx 63{,}62 \text{ cm}^2
\end{aligned}
$$

L'aire du disque est **environ 63,62 cm²** (au centième).

**5.**

$$
\begin{aligned}
\frac{\mathcal{A}_{ABD}}{\mathcal{A}_{\text{disque}}} &= \frac{19{,}44}{20{,}25\pi} \\
&\approx 0{,}3056
\end{aligned}
$$

L'aire du triangle ABD représente **environ 30,6 %** de l'aire du disque (environ 31 % à l'unité).

## Exercice 4 (18 points)

| Question | Réponse |
|---|---|
| 1 | **A** |
| 2 | **A** |
| 3 | **B** |
| 4 | **C** |
| 5 | **B** |
| 6 | **A** |

Éléments de vérification (aucune justification n'est demandée) :

- **1.** $f(-4) = 3 \times (-4) - 2 = -14$.
- **2.** $(-5)^3 = (-5) \times (-5) \times (-5) = -125$.
- **3.** La translation qui transforme C en A décale d'un carreau vers la gauche et d'un carreau vers le bas ; elle transforme J en E.
- **4.** La droite $\mathcal{C}_f$ passe par le point de coordonnées $(0\,;3)$ : l'antécédent de 3 est 0.
- **5.** Valeurs rangées : 1,46 ; 1,6 ; 1,65 ; **1,67** ; 1,7 ; 1,72 ; 1,75. Il y a 7 valeurs, la médiane est la 4ᵉ : 1,67 m.
- **6.** Dans le triangle ABC rectangle en A, $\cos \alpha = \dfrac{AB}{BC} = \dfrac{4}{5} = 0{,}8$.

## Exercice 5 (20 points)

### Partie A

**1.** Pour faire 15 sachets identiques en utilisant tout, il faudrait que 15 divise à la fois 330 et 132. Or $330 = 15 \times 22$, mais $132 = 15 \times 8 + 12$ : 15 ne divise pas 132. **On ne peut pas répartir les 132 drapeaux dans 15 sachets**, donc 15 sachets sont impossibles.

**2. a.**

$$
330 = 2 \times 3 \times 5 \times 11
$$

$$
132 = 2^2 \times 3 \times 11
$$

**b.** Le nombre de sachets doit diviser 330 et 132. Le plus grand diviseur commun s'obtient avec les facteurs premiers communs, chacun avec le plus petit exposant :

$$
2 \times 3 \times 11 = 66
$$

**La présidente pourra réaliser au plus 66 sachets.**

**c.**

$$
330 \div 66 = 5
$$

$$
132 \div 66 = 2
$$

**Chaque sachet contiendra 5 autocollants et 2 drapeaux.**

### Partie B

Volume du pavé droit :

$$
\begin{aligned}
V &= 25 \times 15 \times 2 \\
&= 750 \text{ m}^3
\end{aligned}
$$

Volume d'eau (piscine remplie aux $\dfrac{9}{10}$) :

$$
\begin{aligned}
V_{\text{eau}} &= \frac{9}{10} \times 750 \\
&= 675 \text{ m}^3
\end{aligned}
$$

Coût :

$$
\begin{aligned}
675 \times 4{,}14 &= 2\,794{,}5
\end{aligned}
$$

**Le remplissage de la piscine coûte 2 794,50 €.**
