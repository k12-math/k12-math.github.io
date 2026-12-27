---
title: "Lesson 9: Maximizing the Volume of Cylinders and Square-Based Prisms"
source: "https://courseware.cemc.uwaterloo.ca/46/159/assignments/1221"
course: "Measurement, Geometry, and Trigonometry"
---

# Lesson 9: Maximizing the Volume of Cylinders and Square-Based Prisms

## Let's Start Thinking

### Travelling Light

Have you ever tried to squeeze one more item into your luggage or backpack?

It could have been your packing skills or maybe it was the shape of your luggage that was causing the trouble.

Changing the shape of a container can affect its capacity without necessarily changing the amount of materials needed to make the container. This is a real-world example of trying to do more with what is available.

[:material-image-outline: Figure: A pile of different types of suitcases. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT1/MT1-09/MT1-09-P1/luggage.jpg){ .figure-link }

<small>Source: Luggage - monticelllo/iStock/Getty Images</small>

In this lesson, we will make connections between the given surface area of three-dimensional objects such as cylinders and square-based prisms and the shape that maximizes their volume.

!!! abstract "Lesson goals"

    <!-- -->

    -   Given the surface area of a cylinder or square-based prism, recognize the optimal shape to maximize the volume.
    -   For a prism or cylinder with a fixed surface area, represent the relationship between the dimensions and the volume using a table of values and formulas.
    -   Calculate the maximum volume of prisms and cylinders with a given surface area.

### Try This

<!-- -->

a.  A square-based prism has a surface area of $54$ cm<sup>2</sup>. Determine the height of the prism if the base length is $2$ cm. What is the volume of this prism?

    ![A square-based prism with length and width 2 cm, and height h cm.](../../../assets/cemc/measurement-geometry-and-trigonometry/db8dec58-try-this.svg)

b.  Complete the table. Which prism has the greatest volume?

    | Base Length<br> (cm) | Area of Base<br> (cm<sup>2</sup>) | Surface Area<br> (cm<sup>2</sup>) | Height<br> (cm) | Volume<br> (cm<sup>3</sup>) |
    | --- | --- | --- | --- | --- |
    | $1$ |   | $54$ |   |   |
    | $2$ |   | $54$ |   |   |
    | $3$ |   | $54$ |   |   |
    | $4$ |   | $54$ |   |   |
    | $5$ |   | $54$ |   |   |

c.  Use a spreadsheet to repeat part b) for a square-based prism whose surface area is $96$ cm<sup>2</sup>. What are the dimensions of the prism with the greatest volume?

## Maximizing Volume of Square-Based Prisms

### Try This Revisited — Part A

!!! info ""

    <!-- -->

    a.  A square-based prism has a surface area of $54$ cm<sup>2</sup>. Determine the height of the prism if the base length is $2$ cm. What is the volume of this prism?

    ![A square-based prism with length and width 2 cm, and height h cm.](../../../assets/cemc/measurement-geometry-and-trigonometry/db8dec58-try-this.svg)

??? success "Solution"

    Imagine this prism is a model for a hotel room. The owners want to attract customers as well as control expenses. This could be done by building rooms with the greatest volume for a fixed amount of materials for the walls, floors, and ceilings.

    From the given information, we know that the surface area of the prism is $54$ cm<sup>2</sup>.

    The surface area formula for a square-based prism with base length $s$ and height $h$ is $SA=2s^2+4sh$.

    Substitute the values for surface area and base length, then solve for ‌$h$.

    $$
    \begin{align*} S A &=2 s^{2}+4 s h \\ 54 &=2\left(2^{2}\right)+4(2) h \\ 54 &=8+8 h \\ 46 &=8 h \\ 5.75 &=h \end{align*}
    $$

    Now we can calculate the volume.

    $$
    \begin{align*} V &=s^{2} h \\ &=2^{2}(5.75) \\ &=23 \end{align*}
    $$

    The height of the prism is $5.75$ cm and the volume of the prism is $23$ cm<sup>3</sup>

### Try This Revisited — Part B

!!! info ""

    <!-- -->

    b.  Complete the table.

        | Base Length<br> (cm) | Area of Base<br> (cm<sup>2</sup>) | Surface Area<br> (cm<sup>2</sup>) | Height<br> (cm) | Volume<br> (cm<sup>3</sup>) |
        | --- | --- | --- | --- | --- |
        | $1$ |   | $54$ |   |   |
        | $2$ |   | $54$ |   |   |
        | $3$ |   | $54$ |   |   |
        | $4$ |   | $54$ |   |   |
        | $5$ |   | $54$ |   |   |

        Which prism has the greatest volume?

