---
title: "The Scalar Equation of a Plane"
source: "https://courseware.cemc.uwaterloo.ca/11/31/assignments/175"
course: "Calculus and Vectors"
---

# The Scalar Equation of a Plane

## Lesson Part 1

### Introduction

In $\mathbb{R}^2$, the scalar (Cartesian) equation of a line was derived using the notion of a normal vector, $\vec{n}$, and a vector in the plane, $\overrightarrow{P_0P}$. This notion can be extended to three dimensions to derive the scalar equation of a plane.

If we let $\vec{n} = (A, B, C)$ be a normal vector to a plane that contains the fixed point $P_0~(x_0, y_0, z_0)$ and we let $P~(x, y, z)$ be any other arbitrary point in the plane, then by the definition of the dot product,

$$
\begin{align*} \vec{n} \cdot \overrightarrow{P_0P} & = 0 \\ (A, B, C) \cdot (x -x_0, y - y_0, z - z_0) & = 0 \\ A(x - x_0) + B(y - y_0) + C(z - z_0) & = 0 \\ Ax - Ax_0 + By - By_0 + Cz - Cz_0 & = 0 \\ Ax + By + Cz + \underbrace{(-Ax_0 - By_0 - Cz_0)}_{\text{constant } D} & = 0 \\ \therefore Ax + By + Cz + D & = 0 \end{align*}
$$

is the scalar equation of a plane in $\mathbb{R}^3$.

![A fixed point P0 and a general point P in the plane with the normal vector pointing out of the plane at a 90 degree angle.](../../../assets/cemc/calculus-and-vectors/071eedf1-intro.png)

In particular, all points in the plane must satisfy this equation and conversely, any point which satisfies this equation must lie on the plane.

Observe, as we did for the scalar equation of a line in $\mathbb{R}^2$, that the components of the normal vector $(A,B,C)$ form the coefficients of the scalar equation (and vice versa).

So assuming that you've reviewed the module on Scalar Equation of a Line in $\mathbb{R}^2$, the extension here to a plane in $\mathbb{R}^3$ really should be fairly straightforward to follow, just as Vector and Parametric Equations of a Plane were in the previous module.

### Examples

#### Example 1

Find the scalar equation of a plane with normal $(1, -2, 5)$ and containing the point $P_0~(3, 4, -1)$.

??? success "Solution"

    Let $P~(x, y, z)$ be any point in the plane. Then, just as we did in general above, we can do it for this specific plane. We know that $\vec{n}$, the normal vector, dotted with this $\overrightarrow{P_0P}$, is equal to $0$. Again, they're orthogonal vectors, so the dot product equals $0$. We know what the normal vector is, and we know what $\overrightarrow{P_0P}$ is, so we can take the dot product of the two. Do a little bit of expanding and rearranging and we end up with the equation of the plane.

    $$
    \begin{align*} \vec{n} \cdot \overrightarrow{P_0P} & = 0 \\ (1, -2, 5) \cdot (x - 3, y - 4, z + 1) & = 0 \\ 1(x-3)-2(y-4)+5(z+1) & =0 \\ x - 3 - 2y + 8 + 5z + 5 & = 0 \\ x - 2y + 5z + 10 & = 0 \\ \end{align*}
    $$

    So $x - 2y + 5z + 10 = 0$ is the scalar equation.

    **Alternative Method**

    Now, it's likely obvious that we could have shortened that a little bit because we had the normal vector, $\vec{n} = (1, -2, 5)$. So immediately, we know that these components ($1$, $-2$, and $5$) are the coefficients in the scalar equation of this plane. Thus the plane is of the form $x - 2y + 5z + D = 0$, with the constant, $D$, to be determined.

    If we take any fixed point that lies in this plane, such as $P_0=\left(3,4,-1\right)$, and we substitute it into the equation of the plane, we can solve for $D$.

    $$
    \begin{align*}3 - 2(4) + 5(-1) + D &= 0\\-10+D&=0\\D &= 10\end{align*}
    $$

    And we get the exact same equation that we got in the previous method, $x - 2y + 5z + 10 = 0$, just a little bit quicker.

#### Check Your Understanding A

##### Question

Find the scalar equation of the plane that passes through the point $P(3,0,-2)$ and has normal $\vec{n}=(-4,5,-5)$.

??? success "Answer"

    $-4 x+5 y-5 z+2=0$

    **Feedback**

    Given a normal $\vec{n}=\left(n_1, n_2, n_3\right)$, the scalar equation of the plane has form $n_1 x+n_2 y+n_3 z+D=0$.

    The normal $\vec{n}=(-4,5,-5)$ gives us:

    $$
    -4 x+5 y-5 z+D=0
    $$

    To determine $D$, substitute in the point $P$ (that is $x=3, y=0$, and $z=-2$ ) and solve: $-4(3)+5(0)-5(-2)+D=0$ which gives us $D=2$.

    Your answer will be the result of substituting this value for $D$ :

    $$
    -4 x+5 y-5 z+2=0
    $$

    Note: Any non-zero scalar multiple of this equation will be a scalar equation of the plane.

#### Example 2

Find the scalar equation of the plane containing the line $(x, y, z) = (-4, 0, 5) + t(3, 1, 2)$ and the point $(1, 1, 0)$.

