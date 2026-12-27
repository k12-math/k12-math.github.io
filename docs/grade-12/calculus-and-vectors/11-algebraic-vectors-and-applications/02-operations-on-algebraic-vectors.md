---
title: "Operations on Algebraic Vectors"
source: "https://courseware.cemc.uwaterloo.ca/11/29/assignments/52"
course: "Calculus and Vectors"
---

# Operations on Algebraic Vectors

## Lesson Part 1

### Recall

Last module, we discussed the idea of an algebraic vector: a vector in a Cartesian coordinate system.

### In This Module

<!-- -->

-   We will look at operations on these types of vectors.

The rules for scalar multiplication, addition, and subtraction of vectors discussed in the first vector unit are analogous for algebraic vectors.

When adding or subtracting vectors geometrically, we used either the triangle or parallelogram law to determine the resultant vector.

Algebraically, given the ordered pair or ordered triple representation of a vector, we may perform addition and subtraction simply by adding or subtracting the corresponding coordinates of the two vectors.

This stems from the fact that the coordinate representation of a vector can be written as a vector sum of the unit vectors $\hat{i}, \hat{j},$ and $\hat{k}$.

Indeed, if $\vec{u}=(a,b,c)$, then I can write $\vec{u}=a\hat{i}+b\hat{j}+c\hat{k}$, and if $\vec{v}=(x,y,z)=x\hat{i}+y\hat{j}+z\hat{k}$, then adding the two vectors, $u$ and $v$, I get, in component form

$$
\begin{align*} \vec{u}+\vec{v} &= (a\hat{i}+b\hat{j}+c\hat{k})+(x\hat{i}+y\hat{j}+z\hat{k})\\ &=(a+x)\hat{i} +(b+y)\hat{j} + (c+z)\hat{k}\\ &=((a+x),(b+y),(c+z)) \end{align*}
$$

Although there are a lot of letters here, and this looks a little bit complicated, if you look back to vectors $\vec{u}$ and $\vec{v}$, all we did, again, was add the corresponding $x$ values, the corresponding $y$ values, corresponding $z$ values. That is, $(a+x),(b+y),(c+z)$. which is the same vector obtained by simply adding the corresponding coordinates.

The fact that this works for subtraction and scalar multiplication is left as a similar exercise.

### Examples

#### Example 1

If $\vec{u}=(2,3,-1)$ and $\vec{v}=(0,1,4)$, find $\vec{w}=5\vec{u}-2\vec{v}$.

??? success "Solution"

    We have $5\vec{u}=5(2,3,-1) = (10,15,-5)$ and $2\vec{v}=2(0,1,4)=(0,2,8)$.

    Hence,

    $$
    5\vec{u}-2\vec{v}=(10,15,-5)-(0,2,8)= (10,13,-13)
    $$

### Check Your Understanding A

#### Question

Given the following vectors:

$\begin{aligned} \vec{a}&=(-7,-4,4) \\ \vec{b}&=(2,-3,7) \\ \vec{c}&=(4,-6,6) \\ \end{aligned}$

ind a single vector equivalent to the expression $\vec{a}+3\vec{b}-4\vec{c}$

??? success "Answer"

    $(-17,11,1)$

    **Feedback**

    We can distribute the coefficients of each vector by multiplying, as follows:

    $\begin{aligned} &\vec{a}:1\left(-7,-4,4\right) &&= \left(1(-7),1(-4),1(4)\right) &&= \left(-7,-4,4\right)\\ &\vec{b}:3\left(2,-3,7\right) &&= \left(3(2),3(-3),3(7)\right) &&= \left(6,9,21\right)\\ &\vec{c}:-4\left(4,-6,6\right) &&= \left(-4(4),-4(-6),-4(6)\right) &&= \left(-16, 24, -24\right)\\ \end{aligned}$

    To find the components of the resultant vector, we sum the corresponding individual components of each vector. For example, we would sum the $x$-components of each of these new vectors to obtain the $x$-component of the resultant vector, and similarly for the $y$ and $z$ components.

    Thus, the answer is:

    $\begin{aligned} \vec{a}+3\vec{b}-4\vec{c} &=\left(-7+(6)+(-16),-4+(-9)+(24),4+(21)+(-24)\right) \\ &=(-17,11,1) \end{aligned}$

## Lesson Part 2

### Position Vectors

We previously discussed the notion of position vectors. We will attempt to formalize it a little bit more here. Vector $\overrightarrow{CD}$ is constructed from point $C(-4,-1)$ to point $D(-2,2)$. Vector $\vec{v}$ is constructed from the origin to $(2,3)$. Vector $\overrightarrow{AB}$ is constructed from point $A(1,-4)$ to $B(3,-1)$. These vectors are equivalent to one another, explain why.

![](../../../assets/cemc/calculus-and-vectors/3698a3ec-ex1.png)

