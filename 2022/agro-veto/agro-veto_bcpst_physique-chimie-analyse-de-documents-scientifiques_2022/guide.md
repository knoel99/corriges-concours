# Agro-Véto BCPST — Physique-chimie, analyse de documents scientifiques 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 05/12/2026 | — |

L’épreuve dure trois heures. Le jury demande de démontrer le premier principe en écoulement à partir du système fermé, de distinguer les deux logarithmes et d’orienter explicitement les échanges thermiques. Ces trois points reviennent dans les calculs ci-dessous.

## 1. Notions du programme

### 1.1 a. Échanges d’énergie

Pendant $dt$, une masse $dm=D_m\,dt$ reçoit $q\,dm$ de chaleur et $w_u\,dm$ de travail utile. Les puissances reçues sont donc $\mathcal P_{th}=D_mq$ et $\mathcal P_u=D_mw_u$.

> Dessiner les deux petites tranches de fluide à l’entrée et à la sortie. Le système suivi doit contenir les mêmes particules aux deux instants.

### 1.1 b. Énergie du système fermé

Le régime permanent rend constante l’énergie $U_0$ du volume commun. À l’instant initial, $U(t)=U_0+u_1D_m\,dt$. À l’instant final, $U(t+dt)=U_0+u_2D_m\,dt$. Les deux tranches ont la même masse par conservation du débit.

### 1.1 c. Travail des pressions

Le fluide amont pousse la tranche entrante dans le sens de son déplacement et fournit $+p_1dV_1$. La pression aval s’oppose à la sortie et fournit $-p_2dV_2$. Le travail reçu vaut $p_1dV_1-p_2dV_2$.

### 1.1 d. Premier principe

Comme $dV_i=v_i\,dm$, en négligeant les variations des énergies cinétique et potentielle, $(u_2-u_1)dm=(q+w_u+p_1v_1-p_2v_2)dm$. En regroupant les termes de même indice et en utilisant $h=u+pv$, on obtient $h_2-h_1=q+w_u$.

### 1.1 e. Bilan en puissances

En multipliant par $D_m$, le bilan devient $D_m(h_2-h_1)=\mathcal P_u+\mathcal P_{th}$. Chaque membre est en watts.

> Dans une machine cyclique, repérer d’abord le système et écrire le signe de chaque énergie reçue. Le rendement du moteur rapporte le travail fourni à la chaleur prélevée à la source chaude.

### 1.2 a. Signes des échanges

Le fluide moteur fournit du travail, reçoit de la chaleur de la source chaude et en cède à la source froide. Avec la convention des échanges reçus, $W<0$, $Q_C>0$, $Q_F<0$.

### 1.2 b. Énergie sur un cycle

Le fluide revient à son état initial, donc $\Delta U=0$ et $W+Q_C+Q_F=0$.

### 1.2 c. Entropie sur un cycle

Le cycle est réversible. L’entropie créée est nulle et la variation d’entropie du fluide est nulle sur le cycle. Il reste $Q_C/T_C+Q_F/T_F=0$ avec des températures absolues.

### 1.2 d. Rendement

$\eta_C=-W/Q_C=1+Q_F/Q_C=1-T_F/T_C$. Dans une machine réelle, les frottements et les transferts à travers des écarts finis de température créent de l’entropie. À températures de sources identiques, le rendement réel est inférieur à cette borne.

### 1.2 e. Application

$\eta_C=1-293/450\simeq0{,}349$, soit environ 35 %.

### 1.3 a. Puissance électrique

La convention récepteur donne $p(t)=u(t)i(t)=u(t)^2/R=(2U^2/R)\cos^2(2\pi ft)$. La moyenne de $\cos^2$ sur une période vaut $1/2$, donc $\mathcal P=U^2/R$.

> La tension $U$ de l’énoncé est une valeur efficace. Le facteur $\sqrt{2}$ est déjà présent dans l’expression de $u(t)$.

### 1.3 b. Pertes en ligne

Le même courant efficace $I$ traverse $r$ et $R$. On a $I=\mathcal P/U$ pour cette charge résistive, d’où $\mathcal P_l=rI^2=r\mathcal P^2/U^2$.

