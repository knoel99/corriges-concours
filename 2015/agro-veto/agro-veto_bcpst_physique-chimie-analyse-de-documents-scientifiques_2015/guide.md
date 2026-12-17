# Agro-Véto BCPST — Physique-chimie, analyse de documents scientifiques 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

## 1.1 · Énergie potentielle et bistabilité

> [!INDICATION]
> L’abscisse dans la première géométrie est l’allongement du ressort. Dans la seconde, commencer par exprimer sa longueur en fonction de la position de M.

> [!METHODE]
> Une position d’équilibre annule la dérivée de l’énergie potentielle. Un minimum est stable et un maximum instable. Pour passer d’un minimum à l’autre, trouver le maximum sur le trajet.

**1.1.a.** Sur l’axe horizontal, $F_x=-kx$ puisque $x=\ell-\ell_0$. Par définition $F_x=-\mathrm dE_p/\mathrm dx$. Avec l’origine d’énergie choisie au repos, $E_p(x)=kx^2/2$.

**1.1.b.** La courbe est une parabole tournée vers le haut. Son unique extremum est le minimum $x=0$. Une petite déviation crée une force dirigée vers zéro, l’équilibre est stable.

![Énergies en fonction de la position et repérage temporel de la fermeture](figures/energie-courbure.svg)

**1.1.c.** La réaction du support compense le poids et la projection horizontale du principe fondamental donne $m\ddot{x}=-kx$. On retrouve l’équation en dérivant l’énergie mécanique constante $m\dot{x}^2/2+kx^2/2$. L’oscillateur libre a pour pulsation $\sqrt{k/m}$.

**1.1.d.** Avec l’autre ancrage, $\ell(x)=\sqrt{d^2+x^2}$ et $E_p(x)=\tfrac12 k(\sqrt{d^2+x^2}-\ell_0)^2$. Comme $d<\ell_0$, le ressort est comprimé à l’aplomb de A. La courbe présente deux minima stables symétriques et un maximum local instable à $x=0$. À zéro, la force horizontale s’annule, mais une petite déviation fait partir M vers l’un ou l’autre minimum.

**1.1.e.** Aux minima, le ressort retrouve sa longueur libre, donc $d^2+x^2=\ell_0^2$. L’abscisse positive est $x_0=\sqrt{\ell_0^2-d^2}$ et l’autre est $-x_0$.

**1.1.f.** Partant de $x_0$ au repos, M doit franchir le maximum situé entre les deux minima. La hauteur de la barrière est $E_p(0)-E_p(x_0)=k(\ell_0-d)^2/2$. C’est le seuil d’énergie à fournir. Dans le modèle idéal conservatif, une énergie strictement supérieure permet le passage en temps fini. Au seuil exact, l’approche du sommet est asymptotique.

> [!JURY]
> Le rapport relève une confusion fréquente entre longueur et allongement du ressort.

## 1.2 · Potentiel hydrique et turgescence

> [!INDICATION]
> Identifier l’état de référence du solvant, puis ajouter successivement l’effet de la pression et celui du mélange.

> [!METHODE]
> Dans la limite diluée, développer le logarithme au premier ordre. Convertir la concentration en mol par mètre cube avant le calcul en unités SI.

**1.2.a.** L’état standard du solvant eau est l’eau liquide pure à la température $T$ considérée et à la pression standard $P^\circ=1$ bar. Son activité y vaut 1.

**1.2.b.** À température fixée, $\mathrm d\mu^*=V_m\,\mathrm dP$ pour le liquide pur. L’eau étant supposée incompressible, $\mu^*(T,P)=\mu^\circ(T)+V_m(P-P^\circ)$.

**1.2.c.** L’activité du solvant dans le mélange idéal, rapportée au liquide pur à la même pression, vaut $x_e$. Ainsi $\mu(T,P,x_e)=\mu^\circ(T)+V_m(P-P^\circ)+RT\ln x_e$.

**1.2.d.** En divisant l’écart à $\mu^\circ$ par $V_m$, on trouve $\Psi=P_t+(RT/V_m)\ln x_e$, où $P_t=P-P^\circ$. À grande dilution, $x_e=1-x_s$, $\ln(1-x_s)\simeq-x_s$ et $x_s/V_m\simeq n_s/V=c_s$. Par suite $\Psi=P_t-\Pi$ avec $\Pi=c_sRT$. Les deux termes ont la dimension d’une pression.

