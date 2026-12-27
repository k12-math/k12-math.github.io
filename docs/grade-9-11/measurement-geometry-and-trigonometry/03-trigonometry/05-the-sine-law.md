---
title: "Lesson 5: The Sine Law"
source: "https://courseware.cemc.uwaterloo.ca/46/161/assignments/1240"
course: "Measurement, Geometry, and Trigonometry"
---

# Lesson 5: The Sine Law

## Let's Start Thinking

Whether it's in the design of a communications tower or the algorithm which triangulates your position using an array of satellites orbiting the Earth, triangles of every size and shape play an important role in our society.

[:material-image-outline: Figure: Looking up at a communications tower from the base. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT3/MT3-05/MT3-05-P1/communications-tower.jpg){ .figure-link }

<small>Source: Communications Tower - shaunl/E+/Getty Images</small>

<small>[:material-image-outline: Figure: GPS satellite over Earth. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT3/MT3-05/MT3-05-P1/GPS-satellite.jpg){ .figure-link }</small>

<small>Source: GPS Satellite - BlackJack3D/E+/Getty Images</small>

We can study an arbitrary acute triangle by first splitting it into two right-angled triangles. But this adds an extra layer of complexity that we can often avoid.

In this lesson, we will introduce the sine law and see how and under what conditions it can be used to determine unknown properties of an acute triangle

!!! abstract "Lesson goals"

    <!-- -->

    -   State and prove the sine law.
    -   Use the sine law to compute one unknown side length or angle in an acute triangle.
    -   Use the sine law to determine all side lengths and angles in an acute triangle.

### Try This

Determine the length of side $BC$ in $\triangle ABC$ to one decimal place of precision.

![Triangle ABC. AB = 14.4. Angle A = 57.1 degrees, and angle C=71.2 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/31876e48-try-this-triangle-1.svg)

## The Sine Law

### Labelling Acute Triangles

Recall: For a right-angled triangle, we could label all three sides relative to one of the acute angles as either adjacent (adj), opposite (opp), or hypotenuse (hyp).

![Right angle triangle with sides labelled hyp, opp, and adj.](../../../assets/cemc/measurement-geometry-and-trigonometry/c5344d06-right-angle-triangle.svg)

Consider the following acute triangle, $\triangle ABC$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/4245032a-labelling-acute-angles-1.svg)

The terminology for right-angled triangles doesn't work here, because an acute triangle does not have a hypotenuse. And so there is no obvious way to distinguish the two sides adjacent to any angle.

Instead, we will sometimes adopt the convention of labeling side lengths by using the lower case form of the vertex they are opposite to in the triangle.

![Triangle ABC with side AB = c, side BC = a, and side AC=b.](../../../assets/cemc/measurement-geometry-and-trigonometry/e84b2dbb-labelling-acute-angles-2.svg)

For example, we would label the side $BC$ by a lower case $a$, because it is opposite to the vertex $A$. Often, if there is no possibility of ambiguity, we will also refer to angles using the vertex. For example, if we write $\angle A$, then we mean $\angle BAC$.

![Side BC and vertex A are highlighted.](../../../assets/cemc/measurement-geometry-and-trigonometry/b36b876a-labelling-acute-angles-4.svg)

Moreover, when an angle specified by a vertex label is the argument of a trigonometric operation, we further omit the angle symbol. For example, $\sin(A)=\sin(\angle A)=\sin(\angle BAC)$.

It is important to keep in mind that trigonometric ratios don't fundamentally change just because we are working with acute triangles here instead of right-angled triangles. We can still use our calculator, or construct a right angle triangle with the angle at one vertex to find the value of a trigonometric ratio.

### Explore This 1

#### Description

In acute triangles, what is the relationship between $\dfrac{\sin A}{a}$, $\dfrac{\sin B}{b}$ and $\dfrac{\sin C}{c}$?

**Case 1**

To begin, consider the following acute triangle, $\triangle ABC$:

<!-- -->

-   $\angle A=72.5^{\circ}$
-   $\angle B=23.4^{\circ}$
-   $\angle C=84.1^{\circ}$
-   $a=21.6$
-   $b=9$
-   $c=22.5$

![](../../../assets/cemc/measurement-geometry-and-trigonometry/a5914c4d-XT1_1.png)

Calculate the ratios $\dfrac{\sin A}{a}$, $\dfrac{\sin B}{b}$ and $\dfrac{\sin C}{c}$:

<!-- -->

-   $\dfrac{\sin A}{a}\approx\dfrac{\sin 72.5^{\circ}}{21.6}\approx\dfrac{0.954}{21.6}\approx0.0441$
-   $\dfrac{\sin B}{b}\approx\dfrac{\sin 23.4^{\circ}}{9}\approx\dfrac{0.397}{9}\approx0.0441$
-   $\dfrac{\sin C}{c}\approx\dfrac{\sin 84.1^{\circ}}{22.5}\approx\dfrac{0.995}{22.5}\approx0.0441$

**Case 2**

Consider the following acute triangle, $\triangle ABC$:

<!-- -->

-   $\angle A=48.5^{\circ}$
-   $\angle B=45.9^{\circ}$
-   $\angle C=85.6^{\circ}$
-   $a=9.39$
-   $b=9$
-   $c=12.5$

