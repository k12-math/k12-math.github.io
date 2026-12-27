---
title: "Volumes"
source: "https://courseware.cemc.uwaterloo.ca/11/27/assignments/302"
course: "Calculus and Vectors"
---

# Volumes

## Lesson Part 1

### Introduction

Recall that Riemann sums and definite integrals were introduced as a way to calculate areas of regions in the plane.

It turns out that they can also be used to calculate volumes of solids!

In this module, we will revisit the theory of integration and discuss how this can be used to calculate certain volumes.

### Volumes of Simple Solids

We'll start with a discussion of volumes of what we'll call simple solids. Consider the following three solids.

Rectangular box: $A=l\times w$\
![A rectangular prism with height h and top and bottom labelled A.](../../../assets/cemc/calculus-and-vectors/5059ad07-rectprismstatic200.png)

Right circular cylinder: $A=\pi r^2$\
![A cylinder with height h and top and bottom labelled A.](../../../assets/cemc/calculus-and-vectors/98001223-cylinderprismstatic200.png)

General base with area $A$\
![A non-regular 3D solid with height h and top and bottom labelled A.](../../../assets/cemc/calculus-and-vectors/b780ec4f-weirdprismstatic200.png)

Two of the solids have familiar shapes. We have a rectangular box and we have a cylinder. The third isn't really any recognizable shape. We are interested in what these solids have in common.

In each solid we have the following in common:

<!-- -->

-   The top and bottom surfaces are congruent shapes that lie in parallel planes. In the case of the box, the surfaces are both the same rectangle. For the cylinder, they are both congruent circles. The surfaces for the third solid aren't recognizable shapes, but they are congruent. Of course, we have formulas to compute the areas of these top and bottom surfaces in the first two cases. For the rectangular box, we have a rectangle, which is length times width. And for the cylinder, in this case, the surface is a circle or a disk with a particular radius, so we get $\pi r^2$. For the more general solid, we'll just label this area by $A$.
-   The sides of the solid meet the top and bottom surfaces at right angles. So have a look at the solids and make sure you agree with these observations. Because of this, we can talk about the idea of a fixed height of a solid, which we often denote by $h$.
-   if you intersect the solid with any plane parallel to the plane containing the base, then the region of intersection is, again, congruent to the top and bottom surfaces.

#### Cross Sections

Note: A two-dimensional region obtained by intersecting the solid with a plane is called a cross section of the solid. Here we see an animation of the cross-sections of the three solids shown.

In the first solid, the box, all of the parallel planes produce the same rectangular cross-section.

![A horizontal plane perpendicular to the y axis runs vertically up a rectangular prism highlighting the cross section.](../../../assets/cemc/calculus-and-vectors/3849dd11-rectprism.gif)

![A top-down view shows the cross section of a rectangular prism.](../../../assets/cemc/calculus-and-vectors/51913d33-rectprismcrosspic.png)

In the second solid, the cylinder, they produce the same circular cross-section.

![A horizontal plane perpendicular to the y axis runs vertically up a cylinder highlighting the cross section.](../../../assets/cemc/calculus-and-vectors/e4d37365-cylinder.gif)

![A top-down view shows the cross section of a cylinder.](../../../assets/cemc/calculus-and-vectors/9a60013a-cylindercrosspic.png)

In the last solid, the strange shape, the planes again produce this same, more general cross-section.

![A horizontal plane perpendicular to the y axis runs vertically up a non-regular prism highlighting the cross section.](../../../assets/cemc/calculus-and-vectors/85f8a701-weirdprism.gif)

![A top-down view shows the cross section of a non-regular prism.](../../../assets/cemc/calculus-and-vectors/a293a83a-weirdprismcrosspic.png)

What this leads to is the fact that the volume of these solids can be calculated using the same formula:

$$
\text{Volume of the solid } = \text{ cross-sectional area } \times \text{ height } = Ah
$$

Now, we've already talked about how this height is well-defined. The height is the distance between the two surfaces, the top and the bottom. Also, we can say "the" cross-sectional area because we've discussed that no matter what plane you pick, it cuts out the exact same cross-section.

Now, this general formula for computing this volume matches, of course, what we already know about rectangular boxes and our circular cylinder. For example here are a few familiar special cases of this general formula:

<!-- -->

-   For the rectangular box, the top and bottom surfaces are rectangles. The cross-sectional area is length times width. Multiplying by the height, we get the familiar formula for the volume of a box, $V = Ah = lwh$.

    ![](../../../assets/cemc/calculus-and-vectors/7d4d60c8-rectprismstatic300.png)

-   For the cylinder, the top and bottom surfaces are circles, so a right circular cylinder has a volume of $V= Ah = \pi r^2 h$.

    ![](../../../assets/cemc/calculus-and-vectors/68b283d0-cylinderprismstatic300.png)

We claim that this formula can actually compute more general solids, like the third one shown here.

![A non-regular right cylinder](../../../assets/cemc/calculus-and-vectors/e3fb67e8-weirdprismstatic300.png)

All that we require is that they have these nice properties we've described, having your top and bottom surfaces in parallel planes, the lines or the sides meeting these surfaces at right angles, and these nice cross-sections cutting out this constant cross-sectional area.

Now of course, the common use of the word cylinder is usually used to describe the second solid here. In fact, more formally, that would be called a right circular cylinder. So it really is a specific type of right cylinder. The word circular refers to the circular cross-sections. So if we have a more general right cylinder with a more general top and bottom surface, then we would call it a right cylinder without the circular. So what we've talked about here is that the volume of any right cylinder is given by $V = A \times h$, where $A$ is the cross-sectional area and $h$ is the height. These will be taken to be our simple solids as we work through our module on volumes.

**Note:** Any solid with the properties that we described is called a right cylinder. Keep in mind that the bases of a right cylinder do not have to be circular.

Question: How do we compute the volume of solids that are not right cylinders, that don't fit this nice mold?

Now, to start this discussion, let's rotate the more general right cylinder and introduce some axes so that we can start talking in terms of variables and integration. Since this is a three-dimensional object, we'll think of this solid as sitting in three-dimensional space. Let's draw an $x$-axis and a $y$-axis to use as a frame of reference.

![A non-regular right cylinder lying on its side, such that the x-axis runs through the center of the shape.](../../../assets/cemc/calculus-and-vectors/a70d168d-weirdshapeside.png)

Here, we see our general right cylinder which is sketched so that it is contained between the two parallel planes which are perpendicular to the $x$-axis at $x=a$ and $x=b$ (that is, the top and bottom surfaces lie in these vertical planes).

Then, for all $x$ in the interval $[a,b]$, we define the cross-sectional area function, $A(x)$, as follows:

$A(x) =$ cross-sectional area obtained when the solid is intersected with a plane perpendicular to the $x$-axis that passes through some point $x$ between $x = a$ and $x = b$.

![A non-regular solid shape lying such that the x-axis runs through the center of the shape with a plane drawn such that it creates a cross section of the shape.](../../../assets/cemc/calculus-and-vectors/e9bfb19d-weirdshapesideplane.png)

