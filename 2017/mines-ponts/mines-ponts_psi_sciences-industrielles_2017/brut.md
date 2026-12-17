# Mines-Ponts PSI — Sciences industrielles 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve dure 4 heures, sans calculatrice. Ses 28 questions portent sur la Renault Twizy : autorisation de marche, exploitation d’un essai routier, dimensionnement du moto-réducteur, accélération sous limitation de courant puis de tension, freinage par récupération d’énergie. Dans le texte extrait, plusieurs graphiques ont conservé leurs axes mais pas leurs courbes. On distingue ci-dessous les résultats calculables des lectures qui exigent le document graphique.

## 1 — Étude du cycle de démarrage du véhicule

### Q1
#### Solution

Le moteur est déjà démarré : le voyant GO indique que le véhicule est prêt. En position neutre, N est affiché. Il faut placer le passage de N à D à l’instant où la demande de marche avant est **acceptée par le diagramme d’état**, et non nécessairement au premier appui sur D. N s’éteint alors et D s’affiche tant que l’état « Marche Avant » est actif. Le voyant de frein à main signale le frein serré.

**Afficher D ne suffit pas à faire avancer.** Lorsque les conditions de marche sont réunies, « Avancer » ne devient actif qu’avec l’accélérateur enfoncé, donc « Accélérateur relevé » faux. Les gardes de l’annexe 2 et les fronts des signaux imposés n’étant pas visibles, on ne peut pas placer les commutations sur le chronogramme fourni.

## 2 — Vérification des performances annoncées du véhicule

**2.1 — Vérification des exigences de vitesse, d’accélération maxi et de couple maxi disponible du véhicule**

### Q2
#### Solution

Sur la courbe de vitesse, placer trois verticales : **fin de la montée à la vitesse maximale**, **début du palier à vitesse stabilisée**, **fin de ce palier**. On obtient :

| Phase | Vitesse | Courant à hachurer |
|---|---|---|
| 1 | Croissance depuis zéro jusqu’au maximum | Rouge en traction |
| 2 | Décroissance jusqu’au palier | Bleu sur les portions en récupération |
| 3 | Palier non nul | Rouge : le moteur compense les résistances à l’avancement |
| 4 | Décroissance jusqu’à l’arrêt | Bleu sur les portions en récupération |

Avec le courant compté positivement en décharge, **rouge pour $i>0$, bleu pour $i<0$** ; une portion à courant nul n’est ni consommatrice ni récupératrice. C’est le signe du courant, et non celui de l’accélération, qui fixe la couleur. Les abscisses exactes ne sont pas lisibles.

### Q3
#### Solution

Les trois lectures à faire sont :

$$
\begin{aligned}
v_{\max,\mathrm{essai}}&=\max_t v(t),\\
T_{0-45}&=t_{\text{premier passage à }45}-t_{\text{départ}},\\
C_{m,\max,\mathrm{essai}}&=\max_t C_m(t).
\end{aligned}
$$

Le temps est pris sur la branche **croissante** ; le couple cherché est le maximum en traction, en $\mathrm{N\,m}$. Il faut vérifier que la vitesse demandée est atteinte et que $T_{0-45}$ ne dépasse pas le temps prescrit. **Le seuil de lecture de 45 km/h n’est pas une mesure du maximum.** Les tracés de l’annexe 3 et les exigences chiffrées de l’annexe 1 manquent pour conclure.

**2.2 — Vérification de l’exigence d’autonomie du véhicule**

### Q4
#### Solution

La distance est l’aire sous la courbe de vitesse. Pour les sommets $(t_j,v_j)$ de la courbe simplifiée, avec les temps en secondes et les vitesses en km/h, la somme des trapèzes donne la distance en km :

$$\boxed{d_{\mathrm{cycle}}=\frac{1}{3600}\sum_j\frac{v_j+v_{j+1}}{2}(t_{j+1}-t_j)}$$

Les coordonnées des sommets ne sont pas restituées ; la distance ne peut pas être chiffrée.

### Q5
#### Solution

Dans le modèle de l’exercice, on assimile le courant fourni sur le cycle au courant débité par la batterie, compté algébriquement. Avec $t$ en secondes et $i$ en ampères, la charge nette prélevée en Ah vaut :