![](../../../assets/cemc/measurement-geometry-and-trigonometry/a54faef5-XT1_2.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

Calculate the ratios $\dfrac{\sin A}{a}$, $\dfrac{\sin B}{b}$ and $\dfrac{\sin C}{c}$:

<!-- -->

-   $\dfrac{\sin A}{a}\approx\dfrac{\sin 48.5^{\circ}}{9.39}\approx\dfrac{0.749}{9.39}\approx0.0798$
-   $\dfrac{\sin B}{b}\approx\dfrac{\sin 45.9^{\circ}}{9}\approx\dfrac{0.718}{9}\approx0.0798$
-   $\dfrac{\sin C}{c}\approx\dfrac{\sin 85.6^{\circ}}{12.5}\approx\dfrac{0.997}{12.5}\approx0.0798$

**Reflection and Further Exploration**

What do you notice about the ratios $\dfrac{\sin A}{a}$, $\dfrac{\sin B}{b}$ and $\dfrac{\sin C}{c}$ for these two acute triangles?

Continue your exploration: find or draw some other acute triangles, then measure the side lengths and angles, and compute the same ratios as above.

#### Interactive Version

[Sine Law](https://ggbm.at/jgvhhbud)

### Explore This 1 Summary

![Triangle ABC. Angle A=61.2, angle B=85.4, and angle C=33.4. a=7.1, b=8.1, c=4.5.](../../../assets/cemc/measurement-geometry-and-trigonometry/2a96ec4c-xt-1-summary.svg)

<!-- -->

-   $\dfrac{\sin(A)}{a} \approx \dfrac{\sin(61.2^{\circ})}{7.1} \approx \dfrac{0.876}{7.1} \approx {0.12}$
-   $\dfrac{\sin(B)}{b} \approx \dfrac{\sin(85.4^{\circ})}{8.1} \approx \dfrac{0.997}{8.1} \approx {0.12}$
-   $\dfrac{\sin(C)}{c} \approx \dfrac{\sin(33.4^{\circ})}{4.5} \approx \dfrac{0.550}{4.5} \approx {0.12}$

In this activity, you should have observed the following.

<!-- -->

-   The ratios of the sines of the interior angles to the opposite side lengths can vary as the vertices of the triangle are moved around, and the shape and size of the triangle varies.

-   However, regardless of the shape and size of the triangle, the three ratios are always equal to one another.

    $$
    \frac{\sin(A)}{a} =\frac{\sin(B)}{b} =\frac{\sin(C)}{c}
    $$

    This second observation is known as the **sine law**.

### The Sine Law

Let's give a more formal statement of this result:

!!! info ""

    Sine Law

    Let $a$, $b$, and $c$ be the lengths of the sides of an acute triangle opposite to vertices $A$, $B$, and $C$ respectively. The sine law states that

    $$
    \frac{\sin(A)}{a} =\frac{\sin(B)}{b} =\frac{\sin(C)}{c}
    $$

    ![Triangle ABC. Side AB = c, side BC = a, and side AC=b.](../../../assets/cemc/measurement-geometry-and-trigonometry/307e2da1-sine-law.svg)

You may sometimes see the sine law referred to as the law of sines.

The sine law can also be written equivalently using the reciprocal of each term:

$$
\frac{a}{\sin(A)} =\frac{b}{\sin(B)} =\frac{c}{\sin(C)}
$$

In this form, each term is given as the ratio of a side length to the sine of an angle rather than the sine of an angle to a side length. The two forms are equivalent.

### Proof of the Sine Law

Let's prove the sine law. Consider an arbitrary acute triangle $\triangle ABC$. Let side $AB$ be the base. The height of $\triangle ABC$, which we'll denote $h$, is given by the length of the altitude from vertex $C$ to side $AB$. Observe that this altitude meets the side $AB$ at a right angle, effectively forming a right angle triangle on either side of it.

![Triangle ABC. Height h from angle C to AB forming a right angle. h effectively divides triangle ABC into two right triangles.](../../../assets/cemc/measurement-geometry-and-trigonometry/27848c73-proof-sine-law-2.svg)

Let's use these right angled triangles and the sine ratio to get an expression for the length of this altitude $h$. Recall that the sine ratio in a right-angled triangle is equal to the opposite over the hypotenuse side length.

$$
\sin(A) = \dfrac{\mathrm{opp}}{\mathrm{hyp}}
$$

So using the right-angled triangle with hypotenuse length $b$, the sine of the angle at vertex $A$ will be equal to the height of $\triangle ABC$ divided by $b$, or equivalently, $h=b \cdot\sin(A)$.

$$
\sin(A) = \dfrac{\mathrm{opp}}{\mathrm{hyp}}= \dfrac{h}{b}\quad \implies \quad h = b \cdot \sin(A)
$$

![Right triangle with AC as the hypotenuse and h as the height.](../../../assets/cemc/measurement-geometry-and-trigonometry/222dd677-proof-sine-law-3.svg)

On the other hand, if we use the right-angled triangle with hypotenuse length $a$, then the sine of the angle at vertex $B$ will be equal to the height of $\triangle ABC$ divided by $a$, or $h=a \cdot\sin(B)$.

$$
\sin(B) = \dfrac{\mathrm{opp}}{\mathrm{hyp}}= \dfrac{h}{a}\quad \implies \quad h = a \cdot \sin(B)
$$

![Right triangle with BC as the hypotenuse and h as the height.](../../../assets/cemc/measurement-geometry-and-trigonometry/37089d21-proof-sine-law-4.svg)

We have two different expressions for the height of $\triangle ABC$. These expressions must therefore be equal. Dividing both sides by $a\cdot b$ gives $\dfrac{\sin(A)}{a}=\dfrac{\sin(B)}{b}$:

$$
b \cdot \sin(A)=a \cdot \sin(B)\quad \implies \quad \dfrac{\sin (A)}{a}= \dfrac{\sin (B)}{b}
$$

This is two thirds of the sine law.

We can get the rest of the sine law by repeating the previous argument but this time treating side $BC$ as the base and constructing an altitude from $BC$ to vertex $A$ to define the height of $\triangle ABC$.

![Triangle ABC, as before. In this case, height h is from angle A to BC forming a right angle.h effectively divides triangle ABC into two right triangles.](../../../assets/cemc/measurement-geometry-and-trigonometry/20b0db13-proof-sine-law-5.svg)

In this case, the height can be shown to be equal to $b\cdot\sin(C)$, or $c\cdot\sin(B)$. In turn:

$$
b \cdot \sin(C) = c \cdot \sin(B)\quad \implies \quad \dfrac{\sin(B)}{b} = \dfrac{\sin(C)}{c}
$$

Combining this with our previous result, we get the full sine law:

$$
\frac{\sin(A)}{a} = \frac{\sin(B)}{b} = \frac{\sin(C)}{c}
$$

### Try This Revisited

!!! info ""

    Determine the length of side $BC$ in $\triangle ABC$ to one decimal place of precision.

![Triangle ABC. AB = 14.4. Angle A = 57.1 degrees, and angle C=71.2 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/31876e48-try-this-triangle-1.svg)

??? success "Solution"

    Let us begin by labeling the side lengths using our convention of taking the lower case form of the opposite vertex. So we label $BC$ by a lowercase $a$, $AC$ with a lowercase $b$, and $AB$ by a lowercase $c$.

    ![Side AB is labelled c.](../../../assets/cemc/measurement-geometry-and-trigonometry/c2a73165-try-this-triangle-4.svg)

    Our goal is to determine the length $a$, given that $\angle A=57.1^{\circ}$, $c=14.4$, and $\angle C=71.2^{\circ}$.

    ![Angle C=71.2 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/867de8f7-try-this-triangle-8.svg)

    To do this, we will use the sine law. In particular, since the problem involved side lengths $a$ and $c$ and angles $\angle A$ and $\angle C$, we will use the part of the sine law which relates these quantities.

    By the sine law, we have the following:

    $\dfrac{\sin(A)}{a}$

    $= \dfrac{\sin(C)}{c}$

    $c \cdot \sin(A)$

    $= a \cdot \sin(C)$

    $a$

    $= \dfrac{\sin(A)}{\sin(C)} \cdot c$

    $= \dfrac{\sin(57.1^{\circ})}{\sin(71.2^{\circ})} \cdot 14.4$

    $\approx 12.8$

    Therefore, side $BC$ is approximately $12.8$ units in length.

### Check Your Understanding 1

#### Question

Determine the value of $b$ in $\triangle A B C$. Round answer to one decimal place of precision.

![Triangle ABC. Angle A=37 degrees. Angle B=59 degrees. a=42.6. b is the desired unknown.](../../../assets/cemc/measurement-geometry-and-trigonometry/36cbb85e-CYU1.png)

??? success "Answer"

    Value of $b$ is $60.7$.

    **Feedback**

    By the sine law, we have

    $$
    \begin{align*} \frac{\sin (A)}{a} &=\frac{\sin (B)}{b} \\ b &=\frac{\sin (B)}{\sin (A)} \cdot a \\ &=\frac{\sin (59)}{\sin (37)} \cdot 42.6 \\ &=\frac{0.857 \ldots}{0.601 \ldots} \cdot 42.6=60.675 \ldots \end{align*}
    $$

    Therefore, the value of $b$ is approximately $60.7$.

### Example 1

Let's look at another example. This time, we will use the sine law to determine an unknown angle in an acute triangle.

!!! info ""

    Determine $\angle C$ in triangle $ABC$ to one decimal place of precision.

#### ![Triangle ABC. AB=21.2, AC=27.6, angle B=64.5 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/0fe9c5cf-ex-1.svg)

??? success "Solution"

    Let us begin by labeling side $AC$ as $b$, and $AB$ as $c$. Our goal is to determine $\angle C$. We know from the question that $b=27.6$ units, $c=21.2$ units, and $\angle B=64.5^{\circ}$.

    ![Side AC is labelled b and side AB is labelled c.](../../../assets/cemc/measurement-geometry-and-trigonometry/2f7d6a9e-ex-1-solution.svg)

    Let's use the sine law to relate $\angle B$ and side length $b$ to $\angle C$ and side length $c$. In other words:

    $\dfrac{\sin(B)}{b}$

    $= \dfrac{\sin(C)}{c}$

    Multiplying both sides of this equation by $c$, we get an expression for $\sin(C)$:

    $\sin(C)$

    $= \dfrac{c}{b} \cdot \sin(B)$

    After plugging in our known values, this expression tells us that $\sin(C)$ is roughly equal to $0.6933$:

    $= \dfrac{21.2}{27.6}\sin(64.5^{\circ})$

    $\approx 0.6933$

    Note, we keep four significant digits in this intermediate step so that our final answer will not be affected by round off error. We now apply the $\sin^{-1}$ operation:

    $$
    \begin{align*} \angle C &\approx \sin^{-1} (0.6933) \\ &\approx 43.9^{\circ} \end{align*}
    $$

    Therefore, $\angle C$ is approximately equal to $43.9^{\circ}$.

### Check Your Understanding 2

#### Question

Determine $\angle B$ in triangle $A B C$. Round answer to the nearest degree.

![Triangle ABC. Angle A=71 degrees. a=67.3, b=65.1. Angle B is the desired unknown.](../../../assets/cemc/measurement-geometry-and-trigonometry/87a96980-CYU2.png)

??? success "Answer"

    $\angle B=66^{\circ}$

    **Feedback**

    By the sine law, we have

    $$
    \begin{align*} \frac{\sin (A)}{a}=\frac{\sin (B)}{b} & \Longrightarrow \sin (B)=\frac{b}{a} \cdot \sin (A)=0.914 \ldots \\ & \Longrightarrow \angle B=\sin ^{-1}(0.914 \ldots)=66.15 \ldots^{\circ} \end{align*}
    $$

    Therefore, $\angle B$ is approximately equal to $66^{\circ}$.

## Applications of the Sine Law

### Solving Triangles With the Sine Law

Often, we will be given some combination of side lengths and angles in a triangle, and asked to find all of the remaining unknown side lengths and angles.

!!! info ""

    The process of finding all unknown side lengths and interior angles in a triangle is referred to as “solving the triangle”.

When can we use the sine law to solve an acute triangle?

In the previous section, we saw how to use the sine law to solve for an unknown side length or angle in an acute triangle. However, it is often possible to use the sine law to determine all of the side lengths and interior angles, that is, to solve a triangle.

This can be done for two general cases.

**Case 1: Given one side length and any two angles**

![](../../../assets/cemc/measurement-geometry-and-trigonometry/841fb3ee-case1-4.svg)

<!-- -->

1.  Determine the third angle using the fact that the sum of the angles is $180^{\circ}$.
2.  Apply the sine law twice (once for each unknown side length).

When can we use the sine law to solve an acute triangle?

**Case 2: Given two side lengths and one opposing angle**

![](../../../assets/cemc/measurement-geometry-and-trigonometry/e71ded59-case2-4.svg)

<!-- -->

1.  Use the sine law to determine a second interior angle.
2.  Determine the third angle using the fact that the sum of the angles is $180^{\circ}$.
3.  Use the sine law again to determine the final unknown side length.

The ability to determine unknown properties of an acute triangle in this way makes the sine law a very useful tool in a variety of applications.

### Example 2

!!! info ""

    Determine all side lengths of $\triangle ABC$ to one decimal place of precision.

#### ![Side c=6.2, sides a and b are unknown, angle A is 44 degrees and angle C is 55 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/43092af6-ex-2-2.svg)

??? success "Solution"

    We can start by solving for $\angle B$ using the fact that the sum of the angles must equal $180^{\circ}$. This yields a measure of $81^{\circ}$ for $\angle B$.

    $\angle B$

    $= 180^{\circ} - (\angle A + \angle C)$

    $= 180^{\circ} - 44^{\circ} - 55^{\circ}$

    $= 81^{\circ}$

    ![Angle B is highlighted.](../../../assets/cemc/measurement-geometry-and-trigonometry/0f0d9a29-ex-2-2a.svg)

    Next we can apply the sine law to determine the unknown side lengths $a$ and $b$.

    Recall:

    $$
    \frac{\sin(A)}{a} = \frac{\sin(B)}{b} = \frac{\sin(C)}{c}
    $$

    First, to solve for side $a$, we use the fact that $\dfrac{\sin(A)}{a} = \dfrac{\sin(C)}{c}$, or $a = \dfrac{\sin(A)}{\sin(C)} \cdot c$.

    $a = \dfrac{\sin(A)}{\sin(C)} \cdot c \ \approx \dfrac{0.695}{0.819} \cdot 6.2 \approx 5.3$

    A similar calculation using the sine law gives a value of $7.5$ for the length of side $b$.

    $$
    b = \frac{\sin(B)}{\sin(C)} \cdot c \approx \frac{0.988}{0.819} \cdot 6.2 \approx 7.5
    $$

    Therefore, the triangle has side lengths of approximately $5.3$, $6.2$, and $7.5$ units.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/7ba84f69-ex-2-5.svg)

### Check Your Understanding 3

#### Question

In $\triangle A B C,$ determine the value of $c .$ Round your answer to one decimal place.

![Triangle ABC. Angle A=74 degrees. a=29.5. b=27.5. c is the desired unknown.](../../../assets/cemc/measurement-geometry-and-trigonometry/e2e8953e-CYU3.png)

??? success "Answer"

    The value of $c$ is $20.7$.

    **Feedback**

    Observe, $\angle B$ can de betermined using the sine law.

    $$
    \begin{align*} \frac{\sin (A)}{a} &=\frac{\sin (B)}{b} \\ \sin (B) &=\frac{\sin (A)}{a} \cdot b \\ \sin (B) &=\frac{\sin (74)}{29.5} \cdot 27.5 \\ \angle B &=\sin ^{-1}(.896 \ldots) \\ &=63.648 \ldots \\ & \approx 63.6^{\circ} \end{align*}
    $$

    Since the sum of the interior angles must equal $180^{\circ}$ , we can find the $\angle C .$

    $$
    \angle C=180^{\circ}-\left(74^{\circ}+63.6^{\circ}\right)=42.4^{\circ}
    $$

    Finally, we can use the sine law again to solve for $c$.

    $$
    \begin{align*} \frac{\sin (A)}{a} &=\frac{\sin (C)}{c} \\ c &=\frac{\sin (C)}{\sin (A)} \cdot a \\ &=\frac{\sin \left(42.4^{\circ}\right)}{\sin \left(74^{\circ}\right)} \cdot 29.5 \\ &=20.693 \ldots \end{align*}
    $$

    Therefore, the value of $c$ is approximately $20.7$.

### Example 3

!!! info ""

    An astronomer measures the position of Jupiter relative to background stars. This allows them to construct isosceles $\triangle ABC$ where vertices $A$ and $B$ denote the location of Earth on the two nights six months apart so that the length of side $AB$ represents the diameter of Earth's orbit which is roughly equal to $300$ million km. Vertex $C$ denotes the location of Jupiter and $\angle C = 21.8^{\circ}$. Determine the length of side $AC$ as an estimate of the distance between Earth and Jupiter.

    [:material-image-outline: Figure (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT3/MT3-05/MT3-05-P3/astronomy-example-1.svg){ .figure-link }

    <small>Source: Earth and Jupiter - Ilyabolotov/iStock/Getty Images</small>

??? success "Solution"

    Let's begin by determining $\angle A$ and $\angle B$ using the fact that the interior angles must sum to $180^{\circ}$. At first, it may seem as though we do not have enough information to do this because we are only given one interior angle, $\angle C$, to start but we are also told that $\triangle ABC$ is isosceles. From the diagram, we can see that $\angle A$ and $\angle B$ must be equal. It follows that

    $$
    \begin{align*} 2\angle B + \angle C &= 180^{\circ} \\ \angle B &= \frac{180^{\circ} - \angle C}{2} \\ &= \frac{180^{\circ} - 21.8^{\circ}}{2} \\ &= 79.1^{\circ} \end{align*}
    $$

    $\angle A$ and $\angle B$ are therefore both equal to $79.1^{\circ}$.

    ![Triangle ABC. C=300, angle A and B=79.1 degrees and angle C=21.8 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/4c4ff4c5-astronomy-example-2.svg)

    We can now use the sine law to solve for the side length $AC$. In the calculation, we'll use our labelling convention to denote side length $AC$ as $b$ and the side length $AB$ as $c$. Note, we could also now solve for side length $BC$ and we would get the exact same result.

    By the sine law, we have

    $$
    \begin{align*} \frac{\sin(B)}{b} &= \frac{\sin(C)}{c} \\ b &= \frac{\sin(B)}{\sin(C)} \cdot c \end{align*}
    $$

    Substituting in the values for the angles $B$ and $C$ and the side length $c$, this equation yields

    $$
    \begin{align*} b &= \frac{\sin(79.1^{\circ})}{\sin(21.8^{\circ})} \cdot 300 \\ &\approx 793 \end{align*}
    $$

    Therefore, the distance between Earth and Jupiter is approximately $793$ million kilometres.

    !!! info ""

        Math in Action

        Measurements like the one in this example are called parallax measurements and are based on the principle that the distance to an object can be determined by observing its apparent change in position relative to a fixed background when viewed from two different locations. Parallax measurements have been crucial in determining distances to nearby stars and between objects in our solar system (like in the example above).

### Check Your Understanding 4

#### Question

Aaliyah sets out on a hike from her camp $(C)$ . She follows a straight trail for $2.18$ km and then makes a sharp turn (at point $A$) down another straight trail which she follows for another $4.80$ km. At this point $(B),$ she spots her camp off in the distance and uses her compass to measure an angle of $25.2^{\circ}$ between her line of sight and the trail she just came down. What is the straight-line distance between her current location $(B)$ and her camp $(C)$?

Give your answer to one decimal place of precision.

![Triangle ABC. Angle B=25.2 degrees. b=2.18km. c=4.80km. The desired unknown is side length a.](../../../assets/cemc/measurement-geometry-and-trigonometry/78282917-CYU4.png)

??? success "Answer"

    Aaliyah is $5.1$ km from her camp.

    **Feedback**

    Connecting the points $A$, $B$, and $C$ on Aaliyah's hike, we can form $\triangle A B C$ . Let us label the side lengths $B C$,\
    $A C,$ and $A B$ by $a$, $b$, and $c,$ respectively. Our goal is to determine the side length $a$ and we are given

    $$
    \begin{align*} b &=2.18 \\ c &=4.80 \\ \angle B &=25.2^{\circ} \end{align*}
    $$

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/fb53f0dd-CYU4_2.png)

    We first use the sine law to determine $\angle C .$

    $$
    \begin{align*} \frac{\sin (B)}{b} &=\frac{\sin (C)}{c} \\ \sin (C) &=\frac{\sin (B)}{c} \cdot c \\ \sin (C) &=\frac{\sin \left(25.2^{\circ}\right)}{2.18} \cdot 4.8 \\ \angle C &=\sin ^{-1}(.937 \ldots) \\ &=69.635 \cdots \\ & \approx 69.6^{\circ} \end{align*}
    $$

    Next, we determine $\angle A$ using the fact that the sum of the interior angles of the triangle must be equal to

    $$
    \angle A=180^{\circ}-\angle B-\angle C \approx 85.2^{\circ}
    $$

    Finally, we use the sine law again to determine the side length $a$.

    $$
    \begin{align*} \frac{\sin (A)}{a} &=\frac{\sin (B)}{b} \\ a &=\frac{\sin \left(85.2^{\circ}\right)}{\sin \left(25.2^{\circ}\right)} \cdot 2.18 \\ &=5.102 \ldots \\ & \approx 5.1 \end{align*}
    $$

    Therefore, the straight-line distance back to camp is approximately $5.1$ kilometres.

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, we learned the following:

    <!-- -->

    -   For an acute triangle $ABC$, the sine law states:

        $$
        \frac{\sin(A)}{a} =\frac{\sin(B)}{b} =\frac{\sin(C)}{c}
        $$

        ![Triangle ABC](../../../assets/cemc/measurement-geometry-and-trigonometry/1ff606c9-sine-law-transparent.svg)

        where $a = BC$, $b = AC$, and $c=AB$. This law can be used to determine unknown side lengths and angles in an acute triangle.

    -   The sine law can be used to determine *all* unknown sides and angles in an acute triangle if either of the following statements are true:

        <!-- -->

        1.  We are given one side length and any two angles.

            ![](../../../assets/cemc/measurement-geometry-and-trigonometry/5232bf96-case1.svg)

            In this case, we could first solve for the final angle and then apply the sine law twice to determine the unknown side lengths.

        2.  We are given two side lengths with one opposing angle.

            ![](../../../assets/cemc/measurement-geometry-and-trigonometry/1c1116e9-case2.svg)

            In this case, we could use the sine law to determine a second angle, solve for the final angle, and then use the sine law again to determine the unknown side length.

### Take It With You

Determine the measure of the interior angles of $\triangle ABC$.

![Triangle ABC. Side a=14, side b=15, and side c=13.](../../../assets/cemc/measurement-geometry-and-trigonometry/c910e109-take-it-with-you.svg)

## Explore This 1

### Explore This 1

#### This review item is taken from* The Sine Law.

<div class="applet" style="aspect-ratio: 802 / 600"><iframe src="https://www.geogebra.org/material/iframe/id/jgvhhbud/width/802/height/600/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/jgvhhbud)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/jgvhhbud#](https://ggbm.at/jgvhhbud)</small>

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* The Sine Law.

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* The Sine Law.

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Applications of the Sine Law.

## Check Your Understanding 4

### Check Your Understanding 4

#### This review item is taken from* Applications of the Sine Law.

## Exercises

1.  For acute $\triangle ABC$, the sine law states

    $\dfrac{\sin(A)}{a} = \dfrac{\sin(B)}{b} = \dfrac{\sin(C)}{c}$

    <!-- -->

    a.  Suppose $\angle C$ is a right angle. Can the sine law still be applied?
    b.  Use the sine law to find the acute angles in a right-angled triangle with side lengths of $3$, $4$, and $5$ to one decimal place.

2.  Consider $\triangle ABC$ with $a = 12.3$, $\angle A = 34.6^{\circ}$, and $\angle B = 67.5^{\circ}$. Sketch and label $\triangle ABC$ and determine the unknown side lengths and angle to one decimal place.

3.  Consider the following acute $\triangle DEF$.

    ![Triangle DEF has angle E equal 80 degrees, EF is 18, and DF is 30.](../../../assets/cemc/measurement-geometry-and-trigonometry/78ed3e7d-Q3.svg)

    <!-- -->

    a.  Explain why the length of side $f$ cannot be calculated in one step using the sine law.
    b.  Determine the length of side $f$ to the nearest integer.

4.  A vertical flagpole is supported at a single point part way up by two $2.5$ metre lengths of rope. The ropes are attached to different points on a vertical post and are taut. The angle between the two lengths of rope is $28^{\circ}$. How far apart are the two points where the ropes are attached to the post to the nearest tenth of a metre?

    [:material-image-outline: Figure (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT3/MT3-05/MT3-05-EAS/Q4.svg){ .figure-link }

    <small>Source: Flag - sidesign78/iStock/Getty Images</small>

5.  A rectangle with width $121$ mm is divided into four triangles by drawing its diagonals. Given that the angle between the diagonals in a triangle which includes the width of the rectangle as an edge is $144^{\circ}$ (as shown), determine the height of the rectangle to the nearest millimetre.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/5a034a76-Q5.svg)

    You are encouraged to solve this question with and without the sine law for comparison.

6.  The peak of Mount Robson has the highest elevation in the Canadian Rocky Mountains. Kinney Lake sits at the base of Mount Robson at an elevation of $853$ m above sea level. Points $A$ and $B$ are located on opposite sides of Kinney Lake separated by a distance of $2500$ m. Let point $C$ be located directly below the peak of Mount Robson at the same elevation as Kinney Lake. Measurements reveal $\angle BAC = 70.0^{\circ}$ and $\angle ABC = 85.0^{\circ}$. Moreover, the angle of elevation from point $A$ to the peak of Mount Robson (let this be point $D$) is $27.7^{\circ}$. Determine the elevation of the peak of Mount Robson above sea level to the nearest ten metres.

    [:material-image-outline: Figure (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT3/MT3-05/MT3-05-EAS/Q6.png){ .figure-link }

    <small>Source: Google Maps. (n.d.). \[Mount Robson\] Retrieved February 19, 2019 from https://goo.gl/maps/r1mHWf3AT7m Imagery © 2019 Province of British Columbia, DigitalGlobe, CNES / Airbus, Map Data © 2019 Google. Screenshot by University of Waterloo.</small>

7.  A group of math students are each given the following items:

    <!-- -->

    -   One $60$ cm piece of string
    -   Four push pins
    -   A protractor
    -   A ruler
    -   One piece of corrugated cardboard

    The following instructions are then given to the students.

    <!-- -->

    a.  Pin one end of the string to the cardboard.
    b.  Measure $24$ cm along the string from the first pin and pin this point down so that this segment of string is straight.
    c.  Measure another $20$ cm along the string from the second pin and pin this point down so that the second segment of string is straight and forms a $45^{\circ}$ angle with the first segment.
    d.  With the remaining $16$ cm of string taut, form a triangle by pinning the end of the string somewhere along the first segment.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/e597de09-Q7.svg)

    Students notices that their classmates have not all made triangles that are congruent with each other. By following the above instructions, how many non-congruent triangles can be made? Explain your answer.

8.  The Peace Tower is located on Parliament Hill in Ottawa. Alphonso decides to use his trigonometry skills to determine the height of the tower. To do so, he begins by picking two points on the ground and labelling them $A$ and $B$. He also labels the base of the tower by $C$ and the top of the tower by $D$. Next, he makes the following measurements:

    $AB = 51$ m, $\angle BAC = 72^{\circ}$, $\angle ABC = 70^{\circ}$, and $\angle CAD = 51^{\circ}$

    Determine the height of the Peace Tower to the nearest metre.

??? success "Answers"

    1.  <!-- -->

        a.  Yes, the sine law yields sine ratios for the acute angles.
        b.  $36.9^{\circ}$ and $53.1^{\circ}$

    2.  $b=20.0$, $c=21.2$, and $\angle C = 77.9^{\circ}$

    3.  <!-- -->

        a.  We must first use the sine law to determine $\angle D$ and then solve for $\angle F$ before using the sine law to calculate $f$.
        b.  $f = 27$

    4.  $1.2$ m

    5.  $39$ mm

    6.  $3950$ m

    7.  Two non-congruent triangles - one acute and one obtuse - can be formed. In the acute triangle, the first and third segments make an interior angle of approximately $62^{\circ}$. In the obtuse triangle, the first and third segments make an interior angle of approximately $118^{\circ}$. (In fact, these two angles are exactly complementary.)

    8.  $96$ m

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  Let us begin by sketching and labelling $\triangle ABC$.

        ![Triangle ABC has angle A equals 34.6 degrees, angle B equals 67.5 degrees, and side BC equals 12.3.](../../../assets/cemc/measurement-geometry-and-trigonometry/3fe9f729-Q2-1.svg)

        Observe that we can determine $\angle C$ by using the fact that the sum of the interior angles must be equal to $180^{\circ}$.

        $\angle C = 180^{\circ} - 34.6^{\circ} - 67.5^{\circ} = 77.9^{\circ}$

        Next, we can apply the sine law to determine the unknown side lengths.

        ![In triangle ABC, angle C is 77.9 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/ec0c71a6-Q2-2.svg)

        For side length $b$, we have

        $\begin{aligned} \frac{\sin(A)}{a} = \frac{\sin(B)}{b} \quad \implies \quad b &= \frac{\sin(B)}{\sin(A)}\cdot a \\ &= \frac{\sin(67.5^{\circ})}{\sin(34.6^{\circ})}\cdot(12.3) \\ &\approx 20.01 \end{aligned}$

        For side length $c$, we have

        $\begin{aligned} \frac{\sin(A)}{a} = \frac{\sin(C)}{c} \quad \implies \quad c &= \frac{\sin(C)}{\sin(A)}\cdot a \\ &= \frac{\sin(77.9^{\circ})}{\sin(34.6^{\circ})}\cdot(12.3) \\ &\approx 21.18 \end{aligned}$

        Therefore, to one decimal place, side lengths $b$ and $c$ are equal to $20.0$ and $21.2$ respectively and $\angle C$ is equal to $77.9^{\circ}$.

        ![](../../../assets/cemc/measurement-geometry-and-trigonometry/45a83562-Q2-3.svg)

    3.  There is no solution provided for this question.

    4.  Observe that the ropes and the post (between the two ropes attachment points) form an isosceles triangle since the two ropes are the same length. This means that the two unknown angles in this triangle are the same and, thus, equal to $76^{\circ}$.

        ![The angle created by the two 2.5 m ropes is 28 degrees, making the other two angles 76 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/54f387f5-Q4S.svg)

        Let us denote the distance between the two points where the ropes attach to the post by $L$. We use the sine law to determine this unknown length.

        $\dfrac{\sin(76^{\circ})}{2.5} = \dfrac{\sin(28^{\circ})}{L} \quad \implies \quad L = \dfrac{\sin(28^{\circ})}{\sin(76^{\circ})} \cdot (2.5) \approx 1.21$

        Therefore, the distance between the two attachment points is roughly $1.2$ metres.

    5.  There is no solution provided for this question.

    6.  Let us begin by drawing a sketch.

        ![Two adjacent triangles. ABC has angle CAB = 70.0 degrees, angle ABC = 85.0 degrees, and AB = 2500. Angle DAC = 27.7 degrees and angle ACD equals 90 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/7ceeea27-Q6S-1.svg)

        In $\triangle ABC$, we use the fact that the sum of the interior angles must equal $180^{\circ}$ to determine $\angle ACB$.

        $\angle ACB = 180^{\circ} - \angle BAC - \angle ABC = 180^{\circ} - 70.0^{\circ} -85.0^{\circ} = 25.0^{\circ}$

        ![Triangle ABC only. Angle A = 70.0 degrees, angle B is 85.0 degrees, and angle C is 25 degrees. Side AB = 2500.](../../../assets/cemc/measurement-geometry-and-trigonometry/fc0cfd92-Q6S-2.svg)

        In $\triangle ABC$, we have all three angles and one side length. Therefore, we can use the sine law to determine the remaining side lengths; however, we only need the length of $AC$.

        $\begin{aligned} \frac{\sin(\angle ACB)}{AB} = \frac{\sin(\angle ABC)}{AC} \quad \implies \quad AC &= \frac{\sin(\angle ABC)}{\sin(\angle ACB)}\cdot AB \\ &= \frac{\sin(85.0^{\circ})}{\sin(25.0^{\circ})}\cdot(2500) \\ &\approx 5893 \end{aligned}$

        ![Triangle ACD only. Angle A is 27.7 degrees, and angle C is 90 degrees. side AC is approximately 5893.](../../../assets/cemc/measurement-geometry-and-trigonometry/2e53da9d-Q6S-3.svg)

        Observe that $\triangle ACD$ is right-angled. In particular, $\angle ACD = 90^{\circ}$. Thus, we can use the tangent ratio to determine the length of $CD$.

        $\begin{aligned} \tan(\angle CAD) = \frac{CD}{AC} \quad \implies \quad CD &= AC \cdot \tan(\angle CAD) \\ &\approx (5~893)\cdot \tan(27.7^{\circ}) \\ &\approx 3094 \end{aligned}$

        This gives us the difference in elevation between the peak of Mount Robson and Kinney Lake. Therefore, we must add the elevation of Kinney Lake relative to sea level to this value to find the elevation of Mount Robson relative to sea level.

        elevation above sea level $\approx 3094+853 = 3947$

        Therefore, the peak of Mount Robson is roughly $3950$ m above sea level.

    7.  There is no solution provided for this question.

    8.  Let us begin by drawing a sketch.

        ![Two adjacent triangles. Triangle ABC has angle CAB=72 degrees, angle ABC=70 degrees, and side AB equals 51. Triangle ACD has angle DAC=51 degrees and DCA=90 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/01b480f1-Q8-1.svg)

        Observe that we can determine the unknown angle in $\triangle ABC$ by using the fact that the sum of the angles must equal $180^{\circ}$.

        $\angle ACB = 180^{\circ} - 72^{\circ} - 70^{\circ} = 38^{\circ}$

        We now use the sine law to determine the length of $AC$.

        $\begin{aligned} \frac{\sin(\angle ACB)}{AB} = \frac{\sin(\angle ABC)}{AC} \quad \implies \quad AC &= \frac{\sin(\angle ABC)}{\sin(\angle ACB)}\cdot AB \\ &= \frac{\sin(70^{\circ})}{\sin(38^{\circ})}\cdot(51) \\ &\approx 77.8 \end{aligned}$

        ![Triangle ABC only. Angle A = 72 degrees, angle B = 70 degrees, and angle C = 38 degrees. Side AB is 51 and side AC is approximately 77.8.](../../../assets/cemc/measurement-geometry-and-trigonometry/c3b0493f-Q8-2.svg)

        Next, observe that $\triangle ACD$ is right-angled with $\angle ACD = 90^{\circ}$. As such, we can use the tangent ratio to determine the length of $CD$.

        $\begin{aligned} \tan(\angle CAD) = \frac{CD}{AC} \quad \implies \quad CD &= AC \cdot \tan(\angle CAD) \\ &\approx (77.8)\cdot \tan(51^{\circ}) \\ &\approx 96.1 \end{aligned}$

        ![Triangle ACD only. Angle A = 51 degrees and angle C = 90 degrees. Side AC is approximately 77.8 and side CD is approximately 96.1.](../../../assets/cemc/measurement-geometry-and-trigonometry/ccaf10f2-Q8-3.svg)

        Therefore, the height of the Peace Tower is approximately $96$ metres.