**1.2.e.** L’eau pure extérieure à $P^\circ$ a un potentiel hydrique nul. L’équilibre impose la même valeur à l’intérieur, donc $P_t=\Pi=(200\ \mathrm{mol\,m^{-3}})\times8{,}314\times298=4{,}96\times10^5$ Pa, soit environ 5,0 bar au-dessus de la pression extérieure.

## 1.3 et 1.4 · Transport diffusif et circuit RC

> [!INDICATION]
> Pour chaque phénomène, identifier le flux, la différence de potentiel qui le crée et l’élément qui s’oppose au passage.

> [!METHODE]
> Orienter chaque différence de potentiel dans le sens choisi pour le flux. Dans un circuit RC, la tension aux bornes d’une capacité reste continue lors d’un échelon de tension appliqué au circuit.

**1.3.a.** Dans un conducteur ohmique isotrope immobile, la densité de courant vérifie $\vec j=\sigma\vec E=-\sigma\,\mathrm{grad}\,\varphi$ où $\sigma$ est la conductivité et $\varphi$ le potentiel électrique.

**1.3.b.** Dans un fil uniforme de longueur $\ell$ et de section $S$, $I=jS$ et $U=E\ell$, d’où $R=U/I=\ell/(\sigma S)$.

**1.3.c.** La loi de Fourier s’écrit $\vec j_Q=-\lambda\,\mathrm{grad}\,T$. La température joue le rôle du potentiel, la conductivité thermique $\lambda$ celui de $\sigma$, et la puissance thermique $\Phi$ traversant la section celui de l’intensité $I$. En régime stationnaire unidimensionnel, $R_{\rm th}=(T_{\rm entrée}-T_{\rm sortie})/\Phi=\ell/(\lambda S)$, en K/W.

**1.3.d.** Dans le sens de l’écoulement, la résistance hydraulique est $R_h=\Delta P/D_v=8\eta\ell/(\pi a^4)$ pour un tube de rayon $a$, en $\mathrm{Pa\,s\,m^{-3}}$. Le débit est proportionnel à la différence de pression en régime de Poiseuille.

**1.3.e.** Pour une diffusion sur la longueur $L$, le temps caractéristique est $\tau\sim L^2/D$. Un coefficient numérique dépend de la géométrie et des conditions aux limites.

**1.4.a.** Le courant série est $i=(u_e-u_s)/R=C\,\mathrm du_s/\mathrm dt$. Pour $t>0$, $RC\,\dot u_s+u_s=E$. Le condensateur étant initialement déchargé, $u_s(0^+)=0$, d’où $u_s(t)=E[1-\exp(-t/RC)]$. La constante de temps vaut $RC$.

