---
title: "Lesson 6: Maximizing Area of Rectangles With Fixed Perimeter"
source: "https://courseware.cemc.uwaterloo.ca/46/159/assignments/1217"
course: "Measurement, Geometry, and Trigonometry"
---

# Lesson 6: Maximizing Area of Rectangles With Fixed Perimeter

## Let's Start Thinking

### Mathematical Optimization

When you need a new pair of shoes, there will be many styles, materials, and prices for you to choose from. The pair that you do choose will be the best pair that meets your needs, wants, and budget.

[:material-image-outline: Figure: A variety of shoes, boots, and sandals. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT1/MT1-06/MT1-06-P1/shoes.jpg){ .figure-link }

<small>Source: Shoes - ahirao\_photo/iStock/Getty Images</small>

In mathematics, there can be multiple correct solutions to the same problem.

For example, there are many rectangles with a perimeter of $22$ cm.

![Rectangle measuring 2 cm by 9 cm.](../../../assets/cemc/measurement-geometry-and-trigonometry/130945d9-rectangles-1.svg)

![Rectangle measuring 4 cm by 7 cm.](../../../assets/cemc/measurement-geometry-and-trigonometry/76d16fe6-rectangles-2.svg)

![Rectangle measuring 5 cm by 6 cm.](../../../assets/cemc/measurement-geometry-and-trigonometry/6c27d646-rectangles-3.svg)

However, we may use another criteria to help us select the best option. In our example, we may want to know which of the rectangles has the greatest area?

!!! info ""

    **Mathematical optimization** is the process of finding the smallest or the largest value from some choice of available options.

In this lesson, we will discuss strategies and tools for finding the maximum or optimal area of a rectangle with a fixed perimeter.

!!! abstract "Lesson goals"

    <!-- -->

    -   Recognize that rectangles with the same perimeter may have different areas.
    -   Represent the relationship between the dimensions of a rectangle with a fixed perimeter and its area using tables of values and graphs.
    -   Calculate the maximum area of rectangles with a fixed perimeter.

### Try This

Janis has $28$ cm of ribbon to frame three sides of a birthday card cover. She would like to have the greatest possible area for the cover to draw a picture. What would be the dimensions of the card cover?

![](../../../assets/cemc/measurement-geometry-and-trigonometry/1aa3873e-birthday-card.svg)

## Rectangles Enclosed on Four Sides

In this section, we will explore what happens to the area of a rectangle when the perimeter of the rectangle is a fixed value.

![Rectangle.](../../../assets/cemc/measurement-geometry-and-trigonometry/0aafdfdf-general-rectangle-1.svg)

!!! info ""

    Recall

    Recall that the perimeter is the distance around all four sides of the rectangle.

    ![Rectangle with all four sides highlighted.](../../../assets/cemc/measurement-geometry-and-trigonometry/794cce36-general-rectangle-2.svg)

### Explore This 1

#### Description

A rectangle has a fixed perimeter of $40$ units. How do changes in the width of the rectangle affect its length and area? What are the dimensions of the rectangle when the area is a maximum?

Observe the following configurations for the rectangle with a fixed perimeter of $40$ units.

Note: Recognize that when the width or the length is zero units, no rectangle exists.

**Width $= 2$ units**

![](../../../assets/cemc/measurement-geometry-and-trigonometry/d5405c70-MT1-06-P2-XT1-1.png)

Length $=18$ units

Area $=36$ square units

Perimeter $=40$ units

**Width $= 5$ units**

![](../../../assets/cemc/measurement-geometry-and-trigonometry/ebd444b2-MT1-06-P2-XT1-2.png)

Length $=15$ units

Area $=75$ square units

Perimeter $=40$ units

**Width $= 8$ units**

![](../../../assets/cemc/measurement-geometry-and-trigonometry/adb6c306-MT1-06-P2-XT1-3.png)

Length $=12$ units

Area $=96$ square units

Perimeter $=40$ units

**Width $= 10$ units**

![](../../../assets/cemc/measurement-geometry-and-trigonometry/ab2d934b-MT1-06-P2-XT1-4.png)

Length $=10$ units

Area $=100$ square units

Perimeter $=40$ units

**Width $= 12$ units**

![](../../../assets/cemc/measurement-geometry-and-trigonometry/7dfb0641-MT1-06-P2-XT1-5.png)