Well, if we think about what it means for two vectors to be equal, they must have both equal direction and equal magnitudes.

These $3$ vectors have equal direction and magnitude (length).

If we study these three vectors, we can see that certainly they have the same direction. We can check that in the $xy$-plane here by looking at their slopes. The slopes of all three are $3$ over $2$, rise is $3$, run is $2$. So they're the same direction. And also they have the same length, which we could again check using distance formula, Pythagorean theorem, whichever.

Recall that since ${\color{BrickRed}\vec{v}}$ has its tail at the origin, we call it a position vector.

Position vectors have the advantage that they can be referenced by the coordinates of their tip since we know their tail is at the origin.

That is, ${\color{BrickRed}\vec{v}}=(2,3)$.

We're starting to get a feel here that these vectors can move around in the plane. That is, if $\overrightarrow{AB}$ is equivalent to $\overrightarrow{v}$, we could think about picking $\overrightarrow{AB}$ up and moving it places so that it's equal to other vectors in the plane. I think this next example, too, will give us a better feel for that.

### Examples

#### Example 2

Given points $A~(1,-4)$ and $B~(3,-1)$, same points that we just looked at for $\overrightarrow{AB}$, find the position vector $\overrightarrow{AB}$.

??? success "Solution"

    ![Two points](../../../assets/cemc/calculus-and-vectors/8a2d496e-ex2_1.png)

    Now clearly $\overrightarrow{AB}$ as it is right now with $A$ at $(1,-4)$ and $B$ at $(3,-1)$ is not a position vector because it doesn't satisfy the definition of the tail being at the origin. So I think we just saw what the answer to this is: $\overrightarrow{AB}$ as a position vector, I believe from our previous picture, is $\overrightarrow{v}$. Let's take a closer look at why. The position vector of $A$ is ${\color{BrickRed}\overrightarrow{OA}}=(1,-4)$, where $O$ is the origin again. And it's equal to $(1,-4)$.

    ![](../../../assets/cemc/calculus-and-vectors/2d06d63e-ex2_2.png)

    The position vector of $B$ is ${\color{NavyBlue}\overrightarrow{OB}}=(3,-1)$. It's $(3,-1)$. And so $\overrightarrow{AB}$ would be the vector that extends from the tip of $\overrightarrow{OA}$ to the tip of $\overrightarrow{OB}$, that is $\overrightarrow{AB}$, equals $\overrightarrow{AO} + \overrightarrow{OB}$ by the triangle law.

    ![](../../../assets/cemc/calculus-and-vectors/db355cf4-ex2_4.png)

    But $\overrightarrow{AO}$ is negative $\overrightarrow{OA}$.

    ![](../../../assets/cemc/calculus-and-vectors/dfce38e2-ex2_5.png)

    Then changing the order of the vectors, I get that is equal to $\overrightarrow{OB} - \overrightarrow{OA}$, which is in component form equal to $(2,3)$, which is vector $\vec{v}$ from our previous look at position vectors. Notice that it's also equal to $\overrightarrow{CD}$ from our previous diagram.

    ![](../../../assets/cemc/calculus-and-vectors/f557013f-ex2_6.png)

    Putting it all together, we get

    $$
    \begin{align*} \overrightarrow{AB}&=\overrightarrow{AO}+\overrightarrow{OB}\\ &=-\overrightarrow{OA}+\overrightarrow{OB}\\ &=\overrightarrow{OB}-\overrightarrow{OA}\\ &=(3,-1)-(1,-4)\\ &=(2,3)\\ &=\vec{v} \end{align*}
    $$

    In general, the algebraic vector $\overrightarrow{AB}$, where $A=(a_x,a_y)$ and $B=(b_x,b_y)$, is given by

    $$
    \overrightarrow{AB}=(b_x-a_x,b_y-a_y)
    $$

    But really all we did was, to find the $x$-coordinate, we subtracted the tip point, that is point $B$. It's $x$-coordinate $B_x$. We subtracted $A_x$ from it. We subtracted $A_y$, the $y$-coordinate of point $A$, from $B_y$. This generalization extends to $3$-dimensional vectors. For the purpose of this resource, we will talk about two and three dimensions only.

### Check Your Understanding B

#### Question

Given the following vectors:

$\vec{a}=3\hat{i}+4\hat{j}$

$\vec{b}=2\hat{i}+3\hat{j}$

Calculate $\left|-2\vec{a}-2\vec{b}\right|$

??? success "Answer"

    $10\sqrt{2}$

    **Feedback**

    To calculate the given magnitude, we begin by simplifying $-2\vec{a}-2\vec{b}$, which becomes:

    $\left(-2(3)+-2(-2),-2(4)+-2(3),-2(0)+-2(0)\right)=(-2,-14,0)$

    We then evaluate the magnitude of this resulting vector:

    $\begin{aligned} \left|-2\vec{a}-2\vec{b}\right|&=\left|(-2,-14,0)\right| \\ &= \sqrt{(-2)^{2}+(-14)^{2}+(0)^{2}} \\ &= 10\sqrt{2} \end{aligned}$

