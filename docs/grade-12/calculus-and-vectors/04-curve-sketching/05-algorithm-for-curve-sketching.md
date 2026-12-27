---
title: "Algorithm for Curve Sketching"
source: "https://courseware.cemc.uwaterloo.ca/11/22/assignments/167"
course: "Calculus and Vectors"
---

# Algorithm for Curve Sketching

## Lesson Part 1

### Introduction

Through our study of functions and their properties, as well as our explorations of how the first and second derivative functions can provide us with valuable information of the behaviour of a function, we now can gather a large amount of information about a function to make a well-informed sketch of its graph.

From studying rational functions and continuity, we have learned how to find the

<!-- -->

-   domain,
-   intercepts,
-   discontinuities (infinite, removable, and jump), and
-   horizontal and oblique asymptotes.

From our study of how the derivatives influence the function's behaviour, we have learned how to find

<!-- -->

-   critical points,
-   intervals of increase and decrease,
-   points of inflection, and
-   intervals of concavity.

Summarizing our knowledge, we have an algorithm for sketching the graph $y=f(x)$.

### Check Your Understanding A

#### Question

Consider the graphs shown below. Which graph satisfies the following conditions:

<!-- -->

-   $f''(x) \gt 0$ when $x \lt 2$
-   $f'' \lt 0$ when $x \gt 2$
-   $f'(2) =2$
-   $f(2)=2$

Graph A\
![A positive cubic function going through approximately the points (negative 2, 0); (0, 5); (2, 2); (3,0); and (5, 0). Turning points occur at approximately (0, 5) and (4, negative 1).](../../../assets/cemc/calculus-and-vectors/bb55de50-q2-grapha.png)

Graph B\
![A negative cubic function going through approximately the points (negative 1, 0); (0, negative 1); (1,0); (2, 2); and (6, 0). Turning points occur at approximately (0, negative 1) and (4, 5).](../../../assets/cemc/calculus-and-vectors/dcce6cfc-q2-graphb.png)

Graph C\
![A negative cubic function going through approximately the points (negative 1, 0); (0, negative 3); (2, 0); and (5, 0). Turning points occur at approximately (0, negative 2) and (4, 3).](../../../assets/cemc/calculus-and-vectors/10050906-q2-graphc.png)

??? success "Answer"

    Graph B satisfies the conditions.

    **Feedback**

    Recall that if $f^{\prime \prime}(x) \gt 0$ at $x=a$ then the graph of $f(x)$ is concave up at $x=a$, and if $f^{\prime \prime}(x) \lt 0$ at $x=a$, then the graph of $f(x)$ is concave down at $x=a$.

    Also, if $f' \gt 0$ at $x=a$ then the tangent to the graph at $x=a$ has a positive slope, and if $f' \lt 0$ at $x=a$, then the tangent to the graph at $x=a$ has a negative slope.

    Only Graph B satisfies all four conditions.

    When making an informed graph of $y=f(x)$, begin by finding the domain of $f(x)$. In other words, we are trying to find the set of $x$ values for which $f(x)$ is defined. Once the domain of $f(x)$ is found, we then find the $y$-intercept. The $y$-intercept is the point where $x = 0$. So we need to find the value of $f(0)$. After that, we will look for discontinuities of $f$. As a reminder, we have previously learned that a discontinuity may be removable, jump, or infinite.

    Next, we find the $x$-intercepts. The $x$-intercepts occur when $f(x)=0$, so we are really finding the point $(x,0)$. Then, we'll use the concept of infinite limits to determine whether a horizontal asymptote exists. And if it does exist, we will then find the equation of this horizontal asymptote. Once the equation is found, we then look to the behavior of $f(x)$ to see if it approaches the horizontal asymptote from above or below the line.

    For the next step, we will examine the function to determine if an oblique asymptote exists. If $f(x)$ is a rational function, where the degree of the numerator is exactly $1$ greater than the degree of the denominator, then an oblique asymptote exists. We will determine the equation of the oblique asymptote and determine how it is approached as $x\to +\infty$ and as $x\to - \infty$.

    It is at this point where we start to use the derivative to determine information about the graph of $f(x)$. In this step, we find critical points. These are points where $f'(c)=0$, or $f'(c)$ is undefined, for any value $c$ in the domain of $f$.

    Once the critical points have been found, we then proceed to determine the intervals on which $f$ is increasing and on which $f$ is decreasing. We do so by checking the sign of $f'(x)$ on each interval determined by the critical points. These points will include any discontinuities of $f$. If $f'(x)$ changes sign at a critical point, i.e., $x = c$, then a local extreme exists at the point $(c,f(c))$, provided that $f(x)$ is continuous at that point.

    Determine all points where $f''(x)=0$ or $f''(x)$ does not exist in order to locate the points at which $f(x)$ may change concavity. Note that this will include any points where $f(x)$ or $f'(x)$ is undefined or where $f(x)$ is discontinuous.

    By checking the sign of $f''(x)$ on the intervals determined by the points found in the previous step, determine the intervals where $f(x)$ is concave upward and the intervals where $f(x)$ is concave downward. Locate any points of inflection. These will occur when $f(x)$ is continuous and the concavity of $f$ changes. Finally, we sketch the graph of $y=f(x)$ incorporating all of the above information.

    More succinctly, we complete the following steps.

    <!-- -->

    1.  Find the domain of $f(x)$; i.e., the set of $x$-values for which $f(x)$ is defined.
    2.  Find the $y$-intercept: $(0,f(0))$.
    3.  Determine any discontinuities of $f$.
    4.  Find the $x$-intercept(s) $(x,0)$: $f(x)=0$.
    5.  Explore $\displaystyle \lim_{x\to + \infty} f(x)$ and $\displaystyle \lim_{x \to - \infty} f(x)$ to determine whether horizontal asymptotes exist, and if so, whether $y=f(x)$ approaches the asymptote from above or below.
    6.  If $f(x)$ is a rational function where the degree of the numerator is exactly $1$ greater than the degree of the denominator, then find the oblique asymptote and determine how it is approached as $x\to +\infty$ and as $x\to - \infty$.
    7.  Find any critical points where $f'(c )=0$ or $f'( c)$ is undefined for $c$ in the domain of $f$.
    8.  Determine the intervals where $f(x)$ is increasing and where $f(x)$ is decreasing by checking whether $f'(x)$ changes sign at any critical point of $f(x)$, or at any discontinuity of $f(x)$. If $f'(x)$ changes sign at a critical point $x=c$, then a local extreme exists at $(c, f( c))$ provided that $f(x)$ is continuous at $x=c$.
    9.  Determine all points where $f''(x)=0$ or $f''(x)$ does not exist in order to locate the points at which $f(x)$ may change concavity. Note that this will include any points where $f(x)$ or $f'(x)$ is undefined or where $f(x)$ is discontinuous.
    10. By checking the sign of $f''(x)$ on the intervals determined by the points found in step 9), determine the intervals where $f(x)$ is concave upward and the intervals where $f(x)$ is concave downward. Locate any points of inflection.
    11. Sketch the graph of $y=f(x)$, incorporating all the above information.

## Lesson Part 2

### Examples

#### Example 1

Sketch the graph of $y=f(x) = 3x^4 - 8x^3 +6x^2$.

