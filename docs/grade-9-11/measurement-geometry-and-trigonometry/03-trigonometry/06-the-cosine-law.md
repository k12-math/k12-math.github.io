---
title: "Lesson 6: The Cosine Law"
source: "https://courseware.cemc.uwaterloo.ca/46/161/assignments/1237"
course: "Measurement, Geometry, and Trigonometry"
---

# Lesson 6: The Cosine Law

## Let's Start Thinking

A triangle is the only polygon that cannot be deformed without changing its side lengths. This makes them very useful in construction for maintaining the shape of a structure. More abstractly, surveyors imagine a network of triangles to describe the relative positions of objects.

[:material-image-outline: Figure: The triangular truss of a building. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT3/MT3-06/MT3-06-P1/Structure.jpg){ .figure-link }

<small>Source: Truss - TobinC/iStock/Getty Images</small>

<small>[:material-image-outline: Figure: Two people holding a surveying tool. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT3/MT3-06/MT3-06-P1/Surveying.jpg){ .figure-link }</small>

<small>Source: Surveying - SonjaBK/iStock/Getty Images</small>

These are just two out of a countless number of examples of places that triangles can be used to solve real world problems. It makes sense then to develop a robust set of tools for studying triangles.

In this lesson, we will introduce the cosine law and see how and under what conditions it can be used to determine unknown properties of an acute triangle

!!! abstract "Lesson goals"

    <!-- -->

    -   State and prove the cosine law.
    -   Use the cosine law to compute an unknown side length in an acute triangle.
    -   Use the cosine law to determine the interior angles of an acute triangle.

### Try This

Rebecca and Sheldon both observe lightning strike a tree from separate locations. By timing the delay between the lightning strike and the thunder, Rebecca determines that she is $450$ metres from the tree while Sheldon determines that he is $510$ metres from the tree. The angle between Rebecca and Sheldon as viewed from the tree is $35.5^{\circ}$.

<!-- -->

a.  Draw and label a triangle with Rebecca, Sheldon, and the tree at its vertices to depict the situation.
b.  What is the distance between Rebecca and Sheldon to the nearest metre?
c.  What are the interior angles in the triangle formed by Rebecca, Sheldon, and the tree to one decimal place of precision?

## The Cosine Law

### Explore This 1

#### Description

For a right-angled triangle, the Pythagorean Theorem states $a^{2}+b^{2}=c^{2}$ where $a$ and $b$ are the legs, and $c$ is the hypotenuse of the triangle. What happens to this relationship if the right angle is made acute?

To begin with, consider $\triangle ABC$ below, with $\angle C=90^{\circ}$, $a=6$, $b=3$, and $c=6.71$

![](../../../assets/cemc/measurement-geometry-and-trigonometry/8b7647d7-XT1.png)

Observe that

$$
a^2+b^2=45
$$

$$
c^2=45
$$

Therefore $a^2+b^2=c^2$.

Now consider acute $\triangle ABC$ below, formed by moving vertex $A$ to the right. Now $a=6$, $b=3.49$, and $c=5.2$

![](../../../assets/cemc/measurement-geometry-and-trigonometry/1672fa54-XT1_2.png)

Observe that

$$
a^2+b^2\approx48.2
$$

$$
\begin{align*} c^2&\approx27\\ c^2&\lt a^2+b^2 \end{align*}
$$

Consider another acute triangle $\triangle ABC$. In this case, $a=6$, $b=2.6$, and $c=6.16$

