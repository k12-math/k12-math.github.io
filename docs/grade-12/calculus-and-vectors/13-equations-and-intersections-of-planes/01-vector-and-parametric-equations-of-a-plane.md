---
title: "Vector and Parametric Equations of a Plane"
source: "https://courseware.cemc.uwaterloo.ca/11/31/assignments/102"
course: "Calculus and Vectors"
---

# Vector and Parametric Equations of a Plane

## Lesson Part 1

### Introduction

This is the first module in our fourth unit on vectors and as previously mentioned, in this unit we are going to look at finding the equations of planes. We'll actually look at intersections of lines and planes, also, later on in the unit. But first, we look at vector and parametric equations of a plane.

So you'll recall that a line is just a $1$-dimensional object in space. And it may be described using a point on the line and a **single** direction vector.

It naturally follows that a plane ($2$-dimensional object) can be described using a point in the plane and **two** direction vectors. However, recall that two collinear vectors lie on (and describe) the same line; thus, the two direction vectors describing the plane must be **non**-collinear.

The vector equation of a plane describes the position vector, $\overrightarrow{OP}$, of any arbitrary point, $P$, in the plane.

To derive the vector equation for an arbitrary plane, consider the following:

Let $P_0$ be a fixed point in the plane, and let $P$ be any other arbitrary point in the plane.

The coordinates of $P$ can be determined from the vector sum

$$
\begin{align*}(1) \qquad \overrightarrow{OP} = \overrightarrow{OP_0} + \overrightarrow{P_0P}\end{align*}
$$

as shown in the diagram.

![An arbitrary plane with P0 and P on the plane and 2 vectors in the plane.](../../../assets/cemc/calculus-and-vectors/d40cb61e-intro_1.png)

If we take any two non-collinear vectors in the plane, then any arbitrary vector in the plane (such as $\overrightarrow{P_0P}$) can be expressed as a vector sum of scalar multiples of these two vectors.

So we let $\vec{a}$ and $\vec{b}$ be two such vectors in the plane. Then $s\vec{a} + t\vec{b} = \overrightarrow{P_0P}$, for some $s,t \in \mathbb{R}$ as shown in the diagram.

![](../../../assets/cemc/calculus-and-vectors/fdf62d98-intro_2.png)

This vector $s\vec{a} + t\vec{b}$ is called a linear combination of vectors $\vec{a}$ and $\vec{b}$.

If we take this linear combination and we substitute it into equation $(1)$, $\overrightarrow{OP} = \overrightarrow{OP_0} + \overrightarrow{P_0P}$, we get $\overrightarrow{OP} = \overrightarrow{OP_0} + s\vec{a} + t\vec{b},~~s,t \in \mathbb{R}$ which is the vector equation of the plane. You can see its similarities to the vector equation of a line, with one exception: we have an added direction vector, as we discussed previously.

The vector equation of a plane, $\overrightarrow{OP} = \overrightarrow{OP_0} + s\vec{a} + t\vec{b}$, gives the position vector $\overrightarrow{OP}$ of any point $P~(x, y, z)$ in the plane. It is written as the sum of the position vector $\overrightarrow{OP_0}$ of any fixed point $P_0~(x_0, y_0, z_0)$ in the plane and a linear combination of any two non-collinear vectors, $\vec{a}$ and $\vec{b}$, that lie in the plane.\
An alternative (shorter) method of writing the vector equation is to let $\vec{r} = \overrightarrow{OP}$ and $\vec{r_0} = \overrightarrow{OP_0}$, giving

$$
\begin{align*}\vec{r} &= \vec{r_0} + s\vec{a} + t\vec{b},~s,t \in \mathbb{R}\end{align*}
$$

### Parametric Equations of a Plane

Well, this will not be that challenging. We've seen this extension from vector to parametric equations when we looked at lines. This isn't really any different. What we want to do is rewrite the vector equation of the plane into its $x$, $y$, and $z$ components. When we do that, we can just basically read off the parametric equations of the plane as shown.

Rewriting the vector equation of a plane into its $x$, $y$, and $z$ components, we get

