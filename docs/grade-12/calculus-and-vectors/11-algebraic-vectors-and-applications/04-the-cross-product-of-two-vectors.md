---
title: "The Cross Product of Two Vectors"
source: "https://courseware.cemc.uwaterloo.ca/11/29/assignments/54"
course: "Calculus and Vectors"
---

# The Cross Product of Two Vectors

## Lesson Part 1

### Orthogonal Vectors in $3$ Dimensions

Considering vectors in $3$ dimensions allows for the possibility of a vector being mutually orthogonal to two other non-collinear vectors. This is not possible in $2$ dimensions. Can you confirm that for yourself? Consider two vectors in a plane, you're looking for a third vector that is mutually perpendicular to those two, and the two are not parallel. Yeah, that's not going to be possible in two dimensions.

The cross product of two $3$-dimensional vectors, $\vec{a}$ and $\vec{b}$, gives us a third vector, $\vec{a}\times\vec{b}$, which is orthogonal to both $\vec{a}$ and $\vec{b}$.

If either $\vec{a}$ or $\vec{b}$ is $\vec{0}$ or if $\vec{a}$ and $\vec{b}$ are collinear, then their cross product produces $\vec{0}$.

The cross product is sometimes referred to as the vector product.

![](../../../assets/cemc/calculus-and-vectors/815f62dc-crossproduct.png)

Given any two vectors $\vec{a}=(a_1,a_2,a_3)$ and $\vec{b}=(b_1,b_2,b_3)$, find a vector that is orthogonal to both $\vec{a}$ and $\vec{b}$.

So we can see the picture here. We have two vectors, $\vec{a}$ and $\vec{b}$, lying in a plane, as any two vectors do, any two vectors that are coplanar. And their cross product, $\vec{a} \times \vec{b}$, is the vector shown that's mutually perpendicular to both vectors $\vec{a}$ and $\vec{b}$. So what we want to do here, is we want to find the cross product. So we'll let this required vector (the cross product) be $(x,y,z)$. So our goal here is to find $x$ and $y$ and $z$ in terms of the components of vectors $\vec{a}$ and $\vec{b}$, that is the $a_1$, $a_2$, and so on.

Let the required vector be $(x,y,z)$.

If $\vec{a}$ is orthogonal to $(x,y,z)$, then

$\begin{aligned} \vec{a}\cdot (x,y,z) = 0 \implies a_1x+a_2y+a_3z =0 &&(1)\end{aligned}$

If $\vec{b}$ is orthogonal to $(x,y,z)$, then

$\begin{aligned} \vec{b}\cdot (x,y,z) = 0 \implies b_1x+b_2y+b_3z =0 && (2)\end{aligned}$

Eliminate $z$ from the two equations:

$\begin{aligned} (1) \times b_3: \quad a_1b_3x+a_2b_3y+a_3b_3z&=0 &&(3) \\ (2) \times a_3: \quad a_3b_1x+a_3b_2y+a_3b_3z&=0 && (4) \end{aligned}$

Subtracting $(4)-(3)$ gives

$\begin{aligned}(a_3b_1 - a_1b_3)x + (a_3b_2 - a_2b_3)y &= 0 \\(a_3b_1 - a_1b_3)x&=-(a_3b_2 - a_2b_3)y\\(a_3b_1 - a_1b_3)x&=(a_2b_3 - a_3b_2)y \end{aligned}$

I still have two variables left here, and I'll rearrange it so that both are in fractional form. So that is, I have $x$

as numerator and $y$ as numerator.

$$
\therefore \dfrac{x}{(a_2b_3 - a_3b_2)} = \dfrac{y}{(a_3b_1 - a_1b_3)}
$$

If we repeat the same procedure, instead multiplying equation $(1)$ by $b_1$ and equation $(2)$ by $a_1$, we may eliminate $x$ to get

$$
\dfrac{y}{(a_3b_1 - a_1b_3)} = \dfrac{z}{(a_1b_2 - a_2b_1)}
$$

Notice this equation has the left side, that is the fraction with numerator $y$, identical to the previous equation that we got with numerator $y$.

Therefore, we have

$$
\frac{x}{(a_2b_3 - a_3b_2)}=\frac{y}{(a_3b_1 - a_1b_3)} = \frac{z}{(a_1b_2 - a_2b_1)}=c
$$

for some $c\in\mathbb{R}$.

Finally, we see that since all three of them are equal, we can say that they're equal to some real number, $c$. So that allows us, then, to take any one of the components of this equation, say the fraction with numerator $x$, we set it equal to $c$, and then we get $x=c(a_2b_3 - a_3b_2)$. That gives us the $x$ component of the cross product. And similarly, we get $y$ and we get $z$.

$$
(x, y, z) = (c(a_2b_3 - a_3b_2), c(a_3b_1 - a_1b_3), c(a_1b_2 - a_2b_1))
$$

We factor the $c$ out and we finally have this vector $(x,y,z)$ that is the cross product of $a$ and $b$ in terms of the components of vectors $a$ and $b$.

$$
(x,y,z)= c(a_2b_3 - a_3b_2, a_3b_1 - a_1b_3, a_1b_2 - a_2b_1)
$$

Since any scalar multiple of $(x,y,z)$ will be orthogonal to both $\vec{a}$ and $\vec{b}$ (you can verify this by taking the dot product), we may simplify the vector above by letting $c=1$.

In fact, by definition, the cross product of $\vec{a}=(a_1,a_2,a_3)$ and $\vec{b}=(b_1,b_2,b_3)$ is exactly the vector given above when $c=1$.

Cross Product

If $\vec{a}=(a_1,a_2,a_3)$ and $\vec{b}=(b_1,b_2,b_3)$, then

$$
\vec{a}\times \vec{b} = (a_2b_3-a_3b_2,a_3b_1-a_1b_3,a_1b_2-a_2b_1)
$$

It is worth noting that, by definition, the vector, $\vec{b}\times \vec{a}$, is determined by letting $c=-1$ so that

$\begin{aligned} \vec{b} \times \vec{a} &= (a_3b_2-a_2b_3,a_1b_3-a_3b_1,a_2b_1-a_1b_2)\\ &=-(\vec{a}\times\vec{b})\end{aligned}$

### Examples

#### Example 1

Determine a vector orthogonal to $\vec{a}= (\underset{a_1}{1}, \underset{a_2}{2}, \underset{a_3}{-4})$ and $\vec{b}=(\underset{b_1}{3}, \underset{b_2}{-1}, \underset{b_3}{5})$.

??? success "Solution"

    Using the cross product formula,

    $\begin{aligned}\vec{a} \times \vec{b} &=(a_2b_3 - a_3b_2, a_3b_1 - a_1b_3, a_1b_2 - a_2b_1)\\&= \Big (2(5) - (-4)(-1), (-4)(3) - (1)(5), (1)(-1) - (2)(3) \Big) \\&= \left( 6, -17, -7 \right)\end{aligned}$

    The great thing about calculating the cross product is not that it's easy to make a mistake, it's that when you have your answer you can take the dot product of your answer, with both of the given two vectors that you began with, to find the scalar, and hopefully it's equal to $0$.

    To check our work, we take the dot product of our result with each of $\vec{a}$ and $\vec{b}$:

    $$
    (\vec{a} \times \vec{b})\cdot\vec{a} =(6, -17, -7) \cdot(1, 2, -4) = 6-34+28=0
    $$

    Sure enough, after doing this check ourselves for $(\vec{a} \times \vec{b}) \cdot \vec{a}$ we get it that it equals $0$. Similarly, when we $(\vec{a} \times \vec{b})\cdot\vec{b}$, it's also equal to $0$.

    $$
    (\vec{a} \times \vec{b})\cdot\vec{b} = (6, -17, -7) \cdot(3, -1, 5)=18+17-35=0
    $$

