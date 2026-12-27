---
title: "Lesson 9: Applications in Three-Dimensional Settings"
source: "https://courseware.cemc.uwaterloo.ca/46/161/assignments/1238"
course: "Measurement, Geometry, and Trigonometry"
---

# Lesson 9: Applications in Three-Dimensional Settings

## Let's Start Thinking

### From Two Dimensions to Three Dimensions

How does one determine the height of a pyramid, or the distance between two stars in the night sky?

[:material-image-outline: Figure: Kukulkan Pyramid (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT3/MT3-09/MT3-09-P1/pyramid.jpg){ .figure-link }

Source: Kukulkan Pyramid -\
ampueroleonardo/E+/Getty Images

[:material-image-outline: Figure: Milky Way (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT3/MT3-09/MT3-09-P1/milky-way.jpg){ .figure-link }

<small>Source: Milky Way - zorazhuang/E+/Getty Images</small>

These problems are three-dimensional in nature. Thus far, we have only developed trigonometric tools to deal with triangles, which are two-dimensional in nature.

However, in this lesson, we will see that we can solve problems in three-dimensional settings by imagining a framework of two-dimensional triangles and applying trigonometric tools that we are already familiar with to relate unknown side lengths and angles to known side lengths and angles within this framework

!!! abstract "Lesson goals"

    <!-- -->

    -   Define a set of adjoining triangles to relate unknown lengths and angles to known lengths and angles in a three-dimensional setting.
    -   Determine a specific unknown length or angle in a three-dimensional setting by applying trigonometric tools to a set of adjoining triangles.

### Try This

A scuba diver steps off of a boat into the water and then descends straight down to a depth of $20$ metres. The diver then swims south at a fixed depth for $30$ metres. Meanwhile, the boat drifts $40$ metres east from where the diver entered the water.

![A diagram shows a diver dropping 20 metres down into the water](../../../assets/cemc/measurement-geometry-and-trigonometry/5d0c99da-tt-scuba-diver-1.svg)![A second diagram shows the diver swimming 30 metres south along the sea floor](../../../assets/cemc/measurement-geometry-and-trigonometry/04094809-tt-scuba-diver-2.svg)![A third diagram shows the boat sailing due east for 40 metres](../../../assets/cemc/measurement-geometry-and-trigonometry/f25360f2-tt-scuba-diver-3.svg)

Determine the straight line distance from the diver back to the boat to the nearest metre.

## Right-Angled Triangles in Three-Dimensional Settings

### The Height of a Regular Tetrahedron

!!! info ""

    Recall

    A regular tetrahedron is a solid in which all four faces are equilateral triangles.

    ![A tetrahedron is shown in oblique perspective with a normal drawn from the apex to the bottom face](../../../assets/cemc/measurement-geometry-and-trigonometry/362aaaf9-slide1-tetrahedron-1.svg)

How can we determine the height of a regular tetrahedron — that is, the length of the line segment connecting one vertex to the opposite face at a right angle?

![A tetrahedron is shown in oblique perspective with a normal drawn from the apex to the bottom face](../../../assets/cemc/measurement-geometry-and-trigonometry/5338f6b4-slide1-tetrahedron-2.svg)

This problem requires us to work in three dimensions, so it may seem like we need to develop some new tools to tackle it. However, it turns out that we can solve this problem by constructing a three-dimensional framework consisting of two-dimensional right-angled triangles to relate the height of the tetrahedron to its edge lengths.

Let's try this out.

### Example 1

!!! info ""

    A regular tetrahedron has edge lengths exactly equal to $1$. Determine the height of this tetrahedron to two decimal places of precision.

#### ![A regular tetrahedron with side length 1.](../../../assets/cemc/measurement-geometry-and-trigonometry/0d4799c5-example1-tetrahedron-1.svg)

??? success "Solution"

    Let's begin by labeling three vertices of the tetrahedron with the points $A$, $B$, and $C$. Let's also label the centre of the face opposite to vertex $A$ with the point $D$, and the midpoint of $BC$ with the point $M$.

    [:material-image-outline: Figure: In the given tetrahedron, line segment AD is highlighted. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT3/MT3-09/MT3-09-P2/example1-tetrahedron-5.svg){ .figure-link }

    Our goal is to determine the length of $AD$, which represents the height of the tetrahedron.

    In $\triangle BDM$, Observe that points $D$ and $M$ are both equal distances from vertices $B$ and $C$.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/680828fe-example1-tetrahedron-6.svg)

    It follows that $\triangle BMD$ and $\triangle CMD$ are congruent. But more importantly for our purposes, $\angle BMD=90^\circ$. Also, observe that the base of the tetrahedron is an equilateral triangle with $D$ at its centre. This means that $BD$ will bisect one of its $60^\circ$ angles. And consequently, $\angle DBM$ is equal to $30^\circ$.

    ![Triangle BDM is highlighted in the tetrahedron.](../../../assets/cemc/measurement-geometry-and-trigonometry/2b5cda3e-example1-tetrahedron-7.svg)

    We also know that the length of $BM$ must be $0.5$, since it is half of an edge length.

    ![Triangle BDM is highlighted in the tetrahedron. BM has side length 0.5.](../../../assets/cemc/measurement-geometry-and-trigonometry/81d45348-example1-tetrahedron-8.svg)

    To determine $BD$, we can use the cosine ratio in $\triangle DBM$.

    $$
    \cos(\angle DBM) = \frac{BM}{BD}
    $$

    Rearranging to solve for $BD$ and substituting in the appropriate values, we can use our calculator to show that:

    $$
    \begin{align*} BD = \frac{BM}{\cos(\angle DBM)} = \frac{0.5}{\cos(30^{\circ})} \approx 0.577 \end{align*}
    $$

    Next, observe that in right-angled $\triangle ABD$, we now know side lengths $AB$ and $BD$. Thus, we can use the Pythagorean Theorem to determine the length of $AD$.

    $$
    \begin{align*} AD^2 &= AB^2 - BD^2 \\& \approx (1)^2 - (0.577)^2 \\ &\approx 0.667 \end{align*}
    $$

    Taking the positive square root, because $AD$ is a length, we have

    $$
    AD \approx 0.817
    $$

    ![Triangle BDA is highlighted within the tetrahedron. BD has approximate length 0.577](../../../assets/cemc/measurement-geometry-and-trigonometry/62001d9e-example1-tetrahedron-9.svg)

    Therefore, the height of the tetrahedron, to two decimal places of precision, is roughly $0.82$.

### Summary of Example 1

In order to solve this three-dimensional problem, we constructed a three-dimensional framework of adjoining two-dimensional right-angled triangles. This allowed us to link the quantity that we were interested in calculating back to known side lengths and angles. In each step, the outcome of one two-dimensional problem provided information to solve the next one.\
When all of the triangles involved in a three-dimensional framework like the one in this problem are right-angled, then the tools one needs to solve the problem include

<!-- -->

-   the primary trigonometric ratios: sine, cosine, and tangent,
-   the Pythagorean Theorem, and
-   other basic properties of triangles.

### Try This Revisited

!!! info ""

    A scuba diver steps off of a boat into the water and then descends straight down to a depth of $20$ metres. The diver then swims south at a fixed depth for $30$ metres. Meanwhile, the boat drifts $40$ metres east from where the diver entered the water.

    ![A diagram shows a diver dropping 20 metres down into the water](../../../assets/cemc/measurement-geometry-and-trigonometry/5d0c99da-tt-scuba-diver-1.svg)![A second diagram shows the diver swimming 30 metres south along the sea floor](../../../assets/cemc/measurement-geometry-and-trigonometry/04094809-tt-scuba-diver-2.svg)![A third diagram shows the boat sailing due east for 40 metres](../../../assets/cemc/measurement-geometry-and-trigonometry/f25360f2-tt-scuba-diver-3.svg)

    Determine the straight line distance from the diver back to the boat to the nearest metre.

??? success "Solution"

    To begin, let's label the point where the diver entered with $A$ and the final location of the boat by $B$. Let's also label the point where the diver stopped descending by $C$ and their final location after swimming south by $D$. The situation is depicted by the following sketch.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/d4670820-tt-scuba-diver-solution-1.svg)

    It will be important to keep in mind while solving this problem that the north-south, west-east, and up-down axes are all perpendicular to one another.

    Now, let's convert this into a problem involving three triangles by connecting all pairs of points.

    ![A tetrahedron ABCD is formed. Side AB is 40, AC is 20, and CD is 30.](../../../assets/cemc/measurement-geometry-and-trigonometry/7b9dd21a-tt-scuba-diver-solution-2.svg)

    Observe that we have formed four right-angled triangles:

    <!-- -->

    -   $\angle BAC = 90^{\circ}$ in $\triangle ABC$ because $AB$ lies on the surface of the water along a west-east axis and is therefore perpendicular to $AC$ which is vertical.

    ![Triangle BAC is highlighted](../../../assets/cemc/measurement-geometry-and-trigonometry/80bc9bb9-tt-scuba-diver-solution-3-BAC.svg)

    <!-- -->

    -   $\angle ACD = 90^{\circ}$in $\triangle ACD$ because $CD$ represents the diver swimming south (i.e., along a north-south axis) at constant depth which is also perpendicular to $AC$.

    ![Triangle ACD is highlighted](../../../assets/cemc/measurement-geometry-and-trigonometry/5159b841-tt-scuba-diver-solution-4-ACD.svg)

    <!-- -->

    -   $\angle BAD = 90^{\circ}$ in $\triangle ABD$ because the displacement of the diver, given by $AD$, lies in the same plane as $AC$ and $CD$ which are both perpendicular to the eastward displacement of the boat given by $AB$.

    ![Triangle ADB is highlighted](../../../assets/cemc/measurement-geometry-and-trigonometry/e09f948d-tt-scuba-diver-solution-5-BAD.svg)

    <!-- -->

    -   $\angle BCD = 90^{\circ}$ in $\triangle BCD$ because $BC$ lies in the same plane as $AB$ and $AC$ which are both perpendicular to the southward motion of the diver along $CD$.

    ![Triangle BCD is highlighted](../../../assets/cemc/measurement-geometry-and-trigonometry/ea06c9f3-tt-scuba-diver-solution-6-BCD.svg)

    Our goal is to determine the length of $BD$ which is the hypotenuse in both $\triangle ABD$ and $\triangle BCD$. In both of these triangles, we know one side length already. So, if we can determine the other side length using given information, then we can use the Pythagorean theorem to determine the length of $BD$. Let's try both approaches and compare.

    **Method 1: Use $\triangle ABD$**

    In $\triangle ABD$, we know the length of $AB$ but will also need $AD$ to determine $BD$. Notice that $AD$ is the hypotenuse in right-angled $\triangle ACD$ and we know the lengths of both legs of this triangle. By the Pythagorean theorem, it follows that

    $$
    \begin{align*} AD^2 &= AC^2 + CD^2 \\ &= 20^2 + 30^2 \\ &= 1300 \\ AD &= \sqrt{1300} \\ &= 10\sqrt{13} \end{align*}
    $$

    Returning to $\triangle ABD$, using the Pythagorean theorem again, we have

    $$
    \begin{align*} BD^2 &= AB^2 + AD^2 \\ &= 40^2 + 1300 \\ &= 2900 \\ BD &= 10\sqrt{29} \\ &\approx 53.9 \end{align*}
    $$

    **Method 2: Use $\triangle BCD$**

    In $\triangle BCD$, we know the length of $CD$ but will also need $BC$ to determine $BD$. Observe, side $BC$ is the hypotenuse in right-angled $\triangle ABC$ and we know the lengths of both legs of this triangle. By the Pythagorean theorem, it follows that

    $$
    \begin{align*} BC^2 &= AB^2 + AC^2 \\ &= 40^2 + 20^2 \\ &= 2000 \\ BC &= \sqrt{2000} \\&= 20\sqrt{5} \end{align*}
    $$

    Returning to $\triangle BCD$, using the Pythagorean theorem again, we have

    $$
    \begin{align*} BD^2 &= BC^2 + CD^2 \\ &= 2000 + 30^2 \\ &= 2900 \\ BD &= 10\sqrt{29} \\ &\approx 53.9 \end{align*}
    $$

    ![Lengths of the three hypotenuses are added to the diagram. In particular AD = 10 times square root of 13, BC = 20 times square root of 5, and BD = 10 times square root of 29.](../../../assets/cemc/measurement-geometry-and-trigonometry/c0c9a35a-tt-scuba-diver-solution-7.svg)

    We conclude that the scuba diver is roughly $10\sqrt{29}$ or $54$ metres from the boat.

    Observe that both methods worked equally well in this example. One could also imagine other constructions that would work. In general, there will be many ways of approaching problems in three-dimensional settings and, while some may involve more steps than others, all are equally valid. Discovering the fastest methods gets easier with practice.

