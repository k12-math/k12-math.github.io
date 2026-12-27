---
title: "Lesson 3: Tangent Ratio"
source: "https://courseware.cemc.uwaterloo.ca/46/161/assignments/1243"
course: "Measurement, Geometry, and Trigonometry"
---

# Lesson 3: Tangent Ratio

## Let's Start Thinking

### Introduction

The ancient Romans used aqueducts to transport water over great distances. In order for this to work, the aqueducts had to maintain a very shallow but uniform slope.

Similar problems are faced by builders and engineers today. For example, most trains cannot handle inclines of more than a few degrees.

**Aqueduct**

[:material-image-outline: Figure: Aqueduct. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT3/MT3-03/MT3-03-P1/aqueduct.jpg){ .figure-link }

<small>Source: Aqueduct - Bertl123/iStock/Getty Images</small>

**Passenger Train**

**[:material-image-outline: Figure: Passenger train in the mountains. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT3/MT3-03/MT3-03-P1/passenger-train.jpg){ .figure-link }**

<small>Source: Passenger Train - Leonid Andronov/iStock/Getty Images</small>

It is critical, then, that we develop a powerful set of tools for tackling these sorts of problems. In this lesson, we define a new quantity, called the tangent ratio, which will aid in solving problems involving triangles. More generally though, it will help us when working with triangles in any context.

!!! abstract "Lesson goals"

    <!-- -->

    -   Compute the tangent ratio for an acute angle in a right-angled triangle given the side lengths.
    -   Use the tangent ratio to solve for an unknown side length in a right-angled triangle.
    -   Use the inverse tangent operation on your calculator to solve for an interior angle in a right-angled triangle.

### Try This

A hockey player shoots a puck towards an open net $5.5$ m away. The net is $1.2$ m tall. If the puck comes off of the ice, what is the maximum angle that it can make with the ice and still go in the net? (Assume that the puck travels quickly enough that we can ignore the effects of gravity.)

[:material-image-outline: Figure: Hockey player 5.5 metres from a 1.2 metre tall net. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT3/MT3-03/MT3-03-P1/hockey-example-1.svg){ .figure-link }

<small>Source: Hockey Player - aarrows/iStock/Getty Images</small>

## What is the Tangent Ratio?

### Slope and Right-Angled Triangles

Right-angle triangles are a useful tool for discussing slopes.

!!! info ""

    Recall

    $$
    \mathrm{slope} = \frac{\mathrm{rise}}{\mathrm{run}}
    $$

The angle adjacent to the run and opposite to the rise is called the slope angle.

More generally, we denote an angle of interest with a symbol. The Greek letter $\theta$ (pronounced theta) is frequently used.

Since the concepts of rise and run tend to be associated with vertical and horizontal distances respectively, it is helpful to generalize these ideas too. We do this by describing the legs of the triangle as either adjacent or opposite to the angle of interest, as illustrated in the diagram. We can abbreviate hypotenuse, opposite, and adjacent to **hyp**, **opp**, and **adj**, respectively.

![Recall that adj=run and opp=rise](../../../assets/cemc/measurement-geometry-and-trigonometry/ed556600-rise-run-4.svg)

### The Tangent Ratio

Let's now formally define the tangent ratio.

!!! info ""

    In a right-angled triangle, the tangent of an acute angle is the ratio of the opposite side length to the adjacent side length.

    $$
    \tan(\theta) = \frac{\text{opp}}{\text{adj}}
    $$

    ![Right triangle with leg opposite angle labelled opp and other leg labelled adj. Hypotenuse is labelled hyp.](../../../assets/cemc/measurement-geometry-and-trigonometry/28cc50cc-tan-ratio-def.svg)

**Common Practice**

<!-- -->

-   In equations, note that we will always write "tan" for tangent.
-   We will also often say "tan", instead of "tangent" when referring to the tangent ratio.
-   It is good practice to write brackets around the angle, to prevent confusion with respect to order of operations.

### Example 1

!!! info ""

    Determine $\tan (\theta)$ for the triangle shown using the definition $\tan (\theta) = \dfrac{\text{opp}}{\text{adj}}$.

    ![Right triangle ACB, where C is right. AB=13, BC=5, AC=12, angle A=theta.](../../../assets/cemc/measurement-geometry-and-trigonometry/08b2fe6b-ex-1-tan-1.svg)

??? success "Solution"

    With respect to the angle $\theta$

    <!-- -->

    -   the opposite side length is equal to $5$ and
    -   the adjacent side length is equal to $12$.

    Therefore, we can determine the tangent ratio, or tan of the angle $\theta$:

    $$
    \begin{align*} \tan(\theta) &= \dfrac{\text{opp}}{\text{adj}} \\ \tan (\theta )&= \frac{5}{12} \end{align*}
    $$

### Check Your Understanding 1

#### Question

Construct a right triangle with $\tan(\theta)=\dfrac{\text{opp}}{\text{adj}}=\dfrac{16}{11}$