## Lesson Part 3

### Examples

#### Example 3

Using vectors, show that the points $P~(-1,-3), Q~(0,2)$, and $R~(3,17)$ are collinear. Sound familiar? It likely should. This would be a question that you may have done previously with the use of analytic geometry. Well, it turns out that we can handle this question just as easily with vectors.

??? success "Solution"

    The algebraic vector

    $$
    \begin{align*} \overrightarrow{PQ} &= \overrightarrow{OQ}-\overrightarrow{OP}\\ &= (0,2)-(-1,-3)\\ &= (1,5) \end{align*}
    $$

    Similarly, $\overrightarrow{QR}=(3,15)$.

    Note that $\overrightarrow{QR}=3\overrightarrow{PQ}$ so $\overrightarrow{QR} \parallel \overrightarrow{PQ}$.

    Since $Q$ is common to both, then points $P,Q,$ and $R$ are collinear.

    In general, if two algebraic vectors are scalar multiples of one another, then the vectors are parallel.

    Specifically, given $\vec{u}=(a,b)$ and $\vec{v}=(ka,kb)=k\vec{u} ~ ~ (k \neq 0)$, then

    <!-- -->

    -   $\vec{u}$ and $\vec{v}$ have the same direction if $k\gt 0$ and
    -   $\vec{u}$ and $\vec{v}$ have the opposite direction if $k\lt 0$.

    For example, $\vec{u}=(4,-6)$ and $\vec{v}=(-6,9)=-\dfrac{3}{2} \left (\vec{u} \right )$ are parallel, but have opposite directions since $k=-\dfrac{3}{2} \lt 0$. You can actually draw a picture of this for yourself. Draw these two vectors, $u$ and $v$, or you could just imagine this. Here we have a vector $u$. It's a position vector, so its tail is at the origin. It's $(4,-6)$. What does that mean? Right $4$ and down $6$. Think about its slope. Right $4$ and down $6$, the slope is $\dfrac{-6}{4}$. It's $\dfrac{-3}{2}$. And similarly, position vector $v$ with its tail at the origin, $(-6,9)$, left $6$ up $9$. It's slope, rise over run, would be $\dfrac{9}{-6}$, also equal to $\dfrac{-3}{2}$, going in the opposite direction, thought, from vector $u$. Clearly parallel, though.

#### Check Your Understanding C

##### Question

Select all vectors that are parallel:

<!-- -->

a.  $(-16,0,-24)$
b.  $(-4,0,-6)$
c.  $(3,0,-12)$
d.  $(-2,-7,-7)$

??? success "Answer"

    <!-- -->

    a.  $(-16,0,-24)$
    b.  $(-4,0,-6)$

    **Feedback**

    To determine which vectors are parallel, we look for vectors which are scalar multiples of other vectors in the list (that is, find vectors whose coordinates, when multiplied through by a constant, are the same as another vector in the list).

    From this, we can see that:

    $4(-4,0,-6) = (-16,0,-24)$

    Therefore,

    $(-4,0,-6)$ and $(-16,0,-24)$ are parallel.

#### Example 4

If $A~(1,-5,2)$ and $B~(-3,4,4)$ are opposite vertices of a parallelogram $OAPB$, with $O$ at the origin, find the coordinates of $P$.