![](../../../assets/cemc/measurement-geometry-and-trigonometry/dd8c1d31-XT1_3.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

Observe that

$$
a^2+b^2\approx42.76
$$

$$
\begin{align*} c^2&\approx37.9\\ c^2&\lt a^2+b^2 \end{align*}
$$

#### Interactive Version

[Pythagorean Theorem and Acute Triangles](https://ggbm.at/n6j7wsp3)

### Explore This 1 Summary

In this activity, you may have observed that when $\angle C \lt 90^{\circ}$, the sum $a^2 + b^2$ is always greater than $c^2$.

![Triangle ABC with angle C=60 degrees, and side a=5.0, side b=4.0, side c=4.6](../../../assets/cemc/measurement-geometry-and-trigonometry/66771979-XT1Summ.svg)

<!-- -->

-   $a^2+b^2 = 41$
-   $c^2 = 21.16$

We can capture this observation with the equation

$$
c^2 = a^2 + b^2 - d
$$

where $d \gt 0$ and quantifies how the relationship between the side lengths in an acute triangle deviates from the Pythagorean Theorem.

**Note:**

<!-- -->

-   $d$ must depend on $\angle C$.
-   $d$ must be zero when $\angle C$ is a right angle to get back the Pythagorean Theorem .

Let's explore this idea more precisely and derive an exact expression for the quantity $d$. In doing so, we'll arrive at the **cosine law**.

### Derivation of the Cosine Law

Consider the acute triangle $\triangle ABC$.

![Acute triangle ABC has side lengths labelled a, b, c with angle C noted.](../../../assets/cemc/measurement-geometry-and-trigonometry/e64353dc-DerivCosineLaw-1.svg)

Our goal is to determine an equation for the square of the side length $c$ in terms of the other side lengths and the interior angle $\angle C$.

Let us begin by constructing the altitude of $\triangle ABC$ from vertex $A$ to side $BC$ at a new point, $D$. This serves to split our acute triangle into two right angled triangles, $\triangle ACD$ and $\triangle ABD$, sharing the side $AD$. Let's label this shared side $h$ since it can be viewed as the height of $\triangle ABC$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/d51884de-DerivCosineLaw-2.svg)

Now consider the right angle triangle $\triangle ACD$ with hypotenuse length $b$. What is the length of the adjacent side in this triangle?

![Triangle ABC with height h from angle A to BC, forming a right angle at point D. Angle C had adjacent side CD.](../../../assets/cemc/measurement-geometry-and-trigonometry/427b7ea7-DerivCosineLaw-3.svg)

Recall, the cosine ratio relates the adjacent and hypotenuse side lengths, that is, $\cos(C)$ is equal to the adjacent side length divided by the hypotenuse $b$. Rearranging this equation, we find:

$\cos(C) = \dfrac{\text{adj}}{b} \quad \implies \quad \text{adj} = b \cos(C)$

![Right triangle with AC with b as the hypotenuse, h as the height and adjacent side CD = bcos(C)](../../../assets/cemc/measurement-geometry-and-trigonometry/005e4ba5-DerivCosineLaw-8.svg)

It follows that the base of $\triangle ABD$ has length $a - b\cos(C)$, since the two right-angled triangle bases must sum to $a$.

![Right triangle ADB with hypotenuse AB equals c, and legs h (the height) and adjacent side equals a minus bcos(C)](../../../assets/cemc/measurement-geometry-and-trigonometry/65bc4aed-DerivCosineLaw-7.svg)

Applying the Pythagorean theorem in $\triangle ABD$ now gives the following expression:

$c^2 = (a-b\cos(C))^2 + h^2$

We can also apply the Pythagorean theorem to $\triangle ACD$ to obtain an expression for $h^2$ as the difference between the square of the hypotenuse and the square of the base. Specifically,

$h^2 = b^2 - \left(b \cos(C) \right)^2$

Using this result, to replace $h^2$ in the equation for $c^2$, we find

$$
c^{2}=(a-b \cos (C))^{2}+b^{2}-(b \cos (C))^{2}
$$

Expanding the right hand side,

$$
\begin{align*} c^{2}&=a^{2}-2 a b \cos (C)+(b \cos (C))^{2}+b^{2}-(b \cos (C))^{2}\\ c^{2}&=a^{2}+b^{2}-2 a b \cos (C) \end{align*}
$$

This expression for $c^2$ is known as the cosine law.

### The Cosine Law

Let's give a more precise statement of our results.

!!! info ""

    Cosine Law

    Let $a$, $b$, and $c$ be the lengths of the sides of an acute triangle opposite to vertices $A$, $B$, and $C$ respectively.

    The cosine law states that

    $c^2 = a^2 + b^2 - 2ab\cos(C)$

    ![Triangle ABC has side AB marked c, BC marked a, and AC marked b. Angle C is marked.](../../../assets/cemc/measurement-geometry-and-trigonometry/963c58de-TheCosineLaw.svg)

This law is sometimes also called the law of cosines.

Note, the cosine law can be applied using any vertex as a reference point. For example, using the vertex $A$ as a reference point, we would have $a^2 = b^2 + c^2 - 2bc\cos(A)$. This means that there are three variations of the cosine law for a single triangle:

<!-- -->

1.  $a^2 = b^2 + c^2 - 2bc\cos(A)$
2.  $b^2 = a^2 + c^2 - 2ac\cos(B)$
3.  $c^2 = a^2 + b^2 - 2ab\cos(C)$

In each case, though, the basic form of the law remains unchanged. In particular, the angle inside the cosine is the one opposite to the side length that appears squared on the left side of the equation. And the two side lengths multiplying the cosine along with a factor of $-2$ are those that appear squared on the right side of the equation.

Let's look at an example of what the cosine law can do.

### Example 1

!!! info ""

    Determine the length $c$ in $\triangle ABC$.

    ![Triangle ABC has side lengths AB is c, BC is 8, and AC is 5. Angle C is 60 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/4e6795d8-Ex1.svg)

??? success "Solution"

    We are given the following information about $\triangle ABC$.

    <!-- -->

    -   $a=8$
    -   $b=5$
    -   $\angle C = 60^\circ$

    Let's try to use the sine law first to solve this problem. Using the sine law, we can relate side lengths $a$ and $c$ to angles $A$ and $C$ as follows

    $$
    \frac{\sin(A)}{a} = \frac{\sin(C)}{c}
    $$

    Rearranging to solve for side length $c$

    $$
    \frac{\sin(A)}{a} = \frac{\sin(C)}{c} \quad \implies \quad c = \frac{\sin(C)}{\sin(A)} \cdot a
    $$

    Since we do not know $\angle A$, we cannot solve for $c$.

    The sine law does not help since we do not have an opposing angle-side pair.

    We would encounter the same problem if we tried to use the sine law with side $b$ instead of side $a$. Simply put, the sine law cannot be used here because the one angle we are given is not opposite to either of the two side lengths that we are given.

    On the other hand, the cosine law is well-suited to this problem. Recall:

    $c^2$

    $= a^2 + b^2 - 2ab\cos(C)$

    Plugging in the values of side lengths $a$ and $b$ and the angle $C$, we find with a bit of work that $c^2=49$:

    $c^2$

    $= 8^2 + 5^2 - 2(8)(5)\cos(60^{\circ})$

    $= 64 + 25 - 80(0.5)$

    $=49$

    Note, in the second line we used the fact that $\cos(60^{\circ})=0.5$.

    Taking the positive square root, since $c$ is a length, we find

    $$
    c = 7
    $$

    Therefore, length of side $c$ is equal to $7$ units.

### Check Your Understanding 1

#### Question

Determine the value of $b$ in triangle $A B C .$ Round answer to one decimal place of precision.

![Triangle ABC. a=25.2; c=36.2; angle B=51 degrees. Side b is the desired unknown.](../../../assets/cemc/measurement-geometry-and-trigonometry/f7f6b53b-CYU1.png)

??? success "Answer"

    The value of $b$ is $28.2$

    **Feedback**

    From the diagram, we see

    $$
    a=25.2, \quad c=36.2, \quad \angle B=51^{\circ}
    $$

    The cosine law written to include $\angle B$ gives

    $$
    \begin{align*} b^{2}=a^{2}+c^{2}-2 a c \cos (B) \quad \Rightarrow \quad b&=\sqrt{a^{2}+c^{2}-2 a c \cos (B)} \\ &=\sqrt{(25.2)^{2}+(36.2)^{2}-2(25.2)(36.2) \cos \left(51^{\circ}\right)} \\ & \approx 28.2 \end{align*}
    $$

    Therefore, the value of $b$ is $28.2$.

    Let's see now how the cosine law can also be used to solve for an interior angle in an acute triangle.

### Example 2

!!! info ""

    Determine $\angle C$ in $\triangle ABC$ to one decimal place of precision.

    ![Triangle ABC has side lengths AB is 8, BC is 9, and AC is 6.](../../../assets/cemc/measurement-geometry-and-trigonometry/82a73169-Ex2.svg)

??? success "Solution"

    We are given the three side lengths of the triangle but no angles, so we cannot use the sine law. However, the cosine law can be written to include $\angle C$. And by rearranging the terms in this form of the cosine law and then dividing through by $2ab$, we arrive at an expression for $\cos(C)$ in terms of the 3 side lengths of the triangle. In particular:

    $c^2$

    $=a^2+b^2-2ab\cos(C)$

    $c^2+2ab\cos(C)$

    $=a^2+b^2$

    Add $2ab\cos(C)$ to both sides

    $2ab\cos(C)$

    $=a^2+b^2-c^2$

    Subtract $c^2$ from both sides

    $\cos(C)$

    $=\dfrac{a^2+b^2-c^2}{2ab}$

    Divide both sides by $2ab$

    Substituting the side lengths $a = 9$, $b=6$, and $c=8$, we find

    $$
    \begin{align*} \cos(C) &= \frac{a^2 + b^2 - c^2}{2ab} = \frac{9^2 + 6^2 - 8^2}{2(9)(6)} = \frac{53}{108} \end{align*}
    $$

    Using the inverse cosine operation, we determine the angle corresponding to this cosine ratio.

    $$
    \begin{align*} \angle C &= \cos^{-1} \left( \frac{53}{108} \right) \approx 60.6^{\circ} \end{align*}
    $$

    Therefore, $\angle C$ is approximately equal to $60.6^{\circ}$.

### Check Your Understanding 2

#### Question

Determine $\angle A$ in triangle $A B C$. Round answer to one decimal place.

![Triangle ABC. a=18.9; b=28.6; c=31.3. Angle A is the desired unknown.](../../../assets/cemc/measurement-geometry-and-trigonometry/586064ee-CYU2.png)

??? success "Answer"

    $\angle A$ is approximately $36.4^{\circ}$.

    **Feedback**

    From the diagram, we see

    $$
    a=18.9, \quad b=28.6, \quad c=31.3
    $$

    We use the cosine law in a form that includes $\angle A$.

    $$
    \begin{align*} a^{2}=b^{2}+c^{2}-2 b c \cos (A) \implies \cos(A) &=\frac{b^{2}+c^{2}-a^{2}}{2 b c} \\ &=\frac{(28.6)^{2}+(31.3)^{2}-(18.9)^{2}}{2(28.6)(31.3)} \\ & \approx 0.8046 \end{align*}
    $$

    Applying the inverse cosine operation, we find

    $$
    \angle A \approx \cos ^{-1}(0.8046) \approx 36.4^{\circ}
    $$

    Therefore, $\angle A$ is approximately $36.4^{\circ} .$

## Applications of the Cosine Law

### Solving Triangles With the Cosine Law

We have now seen how to use the cosine law to solve for an unknown side length or angle in an acute triangle. It is often possible to use the cosine law to determine all of the side lengths and interior angles of an acute triangle. This can be done for two general cases.

**Case 1: Given two sides and the contained angle**

The first case occurs when we are given two side lengths and the contained angle. In this case, we would use the cosine law to determine the third side length.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/efca29e3-Case1-4.svg)

<!-- -->

1.  Use the cosine law to determine the third side length.
2.  Use the sine (or cosine) law to determine a second interior angle.
3.  Use angle sum of $180^{\circ}$ to determine the final angle.

**Case 2: Given all three sides**

The second case occurs when we are given all three side lengths but no interior angles. For this case, we begin by using the cosine law to determine any one interior angle. Next, we use the sine law to determine a second interior angle. Lastly, with two interior angles known, we solve for the third angle.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/b4ce9675-Case2-4.svg)

