---
title: "Equations of Lines in \\(\\mathbb{R}^3\\)"
source: "https://courseware.cemc.uwaterloo.ca/11/30/assignments/172"
course: "Calculus and Vectors"
---

# Equations of Lines in \\(\\mathbb{R}^3\\)

## Lesson Part 1

### Introduction

Three ways of describing a line in $\mathbb{R}^2$ have been discussed so far:

**Vector Equation**

$$
\vec{r} = \vec{r}_0 +t \vec{d} , t\in\mathbb{R}
$$

$\vec{r}_0$ is a position vector given by a point on the line, and $\vec{d}$ is the direction vector for the line.

**Parametric Equations**

We can get these easily from the vector equation if we let $\vec{r}_0$ be equal to $(x_0, y_0)$ and the direction vector be $(a, b)$. Then we get the following parametric equations:

$$
\begin{align*} x &= x_0 + ta,\\ y &= y_0 + tb, ~t \in \mathbb{R} \end{align*}
$$

**Scalar Equation**

$$
Ax+By+C = 0
$$

Or again, if you recall, the vector $(A, B)$ is the normal vector to the line.

It turns out that there is a natural extension of the vector and parametric equation descriptions to lines in $\mathbb{R}^3$ ($3$-space).

However, the scalar equation does not generalize as it is defined by the normal vector to a line.

Since there are infinitely many normals to a given line in $3$ dimensions, there is no valid definition.

This doesn't seem to intuitively follow. One might think that if we move to the third dimension, isn't, for example, $Ax + By + Cz + D = 0$, isn't this the scalar equation of a line in $\mathbb{R}^3$? And as we will see as we move along here, the answer to that question is a resounding no. Definitely not. Something quite different.

### Vector Equation of a Line in $\mathbb{R}^3$

Similar to the case in $2$ dimensions, the vector equation of a line in $\mathbb{R}^3$ can be described using a point on the line and a direction vector for the line. In fact, that's all we need.

Let $P_0~(x_0, y_0, z_0)$ be a specific point on the line.

Let $P~(x, y, z)$ be an arbitrary point on the line.

![](../../../assets/cemc/calculus-and-vectors/c02ef497-line_2.png)

Using the triangle law of vector addition,

$\begin{aligned} \overrightarrow{OP} &= \overrightarrow{OP_0} + \overrightarrow{P_0P} \\ (x, y, z) &= (x_0, y_0, z_0) + t\vec{d}\\ \text{or } \vec{r}&=\vec{r}_0+t\vec{d},~t \in \mathbb{R} \end{aligned}$

where $\vec{d}=(a,b,c)$

is a direction vector for the line and where, again, $t$ is a parameter. What $t$? Well, all $t$. In fact, each new value of $t$ gives a distinct point $P$ on the line. And if we let $t$ be all real values, we get every point on this line $l$.

![Line l and vector d are parallel to each other](../../../assets/cemc/calculus-and-vectors/355d861a-line_3.png)

Thus, $\vec{r}=\vec{r}_0+t\vec{d},~t \in \mathbb{R}$ is the vector equation of a line in $\mathbb{R}^3$.

### Parametric Equations of a Line in $\mathbb{R}^3$

Considering the individual components of the vector equation of a line in $3$-space gives the parametric equations

$$
\begin{align*}x &= x_0 + ta \\y &= y_0 + tb \\z &= z_0 + tc\end{align*}
$$

where $t \in \mathbb{R}$

and $\vec{d} = (a, b, c)$ is a direction vector of the line.

Using the three parametric equations and rearranging each to solve for $t$ (e.g., $x=x_0+ta$ gives $x-x_0=ta$), gives the symmetric equations of a line in $\mathbb{R}^3$:

$$
t = \dfrac{x-x_0}{a}, \quad t=\dfrac{y-y_0}{b}, \quad t = \dfrac{z-z_0}{c}
$$

So these are new equations that we have not seen to this point. And since these are all equal to $t$, they're all equal to one another. And this is our symmetric equation for a line in $\mathbb{R}^3$.

$$
\therefore \dfrac{x-x_0}{a} = \dfrac{y-y_0}{b} = \dfrac{z-z_0}{c}, ~~ a \neq 0, b\neq 0, c\neq 0
$$

Now, we have these denominators, $a$, $b$, $c$, given by the direction vector of the line. And clearly, then, since they're denominators, we require that each of them is not equal to $0$. Which begs the obvious question, well, OK, what happens to the symmetric equation of a line in $\mathbb{R}^3$ when one of the components of the direction vector is $0$? And this is a question that we will answer once we get to example 2.

### Check Your Understanding A

#### Question

Find a direction vector for a line parallel to

$\vec{r}=(4,-5,1)+t(5,-6,-4)$

Note: Answer in the form $(x, y, z)$.