??? success "Answer"

    ![A right triangle with angle theta indicated. The side opposite theta has length 16. The side adjacent to theta has length 11.](../../../assets/cemc/measurement-geometry-and-trigonometry/3e105263-CYU1.png)

    <small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

    **Feedback**

    One way to construct the desired triangle is to set the side length opposite of $\theta$ to $16$ and the side length adjacent to $\theta$ to $11$.

#### Interactive Version

[Tangent Ratio](https://ggbm.at/p2kvjnyb)

### Explore This 1

#### Question

Modify the lengths of the legs of the given triangle, with values between $1$ and $36$, to construct as many triangles as you can with $\tan(\theta)=\dfrac{\text{opposite}}{\text{adjacent}}=\dfrac{1}{2}$.

#### Description

We will begin by finding two triangles that fit the criteria. Consider a right triangle with both legs having length $5$. In this case $\tan(\theta)=\dfrac{\text{opposite}}{\text{adjacent}}=\dfrac{5}{5}$

![A right triangle with length of both legs equal to 5.](../../../assets/cemc/measurement-geometry-and-trigonometry/90da005d-XT1_1.png)

Observe that if we increase the length of the adjacent side to $10$, then $\tan(\theta)=\dfrac{5}{10}=\dfrac{1}{2}$.

![Right triangle with the side opposite theta having length 5, and the side adjacent to theta having length 10.](../../../assets/cemc/measurement-geometry-and-trigonometry/5d1dcb73-XT1_2.png)

Now consider increasing the length of the adjacent side to $12$. Now, $\tan(\theta)=\dfrac{5}{12}$

![Right triangle with the side opposite theta having length 5, and the side adjacent to theta having length 12.](../../../assets/cemc/measurement-geometry-and-trigonometry/97a8f149-XT1_3.png)

Observe that if we now increase the length of the opposite side to $6$, then $\tan(\theta)=\dfrac{\text{opposite}}{\text{adjacent}}=\dfrac{6}{12}=\dfrac{1}{2}$.

![Right triangle with the side opposite theta having length 6, and the side adjacent to theta having length 12.](../../../assets/cemc/measurement-geometry-and-trigonometry/283a4d7a-XT1_4.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

Continue your investigation to see how many more triangles fit the criteria.

#### Interactive Version

[Explore the Tangent Ratio in Triangles](https://ggbm.at/m26mgwnt)

### Explore This 1 Summary

In this activity, you may have noticed that a tangent ratio of $\dfrac{1}{2}$ can be achieved in multiple ways. In fact, if it weren't for the size limitation of the question, it could be achieved in infinitely many ways.

Why is this?

The tangent ratio is the rise over the run, so as long as rise and run are in a $1$ to $2$ ratio, the tangent ratio simplifies to $\dfrac{1}{2}$ regardless of the size of the triangle.

Note that $\tan (\theta )= \dfrac{\text{opp}}{\text{adj}} = \dfrac{1}{2}$ for each triangle:

![Right triangle with adjacent=2 and opposite=1.](../../../assets/cemc/measurement-geometry-and-trigonometry/cda343b3-xt1-summary-1.svg)

![Right triangle with adjacent=4 and opposite=2.](../../../assets/cemc/measurement-geometry-and-trigonometry/d384359f-xt1-summary-2.svg)

![Right triangle with adjacent=6 and opposite=3.](../../../assets/cemc/measurement-geometry-and-trigonometry/52fe6358-xt1-summary-3.svg)

You may have also observed that all of the triangles with this tangent ratio are similar to one another. One way to see why this is, is to recall that any two similar triangles will have the same shape. This means that corresponding side lengths are in the same proportions. Therefore, any scale factor difference in side lengths between two similar triangles is cancelled out when computing a ratio of two side lengths within one of those triangles.

### Example 2

Let's look at an example making use of similarity to compute a tangent ratio.

!!! info ""

    Determine $\tan(D)$ given that $\triangle ABC \sim \triangle EDF$.

    ![Right triangle ABC with AC=8 and BC=6, and C the right angle.](../../../assets/cemc/measurement-geometry-and-trigonometry/227ac125-tan-example-ABC.svg)

    ![Right triangle EDF, where F is right.](../../../assets/cemc/measurement-geometry-and-trigonometry/432359bd-tan-example-DEF.svg)

??? success "Solution"

    Given $\triangle ABC \sim \triangle EDF$, we know that $\angle B$ and $\angle D$ are corresponding, and therefore equal. Consequently, their tangent ratios will also be equal.

    From the perspective of angle $B$ in $\triangle ABC$, the opposite side length is $8$ while the adjacent side length is $6$. The ratio of these two values simplifies to $\dfrac{4}{3}$.

    $\tan(D)$

    $=\tan(B)$

    $=\dfrac{8}{6}$

    $=\dfrac{4}{3}$

    Therefore, $\tan(D) = \dfrac{4}{3}$.

### Check Your Understanding 2

#### Question

Determine the exact value of the tangent of $\theta$.

![Two right triangles ABC and ADE, with right angles at B and D respectively. Angles BAC and DAE are opposite angles, and A is the point of intersection of line segments BD and CE.](../../../assets/cemc/measurement-geometry-and-trigonometry/723b93a2-CYU2_1.png)

??? success "Answer"

    $\tan(\theta)=\dfrac{3}{10}$

    **Feedback**

    Observe,

    $$
    \begin{align*} \angle BAC=\angle DAE \tag{opposite angles}\\ \angle ABC=\angle ADE \tag{right angles} \end{align*}
    $$

    Therefore, $\triangle ABC\sim \triangle ADE$ by the angle-angle similarity rule.

    Since the two triangles are similar, the tangent ratios for corresponding angles will be the same. We can use this property to solve for the desired tangent ratio noting that $\angle ACB$ corresponds to $\angle AED$.

    $\tan(\theta) = \tan(\angle AED) = \tan(\angle ACB) = \dfrac{3}{10}$

## Applications of the Tangent Ratio

Previously, we were tasked with computing the tangent ratio given the side lengths of a triangle. In this part, we will do the reverse. That is, we will use the tangent ratio in combination with other information to determine unknown properties of a triangle.

### Example 3

!!! info ""

    For the triangle shown, $\tan (\theta) = \dfrac{7}{3}$. Determine the opposite side length with respect to $\theta$.

    ![Right triangle ABC with angle B=theta, C a right angle, and BC=15. What is AC?](../../../assets/cemc/measurement-geometry-and-trigonometry/444436f9-ex-2-triangle.svg)

??? success "Solution"

    !!! info ""

        Recall

        The tangent ratio gives us the ratio of the opposite side length to the adjacent side length.

        $\tan (\theta )= \dfrac{\text{opp}}{\text{adj}}$

    We multiply both sides of this relation by the adjacent side length to get an equation for the opposite side length in terms of the tangent ratio and the adjacent side length.

    $$
    \begin{align*} \text{opp} &= \left(\tan(\theta )\right)\left( \text{adj}\right) \\ &= \left(\frac{7}{3} \right)\left( 15\right) \\ &= 35 \end{align*}
    $$

    Therefore, the opposite side has a length of $35$.

### Check Your Understanding 3

#### Question

For the triangle shown, $\tan(\theta)=\dfrac{8}{15}$. Determine the length of the hypotenuse.

![Triangle ABC has angle ABC = 90 degrees, angle ACB is theta, AB has length 16, and the hypotenuse AC is the desired unknown.](../../../assets/cemc/measurement-geometry-and-trigonometry/e57d2257-CYU3.png)

??? success "Answer"

    Length of the hypotenuse is $34$ units.

    **Feedback**

    We are given that the opposite side length is equal to $16$. So let's begin by using the tangent ratio to solve for the length of the adjacent side.

    $$
    \text{adj}=\dfrac{\text{opp}}{\tan(\theta)}=\dfrac{16}{\frac{8}{15}}=30
    $$

    We can now use the Pythagorean Theorem to determine the length of the hypotenuse.

    $$
    \text{hyp}=\sqrt{30^2+16^2}=34
    $$

    Therefore, the length of the hypotenuse is 34 units.

### Computing the Tangent of an Angle

We have seen so far that we can use the tangent ratio to solve for unknown side lengths in a triangle. But, if we don't already know the side lengths, then where does the tangent ratio come from? After all, it is defined as the ratio of the opposite side length to the adjacent side length.

We can actually determine the tangent ratio from an angle directly. For example, we can determine the tangent of $45^{\circ}$ in the following right angled triangle without knowing the side lengths.

![Right-angle triangle ACB with right angle ACB. Theta is angle BAC. AC labelled adj and BC labelled opp. Angle A is 45 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/323c202f-computing-tan-2.svg)

That's because this triangle must be isosceles. That is, the opposite and adjacent sides have equal length. Therefore, the ratio of the opposite and adjacent side lengths, which defines the tangent of a $45^{\circ}$ angle, is equal to $1$.

![Note that angle ABC is 45 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/5a25cad7-computing-tan-3.svg)

$$
\tan( 45^{\circ}) = \frac{\mathrm{opp}}{\mathrm{adj}} =1
$$

### Using Your Calculator to Compute the Tangent Ratio

The previous argument relied on the geometrical construction involving very special angles.

What do we do when we are given an arbitrary angle? Can we always work out the tangent ratio from an angle?

Often, there are tricks to deal with other cases, but the simplest solution is to use the tan button on our calculator. On any scientific calculator there is a button labeled tan. This will compute the tangent ratio to a very high precision for any angle.

For example, using our calculator, we can quickly find out that the tangent of a $40^{\circ}$ angle is approximately $0.839$.

$\texttt{tan(40)=}$

$\texttt{0.839099631}$

![Right-angle triangle ACB with angle A=40 degrees and C is right.](../../../assets/cemc/measurement-geometry-and-trigonometry/c3fab2c4-using-calc.svg)

In other words, the ratio of the rise to the run, that is the slope, relative to a $40^{\circ}$ angle in any right-angle triangle is roughly $0.839$.

Important: Since we are working with degrees here, we need to make sure that our calculators are in degrees (DEG) mode, opposed to radians (RAD) mode or gradians (GRAD) mode. Changing modes is usually done with the DRG button.

### Check Your Understanding 4

#### Question

Use your calculator to compute $\tan(24.5^{\circ})$. Round your answer to two decimal places.

??? success "Answer"

    $\tan(24.5^{\circ})\approx 0.46$

    **Feedback**

    Using our calculator in degrees mode, we find

    $\tan(24.5^{\circ})\approx 0.455726$

    Rounding off to two decimal places gives

    $\tan(24.5^{\circ})\approx 0.46$

### Example 4

!!! info ""

    A freight train can operate on a maximum incline of $2^{\circ}$. What is the maximum height that it can climb vertically over a $10$ km distance?

??? success "Solution"

    The train starts at $A$ and begins travelling towards $B$ at an incline of $2^{\circ}$.

    [:material-image-outline: Figure: Right triangle ACB with angle A=2 degrees, C is right, AC=10 km, and BC=unknown. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT3/MT3-03/MT3-03-P3/train-example-1.svg){ .figure-link }

    <small>To estimate the maximum height that the train can climb, we assume that the train travels the entire ‌10 km distance at an incline of $2^{\circ}$. This forms a right-angle triangle whose opposite side length represents the height we are interested in finding.</small>

    [:material-image-outline: Figure: Right triangle ACB where AC is labelled adj and BC is labelled opp. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT3/MT3-03/MT3-03-P3/train-example-2.svg){ .figure-link }

    <small>Source: Train - ioanmasay/iStock/Getty Images</small>

    Recall the tangent ratio is equal to the ratio of the opposite and adjacent side lengths.

    Rearranging the definition of the tangent ratio, we obtain an equation for the opposite side length.

    $\tan( \theta )$

    $= \dfrac{\text{opp}}{\text{adj}}$

    $\text{opp}$

    $= \tan(\theta )\cdot \text{adj}$

    Next, we substitute in the adjacent side length of $10$ km, and use our calculator to evaluate $\tan(2^{\circ})$:

    $$
    \tan (2^{\circ} )\approx 0.035
    $$

    Now, with a quick calculation, we can determine the maximum vertical distance:

    $$
    \begin{align*} \text{opp} &= \tan( 2^{\circ}) \cdot \mathrm{adj} \\ & \approx 0.035 \cdot (10) \\ &= 0.35 \end{align*}
    $$

    Therefore, the train can climb a maximum vertical distance of $0.35$ km, or $350$ m, over a $10$ km horizontal distance.

### Check Your Understanding 5

#### Question

Carol would like to build a set of steps on a hilly section of her garden. The hill slopes at an angle of $25.3^{\circ}$ with respect to the flat ground. If each step will be $18.1$ cm high, what should the depth of each step be, to the nearest tenth? (The depth refers to the distance from the front to the back of one step.) Round answer to one decimal place.

![A side view of a step. The top (line segment AC) and front (line segment AB) of the step form the legs of a right triangle ABC. A line from the base of one step to the base of the step above it forms the hypotenuse BC.](../../../assets/cemc/measurement-geometry-and-trigonometry/50a91b2b-CYU5.png)

??? success "Answer"

    The depth of the step should be $38.3$ cm.

    **Feedback**

    We first compute the tangent ratio of the slope angle. This will give us the ratio of the step height (rise, ,or $AB$) to the step depth (run, or $AC$).

    $$
    \tan(25.3^{\circ})=0.472\ldots
    $$

    We now use the definition of the tangent ratio to solve for the step depth.

    $$
    \tan(\theta)=\dfrac{\text{opp}}{\text{adj}}\quad\implies\quad\text{adj}=\dfrac{\text{opp}}{\tan(\theta)}=\dfrac{18.1}{0.472\ldots}\approx38.3
    $$

    Therefore, each step should be $38.3$ cm deep.

## The Inverse Tangent Operation

### Finding the Angle for a Tangent Ratio

Given an angle, we now know how to convert this into a tangent ratio. How do we reverse this procedure? That is, how do we find the angle corresponding to a particular tangent ratio?

On most scientific calculators, a secondary feature programmed into the tan button is the inverse tangent operation denoted tan<sup>-1</sup>.

This operation (which is often referred to as taking the inverse tan or tan inverse) will compute the angle corresponding to a tangent ratio to a very high precision.

$$
\theta = \tan^{-1} \left( \frac{\text{opp}}{\text{adj}} \right)
$$

For example, using the inverse tangent operation on our calculator, we can quickly determine that the tan inverse of $\dfrac{2}{3}$ is approximately $33.7$. Note, we often write brackets around the argument of the inverse tangent operation to indicate the desired order of operations. That is, we first compute opposite divided by adjacent, and then take the inverse tangent of the result.

$\texttt{tan}^{-1}\texttt{(2}\div \texttt{3)=}$

$\texttt{33.69006753}$

This means that a tangent ratio, or $\dfrac{\text{rise}}{\text{run}}$, of $\dfrac{2}{3}$ corresponds to a slope angle of approximately $33.7^{\circ}$.

![Right triangle ACB with right angle ACB. AC=3, BC=2, angle A=approximately 33.7.](../../../assets/cemc/measurement-geometry-and-trigonometry/92b251f8-finding-tan-angle-dtt.svg)

![Right triangle DFE with right angle DFE. DF=6, EF=4, angle D=approximately 33.7.](../../../assets/cemc/measurement-geometry-and-trigonometry/91420e5f-finding-tan-angle-2.svg)

Important: Don't forget to ensure that your calculator is in degrees (DEG) mode.

### Check Your Understanding 6

#### Question

Determine the angle $\theta$ in degrees in the triangle shown. Round your answer to two decimal places.

![A right triangle ABC with right angle at A, and theta is angle C. Side BA is 8 units. Side AC is 9 units.](../../../assets/cemc/measurement-geometry-and-trigonometry/008dda06-CYU6.png)

??? success "Answer"

    Angle $\theta$ is $41.63^{\circ}$.

    **Feedback**

    Using the inverse tangent operation on our calculator, we can compute the desired angle as follows.

    $$
    \begin{align*} \theta&=\tan^{-1}\left(\dfrac{BA}{AC}\right)\\ &=\tan^{-1}\left(\dfrac{8}{9}\right)\\&=41.6335\ldots \end{align*}
    $$

    Therefore, the angle $\theta$ is equal to $28.07^{\circ}$ rounded off to two decimal places.

### Try This Revisited

!!! info ""

    A hockey player shoots a puck towards an open net $5.5$ m away. The net is $1.2$ m tall. If the puck comes off of the ice, what is the maximum angle that it can make with the ice and still go in the net? (Assume that the puck travels quickly enough that we can ignore the effects of gravity.)

    [:material-image-outline: Figure: Hockey player a distance of 5.5 metres from a 1.2 metre tall net. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT3/MT3-03/MT3-03-P4/hockey-example-1.svg){ .figure-link }

??? success "Solution"

    Let $\theta$ denote the maximum angle that the puck can make with the ice. This would occur if the puck enters the goal at the top of the net. The path of the puck, the ice, and the net form a right-angled triangle. In this triangle, and from the point of view of the angle theta, the height of the net represents the opposite side length. And the distance from the player to the net represents the adjacent side length.

    The ratio gives the tangent of the angle theta:

    $$
    \tan (\theta) = \frac{1.2}{5.5}
    $$

    [:material-image-outline: Figure: Right triangle with angle theta between 5.5 metre leg and hypotenuse. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT3/MT3-03/MT3-03-P4/hockey-example-3.svg){ .figure-link }

    <small>Source: Hockey Player - aarrows/iStock/Getty Images</small>

    Using the inverse tangent operation on our calculator, we can solve directly for $\theta$:

    $$
    \begin{align*} \theta &= \tan^{-1} \left(\frac{1.2}{5.5} \right)\\ &\approx 12.3^{\circ} \end{align*}
    $$

    Therefore, the maximum angle that the puck can make with the ice is roughly $12.3^{\circ}$.

### Check Your Understanding 7

#### Question

An airplane coming in for landing begins at an altitude of $2000$ m. The plane touches down a few minutes later $3200$ m away as measured at ground level. Assuming the plane follows a straight path to the runway, what angle does this path make with the runway? Round your answer to 1 decimal place.

??? success "Answer"

    The plane's path makes an angle of $32.0^{\circ}$ with the runway.

    **Feedback**

    Let $\theta$ denote the angle that the plane makes with the runway.

    ![A right triangle ABC has right angle A, ,and theta is angle C. Side BA is 2000 metres. Side AC is 3200 metres and is horizontal. An airplane is at point B directly above point A.](../../../assets/cemc/measurement-geometry-and-trigonometry/1e1627e0-CYU7.png)

    <small>Source: plane subjob/iStock/Getty Images Plus</small>

    We can use the inverse tangent operation on the ratio of the initial altitude to the horizontal distance covered to find $\theta$.

    $$
    \begin{align*} \theta&=\tan^{-1}\left(\dfrac{BA}{AC}\right)\\ &=\tan^{-1}\left(\dfrac{2000}{3200}\right)\\ &=32.005\ldots \end{align*}
    $$

    Therefore, the plane makes an angle of approximately $32.0^{\circ}$ with the horizontal.

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, we learned the following:

    <!-- -->

    -   The tangent ratio for an acute angle in a right-angled triangle is given by the ratio of the opposite and adjacent side lengths:

    $$
    \tan( \theta) = \frac{\mathrm{opp}}{\mathrm{adj}}
    $$

    <!-- -->

    -   The tangent ratio can be used to solve for unknown side lengths of a right-angled triangle.
    -   Given an angle, we can use the tangent operation (i.e., the tan button) on our calculators to find the corresponding tangent ratio.
    -   Given a tangent ratio, we can use the inverse tangent operation (i.e., the tan<sup>-1</sup> button) on our calculators to find the corresponding angle.

### Take It With You

Using your calculator, evaluate each of the following:

<!-- -->

a.  $\displaystyle \tan (0^{\circ})$
b.  $\displaystyle \tan( 90^{\circ})$

![Right triangle with angle labelled theta, opposite side from theta labelled opp, other leg labelled adj, and hypotenuse labelled hyp.](../../../assets/cemc/measurement-geometry-and-trigonometry/28cc50cc-tan-ratio-def.svg)

Using the definition of the tangent ratio, can you make sense of these values?

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* What is the Tangent Ratio?

<div class="applet" style="aspect-ratio: 820 / 470"><iframe src="https://www.geogebra.org/material/iframe/id/p2kvjnyb/width/820/height/470/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/p2kvjnyb)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/p2kvjnyb#](https://ggbm.at/p2kvjnyb)</small>

## Explore This 1

### Explore This 1

#### This review item is taken from* What is the Tangent Ratio?

<div class="applet" style="aspect-ratio: 790 / 508"><iframe src="https://www.geogebra.org/material/iframe/id/m26mgwnt/width/790/height/508/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/m26mgwnt)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/m26mgwnt#](https://ggbm.at/m26mgwnt)</small>

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* What is the Tangent Ratio?

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Applications of the Tangent Ratio.

## Check Your Understanding 4

### Check Your Understanding 4

#### This review item is taken from* Applications of the Tangent Ratio.

## Check Your Understanding 5

### Check Your Understanding 5

#### This review item is taken from* Applications of the Tangent Ratio.

## Check Your Understanding 6

### Check Your Understanding 6

#### This review item is taken from* The Inverse Tangent Operation.

## Check Your Understanding 7

### Check Your Understanding 7

#### This review item is taken from* The Inverse Tangent Operation.

## Exercises

1.  Suppose the Sun casts light that makes an angle of $40^{\circ}$ with the horizontal. Determine the length of the shadow of a $1.8$ metre tall person to one decimal place.

2.  Honghui wishes to determine the distance across a river given by $AC$. He walks $8.0$ metres from point $A$ to point $B$ and measures $\angle B = 66^{\circ}$. What is the length of $AC$ in metres to one decimal place?

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/8156189d-Q2.svg)

3.  Camryn is playing golf and her ball initially sits at point $A$ which is $150$ yards from the hole at point $B$. She hits the ball $6.0$ degrees off-target and it stops rolling at point $C$. How far is her ball from the hole to the nearest yard? Assume the golf course is flat.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/a4e2ac82-Q3.svg)

4.  A company is installing a ramp outside of their building to make it wheelchair accessible. They know that the ratio of the rise to the run should be at most $1:12$. What is the maximum angle, $\theta$, that the ramp can make with the ground to the nearest decimal place?

5.  Consider the following right-angled triangle:

    ![Triangle ABC with with right angle at A and side lengths BC is 145 mm and AC is 92 mm.](../../../assets/cemc/measurement-geometry-and-trigonometry/34e98604-Q5.svg)

    <!-- -->

    a.  Determine the missing side length to the nearest millimetre.
    b.  Determine the measure of both acute angles to the nearest degree.

6.  The two congruent red triangles in the flag of Trinidad and Tobago are separated by two white stripes and a black stripe. The height to base length ratio of the entire flag is $3:5$. Along the bottom edge of the flag, the ratio of the base length of one triangle to the sum of the base lengths of the stripes is $7:3$ as shown.

    [:material-image-outline: Figure: In a rectangular flag, one right-angled triangle sits so the right angle is in the bottom-left corner. The other triangle is an 180-degree rotation of the first, which is then shifted to the right where the white and black stripes fill the parallelogram left between the triangles. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT3/MT3-03/MT3-03-EAS/Q6.svg){ .figure-link }

    <small>Source: Trinidad and Tobago Flag - Oleg Chepurin/iStock/Getty Images</small>

    <!-- -->

    a.  Determine the tangent ratio exactly for each of the two acute angles in one of the red triangles.
    b.  Compute each of the two acute angles to the nearest degree.
    c.  Explain why it is possible to determine the angles in part (b) without knowing the actual dimensions of the flag.

The following definitions are required for questions 7 through 9.

!!! info ""

    When an object is sighted above an observer's horizontal plane, the angle between the observer's line of sight and the horizontal is called the **angle of elevation**.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/96fa970d-Defn-1.svg)

    When an object is sighted below an observer's horizontal plane, the angle between the observer's line of sight and the horizontal is called the **angle of depression**.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/5a5552bc-Defn-2.svg)