??? success "Solution"

    To sketch the graph of $f(x)$, let's move step-by-step through our algorithm to collect all the necessary information to make the graph as accurate as possible.

    **Step 1.** Determine the domain. Since the function, $f$, is polynomial, we know that $D_f = \mathbb{R}$.

    **Step 2.** We're asked to find the $y$-intercept. We find the $y$-intercept by substituting $x = 0$ into the equation for $f$. The $y$-intercept of $f(x)$ is

    $$
    f(0) = 3(0)^4 - 8(0)^3 +6(0)^2 =0
    $$

    Let's begin the sketch by drawing the $y$-intercept on a grid and then continue to add elements of the graph as they are found.

    ![The Cartesian plane is drawn and the y-intercept which is the point (0, 0) is plotted.](../../../assets/cemc/calculus-and-vectors/cf09a027-ex1_1.png)

    **Step 3.** We are to examine the function to determine if any discontinuities exist. Again, since $f(x)$ is a polynomial, it is continuous for all real values of $x$; i.e., $x \in \mathbb{R}$. So in other words, there are no discontinuities.

    **Step 4.** We're asked to find the $x$-intercepts of this function. Sometimes these are also known as the zeros. The zero (or $x$-intercept) of this function is where $f(x)=0$; i.e., $3x^4 - 8x^3 +6x^2=0$. Factoring the left side of this equation gives

    $\begin{aligned} 3x^4 -8x^3+6x^2 &=0 \\ x^2 (3x^2 -8x+6) &=0\end{aligned}$

    Now let's look at the trinomial that's within this set of brackets: $3x^2 -8x+6$.

    Before we try to factor this, let's use the discriminant to determine if there exist real roots of the equation $3x^2-8x+6=0$. The value of the discriminant is

    $$
    b^2-4ac = (-8)^2 -4(3)(6) \lt 0
    $$

    Therefore, the equation $3x^2-8x+6=0$ has no real roots.

    Thus, $x^2(3x^2-8x+6)=0$ only when $x=0$.

    We actually already know this point. This is the $y$-intercept. So the $x$-intercept occurs at the same point as the $y$-intercept, which is the point $(0, 0)$.

    **Steps 5.** and **6.** We're asked to determine any horizontal or oblique asymptotes of $f(x)$. But again, since $f(x)$ is a polynomial, it will have no horizontal or oblique asymptotes.

    **Step 7.** Next, let's determine the critical points of $f(x)$, by using the derivative, to determine the intervals of increase and decrease.

    Since $f(x)$ is continuous (i.e., differentiable) for all real values, critical points will only exist where $f'(x) =0$. Since $f(x) = 3x^4-8x^3+6x^2$,

    $\begin{aligned} f'(x) & = 12x^3-24x^2+12x & \text{by the power and sum rule} \\ & = 12x (x^2-2x+1) & \text{factoring} \\ & =12x(x-1)^2 & \text{factoring the trinomial} \end{aligned}$

    Since the critical points exist where $f'(x)=0$, we solve

    $$
    0=12x(x-1)^2
    $$

    Thus, $12x(x-1)^2=0$ when $x=0$ and $x=1$. So we now have the location of two critical points.

    A critical point occurs when $x = 0$, which we already know the $y$-value of: $y = 0$ when $x = 0$. This was our $y$-intercept and our $x$-intercept.

    As well, we know that a critical point occurs when $x = 1$. Let's use the equation of $f(x)$ to determine its $y$ value. When $x=1$, $f(x) = 3(1)^4 -8(1)^3+6(1)^2 =1$.

    Therefore, critical points exist at $(0,0)$ and $(1,1)$.

    **Step 8.** Now that we have located our two critical points, we're going to use those two points as the possible boundaries for our intervals of increase and decrease. Let's now complete the table for the first derivative test, showing the intervals of increase and decrease. In our table we will need four columns and three rows. Using our two critical points, let's now make the three possible intervals of increase and decrease.

    The smallest of our critical points is $x = 0$. So the first interval is when $x \lt 0$. Our second critical point is when $x = 1$. So our second interval in the table will be the values of $0 \lt x \lt 1$. Finally, our last interval in the table will be when $x \gt 1$.

    Let's now determine the sign of $f'(x)=12x(x-1)^2$ within each of these intervals. Let's choose a value of $x$ within each interval, and substitute that value of $x$ into $f'(x)$ to determine if $f'(x)$ is positive or negative within that interval.

    Our first interval is $x\lt 0$. Let's choose $x = -1$. When $x = -1$, $f'(x)=(-)(+) \lt 0$. Therefore, we know that $f(x)$ is decreasing within this interval.

    Our second interval is where $0 \lt x \lt 1$. Let's use $x = \frac{1}{2}$ and substitute this value into $f'(x)$. When $x = \frac{1}{2}$, $f'(x) = (+)(+) \gt 0$. So we know that the curve of $f(x)$ is increasing.

    Our last interval is where $x\gt 1$. Let's substitute $x = 2$ into $f'(x)$. We have $f'(2)=(+)(+) \gt 0$, so we know that $f(x)$ is increasing within this interval.

    Putting this information in the table for $f(x) = 3x^4 - 8x^3 +6x^2$ gives the following:

    |   | $x\lt 0$ | $0 \lt x \lt 1$ | $x\gt 1$ |
    | --- | --- | --- | --- |
    | $f'(x)$ | $f'(x) \lt 0$ | $f'(x) \gt 0$ | $f'(x) \gt 0$ |
    | $f(x)$ | Decreasing | Increasing | Increasing |

    Now that we have completed the first derivative test, we see that around $x = 0$, the graph of $f(x)$ changes from decreasing to increasing. In other words, the sign of $f'(x)$ changes from the left to the right. So a local minimum of $f$ exists at $x=0$; i.e., the point $(0,0)$ is a local minimum.

    It is also worth noting that when $x = 1$, even though the point $(1,1)$ was identified as a critical point, the graph of $f(x)$ is increasing before $x = 1$ and continues to increase after $x = 1$. So $f'(x)$ does not change its sign. Therefore, the point $(1,1)$ is **not** a local extremum.

    Let's record these intervals and critical points on the sketch of the graph.

    ![](../../../assets/cemc/calculus-and-vectors/66331fa8-ex1_2.png)

    We have just two more steps to go.

    **Step 9.** We're going to use the second derivative to determine possible points of inflection. And then once those points of inflection have been identified, we will use those as possible boundaries to determine the intervals of concavity. To do this, let's determine all points where $f''(x)=0$ or $f''(x)$ does not exist. This will locate all points where $f(x)$ may change concavity.

    We must find points where $f$ is continuous and $f''(x)=0$, as this is where points of inflection will occur.

    So we began by differentiating the function $f'(x)$, which we found previously. Since $f'(x) = 12x^3 -24x^2 +12x$, $f''(x) = 36x^2-48x+12$.

    Since we will be solving for $0$, let's factor this expression now.

    $\begin{aligned} f''(x) &= 36x^2-48x+12 \\ &= 12(3x^2-4x+1) \\ &=12(3x-1)(x-1) & \text{factoring the trinomial} \end{aligned}$

    Since the points of inflection may exist where $f''(x)=0$, we solve $0 = 12(3x-1)(x-1)$.

    Therefore, $f''(x)=0$ when $x=\frac{1}{3}$ and $x=1$.

    We already know the point when $x = 1$. When $x = 1$, $y = 1$. This was a critical point that we found in step 7.

    When $x=\frac{1}{3}$,

    $\begin{aligned}f(x) &= 3 \left ( \dfrac{1}{3}\right)^4 - 8 \left ( \dfrac{1}{3} \right )^3 + 6 \left ( \dfrac{1}{3} \right )^2 \\ &= \dfrac{11}{27} \approx 0.41\end{aligned}$

    **Step 10.** Now let's determine the intervals of upward and downward concavity, which will only be separated by points of inflection we just found since there are no discontinuities of $f$ and/or $f'$.

    So we have three intervals. We have the interval $x\lt \frac{1}{3}$, $\frac{1}{3} \lt x \lt 1$, and $x\gt 1$. These are the column headers for the table. Let's now choose a value within each of these intervals and substitute that value into $f''(x)=12(3x-1)(x-1)$ to determine if $f''(x) \gt 0$ or if $f''(x) \lt 0$.

    When $f''(x) \gt 0$, we know that the curve is concave upward. When $f''(x) \lt 0$, we know that the curve is concave downward. Try this on your own now.

    In the interval where $x\lt \frac{1}{3}$, let's choose the point $x = 0$. Substituting $x = 0$ into $f''(x)$, we see that $f''(x) =(+)(-)(-) \gt 0$, so the graph of $f(x)$ is concave upward within this interval.

    In the interval where $\frac{1}{3} \lt x \lt 1$, we could choose a value $x = \frac{1}{2}$. Substituting $\frac{1}{2}$ into $f''(x)$, we see that $f''(x) = (+)(+)(-) \lt 0$. This means that the graph of $f(x)$ is concave downward within this interval.

    Our last interval is where $x\gt 1$. Let's choose $x = 2$ and substitute $x = 2$ into $f''(x)$. When $x = 2$, $f''(x) = (+)(+)(+)\gt 0$, so the graph is concave upward.

    We complete the table for the intervals of upward and downward concavity for $f(x) = 3x^4 - 8x^3 +6x^2$:

    |   | $x\lt \frac{1}{3}$ | $\frac{1}{3} \lt x \lt 1$ | $x\gt 1$ |
    | --- | --- | --- | --- |
    | $f''(x)$ | $f''(x) \gt 0$ | $f''(x) \lt 0$ | $f''(x) \gt 0$ |
    | $f(x)$ | Concave Upward | Concave Downward | Concave Upward |

    Let's record these intervals on the sketch of the graph to help us visualize the behaviour of the curve.

    ![](../../../assets/cemc/calculus-and-vectors/4ab9f2fe-ex1_3.png)

    We now have collected a large amount of information about $f(x)$, and we've recorded this information on our grid.

    **Step 11.** Connecting all the pieces together, we get the final sketch. Try this now.

    Let's see how you did. Compare your graph with the graph on the screen.

    ![](../../../assets/cemc/calculus-and-vectors/4a5a59d5-ex1_4.png)

    If ever you are nervous about how accurate your graph is, you can always find the location of more points on the graph by choosing a value of $x$, substituting that value of $x$ into $f(x)$, which will give the location of a point on $f(x)$.

### Check Your Understanding B

#### Question

Given that a function $f(x)$ has first derivative given by $f^{\prime}(x)=(x+2)(x-1)(x+1)$ for all $x$, determine the number of critical points and turning points.

??? success "Answer"

    The graph of $f(x)$ has $3$ critical point(s) and $3$ turning point(s).

    **Feedback**

    Critical points of a function occur where the first derivative is zero or does not exist. Since $f'(x)$ is defined for all $x$, the critical points of $f'(x)$ occur when $f^{\prime}(x)=0$. The function $f'(x)$ has three distinct roots and therefore $f(x)$ has three critical points. These critical points occur at $x=-2$, $x=-1$, and $x=1$.

    A critical point of $f(x)$ is also a turning point if the sign of the first derivative changes at that point. Using the formula for $f'(x)$ we create the following table:

    |   |   |   |   |
    | --- | --- | --- | --- |
    | $x \lt -2$ | $-2 \lt x \lt -1$ | $-1 \lt x \lt 1$ | $x \gt 1$ |
    | - | + | - | + |

    Since the sign of $f'(x)$ changes at each of the three critical points, $f(x)$ has three turning points.

    Therefore, $f(x)$ has $3$ critical points and $3$ turning points.

    The graphs of $f'(x)$ and $f(x)$ are shown below.

    $f'(x)$\
    ![A positive cubic function going through approximately the points (negative 2, 0); (negative 1, 0); (0,negative 2); and (1, 0). Turning points occur at approximately (negative 1.5, 1) and (1, negative 2).](../../../assets/cemc/calculus-and-vectors/080f05bc-q4-feedback1.png)

    $f(x)$\
    ![A positive quartic function with turning points at approximately (negative 2, 0.5); (negative 1, 1) and (1, negative 1.5).](../../../assets/cemc/calculus-and-vectors/5e78e68d-q4-feedback2.png)

## Lesson Part 3

### Examples

#### Example 2

Now that we are comfortable with graphing polynomials, let's try graphing a rational function. Sketch the graph of $y=f(x) = \dfrac{2x^2-5x-3}{x^2-x-6}$.