??? success "Answer"

    $\vec{d}=(5,-6,-4)$

    **Feedback**

    Below are solutions for finding a direction vector given different types of equation of a line.

    <!-- -->

    1.  The symmetric equation of a line $\dfrac{x-a}{d_1}=\dfrac{y-b}{d_2}=\dfrac{z-c}{d_3}$ has a direction vector $\left(d_1, d_2, d_3\right)$.
    2.  A direction vector for a line passing through points $P$ and $Q$ is $\overrightarrow{P Q}$.
    3.  The parametric equation of the line $x=d_1 t+a$, $y=d_2 t+b$, $z=d_3 t+c$ has a direction vector $\left(d_1, d_2, d_3\right)$.
    4.  The vector equation of the line $\vec{r}=(a, b, c)+t\left(d_1, d_2, d_3\right)$ has direction vector $\vec{d}=\left(d_1, d_2, d_3\right)$.

    Hence the vector equation of the line $\vec{r}=(4,-5,1)+t(5,-6,-4)$ has a direction vector $\vec{d}=(5,-6,-4)$.

## Lesson Part 2

### Examples

#### Example 1—Part A

Find the vector, parametric, and symmetric equations of the line through $P_0~(3,7,-2)$ with direction vector $(1,-3,2)$.

??? success "Solution"

    The vector equation of the line is given by position vector $\overrightarrow{OP_0}$ which is just $(3,7,-2)$. And added to that we take $t$ multiplied by the direction vector $(1,-3,2)$, which gives $(x, y, z) = (3, 7, -2) + t(1, -3, 2), ~ t \in \mathbb{R}$.

    The parametric equations of the line we can get quite easily just by looking at the vector equation and writing each of the components $x$, $y$, and $z$ individually. We have

    $$
    \begin{align*}x &= 3 + t \\y &= 7 - 3t \\z &= -2 + 2t, ~t \in \mathbb{R}\end{align*}
    $$

    And finally, the symmetric equations of this line in $\mathbb{R}^3$.

    $\dfrac{x - x_0}{a}$ becomes $\dfrac{x - 3}{1}$, which gives

    $$
    \dfrac{x - 3}{1} = \dfrac{y - 7}{-3} = \dfrac{z + 2}{2}
    $$

#### Example 1—Part B

Find two other points on the line.

??? success "Solution"

    We already have the point $(3,7,-2)$. That's given when $t = 0$ in either the vector equation or the parametric equations.

    Using the vector equation of the line, set $t=-1$ and $t=1$ to find two points on the line.

    When $t = -1$, we get $(x, y, z) = (3, 7, -2) - (1, -3, 2)=(2, 10, -4)$.

    When $t = 1$, we get $(x, y, z) = (3, 7, -2) + (1, -3, 2) = (4, 4, 0)$.

#### Example 1—Part C

Is $(-1,19,8)$ on the line?

??? success "Solution"

    A method to determine if $(-1, 19, 8)$ is on the line is to solve for $t$ using one of the parametric equations and substitute this value for $t$ into the other two parametric equations.

    So, we'll begin with the parametric equation for $x$, which is $x = 3 + t$. So the point that we're being asked to investigate has $x$-coordinate $-1$. So we will substitute $-1$ in to this parametric equation. We get $-1 = 3 + t$ and so $t = -4$.

    Substituting $t = -4$ into the parametric equation for $y$ gives $y = 7 - 3(-4) = 19$, which is consistent with the point that we're being asked to investigate.

    Substituting $t=-4$ into the equation for $z$ gives $z= -2 + 2(-4) = -10$, which is not consistent with the point ($z=8$).

    Therefore, the point $(-1, 19, 8)$ is not on the line.

    An alternative method is to substitute the coordinates of the point into the symmetric equations and verify that the equations are consistent. Substituting gives

    $$
    \dfrac{x - 3}{1} = \dfrac{-1 - 3}{1} = -4 \quad \dfrac{y - 7}{-3} = \dfrac{19 - 7}{-3} = -4 \quad \dfrac{z + 2}{2} = \dfrac{8 + 2}{2} = 5
    $$

    which is inconsistent (since $-4\neq 5$), so the point $(-1,19,8)$ is not on the line.

### Check Your Understanding B

#### Question

Which one of the following points lies on the line $\vec{r}=(1,1,3)+t(2,-6,-4)$?

<!-- -->

a.  $(-1,-5,7)$
b.  $(3,7,-1)$
c.  $(5,-3,-1)$
d.  $(-1,7,7)$

??? success "Answer"

    d\) $(-1,7,7)$

    **Feedback**

    Consider the equation of the line written in parametric form $x=2 t+1$, $y=(-(6 t))+1$, $z=(-(4 t))+3$.

    To determine if a given point lies on the line we may:

    <!-- -->

    1.  Substitute in the $x$-coordinate of the point into the parametric equation for $x$.
    2.  Solve for $t$.
    3.  Substitute the value for $t$ into the parametric equations for $y$ and $z$ to check if the point satisfies the equation of the line.