??? success "Solution"

    Well, we have a direction vector for the line, $(3, 1, 2)$ so that must be a direction vector for the plane since the line lies in the plane. And we have two points in the plane $(-4, 0, 5)$ and $(1, 1, 0)$. So the vector extending from $(-4, 0, 5)$ to $(1, 1, 0)$ is another vector in the plane (since both points lie in the plane).

    That is, $(1, 1, 0) - (-4, 0, 5) = (5, 1, -5)$ is a second direction vector for the plane.

    Take a quick look. Make sure that the two vectors that you have are not colinear. Sure enough $(3, 1, 2)$ and $(5, 1, -5)$ are not scalar multiples of one another. So we definitely have two non-linear vectors. This is good.

    If we're looking for the scalar equation of this plane, then we want the normal vector for the plane. And you'll recall that we can find the normal vector between any two given vectors by taking the cross product of the two vectors. So we were going to do exactly that.

    The cross product of these two vectors gives a vector that is perpendicular to both, and hence perpendicular to the plane (that is, a normal to the plane).

    We'll take the cross product of these two direction vectors, $(3, 1, 2)$ and $(5, 1, -5)$. This will be good practice for you, again, just to confirm for yourself that you recall how to do cross products still. See if you get the correct answer to this cross product

    $$
    \vec{n} = (3, 1, 2) \times (5, 1, -5)
    $$

    We have the normal vector to the plane,

    $$
    \begin{align*}\vec{n} &= (3, 1, 2) \times (5, 1, -5) \\ &= (-7, 25, -2)\end{align*}
    $$

    thus the scalar equation of the plane is of the form $-7x + 25y - 2z + D = 0$.

    To find the value of this d, we just need to substitute any point that lies on the plane in for $x$, $y$, and $z$. Substituting the point $(1, 1, 0)$, we get

    $$
    \begin{align*}-7(1) + 25(1)-2(0) + D &= 0 \\18+D&=0\\D &= -18\end{align*}
    $$

    So the scalar equation of the plane is $-7x + 25y - 2z - 18 = 0$ or $7x - 25y + 2z + 18 = 0$.

#### Check Your Understanding B

##### Question—Version 1

Determine the scalar equation of the plane that passes through point $(4,-6,3)$ and has normal parallel to the $z$-axis.

??? success "Answer"

    $z-3=0$

    **Feedback**

    Given a normal $\vec{n}=\left(n_1, n_2, n_3\right)$, the scalar equation of the plane has form $n_1 x+n_2 y+n_3 z+D=0$.

    A normal parallel to the $z$-axis is $\vec{n}=(0,0,1)$, which gives us:

    $$
    z+D=0
    $$

    To determine $D$, substitute in the point (that is $x=4, y=-6$, and $z=3$ ) and solve: $3+D=0$ which gives us $D=-3$.

    Your answer will be the result of substituting this value for $D$ :

    $$
    z-3=0
    $$

    Note: Any non-zero scalar multiple of this equation will be a scalar equation of the plane.

#### Question—Version 2

Determine the scalar equation of the plane that passes through point $(8,-7,-8)$ and has normal perpendicular to the $x z$-plane.

??? success "Answer"

    $y+7=0$

    **Feedback**

    Given a normal $\vec{n}=\left(n_1, n_2, n_3\right)$, the scalar equation of the plane has form $n_1 x+n_2 y+n_3 z+D=0$.

    A normal perpendicular to the $x z$-plane is $\vec{n}=(0,1,0)$, which gives us:

    $$
    y+D=0
    $$

    To determine $D$, substitute in the point (that is $x=8, y=-7$, and $z=-8$ ) and solve: $-7+D=0$ which gives us $D=7$.

    Your answer will be the result of substituting this value for $D$ :

    $$
    y+7=0
    $$

    Note: Any non-zero scalar multiple of this equation will be a scalar equation of the plane.

## Lesson Part 2

### The Distance Between a Point and a Plane

So you might recall that in a previous module, we looked at the distance from a point to a line. So now would seem like a good time to revisit that idea again, but this time we're going to look at the distance between a point and a plane.

If I had a point $Q$ that lies off the plane with coordinates $(x_1, y_1, z_1)$, and I had the equation of the plane in scalar form, then the distance from this point $Q~(x_1, y_1, z_1)$ to the plane $Ax+By+Cz+D=0$ in $\mathbb{R}^3$ is defined as the **shortest** geometric distance, not surprising.

If a line through $Q$ and perpendicular to the plane intersects the plane at $R$, then the shortest distance is $\lvert \overrightarrow{QR} \rvert$.

![This line through Q and R is the normal vector n.](../../../assets/cemc/calculus-and-vectors/f72c0823-ptplane_2.png)

Let $P_0~(x_0, y_0, z_0)$ be a point in the plane. Then the distance from $Q$ to $R$ is the magnitude of the projection (the scalar projection) of $\overrightarrow{QP_0}$ onto the normal $\vec{n}=(A,B,C)$.

![The vector from Q to P0 forms the hypotenuse of a right triangle formed between Q R and P0.](../../../assets/cemc/calculus-and-vectors/dffe7435-ptplane_3.png)

So calculating the magnitude of this vector $\overrightarrow{QR}$ which is the magnitude of the projection of $\overrightarrow{QP_0}$ onto $\vec{n}$, we take the magnitude of the dot product of $\overrightarrow{QP_0}$ with $\vec{n}$, and we divide by the magnitude of $\vec{n}$.