### 1.3 c. Ordres de grandeur

À $100$ kW sous $230$ V, $I\simeq435$ A. Les pertes sont respectivement $1{,}9$ kW et $19$ kW, soit environ 1,9 % et 19 % de la puissance reçue par la ferme. À section, matériau, puissance et tension fixés, raccourcir la ligne réduit proportionnellement ces pertes.

> Préciser l’état de l’eau avant de chercher les enthalpies. Pour comparer à la tep, passer d’une énergie par mole à une énergie par tonne.

### 1.4 a. Équation de combustion

$\mathrm{CH_4(g)+2\,O_2(g)\longrightarrow CO_2(g)+2\,H_2O(g)}$. L’équation conserve un carbone, quatre hydrogènes et quatre oxygènes.

### 1.4 b. Enthalpie de réaction

La loi de Hess donne $\Delta_rH^\circ=(-393{,}5)+2(-241{,}8)-(-74{,}8)=-802{,}3$ kJ par mole de méthane. L’enthalpie de formation du dioxygène dans son état standard est nulle. Le signe négatif traduit une combustion exothermique.

### 1.4 c. Comparaison massique

Une tonne représente $10^6/16=62\,500$ mol de méthane. Elle libère environ $50{,}1$ GJ, soit $50{,}1/41{,}9\simeq1{,}20$ tep. Le méthane fournit ainsi un peu plus d’énergie par unité de masse que le pétrole, avec le même ordre de grandeur.

## 2. Exploitation des documents

> Écrire les deux quantités de matière au même état de température et de pression. La première vient du volume total de gaz, la seconde de l’énergie produite par le méthane.

### 2.1 a. Volume molaire

Avec $P=10^5$ Pa et $T=298$ K, $V_m=RT/P=2{,}48\times10^{-2}$ m³ par mole, soit 24,8 litres par mole.

### 2.1 b. Fraction de méthane

Le document 2 donne $E=5120\times3{,}6\times10^9=1{,}8432\times10^{13}$ J par an. Il faut donc $n_{\rm CH_4}=E/(802{,}3\times10^3)\simeq2{,}30\times10^7$ mol. Le volume de méthane aux conditions du mélange vaut environ $5{,}69\times10^5$ m³. Sa fraction volumique est $5{,}69/9{,}23\simeq0{,}617$.

### 2.1 c. Confrontation

La fraction déduite des énergies est d’environ 62 % en volume. Elle appartient à l’intervalle de 50 à 70 % du document 3.

### 2.2 a. Réduction décimale

L’équation du premier ordre a pour solution $N(t)=N_0e^{-k_Tt}$. En posant $N(D_T)=N_0/10$, on obtient $D_T=\ln(10)/k_T$.

### 2.2 b. Lecture des pentes

$\log_{10}N(t)=\log_{10}N_0-t/D_T$. Sur les droites du document 5, une baisse d’une unité prend environ 17 à 18 s à 62 °C et 2,4 à 2,5 s à 69 °C. Ainsi $\log_{10}(D_T/\mathrm{s})$ vaut respectivement environ 1,24 et 0,39. Ces valeurs sont du même ordre que les mesures compilées dans le document 6, avec une dispersion importante.

> La pente de la droite est $-1/D_T$. Deux points éloignés de la droite ajustée donnent une lecture plus précise que deux points expérimentaux voisins.

### 2.2 c. Critère de pasteurisation du sujet

Un facteur 100 correspond à deux réductions décimales. Dans le modèle, $2D_T\leq20$ s impose $\log_{10}(D_T/\mathrm{s})\leq1$. Pour satisfaire le critère avec toutes les valeurs mesurées à une température donnée, on lit le **haut** de chaque groupe de points. Près de 70 °C, certaines mesures dépassent encore la limite. Le premier groupe entièrement en dessous est vers **72 °C**. Il s’agit d’une lecture du jeu de données de l’épreuve.

> Choisir le sens de référence du flux une seule fois. La surface traversée par conduction dépend de la distance à l’axe, il faut la conserver dans l’intégrale.

### 2.3 a. Flux et conductivité