Length $=8$ units

Area $=96$ square units

Perimeter $=40$ units

**Width $= 15$ units**

![](../../../assets/cemc/measurement-geometry-and-trigonometry/085ea4c2-MT1-06-P2-XT1-6.png)

Length $=15$ units

Area $=75$ square units

Perimeter $=40$ units

**Width $= 18$ units**

![](../../../assets/cemc/measurement-geometry-and-trigonometry/dbe0a757-MT1-06-P2-XT1-7.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)</small>

Length $=2$ units

Area $=36$ square units

Perimeter $=40$ units

#### Interactive Version

[Area of Rectangle](https://ggbm.at/bnm8pfhk)

### Explore This 1 Summary

In the Explore This, you might have noticed the following:

<!-- -->

-   The perimeter of the rectangle stayed the same, or was a constant value.

-   When the width of the rectangle increased, the length of the rectangle decreased by the same amount.

-   As the width of the rectangle increased from a very small value, the area of the rectangle first increased then later decreased.

    ![Rectangle measuring 18 by 2.](../../../assets/cemc/measurement-geometry-and-trigonometry/c239cca8-xt-summary-1.svg)

    ![Rectangle measuring 10 by 10.](../../../assets/cemc/measurement-geometry-and-trigonometry/b9449513-xt-summary-2.svg)

    ![Rectangle measuring 5 by 15.](../../../assets/cemc/measurement-geometry-and-trigonometry/06781dd9-xt-summary-3.svg)

-   Lastly, the maximum area of the rectangle occurred when the width and the length were equal, that is, when the rectangle was a square.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/978ef705-xt-summary-2a.svg)

### Example 1

!!! info ""

    A rectangle has a perimeter of $12$. In the table of values, the width of the rectangle starts with $1$ and increases by $1$, up to $5$. Integers have been chosen for the width, because the calculations are easier, but we could have chosen decimal values such as $0.5$ or $1.5$ instead.

    Calculate the length, area, and the first differences in area to complete the table. How do the first differences suggest when the maximum area of the rectangle occurs?

    <table>       <thead> <tr> <th>Width<br> &#92;(w&#92;)</th> <th>Length</th> <th>Area</th> <th>First Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> <td> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td> </td> </tr> </tbody> </table>

??? success "Solution"

    Since the perimeter is $12$, the width and the length sum to $6$, so we can calculate the length column by subtracting the width from $6$, that is $6-w=l$. For example, when the width is $1$, the length would be $6-1=5$. When the width is $2$, the length would be $6-2=4$.

    Now the area column is a product of the width and the length, that is $w \times l=A$. When the width is $1$, the length is 5, so the area would be $1\times 5=5$.

    !!! info ""

        Since the width values increase by a constant of $1$, the first differences in area are the differences between consecutive area values in the table.

    We will take an area value and subtract the area value immediately above it.

    The first two areas are $5$ and $8$, when $w=1$ and $w=2$ respectively, so the first difference is $8-5=3$. The third area value is $9$, when $w=3$, so the next first difference would be $9-8=1$.

    And we continue these calculations to complete the rest of the table.

    This is summarized in the table as follows:

    <table>       <thead> <tr> <th>Width<br> &#92;(w&#92;)</th> <th>Length<br> &#92;(6-w=l&#92;)</th> <th>Area<br> &#92;(w &#92;times l=A&#92;)</th> <th>First Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(6-1=5&#92;)</td> <td rowspan="2">&#92;(1&#92;times 5=5&#92;)</td> <td> </td> </tr> <tr> <td rowspan="2">&#92;(8-5=3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(6-2=4&#92;)</td> <td rowspan="2">&#92;(8&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(9-8=1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(9&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(8&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(5&#92;)</td> </tr> <tr> <td> </td> </tr> </tbody> </table>

    Looking at the area column, the table suggests the maximum area of the rectangle is $9$ when the width and the length both have a value of $3$.

    Looking at the first differences column, we can see that

    <!-- -->

    -   before the maximum, the area is increasing and the first differences are positive.
    -   After the maximum, the area is decreasing and the first differences are negative.

### Example 2

