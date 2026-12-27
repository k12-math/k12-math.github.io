---
title: "Combining Transformations"
source: "https://courseware.cemc.uwaterloo.ca/8/32/assignments/112"
course: "Advanced Functions and Pre-Calculus"
---

# Combining Transformations

## Lesson Part 1

### Transformations Review

In previous modules, we have examined specific transformations separately.

#### Translations

We saw that for some function, $y=f(x)$, $g(x)=f(x-h)+k$ is a translation of $y=f(x)$ horizontally $h$ units (to the right if $h \gt 0$ or to the left if $h \lt 0$) and vertically $k$ units (up if $k \gt 0$ and down if $k \lt 0$).

On the graph, $g(x)=f(x-5)-2$ is a translation of $y=f(x)$. It has been translated $5$ units to the right and $2$ units down.

![The graph of the functions y equals f of x and g of x equals f of open bracket x minus 5 close bracket minus 2.](../../../assets/cemc/advanced-functions-and-pre-calculus/b0d63bfd-translationsummary.png)

#### Reflections

We then saw that for some function, $y=f(x)$, $g(x) = -f(x)$ is a reflection of $y=f(x)$ about the $x$-axis.

And we saw that for some function, $y=f(x)$, $g(x) = f(-x)$ is a reflection of $y=f(x)$ about the $y$-axis.

This generalizes so that for some function, $y=f(x)$, $g(x) = af(bx)$ is at least a reflection of $y=f(x)$ about the $x$-axis if $a \lt 0$ and about the $y$-axis if $b \lt 0$. (Horizontal and/or vertical stretches may also be involved.)

There is a graph presented which illustrates this.

![The graph of the functions y equals f of x, g of x equals negative f of x, and h of x equals g of negative x.](../../../assets/cemc/advanced-functions-and-pre-calculus/772a3a78-reflectionsummary.png)

#### Vertical Stretches

Next, we saw that for some function, $y=f(x)$, $g(x) = af(x)$, where $a \gt 0$, is a vertical stretch of $y=f(x)$ about the $x$-axis by a factor of $a$.

We know that there is a reflection if $a \lt 0$, so we generalize.

For some function, $y=f(x)$, $g(x)=af(x)$ is a vertical stretch of $y=f(x)$ about the $x$-axis by a factor of $\lvert a \rvert$.

![The graph of the functions f of x equals the square root of x, and g of x equals negative 2 times f of x.](../../../assets/cemc/advanced-functions-and-pre-calculus/fd1759cb-vstretchsummary.png)

If $\lvert a \rvert \gt 1$, $g(x)$ stretches away from the $x$-axis.\
If $\lvert a \rvert \lt 1$, $g(x)$ compresses towards the $x$-axis.

On the graph, $g(x)=-2f(x)$ is a reflection of $y=f(x)$ about the $x$-axis and a vertical stretch of $y=-f(x)$ about the $x$-axis by a factor of $2$.

Recall that $A$ is called an invariant point since it is on the line of reflection.

#### Horizontal Stretches

Finally, we saw that for some function, $y=f(x)$, $g(x)=f(bx)$, where $b \gt 0$, is a horizontal stretch of $y=f(x)$ about the $y$-axis by a factor of $\dfrac{1}{b}$.

We know that there is a reflection if $b \lt 0$, so we generalize.

For some function $y=f(x)$, $g(x)=f(bx)$ is a horizontal stretch of $y=f(x)$ about the $y$-axis by a factor of $\dfrac{1}{\lvert b \rvert}$.

![The graph of f of x equals one over x, and g of x equals f of negative 2x.](../../../assets/cemc/advanced-functions-and-pre-calculus/21993003-hstretchsummary.png)

If $\lvert b \rvert \gt 1$, $g(x)$ compresses towards the $y$-axis.\
If $\lvert b \rvert \lt 1$, $g(x)$ stretches away from the $y$-axis.

On the graph, $g(x)=f(-2x)$ is a reflection of $y=f(x)$ about the $y$-axis and a horizontal stretch of $y=f(-x)$ about the $y$-axis by a factor of $\dfrac{1}{2}$.

## Lesson Part 2

So let's generalize and combine all the transformations.

### General Equation

If $y=f(x)$ is a function, then the general equation of a function containing all of the possible transformations is