??? success "Solution"

    Maximizing volume with a given surface area can enable manufacturers to fit more into packages that are made with the same amount of materials.

    You might have noticed that this question is similar to the previous question, but there are $5$ prisms instead of $1$.

    For many similar calculations, finding expressions for each column would be helpful. We can reuse a formula over and over again.

    So let $s$ be the base length in the first column.

    The second column, the area of the base, would be equal to $s^2$. So for $s = 1$, the area of the base would also be equal to $1$.

    For the height column, we can use a surface area formula: $2s^2+4sh$. Like in part a), we can use algebra to solve for $h$.

    $$
    \begin{align*} S A &=2 s^{2}+4 s h \\ S A-2 s^{2} &=4 s h \\ \frac{S A-2 s^{2}}{4 s} &=h \\ \frac{54-2 s^{2}}{4 s} &=h \end{align*}
    $$

    So when $s = 1$, the height would be $13$:

    $$
    \dfrac{54-2\left(1^2\right)}{4\left(1\right)}=13
    $$

    Finally, the volume column is equal to $s^2h$. So when $s = 1$, this is also $13$:

    $$
    1^2\left(13\right)=13
    $$

    We can complete the first row of the table using the values we've calculated.

    | Base Length<br> (cm) | Area of Base<br> (cm<sup>2</sup>) | Surface Area<br> (cm<sup>2</sup>) | Height<br> (cm) | Volume<br> (cm<sup>3</sup>) |
    | --- | --- | --- | --- | --- |
    | $s$ | $s^2$ | $2s^2+4sh$ | $\dfrac{SA-2s^2}{4s}$ | $s^2h$ |
    | $1$ | $1$ | $54$ | $\dfrac{54-2\left(1^2\right)}{4\left(1\right)}=13$ | $1^2\left(13\right)=13$ |
    | $2$ |   | $54$ |   |   |
    | $3$ |   | $54$ |   |   |
    | $4$ |   | $54$ |   |   |
    | $5$ |   | $54$ |   |   |

    Now take a moment to fill out the rest of the values of the table yourself.

    Substituting the base length from the first column into each of our formulas, we can fill in the rest of the cells on the table.

    | Base Length<br> (cm) | Area of Base<br> (cm<sup>2</sup>) | Surface Area<br> (cm<sup>2</sup>) | Height<br> (cm) | Volume<br> (cm<sup>3</sup>) |
    | --- | --- | --- | --- | --- |
    | $s$ | $s^2$ | $2s^2+4sh$ | $\dfrac{SA-2s^2}{4s}$ | $s^2h$ |
    | $1$ | $1$ | $54$ | $13$ | $13$ |
    | $2$ | $4$ | $54$ | $5.75$ | $23$ |
    | $3$ | $9$ | $54$ | $3$ | $27$ |
    | $4$ | $16$ | $54$ | $1.375$ | $22$ |
    | $5$ | $25$ | $54$ | $0.2$ | $5$ |

    Looking at the volume column, we see that the prism with the greatest volume has a base length of $3$ cm, a height of $3$ cm, and a volume of $27$ cm<sup>3</sup>. You might have noticed that the prism is a cube.

### Try This Revisited — Part C

!!! info ""

    <!-- -->

    c.  Use a spreadsheet to repeat part b) for a square-based prism whose surface area is $96$ cm<sup>2</sup>. What are the dimensions of the prism with the greatest volume?

??? success "Solution"

    The spreadsheet columns are set up similar to part b). The titles are "Base Length," "Area of Base," "Surface Area," "Height," and "Volume."

    |   | A | B | C | D | E |
    | --- | --- | --- | --- | --- | --- |
    | 1 | Base Length (cm) | Area of Base (cm^2) | Surface Area (cm^2) | Height (cm) | Volume (cm^3) |
    | 2 | 1 |   | 96 |   |   |
    | 3 | 2 |   | 96 |   |   |
    | 4 | 3 |   | 96 |   |   |
    | 5 | 4 |   | 96 |   |   |
    | 6 | 5 |   | 96 |   |   |
    | 7 | 6 |   | 96 |   |   |
    | 8 | 7 |   | 96 |   |   |

    Enter the expressions from part b) as formulas so the spreadsheet software will do the calculations for us. Cell references, like "A2", are used to tell the spreadsheet where to find the values to use in a formula.

    <!-- -->

    -   In cell B2, the base area is "=A2^2".
    -   In cell D2, the height is "=(96-2\*B2)/(4\*A2)".
    -   In cell E2, the volume is "=B2\*D2".

    |   | A | B | C | D | E |
    | --- | --- | --- | --- | --- | --- |
    | 1 | Base Length (cm) | Area of Base (cm^2) | Surface Area (cm^2) | Height (cm) | Volume (cm^3) |
    | 2 | 1 | =A2^2 | 96 | =(96-2\*B2)/(4\*A2) | =B2\*D2 |

    The formulas in row 2 can be copied and pasted into the rows below to finish our calculations.

    |   | A | B | C | D | E |
    | --- | --- | --- | --- | --- | --- |
    | 1 | Base Length (cm) | Area of Base (cm^2) | Surface Area (cm^2) | Height (cm) | Volume (cm^3) |
    | 2 | 1 | =A2^2 | 96 | =(96-2\*B2)/(4\*A2) | =B2\*D2 |
    | 3 | 2 | =A3^2 | 96 | =(96-2\*B3)/(4\*A3) | =B3\*D3 |

    Notice that when the base length is $7$, the height is negative, which is impossible. We must be cautious when using technology; a spreadsheet will calculate whatever is asked, even if it doesn't make sense in the real world.

    |   | A | B | C | D | E |
    | --- | --- | --- | --- | --- | --- |
    | 1 | Base Length (cm) | Area of Base (cm^2) | Surface Area (cm^2) | Height (cm) | Volume (cm^3) |
    | 2 | 1 | 1 | 96 | 23.50 | 23.50 |
    | 3 | 2 | 4 | 96 | 11.00 | 44.00 |
    | 4 | 3 | 9 | 96 | 6.50 | 58.50 |
    | 5 | 4 | 16 | 96 | 4.00 | 64.00 |
    | 6 | 5 | 25 | 96 | 2.30 | 57.50 |
    | 7 | 6 | 36 | 96 | 1.00 | 36.00 |
    | 8 | 7 | 49 | 96 | -0.07 | -3.50 |

    The prism with the greatest volume has length, width, and height of $4$ cm. It is a cube.