$$
\begin{align*}\vec{r} &= \vec{r_0} + s\vec{a} + t\vec{b},~~s,t \in \mathbb{R} \\ (x, y, z) &= (x_0, y_0, z_0) + s(a_1, a_2, a_3) + t(b_1, b_2, b_3),~~s,t \in \mathbb{R}\end{align*}
$$

We then see that the parametric equations of a plane are

$$
\begin{align*}x &= x_0 + sa_1 + tb_1 \\y &= y_0 + sa_2 + tb_2 \\z &= z_0 + sa_3 + tb_3, ~~s,t \in \mathbb{R}\end{align*}
$$

## Lesson Part 2

### Examples

#### Example 1

Points $U~(3, 0, -1), V~(-3,1, 2)$, and $W~(4, 7, -1)$ lie in a plane. Find the vector and parametric equations of the plane.

??? success "Solution"

    We're given 3 points in the plane and we're asked to find vector and parametric equations for this plane. Recall that to find the vector equation of a plane requires us to have a point in the plane (we have 3 to choose from) and two non-collinear vectors.

    Well, points $U$ and $V$ are in the plane. So $\overrightarrow{UV} = (-6, 1, 3)$ is in the plane. Points $U$ and $W$ are also in the plane, so $\overrightarrow{UW} = (1, 7, 0)$ is a vector in the plane. I take a quick look at them make, sure that they're not scalar multiples of one another. Observe that $\overrightarrow{UV} = (-6, 1, 3)$ and $\overrightarrow{UW} = (1, 7, 0)$ are non-collinear.

    We can use the position vector of any of the three points $U, V$, or $W$ as my fixed point, $\vec{r_0}$.

    If I choose $U~(3,0,-1)$ I get this following vector equation of the plane

    $$
    \vec{r} = (3, 0, -1) + s(-6, 1, 3) + t(1, 7, 0) , \ \ \ s, t \in \mathbb{R}
    $$

    from which the parametric equations are

    $$
    \begin{align*}x &= 3 - 6s + t \\y &= s + 7t \\z &= -1 + 3s,\ \ \ s, t \in \mathbb{R}\end{align*}
    $$

#### Check Your Understanding A

##### Question

Write the parametric equations for the following plane.

$$
\vec{r}=(-7,-1,8)+s(3,7,5)+t(-2,-5,-1)
$$

Your answer should be in the form:

$$
\begin{align*} x&=x_1+x_2 s+x_3 t \\ y&=y_1+y_2 s+y_3 t \\ z&=z_1+z_2 s+z_3 t \end{align*}
$$

??? success "Answer"

    $$
    \begin{align*} x&=-7+3 s-2 t \\ y&=-1+7 s-5 t \\ z&=8+5 s-t \end{align*}
    $$

    **Feedback**

    The parametric equations for the plane

    $$
    \vec{r}=(-7,-1,8)+s(3,7,5)+t(-2,-5,-1)
    $$

    are

    $$
    \begin{align*} x&=-7+3 s-2 t \\ y&=-1+7 s-5 t \\ z&=8+5 s-t \end{align*}
    $$

#### Example 2

Does $(-1, 11, 2)$ lie in the plane described by $\vec{r} = (-6, 6, -1) + s(3, 4, 0) + t(8, -1, -3), s,t \in \mathbb{R}$?

??? success "Solution"

    Well, if the point lies in the plane, its coordinates must satisfy the parametric equations. So we take the $x$-coordinate, $-1$, we set it equal to the parametric equation for $x$, which is $-6 + 3s + 8t$. We call that equation ($1$). And similarly, I do the same thing for equations ($2$) and ($3$). That is, I'll set the $y$-coordinate equal to the parametric equation for $y$ and I'll set the $z$-coordinate, $2$, equal to $-1 - 3t$, the parametric equation for $z$.

    $$
    \begin{align*}(1) && -1 &= -6 + 3s + 8t \\ (2) && 11 &= 6 + 4s - t \\ (3) && 2 &= -1 - 3t\end{align*}
    $$

    This third equation only has a single variable, so it seems like a good spot to start. We can take it and solve for $t$. From equation $(3)$, we solve to get $t = -1$. Substituting $t=-1$ into $(2)$ gives

    $$
    \begin{align*}11 &= 6 + 4s + 1 \\4&=4s\\s &= 1 \end{align*}
    $$

    So, $s = 1$ and $t=-1$. Finally, we check if these values for the parameters satisfy equation $(1)$. Clearly, they satisfy equation ($2$) and ($3$) (we used those two equations to solve for them). So we substitute $s$ and $t$ into the right side of equation ($1$).

    Since $-6+3s+8t=-6 + 3(1) + 8(-1) = -11\neq-1$, then $(-1, 11, 2)$ does not lie in the described plane.