!!! info ""

    A rectangle has a perimeter of $14$. Complete the table of values then graph the relation of the rectangle's width with its area.

    | Width<br> $w$ | Length | Area |
    | --- | --- | --- |
    | $1$ |   |   |
    | $2$ |   |   |
    | $3$ |   |   |
    | $4$ |   |   |
    | $5$ |   |   |
    | $6$ |   |   |

    How does the graph tell you when the maximum area of the rectangle occurs?

??? success "Solution"

    Since the perimeter is $14$, the sum of the width and the length of the rectangle must be $7$. The length column can be calculated using the formula $l=7-w$. The values in the length column would then be $6$, $5$, $4$, $3$, $2$, and $1$, for width values $1$, $2$, $3$, $4$, $5$, and $6$, respectively.

    We can calculate the rectangle's area by finding the product of the length and the width. The values in the area column are $6$, $10$, $12$, $12$, $10$, and $6$.

    This is summarized in the table as follows:

    | Width<br> $w$ | Length<br> $l=7-w$ | Area<br> $A=lw$ |
    | --- | --- | --- |
    | $1$ | $6$ | $6$ |
    | $2$ | $5$ | $10$ |
    | $3$ | $4$ | $12$ |
    | $4$ | $3$ | $12$ |
    | $5$ | $2$ | $10$ |
    | $6$ | $1$ | $6$ |

    Since the area of the rectangle depends on its width, our graph shows width on the horizontal axis and area on the vertical axis.

    ![The graph of width versus area.](../../../assets/cemc/measurement-geometry-and-trigonometry/be2c3bba-area-width-graph-1.svg)

    The greatest area that occurs in the table of values is $12$. It occurs twice.

    Notice the symmetry of the graph. This hints that the maximum area might be halfway between the two highest points.

    This would mean that the width and length would both be $3.5$, and the area would be $3.5^2 = 12.25$. This would be the maximum area of the rectangle.

    ![The graph of width versus area forms a symmetrical curve about the point (3.5, 12.25). The points on the x-axis are open.](../../../assets/cemc/measurement-geometry-and-trigonometry/857b5ea6-area-width-graph-2.svg)

    Before we leave this problem, notice that the curve connecting the points from the table of values extends to the $x$-axis. A rectangle can not have an area of $0$, but it could be very small. A width of $0$ or a width of $7$ would give us a calculated area equal to $0$, so this tells us that the width could be small, like $0.01$, or large, like $6.999$.

### Maximizing the Area of a Rectangle Enclosed on Four Sides

!!! info ""

    For a rectangle enclosed on four sides with a fixed perimeter, the maximum area occurs when the length and the width of the rectangle are equal.

### Example 3

!!! info ""

    A rectangular yard is to be enclosed on four sides using $60$ m of fencing. What would be the dimensions of the yard with the greatest possible area?

??? success "Solution"

    Since the fencing for the yard is on all four sides of the rectangle, the greatest possible area will occur when the width and the length are equal or the yard is a square.

    Let $s$ represent the side length of the square yard.

    Since the perimeter is $60$ m, we can write this as an equation and solve for $s$:

    $$
    \begin{align*} 4s&=60\\ s&=\frac{60}{4}\\ s&=15 \end{align*}
    $$

    Therefore, the dimensions of the yard with the greatest possible area are $15$ m by $15$ m.

### Check Your Understanding 1

#### Question — Version 1

A rectangle has a perimeter of $23$. What are the dimenstions of the rectangle that would maximize the area?

#### Answer — Version 1

Length $= 5.75$, width $= 5.75$

#### Feedback — Version 1

The perimeter encloses the rectangle on all four sides so the greatest possible area occurs when the rectangle is a square.

Let $s$ represent the side length of the square.

$$
\begin{align*} 4 s &=23 \\ s &=\dfrac{23}{4} \\ s &=5.75 \end{align*}
$$

Dimensions of $5.75 \times 5.75$ would maximize the area of the rectangle.

#### Question — Version 2

A rectangle has a perimeter of $12$. What is the greatest possible area of the rectangle?

#### Answer — Version 2

Area $= 9$

#### Feedback — Version 2

The perimeter encloses the rectangle on all four sides so the greatest possible area occurs when the rectangle is a square.

Let $s$ represent the side length of the square.

$$
\begin{align*} 4 s &=12 \\ s &=\frac{12}{4} \\ s &=3 \\ A &=3^{2} \\ A &=9 \end{align*}
$$

The greatest possible area is $9$.

