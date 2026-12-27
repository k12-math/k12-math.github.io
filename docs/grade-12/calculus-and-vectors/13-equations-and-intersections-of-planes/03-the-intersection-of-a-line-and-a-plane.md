---
title: "The Intersection of a Line and a Plane"
source: "https://courseware.cemc.uwaterloo.ca/11/31/assignments/176"
course: "Calculus and Vectors"
---

# The Intersection of a Line and a Plane

## Lesson Part 1

### Introduction

Welcome back to our fourth unit on vectors. In this fourth unit on vectors, we have learned three common ways to express the equation of a plane in $\mathbb{R}^3$. These are vector, parametric, and scalar equations of the plane. In this module, we will consider how to determine if a given line intersects a given plane.

Given a line and a plane in $\mathbb{R}^3$, there are three possibilities for the intersection of the line with the plane.

<!-- -->

1.  The line and the plane intersect at a single point. Algebraically, when we solve this system, as we will look at in a few minutes, there is exactly one solution.

![A line intersecting a plane.](../../../assets/cemc/calculus-and-vectors/a7744dda-int_1.png)

<!-- -->

2.  The line is parallel to the plane. The line and the plane do not intersect. There are no solutions.

![A line that is parallel to the plane located above the plane.](../../../assets/cemc/calculus-and-vectors/9a42aff5-int_2.png)

<!-- -->

3.  The line lies on the plane, so every point on the line intersects the plane. There are an infinite number of solutions (intersection points).

![A line lying on the plane.](../../../assets/cemc/calculus-and-vectors/43a2f2b3-int_3.png)

To determine algebraically whether or not a line intersects a plane, it's easiest for us just to take the parametric form of the line and substitute that into the scalar equation of the plane.

Consider for a second that your parametric equations for your line were written in terms of the parameter $t$. You're going to substitute those into the scalar equation for the plane. Then you have a single equation in terms of one variable, your parameter, $t$. That should be pretty easy to solve. The resulting linear equation reduces to one of three possibilities, with each determining the type of intersection between the line and the plane, as we just described.

## Lesson Part 2

### Examples

#### Example 1: A Single Point of Intersection

Determine all points of intersection between the line $l$ described by

$$
\begin{align*}x &= 5 + 2t \\y &= 1 + 6t \\z &= -5t, \ \ t\in \mathbb{R}\end{align*}
$$

and the plane $\pi: 2x + 3y + 5z - 1 = 0$.

??? success "Solution"

    Well, I like this question already, because the equation for the line is given in parametric form and the equation for the plane is in scalar form.

    We just learned that this is going to be really easy, because we want to just substitute the appropriate parametric equation of the line for the appropriate variable in the scalar equation of the plane.

    $$
    \begin{align*}2(5 + 2t) + 3(1 + 6t) + 5(-5t) - 1 &= 0\\10+4t+3+18t-25t-1&=0\\-3t + 12 &= 0 \\t &= 4\end{align*}
    $$

    We take $t=4$ and substitute it back into the line to determine the point of intersection. Substituting $t=4$ into $l$ gives $x=13, y=25,$ and $z=-20$.

    Therefore, the line intersects the plane at the point $(13,25,-20)$.

### Check Your Understanding A

#### Question

Find the intersection of the line

$$
\begin{align*} x&=-8+3 t \\ y&=4-8 t \\ z&=7-7 t \end{align*}
$$

and the plane

$$
-2 x+y-z+6=0
$$

Find the exact values.

??? success "Answer"

    $(x,y,z) =\left(\dfrac{1}{7},-\dfrac{124}{7},-12\right)$

    **Feedback**

    The parametric equations of the line are

    $$
    \begin{align*} x&=-8+3 t \\ y&=4-8 t \\ z&=7-7 t \end{align*}
    $$

    Substituting these into the scalar equation of the plane yields

    $$
    \begin{align*} -2(-8+3 t)+(4-8 t)-(7-7 t)+6 &=0 \\ t &=\dfrac{19}{7} \end{align*}
    $$

    Substituting this value of $t$ into the parametric equations of the line yields

    $$
    \begin{align*} x &=-8+3\left(\dfrac{19}{7}\right) =\dfrac{1}{7} \\ y &=4-8\left(\dfrac{19}{7}\right) =-\dfrac{124}{7} \\ z &=7-7\left(\dfrac{19}{7}\right) =-12 \end{align*}
    $$

    Thus, the intersection point is $\left(\dfrac{1}{7},-\dfrac{124}{7},-12\right)$.

## Lesson Part 3

### Examples

#### Example 2: No Points of Intersection

Determine if the line $l$ described by the symmetric equations

$$
\dfrac{x - 2}{5} = \dfrac{y + 3}{-1} = \dfrac{z - 1}{3}
$$

intersects the plane $\pi: 3x - 5z = 6$.