??? success "Solution"

    Again, to make a sketch of $f(x)$, we are going to use our algorithm for curve sketching.

    **Step 1.** So let's begin with the domain. In this case, $f(x)$ will be continuous for all real values of $x$, provided the denominator is not $0$. So let's determine the value of $x$ that makes the denominator $0$. Factoring the expression $x^2-x-6$ gives the quantity of $(x-3)(x+2)$. This expression is equal to $0$ when $x = 3$ or when $x = -2$. That is, the domain of $f$ is the set of points for which $x^2-x-6 \neq 0$; i.e., $(x-3)(x+2) \neq 0$. So we now know that $f(x)$ is not defined when $x = 3$ or when $x = -2$.

    Thus, $D_f = \{ x \in \mathbb{R} \mid x \neq 3 \text{ and } x \neq -2 \}$.

    **Step 2.** We're asked to find the $y$-intercept of $f$. To determine the $y$-intercept, we let $x = 0$ and solve for $f(0)$. Thus, the $y$-intercept of $f(x)$ is $f(0) = \dfrac{-3}{-6} = \dfrac{1}{2}$.

    Let's begin the sketch by drawing the $y$-intercept on a grid. We will continue to add elements of the graph as they are found.

    ![](../../../assets/cemc/calculus-and-vectors/1f5f9456-ex2_1.png)

    **Step 3.** Find the discontinuities of $f$. Since $f(x)$ is a rational function, it may have some discontinuities. Let's begin by identifying if $f(x)$ has a removable or infinite discontinuity by factoring the numerator and denominator.

    By factoring,

    $\begin{aligned}f(x) &= \dfrac{2x^2-5x-3}{x^2-x-6} \\ &= \dfrac{(2x+1)(x-3)}{(x+2)(x-3)}\\ &= \dfrac{(2x+1)}{(x+2)}, \text{ since } x \neq 3 \end{aligned}$

    Thus, two discontinuities exist. We see that $f(x)$ has an infinite discontinuity (vertical asymptote) at $x=-2$ (since, in the simplified version of $f(x)$, the factor $x + 2$ remains in the denominator) and a removable discontinuity at $x=3$ (since we were able to cancel the equal factor $x - 3$ from the numerator and from the denominator).

    Now that we have found that a vertical asymptote exists at $x=-2$, let's look at the value of $f(x)$ to the left side and right side of this vertical asymptote to determine the behaviour of $f(x)$. We'll do this by examining the limit as $x\to -2$ from the left and from the right.

    To better understand the limit from the left side, let's choose a value to the left of the vertical asymptote. Here I've chosen the value $x = -2.001$. Substituting $x = -2.001$ into the simplified version of $f(x)$, we see that the numerator approaches $-3$ while the denominator approaches $0$ from the left side.

    On the left side,

    $\begin{aligned} L &= \lim_{x\to -2^-} \dfrac{2x+1}{x+2} \\ &\approx \dfrac{2(-2.001)+1}{(-2.001)+2} \\ &\approx \dfrac{-3}{0^-} \end{aligned}$

    In other words, the denominator is a very, very small negative. Also taking a whole number, $3$, and dividing it by a very small number will lead us to positive infinity. So as $x\to -2^-$, we see that the graph of $f(x)\to\infty$. In other words, $\displaystyle \lim_{x\to -2^-} \dfrac{2x+1}{x+2} \to +\infty$.

    Now try a similar approach but for the right side.

    To find the limit from the right side, I have chosen to examine when $x = -1.999$. Substituting $x = -1.999$ into the simplified version of $f(x)$, we see that $f(x)$ is approximately $-3$ divided by a very small number just to the right of $0$. In this case, we have a negative value divided by a positive value, so our overall sign will be negative.

    On the right side,

    $\begin{aligned} L &= \lim_{x\to -2^+} \dfrac{2x+1}{x+2} \\ &\approx \dfrac{2(-1.999)+1}{(-1.999)+2} \\ &\approx \dfrac{-3}{0^+}\end{aligned}$

    If you take $3$ and divide it by a very small number, we are essentially approaching infinity. Therefore, as $x\to -2^+$, $f(x)\to -\infty$. In other words, $\displaystyle\lim_{x\to -2^+} \dfrac{2x+1}{x+2}\to - \infty$.

    So we now know that $f(x)$ approaches opposite directions as we move towards $x = -2$ from the left side and from the right side.

    The second discontinuity that we found was a removable discontinuity when $x = 3$. A removable discontinuity causes a hole to exist on the graph of $f(x)$. To identify the position of the hole, determine the value of the limit of $f(x)$ as $x$ approaches $3$. Again, we're going to use the simplified version of $f(x)$.

    $\begin{aligned} \displaystyle \lim_{x\to 3} f(x) &\displaystyle = \lim_{x\to 3} \dfrac{2x^2-5x-3}{x^2-x-6} \\ &\displaystyle = \lim_{x\to 3} \dfrac{(3x+1)(x-3)}{(x-3)(x+2)} \\ &\displaystyle = \lim_{x\to 3} \dfrac{(2x+1)}{(x+2)} \\ &=\dfrac{7}{5} & \text{by limit properties} \end{aligned}$

    Since the limit of $f(x)$ exists as $x$ approaches $3$, the graph of $f(x)$ has a hole at $\left (3, \dfrac{7}{5} \right )$.

    Let's label the discontinuities (the vertical asymptote and the position of the hole) on the sketch.

    ![](../../../assets/cemc/calculus-and-vectors/63984c3c-ex2_2.png)

    **Step 4.** The zero or $x$-intercept of this function is where $f(x) = 0$. We are looking to see when the numerator of the simplified version of $f(x) = 0$; i.e., $2x+1=0$ or $x = -\dfrac{1}{2}$. So this tells us that an $x$-intercept occurs at the point $\left(-\frac{1}{2},0\right)$.

    We add this point to the graph.

    ![](../../../assets/cemc/calculus-and-vectors/969b1d02-ex2_3.png)

    **Step 5.** Our next step is to determine if a horizontal asymptote exists and to determine the equation of this horizontal asymptote. To determine whether a horizontal asymptote exists and to determine its position, we evaluate $\displaystyle \lim_{x \to \pm \infty} f(x)$. Recall that when we are evaluating infinite limits, we divide each term in the numerator and in the denominator by the highest power of $x$ in $f(x)$. In this case, the highest power of $x$ is $x^2$.

    $\begin{aligned} L & =\displaystyle \lim_{x\to \pm \infty} \dfrac{2x^2 - 5x - 3}{x^2 - x - 6} \\ & =\displaystyle \lim_{x\to \pm \infty} \dfrac{\frac{2x^2}{x^2} - \frac{5x}{x^2} - \frac{3}{x^2}}{\frac{x^2}{x^2} - \frac{x}{x^2} - \frac{6}{x^2}} & \text{dividing by the highest power of }x \\ & =\displaystyle \lim_{x\to \pm \infty} \dfrac{2 - \frac{5}{x} - \frac{3}{x^2}}{1 - \frac{1}{x} - \frac{6}{x^2}} \\ &= \dfrac{2-0-0}{1-0-0} \\ &= 2 \end{aligned}$

    And so the horizontal asymptote is the line $y = 2$.

    There is another way of evaluating this limit to determine the horizontal asymptote. In this case, we're going to start with the simplified version of $f(x)$. Note that since $f(x) = \dfrac{2x+1}{x+2}$ (for $x \neq -2,3$), we could also write

    $$
    \displaystyle \lim_{x\to \pm \infty} \dfrac{2x+1}{x+2} \displaystyle = \lim_{x\to \pm \infty} \dfrac{(2x+4)-3}{x+2}
    $$

    The quantity of $(2x + 4) - 3$ in the numerator simplifies to $2x + 1$. And let's leave the denominator though as $x + 2$. Now why did we do this? Well the quantity of $2x + 4$ has a common factor of $2$, which we could remove. So removing this common factor of $2$, this expression factors to the expression $x + 2$, which can be cancelled with the denominator.

    However, we have to remember since the numerator has two terms, we must divide $x + 2$ into $2x + 4$ and also into $-3$. We now have

    $$
    \displaystyle \lim_{x\to \pm \infty} \dfrac{(2x+4)-3}{x+2} \displaystyle = \lim_{x\to \pm \infty} \left ( 2 - \dfrac{3}{x+2} \right )
    $$

    Again, if $x$ is approaching positive or negative infinity, the denominator of the expression $\dfrac{3}{x+2}$ is going to become very, very large. And when we divide this very large number into a relatively small number like $3$, this expression will approach $0$. So we really have $2 - 0$ as $x$ approaches positive and negative infinity.

    Therefore, as $x \to + \infty$ and as $x \to - \infty$, the function's horizontal asymptote is the line $y=2$.

    Before graphing, we should determine whether the curve will approach the horizontal asymptote from above or below for $x\to +\infty$ and for $x\to -\infty$.

    To observe the behaviour of the curve as $x\to +\infty$, check the behaviour of $f(x)$ as $x\to +\infty$. Recall that we had the simplified expression $2 - \dfrac{3}{x + 2}$. Since $2$ does not depend on $x$, really we are only evaluating the limit as $x \to +\infty$ for the expression $\dfrac{3}{x + 2}$.

    $\begin{aligned} \lim_{x\to + \infty} f(x) &= 2- \lim_{x\to +\infty} \dfrac{3}{x+2} \\ &= 2-0^+ \\ &\lt 2 \end{aligned}$

    So if we have $2$ and we are subtracting a positive value close to $0$, we will be slightly less than $2$. In other words, as $x\to +\infty$, $f(x) \to 2$ from below the horizontal asymptote.

    Similarly, to observe the behaviour of the curve as $x\to -\infty$, we note that

    $\begin{aligned} \lim_{x\to-\infty} f(x) &= 2 - \lim_{x\to-\infty} \dfrac{3}{x+2} \\ &= 2-0^- \\ &= 2 + 0^+ \\ &\gt 2 \end{aligned}$

    So here we have the quantity $2$ minus a very small number on the negative side of $0$. Well if we're subtracting a very small negative number, we're really adding a positive number. And therefore we have $2$ plus a positive number, which makes this value slightly larger than $2$. In other words, as $x\to -\infty$, $f(x)\to 2$ from above the horizontal asymptote.

    Let's show the horizontal asymptote on the sketch and also note how the graph is approaching the horizontal asymptote. On the left side of the grid, we are approaching from above, and on the right side of the grid, we are approaching from below.

    ![](../../../assets/cemc/calculus-and-vectors/4840d2a5-ex2_4.png)

    **Step 6.** We are asked to determine if an oblique asymptote will occur for this rational function. Recall that oblique asymptotes will only occur in rational functions when the degree of the numerator is exactly $1$ degree greater than the degree of the denominator.

    The degree of the numerator of

    $$
    f(x)= \dfrac{2x^2-5x-3}{x^2-x-6}
    $$

    is $2$ and the degree of the denominator is also $2$.

    Thus, this function will not have an oblique asymptote.

    **Step 7.** We now will apply the derivative to determine more information about this graph. Let's begin by finding the critical points of $f(x)= \dfrac{2x^2-5x-3}{x^2-x-6}$ to determine the possible boundaries at the intervals of increase and decrease.

    We already know the position of two points of discontinuity.

    Since $f(x)$ has a vertical asymptote at $x=-2$ and a removable discontinuity at $x=3$, these are points at which $f'(x)$ may change sign. In other words, they are possible critical points. Also, we must find any critical points where $f'(x)=0$.

    Here we will use the simplified version of $f(x)$ to determine if there are any critical points where $f'(x)=0$. Since $f(x) = \dfrac{2x+1}{x+2}$ (for $x\neq -2,3$), we have

    $\begin{aligned} f'(x) &= \dfrac{(2)(x+2) - (2x+1)(1)}{(x+2)^2} & \text{by quotient rule} \\ &= \dfrac{2x+4-2x-1}{(x+2)^2} \\ &=\dfrac{3}{(x+2)^2 } \text{ for } x \neq -2, 3 \end{aligned}$

    Please remember: keep the denominator factored. Having a factored denominator is having a useful denominator.

    We have to remember the restriction $x \neq 3$.

    To determine the critical points, we must solve for $f'(x)=0$. Since there are no values of $x$ satisfying the equation $0 = \dfrac{3}{(x+2)^2}$, there are no critical points having $f'(x)=0$.

    **Step 8.** Noting that $f'(x) = \dfrac{3}{(x+2)^2}\gt 0$ whenever it exists, let's now complete the table for the first derivative test, showing the intervals of increase and decrease.

    So now that we have critical points $x = -2$ and $x = 3$, we will use those values in the table for the first derivative test. We will have three intervals in our table: the interval when $x\lt -2$, when $-2 \lt x \lt 3$, and where $x\gt 3$. Again, let's choose values within each of these intervals, and substitute those values into $f'(x)$ to determine whether $f'(x) \gt 0$ or $f'(x) \lt 0$ within that interval.

    Within the interval $x\lt -2$, we could choose the value $x = -3$. Evaluating $f'(-3)$, we see that this is greater than $0$, so the graph of $f(x)$ is increasing in this interval.

    For $-2 \lt x \lt 3$, we could choose an $x$ value of $x = 0$. Evaluating $f'(0)$, we see that $f'(x)\gt 0$. The curve is still increasing in this interval.

    And lastly, when $x\gt 3$, we could use the value $x = 4$. Evaluating $f'(4)$, the curve is still greater than $0$. And so $f(x)$ remains increasing.

    Putting this information in the table gives the following for $f(x)= \dfrac{2x^2-5x-3}{x^2-x-6}$:

    |   | $x\lt -2$ | $-2 \lt x \lt 3$ | $x\gt 3$ |
    | --- | --- | --- | --- |
    | $f'(x)$ | $f'(x)\gt 0$ | $f'(x) \gt 0$ | $f'(x) \gt 0$ |
    | $f(x)$ | Increasing | Increasing | Increasing |

    The outcome of the first derivative test—showing that $f(x)$ is always increasing—makes sense with our function for $f'(x)$. In $f'(x)=\dfrac{3}{(x+2)^2}$, we have a positive value in the numerator, $3$, and we're dividing that positive value by the expression $(x + 2)^2$. Well the expression $x + 2$ has positive and negative values. However, when we square those values, they all become positive. Therefore, we will always have a positive value divided by a positive value, which tells us that $f'(x)$ will always be greater than $0$ for all values of $x$ within the domain of $f(x)$.

    So if $f(x)$ is always increasing throughout its domain, we know that $f$ has no local extremes, because $f'(x)$ does not change sign from positive to negative around any values.

    Let's record these intervals on the sketch of the graph to help us visualize the behaviour of the curve.

    ![](../../../assets/cemc/calculus-and-vectors/85fa2359-ex2_5.png)

    **Step 9.** Finally, let's determine all points where $f''(x)=0$ or $f''(x)$ does not exist. This will locate all points where $f(x)$ may change concavity.

    First, since $f(x)$ is undefined at $x=-2$ and $x=3$, we have that $f''(x)$ does not exist at these points.

    Since for $x\neq -2,3$, we have $f'(x) = \dfrac{3}{(x+2)^2} = 3(x+2)^{-2}$, we differentiate, using the power rule and chain rule, to get

    $$
    f''(x)= -6(x+2)^{-3} (1)= - \dfrac{6}{(x+2)^3}
    $$

    Therefore, $f''(x)$ is defined for all $x\neq -2,3$. It remains to locate any points where $f''(x)=0$.

    Since there are no values satisfying the equation $0 = - \dfrac{6}{(x+2)^3}$, there are no points of inflection having $f''(x) = 0$. So the full set of points we get from step 9 is $x = -2$ and $x = 3$.

    **Step 10.** Now let's determine the intervals of upward and downward concavity of $f$, which will be separated by (some of the) points that we found in step 9.

    We know the position of two points of discontinuity. Since $f(x)$ has a vertical asymptote at $x = -2$, and a removable discontinuity at $x = 3$, from step 9, we know that $f(x)$ may only change concavity (change sign) at these points of discontinuity.

    So we'll use these two values for the intervals in our table. Again, we have the three intervals: $x\lt -2$, $-2 \lt x \lt 3$, and $x\gt 3$.

    Choosing a value in each of these three intervals, we see that when $x\lt -2$, $f''(x) \gt 0$. In other words, $f(x)$ is concave upward. When $-2 \lt x \lt 3$, $f''(x) \lt 0$, so the curve is concave downward. And lastly, when $x\gt 3$, $f''(x)\lt 0$. Again, the curve is concave downward.

    So when $x\lt -2$, the curve is concave upward, and when $x\gt -2$, the curve is concave downward.

    Let's now complete the table for the intervals of upward and downward concavity for $f(x)= \dfrac{2x^2-5x-3}{x^2-x-6}$.

    |   | $x\lt -2$ | $-2 \lt x \lt 3$ | $x\gt 3$ |
    | --- | --- | --- | --- |
    | $f''(x)$ | $f''(x) \gt 0$ | $f''(x) \lt 0$ | $f''(x)\lt 0$ |
    | $f(x)$ | Concave Upward | Concave Downward | Concave Downward |

    Let's record these intervals on the sketch of the graph to help us visualize the behaviour of the curve.

    ![](../../../assets/cemc/calculus-and-vectors/f5669bf3-ex2_6.png)

    **Step 11.** Now that we have gathered all of the pieces, let's try connecting these pieces together to get the final sketch. Try this now in your own, and when you are ready, continue to see the answer.

    ![](../../../assets/cemc/calculus-and-vectors/33498a70-ex2_7.png)

