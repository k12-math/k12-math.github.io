---
title: "Lesson 7: Applications With Acute Triangles"
source: "https://courseware.cemc.uwaterloo.ca/46/161/assignments/1244"
course: "Measurement, Geometry, and Trigonometry"
---

# Lesson 7: Applications With Acute Triangles

## Let's Start Thinking

How does one track the location of an airplane in transit or calculate how much steel is needed to construct a bridge?

[:material-image-outline: Figure: Plane flying, leaving tracks in the sky behind it. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT3/MT3-07/MT3-07-P1/plane-tracks.jpg){ .figure-link }

<small>Source: Plane - Veronika Dvořáková/iStock/Getty Images</small>

[:material-image-outline: Figure: A rail bridge. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT3/MT3-07/MT3-07-P1/rail-bridge.jpg){ .figure-link }

<small>Source: Rail Bridge - LordHenriVoton/iStock/Getty Images</small>

To effectively answer real world questions like these, we rely on the branch of mathematics known as trigonometry. In particular, we need tools for solving problems involving acute triangles, like the sine law and the cosine law.

In this lesson, we investigate under what conditions the sine and cosine laws should be applied and use them to solve a variety of application problems.

!!! abstract "Lesson goals"

    <!-- -->

    -   Identify when to apply the sine and cosine laws given incomplete information about the side lengths and angles in an acute triangle.

    -   Solve a multistep problem that involves

        <!-- -->

        -   two or more applications of the sine or cosine laws,
        -   interior and exterior angle properties of triangles, or
        -   two or more acute triangles.

### Try This

Which of the following acute triangles could we begin solving by using the cosine law?

<!-- -->

a.  ![Triangle ABC, where side AC equals 8, side CB equals 12, and angle C equals 70 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/91f6a834-try-this-triangle-1.svg)
b.  ![Triangle DEF, where side FD equals 10, side FE equals 7, and angle D equals 40 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/ff45ca93-try-this-triangle-2.svg)
c.  ![Triangle GHI, where side GH equals 12, angle G equals 50 degrees, and angle I equals 65 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/c3d9fbb8-try-this-triangle-3.svg)
d.  ![Triangle JKL, where side JK equals 11, side LK equals 9, and side LJ equals 10.](../../../assets/cemc/measurement-geometry-and-trigonometry/4ba7b91c-try-this-triangle-4.svg)
e.  ![Triangle MNO, where side MN equals 6, angle M equals 70 degrees, and angle N equals 75 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/f903c67a-try-this-triangle-5.svg)

## When to Use the Sine and Cosine Laws

### Recall: The Sine and Cosine Laws

Recall that the sine and cosine laws can be used to determine unknown side lengths and angles in acute triangles.

!!! info ""

    Sine Law

    Let $a$, $b$, and $c$ be the lengths of the sides of an acute triangle opposite to vertices $A$, $B$, and $C$ respectively.

    The sine law states that

    $\dfrac{\sin(A)}{a} =\dfrac{\sin(B)}{b} =\dfrac{\sin(C)}{c}$

!!! info ""

    Cosine Law

    Let $a$, $b$ and $c$ be the lengths of the sides of an acute triangle opposite to vertices $A$, $B$, and $C$ respectively.

    The cosine law states that

    $c^2 = a^2 + b^2 - 2ab\cos(C)$

Often, when determining unknown side lengths and angles in an acute triangle, one has the choice of using either the sine or cosine law. When this is the case, the sine law is usually preferred because it involves fewer computations. However, there are certain situations in which the sine law cannot be applied directly and, in these situations, we must use the cosine law.

### Example 1

!!! info ""

    A spaceship ($S$) is approaching the Moon ($M$). The distance from the Earth ($E$) to the Moon is approximately $384$ thousand km and $\angle E = 25.0^{\circ}$. How would we determine the distance between the spaceship and the Moon given each of the following additional pieces of information?

    <!-- -->

    a.  The spaceship measures an angle of $82.0^{\circ}$ for $\angle S$.
    b.  The base on Earth informs the ship that the distance from the Earth to the spaceship is roughly equal to $371\,000$ km.

Note that the length of $EM$ in the following diagram is given in **thousands of kilometres**. Throughout this solution, all distance measurements will be in units of thousands of kilometres.

![Triangle EMS. Side length EM is 384. Angle E is 25 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/c59a7306-ex-1.svg)

**Solution — Part A**

Let's look at the first part where the spaceship measures an angle of $82.0^\circ$ for $\angle S$. Our goal is to determine the length of $MS$ given:

$$
\begin{align*} EM &= 384\\ \angle E &= 25.0^{\circ}\\ \angle S &= 82.0^{\circ} \end{align*}
$$

![Triangle MSE, with angle S equal to 82 degrees, angle E equal to 25 degrees, and side EM equal to 384.](../../../assets/cemc/measurement-geometry-and-trigonometry/c3784f42-ex-1a-1.svg)

Note, since $EM$ is in units of thousands of kilometres, any other distances that we solve for will be in the same units.

Since we are only given one side length, the cosine law will not be helpful here. On the other hand, observe that $\angle S$ is opposite to side $EM$ and $\angle E$ is opposite to side $MS$. The sine law relates opposing angle-side pairs.

Specifically, we can use the sine law to write:

$$
\frac{\sin(S)}{EM} = \frac{\sin(E)}{MS}
$$

![Triangle MSE, with side MS and angle E highlighted.](../../../assets/cemc/measurement-geometry-and-trigonometry/23ae8121-ex-1a-3.svg)

Cross-multiplying and dividing both sides by $\sin(S)$ gives

$$
\begin{align*} MS &= \frac{\sin(E)}{\sin(S)} \cdot EM\\ &= \frac{\sin(25.0^{\circ})}{\sin(82.0^{\circ})} \cdot 384\\&\approx 164 \end{align*}
$$

Therefore, the distance from the spaceship to the Moon is approximately $164~000$ km.

![Triangle MSE, with side MS equal to 164.](../../../assets/cemc/measurement-geometry-and-trigonometry/2e00641b-ex-1a-4.svg)

**Solution — Part B**

Recall part b): The base on Earth informs the ship that the distance from the Earth to the spaceship is roughly equal to $371\,000$ km.

Now, for comparison, let's instead suppose that rather than knowing $\angle S$, the base on earth informs the ship that the distance from the Earth to the spaceship is roughly equal to $371\,000$ km. Again, our goal is to determine the length of $MS$. But this time we are given the following information:

$$
\begin{align*} EM &= 384\\ ES &=371\\ \angle E &= 25.0^{\circ} \end{align*}
$$

![Triangle MSE, with angle E equals 25 degrees, side EM equal 384, and side ES equal 371.](../../../assets/cemc/measurement-geometry-and-trigonometry/37589899-ex-1b-1.svg)

To begin, observe that $\angle E$ is contained by sides $EM$ and $ES$. This means that the sine law cannot be applied since we do not have an opposing angle-side pair. Thus, we need another way of relating our two known side lengths and contained angle to the final side length.

