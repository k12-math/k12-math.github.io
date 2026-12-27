---
title: "Lesson 8: Optimizing Surface Area of Cylinders and Square-Based Prisms"
source: "https://courseware.cemc.uwaterloo.ca/46/159/assignments/1227"
course: "Measurement, Geometry, and Trigonometry"
---

# Lesson 8: Optimizing Surface Area of Cylinders and Square-Based Prisms

## Let's Start Thinking

### The Shape of Water

Real water drops tend to be spherical in shape, not the iconic teardrop. This is because molecules on the surface of a drop need more energy than molecules on the inside, and a sphere has less surface area than any other shape.

[:material-image-outline: Figure: A water drop shaped in the traditional tear shape. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT1/MT1-08/MT1-08-P1/WaterDrop.jpg){ .figure-link }

<small>Source: Water Drop - BlackJack3D/iStock/Getty Images</small>

The number of water molecules in a drop is fixed, so a drop of water will transform into a sphere whenever it can, because it is more energy efficient.

[:material-image-outline: Figure: A stream of water flowing into someone's hand. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT1/MT1-08/MT1-08-P1/HandWater.jpg){ .figure-link }

<small>Source: Washing - PeopleImages/iStock/Getty Images</small>

The technical name for this phenomenon is surface tension.

!!! info ""

    Math in Action

    **Surface tension** is a property of the surface of a liquid that allows it to resist an external force.

In this lesson, we will examine how to minimize the surface area of prisms and cylinders.

Restaurants apply these concepts to keep food hot for their customers. Products that require less material to package could represent great savings to manufacturers.

!!! abstract "Lesson goals"

    <!-- -->

    -   Identify the effect of varying the dimensions on the surface area of a square-based prism or a cylinder with a given volume.
    -   For a square-based prism or a cylinder with a fixed volume, represent the relationship between the dimensions and surface area using tables of values, graphs, and formulas.
    -   Calculate the minimum surface area of square-based prisms and cylinders with a fixed volume.

### Try This

You build a square-based prism using $36$ cubes.

[:material-image-outline: Figure: A set of colourful cube blocks. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT1/MT1-08/MT1-08-P1/Blocks.jpg){ .figure-link }

<small>Source: Blocks - Vladimirs/iStock/Getty Images</small>

<!-- -->

a.  What could be the dimensions of the prism?
b.  Organize your answers from question a) in a table to determine which dimensions would result in the prism having the smallest surface area.

## Minimizing Surface Area of Square-Based Prisms

### Try This Revisited

!!! info ""

    You build a square-based prism using $36$ cubes.

    <!-- -->

    a.  What could be the dimensions of the prism?
    b.  Organize your answers from question a) in a table to determine which dimensions would result in the prism having the smallest surface area.

#### Solution — Part A

Since there are $36$ cubes and the base of the prism is a square, we will first determine the possible areas for the base then use this to find the corresponding height of the prism.

The area of the base must be a perfect square that is a factor of $36$. The area could be $1$, $4$, $9$, or $36$.

We can find the base length of each prism by finding the positive square root of the base area, to get $1$, $2$, $3$, and $6$.

The height of each prism is $36$ divided by the base area, to get $36$, $9$, $4$, and $1$.

With $36$ cubes, the dimensions of a square based prism could be

$1\times1\times36$

![](../../../assets/cemc/measurement-geometry-and-trigonometry/145ef7be-TTR-1.svg)

$2\times2\times9$

![](../../../assets/cemc/measurement-geometry-and-trigonometry/8d4aa851-TTR-2.svg)

$3\times3\times4$

![](../../../assets/cemc/measurement-geometry-and-trigonometry/fea9649d-TTR-3.svg)

$6\times6\times1$

![](../../../assets/cemc/measurement-geometry-and-trigonometry/ef351857-TTR-4.svg)

#### Solution — Part B

From Solution 1, we know the possible dimensions for the square-based prism. We will use these to calculate their surface areas.

The surface area of a square-based prism is composed of two congruent squares for the top and bottom and four congruent rectangles for the sides. The formula is $SA=2s^2+4sh$, where $s$ is the base length and $h$ is the height of the prism.

| Base Length,<br>$s$ | Height,<br>$h=\dfrac{36}{s^2}$ | Surface Area,<br>$SA=2s^2+4sh$ |
| --- | --- | --- |
| $1$ | $36$ | $2\left(1^2\right)+4\left(1\right)\left(36\right)=146$ |
| $2$ | $9$ | $2\left(2^2\right)+4\left(2\right)\left(9\right)=80$ |
| $3$ | $4$ | $2\left(3^2\right)+4\left(3\right)\left(4\right)=66$ |
| $6$ | $1$ | $2\left(6^2\right)+4\left(6\right)\left(1\right)=96$ |

With $36$ cubes, the square-based prism with the smallest surface area has dimensions $3\times3\times4$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/fea9649d-TTR-3.svg)

Notice that for each of the other $3$ prisms, at least two sides of every cube are part of the prism's surface.

For the minimal prism, some of the cubes only have one side on the surface and two cubes are completely hidden from view. This is possible because all of the dimensions are greater than $2$.

### Explore This 1

#### Description

Given a square-based prism with a fixed volume of $64$, how do changes in the base length affect the height and the surface area? What are the dimensions when the surface area is a minimum?