??? success "Solution"

    This may be a question that you've done before. Likely not in three dimensions, but perhaps in the $xy$-plane, two dimensions. Let the coordinates of $P$ be $(a,b,c)$.

    In the diagram, the points $O,A,$ and $B$ are shown and position vectors $\overrightarrow{OA}$ and $\overrightarrow{OB}$ are plotted.

    Vectors ${\color{Mulberry}\overrightarrow{AP}}$ and ${\color{Mulberry}\overrightarrow{BP}}$ have been drawn in to complete the parallelogram.

    ![](../../../assets/cemc/calculus-and-vectors/79574e4d-ex4_3.png)

    From the diagram, we see that ${\color{Mulberry}\overrightarrow{AP}} \parallel \overrightarrow{OB}$ (opposite sides of a parallelogram are parallel).

    Not only are ${\color{Mulberry}\overrightarrow{AP}}$ and $\overrightarrow{OB}$ equal in direction, but they are also equal in magnitude (opposite sides of a parallelogram are equal in length).

    Thus, we have equal vectors. $\overrightarrow{AP}$ and $\overrightarrow{OB}$ are the same direction, and they're equal in magnitude. They're equal vectors. So we're going to use this to find the coordinates of point $P$.

    $$
    {\color{Mulberry}\overrightarrow{AP}}=\overrightarrow{OB}
    $$

    I think this next step right here is one that we can drop. Yes, we're using the triangle law. We're showing it. But I think really, we can jump right from the first line to the third.

    $$
    \overrightarrow{OP}-\overrightarrow{OA}=\overrightarrow{OB}
    $$

    What is $\overrightarrow{AP}$? Well, in component form, we're going to subtract the coordinates of $A$ from the coordinates of $P$.

    $$
    (a,b,c)-(1,-5,2)=(-3,4,4)
    $$

    That is, the $x$-coordinate becomes $a - 1$, the $y$-coordinate, $b + 5$, and the $z$-coordinate is $c - 2$. That's vector $AP$ in component form. And $OB$ we do the same thing. This one is a little easier in the subtraction, since we're subtracting the origin.

    $$
    (a-1,b+5,c-2)=(-3,4,4)
    $$

    Putting it all together we get

    $$
    \begin{align*} {\color{Mulberry}\overrightarrow{AP}}&=\overrightarrow{OB}\\ \overrightarrow{OP}-\overrightarrow{OA}&=\overrightarrow{OB}\\ (a,b,c)-(1,-5,2)&=(-3,4,4)\\ (a-1,b+5,c-2)&=(-3,4,4) \end{align*}
    $$

    For vectors to be equal, their components must be equal. That is, the $x$-component of vector $AP$ must equal the $x$-component of vector $OB$, or $a - 1 = -3$. This gives

    $$
    a-1=-3 \qquad b+5=4 \qquad c-2=4
    $$

    Solving, we get

    $$
    a=-2 \qquad b=-1 \qquad c=6
    $$

    Therefore, $P$ has coordinates $(-2,-1,6)$.

##### Alternate Solution

Here's an alternate way to look at this problem or solve this problem. We note that $\overrightarrow{OP}$ is the diagonal of the parallelogram.

So, by the parallelogram law,

$$
\begin{align*} \overrightarrow{OP}&=\overrightarrow{OB}+\overrightarrow{OA}\\ &=(-3,4,4)+(1,-5,2)\\ &=(-2,-1,6) \end{align*}
$$

Therefore, $P$ has coordinates $(-2,-1,6)$ as determined in the first solution. Maybe we should have thought of this solution using the parallelogram law first, since we had a parallelogram.

#### Example 5

$\overrightarrow{OA},\overrightarrow{OB}$, and $\overrightarrow{OC}$ are $3$ edges of a rectangular prism where $O=(0,0,0), A=(1,-3,4), B=(2,2,1)$, and $C=(-11,7,8)$. Find the coordinates of the other vertices, $D,E,F,$ and $G$ of the rectangular prism.

??? success "Solution"

    ![](../../../assets/cemc/calculus-and-vectors/5b7542bf-ex5_3.png)

    Well let's begin with $\overrightarrow{OD}$. If we find $\overrightarrow{OD}$, position vector, tail at the origin, then we'll have the coordinates of point $D$. So $\overrightarrow{OD}$ is equal to $\overrightarrow{OB}$ plus $\overrightarrow{BD}$, which is great. Except we don't know the coordinates for point $D$. So therefore, I can't get $\overrightarrow{BD}$. But I notice that $\overrightarrow{BD}$ is equal to $\overrightarrow{OC}$. That's a rectangular prism, so obviously, those two edges of the rectangular prism are in the same direction and equal in length. So they're equal vectors. So that is $\overrightarrow{OD}$ is equal to $\overrightarrow{OB} +\overrightarrow{OC}$. Well, $\overrightarrow{OB}$ is $(2, 2, 1)$, and $\overrightarrow{OC}$ is $(-11, 7, 8)$. I add the components, and I get negative $(-9, 9, 9)$.

    Notice that we could have shortened the solution slightly by going right to the second line. That is, vector od equals $\overrightarrow{OB} + \overrightarrow{OC}$. How so? Again, it's a parallelogram law. Yes, this is a rectangle. But a rectangle is a parallelogram by definition. So $\overrightarrow{OD} = \overrightarrow{OB} + \overrightarrow{OC}$. I could have skipped the first line and went straight to $(-9, 9, 9)$.

    $$
    \begin{align*}\overrightarrow{OD} &={\color{BrickRed}\overrightarrow{OB}}+{\color{NavyBlue}\overrightarrow{BD}}\\ &={\color{BrickRed}\overrightarrow{OB}}+{\color{Mulberry}\overrightarrow{OC}}\\ &= (2,2,1)+(-11,7,8)\\ &=(-9,9,9)\end{align*}
    $$

    Now would be a good time to just pause and attempt for yourself to find the three remaining vertices of this rectangular prism, $f$, $g$, and $e$.

    $$
    \begin{align*}\overrightarrow{OF}&=\overrightarrow{OA}+\overrightarrow{AF}\\ &=\overrightarrow{OA}+\overrightarrow{OC}\\ &=(-10,4,12)\end{align*}
    $$

    $$
    \begin{align*}\overrightarrow{OG}&=\overrightarrow{OB}+\overrightarrow{BG}\\ &=\overrightarrow{OB}+\overrightarrow{OA}\\ &=(3,-1,5)\end{align*}
    $$

    $$
    \begin{align*}\overrightarrow{OE}&=\overrightarrow{OG}+\overrightarrow{GE}\\ &=\overrightarrow{OG}+\overrightarrow{OC}\\ &=(-8,6,13)\end{align*}
    $$

    Therefore, the other $4$ vertices of the rectangular prism are as follows:

    $$
    D~(-9,9,9), G~(3,-1,5), F~(-10,4,12), \text{ and } E~(-8,6,13)
    $$