The cosine law does exactly this.

Writing the cosine law so as to include $\angle E$, we have

$$
MS^2 = EM^2 + ES^2 -2(EM)(ES)\cos(E)
$$

![Triangle MSE with side EM, side ES, and angle E highlighted.](../../../assets/cemc/measurement-geometry-and-trigonometry/01f23e35-ex-1b-2.svg)

Taking the positive square root and substituting in known values gives

$$
\begin{align*} MS &= \sqrt{EM^2 + ES^2 -2(EM)(ES)\cos(E) } \\ &= \sqrt{(384)^2+ (371)^2 - 2(384)(371)\cos(25.0^{\circ})} \\ &\approx 164 \end{align*}
$$

Again, we find the distance from the spaceship to the Moon to be approximately $164~000$ km.

![Triangle MSE, with side MS equal 164.](../../../assets/cemc/measurement-geometry-and-trigonometry/bec6e586-ex-1b-3.svg)

### Example 1 Summary

Let's review. In both parts, we were given three pieces of information about a triangle and tasked with determining the same unknown side length. However, the method for doing this depended on precisely what information was provided.

**Sine Law**

In the first case, we were given one opposing angle-side pair and one other angle. This meant that the sine law could be applied, while the cosine law was not helpful.

![Triangle MSE, with angle S equal to 82 degrees, angle E equal to 25 degrees, and side EM equal to 384.](../../../assets/cemc/measurement-geometry-and-trigonometry/c3784f42-ex-1a-1.svg)

**Cosine Law**

In the second case, the opposite was true, since we were given two side lengths and the contained angle. The cosine law was required, while the sine law was not immediately helpful.

![Triangle MSE, with angle E equals 25 degrees, side EM equal 384, and side ES equal 371.](../../../assets/cemc/measurement-geometry-and-trigonometry/37589899-ex-1b-1.svg)

This example illustrates the fact that there are certain circumstances in which we can use only one of either the sine law *or* the cosine law.

### When to Use the Sine and Cosine Laws

The previous example illustrates the fact that there are certain circumstances in which we would use only one of either the sine law or the cosine law. Below, we illustrate all of these cases and subsequent steps one can take to fully solve the triangle.

**When to use the sine law:**

<!-- -->

-   Given one **opposing angle-side** pair and another **angle**.

    ![Find the third angle using the fact that all angles sum 180 degrees. Apply the sine law twice to find both remaining side lengths.](../../../assets/cemc/measurement-geometry-and-trigonometry/0ed30f78-sine-case1-4.svg)

-   Given one **opposing angle-side** pair and one other **side**.

    ![Use the sine law to find a second angle. Find the third angle using the fact that all angles sum 180 degrees. Then, use the sine law again to find the last side length.](../../../assets/cemc/measurement-geometry-and-trigonometry/66f3c22a-sine-case2-4.svg)

**When to use the cosine law:**

<!-- -->

-   Given **two sides** and the **contained angle**.

    ![Use the cosine law to find the third side length. Find another angle using the sine law. Then, find the third angle using the fact that all angles sum 180 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/5a2e36ce-cosine-Case1-4.svg)

-   Given all **three sides**.

    ![Use the cosine law to find an angle. Find another angle using the sine law. Then, find the third angle using the fact that all angles sum 180 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/71d6fe68-cosine-Case2-4.svg)

### Try This Revisited

!!! info ""

    Which of the following acute triangles could we begin solving by using the cosine law?

    <!-- -->

    a.  ![Triangle ABC, where side AC equals 8, side CB equals 12, and angle C equals 70 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/91f6a834-try-this-triangle-1.svg)
    b.  ![Triangle DEF, where side FD equals 10, side FE equals 7, and angle D equals 40 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/ff45ca93-try-this-triangle-2.svg)
    c.  ![Triangle GHI, where side GH equals 12, angle G equals 50 degrees, and angle I equals 65 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/c3d9fbb8-try-this-triangle-3.svg)
    d.  ![Triangle JKL, where side JK equals 11, side LK equals 9, and side LJ equals 10.](../../../assets/cemc/measurement-geometry-and-trigonometry/4ba7b91c-try-this-triangle-4.svg)
    e.  ![Triangle MNO, where side MN equals 6, angle M equals 70 degrees, and angle N equals 75 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/f903c67a-try-this-triangle-5.svg)

??? success "Solution"

    Let's analyze each triangle separately.

    <!-- -->

    a.  In this triangle, we are given two sides and the contained angle. Therefore, we can apply the cosine law to determine the final side length.

        ![Triangle ABC, where side AC equals 8, side CB equals 12, and angle C equals 70 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/91f6a834-try-this-triangle-1.svg)

    b.  In this triangle, we are given one angle-side pair and one other side. We could apply the cosine law to determine the final side length but this would involve solving a quadratic equation. The sine law is much better suited to this case.

        ![Triangle DEF, where side FD equals 10, side FE equals 7, and angle D equals 40 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/ff45ca93-try-this-triangle-2.svg)

    c.  In this triangle, we are given one angle-side pair and one other angle. Since we only have one side length, we cannot apply the cosine law. Instead, we could apply the sine law to determine a second side length.

        ![Triangle GHI, where side GH equals 12, angle G equals 50 degrees, and angle I equals 65 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/c3d9fbb8-try-this-triangle-3.svg)

    d.  In this triangle, we have all three sides. Therefore, we can use the cosine law to determine any interior angle as a first step.

        ![Triangle JKL, where side JK equals 11, side LK equals 9, and side LJ equals 10.](../../../assets/cemc/measurement-geometry-and-trigonometry/4ba7b91c-try-this-triangle-4.svg)

    e.  In this triangle, we have one side and two adjacent angles. The cosine law cannot be applied. Rather, we would first need to solve for the remaining angle and then apply the sine law.

        ![Triangle MNO, where side MN equals 6, angle M equals 70 degrees, and angle N equals 75 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/f903c67a-try-this-triangle-5.svg)

    To summarize, we could begin solving triangles a), b), and d) with the cosine law. However, for triangle b), the sine law would be preferred.

### Check Your Understanding 1

#### Question — Version 1

For the triangle shown, indicate whether the first step in solving the triangle would require you to

<!-- -->

i.  use the cosine law,
ii. use the sine law, or
iii. solve for an angle using the fact that the interior angles sum to $180^{\circ} .$

![A triangle is shown with side length 3.4, and adjacent angles 48 degrees and 74 degrees. The remaining two sides and one angle are unknown.](../../../assets/cemc/measurement-geometry-and-trigonometry/9041a27b-CYU1_1.png)

#### Answer — Version 1

<!-- -->

iii. solve for an angle using the fact that the interior angles sum to $180^{\circ} .$

#### Feedback — Version 1