$$
\begin{align*}\lvert \overrightarrow{QR} \rvert &= \lvert \textbf{proj } ( \overrightarrow{QP_0} \text { onto } \vec{n} ) \rvert = \dfrac{\lvert \overrightarrow{QP_0} \cdot \vec{n}\rvert}{\lvert \vec{n}\rvert} \\ &= \dfrac{\lvert(x_0 - x_1, y_0 - y_1, z_0 - z_1) \cdot (A, B, C)\rvert}{\sqrt{A^2 + B^2 + C^2}} \\ &= \dfrac{\lvert Ax_0 - Ax_1 + By_0 - By_1 + Cz_0 - Cz_1\rvert}{\sqrt{A^2 + B^2 + C^2}} \\ &= \dfrac{\lvert -Ax_1 - By_1 - Cz_1 + (Ax_0 + By_0 + Cz_0)\rvert}{\sqrt{A^2 + B^2 + C^2}} \\ &= \dfrac{\lvert -(Ax_1 + By_1 + Cz_1) + (Ax_0 + By_0 + Cz_0)\rvert }{\sqrt{A^2 + B^2 + C^2}} \end{align*}
$$

We recognize that in the numerator here, the last three terms, $Ax_0 + By_0 + Cz_0$, can actually be simplified this a little bit further. Since the point $P~(x_0,y_0,z_0)$ lies in the plane, then it satisfies the equation of the plane.

That is, $Ax_0+By_0+Cz_0+D=0$ and so

$$
Ax_0+By_0+Cz_0=-D
$$

Substituting this into the previous equation, we get

$$
\begin{align*} \lvert \overrightarrow{QR} \rvert &= \dfrac{\lvert -(Ax_1 + By_1 + Cz_1) + (Ax_0 + By_0 + Cz_0)\rvert}{\sqrt{A^2 + B^2 + C^2}} \\ &= \dfrac{\lvert-(Ax_1 + By_1 + Cz_1) -D\rvert }{\sqrt{A^2 + B^2 + C^2}} \\ &= \dfrac{\lvert-(Ax_1 + By_1 + Cz_1+ D)\rvert}{\sqrt{A^2 + B^2 + C^2}} \\ &= \dfrac{\lvert Ax_1 + By_1 + Cz_1+ D\rvert }{\sqrt{A^2 + B^2 + C^2}} \end{align*}
$$

The magnitude of the numerator is equal to $\lvert Ax_1 + By_1 + Cz_1+ D\rvert$. We had a negative sign in the numerator there, but the magnitude of $-1$ is $1$. So we end up with this formula, if you will, for finding the distance from this point $Q~(x_1,y_1,z_1)$ to the plane with scalar equation $Ax + By + Cz + D = 0$.

A similar process can be used to find a formula for the distance from a point $(x_1,y_1)$ to a line $Ax+By+C=0$ in $\mathbb{R}^2$.

That is, $d = \dfrac{\lvert Ax_1 + By_1 + C\rvert }{\sqrt{A^2 + B^2}}$.

You can see the formula here is very, very similar to the formula that we just derived for the distance from a point to a plane.

## Lesson Part 3

Now it would make sense to try and use this formula,

$$
\lvert \overrightarrow{QR} \rvert = \dfrac{\lvert Ax_1 + By_1 + Cz_1+ D\rvert }{\sqrt{A^2 + B^2 + C^2}}
$$

to find the distance from a point to a plane.

### Examples

#### Example 3

Find the distance from the point $Q~(1, 4, 7)$ to the plane containing the points $X~(0, 4, -1)$, $Y~(6, 2, 5)$, and $Z~(3, -1, 6)$.

??? success "Solution"

    Oh, sure, we're not given the scalar equation of the plane. That would be too easy, I suppose. Instead we're just given three points in the plane. Well, this question becomes easy if we have the scalar equation of the plane, so let's work to find the scalar equation of this plane. We need two direction vectors in the plane, and we have three points.

    First, determine the scalar equation of the plane by using the three points to generate two vectors, $\vec{d_1}$ and $\vec{d_2}$, followed by the normal vector.

    To start, take any two of the three given points, let's begin with, $X$ and $Y$. This will produce a direction vector in the plane.

    $$
    \begin{align*} \overrightarrow{XY} = (6, -2, 6)=2(3,-1,3) &\implies \vec{d_1} =(3, -1, 3) \end{align*}
    $$

    So we get the first direction vector is $\vec{d_1} =(3, -1, 3)$.

    Take any two other points, I chose $X$ and $Z$ here.

    $$
    \begin{align*} \overrightarrow{XZ} = (3, -5, 7) & \implies \vec{d_2} =(3,-5,7) \end{align*}
    $$

    The calculation of $\overrightarrow{XZ}$ gives me a second direction vector in the plane, $\vec{d_2} =(3,-5,7)$.

    I have two direction vectors in the plane and I want the normal vector for the plane, so I take the cross product. Again, you might want to verify that you get the same vector here, especially if you got the last cross product wrong, this would be a good time to practice.

    $$
    \begin{align*} (3, -1, 3) \times (3, -5, 7) = (8, -12, -12)=4(2,-3,-3) & \implies \vec{n} = (2, -3, -3) \end{align*}
    $$

    Therefore, the equation of the plane is of the form $2x - 3y - 3z + D = 0$. I need to find $D$, so I'll take any one of the three points that we were given and substitute it into the equation of the plane. Substituting $X~(0, 4, -1)$ to determine $D$, we get

    $$
    \begin{align*} 2(0)-3(4) - 3(-1) + D &= 0 \\D &= 9 \end{align*}
    $$

    Therefore, the equation of the plane is $2x - 3y - 3z + 9 = 0$.

    And now, the question of finding the distance from the point $Q$ to this plane becomes easy. We just recall the formula, and we substitute in the appropriate numbers. The distance from the point $Q~(1,4,7)$ to the plane $2x - 3y - 3z + 9 = 0$ is

    $$
    \begin{align*} d &= \dfrac{\lvert Ax_1 + By_1 + Cz_1 + D\rvert}{\sqrt{A^2 + B^2 + C^2}} \\ & = \dfrac{\lvert 2(1) - 3(4) - 3(7) + 9\rvert}{\sqrt{(2)^2 + (-3)^2 + (-3)^2}} \\ & = \dfrac{\lvert -22\rvert}{\sqrt{22}} \\ & = \sqrt{22} \end{align*}
    $$

    So we end up here with $d = \sqrt{22}$.