### Check Your Understanding 1

#### Question

Standing directly across a river from the base of a waterfall, you observe that the top of the waterfall is at an angle of inclination of $30^{\circ}$. After turning exactly $90^{\circ}$ and walking $24$ metres along the bank of the river, you observe that the angle between your line of sight to the bottom of the waterfall and the point where your first observation was made is $46^{\circ}$. Determine the height of the waterfall to the nearest metre.

??? success "Answer"

    The height of the waterfall is approximately $14$ metres.

    **Feedback**

    Let us label the point where the first observation is made by $A,$ the top of the waterfall by $B,$ the base of the waterfall by $C,$ and the point where the second observation is made by $D$ . This gives us the following picture.

    [:material-image-outline: Figure: Triangles ACD and ABC share edge AC and are at right angles to each other. AD=24; angle ADC=46 degrees, angle BAC=30 degrees, angles BCA and CAD are right angles. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT3/MT3-09/MT3-09-DTT/CYU1.png){ .figure-link }

    <small>Source: Waterfall bandian1122/iStock/Getty Images</small>

    Our goal is to determine the length of $B C$. We are given that $A D=24$, $\angle A D C=46^{\circ}$, and $\angle B A C=30^{\circ}$. Moreover, observe that $\angle D A C=90^{\circ}$ and $\angle A C B=90^{\circ} .$ This means that $\triangle A C D$ and $\triangle A B C$ are right-angled triangles.

    In $\triangle A C D,$ we can relate $A C$ to $A D$ using the tangent ratio of $\angle A D C$.

    $$
    \tan (\angle A D C)=\frac{A C}{A D} \quad \Longrightarrow\quad A C=A D \cdot \tan (\angle A D C)
    $$

    Substituting in the appropriate values, we find

    $$
    A C=24\tan \left(46^{\circ}\right)=24.853\ldots
    $$

    Now that we know $A C,$ we can perform a similar calculation in $\triangle A B C$ to determine $B C$ .

    $$
    \tan (\angle B A C)=\frac{B C}{A C} \quad \Longrightarrow\quad B C=A C \cdot \tan (\angle B A C)
    $$

    Substituting in the appropriate values, we find

    $$
    B C=(24.853 \ldots) \tan \left(30^{\circ}\right)=14.349 \ldots
    $$

    Therefore, the height of the waterfall is approximately $7$ metres.