## Lesson Part 2

### Alternative Method of Calculating the Cross Product

The formula derived earlier, while useful, can be tedious to memorize. There is an alternative method for computing the cross product that involves writing the coordinates of $\vec{a}=(a_1,a_2,a_3)$ and $\vec{b}=(b_1,b_2,b_3)$ in an array. What we do is we write vector $\vec{a}$ twice, so that is $a_1$, $a_2$, $a_3$, and beside it we write again $a_1$, $a_2$, $a_3$. We do something similar with vector $\vec{b}$. Beneath vector $\vec{a}$, we write vector $\vec{b}$ twice in order, $b_1$, $b_2$, $b_3$, and then again.

![](../../../assets/cemc/calculus-and-vectors/57c809b6-alt_1.png)

Cross out the first and last columns.

![](../../../assets/cemc/calculus-and-vectors/db62d840-alt_2.png)

Proceed using the “down minus up” method. First draw a “down” arrow from $a_2$ to $b_3$ and determine the “down” product $a_2b_3$.

![](../../../assets/cemc/calculus-and-vectors/9a87654e-alt_3.png)

Then draw an “up” arrow from $b_2$ to $a_3$ and compute the “up” product $a_3b_2$. The $x$ component of the cross product is the value of the down product minus the up product, $a_2b_3-a_3b_2$.

![](../../../assets/cemc/calculus-and-vectors/905cc162-alt_4.png)

To determine the $y$ component of the cross product, repeat with $a_3b_1$ and $a_1b_3$.

![](../../../assets/cemc/calculus-and-vectors/3dd08ff3-alt_6.png)

Finally, to determine the $z$ component of the cross product repeat using $a_1b_2$ and $a_2b_1$.

![](../../../assets/cemc/calculus-and-vectors/5bf2d673-alt_8.png)

This is the original cross product formula! If we checked that back against our previous formula, we see that in fact we have the exact same result, except this doesn't really require us to memorize anything, which is nice. Maybe we should use this method to check the previous cross product that we calculated. Let's do that now.

Applying this method to example $1$, with $(a_1,a_2,a_3)=(1,2,-4)$ and $(b_1,b_2,b_3)=(3,-1,5)$, we get the following.

Cross out the first and last columns.

$\begin{array}{c c c c c c l c c c c c c}1 & 2 & -4 & 1 & 2 & -4 & \text{ cross out the first } & \xcancel{1} & 2 & -4 & 1 & 2 & \xcancel{-4} \\3 & -1 & 5 & 3 & -1 & 5&\text{ and last columns } &\xcancel{3} & -1 & 5 & 3 & -1 & \xcancel{5}\end{array}$

We do down products minus up, and so

$\begin{aligned}\vec{a} \times \vec{b} &=(10 - 4, -12 - 5, -1 - 6) \\&=(6, -17, -7) \end{aligned}$

as expected. Nice. That's the same result we got last time we did it. But this was pretty easy. We didn't have to memorize that formula. Nice and quick.

### Examples

#### Example 2

Find two vectors orthogonal to both $\vec{a}=(1,-3,1)$ and $\vec{b}=(0,4,-1)$.

??? success "Solution"

    Well, I know how to find one orthogonal vector. I think I'll take the cross product. Give this question a try right now.

    Setting up the array to compute the cross product

    $\begin{aligned} &\xcancel{1} \hspace{0.5cm} -3 \hspace{0.5cm} -1 \hspace{0.5cm} 1\hspace{0.5cm} -3 \hspace{0.5cm}\xcancel{1}\\ &\xcancel{0} \hspace{0.5cm} 4 \hspace{1cm} -1 \hspace{0.5cm} 0\hspace{0.7cm} 4 \hspace{0.8cm}\xcancel{-1} \end{aligned}$

    $\begin{array}{c c c c c c}\xcancel{1} & -3 & 1 & 1 & -3 & \xcancel{1} \\\xcancel{0} & 4 & -1 & 0 & 4 & \xcancel{-1}\end{array}$

    gives

    $\begin{aligned}\vec{a} \times \vec{b} &= (3 - 4, 0 + 1, 4 + 0) \\ &= (-1, 1, 4) \end{aligned}$

    I can check that by again dotting it with each of the two original vectors.

    $$
    (-1, 1, 4) \cdot (1, -3, 1) = -1 - 3 + 4 = 0
    $$

    $$
    (-1, 1, 4) \cdot (0, 4, -1) = 0 + 4 - 4 = 0
    $$

    I get $0$ in both cases. So I've definitely found a vector that is orthogonal to both $\vec{a}$ and $\vec{b}$. However, I was asked to find two orthogonal vectors. One vector orthogonal to both $\vec{a}$ and $\vec{b}$ is $(-1,1,4)$.

    Taking a scalar multiple of this vector, (say, its opposite vector) $(1,-1,-4)$ is sufficient for finding a second.

### Check Your Understanding A

#### Question

Use the cross product to find a **<u>non-zero</u>** vector orthogonal (perpendicular) to the following pair of vectors: $(-4,0,1)$ and $(4,-3,6)$

??? success "Answer"

    $(3, 28, 12)$

    **Feedback**

    Given general vectors $\vec{a}=(a_{1},\ a_{2},\ a_{3})$ and $\vec{b}=(b_{1},\ b_{2},\ b_{3})$, the cross product is calculated as follows:

    $\vec{a}\times\vec{b}=(a_{1},\ a_{2},\ a_{3})\times(b_{1},\ b_{2},\ b_{3})=(a_{2}b_{3}-a_{3}b_{2}, a_{3}b_{1}-a_{1}b_{3}, a_{1}b_{2}-a_{2}b_{1})$

    A trick to remember the cross-product formula is to use the following diagram. Setting it up is as simple as writing the components of each vector twice in two horizontal rows. We then ignore the far left and far right columns and draw diagonal lines between the components. Each pair of diagonals (forming an X) represents a component of the cross product.

    ![](../../../assets/cemc/calculus-and-vectors/e8bb2e54-review03-question.png)

    **Image Description:** Two rows where the first row contains the sequence $a_{1} ,a_{2}, a_{3}, a_{1}, a_{2}, a_{3}$ and second row contains the sequence $b_{1} ,b_{2}, b_{3}, b_{1}, b_{2}, b_{3}$. The first column containing $a_{1}$, $b_{1}$, and the last column containing $a_{3}$, $b_{3}$ are both crossed out. Each item of both rows will have a line connecting to the item in the column to the right in the opposing row until the last items $a_{2}$ and $b_{2}$. A blue line connects $a_2$ in position, (row 1, column 2) to $b_3$ in position (row 2, column 3). A blue line connects $a_3$ in position (row 1, column 3) to $b_1$ in position (row 2, column 4). A blue line connects $a_1$ in position (row 1, column 4) to $b_2$ in position (row 2, column 5). A red line connects $a_3$ in position (row 1, column 3) to $b_2$ in position (row 2, column 2). A red line connects $a_1$ in position (row 1, column 4) to $b_3$ in position (row 2, column 3). A red line connects $a_2$ in position (row 1, column 5) to $b_1$ in position (row 2, column 2).

