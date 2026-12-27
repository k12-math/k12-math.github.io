---
title: "Translations"
source: "https://courseware.cemc.uwaterloo.ca/8/32/assignments/109"
course: "Advanced Functions and Pre-Calculus"
---

# Translations

## Translations Alternate Format

### Lesson Part 1

Today, we will begin our look at transformations.

#### Introduction to Transformations

A transformation changes one or more of the location, shape, size, or orientation of an object in the coordinate plane.

The object could be, for example, a function like $y=x^2$, or a geometric shape, like $\triangle ABD$, shown below.

The initial object is called the pre-image.

![Creation of triangle A'B'C' by the transformation of triangle ABD](../../../assets/cemc/advanced-functions-and-pre-calculus/d4e4c841-translated_0.png)

The object that results after transforming the pre-image is called the image.

When moving from $A$ to $B$ to $D$ in $\triangle ABD$, we would say that there is a clockwise orientation.

Let's create an image by sliding $\triangle ABD$ $2$ units to the left and $1$ unit down.

![Creation of triangle A'B'D' by the transformation of triangle ABD](../../../assets/cemc/advanced-functions-and-pre-calculus/f4dac846-translated_1.png)

A transformation that changes only the location of the object in the plane is called a translation.

The size, shape, and orientation of $\triangle ABD$ would not be changed as a result of sliding the triangle to the left and down.

The point that corresponds to $A$ on the image is $A'$, to $B$ is $B'$, and to $D$ is $D'$.\
We would read “$A'$” as “$A$ prime.”

You'll see a chart that shows the pre-image and the image of each pre-image point, $A$, $B$, and $D$.

| Pre-image |   | Image |
| --- | --- | --- |
| $(x,y)$ | $\rightarrow$ | $(x',y')$ |
| $A\ (0,3)$ | $\rightarrow$ | $A'\ (-2,2)$ |
| $B\ (4,0)$ | $\rightarrow$ | $B'\ (2,-1)$ |
| $D\ (-1,-3)$ | $\rightarrow$ | $D'\ (-3,-4)$ |

We can describe the translation using mapping notation as $(x,y)\rightarrow (x-2,y-1)$.

We are interested in the following:

<!-- -->

-   Compare the graph of a function $y=f(x-h)+k$ to the graph of $y=f(x)$. We want to develop a rule to describe the effect of $h$ and $k$.
-   Sketch the graph of $y=f(x-h)+k$, for specific values of $h$ and $k$, given the sketch of the function $f(x)$, where the equation of $f(x)$ is not given.
-   Write the equation of a function whose graph is a translation of the function $y=f(x)$.

For some function $y=f(x-h)+k$, what is the effect of $h$ and $k$ on $y=f(x)$?

To investigate this use the following worksheet.

When you have finished the investigation, you should be able to describe the effect of $h$ and $k$ on $y=f(x)$ when $h$ is positive or negative, and when $k$ is positive or negative.

### Investigation

See the investigation in the side navigation.

### Lesson Part 2

#### Vertical and Horizontal Translations

You should have discovered the following after doing the investigation.

For $y=f(x)+k$,

<!-- -->

-   when $k\gt0$, the graph of $y=f(x)$ is translated up $k$ units, and
-   when $k\lt 0$, the graph of $y=f(x)$ is translated down $\lvert k\rvert$ units.

On the graph shown, $y=f(x)$ is translated $2$ units up to obtain $y=f(x)+2$, and $4$ units down to obtain $y=f(x)-4$.

![Behaviour of y equals f of x plus k for k greater than 0 and k less than 0.](../../../assets/cemc/advanced-functions-and-pre-calculus/07701490-vh_translation_3a.png)

For $y=f(x-h)$,

<!-- -->

-   when $h\gt0$, the graph of $y=f(x)$ is translated right $h$ units, and
-   when $h\lt0$, the graph of $y=f(x)$ is translated left $\lvert h \rvert$ units.

On the graph shown, $y=\lvert x\rvert$ is translated $4$ units right to obtain $y=\lvert x-4\rvert$, and $3$ units left to obtain $y=\lvert x+3\rvert$.

![Behaviour of y equals f of open bracket x minus h close bracket for h greater than 0 and h less than 0.](../../../assets/cemc/advanced-functions-and-pre-calculus/2bd126e1-vh_translation_3b.png)

##### How are $y=f(x-h)+k$ and $y=f(x)$ related?

Translations are transformations which change the location of a function but do not change the size, shape, or orientation of the graph.

To get from $y=f(x)$ to $y=f(x-h)+k$, translate $y=f(x)$ horizontally $h$ units and vertically $k$ units.

<!-- -->

-   If $h\lt 0$, translate left.
-   If $h\gt 0$, translate right.
-   If $k\lt 0$, translate down.
-   If $k\gt 0$, translate up.

Using mapping notation, a horizontal translation of $h$ units and a vertical translation of $k$ units would be written

$$
(x,y)\rightarrow (x+h,y+k)
$$

To sketch the graph of $y=f(x-h)+k$, translate key points on the base graph $y=f(x)$.

#### Check Your Understanding A and B

These questions are not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

### Lesson Part 3

#### Examples

##### Example 1

The graph of $g(x)$ has been obtained by translating $f(x)$. Determine the equation of $g(x)$ in terms of $f(x)$.

![Graph of f(x) and g(x).](../../../assets/cemc/advanced-functions-and-pre-calculus/ea3445f6-figuretranslation.png)

??? success "Solution"

    Match the points on $f(x)$ to their images on $g(x)$.

    Look for the mapping that is applied to each pre-image point to obtain each corresponding image point.

    $$
    \begin{align*} A\ (-6,3) &\rightarrow A'\ (-3,-3) \\ B\ (-5,1) &\rightarrow B'\ (-2,-5) \\ C\ (-3,5) &\rightarrow C'\ (0,-1) \\ D\ (2,5) &\rightarrow D'\ (5,-1) \\ \end{align*}
    $$

    Therefore, $(x,y)\rightarrow(x+3,y-6)$.

    It follows that $h=3$ and $k=-6$.

    Substituting into $g(x)=f(x-h)+k$, we obtain $g(x)=f(x-3)-6$.

##### Check Your Understanding C

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

##### Example 2

Given the function $f(x)$ shown on the grid, sketch $y=f(x+2)-3$.

![Graph of f of x.](../../../assets/cemc/advanced-functions-and-pre-calculus/83bf168c-stage1.png)

??? success "Solution"

    Comparing $y=f(x+2)-3$ to $y=f(x-h)+k$, we see that $h=-2$ and $k=-3$.

    Therefore, the translation maps each point on $y=f(x)$ left $2$ units and down $3$ units.

    In mapping notation, the translation is written

    $$
    (x,y)\rightarrow (x-2,y-3)
    $$

    It would appear from the graph that there is a horizontal asymptote at $y=5$.

    ![Graph of y equals f of x with a horizontal asymptote at y equals 5.](../../../assets/cemc/advanced-functions-and-pre-calculus/2fcb5857-stage2.png)

    It would also appear that the graph of $f(x)$ passes through the points $A\ (3,4)$, $B\ (4,3)$, and $C\ (5,1)$.

    ![Graph of f of x with the points A, B, and C highlighted on the function.](../../../assets/cemc/advanced-functions-and-pre-calculus/9e244818-stage3.png)

    Applying the transformation to the $3$ known points on the pre-image, we see that $A\ (3,4)\rightarrow A'\ (1,1),\ B\ (4,3)\rightarrow B'\ (2,0),$ and $C\ (5,1)\rightarrow C'\ (3,-2)$.

    ![The points A, B, and C shifted 2 units left and 3 units down.](../../../assets/cemc/advanced-functions-and-pre-calculus/1dd745cc-stage4.png)

    The horizontal asymptote $y=5$ is not affected by the horizontal translation to the left, but moves down $3$ units so that $y=2$ is a horizontal asymptote of the image.

    ![The horizontal aymptote is shifted 3 units down to become y equals 2.](../../../assets/cemc/advanced-functions-and-pre-calculus/f74432cf-stage5.png)

    The final graph is shown.

    ![The graph of y equals f of open bracket x plus 2 close bracket minus 3.](../../../assets/cemc/advanced-functions-and-pre-calculus/5e9ef881-stage6.png)

##### Example 3 — Part A

Determine the equation of the following function. State the domain and range of the image. Sketch the image.

The function $f(x)=\sqrt{x}$ is translated horizontally $5$ units to the left.

![Graphs of f of x equals the square root of x and its image when translated five units to the left.](../../../assets/cemc/advanced-functions-and-pre-calculus/ed0ec33b-sqrtexample1.png)

??? success "Solution"

    Since the translation only moves the function $5$ units to the left, $h=-5$ and $k=0$ in our general function, $y=f(x-h)+k$.

    Since $f(x)=\sqrt{x}$, $y=\sqrt{x-h}+k$.

    Substituting for $h$ and $k$, the equation of the image is $y=\sqrt{x+5}$.

    The domain of $f(x)=\sqrt{x}$ is $\{x\mid x\ge 0,x\in \mathbb{R}\}$.

    Translating the function $5$ units to the left shifts the domain $5$ units to the left.

    It follows that the domain of $y=\sqrt{x+5}$ is $\{x\mid x\ge -5,x\in \mathbb{R}\}$.

    The range of $f(x)=\sqrt{x}$ is $\{y\mid y\ge 0,y\in \mathbb{R}\}$.

    Since the function is not translated vertically, the range is unchanged.

    That is, the range of $y=\sqrt{x+5}$ is $\{y\mid y\ge 0,y\in \mathbb{R}\}$.

    By knowing how to efficiently sketch $f(x)=\sqrt{x}$, the image $y=\sqrt{x+5}$ is easily sketched.

    ![Graphs of f of x equals the square root of x and its image when translated five units to the left.](../../../assets/cemc/advanced-functions-and-pre-calculus/e9d8ab52-sqrtexample2.png)

    One benefit of having the sketch is that we could use it to obtain the domain and range or to confirm the accuracy of our domain and range.

##### Example 3 — Part B

Determine the equation of the following function. State the domain and range of the image. Sketch the image.

The mapping $(x,y)\rightarrow (x+3,y+5)$ is applied to $f(x)=\dfrac{1}{x}$.

??? success "Solution"

    Each point on $f(x)=\dfrac{1}{x}$ is translated $3$ units to the right and $5$ units up.

    It follows that $h=3$ and $k=5$ in $y=f(x-h)+k$.

    Since $f(x)=\dfrac{1}{x}$, $y=\dfrac{1}{x-h}+k$.

    Substituting for $h$ and $k$, the equation of the image is $y=\dfrac{1}{x-3}+5$.

    The vertical asymptote of the base function, $f(x)=\dfrac{1}{x}$, is $x=0$.

    The translation moves it $3$ units to the right.

    Therefore, the vertical asymptote of the image is $x=3$.

    The horizontal asymptote of the base function, $f(x)=\dfrac{1}{x}$, is $y=0$.

    The translation moves it $5$ units up.

    Therefore, the horizontal asymptote of the image is $y=5$.

    The domain of $f(x)=\dfrac{1}{x}$ is $\{x\mid x\not = 0,x\in \mathbb{R}\}$.

    Translating the function $3$ units to the right moves the restriction on $x$, in the domain, $3$ units to the right.

    It follows that the domain is $\{x\mid x\not = 3,x\in \mathbb{R}\}$.

    The range of $f(x)=\dfrac{1}{x}$ is $\{y\mid y\not = 0,y\in \mathbb{R}\}$.

    Translating the function $5$ units up moves the restriction on $y$, in the range, $5$ units up.

    It follows that the range is $\{y\mid y\not = 5,y\in \mathbb{R}\}$.

    By knowing how to efficiently sketch $f(x)=\dfrac{1}{x}$, the image $y=\dfrac{1}{x-3}+5$ is easily sketched.

    ![Graphs of f of x equals 1 over x and its image when translated 3 units to the right and 5 units up.](../../../assets/cemc/advanced-functions-and-pre-calculus/146b4137-reciprocalfunction_1.png)

### Lesson Part 4

#### Examples

Let's take our example to a higher level. Let's see if we can solve a slightly more difficult problem.

##### Example 4

Determine the translation which maps $y=x^2+8x+11$ onto $y=x^2+3$.

??? success "Solution"

    Based on your prior knowledge of quadratic functions, both functions are congruent to $y=x^2$.

    ![The graphs of y equals x squared plus 3, and its image, y equals x squared plus 8x plus 11.](../../../assets/cemc/advanced-functions-and-pre-calculus/197be3e4-parabolas1.png)

    Their locations are different.

    If we could find the vertex of each parabola, then we could determine the translation which maps the pre-image vertex onto the image vertex.

    This would, in fact, be the translation we are looking for.

    The image $y=x^2+3$ has vertex $V'\ (0,3)$.

    ![The graph of the function y equals x squared plus 3, with its vertex, the point (0, 3) marked.](../../../assets/cemc/advanced-functions-and-pre-calculus/27509ba6-parabolas2.png)

    To find the vertex of the pre-image, we need to write it in vertex form. We will do so by completing the square.

    Complete the square on $y=x^2+8x+11$ to rewrite the pre-image equation in vertex form.

    $$
    \begin{align*} y &= x^2+8x+11 \\ &= x^2+8x+4^2-4^2+11 \\ &= (x+4)^2-16+11 \\ &= (x+4)^2-5 \\ \end{align*}
    $$

    The pre-image has vertex $V\ (-4,-5)$.

    ![The graph of the function y equals x squared plus 8x plus 11, with its vertex, the point (-4, -5) marked.](../../../assets/cemc/advanced-functions-and-pre-calculus/553b74d7-parabolas3.png)

    To move $V\ (-4,-5)$ to $V'\ (0,3)$, move right $4$ units and up $8$ units.

    In mapping notation, the general translation is

    $$
    (x,y)\rightarrow (x+4, y+8)
    $$

    In function notation, if $f(x)=x^2+8x+11$ and $g(x)=x^2+3$, then $g(x)=f(x-4)+8$.

#### Summary

<!-- -->

-   We have described translations in general.
-   We have developed a general rule for translations.
-   We have determined translations used to map pre-images onto images.
-   We have sketched functions which were translations of other functions.

In future modules, we will examine reflections, stretches, and combinations of transformations.

#### Check Your Understanding D

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Exercises

1.  Point $A~(0, 3)$ lies on the graph of $y = f(x)$. State the image of the point $A$ on the transformed graph $y = f(x - 6) + 10$.

2.  ![y=-2 from x = -5 to -2; y=0.5x - 1 from x=-2 to 4; y=1 from 4 to 6](../../../assets/cemc/advanced-functions-and-pre-calculus/21cb414d-exercise2.png)

    The graph of $y = g(x)$ is shown to the right.

    Sketch the graph of $y = g(x + 3) - 2$.

3.  Given the function defined by $h(x) = x^2 - 6x + 9$,

    <!-- -->

    a.  Sketch the graph of $y = h(x)$.

    b.  Sketch the image of $y = h(x)$ after undergoing the transformation defined by the mapping

        $$
        (x, y) \rightarrow ( x - 4, y - 2)
        $$

    c.  State the equation of the image of $y = h(x)$ after the transformation in part b.

    d.  State the range of the transformed function.

4.  Sketch the graph of each of the following functions. On your sketch, identify any intercepts and/or asymptotes.

    <!-- -->

    a.  $y = \left \lvert x + 1 \right \rvert + 3$
    b.  $y = \sqrt{x - 2} - 4$
    c.  $y = \frac{1}{x + 6} + 4$
    d.  $y = 2^{x - 2} - 1$

5.  For some function $y = f(x)$, the domain is $\{ x \mid x \leq 3, x \in \mathbb{R} \}$, and the range is $\{ y \mid -5 \leq y \leq 5, y \in \mathbb{R} \}$. If $g(x) = f(x + 10) - 2$, state the domain and range of $g(x)$.

6.  Given $g(x) = x^2 - 6x + 18$ and $f(x) = x^2 + 4x + 12$, determine the transformation that would take the graph of $y = g(x)$ to the graph of $y = f(x)$. Algebraically verify your transformation by applying it to $g(x)$.

??? success "Answers"

    1.  $(6, 13)$

    2.  ![y=-4 from -8 to -5; y=0.5x - 1.5 from -5 to 1, y=-1 from 1 to 3](../../../assets/cemc/advanced-functions-and-pre-calculus/0ab61965-answer-solution2.png)

    3.  <!-- -->

        a.  ![Parabola with vertex at (3, 0)](../../../assets/cemc/advanced-functions-and-pre-calculus/a16addeb-answer3a.png)
        b.  The transformed function is shown in blue.\
            ![Parabola with vertex at (-1, -2)](../../../assets/cemc/advanced-functions-and-pre-calculus/716d5df1-answer3b.png)
        c.  $y = x^2 + 2x - 1$
        d.  $\{y \mid y \geq -2, y \in \mathbb{R} \}$

    4.  <!-- -->

        a.  ![Graph of x translated 1 units left, 3 units up](../../../assets/cemc/advanced-functions-and-pre-calculus/0f30ada0-answer-solution4a.png)
        b.  ![Graph of sqrt(x) translated 2 units right, 4 units down](../../../assets/cemc/advanced-functions-and-pre-calculus/19fa92df-answer-solution4b.png)
        c.  ![Graph of 1/x translated 6 units left, 4 units up](../../../assets/cemc/advanced-functions-and-pre-calculus/2dd7087f-answer-solution4c.png)
        d.  ![Graph of 2^x translated 2 units right, 1 unit down](../../../assets/cemc/advanced-functions-and-pre-calculus/9b58dfcd-answer-solution4d.png)

    5.  Domain: $\{ x \mid x \leq -7, x \in \mathbb{R} \}$\
        Range: $\{y \mid -7 \leq y \leq 3, y \in \mathbb{R} \}$

    6.  $f(x) = g(x + 5) - 1$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  The graph of the function $g(x + 3) - 2$ will be the graph of $y = g(x)$ translated left $3$ units and down $2$ units. This gives the sketch\
        ![y=-4 from -8 to -5; y=0.5x - 1.5 from -5 to 1, y=-1 from 1 to 3](../../../assets/cemc/advanced-functions-and-pre-calculus/0ab61965-answer-solution2.png)

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  Let $f(x) = \left \lvert x \right \rvert$. Then $y = f(x + 1) + 3 = \left \lvert x + 1 \right \rvert + 3$, which corresponds to a translation $1$ unit left, and $3$ units up.

            There are no asymptotes for $f(x)$ or $f(x + 1) + 3$.

            The $y$-intercept occurs when $x = 0$, so it has a value of

            $$
            \begin{align*} y &= \left \lvert 0 + 1 \right \rvert + 3 \newline y &= 4 \end{align*}
            $$

            The $x$-intercept(s) occur(s) when $y = 0$, which is not in the range of $y = \left \lvert x + 1 \right \rvert + 3$, so there is no $x$-intercept.

            This leads to the following sketch:

            ![Graph of abs(x) translated 1 units left, 3 units up](../../../assets/cemc/advanced-functions-and-pre-calculus/0f30ada0-answer-solution4a.png)

        b.  Let $g(x) = \sqrt{x}$. Then $y = g(x - 2) - 4 = \sqrt{x - 2} - 4$, which corresponds to a translation $2$ units right, and $4$ units down.

            There are no asymptotes for $g(x)$ or $g(x - 2) - 4$.

            The $y$-intercept occurs when $x = 0$, which is not in the domain of $\sqrt{x - 2} - 4$, so there is no $y$-intercept.

            The $x$-intercept(s) occur(s) when $y = 0$, at

            $$
            \begin{align*} 0 &= \sqrt{x - 2} - 4 \newline 4 &= \sqrt{x - 2} \newline 16 &= x - 2 \newline x &= 18 \end{align*}
            $$

            This leads to the following sketch:

            ![Graph of sqrt(x) translated 2 units right, 4 units down](../../../assets/cemc/advanced-functions-and-pre-calculus/19fa92df-answer-solution4b.png)

        c.  Let $h(x) = \dfrac{1}{x}$. Then $y = h(x + 6) + 4 = \dfrac{1}{x + 6} + 4$, which corresponds to a translation $6$ units left, and $4$ units up.

            Since $\dfrac{1}{x}$ has a vertical asymptote at $x = 0$, $\dfrac{1}{x + 6} + 4$ has a vertical asymptote at $x = -6$ after the translation.\
            Since $\dfrac{1}{x}$ has a horizontal asymptote at $y = 0$, $\dfrac{1}{x + 6} + 4$ has a horizontal asymptote at $y = 4$ after the translation.

            The $y$-intercept occurs when $x = 0$, so it has a value of

            $$
            \begin{align*} y &= \frac{1}{6} + 4 \newline y &= \frac{25}{6} \end{align*}
            $$

            The $x$-intercept(s) occur(s) when $y = 0$, at

            $$
            \begin{align*} 0 &= \frac{1}{x + 6} + 4 \newline -4 &= \frac{1}{x + 6} \newline x &= -\frac{1}{4} - 6 \newline x &= -\frac{25}{4} \end{align*}
            $$

            This leads to the following sketch:

            ![Graph of 1/x translated 6 units left, 4 units up](../../../assets/cemc/advanced-functions-and-pre-calculus/2dd7087f-answer-solution4c.png)

        d.  Let $k(x) = 2^x$. Then $y = k(x - 2) - 1$, which corresponds to a translation $2$ units right, and $1$ unit down.

            $2^x$ has no vertical asymptote, so $y = k(x - 2) - 1 = 2^{x - 2} - 1$ has no vertical asymptote.\
            $2^x$ has a horizontal asymptote at $y = 0$, so $y = k(x - 2) - 1 = 2^{x - 2} - 1$ has a vertical asymptote at $y = -1$ after the translation.

            The $y$-intercept occurs when $x = 0$, so it has a value of

            $$
            \begin{align*} y &= 2^{0 - 2} - 1 \newline y &= \frac{1}{4} - 1 \newline y &= -\frac{3}{4} \end{align*}
            $$

            The $x$-intercept(s) occur(s) when $y = 0$, at

            $$
            \begin{align*} 0 &= 2^{x - 2} - 1 \newline 1 &= 2^{x - 2} \newline \therefore x - 2 &= 0 \newline x &= 2 \end{align*}
            $$

            This leads to the following sketch:

            ![Graph of 2^x translated 2 units right, 1 unit down](../../../assets/cemc/advanced-functions-and-pre-calculus/9b58dfcd-answer-solution4d.png)

    5.  There is no solution provided for this question.

    6.  Rewrite $g(x)$ in vertex form as

        $$
        \begin{align*} g(x) &= x^2 - 6x + 18 \newline &= (x - 3)^2 + 9 \end{align*}
        $$

        which corresponds to a vertex of $(3, 9)$. Similarly,

        $$
        \begin{align*} f(x) &= x^2 + 4x + 12 \newline &= (x + 2)^2 + 8 \end{align*}
        $$

        has a vertex of $(-2, 8)$.

        We want to translate the point $(3, 9)$ on $g(x)$ left $5$ units and down $1$ unit to become the point $(-2, 8)$ on $f(x)$; thus a translation of $5$ units left and $1$ unit down will take $g(x)$ to $f(x)$. Algebraically, $f(x) = g(x + 5) - 1$.

        Verifying,

        $$
        \begin{align*} g(x + 5) - 1 &= (x + 5)^2 - 6(x + 5) + 18 - 1 \newline &= x^2 + 10x + 25 - 6x - 30 + 17 \newline &= x^2 + 4x + 12 \newline &= f(x) \end{align*}
        $$
