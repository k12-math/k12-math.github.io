---
title: "Lesson 7: Determining the Optimal Perimeter of Rectangles"
source: "https://courseware.cemc.uwaterloo.ca/46/159/assignments/1223"
course: "Measurement, Geometry, and Trigonometry"
---

# Lesson 7: Determining the Optimal Perimeter of Rectangles

## Let's Start Thinking

### Trial and Error

Consider this question.

!!! info ""

    Given the relation $y=25+12.6x-x^2$, determine the value of $x$ for which the value $y$ is a maximum.

#### Solution — Attempt 1

You may be familiar with linear relations and that most of them do not have a maximum $y$ value. The given equation is not linear since there is a term with $x^2$ or a term of degree $2$, so it may have a maximum value.

How do we find something when we are faced with an unfamiliar situation?

One problem solving strategy is to make some guesses for the value of $x$ and calculate the corresponding values for $y$.

**Guess 1: Substitute** $x=4$

Substitute $x=4$ into the formula $y=25+12.6x-x^2$:

$\begin{aligned} y &=25+12.6x-x^2\\&=25+12.6\left(4\right)-\left(4^2\right) \\ &=25+50.4-16 \\ &=59.4 \end{aligned}$

This is a possible value for $y$, but we don't know that it is the maximum value.

Make more guesses.

**Guess 2: Substitute** $x=10$

$\begin{aligned} y&=25+12.6x-x^2\\&=25+12.6\left(10\right)-\left(10^2\right) \\ & =25+126-100 \\ &=51 \end{aligned}$

**Guess 3: Substitute** $x=20$

$\begin{aligned} y &=25+12.6x-x^2\\& =25+12.6\left(20\right)-\left(20^2\right) \\ & =25+252-400 \\ & =-123 \end{aligned}$

This strategy is often called guess and check or trial and error.

Our guesses can help us to understand the question, and in this problem, practice calculating the values for $y$.

They also tell us that the greatest possible value of $y$ is **not** $51$ and **not** $-123$, but we don't know why we chose $x=10$ or $x=20$ to make those guesses.

We are not much closer to knowing what the greatest possible value **is**. We need a more structured strategy to point us in the right direction.

### Systematic Trial

!!! info ""

    Recall the question: Given the relation $y=25+12.6x-x^2$, determine the value of $x$ for which the value $y$ is a maximum.

#### Solution — Attempt 2

From our guesses before, the best guess so far: $x=4$, $y=59.4$. We might be able to do better, but is the $x$ value going to be greater than $4$?

We know that going to $x=10$ was too big a step, so a smaller step might give us more insight.

**Guess 4**

$x=5$, $y=63$

Guessing $x = 5$ gives a bigger $y$ value of $63$. Let's keep going in this direction.

For our next guess, we will take the same size step.

**Guess 5**

$x=6$, $y=64.6$

We got a bigger $y$ value again; Let's keep going.

When we take regular size steps for $x$, the values of $y$ change smoothly, according to the equation. Keep in mind that the $y$ values will not change by the same amount every step since this is not a linear relation.

**Guess 6**

$x=7$, $y=64.2$

We find that the $y$ value is not as big as what we had before, so we've gone too far.

!!! info ""

    Systematic trial is a problem solving strategy of making regular changes to our independent variable to understand changes in the dependent variable.

We were using the results from our previous guesses to tell us which way to go next.

The graph of this relation is called a parabola and would look like an upside down "U." We know the maximum value of $y$ is at least $64.6$ and has an $x$-value somewhere between $5$ and $7$.

In this lesson, we will use systematic trial to refine our answers further.

!!! abstract "Lesson goals"

    <!-- -->

    -   Recognize that rectangles with the same area may have different perimeters.
    -   Represent the relationship between the dimensions of a rectangle with a fixed area and its perimeter using tables of values and graphs.
    -   Use systematic trial and formulas to determine the optimal perimeter of rectangles with a fixed area.

### Try This

The area under a wooden rectangular arch is $128$ ft<sup>2</sup>.

What dimensions would minimize the amount of wood needed to build the arch?

[:material-image-outline: Figure: A rectangular arch. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT1/MT1-07/MT1-07-P1/RectArch.jpg){ .figure-link }

Source: Garden Rectangle -\
adisa/iStock/Getty Images

## Rectangles Enclosed on Four Sides

### Explore This 1

#### Description

The rectangle has a fixed area of $36$. As the width increases, how does the width relate to the rectangle's length, perimeter, and area? What are the dimensions of the rectangle when the perimeter is a minimum?

![A rectangle.](../../../assets/cemc/measurement-geometry-and-trigonometry/00a60045-MT1-07-P2-XT1.svg)

Observe the following table of values.