??? success "Solution"

    So the first thing we will do is convert these symmetric equations into parametric equations. Recall that we can do that easily by setting each expression of the symmetric equations equal to a parameter, $t$, and solve for the variables $x,y,$ and $z$ to determine the parametric equations of the line.

    $$
    \begin{align*}\dfrac{x-2}{5}=t\ \ \implies \ \ x &= 2 + 5t \\\dfrac{y+3}{-1}=t\ \ \implies \ \ y &= -3 - t \\\dfrac{z-1}{3}=t\ \ \implies \ \ z &= 1 + 3t, \ \ \ t\in \mathbb{R}\end{align*}
    $$

    So once again, I take these parametric equations and I substitute them into the scalar equation for the plane, $\pi$, and I get

    $$
    \begin{align*}3(2 + 5t) - 5(1 + 3t) &= 6 \\6+15t-5-15t&=6\\0t &= 5\end{align*}
    $$

    However, $0t\neq5$ for all $t\in \mathbb{R}$ and so no value of $t$ exists such that the line shares a point in common with the plane. Thus, there is no point of intersection between the line and the plane. This is an example, as we saw previously, where we have a line that is parallel to a plane, but the line does not lie on the plane.

    Recall we were just asked to determine if $l$ intersects $\pi$. That sounds like a yes or no question. It didn't ask us to find the point of intersection. It just asked us, does it intersect?

    So we could have also answered this question by recognizing that the dot product of the direction vector for the line, $\vec{d}=(5,-1,3)$, and the normal to the plane, $\vec{n}=(3,0,-5)$, is equal to $0$. This means that these two vectors are orthogonal and so the line is parallel to the plane.

    If the line is parallel to the plane, we've eliminated possibility one; that is, the line intersects the plane at a single point. We recognize that if the line is parallel to the plane, either it lies on the plane or off. In one case, we have an infinite number of points of intersection. In the second case, we have no points of intersection. So all that's left is to determine whether this line lies on the plane. If it lies on the plane, then every single point on the line must also lie on the plane; that is, any point on the line satisfies the equation of the plane.

    So we take a point that is on the line (the point $(2,-3,1)$ is an obvious choice), and we substitute the point into the equation for the plane, $\pi$. We get

    $$
    3(2)-5(1)=1\neq6
    $$

    The point does not lie on the plane, so the line does not lie on the plane. Therefore, there is no point of intersection between the line and the plane. So this is just another way to look at answering this question, which asked us whether or not the line intersects the plane.

## Lesson Part 4

### Examples

#### Example 3: An Infinite Number of Intersection Points

Determine all points of intersection between the line $l$ described by the vector equation

$$
\vec{r} = (8,-5,0) + t(-2,0,1), t \in \mathbb{R}
$$

and the plane having $x,y,$ and $z$-intercepts equal to $4,5,$ and $2$ respectively.

??? success "Solution"

    Well, now we're really required to do some work. We're not given the equation of the line in parametric form. That's fine - we can do that easily enough. And we're not given the equation of the plane at all, let alone in scalar form. We're given the intercepts for the plane, so we have some work to do here before we can answer the question, does this line intersect this plane?

    Let's do the easiest part first, which is rewrite the vector equation for this line in parametric form. Written in parametric form, the vector equation of the line becomes

    $$
    \begin{align*}x &= 8-2t \\y &= -5 \\z &= t, \ \ t\in \mathbb{R}\end{align*}
    $$

    Next, we determine the scalar equation of the plane. Well, if the $x$-intercept is $4$, then the point $X~(4,0,0)$ is on the plane. Similarly the points $Y~(0,5,0)$, and $Z~(0,0,2)$ are on the plane. So we have three points on the plane, and we can use them to find two direction vectors for this plane. It has direction vectors $\overrightarrow{XY}=(-4,5,0)$ and $\overrightarrow{XZ}=(-4,0,2)$.

    Once we have two direction vectors for the plane, we can take the cross product of the two direction vectors to find a normal vector to the plane. Since

    $$
    \begin{align*} (-4,5,0)\times(-4,0,2)&=(10,8,20) \\ &=2(5,4,10) \end{align*}
    $$

    then a normal vector to the plane is $\vec{n}=(5,4,10)$.

    So we know that the plane has scalar equation of the form $5x+4y+10z+D=0$. We take any one of the three points and we substitute it into the equation. Here I've chosen $X~(4,0,0)$. It doesn't matter which point we choose; we'll get the same value for $D$, that is $D=-20$.

    Therefore, the scalar equation of the plane is $5x+4y+10z-20=0$.

    Written in parametric form, the vector equation of the line is

    $$
    \begin{align*}x &= 8-2t \\y &= -5 \\z &= t, \ \ t\in \mathbb{R}\end{align*}
    $$

    The scalar equation of the plane is $5x+4y+10z-20=0$.

    Substituting the parametric equations of $l$ into the scalar equation of the plane to get this single equation in terms of one variable, $t$, gives

    $$
    \begin{align*}5(8-2t)+4(-5)+10(t)-20 &= 0 \\40-10t-20+10t-20 &= 0 \\0t &= 0\end{align*}
    $$

    This equation is true for any value of $t \in \mathbb{R}$. So, any point $(x, y, z)$ on $l$ lies on the plane, $\pi$. Therefore, the line and the plane intersect in an infinite number of points satisfying the line $\vec{r} = (8,-5,0) + t(-2,0,1)$.