### Check Your Understanding C

### Question

Consider the four statements given below and select **all** statements that are true of the function $f(x)=\dfrac{2}{x-4}$.

<!-- -->

i.  $\displaystyle\lim_{x \rightarrow 4} f(x) \rightarrow \infty$.
ii. $f'(x)\lt0$ for all $x$ in the domain of $f(x)$.
iii. $f(x)$ is concave down when $x \lt 4$ and $f(x)$ is concave up when $x \gt 4$.
iv. $f(x)$ has no $y$-intercept.

??? success "Answer"

    ii\. $f'(x)\lt0$ for all $x$ in the domain of $f(x)$ and iii. $f(x)$ is concave down when $x \lt 4$ and $f(x)$ is concave up when $x \gt 4$.

    Feedback

    Only the statements highlighted in green below are true:

    <!-- -->

    1.  $\displaystyle\lim_{x \rightarrow 4} f(x) \rightarrow \infty$.\
        $\displaystyle\lim_{x \rightarrow 4} f(x) \rightarrow \infty$ if and only if the function approaches $\infty$ as $x$ approaches $4$ from both the left and right side.\
        Therefore, the above statement is false.
    2.  $f'(x)\lt0$ for all $x$ in the domain of $f(x)$.\
        The function $f(x)=\dfrac{2}{x-4}$ has first derivative $f^{\prime}(x)=-\dfrac{2}{(x-4)^2}$.\
        Therefore, the above statement is true.
    3.  $f(x)$ is concave down when $x \lt 4$ and $f(x)$ is concave up when $x \gt 4$.\
        The function $f(x)$ will be concave up when its second derivative is positive $f^{\prime\prime}(x)\gt0$, and the function will be concave down when its second derivative is negative $f^{\prime\prime}(x)\lt0$.\
        The function $f(x)=\dfrac{2}{x-4}$ has second derivative $f^{\prime \prime}(x)=\dfrac{4}{(x-4)^3}$.\
        Therefore, the above statement is true.
    4.  $f(x)$ has no $y$-intercept.\
        A $y$-intercept will occur at $x=0$. Since $f(x)=\dfrac{2}{x-4}$ is defined at $x=0$, $f(x)$ will have a $y$-intecept.\
        Therefore, the above statement is false.

    Verify your answers with the graph of $f(x)=\dfrac{2}{x-4}$ shown below.

    ![A positive rational function with vertical asymptote at x equals 4 and horizontal asymptote at y equals 0.](../../../assets/cemc/calculus-and-vectors/b2fb0f50-q3-feedbackv2.png)

## Lesson Part 4

### Examples

#### Challenge Problem

Do you feel ready for a more challenging graph?

Sketch the graph $y=f(x)=x^{\frac{5}{3}} - 5x^{\frac{2}{3}}$.