## Lesson Part 3

### Examples

#### Example 2

Find the parametric and symmetric equations of the line passing through $P~(2, -5, 3)$ and $Q~(-4, -5, 7)$.

??? success "Solution"

    Well, to find the equation of the line in any form think about what we need. We need a point on the line and the direction of the line.

    Using the two points we may find a direction vector for the line; $\vec{d} = \overrightarrow{PQ} = (-6, 0, 4)$.

    This gives the parametric equations

    $$
    \begin{align*}x &= 2 - 6t \\y &= -5 \\z &= 3 + 4t, \ t\in \mathbb{R}\end{align*}
    $$

    Again, you can see here that I used $P$ as being the point on the line. I could have used $Q$ as the point on the line, in which case we would have got different parametric equations. So you'll recall that these parametric equations for a line are not unique. And we can see that here.

    We're also asked to determine the symmetric equations for this line. So, solving each of these parametric equations for $t$, $x = 2 - 6t$ becomes $t = \dfrac{x - 2}{-6}$. But then when we get to the parametric question for $y$ we have no value for $t$. We cannot solve.

    We'll skip ahead to $z$, and we'll talk about $y$ in a minute. $z = 3 + 4t$, we solve for $t$, we get $\dfrac{z - 3}{4}$. Since both these are equal to $t$ then we get

    $$
    \frac{x - 2}{-6} = \frac{z - 3}{4}
    $$

    But again, here is this symmetric equation where we have a direction vector for the line and it has a $y$ component that is equal to $0$. And this is what we spoke of earlier.

    What we do is we separate this $y$-coordinate. So $y$ is constant. So we just write $y = -5$.

    Since $y$ is independent of the value of $t$, we write $y=-5$ as part of the symmetric equation.

    Therefore, the symmetric equation is

    $$
    \frac{x - 2}{-6} = \frac{z - 3}{4}, y = -5
    $$

    This happens when we have a component of the direction vector equal to $0$.

    Further, if two of the components of a direction vector are equal to $0$, then there are no symmetric equations for the line.

## Lesson Part 4

### Examples

Now it's time to challenge. This is a difficult example. We will work through this slowly, looking at each of the lines here. And it may be that once we're through that this is something that requires you to go back and look at a couple of times. Example 3 asks us to prove a theorem. And then in example 4, we will proceed to use the theorem.

#### Example 3

Lines $L_1$ and $L_2$ are two lines in $\mathbb{R}^3$ defined by the following vector equations:

$$
L_1= \overrightarrow{OP_1} + t\vec{d_1}, \ t\in \mathbb{R} , \quad L_2=\overrightarrow{OP_2}+s\vec{d_2}, \ s\in\mathbb{R}
$$

Prove that the lines are coincident (they are identical lines) **if and only if** $\overrightarrow{OP_1}-\overrightarrow{OP_2}$ and $\vec{d_1}$ are scalar multiples of $\vec{d_2}$.