#### Check Your Understanding B

##### Question—Version 1

State two points that lie on the following plane.

$$
\vec{r}=(1,5,1)+s(2,-2,-1)+t(6,0,-8)
$$

There are many possible answers.

??? success "Answer"

    There are many answers. Here are two possibilities:

    $$
    \begin{align*} \left(x_1, y_1, z_1\right)&=(1,5,1) \\ \left(x_2, y_2, z_2\right)&=(9,3,-8) \end{align*}
    $$

    **Feedback**

    Substituting any values for $s$ and $t$ into the vector equation for the plane will yield a point that lies on the plane.

    $$
    \vec{r}=(1,5,1)+s(2,-2,-1)+t(6,0,-8)
    $$

    Several points are shown below, but an infinite number exist.

    Using $s=0, t=0$ in the vector equation for the plane, we see $(1,5,1)$ is a point on the plane.

    Using $s=1, t=1$ in the vector equation for the plane, we see $(9,3,-8)$ is a point on the plane.

    Using $s=-2, t=3$ in the vector equation for the plane, we see $(15,9,-21)$ is a point on the plane.

#### Question—Version 2

State two points that lie on the following plane.

$$
\begin{align*} x&=-7+5 s+4 t \\ y&=-9+4 t \\ z&=-9-4 s-3 t \end{align*}
$$

There are many possible answers.

??? success "Answer"

    There are many answers. Here are two possibilities:

    $$
    \begin{align*} \left(x_1, y_1, z_1\right)&=(-7,-9,-9) \\ \left(x_2, y_2, z_2\right)&=(2,-5,-16) \end{align*}
    $$

    **Feedback**

    Substituting any values for $s$ and $t$ into the parametric equations for the plane will yield a point that lies on the plane.

    $$
    \begin{align*} x&=-7+5 s+4 t \\ y&=-9+4 t \\ z&=-9-4 s-3 t \end{align*}
    $$

    Several points are shown below, but an infinite number exist.

    Using $s=0, t=0$ in the parametric equations for the plane, we see $(-7,-9,-9)$ is a point on the plane.

    Using $s=1, t=1$ in the parametric equations for the plane, we see $(2,-5,-16)$ is a point on the plane.

    Using $s=-2, t=3$ in the parametric equations for the plane, we see $(-5,3,-10)$ is a point on the plane.

#### Example 3

Two parallel (and distinct) lines $\vec{r_1} = (1, 0, -2) + s(2, -4, 4), \ \ s\in\mathbb{R}$ and $\vec{r_2} = (-2, 3, 0) + t(-1, 2, -2), \ \ t\in\mathbb{R}$ lie in a plane. Find the equation of the plane.

??? success "Solution"

    Again, we need two direction vectors. Well, these two lines are parallel to one another, so we only have one direction vector. That is, $(2,-4,4)$ and $(-1, 2, -2)$ are the same direction vector. One is just a scalar multiple of the other.

    So we have one direction vector, $(-1, 2, -2)$, we'll use. We need to obtain a second non-collinear vector in the plane.

    ![A plane with two lines lying in the plane.](../../../assets/cemc/calculus-and-vectors/dd3862fe-ex3.png)

    To obtain a second non-collinear vector in the plane, we determine the vector between the two given points, $(1, 0, -2)$ and $(-2, 3, 0)$, on the lines. This is the vector:

    $$
    (-2, 3, 0) - (1, 0, -2) = (-3, 3, 2)
    $$

    So $(-3, 3, 2)$ is a second direction vector for this plane.

    All that's left is to choose a point in the plane. Either one of the two fixed points will work well. Choosing $(1, 0, -2)$ as a fixed point in the plane, we get a vector equation for the plane to be

    $$
    \vec{r} = (1, 0, -2) + c(-1, 2, -2) + k(-3, 3, 2),\ \ c, k \in \mathbb{R}
    $$

