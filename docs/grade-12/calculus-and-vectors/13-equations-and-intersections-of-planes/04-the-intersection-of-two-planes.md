---
title: "The Intersection of Two Planes"
source: "https://courseware.cemc.uwaterloo.ca/11/31/assignments/180"
course: "Calculus and Vectors"
---

# The Intersection of Two Planes

## Lesson Part 1

### Recall

Recall that, given a line and a plane in $\mathbb{R}^3$, there are three possibilities for the intersection of the line with the plane.

<!-- -->

-   The line is parallel to the plane (orthogonal to a normal vector of the plane). The line and the plane do not intersect. There are no solutions.
-   The line and the plane intersect at a single point. There is exactly one solution.
-   The line lies in the plane, so every point on the line intersects the plane. There are an infinite number of solutions.

Similarly, there are also three possibilities for the intersection of two planes:

The two planes could be parallel and distinct from one another. In which case, the normal vectors of the planes would be scalar multiples of each other, but the equations of the planes in scalar form would not be multiples of each other. In this case, there are no points that satisfy the equations of both planes - there are no intersections.

The second possibility is that the two planes are coincident. That is, they are identical; they are the exact same plane. In this case, the normal vectors are again scalar multiples of each other, since the planes are parallel. And in addition, the equations of the two planes in scalar form would also be multiples of one another. Any point on either plane satisfies the equation of the other plane. The intersection, in this case, is the entire plane.

The third and final possibility is that the two planes intersect in a line. The normal vectors of the planes would not be scalar multiples of each other. If we solve the system of two equations (the equations being the given equations of the two planes, which are in three variables), then we will get the equation of the line of intersection of the two planes.

![](../../../assets/cemc/calculus-and-vectors/9e943064-planes_3.png)

## Lesson Part 2

### Examples

#### Example 1

Determine the intersection of the two planes:

$$
\begin{align*} \pi_1: ~&~ 3x - 2y + 4z - 17 = 0 \\ \pi_2: ~&~ (x, y, z) = (5, -1, 0) + t(2, 1, -1) + s(-10, -3, 6), ~ s,~t \in \mathbb{R} \end{align*}
$$

??? success "Solution"

    So the question is, what do we do first? I suppose if we had a process, we could just jump right in and try and find the points of intersection between these two planes. But I always prefer to try and determine which of the three cases that we just discussed we're dealing with. So each of the three cases that we discussed were dependent on the normal vectors of the planes. So, that's how we begin.

    If the normal vectors of the two planes (or if a normal vector for each of the two planes) are parallel to one another, then we know that we're dealing with the first case (the planes are parallel and distinct), or the second case (the two planes are coincident). And we know the third case is not possible, that is, these two planes would not intersect in a line.

    So let's have a look at the normal vectors for these two planes. A normal vector of $\pi_1$ is $\vec{n_1} = (3, -2, 4)$. That's easy enough to find - we can pull that right off of the equation of the plane, since it's given in scalar form.

    We have to do a little bit more work for $\pi_2$. The two direction vectors from the equation are $\vec{d_2} = (2, 1, -1)$ and $\vec{e_2} = (-10, -3, 6)$. To find the normal vector to the plane, we take the cross-product of these two direction vectors in the plane, and we get

    $$
    \begin{align*} \vec{n_2} &= \vec{d_2} \times \vec{e_2} \\ &= (3, -2, 4) \end{align*}
    $$

    Since the two normal vectors are scalar multiples of each other (in fact, they are equal), the planes are parallel. So now we know that we're not dealing with case three; these two planes will definitely not intersect in a line. Either these two planes are parallel and distinct, in which case there are no intersection points, or it's case two, where we have these two planes being identical (they are coincident). So all that remains is to check whether or not any given point that lies on one of the two planes lies on the other. Well, there's a point just sitting there in the equation for $\pi_2$, so we can quickly grab it, $P_2\,(5, -1, 0)$

    The point $P_2\,(5, -1, 0)$ lies on $\pi_2$. We want to know, does this point also lie on $\pi_1$? To determine if the planes are coincident or if they are parallel and distinct, we substitute $P_2\,(5, -1, 0)$ into the equation for $\pi_1 : 3x - 2y + 4z - 17 = 0$.

    Doing this, we get

    $$
    \begin{align*} 3x - 2y + 4z - 17 &= 3(5) - 2(-1) + 4(0) - 17 \\ &= 17 - 17 \\ &=0 \end{align*}
    $$

    Thus, $P_2$ satisfies the equation of $\pi_1$ (and $\pi_2$) and thus lies on both $\pi_1$ and $\pi_2$.

    We have shown that the two planes are parallel and have a point in common, so the planes are in fact coincident (identical). The solution is the set of all points in either plane.