The cosine law cannot be applied since we would need at least two side lengths. The sine law cannot be applied since we do not have an opposing angle-side pair. Therefore, we must first use the fact that the angles sum to $180^{\circ}$ to solve for the unknown angle.

#### Question — Version 2

For the triangle shown, indicate whether the first step in solving the triangle would require you to

<!-- -->

i.  use the cosine law,
ii. use the sine law, or
iii. solve for an angle using the fact that the interior angles sum to $180^{\circ} .$

![A triangle is shown with side lengths 4.4, 4.1, and 5.1. All angles are unknown.](../../../assets/cemc/measurement-geometry-and-trigonometry/05f92f0a-CYU1_2.png)

#### Answer — Version 2

<!-- -->

i.  use the cosine law

#### Feedback — Version 2

Since we are given three sides, the next step is to use the cosine law to solve for an interior angle.

#### Question — Version 3

For the triangle shown, indicate whether the first step in solving the triangle would require you to

<!-- -->

i.  use the cosine law,
ii. use the sine law, or
iii. solve for an angle using the fact that the interior angles sum to $180^{\circ} .$

#### ![A triangle is shown with side lengths 3.9 and 3.4, and angle 48 degrees interior to the two known sides. The remaining side and two angles are unknown.](../../../assets/cemc/measurement-geometry-and-trigonometry/4f81845d-CYU1_3.png)

#### Answer — Version 3

<!-- -->

i.  use the cosine law

#### Feedback — Version 3

Since we are given two sides and the contained angle, the next step is to use the cosine law to solve for the third side length.

#### Question — Version 4

For the triangle shown, indicate whether the first step in solving the triangle would require you to

<!-- -->

i.  use the cosine law,
ii. use the sine law, or
iii. solve for an angle using the fact that the interior angles sum to $180^{\circ} .$

#### ![A triangle is shown with side lengths 3.9 and 3.4, and angle 74 degrees opposite to the side with length 3.9. The remaining side and two angles are unknown.](../../../assets/cemc/measurement-geometry-and-trigonometry/caf696d9-CYU1_4.png)

#### Answer — Version 4

<!-- -->

i.  use the sine law

#### Feedback — Version 4

Since we have an opposing angle-side pair and one additional side length, we would use the sine law to solve for another angle next.

## Applications of the Sine and Cosine Laws

For the remainder of the lesson, we will explore applications involving acute triangles. In this part specifically, we will make use of the sine and cosine laws as well as our knowledge of the relationships between interior and exterior angles of triangles to solve a variety of problems.

### Example 2

!!! info ""

    Leo is preparing to climb up a vertical cliff face. To determine the height of the cliff, he walks from the base (point $B$) a distance of $10$ metres to point $A$. The ground between these two points has a slope angle of $15^{\circ}$ with the horizontal and he measures an angle of $80^{\circ}$ between the sloped ground and a line from point $A$ to the top of the cliff (point $C$).

    What is the height of the cliff measured from the base rounded off to the nearest metre?

    ![This forms triangle ABC where side BC is the height of the cliff.](../../../assets/cemc/measurement-geometry-and-trigonometry/c03254b4-ex-2-cliff-1.svg)

??? success "Solution"

    **Step 1: Determine $\angle C$**

    The points $A$, $B$, and $C$ form acute $\triangle ABC$. In this triangle, we are given $AB = 10$ and $\angle A = 80^\circ$.

    This is not enough information to determine the length of side $BC$. However, we also know that the side $BC$ is vertical and therefore forms an angle of $90^{\circ}$ with the horizontal. This means that $\angle B$ and the $15^{\circ}$ angle between side $AB$ and the horizontal are complementary — that is, they add to $90^{\circ}$.

    $\angle B + 15^{\circ} = 90^{\circ} \quad \implies \quad \angle B = 75^{\circ}$

    This allows us to solve for $\angle C$ using the fact that the sum of the interior angles is equal to $180^{\circ}$.

    $\begin{aligned} \angle C &= 180^{\circ} - 80^{\circ} - 75^{\circ} \\ &= 25^{\circ} \end{aligned}$

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/ececb80f-ex-2-cliff-2.svg)

    **Step 2: Determine $BC$**

    We now have an opposing angle-side pair — specifically, $\angle C$ is opposite to side $AB$. Thus, we can use the sine law to determine the length of side $BC$ since it is opposite to the known $\angle A$.

    By the sine law, we have

    $$
    \dfrac{\sin( A)}{BC} = \dfrac{\sin( C)}{AB}
    $$

    Taking the reciprocal of both sides gives the equivalent relation

    $$
    \dfrac{BC}{\sin( A)} = \dfrac{AB}{\sin( C)}
    $$

    Multiplying both sides of this equation by $\sin(A)$, we get

    $BC = \dfrac{\sin( A)}{\sin( C)} \cdot AB$

    Substituting in the appropriate values, we find

    $\begin{aligned} BC &= \dfrac{\sin(80^{\circ})}{\sin(25^{\circ})} \cdot (10) \\ &\approx 23 \end{aligned}$

    Therefore, the cliff is approximately $23$ metres high.

### Example 3

!!! info ""

    A small airplane takes off at point $A$ on a calm day with no wind and flies directly east for $75.0$ kilometres to point $B$. It then turns so that it is heading $20.0^{\circ}$ west of south. It continues in this direction for another $55.0$ kilometres to point $C$.

    <!-- -->

    a.  Determine the distance from point $C$ back to point $A$.
    b.  What should its heading be at point $C$ to be able to fly in a straight line back to point $A$?

#### Set Up

What does it mean when we are told that the airplane is "heading $20.0^{\circ}$ west of south"?

First of all, the word "heading" just refers to the direction that the aircraft is pointed. If there is no wind, then this means that the path of the airplane will make a $20.0^{\circ}$ angle with the south direction. However, there are two paths that make a $20.0^{\circ}$ angle with the south direction. One of them takes the plane west as well as south while the other takes the plane east as well as south.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/87a59958-ex-3-compass-1.svg)

![](../../../assets/cemc/measurement-geometry-and-trigonometry/5ec4b9ae-ex-3-compass-2.svg)

Since we are told that the heading is "west of south," we know it must be the first case.

We can now draw a diagram to represent the path of the airplane.

![Triangle ABC with side AB along the west arm of the compass and angle B at the intersection of the compass. Side AB is 75 km and side BC is 55 km. The angle between side BC and the south directional line is 20 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/22eb8111-ex-3-sol.svg)

#### Solution — Part A

By connecting the points $A$, $B$, and $C$, we can form acute $\triangle ABC$. Observe that the angle between $BC$ and the north-south direction is complementary to $\angle B$ — that is, the two angles sum to $90^{\circ}$.

$\angle B + 20.0^{\circ} = 90.0^{\circ} \quad \implies \quad \angle B = 70.0^{\circ}$

In $\triangle ABC$, we now know

<!-- -->

-   $AB = 75.0$
-   $BC = 55.0$
-   $\angle B = 70.0^{\circ}$