<!-- -->

1.  Use the cosine law to determine an interior angle.
2.  Use the sine (or cosine) law to determine a second interior angle.
3.  Use angle sum of $180^{\circ}$ to determine the final angle.

### Example 3

!!! info ""

    Determine all interior angles of $\triangle DEF$ correct to one decimal place.

#### ![Triangle DEF has side lengths e equal 4.3, d equal 6.8, and f equal 5.8.](../../../assets/cemc/measurement-geometry-and-trigonometry/8a32c757-Ex3-1.svg)

??? success "Solution"

    Let's begin by using the cosine law to determine an interior angle of $\triangle D E F$. We'll find $\angle D$. But we could just as easily start by finding $\angle E$ or $\angle F$.

    To find $\angle D$, we first write down the cosine law in such a way that the $\angle D$ appears in the equation so that we can solve for it later. By comparing to our definition, this suggests that we replace the $c$'s with $d$'s and $a$ and $b$ with $e$ and $f$ to give us

    $c^2 = a^2 + b^2 - 2ab \cos(C) ~ \rightarrow ~ d^2 = e^2 + f^2 - 2 e f \cos(D)$

    Next, we rearrange to get an expression for $\cos(D)$.

    $$
    \cos(D)=\dfrac{e^2 + f^2 - d^2}{2 e f}
    $$

    Substituting in the side lengths, we find that $\cos(D)$ is approximately equal to $0.1181$

    $$
    \begin{align*} \cos(D)&=\dfrac{(4.3)^2 + (5.8)^2 - (6.8)^2}{2(4.3)(5.8)}\\ &\approx 0.1181\\ \end{align*}
    $$

    Using the inverse cosine operation on our calculators, we determine the angle corresponding to this cosine ratio.

    $$
    \angle D = \cos^{-1} (0.1181) \approx 83.22^{\circ}
    $$

    Therefore, $\angle D$ is approximately $83.22^\circ$.

    ![Angle D is 83.22 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/d1cff273-Ex3-2.svg)

    Note, we keep four significant digits of precision to avoid round off errors in our final answer.

    We must now use either the cosine law again, or the sine law, to solve for a second interior angle. Using the sine law typically involves fewer steps. So let's do that to solve for $\angle E$.

    $$
    \dfrac{\sin (D)}{d}=\dfrac{\sin (E)}{e}
    $$

    Since we know side lengths $d$ and $e$, and $\angle D$, we use the sine law in the following form

    $$
    \sin (E) =\dfrac{e}{d} \cdot \sin (D)
    $$

    Substituting in known quantities, we find that $\sin(E)$ is roughly equal to $0.6279$.

    $$
    \begin{align*} \sin (E) &=\dfrac{4.3}{6.8}\cdot \sin \left(83.22^{\circ}\right) \\ & \approx 0.6279 \end{align*}
    $$

    The angle corresponding to this sine ratio can be determined using the inverse sine operation. We find that a sine ratio of $0.6279$ corresponds to a measure of roughly $38.90^{\circ}$ for $\angle(E)$.

    $\begin{aligned} \angle E = \sin^{-1}(0.6279) \approx 38.90^{\circ} \end{aligned}$

    ![Angle E is 38.90 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/84e164ea-Ex3-3.svg)

    To determine the final angle, we use the fact that the sum of the three interior angles must be $180^{\circ}$. Or equivalently

    $\begin{aligned} \angle F &=180^{\circ}-\angle D - \angle E\\ &= 180^{\circ} - 83.22^{\circ} - 38.90^{\circ}\\ &= 57.88^{\circ} \end{aligned}$

    In summary, we have found

    $\begin{aligned} \angle D &\approx 83.2^\circ\\ \angle E &\approx 38.9^\circ\\ \angle F &\approx 57.9^\circ \end{aligned}$

    ![Angle F is 57.88 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/424a3f60-Ex3-4.svg)