## Lesson Part 3

### Examples

#### Example 3

State whether each of the following expressions is a vector, scalar, or has no meaning (is not defined).

<!-- -->

a.  $\vec{u}\cdot (\vec{v}\times \vec{w})$
b.  $(\vec{u}\cdot\vec{v})\times (\vec{m}\times \vec{n})$
c.  $(\vec{u}\times \vec{v})\times \vec{w}$

So this is a weird question, but it's rather common once we've taken the time to study both dot product and cross product. And really, really the value in this question is having you demonstrate that you understand that a cross product of two vectors produces a vector, whereas, the dot product of two vectors produces a scalar result. So if you understand that, then doing questions of this sort should be pretty straightforward. Let's try the first one.

??? success "Solution"

    <!-- -->

    a.  We'll begin inside the brackets with the cross product. $\vec{v}\times \vec{w}$ returns a vector, say $\vec{x}$, and hence $\vec{u}\cdot (\vec{v}\times \vec{w}) = \vec{u}\cdot \vec{x}$ is defined, and is equal to a scalar quantity.

        This is known as the triple scalar product and it has physical and geometrical applications that we will study at a later time.

    b.  $\vec{m}\times \vec{n}$ returns a vector, say $\vec{p}$, but $\vec{u}\cdot\vec{v}$ returns a scalar, say $t$.

        This would then evaluate to $t\times \vec{p}$, which is meaningless (undefined) since the cross product requires two $3$-D vectors as input.

    c.  $\vec{u}\times\vec{v}$ returns a vector, say $\vec{z}$, and hence $(\vec{u}\times \vec{v})\times \vec{w} = \vec{z}\times \vec{w}$ is defined and returns a vector quantity.

        This is known as the triple vector product and it has physical and geometrical applications, which we will also study at a later time.

#### Check Your Understanding B

##### Question

Determine whether the given expression is a vector, scalar, or meaningless:

$\left(\vec{a}\cdot\vec{b}\right)+\left(\vec{b}\cdot\vec{c}\right)$

??? success "Answer"

    Scalar

    **Feedback**

    Recall that:

    <!-- -->

    -   The dot product ( $\cdot$ ) MUST be applied to two **vectors** and it produces a **scalar**.
    -   The cross product ( $\times$ ) MUST be applied to two **vectors** and it produces a **vector**.
    -   Addition/subtraction of two **scalars** produces a **scalar**, and addition/subtraction of two **vectors** produces a **vector**, BUT it is impossible to add/subtract a vector and a scalar (e.g. $\vec{a}+2$ is meaningless).

#### Example 4

If $\vec{p}=\vec{q}\times\vec{r}$, then determine the value of $(c\vec{q}+k\vec{r})\cdot\vec{p}$.

??? success "Solution"

    At first it doesn't appear that enough information is given, no values are given.

    However, if we consider the relationship between the given vectors (and not the obvious lack of numerical quantities), then the value of the dot product becomes clear.

    Vector $c\vec{q}$ is a scalar multiple of $\vec{q}$, that means we're making $\vec{q}$ longer or shorter, maybe changing its direction to be in the opposite direction. Similarly $k\vec{r}$ is a scalar multiple of $\vec{r}$.

    Their sum, $c\vec{q}+k\vec{r}$ is a vector lying in the same plane as vectors $\vec{q}$ and $\vec{r}$. So scaling them doesn't change that, that is c and k's have no effect on changing the fact that they're coplanar. So you should be able to visually see this for yourself. We have this vector $c\vec{q}$, we add a vector $k\vec{r}$ by the triangle law and we get the resultant.

    Well, what's true about this resultant vector? Well, it's the third side of a triangle, I suppose. But it's in the same plane as vectors q and r were originally, which means what? Well, now we're looking at what this vector p is. Since $\vec{p}=\vec{q}\times \vec{r}$, then $\vec{p}$ is orthogonal to both $\vec{q}$ and $\vec{r}$ and hence is orthogonal to the plane they lie in.

    So then $\vec{p}$ is also orthogonal to $c\vec{q}+k\vec{r}$ (since this vector lies in the same plane as $\vec{q}$ and $\vec{r}$), and so if I take vector $\vec{p}$, which is perpendicular to the plane in which $\vec{q}$ and $\vec{r}$ lie, and I dot it with a vector that is in the plane, that $\vec{q}$ and $\vec{r}$ lie in, then I must get $0$, since they are perpendicular still.

    $$
    (c\vec{q}+k\vec{r})\cdot \vec{p} = 0
    $$

    It is worth noting that the vector $c\vec{q}+k\vec{r}$ is called a linear combination of vectors $\vec{q}$ and $\vec{r}$.

## Lesson Part 4

### The Magnitude of the Cross Product

If we let $\theta$ be the angle between the two $3$-dimensional vectors $\vec{a}$ and $\vec{b}$, where $0^\circ \leq \theta \leq 180^\circ$, then there exists a relationship between the vector $\vec{a}\times \vec{b}$ and $\theta$.

Magnitude of the Cross Product

$$
\left \lvert \vec{a}\times\vec{b}\right \rvert = \lvert \vec{a}\rvert \lvert \vec{b}\rvert\sin(\theta)
$$

for $0^\circ \leq \theta \leq 180^\circ$.

We will return to prove this as our final example in this module.

### Examples

#### Example 5

Given $\vec{a}=(3,4,5)$ and $\vec{b}=(2,0,2)$, verify that in this specific case, $\left \lvert \vec{a}\times \vec{b}\right \rvert$ does indeed equal $\lvert \vec{a}\rvert \lvert \vec{b}\rvert \sin(\theta)$, where $0^\circ \leq \theta \leq 180^\circ$ is the angle between $\vec{a}$ and $\vec{b}$.

??? success "Solution"

    Let's calculate the cross-product of $\vec{a}$ and $\vec{b}$. We do that first. Again, whenever you calculate a cross-product, always wise to dot that with the original vectors and make sure that you get $0$. Make sure that you didn't make a mistake. As I said before, it's easy to make a mistake when you do cross-product.

    Since $\vec{a}\times\vec{b}=(8-0,10-6,0-8)=(8,4,-8)$, then the magnitude of the cross-product is

    $$
    \left \lvert \vec{a}\times\vec{b}\right\rvert = \sqrt{8^2+4^2+(-8)^2}=12
    $$

    Therefore, we must verify that the right side, $\lvert\vec{a}\rvert\lvert\vec{b}\rvert\sin(\theta)=12$.

    Well, the magnitude of $\vec{a}$ and the magnitude of $\vec{b}$, those will be easy to calculate. However, we weren't given a $\theta$. We're going to have to work a little magic here. Where can we get a $\theta$ from? Well, we have one formula that we know that has $\theta$, the angle between the two vectors, and it returns a dot product.

    Using the dot product formula, we get

    $$
    \lvert \vec{a}\rvert\lvert\vec{b}\rvert \cos(\theta) = \vec{a}\cdot\vec{b}=6+0+10=16
    $$

    Since $\lvert\vec{a}\rvert=\sqrt{3^2+4^2+5^2}=\sqrt{50}$ and $\lvert \vec{b}\rvert = \sqrt{2^2+0^2+2^2}=\sqrt{8}$,

    then $\lvert \vec{a}\rvert\lvert\vec{b}\rvert \cos(\theta) =16$ becomes

    $$
    \cos(\theta) = \dfrac{16}{\sqrt{50}\sqrt{8}}=\dfrac{16}{\sqrt{400}}=\dfrac{16}{20}=\dfrac{4}{5}
    $$

    That's $\cos(\theta)$. In my formula for the magnitude of the cross-product, I need $\sin(\theta$. Well, there are a couple ways to think about this. I suppose we could just use some right triangle trig. Throw angle $\theta$ in a right triangle and $\cos(\theta)$ as adjacent over hypotenuse and you can go and calculate the opposite side using Pythagorean theorem. Or we might, as I have here, use the Pythagorean identity.

    Since $\sin^2(\theta)+\cos^2(\theta)=1$, then $\sin^2(\theta)=1-\left ( \dfrac{4}{5}\right )^2=\dfrac{9}{25}$ and so $\sin(\theta)=\dfrac{3}{5}$ since $\sin(\theta)\geq 0$ for all $0^\circ \leq \theta \leq 180^\circ$.

    Finally, we evaluate, $\lvert \vec{a}\rvert\lvert \vec{b}\rvert \sin(\theta) = \sqrt{50}\sqrt{8} \left ( \dfrac{3}{5}\right ) = 20 \left ( \dfrac{3}{5} \right ) =12= \left \lvert \vec{a}\times \vec{b}\right \rvert$, as required.

    Good\. So the formula worked in this particular case, anyway. We haven't proved it, of course. That's just one example. But we will prove it at the end.