![](../../../assets/cemc/measurement-geometry-and-trigonometry/89571bc5-ex-3-sol-a.svg)

Since $\angle B$ is contained by sides $AB$ and $BC$, we can use the cosine law to determine $AC$.

$AC^2 = AB^2 + BC^2 - 2(AB)(BC)\cos(B)$

Taking the positive square root and substituting in the appropriate values, we find

$\begin{aligned} AC &= \sqrt{(75.0)^2 + (55.0)^2 - 2(75.0)(55.0)\cos(70.0^{\circ})} \\ &\approx 76.34 \end{aligned}$

Therefore, the distance from point $C$ back to point $A$ is approximately $76.3$ kilometres.

Note, we will keep four significant digits on calculated values that are used again later to avoid round off error in the final answer.

#### Solution — Part B

Let us determine the heading required for the airplane to fly back to point $A$.

**Step 1: Determine $\angle C$**

Using the sine law, we find an equation for $\sin(C)$.

$\dfrac{\sin(C)}{AB} = \dfrac{\sin(B)}{AC}$

Multiplying both sides by $AB$, we have

$\sin(C) = \dfrac{AB}{AC}\cdot \sin(B)$

Substituting the appropriate values, we find

$\begin{aligned} \sin(C) &\approx \dfrac{75.0}{76.34} \cdot \sin(70.0^{\circ}) \\ &\approx 0.9232 \end{aligned}$

Using the inverse sine operation, we can determine the angle corresponding to this sine ratio.

$\begin{aligned} \angle C &\approx \sin^{-1}(0.9232)\\ & \approx 67.39^{\circ} \end{aligned}$

Thus, $\angle C$ is roughly $67.4^{\circ}$.

**Step 2: Determine a heading**

Let's draw an east-west line through the point $C$, and label two reference points on this line — one west of $C$

which we'll label as point $D$ and one east of $C$ which we'll label as point $E$.

Observe that $\angle ABC$ and $\angle BCE$ are alternate interior angles and therefore equal.

$\angle BCE = \angle ABC = 70.0^{\circ}$

Also, notice that $\angle ACD$, $\angle ACB$ (i.e., $\angle C$ above), and $\angle BCE$ must add up to $180^{\circ}$. This allows us to solve for $\angle ACD$.

$\begin{aligned} \angle ACD &\approx 180.0^{\circ} - 67.4^{\circ} - 70.0^{\circ} \\ &= 42.6^{\circ} \end{aligned}$

![](../../../assets/cemc/measurement-geometry-and-trigonometry/07f20552-ex-3-sol-b.svg)

This gives us the angle between directly west and the direction that the airplane must travel to return to point $A$. In other words, it provides a measure for a "north of west" heading.

Therefore, the airplane must follow a heading of $42.6^{\circ}$ north of west to return to point $A$.

### Check Your Understanding 2

#### Question — Version 1

In the diagram, points $A$ and $B$ represent a pair of research boats with the boat at point $B$ positioned $3.2$ kilometres directly east of the boat at point $A .$ Both boats spot a whale at point $C$. Determine the distance from the boat at point $B$ to the whale given the following information:

<!-- -->

-   The boat at point $A$ sees the whale at an angle of $47^{\circ}$ east of north.
-   The boat at point $B$ sees the whale at an angle of $28^{\circ}$ west of north.

Round answer to one decimal place.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/21e24de8-CYU2.png)

#### Answer — Version 1

The boat at point $B$ is $2.3$ km from the whale.

#### Feedback — Version 1

Let the points $A$, $B$, and $C$ form $\triangle A B C$ .\
We can determine $\angle A$ from the question using the fact that it is complementary to the angle measured by the boat at point $A$. Similarly, $\angle B$ is complementary to the angle measured by the boat at point $B$ .

$$
\begin{align*} \angle A&=90.0^{\circ}-47^{\circ}=43^{\circ}\\ \angle B&=90.0^{\circ}-28^{\circ}=62^{\circ} \end{align*}
$$

It follows that

$$
\angle C=180.0^{\circ}-43^{\circ}-62^{\circ}=75^{\circ}
$$

Since we know all three angles and the side length $A B,$ we can now use the sine law to determine side length $B C$ .

$$
\begin{align*} \dfrac{\sin (C)}{A B} &=\dfrac{\sin (A)}{B C} \\ B C &=\dfrac{\sin (A)}{\sin (C)} \cdot A B \\ &=\dfrac{\sin \left(43^{\circ}\right)}{\sin \left(75^{\circ}\right)} \cdot(3.2) \\ & \approx 2.3 \end{align*}
$$

Therefore, the distance from the boat at point $B$ to the whale is approximately $2.3$ kilometres.

#### Question — Version 2

In the diagram, points $A$ and $B$ represent a pair of research boats with the boat at point $B$ positioned $1.7$ kilometres directly east of the boat at point $A .$ Both boats spot a whale at point $C$. Determine the distance from the boat at point $B$ to the whale given the following information:

<!-- -->

-   The boat at point $A$ sees the whale at an angle of $55^{\circ}$ east of north.
-   The boat at point $A$ is $1.5$ kilometres from the whale.

Round answer to one decimal place.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/b8adc9dc-CYU2_2.png)

#### Answer — Version 2

The boat at point $B$ is $1.0$ km from the whale.

#### Feedback — Version 2

Let the points $A$, $B$, and $C$ form $\triangle A B C$ .\
We first determine $\angle A$ from the question using the fact that it is complementary to the angle measured by the boat at point $A$.

$$
\angle A=90.0^{\circ}-55^{\circ}=35^{\circ}
$$

Since we know the lengths of side $A C$ and $A B$ and $\angle A$ is contained by these two sides, we can\
use the cosine law to determine side length $B C$.

$$
\begin{align*} B C^{2} &=A B^{2}+A C^{2}-2(A B)(A C) \cos (A) \\ B C &=\sqrt{A B^{2}+A C^{2}-2(A B)(A C) \cos (A)} \\ &=\sqrt{(1.7)^{2}+(1.5)^{2}-2(1.7)(1.5) \cos \left(35^{\circ}\right)} \\ & \approx 1.0 \end{align*}
$$

Therefore, the distance from the boat at point $B$ to the whale is approximately $1.0$ kilometres.

## Applications With Adjoining Acute Triangles

In this lesson part, we will use the sine and cosine laws as well as properties of interior and exterior angles in triangles to solve problems involving two or more acute triangles.

### Example 4

!!! info ""

    The diagram depicts a wooden roof support truss.

    <!-- -->

    -   Sides $AC$ and $CE$ are horizontal and each measures $2.40$ metres in length.
    -   Sides $AB$ and $DE$ are each $1.95$ metres long.
    -   The angles $\angle BAC$ and $\angle DEC$ are both $45.0^{\circ}$.

    ![C is the midpoint of AE. AE and BD are parallel. Triangle BDC has no information given.](../../../assets/cemc/measurement-geometry-and-trigonometry/8ca7dbe6-ex-4-1.svg)

    Determine the length of side $BD$ to two decimal places of precision.

