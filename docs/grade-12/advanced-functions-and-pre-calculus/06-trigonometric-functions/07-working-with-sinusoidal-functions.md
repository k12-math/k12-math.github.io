---
title: "Working with Sinusoidal Functions"
source: "https://courseware.cemc.uwaterloo.ca/8/36/assignments/287"
course: "Advanced Functions and Pre-Calculus"
---

# Working with Sinusoidal Functions

## Lesson Part 1

### Recall

In an earlier module, we looked at the transformational form of two parent sinusoidal functions $y = \sin(x)$ and $y = \cos(x)$.

**The Sine Function**

$y = {\color{BrickRed}a}\sin\left[{\color{NavyBlue}b}(x - {\color{Mulberry}h})\right] + {\color{Violet}k}$

**The Cosine Function**

$y = {\color{BrickRed}a}\cos\left[{\color{NavyBlue}b}(x - {\color{Mulberry}h})\right] + {\color{Violet}k}$

We graphed sinusoidal functions using a variety of techniques.

We discussed the features of the functions and how to determine them from the equation. The roles of ${\color{BrickRed}a}$, ${\color{NavyBlue}b}$, $\color{Mulberry}h$, and ${\color{Violet}k}$ are listed below:

<!-- -->

-   The amplitude is $\lvert {\color{BrickRed}a} \rvert$ and can be determined by the formula $\dfrac{\text{maximum } - \text{ minimum}}{2}$.\
    If ${\color{BrickRed}a} \lt 0$, the parent function is reflected about the $x$-axis.
-   The period is $\dfrac{2\pi}{\color{NavyBlue}\lvert b \rvert}$ radians or $\dfrac{360^{\circ}}{\color{NavyBlue}\lvert b \rvert}$.\
    If ${\color{NavyBlue}b} \lt 0$, the parent function is reflected about the $y$-axis.
-   The phase shift is $\color{Mulberry}h$.
-   The vertical displacement is ${\color{Violet}k}$ and can be calculated using $\dfrac{\text{maximum } + \text{ minimum}}{2}$.\
    $k$ is the average of the maximum and minimum values of the function.\
    The equation of the central horizontal axis is $y = {\color{Violet}k}$.
-   The maximum value is ${\color{Violet}k} + {\color{BrickRed}\lvert a \rvert}$ and the minimum value is ${\color{Violet}k} - {\color{BrickRed}\lvert a \rvert}$.

### Examples

In the first part of this module, we will be determining an equation from either some given information or from a graph.

#### Example 1

Determine an equation for a sine function that has been reflected about the $x$-axis, has a maximum value $12$, a minimum value $2$, a period $4\pi$, and a phase shift $-\dfrac{\pi}{3}$.

??? success "Solution"

    A quick sketch of one period is shown in the figure. Since the period is $4\pi$, the horizontal distance between the key points is $\pi$ radians. The horizontal axis is $y=k$, where $k$ is to be determined.

    ![sketch of sine function after applying transformations](../../../assets/cemc/advanced-functions-and-pre-calculus/28e11893-example1sketch.png)

    The equation is of the form

    $$
    y = a\sin\left[b(x-h)\right] + k
    $$

    Since there is a reflection about the $x$-axis, $a \lt 0$.

    To determine the amplitude, we subtract the minimum value, $2$, from the maximum value, $12$, and divide the result by $2$. So, the amplitude is $\dfrac{12-2}{2} = \dfrac{10}{2} = 5$. Combining the fact that $a\lt 0$ and the amplitude is $5$, it follows that $a = -5$.

    We know that $k$ is the average of the maximum and minimum values so $k = \dfrac{12+2}{2} = \dfrac{14}{2} = 7$. (It follows that the equation of the central horizontal axis is $y = 7$.)

    Since the phase shift is given, we know that $h = -\dfrac{\pi}{3}$.

    We know that the period of a sinusoidal function $= \dfrac{2\pi}{\lvert b \rvert}$. Rearranging, we get $\lvert b \rvert = \dfrac{2\pi}{\text{period}} = \dfrac{2\pi}{4\pi} = \dfrac{1}{2}$.

    Since there is no reflection about the $y$-axis, $b \gt 0$ and it follows that $b = \dfrac{1}{2}$. Combining the information, we have $a = -5, b = \dfrac{1}{2}, h = -\dfrac{\pi}{3}$ and $k = 7$. A possible equation is $y = -5\sin\left[\dfrac{1}{2}\left(x + \dfrac{\pi}{3}\right)\right]+7$.

    Notice that it's a possible equation. There are other equations, and we'll look at that as we move through this module.