## Lesson Part 5

### Properties of the Cross Product

The cross product possesses certain algebraic properties similar, but not equal to, that of the dot product.

<!-- -->

1.  $\vec{a}\times \vec{b}=-(\vec{b}\times\vec{a})$ anti-commutative
2.  $\vec{a}\times (\vec{b}+\vec{c})=(\vec{a}\times\vec{b})+(\vec{a}\times\vec{c})$ distributive
3.  $(\vec{b}+\vec{c})\times \vec{a}=(\vec{b}\times\vec{a})+(\vec{c}\times\vec{a})$ distributive
4.  $k( \vec{a}\times\vec{b} ) = (k\vec{a})\times\vec{b} = \vec{a}\times(k\vec{b})$ associative

The proofs are left as student exercises.

Property 1 illustrates the fact that the cross product is **not** commutative, and hence the order in which the vectors are written makes a difference.

This also affects the geometric interpretation of the cross product; the cross product of $\vec{a}$ with $\vec{b}$ and the cross product of $\vec{b}$ with $\vec{a}$ are different vectors.

As was discussed earlier, these vectors are opposites of each other.

However, both vectors are mutually orthogonal to $\vec{a}$ and $\vec{b}$.

To distinguish between the two in a geometric sense, the right-hand rule may be adopted.

### The Right-Hand Rule

What is the right hand rule? The vector, $\vec{a}\times\vec{b}$, is defined as the vector orthogonal to both $\vec{a}$ and $\vec{b}$ with magnitude $\lvert \vec{a}\rvert \lvert \vec{b}\rvert \sin(\theta)$.

We can determine the direction of the cross product relative to $\vec{a}$ and $\vec{b}$ by positioning your right hand in the following manner.

<!-- -->

-   Align the hand so that the thumb points in the direction of the first vector listed, in this case $\vec{a}$, and the fingers point in the direction of the second vector listed, $\vec{b}$.
-   Holding your hand in this position, the direction your palm is facing is the direction of $\vec{a}\times\vec{b}$.
-   In the diagram, the direction of $\vec{a}\times\vec{b}$ will be into the screen.

![A hand whose palm is facing away from you.](../../../assets/cemc/calculus-and-vectors/f1d54e62-rhr_1.png)

<!-- -->

-   Similarly, the direction of $\vec{b}\times\vec{a}$ is determined by aligning the thumb of your right hand with the first vector listed, $\vec{b}$, and your fingers with the second vector listed, $\vec{a}$.
-   The direction of $\vec{b}\times\vec{a}$ is the direction that the palm of the hand faces.
-   In this case, it will be out of the screen.

![A hand whose palm is facing towards you.](../../../assets/cemc/calculus-and-vectors/8b2020d6-rhr_2.png)

So take a moment to just play around with the investigation that follows, which is going to demonstrate this idea of the right hand rule and the fact that $\vec{a}\times\vec{b}$ and $\vec{b}\times\vec{a}$ are opposite directions.

### Check Your Understanding C

#### Question

Determine whether $\vec{u}\times\vec{v}$ is directed into or out of the screen.

![](../../../assets/cemc/calculus-and-vectors/ee55f370-review01-question.png)

**Image Description:** A graph with vector labeled $\vec{v}$ that starts at the origin $(0,0)$ and points outwards into the third quadrant and another vector labeled $\vec{u}$ that starts at the origin $(0,0)$ and points outwards into the fourth quadrant.

??? success "Answer"

    Into the screen.

    **Feedback**

    To determine whether the cross product goes into the screen or out of the screen, we can use the right hand rule with the thumb pointing in the direction of the first vector $\vec{u}$ and the fingers pointing in the direction of the second vector $\vec{v}$. The direction that the palm of our right hand faces is the direction of $\vec{u}\times\vec{v}$. We find that the cross product vector goes into the screen.

## Lesson Part 6

### Examples

#### Example 6: Proof of the Magnitude of the Cross Product Formula

Recall that if we let $\theta$ be the angle between the two $3$-dimensional vectors $\vec{a}$ and $\vec{b}$, where $0^\circ \leq \theta \leq 180^\circ$, then there exists a relationship between the vector $\vec{a}\times\vec{b}$ and $\theta$. So as promised, I said that we would return to this proof of $\left \lvert \vec{a}\times\vec{b}\right \rvert = \lvert \vec{a}\rvert\lvert\vec{b}\rvert\sin(\theta)$.

As I mentioned, it turns out that this proof is pretty involved, but well worth having walked through this proof here. I won't go through this line by line for you. It's fairly lengthy, but nothing gets your heart pumping like a good two page proof. So enjoy this. I hope you learn something from it.

**Magnitude of the Cross Product**

$$
\left \lvert \vec{a}\times\vec{b}\right \rvert = \lvert \vec{a}\rvert\lvert\vec{b}\rvert\sin(\theta)
$$

for $0^\circ \leq \theta \leq 180^\circ$.

##### Proof

Let $\vec{a}=(a_1,a_2,a_3)$ and $\vec{b}=(b_1,b_2,b_3)$.

To simplify the algebra, we will prove the equivalent identity

$$
\left \lvert \vec{a}\times \vec{b}\right \rvert^2 = \lvert \vec{a}\rvert^2 \lvert \vec{b}\rvert^2\sin^2(\theta)
$$

We can do this because the quantities $\left \lvert \vec{a}\times\vec{b}\right \rvert, \lvert \vec{a}\rvert, \lvert \vec{b}\rvert$, and $\sin(\theta)$ for $0^\circ \leq \theta \leq 180^\circ$ are all non-negative.

First, we calculate $\lvert \vec{a}\rvert^2\lvert \vec{b}\rvert^2$:

$$
\begin{align*}\begin{split} \lvert\vec{a}\rvert^2\lvert\vec{b}\rvert^2 &= \left(\sqrt{a_1^2 + a_2^2 + a_3^2}\right)^2\left(\sqrt{b_1^2 + b_2^2 + b_3^2}\right)^2\\[2mm] &= (a_1^2 + a_2^2 + a_3^2)(b_1^2 + b_2^2 + b_3^2) \\[2mm] &= \left[(a_1b_1)^2 + (a_1b_2)^2 + (a_1b_3)^2\right] \\ &\qquad\quad + \left[(a_2b_1)^2 + (a_2b_2)^2 + (a_2b_3)^2\right] + \left[(a_3b_1)^2 + (a_3b_2)^2 + (a_3b_3)^2\right] \\[2mm] &= \left[(a_1b_1)^2 + (a_2b_2)^2 + (a_3b_3)^2\right] \\&\qquad\quad+ \left[(a_1b_2)^2 + (a_1b_3)^2 + (a_2b_1)^2 + (a_2b_3)^2 + (a_3b_1)^2 + (a_3b_2)^2\right]\end{split} \\ \end{align*}
$$

Next, we determine $(\vec{a}\cdot\vec{b})^2$:

$$
\begin{align*}(\vec{a} \cdot \vec{b})^2 &= [(a_1,a_2,a_3)\cdot(b_1,b_2,b_3)]^2\\[2mm]&= (a_1b_1 + a_2b_2 + a_3b_3)^2 \\[2mm] &= (a_1b_1 + a_2b_2 + a_3b_3)(a_1b_1 + a_2b_2 + a_3b_3) \\[2mm] &= \left[(a_1b_1)^2 + (a_1b_1)(a_2b_2) + (a_1b_1)(a_3b_3)\right] \\ &\qquad\quad+ \left[(a_2b_2)(a_1b_1) + (a_2b_2)^2 + (a_2b_2)(a_3b_3)\right] \\ &\qquad\quad+ \left[(a_3b_3)(a_1b_1) + (a_3b_3)(a_2b_2) + (a_3b_3)^2\right] \\[2mm] &= \left[(a_1b_1)^2 + (a_2b_2)^2 + (a_3b_3)^2\right] \\ &\qquad\quad+ \left[(a_1b_1)(a_2b_2) + (a_1b_1)(a_2b_2) + (a_1b_1)(a_3b_3) \right . \\ &\qquad\quad + \left (a_1b_1)(a_3b_3) + (a_2b_2)(a_3b_3) + (a_2b_2)(a_3b_3)\right] \\\end{align*}
$$

Subtracting these two equations eliminates the first three terms in both:

$$
\begin{align*}\begin{split} \lvert\vec{a}\rvert^2\lvert\vec{b}\rvert^2 - (\vec{a} \cdot \vec{b})^2 &= \left[(a_1b_2)^2 + (a_1b_3)^2 + (a_2b_1)^2 + (a_2b_3)^2 + (a_3b_1)^2 + (a_3b_2)^2\right] \\ &\qquad\quad- \left[(a_1b_1)(a_2b_2) + (a_1b_1)(a_2b_2) + (a_1b_1)(a_3b_3) + (a_1b_1)(a_3b_3) \right .\\ &\qquad\quad\left . + (a_2b_2)(a_3b_3) + (a_2b_2)(a_3b_3)\right]\end{split}\end{align*}
$$

Regrouping these terms gives the following:

$$
\begin{align*}\lvert\vec{a}\rvert^2\lvert\vec{b}\rvert^2 - (\vec{a} \cdot \vec{b})^2 &= \left[(a_1b_2)^2 - (a_1b_1)(a_2b_2)\right] \\ &\qquad\quad+ \left[(a_1b_3)^2 - (a_1b_1)(a_3b_3)\right] \\ &\qquad\quad+ \left[(a_2b_1)^2 - (a_1b_1)(a_2b_2)\right] \\ &\qquad\quad+ \left[(a_2b_3)^2 - (a_2b_2)(a_3b_3)\right] \\ &\qquad\quad+ \left[(a_3b_1)^2 - (a_1b_1)(a_3b_3)\right] \\ &\qquad\quad+ \left[(a_3b_2)^2 - (a_2b_2)(a_3b_3)\right] \\ \end{align*}
$$

Factoring and regrouping gives the following:

$$
\begin{align*}\lvert\vec{a}\rvert^2\lvert\vec{b}\rvert^2 - (\vec{a} \cdot \vec{b})^2 &= a_1b_2\left[a_1b_2 - a_2b_1\right] + a_2b_1\left[a_2b_1 - a_1b_2\right] \\ &\qquad\quad+ a_1b_3\left[a_1b_3 - a_3b_1\right] + a_3b_1\left[a_3b_1 - a_1b_3\right] \\ &\qquad\quad+ a_2b_3\left[a_2b_3 - a_3b_2\right] + a_3b_2\left[a_3b_2 - a_2b_3\right] \\[2mm] &= a_1b_2\left[a_1b_2 - a_2b_1\right] - a_2b_1\left[a_1b_2 - a_2b_1\right] \\ &\qquad\quad+ a_3b_1\left[a_3b_1 - a_1b_3\right] - a_1b_3\left[a_3b_1 - a_1b_3\right] \\ &\qquad\quad+ a_2b_3\left[a_2b_3 - a_3b_2\right] - a_3b_2\left[a_2b_3 - a_3b_2\right] \\[2mm] &= \left[a_1b_2 - a_2b_1\right]^2 + \left[a_3b_1 - a_1b_3\right]^2 + \left[a_2b_3 - a_3b_2\right]^2 \ \ \ (\star)\end{align*}
$$

Recall that $\vec{a}\times\vec{b}= (a_2b_3-a_3b_2,a_3b_1-a_1b_3,a_1b_2-a_2b_1)$, so by definition of magnitude,

$$
\left \lvert \vec{a} \times \vec{b}\right \rvert^2 = \left[a_2b_3 - a_3b_2\right]^2 + \left[a_3b_1 - a_1b_3\right]^2 + \left[a_1b_2 - a_2b_1\right]^2
$$

Comparing this with $(\star)$, we see that they are equal and so

$\begin{aligned} \left \lvert \vec{a} \times \vec{b} \right \rvert^2 &= \lvert\vec{a}\rvert^2\lvert\vec{b}\rvert^2 - (\vec{a} \cdot \vec{b})^2 \\[2mm] &= \lvert\vec{a}\rvert^2\lvert\vec{b}\rvert^2 - \left (\lvert\vec{a}\rvert\lvert\vec{b}\rvert\cos(\theta)\right)^2 \\[2mm] &= \lvert\vec{a}\rvert^2\lvert\vec{b}\rvert^2 - \lvert\vec{a}\rvert^2 \lvert\vec{b}\rvert^2\cos^2(\theta) \\[2mm] &= \lvert\vec{a}\rvert^2\lvert\vec{b}\rvert^2 \left (1- \cos^2(\theta)\right )\\[2mm] &= \lvert\vec{a}\rvert^2\lvert\vec{b}\rvert^2 \left (\sin^2(\theta) \right)\\ \end{aligned}$

And thus $\left \lvert \vec{a}\times\vec{b}\right \rvert = \lvert \vec{a}\rvert\lvert\vec{b}\rvert \sin(\theta)$, since each quantity is non-negative for $0^\circ \leq \theta \leq 180^\circ$.

$\square$

We've been pretty theoretical here for these last couple of modules on dot product and cross-product. So I apologize for that. Applications are coming. In the very next module, we will apply the dot and cross-products to a variety of geometrical and physical situations. And I hope you return to join me for that.

## Investigation

See the investigation in the side navigation.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 5: Check Your Understanding C | Question 01 |
| Lesson Part 3: Check Your Understanding B | Question 02 |
| Lesson Part 2: Check Your Understanding A | Question 03 |

## Review

### Question 01