## Lesson Part 4

### Examples

#### Example 4: The Distance Between Skew Lines

Determine the distance between the two lines $l_1: \vec{r}=(1,0,3)+s(1,2,3), \ \ s\in \mathbb{R}$ and $l_2:\vec{r}=(0,2,1)+t(4,5,6), \ \ t\in \mathbb{R}$.

??? success "Solution"

    The distance between skew lines? Wait a minute, I thought we were talking about planes? It seems like an odd topic to bring up at this time. Why didn't we do this when we studied lines? Well, it turns out one of the ways to look at the distance between skew lines involves actually looking at the distance between two planes. So now would be an appropriate time.

    So I have these two lines, $l_1$ and $l_2$. First, you should verify that these are indeed skew lines, that is, they are not parallel and do not intersect. (For a refresher on how to do this, look back at the module titled The Intersection of Two Lines.)

    One method to find the distance between skew lines involves determining the equations of two planes that are parallel to one another.

    Let the first plane, $\pi_1$, contain the line $l_1: \vec{r}=(1,0,3)+s(1,2,3)$ along with a second line with direction $\vec{d_2}=(4,5,6)$, the direction of $l_2:\vec{r}=(0,2,1)+t(4,5,6)$. I'm not saying it contains $l _2$, obviously, these are skew lines. I'm saying I have a plane, $\pi_1$, that contains $l_1$, and it contains a direction vector for $l _2$.

    Similarly, let the second plane, $\pi_2$, contain the line $l_2$ along with a second line with direction $\vec{d_1}=(1,2,3)$, the direction of $l_1$.

    ![l1 and a line with direction l2 on a plane and another plane containing l2 and a line with direction l1.](../../../assets/cemc/calculus-and-vectors/fa706d5a-skew_3.png)

    I want to determine the equation of these two planes. So first of all, $\pi_1$ has direction vectors

    $$
    \vec{d_1}=(1,2,3) \\ \vec{d_2}=(4,5,6)
    $$

    and since I want the normal vector, I take the cross product

    $$
    \begin{align*} \vec{n}&=(1,2,3)\times(4,5,6) \\ &=(-3,6,-3) \\ &=-3(1,-2,1) \end{align*}
    $$

    and end up with $\vec{n}=(1,-2,1)$.

    So I know the scalar equation of the plane is of the form $x-2y+z+D=0$. I substitute in the point $(1,0,3)$ and I solve for $D$ and I get $D=-4$, and so the equation of $\pi_1$ is

    $$
    x-2y+z-4=0
    $$

    And similarly, I do the same thing for the second plane, $\pi_2$. This plane has the same two direction vectors $\vec{d_1}=(1,2,3)$ and $\vec{d_2}=(4,5,6)$, and so $\vec{n}=(1,-2,1)$.

    Substituting $(0,2,1)$ into $x-2y+z+D=0$ gives $D=3$, and so the equation of $\pi_2$ is

    $$
    x-2y+z+3=0
    $$

    Since the two direction vectors used to help define $\pi_1$ are identical to the two direction vectors for $\pi_2$, then $\pi_1$ and $\pi_2$ are parallel planes, which makes sense since we defined the first plane with the two direction vectors, $\vec{d_1}=(1,2,3)$ and $\vec{d_2}=(4,5,6)$. Then we did the exact same thing for the second plane, with the same two direction vectors. So what's happened here is we have reduced the question of finding the distance between skew lines to finding the distance between these two parallel planes, $\pi_1$ and $\pi_2$.

    Well, this reduces to, essentially, the last example that we did. All we need to do is choose any point that lies on the first plane and find the distance between it and the second plane. Since the two planes are parallel, that distance is constant. It does not matter which point we choose on $\pi_1$; the distance between that point and $\pi_2$ will be the same every time, and that will represent the distance between our two skew lines.

    So, if I choose $Q~(1,0,3)$, and again the equation of $\pi_2$ is $x-2y+z+3=0$, then the distance between $Q~(1,0,3)$ and $\pi_2: x-2y+z+3=0$ is

    $$
    \begin{align*} d & = \dfrac{\lvert Ax_1 + By_1 + Cz_1 + D\rvert}{\sqrt{A^2 + B^2 + C^2}} \\ & = \dfrac{\lvert 1(1) - 2(0) +1(3) + 3\rvert }{\sqrt{(1)^2 + (-2)^2 + (1)^2}} \\ & = \dfrac{7}{\sqrt{6}} \\ & = \dfrac{7}{6}\sqrt{6} \end{align*}
    $$

    You'll see here that I went ahead and I found the equations for both planes, $\pi_1$ and $\pi_2$. I didn't need to; I just needed the equation for one of the two planes and then I need a point on the second plane. So I did a little bit more work than I had to here. But basically, it was just to prove a point so that we could see the two normals for the two planes. In fact, they were the same normal; the planes were parallel.

    There's another possibility for finding the distance between skew lines. This is one of a couple different ways to do this. Another possible method for determining the distance between skew lines is to find the point $A$ on $l_1$ and the point $B$ on $l_2$ such that the distance $AB$ is as small as possible. To determine the coordinates of these two points, we need to use the fact that vector $\overrightarrow{AB}$ is orthogonal to the direction vector of each line. Following this method through, using the lines given in the previous example, would be an excellent exercise for you to try, since you have the answer to this question and you know what the distance between these skew lines is.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 1: Check Your Understanding A | Question 01 |