### Check Your Understanding B

#### Question—Version 1

Where does the plane

$$
\begin{align*} x&=-2+s+3 t \\ y&=-3-3 s-2 t \\ z&=-1+s+3 t \end{align*}
$$

intersect the $x$-axis, $y$-axis, and $z$-axis?

If there is no intersection, state so.

#### Answer—Version 1

$$
\begin{align*} x &=-1 \\ y & \quad\text{has no intersection} \\ z &=1 \end{align*}
$$

#### Feedback—Version 1

There are different ways to determine the intercepts of a plane given in parametric form. Here is one possibility:

First, convert the parametric equations of the plane into the scalar equation of the plane.

The plane defined by the parametric equations:

$$
\begin{aligned} x&=-2+s+3 t \\ y&=-3-3 s-2 t \\ z&=-1+s+3 t \end{aligned}
$$

has normal

$$
\vec{n}=(1,-3,1) \times(3,-2,3)=(-7,0,7)
$$

and passes through the point

$$
(-2,-3,-1)
$$

Therefore, the scalar equation of the plane is

$$
((-(7 x))+7 z)-7=0
$$

The plane intersects the $x$-axis at the point $(x, 0,0)$.

Substituting this point into the scalar equation of the plane yields

$$
-7 x-7=0 \Rightarrow x=-1
$$

The plane intersects the $y$-axis at the point $(0, y, 0)$.

Substituting this point into the scalar equation of the plane yields $-7=0$. So, there is no intersection.

The plane intersects the $z$-axis at the point $(0,0, z)$.

Substituting this point into the scalar equation of the plane yields

$$
7 z-7=0 \Rightarrow z=1
$$

#### Question—Version 2

Where does the plane $\vec{r}=(-2,-1,-3)+s(-3,1,-1)+t(0,-3,2)$ intersect the $x$-axis, $y$-axis, and $z$-axis?

If there is no intersection, state so.

#### Answer—Version 2

$$
\begin{align*} x &=31 \\ y &=-\dfrac{31}{6} \\ z &=-\dfrac{31}{9} \end{align*}
$$

#### Feedback—Version 2

There are different ways to determine the intercepts of a plane given in vector form. Here is one possibility:

First, convert the vector equation of the plane into the scalar equation of the plane.

The plane defined by the vector equation:

$$
\vec{r}=(-2,-1,-3)+s(-3,1,-1)+t(0,-3,2)
$$

has normal

$$
\vec{n}=(-3,1,-1) \times(0,-3,2)=(-1,6,9)
$$

and passes through the point

$$
(-2,-1,-3)
$$

Therefore, the scalar equation of the plane is

$$
(((-x)+6 y)+9 z)+31=0
$$

The plane intersects the $x$-axis at the point $(x, 0,0)$.

Substituting this point into the scalar equation of the plane yields

$$
-x+31=0 \Rightarrow x=31
$$

The plane intersects the $y$-axis at the point $(0, y, 0)$.

Substituting this point into the scalar equation of the plane yields $6 y+31=0 \Rightarrow y=-\dfrac{31}{6}$.

The plane intersects the $z$-axis at the point $(0,0, z)$.

Substituting this point into the scalar equation of the plane yields

$$
9 z+31=0 \Rightarrow z=-\dfrac{31}{9}
$$

## Lesson Part 5

### Examples

#### Example 4

**A.** Show that the line $\vec{r}=(1,0,4)+t(-2,2,1), \ \ t \in \mathbb{R}$ and the plane $6x+2y+3z-12=0$ are not parallel.\
**B.** Determine all points on this line $\vec{r}=(1,0,4)+t(-2,2,1)$ that are at a distance of $2$ from the plane $6x+2y+3z-12=0$.\
**C.** Draw a sketch of the plane $6x+2y+3z-12=0$.

##### Solution—Part A

Well, we just talked about doing this two examples ago. We said the line has a direction vector $\vec{d}=(-2,2,1)$. And the normal to the plane we can just read off from the scalar equation - it's $\vec{n}=(6,2,3)$.

The line and the plane are parallel if and only if the direction vector of the line is orthogonal to the normal vector of the plane. So we need to only check the dot product of these two vectors.

However, $(-2,2,1)\cdot(6,2,3)=-12+4+3\neq0$, and so they are not orthogonal. Therefore, the line and the plane are not parallel.

##### Solution—Part B

Question: Determine all points on this line $\vec{r}=(1,0,4)+t(-2,2,1)$ that are at a distance of $2$ from the plane $6x+2y+3z-12=0$.

This sounds a little bit harder. Distance from points to a plane... I think we covered this. Yeah, actually, we did this last module.

Recall last module when we derived the formula

$$
d=\dfrac{\lvert Ax_1+By_1+Cz_1+D\rvert}{\sqrt{A^2+B^2+C^2}}
$$

to determine the distance between a point $(x_1,y_1,z_1)$ and a plane $Ax+By+Cz+D=0$.

Thus, the distance $d$ from the point $(x_1,y_1,z_1)$ to the plane $6x+2y+3z-12=0$ is