Determine whether $\vec{u}\times\vec{v}$ is directed into or out of the screen.

![](../../../assets/cemc/calculus-and-vectors/ee55f370-review01-question.png)

**Image Description:** A graph with vector labeled $\vec{v}$ that starts at the origin $(0,0)$ and points outwards into the third quadrant and another vector labeled $\vec{u}$ that starts at the origin $(0,0)$ and points outwards into the fourth quadrant.

??? success "Answer"

    Into the screen.

    **Feedback**

    To determine whether the cross product goes into the screen or out of the screen, we can use the right hand rule with the thumb pointing in the direction of the first vector $\vec{u}$ and the fingers pointing in the direction of the second vector $\vec{v}$. The direction that the palm of our right hand faces is the direction of $\vec{u}\times\vec{v}$. We find that the cross product vector goes into the screen.

### Question 02

Determine whether the given expression is a vector, scalar, or meaningless:

$\left(\vec{a}\cdot\vec{b}\right)+\left(\vec{b}\cdot\vec{c}\right)$

??? success "Answer"

    Scalar

    **Feedback**

    Recall that:

    <!-- -->

    -   The dot product ( $\cdot$ ) MUST be applied to two **vectors** and it produces a **scalar**.
    -   The cross product ( $\times$ ) MUST be applied to two **vectors** and it produces a **vector**.
    -   Addition/subtraction of two **scalars** produces a **scalar**, and addition/subtraction of two **vectors** produces a **vector**, BUT it is impossible to add/subtract a vector and a scalar (e.g. $\vec{a}+2$ is meaningless).

### Question 03

Use the cross product to find a **<u>non-zero</u>** vector orthogonal (perpendicular) to the following pair of vectors: $(-4,0,1)$ and $(4,-3,6)$

??? success "Answer"

    $(3, 28, 12)$

    **Feedback**

    Given general vectors $\vec{a}=(a_{1},\ a_{2},\ a_{3})$ and $\vec{b}=(b_{1},\ b_{2},\ b_{3})$, the cross product is calculated as follows:

    $\vec{a}\times\vec{b}=(a_{1},\ a_{2},\ a_{3})\times(b_{1},\ b_{2},\ b_{3})=(a_{2}b_{3}-a_{3}b_{2}, a_{3}b_{1}-a_{1}b_{3}, a_{1}b_{2}-a_{2}b_{1})$

    A trick to remember the cross-product formula is to use the following diagram. Setting it up is as simple as writing the components of each vector twice in two horizontal rows. We then ignore the far left and far right columns and draw diagonal lines between the components. Each pair of diagonals (forming an X) represents a component of the cross product.

    ![](../../../assets/cemc/calculus-and-vectors/e8bb2e54-review03-question.png)

    **Image Description:** Two rows where the first row contains the sequence $a_{1} ,a_{2}, a_{3}, a_{1}, a_{2}, a_{3}$ and second row contains the sequence $b_{1} ,b_{2}, b_{3}, b_{1}, b_{2}, b_{3}$. The first column containing $a_{1}$, $b_{1}$, and the last column containing $a_{3}$, $b_{3}$ are both crossed out. Each item of both rows will have a line connecting to the item in the column to the right in the opposing row until the last items $a_{2}$ and $b_{2}$. A blue line connects $a_2$ in position, (row 1, column 2) to $b_3$ in position (row 2, column 3). A blue line connects $a_3$ in position (row 1, column 3) to $b_1$ in position (row 2, column 4). A blue line connects $a_1$ in position (row 1, column 4) to $b_2$ in position (row 2, column 5). A red line connects $a_3$ in position (row 1, column 3) to $b_2$ in position (row 2, column 2). A red line connects $a_1$ in position (row 1, column 4) to $b_3$ in position (row 2, column 3). A red line connects $a_2$ in position (row 1, column 5) to $b_1$ in position (row 2, column 2).

## Exercises

1.  In the following diagrams, state whether $\vec{u} \times \vec{v}$ points into the plane, or out of the plane.

    <!-- -->

    a.  ![Vector u pointing 30 degrees north of east, vector v pointing 30 degrees north of west](../../../assets/cemc/calculus-and-vectors/0ae31d30-exercise1a.png)
    b.  ![Vector u pointing due east, vector v pointing 45 degrees south of east](../../../assets/cemc/calculus-and-vectors/80a685ce-exercise1b.png)

2.  If $\vec{u}$ has magnitude $11$, $\vec{v}$ has magnitude $5$, and the angle between $\vec{u}$ and $\vec{v}$ is $140^\circ$, what is the magnitude of $\vec{u} \times \vec{v}$ to one decimal place accuracy?

3.  Find the cross product $\vec{u} \times \vec{v}$ given that

    <!-- -->

    a.  $\vec{u} = 3\hat{i} - \hat{j} + 4\hat{k}$ and $\vec{v} = -\hat{i} + 2\hat{j} + 5\hat{k}$
    b.  $\vec{u} = (1, 2, 3)$ and $\vec{v} = (4, -1, 5)$
    c.  $\vec{u} = (-2, 1, 3)$ and $\vec{v} = (4, -2, -6)$

4.  <!-- -->

    a.  For the vectors in 3a) and 3b), verify that the cross product $\vec{u} \times \vec{v}$ is indeed perpendicular to both $\vec{u}$ and $\vec{v}$.
    b.  What does the answer to 3c) tell you about $\vec{u}$ and $\vec{v}$?

5.  Find the given cross products.

    <!-- -->

    a.  $\hat{i} \times \hat{j}$
    b.  $\hat{i} \times \hat{k}$
    c.  $\hat{j} \times \hat{k}$

6.  Given the vectors $\vec{u} = (-2, 1, -1)$ and $\vec{v} = (-1, 2, -1)$

    <!-- -->

    a.  Find a unit vector perpendicular to both $\vec{u}$ and $\vec{v}$.
    b.  Find two vectors of magnitude $11$ which are perpendicular to both $\vec{u}$ and $\vec{v}$.

7.  Given the vectors $\vec{u} = (1, 2, 3), \vec{v} = (2, -1, 2)$, and $\vec{w} = (-1, 1, -2)$, calculate the following:

    <!-- -->

    a.  $\vec{u} \cdot \left( \vec{v} \times \vec{w} \right)$
    b.  $\left( \vec{u} \times \vec{v} \right) \cdot \vec{w}$
    c.  $\vec{v} \cdot \left( \vec{v} \times \vec{w} \right)$
    d.  $\left( \vec{u} \times \vec{v} \right) \times \vec{u}$

8.  Given the vectors $\vec{a} = (1, 2, 1), \vec{b} = (2, 1, 0)$, and $\vec{c} = (4, 5, 2)$

    <!-- -->

    a.  Show that $\vec{a} \times \vec{b} = \vec{a} \times \vec{c}$.
    b.  For three vectors $\vec{u}, \vec{v}$, and $\vec{w}$, if $\vec{u} \times \vec{v} = \vec{u} \times \vec{w}$, must it be true that $\vec{v} = \vec{w}$?

9.  Given the vectors $\vec{a} = (1, 2, -3), \vec{b} = (0, 1, 2)$, and $\vec{c} = (1, 1, 1)$, show that the cross product is not associative by verifying

    $$
    \left(\vec{a} \times \vec{b} \right) \times \vec{c} \neq \vec{a} \times \left( \vec{b} \times \vec{c} \right)
    $$