**1.4.b.** Deux capacités en parallèle ont la même tension et leurs charges s’ajoutent, $Q=(C+C')u$. La capacité équivalente est donc $C_{\rm eq}=C+C'$.

## 2.1 à 2.4 · Mesurer la fermeture et construire l’analogie électrique

> [!INDICATION]
> Sur le tableau 5, omettre chaque NC pour la grandeur concernée seulement. Sur la figure 5, distinguer la partie progressive, la chute rapide et le plateau final.

> [!METHODE]
> Employer l’écart-type expérimental calculé avec n − 1 au dénominateur, puis l’incertitude de la moyenne. Pour l’analogie, écrire deux équations de même forme.

**2.1.** Pour chaque colonne, on retient les $n$ valeurs mesurées, on calcule $\bar x$, puis $s=\sqrt{\sum_i(x_i-\bar x)^2/(n-1)}$ et $U=k\,s/\sqrt n$. Par exemple, les quatre volumes ont une moyenne de $2{,}575\times10^5\ \mathrm{\mu m^3}$ et donnent $U=1{,}737\times10^5\ \mathrm{\mu m^3}$. Avec les facteurs de Student de l’énoncé, les résultats arrondis sont les suivants.

| Grandeur | $n$ | Facteur $k$ | Moyenne et incertitude élargie |
|---|---:|---:|---|
| Pression | 7 | 2,45 | $(5{,}3\pm1{,}3)$ bar |
| Volume | 4 | 3,18 | $(2{,}6\pm1{,}7)\times10^5\ \mathrm{\mu m^3}$ |
| Module élastique $\varepsilon$ | 6 | 2,57 | $(4{,}3\pm1{,}1)\times10^6$ Pa |
| Perméabilité $L_p$ | 6 | 2,57 | $(1{,}25\pm0{,}53)\times10^{-12}\ \mathrm{m\,s^{-1}\,Pa^{-1}}$ |

**2.2.** Sur la figure 5 du sujet, la courbure commence à décroître sensiblement vers 0,43–0,45 s. Elle évolue progressivement jusqu’à environ 0,75 s, soit une phase active de l’ordre de **0,3 s**. La pente devient ensuite très forte, passe par son maximum, puis s’aplatit vers 0,88–0,90 s. Le basculement passif dure donc **environ 0,1 à 0,15 s**. Le schéma de la première section matérialise ces repères. Les frontières entre ces deux régimes sont des lectures approximatives.

**2.3.** Les deux minima du système mécanique représentent les deux courbures stables, ouverte et fermée. Pendant la phase active, la feuille se déforme et accumule de l’énergie élastique, de même qu’il faut fournir du travail pour passer de $x_0$ vers le maximum. Une fois le seuil franchi, la libération de l’énergie accumulée entraîne le basculement rapide vers l’autre état. La dissipation dans la vraie feuille l’y stabilise.

**2.4.a.** Pour un débit entrant, $D_v=L_pS(\Psi_{\rm ext}-\Psi)$. En regard de $I=(\varphi_{\rm ext}-\varphi)/R$, les analogues sont le potentiel hydrique pour le potentiel électrique, le débit volumique pour le courant et le volume d’eau transféré pour la charge transférée. La résistance de la membrane est $R_m=1/(L_pS)$.

**2.4.b.** Le document 4 donne $\Delta V/\Delta\Psi=V_0/(\varepsilon+\Pi_0)\simeq V_0/\varepsilon$ pour $\Pi_0\ll\varepsilon$. Comme $\Delta Q=C\Delta u$, on peut écrire $\Delta V=C\Delta\Psi$, puis $D_v=C\,\mathrm d\Psi/\mathrm dt$ dans l’approximation linéaire. La capacité hydraulique $C=V_0/\varepsilon$ s’exprime en $\mathrm{m^3\,Pa^{-1}}$.

> [!JURY]
> Le jury recommande de matérialiser sur la courbe la manière dont on repère les durées. Les phases active et passive appartiennent toutes deux à la fermeture.

## 2.5 et 2.6 · Deux modèles de transport dans l’épaisseur de la feuille

> [!INDICATION]
> Dans le modèle de Philip, l’eau traverse deux membranes par cellule. Dans le second modèle, regarder quels dipôles partagent les mêmes nœuds.

> [!METHODE]
> Calculer d’abord le côté de la cellule cubique. Conserver les valeurs moyennes avant arrondi et donner la durée pour 5 puis 10 cellules.

**2.5.a.** Posons $a=\delta x$, $S=a^2$ et $V_0\simeq a^3$. Dans le modèle de Philip, $R=2R_m=2/(L_p a^2)$ et $C=a^3/\varepsilon$. Le document 8 conduit à
$$
D_{\rm Ph}=\frac{a^2}{RC}=\frac{L_p\varepsilon a}{2}.
$$

**2.5.b.** Avec $2{,}575\times10^5\ \mathrm{\mu m^3}=2{,}575\times10^{-13}\ \mathrm{m^3}$, le côté de la cellule vaut $a\simeq6{,}36\times10^{-5}$ m. Les moyennes donnent $C\simeq5{,}99\times10^{-20}\ \mathrm{m^3\,Pa^{-1}}$, $R\simeq3{,}96\times10^{20}\ \mathrm{Pa\,s\,m^{-3}}$ et $D_{\rm Ph}\simeq1{,}71\times10^{-10}\ \mathrm{m^2\,s^{-1}}$. Pour $N$ cellules, $L=Na$ et $\tau\sim N^2RC$. Pour $N=5$ puis 10, on obtient environ $5{,}9\times10^2$ puis $2{,}4\times10^3$ s, soit **10 à 40 minutes**.

**2.6.a.** Les résistances des deux voies relient les mêmes nœuds. Le courant hydraulique se partage, d’où $1/R_{\rm eq}=1/R_V+1/R_P$ avec $R_V=2/(L_pS)$ et $R_P=a/(\gamma s)$, $s=0{,}1S$. Les bornes de référence des deux capacités sont au même potentiel. On a $C_{\rm eq}=C_V+C_P\simeq1{,}01V_0/\varepsilon$.

**2.6.b.** La diffusivité résultante est
$$
D_{\rm MI}=\frac{a^2}{R_{\rm eq}C_{\rm eq}}
=\frac{a^2\varepsilon}{1{,}01 V_0}
\left(\frac{L_pS}{2}+\frac{\gamma s}{a}\right)
=\frac{\varepsilon}{1{,}01}\left(\frac{L_pa}{2}+0{,}1\gamma\right).
$$
La voie des parois accroît la conductance, tandis que la capacité supplémentaire intervient au dénominateur.

**2.6.c.** Avec $\gamma=5\times10^{-16}\ \mathrm{m^2\,s^{-1}\,Pa^{-1}}$, $R_P\simeq3{,}14\times10^{20}$ et $R_{\rm eq}\simeq1{,}75\times10^{20}$, en $\mathrm{Pa\,s\,m^{-3}}$. On obtient $D_{\rm MI}\simeq3{,}82\times10^{-10}\ \mathrm{m^2\,s^{-1}}$ et, par $\tau\sim(Na)^2/D_{\rm MI}$, environ $2{,}7\times10^2$ à $1{,}1\times10^3$ s, soit **4 à 18 minutes**. Cette voie supplémentaire ne réduit la durée que d’un facteur voisin de 2,2.

## Partie 3 · Synthèse critique et proposition expérimentale

> [!INDICATION]
> Identifier l’hypothèse commune aux deux modèles. Comparer les prédictions à la durée du chargement actif avant le basculement.

> [!METHODE]
> Appuyer la conclusion sur un rapport d’ordres de grandeur, préciser les hypothèses du modèle, puis annoncer une mesure et les résultats qui départageraient deux interprétations.

**3.1.** *Réponse à la consigne unique de la partie 3.* Le lobe de la dionée s’inverse comme une coque élastique. La première phase change progressivement sa courbure et emmagasine l’énergie dont la libération accélère ensuite la fermeture. L’hypothèse osmotique attribue la première phase à un transport d’eau entre les deux faces de la feuille, capable de modifier leur turgescence relative.

Les mesures à la sonde fournissent les propriétés d’une cellule. Appliquées à une épaisseur de cinq à dix cellules, elles prédisent un transport en 10 à 40 minutes si l’eau traverse les membranes deux à deux. En ouvrant un second trajet dans les parois, le délai descend à 4 à 18 minutes. La variation active de courbure dure environ 0,3 seconde. Même la prédiction la plus rapide dépasse de près de trois ordres de grandeur cette observation. Les incertitudes de mesure et la géométrie schématique limitent la précision des durées, mais la diffusion passive entre les deux faces, avec les paramètres mesurés, paraît beaucoup trop lente pour expliquer seule cette phase. Un rôle local de l’eau ou une modification rapide des propriétés du tissu restent possibles.

Pour tester l’hypothèse d’une croissance externe irréversible, on pourrait suivre par imagerie rapide des repères sur les deux épidermes pendant la fermeture puis après réouverture, avec une feuille non déclenchée comme témoin. Une augmentation persistante des distances entre repères sur la face externe, comparée à la face interne, serait compatible avec une croissance différentielle. Une déformation essentiellement réversible orienterait plutôt vers une relaxation élastique. Dans ce cas, une mesure indépendante de la rigidité des deux faces avant et après déclenchement permettrait de rechercher le ramollissement prévu par la troisième hypothèse.

> [!JURY]
> Le rapport demande de comparer une durée mesurée à au moins une durée déduite des modèles et de discuter une démarche de vérification.

## Références

[Sujet officiel](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_projetbl2.pdf) · [Rapport du jury](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_2015_physique_chimie_def.pdf)