#### Example 6

Find the point on the $z$-axis that is equidistant from the points $A~(-5,2,1)$ and $B~(2,-6,3)$.

??? success "Solution"

    Let $P$ be the point on the $z$-axis that is equidistant from $A$ and $B$.

    Since t's on the z-axis, then the $x$ and $y$ coordinates are $0$. We'll let the $z$-coordinate be $z$.

    Thus, $P$ is $(0,0,z)$, with $z$ to be determined.

    Again, subtracting the components of point $P$ from the components of point $A$, we have $\overrightarrow{PA}=(-5,2,1-z)$ and subtracting the components of point $P$ from the components of point $B$ we get $\overrightarrow{PB}=(2,-6,3-z)$.

    The equidistant condition gives $\lvert \overrightarrow{PA} \rvert = \lvert \overrightarrow{PB} \rvert$.

    To solve, we can start by squaring both sides, which will be helpful since the magnitude formula has a square root.

    $\begin{aligned} \lvert \overrightarrow{PA} \rvert &= \lvert \overrightarrow{PB} \rvert \\ \therefore \lvert \overrightarrow{PA}\rvert^2 &= \lvert \overrightarrow{PB}\rvert^2 \\ 25+4+(1-z)^2 &= 4+36+(3-z)^2 \\ 29+1-2z+z^2 &= 40+9-6z+z^2\\ 4z&= 19 \\ z&=\dfrac{19}{4}\end{aligned}$

    Therefore, $P$ has coordinates $\left ( 0,0,\frac{19}{4} \right )$.

#### Check Your Understanding D

##### Question

Given the points:

$A(2,5,2) \quad B(3,-2,3) \quad C(4,5,5) \quad D(6,5,8)$

if all possible vectors between pairs of points are drawn, which two vectors will be equal?

??? success "Answer"

    $\vec{AC}$, $\vec{CD}$

    **Feedback**

    To determine which two pairs of points produce equal vectors, we calculate the difference between corresponding coordinates. (Remember tip minus tail)

    We can see that:

    $\begin{aligned} \vec{AC}&=(4,5,5)-(2,5,2) \\ &=(2,0,3) \end{aligned}$

    which is equal to

    $\begin{aligned} \vec{CD}&=(6,5,8)-(4,5,5) \\ &=(2,0,3) \end{aligned}$

    So the answer is:

    $\vec{AC}$, $\vec{CD}$

    Note: $\vec{AC}$, $\vec{CD}$ or $\vec{CD}$, $\vec{AD}$ or $\vec{CA}$, $\vec{DC}$ or $\vec{DC}$, $\vec{CA}$ are all valid answers, BUT $\vec{CA}$, $\vec{CD}$ is incorrect since these two vectors are opposite in direction.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 1: Check Your Understanding A | Question 01 |
| Lesson Part 2: Check Your Understanding B | Question 02—Version 1 |
| Lesson Part 3: Check Your Understanding C | Question 03 |
| Lesson Part 3: Check Your Understanding D | Question 04 |

## Review

### Question 01

Given the following vectors:

$\begin{aligned} \vec{a}&=(-7,-4,4) \\ \vec{b}&=(2,-3,7) \\ \vec{c}&=(4,-6,6) \\ \end{aligned}$

ind a single vector equivalent to the expression $\vec{a}+3\vec{b}-4\vec{c}$

??? success "Answer"

    $(-17,11,1)$

    **Feedback**

    We can distribute the coefficients of each vector by multiplying, as follows:

    $\begin{aligned} &\vec{a}:1\left(-7,-4,4\right) &&= \left(1(-7),1(-4),1(4)\right) &&= \left(-7,-4,4\right)\\ &\vec{b}:3\left(2,-3,7\right) &&= \left(3(2),3(-3),3(7)\right) &&= \left(6,9,21\right)\\ &\vec{c}:-4\left(4,-6,6\right) &&= \left(-4(4),-4(-6),-4(6)\right) &&= \left(-16, 24, -24\right)\\ \end{aligned}$

    To find the components of the resultant vector, we sum the corresponding individual components of each vector. For example, we would sum the $x$-components of each of these new vectors to obtain the $x$-component of the resultant vector, and similarly for the $y$ and $z$ components.

    Thus, the answer is:

    $\begin{aligned} \vec{a}+3\vec{b}-4\vec{c} &=\left(-7+(6)+(-16),-4+(-9)+(24),4+(21)+(-24)\right) \\ &=(-17,11,1) \end{aligned}$