$$\boxed{Q_{\mathrm{cycle}}=\frac{1}{3600}\int_{\mathrm{cycle}}i(t)\,\mathrm dt}$$

Les aires de récupération se **retranchent** des aires de consommation. Pour la répétition du même cycle, avec les 105 Ah utilisables et $Q_{\mathrm{cycle}}>0$, l’autonomie en km est :

$$\boxed{D_{\mathrm{aut}}=d_{\mathrm{cycle}}\frac{105}{Q_{\mathrm{cycle}}}}$$

Une autonomie voisine de 80 km serait compatible avec l’éco-conduite décrite, une autonomie voisine de 50 km avec un usage sévère. Les aires des courbes simplifiées ne sont pas disponibles : ni le résultat numérique ni le style de conduite ne peuvent être établis.

## 3 — Choix du moto-réducteur

**3.1 — Choix de l’ensemble moto-réducteur**

**3.1.1 — Équation de mouvement du véhicule**

### Q6
#### Solution

Soit $S$ le véhicule chargé. Pour son mouvement dans le référentiel galiléen 0, le théorème de l’énergie-puissance s’écrit :

$$
\frac{\mathrm d}{\mathrm dt}\sum_{j\in S}E_c(j/0)
=P(\mathrm{Terre}\to S/0)+\sum_{i=1}^{2}P(s\to i/0)
+\sum_{j<\ell}P(j\leftrightarrow\ell).
$$

**Puissances extérieures.** Pour $v>0$ et une pente $\alpha$ positive en montée, la puissance du poids est $-mgv\sin\alpha$. Au point de roulement sans glissement $I_i$, la vitesse de la roue est nulle. Le moment de l’action du sol transporté de $J_i$ en $I_i$ est $-\mu N_i\vec y_0$. Ainsi :

$$P(s\to i/0)=-\mu N_i\omega_{i0}.$$

L’effort tangentiel ne fournit pas de puissance en $I_i$. L’action de l’air est négligée.

**Puissances intérieures.** Les liaisons et la transmission parfaites ne dissipent pas de puissance. La seule puissance intérieure non nulle est celle du moteur : $P_{\mathrm{mot}}(3\leftrightarrow4)=C_m\omega_m$.

**Énergies cinétiques.** Chaque masse $m_j$ apporte $\tfrac12 m_jv^2$ en translation, soit $\tfrac12 mv^2$ au total. S’y ajoutent $\tfrac12 J_m\omega_m^2$ pour le rotor et $\tfrac12(2J_R)\omega_{i0}^2$ pour **chacun des deux trains** de roues. Le châssis ne tourne pas ; les autres inerties de rotation sont négligées.

En dérivant l’énergie totale, il vient :

$$
mv\dot v+J_m\omega_m\dot\omega_m
+2J_R(\omega_{10}\dot\omega_{10}+\omega_{20}\dot\omega_{20})
=C_m\omega_m-mgv\sin\alpha-\mu(N_1\omega_{10}+N_2\omega_{20}).
$$

**Ce bilan n’est pas fermé en $v$** : les réactions normales sont inconnues et les vitesses de rotation restent à éliminer.

### Q7
#### Solution

Le théorème de la résultante dynamique appliqué à $S$, projeté sur la normale $\vec z_s$ à la route rectiligne, donne, en l’absence d’accélération normale :

$$\boxed{N_1+N_2=mg\cos\alpha}$$

Les roues de même rayon roulant à la même vitesse périphérique, notons $\omega$ leur vitesse angulaire commune. Le bilan de mouvement débarrassé des réactions devient :

$$
mv\dot v+J_m\omega_m\dot\omega_m+4J_R\omega\dot\omega
=C_m\omega_m-mgv\sin\alpha-\mu mg\omega\cos\alpha.
$$

### Q8
#### Solution

Le châssis est en translation, la trajectoire rectiligne, et le roulement sans glissement a lieu en $I_i$. La composante tangentielle de la vitesse de ce point est $v-R\omega_{i0}=0$. Le rapport du réducteur est défini de l’entrée vers la sortie par $\omega_m=r\omega_{13}$. Ainsi :

$$
\begin{aligned}
\omega_{10}=\omega_{20}&=\frac vR,\\
\omega_m&=\frac rR v.
\end{aligned}
$$