## Rectangles Enclosed on Three Sides

Sometimes there are natural borders that can be used to help enclose an area, such as a wall or a body of water.

[:material-image-outline: Figure: A balcony on an apartment that sticks out from the side so that the fourth side of the balcony is up against the wall of the building. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT1/MT1-06/MT1-06-P3/Balcony.jpg){ .figure-link }

<small>Source: Balcony - Barteck71/iStock/Getty Images</small>

In cases like this, we can use the savings to enclose a larger area. Let's explore this.

### Explore This 2

#### Description

For the rectangle, the sum of the $3$ enclosing side lengths (exclusing the bottom side) is fixed at $20$. How are the length and the area of the rectangle affected as the width of the rectangle changes? What are the dimensions when the area is a maximum?

Observe the following configurations for the rectangle.

Note: Recognize that when the width or the length is $0$ units, no rectangle exists.

**Width $= 2$ units**

![](../../../assets/cemc/measurement-geometry-and-trigonometry/273f611b-MT1-06-P3-XT2-1.png)

Length $= 9$ units

Area $= 18$ square units

Sum of $3$ enclosing side lengths $= 20$

**Width $= 5$ units**

![](../../../assets/cemc/measurement-geometry-and-trigonometry/fdf1c30c-MT1-06-P3-XT2-2.png)

Length $= 7.5$ units

Area $= 37.5$ square units

Sum of $3$ enclosing side lengths $= 20$

**Width $= 8$ units**

![](../../../assets/cemc/measurement-geometry-and-trigonometry/7d0022f8-MT1-06-P3-XT2-3.png)

Length $= 6$ units

Area $= 48$ square units

Sum of $3$ enclosing side lengths $= 20$

**Width $= 10$ units**

![](../../../assets/cemc/measurement-geometry-and-trigonometry/2c5df7a0-MT1-06-P3-XT2-4.png)

Length $= 5$ units

Area $= 50$ square units

Sum of $3$ enclosing side lengths $= 20$

**Width $= 12$ units**

![](../../../assets/cemc/measurement-geometry-and-trigonometry/ecf29dcf-MT1-06-P3-XT2-5.png)

Length $= 4$ units

Area $= 48$ square units

Sum of $3$ enclosing side lengths $= 20$

**Width $= 15$ units**

![](../../../assets/cemc/measurement-geometry-and-trigonometry/6ad61a70-MT1-06-P3-XT2-6.png)

Length $= 2.5$ units

Area $= 37.5$ square units

Sum of $3$ enclosing side lengths $= 20$

**Width $= 18$ units**

![](../../../assets/cemc/measurement-geometry-and-trigonometry/d4575d6f-MT1-06-P3-XT2-7.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)</small>

Length $= 1$ unit

Area $= 18$ square units

Sum of $3$ enclosing side lengths $= 20$

#### Interactive Version