### Question 02—Version 1

Given the following vectors:

$\vec{a}=3\hat{i}+4\hat{j}$

$\vec{b}=2\hat{i}+3\hat{j}$

Calculate $\left|-2\vec{a}-2\vec{b}\right|$

#### Answer—Version 1

$10\sqrt{2}$

#### Feedback—Version 1

To calculate the given magnitude, we begin by simplifying $-2\vec{a}-2\vec{b}$, which becomes:

$\left(-2(3)+-2(-2),-2(4)+-2(3),-2(0)+-2(0)\right)=(-2,-14,0)$

We then evaluate the magnitude of this resulting vector:

$\begin{aligned} \left|-2\vec{a}-2\vec{b}\right|&=\left|(-2,-14,0)\right| \\ &= \sqrt{(-2)^{2}+(-14)^{2}+(0)^{2}} \\ &= 10\sqrt{2} \end{aligned}$

### Question 02—Version 2

Given the following vectors:

$\vec{a}=2\hat{i}+\hat{j}+2\hat{k}$

$\vec{b}=3\hat{i}-\hat{j}+4\hat{k}$

Calculate $\left|2\vec{a}+\vec{b}\right|$

#### Answer—Version 2

$\sqrt{66}$

#### Feedback—Version 2

To calculate the given magnitude, we begin by simplifying $2\vec{a}+\vec{b}$, which becomes:

$\left(2(-2)+1(3),2(1)+1(-1),2(2)+1(4)\right)=(-1,-1,8)$

We then evaluate the magnitude of this resulting vector:

$\begin{aligned} \left|2\vec{a}+\vec{b}\right|&=\left|(-1,1,8)\right| \\ &= \sqrt{(-1)^{2}+(1)^{2}+(8)^{2}} \\ &= \sqrt{66} \end{aligned}$

### Question 03

Select all vectors that are parallel:

<!-- -->

a.  $(-16,0,-24)$
b.  $(-4,0,-6)$
c.  $(3,0,-12)$
d.  $(-2,-7,-7)$

??? success "Answer"

    <!-- -->

    a.  $(-16,0,-24)$
    b.  $(-4,0,-6)$

    **Feedback**

    To determine which vectors are parallel, we look for vectors which are scalar multiples of other vectors in the list (that is, find vectors whose coordinates, when multiplied through by a constant, are the same as another vector in the list).

    From this, we can see that:

    $4(-4,0,-6) = (-16,0,-24)$

    Therefore,

    $(-4,0,-6)$ and $(-16,0,-24)$ are parallel.

### Question 04

Given the points:

$A(2,5,2) \quad B(3,-2,3) \quad C(4,5,5) \quad D(6,5,8)$

if all possible vectors between pairs of points are drawn, which two vectors will be equal?

??? success "Answer"

    $\vec{AC}$, $\vec{CD}$

    **Feedback**

    To determine which two pairs of points produce equal vectors, we calculate the difference between corresponding coordinates. (Remember tip minus tail)

    We can see that:

    $\begin{aligned} \vec{AC}&=(4,5,5)-(2,5,2) \\ &=(2,0,3) \end{aligned}$

    which is equal to

    $\begin{aligned} \vec{CD}&=(6,5,8)-(4,5,5) \\ &=(2,0,3) \end{aligned}$

    So the answer is:

    $\vec{AC}$, $\vec{CD}$

    Note: $\vec{AC}$, $\vec{CD}$ or $\vec{CD}$, $\vec{AD}$ or $\vec{CA}$, $\vec{DC}$ or $\vec{DC}$, $\vec{CA}$ are all valid answers, BUT $\vec{CA}$, $\vec{CD}$ is incorrect since these two vectors are opposite in direction.

## Exercises

1.  Given that $\vec{u} = s\hat{i} + t\hat{j} + d\hat{k}$ and $\vec{v} = p\hat{i} + q\hat{j} + r\hat{k}$, show how

    <!-- -->

    a.  the vector $\vec{u} - \vec{v}$ can be written in the form $a\hat{i} + b\hat{j} + c\hat{k}$.
    b.  the vector $m\vec{u}$ can be written in the form $a\hat{i} + b\hat{j} + c\hat{k}$.