### Check Your Understanding 3

#### Question

Determine the interior angles of $\triangle A B C .$ Round angles to one decimal place of accuracy.

![Triangle ABC has sides a=27.6; b=24.5; c=21.1](../../../assets/cemc/measurement-geometry-and-trigonometry/62f6e777-CYU3.png)

??? success "Answer"

    <!-- -->

    -   $\angle A$ is $74.1^{\circ}$
    -   $\angle B$ is $58.6^{\circ}$
    -   $\angle C$ is $47.3^{\circ}$

    **Feedback**

    We begin by using the cosine law to determine $\angle A$.

    $$
    \begin{align*} \cos (A) &=\frac{b^{2}+c^{2}-a^{2}}{2 b c} \\ &=\frac{24.5^{2}+21.1^{2}-27.6^{2}}{2(24.5)(21.1)} \\ &=0.2743 \ldots \end{align*}
    $$

    Therefore, $\angle A=\cos ^{-1}(0.2743 \ldots) \approx 74.1^{\circ}$.

    Next, we use the sine law to determine $\angle B$.

    $$
    \begin{align*} \sin (B) &=\frac{b}{a} \cdot \sin (A) \\ &=\frac{24.5}{27.6} \cdot 0.9616 \ldots \\ &=0.8536 \ldots \end{align*}
    $$

    Therefore, $\angle B=\sin ^{-1}(0.8536 \ldots) \approx 58.6^{\circ}$.

    Finally, we determine $\angle C$ using the fact that the three angles sum to $180^{\circ} .$

    $$
    \angle C=180^{\circ}-\angle A-\angle B \approx 47.3^{\circ}
    $$

    In summary, we have found

    $$
    \angle A \approx 74.1^{\circ}, \quad \angle B \approx 58.6^{\circ}, \quad \angle C \approx 47.3^{\circ}
    $$