??? success "Solution"

    Again, we will just follow through the steps for our algorithm for curve sketching, adding properties of the graph to a grid as we go. Let's begin.

    **Step 1.** Our first step is to determine the domain of $f(x)$. Since $x^{\frac{5}{3}}$ and $x^{\frac{2}{3}}$ are defined for all $x$, the domain is

    $$
    D_f = \mathbb{R}
    $$

    **Step 2.** We're asked to find the $y$-intercept of $f(x)$. The $y$-intercept occurs when $x = 0$. So to determine the $y$-intercept, define the value of $f(0)$. The $y$-intercept of $f(x)$ is $f(0) = (0)^{\frac{5}{3}} - 5(0)^{\frac{2}{3}} =0$.

    So we know the first point of our graph, which is the point $(0, 0)$.

    Drawing the $y$-intercept on a grid, we begin to collect information about this function's sketch. We will continue to add information as it is gathered.

    ![](../../../assets/cemc/calculus-and-vectors/07702d0c-challenge_1.png)

    **Step 3.** We're asked to find any possible discontinuities of $f(x)$. Recall that the function $f(x) = x^{\frac{5}{3}} - 5x^{\frac{2}{3}}$ can be written using radicals as

    $$
    f(x) = \left ( \sqrt[3]{x}\right)^5 - 5 \left ( \sqrt[3]{x}\right )^2
    $$

    The function $y=x^{ \frac{1}{3}}$, or $\sqrt[3]{x}$, is continuous throughout its domain, $x\in\mathbb{R}$.

    Since $x^5$ and $x^2$ are continuous, we see that $f(x)=x^{\frac{5}{3}}-5x^{\frac{2}{3}}$ is continuous for all $x\in\mathbb{R}$.

    ![](../../../assets/cemc/calculus-and-vectors/c995a758-xcubed.png)

    **Step 4.** Determine the zeros (or $x$-intercepts) of this function. The zeros of this function are where $f(x)=0$.

    Substituting $0$ in for $f(x)$, we have $x^{\frac{5}{3}} - 5x^{\frac{2}{3}} = 0$. How do we solve this equation? Well, the first thing to do is to factor.

    So when we look at these two terms, both of these terms have $x^{\frac{2}{3}}$in common. Let's remove this common factor. By removing $x^{\frac{2}{3}}$, we are left with

    $$
    x^{\frac{2}{3}} (x-5)=0
    $$

    Therefore, $x = 0$ or $x = 5$. So two zeros exist at $x=0$ and $x=5$.

    We update the sketch.

    ![](../../../assets/cemc/calculus-and-vectors/10f31bb1-challenge_2.png)

    **Steps 5.** and **6.** Here we'll combine steps 5 and 6, where we are finding horizontal and oblique asymptotes of the function. The function $f(x) = x^{\frac{5}{3}}-5x^{\frac{2}{3}}$ is not rational, exponential, or logarithmic.

    To determine whether the function $f(x)$ has any horizontal asymptotes, we consider the following limits.

    First, let's look at the limit as $x \to \infty$.

    $$
    \lim_{x\to \infty} \left(x^\frac{5}{3} - x^\frac{2}{3}\right )
    $$

    We can factor $f(x)$ as $x^{\frac{2}{3}} (x-5)=0$ and we know that both the function $x^{\frac{2}{3}}$ and the linear function $x-5$ go to infinity as $x \to \infty$. So the function approaches infinity as $x \to \infty$. In other words,

    $$
    \lim_{x\to \infty} \left(x^\frac{5}{3} - x^\frac{2}{3}\right ) = \lim_{x\to \infty} x^\frac{2}{3} (x-5) \to \infty
    $$

    So from this first limit, we see that $f(x)$ does not have a horizontal asymptote, at least on the right side.

    Similarly we look at the limit as $x \to -\infty$. Again we factor $f(x)$ and let's consider the two factors. As $x \to -\infty$, the function values of $x^{\frac{2}{3}} \to \infty$. The function values of the linear function $x-5 \to -\infty$. So here the function $f(x) \to -\infty$ as $x \to -\infty$. In other words,

    $$
    \lim_{x\to -\infty} \left(x^\frac{5}{3} - x^\frac{2}{3}\right ) = \lim_{x\to -\infty} x^\frac{2}{3} (x-5) \to -\infty
    $$

    Therefore, we conclude that $f(x)$ has no horizontal asymptotes on either side. We can also argue that the function $f(x)$ has no oblique asymptotes.

    **Step 7.** We're going to determine the critical points of $f(x)$, and then we're going to use these critical points to find the intervals of increase and decrease for $f(x)$.

    We have already discussed that $f(x) = x^{\frac{5}{3}} - 5x^{\frac{2}{3}}$ is continuous for all $x\in\mathbb{R}$ and differentiable for all $x\in\mathbb{R}, x\neq 0$.

    So the point $(0,0)$ is a critical point of $f(x)$. Also, we must find any critical points where $f'(x) =0$. Differentiating,

    $$
    \begin{align*} f'(x)&=\dfrac{5}{3} x^{\frac{2}{3}}-5\left(\dfrac{2}{3}\right)x^{-\frac{1}{3}} & \text{by constant and power rules} \\ &=\dfrac{5x^{\frac{2}{3}}}{3} -\dfrac{10}{3x^{\frac{1}{3}}} & \text{positive exponents}\\ &=\dfrac{5x-10}{3x^{\frac{1}{3}}} \quad x\neq 0 & \text{common denominator}\end{align*}
    $$

    Now we're trying to find the critical points of $f(x)$. And we know that critical points may exist when $f'(x)=0$. So let's solve the equation $f'(x)=0$.

    $$
    0 = \dfrac{5x-10}{3x^{\frac{1}{3}}}
    $$

    Really, we're only solving when the numerator is equal to $0$.

    $$
    \begin{align*} 0&= 5x-10 \\ x &=2\end{align*}
    $$

    Therefore, a critical point also exists at $x=2$. Let's find the $y$-value of this critical point by evaluating $f(2)$. So $f(2) = (2)^{\frac{5}{3}} - 5(2)^{\frac{2}{3}} \approx -4.76$.

    **Step 8.** We now have two critical points of $f(x)$ to use in the first derivative test. Let's now complete the table for the first derivative test, showing the intervals of increase and decrease.

    So in our table, we will have three intervals. The first interval is where $x\lt 0$. The second interval is where $0 \lt x \lt 2$. And the third interval is when $x\gt 2$.

    Let's choose a value of $x\lt 0$. Say $x = -1$. Substituting $-1$ into $f'(x)=\dfrac{5x-10}{3x^{\frac{1}{3}}}$, we get $\dfrac{(-)}{(-)}$. Well this means that the overall value will be positive. In other words $f'(x) \gt 0$, which tells us that $f(x)$ is increasing.

    In the interval where $0 \lt x \lt 2$, we could choose the value $x = 1$. In this case, $f'(x) = \dfrac{(-)}{(+)}$, meaning that $f'(x) \lt 0$ which tells us that $f(x)$ is decreasing in this interval.

    Lastly, when $x\gt 2$, we could use the value $x = 8$. Substituting $8$ in for $x$, we would have $\dfrac{(+)}{(+)}$, which gives us an overall positive result. So $f'(x) \gt 0$ within this interval, and this tells us that $f(x)$ is increasing.

    Putting this information in the table for $f(x)=x^{\frac{5}{3}} - 5x^{\frac{2}{3}}$ gives the following:

    |   | $x\lt 0$ | $0 \lt x \lt 2$ | $x\gt 2$ |
    | --- | --- | --- | --- |
    | $f'(x)$ | $f'(x) \gt 0$ | $f'(x) \lt 0$ | $f'(x) \gt 0$ |
    | $f(x)$ | Increasing | Decreasing | Increasing |

    Thus, $f$ has a local maximum at $x=0$ (since the curve changes from increasing to decreasing) and a local minimum at $x=2$ (since the curve changes from decreasing to increasing).

    Let's record these intervals and critical points on the sketch of the graph to help us visualize the behaviour of the curve.

    ![](../../../assets/cemc/calculus-and-vectors/b6003db2-challenge_3.png)

    **Step 9.** Our last two steps are to use the second derivative to find possible points of inflection, and then to use these possible points of inflection to identify intervals of concavity. Let's determine all points where $f''(x)=0$ or $f''(x)$ does not exist. This will locate all points where $f(x)$ may change concavity.

    Again, since $f(x)$ is not differentiable at $x=0$, $f''(x)$ may change sign at $x=0$. So we must use this value in our table when determining intervals of concavity.

    Also, we must find points where $f''(x)=0$.

    Let's differentiate $f'(x)$. In this case, I'm going to differentiate $f'(x)$ in the form $f'(x) =\dfrac{5}{3} x^{\frac{2}{3}} - \dfrac{10}{3} x^{-\frac{1}{3}}$ for $x \neq 0$:

    $$
    \begin{align*}f''(x)&=\dfrac{10}{9}x^{-\frac{1}{3}} +\dfrac{10}{9}x^{-\frac{4}{3}} & \text{power and constant multiple rules}\\ &=\dfrac{10}{9}\left(\dfrac{1}{x^{\frac{1}{3}}} +\dfrac{1}{x^{\frac{4}{3}}}\right) \\ &=\dfrac{10}{9}\left(\dfrac{x+1}{x^{\frac{4}{3}}}\right) & \text{common denominator}\end{align*}
    $$

    Solve the equation $f''(x) =0$:

    $$
    0 = \dfrac{10}{9} \left ( \dfrac{x+1}{x^{\frac{4}{3}}} \right )
    $$

    We really only need to solve for $0 = x + 1$. In other words,

    $\begin{aligned} 0&= x+1 \\ x &=-1\end{aligned}$

    Thus, $x=-1$ may be a point of inflection for $f(x)$.

    **Step 10.** Let's now complete the table for the intervals of upward and downward concavity.

    We now have two values to use in our table to determine the intervals of upward and downward concavity: when $x = -1$ and when $x = 0$. These two values lead to the three intervals: $x\lt -1$, $-1 \lt x \lt 0$, and $x\gt 0$.

    Choosing a value in the interval where $x\lt -1$, we see that $f''(x)=\dfrac{10}{9}\left(\dfrac{x+1}{x^{\frac{4}{3}}}\right) \lt 0$, meaning that $f(x)$ is concave downward.

    When $-1 \lt x \lt 0$, we see that $f''(x) \gt 0$, so the curve is concave upward.

    And when $x\gt 0$, $f''(x) \gt 0$, so again the curve is concave upward.

    We see the calculations and summary in the following table for $f(x)=x^{\frac{5}{3}} - 5x^{\frac{2}{3}}$:

    |   | $x\lt -1$ | $-1 \lt x \lt 0$ | $x\gt 0$ |
    | --- | --- | --- | --- |
    | $f''(x)$ | $f''(-2) = \dfrac{(-)}{(+)} \lt 0$ | $f''(-0.5) = \dfrac{(+)}{(+)} \gt 0$ | $f''(8) = \dfrac{(+)}{(+)} \gt 0$ |
    | $f(x)$ | Concave Downward | Concave Upward | Concave Upward |

    At $x=-1$, $f''(x)=0$ and $f''(x)$ changes sign. On the left side of $x = -1$, $f''(x)$ is negative, but on the right side it is positive.

    Therefore, a point of inflection exists at $x=-1$.

    We need to determine the $y$ value of this point of inflection. Let's evaluative $f(-1)$. We have $f(-1) = (-1)^{\frac{5}{3}} -5(-1)^{\frac{2}{3}} = -6$.

    Thus, the point of inflection is at $(-1,-6)$.

    Also, since $f'(2)=0$ and $f''(2)\gt 0$, we can use the second derivative test to confirm that there exists a local minimum at $x=2$, since the curve is concave upward for all values around $x = 2$

    Thus, a local minimum exists at approximately $(2,-4.76)$.

    Note that the local maximum at $(0,0)$ can only be seen in the first derivative test.

    Let's record these points and intervals on the sketch of the graph to help us visualize the behaviour of the curve.

    ![](../../../assets/cemc/calculus-and-vectors/098171f4-challenge_4.png)

    **Step 11.** We have now used our algorithm for curve sketching to gather as much information as we can about $f(x)=x^{\frac{5}{3}} - 5x^{\frac{2}{3}}$. Now try connecting all of the pieces together to determine the sketch of its graph. Try this now, and then continue when you're ready to see the answer.

    Connecting all of the pieces together, we get the final sketch.

    ![](../../../assets/cemc/calculus-and-vectors/ef47bda6-challenge_5.png)

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 1: Check Your Understanding A | Question 02 |
| Lesson Part 2: Check Your Understanding B | Question 04 |
| Lesson Part 3: Check Your Understanding C | Question 03—Version 2 |

## Review

### Question 01—Version 1

Consider the four graphs shown below. For each graph, determine if satisfies the following conditions:

<!-- -->

-   $f^{\prime}(x)\lt0$ when $-2\lt x \lt 5$
-   $f^{\prime}(x)\gt0$ when $x\lt-2$ and when $x\gt5$

Graph A\
![Graph A increases to the point (negative 2, 4), then decreases until the point (5, negative 1), and then increases thereafter.](../../../assets/cemc/calculus-and-vectors/ecebeb88-q1-grapha.png)

Graph B\
![Graph B increases to the point (negative 2, 4), then decreases to the point (5, negative 1), and then increases thereafter.](../../../assets/cemc/calculus-and-vectors/ca89f043-q1-graphb.png)

Graph C\
![Graph C increases to the point (negative 2, 4), then decreases to the point (5, negative 1), and then continues to decrease thereafter.](../../../assets/cemc/calculus-and-vectors/1dc940ae-q1-graphc.png)

Graph D\
![Graph D decreases to the point (negative 2, 4), then decreases along a different slope to the point (5, negative 1), and then increases thereafter.](../../../assets/cemc/calculus-and-vectors/b821a5bb-q1-graphd.png)

#### Answer—Version 1

Graphs A and B satisfy the conditions. Graphs C and D do not.

#### Feedback—Version 1

Graph A and Graph B satisfy both properties:

<!-- -->

-   $f^{\prime}(x)\lt0$ when $-2\lt x \lt 5$
-   $f^{\prime}(x)\gt0$ when $x\lt-2$ and when $x\gt5$

### Question 01—Version 2

Consider the four graphs shown below. For each graph, determine if satisfies the following conditions:

<!-- -->

-   $f^{\prime}(x)\lt0$ for all $x$ except $x=3$, and
-   $f(3)=-3$

Graph A\
![A line going through the points (0, 3) and (1, 0). There is an open circle at (3, negative 6) and a closed circle at (3, negative 3).](../../../assets/cemc/calculus-and-vectors/86d2c5ed-q1-graphav2.png)

Graph B\
![y equals negative 2 for x less than 3. y equals negative 1 for x greater than 3. There is a closed circle at (3, negative 3).](../../../assets/cemc/calculus-and-vectors/8e4926d3-q1-graphbv2.png)

