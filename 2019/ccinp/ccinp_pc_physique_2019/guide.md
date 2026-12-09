# CCINP PC — Physique 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de Physique du concours CCINP, filière PC, session 2019 (code PCPH003, mardi 30 avril 2019, 8 h – 12 h, durée 4 h, « d'après documents fournis »).

**Limite de la source, majeure.** L'extraction textuelle `data/sources/annales/ccinp_pc_physique_2019/sujet.txt` est corrompue : la prose du PDF (titre, parties, questions, données, légendes) n'a pas été extraite ; seuls l'en-tête et les symboles mathématiques sont lisibles, et le PDF est binaire (non lisible en lecture textuelle). **Aucune numérotation de question n'est récupérable.**

Ce guidé fait donc deux choses, et seulement deux : (1) inventorier les fragments mathématiques lisibles, en proposant pour chacun l'interprétation la plus probable, explicitement signalée comme telle ; (2) donner le rappel de cours correspondant à chaque fragment, pour préparer la reprise du sujet sur une source lisible. Les sections `###` ci-dessous sont des **thèmes reconstruits à partir des fragments**, pas des questions du sujet : aucune question n'a été inventée, conformément à la règle « n'invente rien ».

## Fragments récupérables et rappels de cours

### Thème 1 — Coordonnées sphériques : gradient et laplacien
> [!INDICATION]
> Un opérateur différentiel à trois termes, réparti sur trois lignes avec des dérivées partielles, ouvre la partie mathématique de la source : reconnaître l'écriture en coordonnées sphériques d'un gradient ou d'un laplacien.

#### Solution
En coordonnées sphériques $(r,\theta,\phi)$, le gradient s'écrit :

$$
\nabla U = \frac{\partial U}{\partial r}\vec{u_r} + \frac{1}{r}\frac{\partial U}{\partial\theta}\vec{u_\theta} + \frac{1}{r\sin\theta}\frac{\partial U}{\partial\phi}\vec{u_\phi}
$$

Le laplacien scalaire s'écrit :

$$\nabla^2 V = \frac{1}{r^2}\frac{\partial}{\partial r}\!\left(r^2\frac{\partial V}{\partial r}\right) + \frac{1}{r^2\sin\theta}\frac{\partial}{\partial\theta}\!\left(\sin\theta\frac{\partial V}{\partial\theta}\right) + \frac{1}{r^2\sin^2\theta}\frac{\partial^2 V}{\partial\phi^2}$$

Le fragment montre aussi trois composantes précédées de signes « − », forme typique de $\vec{E} = -\overrightarrow{\mathrm{grad}}\,V$ écrit composante par composante :

$$\vec{E} = -\overrightarrow{\mathrm{grad}}\,V$$

Équation de Laplace hors des charges : $\nabla^2 V = 0$.

### Thème 2 — Dipôle électrostatique
> [!INDICATION]
> Trois fragments vont ensemble : un moment défini comme un produit « charge × distance », une énergie comme un produit scalaire précédé d'un signe « − », et un couple comme un produit vectoriel. C'est le triptyque du dipôle électrostatique.

#### Solution
Moment dipolaire de deux charges $+q$ en P et $-q$ en N :

$$\vec{p} = q\,\overrightarrow{NP}$$

Potentiel et champ créés à grande distance, en polaires autour de l'axe du dipôle :

$$V(M) = \frac{p\cos\theta}{4\pi\varepsilon_0 r^2}$$

$$\vec{E}(M) = \frac{p}{4\pi\varepsilon_0 r^3}\left(2\cos\theta\,\vec{u_r} + \sin\theta\,\vec{u_\theta}\right)$$

Énergie d'interaction d'un dipôle placé dans un champ extérieur, et couple subi :

$$U = -\vec{p}\cdot\vec{E}$$

$$\vec{\Gamma} = \vec{p}\wedge\vec{E}$$