En substituant dans Q7 puis en divisant par $v$ pour $v>0$, on obtient l’équation longitudinale :

$$\boxed{\frac rR C_m-F_r=M_{\mathrm{eq}}\dot v}$$

$$\boxed{F_r=mg\left(\sin\alpha+\frac{\mu}{R}\cos\alpha\right)}$$

$$\boxed{M_{\mathrm{eq}}=m+\frac{4J_R+r^2J_m}{R^2}}$$

**3.1.2 — Détermination du coefficient de résistance au roulement**

### Q9
#### Solution

Prendre la **phase 3**, sur route horizontale, après établissement du palier. Vérifier sur $v(t)$ que $\dot v\simeq0$ et mesurer le **couple moteur moyen** $\overline C_m$ sur ce palier. Avec masse et rapport connus, roulement sans glissement, transmission parfaite, sans frein mécanique et en négligeant l’air et les pertes autres que le roulement, Q8 donne :

$$\frac rR\overline C_m=\frac{\mu mg}{R}.$$

D’où l’estimation, en mètres :

$$\boxed{\mu=\frac{r\overline C_m}{mg}}$$

Elle est à comparer à $3\times10^{-3}\ \mathrm m$, valeur du modèle en annexe 4. Une décélération « sans freinage » ne garantit pas $C_m=0$ : la machine peut récupérer de l’énergie.

**3.1.3 — Choix du moto-réducteur**

### Q10
#### Solution

Si l’exigence est exprimée par un temps maximal $T_{\mathrm{lim}}$ de 0 à 45 km/h, l’accélération moyenne à atteindre est $a_{\mathrm{req}}=12{,}5/T_{\mathrm{lim}}$ en $\mathrm{m\,s^{-2}}$, avec $T_{\mathrm{lim}}$ en secondes. Tracer l’horizontale à l’accélération requise sur l’abaque. Pour chacun des moteurs $j=1,2,3$, lire la **première abscisse admissible** :

$$\boxed{r_{\min,j}=\min\{r:\ a_j(r)\ge a_{\mathrm{req}}\}}$$

Le niveau imposé en annexe 1 et les courbes de l’abaque ne sont pas lisibles : les trois abscisses ne sont pas déterminables numériquement.

### Q11
#### Solution

À la vitesse exigée $v_{\mathrm{req}}$ en $\mathrm{m\,s^{-1}}$, le moteur doit tourner à $rv_{\mathrm{req}}/R$, sans dépasser sa vitesse limite $\omega_{m,\lim}$. Il en résulte :

$$\boxed{r_{\max}=\frac{R\omega_{m,\lim}}{v_{\mathrm{req}}}}$$

Prendre $R=0{,}280\ \mathrm m$ et, pour un régime limite $n_{\lim}$ en tr/min, $\omega_{m,\lim}=2\pi n_{\lim}/60$. La borne est commune si le régime limite est commun aux moteurs ; sinon elle se calcule par moteur. Les valeurs à lire sur les annexes 1 et 4 ne sont pas disponibles.

### Q12
#### Solution

Écarter tout moteur pour lequel les conditions d’accélération et de vitesse n’ont pas d’intersection. Pour les intervalles admissibles $[r_{\min,j},r_{\max,j}]$, **retenir celui qui maximise $r_{\max,j}-r_{\min,j}$**. À borne supérieure commune, c’est le moteur de plus petit $r_{\min,j}$. Les lectures manquantes ne permettent pas d’attribuer un numéro au moteur retenu.

**3.2 — Validation du choix constructeur du moto-réducteur**

### Q13
#### Solution

Le schéma comporte trois arbres en pivot d’axes parallèles dans le carter 3 : **entrée 4**, **intermédiaire 5** portant deux roues dentées solidaires, **sortie 1**. Le pignon 4 engrène avec 5a ; le pignon 5b engrène avec 1. Les deux engrènements extérieurs inversent chacun le sens de rotation :

$$
\begin{aligned}
\frac{\omega_{5/3}}{\omega_{4/3}}&=-\frac{Z_4}{Z_{5a}},\\
\frac{\omega_{1/3}}{\omega_{5/3}}&=-\frac{Z_{5b}}{Z_1}.
\end{aligned}
$$