#### Example 4

Determine the vector and parametric equations of the plane that contains the line $\vec{r_1} = (3,5,-1) + s(1,1,2), \ \ s\in\mathbb{R}$ and is parallel to the line $\vec{r_2} = (-2, 0,4) + t(-2,1,8), \ \ t \in \mathbb{R}$.

??? success "Solution"

    Since the plane contains the line $\vec{r_1} = (3,5,-1) + s(1,1,2)$, then the point $(3,5,-1)$ lies on the plane and $\vec{d_1}=(1,1,2)$ is a direction vector (the direction vector for the line $\vec{r_1}$) for the plane. So all that's left is to find a second direction vector for this plane and we're done.

    We're given that the plane is also parallel to the line $\vec{r_2} = (-2, 0,4) + t(-2,1,8)$. Since the plane is parallel to this second line, $\vec{r_2}$, then the direction vector from $\vec{r_2}$ is also a direction vector for the plane. So $\vec{d_2}=(-2,1,8)$ is a second direction vector for the plane.

    We check quickly that our two direction vectors are indeed non-collinear. That is, they are not scalar multiples of one another. Since $(-2,1,8)$ is not a scalar multiple of $(1,1,2)$, the direction vectors are not parallel.

    Therefore, the vector equation of the plane is

    $$
    \vec{r} = (3, 5, -1) + c(-2, 1, 8) + k(1, 1, 2), \ \ c, k \in \mathbb{R}
    $$

    and the parametric equations for the plane are

    $$
    \begin{align*}x &=3-2c+k \\y &= 5+c+k\\z &= -1+8c+2k, \ \ c,k \in \mathbb{R}\end{align*}
    $$

    So you can see from the diagram here what happened was we took the direction vector from $\vec{r_2}$ (which we called $\vec{d_2}$). Because $\vec{r_2}$ is parallel to the plane, then $\vec{d_2}$ is a direction vector for the plane and we used it as our second direction vector along with the direction vector from $\vec{r_1}$.

    ![](../../../assets/cemc/calculus-and-vectors/806e44b1-ex4_6.png)

    Well, that concludes this module on Vector and Parametric Equations of a Plane. As you can see, a pretty straightforward extension from what we have done previously with vector and parametric equations of a line, so nothing really complicated here.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 2: Check Your Understanding A | Question 01 |
| Lesson Part 2: Check Your Understanding B | Question 02 |

## Review

### Question 01

Write the parametric equations for the following plane.

$$
\vec{r}=(-7,-1,8)+s(3,7,5)+t(-2,-5,-1)
$$

Your answer should be in the form:

$$
\begin{align*} x&=x_1+x_2 s+x_3 t \\ y&=y_1+y_2 s+y_3 t \\ z&=z_1+z_2 s+z_3 t \end{align*}
$$

??? success "Answer"

    $$
    \begin{align*} x&=-7+3 s-2 t \\ y&=-1+7 s-5 t \\ z&=8+5 s-t \end{align*}
    $$

    **Feedback**

    The parametric equations for the plane

    $$
    \vec{r}=(-7,-1,8)+s(3,7,5)+t(-2,-5,-1)
    $$

    are

    $$
    \begin{align*} x&=-7+3 s-2 t \\ y&=-1+7 s-5 t \\ z&=8+5 s-t \end{align*}
    $$

### Question 02—Version 1

State two points that lie on the following plane.

$$
\vec{r}=(1,5,1)+s(2,-2,-1)+t(6,0,-8)
$$

There are many possible answers.

#### Answer—Version 1

There are many answers. Here are two possibilities:

$$
\begin{align*} \left(x_1, y_1, z_1\right)&=(1,5,1) \\ \left(x_2, y_2, z_2\right)&=(9,3,-8) \end{align*}
$$

#### Feedback—Version 1