### Check Your Understanding A

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 2

### Examples

#### Example 2

A sinusoidal function is defined for $x \geq 0$. The first minimum occurs as $\left(\dfrac{\pi}{6} , -3\right)$ and the first maximum occurs at $\left(\dfrac{\pi}{2} , 5\right)$. Determine a possible equation for this function.

??? success "Solution"

    We start with a sketch. In this case, the sketch is simply the two points, $\left(\dfrac{\pi}{6} , -3\right)$ and $\left(\dfrac{\pi}{2} , 5\right)$, which is not very helpful, it would seem.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/f4c53ef4-e2_1.png)

    However, since we know that we're dealing with a sinusoidal function, if we draw a sinusoidal curve through the adjacent minimum and maximum points, we may be able to acquire more information.

    The maximum value is $5$ and the minimum value is $-3$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/71de334e-e2_3.png)

    $k$ is the average of the maximum and minimum values. So, $k = 1$ and the vertical displacement is $1$. The central horizontal axis is $y=1$.

    The amplitude is $\dfrac{5 - (-3)}{2} = 4$ so $\lvert a \rvert = 4$.

    The period can be found by determining the horizontal distance from one minimum point to the next minimum point.

    The horizontal distance from one minimum point to the next maximum point is half of a period.

    So half of a period is $\dfrac{\pi}{2} - \dfrac{\pi}{6} = \dfrac{\pi}{3}$. It follows that the full period length is $2 \times \dfrac{\pi}{3} = \dfrac{2\pi}{3}$ radians.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/136a5549-e2_4.png)

    At this point, we can calculate $\lvert b \rvert$.

    Recall that period $= \dfrac{2\pi}{\lvert b \rvert}$. After rearranging, $\lvert b \rvert = \dfrac{2\pi}{\text{period}} = \dfrac{2\pi}{\dfrac{2\pi}{3}} = 3$.

    We still must decide which sinusoidal function to model with.

    From our work, we know that $\lvert a \rvert = 4, \lvert b \rvert = 3,$ the period is $\dfrac{2\pi}{3},$ and $k = 1$.

    Using our knowledge of the behaviour of a sinusoidal function and the fact that one-quarter of a period is $\dfrac{2\pi}{3} \div 4 = \dfrac{\pi}{6}$, we can determine the coordinates of more points on the graph.

    Several more points have been added to the graph. We now have the points $\left(0,1\right)$, $\left(\dfrac{\pi}{6},-3\right)$, $\left(\dfrac{\pi}{3},1\right)$, $\left(\dfrac{\pi}{2},5\right)$, $\left(\dfrac{2\pi}{3},1\right)$, $\left(\dfrac{5\pi}{6},-3\right)$, $\left(\pi,-1\right)$, and $\left(\dfrac{7\pi}{6},5\right)$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/e9f8c343-e2_5.png)

    If we model this information with a cosine function, we could use the point $\left(\dfrac{\pi}{2} , 5\right)$ as the first point in a five-point sketch. The other four points will be $\left(\dfrac{2\pi}{3},1\right)$, $\left(\dfrac{5\pi}{6},-3\right)$, $\left(\pi,-1\right)$, and $\left(\dfrac{7\pi}{6},5\right)$.

    We would use a phase shift of $h = \dfrac{\pi}{2}, a = 4, b = 3,$ and $k = 1$ resulting in the equation $y = 4\cos\left[3\left(x - \dfrac{\pi}{2}\right)\right] + 1$. But this is one possibility. We could model differently.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/e27ace85-e2_6.png)

    If we model with a cosine function which has been reflected in the $x$-axis, we could use the point $\left(\dfrac{\pi}{6} , -3\right)$ as the first point in a five-point sketch. The other four points will be $\left(\dfrac{\pi}{3},1\right)$, $\left(\dfrac{\pi}{2},5\right)$, $\left(\dfrac{2\pi}{3},1\right)$, and $\left(\dfrac{5\pi}{6},-3\right)$.

    We would use a phase shift of $h = \dfrac{\pi}{6} , a = -4, b = 3,$ and $k=1$, resulting in the equation $y = -4\cos\left[3\left(x - \dfrac{\pi}{6}\right)\right] + 1$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/e3581d2f-e2_7.png)

    If we model with the sine function, we could use the point $\left(\dfrac{\pi}{3} , 1\right)$ as the first point in a five-point sketch. The other four points will be $\left(\dfrac{\pi}{2},5\right)$, $\left(\dfrac{2\pi}{3},1\right)$, $\left(\dfrac{5\pi}{6},-3\right)$, and $\left(\pi,-1\right)$.

    We would use a phase shift of $h = \dfrac{\pi}{3}, a = 4, b = 3$ and $k = 1$, resulting in the equation $y = 4\sin\left[3\left(x - \dfrac{\pi}{3}\right)\right] + 1$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/0aaefb7e-e2_8.png)

    If we model with the sine function which has been reflected in the $x$-axis, we could also use the point $(0,1)$ as the first point in a five-point sketch. The other four points will be $\left(\dfrac{\pi}{6},-3\right)$, $\left(\dfrac{\pi}{3},1\right)$, $\left(\dfrac{\pi}{2},5\right)$, and $\left(\dfrac{2\pi}{3},1\right)$.

    We would use a phase shift of $h = 0, a = -4, b = 3,$ and $k = 1$, resulting in the equation $y = -4\sin(3x)+1$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/5aa98bbe-e2_9.png)

    As you can see, there's a variety of choices for how we model this function. In this case, the last one is probably the simplest.