For length of base values from $1.6$ to $9$, the side length of the base versus the surface area of the prism is graphed.

![The curve decreases as base length increases until base length 4. Then the curve increases as base length increases. SA is represented along the y-axis, where base length is represented along the x-axis.](../../../assets/cemc/measurement-geometry-and-trigonometry/2a38f523-MT1-08-P2-XT1.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)</small>

Observe the following square-based prisms. Recall that volume is fixed at $64$.

**Length of Base $=2$**

![A square-based prism with width and length 2, and height 16.](../../../assets/cemc/measurement-geometry-and-trigonometry/a53f20a8-xt-summary-1.svg)

Height $=16$

Surface Area $=136$

**Length of Base $=4$**

![A square-based prism with width and length 4, and height 4.](../../../assets/cemc/measurement-geometry-and-trigonometry/6348cf21-xt-summary-2.svg)

Height $=4$

Surface Area $=96$

**Length of Base $=8$**

![A square-based prism with width and length 8, and height 1.](../../../assets/cemc/measurement-geometry-and-trigonometry/3680cf0e-xt-summary-3.svg)

Height $=1$

Surface Area $=160$

#### Interactive Version

[Rectangular Prism Dimensions and Surface Area](https://ggbm.at/hffz98uh)

### Explore This 1 Summary

Based on the Explore This activity, we've put together three sample square based prisms in the following table.

|   |   |   |   |
| --- | --- | --- | --- |
| Sample Square-<br> Based Prisms | ![A square-based prism which is tall and thin.](../../../assets/cemc/measurement-geometry-and-trigonometry/a53f20a8-xt-summary-1.svg) | ![A square-based prism which looks to be cube-like in shape.](../../../assets/cemc/measurement-geometry-and-trigonometry/6348cf21-xt-summary-2.svg) | ![A square-based prism which is short and wide.](../../../assets/cemc/measurement-geometry-and-trigonometry/3680cf0e-xt-summary-3.svg) |
| Base Length | $2$ | $4$ | $8$ |
| Width | $2$ | $4$ | $8$ |
| Height | $16$ | $4$ | $1$ |
| Volume | $64$ | $64$ | $64$ |
| Surface Area | $136$ | $96$ | $160$ |

As we compare the numbers in each row from left to right, the base length increases.

You might have noticed in the activity or in the table of sample prisms that the volume of the square based prism was constant and always the same.

You might have noticed that when starting with a small base length value, as the base length increased, the height of the prism decreased. However, as the base length increased, the surface area of the prism decreased at first, then later increased.

There was a point when the surface area of the prism was a minimum. The minimum surface area occurred when the length, width, and height of the prism were equal; In other words, when the prism was a cube..

### Minimizing the Surface Area of a Square-Based Prism

For a square-based prism with a fixed volume, there are many possible base length and height combinations with different surface areas. We could have a tall and skinny prism, a cube-like prism, or a short and wide prism, all with the same volume.

![A tall and skinny square-based prism.](../../../assets/cemc/measurement-geometry-and-trigonometry/a6565799-surface-area-square-based-1.svg)

![A cube-like square-based prism.](../../../assets/cemc/measurement-geometry-and-trigonometry/7a12f500-surface-area-square-based-2.svg)

![A short and wide square-based prism.](../../../assets/cemc/measurement-geometry-and-trigonometry/50ec8706-surface-area-square-based-3.svg)

!!! info ""

    For a square-based prism with a fixed volume, the minimum surface area occurs when the base length and the height are equal or when the prism is a cube. This is because, for a cube, more of its volume is hidden from view.

    For a cube with side length $s$, the volume and surface area can be calculated using the formulas

    $V=s^3$

    $SA=6s^2$

    For the surface area calculation, we have $6$ for each of the square faces.

### Example 1

!!! info ""

    To minimize the heat loss for hot food in a container, the surface area of the container should be a minimum. The interior of an insulated container is a square-based prism with a volume of $9000$ cm<sup>3</sup>. Determine the interior dimensions of the container with minimal heat loss. Round your answers to 1 decimal place.

??? success "Solution"

    Cold food does not taste the same as a hot steaming dish. Preventing heat loss is extremely important to restaurants that deliver food to their customers. To minimize the heat loss and the surface area, the interior of the container must be a cube.

    Let $s$ represent the side length of the interior of the container in cm.

    The volume of the container is $9000$ cm<sup>3</sup> so we can write this as an equation.

    $$
    \begin{align*} V &=s^{3} \\ 9000 &=s^{3} \\ \sqrt[3]{9000} &=s \\ 20.80 \ldots &=s \end{align*}
    $$

    The interior of the container should have dimensions of approximately $20.8$ cm by $20.8$ cm by $20.8$ cm.

### Check Your Understanding 1

#### Question

The volume of a square-based prism is $285$. Determine the dimensions of the prism so that the surface area is a minimum.

Round your answer to 1 decimal place.

??? success "Answer"

    Base Length $=6.6$

    Base Width $=6.6$

    Height $=6.6$

    **Feedback**

    To minimize the surface area, the prism must be a cube.

    $$
    \begin{align*} V &=s^{3} \\ 285 &=s^{3} \\ \sqrt[3]{285} &=s \\ 6.58 \ldots &=s \end{align*}
    $$

    A prism with dimensions $6.6 \times 6.6 \times 6.6$ would have the minimum surface area.

### Example 2

!!! info ""

    Packages of PlayClay are sold in square-based cardboard boxes with a volume of $150$ cm<sup>3</sup>. Last year, $680~000$ boxes of PlayClay were manufactured. If cardboard costs $\$1.4$ per square metre, determine the minimum amount PlayClay could have spent on cardboard last year.

    [:material-image-outline: Figure: Rocket made out of clay. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT1/MT1-08/MT1-08-P2/ex2-rocket.jpg){ .figure-link }

    <small>Source: Rocket - Professor25/iStock/Getty Images</small>

??? success "Solution"

    To determine the minimum cost of cardboard, we need to know the minimum surface for each box and then multiply that number by the $680~000$ boxes sold. To determine how much cardboard one box requires, we need to know the dimensions of each box.

    A box must be a cube for its surface area to be a minimum.

    Let $s$ represent the side length of a box in cm.

    $$
    \begin{align*} V&=s^3 \\ 150 &=s^3 \\ \sqrt[3]{150}&=s \\ 5.313\ldots &= s \end{align*}
    $$

    To determine the amount of cardboard a box needs, we need to determine its minimum surface area:

    $$
    \begin{align*} SA&=6s^2 \\ &= 6\left(5.313\ldots\right)^2\\ &= 169.386\ldots \end{align*}
    $$

    The total amount of cardboard is

    $$
    \begin{align*} SA_{\textrm{Total}}&=\left(\textrm{Number of Boxes}\right)\left(SA\right) \\ &= 680~000\left(169.386\ldots\right)\\ &= 115~182~809.935\ldots \end{align*}
    $$

    Notice that the total amount of cardboard is calculated in cm<sup>2</sup> but the cost of the cardboard is given as $\$1.4$/m<sup>2</sup>.

    !!! info ""

        $$
        \begin{align*} 1 \text{ m}^2 &= 1\text{ m}\times 1 \text{ m}\\ &=100 \text{ cm}\times 100 \text{ cm}\\ &=10~000 \text{ cm}^2 \end{align*}
        $$

    We must divide by $10~000$, so the amount of cardboard is approximately $11~518.28$ m<sup>2</sup>.

    The total cost is

    $$
    \begin{align*} \text{Cost}&=1.4\left(11~518.28\ldots\right) \\ &= 16~125.593\ldots \end{align*}
    $$

    Last year, PlayClay spent at least $\$16~125.59$ on cardboard.

    !!! info ""

        Did You Know?

        Paper products are classified by their size and their weight. For example, $20$ lb bond paper is often used for letters but $100$ lb cardstock is thicker, stiffer, and used for report covers.

### Check Your Understanding 2

#### Question

The volume of a square-based prism is $294$. Determine the minimum surface area.

Round your answer to 1 decimal place.

??? success "Answer"

    Surface area $=265.3$

    **Feedback**

    To minimize the surface area, the prism must be a cube.

    $\begin{aligned} V &=s^{3} \\ 294 &=s^{3} \\ \sqrt[3]{294} &=s \\ 6.649 \ldots &=s \end{aligned}$

    $\begin{aligned} S A &=6 s^{2} \\ &=6(6.649 \ldots)^{2} \\ &=265.287 \dots \end{aligned}$

    The minimum surface area of the prism would be approximately $265.3$.

## Minimizing Surface Area of Cylinders

### Canned Goods

Have you noticed that similar products on store shelves come in similar sized or shaped cans?

You can probably guess what is in this can, even though it does not have a label.

[:material-image-outline: Figure: A short and wide cylindrical food can with a tab on the top to help open the container. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT1/MT1-08/MT1-08-P3/tuna-can.jpg){ .figure-link }

<small>Source: Tin Can - Ninell\_Art/iStock/Getty Images</small>

When consumers walk through the grocery store, the shape and size of the items help them recognize what the products are.

Have you noticed that many cans are cylinders?

Round cans have some practical advantages over other shapes. Compared to rectangular cans, they are stronger. Though cylinders will dent, they are less likely to break and leak their contents.

For the same volume, round cans require less material and less sealing to manufacture.

!!! info ""

    Did You Know?

    Condensed canned soup was invented by chemist Dr. John T. Dorrance in 1897. Condensing soup enables it to be packaged in a smaller container, saving on material and shipping costs compared to “ready-to-eat” soups.

### Explore This 2

#### Description

A cylinder has a fixed volume of $400$. As the radius changes, what happens to the height and the surface area? What are the dimensions of the cylinder when the surface area is a minimum?

![A cylinder.](../../../assets/cemc/measurement-geometry-and-trigonometry/b506b304-xt-summary-2.svg)

Observe the following table of values.

| Radius | Height | Surface Area |
| --- | --- | --- |
| $6.5$ | $3$ | $388.5$ |
| $6$ | $3.5$ | $359.5$ |
| $5.5$ | $4.2$ | $335.5$ |
| $5$ | $5.1$ | $371.1$ |
| $4.5$ | $6.3$ | $305$ |
| $4$ | $8$ | $300.5$ |
| $3.5$ | $10.4$ | $305.5$ |
| $3$ | $14.1$ | $323.2$ |
| $2.5$ | $20.4$ | $359.3$ |
| $2$ | $31.8$ | $425.1$ |
| $1$ | $56.6$ | $547.5$ |

#### Interactive Version

[Surface Area of Cylinders](https://ggbm.at/p2qf69vu)

### Explore This 2 Summary

From the explore this, here are three sample cylinders you might have seen.

|   |   |   |   |
| --- | --- | --- | --- |
| Sample Cylinders | ![A tall and thin cylinder.](../../../assets/cemc/measurement-geometry-and-trigonometry/e54626fd-xt-summary-1.svg) | ![A cylinder with height about the same as the diameter.](../../../assets/cemc/measurement-geometry-and-trigonometry/b506b304-xt-summary-2.svg) | ![A wide and short cylinder.](../../../assets/cemc/measurement-geometry-and-trigonometry/b48a5e39-xt-summary-3.svg) |
| Radius | $2$ | $4$ | $6$ |
| Height | $\approx 31.8$ | $\approx 8.0$ | $\approx 3.5$ |
| Volume | $400$ | $400$ | $400$ |
| Surface Area | $\approx 425.1$ | $\approx 300.5$ | $\approx 359.5$ |

As we compare the values in each row from left to right, the cylinder's radius increases.

You might have noticed in the activity or in the volume row of the table that the volume on the cylinder was constant.

Starting with a small radius, as the radius of the cylinder increased, you might have noticed that the height of the cylinder decreased. As the radius of the cylinder increased, the surface area decreased at first, then later increased.

When the surface area was a minimum, the height of the cylinder was approximately double the radius. Or you can say that the height and the diameter of the cylinder were almost equal. In fact, the minimum surface area occurs when the height is exactly equal to the diameter of the cylinder.

### Minimizing Surface Area of Cylinders With Fixed Volume

Given the volume of a cylinder, there are many possible combinations for the radius and the height.

These three cylinders all have a volume of $400$, however, the surface areas of the cylinders are different.

![Cylinder with radius equal 3 and height equal 14.2.](../../../assets/cemc/measurement-geometry-and-trigonometry/f0fbf56d-sa-cylinder-examples-1.svg)

$SA \approx 323$

![Cylinder with radius equal 4 and height equal 8.](../../../assets/cemc/measurement-geometry-and-trigonometry/87570b5e-sa-cylinder-examples-2.svg)

$SA \approx 301$

![Cylinder with radius equal 12 and height equal 3.5.](../../../assets/cemc/measurement-geometry-and-trigonometry/d13f4b41-sa-cylinder-examples-3.svg)

$SA \approx 360$

!!! info ""

    For a cylinder with a fixed volume $V$, the minimum surface area occurs when the height is double the radius.

    ![A cylinder with radius r and height 2r.](../../../assets/cemc/measurement-geometry-and-trigonometry/38e59499-min-sa-cylinder.svg)

Notice that the diameter of this cylinder is equal to its height. This cylinder is “cube-like” in shape.

### Example 3

!!! info ""

    A can is to hold $796$ mL of soup. Determine the dimensions of the can that would minimize the metal needed to make the can. Round your answers to 1 decimal place.

??? success "Solution"

    Changes in the design of cans have saved manufacturers millions in raw materials and shipping costs, as cans have become lighter.

    To minimize the metal for the can, we need the minimum surface area so the height of the cylinder must be double the radius.

    Let $r$ represent the radius and $h=2r$ represent the height of the can in cm.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/38e59499-min-sa-cylinder.svg)

    The formula for the volume of a cylinder is $V=\pi r^2 h$. We will substitute the information we know into the volume formula and solve for $r$.

    The volume of the soup is $796$ mL $= 796$ cm<sup>3</sup>. So we can replace $V$ in the equation. We can also replace the height with $2r$. So simplifying the equation, we get

    $$
    \begin{align*} V &=\pi r^{2} h \\ 796 &=\pi r^{2}(2 r) \\ 796 &=2 \pi r^{3} \\ r^{3} &=\frac{796}{2 \pi} \\ r &=\sqrt[3]{\frac{398}{\pi}} \\ r &=5.02 \ldots \end{align*}
    $$

    The radius is approximately $5$ cm, so

    $$
    \begin{align*} h=2 r=10.04 \ldots \end{align*}
    $$

    A can with an approximate radius of $5.0$ cm and a height of $10.0$ cm would require the minimum amount of metal.

### Check Your Understanding 3

#### Question

A cylinder has a volume of $768.5$ cm<sup>3</sup>. Determine the dimensions of the cylinder if the surface area is a minimum.

Round your answers to 1 decimal place.

??? success "Answer"

    Radius is $5$ cm. Height is $9.9$ cm.

    **Feedback**

    For the minimum surface area, the height of the cylinder is double the radius.

    Let $r$ represent the radius and $h=2r$ represent the height of the cylinder.

    Substitute information into the volume formula and solve for $r$.

    $\begin{aligned} V &=\pi r^{2} h \\ 768.5 &=\pi r^{2}(2 r) \\ 768.5 &=2 \pi r^{3} \\ r^{3} &=\frac{768.5}{2 \pi} \\ r &=\sqrt[3]{\frac{384.25}{\pi}} \\ r &=4.963 \ldots \end{aligned}$

    $h =2 r=9.927 \ldots$

    Therefore, the radius of the cylinder is approximately $5.0$ cm and the height is approximately $9.9$ cm.

### Volume and Surface Area of Optimal Cylinders

!!! info ""

    Recall

    The optimal cylinder has a height that is double its radius.

Let's investigate how this relationship affects the formulas for its volume and surface area.

Let $r$ represent the radius and $h=2r$ represent the height of the cylinder.

We will substitute $h=2r$ into each formula so that $r$ is the only unknown dimension and then simplify.

**Volume**

$$
\begin{align*} V&=\pi r^2 h \\ V&=\pi r^2 \left(2r\right) \\ V&=2\pi r^3 \end{align*}
$$

**Surface Area**

$$
\begin{align*} SA&=2\pi r^2 +2\pi rh \\ SA&=2\pi r^2 +2\pi r\left(2r\right) \\ SA&=2\pi r^2 + 4\pi r^2 \\ SA&=6\pi r^2 \end{align*}
$$

The volume and surface area formulas for the optimal cylinder only depend on the radius, $r$.

<!-- -->

-   $V=2\pi r^3$
-   $SA=6\pi r^2$

You know that for a cube, its surface area is made of $6$ squares.

Did you notice that for the "cube-like" cylinder, its surface area is equal to that of $6$ circles?

![A cube with side length s.](../../../assets/cemc/measurement-geometry-and-trigonometry/dcce4503-optimal-2.svg)

**$SA = 6\left(s^2\right)$**

![A cylinder with radius r and height 2r.](../../../assets/cemc/measurement-geometry-and-trigonometry/fedd0d38-optimal-1.svg)

**$SA=6\left(\pi r^2\right)$**

### Example 4

!!! info ""

    A cylindrical container of peanuts has a volume of $450$ cm<sup>3</sup>. What is the minimum amount of cardboard needed to make the container? Round your answer to 1 decimal place.

??? success "Solution"

    For the minimum amount of cardboard, we must have an optimal cylinder with

    <!-- -->

    -   $V=2\pi r^3$
    -   $SA=6\pi r^2$

    We know the volume is $450$ cm<sup>3</sup> so we can substitute and solve for $r$.

    $$
    \begin{align*} V&=2\pi r^3\\ 450&=2\pi r^3\\ r^3&=\dfrac{450}{2\pi}\\ r&=\sqrt[3]{\dfrac{225}{\pi}}\\ r&= 4.15\ldots \end{align*}
    $$

    Now, we can calculate the minimum surface area.

    $$
    \begin{align*} SA&=6\pi r^2\\ SA&= 6\pi \left(4.15\ldots\right)^2\\ SA&= 325.07\ldots \\ \end{align*}
    $$

    The minimum amount of cardboard needed is approximately $325.1$ cm<sup>2</sup>.

### Check Your Understanding 4

#### Question

A cylinder has a volume of $230.6$ cm<sup>3</sup>. Determine the minimum surface area.

Round your answer to 1 decimal place.

??? success "Answer"

    Surface area is $208.2$ cm<sup>2</sup>.

    **Feedback**

    For the minimum surface area, we must have an optimal cylinder with

    <!-- -->

    -   $V = 2\pi r^3$
    -   $SA = 6 \pi r^2$

    We know the volume must be $230.6$ so we can substitute and solve for $r$.

    $$
    \begin{align*} V &=2 \pi r^{3} \\ 230.6 &=2 \pi r^{3} \\ r^{3} &=\frac{230.6}{2 \pi} \\ r &=\sqrt[3]{\frac{115.3}{\pi}} \\ r &=3.323 \ldots \end{align*}
    $$

    Now, we can calculate the minimum surface area.

    $$
    \begin{align*} S A &=6 \pi r^{2} \\ S A &=6 \pi(3.323 \ldots)^{2} \\ S A &=208.171 \ldots \end{align*}
    $$

    The minimum surface area is $208.2$ cm<sup>2</sup>.

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, we learned the following:

    <!-- -->

    -   Square-based prisms with the same volume may have different surface areas.

    -   Cylinders with the same volume may have different surface areas.

    -   Given the volume of a cylinder or square-based prism, the minimium surface area can be estimated using a table of values or a graph.

    -   For a square-based prism, the minimum surface area occurs when the prism is a cube.

        <!-- -->

        -   The dimensions of the cube can be found algebraically by solving for $s$ in the formula $V=s^3$, where $V$ is the given volume and $s$ is the side length of the cube.
        -   The surface area of the cube is equal to $6$ squares, $SA=6s^2$.

    -   For a cylinder, the minimum surface area occurs when the diameter and the height are equal. That is, when the cylinder is cube-like, $h=2r$ where $h$ is the height and $r$ is the radius of the cylinder.

        <!-- -->

        -   Given the volume $V$, the radius can be found by solving for $r$ in the formula $V=2\pi r^3$.
        -   The minimum surface area is equal to $6$ circles, $SA=6\pi r^2$.

### Take It With You

A $2$ L can of juice is in the shape of a cylinder. The top and the bottom are made of a metal that costs $3$ cents per cm<sup>2</sup> while the metal for the sides costs $2$ cents per cm<sup>2</sup>.

Use a table or a graph to find the dimensions, in cm, that would minimize the cost of metal to make the can.

Hint: The answer is **not** cube-like.

!!! info ""

    Recall

    $1$ L = $1000$ cm<sup>3</sup>

## Explore This 1

### Explore This 1

#### This review item is taken from* Minimizing Surface Area of Square-Based Prisms.

<div class="applet" style="aspect-ratio: 801 / 457"><iframe src="https://www.geogebra.org/material/iframe/id/hffz98uh/width/801/height/457/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/hffz98uh)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/hffz98uh#](https://ggbm.at/hffz98uh)</small>

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Minimizing Surface Area of Square-Based Prisms.

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Minimizing Surface Area of Square-Based Prisms.

## Explore This 2

### Explore This 2

#### This review item is taken from* Minimizing Surface Area of Cylinders.

<div class="applet" style="aspect-ratio: 800 / 486"><iframe src="https://www.geogebra.org/material/iframe/id/p2qf69vu/width/800/height/486/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/p2qf69vu)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/p2qf69vu#](https://ggbm.at/p2qf69vu)</small>

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Minimizing Surface Area of Cylinders.

## Check Your Understanding 4

### Check Your Understanding 4

#### This review item is taken from* Minimizing Surface Area of Cylinders.

## Exercises

1.  Wenqian is planning to buy some angelfish and needs to design the size and shape of the square-based aquarium they will live in. His research shows that there should be about $8$ L of water per fish. In order for the water to lose as little heat as possible, the surface area of the aquarium should be minimized. What are the dimensions of the square-based aquarium that will support $5$ fish and minimize heat loss? Round your answers to one decimal place.

    [:material-image-outline: Figure: An colourful angelfish. (view at CEMC)](https://courseware.cemc.uwaterloo.ca/web/Grades9005/Public_Html/MT1/MT1-08/MT1-08-EAS/AngelFish.jpg){ .figure-link }

    <small>Source: Angelfish - mirecca/iStock/Getty Images</small>

2.  Selina wants to design a travel mug that will keep her coffee hot for the longest amount of time. She wants it to be cylindrical and hold a volume of $591$ mL. What dimensions should Selina use for the travel mug? Round your answers to one decimal place.

    [:material-image-outline: Figure: A steel coffee mug. (view at CEMC)](https://courseware.cemc.uwaterloo.ca/web/Grades9005/Public_Html/MT1/MT1-08/MT1-08-EAS/Cup.jpg){ .figure-link }

    <small>Source: Mug - DonNichols/iStock/Getty Images</small>

3.  Forty-eight QuadCube puzzles are shipped in a square-based box. The dimensions for one QuadCube are $5.7$ cm by $5.7$ cm by $5.7$ cm. What are the most efficient dimensions of the box?

4.  Ice has a density of $0.92$ g/cm<sup>3</sup>. What dimensions would minimize the melting of a $1$ kg block of ice? Round your answers to one decimal place.

5.  A can of soda contains $355$ mL of liquid.

    <!-- -->

    a.  What dimensions would minimize the amount of aluminum needed to make the cans? Round your answers to one decimal place.
    b.  A manufacturer currently makes cans with a diameter of $5.8$ cm and a height of $13.4$ cm. If the manufacturer switches to making cans with the dimensions found in part a), what percent of aluminum would be saved?

6.  Beans come in cylindrical $300$ mL cans and these are packed in square-based boxes with $36$ cans each. Assuming the most efficient packaging for both the cans and the cases, what are the dimensions of the box? Round your answers to one decimal place.

7.  A company that produces soup has hired you as a consultant to help them decide whether to package their soup in cylindrical or square-based prism containers.

    <!-- -->

    a.  Each container is to hold $1$ L of soup and the packaging material costs $\$0.03$ per $10$ cm<sup>2</sup>. What is the difference in cost between the optimal cylindrical container and the optimal square-based prism container? Round your answer to the nearest cent.
    b.  The company needs to ship the soup containers to stores in trucks. Explain which container is more efficient to pack and transport.

8.  A movie theatre is designing an open-top container for their medium popcorn. They want the container to have a capacity of $3.5$ L.

    <!-- -->

    a.  What dimensions for a square-based prism should they use to minimize the amount of packaging needed? Round your answers to one decimal place.

        [:material-image-outline: Figure: A square-based prism holding popcorn. (view at CEMC)](https://courseware.cemc.uwaterloo.ca/web/Grades9005/Public_Html/MT1/MT1-08/MT1-08-EAS/PopcornBox.jpg){ .figure-link }

        Source: Popcorn Box -\
        filipfoto/iStock/Getty Images

    b.  What dimensions for a cylinder should they use to minimize the amount of packaging needed? Round your answers to one decimal place.

        [:material-image-outline: Figure: A cylinder-shaped container holding popcorn. (view at CEMC)](https://courseware.cemc.uwaterloo.ca/web/Grades9005/Public_Html/MT1/MT1-08/MT1-08-EAS/PopcornTub.jpg){ .figure-link }

        Source: Popcorn Tub -\
        belchonock/iStock/Getty Images

9.  Examine the answers in the previous question.

    <!-- -->

    a.  Make a conjecture for a formula that could be used to determine the optimal dimensions of an open-top square-based prism given its volume $V$.
    b.  Make a conjecture for a formula that could be used to determine the optimal dimensions of an open-top cylinder given its volume $V$.

??? success "Answers"

    1.  $34.2$ cm by $34.2$ cm by $34.2$ cm

    2.  Radius $4.5$ cm, height $9.1$ cm

    3.  $22.8$ cm by $22.8$ cm by $17.1$ cm

    4.  $10.3$ cm by $10.3$ cm by $10.3$ cm

    5.  <!-- -->

        a.  Radius $3.8$ cm, height $7.7$ cm
        b.  Approximately $6.6\%$

    6.  $21.8$ cm by $21.8$ cm by $29.0$ cm

    7.  <!-- -->

        a.  Square-based prism costs more than cylinder, approximately $\$0.14$ more per container.
        b.  Square-based prisms are more efficient to pack because there is less wasted space. Cylinder containers will always have some space between them.

    8.  <!-- -->

        a.  Square base length $19.1$ cm, height $9.6$
        b.  Radius $10.4$ cm, height $10.3$ cm

    9.  <!-- -->

        a.  Square base length $2\sqrt[3]{\dfrac{V}{4}}$, height $\sqrt[3]{\dfrac{V}{4}}$
        b.  Radius $\sqrt[3]{\dfrac{V}{\pi}}$, height $\sqrt[3]{\dfrac{V}{\pi}}$

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  A travel mug that will keep Selina's coffee hot for the longest amount of time should have the minimum surface area. The cylinder with the minimum surface area will have a height equal to twice the radius. The formula for the volume of such a cylinder is

        $$
        \begin{align*} V&=2\pi r^3 \\ 591 &= 2 \pi r^3\\ r^3&= \dfrac{591}{2\pi}\\ r&=\sqrt[3]{\dfrac{591}{2\pi}}\\ &=4.5478\ldots\\ h&=2r=9.0596\ldots \end{align*}
        $$

        Selina's travel mug should have a radius of $4.5$ cm and a height of $9.1$ cm.

    3.  There is no solution provided for this question.

    4.  The melting of the ice will be slowest when the surface area is minimized. If the ice is frozen in a cube it will have the least surface area.\
        To determine the dimensions of the block of ice, we need to first calculate the volume of the block then find the dimensions that will result in the minimum surface area. The relationship between density, mass, and volume is

        $$
        \text{Density}=\dfrac{\text{Mass}}{\text{Volume}}
        $$

        The density of ice is $0.92$ g/cm<sup>3</sup> and the mass of the block is $1$ kg $=1000$ g.

        $$
        \begin{align*} 0.92&=\dfrac{1000}{\text{Volume}}\\ \text{Volume}&= \dfrac{1000}{0.92} \\ &=1086.9565\ldots \end{align*}
        $$

        Now, find the side length of the cube of ice

        $$
        \begin{align*} V&=s^3\\ 1086.9565\ldots &=s^3\\ s&= \sqrt[3]{1086.9565\ldots} \\ &=10.2818\ldots \end{align*}
        $$

        A $1$ kg block of ice with dimensions $10.3$ cm by $10.3$ cm by $10.3$ cm will melt the slowest.

    5.  There is no solution provided for this question.

    6.  To determine the dimensions of the box, we must first find the dimension of the most efficient can.

        We know $300$ mL $=300$ cm<sup>3</sup> and the optimal cylinder has its height equal to twice its radius.

        First, calculate the radius of the optimal cylinder based on its volume:

        $$
        \begin{align*}V&=2 \pi r^3 \\300 &= 2 \pi r^3 \\r^3 &= \frac{300}{2 \pi} \\r &= \sqrt[3]{\dfrac{150}{\pi}} \\&= 3.627 \ldots\end{align*}
        $$

        The diameter and the height of a cube-like can of beans are both $2\times3.627\ldots=7.255\ldots$ cm.

        For the box of $36$ cans, the optimal square-based prism is a cube, so we will investigate the possibilities for various arrangements of the cans. The base layer of cans will have to be perfect squares which evenly divide $36$. Our options are $1^2=1$, $2^2=4$, $3^2=9$, and $6^2=36$. Logically, the first and the last options are much further from making a cube than the second or the third, so we will just focus on these two options.

        <!-- -->

        -   If the base layer is a $2$ cans by $2$ cans square, the height will be $36 \div 4 = 9$ cans. So the base length of the box is $2 \times 7.255 \ldots \approx 14.5$ cm and the height is $9 \times 7.255 \ldots \approx 65.3$ cm.
        -   If the base layer is a $3$ cans by $3$ cans square, the height will be $36 \div 9 = 4$ cans. So the base length of the box is $3 \times 7.255 \ldots \approx 21.8$ cm and the height is $4 \times 7.255 \ldots \approx 29.0$ cm. This is closer to a cube.

        The most efficient dimensions for the box are $21.8$ cm by $21.8$ cm by $29.0$ cm.

    7.  There is no solution provided for this question.

    8.  The volume of the container is $3.5$ L $=3500$ cm<sup>3</sup>.

        <!-- -->

        a.  Since there is no top on the container, we will use a table of values to determine the dimensions with the minimum surface area. If we change the base length $s$ systematically starting at $15$ cm, we can calculate the height and the surface area.

            The formula for the surface area is $SA=s^2+4sh$. Using the volume, we can find a formula for the height $h$.

            $$
            \begin{align*} V&=s^2 h\\ 3500&=s^2 h\\ h&=\dfrac{3500}{s^2} \end{align*}
            $$

            | Base Length<br>$s$ (cm) | Volume<br>$V$ (cm<sup>3</sup>) | Height<br>$h=\dfrac{3500}{s^2}$ (cm) | Surface Area<br>$SA=s^2+4sh$ (cm<sup>2</sup>) |
            | --- | --- | --- | --- |
            | $15$ | $3500$ | $\dfrac{3500}{15^2}\approx15.556$ | $15^2+4\left(15\right)\left(15.556\right)\\ \approx 1158.333$ |
            | $16$ | $3500$ | $13.672$ | $1131.000$ |
            | $17$ | $3500$ | $12.111$ | $1112.529$ |
            | $18$ | $3500$ | $10.802$ | $1101.778$ |
            | $19$ | $3500$ | $9.695$ | $1097.842$ |
            | $20$ | $3500$ | $8.750$ | $1100.000$ |
            | $21$ | $3500$ | $7.937$ | $1107.667$ |
            | $22$ | $3500$ | $7.231$ | $1120.364$ |
            | $23$ | $3500$ | $6.616$ | $1137.696$ |

            The minimum surface area has a base length close to $19$ cm. Starting with $18.6$ and using increments of $0.1$, we can find the dimensions needed to one decimal place.

            | Base Length<br>$s$ (cm) | Volume<br>$V$ (cm<sup>3</sup>) | Height<br>$h=\dfrac{3500}{s^2}$ (cm) | Surface Area<br>$SA=s^2+4sh$ (cm<sup>2</sup>) |
            | --- | --- | --- | --- |
            | $18.6$ | $3500$ | $10.117$ | $1098.648$ |
            | $18.7$ | $3500$ | $10.009$ | $1098.353$ |
            | $18.8$ | $3500$ | $9.903$ | $1098.121$ |
            | $18.9$ | $3500$ | $9.798$ | $1097.951$ |
            | $19.0$ | $3500$ | $9.695$ | $1097.842$ |
            | $19.1$ | $3500$ | $9.594$ | $1097.794$ |
            | $19.2$ | $3500$ | $9.494$ | $1097.807$ |
            | $19.3$ | $3500$ | $9.396$ | $1097.879$ |
            | $19.4$ | $3500$ | $9.300$ | $1098.009$ |

            According to the table, a popcorn container with a square base length of $19.1$ cm and a height of $9.6$ cm will use the least amount of material.

        b.  Since there is no top on the cylindrical container, we will use a table of values to determine the dimensions with the minimum surface area. If we change the radius $r$ systematically starting at $8$ cm, we can calculate the height and the surface area.

            The formula for the surface area is $SA=\pi r^2+2\pi rh$. Using the volume, we can solve to find a formula for the height $h$.

            $$
            \begin{align*} V&=\pi r^2 h\\ 3500&=\pi r^2 h\\ h&=\dfrac{3500}{\pi r^2} \end{align*}
            $$

            | Base Length<br>$r$ (cm) | Volume<br>$V$ (cm<sup>3</sup>) | Height<br>$h=\dfrac{3500}{\pi r^2}$ (cm) | Surface Area<br>$SA=\pi r^2+2\pi rh$ (cm<sup>2</sup>) |
            | --- | --- | --- | --- |
            | $8$ | $3500$ | $\dfrac{3500}{\pi\left(8^2\right)}\approx17.408$ | $\pi\left( 8^2\right)+2\pi\left(8\right)\left(17.408\right)\\ \approx1076.062$ |
            | $9$ | $3500$ | $13.754$ | $1032.247$ |
            | $10$ | $3500$ | $11.141$ | $1014.159$ |
            | $11$ | $3500$ | $9.207$ | $1016.496$ |
            | $12$ | $3500$ | $7.737$ | $1035.723$ |

            The minimum surface area has a radius close to $10$ cm. Starting with $9.8$ and using increments of $0.1$, we can find the dimensions needed to one decimal place.

            | Base Length<br>$r$ (cm) | Volume<br>$V$ (cm<sup>3</sup>) | Height<br>$h=\dfrac{3500}{\pi r^2}$ (cm) | Surface Area<br>$SA=\pi r^2+2\pi rh$ (cm<sup>2</sup>) |
            | --- | --- | --- | --- |
            | $9.8$ | $3500$ | $11.600$ | $1016.004$ |
            | $9.9$ | $3500$ | $11.367$ | $1014.978$ |
            | $10.0$ | $3500$ | $11.141$ | $1014.159$ |
            | $10.1$ | $3500$ | $10.921$ | $1013.543$ |
            | $10.2$ | $3500$ | $10.708$ | $1013.126$ |
            | $10.3$ | $3500$ | $10.501$ | $1012.903$ |
            | $10.4$ | $3500$ | $10.300$ | $1012.872$ |
            | $10.5$ | $3500$ | $10.105$ | $1013.027$ |

            According to the table, a cylindrical popcorn container with a radius of $10.4$ cm and a height of $10.3$ cm will use the least amount of material.

    9.  There is no solution provided for this question.