##### Note:

If $P_2\,(5,-1,0)$ did not lie on $\pi_1$, the planes would have been parallel and distinct. In this case, there would be no intersection between the two planes.

**Alternative Method**

We begin by rewriting the equation of $\pi_2$ in parametric form.

$$
\pi_2: (x, y, z) = (5, -1, 0) + t(2, 1, -1) + s(-10, -3, 6)
$$

in parametric form is

$$
x = 5 + 2t - 10s, ~ y = -1 + t - 3s, ~ z = -t + 6s
$$

We want to know: does any point on this plane, $\pi_2$, satisfy the equation of $\pi_1$, the first plane?

Substituting $(x,y,z)$ (that is, $\pi_2$ in its parametric form) into $\pi_1: 3x - 2y + 4z - 17 = 0$, we get

$$
\begin{align*} 3(5 + 2t - 10s) - 2(-1 + t - 3s) + 4(-t + 6s) - 17 &= 0 \\ 15 + 6t - 30s + 2 - 2t + 6s - 4t + 24s - 17 & = 0 \\ 6t-6t-30s+30s+17-17 &=0 \\ \therefore 0 &=0 \end{align*}
$$

This final equation is true for all values of the parameters $t$ and $s$ (it's independent of the values for $s$ and $t$). Thus, every point $(x,y,z)$ on $\pi_2$ satisfies the equation of $\pi_1$, so the planes are coincident.

In the method just used, how would the result of simplifying the equation in $s$ and $t$ differ if the two planes were parallel and distinct? That is, if they had no points of intersection? How would the equation that we had in the variables $s$ and $t$ have ended up? It wouldn't have been $0=0$. But how would it have ended up in this particular case?

The follow-up question, obviously, is, what if the two planes intersected in a line? How would the simplification of that equation in $s$ and $t$ have ended up?

Those are two good questions to think about here. And perhaps later on in some student exercises, you will have the opportunity to investigate both of these two cases. But for now, let's move on to a second example.

### Check Your Understanding A

#### Question

Determine which of the following pairs of planes written in scalar form are parallel.

<!-- -->

a.  $-5+3 y+z=0$ and $-6 y-2 z=-1$
b.  $3 x-3 y+z=-6$ and $9 x-9 y-8 z=-3$
c.  $-5 x=1$ and $-7 y=3$
d.  $-x-3 y-7 z=2$ and $-x-3 y-7 z=8$
e.  $8 x-8 y-7 z=-1$ and $3 x+6 y-2 z=-1$
f.  None of the above

Select **all** that apply.

??? success "Answer"

    a\) $-5+3 y+z=0$ and $-6 y-2 z=-1$

    d\) $-x-3 y-7 z=2$ and $-x-3 y-7 z=8$

    **Feedback**

    Planes will be parallel if their normal vectors are scalar multiples of each other.

    Observe that the normal vector of $-x-3 y-7 z=2$ is $\overrightarrow{n_1}=(-1,-3,-7)$, and the normal vector of $-x-3 y-7 z=8$ is $\overrightarrow{n_2}=(-1,-3,-7)$. The normal vectors are the same and therefore $-x-3 y-7 z=2$ and $-x-3 y-7 z=8$ are parallel.

    Observe that the normal vector of $-5+3 y+z=0$ is $\overrightarrow{n_1}=(0,3,1)$, and the normal vector of $-6 y-2 z=-1$ is $\overrightarrow{n_2}=(-0,-6,-2)=-2(0,3,1)$. The normal vectors are scalar multiples of each other and therefore $-5+3 y+z=0$ and $-6 y-2 z=-1$ are parallel.

    The other pairs of planes are not parallel:

    <!-- -->

    -   $3 x-3 y+z=-6$ and $9 x-9 y-8 z=-3$
    -   $-5 x=1$ and $-7 y=3$
    -   $8 x-8 y-7 z=-1$ and $3 x+6 y-2 z=-1$

## Lesson Part 3

### Examples

#### Example 2

Find the intersection of the two planes:

$$
\begin{align*} \pi_1: ~&~ x - y - z - 12 = 0 \\ \pi_2 :~&~ 3x - 2y - 4z - 8 = 0 \end{align*}
$$