2.  Given that $\vec{u} = 3\hat{i} - \hat{j} + 4\hat{k}$ and $\vec{v} = -\hat{i} + 2\hat{j} + 5\hat{k}$, write each of the following in the form $a\hat{i} + b\hat{j} + c\hat{k}$.

    <!-- -->

    a.  $5 \vec{u}$
    b.  $\vec{u} + \vec{v}$
    c.  $-2\vec{u} + \vec{v}$
    d.  $3(\vec{u} - 2\vec{v})$

3.  In each case, determine vector $\overrightarrow{AB}$.

    <!-- -->

    a.  $A~(2, -1), B~(2, -5)$
    b.  $A~(1, 7), B~(2, -4)$
    c.  $A~(3, 5, 1), B~(-6, 5, -2)$
    d.  $A~(4, -2, 4), B~(8, -10, 6)$

4.  Determine if the following set of points is collinear.

    <!-- -->

    a.  $P~(2, -1), Q~(8, 6), R~(14, 10)$
    b.  $E~(-4, 3), F~(-2, 2), G~(-6, 4)$
    c.  $M~(5, 1, -2), N~(8, 7, 4), P~(14, 19, 16)$
    d.  $X~(2, -1, 4), Y~(3, 4, -2), Z~(1, -1, 10)$

5.  Prove that $A~(-5, 9, 3), B~(5, 7, 9)$, and $C~(20, 4, 18)$ are collinear. What is the ratio $\left \lvert \overrightarrow{AB} \right \rvert : \left \lvert \overrightarrow{BC} \right \rvert$?

6.  $A~(2, -1, 4), B~(6, 2, 8)$, and $C~(3, -2, 5)$ are three of the vertices of parallelogram $ABCD$. Determine the coordinates of $D$.

7.  Find a point on the $x$-axis which is equidistant from the points $A~(1, -6, 1)$ and $B~(4, 1, -3)$.

8.  A *parallelepiped* is a $3$-dimensional figure having $6$ sides, each of which is a parallelogram. Given the points $O~(0, 0, 0), X~(0, 3, -1), Y~(2, 0, 4)$, and $Z~(3, -1, 0)$, consider a parallelepiped such that the vectors $\overrightarrow{OX}, \overrightarrow{OY}$, and $\overrightarrow{OZ}$ form three edges which meet at $O$. Determine the coordinates of the other $4$ vertices.