## Oblique Triangles in Three-Dimensional Settings

### The Height of an Irregular Tetrahedron

Consider a generic tetrahedron whose faces are not equilateral triangles. And let us choose one of these faces to be the base. The height of this tetrahedron is equal to the length of the altitude that connects the base to the opposite vertex.

![An irregular tetrahedron is shown. The height of one vertex is drawn, with respect to its opposite face.](../../../assets/cemc/measurement-geometry-and-trigonometry/a697b5e9-slide1-irreg-tetrahedron-2.svg)

In general, this length can be calculated using a framework of right-angled triangles, as we did in the previous section. However, due to the lack of symmetry here, it may be advantageous to construct a framework consisting of both right-angled and oblique triangles to determine the height of this tetrahedron.

Let's look at an example where this is the case.

### Example 2

!!! info ""

    The height of tetrahedron $ABCD$ with $\triangle BCD$ as its base is given by the length of edge $AD$. Determine this length to two decimal places of precision.

#### ![BC = 1, Angle BCD = 70 degrees, Angle BDC = 80 degrees, Angle ABD = 40 degrees, Angle ADB = 90 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/23a0382e-example2-irreg-tetrahedron-1.svg)

??? success "Solution"

    In the diagram, we observe the following:

    <!-- -->

    -   In $\triangle BCD$, we have

        <!-- -->

        -   $BC = 1$
        -   $\angle BCD = 70^{\circ}$
        -   $\angle BDC = 80^{\circ}$

        ![Triangle BCD is highlighted.](../../../assets/cemc/measurement-geometry-and-trigonometry/eedf2c18-example2-irreg-tetrahedron-2.svg)

    -   In $\triangle ABD$, we have

        <!-- -->

        -   $\angle ABD = 40^{\circ}$
        -   $\angle ADB = 90^{\circ}$

        ![Triangle ADB is highlighted.](../../../assets/cemc/measurement-geometry-and-trigonometry/3069f3b8-example2-irreg-tetrahedron-3.svg)

    Our goal is to determine the length of $AD$.

    ![AD is highlighted](../../../assets/cemc/measurement-geometry-and-trigonometry/a36c105e-example2-irreg-tetrahedron-4.svg)

    To do so, we would first need to know at least one side length in $\triangle ABD$.

    Notice that the side $BD$ also happens to lie in $\triangle BCD$. And we have enough information about $\triangle BCD$ to solve it. Observe, however, that $\triangle BCD$ is an oblique triangle. So the fastest way to find $BD$ will be to use the sine law.

    Writing out the sine law to include the appropriate opposing side pairs in $\triangle BCD$ yields

    $$
    \frac{\sin(\angle BCD)}{BD} = \frac{\sin(\angle BDC)}{BC}
    $$

    Rearranging to solve for $BD$, and substituting in the appropriate values, we can use our calculator to show that

    $$
    \begin{align*} BD &= \frac{\sin(\angle BCD)}{\sin(\angle BDC)} BC \\&= \frac{\sin(70^{\circ})}{\sin(80^{\circ})}(1)\\& \approx 0.954 \end{align*}
    $$

    ![Triangle BCD is highlighted in tetrahedron ABCD](../../../assets/cemc/measurement-geometry-and-trigonometry/558e8254-example2-slide3-first-face.svg)

    Next consider right-angled $\triangle ABD$. We are given $\angle ABD$, and we have determined side length $BD$. Thus, we can use the tangent ratio to determine the length of $AD$.

    $$
    \tan(\angle ABD) = \frac{AD}{BD} \quad \implies \quad AD = BD \cdot \tan(\angle ABD)
    $$

    Substituting in the values of $BD$ and $\angle ABD$, we find

    $$
    \begin{align*} AD &\approx (0.954) \tan(40^{\circ}) \\&\approx 0.801\end{align*}
    $$

    ![Triangle ABD is highlighted in tetrahedron ABCD](../../../assets/cemc/measurement-geometry-and-trigonometry/efd48461-example2-slide4-second-face.svg)

    Therefore, the height of the tetrahedron, to two decimal places of precision, is roughly $0.80$