### Try This Revisited

!!! info ""

    Rebecca and Sheldon both observe lightning strike a tree from separate locations. By timing the delay between the lightning strike and the thunder, Rebecca determines that she is $450$ metres from the tree while Sheldon determines that he is $510$ metres from the tree. The angle between Rebecca and Sheldon as viewed from the tree is $35.5^{\circ}$.

    <!-- -->

    a.  Draw and label a triangle with Rebecca, Sheldon, and the tree at its vertices to depict the situation.
    b.  What is the distance between Rebecca and Sheldon to the nearest metre?
    c.  What are the interior angles in the triangle formed by Rebecca, Sheldon, and the tree to one decimal place of precision?

#### Solution — Part A

<!-- -->

a.  Let's draw and label a triangle, $\triangle ABT$, using the locations of Rebecca ($A$), Sheldon ($B$), and the tree ($T$) as the vertices.

    ![Triangle ATB. Side b=450. Side a=510.](../../../assets/cemc/measurement-geometry-and-trigonometry/e403945f-TTR.svg)

    From the question, we know

    <!-- -->

    a.  $a=510$
    b.  $b = 450$
    c.  $\angle T = 35.5^\circ$

#### Solution — Part B

<!-- -->

b.  We can determine the distance between Rebecca and Sheldon, $t$, using the cosine law.

    $\begin{aligned} t^2 &= a^2 + b^2 - 2 a b \cos(T) \\ t &= \sqrt{(510)^2 + (450)^2 - 2(510)(450)\cos(35.5^{\circ})} \\ t & \approx 298.2\end{aligned}$

    Therefore, the distance between Rebecca and Sheldon is approximately $298$ metres.

#### Solution — Part C

<!-- -->

c.  We have all three side lengths and one interior angle. We can use the sine or cosine law to determine a second interior angle. Let's see how we would find $\angle A$ using both approaches for comparison.

    **Method 1: Using the sine law to find $\angle A$.**

    By the sine law, we know that

    $$
    \frac{\sin(A)}{a} = \frac{\sin(T)}{t}
    $$

    Rearranging and substituting in known values, we have

    $$
    \begin{align*} \sin(A) &= \frac{a}{t} \cdot \sin(T) \\&= \frac{510}{298.2} \cdot \sin(35.5^{\circ}) \\&\approx 0.9932 \end{align*}
    $$

    Using the inverse sine operation, we find

    $\angle A \approx \sin^{-1} \left( 0.9932 \right) \approx 83.3^{\circ}$

    **Method 2: Using the cosine law to find $\angle A$.**

    By the cosine law, we have

    $$
    a^2 = b^2 + t^2 - 2 b t \cos(A)
    $$

    Rearranging and substituting in known values, we have

    $$
    \begin{align*} \cos(A) &= \frac{b^2 + t^2 - a^2}{2bt} \\ & = \frac{(450)^2 + (298.2)^2 - (510)^2}{2 (450) (298.2)} \\ & \approx 0.1167 \end{align*}
    $$

    Using the inverse cosine operation, we find

    $\angle A \approx \cos^{-1} \left( 0.1167 \right) \approx 83.3^{\circ}$

    As one would hope, both methods yield the same value for $\angle A$ with the sine law method involving fewer computations. This is why the sine law is our go-to method when both approaches would work.

    The final angle, $\angle B$, can be determined using the fact that the interior angles must sum to $180^{\circ}$.

    $$
    \begin{align*} \angle B& = 180^{\circ} -\angle A -\angle T \\ & \approx 180^{\circ} - 35.5^{\circ} - 83.3^{\circ} \\ & = 61.2^{\circ} \end{align*}
    $$

    Therefore, the interior angles $\angle A$, $\angle B$, and $\angle T$ are approximately equal to $83.3^{\circ}$, $61.2^{\circ}$, and $35.5^{\circ}$ respectively.