??? success "Solution"

    This time both equations are given in their scalar forms. And again, I ask the question, how do we begin? Well, I think it always makes sense to determine which of the three cases we might be dealing with here.

    Normal vectors for the planes are $\vec{n_1}=(1, -1, -1)$ and $\vec{n_2}=(3, -2, -4)$ for $\pi_1$ and $\pi_2$, respectively. By inspection, the normal vectors are not scalar multiples of each other, so the two planes are not parallel and must intersect in a line.

    Together, the equations of the two planes give a linear system of two equations in three variables. To determine the equation of the line of intersection of these two planes, we solve this system of equations.

    $$
    \begin{align*} \pi_1: ~&~ x - y - z - 12 = 0 \\ \pi_2 :~&~ 3x - 2y - 4z - 8 = 0 \end{align*}
    $$

    I choose to eliminate one of the three variables (your choice). I've chosen variable $x$ here. So if I scale the equation for $\pi_1$ by $-3$, I get the equation shown

    $$
    -3\pi_1: -3x+3y+3z+36 =0
    $$

    And if I then add it to the equation for $\pi_2$, then I'll be able to eliminate the variable $x$.

    $$
    \begin{align*} -3\pi_1: -3x+3y+3z+36 &=0 \\ + ~~\pi_2: 3x-2y-4z-8 &=0 \\ y-z+28 &=0 \end{align*}
    $$

    So I get a single equation, but it's in two variables. Rearranging this equation, we get $y = z - 28$. Since the solution to $y=z-28$ (the solution to the original system of equations) *depends* on $z$, and $z$ has no constraints, we choose $z$ to be the parameter $t, ~ t\in \mathbb{R}$ in the equation of our line of intersection. That is,

    $$
    y = t - 28,~z=t
    $$

    We substitute these values into the equation of $\pi_1$ or $\pi_2$ (your choice) and then we solve for $x$ in terms of $t$. Substituting for $y$ and $z$ in the equation for $\pi_1$, we get

    $$
    \begin{align*} x - y - z - 12&= 0 \\ x - (t - 28) - (t) - 12&= 0 \\ \therefore x &= 2t - 16 \end{align*}
    $$

    The intersection of the two planes is the line $x = 2t - 16, ~ y = t - 28, ~ z = t, ~ t \in \mathbb{R}$.

    This system of equations was *dependent* on one of the variables; we chose $z$ in our solution. (If we go back a couple of steps, we could have quite easily taken the equation $y-z+28=0$ and solved that equation for $z$ instead of $y$ and made $y=t$.) Any system of equations in which some variables are each dependent on one or more of the other remaining variables is called a dependent system. Conversely, the system is called independent.

## Lesson Part 4

### Examples

#### Example 3

Find the intersection of the two planes:

$$
\begin{align*} \pi_1:~&~ 3x - 4z + 6= 0 \\ \pi_2:~&~ x + y + 5z - 5 = 0 \end{align*}
$$

??? success "Solution"

    Again, both planes are given in scalar form. We know how to begin: we're going to look at the normal vectors and we're going to determine whether we have a line of intersection, or whether we have the situation where the planes are coincident, or whether the planes are parallel and distinct. The normal vectors for the planes are $\vec{n_1}=(3, 0, -4)$ and $\vec{n_2}=(1, 1, 5)$ for $\pi_1$ and $\pi_2$, respectively.

    By inspection, the normal vectors are not scalar multiples of each other, so the two planes are not parallel and must intersect in a line.

    Since the equation of $\pi_1$ has only two variables, we can rearrange the equation to get $3x=4z-6$ or $x=\frac{4}{3}z-2$.

    Letting $z=3t, ~ t\in \mathbb{R}$, we get $x=\frac43(3t)-2$ and so $x=4t-2$.

    So what's happened here? Just before we go on, what's happened? What's different between this and the last example? Well, first of all we didn't have to eliminate a variable. We looked at the equations of the two planes and in the equation of the first plane, we already had a variable eliminated (that was $y$). So we quickly just went to solving this equation for one of the variables, $x$. Then we let our parameter be $z=3t$. Why $3t$? Well, we could have chosen $t$ as we did in the last example; but I chose $3t$ here so that I didn't have the fractions to work with - I had $x=\frac{4}{3}z$, so if I let $z$ be $3t$, then I can clear the fractions.

    Substituting $x=4t-2$ and $z=3t$ into the equation for $\pi_2$, we get

    $$
    (4t-2)+y+5(3t)-5=0
    $$

    or

    $$
    y=-19t+7
    $$

    Now I have the equation for my line given in parametric form. The intersection of the two planes is the line $x = 4t-2, ~ y = -19t+7, ~ z = 3t, ~ t \in \mathbb{R}$.

### Check Your Understanding B

#### Question

Determine which of the following pairs of planes written in scalar form intersect in a straight line.

<!-- -->