??? success "Solution"

    First, we must discuss the phrase **if and only if**. And my apologies here if you are familiar with the phrase **if and only if** and you know what this involves. But I will proceed to explain it anyway.

    When asked to prove an “$A$ if and only if $B$” statement, we are required to prove that $A$ implies $B$ (if $A$ is true, then $B$ is true), but also that $B$ implies $A$ (if $B$ is true, then $A$ is true).

    In the example given, this means that we are required to prove the following two parts:

    <!-- -->

    -   **Part 1 (the forward direction)**\
        Prove that if the lines are coincident (if $L_1=L_2$), then $\overrightarrow{OP_1}-\overrightarrow{OP_2}$ and $\vec{d_1}$ are scalar multiples of $\vec{d_2}$.
    -   **Part 2 (the backward direction)**\
        Prove, the converse statement, that if $\overrightarrow{OP_1}-\overrightarrow{OP_2}$ and $\vec{d_1}$ are scalar multiples of $\vec{d_2}$, then the lines are coincident.

    **Proof of Part 1:** Prove that if the lines are coincident (if $L_1=L_2$), then $\overrightarrow{OP_1}-\overrightarrow{OP_2}$ and $\vec{d_1}$ are scalar multiples of $\vec{d_2}$.

    Part 1 has two statements to prove.

    These are

    <!-- -->

    i.  if the lines are coincident (if $L_1=L_2$), then $\overrightarrow{OP_1}-\overrightarrow{OP_2}$ is a scalar multiple of $\vec{d_2}$; and
    ii. if the lines are coincident (if $L_1=L_2$), then $\vec{d_1}$ is a scalar multiple of $\vec{d_2}$.

    **Proof of Part 1 (i)**

    Assume that $L_1=L_2$.

    We must prove that $\overrightarrow{OP_1}-\overrightarrow{OP_2}$ is a scalar multiple of $\vec{d_2}$.

    Since $\overrightarrow{OP_1} \in L_1$\
    (we can see this by going back to the definition of what $L_1$ is, and substituting $t = 0$, which gives $L_1 = \overrightarrow{OP_1} + t\vec{d_1}$)\
    and since $L_1=L_2$\
    (that's our hypothesis)\
    then $\overrightarrow{OP_1}\in L_2$\
    (looking back to the definition, $L_2 = \overrightarrow{OP_2} + s\vec{d_2}$).

    Therefore, $\overrightarrow{OP_1}=\overrightarrow{OP_2}+s\vec{d_2}$ for some $s$ (by the definition of $L_2$).

    Then $\overrightarrow{OP_1}-\overrightarrow{OP_2}=s\vec{d_2}$, so $\overrightarrow{OP_1}-\overrightarrow{OP_2}$ is a scalar multiple of $\vec{d_2}$.

    **Proof of Part 1 (ii)**

    Assume that $L_1=L_2$. We must prove that $\vec{d_1}$ is a scalar multiple of $\vec{d_2}$.

    We have that $\overrightarrow{OP_1}+\vec{d_1}\in L_1$ (let $t=1$ in $L_1 =\overrightarrow{OP_1} +t\vec{d_1}$) and since $L_1=L_2$, then $\overrightarrow{OP_1}+\vec{d_1}\in L_2$.

    Hence, we get $\overrightarrow{OP_1}+\vec{d_1}=\overrightarrow{OP_2}+s\vec{d_2}$ for some $s$ (since $L_2 = \overrightarrow{OP_2} + s\vec{d_2}$).

    Since $\overrightarrow{OP_1}\in L_1$ and $L_1=L_2$, then $\overrightarrow{OP_1}\in L_2$ and so $\overrightarrow{OP_1}=\overrightarrow{OP_2}+q\vec{d_2}$ for some $q$.

    Subtracting these two equations, $\overrightarrow{OP_1}+\vec{d_1}=\overrightarrow{OP_2}+s\vec{d_2}$ and $\overrightarrow{OP_1}=\overrightarrow{OP_2}+q\vec{d_2}$, we get $\vec{d_1}=s\vec{d_2}-q\vec{d_2}$ or $\vec{d_1}=(s-q)\vec{d_2}$ for some scalar $s-q$.

    Hence, $\vec{d_1}$ is a scalar multiple of $\vec{d_2}$.

    Therefore, if the lines are coincident, then both $\overrightarrow{OP_1}-\overrightarrow{OP_2}$ and $\vec{d_1}$ are scalar multiples of $\vec{d_2}$.

    **Proof of Part 2:** Prove that if $\overrightarrow{OP_1}-\overrightarrow{OP_2}$ and $\vec{d_1}$ are scalar multiples of $\vec{d_2}$, then the lines are coincident.

    The line $L_1$ is defined by vectors $\overrightarrow{OP_1}$ and $\overrightarrow{OP_1}+\vec{d_1}$.

    If we can show that $L_2$ is also defined by these same two vectors, $\overrightarrow{OP_1}$ and $\overrightarrow{OP_1}+\vec{d_1}$, then $L_1=L_2$. And this is similar to showing that two points are on one line. And we can show that we have another line that also contains these same two points. Then the two lines are equal to one another.

    Since $\overrightarrow{OP_1}-\overrightarrow{OP_2}$ is a scalar multiple of $\vec{d_2}$, we have $\overrightarrow{OP_1}-\overrightarrow{OP_2}=c\vec{d_2}$ or, rearranging, $\overrightarrow{OP_1}=\overrightarrow{OP_2}+c\vec{d_2}$ for some $c$.

    Since $\overrightarrow{OP_1}=\overrightarrow{OP_2}+c\vec{d_2}$, then $\overrightarrow{OP_1}\in L_2$, by the definition of $L_2$. Look back to the definition of $L_2$.

    Similarly, $\vec{d_1}$ is a scalar multiple of $\vec{d_2}$ and so $\vec{d_1}=k\vec{d_2}$ for some scalar $k$.

    Adding this equation to our previous equation $\overrightarrow{OP_1}=\overrightarrow{OP_2}+c\vec{d_2}$, we get

    $$
    \begin{align*}\overrightarrow{OP_1}+\vec{d_1}&=\overrightarrow{OP_2}+c\vec{d_2}+k\vec{d_2}\\&=\overrightarrow{OP_2}+(c+k)\vec{d_2}\\&=\overrightarrow{OP_2}+l\vec{d_2}, \ \ \text {for some }l\end{align*}
    $$

    And again we notice the right side of this equation, again, is just the definition of $L_2$.

    Therefore, $\overrightarrow{OP_1}+\vec{d_1}\in L_2$.

    Thus, $L_2$ is defined by the same two vectors, $\overrightarrow{OP_1}$ and $\overrightarrow{OP_1}+\vec{d_1}$, as $L_1$ and so $L_1=L_2$.

    The lines $L_1$ and $L_2$ are coincident *if and only if* $\overrightarrow{OP_1}-\overrightarrow{OP_2}$ and $\vec{d_1}$ are scalar multiples of $\vec{d_2}$.\
    $\square$

    So again, that is a very challenging proof. I commend you if you were able to follow that and understand most of what I said. I mention that that may require you to review this a couple of times just to have a look through it again—well worth the time.

## Lesson Part 5

### Examples

Let's go onto example 4 and use this theorem that we just proved.

#### Example 4

Determine if the lines $L_1=(-1,0,2)+t(2,-6,-2), \ t\in \mathbb{R}$ and $L_2=(-22,63,23)+s(-7,21,7), \ s\in \mathbb{R}$ are coincident.

??? success "Solution"

    From the previous example, we know that the two lines $L_1= \overrightarrow{OP_1} + t\vec{d_1}, \ t\in \mathbb{R}$ and $L_2=\overrightarrow{OP_2}+s\vec{d_2}, \ s\in\mathbb{R}$ are coincident if $\overrightarrow{OP_1}-\overrightarrow{OP_2}$ and $\vec{d_1}$ are scalar multiples of $\vec{d_2}$.

    In our example, we want to know, is $\overrightarrow{OP_1}-\overrightarrow{OP_2}$ a scalar multiple of $\vec{d_2}$. So $\overrightarrow{OP_1}-\overrightarrow{OP_2}$ would be $(-1,0,2)-(-22,63,23)$. So we want to know if that vector is a scalar multiple of $\vec{d_2}$. But we also want to know is vector $\vec{d_1}$ a scalar multiple of $\vec{d_2}$. And $\vec{d_1}$, the direction vector for $L_1$, is $(2,-6,-2)$. If these are scalar multiples of $(-7,21,7)$, then $L_1$ and $L_2$ are coincident.

    Well, let's answer the last question first; it's easiest. Clearly, $(2,-6,-2)=-\frac{2}{7}(-7,21,7)$ and so $\vec{d_1}$, $(2,-6,-2)$, is a scalar multiple of $\vec{d_2}$, $(-7,21,7)$.

    Since $\overrightarrow{OP_1}-\overrightarrow{OP_2} = (-1,0,2)-(-22,63,23)=(21,-63,-21)=-3(-7,21,7) = -3\vec{d_2}$, then this vector is also a scalar multiple of $\vec{d_2}$, $(-7,21,7)$.

    Therefore, by our previous theorem, in example 3, the lines $L_1$ and $L_2$ are coincident.

    So, that concludes this module. To this point we have considered vectors, vector equations, parametric equations, and scalar equations, in $\mathbb{R}^2$ ($2$-space). We have also considered vector, parametric, and symmetric equations in $\mathbb{R}^3$. And next module we will learn how to find the points of intersection between lines in both $2$-space and $3$-space.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 1: Check Your Understanding A | Question 01—Version 1 |
| Lesson Part 2: Check Your Understanding B | Question 03—Version 1 |

## Review

### Question 01—Version 1

Find a direction vector for a line parallel to

$\vec{r}=(4,-5,1)+t(5,-6,-4)$

Note: Answer in the form $(x, y, z)$.

#### Answer—Version 1

$\vec{d}=(5,-6,-4)$

#### Feedback—Version 1

Below are solutions for finding a direction vector given different types of equation of a line.

<!-- -->

1.  The symmetric equation of a line $\dfrac{x-a}{d_1}=\dfrac{y-b}{d_2}=\dfrac{z-c}{d_3}$ has a direction vector $\left(d_1, d_2, d_3\right)$.
2.  A direction vector for a line passing through points $P$ and $Q$ is $\overrightarrow{P Q}$.
3.  The parametric equation of the line $x=d_1 t+a$, $y=d_2 t+b$, $z=d_3 t+c$ has a direction vector $\left(d_1, d_2, d_3\right)$.
4.  The vector equation of the line $\vec{r}=(a, b, c)+t\left(d_1, d_2, d_3\right)$ has direction vector $\vec{d}=\left(d_1, d_2, d_3\right)$.

Hence the vector equation of the line $\vec{r}=(4,-5,1)+t(5,-6,-4)$ has a direction vector $\vec{d}=(5,-6,-4)$.

### Question 01—Version 2

Find a direction vector for a line through

$(-6,4,4)$ and $(-10,2,2)$

Note: Answer in the form $(x, y, z)$.

#### Answer—Version 2

$\vec{d}=(-4,-2,-2)$

#### Feedback—Version 2

Below are solutions for finding a direction vector given different types of equation of a line.

<!-- -->

1.  The symmetric equation of a line $\dfrac{x-a}{d_1}=\dfrac{y-b}{d_2}=\dfrac{z-c}{d_3}$ has a direction vector $\left(d_1, d_2, d_3\right)$.
2.  A direction vector for a line passing through points $P$ and $Q$ is $\overrightarrow{P Q}$.
3.  The parametric equation of the line $x=d_1 t+a, y=d_2 t+b, z=d_3 t+c$ has a direction vector $\left(d_1, d_2, d_3\right)$.
4.  The vector equation of the line $\vec{r}=(a, b, c)+t\left(d_1, d_2, d_3\right)$ has direction vector $\vec{d}=\left(d_1, d_2, d_3\right)$.

Hence a line passing through $(-6,4,4)$ and $(-10,2,2)$ has a direction vector $\vec{d}=(-4,-2,-2)$.

### Question 02—Version 1

Give the coordinates of two **different** points that lie on the line.

$\dfrac{x+5}{-4}=\dfrac{y+1}{5}=\dfrac{z-3}{-2}$

#### Answer—Version 1

$(-5,-1,3)$ and $(-9,4,1)$

#### Feedback—Version 1

To determine two different points on the line, first convert the symmetric equation into the parametric equations. Then substitute two distinct values of $t$ into the parametric equations and determine the resulting coordinates given by each.

### Question 02—Version 2

Give the coordinates of two **different** points that lie on the line.

$\vec{r}=(-3,2,0)+t(2,-2,5)$

#### Answer—Version 2

$(-3,2,0)$ and $(-1,0,5)$

#### Feedback—Version 2

To determine two different points on the line, substitute two distinct values of $t$ into the vector equation and determine the resulting coordinates given by each.

### Question 03—Version 1

Which one of the following points lies on the line $\vec{r}=(1,1,3)+t(2,-6,-4)$?

<!-- -->

a.  $(-1,-5,7)$
b.  $(3,7,-1)$
c.  $(5,-3,-1)$
d.  $(-1,7,7)$

#### Answer—Version 1

d\) $(-1,7,7)$