### Check Your Understanding 4

#### Question

A drone flies at a constant height in a straight line for $29.3$ metres, it then turns to the right such\
that its new path makes an angle of $49^{\circ}$ with its original path. It follows this new path in a\
straight line for $34.1$ metres.

<!-- -->

a.  How far is the drone from its starting location?
b.  If the drone flies in a straight line back to its starting location, what angle does this return path make with its original path?

??? success "Answer"

    <!-- -->

    a.  The drone is $26.6$ metres from its starting location.
    b.  The return path makes an angle of $75^{\circ}$ with its original path.

    **Feedback**

    Let's label the starting location of the drone with the point $A,$ the location where it makes its\
    first turn with point $B$ , and the point where it turns to head back to the start as point $C .$ These\
    three points form $\triangle A B C$ and, from the question, we know the following information.

    $$
    a=34.1 \quad c=29.3, \quad \angle B=49^{\circ}
    $$

    ![Triangle ABC. a=34.1; c=29.3; angle B=49 degrees. Side b is the desired unknown.](../../../assets/cemc/measurement-geometry-and-trigonometry/a5d5393b-CYU4.png)

    <!-- -->

    a.  We wish to determine the length of side $b .$ We can do this with the cosine law.

        $$
        \begin{align*} b^{2}=a^{2}+c^{2}-2 a c \cos (B) \quad \Rightarrow\quad b&=\sqrt{a^{2}+c^{2}-2 a c \cos (B)} \\ &=\sqrt{(34.1)^{2}+(29.3)^{2}-2(34.1)(29.3) \cos \left(49^{\circ}\right)} \\ & \approx 26.6 \end{align*}
        $$

        Therefore, the drone is approximately $26.6$ metres from its starting location.

    b.  The angle at vertex $A$ represents the angle between the original and return paths. We can determine this angle with either the sine or cosine law. Let's use the sine law in the following form since we know $a, b,$ and $\angle B$.

        $$
        \dfrac{\sin (A)}{a}=\dfrac{\sin (B)}{b}
        $$

        Rearranging and substituting in known values, we determine the sine ratio corresponding to $\angle A .$

        $$
        \sin (A)=\dfrac{a}{b} \cdot \sin (B)=\dfrac{34.1}{26.6} \cdot \sin \left(49^{\circ}\right)=0.965 \ldots
        $$

        The inverse sine operation gives us the angle corresponding to this sine ratio.

        $$
        \angle A=\sin ^{-1}(0.965 \ldots) \approx 75^{\circ}
        $$

        Therefore, the angle between the original and return path is roughly $75^{\circ} .$

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, we learned the following:

    <!-- -->

    -   For an acute triangle $ABC$, the cosine law states:

        ![Triangle ABC has side lengths a, b, and c. Angle c is marked.](../../../assets/cemc/measurement-geometry-and-trigonometry/3ad48e89-TheCosineLaw.svg)

        $c^2 = a^2 + b^2 - 2 a b \cos(C)$

    -   The cosine law can be rearranged to give an expression for the cosine ratio of an angle.

        $\cos(C) = \dfrac{a^2 + b^2 - c^2}{2ab}$

        The inverse cosine operation can then be used to determine $\angle C$ in this expression.

    -   The cosine law can be used to determine all unknown sides and angles in an acute triangle if either of the following statements are true:

        <!-- -->

        1.  We are given two side lengths and the contained angle.

            ![](../../../assets/cemc/measurement-geometry-and-trigonometry/c90dc64d-Case1.svg)

            In this case, we would apply the cosine law to determine the unknown side length, use the sine law to determine a second angle, and then solve for the final angle.

        2.  We are given all three side lengths.

            ![](../../../assets/cemc/measurement-geometry-and-trigonometry/89d97bb4-Case2.svg)

            In this case, we would apply the cosine law to determine one angle, use the sine law to determine a second angle, and then solve for the final angle.

### Take It With You

In $\triangle ABC$, the cosine law can be used to show that $\angle A \approx 48.5^{\circ}$.

![Triangle ABC has angle A equal approximately 48.5, side AB is 16, side BC is 12, and side AC is 10.](../../../assets/cemc/measurement-geometry-and-trigonometry/cd5fdb8e-TIWY.svg)

<!-- -->

1.  Use the sine law to determine $\angle C$ to the nearest degree.
2.  Use the cosine law to determine $\angle C$ to the nearest degree.