$$
y={\color{BrickRed}a}f({\color{NavyBlue}b}(x- {\color{Mulberry}h}))+{\color{Violet}{k}}
$$

The value of ${\color{BrickRed}a}$ affects the function vertically about the $x$-axis.

<!-- -->

-   If ${\color{BrickRed}a} \lt 0$, then $f(x)$ is reflected about the $x$-axis.
-   $f(x)$ is stretched vertically about the $x$-axis by a factor of $\lvert {\color{BrickRed}a} \rvert$.
-   For $\lvert {\color{BrickRed}a} \rvert \gt 1$, $f(x)$ stretches away from the $x$-axis.
-   For $\lvert {\color{BrickRed}a} \rvert \lt 1$, $f(x)$ compresses towards the $x$-axis.

The value of ${\color{NavyBlue}b}$ affects the function horizontally about the $y$-axis.

<!-- -->

-   If ${\color{NavyBlue}b} \lt 0$, then $f(x)$ is reflected about the $y$-axis.
-   $f(x)$ is stretched horizontally about the $y$-axis by a factor of $\dfrac{1}{\lvert {\color{NavyBlue}b} \rvert}$.
-   For $\lvert {\color{NavyBlue}b} \rvert \lt 1$, $f(x)$ stretches away from the $y$-axis.
-   For $\lvert {\color{NavyBlue}b} \rvert \gt 1$, $f(x)$ compresses towards the $y$-axis.

The value of ${\color{Mulberry}h}$ affects the function horizontally, translating it right if ${\color{Mulberry}h} \gt 0$ and left if ${\color{Mulberry}h} \lt 0$.

The value of ${\color{Violet}k}$ affects the function vertically, translating it up if ${\color{Violet}k} \gt 0$ and down if ${\color{Violet}k} \lt 0$.

### Check Your Understanding A

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

### General Mapping

So we have the general equation of a function containing all of the possible transformations. What does the general mapping look like?

If $y=f(x)$ is a function, then the general equation of a function containing all of the possible transformations is

$$
y={\color{BrickRed}a}f({\color{NavyBlue}b}(x- {\color{Mulberry}h}))+{\color{Violet}{k}}
$$

To determine the general mapping that takes the pre-image point $(x,y)$ to its corresponding image point, apply the horizontal transformations to $x$ and the vertical transformations to $y$.

Multiply the $x$-coordinate by $\dfrac{1}{\color{NavyBlue}b}$ to account for the horizontal stretch factor and any reflection in the $y$-axis. Then, add ${\color{Mulberry}h}$ to account for any horizontal translation.

$$
x\rightarrow \dfrac{1}{\color{NavyBlue}b}x+{\color{Mulberry}h}
$$

Multiply the $y$-coordinate by ${\color{BrickRed}a}$ to account for the vertical stretch factor and any reflection in the $x$-axis. Then, add ${\color{Violet}{k}}$ to account for any vertical translation.

$$
y\rightarrow {\color{BrickRed}a}y+{\color{Violet}{k}}
$$

Combining the results, the general mapping can be written

$$
(x,y)\rightarrow \left(\dfrac{1}{\color{NavyBlue}b}x+{\color{Mulberry}h},\ {\color{BrickRed}a}y+{\color{Violet}{k}}\right)
$$

## Lesson Part 3

So let's look at a specific function and substitute it into the general function containing all the transformations.

### General Equation

If $y=f(x)$ is a function, then the general equation of a function containing all of the possible transformations is

$$
y={\color{BrickRed}a}f({\color{NavyBlue}b}(x- {\color{Mulberry}h}))+{\color{Violet}{k}}
$$

#### Example 1

If $y=\sqrt{x}$, then the general equation of a function containing all possible transformations is

$$
y={\color{BrickRed}a}\sqrt{{\color{NavyBlue}b}(x- {\color{Mulberry}h})}+{\color{Violet}{k}}
$$

#### Example 2

If $y = \dfrac{1}{x}$, determine the general equation of a function containing all of the possible transformations.