In this example (for the right cylinder), the function $A(x)$ is *constant*.

In particular, $A(x) = area~of~base = A$ for all $a \leq x \leq b$.

Let's reformulate the volume in terms of this area function and the parameters $a$ and $b$:

Well, from previous discussion, we have that

$$
V =Ah
$$

But what is the height in terms of this picture? Well, it's just going to be the quantity $b - a$. So we substitute that value for $h$.

$$
Ah= A (b-a)
$$

Now, the goal is to show that integration is a fundamental part of this calculation, so we recognize here that $b - a$ is equal to the integral of the constant function $1$ from $x = a$ to $x = b$.

$$
A (b-a) \displaystyle = A \int_{a}^{b} 1~dx
$$

Since $A$ is a constant, we can bring the constant $A$ into the integral using the constant multiple rule.

$$
A \int_{a}^{b} 1~dx \displaystyle = \int_{a}^{b} A~dx
$$

Since $A$ is really $A(x)$, even though it was a constant, we get this final integral.

$$
\int_{a}^{b} A~dx \displaystyle = \int_{a}^{b} A(x)~dx
$$

Putting it all together, we have

$$
\begin{align*}V &=Ah\\ &= A (b-a)\\ &=\displaystyle A \int_{a}^{b} 1~dx\\ &=\displaystyle \int_{a}^{b} A~dx\\ &=\displaystyle \int_{a}^{b} A(x)~dx\end{align*}
$$

So in fact, in this case, our formula for the volume was equivalent to the integration formula $V = \int_{a}^{b} A(x)~dx$. Now, writing this volume formula in terms of an integral and a function $A(x)$ gives us some hints about how to proceed. So we ask ourselves, what would this situation be like if, instead, I took a general solid which had a cross-sectional area function that truly varied with respect to $x$? Could I use this exact same formula to compute the volume provided that I could define $A(x)$ adequately and could define these $a$ and $b$ endpoints?

## Lesson Part 2

### Volumes of Simple Solids

$$
V = \int_{a}^{b} A(x)~dx
$$

It turns out that this formula will compute the volume of a solid even if the cross-sectional areas are not constant.

So let's think about what this would look like in more generality. Let's look at the following picture of a slightly more general three-dimensional solid $S$.

![A non-uniform 3D solid with a cross-section labelled as A of x. P of x is the plane that intersects solid to create the cross-section.](../../../assets/cemc/calculus-and-vectors/399b306f-weirdcrossstatic.png)

So again, we suppose that the entire solid is contained between two planes perpendicular to the $x$-axis. Here we have one plane at $x = a$ on the left-hand side and the other plane at $x = b$ on the right-hand side.

Now again, we intersect $S$ with vertical planes perpendicular to the $x$-axos at $x = a$ and $x = b$. Each of these planes for each value of $x$ between $a$ and $b$ will cut out a particular cross-section of our solid. Again, we define $A(x)$ to be the cross-sectional area at $x$.

![A 2D cross-section of the non-uniform solid.](../../../assets/cemc/calculus-and-vectors/9b00180d-volumecrossstatic.png)

Now, for this solid, if you look at the animation, we notice that $A(x)$ varies in shape and size as $x$ moves from $a$ to $b$.

![A non-uniform 3D solid with a cross-section moving back and forth from x=a to x=b](../../../assets/cemc/calculus-and-vectors/b4183f34-weirdvolume.gif)

The shape of the varying cross-sections is shown here.

![A 2D cross-section of the non-uniform solid and how it changes in shape and size as it moves back and forth from x=a to x=b.](../../../assets/cemc/calculus-and-vectors/f803ac18-weirdvolumecross.gif)

So note that this is different from the right cylinder case where the cross-sections were all the same, and of course, then had the same area. It turns out that even in this more general case, we can calculate the volume of the solid by integrating this area function $A(x)$ from $x = a$ to $x = b$.

#### Definition

Let's write down this formula for computing volumes in full generality, and then we will attempt to justify it.

**Volume of a Solid**\
Suppose that a solid $S$ is contained between the parallel planes $x=a$ and $x=b$. Then, the volume of $S$ is given by

$$
V= \int_{a}^{b} A(x)~dx
$$

where $A(x)$, for $a \leq x \leq b$, is the cross-sectional area obtained when the plane $P_{x}$ (parallel to $x=a$ and passing through $x$) is intersected with $S$.

![A non-uniform 3D solid with a cross-section labelled as A of x. P of x is the plane that intersects solid to create the cross-section.](../../../assets/cemc/calculus-and-vectors/399b306f-weirdcrossstatic.png)

The formal proof of this formula requires a discussion of Riemann sums. We will provide a sketch of this proof. Let's take the picture again of our more general solid. We have the $x$-axis and the $y$-axis for reference.

Suppose that $S$ is contained between $x=a$ and $x=b$ and let $A(x)$ be the cross-sectional area function, as usual, which is defined for $a \leq x \leq b$.

Recall: Now, let's think way back to our initial discussion of calculating areas. Well, first we developed a way of estimating areas. And then we used better and better approximations of the area to eventually get us an exact value in the limit. Of course, the approximations were Riemann sums and the limit was the definite integral. To estimate the area of an irregular region in the plane, we divided the region into vertical strips of uniform width and approximated each vertical strip using a shape with a known area (rectangle).

How do we apply this reasoning to estimate a volume?

Here, we will divide the solid into vertical slices and approximate each slice using a solid with a known volume (right cylinder). Let's look at the first picture.

![The same non-regular solid we have been working with has been divided into 'slices' of width Delta x.](../../../assets/cemc/calculus-and-vectors/783f6556-volumepartition.png)

Splitting the solid into vertical slices is like taking a knife and slicing up an irregular loaf of bread. Typically, we would make these slices parallel to the ends of the loaf. We do the same thing here with our solid.

![The same non-regular solid has now been split into slices of width Delta x where each slice is approximated using a right cylinder.](../../../assets/cemc/calculus-and-vectors/1befe5dd-volumeblocks.png)

We can formalize this as follows: Partition the interval $[a,b]$ into $n$ equal subintervals of length $\Delta x$. This will slice the solid using $n - 1$ vertical planes, and divides the solid into $n$ separate parts. We'll approximate the volume of each of these slices using a right cylinder. One such approximation using right cylinders is shown in the second picture.

So how do we determine which right cylinder to use? Well, this is the same process as determining which rectangle to use to approximate a vertical slice of area.

<!-- -->

1.  The heights of all right cylinders will be constant and equal to $\Delta x$ (the length of the subintervals). This is similar to the uniform width of the approximating rectangles in Riemann sums.
2.  The cross-sectional areas of the right cylinders will vary, just like the heights of the approximating rectangles varied depending on sample points. The cross-sectional area of the $k^{th}$ cylinder will be determined by choosing a sample point, $c_{k}$, in the $k^{th}$ subinterval. The cross-sectional area of the $k^{th}$ approximating cylinder will be $A(c_{k})$, which is the cross-section at the point $c_k$.