??? success "Answers"

    1.  <!-- -->

        a.  $\vec{u} - \vec{v} = (s - p)\hat{i} + (t - q)\hat{j} + (d - r)\hat{k}$
        b.  $m\vec{u} = (ms)\hat{i} + (mt)\hat{j} + (md)\hat{k}$

    2.  <!-- -->

        a.  $15\hat{i} - 5\hat{j} + 20\hat{k}$
        b.  $2\hat{i} + \hat{j} + 9\hat{k}$
        c.  $-7\hat{i} + 4\hat{j} - 3\hat{k}$
        d.  $15\hat{i} - 15\hat{j} - 18\hat{k}$

    3.  <!-- -->

        a.  $\overrightarrow{AB} = (0, -4)$
        b.  $\overrightarrow{AB} = (1, -11)$
        c.  $\overrightarrow{AB} = (-9, 0, -3)$
        d.  $\overrightarrow{AB} = (4, -8, 2)$

    4.  <!-- -->

        a.  Not collinear
        b.  Collinear
        c.  Collinear
        d.  Not collinear

    5.  $3\overrightarrow{AB} = 2\overrightarrow{BC}$; ratio is $2:3$

    6.  $D~(-1, -5, 1)$

    7.  $(-2, 0, 0)$

    8.  $(2, 3, 3), (3, 2, -1), (5, -1, 4), (5, 2, 3)$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} 5\vec{u} &= 5\left(3\hat{i} - \hat{j} + 4\hat{k} \right) \\ &= 5(3)\hat{i} - 5\hat{j} + 5(4)\hat{k} \\ &= 15\hat{i} - 5\hat{j} + 20\hat{k} \end{align*}
            $$

        b.  &nbsp;

            $$
            \begin{align*} \vec{u} + \vec{v} &= \left(3\hat{i} - \hat{j} + 4\hat{k} \right) + \left((-1)\hat{i} + 2\hat{j} + 5\hat{k} \right)\\ &= (3-1)\hat{i} + (-1 + 2)\hat{j} + (4 + 5)\hat{k} \\ &= 2\hat{i} + \hat{j} + 9\hat{k} \end{align*}
            $$

        c.  &nbsp;

            $$
            \begin{align*} -2\vec{u} + \vec{v} &= -2\left(3\hat{i} - \hat{j} + 4\hat{k} \right) + \left((-1)\hat{i} + 2\hat{j} + 5\hat{k} \right)\\ &= \left(-6\hat{i} + 2\hat{j} - 8\hat{k} \right) + \left((-1)\hat{i} + 2\hat{j} + 5\hat{k} \right)\\ &= (-6 -1)\hat{i} + (2 + 2)\hat{j} + (-8 + 5)\hat{k} \\ &= -7\hat{i} + 4\hat{j} - 3\hat{k} \end{align*}
            $$

        d.  &nbsp;

            $$
            \begin{align*} 3(\vec{u} - 2\vec{v}) &= 3\left[\left(3\hat{i} - \hat{j} + 4\hat{k} \right) - 2\left((-1)\hat{i} + 2\hat{j} + 5\hat{k} \right) \right]\\ &= 3\left[\left(3\hat{i} - \hat{j} + 4\hat{k} \right) + \left(2\hat{i} - 4\hat{j} - 10\hat{k} \right) \right]\\ &= 3\left[(3 + 2)\hat{i} + (-1 -4)\hat{j} + (4 -10)\hat{k} \right]\\ &= 3\left[5\hat{i} - 5\hat{j} - 6\hat{k} \right]\\ &= 15\hat{i} - 15\hat{j} - 18\hat{k} \end{align*}
            $$

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  $\overrightarrow{PQ} = (6, 7); \overrightarrow{QR} = (6, 4)$, which are not scalar multiples. Hence the points are non-collinear.
        b.  $\overrightarrow{EF} = (2, -1); \overrightarrow{FG} = (-4, 2) = -2\overrightarrow{EF}$, so the vectors are scalar multiples. Hence the points are collinear.
        c.  $\overrightarrow{MN} = (3, 6, 6); \overrightarrow{NP} = (6, 12, 12) = 2\overrightarrow{MN}$, so the vectors are scalar multiples. Hence the points are collinear.
        d.  $\overrightarrow{XY} = (1, 5, -6); \overrightarrow{YZ} = (-2, -5, 12)$, which are not scalar multiples. Hence the points are non-collinear.

    5.  There is no solution provided for this question.

    6.  ![Parallelogram ABCD, AB parallel to DC](../../../assets/cemc/calculus-and-vectors/9b4d8054-solution6.png) Let $D = (x, y, z)$. Then $\overrightarrow{AB} = (4, 3, 4), \overrightarrow{DC} = (3 - x, -2 - y, 5 - z)$. From the diagram, since $ABCD$ is a parallelogram,

        $$
        \begin{align*} \overrightarrow{AB} &= \overrightarrow{DC} \\ (4, 3, 4) &= (3 - x, -2 - y, 5 - z) \end{align*}
        $$

        Equating components,

        $$
        \begin{align*} 3 - x &= 4 \\ x &= -1 \end{align*}
        $$

        $$
        \begin{align*} -2 - y &= 3 \\ y &= -5 \end{align*}
        $$

        $$
        \begin{align*} 5-z & = 4\\ z & = 1 \end{align*}
        $$

        Therefore $D = (-1, -5, 1)$.\
        Alternatively, you could also use $\vec{AD} = \vec{BC}$.

    7.  There is no solution provided for this question.

    8.  ![Parallelepiped with vertices X,D,E,F,Z,G,Y,O; OX, OY, OZ meet at O](../../../assets/cemc/calculus-and-vectors/66a4e531-solution8.png) Consider the parallelepiped $OXFZEGDY$ as shown, with $\overrightarrow{OX}$, $\overrightarrow{OY}$, and $\overrightarrow{OZ}$ sharing common vertex $O$. Since each face is a parallelogram, we have

        $$
        \begin{align*} \overrightarrow{OD} &= \overrightarrow{OY} + \overrightarrow{YD} \\ &= \overrightarrow{OY} + \overrightarrow{OX} \\ &= (2, 0, 4) + (0, 3, -1) \\ &= (2, 3, 3) \end{align*}
        $$

        Therefore, $D = (2, 3, 3)$.

        $$
        \begin{align*} \overrightarrow{OE} &= \overrightarrow{OZ} + \overrightarrow{ZE} \\ &= \overrightarrow{OZ} + \overrightarrow{OY} \\ &= (3, -1, 0) + (2, 0, 4) \\ &= (5, -1, 4) \end{align*}
        $$

        Therefore, $E = (5, -1, 4)$.

        $$
        \begin{align*} \overrightarrow{OF} &= \overrightarrow{OZ} + \overrightarrow{ZF} \\ &= \overrightarrow{OZ} + \overrightarrow{OX} \\ &= (3, -1, 0) + (0, 3, -1) \\ &= (3, 2, -1) \end{align*}
        $$

        Therefore, $F = (3, 2, -1)$.

        $$
        \begin{align*} \overrightarrow{OG} &= \overrightarrow{OE} + \overrightarrow{EG} \\ &= \overrightarrow{OE} + \overrightarrow{OX} \\ &= (5, -1, 4) + (0, 3, -1) \\ &= (5, 2, 3) \end{align*}
        $$

        Therefore, $G = (5, 2, 3)$.