### Summary of Example 2

As in the previous section, we were able to solve a three-dimensional problem by constructing a framework of adjoining two-dimensional triangles to relate the quantity of interest to known side lengths and angles. The main difference here was that we made use of an oblique triangle in our construction whereas previously we had only used right-angled triangles.\
When right-angled and oblique triangles are both used in the solution to a problem in three dimensions, then the tools one needs to solve the problem may include

<!-- -->

-   the sine and cosine laws,
-   the primary trigonometric ratios: sine, cosine, and tangent,
-   the Pythagorean Theorem, and
-   other basic properties of triangles.

### Example 3

!!! info ""

    Dana and Emily see the same firework explode in the sky from two separate locations. The angle between Dana's line of sight to the explosion and the ground is $25.0^{\circ}$. The angle between Emily's line of sight to the explosion and the ground is $18.0^{\circ}$. By counting the delay between the explosion and the accompanying sound, Dana determines that it was $210$ metres away. The angle between Dana and Emily as seen from a point on the ground directly below the explosion is $135.0^{\circ}$. Determine the distance between Dana and Emily to the nearest metre.

??? success "Solution"

    We begin by labelling Dana with the point $D$, Emily with the point $E$, the firework explosion with the point $F$, and the point on the ground directly below the firework explosion with the point $G$.

    From the question, we know that

    <!-- -->

    -   $DF = 210$
    -   $\angle FDG = 25.0^{\circ}$
    -   $\angle FEG = 18.0^{\circ}$
    -   $\angle DGE = 135.0^{\circ}$

    This gives us the following picture of the situation.

    ![The problem is represented by a diagram consisting of two triangles with adjoining edges in three-dimensional space, with the given measurements indicated.](../../../assets/cemc/measurement-geometry-and-trigonometry/f234bc76-example3-intro-fireworks.svg)

    Observe that $\angle DGF$ and $\angle EGF$ are both right angles.

    <!-- -->

    -   $\angle DGF = 90^{\circ}$
    -   $\angle EGF = 90^{\circ}$

    Our goal is to determine the length $DE$.

    **Step 1: Determine $DG$ and $FG$ using $\triangle DFG$**

    Since $\triangle DFG$ is right-angled, we can use trigonometric ratios to determine the two unknown side lengths.

    In particular, the sine ratio gives us

    $$
    \sin(\angle FDG) = \dfrac{FG}{DF}
    $$

    Rearranging and solving, we get

    $$
    \begin{align*} FG &= DF \cdot \sin(\angle FDG) \\ &= 210 \cdot \sin(25.0^{\circ}) \\ &\approx 88.75 \end{align*}
    $$

    The cosine ratio gives us

    $$
    \cos(\angle FDG) = \dfrac{DG}{DF}
    $$

    Rearranging and solving, we get

    $$
    \begin{align*} DG &= DF \cdot \cos(\angle FDG) \\ &= 210 \cdot \cos(25.0^{\circ}) \\ &\approx 190.3 \end{align*}
    $$

    ![Triangle DGF represents the view of the firework from vantage point D. Angle D=25.0 degrees, DG is approximately 190.3, and GF is approximately 88.75](../../../assets/cemc/measurement-geometry-and-trigonometry/d2ac57d4-example3-step1-fireworks.svg)

    **Step 2: Determine $EG$ using $\triangle EFG$**

    In right-angled $\triangle EFG$, we now know the length of the side $FG$ which is opposite to angle $\angle FEG$. Thus, we can use the tangent ratio to solve for the adjacent side $EG$.

    In particular, we have

    $$
    \tan(\angle FEG) = \dfrac{FG}{EG}
    $$

    Rearranging and solving, we get

    $$
    \begin{align*} EG &= \frac{FG}{\tan(\angle FEG)} \\ &\approx \frac{88.75}{\tan(18.0^{\circ})} \\ &\approx 273.1 \end{align*}
    $$

    ![Triangle EGF represents the view of the firework from vantage point E. Angle E = 18.0 degrees. EG is approximately 273.1, and GF is approximately 88.75](../../../assets/cemc/measurement-geometry-and-trigonometry/6d640e23-example3-step2-fireworks.svg)

    **Step 3: Determine $DE$ in $\triangle DEG$**

    By connecting points $D$ and $E$, we can form obtuse $\triangle DEG$.

    ![A diagram depicts how the length of DE is calculated from the above results using the cosine rule with triangle DGE. Triangle DGE is highlighted, in which angle G=135.0 degrees, DG is approximately 190.3, and GE is approximately 273.1](../../../assets/cemc/measurement-geometry-and-trigonometry/bd711e73-example3-step3-fireworks.svg)

    In $\triangle DEG$, we know the two side lengths $DG$ and $EG$. We also know the contained angle $\angle DGE$. As such, we can use the cosine law to determine the third side length, $DE$.

    Writing out the cosine law so as to include $\angle DGE$, we have

    $$
    DE^2 = DG^2 + EG^2 - 2(DG)(EG)\cos(\angle DGE)
    $$

    Taking the positive square root and substituting in the appropriate values, we find

    $$
    \begin{align*} DE &= \sqrt{DG^2 + EG^2 - 2(DG)(EG)\cos(\angle DGE)} \\ &\approx \sqrt{(190.3)^2 + (273.1)^2 - 2(190.3)(273.1)\cos(135.0^{\circ})} \\ &\approx 429.3 \end{align*}
    $$

    Therefore, the distance between Dana and Emily is approximately $429$ metres.