a.  $-3 x=2$ and $4+8 z=0$
b.  $-3 x+3 y-3 z=-4$ and $-6 x+6 y-6 z=0$
c.  $-9 x-4 y+5 z=1$ and $2 x+6 y-8 z+1=0$
d.  $3 x+3 y-z-8=0$ and $7 x-9 y+3 z-4=0$
e.  $8 x+2 y-8 z+4=0$ and $8 x+2 y-8 z=0$
f.  None of the above

Select **all** that apply.

??? success "Answer"

    a\) $-3 x=2$ and $4+8 z=0$

    c\) $-9 x-4 y+5 z=1$ and $2 x+6 y-8 z+1=0$

    d\) $3 x+3 y-z-8=0$ and $7 x-9 y+3 z-4=0$

    **Feedback**

    Planes will intersect in a straight line if they are not parallel (that is, their normal vectors are not scalar multiples of each other).

    Observe that the normal vector of $3 x+3 y-z-8=0$ is $\overrightarrow{n_1}=(3,3,-1)$, and the normal vector of $7 x-9 y+3 z-4=0$ is $\overrightarrow{n_2}=(7,-9,3)$. The normal vectors are not scalar multiples and therefore $3 x+3 y-z-8=0$ and $7 x-9 y+3 z-4=0$ are not parallel and will intersect in a straight line.

    Observe that the normal vector of $8 x+2 y-8 z+4=0$ is $\overrightarrow{n_1}=(8,2,-8)$, and the normal vector of $8 x+2 y-8 z=0$ is $\overrightarrow{n_2}=(8,2,-8)$. The normal vectors are the same and therefore $8 x+2 y-8 z+4=0$ and $8 x+2 y-8 z=0$ are parallel and will not intersect in a straight line.

    The other pairs of planes that are not parallel and will intersect in a straight line are:

    <!-- -->

    -   $-3 x=2$ and $4+8 z=0$
    -   $-9 x-4 y+5 z=1$ and $2 x+6 y-8 z+1=0$

## Lesson Part 5

### Examples

#### Example 4

Find the intersection of the two planes:

$$
\begin{align*} \pi_1:~&~ 3x - 4z + 6= 0 \\ \pi_2:~&~ x + y + 5z - 5 = 0 \end{align*}
$$

Use a different method from that used in example 3.

??? success "Solution"

    We would begin the same way: we check the two normal vectors. The normal vectors for the planes are $\vec{n_1}=(3, 0, -4)$ and $\vec{n_2}=(1, 1, 5)$ for $\pi_1$ and $\pi_2$, respectively. By inspection, the normal vectors are not scalar multiples of each other, so the two planes are not parallel and must intersect in a line.

    ![](../../../assets/cemc/calculus-and-vectors/e20cd167-ex4_3.png)

    Since the line of intersection, $l$, lies on $\pi_1$, it is orthogonal to the normal vector $\vec{n_1}=(3, 0, -4)$ of this plane.

    ![](../../../assets/cemc/calculus-and-vectors/77ac62e1-ex4_7.png)

    Similarly, since $l$ lies on $\pi_2$, it is orthogonal to the normal vector $\vec{n_2}=(1,1,5)$ of this plane.

    ![](../../../assets/cemc/calculus-and-vectors/82abf87d-ex4_11.png)

    Next we take the cross-product of these two normal vectors, $\vec{n_1}$ and $\vec{n_2}$ and we'll call this new vector $\vec{d}$. Let

    $$
    \begin{align*} \vec{d}&=\vec{n_1}\times\vec{n_2} \\ &=(4,-19,3) \end{align*}
    $$

    This vector, $\vec{d}$, is orthogonal to both normal vectors (since it's a cross-product of the two normals) and is therefore parallel to the line of intersection, $l$. So, $\vec{d}$ is a direction vector for the line of intersection.

    This vector, $\vec{d}$, is orthogonal to both normal vectors (since it's a cross-product of the two normals) and is therefore parallel to the line of intersection, $l$.

    ![](../../../assets/cemc/calculus-and-vectors/2cf6e99e-ex4_13.png)

    So, $\vec{d}$ is a direction vector for the line of intersection.

    ![](../../../assets/cemc/calculus-and-vectors/b7cda477-ex4_14.png)

    Well, that wasn't too bad. Now we have a direction vector for this line of intersection. All we need now is what? A point! We just need a point on the line and we'll have the equation of the line.

    So generally speaking, this might be a little bit more challenging to do than in our particular example here. This is not an issue in the example that we're given because we're missing the variable $y$ in the equation of the first plane. So if I take that equation for the first plane and I set $z=0$ and I solve the system of equations

    $$
    3x+6=0, ~ x+y-5=0
    $$

    I get

    $$
    x=-2, ~ y=7
    $$

    So, the point $(-2,7,0)$ lies on both planes and therefore it lies on the line of intersection. Thus, the intersection of the two planes is the line having direction $\vec{d}=(4,-19,3)$ and passing through the point $(-2,7,0)$; that is,

    $$
    x = 4t-2, ~ y = -19t+7, ~ z = 3t,~ t \in \mathbb{R}
    $$

    as we previously found in example 3.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 2: Check Your Understanding A | Question 01 |
| Lesson Part 4: Check Your Understanding B | Question 02 |

## Review

### Question 01

Determine which of the following pairs of planes written in scalar form are parallel.

<!-- -->

a.  $-5+3 y+z=0$ and $-6 y-2 z=-1$
b.  $3 x-3 y+z=-6$ and $9 x-9 y-8 z=-3$
c.  $-5 x=1$ and $-7 y=3$
d.  $-x-3 y-7 z=2$ and $-x-3 y-7 z=8$
e.  $8 x-8 y-7 z=-1$ and $3 x+6 y-2 z=-1$
f.  None of the above

Select **all** that apply.

??? success "Answer"

    a\) $-5+3 y+z=0$ and $-6 y-2 z=-1$

    d\) $-x-3 y-7 z=2$ and $-x-3 y-7 z=8$

    **Feedback**

    Planes will be parallel if their normal vectors are scalar multiples of each other.

    Observe that the normal vector of $-x-3 y-7 z=2$ is $\overrightarrow{n_1}=(-1,-3,-7)$, and the normal vector of $-x-3 y-7 z=8$ is $\overrightarrow{n_2}=(-1,-3,-7)$. The normal vectors are the same and therefore $-x-3 y-7 z=2$ and $-x-3 y-7 z=8$ are parallel.

    Observe that the normal vector of $-5+3 y+z=0$ is $\overrightarrow{n_1}=(0,3,1)$, and the normal vector of $-6 y-2 z=-1$ is $\overrightarrow{n_2}=(-0,-6,-2)=-2(0,3,1)$. The normal vectors are scalar multiples of each other and therefore $-5+3 y+z=0$ and $-6 y-2 z=-1$ are parallel.

    The other pairs of planes are not parallel:

    <!-- -->

    -   $3 x-3 y+z=-6$ and $9 x-9 y-8 z=-3$
    -   $-5 x=1$ and $-7 y=3$
    -   $8 x-8 y-7 z=-1$ and $3 x+6 y-2 z=-1$