Once we've generated our $n$ cylinders, the sum of the volumes of the $n$ cylinders gives us an approximation for the volume of the solid $S$:

$$
V \approx \sum_{k=1}^{n} \underbrace{A(c_{k})~\Delta x}_{\textit{V}( k^{th} \textit{ cylinder})}
$$

When we take sum, we introduce our sigma notation to sum from $k = 1$to $n$, for the $n$ subintervals. Now, do you recognize this sum? It certainly looks reminiscent of a Riemann sum. What is the function and what is the interval over which this Riemann sum is taken? Observe that this sum is a Riemann sum of the function $A(x)$ over the interval $[a,b]$.

So what do we get as we let $n$ get larger and larger and these approximations get better and better? As we let $n$ get larger and larger, we expect to get better and better approximations of the volume of the solid.

In the limit, as $n \rightarrow \infty$, the Riemann sums approach the exact value of the volume and we get the desired definite integral:

$$
V = \int_{a}^{b} A(x)~dx
$$

## Lesson Part 3

### Examples

For the remainder of this module, we'll be interested in finding volumes of solids that are not right cylinders. Solids for which the cross-sectional area varies with respect to $x$. In example 1, we will verify the formula for the volume of a sphere.

#### Example 1

Show that the volume of a sphere of radius $4$ is given by $V=\dfrac{4}{3} \pi (4)^{3}$.

??? success "Solution"

    We would like to use the formula we derived for computing volumes:

    $$
    V = \displaystyle\int_{a}^{b}A(x)~dx
    $$

    To do so, we need to determine a cross-sectional area function, $A(x)$, for the sphere and identify the endpoints, $a$ and $b$.

    So let's first draw a picture. Let's centre a sphere at the origin. Since the sphere has radius $4$, we see that the sphere is contained between the planes perpendicular to the $x$-axis at $x=-4$ and $x=4$.

    ![A 2D representation of a sphere, which is just a circle, on the x y axis centred at the origin with radius 4.](../../../assets/cemc/calculus-and-vectors/595c2dd3-spherestatic.png)

    Now, here we note that, the sphere is also contained between, say, the planes perperndicular to the $x$-axis at $x = - 5$ and $x = 5$, but the best choice is truly $- 4$ and $4$. These are the real endpoints of the surface. How we pick our endpoints will be important when we start defining our cross-sectional area function. Therefore, $a=-4$ and $b=4$.

    Now, what about the cross-sections? We need to find a formula for the cross-sections. We consider all vertical planes (parallel to $x=a$) and their cross sections of the sphere. Here we see an animation showing all of the cross-sections as $x$ ranges from $-4$ to $4$ and back again. What do you notice?

    ![A plane parallel to the z y plane running through the sphere.](../../../assets/cemc/calculus-and-vectors/f052389c-sphere.gif)

    ![A 2D representation of the cross section that runs through the sphere showing how the radius increases and decreases in size.](../../../assets/cemc/calculus-and-vectors/86b08a5a-spherecross.gif)

    We see that each cross section is a disk, or a filled in cricle of a particular radius.

    When $x=-4$ at the left endpoint, the cross section is a point (which we can think of as a disk of radius $0$).

    Then, the radius of the cross-sectional circle increases from $0$ at left endpoint $x=-4$ to $4$ at $x=0$, and then decreases back to $0$ at the right endpoint $x=4$.

    What about an explicit formula to calculate the radius at any given point, not just at the endpoints and $x = 0$?

    ![A 2D representation of a cross section of the sphere on the xy axis with a right angle triangle is drawn in the first quadrant.](../../../assets/cemc/calculus-and-vectors/7cb79892-cross_section_sphere3.png)

    Well, from the picture, it looks like the radius of each cross-section is given by the distance from the $x$-axis to the surface of the sphere at that given $x$-value.

    Let's fix an $x$-value in the interval $(-4,4)$. We draw a right-angled triangle in the $xy$-plane to find the formula for the radius.

    We have that,

    <!-- -->

    -   the distance from the origin to the surface of the sphere is equal to $4$, the radius of the sphere,
    -   the horizontal distance from the origin to the cross section is the value $x$, and
    -   the radius of the cross-sectional circle is the length of the third side of this triangle. This quantity is labelled $\color{NavyBlue}y$.

    By the Pythagorean theorem, we have

    $$
    y= \sqrt{4^{2} - x^{2}} = \sqrt{16-x^{2}}
    $$

    This is an explicit formula for the radius of each cross-sectional disk. It's worth checking that this agrees with what we talked about for the extreme points. At $x \pm 4$, we have $y = 0$, as we expect. At $x = 0$, we have $y = 4$, as we expect. This gives us an explicit formula for computing the radius of any cross-section.

    So now we can find a formula for $A(x)$. The cross-section is a disk, and so a formula for the area of each disk is given by the following:

    $$
    \begin{align*}A(x) &= \pi {\color{NavyBlue}y}^2 \\ &= \pi \left(\sqrt{16-x^{2}}\right)^{2} \\ &= \pi (16-x^{2}), ~-4 \leq x \leq 4\end{align*}
    $$

    where ${\color{NavyBlue}y}$ is the cross-sectional radius.

    Now, since we have a formula for $A(x)$, and we've identified our endpoints, we can calculate the volume.

    $$
    \begin{align*}V &=\int_{a}^{b}A(x)~dx \\ &= \int_{-4}^{4} \pi (16-x^{2})~dx \end{align*}
    $$

    Evaluating this integral gives the volume of the sphere:

    $$
    \begin{align*}\displaystyle V &= \pi\left[16x - \frac{x^{3}}{3}\right]_{-4}^{4}\\ \displaystyle &= \pi \left(128 - \frac{128}{3}\right) \\ &= \pi\left( \frac{256}{3}\right)\\ \displaystyle &=\pi \frac{(4)^{4}}{3} \\ &= \frac{4}{3}\pi (4)^{3}\end{align*}
    $$

    To convince ourselves that this truly is the correct answer, we rearranged the answer to fit our formula.

    Observe that we can replace the radius $4$ with the more general radius $r$ and we get that the volume of a sphere of radius $r$ is given by $V =\displaystyle \int_{-r}^{r} \pi (r^{2} - x^{2})~dx = \frac{4}{3} \pi r^{3}$. See if you can derive this more general formula using the above method.

## Lesson Part 4

### Volumes of Revolution

As we did with the sphere, we can use our formula for computing volumes to verify known formulas for the volumes of familiar solids such as rectangular boxes, cylinders, cones, pyramids, and so on. You will be asked to do some exercises of this type on your own. For the remainder of this module, we will focus on computing volumes of less familiar solids.

In particular, we will calculate volumes of solids obtained by rotating two-dimensional regions about either the $x$-axis or the $y$-axis. These are called volumes of revolution. We will introduce this topic with our second example.

#### Example 2

Let $R$ be the two-dimensional region bounded by the curve $y=x^{2}$ and the $x$-axis, from $x=0$ to $x=1$. Find the volume of the solid $S$ obtained by rotating the region $R$ about the $x$-axis.