### Check Your Understanding B

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 3

### Examples

#### Example 3

A sinusoidal function is shown on the following graph. Determine a possible equation for this graph.

??? success "Solution"

    First, we will determine the maximum and minimum values.

    One way to do this is to draw horizontal lines tangent to the curve through maximum and minimum points.

    As a result of this, we get several pieces of information.

    The maximum is $-1$, the minimum is $-9$, and the amplitude is $4$. It follows that $\lvert a \rvert = 4$.

    The central horizontal axis is $y = -5$. Remember that $k$ is the average of the maximum and minimum values. From this, we get that the vertical displacement is $k = -5$ or down $5$ units.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/dfcf1a36-e3_2.png)

    Two consecutive maximum points are $\left(\dfrac{\pi}{4},-1\right)$ and $\left(\dfrac{13\pi}{4},-1\right)$. By using the difference between the $x$-coordinates of these two consecutive maximum points, we determine that the period is $\dfrac{13\pi}{4} - \dfrac{\pi}{4} = 3\pi$.

    It follows that $\lvert b \rvert = \dfrac{2\pi}{3\pi} = \dfrac{2}{3}$.

    We can plot key points on the graph: maximum points, minimum points, and points on the central horizontal axis: $\left(-\dfrac{\pi}{2},-5\right)$, $\left(\dfrac{\pi}{4},-1\right)$, $\left(\pi,-5\right)$, $\left(\dfrac{7\pi}{4},-9\right)$, $\left(\dfrac{5\pi}{2},-5\right)$, and $\left(\dfrac{13\pi}{4},-1\right)$.

    We can read the phase shift from the graph and select an appropriate sinusoidal function.

    <!-- -->

    -   For a phase shift $h = -\dfrac{\pi}{2}, a = 4, b = \dfrac{2}{3}, k = -5,$ and $y = 4\sin\left[\dfrac{2}{3}\left(x + \dfrac{\pi}{2}\right)\right] - 5$.
    -   For a phase shift $h = \dfrac{\pi}{4}, a = 4, b = \dfrac{2}{3}, k = -5,$ and $y = 4\cos\left[\dfrac{2}{3}\left(x - \dfrac{\pi}{4}\right)\right] - 5$.
    -   For a phase shift $h = \pi, a = -4, b = \dfrac{2}{3}, k = -5,$ and $y = -4\cos\left[\dfrac{2}{3}\left(x - \pi \right)\right] - 5$.
    -   For a phase shift $h = \dfrac{7\pi}{4}, a = -4, b = \dfrac{2}{3}, k = -5,$ and $y = -4\cos\left[\dfrac{2}{3}\left(x - \dfrac{7\pi}{4}\right)\right] - 5$.

    There are also other equations that we can obtain by choosing different phase shifts.