$\vec j_{th}$ est la densité de flux thermique, en $\mathrm{W\,m^{-2}}$. Comme le gradient thermique est en $\mathrm{K\,m^{-1}}$, la conductivité $\lambda$ s’exprime en $\mathrm{W\,m^{-1}\,K^{-1}}$.

### 2.3 b. Conduction cylindrique

Le vecteur unitaire radial pointe vers l’extérieur alors que $\Phi$ est compté positif vers l’intérieur. Ainsi $\Phi=-2\pi r\ell j_{th}=2\pi r\ell\lambda\,dT/dr$. En régime permanent, cette puissance est indépendante de $r$. Intégrer de $R_i$ à $R_{ext}$ donne $T_{ext}-T_i=\Phi\ln(R_{ext}/R_i)/(2\pi\lambda\ell)$.

### 2.3 c. Paroi mince

Comme $\ln(R_{ext}/R_i)=\ln(1+e/R_i)\simeq e/R_i$ au premier ordre, $\mathcal R_{th}\simeq e/(2\pi R_i\ell\lambda)$.

### 2.3 d. Résistances en série

Les trois différences de température s’ajoutent, pour une même puissance traversant les interfaces et la paroi. D’où $T_2-T_1=\mathcal R\Phi$, avec
$$\mathcal R\simeq\frac{1}{2\pi R_{ext}\ell h_2}+\frac{e}{2\pi R_i\ell\lambda}+\frac{1}{2\pi R_i\ell h_1}.$$

### 2.3 e. Rayons voisins

Prendre $R_{ext}\simeq R_i$ dans la résistance externe donne $\mathcal R\simeq(1/h_1+e/\lambda+1/h_2)/(2\pi R_i\ell)$.

### 2.3 f. Coefficient par unité de longueur

$K=(1/h_1+e/\lambda+1/h_2)/(2\pi R_i)$. Avec $e=0{,}0020$ m et $R_i=0{,}010$ m, $K\simeq1{,}60\times10^{-2}\ \mathrm{K\,m\,W^{-1}}$. Le produit de $K$ par $d\Phi/dx$ a l’unité d’une température.

> Vérification immédiate des signes, le fluide chaud se refroidit et le fluide froid se réchauffe. L’addition des bilans impose que la somme des deux débits d’enthalpie se conserve.

### 2.3 g. Bilans des fluides

Posons $C_i=D_{mi}c_{pi}$. Dans une tranche de longueur $dx$, le régime permanent et l’absence de travail utile donnent pour l’eau $C_2[T_2(x+dx)-T_2(x)]=-d\Phi$. Le lait reçoit la même chaleur, donc $C_1[T_1(x+dx)-T_1(x)]=d\Phi$.

### 2.3 h. Écart de température

En soustrayant les dérivées et en utilisant $d\Phi/dx=\Delta T/K$, on obtient
$$\frac{d\Delta T}{dx}=-\frac{1}{K}\left(\frac{1}{C_1}+\frac{1}{C_2}\right)\Delta T.$$
$C_1=197{,}6$ et $C_2=1260$ W par kelvin, d’où $\Lambda=K/(1/C_1+1/C_2)\simeq2{,}73$ m et $\Delta T(x)=\Delta T_0e^{-x/\Lambda}$.

### 2.3 i. Lecture du document 8

Le lait entre vers 20 °C, l’eau vers 85 °C. Toutes deux tendent vers la température commune $(C_1\times20+C_2\times85)/(C_1+C_2)\simeq76$ °C. Après 2,7 m, l’écart initial de 65 K est ramené à environ 24 K, comme sur les courbes. L’intersection de la courbe croissante du lait avec 72 °C est vers **7 m**, avec une incertitude de quelques dixièmes de mètre.

### 2.3 j. Chaleur disponible

À la longueur retenue, l’eau sort vers 77 °C. La ramener à 85 °C demande $C_2(85-77)\simeq10$ kW. Le bilan côté lait donne aussi $C_1(72-20)\simeq10{,}3$ kW. En moyenne annuelle, la cogénération fournit $2304/8760\simeq0{,}263$ MW de chaleur, pour une puissance primaire d’environ $5120/8760=0{,}584$ MW. Le besoin estimé représente environ 4 % de la chaleur disponible en moyenne.