Substituting any values for $s$ and $t$ into the vector equation for the plane will yield a point that lies on the plane.

$$
\vec{r}=(1,5,1)+s(2,-2,-1)+t(6,0,-8)
$$

Several points are shown below, but an infinite number exist.

Using $s=0, t=0$ in the vector equation for the plane, we see $(1,5,1)$ is a point on the plane.

Using $s=1, t=1$ in the vector equation for the plane, we see $(9,3,-8)$ is a point on the plane.

Using $s=-2, t=3$ in the vector equation for the plane, we see $(15,9,-21)$ is a point on the plane.

### Question 02—Version 2

State two points that lie on the following plane.

$$
\begin{align*} x&=-7+5 s+4 t \\ y&=-9+4 t \\ z&=-9-4 s-3 t \end{align*}
$$

There are many possible answers.

#### Answer—Version 2

There are many answers. Here are two possibilities:

$$
\begin{align*} \left(x_1, y_1, z_1\right)&=(-7,-9,-9) \\ \left(x_2, y_2, z_2\right)&=(2,-5,-16) \end{align*}
$$

#### Feedback—Version 2

Substituting any values for $s$ and $t$ into the parametric equations for the plane will yield a point that lies on the plane.

$$
\begin{align*} x&=-7+5 s+4 t \\ y&=-9+4 t \\ z&=-9-4 s-3 t \end{align*}
$$

Several points are shown below, but an infinite number exist.

Using $s=0, t=0$ in the parametric equations for the plane, we see $(-7,-9,-9)$ is a point on the plane.

Using $s=1, t=1$ in the parametric equations for the plane, we see $(2,-5,-16)$ is a point on the plane.

Using $s=-2, t=3$ in the parametric equations for the plane, we see $(-5,3,-10)$ is a point on the plane.

### Question 03

Write the vector equation for the following plane.

$$
\begin{align*} & x=4-s+t \\ & y=5-7 s-4 t \\ & z=-9+8 s+7 t \end{align*}
$$

Your answer should be of the form:

$$
\vec{r}=\left(x_1, y_1, z_1\right)+s\left(x_2, y_2, z_2\right)+t\left(x_3, y_3, z_3\right)
$$

??? success "Answer"

    $\vec{r}=(4,5,-9)+s(-1,-7,8)+t(1,-4,7)$

    **Feedback**

    The vector equation for the plane

    $$
    \begin{align*} x& =4-s+t \\ y& =5-7 s-4 t \\ z& =-9+8 s+7 t \end{align*}
    $$

    is

    $$
    \vec{r}=(4,5,-9)+s(-1,-7,8)+t(1,-4,7)
    $$

## Exercises

1.  Given the vector equation of a plane, $\vec{r} = (2, 1, 3) + s(1, 1, -2) + t(4, 2, 1)$:

    <!-- -->

    a.  Write the parametric equation of this plane.

    b.  Determine which of the following points are on the plane.

        <!-- -->

        i.  $(-1, 0, 0)$
        ii. $(3, 5, -13)$
        iii. $(5, 2, 6)$
        iv. $(4, 1, 2)$

    c.  Find the point on this plane with an $x$-value of $40$ and a $y$-value of $25$.

    d.  Find the $z$-intercept of this plane.

2.  Given the parametric equations of the plane,$\qquad \qquad \qquad \begin{cases} x = 3 - s + 2t \\ y = 5 + s + t \\ z = 4 - t \end{cases}$

    <!-- -->

    a.  Write the vector equation of this plane.
    b.  Find a vector perpendicular to this plane. How many such vectors are there?
    c.  Find three points that lie on this plane.

3.  For each of the following, find the parametric equation of the plane that:

    <!-- -->

    a.  Passes through the point $(6, 1, 2)$ and is parallel to $(-1, 2, 3)$ and $(3, -1, 2)$.
    b.  Passes through the points $(2, 0, 1), (-1, 3, 4)$, and $(0, 6, 0)$.
    c.  Passes through the point $(4, 1, -2)$ and contains the line $\vec{r} = (-5, 0, 1) + s(1, 1, -2)$.
    d.  Has a $x$-intercept of $3$, a $y$-intercept of $5$, and a $z$-intercept of $12$.