??? success "Solution"

    **Step 1: Determine the length of $BC$**

    Observe that $\angle BAC$ is contained by the sides $AB$ and $AC$. This means that we can use the cosine law to determine the length of side $BC$.

    ${BC}^2 = {AB}^2 + {AC}^2 - 2(AB)(AC)\cos(\angle BAC)$

    ![Triangle ABC with side AB equals 1.95 metres, side AC equals 2.4 metres, and angle A equal to 45 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/8910b2d9-ex-4-2.svg)

    Taking the positive square root of both sides and substituting known values, we have

    $\begin{aligned} BC &= \sqrt{{AB}^2 + {AC}^2 - 2(AB)(AC)\cos(\angle BAC)} \\ &= \sqrt{(1.95)^2 + (2.40)^2 -2(1.95)(2.40)\cos(45.0^{\circ})} \\ &\approx 1.716 \end{aligned}$

    Note, we will keep four significant digits on values that we calculate to avoid round off error in the final answer.

    **Step 2: Determine $\angle ACB$**

    We can now use the sine law to determine $\angle ACB$.

    $\dfrac{\sin(\angle ACB)}{AB} = \dfrac{\sin(\angle BAC)}{BC}$

    Rearranging, we have

    $\begin{aligned} \sin(\angle ACB) &= \dfrac{AB}{BC} \cdot \sin(\angle BAC) \\ &\approx \dfrac{1.95}{1.716} \cdot \sin( 45.0^{\circ}) \\ &\approx 0.8035 \end{aligned}$

    Using the inverse sine operation, we determine the angle corresponding to this sine ratio.

    $\begin{aligned} \angle ACB &\approx \sin^{-1} (0.8035) \\ &\approx 53.47^{\circ} \end{aligned}$

    **Step 3: Determine $\angle BCD$**

    Observe that $\triangle EDC$ is congruent to $\triangle ABC$ by the side-angle-side congruence rule. It follows that

    $\angle ECD = \angle ACB \approx 53.47^{\circ}$

    Moreover, notice that

    $\angle ACB + \angle BCD + \angle ECD = 180^{\circ}$

    This allows us to solve for $\angle BCD$.

    $\begin{aligned} \angle BCD &\approx 180.00^{\circ} - 53.47^{\circ} - 53.47^{\circ} \\ &\approx 73.06^{\circ} \end{aligned}$

    **Step 4: Determine the length of $BD$**

    Since we know that $\triangle ABC \cong \triangle EDC$, we know that $DC = BC \approx 1.716$. This gives us two sides and their contained angle in $\triangle BCD$.

    <!-- -->

    -   $BC = DC \approx 1.716$,
    -   $\angle BCD \approx 73.06^{\circ}$

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/82298418-ex-4-3.svg)

    The side length $BD$ can be determined using the cosine law.

    ${BD}^2 = {BC}^2 + {CD}^2 - 2(BC)(CD)\cos(\angle BCD)$

    Taking the square root of both sides and substituting, we have

    $\begin{aligned} BD &= \sqrt{BC^2 + CD^2 - 2(BC)(CD)\cos(\angle BCD)} \\ &= \sqrt{(1.716)^2 + (1.716)^2 -2(1.716)(1.716)\cos(73.06^{\circ})} \\ &\approx 2.043 \end{aligned}$

    Therefore, the length of $BD$ is approximately $2.04$ metres.

### Example 5

!!! info ""

    In a bicycle race, cyclists set out from a point $A$ and then follow a circuit in the shape of trapezoid $ABCD$ such that side $AB$ is parallel to side $CD$. One clever cyclist keeps track of the lengths of the first three legs and the first angle through which they turned to construct the diagram shown on the right.

    Determine the length of the final leg of the race, $AD$, to one decimal place of precision.

    ![AB and DC are parallel. Angle B is 72 degrees. Side AB is 30, side BC is 40, and side CD is 40.](../../../assets/cemc/measurement-geometry-and-trigonometry/26f31578-ex-5-1.svg)

??? success "Solution"

    **Step 1: Determine $\angle BCD$**

    First, observe that $\angle ABC$ and $\angle BCD$ must sum to $180^{\circ}$ since side $AB$ is parallel to side $CD$.

    $\begin{aligned} \angle BCD &= 180.0^{\circ} - 72.0^{\circ} \\ &= 108.0^{\circ} \end{aligned}$

    **Step 2: Determine $AC$**

    Next, connect the points $A$ and $C$ to split the trapezoid into two triangles, $\triangle ABC$ and $\triangle ACD$.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/2cb9f859-ex-5-1b.svg)

    Since we know the lengths $AB$ and $BC$ and their contained angle, $\angle ABC$, we can use the cosine law to determine the length of $AC$.

    The cosine law gives

    ${AC}^2 = {AB}^2 + {BC}^2 - 2(AB)(BC)\cos(\angle ABC)$

    Taking the square root of both sides and substituting, we have

    $\begin{aligned} AC &= \sqrt{AB^2 + BC^2 - 2(AB)(BC)\cos(\angle ABC)} \\ &= \sqrt{(30.0)^2 + (40.0)^2 -2(30.0)(40.0)\cos(72.0^{\circ})} \\ &\approx 41.93 \end{aligned}$

    **Step 3: Determine $\angle ACB$**

    Using the sine law, we have

    $\dfrac{\sin(\angle ACB)}{AB} = \dfrac{\sin(\angle ABC)}{AC}$

    Multiplying both sides by $AB$, we get

    $\begin{aligned} \sin(\angle ACB) &= \dfrac{AB}{AC} \cdot \sin(\angle ABC) \\ &\approx \dfrac{30.0}{41.93} \cdot \sin( 72.0^{\circ}) \\ &\approx 0.6805 \end{aligned}$

    The angle corresponding to this sine ratio can be determined using the inverse sine operation.

    $\begin{aligned} \angle ACB &\approx \sin^{-1}(0.6805) \\ &\approx 42.88^{\circ} \end{aligned}$

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/3e17bb8f-ex-5-2.svg)

    **Step 4: Determine $\angle ACD$**

    In the first step, we determined that $\angle BCD = 108.0^{\circ}$. Since $\angle BCD$ is the sum of $\angle ACB$ and $\angle ACD$, it follows that

    $\begin{aligned} \angle ACD &= 108.00^{\circ} - 42.88^{\circ} \\ &= 65.12^{\circ} \end{aligned}$

    **Step 5: Determine $AD$**

    Finally, we can use the cosine law to determine the length of $AD$ since we now know the lengths of $AC$, $CD$, and the contained angle $\angle ACD$.

    Using the cosine law, we get

    ${AD}^2 = {AC}^2 + {CD}^2 - 2(AC)(CD)\cos(\angle ACD)$

    Taking the square root of both sides and substituting, we have

    $\begin{aligned} AD &= \sqrt{{AC}^2 + {CD}^2 - 2(AC)(CD)\cos(\angle ACD)} \\ &\approx \sqrt{(41.93)^2 + (40.0)^2 -2(41.93)(40.0)\cos(65.12^{\circ})} \\ &\approx 44.12 \end{aligned}$

    Therefore, the final leg of the race is approximately $44.1$ kilometres in length.