10. Using the definition

    $$
    \vec{a} \times \vec{b} = \left( a_2b_3 - a_3b_2, a_3b_1 - a_1b_3, a_1b_2 - a_2b_1 \right)
    $$

    where $\vec{a} = \left( a_1, a_2, a_3 \right), \vec{b} = \left( b_1, b_2, b_3 \right)$, and $\vec{c} = \left( c_1, c_2, c_3 \right)$, prove the following properties of cross product:

    <!-- -->

    a.  *(Anti-commutative)*

        $$
        \vec{a} \times \vec{b} = -\left( \vec{b} \times \vec{a} \right)
        $$

    b.  *(Distributive)*

        $$
        \vec{a} \times \left( \vec{b} + \vec{c} \right) = \left( \vec{a} \times \vec{b} \right) + \left( \vec{a} \times \vec{c} \right)
        $$

        and

        $$
        \left( \vec{b} + \vec{c} \right) \times \vec{a} = \left( \vec{b} \times \vec{a} \right) + \left( \vec{c} \times \vec{a} \right)
        $$

    c.  *(Associative under Scalar Multiplication)*

        $$
        k \left( \vec{a} \times \vec{b} \right) = k\left( \vec{a} \right) \times \vec{b} = \vec{a} \times \left( k \vec{b} \right)
        $$

    d.  *(Cross Product of Parallel Vectors is the Zero Vector)*

        $$
        \vec{a} \times k\vec{a} = \vec{0}
        $$

11. For non-zero vectors $\vec{u}, \vec{v}$, and $\vec{w}$, under what geometric conditions will $\vec{u} \cdot \left( \vec{v} \times \vec{w} \right)$ be equal to $0$?

12. ![Parallelogram formed from vector a and vector b placed tail to tail](../../../assets/cemc/calculus-and-vectors/a9d800e2-solution9.png)Show that, for any two non-collinear vectors $\vec{a}$ and $\vec{b}$, the magnitude of the cross product $\vec{a} \times \vec{b}$ is equal to the area of the parallelogram defined by $\vec{a}$ and $\vec{b}$.