4.  For each of the following, determine if the information given defines a unique plane. Explain your answer.

    <!-- -->

    a.  A plane that passes through the points $(7, 12, 9), (9, 4, 13)$, and $(5, 20, 5)$.
    b.  A plane that contains the lines $\vec{p} = (3, 9, 1) + s(4, 2, -3)$ and $\vec{q} = (3, 9, 1) + t(1, 3, 2)$.
    c.  A plane that contains the lines $\vec{p} = (6, 2, 3) + s(1, 4, 1)$ and $\vec{q} = (8, 10, 5) + t(1, 4, 1)$.
    d.  A plane that passes through the point $(5, 1, -2)$ and contains the line $\vec{r} = (-3, 2, -1) + s(-2, 3, 1)$.

5.  Are the four points $(1, 0, 2), (7, 12, -16), (2, 22, 4)$, and $(11, 8, -31)$ coplanar? (Prove or disprove this by first finding the equation of a plane.)

6.  Find a possible parametric and vector equations for a plane parallel to $\vec{r} = (5, 1, 2) + s(3, -1, 4)$ that does not intersect the $x$-axis.

7.  Find the point on the plane $\vec{r} = (3, 4, 2) + t(3, -1, 2) + u(1, 0, 4)$ that is closest to $(19, 33, 5)$ (Hint: it will be on a line through $(19, 33, 5)$ that is perpendicular to the plane.)

8.  Given points $A~(2, 1, -4), B~(3, 3, 5)$, and $C~(-2, 4, -1)$,

    <!-- -->

    a.  show that the points $A, B$, and $C$ define a unique plane.
    b.  show that $\vec{r} = s\overrightarrow{OA} + t\overrightarrow{OB} + u\overrightarrow{OC}$, where $s + t + u = 1$, is the equation of the plane that passes through all three points.