### Check Your Understanding 3

#### Question

A horizontal bridge is supported by a triangular framework consisting of two congruent triangles. The supports rest on either side of a river passing underneath the bridge. A pedestrian crossing the bridge measures the length of the bridge at $75$ m. The supports both meet the end points of the bridge at an angle of $67.5^\circ$. They both meet in the center of the bridge, making angles of $63.1^\circ$ with the bridge.

Determine the width of the river in metres to one decimal place of precision.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/3618de8a-CYU3_1.png)

??? success "Answer"

    The river is $41.3$ metres wide.

    **Feedback**

    Let us begin by labelling the vertices of the framework. Let the endpoints of the bridge be $A$ and $C$. Let the midpoint of the bridge where the two supports meet be point $B$. Finally let the points where the supports rest on either side of the river be $D$ and $E$, such that the supports form triangles $\triangle ABD$ and $\triangle CBE$.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/79573817-CYU3_2.png)

    Our goal is to determine the length of side $D E$ in $\triangle B D E$.

    **Step 1 — Determine BD:**

    First, note that $A B$ has length equal to half of the full length of the bridge, or $37.5$ metres, since $\triangle A B D \cong \triangle C B E$. Next, observe that we can solve for $\angle A D B$ using the fact that the interior angles in a triangle sum to $180^{\circ}$.

    $$
    \angle A D B=180.0^{\circ}-63.1^{\circ}-67.5^{\circ}=49.4^{\circ}
    $$

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/f5879309-CYU3_3.png)

    We now use the sine law to determine the length of side $B D$.

    $$
    \begin{align*} \frac{\sin (\angle B A D)}{B D} &=\frac{\sin (\angle A D B)}{A B} \\ B D &=\frac{\sin (\angle B A D)}{\sin (\angle A D B)} \cdot A B \\ & \approx \frac{\sin \left(67.5^{\circ}\right)}{\sin \left(49.4^{\circ}\right)} \cdot(37.5) \\ & \approx 45.63 \end{align*}
    $$

    **Step 2 — Determine DE:**

    Since $\triangle A B D \cong \triangle C B E$, we know $B E=B D$ and $\angle C B E=\angle A B D$. Moreover, the angles $\angle A B D$, $\angle D B E$, and $\angle C B E$ must sum to $180^{\circ}$. It follows that

    $$
    \angle D B E=180.0^{\circ}-63.1^{\circ}-63.1^{\circ}=53.8^{\circ}
    $$

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/d04c915a-CYU3_4.png)

    In triangle $B D E$, we now have two side lengths and a contained angle. This means we can use the cosine law to determine the unknown side length.

    $$
    \begin{align*} D E^{2} &=B D^{2}+B E^{2}-2(B D)(B E) \cos (\angle D B E) \\ D E &=\sqrt{B D^{2}+B E^{2}-2(B D)(B E) \cos (\angle D B E)} \\ &=\sqrt{(45.63)^{2}+(45.63)^{2}-2(45.63)(45.63) \cos \left(53.8^{\circ}\right)} \\ & \approx 41.3 \end{align*}
    $$

    Therefore, the river is approximately $41.3$ metres wide.

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, we learned the following:

    <!-- -->

    -   There are multiple ways of determining unknown side lengths and angles in acute triangles. However, certain situations require either the sine or cosine law.

    -   The sine law should be used when we have one opposing angle-side pair and any other angle or side.

    -   The cosine law should be used when we have

        <!-- -->

        -   all three sides, or
        -   two sides and the contained angle.

### Take It With You

In $\triangle DEF$, can you determine $\angle F$? Is there something wrong with this triangle?

![Triangle DEF with side DE equal to 7, side EF equal to 3, and angle D equal to 30 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/0b0ce032-tiwy.svg)

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* When to Use the Sine and Cosine Laws.

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Applications of the Sine and Cosine Laws.

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Applications With Adjoining Acute Triangles.

## Exercises

1.  In order to solve a triangle for all unknown values, which $3$ of the $6$ measures (angles and sides) must be given if the following steps are to be used in the order they appear?

    <!-- -->

    a.  cosine law, sine law, interior angles sum
    b.  sine law, interior angles sum, cosine law
    c.  cosine law, cosine law, sine law

2.  Triangle $ABE$ is inscribed in the rectangle $ABCD$ with $E$ on the side $CD$. The side lengths of the rectangle are $AB=25$ and $BC=19.7$, $\angle CBE=26^\circ$, and $\angle EAD=38^\circ$.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/beac45d9-Q2.svg)

    <!-- -->

    a.  Find the length of $AE$ to the nearest decimal place.
    b.  Can you verify your answer to part a) using a different method?

3.  In trapezoid $ABCD$, $AB$ is parallel to $DC$, $AB=3.2$, $AD=2.7$, $\angle BAD=81^\circ$, and $\angle BCD=52^\circ$. Find the length of $BC$, to $1$ decimal place.

4.  A dog, a cat, and a rabbit are waiting to greet their owner as shown in the diagram. The dog is $4.2$ m from the cat and $2.2.$ m from the rabbit. The dog must turn his head $90^\circ$ to go from looking at the cat to looking at the rabbit. He sees the door at an angle of $38^{\circ}$ while turning his head in this way. Meanwhile, the cat must turns its head $70^{\circ}$ to go from looking at the dog to looking at the door.

    [:material-image-outline: Figure: The angle created by the rabbit, dog, and cat is a right angle. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT3/MT3-07/MT3-07-EAS/Q4-1.svg){ .figure-link }

    <small>Source: Animals - Counterfeit\_ua/iStock/Getty Images</small>

    <!-- -->

    a.  How far is each pet from the door?
    b.  The owner walks through the door and all three pets take off at the same time to meet her. If the dog runs at $6.5$ m/s, the cat runs at $5.5$ m/s, and the rabbit hops at $6.0$ m/s, which animal will reach the owner first?