### Maximizing Volume of Square-Based Prisms

!!! info ""

    For a square-based prism with a fixed surface area $SA$, the volume is maximized when the prism is a cube.

    The side length $s$ of the prism can be found by solving the equation $SA=6s^2$.

    ![A cube with side length s.](../../../assets/cemc/measurement-geometry-and-trigonometry/ba101e64-optimal.svg)

### Example 1

!!! info ""

    A square-based prism has a surface area of $390$. Determine the exact dimensions of the prism that result in the greatest volume.

??? success "Solution"

    For the maximum volume, the prism must be a cube.

    Let $s$ represent the side length of the cube, $s\gt 0$.

    Substitute the given surface area and solve for $s$.

    $$
    \begin{align*} SA&=6s^2 \\ 390 &=6s^2\\65&=s^2\\s&=\sqrt{65}\end{align*}
    $$

    When the length, width, and height of the prism are $\sqrt{65}$, the volume of the prism is a maximum.

### Check Your Understanding 1

#### Question

A square-based prism has a surface area of $294$. Determine the exact dimensions of the prism when the volume is a maximum.

??? success "Answer"

    Each side of the prism is $\sqrt{49}$.

    **Feedback**

    For the maximum volume, the prism must be a cube.

    Let $s$ represent the side length of the cube, $s \gt 0$.

    Surface area is given. Use the surface area formula to substitute and solve for $s$.

    $$
    \begin{align*} S A &=6 s^{2} \\ 294 &=6 s^{2} \\ 49 &=s^{2} \\ s &=\sqrt{49} \end{align*}
    $$

    The volume of the prism is a maximim when the dimensions are $\sqrt{49} \times \sqrt{49} \times \sqrt{49}$.

### Optimal Prisms

Recall that optimizing means to find the maximum **or** the minimum solution.

You might have noticed the following in our work with prisms:

<!-- -->

-   For square-based prisms of fixed volume, the surface area is a minimum when the prism is a cube.
-   For square-based prisms of **fixed surface area**, the **volume is a maximum** when the prism is a cube.

The optimal prism is a cube in both cases.

### Example 2

!!! info ""

    Tonya has $1800$ cm<sup>2</sup> of plywood to build a rectangular box with a lid. Determine the maximum capacity of the box. Round your answer to 1 decimal place.

??? success "Solution"

    For the maximum capacity or volume, we need to first find the dimensions when the box is a cube.

    Let $s$ represent the side length of the box, $s\gt0$.

    An equation can be made with the given surface area to solve for $s$:

    $$
    \begin{align*} SA&=6s^2 \\ 1800&=6s^2 \\ 300&=s^2 \\ \sqrt{300}&=s \\ 17.32\ldots&= s \end{align*}
    $$

    Calculate the volume of the cube:

    $$
    \begin{align*} V&=s^3 \\ &= \left(17.32\ldots\right)^3 \\ &= 5196.15\ldots \end{align*}
    $$

    The maximum capacity of Tonya's box is $5196.2$ cm<sup>3</sup>.

### Check Your Understanding 2

#### Question

Determine the maximum volume of a square-based prism whose surface area is $1365$.

Round your answer to the nearest unit.

??? success "Answer"

    Maximum volume is $3431$.

    **Feedback**

    For the maximum volume, first find the dimensions when the prism is a cube.

    Let $s$ represent the side length of the prism, $s \gt 0$.

    Make an equation with the given surface area to solve for $s$.

    $$
    \begin{align*} S A &=6 s^{2} \\ 1365 &=6 s^{2} \\ 227.5 &=s^{2} \\ \sqrt{227.5} &=s \\ 15.083 \ldots &=s \end{align*}
    $$

    Calculate the volume of the cube.

    $$
    \begin{align*} V &=s^{3} \\ &=(15.083 \ldots)^{3} \\ &=3431.405 \dots \end{align*}
    $$

    The maximum volume of the prism is $3431$.