### Question 02

Determine which of the following pairs of planes written in scalar form intersect in a straight line.

<!-- -->

a.  $-3 x=2$ and $4+8 z=0$
b.  $-3 x+3 y-3 z=-4$ and $-6 x+6 y-6 z=0$
c.  $-9 x-4 y+5 z=1$ and $2 x+6 y-8 z+1=0$
d.  $3 x+3 y-z-8=0$ and $7 x-9 y+3 z-4=0$
e.  $8 x+2 y-8 z+4=0$ and $8 x+2 y-8 z=0$
f.  None of the above

Select **all** that apply.

??? success "Answer"

    a\) $-3 x=2$ and $4+8 z=0$

    c\) $-9 x-4 y+5 z=1$ and $2 x+6 y-8 z+1=0$

    d\) $3 x+3 y-z-8=0$ and $7 x-9 y+3 z-4=0$

    **Feedback**

    Planes will intersect in a straight line if they are not parallel (that is, their normal vectors are not scalar multiples of each other).

    Observe that the normal vector of $3 x+3 y-z-8=0$ is $\overrightarrow{n_1}=(3,3,-1)$, and the normal vector of $7 x-9 y+3 z-4=0$ is $\overrightarrow{n_2}=(7,-9,3)$. The normal vectors are not scalar multiples and therefore $3 x+3 y-z-8=0$ and $7 x-9 y+3 z-4=0$ are not parallel and will intersect in a straight line.

    Observe that the normal vector of $8 x+2 y-8 z+4=0$ is $\overrightarrow{n_1}=(8,2,-8)$, and the normal vector of $8 x+2 y-8 z=0$ is $\overrightarrow{n_2}=(8,2,-8)$. The normal vectors are the same and therefore $8 x+2 y-8 z+4=0$ and $8 x+2 y-8 z=0$ are parallel and will not intersect in a straight line.

    The other pairs of planes that are not parallel and will intersect in a straight line are:

    <!-- -->

    -   $-3 x=2$ and $4+8 z=0$
    -   $-9 x-4 y+5 z=1$ and $2 x+6 y-8 z+1=0$

### Question 03—Version 1

<!-- -->