<!-- -->

7.  Two buildings are $100$ metres apart. Building 1 is shorter than Building 2. From the edge of the roof of Building 1 closest to Building 2, the angle of elevation to the top of Building 2 is $25.0^{\circ}$. From that same point, the angle of depression to the bottom of Building 2 is $30.0^{\circ}$. Determine the height of Building 2 to the nearest metre.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/9dea6c3a-Q7.svg)

8.  The Mount Royal Cross in Montréal stands at the northeastern peak of the mountain and overlook parts of the island. A tourist standing at a certain spot on the mountain notices that the angle of elevation to the base of the cross is $66.8^{\circ}$ and the angle of elevation to the top of the cross is $69.3^{\circ}$. If the horizontal distance between the tourist and the cross is $100$ metres, determine the height of the cross to the nearest metre.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/b16a841f-Q8.svg)

9.  While standing a certain distance across flat ground from the base of the CN tower, Raj notices that the angle of elevation to the top of the CN Tower is $41.3^{\circ}$. He then walks $180$ metres toward the CN Tower and notices that the angle of elevation to the top of the tower has increased to $50.9^{\circ}$. Determine the height of the CN Tower to the nearest metre.

10. The cotangent (denoted $\cot$) of an angle is defined as the reciprocal of the tangent ratio:

    $\cot(\theta) = \dfrac{1}{\tan(\theta)} = \dfrac{1}{\frac{\text{opp}}{\text{adj}}} = \dfrac{\text{adj}}{\text{opp}}$

    <!-- -->

    a.  Use a calculator to compute the tangent and cotangent ratios for $20^{\circ}$, $40^{\circ}$, $50^{\circ}$, and $70^{\circ}$ each to three decimal places. What do you notice about these values? Why do you think this happens?
    b.  In the "Take It With You" section of the lesson, you were asked to determine the tangent ratio for $0^{\circ}$ and $90^{\circ}$. Now, find the cotangent ratio for these two angles and explain your reasoning.