## Maximizing Volume of Cylinders

### Optimal Cylinder

Now let's shift our focus from square-based prisms to cylinders. Recall that the optimal cylinder is a rounded cube-like shape.

!!! info ""

    The height of an optimal cylinder is equal to the diameter of the cylinder, $h=d=2r$. We can label the radius of the cylinder as $r$ and the height as $2r$.

    <!-- -->

    -   For a cylinder of fixed volume, the surface area is minimized.
    -   For a cylinder of fixed surface area, the volume is maximized.

    **![A cylinder with radius r and height equals 2r.](../../../assets/cemc/measurement-geometry-and-trigonometry/8564195c-optimal.svg)**

### Optimal Cylinder Formulas

Since an optimal cylinder has a height that is $2$ times the radius, we can use algebra to rewrite the cylinder formulas so that they depend only on the radius by substituting $h=2r$.

**Volume of Optimal Cylinder**

$$
\begin{align*} V &=\pi r^{2} h \\ &=\pi r^{2}(2 r) \\ &=2 \pi r^{3} \end{align*}
$$

**Surface Area of Optimal Cylinder**

The surface area formula for a cylinder is equal to $2 \pi r^2$ for the two ends plus $2 \pi rh$ for the lateral area.

$$
\begin{align*} S A &=2 \pi r^{2}+2 \pi r h \\ &=2 \pi r^{2}+2 \pi r(2 r) \\ &=2 \pi r^{2}+4 \pi r^{2} \\ &=6 \pi r^{2} \end{align*}
$$

The volume of an optimal cylinder is $V=2\pi r^3$ and the surface area of an optimal cylinder is $SA = 6\pi r^2$. Let's apply this.

### Example 3

!!! info ""

    Including the lid, the outer surface of a cylindrical rope basket has an area of $4000$ cm<sup>2</sup>. Determine the dimensions of the basket, including the lid, that would maximize the volume. Round your answers to 1 decimal place.

    [:material-image-outline: Figure: A cylindrical rope basket. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT1/MT1-09/MT1-09-P3/basket.jpg){ .figure-link }

    <small>Source: Basket - OZ\_Media/iStock/Getty Images</small>

??? success "Solution"

    The basket maker may have a fixed amount of rope, but he can control the shape of his baskets. A basket with a greater volume may be more attractive to his customers because they can put more stuff inside.

    We need to determine the radius of the cylinder to answer this question. Let $r$ represent the radius of the cylinder in cm, $r \gt 0$, since this is a measurement.

    For the maximum volume, the cylinder must be the optimal shape, so we know that $h=2r$, $V=2\pi r^3$, and $SA=6\pi r^2$ ($6$ circles).

    Since the baskets surface area is $4000$, we can substitute and solve the equation for $r$.

    $$
    \begin{align*} S A &=6 \pi r^{2} \\ 4000 &=6 \pi r^{2} \\ \frac{4000}{6 \pi} &=r^{2} \\ r &=\sqrt{\frac{2000}{3 \pi}}=14.567 \ldots \end{align*}
    $$

    The height of the cylinder is double the result for the radius.

    $$
    \begin{align*} h=2 r=29.134 \ldots \end{align*}
    $$

    The volume of the basket is a maximum when the radius is approximately $14.6$ cm and the height is approximately $29.1$ cm.

### Check Your Understanding 3

#### Question

The surface area of a cylinder is $432\pi$. Determine the exact dimensions that maximize the volume of the cylinder.

??? success "Answer"

    Radius is $\sqrt{72}$. Height is $2 \sqrt{72}$.

    **Feedback**

    Let $r$ represent the radius of the optimal cylinder, $r \gt 0$.

    For the optimal cylinder, $h=2r$, $V=2\pi r^3$, $SA = 6\pi r^2$.

    To find $r$, substitute the surface area and solve the equation

    $\begin{aligned} S A &=6 \pi r^{2} \\ 432 \pi &=6 \pi r^{2} \\ 72 &=r^{2} \\ r &=\sqrt{72} \end{aligned}$

    $\begin{aligned} h=2 r=2 \sqrt{72} \end{aligned}$

    The cylinder will have a maximum volume when the radius is $\sqrt{72}$ and the height is $2 \sqrt{72}$.

### Example 4

!!! info ""

    A closed cylindrical tank is made with $300\:000$ cm<sup>2</sup> of sheet metal. What is the maximum capacity of the closed tank? Round your answer to the nearest litre.