[Perimeter and Area](https://ggbm.at/kfrvnnet)

### Explore This 2 Summary

In Explore This 2, you might have noticed the following:

<!-- -->

-   The sum of the $3$ enclosing side lengths stayed the same.

-   When the width of the rectangle increased, the length of the rectangle decreased by half the amount.

-   As the width of the rectangle increased from a very small value​, the area of the rectangle first increased then later decreased.

    ![Rectangle measuring 9 by 2.](../../../assets/cemc/measurement-geometry-and-trigonometry/02cc4b17-xt-2-summary-1.svg)

    ![Rectangle measuring 5 by 10.](../../../assets/cemc/measurement-geometry-and-trigonometry/4132876c-xt-2-summary-2.svg)

    ![Rectangle measuring 3 by 14.](../../../assets/cemc/measurement-geometry-and-trigonometry/7544c436-xt-2-summary-3.svg)

-   The maximum area of the rectangle occurred when the width was twice the length.

### Example 4

!!! info ""

    Scooter Share needs a rectangular yard enclosed on $3$ sides using $10$ pieces of rigid railing. Use a table of values to show the number of pieces of railing possible for the width and length of the yard. What dimensions would result in the greatest possible area?

    [:material-image-outline: Figure: Piece of fencing used for barricading a yard. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT1/MT1-06/MT1-06-P3/ex-fence.svg){ .figure-link }

    <small>Source: Barricade - ComicSans/iStock/Getty Images</small>

??? success "Solution"

    Let's begin by considering the restrictions for this problem. Firstly, the railing cannot be bent or cut; only whole pieces must be used.

    Next, the yard is enclosed on $3$ sides, so the parallel sides will have the same length, and the sum of the three sides must be $10$. We can write this relation as

    $$
    \begin{align*} w+2l&=10\\ w&=10-2l \end{align*}
    $$

    If we know the length of the yard, we can calculate the width and the area. So let's organize our table of values.

    | Length | Width | Area |
    | --- | --- | --- |
    |   |   |   |
    |   |   |   |
    |   |   |   |
    |   |   |   |

    Select values for length, then calculate width and area.

    We select the values for the length to be $1$, $2$, $3$, and $4$. Then we can calculate the width using our formula ($w=10-2l$) and get $8$, $6$, $4$, and $2$, respectively. And finally, we can calculate the area using length times width, and our values would be $8$, $12$, $12$, and $8$, respectively.

    This can be summarized in the table of values as follows.

    | Length | Width | Area |
    | --- | --- | --- |
    | $1$ | $8$ | $8$ |
    | $2$ | $6$ | $12$ |
    | $3$ | $4$ | $12$ |
    | $4$ | $2$ | $8$ |

    Two arrangements make the greatest possible area of $12$. We could have

    <!-- -->

    -   $2$ pieces of railing for the parallel sides and $6$ pieces for the third side, or
    -   $3$ pieces for the parallel sides and $4$ pieces for the third side.

    With the choice, Scooter Share might consider other factors (like aesthetics or ease of access) to decide which arrangement to use.

### Example 5

!!! info ""

    A rectangular garden will be enclosed on $3$ sides with flexible edging material. A package of edging is $20$ m long. Use a graph to determine the maximum possible area for the garden.

??? success "Solution"

    Let $l$ represent the length of the two parallel sides of the garden edging and $w$ represent the width in metres.

    We know the sum of the width and the two lengths is $20$, so we can write the equation

    $$
    \begin{align*} w+2l&=20\\ w&=20-2l \end{align*}
    $$

    Knowing the length, we would be able to calculate the width and the area of the rectangle.

    We know that $l\gt0$ and since $w\gt0$ also, this means the length is less than $10$.

    In our table of values, we will use $0$ and $10$ as placeholders for the smallest and largest possible values for $l$ to help us draw the graph. The length can get really close to but not actually be $0$ or $10$.

    | Length | Width | Area |
    | --- | --- | --- |
    |   |   |   |
    |   |   |   |
    |   |   |   |
    |   |   |   |
    |   |   |   |
    |   |   |   |

    In our table of values, we will choose the values for $l$, going up by $2$. So we get $0$, $2$, $4$, $6$, $8$, and $10$.

    Then calculate the width and the area columns.

    We can calculate the widths using our formula, $w=20-2l$. We get $20$, $16$, $12$, $8$, $4$, and $0$, respectively.

    And the area column would be the length times the width, so our values would be $0$, $32$, $48$, $48$, $32$, and $0$, respectively.

    This can be summarized in the table of values as follows.

    | Length | Width | Area |
    | --- | --- | --- |
    | $0$ | $20$ | $0$ |
    | $2$ | $16$ | $32$ |
    | $4$ | $12$ | $48$ |
    | $6$ | $8$ | $48$ |
    | $8$ | $4$ | $32$ |
    | $10$ | $0$ | $0$ |

    In our graph, notice a symmetry in the relationship between the length and the area of the rectangle.

    We can infer that the maximum area occurs when the length is $5$ m.

    The corresponding width would be $w=20-2\left(5\right)=10$ m (double the length).

    The maximum area of the garden would therefore be $A=5\left(10\right)=50$ m<sup>2</sup>.

    ![The graph of length versus area forms a symmetrical curve about the point (5, 50). The end points (0, 0) and (10, 0) are open.](../../../assets/cemc/measurement-geometry-and-trigonometry/e585e4fe-area-length-graph.svg)

    !!! info ""

        Did You Know?

        This relation belongs to a group called **quadratics**.

        Features of a quadratic graph are symmetry and a maximum (or minimum) value.

### Maximizing the Area of a Rectangle Enclosed on Three Sides

!!! info ""

    If the lengths of three sides of a rectangle have a fixed sum, then the maximum area of the rectangle occurs when the length of the third side is double the length of the two parallel sides.

### Try This Revisited

!!! info ""

    Janis has $28$ cm of ribbon to frame three sides of a birthday card cover. She would like to have the greatest possible area for the cover to draw a picture. What would be the dimensions of the card cover?

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/1aa3873e-birthday-card.svg)