| Lesson Part 1: Check Your Understanding B | Question 02 |

## Review

### Question 01

Find the scalar equation of the plane that passes through the point $P(3,0,-2)$ and has normal $\vec{n}=(-4,5,-5)$.

??? success "Answer"

    $-4 x+5 y-5 z+2=0$

    **Feedback**

    Given a normal $\vec{n}=\left(n_1, n_2, n_3\right)$, the scalar equation of the plane has form $n_1 x+n_2 y+n_3 z+D=0$.

    The normal $\vec{n}=(-4,5,-5)$ gives us:

    $$
    -4 x+5 y-5 z+D=0
    $$

    To determine $D$, substitute in the point $P$ (that is $x=3, y=0$, and $z=-2$ ) and solve: $-4(3)+5(0)-5(-2)+D=0$ which gives us $D=2$.

    Your answer will be the result of substituting this value for $D$ :

    $$
    -4 x+5 y-5 z+2=0
    $$

    Note: Any non-zero scalar multiple of this equation will be a scalar equation of the plane.

### Question 02—Version 1

Determine the scalar equation of the plane that passes through point $(4,-6,3)$ and has normal parallel to the $z$-axis.

#### Answer—Version 1

$z-3=0$

#### Feedback—Version 1

Given a normal $\vec{n}=\left(n_1, n_2, n_3\right)$, the scalar equation of the plane has form $n_1 x+n_2 y+n_3 z+D=0$.

A normal parallel to the $z$-axis is $\vec{n}=(0,0,1)$, which gives us:

$$
z+D=0
$$

To determine $D$, substitute in the point (that is $x=4, y=-6$, and $z=3$ ) and solve: $3+D=0$ which gives us $D=-3$.

Your answer will be the result of substituting this value for $D$ :

$$
z-3=0
$$

Note: Any non-zero scalar multiple of this equation will be a scalar equation of the plane.

### Question 02—Version 2

Determine the scalar equation of the plane that passes through point $(8,-7,-8)$ and has normal perpendicular to the $x z$-plane.

#### Answer—Version 2

$y+7=0$

#### Feedback—Version 2

Given a normal $\vec{n}=\left(n_1, n_2, n_3\right)$, the scalar equation of the plane has form $n_1 x+n_2 y+n_3 z+D=0$.

A normal perpendicular to the $x z$-plane is $\vec{n}=(0,1,0)$, which gives us:

$$
y+D=0
$$

To determine $D$, substitute in the point (that is $x=8, y=-7$, and $z=-8$ ) and solve: $-7+D=0$ which gives us $D=7$.

Your answer will be the result of substituting this value for $D$ :

$$
y+7=0
$$

Note: Any non-zero scalar multiple of this equation will be a scalar equation of the plane.

### Question 03—Version 1

<!-- -->

a.  Select **all** statements that are true for the scalar equation of the plane $4 z=-7$.

    <!-- -->

    i.  The plane is orthogonal to the $x z$-plane.
    ii. The plane is parallel to the $x$-axis.
    iii. The normal of the plane is parallel to the $z$-axis.
    iv. The normal of the plane is parallel to the $x$-axis.

b.  Select **all** statements that are true for the scalar equation of the plane $2 x-2 y=8$.

    <!-- -->

    i.  The plane is parallel to the $z$-axis.
    ii. The plane is orthogonal to the $z$-axis.
    iii. The plane is orthogonal to the $x$-axis.
    iv. The plane is parallel to the $y$-axis.

#### Answer—Version 1

<!-- -->

a.  i\) The plane is orthogonal to the $x z$-plane.

    ii\) The plane is parallel to the $x$-axis.

    iii\) The normal of the plane is parallel to the $z$-axis.

b.  ii\) The plane is parallel to the $z$-axis.

#### Feedback—Version 1

<!-- -->

a.  A normal to the plane $4 z=-7$ is $\vec{n}=(0,0,4)$. Since the normal is parallel to the $z$-axis, then the plane is orthogonal to the $z$-axis and thus the plane is parallel to the $x y$-plane.

    The true statements are shown below.

    i\) The plane is orthogonal to the $x z$-plane.

    ii\) The plane is parallel to the $x$-axis.

    iii\) The normal of the plane is parallel to the $z$-axis.

b.  A normal to the plane $2 x-2 y=8, \vec{n}=(2,-2,0)$, has component 0 in the $z$ direction. Therefore, the normal lies in the $x y$-plane and thus is orthogonal to the $z$-axis. Since the normal is orthogonal to the $z$-axis, the plane is parallel to the $z$-axis.

    The true statement is shown below.

    ii\) The plane is parallel to the $z$-axis.