??? success "Solution"

    !!! info ""

        Recall

        Formula for volume conversion:

        $1$ L $=1000$ cm<sup>3</sup>

    For the maximum capacity or volume, the tank must be an optimal cylinder.

    Let $r$ represent the radius of the tank, $r\gt 0$.

    The height, volume, and surface area of the cylinder are

    <!-- -->

    -   $h=2r$
    -   $V=2\pi r^3$
    -   $SA=6\pi r^2$

    Knowing the surface area, we can substitute and solve for $r$, then calculate the volume of the cylinder:

    $$
    \begin{align*} SA&=6\pi r^2 \\ 300\:000&=6\pi r^2 \\ \dfrac{300\:000}{6\pi}&=r^2 \\ r&=\sqrt{\dfrac{50\:000}{\pi}}= 126.15\ldots \end{align*}
    $$

    Calculate the volume of the cylinder, in cm<sup>3</sup>.

    $$
    \begin{align*} V&=2\pi r^3 \\ &= 2\pi \left(126.15\ldots\right)^3 \\ &= 12~615~662.61\ldots \end{align*}
    $$

    Since $1$ L $=1000$ cm<sup>3</sup>, the maximum capacity of the tank is approximately $12\:616$ L.

### Check Your Understanding 4

#### Question

Determine the maximum volume of a cylinder with a surface area of $833$.

??? success "Answer"

    The maximum volume is approximately $1846$.

    **Feedback**

    Let $r$ represent the radius of the optimal cylinder, $r \gt 0$.

    For the optimal cylinder, $h=2r$, $V=2\pi r^3$, $SA = 6\pi r^2$.

    To determine the volume, first find $r$ by substituting the surface area and solving the equation.

    $$
    \begin{align*} S A &=6 \pi r^{2} \\ 833 &=6 \pi r^{2} \\ \frac{833}{6 \pi} &=r^{2} \\ r &=\sqrt{\frac{833}{6 \pi}} \\ r &=6.647 \ldots \end{align*}
    $$

    Calculate the volume.

    $$
    \begin{align*} V &=2 \pi r^{3} \\ &=2 \pi(6.647 \ldots)^{3} \\ &=1845.846 \ldots \end{align*}
    $$

    The maximum volume of the cylinder is approximately $1846$.

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, we learned the following:

    <!-- -->

    -   For a prism or cylinder with a fixed surface area, the relationship between the dimensions and the volume can be represented using tables of values and formulas.

    -   Given the surface area of a square-based prism,

        <!-- -->

        -   the maximum volume occurs when the prism is a cube;
        -   the side length $s$ of the cube can be found by substituting the surface area into the formula $SA=6s^2$ and solving the equation;
        -   the volume of the cube can be calculated using the formula $V=s^3$.

    -   Given the surface area of a cylinder,

        <!-- -->

        -   the maximum volume occurs when the cylinder is cube-like in shape; that is, when the height is double the radius, $h=2r$, or the height is equal to the diameter, $h=d$;
        -   the radius $r$ of the optimal cylinder can be found by substituting the surface area into the fomula $SA=6\pi r^2$ and solving the equation;
        -   the volume of the optimal cylinder can be calculated using the formula $V=2\pi r^3$.

### Take It With You

#### Question

An open-top box is made by removing congruent squares from each corner of a $12 \times 14$ sheet of paper then folding up the sides. Using the table of values and the diagrams, determine the approximate side length of the squares that would maximize the volume of the resulting box.

Observe the sample configurations. The congruent squares that are removed range from length $0$ to $6$ and the samples are shown in increments of $0.5$.

| $X$ | Length | Width | Height | Volume |
| --- | --- | --- | --- | --- |
| $0$ | $12$ | $14$ | $0$ | $0$ |
| $0.5$ | $11$ | $13$ | $0.5$ | $71.5$ |
| $1$ | $10$ | $12$ | $1$ | $120$ |
| $1.5$ | $9$ | $11$ | $1.5$ | $148.5$ |
| $2$ | $8$ | $10$ | $2$ | $160$ |
| $2.5$ | $7$ | $9$ | $2.5$ | $157.5$ |
| $3$ | $6$ | $8$ | $3$ | $144$ |
| $3.5$ | $5$ | $7$ | $3.5$ | $122.5$ |
| $4$ | $4$ | $6$ | $4$ | $96$ |
| $4.5$ | $3$ | $5$ | $4.5$ | $67.5$ |
| $5$ | $2$ | $4$ | $5$ | $40$ |
| $5.5$ | $1$ | $3$ | $5.5$ | $16.5$ |
| $6$ | $0$ | $2$ | $6$ | $0$ |

The unfolded piece of paper and the folded piece of paper made into a box can be modelled in 2 and 3-dimensions, respectively. For example, at $X=3$, we have the following.