$$
\begin{align*} d&=\dfrac{\lvert 6x_1+2y_1+3z_1-12\rvert }{\sqrt{6^2+2^2+3^2}} \\ &=\dfrac{\lvert 6x_1+2y_1+3z_1-12\rvert}{7} \end{align*}
$$

So what is this point, $(x_1,y_1,z_1)$? Well, we're looking for the distance from a point on the line to this plane. So this point $(x_1,y_1,z_1)$ must be a point on the line, which means it must satisfy the parametric equations for the line. The parametric equations of the given line are

$$
\begin{align*} x&=1-2t \\ y&=2t \\ z&=4+t \end{align*}
$$

So we substitute into our distance formula values for $(x_1,y_1,z_1)$ in terms of the parameter $t$. The distance between any point on the line, $(x_1,y_1,z_1)=(1-2t,2t,4+t)$, and the plane is given by

$$
\begin{align*} d&=\dfrac{\lvert 6(1-2t)+2(2t)+3(4+t)-12\rvert}{7} \\ &=\dfrac{1}{7}\lvert 6-5t \rvert \end{align*}
$$

But we're given the distance: the distance is $2$. We seek points on the line that are two units away from the plane. So we set $\dfrac{1}{7}\lvert 6-5t \rvert = 2$ and we solve this equation

$$
\lvert 6-5t \rvert=14 \\ 6-5t=14 \text{ or } 6-5t=-14
$$

and so $t=-\dfrac{8}{5}$ or $t=4$. That is, there are two points on the line that are a distance of $2$ from the plane.

Substituting these values for $t$ one at a time back into the parametric equation for the line, I find the two points on the line that are two units away from the plane. When $t=-\dfrac{8}{5}$ we get the point $\left(\dfrac{21}{5},-\dfrac{16}{5},\dfrac{12}{5}\right)$, and when $t=4$ we get the point $(-7,8,8)$.

Take a moment to picture what this might look like geometrically. Can you picture a plane? What would the line look like? Which of the three cases that we discussed earlier do we have here?

##### Solution—Part C

Question: Draw a sketch of the plane $6x+2y+3z-12=0$.

This final example is left as an exercise.

Well, we got a hint in the previous example as to how we might do this, and that is to consider intercepts. Just as we might have done years ago in sketching a line in the plane, finding the $x$ and $y$-intercepts, we can do the same to sketch a plane in $\mathbb{R}^3$. So if you find the $x$-intercept, the $y$-intercept, and the $z$-intercept for this plane, can you then use these three points to sketch it?

### Check Your Understanding C

#### Question—Version 1

In what way(s) is it possible for a line orthogonal to the $z$-axis and a plane orthogonal to the $y$-axis to intersect? Select **all** that are possible.

<!-- -->

a.  no points
b.  one point
c.  an infinite number of points

#### Answer—Version 1

The answers are all a) no points, b) one point, and c) an infinite number of points.

#### Feedback—Version 1

Since the line and the plane are not necessarily orthogonal or parallel, they may intersect at no points, at exactly one point, or at an infinite number of points.

#### Question—Version 2

In what way(s) is it possible for a line parallel to the $yz$-plane and a plane orthogonal to the $x$-axis to intersect? Select **all** that are possible.

<!-- -->

a.  no points
b.  one point
c.  an infinite number of points

#### Answer—Version 2

The answers are a) no points and c) an infinite number of points.

#### Feedback—Version 2

Since the line and the plane are parallel, they may intersect at no points or at an infinite number of points.

#### Question—Version 3

In what way(s) is it possible for a line parallel to the $y$-axis and a plane orthogonal to the $y$-axis to intersect? Select **all** that are possible.

<!-- -->

a.  no points
b.  one point
c.  an infinite number of points

#### Answer—Version 3

The answer is b) one point.

#### Feedback—Version 3

Since the line and the plane are orthogonal, they intersect at exactly one point.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 2: Check Your Understanding A | Question 01 |
| Lesson Part 4: Check Your Understanding B | Question 02—Version 3 |
| Lesson Part 4: Check Your Understanding B | Question 02—Version 4 |
| Lesson Part 5: Check Your Understanding C | Question 03—Version 1 |
| Lesson Part 5: Check Your Understanding C | Question 03—Version 2 |
| Lesson Part 5: Check Your Understanding C | Question 03—Version 3 |

## Review

### Question 01

Find the intersection of the line

$$
\begin{align*} x&=-8+3 t \\ y&=4-8 t \\ z&=7-7 t \end{align*}
$$

and the plane

$$
-2 x+y-z+6=0
$$

Find the exact values.

??? success "Answer"

    $(x,y,z) =\left(\dfrac{1}{7},-\dfrac{124}{7},-12\right)$

    **Feedback**

    The parametric equations of the line are

    $$
    \begin{align*} x&=-8+3 t \\ y&=4-8 t \\ z&=7-7 t \end{align*}
    $$

    Substituting these into the scalar equation of the plane yields

    $$
    \begin{align*} -2(-8+3 t)+(4-8 t)-(7-7 t)+6 &=0 \\ t &=\dfrac{19}{7} \end{align*}
    $$

    Substituting this value of $t$ into the parametric equations of the line yields

    $$
    \begin{align*} x &=-8+3\left(\dfrac{19}{7}\right) =\dfrac{1}{7} \\ y &=4-8\left(\dfrac{19}{7}\right) =-\dfrac{124}{7} \\ z &=7-7\left(\dfrac{19}{7}\right) =-12 \end{align*}
    $$

    Thus, the intersection point is $\left(\dfrac{1}{7},-\dfrac{124}{7},-12\right)$.