??? success "Solution"

    First, we sketch the parabola $y=x^{2}$ from $x=0$ to $x=1$ and identify the shaded region $R$.

    ![](../../../assets/cemc/calculus-and-vectors/9d5d55ea-para.png)

    What happens if we rotate this region about the $x$-axis?

    This region will “sweep out” a three-dimensional solid.

    ![The function y=x squared from 0 to 1 is revolved around the x axis.](../../../assets/cemc/calculus-and-vectors/b5c1e2ad-hornrev.gif)

    Looking at the animation, observe that rotating this region forms a solid that looks like a funnel, or the opening of a French horn.

    What is the volume of this solid $S$ that we generated?

    We will use the same formula again to compute the volume, which means finding a formula for the cross-sectional area and the endpoints $a$ and $b$ which define the containing planes.

    So the easiest thing to pick out is the planes that bound our solid. We see that the solid $S$ is contained between the vertical planes $x=0$ and $x=1$.

    What about the cross-sectional area function $A(x)$? If we fix a point $x$ in $[a,b]$, and intersect $S$ with the plane $P_{x}$ perpendicular to the $x$-axis, we get the following cross section of $S$:

    ![A plane perpendicular to the x axis passes through the rotated parabola region; circular cross sections shown.](../../../assets/cemc/calculus-and-vectors/4d733924-horn.gif)

    ![The 2D circular cross sections of the rotated parabola changing in size depending on where the plane is creating the cross section between x = 0 and x = 1.](../../../assets/cemc/calculus-and-vectors/d1a26e7b-horncross.gif)

    In the animation, you will see the various cross-sections that we obtain. What do you notice about these cross-sections?

    Again, the cross sections are all *disks*. This time, the radii vary from $0$ (at $x=0$) to $1$ (at $x=1$).

    What would a formula be for the radius at any point between $0$ and $1$? From the picture, we see that the radius of the cross section at some $x$-value is given by the height of the function $y=x^{2}$ at this $x$-value. In other words, the cross-sectional radius of the disk is equal to $y$. But using the formula in terms of $x$, $y = x^2$. That would give us the height.

    Therefore, we have

    $$
    \begin{align*}A(x) &= \pi\left({\color{NavyBlue}x^2}\right)^{2} \\ &= \pi x^{4}, ~0\leq x \leq 1\end{align*}
    $$

    where ${\color{NavyBlue}x^2}$ is the cross-sectional radius.

    Using the formula for calculating volumes, we have an integral that represents the exact volume of our solid. Evaluating this integral using the fundamental theorem, we get

    $$
    \begin{align*}V &= \int_{0}^{1}A(x)~dx \\ &= \int_{0}^{1} \pi x^{4}~dx \\ &= \pi \left[\frac{x^{5}}{5} \right]_{0}^{1} \\ &= \frac{\pi}{5}\end{align*}
    $$

### Check Your Understanding A

#### Question

Consider the two dimensional region $R$ shown.

![Area under a curve, described in detail below.](../../../assets/cemc/calculus-and-vectors/3cf7ec1c-AIC-volumes-img-1.png)

**Image description:** The area bounded by the curve $y=4 \sin (x)$ and the $x$-axis in the interval $\left[0,\dfrac{1}{2}\pi\right]$.

The volume of the solid obtained by rotating this region about the $x$-axis can be calculated using an integral of the form

$$
V=\int_a^b A(x) d x
$$

<!-- -->

i.  What is the cross-sectional area function, $A(x)$?
ii. What are the limits of integration, $a$ and $b$, where $b\gt a$?

??? success "Answer"

    <!-- -->

    i.  The cross-sectional area function, $A(x)=16 \pi \sin^2(x)$.
    ii. The limits of integration, $a=0$ and $b=\dfrac{1}{2} \pi$.

    **Feedback**

    When the region is rotated about the $x$-axis, a solid is formed that is contained between the planes $x=0$ and $x=\dfrac{1}{2} \pi$.

    Therefore $a=0$ and $b=\dfrac{1}{2} \pi$.

    The cross-sections are disks of radius

    $$
    y=4 \sin (x)
    $$

    and so

    $$
    A(x)=\pi(4 \sin (x))^2=16 \pi \sin^2(x)
    $$

## Lesson Part 5

### Volumes of Revolution

#### Example 3

Let $R$ be the region bounded by the curve $y=x^{2}$ and the $y$-axis from $y=0$ to $y=1$. Find the volume of the solid $S$ obtained by rotating the region $R$ about the $y$-axis.

??? success "Solution"

    In this problem, the description of the region is given in terms of $y$, not $x$, so we will attempt to calculate the volume using $y$ as the variable of integration. We'll see that this is very natural as we go through this argument. First we draw the region again.

    ![The 2D function y=x squared from y=0 to y=1.](../../../assets/cemc/calculus-and-vectors/9a1b527b-xsquared.png)

    The curve $y = x$ squared is the same. The shaded region $R$ is bounded below by $y=x^{2}$, above by $y=1$, and on the left by the $y$-axis.

    What happens when we rotate this region about the $y$-axis?

    Again, we “sweep out” a three-dimensional solid.

    This time we form a solid that looks like a bowl.

    ![The function y=x squared being rotated about the y-axis.](../../../assets/cemc/calculus-and-vectors/91fa01b5-paraboloidrev.gif)

    Now, how do we apply our volume formula in this case? Well, typically first, we would find some vertical planes containing the solid, and then we would take some $x$ value between these bounding points and take the cross-section. But here, if we think about a vertical cross-section, they don't seem to be nice regions. In fact, they'd be two-dimensional regions bounded below by a parabola and above by a straight line. Can you visualize these cross-sections? We don't have a formula off hand for actually calculating the cross-sectional area $A(x)$ if we look at these vertical cross-sections, but that's OK. We're just going to change our thinking.

    Since we are rotating the region about the $y$-axis, it makes more sense to consider $y$ and horizontal cross sections, meaning perpendicular to the $y$-axis, instead of vertical cross sections. (What would a formula for $A(x)$ be?)

    So let's change our variable of integration to $y$. We're thinking of containing our volume between two horizontal planes, and talking about horizontal cross-sections or slices.

    Following a similar method (with $y$ in place of $x$), we intersect the solid $S$ with a *horizontal* plane $P_{y}$, passing through the point $y$, and find a formula for the *horizontal* cross-sectional area, $A(y)$.

    ![A solid formed by rotating y=x squared around the y axis has a plane perpendicular to the y axis passing through it.](../../../assets/cemc/calculus-and-vectors/ab6c730c-paraboloid.gif)

    So as we see, our solid is contained between the horizontal planes $y = 0$, right at the origin, and $y = 1$, the height of the bowl.

    ![The corresponding 2D representation of the circular cross sections get larger and smaller depending on where the plane is intersecting the sphere.](../../../assets/cemc/calculus-and-vectors/2ba0c98b-paraboloidcross.gif)

    As we can see, each horizontal cross section is, again, a disk.

    Now let's talk about cross-sections. Fix a $y$-value between $0$ and $1$ and take a horizontal plane. What would be the cross-section if we cut and intersect this plane with our solid?

    Each horizontal cross section is a disk with radius increasing from $0$ (at $y=0$) to $1$ (at $y=1$). This seems more hopeful in terms of finding a formula for our cross-sections. So now we need to find a formula that gives us the radius of each cross-sectional disk as a function of the $y$-value we choose, between $0$ and $1$.

    ![The same rotated solid has a general point labelled as (square root y , y).](../../../assets/cemc/calculus-and-vectors/fb3e45e6-bowlradius_2.png)

    From the picture, it looks as though the radius of the cross-sectional disk is equal to the horizontal distance from the $y$-axis out to the curve $y = x^2$. So if we consider fixing some $y$-value and the associated point $(x, y)$ on the curve, then the radius of the cross-sectional disk will be that value of $x$.

    Well, we're looking to construct an integral in terms of $y$, not $x$. So we need an area function, and hence a radius function, which is in terms of $y$. That's OK, because $y$ is equal to $x^2$. Since we are looking for an area function in terms of $y$, we solve for $x$ in the equation of the curve and obtain

    $$
    \text{cross-sectional radius } = x = \color{NavyBlue} \sqrt{y}
    $$

    Of course, it's the positive square root, because $x$ is a radius, or a length.

    So now we can write our cross-sectional area function in terms of $y$. It's $\pi r^2$, where $r$ is the cross-sectional radius, but the radius is just $\sqrt{y}$. So our formula is

    $$
    A(y) = \pi \left({\color{NavyBlue}\sqrt{y}}\right)^{2}=\pi y
    $$

    Well, we do the same thing as we did for $x$. Here we're integrating from $y = 0$ to $y = 1$. Our area function is $a$ of $y$, which is equal to $\pi y$. Of course, our variable of integration is $y$, so we have the term $dy$. Using the analogous formula for calculating volumes, in terms of the variable $y$, we get

    $$
    \begin{align*}\displaystyle V &= \int_{0}^{1} A(y)~dy \\ &= \int_{0}^{1} \pi ~ y ~dy \\ &= \displaystyle \pi \left[ \frac{y^{2}}{2} \right]_{0}^{1} \\ &= \frac{\pi}{2}\end{align*}
    $$

    Now, it's worthwhile to take a minute to think about this formula and convince yourself it's OK that even though we formulated and proved our result in terms of $x$, that this is a perfectly valid volume computation.