Dans la convention du sujet :

$$\boxed{r=\frac{Z_{5a}Z_1}{Z_4 Z_{5b}}=\frac{228}{17}\simeq13{,}4}$$

La sortie tourne dans le même sens que l’entrée, environ 13,4 fois moins vite. La validation au regard de Q12 exige que **13,4 appartienne à la plage admissible**.

## 4 — Modélisation de la mise en mouvement du véhicule

On pose $M=M_{\mathrm{eq}}$, $b=r/R$ et $k=K_m b$.

**4.1 — Détermination du temps de réponse du véhicule lors de l’accélération avec une consigne de courant constante**

**4.1.1 — Réponse en vitesse hors saturation**

### Q14
#### Solution

La transformation de Laplace de Q8 donne $M[pV(p)-v(0^-)]=bC_m(p)-F_r(p)$. Pour les fonctions de transfert, les conditions initiales sont nulles. Le bloc $A$ transforme le couple en effort, et, sur la branche de retour, la vitesse linéaire en vitesse moteur. Le bloc $B$ transforme la résultante des efforts en vitesse :

$$\boxed{A(p)=\frac rR}$$

$$\boxed{B(p)=\frac{1}{M_{\mathrm{eq}}p}}$$

### Q15
#### Solution

Posons $Z(p)=R_m+L_m p$. Pour $F_r=0$, on a $E=K_m^2 A^2 B I$ et $ZI=H C(I_c-I)-E$. Ainsi, avec les paramètres du schéma :

$$\frac{I}{I_c}=\frac{H C}{Z+H C+K_m^2 A^2B}.$$

Hors saturation, $H=1$. En remplaçant $A,B$ puis le correcteur $C(p)$ :

$$
\begin{aligned}
\frac{I}{I_c}&=\frac{C(p)}{R_m+L_m p+C(p)+k^2/(Mp)},\\
\frac{I}{I_c}&=\frac{R_m(R_m+L_m p)}{(R_m+L_m p)^2+L_m k^2/M}.
\end{aligned}
$$

### Q16
#### Solution

Pour $I_c(p)=I_0/p$, le système de Q15 est stable et le théorème de la valeur finale donne :

$$\boxed{i(\infty)=\frac{I_0}{1+L_m k^2/(R_m^2M)}}$$

Le terme correctif vaut $5\times10^{-4}$. Le courant établi du modèle non saturé vaut donc environ **$0{,}9995\,I_0\simeq I_0$**.

### Q17
#### Solution

Avec $i=i_c$ :

$$\boxed{V(p)=\frac{kI_c(p)-F_r(p)}{Mp}}$$

Pour les deux échelons et un départ au repos, $V(p)=(kI_0-F_0)/(Mp^2)$. La vitesse est une rampe :

$$\boxed{v(t)=\frac{kI_0-F_0}{M}\,t}$$

Il y a accélération si $kI_0>F_0$.

**4.1.2 — Réponse en vitesse à partir de la saturation en tension**

### Q18
#### Solution

Prendre pour nouvelle origine des temps $t_0$. Le hacheur impose désormais $U_m(p)=U_{\max}/p$ ; la boucle de courant ne peut plus augmenter cette tension. Blocs à reporter sur le document réponse :

- premier soustracteur : tension disponible après retrait de la f.c.é.m. initiale, $\Delta U_{\mathrm{DR}}=U_m-kv_0/p$ ;
- deuxième soustracteur : retour négatif de $\Delta E$ ;
- chaîne directe : **$1/(R_m+L_m p)$, puis $K_m$, puis $r/R$**, pour passer de la tension électrique nette au courant, au couple et à la force ;
- soustraction de $F_r$, puis bloc **$1/(Mp)$** vers $\Delta V$ ;
- retour : $\Delta V$ traverse **$r/R$ puis $K_m$**, donnant $\Delta E=k\Delta V$.

Le document décale explicitement l’origine de la **vitesse**. Si tous les signaux notés $\Delta$ sont pris au sens strict, notamment $\Delta i=i-i_0$ avec $i_0=i(t_0)$, les biais à conserver avec ces mêmes blocs sont :