### Question 03—Version 2

<!-- -->

a.  Select **all** statements that are true for the scalar equation of the plane $5 y=3$.

    <!-- -->

    i.  The normal of the plane is parallel to the $x$-axis.
    ii. The normal of the plane is parallel to the $y z$-plane.
    iii. The plane is orthogonal to the $y z$-plane.
    iv. The normal of the plane is orthogonal to the $x y$-plane.

b.  Select **all** statements that are true for the scalar equation of the plane $5 x-z=6$.

    <!-- -->

    i.  The plane is orthogonal to the $x y$-plane.
    ii. The normal of the plane is orthogonal to the $z$-axis.
    iii. The normal of the plane is parallel to the $x z$-plane.
    iv. The plane is orthogonal to the $y$-axis.

#### Answer—Version 2

<!-- -->

a.  ii\) The normal of the plane is orthogonal to the $x y$-plane.

    iii\) The normal of the plane is parallel to the $y z$-plane.

b.  iii\) The normal of the plane is parallel to the $x z$-plane.

#### Feedback—Version 2

<!-- -->

a.  A normal to the plane $5 y=3$ is $\vec{n}=(0,5,0)$. Since the normal is parallel to the $y$-axis, then the plane is orthogonal to the $y$-axis and thus the plane is parallel to the $x z$-plane.

    The true statements are shown below.

    ii\) The normal of the plane is orthogonal to the $x y$-plane.

    iii\) The normal of the plane is parallel to the $y z$-plane.

b.  A normal to the plane $5 x-z=6, \vec{n}=(5,0,-1)$, has component 0 in the $y$ direction. Therefore, the normal lies in the $x z$-plane and thus is orthogonal to the $y$-axis. Since the normal is orthogonal to the $y$-axis, the plane is parallel to the $y$-axis.

    The true statement is shown below in green.

    The true statement is shown below.

    iii\) The normal of the plane is parallel to the $x z$-plane.

### Question 03—Version 3

<!-- -->

a.  Select **all** statements that are true for the scalar equation of the plane $-(3 x)=-5$.

    <!-- -->

    i.  The plane is parallel to the $z$-axis.
    ii. The normal of the plane is orthogonal to the $y z$-plane.
    iii. The normal of the plane is orthogonal to the $x z$-plane.
    iv. The plane is orthogonal to the $x z$-plane.

b.  Select **all** statements that are true for the scalar equation of the plane $(-(4 y))+3 z=-5$.

    <!-- -->

    i.  The plane is orthogonal to the $z$-axis.
    ii. The normal of the plane is parallel to the $y$-axis.
    iii. The normal of the plane is orthogonal to the $x z$-plane.
    iv. The plane is orthogonal to the $y z$-plane.

#### Answer—Version 3

<!-- -->

a.  i\) The plane is parallel to the $z$-axis.

    ii\) The normal of the plane is orthogonal to the $y z$-plane.

    iv\) The plane is orthogonal to the $x z$-plane.

b.  iv\) The plane is orthogonal to the $z$-axis.

#### Feedback—Version 3

<!-- -->

a.  A normal to the plane $-(3 x)=-5$ is $\vec{n}=(-3,0,0)$. Since the normal is parallel to the $x$-axis, then the plane is orthogonal to the $x$-axis and thus the plane is parallel to the $y z$-plane.

    The true statements are shown below.

    i\) The plane is parallel to the $z$-axis.

    ii\) The normal of the plane is orthogonal to the $y z$-plane.

    iv\) The plane is orthogonal to the $x z$-plane.

b.  A normal to the plane $(-(4 y))+3 z=-5, \vec{n}=(0,-4,3)$, has component 0 in the $x$ direction. Therefore, the normal lies in the $y z$-plane and thus is orthogonal to the $x$-axis. Since the normal is orthogonal to the $x$-axis, the plane is parallel to the $x$-axis.

    The true statement is shown below.

    iv\) The plane is orthogonal to the $z$-axis.

## Exercises

1.  Which of the following points are on the plane $3x - y + 2z - 12 = 0$?

    <!-- -->

    a.  $(3, 9, 6 )$
    b.  $(0, 2, 7 )$
    c.  $(4, -2, -1 )$
    d.  $(6, 3, -5 )$

2.  Find a vector perpendicular to the plane:

    <!-- -->

    a.  $5x + 3y - 2z + 16 = 0$
    b.  $2x - z - 18 = 0$
    c.  $\vec{r} = (1, 0, 2) + s(6, 1, -2) + t(2, -1, 3)$

3.  Given the plane $4x - y - z + 10 = 0$,

    <!-- -->

    a.  find two points $A$ and $B$ on the plane.
    b.  show that vector $\overrightarrow{AB}$ is perpendicular to the normal of the plane. Why must this be true?

4.  Find a scalar equation for each of the following planes:

    <!-- -->

    a.  The plane with normal vector $(5, 1, -1)$ and passing through $(3, 0, 2)$
    b.  The plane with vector equation $\vec{r} = (1, 0, 2) + s(1, 1, 1) + t(2, -1, 3)$
    c.  $\begin{cases} x = 3 + 4s - t \\ y = s + 3t \\ z = -2 - s + 4t \end{cases}$
    d.  The plane that passes through the points $(5, -2, 3), (-3, 1, 2),$ and $(6, 0, 4)$.
    e.  The plane with a $x$-intercept of $12$, a $y$-intercept of $3$, and a $z$-intercept of $-2$.