5.  &nbsp;

    !!! info ""

        Did You Know?

        When light travels from one medium to another, it appears to bend. The relationship between the angle of incidence, $\theta_1$, and the angle of refraction, $\theta_2$, when light passes through the boundary between one medium and a second medium is described by Snell's Law which says

        $$
        k=\dfrac{\sin\left(\theta_1\right)}{\sin\left(\theta_2\right)}
        $$

        where $k$ is called Snell's index of refraction.

        ![Between two mediums, a vertical line is drawn perpendicular to the mediums. A line comes from Medium 1 through the vertical line and changes direction as it enters Medium 2. The angle between the line and the perpendicular line in Medium 1 is labelled theta1. The angle between the line in Medium 2 and the perpendicular line is labelled theta2.](../../../assets/cemc/measurement-geometry-and-trigonometry/0c0adf2e-Snell.svg)

    Students are trying to identify a mystery material by shining a laser through into it at various angles. The mystery material is known to be quartz, zircon, or diamond whose indices of refractions are given in the following table:

    | Material | Snell's Index of Refraction in a Vacuum |
    | --- | --- |
    | Quartz | $1.46$ |
    | Zircon | $1.92$ |
    | Diamond | $2.42$ |

    When they performed their experiment in air with angle of incidence of $20^\circ$, the resulting angle of refraction was $10.4^\circ$. For an angle of incidence of $25^\circ$, the resulting angle of refraction was $12.9^\circ$.

    <!-- -->

    a.  What is the mystery material?
    b.  One more measurement was taken to confirm the conclusion. If the mystery material was correctly identified and the angle of incidence was $30^\circ$, what should the angle of refraction have been? Round your answer to one decimal place.

6.  &nbsp;

    !!! info ""

        When an object is sighted above an observer's horizontal plane, the angle between the observer's line of sight and the horizontal is called the **angle of elevation**.

        ![](../../../assets/cemc/measurement-geometry-and-trigonometry/96fa970d-Defn-1.svg)

    A light aircraft flies directly over Marilyn at a constant altitude of $4$ km. As the aircraft flew away, Marilyn measured its angle of elevation at two points, one minute apart. The angle of elevation was $52^\circ$ at the first point and the angle was $28^\circ$ at the second point. What was the speed of the aircraft, in km/h?

    [:material-image-outline: Figure: A small airplane. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT3/MT3-07/MT3-07-EAS/Airplane.jpg){ .figure-link }

    <small>Source: Airplane - CT757fan/E+/Getty Images</small>

7.  Determine the perimeter of pentagon $ABCDE$, accurate to one decimal place, if

    <!-- -->

    -   in $\triangle ABE$, $AB=EB$, $\angle ABE=18^\circ$, and $AE=1.9$ m;
    -   in $\triangle BCE$, $\angle CBE=82^\circ$ and $\angle BCE=90^\circ$; and
    -   in $\triangle CDE$, $CE=DE$ and $\angle CED=37^\circ$.

8.  <!-- -->

    a.  Determine the area of a regular octagon inscribed in a circle of radius of $20$ cm. Round your answer to $2$ decimal places.

        ![](../../../assets/cemc/measurement-geometry-and-trigonometry/d72cff0a-Q8-1.svg)

    b.  An $n$-sided regular polygon is inscribed in a circle of radius $r$. Prove that the area of the polygon is $\dfrac12nr^2\sin\left(\dfrac{360^\circ}{n}\right)$.

9.  In $\triangle ABC$, $AC=BC$ and $\dfrac{AB}{AC}=r$. Prove $\cos\left( A\right)+\cos\left( B\right)+\cos\left( C\right)=1+r-\dfrac{r^2}2$. (Green et al., 2001)

10. For the non-right-angled triangle $RSW$, $\cos\left( W\right)=\dfrac{12}{13}$ and $\tan\left( S\right)=\dfrac12$. Determine the ratio $SR:SW$. (Green et al., 2001)

**Reference**: Green, R., Carli, E. G., Nicholls, G. T., Dunkley, R. G., Wilson, L., & University of Waterloo. (2001). *Harcourt mathematics 11: Functions/relations*. Toronto: Harcourt Canada.