#### Feedback—Version 1

Consider the equation of the line written in parametric form $x=2 t+1$, $y=(-(6 t))+1$, $z=(-(4 t))+3$.

To determine if a given point lies on the line we may:

<!-- -->

1.  Substitute in the $x$-coordinate of the point into the parametric equation for $x$.
2.  Solve for $t$.
3.  Substitute the value for $t$ into the parametric equations for $y$ and $z$ to check if the point satisfies the equation of the line.

### Question 03—Version 2

Which one of the following points lies on the line $x=(-(6 t))-2$, $y=(-(4 t))-6$, $z=4 t-2$?

<!-- -->

a.  $(16,6,-14)$
b.  $(-8,-2,2)$
c.  $(4,-10,-6)$
d.  $(-6,-8,2)$

#### Answer—Version 2

a\) $(16,6,-14)$

#### Feedback—Version 2

To determine if a given point lies on the line we may:

<!-- -->

1.  Substitute in the $x$-coordinate of the point into the parametric equation for $x$.
2.  Solve for $t$.
3.  Substitute the value for $t$ into the parametric equations for $y$ and $z$ to check if the point satisfies the equation of the line.

## Exercises

1.  Determine which of the following points lie on the line $\ell : (2, -3, 4) + t(1, 3, 2)$.

    <!-- -->

    a.  $(3, 0, 6)$
    b.  $(-1, -12, -2)$
    c.  $(8, -8, 12)$
    d.  $(4.2, -5.6, 1.4)$
    e.  $(4.5, 4.5, 9)$