## Lesson Part 6

### Summary

Now, let's generalize what we have discussed in terms of volumes of revolution.

#### Volumes of Revolution

Here's a description of the general way to compute volumes. Let $f(x)$ be continuous and non-negative over the closed interval $a\leq x \leq b$, and let $R$ be the region bounded by the curve $y=f(x)$ and the $x$-axis over $[a,b]$.

![The function f of x = y squared.](../../../assets/cemc/calculus-and-vectors/9d5d55ea-para.png)

The volume of the solid obtained by rotating the region $R$ about the $x$-axis is given by

$\begin{aligned}V &= \int_{a}^{b} \pi ~(\text{radius of circular cross section})^{2} ~dx \\ &= \int_{a}^{b} \pi (f(x))^{2}~dx\end{aligned}$

Since the region is bounded between $x = a$ and $x = b$, our limits of integration are $a$ and $b$. The cross-sectional area function will always be the area of a particular disk. So we have $\pi$ times the radius of the circular cross-section squared. Now, in every case, the cross-sectional radius will be equal to the height of the function at that point $x$. In other words, the radius is equal to $f(x)$. So our formula for the volume is $\displaystyle \int_{a}^{b} \pi (f(x))^{2}~dx$. A depiction of this formula and why it works is shown with the same funnel example as earlier.

$$
\begin{align*}V &= \displaystyle \int_{0}^{1} \pi (f(x))^{2}~dx \\ &= \int_{0}^{1} \pi (x^{2})^{2}~dx\end{align*}
$$

![A point on the solid is located at (x,x squared).](../../../assets/cemc/calculus-and-vectors/eed38ab2-hornradiussmall.png)

What about in the case where we want to use the variable $y$ instead of the variable $x$? Let $g(y)$ be continuous and non-negative over the interval $c\leq y \leq d$, and let $R$ be the region bounded by the curve $x= g(y)$ and the $y$-axis over $[c,d]$.

![The region R is bounded by y axis to the left, y=1 from above, and y= x squared to the right.](../../../assets/cemc/calculus-and-vectors/9a1b527b-xsquared.png)

The volume of the solid obtained by rotating the region $R$ about the $y$-axis is given by

$\begin{aligned}V &= \int_{c}^{d} \pi ~(\text{radius of circular cross section})^{2} ~dy \\&= \int_{c}^{d} \pi (g(y))^{2}~dy \end{aligned}$

![The function y=x squared rotated about the y-axis with a point labelled (x,y)=(square root y,y).](../../../assets/cemc/calculus-and-vectors/c719dbda-bowlradiussmall.png)

$$
V = \displaystyle \int_{0}^{1} \pi (g(y))^{2} dy =\int_{0}^{1} \pi (\sqrt{y})^{2} dy
$$

Now everything's in terms of $y$. Again, our region is contained between $y = c$ and $y = d$. So these are our limits of integration. Again, the cross-sections will be disks.

The cross-sectional area function is $\pi r^2$. Now, what's the radius in this case in terms of $y$? Well, the radius, as we saw in the previous example, here is equal to the horizontal distance between the $y$-axis and the curve. This is just the value of $x$. Written in terms of $y$, this is the function $g(y)$. So our volume is $\int_{c}^{d} \pi (g(y))^{2}~dy$.

Again, we show a picture of our last example, which shows why this formula works. Now, one note of caution. It's a good idea to have a look at these formulas and understand that all these questions are very similar and very related and that the way we solve them is essentially identical. But memorizing this formula may or may not be the way to go, depending on who you are.

So when dealing with a question about volume, at least for the first part while you're learning, it's always a good idea to actually draw the region. Try and draw a rough sketch of what the volume of revolution actually looks like, and convince yourself in this particular case that the cross-sections are indeed all circular disks.

Try and find a formula for the radius from the picture, and convince yourself that it really does match the formulas we just wrote down in terms of either $x$ or $y$. Having a good knowledge of this theory of where these formulas came from will help us in some of the tougher examples. Let's finish off with an example like this.

### Challenge Question

Let $R$ be the region enclosed by the curve $y= \sqrt{x}$ and the horizontal line $y=1$, from $x=0$ to $x=1$. Find the volume of the solid obtained when the region $R$ is rotated about the $x$-axis.