Les lignes de champ du dipôle vérifient $r = r_0\sin^2\theta$ (des fragments d'angles $\theta$ et $\phi$ avec limites sont visibles, cohérents avec cette famille de courbes).

### Thème 3 — Équations de Maxwell dans le vide, onde électromagnétique
> [!INDICATION]
> Deux équations de la forme « rotationnel = ± dérivée partielle par rapport au temps », puis une relation entre $\mu_0$, $\varepsilon_0$ et $c$ : ce sont les équations de Maxwell dans le vide et la relation fondamentale $c^2 = 1/(\mu_0\varepsilon_0)$.

#### Solution
Dans le vide (pas de charges ni de courants) :

$$\overrightarrow{\mathrm{rot}}\,\vec{E} = -\frac{\partial\vec{B}}{\partial t}$$

$$\overrightarrow{\mathrm{rot}}\,\vec{B} = \mu_0\varepsilon_0\,\frac{\partial\vec{E}}{\partial t}$$

$$c^2 = \frac{1}{\mu_0\varepsilon_0}$$

En combinant les deux rotationnels, on obtient l'équation de d'Alembert pour chaque champ :

$$\nabla^2\vec{E} - \frac{1}{c^2}\frac{\partial^2\vec{E}}{\partial t^2} = \vec{0}$$

Onde plane progressive monochromatique, de pulsation $\omega$ et de longueur d'onde $\lambda$ :

$$\lambda = \frac{2\pi c}{\omega}$$

avec $\vec{E}\perp\vec{B}\perp\vec{k}$, $B = E/c$, et $k = \omega/c$. Densité volumique d'énergie et vecteur de Poynting :

$$u = \frac{1}{2}\varepsilon_0 E^2 + \frac{B^2}{2\mu_0}$$

$$\vec{\Pi} = \frac{\vec{E}\wedge\vec{B}}{\mu_0}$$

Les fragments « $\omega$ » et « $\lambda$ » reliés à des produits avec $\pi$ et $\varepsilon$ sont cohérents avec ces relations (par exemple $\omega = 2\pi c/\lambda$).

### Thème 4 — Angle solide, aires élémentaires, inégalité de résolution
> [!INDICATION]
> Un symbole $\Omega$ (angle solide), un élément d'aire en coordonnées polaires, et une inégalité entre $\Delta\lambda$ et une quantité angulaire sont visibles : penser aux éléments géométriques de l'optique ondulatoire et à un critère de résolution.

#### Solution
Élément d'angle solide en coordonnées sphériques :

$$\mathrm{d}\Omega = \sin\theta\,\mathrm{d}\theta\,\mathrm{d}\phi$$

Élément d'aire en coordonnées polaires $(\rho,\phi)$ :

$$\mathrm{d}S = \rho\,\mathrm{d}\rho\,\mathrm{d}\phi$$

L'inégalité visible entre $\Delta\lambda$ et un angle fait penser à un critère de résolution (diffraction $\Delta\theta \sim \lambda/D$ pour une ouverture de taille $D$, ou pouvoir de résolution spectral d'un réseau ou d'un interféromètre) ; **le texte manque pour trancher**, aucune formule n'est attribuée au sujet.

### Thème 5 — Cinématique et dynamique du solide en rotation
> [!INDICATION]
> Des produits vectoriels de la forme $\vec{\omega}\wedge\overrightarrow{OM}$ et $\overrightarrow{OM}\wedge\vec{F}$, ainsi qu'une définition de $\omega$ par un quotient d'angles et de temps, sont lisibles : cinématique du solide en rotation autour d'un axe.

#### Solution
Champ des vitesses d'un solide S en rotation par rapport à R :

$$\vec{V}(P,S/R) = \vec{\omega}(S/R)\wedge\overrightarrow{OP}$$

Pour une rotation autour d'un axe fixe, $\omega = \mathrm{d}\phi/\mathrm{d}t$. Moment en O d'une force appliquée en P :

$$\vec{\Gamma}(O) = \overrightarrow{OP}\wedge\vec{F}$$

### Thème 6 — Éléments non interprétables
> [!INDICATION]
> Une graduation d'axe « 0 1 2 3 4 5 6 » et des relations partielles entre $\omega$, $\lambda$, $\pi$, $\varepsilon$ figurent sans leur texte : ne rien en déduire.

#### Solution
Il s'agit vraisemblablement d'un axe de figure (graduation 0–6 d'une courbe) et de relations non transcrites complètement. Aucun énoncé, aucune donnée chiffrée n'étant lisible, **rien n'est inventé** : ces fragments restent sans interprétation au-delà de leur forme.

> [!PIEGE]
> Ne pas reconstituer les questions du sujet à partir des seuls symboles mathématiques : les lettres latines, les nombres et les légendes ayant disparu, toute « question » reconstruite serait une invention.

## Bilan

- **Méthode à retenir** : face à une extraction corrompue, inventorier les symboles lisibles, proposer des interprétations explicitement prudentes, et signaler la limite — plutôt que de fabriquer un énoncé.
- **Pré-requis à revoir pour la reprise du sujet** (d'après les fragments) : coordonnées sphériques (gradient, laplacien, équation de Laplace) ; dipôle électrostatique (potentiel, champ, énergie, couple, lignes de champ) ; équations de Maxwell dans le vide, onde plane, énergie et vecteur de Poynting ; angle solide et aires élémentaires ; cinématique du solide en rotation (champ des vitesses, moment d'une force).
- **Blocage à lever** : obtenir une extraction lisible de l'énoncé (réextraction du PDF avec tables de transcodage, OCR, ou transcription) pour rédiger le corrigé complet, question par question, dans la numérotation exacte du sujet. Le brut et le guidé publiés ici ne contiennent volontairement aucune section `### Q<n>`.