Graph C\
![A line going through the origin and the point (1, negative 2). It ends with an open circle at (3, negative 6). There is another line with a closed circle at (3, negative 3) and this line goes through (6, negative 6).](../../../assets/cemc/calculus-and-vectors/02bb6898-q1-graphcv2.png)

Graph D\
![A decreasing cubic function with turning point at approximately (3, negative 3).](../../../assets/cemc/calculus-and-vectors/9dda5f2b-q1-graphdv2.png)

#### Answer—Version 2

Graphs A, C, and D satisfy the conditions. Graph B does not.

#### Feedback—Version 2

Graph A, Graph C, and Graph D satisfy both properties:

<!-- -->

-   $f^{\prime}(x)\lt0$ for all $x$ except $x=3$, and
-   $f(3)=-3$

### Question 02

Consider the graphs shown below. Which graph satisfies the following conditions:

<!-- -->

-   $f''(x) \gt 0$ when $x \lt 2$
-   $f'' \lt 0$ when $x \gt 2$
-   $f'(2) =2$
-   $f(2)=2$

Graph A\
![A positive cubic function going through approximately the points (negative 2, 0); (0, 5); (2, 2); (3,0); and (5, 0). Turning points occur at approximately (0, 5) and (4, negative 1).](../../../assets/cemc/calculus-and-vectors/bb55de50-q2-grapha.png)

Graph B\
![A negative cubic function going through approximately the points (negative 1, 0); (0, negative 1); (1,0); (2, 2); and (6, 0). Turning points occur at approximately (0, negative 1) and (4, 5).](../../../assets/cemc/calculus-and-vectors/dcce6cfc-q2-graphb.png)

Graph C\
![A negative cubic function going through approximately the points (negative 1, 0); (0, negative 3); (2, 0); and (5, 0). Turning points occur at approximately (0, negative 2) and (4, 3).](../../../assets/cemc/calculus-and-vectors/10050906-q2-graphc.png)

??? success "Answer"

    Graph B satisfies the conditions.

    **Feedback**

    Recall that if $f^{\prime \prime}(x) \gt 0$ at $x=a$ then the graph of $f(x)$ is concave up at $x=a$, and if $f^{\prime \prime}(x) \lt 0$ at $x=a$, then the graph of $f(x)$ is concave down at $x=a$.

    Also, if $f' \gt 0$ at $x=a$ then the tangent to the graph at $x=a$ has a positive slope, and if $f' \lt 0$ at $x=a$, then the tangent to the graph at $x=a$ has a negative slope.

    Only Graph B satisfies all four conditions.

### Question 03—Version 1

Let $f(x)=x^2+2 x-3$ and consider the statements given below.

Select **all** statements that are true of $f(x)$ over the interval $-2 \leq x \leq 3$.

<!-- -->

i.  $f(x)$ is always increasing.
ii. $f(x)$ is always decreasing.
iii. $f(x)$ has a local minimum.
iv. $f(x)$ has a local maximum.
v.  $f(x)$ is concave down.
vi. $f(x)$ is concave up.
vii. $f(x)$ has an inflection point.

#### Answer—Version 1

iv\. $f(x)$ has a local minimum and vi. $f(x)$ is concave up.

#### Feedback—Version 1

The function $f(x)=x^2+2 x-3$ has first derivative $f^{\prime}(x)=2 x+2$ and second derivative $f^{\prime \prime}(x)=2$.

From the first derivative, we have the following:

<!-- -->

-   $f^{\prime}(x)=0$ at $x=-1$,
-   $f^{\prime}(x)\lt0$ when $x\lt-1$, and
-   $f^{\prime}(x)\gt0$ when $x\gt-1$.

The second derivative satisfies $f^{\prime\prime}(x)\gt0$ for all $x$.

Using the properties below, we can determine which statements are satisfied.

<!-- -->

1.  A function is increasing where its first derivative is positive and decreasing where its first derivative is negative.
2.  Any local extreme of a polynomial must occur at a critical point where $f^{\prime}(x)=0$. This critical point corresponds to a local minimum if the slope changes from negative to positive at this point, and is a local maximum if the slope changes from positive to negative at this point.
3.  A function is concave up where its second derivative is positive, and concave down where its second derivative is negative.
4.  A point of inflection occurs where $f(x)$ is continuous and the concavity of $f(x)$ changes.

Therefore, on the interval $-2 \leq x \leq 3$:

<!-- -->

-   $f(x)$ has a local minimum, and
-   $f(x)$ is concave up.

These answers can be confirmed by looking at the following graph of $f(x)=x^2+2 x-3$. The function is in blue, with the interval $-2 \leq x \leq 3$ highlighted in red.

![A parabola opening up with x-intercepts at negative 3 and 1. The vertex is at the point (negative 1, negative 4). The end points of the function in the interval are at the points (negative 2, negative 3) and (3, 12).](../../../assets/cemc/calculus-and-vectors/6126d90e-q3-feedback.png)

### Question 03—Version 2

Consider the four statements given below and select **all** statements that are true of the function $f(x)=\dfrac{2}{x-4}$.

<!-- -->

i.  $\displaystyle\lim_{x \rightarrow 4} f(x) \rightarrow \infty$.
ii. $f'(x)\lt0$ for all $x$ in the domain of $f(x)$.
iii. $f(x)$ is concave down when $x \lt 4$ and $f(x)$ is concave up when $x \gt 4$.
iv. $f(x)$ has no $y$-intercept.

#### Answer—Version 2

ii\. $f'(x)\lt0$ for all $x$ in the domain of $f(x)$ and iii. $f(x)$ is concave down when $x \lt 4$ and $f(x)$ is concave up when $x \gt 4$.

#### Feedback—Version 2

Only the statements highlighted in green below are true:

<!-- -->

1.  $\displaystyle\lim_{x \rightarrow 4} f(x) \rightarrow \infty$.\
    $\displaystyle\lim_{x \rightarrow 4} f(x) \rightarrow \infty$ if and only if the function approaches $\infty$ as $x$ approaches $4$ from both the left and right side.\
    Therefore, the above statement is false.
2.  $f'(x)\lt0$ for all $x$ in the domain of $f(x)$.\
    The function $f(x)=\dfrac{2}{x-4}$ has first derivative $f^{\prime}(x)=-\dfrac{2}{(x-4)^2}$.\
    Therefore, the above statement is true.
3.  $f(x)$ is concave down when $x \lt 4$ and $f(x)$ is concave up when $x \gt 4$.\
    The function $f(x)$ will be concave up when its second derivative is positive $f^{\prime\prime}(x)\gt0$, and the function will be concave down when its second derivative is negative $f^{\prime\prime}(x)\lt0$.\
    The function $f(x)=\dfrac{2}{x-4}$ has second derivative $f^{\prime \prime}(x)=\dfrac{4}{(x-4)^3}$.\
    Therefore, the above statement is true.
4.  $f(x)$ has no $y$-intercept.\
    A $y$-intercept will occur at $x=0$. Since $f(x)=\dfrac{2}{x-4}$ is defined at $x=0$, $f(x)$ will have a $y$-intecept.\
    Therefore, the above statement is false.

Verify your answers with the graph of $f(x)=\dfrac{2}{x-4}$ shown below.

![A positive rational function with vertical asymptote at x equals 4 and horizontal asymptote at y equals 0.](../../../assets/cemc/calculus-and-vectors/b2fb0f50-q3-feedbackv2.png)

### Question 04

Given that a function $f(x)$ has first derivative given by $f^{\prime}(x)=(x+2)(x-1)(x+1)$ for all $x$, determine the number of critical points and turning points.

??? success "Answer"

    The graph of $f(x)$ has $3$ critical point(s) and $3$ turning point(s).

    **Feedback**

    Critical points of a function occur where the first derivative is zero or does not exist. Since $f'(x)$ is defined for all $x$, the critical points of $f'(x)$ occur when $f^{\prime}(x)=0$. The function $f'(x)$ has three distinct roots and therefore $f(x)$ has three critical points. These critical points occur at $x=-2$, $x=-1$, and $x=1$.

    A critical point of $f(x)$ is also a turning point if the sign of the first derivative changes at that point. Using the formula for $f'(x)$ we create the following table:

    |   |   |   |   |
    | --- | --- | --- | --- |
    | $x \lt -2$ | $-2 \lt x \lt -1$ | $-1 \lt x \lt 1$ | $x \gt 1$ |
    | - | + | - | + |

    Since the sign of $f'(x)$ changes at each of the three critical points, $f(x)$ has three turning points.

    Therefore, $f(x)$ has $3$ critical points and $3$ turning points.

    The graphs of $f'(x)$ and $f(x)$ are shown below.

    $f'(x)$\
    ![A positive cubic function going through approximately the points (negative 2, 0); (negative 1, 0); (0,negative 2); and (1, 0). Turning points occur at approximately (negative 1.5, 1) and (1, negative 2).](../../../assets/cemc/calculus-and-vectors/080f05bc-q4-feedback1.png)

    $f(x)$\
    ![A positive quartic function with turning points at approximately (negative 2, 0.5); (negative 1, 1) and (1, negative 1.5).](../../../assets/cemc/calculus-and-vectors/5e78e68d-q4-feedback2.png)

## 02.

<div class="applet" style="aspect-ratio: 806 / 600"><iframe src="https://www.geogebra.org/material/iframe/id/ymd2cryn/width/806/height/600/border/FFFFFF/sfsb/true/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/ymd2cryn)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/ymd2cryn](https://ggbm.at/ymd2cryn)</small>

## Exercises

1.  Suppose $f$ is a function satisfying the following conditions:

    <!-- -->

    -   $\displaystyle \lim_{x \to 3^+} f(x) \to \infty, \lim_{x \to 3^-} f(x) \to -\infty, \lim_{x \to \infty} f(x) = 2, \lim_{x \to -\infty} f(x) = -1$
    -   $f(0) = -3$
    -   $\begin{cases} f'(x) \lt 0 &\text{ if } x \neq 3 \\ f''(x) \gt 0 &\text{ if } x \gt 3 \\ f''(x) \lt 0 &\text{ if } x \lt 3 \end{cases}$

    Draw a possible graph of $f(x)$ with all asymptotes and intercepts clearly labeled.

2.  ![Positive at a, negative at g, turning point at b, d, changes concavity at c, e, f; a above all other points, g below all other points](../../../assets/cemc/calculus-and-vectors/0dc0fb2d-exercise2.png) Use the graph to the right to determine the following information about the function $f(x)$, on the closed interval $[a, g]$:

    <!-- -->

    a.  The intervals on which the function is increasing.
    b.  The intervals on which the function is decreasing.
    c.  The location of all local maximums and minimums.
    d.  The location of the absolute maximum and minimum over $[a, g]$.
    e.  The intervals on which the function is concave upward.
    f.  The intervals on which the function is concave downward.
    g.  The location of all points of inflection.