??? success "Answers"

    1.  <!-- -->

        a.  All $3$ sides or $2$ sides and their contained angle.
        b.  An opposing angle-side pair and a second side.
        c.  Given all $3$ sides, the sine law may be preferred for the second step.

    2.  <!-- -->

        a.  $25.0$
        b.  Yes, we can show that $\triangle ABE$ is isosceles with $AE = AB$.

    3.  $3.4$

    4.  <!-- -->

        a.  Rabbit is $3.3$ m from the door, the dog is $4.2$ m, and the cat is $2.7$.
        b.  Cat

    5.  <!-- -->

        a.  Zircon
        b.  $15.1^\circ$

    6.  $264$ km/h

    7.  $18.6$ m

    8.  <!-- -->

        a.  $800\sqrt2\approx1131.37$ cm<sup>2</sup>
        b.  See solutions for details.

    9.  Let $AC=BC=k$ for some $k\in\mathbb{R},~k\gt0$ and $AB=rk$. Use the cosine law to determine expressions for $\cos\left( A\right)$, $\cos\left( B\right)$, and $\cos\left( C\right)$.

    10. $5\sqrt5:22$

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Observe that $AD = BC=19.7$. Therefore, in the right $\triangle ADE$,

            $$
            \begin{align*} \cos\left(38^\circ\right)&=\dfrac{19.7}{AE}\\ AE&=\dfrac{19.7}{\cos\left(38^\circ\right)}\\ &\approx25.0 \end{align*}
            $$

        b.  In $\triangle ABE$, we have

            $$
            \begin{align*} \angle ABE&=90^\circ - 26^\circ=64^\circ\\ \angle BAE&=90^\circ-38^\circ=52^\circ\\ \angle AEB&=180^\circ-64^\circ-52^\circ=64^\circ \end{align*}
            $$

            Since $\angle ABE =\angle AEB$, $\triangle ABE$ is isosceles with $AB=AE=25$.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  Let $c$, $d$, and $r$ represent the distance from the door to the cat, the dog, and the rabbit respectively. Let Triangle 1 be the triangle with vertices of the dog, the door, and the cat. Let Triangle 2 be the triangle with vertices of the rabbit, the dog, and the door.

            [:material-image-outline: Figure (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT3/MT3-07/MT3-07-EAS/Q4-2.svg){ .figure-link }

            <small>Source: Animals - Counterfeit\_ua/iStock/Getty Images</small>

            In Triangle 1, the third missing angle is $180^\circ-38^\circ-70^\circ=72^\circ$. We can apply the sine law to find $c$ and $d$.

            $\begin{aligned} \dfrac{c}{\sin\left(38^\circ\right)}&=\dfrac{4.2}{\sin\left(72^\circ\right)}\\ c&=\dfrac{4.2\sin\left(38^\circ\right)}{\sin\left(72^\circ\right)}\\ &\approx 2.72 \end{aligned}$

            $\begin{aligned} \dfrac{d}{\sin\left(70^\circ\right)}&=\dfrac{4.2}{\sin\left(72^\circ\right)}\\ d&=\dfrac{4.2\sin\left(70^\circ\right)}{\sin\left(72^\circ\right)}\\ &\approx 4.15 \end{aligned}$

            We can now solve for $r$ by applying the cosine law to Triangle 2.

            $$
            \begin{align*} r^2&=2.2^2+4.15^2-2\left(2.2\right)\left(4.15\right)\cos\left(52^\circ\right)\\ r^2&\approx10.82\\ r&\approx3.29 \end{align*}
            $$

            Therefore, the rabbit is $3.3$ m from the door, the dog is $4.2$ m, and the cat is $2.7$ m.

        b.  To determine which animal reaches the owner first, we need to determine the time it takes each animal to reach the door.

            | Animal | Distance (m) | Speed (m/s) | Time (s) |
            | --- | --- | --- | --- |
            | Cat | $2.7$ | $5.5$ | $\dfrac{2.7}{5.5}\approx0.49$ |
            | Dog | $4.2$ | $6.5$ | $\dfrac{4.2}{6.5}\approx0.65$ |
            | Rabbit | $3.3$ | $6.0$ | $\dfrac{4.2}{6.0}\approx0.70$ |

            The cat will be the first animal to reach the owner.

    5.  There is no solution provided for this question.

    6.  Let's start with a diagram. Let $M$ represent Marilyn's position on the ground and $A$ and $B$ represent the two points where the plane's angle of elevation was measured. Let $G$ be the point on ground directly below $B$. We know $\angle AMG=52^\circ$, $\angle BMG=28^\circ$, and $BG=4$ km.

        ![MG and BG form a right angle.](../../../assets/cemc/measurement-geometry-and-trigonometry/4bf61395-Q6-1.svg)

        To determine the aircraft's speed, we need to find the distance $AB$ that it travelled in one minute. Let's add some more information to our diagram.

        Since the aircraft was flying at a constant altitude, $AB$ is parallel to $MG$, so

        <!-- -->

        -   $\angle ABM=\angle BMG=28^\circ$,
        -   $\angle AMB =52^\circ-28^\circ=24^\circ$, and
        -   $\angle MAB =180^\circ-52^\circ=128^\circ$.

        ![MG and BG form a right angle.](../../../assets/cemc/measurement-geometry-and-trigonometry/0311f25d-Q6-2.svg)

        In order to find $AB$, we will first use the right triangle $MGB$ to determine the length of $MB$.

        $$
        \begin{align*} \sin\left(28^\circ\right)&=\dfrac{4}{MB}\\ MB&=\dfrac{4}{\sin\left(28^\circ\right)}\\ MB&\approx8.52 \end{align*}
        $$

        Applying the sine law to $\triangle MAB$,

        $$
        \begin{align*} \dfrac{AB}{\sin\left(24^\circ\right)}&=\dfrac{MB}{\sin\left(128^\circ\right)}\\ AB&\approx\dfrac{8.52\sin\left(24^\circ\right)}{\sin\left(128^\circ\right)}\\ &\approx4.40\end{align*}
        $$

        The aircraft travelled approximately $4.4$ km in one minute, so its speed was $4.4\times60=264$ km/h.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  To determine the area of the regular octagon, we will first find the area of the triangle whose sides are two radii of the circle and one side of the octagon.

            Since the octagon is regular, the area of the triangle is one-eighth the area of the octagon and the angle between the radii is $360^\circ\div8=45^\circ$.

            ![](../../../assets/cemc/measurement-geometry-and-trigonometry/52f37db3-Q8-2.svg)

            If we consider one of the $20$ cm sides as the base of the triangle, then the height of the triangle $h$ can be found by solving the equation.

            ![The height h makes a right triangle with the radius and 45 degree angle.](../../../assets/cemc/measurement-geometry-and-trigonometry/19d8bc44-Q8-Zoom-2.svg)

            $\begin{aligned} \sin\left(45^\circ\right)&=\dfrac{h}{20}\\ h&=20\left(\dfrac{1}{\sqrt2}\right)\\ &=10\sqrt2 \end{aligned}$

            $\begin{aligned} A_{\text{Octagon}}&=8A_{\text{Triangle}}\\ &=8\left(\dfrac12\left(20\right)\left(10\sqrt2\right)\right)\\ &=800\sqrt2 \end{aligned}$

            The area of the octagon is $800\sqrt2\approx1131.37$ cm<sup>2</sup>.

        b.  To determine the area of a regular $n$-sided polygon inscribed in a circle of radius $r$, we can use a similar approach to part a) by finding the area of a triangle whose sides are two radii of the circle and one side of the polygon.

            The area of the triangle will be $\dfrac1n$ of the area of the polygon and the angle between the two radii will be $\dfrac{360^\circ}{n}$.

            If we consider one of the radii as the base of the triangle, then the height of the triangle $h$ can be found by solving the equation.

            ![If the radii is length r, then the angle between them is 360 degrees divided by n.](../../../assets/cemc/measurement-geometry-and-trigonometry/df89aeaf-Q8-Zoom-3.svg)

            $\begin{aligned} \sin\left(\dfrac{360^\circ}{n}\right)&=\dfrac{h}{r}\\ h&=r\sin\left(\dfrac{360^\circ}{n}\right) \end{aligned}$

            $\begin{aligned} A_{\text{Polygon}}&=nA_{\text{Triangle}}\\ &=n\left[\dfrac12\left(r\right)\left(r\sin\left(\dfrac{360^\circ}{n}\right)\right)\right]\\ &=\dfrac12nr^2\sin\left(\dfrac{360^\circ}{n}\right) \end{aligned}$

    9.  There is no solution provided for this question.

    10. For $\triangle RSW$, let $T$ be the point on $SW$ such that $RT$ is perpendicular to $SW$.

        ![](../../../assets/cemc/measurement-geometry-and-trigonometry/ecdfdccb-Q10-1.svg)

        Since $\triangle RTW$ is a right triangle and $\cos\left( W\right)=\dfrac{12}{13}$, let $12k$ represent the length of $WT$ and $13k$ represent the length of $WR$ for some $k\in\mathbb{R},~k\gt0$.

        ![](../../../assets/cemc/measurement-geometry-and-trigonometry/a27eb5da-Q10-2.svg)

        By the Pythagorean Theorem,

        $$
        \begin{align*} WT^2+TR^2&=WR^2\\ TR^2&=\left(13k\right)^2-\left(12k\right)^2\\ TR^2&=25k^2\\ TR&=5k,\text{ since }TR\gt0 \end{align*}
        $$

        Since $\triangle RTS$ is a right triangle,

        $$
        \begin{align*} \tan\left( S\right)&=\dfrac12\\ \dfrac{TR}{TS}&=\dfrac12\\ \dfrac{5k}{TS}&=\dfrac12\\ TS&=10k \end{align*}
        $$

        By the Pythagorean Theorem,

        $$
        \begin{align*} SR^2&=TR^2+TS^2\\ SR^2&=\left(5k\right)^2+\left(10k\right)^2\\ SR^2&=125k^2\\ SR&=5\sqrt{5}\, k,\text{ since }SR\gt0 \end{align*}
        $$

        Therefore, the length of $SW$ is $12k+10k=22k$ and the length of $SR$ is $5\sqrt{5}\,k$, so the ratio $SR:SW=5\sqrt5:22$.