??? success "Solution"

    This solution is presented for you, but note that the solution can be simplified

    $$
    \begin{align*} y &= {\color{BrickRed}a}\left[ \dfrac{1}{{\color{NavyBlue}b}(x- {\color{Mulberry}h})}\right] +{\color{Violet}{k}} \\ &= \dfrac{{\color{BrickRed}a}}{{\color{NavyBlue}b}(x- {\color{Mulberry}h})}+{\color{Violet}{k}} \end{align*}
    $$

    **Note:** It is very important to write the image in the form $y={\color{BrickRed}a}f({\color{NavyBlue}b}(x- {\color{Mulberry}h}))+{\color{Violet}{k}}$ before attempting to determine the values of ${\color{BrickRed}a}, {\color{NavyBlue}b}, {\color{Mulberry}h}$, and ${\color{Violet}k}$.

#### Example 3

A function, $y=f(x)$, is transformed and its image equation is $y=-2f(3x+15)+4$. Identify the transformations which have been applied to $y=f(x)$ and describe the transformation using mapping notation.

??? success "Solution"

    You'll note that it is not written in the form that matches the general form.

    So we'll rewrite $y=-2f(3x+15) + 4$ as $y = -2f(3(x+5))+4$ to match the general form of $y=af(b(x-h))+k$.

    <!-- -->

    -   $a = -2$, so the function has been reflected about the $x$-axis and stretched vertically by a factor of $2$.
    -   $b=3$, so the function has been stretched horizontally by a factor of $\dfrac{1}{3}$.
    -   $h=-5$ and $k=4$, so the function has been translated horizontally (left $5$ units) and vertically (up $4$ units).

    Using mapping notation, $(x,y) \rightarrow \left(\dfrac{1}{3}x -5, -2y + 4\right)$. We could use this mapping to find the image of specific points of the pre-image function $y=f(x)$.

### Check Your Understanding B and C

These questions are not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 4

### Determine the Image Equation

#### Example 4

The function, $y=f(x)$, and its image, $y=g(x)$, are shown on the grid. Determine a transformation that maps $y=f(x)$ onto $y=g(x)$. Express $g(x)$ as a function of $f(x)$.

![The graph of y equals f of x, and y equals g of x.](../../../assets/cemc/advanced-functions-and-pre-calculus/0d04ede1-findthetransformation1.png)

??? success "Solution"

    We want $g(x) = af(b(x-h))+k$. At the outset, it should be noted that the transformation is not unique.

    Let the vertex $C\,(0,0)$ on $y=f(x)$ map onto the vertex $C' \,(6,7)$ on $y=g(x)$.

    ![The function f of x has a vertex, C, at the point (0, 0). The function g of x has a vertex, C prime, at the point (6, 7).](../../../assets/cemc/advanced-functions-and-pre-calculus/b54b5ddc-findthetransformation1b.png)

    Now, locate two symmetric points on $y=f(x)$.

    $A$ is located at $(-3,9)$ and $B$ is located at $(3,9)$. These points would be graphed by going $3$ units left or right of the vertex and up $9$ units.

    ![The function f of x has symmetric points at A, the point (negative 3, 9), and at B, the point (3, 9). The midpoint between A and B is the point D.](../../../assets/cemc/advanced-functions-and-pre-calculus/359ede33-findthetransformation1c.png)

    Two symmetric points on $y=g(x)$ can be located by moving $3$ units to the left or right of the vertex.

    Determine the two points on $g(x)$ with these $x$-coordinates.

    Therefore, two possible image points on $y = g(x)$ that correspond to $A$ and $B$ on the pre-image are $A' \,(3,2.5)$ and $B' \,(9,2.5)$. These points are shown on the graph.

    ![The function g of x has matching symmetric points at A prime, the point (3, 2.5), and at B prime, the point (9, 2.5). The midpoint between A prime and B prime is the point D prime.](../../../assets/cemc/advanced-functions-and-pre-calculus/e8dc1d8e-findthetransformation2.png)

    There are many ways to find corresponding symmetric points. For example, go $1$ unit up from the vertex of the pre-image and find the corresponding $x$-coordinates of two pre-image points. Then, go $1$ unit down from the vertex of the image and find the corresponding $x$-coordinates of two image points. The transformation is not unique!

    Clearly, $y=f(x)$ has been reflected about the $x$-axis since the pre-image opens up and the image opens down.

    Therefore, $a \lt 0$. $CD$, shown on the pre-image, is $9$ units long and $C'D'$, shown on the image, is $4.5$ units long.

    Therefore, $y=f(x)$ has been stretched vertically by a factor of $\dfrac{4.5}{9}=\dfrac{1}{2}$ and it follows that $a=-\dfrac{1}{2}$.

    Since $y=f(x)$ is symmetric about the $y$-axis, a reflection about the $y$-axis would have no effect.

    We will find a value for $b$ such that $b \gt 0$. $AB$ is $6$ units long and $A'B'$ is also $6$ units long.

    Therefore, $y=f(x)$ has not been stretched horizontally. It follows that $b = 1$.

    So far, we have $a=-\dfrac{1}{2}$ and $b=1$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/815bead3-findthetransformation3.png)

    Since $C\,(0,0) \rightarrow C' \,(6,7)$, the function has been translated $6$ units right and $7$ units up. It follows that $h=6$ and $k=7$.

    Combining all of the information, $g(x) = -\dfrac{1}{2} f(x-6)+7$.

    Using mapping notation, $(x,y) \rightarrow \left(x+6, -\dfrac{1}{2} y + 7\right)$.

    We could verify the correctness of our transformation by selecting points on the pre-image and applying our mapping to see if they are on the image. For example,

    $$
    E(-1,1) \rightarrow \left(-1 + 6, -\dfrac{1}{2} (1) + 7 \right) = E' \,(5,6.5)
    $$

    and

    $$
    F\,(2,4) \rightarrow \left(2 + 6, -\dfrac{1}{2}(4) + 7\right) = F' \,(8,5).
    $$

    ![The graph of f of x and g of x with the points E(-1.1), and F(2,4) mapped to the points E prime (5, 6.5) and F prime (8, 5).](../../../assets/cemc/advanced-functions-and-pre-calculus/976c3d4f-findthetransformation4.png)

    In this example, you may have realized that $f(x)=x^2$.

    Since $g(x)=-\dfrac{1}{2} f(x-6) + 7$ and $f(x) = x^2$, we can write $g(x)=-\dfrac{1}{2} (x-6)^2 + 7$.

    Using this equation and the five points on $g(x)$, you can verify the correctness of the image equation.