#### Check Your Understanding C

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

#### Example 4

In the previous example, we developed several equations which could be used to model the given information.

Once we have an equation, we are generally interested in obtaining more information, either from the graph or from the equation.

Using the graph of $y=4\sin\left[\dfrac{2}{3}\left(x+\dfrac{\pi}{2}\right)\right]-5$ shown in the figure, determine all possible values of $x$ such that the value of the sinusoidal function is a maximum. Give it a try.

![On the graph, maximums occur at the point pi over 4, 1 and the point 13 pi over 4, negative 1.](../../../assets/cemc/advanced-functions-and-pre-calculus/de770d50-ex4.png)

??? success "Solution"

    From the graph, we can see that a maximum of $-1$ occurs when $x = \dfrac{\pi}{4}$.

    From our earlier work, we know that the period is $3\pi$.

    Therefore, the maximum value $-1$ occurs when

    $$
    x = \dfrac{\pi}{4} + 3\pi n , n \in \mathbb{Z}
    $$

#### Example 5

Using the equation $y = 4\sin\left[\dfrac{2}{3}\left(x + \dfrac{\pi}{2}\right)\right] - 5$, determine all possible values of $x$ such that the value of the sinusoidal function is a maximum.

??? success "Solution"

    From the equation, we see that $a = 4$, $b = \dfrac{2}{3}$, $h = -\dfrac{\pi}{2}$, and $k = -5$. Using $a = 4$ and $k=-5$, the maximum value is $-5 + 4= -1$, as we saw from the graph. The period is $\dfrac{2\pi}{\lvert b \rvert} = \dfrac{2\pi}{\dfrac{2}{3}} = 3\pi$.

    The angle $\dfrac{2}{3}\left(x + \dfrac{\pi}{2}\right)$ looks a bit complex so we can simplify if we let $A = \dfrac{2}{3}\left(x + \dfrac{\pi}{2}\right)$.

    We know from our experience that for $y = \sin(A)$, a maximum occurs when $A = \dfrac{\pi}{2}$.

    $$
    \dfrac{2}{3}\left(x + \dfrac{\pi}{2}\right) = \dfrac{\pi}{2}
    $$

    Multiplying both sides of the equation by $\dfrac{3}{2}$ and simplifying, we get

    $$
    \begin{align*} x + \dfrac{\pi}{2} &= \dfrac{3\pi}{4} \\ x &= \dfrac{3\pi}{4} - \dfrac{\pi}{2} \\ x &= \dfrac{\pi}{4} \end{align*}
    $$

    Since we know that the period is $3\pi$ radians and that a maximum occurs when $x= \dfrac{\pi}{4}$, the maximum value $-1$ occurs when $x = \dfrac{\pi}{4} + 3 \pi n, n \in \mathbb{Z}$. So, we get the same result that we saw before.

    This same approach will also work to determine when the minimum values or middle values occur. The middle values are the values that occur on the central horizontal axis.

    But what if we want other values? We can approximate from the graph or solve the sinusoidal equation for the required values.