??? success "Solution"

    As usual, we start by sketching the region. We draw the curve $y = \sqrt{x}$ and the line $y=1$.

    Now, what region are we interested in that is enclosed by these two functions? We are interested in the region below the line and above the curve from $x=0$ to $x=1$. This is because the region is also bounded by the vertical lines $x = 0$ and $x = 1$. Here you see a picture of the region.

    ![The function y= square root of x has the area, R, shaded above the function to the line y=1.](../../../assets/cemc/calculus-and-vectors/3d021a36-shotglass_1.png)

    Note that these curves intersect at the point $(1,1)$.

    What solid is formed when we rotate this region about the $x$-axis? Try and visualize this before we show you the animation of the solid. Now, what if we were to go straight to the formula we presented last? Let's see if we can take this situation and try and make it fit into the formulas that we wrote down, either in terms of the variable $x$ or the variable $y$.

    Well, if we're rotating about the $x$-axis, we have to be talking about the first formula in terms of $x$. But the region, in this case, is not bounded by the curve and the $x$-axis. It's bounded by the curve and the $y$-axis it seems. So it doesn't look like we can just apply the formula in this case.

    So what do we do? Well, remember we still have all this theory for how to compute volumes. So we push the formula aside for now, try and draw ourself a sketch of the region, and see if we can find a new formula for this case. So now let's have a look at the animation showing this region sweeping out our volume of revolution.

    ![The region R is rotated about the x axis.](../../../assets/cemc/calculus-and-vectors/ac128fca-shotglassrev.gif)

    The line $y=1$ “sweeps” out the outer surface of a cylinder, specifically a right circular cylinder. The curve $y=\sqrt{x}$ sweeps out an inner “parabolic” bowl.

    The resulting solid is essentially a right circular cylinder, of radius $1$ and height $1$, with the middle scooped out.

    So to compute the volume of this solid, we need to go back and think about finding $a$ and $b$, which bound the solid on either side, and finding a formula for the cross-sectional areas. The solid is contained between the vertical planes perpendicular to the $x$-axis at $x=0$ and $x=1$.

    What about the cross-sectional area function?

    Fix an $x$-value, $0 \leq x \leq 1$, and intersect the solid with a vertical plane perpendicular to the $x$-axis at that $x$ value.

    Can you visualize here the cross-section?

    ![The parabolic bowl has a vertical plane perpendicular to the x axis passing through it.](../../../assets/cemc/calculus-and-vectors/e4623ab0-shotglass.gif)

    ![A 2D representation of the corresponding cross sections.](../../../assets/cemc/calculus-and-vectors/342b1c8d-shotglasscross.gif)

    Here, the cross-sections are not disks. Each cross section is a disk with an inner portion removed.

    The inner portion is also a disk of smaller radius.

    The area of these cross sections can be calculated as the difference of two areas: the area of the outer disk minus the area of the inner disk.

    ![The rotated solid with a plane perpendicular to the x axis slicing somewhere between x=0 and x=1. It creates a disk like cross section with an inner and outer radius.](../../../assets/cemc/calculus-and-vectors/fe0f8218-shotglass_2.png)

    The radius of the outer disk is always equal to $1$.

    The radius of the inner disk varies but is always equal to the height of the function $y=\sqrt{x}$.

    We have the following formula for the cross-sectional area:

    $$
    \begin{align*} A(x) &= \pi (\text{outer radius})^{2} - \pi (\text{inner radius})^{2} \\ &= \pi (1)^{2} - \pi (\sqrt{x})^{2} \\ &= \pi (1-x) \end{align*}
    $$

    Now we have our endpoints $a$ and $b$ selected, and we found a formula for $A(x)$. So now we can compute the volume of the solid using our usual formula. It follows that the volume of the solid is

    $$
    \begin{align*}V &= \int_{0}^{1} A(x)~dx \\&= \int_{0}^{1} \pi(1-x)~dx\\& = \pi\left[ x - \frac{x^{2}}{2}\right]_{0}^{1}\\& = \pi\left(1-\frac{1}{2}\right) = \frac{\pi}{2}\end{align*}
    $$

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 4: Check Your Understanding A | Question 01 |

## Review

### Question 01

Consider the two dimensional region $R$ shown.

![Area under a curve, described in detail below.](../../../assets/cemc/calculus-and-vectors/3cf7ec1c-AIC-volumes-img-1.png)

**Image description:** The area bounded by the curve $y=4 \sin (x)$ and the $x$-axis in the interval $\left[0,\dfrac{1}{2}\pi\right]$.

The volume of the solid obtained by rotating this region about the $x$-axis can be calculated using an integral of the form

$$
V=\int_a^b A(x) d x
$$

<!-- -->

i.  What is the cross-sectional area function, $A(x)$?
ii. What are the limits of integration, $a$ and $b$, where $b\gt a$?

??? success "Answer"

    <!-- -->

    i.  The cross-sectional area function, $A(x)=16 \pi \sin^2(x)$.
    ii. The limits of integration, $a=0$ and $b=\dfrac{1}{2} \pi$.

    **Feedback**

    When the region is rotated about the $x$-axis, a solid is formed that is contained between the planes $x=0$ and $x=\dfrac{1}{2} \pi$.

    Therefore $a=0$ and $b=\dfrac{1}{2} \pi$.

    The cross-sections are disks of radius

    $$
    y=4 \sin (x)
    $$

    and so

    $$
    A(x)=\pi(4 \sin (x))^2=16 \pi \sin^2(x)
    $$

## Exercises

For questions 1 to 3, sketch the solid obtained by rotating the shaded region $R$ about the $x$-axis, then find the volume of the solid.

<!-- -->

1.  ![Graph of y=x with region below curve and above y=0 shaded from x=0 to 2](../../../assets/cemc/calculus-and-vectors/2c76c250-exercise-answer1-2d.png)

2.  ![Graph of y=4-x^2 with region below curve and above y=0 shaded from x=-2 to 2](../../../assets/cemc/calculus-and-vectors/245a9c03-exercise-answer-solution2-2d.png)

3.  ![Graph of y=sqrt(x - 1) with area below curve and above y=0 shaded from x=1 to 5](../../../assets/cemc/calculus-and-vectors/babd4db7-exercise-answer3-2d.png)

4.  For the following, sketch the region described and calculate the volume of the solid obtained by rotating the given region about the $x$-axis.

    <!-- -->

    a.  The region bounded by the curves $y = \frac{1}{2}x + 1$ and $y = 0$, and the vertical lines $x = 1$ and $x = 2$.
    b.  The region bounded by the curves $y = e^{-x}$ and $y = 0$, and the vertical lines $x = 0$ and $x = 1$.

5.  Sketch the solid obtained by rotating the given shaded region about the $y$-axis, and find an integral that represents the volume of the solid.\
    ![Region between x=0,y=4, and x=2sqrt(y) shaded](../../../assets/cemc/calculus-and-vectors/d86c3df7-exercise-answer5-2d.png)

6.  <!-- -->

    a.  Sketch the region bounded above by the curve $y = 1$, below by the curve $y = \frac{1}{3}x$, and on the left by the line $x = 0$. What is the volume of the solid obtained when this region is rotated about the $y$-axis?
    b.  Sketch the region bounded above by the curve $x = y^2$, below by the curve $y = 0$, on the left by the line $x = 1$, and on the right by the line $x = 4$. What is the volume of the solid obtained when this region is rotated about the $x$-axis?