### Question 02—Version 1

Where does the plane $2 x+y+9 z-4=0$ intersect the $x$-axis, $y$-axis, and $z$-axis?

Enter exact values. If there is no intersection, state so.

#### Answer—Version 1

The plane $2 x+y+9 z-4=0$ intersects the $x$-axis at $x=2$, $y$-axis at $x=4$, and $z$-axis at $z=\dfrac{4}{0}$.

#### Feedback—Version 1

The plane intersects the $x$-axis at the point $(x, 0,0)$.

Substituting this point into the scalar equation of the plane yields $2 x-4=0 \Rightarrow x=2$.

The plane intersects the $y$-axis at the point $(0, y, 0)$.

Substituting this point into the scalar equation of the plane yields

$y-4=0 \Rightarrow y=4$

The plane intersects the $z$-axis at the point $(0,0, z)$.

Substituting this point into the scalar equation of the plane yields

$$
9 z-4=0 \Rightarrow z=\dfrac{4}{9}
$$

### Question 02—Version 2

Where does the plane $x+6=0$ intersect the $x$-axis, $y$-axis, and $z$-axis?

Enter exact values. If there is no intersection, state so.

#### Answer—Version 2

The plane $x+6=0$ intersects the $x$-axis at $x=-6$. It does not intersect the $y$-axis or the $z$-axis.

#### Feedback—Version 2

The plane intersects the $x$-axis at the point $(x, 0,0)$.

Substituting this point into the scalar equation of the plane yields

$$
x+6=0 \Rightarrow x=-6
$$

The plane intersects the $y$-axis at the point $(0, y, 0)$.

Substituting this point into the scalar equation of the plane yields $6=0 \Rightarrow$ the plane does not intersect the $y$-axis.

The plane intersects the $z$-axis at the point $(0,0, z)$.

Substituting this point into the scalar equation of the plane yields $6=0 \Rightarrow$ the plane does not intersect the $z$-axis.

### Question 02—Version 3

Where does the plane

$$
\begin{align*} x&=-2+s+3 t \\ y&=-3-3 s-2 t \\ z&=-1+s+3 t \end{align*}
$$

intersect the $x$-axis, $y$-axis, and $z$​​-axis?

If there is no intersection, state so.

#### Answer—Version 3

$$
\begin{align*} x &=-1 \\ y & \quad\text{has no intersection} \\ z &=1 \end{align*}
$$

#### Feedback—Version 3

There are different ways to determine the intercepts of a plane given in parametric form. Here is one possibility:

First, convert the parametric equations of the plane into the scalar equation of the plane.

The plane defined by the parametric equations:

$$
\begin{aligned} x&=-2+s+3 t \\ y&=-3-3 s-2 t \\ z&=-1+s+3 t \end{aligned}
$$

has normal

$$
\vec{n}=(1,-3,1) \times(3,-2,3)=(-7,0,7)
$$

and passes through the point

$$
(-2,-3,-1)
$$

Therefore, the scalar equation of the plane is

$$
((-(7 x))+7 z)-7=0
$$

The plane intersects the $x$-axis at the point $(x, 0,0)$.

Substituting this point into the scalar equation of the plane yields

$$
-7 x-7=0 \Rightarrow x=-1
$$

The plane intersects the $y$-axis at the point $(0, y, 0)$.

Substituting this point into the scalar equation of the plane yields $-7=0$. So, there is no intersection.

The plane intersects the $z$-axis at the point $(0,0, z)$.

Substituting this point into the scalar equation of the plane yields

$$
7 z-7=0 \Rightarrow z=1
$$

### Question 02—Version 4

Where does the plane $\vec{r}=(-2,-1,-3)+s(-3,1,-1)+t(0,-3,2)$ intersect the $x$-axis, $y$-axis, and $z$-axis?

If there is no intersection, state so.

#### Answer—Version 4

$$
\begin{align*} x &=31 \\ y &=-\dfrac{31}{6} \\ z &=-\dfrac{31}{9} \end{align*}
$$

#### Feedback—Version 4

There are different ways to determine the intercepts of a plane given in vector form. Here is one possibility:

First, convert the vector equation of the plane into the scalar equation of the plane.

The plane defined by the vector equation:

$$
\vec{r}=(-2,-1,-3)+s(-3,1,-1)+t(0,-3,2)
$$

has normal

$$
\vec{n}=(-3,1,-1) \times(0,-3,2)=(-1,6,9)
$$

and passes through the point

$$
(-2,-1,-3)
$$

Therefore, the scalar equation of the plane is

$$
(((-x)+6 y)+9 z)+31=0
$$

The plane intersects the $x$-axis at the point $(x, 0,0)$.