## Lesson Part 4

### Examples

Let's look at a slightly different example.

#### Example 6

Determine the values of $x, 0 \leq x \leq 3\pi$ so that $y = 4\sin\left[\dfrac{2}{3}\left(x + \dfrac{\pi}{2}\right)\right]-5$ equals $-3$.

??? success "Solution"

    The angle $\dfrac{2}{3}\left(x + \dfrac{\pi}{2}\right)$ looks a bit complex so we can simplify if we let $A = \dfrac{2}{3}\left(x + \dfrac{\pi}{2}\right)$.

    We will solve an equation which is much more straightforward.

    $$
    \begin{align*} 4\sin(A) - 5 &=-3 \\ 4\sin(A) &= 2 \\ \sin(A) &=\dfrac{1}{2} \end{align*}
    $$

    We know, from our work with special triangles, that the reference angle is $\dfrac{\pi}{6}$ and $\sin\left(A\right) \gt 0$ in quadrants $1$ and $2$. It follows that $A = \dfrac{\pi}{6}$ in quadrant $1$ and $A = \pi - \dfrac{\pi}{6} = \dfrac{5\pi}{6}$ in quadrant $2$.

    Since $A = \dfrac{2}{3}\left(x + \dfrac{\pi}{2}\right)$, we know that

    $$
    \begin{align*} \dfrac{2}{3}\left(x + \dfrac{\pi}{2}\right) &=\dfrac{\pi}{6} \\ x + \dfrac{\pi}{2} &= \dfrac{\pi}{6} \times \dfrac{3}{2} \\ x+\dfrac{\pi}{2} &= \dfrac{\pi}{4} \\ x &= \dfrac{\pi}{4} - \dfrac{\pi}{2} \\ x &= -\dfrac{\pi}{4} \end{align*}
    $$

    $$
    \begin{align*} \dfrac{2}{3}\left(x + \dfrac{\pi}{2}\right) &=\dfrac{5\pi}{6} \\ x + \dfrac{\pi}{2} &=\dfrac{5\pi}{6} \times \dfrac{3}{2} \\ x + \dfrac{\pi}{2} &=\dfrac{5\pi}{4} \\ x &= \dfrac{5\pi}{4} - \dfrac{\pi}{2} \\ x &= \dfrac{3\pi}{4} \end{align*}
    $$

    We want $0 \leq x \leq 3\pi$ and, from earlier work, we know that the period of $y = 4\sin\left[\dfrac{2}{3}\left(x + \dfrac{\pi}{2}\right)\right] - 5$ is $3\pi$.

    The solution $x = -\dfrac{\pi}{4}$ is not in the domain, but the coterminal angle $x = - \dfrac{\pi}{4} + 3\pi = \dfrac{11\pi}{4}$ is in the domain.

    The other solution $x = \dfrac{3\pi}{4}$ is already in the required domain.

    Adding or subtracting $3\pi$ to either of these solutions takes us outside the domain.

    Therefore, the only solutions are $x = \dfrac{3\pi}{4}$ and $x = \dfrac{11\pi}{4}$.

    Since we have the graph of $y = 4\sin\left[\dfrac{2}{3}\left(x + \dfrac{\pi}{2}\right)\right]-5$ from the previous example, let's go back to the graph and check to see if our solutions are reliable, if they're accurate.

    Our two solutions, again, are in the domain $x$ from $0$ to $3\pi$ inclusive.

    Take a look at the sketch. The shaded section of the graph contains the part of the function between $0$ and $3\pi$ radians. Everything outside would not be under consideration. And if you look at the graph, the two points $x = \dfrac{3\pi}{4}$ and $x = \dfrac{11\pi}{4}$ are there as expected. And if you look also at the $y$-axis, you'll see that $y$ does equal $-3$ at both of those points.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/03a0d61a-ex6.png)