Why do you get two different answers? Which answer is correct?

## Explore This 1

### Explore This 1

#### This review item is taken from* The Cosine Law.

<div class="applet" style="aspect-ratio: 800 / 500"><iframe src="https://www.geogebra.org/material/iframe/id/n6j7wsp3/width/800/height/500/border/ffffff/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/n6j7wsp3)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/n6j7wsp3#](https://ggbm.at/n6j7wsp3)</small>

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* The Cosine Law.

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* The Cosine Law.

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Applications of the Cosine Law.

## Check Your Understanding 4

### Check Your Understanding 4

#### This review item is taken from* Applications of the Cosine Law.

## Exercises

1.  Consider the following triangle, $\triangle JKL$.

    ![The side opposite angle K is lower case k, the side opposite angle L is lower case l, and the side opposite angle J is lower case j.](../../../assets/cemc/measurement-geometry-and-trigonometry/6b662f05-Q1.svg)

    <!-- -->

    a.  Suppose side lengths $k$ and $\ell$ and $\angle J$ are known. Use the cosine law to write an equation that could be used to solve for the square of side length $j$.
    b.  Suppose all three side lengths of $\triangle JKL$ are known. Use the cosine law to write an equation that could be used to solve for the cosine of $\angle K$.

2.  <!-- -->

    a.  Explain why the cosine law (and not the sine law) must be used when solving a triangle if the only known measures of the triangle are its three side lengths.
    b.  Explain why neither the sine law nor the cosine law can help you solve a triangle when the only known measures are its three angles.

3.  Luisa would like to determine the width of a pond. Starting on one side of the pond, she walks $410$ metres in a straight line to a rock sitting some distance in front of the pond. From here she turns and walks $290$ metres in a straight line and arrives at the other end of the pond. Her path walking towards the rock made an angle of $75^{\circ}$ with her path walking away from the rock.

    ![The distance across the pond is unknown.](../../../assets/cemc/measurement-geometry-and-trigonometry/b892fa91-Q3.svg)

    Determine the width of the pond to the nearest ten metres.

4.  A golf ball sits directly west of the hole which is in the centre of a circular green with diameter $18$ metres. A distance of $130$ metres separates the ball from both the northernmost and southernmost points on the green.

    ![The angle between the ball and the northernmost and southernmost points of the green is marked. A compass rose showing north, east, south, and west is given.](../../../assets/cemc/measurement-geometry-and-trigonometry/063a9ba7-Q4-1.svg)

    Within what angle (to the nearest degree) must the golfer hit the ball in order for it to have a chance of landing on the green?

5.  Bianca and Clinton are fishing together on a calm lake when they both get their hooks caught in the same spot on something at the bottom of the lake. Bianca has let out $3.1$ metres of line and estimates that her fishing line makes an angle of $58^{\circ}$ with the horizontal. If the tips of their rods are at the same height but $3.8$ metres apart horizontally, then how much line has Clinton let out to the nearest tenth of a metre?

    [:material-image-outline: Figure: Two people on opposite sides of a fishing boat with a pole out of the water. The lines each look like they go under boat. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT3/MT3-06/MT3-06-EAS/Q5.svg){ .figure-link }

    <small>Source: Fishing - Dynamic Graphics/Dynamic Graphics Group/Getty Images</small>

6.  A regular pentagon is inscribed in a circle with radius $7.0$ cm. What is the perimeter of the pentagon to the nearest tenth of a centimetre? (Hint: Imagine splitting up the pentagon into a group of five congruent triangles.)

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/9de7ff03-Q6-1.svg)

7.  A class activity requires students to construct an isosceles triangle using a $10$ metre piece of string. The instructions say that at least one side must be exactly $3$ metres long and that the entire string must be used. Terry and Dion each complete the activity successfully, but their triangles are not congruent. To the nearest tenth of a degree, find the measure of all of the angles in each of their constructions.

8.  Two boats, the *Albatross* and the *Barracuda*, leave port at the same time. The *Albatross* travels in a direction $40^{\circ}$ east of north at $20$ km/h. The *Barracuda* travels in a direction $64^{\circ}$ east of south at $25$ km/h. To the nearest kilometre, how far apart are the boats after two hours?