$$
\begin{aligned}
(R_m+L_m p)\Delta I&=\Delta U_{\mathrm{DR}}-\Delta E-R_m i_0/p,\\
Mp\Delta V&=k\Delta I+k i_0/p-F_r.
\end{aligned}
$$

### Q19
#### Solution

Les deux transferts approchés ont le même pôle de constante de temps $\tau=R_m M/k^2$. Pour une réponse indicielle, l’écart restant est de 5 % de la variation lorsque $\exp(-t/\tau)=0{,}05$. Ainsi, **à compter de la saturation** :

$$\boxed{t_{r,5\%}=\tau\ln 20\simeq 3\frac{R_m M_{\mathrm{eq}}}{(K_m r/R)^2}}$$

**4.1.3 — Temps nécessaire pour passer d’une vitesse nulle à 95 % de la vitesse maximale**

### Q20
#### Solution

Notons $a=(kI_0-F_0)/M>0$. La rampe atteint $v_0$ à $t_0=v_0/a$. Le transitoire électrique étant négligé, $U_{\max}=kv_0+R_m I_0$ au raccord. Ensuite $i=(U_{\max}-kv)/R_m$, d’où une vitesse limite $v_f=v_0+a\tau$. L’allure est une **droite puis une exponentielle croissante concave** :

$$
v(t)=
\begin{cases}
at & 0\le t\le t_0,\\
v_f-(v_f-v_0)e^{-(t-t_0)/\tau} & t\ge t_0.
\end{cases}
$$

L’estimation par addition des deux durées de phases est :

$$\boxed{t_0+t_{r,5\%}\simeq\frac{M_{\mathrm{eq}}v_0}{K_m(r/R)I_0-F_0}+3\frac{R_m M_{\mathrm{eq}}}{(K_m r/R)^2}}$$

Elle correspond à 95 % de la **variation restante** après $t_0$. Au sens littéral du **premier passage à $0{,}95v_f$**, si ce passage a lieu après la saturation, on obtient plus précisément :

$$\boxed{t_{\max}=\frac{v_0}{a}+\tau\ln\!\left(\frac{20a\tau}{v_0+a\tau}\right)}$$

Si $0{,}95v_f\le v_0$, le passage a lieu pendant la rampe et $t_{\max}=0{,}95(v_0+a\tau)/a$. Les expressions de $a$ et $\tau$ ne font intervenir que les paramètres demandés.

**4.2 — Validation du choix de la machine électrique et du réducteur associé**

### Q21
#### Solution

Sur le graphe temps-rapport, conserver les abscisses pour lesquelles le temps calculé est inférieur ou égal au délai spécifié, puis prendre l’intersection avec la plage de Q12. **Le candidat constructeur à tester est $r=228/17\simeq13{,}4$.** Il convient si son ordonnée satisfait le critère temporel et s’il appartient à l’intervalle précédent. Le tracé et le seuil de l’annexe 1 ne permettent pas ici de certifier cette proposition.

### Q22
#### Solution

Soient $t_d$ le début de la montée et $t_{15}$ le premier passage à $v_{15}=15/3{,}6\simeq4{,}17\ \mathrm{m\,s^{-1}}$.

- **Zone 1 :** $v(t)=a_1(t-t_d)$, avec $a_1=v_{15}/(t_{15}-t_d)$. Le tracé à faire est la droite ajustée à la montée initiale. Un palier de couple dans cette zone justifie la rampe : $M\dot v=bC_m-F_0$ est alors pratiquement constant.
- **Zone 2 :** premier ordre raccordé à la vitesse atteinte :
  
  $$\boxed{v(t)=v_f-(v_f-v_{15})e^{-(t-t_{15})/\tau_2}}$$

  Lire ou ajuster l’asymptote $v_f$. La tangente initiale de cette zone coupe l’asymptote à $t_{15}+\tau_2$. On peut aussi lire $\tau_2$ au franchissement de $v_{15}+0{,}632(v_f-v_{15})$, en retranchant $t_{15}$.

45 km/h correspond à $12{,}5\ \mathrm{m\,s^{-1}}$. Les courbes de vitesse et de couple ne sont pas restituées : les durées, la pente, l’asymptote et la constante de temps ne peuvent pas être identifiées numériquement.

## 5 — Récupération d’énergie