a.  Select **all** statements that are true for the scalar equation of the plane $-(2 x)=4$.

    <!-- -->

    i.  The plane is parallel to the $y z$-plane.
    ii. The plane is orthogonal to the $y$-axis.
    iii. The normal of the plane is parallel to the $y z$-plane.
    iv. The normal of the plane is parallel to the $x z$-plane.

b.  Select **all** statements that are true for the scalar equation of the plane $(-(2 x))+2 y=9$.

    <!-- -->

    i.  The normal of the plane is parallel to the $y$-axis.
    ii. The normal of the plane is parallel to the $x$-axis.
    iii. The normal of the plane is orthogonal to the $z$-axis.
    iv. The normal of the plane is parallel to the $z$-axis.

#### Answer—Version 1

<!-- -->

a.  i\) The plane is parallel to the $y z$-plane.

    iv\) The normal of the plane is parallel to the $x z$-plane.

b.  iii\) The normal of the plane is orthogonal to the $z$-axis.

#### Feedback—Version 1

<!-- -->

a.  A normal to the plane $-(2 x)=4$ is $\vec{n}=(-2,0,0)$. Since the normal is parallel to the $x$-axis, then the plane is orthogonal to the $x$-axis and thus the plane is parallel to the $y z$-plane.

    The true statements are shown below.

    i\) The plane is parallel to the $y z$-plane.

    iv\) The normal of the plane is parallel to the $x z$-plane.

b.  A normal to the plane $(-(2 x))+2 y=9, \vec{n}=(-2,2,0)$, has component 0 in the $z$ direction. Therefore, the normal lies in the $x y$-plane and thus is orthogonal to the $z$-axis. Since the normal is orthogonal to the $z$-axis, the plane is parallel to the $z$-axis.

    The true statement is shown belown.

    iii\) The normal of the plane is orthogonal to the $z$-axis.

### Question 03—Version 2

<!-- -->

a.  Select **all** statements that are true for the scalar equation of the plane $-(2 y)=0$.

    <!-- -->

    i.  The normal of the plane is orthogonal to the $y z$-plane.
    ii. The plane is parallel to the $x$-axis.
    iii. The normal of the plane is orthogonal to the $x y$-plane.
    iv. The plane is orthogonal to the $x y$-plane.

b.  Select **all** statements that are true for the scalar equation of the plane $2 y+z=5$.

    <!-- -->

    i.  The plane is orthogonal to the $y z$-plane.
    ii. The plane is orthogonal to the $y$-axis.
    iii. The normal of the plane is orthogonal to the $x z$-plane.
    iv. The plane is orthogonal to the $x y$-plane.

#### Answer—Version 2

<!-- -->

a.  ii\) The plane is parallel to the $x$-axis.

    iv\) The plane is orthogonal to the $x y$-plane.

b.  i\) The plane is orthogonal to the $y z$-plane.

#### Feedback—Version 2

<!-- -->

a.  A normal to the plane $-(2 y)=0$ is $\vec{n}=(0,-2,0)$. Since the normal is parallel to the $y$-axis, then the plane is orthogonal to the $y$-axis and thus the plane is parallel to the $x z$-plane.

    The true statements are shown below.

    ii\) The plane is parallel to the $x$-axis.

    iv\) The plane is orthogonal to the $x y$-plane.

b.  A normal to the plane $2 y+z=5, \vec{n}=(0,2,1)$, has component 0 in the $x$ direction. Therefore, the normal lies in the $y z$-plane and thus is orthogonal to the $x$-axis. Since the normal is orthogonal to the $x$-axis, the plane is parallel to the $x$-axis.

    The true statement is shown below.

    i\) The plane is orthogonal to the $y z$-plane.

### Question 03—Version 3

<!-- -->

a.  Select **all** statements that are true for the scalar equation of the plane $3 z=-4$.

    <!-- -->

    i.  The plane is parallel to the $x y$-plane.
    ii. The normal of the plane is parallel to the $x z$-plane.
    iii. The normal of the plane is parallel to the $x$-axis.
    iv. The normal of the plane is parallel to the $x y$-plane.

b.  Select **all** statements that are true for the scalar equation of the plane $(-(3 x))+5 z=0$.

    <!-- -->

    i.  The normal of the plane is parallel to the $z$-axis.
    ii. The normal of the plane is parallel to the $x$-axis.
    iii. The plane is parallel to the $x y$-plane.
    iv. The plane is parallel to the $y$-axis.

#### Answer—Version 3

<!-- -->

a.  i\) The plane is parallel to the $x y$-plane.

    ii\) The normal of the plane is parallel to the $x z$-plane.

b.  iv\) The plane is parallel to the $y$-axis.

#### Feedback—Version 3

<!-- -->