2.  Given the line $\ell : (8, 2, -3) + t(4, 1, -2)$

    <!-- -->

    a.  Find the point on the line with an $x$-coordinate of $120$.
    b.  Does the line have an $x$-intercept, a $y$-intercept, or a $z$-intercept? If so, find them.

3.  Consider the line $\ell : (7, 3, 1) + t(-1, 3, 1)$, with each of the lines given below. Determine if the pair of lines is parallel and distinct, perpendicular, conincident, or none of these.

    <!-- -->

    a.  $\ell_2 : (2, -3, 4) + t(5, 1, 2)$
    b.  $\ell_3 : \begin{cases} x = 1 + t \\ y = 21 - 3t \\ z = 7 - t \end{cases}$
    c.  $\ell_4 : (5, 3, 2) + t(-2, 6, 2)$
    d.  $\ell_5 : (3, 7, -2) + t(4, 6, 1)$

4.  For each of the following, find the vector equation of the line that:

    <!-- -->

    a.  is parallel to the vector $(6, 4, 1)$ and passes through the point $(3, 0, -4)$
    b.  passes through the points $(2, -4, 3)$ and $(-4, -8, 7)$
    c.  is parallel to the $y$-axis and passes through the point $(6, -2, -4)$
    d.  has $x$-intercept $5$ and $z$-intercept $-10$

5.  If the points $(4, 2, 7), (6, 19, -4)$, and $(80, b, c)$ lie on the same straight line, find the values of $b$ and $c$.