Substituting this point into the scalar equation of the plane yields

$$
-x+31=0 \Rightarrow x=31
$$

The plane intersects the $y$-axis at the point $(0, y, 0)$.

Substituting this point into the scalar equation of the plane yields $6 y+31=0 \Rightarrow y=-\dfrac{31}{6}$.

The plane intersects the $z$-axis at the point $(0,0, z)$.

Substituting this point into the scalar equation of the plane yields

$$
9 z+31=0 \Rightarrow z=-\dfrac{31}{9}
$$

### Question 03—Version 1

In what way(s) is it possible for a line orthogonal to the $z$-axis and a plane orthogonal to the $y$-axis to intersect? Select **all** that are possible.

<!-- -->

a.  no points
b.  one point
c.  an infinite number of points

#### Answer—Version 1

The answers are all a) no points, b) one point, and c) an infinite number of points.

#### Feedback—Version 1

Since the line and the plane are not necessarily orthogonal or parallel, they may intersect at no points, at exactly one point, or at an infinite number of points.

### Question 03—Version 2

In what way(s) is it possible for a line parallel to the $yz$-plane and a plane orthogonal to the $x$-axis to intersect? Select **all** that are possible.

<!-- -->

a.  no points
b.  one point
c.  an infinite number of points

#### Answer—Version 2

The answers are a) no points and c) an infinite number of points.

#### Feedback—Version 2

Since the line and the plane are parallel, they may intersect at no points or at an infinite number of points.

### Question 03—Version 3

In what way(s) is it possible for a line parallel to the $y$-axis and a plane orthogonal to the $y$-axis to intersect? Select **all** that are possible.

<!-- -->

a.  no points
b.  one point
c.  an infinite number of points

#### Answer—Version 3

The answer is b) one point.

#### Feedback—Version 3

Since the line and the plane are orthogonal, they intersect at exactly one point.

## Exercises

1.  Without solving, determine if the given line intersects the given plane at a single point or not:

    <!-- -->

    a.  $\begin{aligned} 0 &= 3x - y + 4z - 8 \\ \vec{r} &= (3, 0, 5) + t(7, -11, 18) \end{aligned}$
    b.  $\begin{aligned} \vec{r_p} &= (0, 0, 1) + t(1, 1, -1) + u(13, 3, 2) \\ \vec{r_l} &= (5, -1, 4) + t(1, -2, 3) \end{aligned}$
    c.  $\begin{aligned} 0 &= 6x - 2y + 2z + 6 \\ \vec{r} &= (4, 12, -19) + t(2, -3, -9) \end{aligned}$

2.  For each part of Question 1, find the intersection of the line with the plane.

3.  Find the intersection of the line and the plane.

    <!-- -->

    a.  $\vec{r} = (1, -6, -5) + t(2, 3, 2)$ and $4x - 2y + z - 19 = 0$
    b.  $\dfrac{x + 4}{3} = z, y = 0$ and $x - 2y - 3z + 4 = 0$
    c.  $\begin{cases} x = 2t \\ y = 1 - t \\ z = -4 + t \end{cases}$ and $\begin{cases} x = 2 + 2m + 2n \\ y = 3 - m \\ z = -5 + m - n \end{cases}$

4.  Find the distance of the point $(1, 0, 2)$ to the plane $x - 2y + 3z - 60 = 0$.

5.  Find the point on the line $\vec{r} = (6, 7, -8) + t(-2, 4, 1)$ that is also

    <!-- -->

    a.  on the $xy$ plane.
    b.  on the $yz$ plane.

6.  Find the distance between the two planes:

    <!-- -->

    a.  $\begin{aligned} x - 2y + 3z + 6 &= 0 \\ x - 2y + 3z - 24 &= 0 \end{aligned}$
    b.  $\begin{aligned} 2x + y - z + 2 &= 0 \\ 2x + y - z + 36 &= 0 \end{aligned}$

7.  Which of the following lines lie in the plane $3x - y - 3z - 12 = 0$?

    <!-- -->

    a.  $\vec{r} = (2, -9, 1) + t(1, 0, 1)$
    b.  $\vec{r} = (4, 0, 0) + t(2, 3, -1)$
    c.  $\vec{r} = (1, 5, -2) + t(3, 2, 1)$

8.  Find the distance between the line and the plane:

    <!-- -->

    a.  $\begin{aligned} &x - 4 = y - 5 = z + 1 \\ &x - 3y + 2z - 24 = 0 \end{aligned}$
    b.  $\begin{aligned} \vec{r} &= (2, 3, -1) + t(3, 1, 11) \\ 0 &= 2x + 5y - z + 4 \end{aligned}$

9.  Find the point on the plane $x - 2y + z - 8 = 0$ that is closest to $(10, 12, 4)$ (Hint: it is on a line that passes through the given point, perpendicular to the plane.)

10. Find the value(s) of $a$ and $b$ such that the given line and plane$\qquad\qquad\quad \begin{aligned} 0 &= 4x - 2y - z + 12 \\ \vec{r} &= (3, 4, a) + t(7, b, 6) \end{aligned}$

    <!-- -->

    a.  Intersect at every point on the line.
    b.  Intersect at a single point.
    c.  Do not intersect.