### Worksheet

On the worksheet you will be permitted to select from one of five base functions:

$$
y = x^2, \, y = \sqrt{x}, \, y = \dfrac{1}{x}, \, y = 2^x, \text{ and } y=\lvert x \rvert
$$

Once a base function is selected, you will be provided with two graphs. The first is the selected base function and the second is a random transformation of the base function.

You will be asked to determine the values of $a, b, h$, and $k$ which were used to produce the transformed function.

Warning: This may not be as easy as it seems!

### Check Your Understanding D and E

These questions are not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Investigation

See the investigation in the side navigation.

## Lesson Part 5

### Sketch the Function

#### Example 5

Sketch the function $y=-\sqrt{-\dfrac{1}{2}x-1}-3$.

??? success "Solution"

    This function is a transformation of the function $f(x)=\sqrt{x}$.

    ![The graph of the function f of x equals the square root of x.](../../../assets/cemc/advanced-functions-and-pre-calculus/8768efec-squarerootexample1.png)

    We need to rewrite our function in a form so that we can read off the values of $a, b, h$, and $k$.

    $$
    y=-\sqrt{-\dfrac{1}{2}(x+2)}-3
    $$

    Comparing to $y=af(b(x-h))+k$, we see that $a = -1$, $b = -\dfrac{1}{2}$, $h = -2$, and $k=-3$.

    Since both $a$ and $b$ are negative, the function has been reflected about both the $x$-axis and the $y$-axis. This is shown on the graph as $g(x) = -\sqrt{-x}$.

    ![The function f of x has been reflected across the x axis and the y axis to achieve the function g of x equals negative the square root of negative x.](../../../assets/cemc/advanced-functions-and-pre-calculus/b6eba9de-squarerootexample2.png)

    Since $a = -1$, there is no vertical stretch about the $x$-axis. Since $b=-\dfrac{1}{2}$, there is a horizontal stretch about the $y$-axis by a factor of $2$.

    This and the two reflections are shown on the graph as $h(x)=-\sqrt{-\dfrac{1}{2}x}$.

    ![The function g of x has been horizontally stretched by a factor of 2 to achieve the function h of x equals negative the square root of open bracket negative one half x close bracket.](../../../assets/cemc/advanced-functions-and-pre-calculus/5322a1ac-squarerootexample3.png)

    Since $h=-2$ and $k=-3$, the function is finally translated to the left $2$ units and down $3$ units.

    ![The function h of x has been shifted 2 units left and 3 units down to achieve the function y equals negative the square root of open bracket negative one half open bracket x plus 2 close bracket close bracket minus 3.](../../../assets/cemc/advanced-functions-and-pre-calculus/1cd40eb9-squarerootexample4.png)

    The final graph is shown as $y=-\sqrt{-\dfrac{1}{2}(x+2)}-3$.![The graph of the function y equals negative the square root of open bracket negative one half open bracket x plus 2 close bracket close bracket minus 3.](../../../assets/cemc/advanced-functions-and-pre-calculus/74c42b19-squarerootexample5.png)

    **Note**

    There are many approaches to sketching using transformations. No matter which method you choose, you must be sure that your function is written in a form that matches the general form. We wrote our example as

    $$
    y=-\sqrt{-\dfrac{1}{2}(x+2)}-3
    $$

    A common approach to sketching is easily remembered by the three letters R, S, and T.

    <!-- -->

    1.  Reflections first
    2.  Stretches second
    3.  Translations last

    This is the method that was followed in the solution to the previous example.

    Another common approach to sketching functions using transformations is to deal with $a$ first, $b$ second, and $h$ and $k$ last.

    That is, first deal with vertical stretches and reflections about the $x$-axis, then with horizontal stretches and reflections about the $y$-axis, and finally translate these results into the final position.

    It is also not uncommon to develop a mapping and then, using several key points from the base function with the mapping, determine their corresponding images.

    We plot these image points and sketch the graph. For the example, the mapping from the example is $(x,y) \rightarrow (-2x-2, -y -3)$. You may wish to use points $O$, $A$, and $B$ from the above graph and verify that they map to $O'''$, $A'''$, and $B'''$, that the pre-image actually maps to the image.

### Sketch the Function

#### Example 6

Sketch the function $y=\dfrac{2}{3-x}+4$. State the domain and range.

??? success "Solution"

    We observe that the base function is $f(x)=\dfrac{1}{x}$.

    Rewriting in the general form, $y=af(b(x-h))+k$, we get

    $$
    y=2\left[ \dfrac{1}{-(x-3)} \right] + 4
    $$

    From this form, we see that $a=2, b = -1$, $h = 3$, and $k=4$.

    There is reflection about the $y$-axis, a vertical stretch about the $x$-axis by a factor of $2$, and translations $3$ units to the right and $4$ units up.

    The transformation written using mapping notation is $(x,y) \rightarrow (-x+3,2y+4)$.

    The graph shows the image after the function has been reflected about the $y$-axis and stretched vertically by a factor of $2$ about the $x$-axis.

    ![The graph of the functions f of x equals 1 over x, g of x equals 1 over negative x, and h of x equals 2 over negative x.](../../../assets/cemc/advanced-functions-and-pre-calculus/cda82800-reciprocalexample1.png)

    Notice that the asymptotes, $x = 0$ and $y = 0$, are unaffected by the reflection or stretch.

    The image created after the reflection and stretch, is translated to create the required sketch.

    ![The function h of x is shifted up 4 units and right 3 units to become the function y equals 2 over open bracket 3 minus x close bracket plus 4.](../../../assets/cemc/advanced-functions-and-pre-calculus/5ff108a8-reciprocalexample2.png)

    Notice that at this point, the asymptotes move to $x = 3$ and $y = 4$. The final image is shown.

    The domain is $\left\{x \mid x \neq 3,\ x \in \mathbb{R}\right\}$.

    The range is $\left\{y \mid y \neq 4,\ y \in \mathbb{R}\right\}$.

### Summary

<!-- -->

-   We combined reflections, stretches, and translations.
-   We looked at sketching using transformations.

## Exercises

1.  The following functions have undergone the following transformations:

    <!-- -->

    -   a vertical stretch about the $x$-axis by a factor of $2$;
    -   a horizontal stretch about the $y$-axis by a factor of $3$;
    -   a reflection about the $x$-axis; and
    -   a translation right $9$ units and down $5$ units.

    Complete the table below:

    | Base Function Equation | Transformed Function Equation<br> (in simplest form) |
    | --- | --- |
    | $y = \sqrt{x}$ |   |
    | $y = \dfrac{1}{x}$ |   |

2.  ![Piecewise linear function through (-6,3),(-4,-2),(0,4),(2,2),(4,4),(6,-3), in order from left to right](../../../assets/cemc/advanced-functions-and-pre-calculus/2ac84171-exercise2.png)Given the graph of the function $y = f(x)$, draw the graphs of the following transformed functions:

    <!-- -->

    a.  $y = -f(x) + 3$
    b.  $y = 2f\left( -(x - 4) \right) - 2$
    c.  $y = \frac{1}{2}f\left( 2(x + 3) \right)$

3.  State the domain and range of the following functions:

    <!-- -->

    a.  $h(x) = 2(x + 1)^2 - 3$
    b.  $h(x) = -3\sqrt{x + 2} + 5$
    c.  $h(x) = \dfrac{4}{3 - x} - 6$
    d.  $h(x) = -2^{x - 4} + 1$

4.  Write the transformations that were applied to take the graph of $y = \left \lvert x \right \rvert$ to $y = -\frac{1}{7}\left \lvert -2x + 6 \right \rvert - 8$.

5.  The graph of each of the following functions is a transformation of one of the five base functions. Identify a possible equation for the transformed functions.

    <!-- -->

    a.  ![Graph of y=abs(x) translated right 4 units, up 3 units](../../../assets/cemc/advanced-functions-and-pre-calculus/3f5162ee-exercise5a.png)
    b.  ![Graph of y=sqrt(x) reflected about y-axis, translated right 3 units, down 4 units](../../../assets/cemc/advanced-functions-and-pre-calculus/aabe0da7-exercise5b.png)
    c.  ![Graph of y=x^2 reflected about x-axis, stretched by factor of 3, translated left 2 units, down 4 units](../../../assets/cemc/advanced-functions-and-pre-calculus/12e7d378-exercise5c.png)
    d.  ![Graph of y=1/x translated right 3 units, up 3 units](../../../assets/cemc/advanced-functions-and-pre-calculus/a5bd3b5f-exercise5d.png)

6.  Determine a possible set of transformations that can be applied to the graph of $y = x^2$ to obtain the graph of $y = 5 - 2x - 4x^2$.

??? success "Answers"

    1.  &nbsp;

        | Base Function Equation | Transformed Function Equation<br> (in simplest form) |
        | --- | --- |
        | $y = \sqrt{x}$ | $y = -2\sqrt{\frac{1}{3}(x - 9)} - 5$ |
        | $y = \dfrac{1}{x}$ | $y = -\dfrac{6}{x - 9} - 5$ |

    2.  <!-- -->

        a.  ![Piecewise linear function through (-6, 0),(-4,5),(0,-1),(2,1),(4,-1),(6,6)](../../../assets/cemc/advanced-functions-and-pre-calculus/d6af6cf8-answer-solution2a.png)
        b.  ![Piecewise linear function through (10, 4),(8,-6),(4,6),(2,2),(0,6),(-2,-8)](../../../assets/cemc/advanced-functions-and-pre-calculus/ee8981f1-answer-solution2b.png)
        c.  ![Piecewise linear function through (-6, 1.5),(-5,-1),(-3,2),(-2,1),(-1,2),(0,-1.5)](../../../assets/cemc/advanced-functions-and-pre-calculus/1842e668-answer-solution2c.png)

    3.  <!-- -->

        a.  Domain: $\{ x \mid x \in \mathbb{R} \}$\
            Range: $\{ y \mid y \geq -3, y \in \mathbb{R} \}$
        b.  Domain: $\{ x \mid x \geq -2, x \in \mathbb{R} \}$\
            Range: $\{ y \mid y \leq 5, y \in \mathbb{R} \}$
        c.  Domain: $\{ x \mid x \neq 3, x \in \mathbb{R} \}$\
            Range: $\{ y \mid y \neq -6, y \in \mathbb{R} \}$
        d.  Domain: $\{ x \mid x \in \mathbb{R} \}$\
            Range: $\{ y \mid y \lt 1, y \in \mathbb{R} \}$

    4.  <!-- -->

        i.  Vertical reflection about the $x$-axis
        ii. Horizontal reflection about the $y$-axis
        iii. Vertical stretch about the $x$-axis by factor of $\frac{1}{7}$
        iv. Horizontal stretch about the $y$-axis by factor of $\frac{1}{2}$
        v.  Vertical translation down $8$ units
        vi. Horizontal translation right $3$ units

    5.  Answers may vary.

        <!-- -->

        a.  $y = -\left\lvert x - 4 \right\rvert + 3$
        b.  $y = \sqrt{-(x - 3)} - 4$
        c.  $y = -3(x + 2)^2 - 4$
        d.  $y = -\frac{1}{x - 3} + 3$

    6.  <!-- -->

        i.  Vertical reflection about the $x$-axis
        ii. Vertical stretch about the $x$-axis by factor of $4$
        iii. Vertical translation up $\frac{21}{4}$ units
        iv. Horizontal translation left $\frac{1}{4}$ units

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  The graph of $y = -f(x) + 3$ is the graph of $y = f(x)$

            <!-- -->

            -   reflected vertically about the $x$-axis
            -   translated vertically up $3$ units

            ![Piecewise linear function through (-6, 0),(-4,5),(0,-1),(2,1),(4,-1),(6,6)](../../../assets/cemc/advanced-functions-and-pre-calculus/d6af6cf8-answer-solution2a.png)

        b.  The graph of $y = 2f\left( -(x - 4)\right) - 2$ is the graph of $y = f(x)$

            <!-- -->

            -   stretched vertically about the $x$-axis by a factor of $2$
            -   reflected horizontally about the $y$-axis
            -   translated right $4$ units
            -   translated down $2$ units

            ![Piecewise linear function through (10, 4),(8,-6),(4,6),(2,2),(0,6),(-2,-8)](../../../assets/cemc/advanced-functions-and-pre-calculus/ee8981f1-answer-solution2b.png)

        c.  The graph of $y = \frac{1}{2}\left( 2(x + 3)\right)$ is the graph of $y = f(x)$

            <!-- -->

            -   stretched vertically about the $x$-axis by a factor of $\frac{1}{2}$
            -   stretched horizontally about the $y$-axis by a factor of $\frac{1}{2}$
            -   translated left $3$ units

            ![Piecewise linear function through (-6, 1.5),(-5,-1),(-3,2),(-2,1),(-1,2),(0,-1.5)](../../../assets/cemc/advanced-functions-and-pre-calculus/1842e668-answer-solution2c.png)

    3.  There is no solution provided for this question.

    4.  We can express the transformed function as $y = -\frac{1}{7}\left\lvert -2(x - 3) \right\rvert - 8$. From this equation, we see that the transformations applied to take the graph of $y = \left \lvert x \right \rvert$ to $y = -\frac{1}{7} \left\lvert -2x + 6 \right\rvert - 8$ are

        <!-- -->

        i.  a vertical reflection about the $x$-axis
        ii. a horizontal reflection about the $y$-axis
        iii. a vertical stretch about the $x$-axis by factor of $\frac{1}{7}$
        iv. a horizontal stretch about the $y$-axis by factor of $\frac{1}{2}$
        v.  a vertical translation down $8$ units
        vi. a horizontal translation right $3$ units

    5.  There is no solution provided for this question.

    6.  By completing the square, we may write the equation $y = 5 - 2x - 4x^2$ in vertex form as

        $$
        \begin{align*} y &= -4x^2 - 2x + 5 \newline &= -4 \left( x^2 + \frac{1}{2}x \right) + 5 \newline &= -4 \left( x + \frac{1}{4} \right)^2 + \frac{1}{4} + 5 \newline &= -4 \left( x + \frac{1}{4} \right)^2 + \frac{21}{4} \end{align*}
        $$

        From this equation, we see that a possible set of transformations that can be applied to take the graph of $y = x^2$ to the graph of $y = 5 - 2x - 4x^2$ are

        <!-- -->

        i.  a vertical reflection about the $x$-axis
        ii. a vertical stretch about the $x$-axis by factor of $4$
        iii. a vertical translation up $\frac{21}{4}$ units
        iv. a horizontal translation left $\frac{1}{4}$ unit