6.  Determine the angle between each pair of lines:

    <!-- -->

    a.  $\begin{aligned} \ell_1 &: (4, 5, -2) + t(3, -1, -1) \newline \ell_2 &: (4, 5, -2) + s(-2, -3, 2) \end{aligned}$
    b.  $\ell_1 : \begin{cases} x = 20 + 3t \\ y = -10 + 2t \\ z = 4 \end{cases} \qquad \qquad \ell_2 : \begin{cases} x = 20 + t \\ y = -10 + 5t \\ z = 4 \end{cases}$
    c.  $\ell_1 : \dfrac{x - 5}{3} = \dfrac{y + 2}{5} = \dfrac{z - 2}{1} \qquad \qquad \ell_2 : \dfrac{x - 5}{8} = \dfrac{y + 2}{1} = \dfrac{2 - z}{3}$

7.  Find, in parametric form, the equation of a line perpendicular to both $\ell_1 : (3, 7, -2) + t(3, -1, -1)$ and $\ell_2 : (8, -3, -3) + t(-2, -3, 2)$ that passes through $(5, 0, 0)$.

8.  Find, if possible, the value(s) of $k$ such that the lines $\ell_1 : (9, 3, 2) + t(3, k, -15)$ and $\ell_2 : (-5, 4, -2) + t(10, 12, 50)$ are:

    <!-- -->

    a.  parallel
    b.  perpendicular

9.  Point $P_1$ lies on the line $\ell_1 : (4, 4, -3) + t(2, 1, -1), t \in \mathbb{R}$, and point $P_2$ lies on the line $\ell_2 : (-2, -7, 2) + s(3, 2, -3)$. If the vector $\overrightarrow{P_1P_2}$ is perpendicular to both $\ell_1$ and $\ell_2$, determine the coordinates of $P_1$ and $P_2$.