### Check Your Understanding 2

#### Question

While out on a walk down a straight path, Owen stops for a rest and notices a tall communications tower off to the left side of the path some distance ahead. His line of sight with the base of the tower makes an angle of $37.5^{\circ}$ with the path ahead. After continuing down the path another 135 metres, he observes that the angle between his line of sight with the base of the tower and the path ahead has increased to $76.9^{\circ}$. At this point, he also notes that the angle between his line of sight to the top of the tower and the base of the tower is $23.8^{\circ} .$ Determine the height of the tower to the nearest metre.

??? success "Answer"

    The height of the tower is approximately $57$ metres.

    **Feedback**

    Let us denote the point on the path where Owen makes his first observation with $A,$ the point where he makes his second observation with $B,$ and a reference point farther down the path with $C$ . Let us also denote the top of the tower with $D$ and the base of the tower with $E .$ Our goal is to determine the length of $D E$.

    From the question, we know

    $$
    A B=135, \quad \angle B A E=37.5^{\circ}, \quad \angle C B E=76.9^{\circ}, \quad \angle D B E=23.8^{\circ}
    $$

    This gives us the following picture.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/de7f1767-CYU2.png)

    Observe that $\angle B E D$ is a right angle. Also, notice that $\angle A B E$ is supplementary to $\angle C B E$ .

    $$
    \begin{align*} \angle A B E &=180^{\circ}-\angle C B E \\ &=180^{\circ}-76.9^{\circ} \\ &=103.1^{\circ} \end{align*}
    $$

    **Step 1 - Determine $BE$ using $\triangle A B E$**

    Observe that $\triangle A B E$ is an obtuse triangle and that we can immediately solve for the unknown angle.

    $$
    \begin{align*} \angle A E B &=180^{\circ}-\angle B A E-\angle A B E \\ &=180^{\circ}-37.5^{\circ}-103.1^{\circ} \\ &=39.4^{\circ} \end{align*}
    $$

    Since we know the length of $A B$, we now have the length of one opposing angle-side pair in $\triangle A B E$. Using the sine law, we solve for $B E$.

    $$
    \begin{align*} \frac{\sin (\angle B A E)}{B E}=\frac{\sin (\angle A E B)}{A B} \quad \implies\quad B E &=\frac{\sin (\angle B A E)}{\sin (\angle A E B)} \cdot A B \\ &=\frac{\sin \left(37.5^{\circ}\right)}{\sin \left(39.4^{\circ}\right)} \cdot 135 \\ &=129.476 \ldots \end{align*}
    $$

    **Step 2 - Determine $DE$ using $\triangle B ED$**

    In $\triangle B E D$, we use the tangent ratio to determine the length of $D E .$

    $$
    \begin{align*} \tan (\angle D B E)=\frac{D E}{B E} \quad\implies\quad D E&=B E \cdot \tan (\angle D B E) \\ &=(129.476 \ldots) \tan \left(23.8^{\circ}\right) \\ &=57.106 \ldots \end{align*}
    $$

    Therefore, the height of the tower is approximately $57$ metres.

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, we learned the following:

    <!-- -->

    -   A set of adjoining two-dimensional triangles can be constructed in a three-dimensional setting in order to determine unknown side lengths and angles.

    -   Problems in three-dimensional settings are solved using the same tools used in two-dimensional settings. In particular,

        <!-- -->

        -   the primary trigonometric ratios and the Pythagorean Theorem when using right-angled triangles, and
        -   the sine and cosine laws when also using oblique triangles.