5.  Determine the values of $k$ so that the points $(1, 3, 1), (2, 4, 5), (-4, 1, 8)$, and $(6, 1, k)$ are coplanar.

6.  ![Ramp with dimensions described in question, located in first octant (x, y, z all positive)](../../../assets/cemc/calculus-and-vectors/5358c87c-exercise-solution6.png) One corner of a ramp is at the origin, as shown in the diagram. The ramp is $4~\text{m}$ wide, $10~\text{m}$ long, and $6~\text{m}$ high at the highest point. Find the scalar equations of the planes that form the sides and the top.

7.  Find the angle between each pair of planes.\
    Note: the angle between planes is the same as the angle between their normals.

    <!-- -->

    a.  $\begin{aligned} 6x + y - 2z + 24 ~&= 0 \\ 2x - 5y + 3z - 1 ~&= 0 \\ \end{aligned}$
    b.  $\begin{aligned} x + 3y - z + 13 ~&= 0 \\ 3y + 4z - 8 ~&= 0 \\ \end{aligned}$

8.  Find the values of $a$ and $b$ so that the following planes are coincident:

    $$
    2x - y + 3z - 18 = 0 \\ \vec{r} = (6, 9, a) + t(4, 17, 3) + u(5, b, 8)
    $$

9.  Given points $A~(1, 3, -2)$ and $B~(-5, 11, 4)$:

    <!-- -->

    a.  Find the set of all points equidistant from $A$ and $B$.
    b.  Find $\overrightarrow{AB}$. How does $\overrightarrow{AB}$ relate to the set of points from part (a)?

10. Find the scalar equation of the plane passing through the origin that is perpendicular to $x + 3y + 4z + 24 = 0$ and $4x - y - 2z + 8 = 0$.