??? success "Answers"

    1.  <!-- -->

        a.  Is on $\ell$
        b.  Is on $\ell$
        c.  Is not on $\ell$
        d.  Is not on $\ell$
        e.  Is on $\ell$

    2.  <!-- -->

        a.  $(120, 30, -59)$
        b.  $z$-intercept at $(0, 0, 1)$

    3.  <!-- -->

        a.  Perpendicular
        b.  Coincident
        c.  Parallel and distinct
        d.  None of these

    4.  Answers may vary.

        <!-- -->

        a.  $(3, 0, -4) + t(6, 4, 1), t \in \mathbb{R}$
        b.  $(2, -4, 3) + t(-6, -4, 4), t \in \mathbb{R}$
        c.  $(6, -2, -4) + t(0, 1, 0), t \in \mathbb{R}$
        d.  $(5, 0, 0) + t(1, 0, 2), t \in \mathbb{R}$

    5.  $b = 648, c = -411$

    6.  Answers rounded to one decimal place accuracy.

        <!-- -->

        a.  $68.6^\circ$
        b.  $45^\circ$
        c.  $59.3^\circ$

    7.  $\begin{cases} x = 5 - 5t \\ y = -4t \\ z = -11t \end{cases}$

    8.  <!-- -->

        a.  No possible values for $k$
        b.  $k = 60$

    9.  $P_1 = (2, 3, -2), P_2 = (4, -3, -4)$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  The parametric equations of $\ell$ are $\begin{cases} x = 8 + 4t \\ y = 2 + t \\ z = -3 - 2t \end{cases}$.

            If the $x$-coordinate of the point is $120$, then $120 = 8 + 4t$, giving $t = 28$.

            Thus, $y = 2 + (28) = 30, z = -3 - 2(28) = -59$. Therefore, the point is $(120, 30, -59)$.

        b.  From the parametric equations, $x = 4y \neq z$, so $x = 0$ if and only if $y = 0$ and $z \neq 0$. Thus, the line cannot have an $x$ or $y$-intercept.

            At $t = -2$, $x = 0, y = 0$, and $z = 1$, so the $z$-intercept of the line is $(0, 0, 1)$.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  As the line is parallel to $(6, 4, 1)$, a direction vector for the line is $(6, 4, 1)$. Since the line passes through the point $(3, 0, -4)$, a vector equation for the line is $\vec{r} = (3, 0, -4) + t(6, 4, 1), t \in \mathbb{R}$.
        b.  A direction vector for the line is $(-4, -8, 7) - (2, -4, 3) = (-6, -4, 4)$. Since the line passes through the point $(2, -4, 3)$, a vector equation for the line is $\vec{r} = (2, -4, 3) + t(-6, -4, 4), t \in \mathbb{R}$.
        c.  As the line is parallel to the $y$-axis, a direction vector for the line is $(0, 1, 0) = \hat{j}$. Since the line passes through the point $(6, -2, -4)$, a vector equation for the line is $\vec{r} = (6, -2, -4) + t(0, 1, 0), t \in \mathbb{R}$.
        d.  Using the $x$ and $z$-intercepts, a direction vector for the line is $(5, 0, 0) - (0, 0, -10) = (5, 0, 10)$, or equivalently, $(1, 0, 2)$. Since the line passes through the point $(5, 0, 0)$, a vector equation for the line is $\vec{r} = (5, 0, 0) + t(1, 0, 2), t \in \mathbb{R}$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  The angle between two lines in $\mathbb{R}^3$ is the (acute) angle between their direction vectors. Using the dot product,

            $$
            \begin{aligned} (3, -1, -1) \cdot (-2, -3, 2) &= \left\lvert (3, -1, -1) \right\rvert \left\lvert (-2, -3, 2) \right\rvert \cos{(\theta)} \newline 3(-2) + (-1)(-3) + (-1)(2) &= \sqrt{3^2 + (-1)^2 + (-1)^2}\sqrt{(-2)^2 + (-3)^2 + 2^2} \cos{(\theta)} \newline -5 &= \sqrt{11}\sqrt{17} \cos{(\theta)} \newline \cos{(\theta)} &= -\dfrac{5}{\sqrt{187}} \newline \theta &\approx 111.4^\circ \end{aligned}
            $$

            Taking the supplementary (acute) angle, the angle between the two lines, rounded to one decimal place, is $180 - 111.4 = 68.6^\circ$.

        b.  The direction vector for $\ell_1$ is $\vec{d_1} = (3, 2, 0)$; the direction vector for $\ell_2$ is $\vec{d_2} = (1, 5, 0)$. Using the dot product to determine the angle between the two direction vectors,

            $$
            \begin{aligned} \vec{d_1} \cdot \vec{d_2} &= \left\lvert \vec{d_1} \right\rvert \left\lvert \vec{d_2} \right\rvert \cos{(\theta)} \newline (3, 2, 0) \cdot (1, 5, 0) &= \left\lvert (3, 2, 0) \right\rvert \left\lvert (1, 5, 0) \right\rvert \cos{(\theta)} \newline 3(1) + (2)(5) + (0)(0) &= \sqrt{3^2 + 2^2}\sqrt{1^2 + 5^2} \cos{(\theta)} \newline 13 &= \sqrt{13}\sqrt{26} \cos{(\theta)} \newline \cos{(\theta)} &= \dfrac{1}{\sqrt{2}} \newline \theta &= 45^\circ \end{aligned}
            $$

            Therefore, the angle between the two lines is $45^\circ$.

        c.  For $\ell_1$, let $t = \dfrac{x - 5}{3} = \dfrac{y + 2}{5} = \dfrac{z - 2}{1}$. Then the parametric equations are $\begin{cases} x = 5 + 3t \\ y = -2 + 5t \\ z = 2 + t \end{cases}$. Then the direction vector for $\ell_1$ is $\vec{d_1} = (3, 5, 1)$.

            Similarly, for $\ell_2$, the parametric equations are $\begin{cases} x = 5 + 8t \\ y = -2 + t \\ z = 2 - 3t \end{cases}$ and thus the direction vector is $\vec{d_2} = (8, 1, -3)$.

            Solving for the angle,

            $$
            \begin{aligned} \vec{d_1} \cdot \vec{d_2} &= \left\lvert \vec{d_1} \right\rvert \left\lvert \vec{d_2} \right\rvert \cos{(\theta)} \newline (3, 5, 1) \cdot (8, 1, -3) &= \left\lvert (3, 5, 1) \right\rvert \left\lvert (8, 1, -3) \right\rvert \cos{(\theta)} \newline 3(8) + (5)(1) + (1)(-3) &= \sqrt{3^2 + 5^2 + 1^2}\sqrt{8^2 + 1^2 + (-3)^2} \cos{(\theta)} \newline 26 &= \sqrt{35}\sqrt{74} \cos{(\theta)} \newline \cos{(\theta)} &= \dfrac{26}{\sqrt{2590}} \newline \theta &\approx 59.3^\circ \end{aligned}
            $$

            Therefore, the angle between the two lines is $59.3^\circ$, rounded to one decimal place.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  If the lines are parallel, then their direction vectors must be parallel. Then $(3, k, -15) = t(10, 12, 50)$ for some $t \in \mathbb{R}$. However, if $3 = 10t$, then $t = \frac{10}{3}$, but we also have $-15 = 50t$ and so $t = -\frac{10}{3}$. This is impossible, so the direction vectors, and hence the lines, cannot be parallel.

        b.  If the lines are perpendicular then their direction vectors must also be perpendicular. Equivalently, their dot product is $0$, so

            $$
            \begin{aligned} (3, k, -15) \cdot (10, 12, 50) &= 0 \newline 30 + 12k - 750 &= 0 \newline 12k &= 720 \newline k &= 60 \end{aligned}
            $$

            Therefore, the lines will be perpendicular if $k = 60$.

    9.  There is no solution provided for this question.