??? success "Solution"

    Since the ribbon is on $3$ sides of the card cover, the greatest possible area will occur when the third side is twice as long as the two parallel sides.

    Let $x$ represent the length of the parallel sides and $2x$ represent the length of the other side in cm.

    We know

    $$
    \begin{align*} x+x+2x&=28\\4x&=28\\x&=\frac{28}{4}\\x&=7\end{align*}
    $$

    For the card cover to have the greatest possible area, the dimensions of the card should be $7$ cm $\times 14$ cm.

### Check Your Understanding 2

#### Question — Version 1

A rectangular garden is enclosed on three sides with $37$ m of edging. A wall encloses the garden on the fourth side. If the length represents the parallel sides of the edging, what are the dimensions of the garden that would maximize the area?

![](../../../assets/cemc/measurement-geometry-and-trigonometry/bec403f1-MT1-06-P3-CYU2-1.png)

#### Answer — Version 1

Length $=9.25$ m, width $=18.5$ m

#### Feedback — Version 1

The edging encloses the rectangular garden on three sides so the greatest possible area occurs when the third side is twice the length of the two parallel sides.

Let $x$ represent the length of the two parallel sides and $2x$ represent the length of the third side.

$$
\begin{align*} x+2 x+x &=37 \\ 4 x &=37 \\ x &=\frac{37}{4} \\ x &=9.25 \end{align*}
$$

Dimensions of $9.25$ m $\times 18.5$ m would maximize the area of the rectangle.

#### Question — Version 2

A rectangular farm pasture is enclosed on three sides with $38$ m of fencing. A river encloses the farm pasture on the fourth side. What is the greatest possible area for the farm pasture?

Answer — Version 2

Area $=180.5$ m<sup>2</sup>

#### Feedback — Version 2

The fencing encloses the rectangular farm pasture on three sides so the greatest possible area occurs when the third side is twice the length of the two parallel sides.

Let $x$ represent the length of the two parallel sides and $2x$ represent the length of the third side.

$$
\begin{align*} x+2 x+x &=38 \\ 4 x &=38 \\ x &=\frac{38}{4} \\ x &=9.5 \\ A &=9.5(19) \\ A &=180.5 \end{align*}
$$

The greatest possible area is $180.5$ m<sup>2</sup>.

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, we learned:

    <!-- -->

    -   Rectangles with the same perimeter may have different areas.

    -   When the sum of the lengths of $3$ or $4$ sides of a rectangle is a fixed value, the maximum area of the rectangle and its dimensions could be found using

        <!-- -->

        -   a table of values and first differences;
        -   a graph and symmetry;
        -   a relationship between the length and the width.

    -   The relationship between the width and length and optimal area of a rectangle depends on the number of enclosing sides.

        <!-- -->

        -   For a rectangle enclosed on $4$ sides with a fixed perimeter, the maximum area occurs when the length and the width of the rectangle are equal.
        -   If the lengths of $3$ sides of a rectangle have a fixed sum, then the maximum area of the rectangle occurs when the length of the third side is double the length of the two parallel sides.

### Take It With You

A large rectangular field is to be enclosed and partitioned into $2$ smaller fields using $180$ m of fencing. If the partition is parallel to two sides of the large field, what dimensions would result in the maximum possible area being enclosed?

## Explore This 1

### Explore This 1

#### This review item is taken from* Rectangles Enclosed on Four Sides.

<div class="applet" style="aspect-ratio: 800 / 500"><iframe src="https://www.geogebra.org/material/iframe/id/bnm8pfhk/width/800/height/500/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/bnm8pfhk)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/bnm8pfhk#](https://ggbm.at/bnm8pfhk)</small>

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Rectangles Enclosed on Four Sides.

## Explore This 2

### Explore This 2

#### This review item is taken from* Rectangles Enclosed on Three Sides.