??? success "Answers"

    1.  <!-- -->

        a.  On the plane
        b.  On the plane
        c.  On the plane
        d.  Not on the plane

    2.  Answers may vary up to a scalar multiple.

        <!-- -->

        a.  $(5, 3, -2)$
        b.  $(2, 0, -1)$
        c.  $(1, -22, -8)$

    3.  Answers may vary.

        <!-- -->

        a.  Two possible points are $A~(0, 10, 0)$ and $B~(0, 0, 10)$.
        b.  $\vec{n} = (4, -1, -1), \overrightarrow{AB} = (0, -10, 10), \vec{n} \cdot \overrightarrow{AB} = 0$. $\overrightarrow{AB}$ lies in the plane and hence must be perpendicular to the normal.

    4.  <!-- -->

        a.  $5x + y - z - 13 = 0$
        b.  $4x - y - 3z + 2 = 0$
        c.  $7x - 15y + 13z + 5 = 0$
        d.  $5x + 7y - 19z + 46 = 0$
        e.  $x + 4y - 6z - 12 = 0$

    5.  $k = -42$

    6.  Far triangular face: $x = 0$\
        Close triangular face: $x = 4$\
        Vertical rectangular face: $y = 10$\
        Top (sloped) face: $3y - 5z = 0$

    7.  <!-- -->

        a.  $\theta \approx 88.54^\circ$
        b.  $\theta \approx 72.45^\circ$

    8.  $a = 5, b = 34$

    9.  <!-- -->

        a.  All points satisfying $3x - 4y - 3z + 37 = 0$
        b.  $\overrightarrow{AB} = (-6, 8, 6)$; $\overrightarrow{AB}$ is normal to the plane

    10. $2x - 18y + 13z = 0$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Reading off the scalar equation, the normal vector is $(5, 3, -2)$, which is a vector perpendicular to the plane. Any scalar multiple of this vector will also suffice.
        b.  Reading off the scalar equation $2x + 0y - z - 18 = 0$, the normal vector is $(2, 0, -1)$, which is a vector perpendicular to the plane. Any scalar multiple of this vector will also suffice.
        c.  Using the two direction vectors $\vec{d_1} = (6, 1, -2)$ and $\vec{d_2} = (2, -1, 3)$, a vector normal to the plane is $\vec{n} = \vec{d_1} \times \vec{d_2} = (1, -22, -8)$, which is a vector perpendicular to the plane. Any scalar multiple of this vector will also suffice.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  Reading off the normal vector $(5, 1, -1)$, the plane will have scalar equation of the form $5x + y - z + D = 0$. Since $(3, 0, 2)$ lies on the plane, it must satisfy the scalar equation, so

            $$
            \begin{aligned} 5(3) + (0) - (2) + D ~&= 0 \\ 13 + D ~&= 0 \\ D ~&= -13 \end{aligned}
            $$

            Therefore, the scalar equation is $5x + y - z - 13 = 0$.

        b.  Taking the cross product of the direction vectors, $(1, 1, 1) \times (2, -1, 3) = (4, -1, -3)$ is a normal vector for the plane. Reading off the normal vector, the plane will have scalar equation of the form $4x - y - 3z + D = 0$. From the vector equation, $(1, 0, 2)$ lies on the plane, so

            $$
            \begin{aligned} 4(1) - (0) - 3(2) + D ~&= 0 \\ -2 + D ~&= 0 \\ D ~&= 2 \end{aligned}
            $$

            Therefore, the scalar equation is $4x - y - 3z + 2 = 0$.

        c.  From the parametric equations, the vector equation of the plane is $\vec{r} = (3, 0, -2) + s(4, 1, -1) + t(-1, 3, 4)$. Taking the cross product of the direction vectors, $(4, 1, -1) \times (-1, 3, 4) = (7, -15, 13)$ is a normal vector for the plane. Reading off the normal vector, the plane will have scalar equation of the form $7x - 15y + 13z + D = 0$. From the vector equation, $(3, 0, -2)$ lies on the plane, so

            $$
            \begin{aligned} 7(3) - 15(0) + 13(-2) + D ~&= 0 \\ -5 + D ~&= 0 \\ D ~&= 5 \end{aligned}
            $$

            Therefore, the scalar equation is $7x - 15y + 13z + 5 = 0$.

        d.  Let $A$ represent $(5, -2, 3)$, $B$ represent $(-3, 1, 2)$, and $C$ represent $(6, 0, 4)$. Then $\overrightarrow{AB} = (-8, 3, -1)$ and $\overrightarrow{AC} = (1, 2, 1)$ are two vectors that are not scalar multiples of each other and hence are direction vectors for the plane.

            Taking the cross product of the direction vectors, $(-8, 3, -1) \times (1, 2, 1) = (5, 7, -19)$ is a normal vector for the plane. Reading off the normal vector, the plane will have scalar equation of the form $5x - 7y - 19z + D = 0$. Since $A~(5, -2, 3)$ lies on the plane,

            $$
            \begin{aligned} 5(5) + 7(-2) - 19(3) + D ~&= 0 \\ -46 + D ~&= 0 \\ D ~&= 46 \end{aligned}
            $$

            Therefore, the scalar equation is $5x + 7y - 19z + 46 = 0$.

        e.  Since the $x$-intercept is $12$, then $X~(12, 0, 0)$ is a point on the plane. Since the $y$-intercept is $3$, then $Y~(0, 3, 0)$ is a point on the plane. Since the $z$-intercept is $-2$, then $Z~(0, 0, -2)$ is a point on the plane. Thus, $\overrightarrow{XY} = (-12, 3, 0) \rightarrow (-4, 1, 0)$ and $\overrightarrow{AC} = (-12, 0, -2) \rightarrow (6, 0, 1)$ are two vectors that are not scalar multiples of each other and hence are direction vectors for the plane.

            Taking the cross product of the direction vectors, $(-4, 1, 0) \times (6, 0, 1) = (1, 4, -6)$ is a normal vector for the plane. Reading off the normal vector, the plane will have scalar equation of the form $x + 4y - 6z + D = 0$. Since $X~(12, 0, 0)$ lies on the plane,

            $$
            \begin{aligned} 12 + 4(0) - 6(0) + D ~&= 0 \\ 12 + D ~&= 0 \\ D ~&= -12 \end{aligned}
            $$

            Therefore, the scalar equation is $x + 4y - 6z - 12 = 0$.

    5.  There is no solution provided for this question.

    6.  ![Ramp with length (x) 10, width (y) 4, height 6](../../../assets/cemc/calculus-and-vectors/5358c87c-exercise-solution6.png)

        The farthest triangular face of the ramp lies completely in the $yz$ plane, so it has equation $x = 0$.

        The closest triangular face of the ramp is parallel to the $yz$ plane but has an $x$-intercept of $4$, so it has equation $x = 4$.

        The vertical rectangular face of the ramp is parallel to the $xz$ plane, but has a $y$-intercept of $10$, so it has equation $y = 10$.

        The slanted rectangular face of the ramp passes through the points $A(0,0,0)$, $B(0,10,6)$, and $C(4,10,6)$. Then $\overrightarrow{AB}=(0,10,6)$, $\overrightarrow{AC}=(4,10,6)$, and a normal vector to the plane is $\overrightarrow{AB}\times\overrightarrow{AC}=(0,24,-40)$, or equivalently $(0,3,-5)$. Thus, the plane will have scalar equation of the form $3y-5z+D=0$. Since the plane passes through the origin, we have $D=0$ and the scalar equation of this face is $3y-5z=0$.

    7.  There is no solution provided for this question.

    8.  Let $\pi_1 : 2x - y + 3z - 18 = 0$ and $\pi_2 : \vec{r} = (6, 9, a) + t(4, 17, 3) + u(5, b, 8)$. If these planes are coincident, then $(6, 9, a)$ must lie on $\pi_1$, so

        $$
        \begin{align*} 2(6) - 9 + 3(a) - 18 &= 0 \\ 3a - 15 & = 0 \\ a &= 5 \end{align*}
        $$

        Furthermore, the direction vector $(5, b, 8)$ which lies in $\pi_2$ must be perpendicular to the normal vector of $\pi_1$, $(2, -1, 3)$. Then

        $$
        \begin{align*} (5, b, 8) \cdot (2, -1, 3) &= 0 \\ 10 - b + 24 &= 0 \\ b &= 34 \end{align*}
        $$

    9.  There is no solution provided for this question.

    10. The normal vector for $x + 3y + 4z + 24 = 0$ is $(1, 3, 4)$ and for $4x - y - 2z + 8 = 0$ is $(4, -1, -2)$. Since the plane is perpendicular to these planes, these normal vectors must lie in the plane. By inspection, they are not parallel, so they serve as direction vectors for the plane. Then, a normal vector for the plane will be $(1, 3, 4) \times (4, -1, -2) = (-2, 18, -13)$. Thus the plane has scalar equation of the form $-2x + 18y - 13z + D = 0$.

        As the plane is said to pass through the origin, $D = 0$. Therefore, the scalar equation of the plane is $-2x + 18y - 13z = 0$.