![The sheet of paper is laid on a 12 by 14 grid and squares of length 3 by 3 have been removed from each corner of the paper.](../../../assets/cemc/measurement-geometry-and-trigonometry/dfc972c5-MT1-09-P4-TIWY-2.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

![The paper sides are folded up into an open-top box. The base of the box is 6 by 8. The height of the box is 3.](../../../assets/cemc/measurement-geometry-and-trigonometry/5f80d6c1-MT1-09-P4-TIWY-1.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Interactive Version

[Maximizing Volume](https://ggbm.at/hvnbfaed)

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Maximizing Volume of Square-Based Prisms.

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Maximizing Volume of Square-Based Prisms.

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Maximizing Volume of Cylinders.

## Check Your Understanding 4

### Check Your Understanding 4

#### This review item is taken from* Maximizing Volume of Cylinders.

## Exercises

1.  Pearl is making square-based prism gift boxes for a party, each using $900$ cm<sup>2</sup> of cardboard. What dimensions should she use for the boxes if she wants to maximize how much the boxes will hold? Round your answers to 1 decimal place.

2.  A cylinder has the maximum volume for its surface area of $480$ cm<sup>2</sup>. What is the height of the cylinder? Round your answer to 1 decimal place.

3.  Rainbow Bright Paint Company has a $3000$ L vat of paint to package in cylindrical cans. Each can has a surface area of $2200$ cm<sup>2</sup>. What is the minimum number of paint cans needed to contain all of the paint in the vat?

4.  Jiordano makes gourmet jellybeans packaged in square-based prism boxes. The box dimensions are $7$ cm by $7$ cm by $12$ cm. Jiordano's friends suggest that the boxes could be shaped to have a greater capacity.

    <!-- -->

    a.  What is the greatest increase in volume that could be achieved using the same amount of packaging material to create a square-based box with different dimensions? Round your answer to 1 decimal place.
    b.  Describe two factors that Jiordano may consider for keeping the original box dimensions.

5.  Given the same surface area, which holds more, a square-based prism or a cylinder?

6.  What is the maximum number of sugar cubes that can be contained in a square-based box of a surface area $700$ cm<sup>2</sup> if each sugar cube has side lengths of $1.5$ cm?

7.  Milaan is designing a dessert made of a chocolate cylinder shell with a mousse filling. She has enough chocolate to cover an area of $1200$ cm<sup>2</sup> and she wants the chocolate cylinders to hold as much mousse as possible.

    <!-- -->

    a.  Determine the dimensions of the cylinders if Milaan makes $6$ desserts. Round your answers to one decimal place.
    b.  Calculate the volume of the mousse she would need, to the nearest millilitre.

8.  Dax wants to build a terrarium using $5400$ cm<sup>2</sup> of glass. The shape of the terrarium will be a square-based prism without a lid but with the maximum volume. What are the dimensions and volume of the terrarium?

    [:material-image-outline: Figure: Plants and soil inside of a fancy glass case. (view at CEMC)](https://courseware.cemc.uwaterloo.ca/web/Grades9005/Public_Html/MT1/MT1-09/MT1-09-EAS/Terrarium.jpg){ .figure-link }

    Source: Terrarium - dinachi/iStock/Getty Images

9.  A square-based box made of card stock requires $1$ cm of overlap on one of every pair of raw edges, as shown in the net. The total area of the material used, including the overlaps, is $600$ cm<sup>2</sup>.

    <!-- -->

    a.  Use a table of values or a spreadsheet to determine the dimensions of the box that will result in the maximum volume. Round your answers to 1 decimal place.
    b.  What is the maximum volume? Round your answer to 1 decimal place.

    ![The net of a rectangular prism where the rectangular side has length s and width h.](../../../assets/cemc/measurement-geometry-and-trigonometry/52d57b01-Q9.svg)

10. You are given a standard letter size piece of paper, $8.5$ inches by $11$ inches. You are only allowed to cut two circles and a rectangle to make the cylinder. If the cylinder is to have the maximum volume possible, determine its dimensions. Round your answers to 2 decimal places.

??? success "Answers"

    1.  $12.2$ cm by $12.2$ cm by $12.2$ cm

    2.  $10.1$ cm

    3.  $379$ cans

    4.  <!-- -->

        a.  $27.2$ cm<sup>3</sup>

        b.  Some sample answers:

            <!-- -->

            -   If the number of jellybeans in a box remains the same, customers may be less satisfied because there would be more empty space in a box.
            -   If the amount of empty space in a box remains the same, more jellybeans would be needed. A box would then cost more for Jiordano or his customers.
            -   The front face of the box would be smaller, $\left(8.504\dots\right)^2\approx72.25$ cm<sup>2</sup> compared to $7\times12=84$ cm<sup>2</sup>. There would be less space for the package design and may be less visible on a store shelf.

    5.  A cylinder holds more than a square-based prism with the same surface area.

    6.  $343$ sugar cubes

    7.  <!-- -->

        a.  Radius $3.3$ cm, height $6.5$ cm
        b.  $1303$ mL

    8.  Dimensions $42.4$ cm by $42.4$ cm by $21.2$ cm, volume is approximately $38~183.74$ cm<sup>3</sup>

    9.  <!-- -->

        a.  Base length $9.8$ cm, height $8.8$ cm
        b.  Volume $841.5$ cm<sup>3</sup>

    10. Radius $1.75$ cm, height $5.00$ cm

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  The volume of the cylinder is maximized when the cylinder has a height twice the radius and the surface area is

        $$
        \begin{align*} SA&=6\pi r^2\\ 480 &=6\pi r^2\\ r^2&=\dfrac{480}{6\pi}\\ r&=\sqrt{\dfrac{80}{\pi}}\\ &=5.046\ldots\\ h&=2r\\ &=10.092\ldots \end{align*}
        $$

        The cylinder with a surface area of $480$ cm<sup>2</sup> and the maximum volume would have a height of approximately $10.1$ cm.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  To find the greatest increase in capacity, we need to find the surface area of the current box then find the difference between the maximum possible volume and the current box volume.

            The surface area of the current box, in cm<sup>2</sup>, is

            $$
            \begin{align*} SA &= 2s^2 + 4sh \\ &= 2\left(7^2\right) + 4\left(7\right)\left(12\right) \\ &= 434 \end{align*}
            $$

            The volume of the current box shape, in cm<sup>3</sup>, is

            $$
            \begin{align*}V &= s^2h\\&= 7^2\left(12\right)\\&= 588 \end{align*}
            $$

            Since the shape that maximizes volume is a cube, we will use the surface area of $434$ cm<sup>2</sup> to plan a cube-shaped box:

            $$
            \begin{align*} SA &= 6s^2 \\ 434 &= 6s^2 \\ s^2 &= \dfrac{434}{6} \\ s &= \sqrt{\dfrac{217}{3}} \text{, since }s\gt0 \\ & = 8.504 \ldots\\ V&= s^3 \\ &= \left(8.504 \ldots\right)^3 \\ &= 615.187 \ldots \end{align*}
            $$

            The greatest possible increase in volume is about $\left(615.187 \ldots\right) - 588 \approx 27.2$ cm<sup>3</sup>.

        b.  Some sample answers include the following:

            <!-- -->

            -   If the number of jellybeans in a box remains the same, customers may be less satisfied because there would be more empty space in a box.
            -   If the amount of empty space in a box remains the same, more jellybeans would be needed. A box would then cost more for Jiordano or his customers.
            -   The front face of the box would be smaller, $\left(8.504\dots\right)^2\approx72.25$ cm<sup>2</sup> compared to $7\times12=84$ cm<sup>2</sup>. There would be less space for the package design and may be less visible on a store shelf.

    5.  There is no solution provided for this question.

    6.  To determine the maximum number of sugar cubes in the box, we will determine the dimensions of the box with the greatest volume taking into account the fixed size of the sugar cubes.

        The box with maximum volume is cube-shaped. We will use its surface area to determine its side length.

        $$
        \begin{align*} SA &= 6s^2 \\ 700 &= 6s^2 \\ s^2 &= \dfrac{700}{6} \\ s &= \sqrt{\dfrac{350}{3}}\text{, since }s\gt0 \\ &= 10.801\dots \end{align*}
        $$

        The number of sugar cubes that will fit along one edge of the box is

        $$
        \left(10.801\ldots\right)\div1.5=7.200\dots
        $$

        Since $7$ whole sugar cubes will fit along each edge of the box, the entire box can contain a maximum of $7^3=343$ sugar cubes.

    7.  There is no solution provided for this question.

    8.  Since the terrarium does not have a lid, we will use a table of values to determine the dimensions that will maximize the volume of the rectangular prism.

        If we pick a value for the base length of the prism $s$, we must first solve for the height $h$ from the surface area before we are able to calculate the volume.

        $$
        \begin{align*} SA&=s^2+4sh\\ 5400&=s^2+4sh\\5400-s^2&=4sh\\\dfrac{5400-s^2}{4s}&=h\end{align*}
        $$

        Picking values for the base length starting at $35$ and increasing systematically by $2$, we get the following table of values using a spreadsheet. Values are rounded to 2 decimal places.

        | Base Length (cm)<br>$s$ | Height (cm)<br>$h=\dfrac{5400-s^2}{4s}$ | Volume (cm<sup>3</sup>)<br>$V=s^2 h$ |
        | --- | --- | --- |
        | $35$ | $29.82$ | $36~531.25$ |
        | $37$ | $27.24$ | $37~286.75$ |
        | $39$ | $24.87$ | $37~820.25$ |
        | $41$ | $22.68$ | $38~119.75$ |
        | $43$ | $20.65$ | $38~173.25$ |
        | $45$ | $18.75$ | $37~968.75$ |
        | $47$ | $16.97$ | $37~494.25$ |

        Zooming in around the base length of $42$ cm,

        | Base Length (cm)<br>$s$ | Height (cm)<br>$h=\dfrac{5400-s^2}{4s}$ | Volume (cm<sup>3</sup>)<br>$V=s^2 h$ |
        | --- | --- | --- |
        | $41.8$ | $21.85$ | $38~171.34$ |
        | $41.9$ | $21.74$ | $38~174.99$ |
        | $42.0$ | $21.64$ | $38~178.00$ |
        | $42.1$ | $21.54$ | $38~180.38$ |
        | $42.2$ | $21.44$ | $38~182.14$ |
        | $42.3$ | $21.34$ | $38~183.26$ |
        | $42.4$ | $21.24$ | $38~183.74$ |
        | $42.5$ | $21.14$ | $38~183.59$ |
        | $42.6$ | $21.04$ | $38~182.81$ |

        The maximum volume of the terrarium is approximately $38~183.74$ cm<sup>3</sup> when the dimensions are $42.4$ cm by $42.4$ cm by $21.2$ cm.

        Notice: The shape that maximizes the volume of a square-based prism with an open top appears to occur when the base length is double the height of the prism.

    9.  There is no solution provided for this question.

    10. The two circles would be the top and bottom of the cylinder while the rectangle would make the lateral area of the cylinder. The dimensions of the rectangle are the height of the cylinder $h$ and the circumference of the cylinder $2\pi r$.

        For the maximum volume, we want to create a cylinder that is close to cube-like in shape but also uses the maximum amount of paper. Cutting only two circles and a rectangle, we would use the maximum amount of paper if

        <!-- -->

        -   one of the dimensions of the rectangle is equal to one of the dimensions of the sheet of paper, and
        -   the other dimension of the rectangle together with the diameter of the circles is equal to the other dimension of the sheet of paper.

        This could happen in four possible ways. We will determine the dimensions of the cylinder in each case then compare the volumes of the four cylinders.

        **Case 1: Height of the cylinder is $8.5$ inches**

        If $h=8.5$, then we can solve for $r$:

        $$
        \begin{align*} 2\pi r+2r&=11\\ r\left(2\pi+2\right)&=11\\ r&=\dfrac{11}{2\pi+2}\\ &=1.327\ldots \end{align*}
        $$

        ![A rectangle with length h and width 2 pi r appended to a rectangle that has length h and width 2r. Two circles of diameter 2r are placed in this rectangle.](../../../assets/cemc/measurement-geometry-and-trigonometry/05c52b53-Q10-1.svg)

        **Case 2: Height of the cylinder is $11$ inches**

        If $h=11$, we can solve for $r$:

        $$
        \begin{align*} 2\pi r+2r&=8.5\\ r\left(2\pi+2\right)&=8.5\\ r&=\dfrac{8.5}{2\pi+2}\\ &=1.026\ldots \end{align*}
        $$

        ![A rectangle with length 2 pi r and width h appended to a rectangle that has length 2r and width h. Two circles of diameter 2r are placed in this rectangle.](../../../assets/cemc/measurement-geometry-and-trigonometry/d8ba7fb8-Q10-2.svg)

        **Case 3: Circumference of the cylinder is $8.5$ inches**

        If $2\pi r=8.5$, we can solve for $r$ and $h$:

        $$
        \begin{align*} 2\pi r&=8.5\\ r&=\dfrac{8.5}{2\pi}\\ &=1.352\ldots\\ h&=11-2r\\ &=11-2\left(1.352\ldots\right)\\ &=8.294\ldots \end{align*}
        $$

        ![A rectangle with length 2 pi r and width h appended to a rectangle that has length 2 pi r and width 2r. Two circles of diameter 2r are placed in this rectangle.](../../../assets/cemc/measurement-geometry-and-trigonometry/964ac5ee-Q10-3.svg)

        **Case 4: Circumference of the cylinder is $11$ inches**

        If $2\pi r=11$, we can solve for $r$ and $h$:

        $\begin{aligned} 2\pi r&=11\\ r&=\dfrac{11}{2\pi}\\ &=1.750\ldots\\ h&=8.5-2r\\ &=8.5-2\left(1.750\ldots\right)\\ &=4.998\ldots \end{aligned}$

        ![A rectangle with length h and width 2 pi r appended to a rectangle that has length 2r and width 2 pi r. Two circles of diameter 2r are placed in this rectangle.](../../../assets/cemc/measurement-geometry-and-trigonometry/b8d807e7-Q10-4.svg)

        Here is a table summarizing the four cases with the dimensions and volume of each cylinder. Values are rounded to two decimal places.

        | Case | Radius (cm)<br>$r$ | Height (cm)<br>$h$ | Volume (cm<sup>3</sup>)<br>$V=\pi r^2 h$ |
        | --- | --- | --- | --- |
        | 1 | $1.33$ | $8.50$ | $47.09$ |
        | 2 | $1.03$ | $11.00$ | $36.39$ |
        | 3 | $1.35$ | $8.29$ | $47.69$ |
        | 4 | $1.75$ | $5.00$ | $48.13$ |

        From the table, it appears that the cylinder with the largest volume is Case 4 when the circumference of the cylinder as the longest side of the paper. The radius of the cylinder is approximately $1.75$ cm and the height is approximately $5.00$ cm.

        **Notice**: Of the four cases, these dimensions are the closest to having the height of the cylinder be twice the radius.