### Take It With You

In this lesson, we showed that the height of a regular tetrahedron with edge lengths of exactly $1$ is roughly equal to $0.82$. Our solution involved using a calculator to compute $\cos(30^{\circ})$.

<!-- -->

1.  Prove the following identity:

    $$
    \cos(30^{\circ}) = \frac{\sqrt{3}}{2}
    $$

    (Hint: Draw an equilateral triangle with sides of length $2$ and divide it in half using an altitude.)

2.  Show that the height of a regular tetrahedron with edge lengths of $1$ is exactly equal to $\dfrac{\sqrt{6}}{3}$.

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Right-Angled Triangles in Three-Dimensional Settings.

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Oblique Triangles in Three-Dimensional Settings.

## Exercises

1.  Determine the length of $DG$ to the nearest whole number.

    ![Triangle DEF shares side DF with triangle DGF. Angle DEF is 35 degrees, EF = 15, angle DFE and DFG = 90 degrees, and angle FGD = 45 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/8a8361ee-Q1.svg)

2.  Determine the length of $AB$ to the nearest whole number.

    ![Triangle ABC shares side BC with triangle BCD. Angle BAC is 27 degrees, angle ACB = 90 degrees, angle CDB = 70 degrees, and CD and DB = 15.](../../../assets/cemc/measurement-geometry-and-trigonometry/391708e4-Q2.svg)