7.  Find the volume of the solid obtained by rotating the region bounded by the curve $y = e^x$ and the lines $x = 0$ and $y = 2$ about the $y$-axis.

8.  Consider the region bounded by the four lines $y = x + 1$, $y = -1$, $x = 2$, and $x = 5$. Sketch the solid obtained by rotating this region about the line $y = -1$. Calculate the volume of this solid.

9.  Let $R$ be the region bounded by the curves $y = x$ and $y = x^2$. Determine a definite integral that represents the volume of the solid obtained by rotating this region about the $x$-axis. Calculate the volume.

10. Show that the volume of a right circular cone of height $h$ and radius $r$ is $\frac{1}{3}\pi r^2 h$, by viewing the cone as a solid of revolution.

??? success "Answers"

    1.  $\dfrac{8\pi}{3}$

        ![Graph of y=x with area below curve shaded from x=0 to 2](../../../assets/cemc/calculus-and-vectors/2c76c250-exercise-answer1-2d.png)

        ![Volume of revolution of region about x-axis](../../../assets/cemc/calculus-and-vectors/55b75b19-answer1-3d.png)

    2.  $\dfrac{512}{15} \pi$

        ![Graph of y=4-x^2 with area below curve shaded from x=-2 to 2](../../../assets/cemc/calculus-and-vectors/245a9c03-exercise-answer-solution2-2d.png)

        ![Volume of revolution of region about x-axis](../../../assets/cemc/calculus-and-vectors/03b86285-answer-solution2-3d.png)

    3.  $8 \pi$

        ![Graph of y=sqrt(x - 1) with area below curve shaded from x=1 to 5](../../../assets/cemc/calculus-and-vectors/babd4db7-exercise-answer3-2d.png)

        ![Volume of revolution of region about x-axis](../../../assets/cemc/calculus-and-vectors/9d842fe8-answer3-3d.png)

    4.  <!-- -->

        a.  $\dfrac{37}{12} \pi$

            ![Graph of y=(1/2)x+1 with area below curve and above y=0 shaded from x=1 to x=2](../../../assets/cemc/calculus-and-vectors/ab18d8c3-answer-solution4a-2d.png)

            ![Volume of revolution of region about x-axis](../../../assets/cemc/calculus-and-vectors/3f3cee93-answer-solution4a-3d.png)

        b.  $\dfrac{\pi}{2} \left( 1 - \dfrac{1}{e^2} \right)$

            ![Graph of y=e^(-x) with area below curve and above y=0 shaded from x=0 to x=1](../../../assets/cemc/calculus-and-vectors/998435ee-answer-solution4b-2d.png)

            ![Volume of revolution of region about x-axis](../../../assets/cemc/calculus-and-vectors/b62355a7-answer-solution4b-3d.png)

    5.  $\displaystyle \int^{4}_{0} \pi \left( 2 \sqrt{y} \right)^2 ~ dy = 32\pi$

        ![Graph of y=x^2/4 from x=0 to 4](../../../assets/cemc/calculus-and-vectors/d86c3df7-exercise-answer5-2d.png)

        ![Volume of revolution of y=x^2/4 from x=0 to 4 rotated about y-axis](../../../assets/cemc/calculus-and-vectors/70294580-answer5-3d.png)

    6.  <!-- -->

        a.  $3\pi$

            ![Region between x=3y, x=0, y=1 shaded](../../../assets/cemc/calculus-and-vectors/db588a32-answer-solution6a-2d.png)

            ![Volume of revolution of region about y-axis](../../../assets/cemc/calculus-and-vectors/ba4040bc-answer-solution6a-3d.png)

        b.  $\dfrac{15}{2}\pi$

            ![Region between x=y^2, x=1, x=4, y=0 shaded](../../../assets/cemc/calculus-and-vectors/87dd8b15-answer-solution6b-2d.png)

            ![Volume of revolution of region about x-axis](../../../assets/cemc/calculus-and-vectors/dec209a4-answer-solution6b-3d.png)

    7.  $\displaystyle \int^{2}_{1} \pi \big( \ln(y) \big)^2 ~ dy = \pi \left[ 2 \big( \ln(2) \big)^2 - 4 \ln(2) + 2 \right] \approx 0.592$

    8.  $V = \displaystyle \int^{5}_{2} \pi(x + 2)^2 ~ dx = 93 \pi$

        ![Region between y=x+1,y=-1,x=2,x=5 shaded](../../../assets/cemc/calculus-and-vectors/ffde323d-answer-solution8-2d.png)

        ![Volume of revolution of region about y=-1](../../../assets/cemc/calculus-and-vectors/004ff3ff-answer-solution8-3d.png)

    9.  $V = \displaystyle \int^{1}_{0} \left( \pi x^2 - \pi x^4 \right) ~ dx = \frac{2}{15} \pi$

    10. Proof; see solutions.

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  ![Graph of y=4-x^2 with area below curve and above y=0 shaded from x=-2 to 2](../../../assets/cemc/calculus-and-vectors/245a9c03-exercise-answer-solution2-2d.png)

        ![Volume of revolution of region about x-axis](../../../assets/cemc/calculus-and-vectors/03b86285-answer-solution2-3d.png)

        $$
        \begin{align*} V &= \int^{2}_{-2} \pi \big[ f(x) \big]^2 ~ dx \\ &= \int^{2}_{-2} \pi \left( 4 - x^2 \right)^2 ~ dx \\ &= \pi \int^{2}_{-2} \left( 16 - 8x^2 + x^4 \right) ~ dx \\ &= \pi \left[ 16x - \frac{8}{3} x^3 + \frac{x^5}{5} \right]^{2}_{-2} \\ &= \pi \left[ \left( 32 - \frac{64}{3} + \frac{32}{5} \right) - \left( -32 + \frac{64}{3} - \frac{32}{5} \right) \right] \\ &= \frac{512}{15} \pi \end{align*}
        $$

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  ![Graph of y=(1/2)x+1 with area below curve and above y=0 shaded from x=1 to x=2](../../../assets/cemc/calculus-and-vectors/ab18d8c3-answer-solution4a-2d.png)

            ![Volume of revolution of region about x-axis](../../../assets/cemc/calculus-and-vectors/3f3cee93-answer-solution4a-3d.png)

            $$
            \begin{align*} V &= \int^{2}_{1} ~ \pi \left[ f(x) \right]^2 ~ dx \\ &= \int^{2}_{1} ~ \pi \left( \frac{1}{2}x + 1 \right)^2 ~ dx \\ &= \pi \int^{2}_{1} ~ \left( \frac{1}{4}x^2 + x + 1 \right) ~ dx \\ &= \pi \left[ \frac{1}{4} \frac{x^3}{3} + \frac{x^2}{2} + x \right]^{2}_{1} \\ &= \pi \left[ \left( \frac{8}{12} + \frac{4}{2} + 2 \right) - \left( \frac{1}{12} + \frac{1}{2} + 1 \right) \right] \\ &= \frac{37}{12} \pi \end{align*}
            $$

        b.  ![Graph of y=e^(-x) with area below curve and above y=0 shaded from x=0 to x=1](../../../assets/cemc/calculus-and-vectors/998435ee-answer-solution4b-2d.png)

            ![Volume of revolution of region about x-axis](../../../assets/cemc/calculus-and-vectors/b62355a7-answer-solution4b-3d.png)

            $$
            \begin{align*} V &= \int^{1}_{0} \pi \big[ f(x) \big]^2 ~ dx \\ &= \int^{1}_{0} \pi \left( e^{-x} \right)^2 ~ dx \\ &= \pi \int^{1}_{0} e^{-2x} ~ dx \\ &= \pi \left[ -\frac{1}{2} e^{-2x} \right]^{1}_{0} \\ &= \pi \left[ \left( -\frac{1}{2} e^{-2} \right) - \left( -\frac{1}{2} e^{0} \right) \right] \\ &= \frac{\pi}{2} \left( 1 - \frac{1}{e^2} \right) \end{align*}
            $$

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  Since we are rotating about the $y$-axis, the integral will be in terms of $y$. The region is contained between $y = 0$ and $y = 1$, and solving for $x$ in $y = \frac{1}{3}x$ gives $x = 3y$.

            ![Region between x=0, x=3y, y=1 shaded](../../../assets/cemc/calculus-and-vectors/db588a32-answer-solution6a-2d.png)

            ![Volume of revolution of region about y-axis](../../../assets/cemc/calculus-and-vectors/ba4040bc-answer-solution6a-3d.png)

            $$
            \begin{align*} V &= \int^{1}_{0} \pi x^2 ~ dy \\ &= \int^{1}_{0} \pi \left( 3y \right)^2 ~ dy \\ &= \pi \int^{1}_{0} 9y^2 ~ dy \\ &= \pi \Big[ 3y^3 \Big]^{1}_{0} \\ &= \pi \big( 3(1) - 3(0) \big) \\ &= 3 \pi \end{align*}
            $$

            This result can be confirmed by simply calculating the volume for a right circular cone of radius $3$ and height $1$: $V = \frac{1}{3}\pi r^2 h = \frac{1}{3} \pi (3)^2 (1) = 3\pi$.

        b.  Since we are rotating about the $x$-axis, the integral will be in terms of $x$. The region is contained between $x = 1$ and $x = 4$. Solving for $y$ in $x = y^2$ gives $y = \pm \sqrt{x}$. However, since the region is bounded below by $y = 0$, we just take $y = \sqrt{x}$ as the function to use in our integral.

            ![Region between y=0, y = sqrt(x), x=1,x=4 shaded](../../../assets/cemc/calculus-and-vectors/87dd8b15-answer-solution6b-2d.png)

            ![Volume of revolution of region about x-axis](../../../assets/cemc/calculus-and-vectors/dec209a4-answer-solution6b-3d.png)

            $$
            \begin{align*} &= \int^{4}_{1} \pi \big[f(x)\big]^2 ~ dx \\ &= \int^{4}_{1} \pi \left( \sqrt{x} \right)^2 ~ dx \\ &= \pi \int^{4}_{1} x ~ dx \\ &= \pi \left[ \frac{x^2}{2} \right]^{4}_{1} \\ &= \pi \left( \frac{16}{2} - \frac{1}{2} \right) \\ &= \frac{15}{2} \pi \end{align*}
            $$

    7.  There is no solution provided for this question.

    8.  A sketch of the four lines shows that only one region in the plane is bounded by the four curves, as shown below:

        ![Region bounded by x=2,x=5,y=x+1, and y=-1](../../../assets/cemc/calculus-and-vectors/ffde323d-answer-solution8-2d.png)

        Rotating this region about the horizontal line $y = -1$ gives the following solid (in three dimensions):

        ![Volume of revolution about y=-1](../../../assets/cemc/calculus-and-vectors/004ff3ff-answer-solution8-3d.png)

        Note that the solid is contained between $x = 2$ and $x = 5$ and that the cross-sections will be disks.

        Since the region is not bounded by a curve $y = f(x)$ and the $x$-axis over some interval $[a, b]$, the formula $V = \displaystyle \int^{b}_{a} \pi \big[ f(x) \big]^2 ~ dx$ cannot be used to compute the volume. Instead, the general formula,

        $$
        V = \int^{b}_{a} A(x) ~ dx
        $$

        should be used, where $A(x)$ is the cross-sectional area function for $2 \leq x \leq 5$.

        From the two-dimensional sketch of the region, we see that the radius of the cross-sectional disk at some value of $x$ in $[2, 5]$ is equal to $r = (x + 1) + 1 = x + 2$. This is the height of the function $y = x + 1$ at this value of $x$, *plus* the distance from the $x$-axis to the axis of rotation at $y = -1$, which is equal to $1$. Therefore,

        $$
        A(x) = \pi r^2 = \pi(x + 2)^2, 2 \leq x \leq 5
        $$

        and hence

        $$
        \begin{align*} V &= \int^{5}_{2} A(x) ~ dx \\ &= \int^{5}_{2} \pi(x + 2)^2 ~ dx \\ &= \pi \left[ \dfrac{(x + 2)^3}{3} \right]^{5}_{2} & \text{using substitution}~u = x + 2 \\ &= \pi \left[ \dfrac{7^3 - 4^3}{3} \right] \\ &= \dfrac{279}{3} \pi \\ & = 93 \pi \end{align*}
        $$

    9.  There is no solution provided for this question.

    10. Observe that a right circular cone with height $h$ and radius $r$ can be obtained by rotating the following right-angled triangle about the $x$-axis:

        ![Right triangle, acute angle at origin, one leg of length h along x-axis, other leg of length r](../../../assets/cemc/calculus-and-vectors/4b162cf2-solution10-1.png)

        ![Right triangle, acute angle at origin, vertices (0,0),(h,0),(h,r), hypotenuse is line y=(r/h)x](../../../assets/cemc/calculus-and-vectors/894450f5-solution10-2.png)

        Using the diagram, each of the three bounding curves of the region can be expressed algebraically:

        <!-- -->

        -   The region is bounded above by a line through the origin. Since the points $(0, 0)$ and $(h, r)$ both lie on a line, an equation for the line is $y = \dfrac{r}{h}x$.
        -   The region is bounded below by the $x$-axis (or the line $y = 0$).
        -   The region is bounded on the right by the vertical line $x = h$.

        The cross sections of the solid of rotation (the cone) are all disks having radius equal to $y = \dfrac{r}{h} x$, and thus,

        $$
        V_{\text{cone}} = \int^{h}_{0} \pi \left( \frac{r}{h} x \right)^2 ~ dx
        $$

        Finally, integrating to find the volume,

        $$
        \begin{align*} V &= \dfrac{\pi r^2}{h^2} \int^{h}_{0} x^2 ~ dx \\ &= \dfrac{\pi r}{h} \left[ \dfrac{x^3}{3} \right]^{h}_{0} \\ &= \dfrac{\pi r^2}{h^2} \left[ \dfrac{h^3}{3} \right] \\ &= \frac{1}{3} \pi r^2 h \end{align*}
        $$