### Summary

In this module, we developed equations to model situations which were defined by information given about a function or by a sketch of a function.

![For example, we have two sketches of different sinusoidal functions.](../../../assets/cemc/advanced-functions-and-pre-calculus/ef48414c-summary.png)

We used the graph of the function and the equation to obtain more information about the function.

We used the sketches to read information and we solved some trigonometric equations.

In a future module, we will look at applications which can be modelled with sinusoidal functions.

## Exercises

1.  <!-- -->

    a.  Determine a sine function that is defined for all $x \geq 0$ and has its first minimum at $\left( \tfrac{\pi}{3}, 3 \right)$ and its first maximum at $\left( \tfrac{4\pi}{3}, 9 \right)$.
    b.  State an equivalent cosine function for part a).

2.  <!-- -->

    a.  Determine a sinusoidal function $f(x)$ that

        <!-- -->

        -   has a maximum of $100$;
        -   has a minimum of $20$;
        -   a period of $30$;
        -   has the point $(15, 60)$ on its curve; and
        -   for $x \geq 0$, reaches its first maximum before its first minimum.

    b.  Use your function from part a) to determine the first value of $x, x \geq 0$ such that $f(x) = 80$.

3.  Determine a sinusoidal function that could represent the graph drawn below.

    <!-- -->

    a.  ![Max at (-Pi/12,5) and (7pi/12,5) over a full period; min value -1](../../../assets/cemc/advanced-functions-and-pre-calculus/e9445dc9-exercise3a.png)
    b.  ![Min at (Pi/4,-3) and max at (3Pi/2,5)](../../../assets/cemc/advanced-functions-and-pre-calculus/ff33c37c-exercise3b.png)

4.  For the function $y = -3\cos{\left( 2x + \tfrac{\pi}{2} \right)} + 6$:

    <!-- -->

    a.  Graph four periods of the function for $x \geq 0$.
    b.  On your graph, sketch the line $y = \tfrac{15}{2}$.
    c.  Determine all solutions to $-3\cos{\left( 2x + \tfrac{\pi}{2} \right)} + 6 = \tfrac{15}{2}$, in the interval $0 \leq x \leq 4\pi$.
    d.  Using the graph, verify that all of the solutions in the interval $0 \leq x \leq 4\pi$ have been determined in part c).