3.  Rectangular prism $ABCDEFGH$ has length $10$ cm, width $8$ cm, and height $5$ cm. Determine the angle between the body diagonal $AG$ and the base to the nearest degree.

    ![The face ABCD is the top of the prism and EFGH is the base of the pyramid.](../../../assets/cemc/measurement-geometry-and-trigonometry/26e1cea3-Q3.svg)

4.  A hot air balloon sits at a point $A$ above the ground. A triangle, $\triangle BCD$ is formed on the ground with point $C$ directly below the hot air balloon. Determine the height of the balloon to the nearest metre given the measurements in the diagram.

    [:material-image-outline: Figure: Angle ADC = 64 degrees, angle ACD = 90 degrees, angle ACB = 90 degrees, angle CBD = 50 degrees, angle BDC = 56 degrees, and length BD = 200 m. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT3/MT3-09/MT3-09-EAS/Q4.svg){ .figure-link }

    <small>Source: Hot Air Balloon - Amin Yusifov/iStock/Getty Images</small>

5.  A surveyor makes careful measurements and constructs a diagram to determine the height, $h$, of a mountain. Determine this height using the given measurements to the nearest metre.

    [:material-image-outline: Figure: A right triangle starts at a point with angle 15.217 degrees has opposite side with length h. The adjacent side is shared with a second triangle. From the point, a side length of 4350 m is drawn at an angle of 72.418 degrees to the adjacent side of the right triangle. The angle opposite the adjacent side of the right triangle is 63.283 degrees. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT3/MT3-09/MT3-09-EAS/Q5.svg){ .figure-link }

    <small>Source: Mountain - Vect0r0vich/iStock/Getty Images</small>

6.  A regular octahedron $ABCDEF$ has eight equilateral triangle faces, each with edge lengths of $24$ cm.

    ![The shape is drawn so that the top point of the octaheadron is A and the bottom point is F.](../../../assets/cemc/measurement-geometry-and-trigonometry/75c8943f-Q6-1.svg)

    Determine the volume of this octahedron.

    (You may find it useful to recall that the volume of a right square-based pyramid is given by $V = \frac{1}{3}a^2 h$ where $a$ is the length of one edge of the square base and $h$ is the height.)

7.  Determine $\angle BAC$ in tetrahedron $ABCD$ to the nearest degree.

    ![Angles ADB and ADC = 90 degrees and angle BDC = 95 degrees. BD = 18, AD = 15, and DC = 14.](../../../assets/cemc/measurement-geometry-and-trigonometry/b7818ab4-Q7.svg)

8.  Two cars leave an intersection at the same time, each on a different straight road. The angle between the two roads is $12^{\circ}$. One car travels at $90$ km/h and the other car travels at $120$ km/h. After $20$ minutes, a police helicopter hovering $1.0$ km above a line on the ground connecting the two cars, notes the angle of depression to the slower car is $14^{\circ}$. What is the horizontal distance (i.e., distance along the ground) from the helicopter to the faster car? Give your answer to the nearest kilometre.