3.  Let $f(x) = \dfrac{x^2 - 4x}{(x + 4)^2}$, then $f'(x) = \dfrac{4(3x - 4)}{(x + 4)^3}$ and $f''(x) = -\dfrac{24(x - 4)}{(x + 4)^4}$.

    <!-- -->

    a.  Find the domain of $f$.

    b.  Find the coordinates of the $x$- and $y$- intercepts.

    c.  Determine the equations of any horizontal asymptotes of $f(x)$. Determine whether $f$ approaches each asymptote from above or below.

    d.  Determine the equations of any vertical asymptotes of $f(x)$ and the behaviour of $f$ as it approaches each asymptote.

    e.  The function $f$ has critical points $x = -4$ and $x = \frac{4}{3}$. Explain.

    f.  Fill in the sign of each factor of $f'(x)$ on the indicated intervals and thereby, determine the sign of $f'(x)$. Use this to determine where $f(x)$ is increasing/decreasing.

        |   |   |   |   |
        | --- | --- | --- | --- |
        |   | $(-\infty, -4)$ | $\left( -4, \frac{4}{3} \right)$ | $\left( \frac{4}{3}, \infty \right)$ |
        | $3x - 4$ |   |   |   |
        | $(x + 4)^3$ |   |   |   |
        | $f'(x)$ |   |   |   |
        | $f(x)$ |   |   |   |

    g.  Determine the location of any local maximum and minimum values.

    h.  Fill in the sign of each factor of $f''(x)$ on the indicated intervals and thereby determine the sign of $f''(x)$. Use this to determine where $f(x)$ is concave upwards/concave downwards.

        |   |   |   |   |
        | --- | --- | --- | --- |
        |   | $(-\infty, -4)$ | $\left( -4, 4 \right)$ | $\left( 4, \infty \right)$ |
        | $-24(x - 4)$ |   |   |   |
        | $(x + 4)^4$ |   |   |   |
        | $f''(x)$ |   |   |   |
        | $f(x)$ |   |   |   |

    i.  Determine the locations of any inflection points of $f(x)$.

    j.  Sketch the graph of $y = f(x)$ using all of the above information.

4.  Let $f(x) = \dfrac{x^2 - 2}{x^4}$, then $f'(x) = -2 \left( \dfrac{x^2 - 4}{x^5} \right)$ and $f''(x) = 2\left( \dfrac{3x^2 - 20}{x^6} \right)$. Determine the following:

    <!-- -->

    a.  the domain of $f$,
    b.  the $x$-intercept(s) and the $y$-intercept, if they exist,
    c.  all discontinuities of $f$, the equations of any vertical asymptotes $x = a$, and the corresponding limits $\displaystyle \lim_{x \to a^+} f(x)$ and $\displaystyle \lim_{x \to a^-} f(x)$,
    d.  the equations of any horizontal asymptotes of $f$, and whether $f$ approaches each asymptote from above or below,
    e.  all critical points of $f$, each classified as a maximum, minimum, or neither,
    f.  the $x$-coordinate(s) of any inflection point(s) of $f$.

5.  Sketch the graph of $f(x) = x^4 - 6x^2 - 27$.

6.  Sketch the graph of $y = x^3 - x^2 - x + 1$ on the interval $[-2, 3]$.

7.  Sketch the graph of $y = 4x^{\frac{1}{3}} + x^{\frac{4}{3}}$.

8.  Sketch the graph of $y = \dfrac{x^2 + 2x + 1}{x - 1}$.