??? success "Answers"

    1.  <!-- -->

        a.  Answers may vary; two possible functions are $y = -3\sin{\left( x + \tfrac{\pi}{6} \right)} + 6$ or $y = 3\sin{ \left( x - \tfrac{5\pi}{6} \right) } + 6$.
        b.  Answers may vary; two possible functions are $y = -3\cos{\left( x - \tfrac{\pi}{3} \right)} + 6$ or $y = 3\cos{ \left( x - \tfrac{4\pi}{3} \right) } + 6$.

    2.  <!-- -->

        a.  Answers may vary; one possible function is $y = 40\sin{\left( \tfrac{\pi}{15}x \right)} + 60$.
        b.  When $x = \tfrac{5}{2}$

    3.  <!-- -->

        a.  Answers may vary; one possible model is $y = 3\cos{\left[ 3 \left( x + \tfrac{\pi}{12} \right) \right]} + 2$.

        b.  Answers may vary; three possible models (depending on phase shift) are

            <!-- -->

            -   $y = 4\sin{\left[ \tfrac{4}{5} \left(x - \tfrac{7\pi}{8} \right) \right]} + 1$;
            -   $y = -4\cos{\left[ \tfrac{4}{5} \left(x - \tfrac{\pi}{4} \right) \right]} + 1$; and
            -   $y = 4\cos{\left[ \tfrac{4}{5} \left(x - \tfrac{3\pi}{2} \right) \right]} + 1$.

    4.  <!-- -->

        a.  ![Period length pi,phase shift pi/4,central horizontal axis 6,max value 9, min value 3](../../../assets/cemc/advanced-functions-and-pre-calculus/d613449e-answer-solution4a.png)
        b.  ![Graph from part a with line y=15/2 plotted on same axes](../../../assets/cemc/advanced-functions-and-pre-calculus/88c4009a-answer-solution4b.png)
        c.  $x \in \left\{ \dfrac{\pi}{12}, \dfrac{5\pi}{12}, \dfrac{13\pi}{12}, \dfrac{17\pi}{12}, \dfrac{25\pi}{12}, \dfrac{29\pi}{12}, \dfrac{37\pi}{12}, \dfrac{41\pi}{12} \right\}$
        d.  $8$ intersection points on graph within the interval $0 \leq x \leq 4\pi$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Since the maximum value is $100$ and the minimum value is $20$, the amplitude is $a = \frac{100 - 20}{2} = 40$, and the central horizontal axis is equal to $k = \frac{100 + 20}{2} = 60$.

            Since the period is $30$, we have $\frac{2\pi}{b} = 30$ and hence $b = \frac{2\pi}{30} = \frac{\pi}{15}$.

            $(15, 60)$ is a point on the central horizontal axis; since the half-period is $15$, we can consider it as lying between the start and end of a full period. Then $(0, 60)$ is the beginning of the period and $(30, 60)$ is the end of the period. Each cycle thus starts and ends on the central horizontal axis, which means we can use $y = \sin{x}$ as our base function.

            Since, for $x \geq 0$, the graph starts at $(0, 60)$, there is no phase shift, so $h = 0$. Putting this all together, one possible equation to describe the sinusoidal function is

            $$
            \begin{align*} y &= a\sin{\left[b\left(x - h\right)\right]} + k \\ y &= 40\sin{\left(\tfrac{\pi}{15} x \right)} + 60 \end{align*}
            $$

        b.  If $y = 80$, then

            $$
            \begin{align*} 80 &= 40\sin{\left(\tfrac{\pi}{15} x \right)} + 60 \\ 20 &= 40\sin{\left(\tfrac{\pi}{15} x \right)} \\ \tfrac{1}{2} &= \sin{\left(\tfrac{\pi}{15} x \right)} \end{align*}
            $$

            Let $\theta = \tfrac{\pi}{15}x$. Then $\sin{(\theta)} = \tfrac{1}{2}$, so $\theta = \tfrac{\pi}{6} \text{ or } \theta = \pi-\tfrac{\pi}{6}= \tfrac{5\pi}{6}$ in one period of the sine function. Since we want the first positive occurrence, $\theta = \tfrac{\pi}{6}$. Solving,

            $$
            \begin{align*} \theta &= \tfrac{\pi}{6} \\ \tfrac{\pi}{15}x &= \tfrac{\pi}{6} \\ x &= \tfrac{15}{6} \\ x &= \tfrac{5}{2} \end{align*}
            $$

            Therefore, when $x = \tfrac{5}{2}$, the function attains a value of $80$.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  From the equation of the function, $y = -3\cos{\left( 2x + \tfrac{\pi}{2} \right)} + 6 = -3\cos{\left[ 2 \left( x + \tfrac{\pi}{4} \right) \right]} + 6$, we may infer that

            <!-- -->

            -   $a = -3$, so the amplitude is $3$ and there is a reflection about the $x$-axis;
            -   $b = 2$, so the period is $\dfrac{2\pi}{2} = \pi$;
            -   $h = -\tfrac{\pi}{4}$, so there is a translation left $\tfrac{\pi}{4}$ units; and
            -   $k = 6$, so there is a translation up $6$ units and the central horizontal axis is at $y = 6$.

            Using the central horizontal axis and the amplitude, the maximum value of the function is $6 + 3 = 9$ and the minimum value is $6 - 3 = 3$. Putting it all together, we obtain ![Period length pi,phase shift pi/4,central horizontal axis 6,max value 9, min value 3](../../../assets/cemc/advanced-functions-and-pre-calculus/d613449e-answer-solution4a.png)

        b.  Drawing in the line $y = \tfrac{15}{2}$, ![Period length pi,phase shift pi/4,central horizontal axis 6,max value 9, min value 3](../../../assets/cemc/advanced-functions-and-pre-calculus/88c4009a-answer-solution4b.png)

        c.  We wish to solve $-3\cos{\left( 2x + \tfrac{\pi}{2} \right)} + 6 = -3\cos{\left[ 2 \left( x + \tfrac{\pi}{4} \right) \right]} + 6 = \tfrac{15}{2}$ for $0 \leq x \leq 4\pi$.

            Let $\theta = 2\left( x + \tfrac{\pi}{4} \right)$. Then,

            $$
            \begin{align*} -3\cos{\theta} + 6 &= \tfrac{15}{2} \\ -3\cos{\theta} &= \tfrac{3}{2} \\ \cos{\theta} &= -\tfrac{1}{2} \\ \end{align*}
            $$

            The reference angle is $\tfrac{\pi}{3}$. Since $\cos{\theta}$ is negative in quadrant 2 or quadrant 3, $\theta$ must lie in one of those quadrants.

            In quadrant 2, $\theta = \pi - \tfrac{\pi}{3} = \tfrac{2\pi}{3}$.

            In quadrant 3, $\theta = \pi + \tfrac{\pi}{3} = \tfrac{4\pi}{3}$.

            Since $\theta = 2\left( x + \tfrac{\pi}{4} \right)$,

            $$
            \begin{align*} \theta &= 2\left( x + \tfrac{\pi}{4} \right) \\ \dfrac{2\pi}{3} &= 2\left( x + \tfrac{\pi}{4} \right) \\ \dfrac{\pi}{3} &= x + \dfrac{\pi}{4} \\ x &= \dfrac{\pi}{3} - \dfrac{\pi}{4} \\ x &= \dfrac{4\pi}{12} - \dfrac{3\pi}{12} \\ x &= \dfrac{\pi}{12} \end{align*}
            $$

            $$
            \begin{align*} \theta &= 2\left( x + \tfrac{\pi}{4} \right) \\ \dfrac{4\pi}{3} &= 2\left( x + \tfrac{\pi}{4} \right) \\ \dfrac{2\pi}{3} &= x + \dfrac{\pi}{4} \\ x &= \dfrac{2\pi}{3} - \dfrac{\pi}{4} \\ x &= \dfrac{8\pi}{12} - \dfrac{3\pi}{12} \\ x &= \dfrac{5\pi}{12} \end{align*}
            $$

            These are solutions for one period of the graph; the interval $0 \leq x \leq 4\pi$ contains four periods $(\pi)$, so there will be more solutions, corresponding to coterminal angles that fall within the interval. We can find these solutions by adding multiples of the period to the existing solutions.

            $$
            \begin{align*}x &= \dfrac{\pi}{12} + \pi = \dfrac{13\pi}{12} & x &= \dfrac{\pi}{12} + 2\pi = \dfrac{25\pi}{12} \\\\ x &= \dfrac{\pi}{12} + 3\pi = \dfrac{37\pi}{12} & x &= \dfrac{5\pi}{12} + \pi = \dfrac{17\pi}{12} \\\\ x &= x = \dfrac{5\pi}{12} + 2\pi = \dfrac{29\pi}{12} & x &= \dfrac{5\pi}{12} + 3\pi = \dfrac{41\pi}{12} \end{align*}
            $$

        d.  From the graph, we see that the line $y = \tfrac{15}{2}$ intersects the graph of $y = -3\cos{\left(2x + \tfrac{\pi}{2}\right)} + 6$ eight times, which matches the number of solutions we found algebraically in part c).