??? success "Answers"

    1.  <!-- -->

        a.  Into the plane.
        b.  Out of the plane.

    2.  $35.4$

    3.  <!-- -->

        a.  $(-13, -19, 5)$
        b.  $(13, 7, -9)$
        c.  $(0, 0, 0)$

    4.  <!-- -->

        a.  See solutions.
        b.  They are collinear.

    5.  <!-- -->

        a.  $\hat{k}$
        b.  $-\hat{j}$
        c.  $\hat{i}$

    6.  <!-- -->

        a.  $\left( \frac{1}{\sqrt{11}}, -\frac{1}{\sqrt{11}}, -\frac{3}{\sqrt{11}} \right)$
        b.  $\pm \left( \sqrt{11}, -\sqrt{11}, -3\sqrt{11} \right)$

    7.  <!-- -->

        a.  $7$
        b.  $7$
        c.  $0$
        d.  $(22, -26, 10)$

    8.  <!-- -->

        a.  See solutions.
        b.  No.

    9.  $\left( \vec{a} \times \vec{b} \right) \times \vec{c} = (-3, -6, 9) \neq (4, 4, 4) = \vec{a} \times \left( \vec{b} \times \vec{c} \right)$

    10. <!-- -->

        a.  Proof; see solutions.
        b.  Proof; see solutions.
        c.  Proof; see solutions.
        d.  Proof; see solutions.

    11. When all three vectors are coplanar.

    12. Proof; see solutions.

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  Since $\left \lvert \vec{u} \right \rvert = 11, \left \lvert \vec{v} \right \rvert = 5$ and the angle $\theta$ between the two vectors is $140^\circ$,

        $$
        \begin{align*} \left \lvert \vec{u} \times \vec{v} \right \rvert &= \left \lvert \vec{u} \right \rvert \left \lvert \vec{v} \right \rvert \sin{(\theta)} \\ &= (11)(5)\sin{(140^\circ)} \\ &\approx 35.4 \end{align*}
        $$

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  For 3a), note $\vec{u} = (3, -1, 4)$ and $\vec{v} = (-1, 2, 5)$. Then

            $$
            \begin{align*} \vec{u} \times \vec{v} &= (3, -1, 4) \times (-1, 2, 5) \\ &= (-1(5) - 4(2), 4(-1) - 3(5), 3(2) - (-1)(-1)) \\ &= (-13, -19, 5) \end{align*}
            $$

            Verifying,

            $$
            \begin{align*} \vec{u} \cdot \left( \vec{u} \times \vec{v} \right) &= (3, -1, 4) \cdot (-13, -19, 5) \\ &= -39 + 19 + 20 \\ &= 0 \end{align*}
            $$

            $$
            \begin{align*} \vec{v} \cdot \left( \vec{u} \times \vec{v} \right) &= (-1, 2, 5) \cdot (-13, -19, 5) \\ &= 13 - 38 + 25 \\ &= 0 \end{align*}
            $$

            Similarly, for 3b),

            $$
            \begin{align*} \vec{u} \times \vec{v} &= (1, 2, 3) \times (4, -1, 5) \\ &= (2(5) - 3(-1), 3(4) - 1(5), 1(-1) - 2(5)) \\ &= (13, 7, -9) \end{align*}
            $$

            Verifying,

            $$
            \begin{align*} \vec{u} \cdot \left( \vec{u} \times \vec{v} \right) &= (1, 2, 3) \cdot (13, 7, -9) \\ &= 13 + 14 - 27 \\ &= 0 \end{align*}
            $$

            $$
            \begin{align*} \vec{v} \cdot \left( \vec{u} \times \vec{v} \right) &= (4, -1, 5) \cdot (13, 7, -9) \\ &= 52 - 7 - 45 \\ &= 0 \end{align*}
            $$

        b.  Since $\vec{u} \times \vec{v} = (0, 0, 0)$ (the zero vector) and $\vec{u}$ and $\vec{v}$ are non-zero, then $\vec{u}$ and $\vec{v}$ must be collinear.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  Use the cross product to find a vector perpendicular to $\vec{u}$ and $\vec{v}$:

            $$
            \begin{align*} \vec{u} \times \vec{v} &= (-2, 1, -1) \times (-1, 2, -1) \\ &= (1(-1) - (-1)(2), (-1)(-1) - (-2)(-1), -2(2) - 1(-1)) \\ &= (1, -1, -3) \end{align*}
            $$

            The magnitude of this vector is $\sqrt{1^2 + (-1)^2 + (-3)^2} = \sqrt{11}$, so the vector $\left( \frac{1}{\sqrt{11}}, -\frac{1}{\sqrt{11}}, -\frac{3}{\sqrt{11}} \right)$ is a unit vector parallel to $\vec{u}$ and $\vec{v}$.

        b.  From a), since $\left( \frac{1}{\sqrt{11}}, -\frac{1}{\sqrt{11}}, -\frac{3}{\sqrt{11}} \right)$ is a vector of magnitude $1$ that is perpendicular to $\vec{u}$ and $\vec{v}$, so is its opposite, $-\left( \frac{1}{\sqrt{11}}, \frac{1}{\sqrt{11}}, \frac{3}{\sqrt{11}} \right)$. Multiplying each vector by $11$ gives

            $$
            \pm \left( \sqrt{11}, -\sqrt{11}, -3\sqrt{11} \right)
            $$

            as two vectors of magnitude $11$ perpendicular to both $\vec{u}$ and $\vec{v}$.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} \vec{a} \times \vec{b} &= (1, 2, 1) \times (2, 1, 0) \\ &= (2(0) - 1(1), 1(2) - 1(0), 1(1) - 2(2)) \\ &= (-1, 2, -3) \\ \vec{a} \times \vec{c} &= (1, 2, 1) \times (4, 5, 2) \\ &= (2(2) - 1(5), 1(4) - 1(2), 1(5) - 2(4)) \\ &= (-1, 2, -3) \\ \end{align*}
            $$

        b.  In part a), we saw $\vec{a} \times \vec{b} = (-1, 2, -3) = \vec{a} \times \vec{c}$, but $\vec{b} \neq \vec{c}$. Therefore for vectors $\vec{u}, \vec{v}$, and $\vec{w}$, if $\vec{u} \times \vec{v} = \vec{u} \times \vec{w}$, it does not necessarily imply that $\vec{v} = \vec{w}$.

    9.  There is no solution provided for this question.

    10. <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} \vec{a} \times \vec{b} &= \left( a_1, a_2, a_3 \right) \times \left( b_1, b_2, b_3 \right) \\ &= \left( a_2b_3 - a_3b_2, a_3b_1 - a_1b_3, a_1b_2 - a_2b_1 \right) \\ &= -\left( a_3b_2 - a_2b_3, a_1b_3 - a_3b_1, a_2b_1 - a_1b_2 \right) \\ &= -\left( b_2a_3 - b_3a_2, b_3a_1 - b_1a_3, b_1a_2 - b_2a_1 \right) \\ &= \left( b_1, b_2, b_3 \right) \times \left( a_1, a_2, a_3 \right) \\ &= -\left( \vec{b} \times \vec{a} \right) \end{align*}
            $$

        b.  ​

            $$
            \begin{align*} \vec{a} \times \left( \vec{b} + \vec{c} \right) &= \left(a_1, a_2, a_3 \right) \times \left( (b_1, b_2, b_3) + (c_1, c_2, c_3) \right) \\ &= \left( a_1, a_2, a_3\right) \times \left( b_1 + c_1, b_2 + c_2, b_3 + c_3 \right) \\ &= \left( a_2(b_3 + c_3) - a_3(b_2 + c_2), a_3(b_1 + c_1) - a_1(b_3 + c_3), a_1(b_2 + c_2) - a_2(b_1 + c_1) \right) \\ &= \left( a_2b_3 - a_3b_2 + (a_2c_3 - a_3c_2), a_3b_1 - a_1b_3 + (a_3c_1 - a_1c_3), a_1b_2 - a_2b_1 + (a_1c_2 - a_2c_1) \right) \\ &= \left( a_2b_3 - a_3b_2, a_3b_1 - a_1b_3, a_1b_2 - a_2b_1 \right) + \left( a_2c_3 - a_3c_2, a_3c_1 - a_1c_3, a_1c_2 - a_2c_1 \right) \\ &= \left( \vec{a} \times \vec{b} \right) + \left( \vec{a} \times \vec{c} \right) \end{align*}
            $$

            and

            $$
            \begin{align*} \left( \vec{b} + \vec{c} \right) \times \vec{a} &= \left( (b_1, b_2, b_3) + (c_1, c_2, c_3) \right) \times \left( a_1, a_2, a_3 \right) \\ &= \left( b_1 + c_1, b_2 + c_2, b_3 + c_3 \right) \times \left( a_1, a_2, a_3 \right) \\ &= \left( (b_2 + c_2)a_3 - (b_3 + c_3)a_2, (b_3 + c_3)a_1 - (b_1 + c_1)a_3, (b_1 + c_1)a_2 - (b_2 + c_2)a_1 \right) \\ &= \left( b_2a_3 - b_3a_2 + (c_2a_3 - c_3a_2), b_3a_1 - b_1a_3 + (c_3a_1 - c_1a_3), b_1a_2 - b_2a_1 + (c_1a_2 - c_2a_1) \right) \\ &= \left( b_2a_3 - b_3a_2, b_3a_1 - b_1a_3, b_1a_2 - b_2a_1 \right) + \left( c_2a_3 - c_3a_2, c_3a_1 - c_1a_3, c_1a_2 - c_2a_1 \right) \\ &= \left( \vec{b} \times \vec{a} \right) + \left( \vec{c} \times \vec{a} \right) \end{align*}
            $$

        c.  ​

            $$
            \begin{align*} k\left( \vec{a} \times \vec{b} \right) &= k\left( a_2b_3 - a_3b_2, a_3b_1 - a_1b_3, a_1b_2 - a_2b_1 \right) \\ &= \left( ka_2b_3 - ka_3b_2, ka_3b_1 - ka_1b_3, ka_1b_2 - ka_2b_1 \right) \\ &= \left( (ka_2)b_3 - (ka_3)b_2, (ka_3)b_1 - (ka_1)b_3, (ka_1)b_2 - (ka_2)b_1 \right) \\ &= \left( ka_1, ka_2, ka_3 \right) \times \left( b_1, b_2, b_3 \right) \\ &= \left[ k\left( a_1, ka_2, ka_3 \right) \right] \times \left( b_1, b_2, b_3 \right) \\ &= \left( k\vec{a} \right) \times \vec{b} \end{align*}
            $$

            and ​

            $$
            \begin{align*} k\left( \vec{a} \times \vec{b} \right) &= k\left( a_2b_3 - a_3b_2, a_3b_1 - a_1b_3, a_1b_2 - a_2b_1 \right) \\ &= \left( ka_2b_3 - ka_3b_2, ka_3b_1 - ka_1b_3, ka_1b_2 - ka_2b_1 \right) \\ &= \left( a_2(kb_3) - a_3(kb_2), a_3(kb_1) - a_1(kb_3), a_1(kb_2) - a_2(kb_1) \right) \\ &= \left( a_1, a_2, a_3 \right) \times \left( kb_1, kb_2, kb_3 \right) \\ &= \left( a_1, a_2, a_3 \right) \times \left[ k\left( b_1, b_2, b_3 \right) \right] \\ &= \vec{a} \times \left( k\vec{b} \right) \end{align*}
            $$

        d.  ​

            $$
            \begin{align*} \vec{a} \times k\vec{a} &= k\left( \vec{a} \times \vec{a} \right) \text{ (from part c.)} \\ &= k\left( \vec{0} \right) \\ &= \vec{0} \end{align*}
            $$

    11. There is no solution provided for this question.

    12. ![Question 9 diagram with altitude of length h drawn in, angle theta between a and b](../../../assets/cemc/calculus-and-vectors/a9d800e2-solution9.png)In the diagram, note that $\dfrac{h}{\left \lvert \vec{a} \right \rvert} = \sin{(\theta)}$, where $0^\circ \lt \theta \lt 180^\circ$ since $\vec{a}$ and $\vec{b}$ are non-collinear. Then $h = \left \lvert \vec{a} \right \rvert \sin{(\theta)}$, and the area of the parallelogram defined by $\vec{a}$ and $\vec{b}$ is

        $$
        \begin{align*} \text{Length of Base } \times \text{ Height} &= \left \lvert \vec{b} \right \rvert h \\ &= \left \lvert \vec{b} \right \rvert \left \lvert \vec{a} \right \rvert \sin{(\theta)} \\ &= \left \lvert \vec{b} \times \vec{a} \right \rvert \\ &= \left \lvert -\left( \vec{a} \times \vec{b} \right) \right \rvert \\ &= \left \lvert \vec{a} \times \vec{b} \right \rvert \end{align*}
        $$