> Pour reconnaître le régime, convertir le débit en mètres cubes par seconde et calculer la vitesse à partir de la section. La loi de perte de charge dépend du nombre de Reynolds obtenu.

### 2.4 a. Régime de Poiseuille

La loi concerne un écoulement laminaire établi en conduite cylindrique. La transition en conduite se situe vers $Re\simeq2\,000$ à $2\,300$.

### 2.4 b. Coefficient de frottement

Substituer $D_v=\pi R^2v$ dans Poiseuille donne $\Delta P=8\eta Lv/R^2=32\eta Lv/d^2$. Comparer à $f(L/d)\rho v^2/2$ donne $f=64\eta/(\rho vd)=64/Re$. L’entier recherché est 64.

### 2.4 c. Vitesse moyenne et nombre de Reynolds

$D_v=240\times10^{-3}/60=0{,}0040$ m³/s. Donc $v=4D_v/(\pi d^2)\simeq7{,}53$ m/s et $Re=\rho vd/\eta\simeq9{,}2\times10^4$. Le régime est turbulent et la loi de Hagen-Poiseuille ne s’applique plus.

### 2.4 d. Perte de charge

Le nombre de Reynolds reste inférieur à $10^5$. La formule de Blasius donnée dans le sujet fournit $f=0{,}316/Re^{1/4}\simeq0{,}0181$ puis $\Delta P=f(L/d)\rho v^2/2\simeq4{,}1\times10^5$ Pa.

### 2.4 e. Puissance mécanique

Le travail des pressions associé au transport de $dV$ vaut $\Delta P\,dV$, d’où $\mathcal P_{m}=\Delta P D_v\simeq1{,}6$ kW.

### 2.4 f. Alimentation des pompes

Les quatre pompes prélèvent ensemble $4\mathcal P_{m}/0{,}64\simeq10{,}2$ kW. L’électricité produite en moyenne vaut $1895/8760\simeq0{,}216$ MW. Les pompes absorbent environ 5 % de cette puissance moyenne.

## 3. Discussion

### 3.1. Intérêt énergétique local

La ferme transforme annuellement 5120 MWh primaires en 1895 MWh électriques et 2304 MWh de chaleur valorisable. Le rendement électrique apparent vaut 37 %, le rendement global $(1895+2304)/5120\simeq82$ %. La chaleur récupérée trouve sur place un débouché dans la laiterie. Les pompes utilisent environ 10 kW électriques et le chauffage de l’échangeur environ 10 kW thermiques, pour des disponibilités moyennes respectives de 216 et 263 kW. Produire sur place évite une partie des pertes en ligne chiffrées en 1.3. La borne de Carnot de 35 % correspond aux températures hypothétiques de la partie 1 et ne fixe pas le rendement du moteur réel du document 2, dont les températures ne sont pas données.

> Le jury valorise ici une argumentation chiffrée. Calculer séparément les productions électrique et thermique, puis n’additionner que des énergies rapportées à la même période.

> Comparer deux situations possibles pour les mêmes effluents. Identifier où va le carbone dans chacune, puis se demander quelles données manquent pour chiffrer le bilan.

### 3.2. Bilan climatique

Le stockage des effluents peut déjà émettre du méthane. Sa collecte, puis sa combustion en dioxyde de carbone permettent de réduire les émissions directes de méthane et de remplacer une partie des combustibles employés à la laiterie. Le bénéfice dépend du scénario de référence et des fuites pendant la production, le stockage et la distribution du gaz, car le méthane atmosphérique est un puissant gaz à effet de serre. Le bilan doit aussi compter les transports d’intrants et de digestat, les consommations auxiliaires et la chaleur effectivement utilisée. Les données énergétiques du sujet, à elles seules, ne donnent pas un bilan climatique en tonnes équivalent CO₂.

## Références

[Sujet officiel](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/bcpst_ads_physique_2022.pdf) · [Rapport du jury BCPST 2022](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/rapport_a-bcpst_physique-chimie_analyse_de_documents_scientifiques_2022.pdf)