??? success "Answers"

    1.  A possible graph is\
        ![(6/(x-3))-2 for x less than 3, (1/(x-3))+2 for x greater than 3, HA y=-1,2, VA x=3](../../../assets/cemc/calculus-and-vectors/bf95921a-answer1.png)

    2.  <!-- -->

        a.  $(b, d)$
        b.  $(a, b), (d, f), (f, g)$
        c.  Local maximum at $x = d$, local minimum at $x = b$
        d.  Absolute maximum at $x = a$, absolute minimum at $x = g$ (and $x = b$)
        e.  $(a, c), (e, f)$
        f.  $(c, e), (f, g)$
        g.  Points of inflection at $x = c, e, f$

    3.  <!-- -->

        a.  $\{x \mid x \neq 4 \}$

        b.  $x$-intercepts: $(0, 0), (4, 0)$\
            $y$-intercept: $(0, 0)$

        c.  Horizontal asymptote at $y = 1$; $f$ approaches from above as $x \to \infty$, $f$ approaches from below as $x \to -\infty$.

        d.  Vertical asymptote at $x = -4$; $f$ goes to $\infty$ as it approaches asymptote from both the left and the right.

        e.  &nbsp;

            |   |   |   |   |
            | --- | --- | --- | --- |
            |   | $(-\infty, -4)$ | $\left( -4, \frac{4}{3} \right)$ | $\left( \frac{4}{3}, \infty \right)$ |
            | $3x - 4$ | Negative | Positive | Positive |
            | $(x + 4)^3$ | Negative | Negative | Positive |
            | $f'(x)$ | Positive | Negative | Positive |
            | $f(x)$ | Increasing | Decreasing | Increasing |

            $f$ is increasing on $(-\infty, -4), \left( \frac{4}{3}, \infty \right)$; decreasing on $\left( -4, \frac{4}{3} \right)$.

        f.  No local maximum; local minimum at $\left(\frac{4}{3}, -\frac{1}{8} \right)$

        g.  &nbsp;

            |   |   |   |   |
            | --- | --- | --- | --- |
            |   | $(-\infty, -4)$ | $\left( -4, 4 \right)$ | $\left( 4, \infty \right)$ |
            | $-24(x - 4)$ | Positive | Positive | Negative |
            | $(x + 4)^4$ | Positive | Positive | Positive |
            | $f''(x)$ | Positive | Positive | Negative |
            | $f(x)$ | Concave upwards | Concave upwards | Concave downwards |

            $f(x)$ is concave upwards on $(-\infty, -4), (-4, 4)$; concave downwards on $(4, \infty)$

        h.  Point of inflection at $(4, 0)$

        i.  ![Graph of function with characteristics described in parts a-h](../../../assets/cemc/calculus-and-vectors/ebd61144-answer3i.png)

    4.  <!-- -->

        a.  $\{ x \mid x \neq 0 \}$
        b.  No $y$-intercept; $x$-intercepts at $(-\sqrt{2}, 0), (\sqrt{2}, 0)$
        c.  Vertical asymptote at $x = 0$; $f$ approaches $-\infty$ as $x \to 0^-$ and $x \to 0^+$
        d.  Horizontal asymptote $y = 0$; $f$ approaches $y = 0$ from above as $x \to \infty$ and as $x \to -\infty$
        e.  The critical points of $f$ are at $x = 0, \pm 2$; $f$ is undefined at $x = 0$ so the critical point is neither a max nor a min; $f$ has local maximums at $x = \pm 2$
        f.  $f$ has inflection points at $x = \pm \dfrac{2\sqrt{15}}{3}$

    5.  ![Quartic opening up, turning points (+- sqrt(3),-36), (0, -27), zeros (+- 3,0), inflection points (+- 1, -32)](../../../assets/cemc/calculus-and-vectors/cc2b7d87-answer5.png)

    6.  ![Cubic, positive leading coefficient, turning points (-1/3,32/27), (1, 0), zeros (+- 1,0), inflection points (1/3,16/27)](../../../assets/cemc/calculus-and-vectors/b762d50f-answer-solution6.png)

    7.  ![Turning point (-1,-3), inflection point (2,3(16)^(1/3)), tangent vertical at (0,0), zero at (-4,0)](../../../assets/cemc/calculus-and-vectors/43cf6ba6-answer7.png)

    8.  ![Turning points (3,8),(-1,0), y-intercept (0,-1); OA y=x+3, VA x=1, positive for x less than 1, not positive for x less than 1](../../../assets/cemc/calculus-and-vectors/5fd921b0-answer-solution8.png)

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  By inspection of the graph,

        <!-- -->

        a.  the function is increasing on the interval $(b, d)$,
        b.  the function is decreasing on the intervals $(a, b), (d, f), (f, g)$
        c.  the function has a local maximum at $x = d$ and a local minimum at $x = b$,
        d.  the function attains its absolute maximum value at $x = a$ and its absolute minimum value at $x = g$ (and $x = b$),
        e.  the function is concave upward on $(a, c), (e, f)$,
        f.  the function is concave downward on $(c, e), (f, g)$,
        g.  the inflection points are at $x = c, e, f$.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  The denominator of $f$ is zero when $x = 0$, so the domain of $f$ is $D_f: \{ x \mid x \neq 0, x \in \mathbb{R} \}$.

        b.  Since $f$ is undefined when $x = 0$, $f$ does not have a $y$-intercept. For $x \neq 0$,

            $$
            \begin{align*} 0 &= \dfrac{x^2 - 2}{x^4} \\ 0 &= x^2 - 2 \\ 2 &= x^2 \\ x &= \pm \sqrt{2} \end{align*}
            $$

            Therefore, $f$ has $y$-intercepts at $\left( \pm \sqrt{2}, 0 \right)$.

        c.  $f$ is discontinuous at $x = 0$; since its numerator is not zero at $x = 0$, the discontinuity is infinite and hence $f$ has a vertical asymptote at $x = 0$. Evaluating the left and right hand limits and noting that $x^2 - 2 \lt 0$ for values of $x$ close to $0$,

            $$
            \lim_{x \to 0^-} f(x) = \lim_{x \to 0^-} \frac{x^2 - 2}{x^4} = \frac{-2}{0} \to -\infty
            $$

            $$
            \lim_{x \to 0^+} f(x) = \lim_{x \to 0^+} \frac{x^2 - 2}{x^4} = \frac{-2}{0} \to -\infty
            $$

        d.  To determine horizontal asymptotes, consider the end behaviour of the function.

            $$
            \lim_{x \to -\infty}~f(x) = \lim_{x \to -\infty} \frac{x^2 - 2}{x^4} = \lim_{x \to -\infty} \left( \frac{1}{x^2} - \frac{2}{x^4} \right) = 0 - 0 = 0
            $$

            $$
            \lim_{x \to \infty}~f(x) = \lim_{x \to \infty} \frac{x^2 - 2}{x^4} = \lim_{x \to \infty} \left( \frac{1}{x^2} - \frac{2}{x^4} \right) = 0 - 0 = 0
            $$

            Thus, $f$ has horizontal asymptote $y = 0$. Since $\dfrac{x^2 - 2}{x^4} \gt 0$ for $x \gt 2$, $f$ approaches $y = 0$ from above as $x \to \infty$, and similarly for $x \to -\infty$.

        e.  First determine the critical points of $f(x)$. $f$ has an infinite discontinuity at $x = 0$. Setting $f'(x) = 0$,

            $$
            \begin{align*} f'(x) &= -2 \left( \frac{x^2 - 4}{x^5} \right) \\ &= 0 \\ x^2 - 4 &= 0 & x \neq 0 \\ (x - 2)(x + 2) &= 0 \\ x &= \pm 2 \end{align*}
            $$

            Thus, the critical points of $f$ are $x = 0, \pm 2$. This gives the following table:

            |   |   |   |   |   |
            | --- | --- | --- | --- | --- |
            |   | $(-\infty, -2)$ | $\left( -2, 0 \right)$ | $\left( 0, 2 \right)$ | $\left( 2, \infty \right)$ |
            | $-2(x^2 - 4)$ | Negative | Positive | Positive | Negative |
            | $x^5$ | Negative | Negative | Positive | Positive |
            | $f'(x)$ | Positive | Negative | Positive | Negative |
            | $f(x)$ | Increasing | Decreasing | Increasing | Decreasing |

            Therefore, $f(x)$ is increasing on $(-\infty, -2)$ and $(0, 2)$; $f(x)$ is decreasing on $(-2, 0)$ and $(2, \infty)$.

        f.  Setting $f''(x) = 0$ and solving (noting that $f''(0)$ is undefined and thus excluding $x = 0$),

            $$
            \begin{align*} f''(x) &= 2 \left( \frac{3x^2 - 20}{x^6} \right) \\ &= 0 \\ 3x^2 - 20 &= 0 & x \neq 0 \\ x &= \pm \frac{2\sqrt{15}}{3} \end{align*}
            $$

            Constructing a table of intervals and evaluating $f''(x)$ at test points,

            |   |   |   |   |   |
            | --- | --- | --- | --- | --- |
            |   | $\left( -\infty, -\frac{2\sqrt{15}}{3} \right)$ | $\left( -\frac{2\sqrt{15}}{3}, 0 \right)$ | $\left( 0, \frac{2\sqrt{15}}{3} \right)$ | $\left( \frac{2\sqrt{15}}{3}, \infty \right)$ |
            | $2(3x^2 - 20)$ | Positive | Negative | Negative | Positive |
            | $x^6$ | Positive | Positive | Positive | Positive |
            | $f''(x)$ | Positive | Negative | Negative | Positive |

            Therefore, $f$ has inflection points at $x = \pm \frac{2\sqrt{15}}{3}$, since $f$ is continuous and $f''$ exists and changes sign at these points.

    5.  There is no solution provided for this question.

    6.  Since $f(x) = x^3 - x^2 - x + 1$ (a polynomial), its domain is $\mathbb{R}$.

        The $y$-intercept is $f(0) = (0)^3 - (0)^2 - (0) + 1 = 1$, with coordinates $(0, 1)$.

        The $x$-intercept(s) occur when

        $$
        \begin{align*} x^3 - x^2 - x + 1 &= 0 \\ x^2(x - 1) - (x - 1) &= 0 \\ (x^2 - 1)(x - 1) &= 0 \\ x &= \pm 1 \end{align*}
        $$

        So the $x$-intercepts have coordinates $(\pm 1, 0)$.

        Since $f$ is a polynomial, $f$ has no vertical or horizontal asymptotes.

        To determine intervals of increase and decrease, take the first derivative and solve for the critical points. Doing so, we obtain $f'(x) = 3x^2 - 2x - 1$, which is also a polynomial and defined for all $x$, so all critical points occur only when $f'(x) = 0$.

        $$
        \begin{align*} 3x^2 - 2x - 1 &= 0 \\ (3x + 1)(x - 1) &= 0 \\ x &= -\tfrac{1}{3}, 1 \end{align*}
        $$

        The critical points occur when $x = -\frac{1}{3}, 1$; setting up an interval table,

        |   |   |   |   |
        | --- | --- | --- | --- |
        |   | $\left( -2, -\frac{1}{3} \right)$ | $\left( -\frac{1}{3}, 1 \right)$ | $\left( 1, 3 \right)$ |
        | $(3x + 1)$ | Negative | Positive | Positive |
        | $(x - 1)$ | Negative | Negative | Positive |
        | $f'(x)$ | Positive | Negative | Positive |
        | $f(x)$ | Increasing | Decreasing | Increasing |

        Therefore, $f$ is increasing on $\left( -2, -\frac{1}{3} \right), (1, 3)$, decreasing on $\left( -\frac{1}{3}, 1 \right)$. There is a local maximum at $x = -\frac{1}{3}$ and a local minimum at $x = 1$. The coordinates of the local maximum are $\left( -\frac{1}{3}, f\left( -\frac{1}{3} \right) \right) = \left( -\frac{1}{3}, \frac{32}{27} \right)$, and the coordinates of the local minimum are $\left( 1, f(1) \right) = (1, 0)$.

        To determine the intervals of concavity, find the second derivative and solve for its critical points. Doing so, $f''(x) = 3x - 2$; setting it equal to $0$, gives $x = \frac{1}{3}$; there are no points where it is undefined so this is the only critical point. Constructing an interval table,

        |   |   |   |
        | --- | --- | --- |
        |   | $\left( -\infty, \frac{1}{3} \right)$ | $\left( \frac{1}{3}, \infty \right)$ |
        | $(3x - 2)$ | Negative | Positive |
        | $f''(x)$ | Negative | Positive |
        | $f(x)$ | Concave downward | Concave upward |

        Therefore, $f$ has a point of inflection at $x = \frac{1}{3}$. The coordinates of the point of inflection are $\left( \frac{1}{3}, f\left( \frac{1}{3} \right) \right) = \left( \frac{1}{3}, \frac{16}{27} \right)$.

        Using the above analyses gives the following as a possible sketch of $f(x)$: ![Graph of function as described in solution](../../../assets/cemc/calculus-and-vectors/b762d50f-answer-solution6.png)

    7.  There is no solution provided for this question.

    8.  $f(x) = \dfrac{x^2 + 2x + 1}{x - 1}$ is undefined at $x = 1$, so its domain is $\{ x \mid x \neq 1, x \in \mathbb{R} \}$.

        The $y$-intercept is $f(0) = \dfrac{0^2 + 2(0) + 1}{0 - 1} = -1$, with coordinates $(0, -1)$.

        The $x$-intercept(s) occur when

        $$
        \begin{align*} \frac{x^2 + 2x + 1}{x - 1} &= 0 \\ x^2 + 2x + 1 &= 0 & x \neq 1 \\ (x + 1)^2 &= 0 \\ x &= -1 \end{align*}
        $$

        So, the $x$-intercept has coordinates $(\pm -1, 0)$.

        Note that the numerator of $f$ is not zero but its denominator is when $x = 1$, so $f$ will have a vertical asymptote at $x = 1$. Taking the left and right hand limits to determine the behaviour near the asymptote,

        $$
        \lim_{x \to 1^-} \frac{x^2 + 2x + 1}{x - 1} \to -\infty
        $$

        since $x^2 + 2x + 1 \gt 0, x - 1 \lt 0$ for $x \lt 1$, and

        $$
        \lim_{x \to 1^+} \frac{x^2 + 2x + 1}{x - 1} \to +\infty
        $$

        since $x^2 + 2x + 1 \gt 0, x - 1 \gt 0$ for $x \gt 1$.

        The degree of the numerator of $f(x)$ is one greater than the degree of its denominator, so

        $$
        \lim_{x \to \infty} \frac{x^2 + 2x + 1}{x - 1} = \lim_{x \to \infty} \frac{ 1 + \tfrac{2}{x} + \tfrac{1}{x^2} }{ \tfrac{1}{x} - \tfrac{1}{x^2} } \to \frac{1}{0^+} \to \infty
        $$

        and

        $$
        \lim_{x \to -\infty} \frac{x^2 + 2x + 1}{x - 1} = \lim_{x \to -\infty} \frac{ 1 + \tfrac{2}{x} + \tfrac{1}{x^2} }{ \tfrac{1}{x} - \tfrac{1}{x^2} } \to \frac{1}{0^-} \to -\infty
        $$

        However, there will be an oblique asymptote, which can be determined by performing long division and noting the remainder term:

        |   |   |   |   |   |   |   |
        | --- | --- | --- | --- | --- | --- | --- |
        |   |   |   |   | $x$ | $+$ | $3$ |
        | $x - 1$ |   | $x^2$ | $+$ | $2x$ | $+$ | $1$ |
        |   | $-$ | $(x^2$ | $-$ | $x)$ |   |   |
        |   |   |   |   | $3x$ | $+$ | $1$ |
        |   |   |   | $-$ | $(3x$ | $-$ | $3)$ |
        |   |   |   |   |   |   | $4$ |

        so $f(x) = \dfrac{4}{x + 1} + (x + 3)$. Thus, $f(x)$ has an oblique asymptote at $y = x + 3$.

        To determine intervals of increase and decrease, take the first derivative and solve for the critical points. Doing so, we obtain

        $$
        \begin{align*} f'(x) &= \frac{(x - 1)(2x + 2) - (x^2 + 2x + 1)(1)}{(x - 1)^2} \\ &= \frac{(2x^2 + 2) - (x^2 + 2x + 1)}{(x - 1)^2} \\ &= \frac{x^2 - 2x - 3}{(x - 1)^2} \end{align*}
        $$

        Setting $f'(x) = 0$,

        $$
        \begin{align*} \frac{x^2 - 2x - 3}{(x - 1)^2} &= 0 \\ x^2 - 2x - 3 &= 0 \\ (x - 3)(x + 1) &= 0 \\ x &= -1, 3 \end{align*}
        $$

        Also, since $f'(x)$ is undefined at $x = 1$, $x = 1$ is another critical point. The critical points are thus $x = \pm 1, 3$; setting up an interval table,

        |   |   |   |   |   |
        | --- | --- | --- | --- | --- |
        |   | $\left( -\infty, -1 \right)$ | $\left( -1, 1 \right)$ | $\left( 1, 3 \right)$ | $\left( 3, \infty \right)$ |
        | $(x - 3)$ | Negative | Negative | Negative | Positive |
        | $(x + 1)$ | Negative | Positive | Positive | Positive |
        | $(x - 1)^2$ | Positive | Positive | Positive | Positive |
        | $f'(x)$ | Positive | Negative | Negative | Positive |
        | $f(x)$ | Increasing | Decreasing | Decreasing | Increasing |

        Therefore, $f$ is increasing on $\left( -\infty, -1 \right), (3, \infty)$ and decreasing on $\left( -1, 1 \right), (1, 3)$. There is a local maximum at $x = -1$ and a local minimum at $x = 3$. The coordinates of the local maximum are $\left( -1, f\left( 1 \right) \right) = \left( -1, 0 \right)$, and the coordinates of the local minimum are $\left( 3, f(3) \right) = (3, 8)$.

        To determine the intervals of concavity, find the second derivative and its critical points. We see that $f''(x) \neq 0$ for all $x$, and is undefined at $x = 1$. Therefore, $x = 1$ is the only critical point. Setting up an interval table,

        |   |   |   |
        | --- | --- | --- |
        |   | $\left( -\infty, 1 \right)$ | $\left( 1, \infty \right)$ |
        | $8$ | Positive | Positive |
        | $(x - 1)^3$ | Negative | Positive |
        | $f''(x)$ | Negative | Positive |
        | $f(x)$ | Concave downward | Concave upward |

        Since $f$ is undefined at its critical point, there can be no point of inflection.

        Using the above analyses gives the following as a possible sketch of $f(x)$: ![Graph of function as described in solution](../../../assets/cemc/calculus-and-vectors/5fd921b0-answer-solution8.png)