??? success "Answers"

    1.  $2.1$ m

    2.  $18.0$ m

    3.  $16$ yards

    4.  $4.8^{\circ}$

    5.  <!-- -->

        a.  $112$ mm
        b.  $51^{\circ}$ (adjacent to $92$ mm side) and $39^{\circ}$ (adjacent to $112$ mm side)

    6.  <!-- -->

        a.  $\dfrac{7}{6}$ and $\dfrac{6}{7}$
        b.  $49^{\circ}$ and $41^{\circ}$
        c.  Answers may vary. Please see solutions.

    7.  $104$ m

    8.  $31$ m

    9.  $553$ m

    10. <!-- -->

        a.  &nbsp;

            | $\theta$ | $\tan(\theta)$ | $\cot(\theta)$ |
            | --- | --- | --- |
            | $20^{\circ}$ | $0.364$ | $2.747$ |
            | $40^{\circ}$ | $0.839$ | $1.192$ |
            | $50^{\circ}$ | $1.192$ | $0.839$ |
            | $70^{\circ}$ | $2.747$ | $0.364$ |

        b.  $\cot(0^{\circ})$ undefined, $\cot(90^{\circ})= 0$

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  In right-angled $\triangle ABC$, the tangent ratio of the $\angle B$ gives

        $$
        \tan(B) = \frac{\text{opp}}{\text{adj}} = \frac{AC}{AB}
        $$

        Multiplying both sides by $AB$, we have

        $$
        AC = AB \cdot \tan(B)
        $$

        Substituting in the given values, we find

        $$
        AC = (8.0)\tan(66^{\circ}) \approx 17.96
        $$

        Therefore, the distance across the river is roughly $18.0$ metres.

    3.  There is no solution provided for this question.

    4.  Let's begin by sketching the situation.

        ![A ramp that is theta degrees off the ground. The horizontal distance is labelled the Run and the vertical distance is labelled the Rise.](../../../assets/cemc/measurement-geometry-and-trigonometry/56de69b0-Q4.svg)

        The maximum permissible angle will occur when the ramp is constructed with the maximum rise to run ratio of $1:12$. Using the angle $\theta$ as a reference, this is equivalent to having opposite and adjacent side lengths in the same ratio. Since the ratio of the opposite and adjacent side lengths is the definition of the tangent ratio, this would mean

        $$
        \tan(\theta) = \frac{1}{12}
        $$

        Using the inverse tangent operation on our calculator, we solve for

        $$
        \theta = \tan^{-1}\left(\frac{1}{12}\right) \approx 4.76^{\circ}
        $$

        Therefore, the maximum angle allowed would be roughly $4.8^{\circ}$.

    5.  There is no solution provided for this question.

    6.  Let's imagine a flag that has a base length of $10$ m. This means that the base length of each triangle would be $7$ m and the base length of the stripes would be $3$ m. Also, since the ratio of the height to the base length of the entire flag is $3:5$, this means that the flag would be $6$ m tall.

        [:material-image-outline: Figure (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT3/MT3-03/MT3-03-EAS/Q6S.svg){ .figure-link }

        <small>Source: Trinidad and Tobago Flag - Oleg Chepurin/iStock/Getty Images</small>

        It follows that the height to width of each red triangle would be in a ratio of $6:7$.

        <!-- -->

        a.  Using the ratio of the leg lengths, we can determine the tangent ratios for the acute angles in each red triangle. Since the two triangles are congruent, let's only consider the triangle on the bottom-left and label the vertices as shown.

            ![Triangle ABC is right angled at B. Vertex C is the top right point of the flag and vertices A and B are on the bottom of the flag.](../../../assets/cemc/measurement-geometry-and-trigonometry/c21bb7ba-Q6Sa.svg)

            $\dfrac{AB}{BC} = \dfrac{7}{6}$

            Recalling that the tangent ratio is equal to the ratio of the opposite and adjacent side lengths, we have

            <!-- -->

            -   $\tan(A) = \dfrac{BC}{AB} = \dfrac{6}{7}$ and
            -   $\tan(C) = \dfrac{AB}{BC} = \dfrac{7}{6}$.

        b.  Using the inverse tangent operation, we find

            <!-- -->

            -   $\angle A = \tan^{-1}\left( \dfrac{6}{7} \right) = 40.6^{\circ}$ and
            -   $\angle C = \tan^{-1}\left( \dfrac{7}{6} \right) = 49.4^{\circ}$.

            Therefore, the acute angles in the red triangles are approximately $41^{\circ}$ and $49^{\circ}$.

        c.  The dimensions of the flag are not needed because the ratios given in the question are sufficient to determine the ratio of the side lengths of a triangle. Once this ratio (i.e., a tangent ratio) is specified, the angles are uniquely determined regardless of the size of the triangle.

    7.  There is no solution provided for this question.

    8.  The tangent ratio computed with respect to the angle of elevation to the base of the cross can be used to determine the vertical distance between the tourist and the base of the cross.

        $$
        \begin{align*} \tan(\theta) = \frac{\text{opp}}{\text{adj}} \implies \text{opp} &= \text{adj} \cdot \tan(\theta) \\ &= (100)\tan(66.8^{\circ}) \\ &\approx 233.3 \end{align*}
        $$

        ![The height from the ground to the base of the cross is 233.3 m and the height from the ground to the top of the cross is 264.6 m.](../../../assets/cemc/measurement-geometry-and-trigonometry/569a3d79-Q8S.svg)

        Similarly, the tangent ratio computed with respect to the angle of elevation to the top of the cross can be used to determine the vertical distance between the tourist and the top of the cross.

        $$
        \text{opp} = (100) \tan(69.3^{\circ}) \approx 264.6
        $$

        The height of the cross is given by the difference between these two values.

        $$
        \text{height} \approx 264.6 - 233.3 = 31.3
        $$

        Therefore, the cross is roughly $31$ metres tall.

    9.  There is no solution provided for this question.

    10. <!-- -->

        a.  &nbsp;

            | $\theta$ | $\tan(\theta)$ | $\cot(\theta)$ |
            | --- | --- | --- |
            | $20^{\circ}$ | $0.364$ | $2.747$ |
            | $40^{\circ}$ | $0.839$ | $1.192$ |
            | $50^{\circ}$ | $1.192$ | $0.839$ |
            | $70^{\circ}$ | $2.747$ | $0.364$ |

            Observe that the tangent ratio values are the same as the cotangent ratio values but in reverse order. This happens because the cotangent ratio is equal to the ratio of the adjacent side length to the opposite side length but when we swap our perspective from one acute angle in a right-angled triangle to the complementary acute angle, the sides that we call opposite and adjacent are swapped. We can summarize this statement with the following identity:

            $$
            \tan(\theta) = \cot(90^{\circ} - \theta)
            $$

            This is precisely what we observe in the table above because these angles were chosen carefully. In particular, we have two pairs of complementary angles. The first pair being $20^{\circ}$ and $70^{\circ}$ and the second pair being $40^{\circ}$ and $50^{\circ}$.

            For a concrete example, consider a right-angled triangle with acute angles of $20^{\circ}$ and $70^{\circ}$.

            ![](../../../assets/cemc/measurement-geometry-and-trigonometry/2f40cef6-Q10a-1.svg)

            ![](../../../assets/cemc/measurement-geometry-and-trigonometry/a8a87b6d-Q10a-2.svg)

            Observe that the value of the ratio of the opposite and adjacent side lengths from the perspective of the $20^{\circ}$ angle (first triangle) would give the same value as the ratio of the adjacent and opposite side lengths from the perspective of the $70^{\circ}$ angle. In other words, $\tan(20^{\circ}) = \cot(70^{\circ})$.

        b.  The cotangent ratio is equal to the ratio of the adjacent side length to the opposite side length.

            $$
            \cot(\theta) = \frac{\text{adj}}{\text{opp}}
            $$

            Consider an arbitrary acute right-angled triangle with slope angle $\theta$. If we imagine making the angle $\theta$ smaller and smaller, then as $\theta$ approaches zero, the opposite side length will go to zero and the adjacent side length will be non-zero (and will coincide with the hypotenuse).

            ![](../../../assets/cemc/measurement-geometry-and-trigonometry/3085a5b6-Q10b1.svg)

            Since the opposite side length appears in the denominator in the cotangent ratio, the cotangent ratio of $0^{\circ}$ will be undefined as it involves division by zero.

            Now, let us imagine increasing the angle $\theta$ until it approaches $90^{\circ}$, the adjacent side length now goes to zero while the opposite side length will be non-zero (and will coincide with the hypotenuse).

            ![](../../../assets/cemc/measurement-geometry-and-trigonometry/05691607-Q10b2.svg)

            Since the adjacent side length appears in the numerator in the cotangent ratio, the contangent ratio of $90^{\circ}$ will be zero.

            In summary, we have found that $\cot(0^{\circ})$ will be undefined and $\cot(90^{\circ}) = 0$.