a.  A normal to the plane $3 z=-4$ is $\vec{n}=(0,0,3)$. Since the normal is parallel to the $z$-axis, then the plane is orthogonal to the $z$-axis and thus the plane is parallel to the $x y$-plane.

    The true statements are shown below.

    i\) The plane is parallel to the $x y$-plane.

    ii\) The normal of the plane is parallel to the $x z$-plane.

b.  A normal to the plane $(-(3 x))+5 z=0, \vec{n}=(-3,0,5)$, has component 0 in the $y$ direction. Therefore, the normal lies in the $x z$-plane and thus is orthogonal to the $y$-axis. Since the normal is orthogonal to the $y$-axis, the plane is parallel to the $y$-axis.

    The true statement is shown below.

    iv\) The plane is parallel to the $y$-axis.

## Exercises

1.  For each pair of planes, determine whether they intersect in a line, are coincident, or are parallel and distinct:

    <!-- -->

    a.  $\begin{aligned} 2x - y + 3z - 8 ~&= 0 \\ 6x - 3y + 9z + 3 ~&= 0 \end{aligned}$
    b.  $\begin{aligned} 4x + 3y + z - 8 ~&= 0 \\ 3x - y - 2z - 2 ~&= 0 \end{aligned}$
    c.  $\begin{aligned} 12x - 6y + 15z - 9 ~&= 0 \\ 20x - 10y + 25z - 15 ~&= 0 \end{aligned}$

2.  Given each pair of planes, determine whether they are coincident, or parallel and distinct:

    <!-- -->

    a.  $\begin{aligned} x + 3y - 2z + 6 ~&= 0 \\ 2x + 6y - 4z + 6 ~&= 0 \end{aligned}$
    b.  $\begin{aligned} 4x + 2y - 2z - 10 ~&= 0 \\ 6x + 3y - 3z - 15 ~&= 0 \end{aligned}$
    c.  $\begin{aligned} 2x - y - z - 6 ~&= 0 \\ 10x - 5y - 5z - 20 ~&= 0 \end{aligned}$

3.  Find the intersection of the two planes given.

    <!-- -->

    a.  $\begin{aligned} 2x - 2y + 5z + 10 ~&= 0 \\ 2x + y - 4z + 7 ~&= 0 \end{aligned}$
    b.  $\begin{aligned} 3x - 2y + 5z + 3 ~&= 0 \\ 6x - 4y + 10z + 7 ~&= 0 \end{aligned}$
    c.  $\begin{aligned} \vec{r} ~&= (1, 2, 3) + t(1, 1, 1) + u(2, 1, 0) \\ \vec{r} ~&= (0, 0, 1) + t(0, -1, 1) + u(1, 2, -1) \\ \end{aligned}$
    d.  $\begin{aligned} 6x - 10y + 4z + 30 ~&= 0 \\ 15x - 25y + 10z + 75 ~&= 0 \end{aligned}$
    e.  $\begin{aligned} 3x + 2y - 6z - 5 ~&= 0 \\ 2x + 3y - 9z + 10 ~&= 0 \end{aligned}$
    f.  $\begin{aligned} x + y + 2z - 8 ~&= 0 \\ z ~&= 2 \end{aligned}$

4.  Find the scalar equations of two planes which intersect along the line $\vec{r} = (3, 2, -1) + t(1, -2, 1)$.

5.  Find the equation of the plane that is perpendicular to the plane $\vec{r} = (4, -5, 2) + s(2, 1, 3) + t(-1, 4, 0)$ and intersects it at the line $\vec{r} = (4, -5, 2) + t(1, -1, 1)$.

6.  Given the two planes below, find the value(s) of $k$ that make the two planes intersect in the desired way, if possible. Explain your reasoning.

    $$
    \begin{align*} 6x - 9y + 15z ~&= 21 \\ 10x - 15y + kz ~&= 35 \end{align*}
    $$

    <!-- -->

    a.  Along a whole plane.
    b.  Along a single line.
    c.  No intersection.
    d.  At a single point.