??? success "Answers"

    1.  <!-- -->

        a.  $\begin{aligned} x &= 2 + s + 4t \\ y &= 1 + s + 2t \\ z &= 3 - 2s + t \end{aligned}$

        b.  <!-- -->

            i.  On plane
            ii. Not on plane
            iii. On plane
            iv. Not on plane

        c.  $(40, 25, -10)$

        d.  $\left( 0, 0, \frac{5}{2} \right)$

    2.  <!-- -->

        a.  $\vec{r} = (3, 5, 4) + s(-1, 1, 0) + t(2, 1, -1)$
        b.  Any scalar multiple of $(-1, -1, -3)$.
        c.  Answers may vary. Three possible points are $(2, 6, 4), (5, 6, 3), (4, 7, 3)$.

    3.  <!-- -->

        a.  $\begin{aligned} x &= 6 - s + 3t \\ y &= 1 + 2s - t \\ z &= 2 + 3s + 2t \end{aligned}$
        b.  $\begin{aligned} x &= 2 - s - 2t \\ y &= s + 6t \\ z &= 1 + s - t \end{aligned}$
        c.  $\begin{aligned} x &= -5 + s + 9t \\ y &= s + t \\ z &= 1 - 2s - 3t \end{aligned}$
        d.  $\begin{aligned} x &= 3 - 3s - t \\ y &= 5s \\ z &= 4t \end{aligned}$

    4.  <!-- -->

        a.  Does not define a unique plane.
        b.  Define a unique plane.
        c.  Does not define a unique plane.
        d.  Define a unique plane.

    5.  They are coplanar.

    6.  Answers may vary. One possible plane is,\
        $\begin{aligned} x &= 5 + 3s + t \\ y &= 1 - s \\ z &= 2 + 4s \\ \vec{r} &= (5, 1, 2) + s(3, -1, 4) + t(1, 0, 0) \end{aligned}$

    7.  $(7, 3, 8)$

    8.  <!-- -->

        a.  $A, B, C$ are non-collinear and thus define a plane uniquely.
        b.  Proof; see solutions.

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Reading off the parametric equations, the vector equation of the plane is

            $$
            \vec{r} = (3, 5, 4) + s(-1, 1, 0) + t(2, 1, -1)
            $$

        b.  From the vector equation of the plane, two possible direction vectors are $\vec{d_1} = (-1, 1, 0)$ and $\vec{d_2} = (2, 1, -1)$. A vector perpendicular to the plane will be perpendicular to both of these vectors; taking the cross product,

            $$
            \vec{d_1} \times \vec{d_2} = (-1, -1, -3)
            $$

            is a vector perpendicular to the plane. Any scalar multiple of $(-1, -1, -3)$ will also suffice.

        c.  There are many possible solutions.\
            Using $s = 1, t = 0$ in the vector equation for the plane, we see $(2, 6, 4)$ is a point on the plane.\
            Using $s = 0, t = 1$ in the vector equation for the plane, we see $(5, 6, 3)$ is a point on the plane.\
            Using $s = 1, t = 1$ in the vector equation for the plane, we see $(4, 7, 3)$ is a point on the plane.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  Three points define a unique plane if they are not collinear. Let $A$ represent the point $(7, 12, 9)$, $B$ represent $(9, 4, 13)$, and $C$ represent $(5, 20, 5)$. Then $\overrightarrow{AB} = (2, -8, 4)$ and $\overrightarrow{AC} = (-2, 8, -4) = -\overrightarrow{AB}$. Therefore, $A, B,$ and $C$ are collinear and thus do not define a unique plane.
        b.  The two lines intersect at $(3, 9, 1)$ and their direction vectors are not parallel $\left( (4, 2, -3) \neq k(1, 3, 2) \right)$. Therefore, they define a plane.
        c.  Both lines have the same direction vector; they define a plane if they do not share a common point. Note that if $s = 2, t = 0$, then $(6, 2, 3) + 2(1, 4, 1) = (8, 10, 5) = (8, 10, 5) + 0(1, 4, 1)$. Thus the two lines do share a common point and hence do not define a plane uniquely.
        d.  If the point $(5, 1, -2)$ is not on the line, then they together define a plane. If $(5, -1, 2)$ is on the line, then $5 = -3 - 2s$ and so $s = -4$. But, $(-3, 2, -1) + (-4)(-2, 3, 1) = (5, -10, -5) \neq (5, -1, 2)$, so $(5, -1, 2)$ is in fact not on the line. Therefore, the point and the line define a unique plane.

    5.  There is no solution provided for this question.

    6.  The line has parametric equations $x = 5 + 3s, y = 1 - s, z = 2 + 4s$. Observe that $y$ and $z$ cannot be simultaneously zero, so the line does not intersect the $x$-axis. Choose a direction vector parallel to the $x$-axis, say, $(1, 0, 0)$. Then the plane with vector equation $\vec{r} = (5, 1, 2) + s(3, -1, 4) + t(1, 0, 0)$ is parallel to (in fact, contains) the line and does not intersect the $x$-axis.\
        The parametric equations are given by $\begin{cases} x = 5 + 3s + t \\ y = 1 - s \\ z = 2 + 4s \end{cases}$.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  Note that $\overrightarrow{AB} = (1, 2, 9)$ and $\overrightarrow{BC} = (-5, 1, -6)$. These are not collinear by inspection so $A, B,$ and $C$ are not collinear, and thus define a unique plane.

        b.  We have $s + t + u = 1$ and so $s = 1 - t - u$. Then

            $$
            \begin{align*} \vec{r} &= s\overrightarrow{OA} + t\overrightarrow{OB} + u\overrightarrow{OC} \\ &= (1 - t - u)(2, 1, -4) + t(3, 3, 5) + u(-2, 4, -1) \\ &= (2, 1, -4) + (-t)(2, 1, -4) + t(3, 3, 5) + (-u)(2, 1, -4) + u(-2, 4, -1) \\ &= (2, 1, -4) + t(1, 2, 9) + u(-4, 3, 3) \end{align*}
            $$

            Choosing $t = 0, u = 0$ shows that $A~(2, 1, -4)$ lies on the plane.\
            Choosing $t = 1, u = 0$ shows that $B~(3, 3, 5)$ lies on the plane.\
            Choosing $t = 0, u = 1$ shows that $C~(-2, 4, -1)$ lies on the plane.