| Width | Length | Perimeter |
| --- | --- | --- |
| $1$ | $36$ | $74$ |
| $2$ | $18$ | $40$ |
| $3$ | $12$ | $30$ |
| $4$ | $9$ | $26$ |
| $5$ | $7.2$ | $24.4$ |
| $6$ | $6$ | $24$ |
| $7$ | $5.14$ | $24.29$ |
| $8$ | $4.5$ | $25$ |
| $9$ | $4$ | $26$ |
| $10$ | $3.6$ | $27.2$ |
| $11$ | $3.27$ | $28.55$ |
| $12$ | $3$ | $30$ |
| $13$ | $2.77$ | $31.54$ |

#### Interactive Version

[Width, Area, and Perimeter](https://ggbm.at/kmgdbnzz)

### Explore This 1 Summary

After completing the activity, you might have noticed the following:

<!-- -->

-   The area of the rectangle remained constant; It was always the same.

-   Starting from a width of $1$, as the width of the rectangle increased, the length decreased.

    ![A rectangle with length 4 and width 9.](../../../assets/cemc/measurement-geometry-and-trigonometry/4b107dfd-ET1Summ-1.svg)

    ![A square with length and width equal to 6.](../../../assets/cemc/measurement-geometry-and-trigonometry/2c26d2d0-ET1Summ-2.svg)

    ![A rectangle with length 12 and width 3.](../../../assets/cemc/measurement-geometry-and-trigonometry/16138386-ET1Summ-3.svg)

<!-- -->

-   Starting from a value of $1$, as the width of the rectangle increased, the perimeter decreased at first then later increased.

    ![A rectangle with length 4 and width 9.](../../../assets/cemc/measurement-geometry-and-trigonometry/4b107dfd-ET1Summ-1.svg)

    $P=26$

    ![A square with length and width equal to 6.](../../../assets/cemc/measurement-geometry-and-trigonometry/2c26d2d0-ET1Summ-2.svg)

    $P=24$

    ![A rectangle with length 12 and width 3.](../../../assets/cemc/measurement-geometry-and-trigonometry/16138386-ET1Summ-3.svg)

    $P=30$

-   Lastly, when the perimeter was a minimum, the width and the length of the rectangle were equal.

### Example 1

!!! info ""

    A rectangle has an area of $12$. Is the relation between the width and the length linear or non-linear? Justify your answer using first differences and using a graph.

#### Solution — First Differences

To use first differences, we need a table of values.

<table>      <thead> <tr> <th>Width, &#92;(w&#92;)</th> <th>Length, &#92;(l&#92;)</th> <th>First Difference in Length</th> </tr> </thead> <tbody> <tr> <td rowspan="2"> </td> <td rowspan="2"> </td> <td> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

Using the systematic trials method, we will choose width values starting with $1$ and increase by one for each of the rows below. You might have picked values for the length instead of the width. This was a choice.

Since the area of the rectangle is $12$, we can calculate the length of the rectangle using the formula $l=\dfrac{12}{w}$. So when the width is $1$, the length is $12$. When the width is $2$, the length would be $6$, and so on.

To calculate the first difference in length we need to subtract the consecutive length values. The first two length values are $12$ and $6$, so their first difference would be $6-12=-6$. The next first difference value is $4-6=-2$. And so on.

This can be summarized in the following table of values.

<table>      <thead> <tr> <th>Width, &#92;(w&#92;)</th> <th>Length, &#92;(l&#92;)</th> <th>First Difference in Length</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(12&#92;)</td> <td> </td> </tr> <tr> <td rowspan="2">&#92;(6-12=-6&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(6&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4-6=-2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3-4=-1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2.4-3=-0.6&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(2.4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2-2.4=-0.4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(6&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

**Observations**

<!-- -->

-   First differences are negative — this tells us that as the width increases, the length decreases.
-   First differences are not equal — the relation between the width and the length of the rectangle is non-linear.

#### Solution — Graph

Since we selected the values for the width in our table of values and then calculated the length, our graph shows

<!-- -->

-   Independent variable: width, $w$
-   Dependent variable: length, $l$

**Observations**

<!-- -->

-   Relation is non-linear since it is not possible to connect all our points using a single straight line.
-   A curve is needed to connect the points.

![The 6 points from the previous table of values plotted where width is on the horizontal axis and length is on the vertical axis. The points are connected with a curve.](../../../assets/cemc/measurement-geometry-and-trigonometry/91ea749c-Ex1-2.svg)

!!! info ""

    Notice: As the width increases, the length is decreasing. The graph is approaching the horizontal axis but will never actually meet it. Can you explain why?

### Example 2

!!! info ""

    A rectangle has an area of $24$. Make a table of values and a graph of the relation between the rectangle's width and perimeter. Determine the dimensions when the perimeter is a minimum.

#### Solution — Table of Values: Part 1

| Width,<br>$w$ | Length | Perimeter |
| --- | --- | --- |
|   |   |   |
|   |   |   |
|   |   |   |
|   |   |   |
|   |   |   |
|   |   |   |
|   |   |   |

For the table of values, we will

<!-- -->

1.  choose the width values to start at $2$ and systematically increase by $1$, and
2.  then calculate the length and the perimeter of the rectangle.

Since the area of the rectangle is $24$, we can calculate the length using the formula $l=\dfrac{24}{w}$.

We also know that the perimeter of the rectangle is $P=2w+2l$.

So when the width is $2$ and the length is $12$, the perimeter would be $2 \times 2 + 2 \times 12 = 28$. When the width is $3$ and the length is $8$, the perimeter is $22$. And so on.

This can be summarized in the following table of values:

| Width,<br>$w$ | Length,<br>$l=\dfrac{24}{w}$ | Perimeter,<br>$P=2w+2l$ |
| --- | --- | --- |
| $2$ | $12$ | $28$ |
| $3$ | $8$ | $22$ |
| $4$ | $6$ | $20$ |
| $5$ | $4.8$ | $19.6$ |
| $6$ | $4$ | $20$ |
| $7$ | $\approx3.4$ | $\approx20.9$ |
| $8$ | $3$ | $22$ |

**Observations**

<!-- -->

-   As the width increases, the perimeter decreases at first and then increases.
-   The table suggests that the minimum perimeter occurs when the width is close to $5$.

#### Solution — Graph

Looking at our graph of the width and the perimeter of the rectangle, this is a non-linear relation. If we connect the points on the graph with a curve, the curve may reach below the lowest point of $\left(5,19.6\right)$.

But will the graph reach below this point when the width is less than $5$ or greater than $5$?

Since the graph is not symmetric, we need to use greater accuracy in our table of values to find the minimum perimeter.

![The 7 points from the previous table of values plotted and joined by a curve where width is on the horizontal axis and perimeter is on the vertical axis.](../../../assets/cemc/measurement-geometry-and-trigonometry/3c9b1c9f-Ex2-2.svg)

#### Solution — Table of Values: Part 2

To get more accuracy for the minimum perimeter, we will make a new table of values starting with a width of $4.7$ and systematic increases of $0.1$.

| Width | Length | Perimeter |
| --- | --- | --- |
| $4.7$ | $\approx5.11$ | $\approx19.613$ |
| $4.8$ | $5$ | $19.6$ |
| $4.9$ | $\approx4.90$ | $\approx19.596$ |
| $5$ | $4.8$ | $19.6$ |
| $5.1$ | $\approx4.71$ | $\approx19.611$ |

For the smallest perimeter calculated,

<!-- -->

-   the width is $4.9$, and
-   the length is approximately $4.9$.

Notice that these dimensions are almost equal. This suggests that the actual minimum occurs when the rectangle is a square.

<!-- -->

-   Side length would be the square root of the area, or $\sqrt{24}\approx4.8990$.
-   Perimeter of the square would be $4\sqrt{24}\approx19.5959$.

### Minimizing the Perimeter of a Rectangle Enclosed on Four Sides

!!! info ""

    For a rectangle enclosed on four sides with a fixed area, the minimum perimeter occurs when the length and the width of the rectangle are equal.

### Example 3

!!! info ""

    A rectangular vegetable garden is to have an area of $256$ m<sup>2</sup> and a fence around all four sides. If fencing material costs $\$27$/m, what is the lowest possible cost for the fence?

??? success "Solution"

    For the lowest possible fence cost, we will need the perimeter of the garden to be a minimum.

    The minimum perimeter occurs when the rectangle is a square.

    Let $s$ represent the side length of the garden in metres, where $s\gt0$.

    ![A square with side lengths s.](../../../assets/cemc/measurement-geometry-and-trigonometry/caa65dfa-Ex3.svg)

    Since we know the area of the garden, we can write an equation and solve for $s$.

    $$
    \begin{align*} s^2&=A\\ s^2 &= 256 \\ s &= \sqrt{256} = 16 \end{align*}
    $$

    The minimum perimeter would be $4s=4\left(16\right)=64$ m.

    The lowest possible cost for the fence is $64\left(\$27\right)$ or $\$1728$.

### Check Your Understanding 1

#### Question — Version 1

A rectangle has an area of $69$. What is the smallest possible perimeter of the rectangle? Round your answer to 1 decimal place.

#### Answer — Version 1

Perimeter $= 33.2$

#### Feedback — Version 1

The perimeter encloses the rectangle on all four sides so the smallest possible perimeter occurs when the rectangle is a square.

Let $s$ represent the side length of the square, where $s \gt 0$.

$$
\begin{align*} A=s^{2} &=69 \\ s &=\sqrt{69} \\ s & \approx 8.307 \\ P &=4 s \\ P & \approx 33.228 \end{align*}
$$

The smallest possible perimeter is approximately $33.2$.

#### Question — Version 2

A rectangle has an area of $46$. What are the dimensions of the rectangle that would minimize the perimeter? Round your answer to 1 decimal place.

#### Answer — Version 2

Length $= 6.8$, Width $= 6.8$

#### Feedback — Version 2

The perimeter encloses the rectangle on all four sides so the smallest possible perimeter occurs when the rectangle is a square.

Let $s$ represent the side length of the square, where $s \gt 0$.

$$
\begin{align*} A=s^{2} &=46 \\ s &=\sqrt{46} \\ s & \approx 6.782 \end{align*}
$$

Dimensions of approximately $6.8 \times 6.8$ would minimize the perimeter of the rectangle.

## Rectangles Enclosed on Three Sides

### Explore This 2

#### Description

The rectangle has a fixed area of $32$. Consider the length, the area, and the sum of the $3$ side lengths of the rectangle, excluding the bottom side. How do changes in the width of the rectangle affect these values? What are the dimensions of the rectangle when the sum of the $3$ side lengths is a minimum?

![A rectangle enclosed on three sides.](../../../assets/cemc/measurement-geometry-and-trigonometry/e8f7b5ca-MT1-07-P3-XT2.svg)

Observe the following table of values.

| Width | Length | Perimeter |
| --- | --- | --- |
| $1$ | $32$ | $65$ |
| $2$ | $16$ | $34$ |
| $3$ | $10.67$ | $24.33$ |
| $4$ | $8$ | $20$ |
| $5$ | $6.4$ | $17.8$ |
| $6$ | $5.33$ | $16.67$ |
| $7$ | $4.57$ | $16.14$ |
| $8$ | $4$ | $16$ |
| $9$ | $3.56$ | $16.11$ |
| $10$ | $3.2$ | $16.4$ |
| $11$ | $2.91$ | $16.82$ |
| $12$ | $2.67$ | $17.33$ |
| $13$ | $2.46$ | $17.92$ |

#### Interactive Version

[Area of a Rectangle](https://ggbm.at/dmrydhyv)

### Explore This 2 Summary

In Explore This 2, you might have noticed the following:

<!-- -->

-   The area of the rectangle was constant.

-   Beginning with a width of $1$, as the width of the rectangle increased, the length decreased.

    ![A rectangle with width 4 and length 8. One width is along a solid line.](../../../assets/cemc/measurement-geometry-and-trigonometry/28ab185d-ET2-Summ-1.svg)

    ![A rectangle with width 8 and length 4. One width is along a solid line.](../../../assets/cemc/measurement-geometry-and-trigonometry/11313e19-ET2-Summ-2.svg)

    ![A rectangle with width 16 and length 2. One width is along a solid line.](../../../assets/cemc/measurement-geometry-and-trigonometry/910539f5-ET2-Summ-3.svg)

-   Beginning with a width of $1$, as the width of the rectangle increased, the sum of the $3$ enclosing side lengths decreased at first then later increased.

    ![A rectangle with width 4 and length 8. One width is along a solid line.](../../../assets/cemc/measurement-geometry-and-trigonometry/28ab185d-ET2-Summ-1.svg)

    Sum of $20$

    ![A rectangle with width 8 and length 4. One width is along a solid line.](../../../assets/cemc/measurement-geometry-and-trigonometry/11313e19-ET2-Summ-2.svg)

    Sum of $16$

    ![A rectangle with width 16 and length 2. One width is along a solid line.](../../../assets/cemc/measurement-geometry-and-trigonometry/910539f5-ET2-Summ-3.svg)

    Sum of $20$

-   The minimum sum of the $3$ side lengths occured when the width was double the length of the rectangle.

### Example 4

!!! info ""

    A rectangular skating rink has an area of $20$ m<sup>2</sup>. The rink has a wall on one side. A rubber border is laid along the other $3$ sides of the rink to protect the ground from sharp skates.

    Use a spreadsheet to determine the minimum amount of rubber border needed.

??? success "Solution"

    A spreadsheet is a table of values where each table location is called a cell.

    Spreadsheet applications are useful because they enable the user to use formulas that refer to the value in a particular cell for a calculation. If the value in the reference cell is changed, all the formulas using that cell will automatically change too.

    Use a spreadsheet application such as Microsoft Excel, Google Sheets, or OpenOffice Calculate to follow along with this example. If you haven't worked with spreadsheets before, you may want to spend a few minutes looking online for some introductory how-to videos.

    **Step 1: Setting up the spreadsheet**

    We will select values for the rink's width and calculate the corresponding lengths and the amount of border needed.

    Let the width, $w$, be the side of the rink opposite the wall in metres.

    <!-- -->

    -   The Width will be the values in Column A.
    -   The Length of the rink will be the values in Column B.
    -   The amount of Border needed will be the values in Column C.

    We will start the width at $1$ in cell A2.

    We know the area is $20$ and $l=\dfrac{20}{w}$, so the formula for cell B2 is "=20/A2" .

    The expression $w + 2l$ for the border becomes the formula "=A2+2\*B2" in cell C2.

    |   | A | B | C |
    | --- | --- | --- | --- |
    | 1 | Width | Length | Border |
    | 2 | 1 | =20/A2 | =A2+2\*B2 |

    The resulting values are $20$ for the length and $41$ for the border.

    |   | A | B | C |
    | --- | --- | --- | --- |
    | 1 | Width | Length | Border |
    | 2 | 1 | 20.0000 | 41.0000 |

    **Step 2: Using formulas**

    In cell A3, we can use the formula "=A2+1" to increase the width by $1$ in the next row.

    Since the formulas for Length and Border are the same as the row above, we can copy the cells B2 and C2 then paste them into cells B3 and C3. If you double-click on cell B2, you will see that the formula has been automatically adjusted for the fact that we pasted one row lower than the cells we copied from.

    |   | A | B | C |
    | --- | --- | --- | --- |
    | 1 | Width | Length | Border |
    | 2 | 1 | 20.0000 | 41.0000 |
    | 3 | =A2+1 | =20/A3 | =A3+2\*B3 |

    Notice that all the cells in Row 3 are formulas. We can copy and paste this row to the rows below to extend the table.

    |   | A | B | C |
    | --- | --- | --- | --- |
    | 1 | Width | Length | Border |
    | 2 | 1 | 20.0000 | 41.0000 |
    | 3 | 2 | 10.000 | 22.0000 |
    | 4 | 3 | 6.6667 | 16.3333 |
    | 5 | 4 | 5.0000 | 14.0000 |
    | 6 | 5 | 4.0000 | 13.0000 |
    | 7 | 6 | 3.3333 | 12.6667 |
    | 8 | 7 | 2.8571 | 12.7143 |
    | 9 | 8 | 2.5000 | 13.0000 |
    | 10 | 9 | 2.2222 | 13.4444 |

    It looks like the minimum border is close to $12.7$ when the width is $6$.

    **Step 3: Zooming in**

    To get a more accurate answer, we can change our starting value in cell A2 to be $5.5$.

    In cell A3, changing the formula to "=A2+0.1" increases the width by increments of $0.1$.

    |   | A | B | C |
    | --- | --- | --- | --- |
    | 1 | Width | Length | Border |
    | 2 | 5.5 | =20/A2 | =A2+2\*B2 |
    | 3 | =A2+0.1 | =20/A3 | =A3+2\*B3 |

    We can copy and paste Row 3 again to change the rest of the table.

    |   | A | B | C |
    | --- | --- | --- | --- |
    | 1 | Width | Length | Border |
    | 2 | 5.5 | 3.6364 | 12.7727 |
    | 3 | 5.6 | 3.5714 | 12.7429 |
    | 4 | 5.7 | 3.5088 | 12.7175 |
    | 5 | 5.8 | 3.4483 | 12.6966 |
    | 6 | 5.9 | 3.3893 | 12.6797 |
    | 7 | 6.0 | 3.3333 | 12.6667 |
    | 8 | 6.1 | 3.2787 | 12.6574 |
    | 9 | 6.2 | 3.2258 | 12.6516 |
    | 10 | 6.3 | 3.1746 | 12.6492 |
    | 11 | 6.4 | 3.125 | 12.6500 |
    | 12 | 6.5 | 3.0769 | 12.6538 |

    **Step 4: Conclusion**

    In the spreadsheet, the minimum border of $12.6492$ occurs when the width of the rink is $6.3$ and the length is approximately $3.1746$.

    Notice that the width is almost double the length.

    This suggests that if the width is equal to twice the length, we may get the minimum amount of border needed.

### Check Your Understanding 2

#### Question

A rectangular swimming area of $50$ m<sup>2</sup> is bounded by a floating rope on $3$ sides and a beach on the fouth side. Complete the table of values to graph the relation for the width of the swimming area, in metres, and the total length of the rope needed, in metres. Round all values to 1 decimal place.

![The total swimming area is 50 metres squared.](../../../assets/cemc/measurement-geometry-and-trigonometry/b67d83ae-MT1-07-P3-CYU2-1.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

| Swimming Area<br> Width (m) | Total Rope<br> Length (m) |
| --- | --- |
| $4$ |   |
| $6$ |   |
| $8$ |   |
| $10$ |   |
| $12$ |   |
| $14$ |   |

**Hint**

Sample calculation for the first table row:

$\begin{aligned} \text { Length of Swimming Area }=\frac{\text { area }}{\text { width }}=\frac{50}{4}=12.5 \end{aligned}$

$\begin{aligned} \text { Total Rope Length } &=2 \times \text { length }+\text { width } \\ &=2 \times 12.5+4 \\ &=29 \end{aligned}$

??? success "Feedback"

    | Swimming Area<br> Width (m) | Total Rope<br> Length (m) |
    | --- | --- |
    | $4$ | $29$ |
    | $6$ | $22.7$ |
    | $8$ | $20.5$ |
    | $10$ | $20$ |
    | $12$ | $20.3$ |
    | $14$ | $21.1$ |

    ![The graph of swimming area width (along the x-axis) versus total rope length (along the y-axis). Points plotted from the table of values.](../../../assets/cemc/measurement-geometry-and-trigonometry/ed12061b-MT1-07-P3-CYU2-2.png)

    <small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

    The graph, generated from the table of values, shows us how the total rope length changes with the width of the swimming area. It is an asymmetric curve. If required, the graph could be used to estimate the minimum total length of rope needed.

#### Interactive Version

[Perimeter and Area](https://ggbm.at/u4d5hzbu)

### Minimizing Perimeter of a Rectangle Enclosed on $3$ Sides

!!! info ""

    If a rectangle enclosed on $3$ sides has a fixed area, then the minimum sum of the $3$ side lengths of the rectangle occurs when the length of the third side is double the length of the two parallel sides.

    ![The width is s and the length is 2s.](../../../assets/cemc/measurement-geometry-and-trigonometry/dc9e0f41-Enclosed.svg)

### Try This Revisited

!!! info ""

    The area under a wooden rectangular arch is $128$ ft<sup>2</sup>.

    What dimensions would minimize the amount of wood needed to build the arch?

    [:material-image-outline: Figure: A rectangular arch. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT1/MT1-07/MT1-07-P1/RectArch.jpg){ .figure-link }

    Source: Garden Rectangle -\
    adisa/iStock/Getty Images

??? success "Solution"

    Since the arch is on $3$ sides of the rectangular area, the minimum amount of wood needed occurs when the top of the arch is double the height of the two sides.

    Let $x$ represent the height and $2x$ represent the width of the arch in feet, where $x\gt 0$.

    Since the area is $128$ ft<sup>2</sup>,

    $$
    \begin{align*} lw&=A\\ x\left(2x\right) &= 128 \\ 2x^2 &= 128 \\ x^2 &= 64 \\ x &= 8 \end{align*}
    $$

    The minimum amount of wood is needed if the arch has a height of $8$ feet and a width of $16$ feet.

### Check Your Understanding 3

#### Question — Version 1

A rectangular garden is enclosed with edging on three sides and a wall on the fourth side. If the area of the garden is $51$ m<sup>2</sup>, what is the smallest possible amount of edging needed?

Round your answer to 1 decimal place.

#### Answer — Version 1

Minimal amount of edging $=20.2$ m.

#### Feedback — Version 1

The edging encloses the rectangle on three sides so the smallest possible amount occurs when the third side is twice the length of the two parallel sides.

Let $x$ represent the length of the two parallel sides and $2x$ represent the length of the third side, where $x \gt 0$.

$$
\begin{align*} l w &=A \\ x(2 x) &=51 \\ 2 x^{2} &=51 \\ x^{2} &=25.5 \\ x &=\sqrt{25.5} \\ &=5.049 \ldots \end{align*}
$$

The minimal amount of edging needed is $4 \times 5.049 \ldots \approx 20.2$ m.

#### Question — Version 2

The area of a rectangular farm pasture is $82$ m<sup>2</sup>. The farm pasture is enclosed with fencing on three sides and a river on the fourth side. What are the dimensions of the farm pasture that would minimize the amount of fencing needed?

Round your answer to 1 decimal place.

#### Answer — Version 2

Width (opposite the river) $=12.8$ m.

Length $=6.4$ m.

#### Feedback — Version 2

The fencing encloses the rectangular farm pasture on three sides so the minimum amount of fencing occurs when the third side is twice the length of the two parallel sides.

Let $x$ represent the length of the two parallel sides and $2x$ represent the length of the third side, where $x \gt 0$.

$$
\begin{align*} l w &=A \\ x(2 x) &=82 \\ 2 x^{2} &=82 \\ x^{2} &=41 \\ x &=\sqrt{41} \\ &=6.403 \dots \end{align*}
$$

Dimensions of $6.4 \times 12.8$ m would minimize the amount of fencing needed.

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, we learned the following:

    <!-- -->

    -   Rectangles with the same area may have different perimeters.

    -   When the area of a rectangle is a fixed value, the minimum sum of the $3$ or $4$ enclosing sides can be estimated using systematic trial to make a table of values or a graph.

    -   With a fixed area, the relationship between the width and the length and the optimal size of a rectangle depends on the number of enclosing sides.

        <!-- -->

        -   For a rectangle enclosed on $4$ sides, the minimum perimeter occurs when the length and the width are equal.
        -   For a rectangle enclosed on $3$ sides, the sum of the $3$ side lengths is a minimum when the length of the third side is double the length of the two parallel sides.

### Take It With You

A regular hexagon has an apothem of $10.2$ cm. The regular hexagon, a circle, and a square each have an area of $360$ cm$^2$. Which shape has the smallest perimeter?

!!! info ""

    Recall

    The apothem of a regular polygon is a line from the centre of the polygon perpendicular to one of the sides.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/a74740a5-tiwy.svg)

## Explore This 1

### Explore This 1

#### This review item is taken from* Rectangles Enclosed on Four Sides.

<div class="applet" style="aspect-ratio: 777 / 456"><iframe src="https://www.geogebra.org/material/iframe/id/kmgdbnzz/width/777/height/456/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/kmgdbnzz)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/kmgdbnzz#](https://ggbm.at/kmgdbnzz)</small>

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Rectangles Enclosed on Four Sides.

## Explore This 2

### Explore This 2

#### This review item is taken from* Rectangles Enclosed on Three Sides.

<div class="applet" style="aspect-ratio: 818 / 455"><iframe src="https://www.geogebra.org/material/iframe/id/dmrydhyv/width/818/height/455/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/dmrydhyv)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/dmrydhyv#](https://ggbm.at/dmrydhyv)</small>

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Rectangles Enclosed on Three Sides.

<div class="applet" style="aspect-ratio: 800 / 580"><iframe src="https://www.geogebra.org/material/iframe/id/u4d5hzbu/width/800/height/580/border/ffffff/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/u4d5hzbu)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/u4d5hzbu#](https://ggbm.at/u4d5hzbu)</small>

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Rectangles Enclosed on Three Sides.

## Exercises

1.  Bruslan is the architect in charge of designing a new elementary school. He has been told that each rectangular classroom should include $25$ m<sup>2</sup> of common space, plus $1.50$ m<sup>2</sup> per student for desks and chairs. If the maximum number of students in a class is $22$, what is the least possible perimeter that Bruslan's classroom design could have? Round your answer to one decimal place.

2.  Jasneet has a $4$ m by $5$ m rectangular garden plot in her backyard. She wants to double the area of her garden this year but minimize the amount of fencing she needs to enclose the garden on all sides. By how much should she increase the dimensions of her new garden? Round your answers to one decimal place.

3.  The perimeter is minimized for a rectangle with an area of $35$ cm<sup>2</sup>. What is the area of a circle that has the same perimeter as the rectangle? Round your answer to one decimal place.

4.  Lovisa has $1512$ tiles, each measuring $1$ inch by $1$ inch. She is going to use the tiles to cover a rectangular tabletop then put a decorative border along the outer edge. Assume that Lovisa will use all of the tiles and that they cannot be cut into smaller pieces. Determine the dimensions of the tabletop that will minimize the length of the decorative border.

5.  A community beach wants to rope off a swimming area of $400$ m<sup>2</sup>. Should they create a semicircular or rectangular area if they want to minimize the roping needed?

    ![A beach makes one side of a semicircle and a rectangle.](../../../assets/cemc/measurement-geometry-and-trigonometry/933b0daa-Q5.svg)

6.  Tjah has a rectangular field for his horses with a fence on three sides and a river as the fourth side. The present dimensions of the field are $30$ m by $30$ m, but the fence is old and needs replacing. Tjah thinks that changing the dimensions of the field will save him time and fencing. How much less fencing will Tjah need if the same area is enclosed in the most efficient way? Round your answer to one decimal place.

7.  Varsha is planning a $20$ m<sup>2</sup> rectangular pen for her rabbits. The fencing she likes costs $\$3.49$ per metre, and must be purchased in half-metres. She is considering a free-standing (enclosed on four sides) pen compared to one that is built using a wall as one of the sides. What would be the difference in cost between these two options, assuming each one is planned in the most optimal way?

8.  Two adjacent, congruent, partially-enclosed pens have a river on the fourth side and a combined area of $100$ m<sup>2</sup>. Use a table of values or a spreadsheet to determine the minimum length of fencing, to one decimal place, needed to construct the pens.

    ![The two pens share a side and have the same width.](../../../assets/cemc/measurement-geometry-and-trigonometry/3dbabb11-Q8-1.svg)

9.  Pharell is planning to build a $128$ m<sup>2</sup> deck against his house. He wants to enclose the deck using glass panels along the outer edges of the deck. To minimize his costs, he wants to use the least amount of glass panelling.

    <!-- -->

    a.  If the deck is rectangular with the house on one side, what length of the deck’s edge will need glass panelling?

        ![](../../../assets/cemc/measurement-geometry-and-trigonometry/a3e2be91-Q9-1.svg)

    b.  Pharell considers making an L-shaped deck on the corner of the house. Two congruent short edges would be touching and perpendicular to the house walls while two congruent longer edges would be parallel to the house walls. What dimensions should he use to minimize the length of the deck’s edge that will need glass panelling and what is the minimum length of the deck's edge? Round your answers to one decimal place.

        ![](../../../assets/cemc/measurement-geometry-and-trigonometry/3e257c6a-Q9-2.svg)

    c.  Which configuration should Pharell choose to minimize the length of the deck’s edge?

??? success "Answers"

    1.  $30.5$ m

    2.  Increase the $4$ m side of the garden by $2.3$ m and the $5$ m side by $1.3$ m.

    3.  $44.6$ cm<sup>2</sup>

    4.  $36$ inches by $42$ inches

    5.  Semicircular area, $50.1$ m of roping compared to $56.6$ m for rectangular area

    6.  $5.1$ m

    7.  $\$62.82-\$45.37=\$17.45$

    8.  $34.6$ m

    9.  <!-- -->

        a.  $32$ m
        b.  Shorter edges $6.5$ m, longer edges $13.1$ m, glass panelling $39.2$ m
        c.  Rectangular deck

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  Area of the current garden:

        $$
        \begin{align*} A&=lw\\&=4\times 5\\&=20\end{align*}
        $$

        The area of the current garden is $20$ m<sup>2</sup> so the area of the new garden will be $40$ m<sup>2</sup>.

        Jasneet can minimize the amount of fencing by making the new garden a square.

        $$
        \begin{align*} A&=s^2\\ 40&=s^2\\ s&=\sqrt{40}\\ &=6.324\ldots \end{align*}
        $$

        Jasneet will need to increase the $4$ m side of the garden by $2.3$ m and the $5$ m side by $1.3$ m.

    3.  There is no solution provided for this question.

    4.  The area of the tabletop is equivalent to the total area of the tiles; that is, $1512$ in<sup>2</sup>. The optimal shape to minimize the perimeter for the border is a square with side lengths $\sqrt{1512} \approx 38.9$ inches.

        However, because the tiles cannot be cut, we need to find integer dimensions as close as possible to $38.9$ in by $38.9$ in and have a product of $1512$. Let's work our way down from $38.9$, testing if $1512$ is divisible by each integer as we go:

        |   |   |
        | --- | --- |
        | $1512 \div 38 = 39.789$ | Doesn't work |
        | $1512 \div 37 = 40.864$ | Doesn't work |
        | $1512 \div 36 = 42$ | This one works |

        So the dimensions for the tabletop that is closest to a square and will minimize the amount of border needed are $36$ inches by $42$ inches.

    5.  There is no solution provided for this question.

    6.  The current length of fencing being used is $30+30+30=90$ m, to enclose an area of $30 \times 30 = 900$ m<sup>2</sup>. The optimal dimensions for a rectangle enclosed on three sides are $x$ (perpendicular to the fourth side) by $2x$ (parallel to the fourth side). The sum of the three side lengths is $x + 2x + x = 4x$ with an area of $A=x\left(2x\right)=2x^2$.

        Tjah can use these relationships to determine the optimal dimensions for a $900$ m<sup>2</sup> area enclosed on three sides:

        $$
        \begin{align*} A &= 2x^2 \\ 900 &= 2x^2 \\ x^2 &= 450 \\ x &= \sqrt{450} \qquad \text{since }x\gt0 \\ & = 21.213 \ldots \end{align*}
        $$

        This results in $4x = 4\left(21.213 \ldots\right)=84.852 \ldots$ metres of fencing needed.

        The original field had $90$ m of fencing so $90-84.852 \ldots \approx 5.1$ metres would be saved.

    7.  There is no solution provided for this question.

    8.  Let $x$ represent the length of the each of the three parallel sides and $y$ represent the length of each of the congruent lengths parallel to the river.

        ![](../../../assets/cemc/measurement-geometry-and-trigonometry/75e48e0b-Q8-2.svg)

        The total area is $100$ m<sup>2</sup>, so we can determine an expression for $y$ in terms of $x$.

        $$
        \begin{align*} A&=(2y)(x)\\ 100&=2xy\\ y&=\dfrac{50}{x} \end{align*}
        $$

        The total length of fencing used is $F = 3x+2y$.

        Now we construct a table of values or spreadsheet by selecting systematic values of $x$, beginning with $2$ and increasing by $2$. Knowing $x$, we can calculate the values for $y$ and $F$ using our formulas.

        | $x$ | $y=\dfrac{50}{x}$ | $F=3x+2y$ |
        | --- | --- | --- |
        | $2$ | $\dfrac{50}{2}=25$ | $3\left(2\right)+2\left(25\right)=56$ |
        | $4$ | $12.5$ | $37$ |
        | $6$ | $8.33\ldots$ | $34.66\dots$ |
        | $8$ | $6.25$ | $36.5$ |
        | $10$ | $5$ | $40$ |
        | $12$ | $4.16\dots$ | $44.33\ldots$ |

        We can see that the minimum fencing occurs when $x$ is between $4$ m and $8$ m.

        We can zoom in on the middle of this interval by selecting systematic values of $x$ beginning with $5.1$ and increasing by $0.1$.

        | $x$ | $y=\dfrac{50}{x}$ | $F=3x+2y$ |
        | --- | --- | --- |
        | $5.1$ | $9.803\ldots$ | $34.907\ldots$ |
        | $5.2$ | $9.615\ldots$ | $34.830\ldots$ |
        | $5.3$ | $9.433\ldots$ | $34.767\ldots$ |
        | $5.4$ | $9.259\ldots$ | $34.718\ldots$ |
        | $5.5$ | $9.090\ldots$ | $34.681\ldots$ |
        | $5.6$ | $8.928\ldots$ | $34.657\ldots$ |
        | $5.7$ | $8.771\ldots$ | $34.643\ldots$ |
        | $5.8$ | $8.620\ldots$ | $34.641\ldots$ |
        | $5.9$ | $8.474\ldots$ | $34.649\ldots$ |

        The minimum length of fencing needed is $34.6$ metres.

    9.  There is no solution provided for this question.