??? success "Answers"

    1.  <!-- -->

        a.  Single point
        b.  Single point
        c.  Not a single point

    2.  <!-- -->

        a.  $\left( \dfrac{165}{104}, \dfrac{231}{104}, \dfrac{71}{52} \right)$
        b.  $(3, 3, -2)$
        c.  No intersections.

    3.  <!-- -->

        a.  $(5, 0, -1)$
        b.  $\vec{r} = (-4, 0, 0) + t(3, 0, 1)$
        c.  No intersection

    4.  $\dfrac{53}{\sqrt{14}} \approx 14.16$

    5.  <!-- -->

        a.  $(-10, 39, 0)$
        b.  $(0, 19, -5)$

    6.  <!-- -->

        a.  $\dfrac{30}{\sqrt{14}}$
        b.  $\dfrac{34}{\sqrt{6}}$

    7.  <!-- -->

        a.  Lies in plane
        b.  Not in plane
        c.  Not in plane

    8.  <!-- -->

        a.  $\dfrac{37}{\sqrt{14}}$
        b.  $\dfrac{24}{\sqrt{30}}$

    9.  $(13, 6, 7)$

    10. <!-- -->

        a.  $a = 16,\ b = 11$
        b.  $a \in \mathbb{R},\ b \neq 11$
        c.  $a \neq 16,\ b = 11$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  The parametric equations of the line are $\begin{cases} x = 3 + 7t \\ y = -11t \\ z = 5 + 18t \end{cases}$. Substituting these into the scalar equation of the plane,

            $$
            \begin{align*} 3(3 + 7t) - (-11t) + 4(5 + 18t) - 8 &= 0 \\ 9 + 21t + 11t + 20 + 72t - 8 &= 0 \\ t &= -\frac{21}{104} \end{align*}
            $$

            Substituting this value of $t$ into the parametric equations of the line,

            $$
            \begin{align*} x &= 3 + 7 \left( -\frac{21}{104} \right) \\ &= \frac{165}{104} \\ y &= -11\left( -\frac{21}{104} \right) \\ &= \frac{231}{104} \\ z &= 5 + 18 \left( -\frac{21}{104} \right) \\ &= \frac{71}{52} \end{align*}
            $$

            Thus, the intersection point is given by $\left( \dfrac{165}{104}, \dfrac{231}{104}, \dfrac{71}{52} \right)$.

        b.  The parametric equations of the line are $\begin{cases} x = 5 + t \\ y = -1 - 2t \\ z = 4 + 3t \end{cases}$. A normal vector to the plane is $(1, 1, -1) \times (13, 3, 2) = (5, -15, -10)$ or equivalently, $(1, -3, -2)$. The scalar equation of the plane is of the form $x - 3y - 2z + D = 0$. Since $(0, 0, 1)$ lies on the plane, $0 - 3(0) - 2(1) + D = 0$ and $D = 2$, so the the scalar equation is $x - 3y - 2z + 2 = 0$.

            Substituting the parametric equations of the line into the scalar equation of the plane,

            $$
            \begin{align*} (5 + t) - 3(-1 - 2t) - 2(4 + 3t) + 2 &= 0 \\ 5 + t + 3 + 6t - 8 - 6t + 2 &= 0 \\ 2 + t &= 0 \\ t &= -2 \end{align*}
            $$

            Substituting this value of $t$ into the parametric equations of the line,

            $$
            \begin{align*} x &= 5 + \left( -2 \right)= 3 \\y &= -1 - 2\left( -2 \right) = 3 \\ z &= 4 + 3(-2)= -2 \end{align*}
            $$

            Thus, the intersection point is given by $\left( 3, 3, -2 \right)$.

        c.  Observe that $(4, 12, -19)$ is a point on the line that does not satisfy the equation of the plane:

            $$
            6(4) - 2(12) + 2(-19) + 6 \neq 0
            $$

            However, the normal vector of the plane, $(6, -2, 2)$, is perpendicular to the direction vector of the line:

            $$
            6(2) - 2(-3) + 2(-9) = 0
            $$

            Therefore, the line must be parallel, but not on, the plane; there is no intersection.

    3.  There is no solution provided for this question.

    4.  Using the distance formula, $d = \dfrac{\left\lvert Ax_1 + By_1 + Cz_1 + D \right\rvert}{\sqrt{A^2 + B^2 + C^2}}$ for a point $(x_1, y_1, z_1)$ to the plane $Ax + By + Cz + D = 0$, the distance is

        $$
        \begin{align*} d &= \frac{\left\lvert (1) - 2(0) + 3(2) - 60 \right\rvert}{\sqrt{1^2 + (-2)^2 + 3^2}} \\ &= \frac{\left\lvert -53 \right\rvert}{\sqrt{14}} \\ &= \frac{53}{\sqrt{14}} \\ &\approx 14.16 \end{align*}
        $$

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  Note that $P~(0, 0, -2)$ is a point on $x - 2y + 3z + 6 = 0$, and $Q~(0, 0, 8)$ is a point on $x - 2y + 3z - 24 = 0$. Then, $\overrightarrow{PQ} = (0, 0, 10)$ and the distance between the planes is given by

            $$
            \begin{align*} d &= \left\lvert \text{proj}\left( \overrightarrow{PQ}~\text{onto}~\vec{n} \right) \right\rvert \\ &= \dfrac{\left\lvert \overrightarrow{PQ} \cdot \vec{n} \right\rvert}{\left\lvert \vec{n} \right\rvert} \\ &= \dfrac{\left\rvert (0, 0, 10) \cdot (1, -2, 3) \right\rvert}{\sqrt{1^2 + (-2)^2 + 3^2}} \\ &= \dfrac{30}{\sqrt{14}} \\ &\approx 8.02 \end{align*}
            $$

        b.  Note that $P~(0, 0, 2)$ is a point on $2x + y - z + 2 = 0$, and $Q~(0, 0, 36)$ is a point on $2x + y - z + 2 = 0$. Then, $\overrightarrow{PQ} = (0, 0, 34)$ and the distance between the planes is given by

            $$
            \begin{align*} d &= \left\lvert \text{proj}\left( \overrightarrow{PQ}~\text{onto}~\vec{n} \right) \right\rvert \\ &= \dfrac{\left\lvert \overrightarrow{PQ} \cdot \vec{n} \right\rvert}{\left\lvert \vec{n} \right\rvert} \\ &= \dfrac{\left\rvert (0, 0, 34) \cdot (2, 1, -1) \right\rvert}{\sqrt{2^2 + 1^2 + (-1)^2}} \\ &= \dfrac{34}{\sqrt{6}} \\ &\approx 13.88 \end{align*}
            $$

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  AA direction vector for the line is $(1, 1, 1)$, which is perpendicular to the normal vector of the plane, $(1, -3, 2)$, so the line is parallel to the plane. By inspection, $P~(4, 5, -1)$ is a point on the line, and $Q~(0, 0, 12)$ is a point on the plane. Then $\overrightarrow{PQ} = (-4, -5, 13)$ and the distance between the planes is given by

            $$
            \begin{align*} d &= \left\lvert \text{proj}\left( \overrightarrow{PQ}~\text{onto}~\vec{n} \right) \right\rvert \\ &= \dfrac{\left\lvert \overrightarrow{PQ} \cdot \vec{n} \right\rvert}{\left\lvert \vec{n} \right\rvert} \\ &= \dfrac{\left\rvert (-4, -5, 13) \cdot (1, -3, 2) \right\rvert}{\sqrt{1^2 + (-3)^2 + 2^2}} \\ &= \dfrac{37}{\sqrt{14}} \\ &\approx 9.89 \end{align*}
            $$

        b.  A direction vector for the line is $(3, 1, 11)$, which is perpendicular to the normal vector of the plane, $(2, 5, -1)$, so the line is parallel to the plane. Note that $P~(2, 3, -1)$ is a point on the line, and $Q~(0, 0, 4)$ is a point on the plane. Then, $\overrightarrow{PQ} = (-2, -3, 5)$ and the distance between the planes is given by

            $$
            \begin{align*} d &= \left\lvert \text{proj}\left( \overrightarrow{PQ}~\text{onto}~\vec{n} \right) \right\rvert \\ &= \dfrac{\left\lvert \overrightarrow{PQ} \cdot \vec{n} \right\rvert}{\left\lvert \vec{n} \right\rvert} \\ &= \dfrac{\left\rvert (-2, -3, 5) \cdot (2, 5, -1) \right\rvert}{\sqrt{2^2 + 5^2 + (-1)^2}} \\ &= \dfrac{24}{\sqrt{30}} \\ &\approx 4.38 \end{align*}
            $$

    9.  There is no solution provided for this question.

    10. <!-- -->

        a.  For the line to intersect the plane at every point, it must lie in the plane. That is, its direction vector must be perpendicular to the normal vector of the plane, and any point on the line must satisfy the equation of the plane.

            Since $(3, 4, a)$ is a point on the line, we need $4(3) - 2(4) - a + 12 = 0$. Solving, $a = 16$.

            The direction vector of the line is $(7, b, 6)$, which we need to be perpendicular to the normal vector $(4, -2, -1)$ of the plane. Then,

            $$
            \begin{align*} (7, b, 6) \cdot (4, -2, -1) &= 0 \\ 28 - 2b - 6 &= 0 \\ b &= 11 \end{align*}
            $$

            Therefore, if $a = 16, b = 11$, the line will intersect the plane at every single point on the line.

        b.  As long as the direction vector of the line is perpendicular to the normal vector of the plane, the line will intersect the plane in exactly one point. From the solution in part (a), we see that this occurs if $b \neq 11$. Therefore, if $a \in \mathbb{R}, b \neq 11$, the line will intersect the plane at exactly one point.

        c.  If $a \neq 16$, then $(3, 4, a)$, a point on the line, does not lie on the plane. If the direction vector of the line is then perpendicular to the normal of the plane, the line will not intersect the plane. This occurs when $b = 11$. Therefore, if $a \neq 16, b = 11$, the line and the plane will not intersect.