<div class="applet" style="aspect-ratio: 800 / 453"><iframe src="https://www.geogebra.org/material/iframe/id/kfrvnnet/width/800/height/453/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/kfrvnnet)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/kfrvnnet#](https://ggbm.at/kfrvnnet)</small>

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Rectangles Enclosed on Three Sides.

## Exercises

1.  The perimeter of a piece of paper is $18$ cm.

    <!-- -->

    a.  List three different possible sets of dimensions for the paper, as well as the resulting areas.
    b.  What are the dimensions that result in the maximum possible area? What is the maximum area?

2.  A playground has a tetherball pole. The tetherball court requires a circular area of $19.6$ m<sup>2</sup>. If the camp uses $20$ m of fencing to create a rectangular enclosure with the maximum area, do they have enough fencing to enclose the tetherball court?

    [:material-image-outline: Figure: Tetherball has a ball on a string attached to the top of a tall pole where people take turns hitting the ball around the pole. (view at CEMC)](https://courseware.cemc.uwaterloo.ca/web/Grades9005/Public_Html/MT1/MT1-06/MT1-06-EAS/Q2.jpg){ .figure-link }

    <small>Source: Tether Ball - Pixel\_Pig/iStock/Getty Images</small>

3.  Sandeep has roped off a square area of $18$ m<sup>2</sup> in his backyard. He wants to move roping to create a rectangle using his house as one of the sides. What dimensions will the new rectangle have if he wants to maximize the area? Round your answers to two decimal places.

4.  A rectangular bike parking enclosure is delineated by $32$ m of rope on three sides and a wall on the fourth. What is the maximum possible area of the enclosure?

5.  Two fenced enclosures are being constructed against a wall, each using $12$ m of fencing. One enclosure is a semicircle and the other is a rectangle with maximized area. Which enclosure has the greater area and by how much? Round your answer to one decimal place.

6.  Vilma currently keeps her chickens in a fenced circular pen with area $100$ m<sup>2</sup>. If she re-shapes the pen into a rectangle, what would be its maximum possible area? Round your answer to one decimal place.

7.  A dog kennel company has a rectangular yard that will be partitioned into $3$ congruent pens using $2$ partitions parallel to the length of the yard. The company has $200$ m of fencing for the exterior of the pens and the partitions. What dimensions for the yard will maximize the area?

8.  Alireza is designing some riverside pens for his pets. He would like his rabbits and his guinea pigs to have congruent pens, with the river on one side and fencing on the other sides. The pens will be side-by-side so that they share a side of fencing.

    ![The rectangular pens share a side with each other and with the river.](../../../assets/cemc/measurement-geometry-and-trigonometry/acd8aa3f-Q8-1.svg)

    Alireza has $60$ metres of fencing to use. What is the maximum possible area for the pens and what are the dimensions of the pens that produce the maximum area?

9.  Goldenrose is building a greenhouse in the shape of a square-based prism. The frame will be made with heavy duty plastic pipe. She has $60$ m of pipe that will be cut into the eight edges necessary to build the greenhouse.

    ![The square based prism uses the floor as the base so no piping is used there.](../../../assets/cemc/measurement-geometry-and-trigonometry/742b4444-Q9.svg)

    Goldenrose does some research and discovers that the volume of such a structure is maximized when each horizontal piece is one-sixth the total length of pipe available.

    <!-- -->

    a.  What are the dimensions of the greenhouse that result in the maximum volume?
    b.  What is the maximum volume of the greenhouse?

??? success "Answers"

    1.  <!-- -->

        a.  Sample answers:

            | Width (cm) | Length (cm) | Area (cm<sup>2</sup>) |
            | --- | --- | --- |
            | $2$ | $7$ | $14$ |
            | $5$ | $4$ | $20$ |
            | $8$ | $1$ | $8$ |
            | $3.5$ | $5.5$ | $19.25$ |
            | $6.21$ | $2.79$ | $17.3259$ |

        b.  Dimensions: $4.5$ cm by $4.5$ cm; area: $20.25$ cm<sup>2</sup>

    2.  Yes

    3.  The two parallel sides of the rope will be $4.24$ m and the side parallel to Sam's house will be $8.49$ m.

    4.  $128$ m<sup>2</sup>

    5.  Semi-circle enclosure has the greater area, by $4.9$ m.

    6.  $78.5$ m<sup>2</sup>

    7.  Length $25$ m, width $50$ m

    8.  $300$ m<sup>2</sup>, $10$ m by $30$ m

    9.  <!-- -->

        a.  $10$ m by $10$ m by $5$ m
        b.  $500$ m<sup>3</sup>

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  Let $s$ represent the side length of the square with the maximum area.

        $\begin{aligned} 4s&=20\\ s&=5\\ A&=s^2\\ &=5^2\\ &=25 \end{aligned}$

        Since the area of the square is $25$ m<sup>2</sup>, the camp might have enough fencing.\
        To check if the square area will enclose the circular court, we need to find the radius, $r,r\gt0$, of the court.

        $$
        \begin{align*} A&=\pi r^2\\ 19.6&=\pi r^2\\ r^2&=\dfrac{19.6}{\pi}\\r&=\sqrt{\dfrac{19.6}{\pi}}\\ r&=2.4977\ldots \end{align*}
        $$

        Since the radius of the court is less than half the side length of the square, there is enough fencing to enclose the tetherball court.

    3.  There is no solution provided for this question.

    4.  If a rectangular area enclosed on three sides has its area maximized, we know that the length of the side parallel to the wall is double the length of the two parallel sides of the rectangle.

        Let $x$ represent the length of the parallel sides of the enclosure and $2x$ represent the length of the side parallel to the wall. The total length of rope available is:

        $\begin{aligned} x + 2x + x &=32\\ 4x&=32\\ x&=8\\ A&=lw\\ &=x\left(2x\right)\\ &=8\left(16\right)\\ &=128 \end{aligned}$

        The maximum possible area of the enclosure is $128$ m<sup>2</sup>.

    5.  There is no solution provided for this question.

    6.  In order to determine the maximum possible area for the rectangle, we need to know its perimeter. This must be equivalent to the circumference of the circular pen, which depends on its radius.

        First, we calculate the circle's radius from its area:

        $\begin{aligned} A&= \pi r^2 \\ 100 &= \pi r^2 \\ r^2 &= \dfrac{100}{\pi} \\ r &= \sqrt{\dfrac{100}{\pi}} \text{, since }r \gt0\\ r &= 5.6418 \ldots \end{aligned}$

        Next, we calculate the circle's circumference from its radius:

        $\begin{aligned} C&=2 \pi r \\ &= 2 \pi ( 5.6418 \ldots )\\ &= 35.4490 \ldots \end{aligned}$

        The circumference of the circle is equivalent to the new rectangle's perimeter. We know that the maximum possible area of a rectangle enclosed on four sides by a given perimeter occurs when the rectangle is a square. We can find the side length:

        $\begin{aligned} 4s &= P =C\\ s &= 35.4490 \ldots \div 4 \\ &= 8.8622 \ldots \end{aligned}$

        Finally, the area of the rectangular (square) pen would be:

        $\begin{aligned} A&=s^2\\ &= \left( 8.8622 \ldots \right)^2 \\ &= 78.5398 \ldots \end{aligned}$

        The maximum possible area of Vilma's rectangular chicken pen would be approximately $78.5$ m<sup>2</sup>.

    7.  There is no solution provided for this question.

    8.  Since we do not have a pattern or formula in place yet for a structure like this one, let's return to the idea of using a table of values to help us identify the maximum area.

        Let $x$ represent the length of each of the three sides perpendicular to the river and $60-3x$ represent the length of the single side parallel to the river.

        ![](../../../assets/cemc/measurement-geometry-and-trigonometry/1c34d463-Q8-2.svg)

        Let's build a table of values to see how these dimensions relate to the total area. We'll count the input by twos for the sake of efficiency:

        | Length<br>$x$ | Width<br>$60-3x$ | Area<br>Length $\times$ Width |
        | --- | --- | --- |
        | $2$ | $60-3\left(2\right)=54$ | $2\left(54\right)=108$ |
        | $4$ | $48$ | $192$ |
        | $6$ | $42$ | $252$ |
        | $8$ | $36$ | $288$ |
        | $10$ | $30$ | $300$ |
        | $12$ | $24$ | $288$ |
        | $14$ | $18$ | $252$ |

        We can see that the area values in the table are the same above and below the row with $x=10$. Therefore, the dimensions producing the greatest area are $10$ m by $30$ m, and the maximum area is $10 \times 30 = 300$ m<sup>2</sup>.

    9.  There is no solution provided for this question.