??? success "Answers"

    1.  $15$
    2.  $38$
    3.  $21^{\circ}$
    4.  $327$ m
    5.  $1513$ m
    6.  $4608\sqrt{2}$ cm<sup>3</sup>
    7.  $65^{\circ}$
    8.  $8$ km

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  In $\triangle BCD$, we use the cosine law to determine the length of $BC$.

        $$
        \begin{align*} BC &= \sqrt{{BD}^2+{CD}^2 - 2(BD)(CD)\cos(D)} \\ &= \sqrt{{15}^2+{15}^2 - 2(15)(15)\cos(70^{\circ})} \\ &\simeq 17.21 \end{align*}
        $$

        Next, in $\triangle ABC$, we use the sine ratio to determine the length of $AB$.

        $$
        \begin{align*} \sin(A) = \frac{BC}{AB} \quad \implies \quad AB &= \frac{BC}{\sin(A)} \\ &\simeq \frac{17.21}{\sin(27^{\circ})} \\ &\simeq 37.91 \end{align*}
        $$

        Therefore, $AB$ is approximately $38$ units long.

    3.  There is no solution provided for this question.

    4.  In $\triangle BCD$, we have

        $$
        \angle BCD = 180^{\circ} - \angle CBD - \angle BDC = 180^{\circ} - 50^{\circ} - 56^{\circ} = 74^{\circ}
        $$

        Using the sine law in $\triangle BCD$, we determine the length of $CD$.

        $$
        \begin{align*} \frac{\sin(\angle BCD)}{BD} = \frac{\sin(\angle CBD)}{CD} \quad \implies \quad CD &= \frac{\sin(\angle CBD)}{\sin(\angle BCD)} \cdot BD \\ &= \frac{\sin(50^{\circ})}{\sin(74^{\circ})} \cdot 200 \\ &\simeq 159.38 \end{align*}
        $$

        Finally, we use the tangent ratio to determine $AC$.

        $$
        \begin{align*} \tan(\angle ADC) = \frac{AC}{CD} \quad \implies \quad AC &= CD\cdot \tan(\angle ADC)\\ &\simeq (159.38)\tan(64^{\circ}) \\ &\simeq 326.78 \end{align*}
        $$

        Therefore, the height of the balloon is approximately $327$ metres.

    5.  There is no solution provided for this question.

    6.  Observe that the octahedron can be split into two square-based pyramids with equal volume. For example, we could separate it into right square-based pyramids $ABCDE$ and $BCDEF$.

        The square base in each of these pyramids has an edge length of $24$ cm.

        The height of each pyramid is equal to half of the distance between points $A$ and $F$ in octahedron $ABCDEF$. This length can be determined using the Pythagorean Theorem in, for example, right-angled $\triangle ABF$.

        ![](../../../assets/cemc/measurement-geometry-and-trigonometry/f7e47286-Q6-2.svg)

        $$
        AF = \sqrt{AB^2 + BF^2} = \sqrt{24^2 + 24^2} = 24\sqrt{2}
        $$

        Thus, each pyramid has a height of $12\sqrt{2}$ cm.

        Using the formula for the volume of a right square-based pyramid and multiplying by two since the octahedron has twice the volume of one of these pyramids, we find

        $$
        V =2 \cdot \frac{1}{3} a^2 h = \frac{2}{3} (24)^2 (12\sqrt{2}) = 4608 \sqrt{2}
        $$

        Therefore, the octahedron has a volume of $4608\sqrt{2}$ centimetres cubed.

    7.  There is no solution provided for this question.

    8.  Let us denote the location of the intersection by $I$, the slower car by $S$, and the faster car by $F$. After the cars have been travelling for $20$ minutes, the slower car will have covered a distance of $30$ km and the faster car will have covered a distance of $40$ km creating a triangle, $\triangle FIS$, with the following properties.

        $$
        IS = 30, \quad IF = 40, \quad \angle FIS = 12^{\circ}
        $$

        Furthermore, denote the location of the police helicopter by $H$ and a point on the ground below the helicopter by $G$. Note, we infer from the question that $G$ lies on the line segment $FS$. Also, we are given that $GH = 1.0$ and the angle between $HS$ and the horizontal (i.e., the angle of depression) is $14^{\circ}$.

        Using the information above, we create the following sketch of the situation.

        ![HSG = 14 degrees and SGH = 90 degrees. SIF = 12 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/3c13bebb-Q8.svg)

        In $\triangle FIS$, we can use the cosine law to determine the length of $FS$.

        ![](../../../assets/cemc/measurement-geometry-and-trigonometry/a29e1728-Q8b-1.svg)

        $$
        \begin{align*} FS &= \sqrt{{IS}^2 + {IF}^2 - 2(IS)(IF)\cos(I)} \\ &= \sqrt{(30)^2 + (40)^2 - 2(30)(40)\cos(12^{\circ})} \\ &\simeq 12.4 \end{align*}
        $$

        Also, in $\triangle GHS$, we can use the tangent ratio to determine the length of $GS$.

        ![](../../../assets/cemc/measurement-geometry-and-trigonometry/48e015c4-Q8b-2.svg)

        $$
        \begin{align*} \tan(\angle GSH) = \frac{GH}{GS} \quad \implies \quad GS &= \frac{GH}{\tan(\angle GSH)}\\ &\simeq \frac{1.0}{\tan(14^{\circ})} \\ &\simeq 4.0 \end{align*}
        $$

        The horizontal distance between the helicopter and the faster car is given by the length of $FG$, which is equal to the difference between $FS$ and $GS$.

        $$
        FG = FS - GS \simeq 12.4 - 4.0 = 8.4
        $$

        Therefore, the horizontal distance between the helicopter and faster car is roughly equal to $8$ kilometres.