??? success "Answers"

    1.  <!-- -->

        a.  $j^2 = k^2 + \ell^2 - 2k\ell\cos(J)$
        b.  $\cos(K) = \dfrac{j^2 + \ell^2 - k^2}{2j\ell}$

    2.  Answers may vary. Please see solutions.

    3.  $440$ m

    4.  $8^{\circ}$

    5.  $3.4$ m

    6.  $41.1$ cm

    7.  One triangle will have one side length equal to $3$ metres and two side lengths equal to $3.5$ metres. This triangle will have one angle equal to roughly $50.8^{\circ}$ and the other two angles equal to roughly $64.6^{\circ}$.

        The other triangle will have two side lengths equal to $3$ metres and the last side length equal to $4$ metres. This triangle will have one angle equal to roughly $83.6^{\circ}$ and the other two angles equal to roughly $48.2^{\circ}$.

    8.  $56$ km

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  The sine law requires that we know the values of at least one opposing angle-side pair. This means that without any angles, we cannot use the sine law. On the other hand, the cosine law relates the three side lengths and one angle. Hence, we can substitute three known side lengths into the cosine law to solve for any one angle to begin the process of solving the triangle.
        b.  Recall that there are infinitely many similar triangles that share the same three interior angles. In other words, specifying the angles determines its shape but not its size. As such, there is no trigonometric tool that would determine the side lengths. At best, we could determine the ratio of any pair of side lengths.

    3.  There is no solution provided for this question.

    4.  Let's label the location of the ball by $B$, the northernmost point on the green by $N$, and the southernmost point on the green by $S$. These three points form an isosceles triangles whose side lengths are given by

        <!-- -->

        -   $b = 18$, and
        -   $n = s = 130$.

        The following diagram depicts the situation.

        ![Angle NBS is marked. A compass rose is given showing the direction for north, east, south, and west.](../../../assets/cemc/measurement-geometry-and-trigonometry/ec3c744b-Q4-2.svg)

        Our goal is to determine $\angle B$. Since we do not know any angles in $\triangle BNS$, we cannot use the sine law. However, we can use the cosine law since it relates the three side lengths of a triangle to one angle.

        Writing out the cosine law to include $\angle B$, we have

        $$
        b^2 = n^2 + s^2 - 2 n s \cos(B)
        $$

        This can be rearranged to give the following equation for $\cos(B)$.

        $$
        \cos(B) = \frac{n^2 + s^2 - b^2}{2ns}
        $$

        Substituting in the values of the side lengths, we find

        $$
        \begin{align*} \cos(B) = \frac{(130)^2 + (130)^2 - (18)^2}{2(130)(130)} = \frac{33~476}{33~800} \approx 0.9904 \end{align*}
        $$

        Using the inverse cosine operation, we now determine $\angle B$.

        $$
        \angle B \approx \cos^{-1}(0.9904) \approx 7.946^{\circ}
        $$

        Therefore, the golfer must hit the ball within an angle of roughly $8^{\circ}$. (Note that this does not guarantee that the ball will come to a stop on the green, only that it will be hit in the correct direction.)

    5.  There is no solution provided for this question.

    6.  We begin by drawing line segments connecting each vertex of the pentagon to the centre of the circle. This divides the pentagon up into five congruent isoceles triangles.

        ![](../../../assets/cemc/measurement-geometry-and-trigonometry/646e84c0-Q6-2.svg)

        Each of these triangles has two side lengths of $7.0$ cm containing an angle equal to $72^{\circ}$ (one-fifth of $360^{\circ}$). Let us label the unknown side length in one of these triangles by $c$.

        ![](../../../assets/cemc/measurement-geometry-and-trigonometry/898e952f-Q6-3.svg)

        We can use the cosine law to solve for $c$.

        $$
        c = \sqrt{(7.0)^2 + (7.0)^2 - 2(7.0)(7.0)\cos(72^{\circ})} \approx 8.2290
        $$

        This gives us the length of one edge of the pentagon. To get the full perimeter we multiply this value by $5$.

        $$
        \text{Perimeter} = 5\cdot c \approx 41.145
        $$

        Therefore, the perimeter of the pentagon is approximately $41.1$ cm.

    7.  There is no solution provided for this question.

    8.  Let us begin by drawing a diagram. We will label the location of the *Albatross* by $A$, the *Barracuda* by $B$, and the port by $P$.

        ![AP makes an angle of 40 degrees with the north direction. BP makes an angle of 64 degrees with the south direction. Line AB is marked as unknown.](../../../assets/cemc/measurement-geometry-and-trigonometry/022aa44b-Q8.svg)

        The distance separating each boat from the port at the two hour mark can be calculated based on their individual speeds.

        $AP = (20\text{ km/h})(2\text{ h}) = 40\text{ km}$

        and

        $BP = (25\text{ km/h})(2\text{ h}) = 50\text{ km}$

        The angle contained by the line segments $AP$ and $BP$ can also be determined using the fact that it will be supplementary to the sum of $40^{\circ}$ and $64^{\circ}$.

        $\angle P = 180^{\circ} - (40^{\circ} + 64^{\circ}) = 76^{\circ}$

        Our goal is to determine how far apart the two boats are at the two hour mark. This is equivalent to finding the length of $AB$ in the triangle formed by the points $A$, $B$, and $P$. This can be done using the cosine law since we know two side lengths and the contained angle.

        Writing out the cosine law to include $\angle APB$, we have

        $AB^2 = AP^2 + BP^2 - 2(AP)(BP)\cos(\angle APB)$

        Substituting in known values, we find

        $AB^2 = (40)^2 + (50)^2 - 2(40)(50)\cos( 76^{\circ}) \approx 3132$

        Taking the positive square root since this is a length, we get

        $$
        AB \approx 56.0
        $$

        Therefore, the boats will be roughly $56$ kilometres apart after two hours.