**5.1 — Influence de la capacité $C$ sur les performances en décélération par récupération d’énergie**

### Q23
#### Solution

Prenons $i$ positif en charge de l’accumulateur. En génératrice, $e-u_a=R_m i+L_m\dot i$ ; pour des conditions initiales nulles, le bloc de $E-U_a$ vers $I$ est donc **$1/(R_m+L_m p)$**. La loi du condensateur $i=C\dot u_a$ fournit le bloc de $I$ vers $U_a$, **$1/(Cp)$**. Une tension initiale non nulle apporterait en plus le terme $u_a(0^-)/p$.

### Q24
#### Solution

Posons $D(p)=1+(R_m+L_m p)Cp$. La partie électrique donne $I=kVCp/D(p)$. La mécanique donne $Mp(V-V_1)=-F_r-kI$, puisque le couple générateur s’oppose au mouvement. En éliminant $I$ :

$$\boxed{H_4(p)=-\frac{H_3(p)}{Mp}=-\frac{D(p)}{p[MD(p)+k^2C]}}$$

### Q25
#### Solution

Avec $L_m=0$, $D(p)=1+R_mCp$ et $H_3=MD/(MD+k^2C)$. Pour les entrées $V_1=v_0/p$ et $F_r=F_0/p$, la transformée de l’accélération est $pV-v_0$. Le théorème de la valeur initiale donne :

$$
\begin{aligned}
a_0&=\lim_{p\to\infty}\left[v_0 p(H_3-1)+F_0 pH_4\right],\\
a_0&=-\frac{k^2v_0}{MR_m}-\frac{F_0}{M}.
\end{aligned}
$$

**L’accélération est négative ; la décélération en valeur absolue vaut $(F_0+k^2v_0/R_m)/M$.** Ce résultat du schéma à tension initiale du condensateur nulle est indépendant de $C>0$.

### Q26
#### Solution

Pour $F_r=0$, on a $V=H_3 v_0/p$. Par le théorème de la valeur finale :

$$\boxed{v_\infty=\frac{M}{M+k^2C}\,v_0}$$

**Augmenter la capacité abaisse la vitesse résiduelle.** Pour toute capacité finie du condensateur initialement déchargé et $v_0>0$, la limite est positive : quand $u_a$ rejoint la f.c.é.m., le courant et le couple de freinage s’annulent.

**5.2 — Validation du modèle et choix technologiques pour le freinage**

### Q27
#### Solution

Pour chacune des trois courbes (simulation initialement chargée à 0 %, simulation à 50 %, mesure), relever la vitesse initiale et tracer les horizontales **$0{,}70v_0$ et $0{,}50v_0$**. Pour un départ à 45 km/h, les niveaux sont respectivement **31,5 km/h et 22,5 km/h**. Les six durées se lisent entre le début de récupération et le premier franchissement du niveau correspondant. Si le seuil n’est pas franchi dans la fenêtre enregistrée, il faut le signaler.

À capacité identique, une tension initiale plus élevée réduit l’écart $e-u_a$, donc le freinage électrique disponible, toutes choses égales par ailleurs. Il faut comparer les temps mesurés aux deux séries simulées pour tester cette prédiction ; un pourcentage de charge n’est pas une valeur de $C$ en farads. Les tracés n’étant pas lisibles, **les six temps et le verdict expérimental ne sont pas déterminables**.

### Q28
#### Solution

La récupération ne garantit ni une décélération suffisante en urgence, ni l’arrêt complet : son couple diminue à basse vitesse et la batterie peut ne plus accepter de charge. **Un frein de service à friction indépendant de la récupération** est indispensable, par exemple des freins à disques. L’immobilisation durable doit également être assurée, notamment par le frein de stationnement.

## Bilan

Le dimensionnement repose sur la masse équivalente de Q8 et sur deux contraintes opposées : multiplier suffisamment le couple aux roues sans dépasser le régime moteur à la vitesse visée. Le train d’engrenages réalise une réduction de **13,4**. La limitation de courant explique la rampe de vitesse ; la limitation de tension explique l’approche exponentielle de la vitesse finale. En génératrice, la vitesse résiduelle du modèle à capacité finie justifie un frein indépendant. Les validations chiffrées sur essai exigent les tracés d’origine.