??? success "Answers"

    1.  <!-- -->

        a.  Parallel and distinct
        b.  Intersect in a line
        c.  Coincident

    2.  <!-- -->

        a.  Parallel and distinct
        b.  Coincident
        c.  Parallel and distinct

    3.  <!-- -->

        a.  $\vec{r} = (-4, 1, 0) + t(1, 6, 2)$
        b.  Parallel and distinct.
        c.  $\vec{r} = (-2, -1, 0) + t(3, 2, 1)$
        d.  Coincident
        e.  $\vec{r} = (7, -8, 0) + t(0, 3, 1)$
        f.  $\vec{r} = (0, 4, 2) + t(1, -1, 0)$

    4.  Answers may vary. Two possible planes are $x - z - 4 = 0$ and $8x + 7y + 6z - 32 = 0$.

    5.  $2x + 7y + 5z + 17 = 0$

    6.  <!-- -->

        a.  $k = 25$
        b.  $k \neq 25$
        c.  No value of $k$
        d.  Two planes never intersect in a single point

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Let $\pi_1$ represent the plane $x + 3y - 2z + 6 = 0$ and $\pi_2$ represent the plane $2x + 6y - 4z + 6 = 0$. Observe that the normal vector of $\pi_1$, $\vec{n_1} = (1, 3, -2)$ is parallel to the normal vector of $\pi_2$, $\vec{n_2} = (2, 6, -4) = 2(1, 3, -2)$. Thus, the planes are parallel; however, $(0, 0, 3)$ lies on $\pi_1$ but not on $\pi_2$. Therefore, they are parallel and distinct.
        b.  Let $\pi_1$ represent the plane $4x + 2y - 2z - 10 = 0$, $\pi_2$ represent the plane $6x + 3y - 3z - 15 = 0$. Note that $\pi_2 = \frac{3}{2} \pi_1$ so the planes are in fact the same. Therefore, they are coincident.
        c.  Let $\pi_1$ represent the plane $2x - y - z - 6 = 0$, $\pi_2$ represent the plane $10x - 5y - 5z - 20 = 0$. Observe that the normal vector of $\pi_1$, $\vec{n_1} = (2, -1, -1)$ is parallel to the normal vector of $\pi_2$, $\vec{n_2} = (10, -5, -5) = 5(2, -1, -1)$. Thus, the planes are parallel; however, $(3, 0, 0)$ lies on $\pi_1$ but not on $\pi_2$. Therefore, they are parallel and distinct.

    3.  There is no solution provided for this question.

    4.  Let $\pi_1$ and $\pi_2$ represent the two planes that intersect in the line $\vec{r} = (3, 2, -1) + t(1, -2, 1)$. If both planes intersect along this line, then we can choose the direction vector of the line, $(1, -2, 1)$, to be one of the direction vectors for both planes. We then choose two non-collinear direction vectors (that are each non-collinear with $(1, -2, 1)$) to serve individually as the second direction vector for each plane.

        Let $\vec{d_1} = (1, 1, 1)$ be the second direction vector for $\pi_1$. Then $\vec{n_1} = (1, 1, 1) \times (1, -2, 1) = (1, 0, -1)$, so the scalar equation for $\pi_1$ is of the form $x - z + D = 0$. Since the line must lie in this plane, $(3, 2, -1)$ also lies in the plane. Then $3 - (-1) + D = 0$, so $D = -4$ and $\pi_1$ has scalar equation $x - z - 4 = 0$.

        Let $\vec{d_2} = (-3, 0, -4)$ be the second direction vector for $\pi_2$. Then $\vec{n_2} = (-3, 0, -4) \times (1, -2, 1) = (8, 7, 6)$, so the scalar equation for $\pi_2$ is of the form $8x + 7y + 6z + D = 0$. Since the line must lie in this plane, $(3, 2, -1)$ also lies in the plane. Then $8(3) + 7(2) + 6(-1) + D = 0$, so $D = -32$ and $\pi_2$ has scalar equation $8x + 7y + 6z - 32 = 0$.

    5.  There is no solution provided for this question.

    6.  Let $\pi_1 : 6x - 9y + 15z = 21$ be written as $6x - 9y + 15z - 21 = 0$, which is equivalent to the plane $2x - 3y + 5z - 7 = 0$.

        Let $\pi_2 : 10x - 15y + kz = 35$ be written as $10x - 15y + kz - 35 = 0$, which is equivalent to the plane $2x - 3y + \left( \dfrac{k}{5} \right)z - 7 = 0$.

        <!-- -->

        a.  For $\pi_1$ and $\pi_2$ to intersect in a plane, they have to be coincident, or more precisely, the same plane. Looking at the equations, when $5 = \frac{k}{5}$, or $k = 25$, the two planes will have the same equation and hence will be coincident.
        b.  If $k \neq 25$, then the normals of $\pi_1$ and $\pi_2$ are not parallel and therefore, the planes must intersect in a line.
        c.  The only way $\pi_1$ and $\pi_2$ can have no intersection is if they are parallel and distinct. However, from (a), we see that if they are parallel (same normal vectors) they will also have the same equation, and will be coincident. Therefore, there is no value of $k$ for which the two planes will be parallel and distinct.
        d.  Two planes can never intersect in a single point, so there is no value of $k$.
