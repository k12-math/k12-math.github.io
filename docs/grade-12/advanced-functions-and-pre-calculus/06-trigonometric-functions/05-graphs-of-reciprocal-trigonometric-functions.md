---
title: "Graphs of Reciprocal Trigonometric Functions"
source: "https://courseware.cemc.uwaterloo.ca/8/36/assignments/272"
course: "Advanced Functions and Pre-Calculus"
---

# Graphs of Reciprocal Trigonometric Functions

## Lesson Part 1

### Introduction

To sketch the reciprocal trigonometric functions, we could use a table of values approach as we did with primary trigonometric ratios in a previous module.

We also employed a table of values approach when we sketched $y = x^2$, $y = \sqrt{x}$, $y = 2^x$, $y = \lvert x \rvert$, and $y = \dfrac{1}{x}$, earlier in this course.

However, for the reciprocal function $y=\dfrac{1}{x}$, we provided a second approach.

We will review this second approach and we will generalize it in this module to sketch the three reciprocal trigonometric functions.

| Primary Trigonometric Functions | Reciprocal Trigonometric Functions |
| --- | --- |
| $y=\sin(x)$ | $y=\csc(x)=\dfrac{1}{\sin(x)}$ |
| $y=\cos(x)$ | $y=\sec(x)=\dfrac{1}{\cos(x)}$ |
| $y=\tan(x)$ | $y=\cot(x)=\dfrac{1}{\tan(x)}$ |

### Sketching the Reciprocal Function

We will first review the method that we used for sketching the graph of the reciprocal function $f(x) = \dfrac{1}{x}$.

**Step 1:** Sketch the line $g(x) = x$ or $y=x$. In general, given $f(x) = \dfrac{1}{g(x)}$, we graph the denominator function $y = g(x)$.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/6d5f34a7-reciprocal_function_1.png)

**Step 2:** Second, we look for points that were on both the function and the reciprocal function.

When $g(x) = \pm 1$, $f(x) = \dfrac{1}{g(x)} = \pm 1$. In this example, this occurs when $x = \pm 1$. The points $(1,1)$ and $(-1,-1)$ are on both $g(x) = x$ and $f(x) = \dfrac{1}{x}$. Plot these two points.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/7a4204f4-reciprocal_function_2.png)

**Step 3:** Next, we looked for values of $x$ such that $g(x)=0$.

If $g(x)=0$, $f(x) = \dfrac{1}{g(x)}$ is undefined. For $g(x)=x$, $g(x)=0$ when $x=0$. So in this case, we draw a vertical asymptote along the $y$-axis, which is the line $x=0$.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/8ddf3d33-reciprocal_function_3.png)

Then, we have to look at what happens for specific values of $x$.

**Step 4:** As values of $x$ go from $1$ to $+ \infty$, $g(x)$, the denominator function, approaches $\infty$ and so $f(x) = \dfrac{1}{g(x)}$ gets closer and closer to zero, the $x$-axis, from above.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/8d394e0b-reciprocal_function_4.png)

**Step 5:** Similary, as values of $x$ go from $-1$ to $- \infty$, $g(x)$, the denominator function, approaches $- \infty$ and so $f(x) = \dfrac{1}{g(x)}$ gets closer and closer to zero, the $x$-axis, from below.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/0144cc7d-reciprocal_function_5.png)

**Step 6:** There is a horizontal asymptote along the $x$-axis. Draw in the horizontal asymptote.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/584ee7fe-reciprocal_function_6.png)

**Step 7:** As values of $x$ start from $-1$ and approach $0$ from the left, $g(x)$, the denominator function, approaches $0$ from below and so $f(x) = \dfrac{1}{g(x)}$ approaches $- \infty$.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/b3189813-reciprocal_function_7.png)

**Step 8:** As values of $x$ start from $1$ and approach $0$ from the right, $g(x)$, the denominator function, approaches $0$ from above and so $f(x) = \dfrac{1}{g(x)}$ approaches $\infty$. This completes the sketch.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/8be221e4-reciprocal_function_8.png)

The following are general steps for sketching $f(x) = \dfrac{1}{g(x)}$:

<!-- -->

1.  Sketch the denominator function $y = g(x)$.
2.  Identify the values of $x$ where $g(x) = 1$ or $g(x) = -1$. At these points $f(x) = g(x)$. That is, these points are on both $f(x)$ and $g(x)$. These points are called fixed points or static points.
3.  Identify the $x$-intercepts of $g(x)$. At these points, $f(x)$ is undefined. There will be vertical asymptotes for these values of $x$.
4.  If required, determine what happens to the reciprocal function as $x$ approaches the vertical asymptotes from the left and from the right.
5.  If required, determine the end behaviour of $f(x)$.

## Lesson Part 2

### Sketching $y = \csc(x)$ from the graph of $y = \sin(x)$

Let's employ this method, and sketch the graph of $y = \csc(x)$, $0 \leq x \leq 2\pi$

**Step 1:** Since $\csc(x) = \dfrac{1}{\sin(x)}$, sketch $y = \sin(x)$, $0 \leq x \leq 2\pi$.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/ed32fc32-sketch_csc_1.png)

**Step 2:** Identify the points which are on the graphs of both $y = \sin(x)$ and $y = \csc(x)$. We want the values of $x$ for which $\sin(x) = 1$ or $\sin(x) = -1$. For $0 \lt x \leq 2\pi$, $\sin\left(\dfrac{\pi}{2}\right) = 1$ and $\sin\left(\dfrac{3\pi}{2}\right) = -1$. The points $\left( \dfrac{\pi}{2}, 1\right)$ and $\left( \dfrac{3\pi}{2}, -1 \right)$ are on both functions. Plot these points.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/091a0049-sketch_csc_2.png)

**Step 3:** Identify the $x$-intercepts of the denominator function $y = \sin(x)$. At these values of $x$, $y = \csc(x)$ is undefined. In the interval $[0,2\pi]$, $\sin(0)=0$, $\sin(\pi)=0$, and $\sin(2\pi)=0$. So, there will be vertical asymptotes at $x=0$, $x = \pi$, and $x = 2\pi$.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/73289bf3-sketch_csc_3.png)

**Step 4:** Next, determine what happens to the reciprocal function between the asymptotes.

<!-- -->

-   As the value of $x$ moves from $\dfrac{\pi}{2}$ towards $0$, the value of $\sin(x)$ goes from $1$ to $0$. Then the value of the reciprocal goes from $1$ to $\infty$. A little bit of justification here: $1$ divided by a very small number is a very large number.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/bf4ca665-sketch_csc_4.png)

-   As the value of $x$ moves from $\dfrac{\pi}{2}$ towards $1$, the value of $\sin(x)$ goes from $1$ to $0$. Then the value of the reciprocal goes from $1$ to $\infty$. And I won't repeat the justification here.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/5512e03d-sketch_csc_5.png)

-   As the value of $x$ moves from $\dfrac{3\pi}{2}$ towards $\pi$, the value of $\sin(x)$ goes from $-1$ to $0$, approaching $0$ from below. Then the value of the reciprocal goes from $-1$ to $- \infty$. In this case, we can justify it like this: $1$ over the negative of a very small number will turn out to be the negative of a very large number.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/0da07253-sketch_csc_6.png)

-   As the value of $x$ moves from $\dfrac{3\pi}{2}$ towards $2\pi$, the value of $\sin(x)$ goes from $-1$ to $0$, approaching $0$ from below. Then the value of the reciprocal goes from $-1$ to $- \infty$, as before.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/ef7a3594-sketch_csc_7.png)

#### Properties of $y = \csc(x)$

It is straightforward to see that the cosecant function, $y=\csc(x)$, will be periodic and have the same period as the sine function, $y=\sin(x)$.

For the cosecant function, state the $x$ and $y$-intercepts, the period and the equations of any asymptotes, and the domain and range. Give it a try to write down as many of these as you can.

![The graph shows both the sine function and the cosecant function.](../../../assets/cemc/advanced-functions-and-pre-calculus/a7dfdcff-cosecantfunction.png)

There are no $x$-intercepts.

The cosecant function doesn't cross the $y$-axis. So, there is no $y$-intercept.

As mentioned, the period of cosecant function will be the same as the period of the sine function. So, the period of $y = \csc(x)$ is $2\pi$.

The vertical asymptotes occur every $\pi$ units with one of them at $x = 0$. Therefore, the equations of the vertical asymptotes are $x = n \pi, n \in \mathbb{Z}$. There are no horizontal asymptotes.

The domain is any value of $x$ except the values where there are vertical asymptotes. So, the domain is $\left\{ x \mid x \neq n\pi , x \in \mathbb{R} , n \in \mathbb{Z} \right\}$.

No values of $y = \csc(x)$ lie between $-1$ and $1$. So, the range of $y = \csc(x)$ is $\left\{ y \mid y \leq -1 \text{ or } y \geq 1, y \in \mathbb{R} \right\}$. The range can also be written using absolute value notation as $\left\{ y \mid \lvert y \rvert \geq 1 , y \in \mathbb{R} \right\}$.

## Lesson Part 3

### Sketching $y = \sec(x)$ from the graph of $y = \cos(x)$

Sketch the graph of $y = \sec(x)$, $0 \leq x \leq 2\pi$ from its reciprocal function $y = \cos(x)$

**Step 1:** Since $\cos(x) = 1$ when $x = 0$ and $x = 2\pi$, $\sec(x) = 1$ when $x = 0$ and $x = 2\pi$. Since $\cos(x) = -1$ when $x = \pi$, $\sec(x) = -1$ when $x = \pi$. The three points $(0,1)$, $(\pi, -1)$ and $(2\pi, 1)$ are on both $y = \cos(x)$ and $y = \sec(x)$. We plot these three points.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/25d4fa61-sketch_sec_2.png)

**Step 2:** The $x$-intercepts of $y = \cos(x)$ occur when $x = \dfrac{\pi}{2}$ and $x = \dfrac{3\pi}{2}$. The secant function will therefore have vertical asymptotes at $x = \dfrac{\pi}{2}$ and $x = \dfrac{3\pi}{2}$.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/b3b79f63-sketch_sec_3.png)

**Step 3:** Now we look at how the secant function behaves as it approaches each vertical asymptote from either side.

<!-- -->

-   As $x$ moves towards $\dfrac{\pi}{2}$ from the left, $\cos(x)$ goes from $1$ to $0$ and $\sec(x)$ goes from $1$ to $\infty$.
-   As $x$ moves towards $\dfrac{\pi}{2}$ from the right, $\cos(x)$ goes from $-1$ to $0$ and $\sec(x)$ goes from $-1$ to $-\infty$.
-   As $x$ moves towards $\dfrac{3\pi}{2}$ from the left, $\cos(x)$ goes from $-1$ to $0$ and $\sec(x)$ goes from $-1$ to $-\infty$.
-   As $x$ moves towards $\dfrac{3\pi}{2}$ from the right, $\cos(x)$ goes from $1$ to $0$ and $\sec(x)$ goes from $1$ to $\infty$.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/82f932cf-sketch_sec_7.png)

#### Properties of $y = \sec(x)$

It is straightforward to see that the secant function, $y=\sec(x)$, will be periodic and have the same period as the cosine function, $y=\cos(x)$.

For the secant function, state the $x$ and $y$-intercepts, the period and the equations of any asymptotes, and the domain and range.

![The graph shows both the cosine function and the secant function.](../../../assets/cemc/advanced-functions-and-pre-calculus/cefe1d95-secantfunction.png)

There are no $x$-intercepts.

The $y$-intercept of the secant function is $1$ since it crosses the $y$-axis when $x=0$ and $y=1$.

The period of $y = \sec(x)$ is $2\pi$.

Vertical asymptotes occur every $\pi$ units with one at $x = \dfrac{\pi}{2}$. Therefore, the equations of the vertical asymptotes are $x = \dfrac{\pi}{2} + n\pi, n \in \mathbb{Z}$. There are no horizontal asymptotes.

The domain is $\left\{ x \mid x \neq \dfrac{\pi}{2}+n\pi, x \in \mathbb{R}, n \in \mathbb{Z} \right\}$.

As was the case with the cosecant function, no values of $y = \sec(x)$ lie between $-1$ and $1$. So, the range of $y = \sec(x)$ is $\left\{ y \mid y \leq -1 \text{ or } y \geq 1, y \in \mathbb{R} \right\}$. The range can also be written using absolute value notation $\left\{ y \mid \lvert y \rvert \geq 1, y \in \mathbb{R} \right\}$.

### Check Your Understanding A and B

These questions are not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 4

### Sketching $y = \cot(x)$ from the graph of $y = \tan(x)$

Sketch the graph of $y = \cot(x)$, $0 \leq x \leq 2\pi$ from its reciprocal function $y = \tan(x)$.

**Step 1:** First, we will identify the static points. Since $\tan(x) = 1$ when $x = \dfrac{\pi}{4}$ and $x = \dfrac{5\pi}{4}$, $\cot(x) = 1$ when $x = \dfrac{\pi}{4}$ and $x = \dfrac{5\pi}{4}$. Since $\tan(x) = -1$ when $x = \dfrac{3\pi}{4}$ and $x = \dfrac{7 \pi}{4}$, $\cot(x) = -1$ when $x = \dfrac{3\pi}{4}$ and $x = \dfrac{7\pi}{4}$. The four points $\left( \dfrac{\pi}{4} , 1 \right)$, $\left( \dfrac{3\pi}{4} , -1 \right)$, $\left( \dfrac{5\pi}{4} , 1 \right)$, and $\left( \dfrac{7\pi}{4} , -1 \right)$ are on both $y = \tan(x)$ and $y = \cot(x)$.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/b3c2c2ad-sketch_cot_2.png)

**Step 2:** The $x$-intercepts of $y = \tan(x)$ occur when $x = 0, x = \pi$, and $x = 2\pi$. The cotangent function will therefore have vertical asymptotes for these values of $x$.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/dd3c8ff3-sketch_cot_3.png)

**Step 3:** The asymptotes of $y = \tan(x) = \dfrac{\sin(x)}{\cos(x)}$ occur when $x = \dfrac{\pi}{2}$ and $x = \dfrac{3\pi}{2}$ since the denominator $\cos(x)$ equals $0$ for these values of $x$. At these same values of $x$, the numerator $\sin(x)$ is either $1$ or $-1$. In the reciprocal $y = \cot(x) = \dfrac{\cos(x)}{\sin(x)}$, for the same values of $x$, the numerator $\cos(x)$ equals $0$ and the denominator $\sin(x)$ is either $1$ or $-1$. In either case, the value of $y = \cot(x)$ is $0$. Therefore, the $x$-intercepts of $y = \cot(x)$ occur when $x = \dfrac{\pi}{2}$ and $x = \dfrac{3\pi}{2}$.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/36ff10c9-sketch_cot_4.png)

**Step 4:** The argument for the behaviour around the asymptotes is similar to the argument around the asymptotes for $y = \csc(x)$ and $y = \sec(x)$, and will not be repeated here.

The final graph of $y=\cot(x)$ is shown for you.

![Within each cycle, as x goes to the left, y goes to positive infinity, and as x goes to the right, y goes to negative infinity.](../../../assets/cemc/advanced-functions-and-pre-calculus/ee23fdc5-sketch_cot_5.png)

#### Properties of $y = \cot(x)$

For the cotangent function, state the $x$ and $y$-intercepts, the period and the equations for any asymptotes, and the domain and range. Again, give it a try now.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/b08988f4-cotangentfunction.png)

In the interval $[0,2\pi]$, the $x$-intercepts are $x = \pm \dfrac{3\pi}{2}, x = \pm \dfrac{\pi}{2}, \text{ and } x=\dfrac{5\pi}{2}$. In general, the $x$-intercepts are $x = \dfrac{\pi}{2} + n\pi$, $n \in \mathbb{Z}$.

There is no $y$-intercept.

The period of $y = \cot(x)$ is $\pi$ because the period of the tangent function is also $\pi$.

There are no horizontal asymptotes. The vertical asymptotes occur every $\pi$ units with one of them at $x = 0$. Therefore, the equations of the vertical asymptotes can be written $x = n\pi, n \in \mathbb{Z}$.

The domain is $\left\{ x \mid x \neq n\pi, x \in \mathbb{R}, n \in \mathbb{Z} \right\}$. The range is $\left\{ y \mid y \in \mathbb{R} \right\}$.

### Check Your Understanding C

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

### Summary

In this module, we have sketched the three functions: $y = \csc(x), y = \sec(x),$ and $y = \cot(x)$.

![Graphs of y=csc(x), y=sec(x), and y=cot(x)](../../../assets/cemc/advanced-functions-and-pre-calculus/9f2dca87-reminder123.png)

We have also looked at properties of each.

In upcoming modules, we will look at transformations of $y = \sin(x)$ and $y = \cos(x)$.

## Exercises

1.  On the same grid, sketch a graph of the following in the restricted domain $-3\pi \leq x \leq 3\pi$:

    <!-- -->

    a.  <!-- -->

        i.  $y = \sin(x)$
        ii. $y = \csc(x)$
        iii. $y = -\tfrac{5}{2}$
        iv. $y = -\tfrac{2}{5}$

    b.  Use your sketch to determine the number of solutions to $\csc(x) = -\tfrac{5}{2}, -3\pi \leq x \leq 3\pi$.

    c.  By using your sketch, show that the solutions to $\csc(x) = -\tfrac{5}{2}$ are the same as the solutions to $\sin(x) = -\tfrac{2}{5}$.

    d.  Verify algebraically that if $\csc(x) = -\tfrac{5}{2}$, then $\sin(x) = -\tfrac{2}{5}$.

2.  Given that $\cot(x) = \dfrac{1}{\tan(x)} = \dfrac{\cos(x)}{\sin(x)}$,

    <!-- -->

    a.  identify the $x$-intercepts of the graph of $y = \cot(x)$,
    b.  identify the vertical asymptotes of the graph of $y = \cot(x)$,

3.  <!-- -->

    a.  Using a sketch, show the solutions to $\sec(x) \geq \csc(x), 0 \leq x \leq 2\pi$.
    b.  State the solutions to part a).

4.  <!-- -->

    a.  Draw a sketch of $y = \cot(x)$ in the domain $-2\pi \leq x \leq 2\pi$.
    b.  On your sketch, draw the graph of $y = 3$.
    c.  On your sketch, show the solutions to $\cot(x) \gt 3, -2\pi \leq x \leq 2\pi$.

5.  State the intervals where the graph of $y = \sec(x), -2\pi \leq x \leq 2\pi$, is increasing.

6.  <!-- -->

    a.  Sketch the graphs of $y = \tan(x)$ and $y = \cot(x)$ for $-\tfrac{\pi}{2} \leq x \leq \pi$.
    b.  Using the letters $A$, $B$, and $C$, label the three intersection points of the two functions graphed in part a).
    c.  Determine the area and perimeter of $\triangle{ABC}$.

??? success "Answers"

    1.  <!-- -->

        a.  ![Graphs of the four functions given in question 1a](../../../assets/cemc/advanced-functions-and-pre-calculus/faa447a8-answer1a.png)
        b.  $6$
        c.  See graph in part a).
        d.  $\csc(x) = \dfrac{1}{\sin(x)} \implies \sin(x) = \dfrac{1}{\csc(x)}$; if $\csc(x) = -\dfrac{5}{2}$, then $\sin(x) = \dfrac{1}{\left( -\frac{5}{2} \right)} = -\dfrac{2}{5}$.

    2.  <!-- -->

        a.  $x = \dfrac{\pi}{2} + k\pi, k \in \mathbb{Z}$
        b.  $x = k\pi, k \in \mathbb{Z}$

    3.  <!-- -->

        a.  The shaded region of the graph contains the solution to $\sec (x) \ge \csc (x)$.\
            ![Graph of sec(x), csc(x), intervals described in part b highlighted](../../../assets/cemc/advanced-functions-and-pre-calculus/009515e8-answer3a.png)
        b.  $x \in \left[ \dfrac{\pi}{4}, \dfrac{\pi}{2} \right) \cup \left( \pi, \dfrac{5\pi}{4} \right] \cup \left( \dfrac{3\pi}{2}, 2\pi \right)$

    4.  <!-- -->

        a.  ![Graph of y=cot(x)](../../../assets/cemc/advanced-functions-and-pre-calculus/4d59a464-answer-solution4a.png)
        b.  ![Graph of y=cot(x) and y=3](../../../assets/cemc/advanced-functions-and-pre-calculus/f2c22757-answer-solution4b.png)
        c.  ![Graph of y=cot(x) and y=3, intervals (-2pi,-5.96), (-pi,-2.82), (0,0.32), (pi,3.46) highlighted](../../../assets/cemc/advanced-functions-and-pre-calculus/980bc862-answer-solution4c.png)

    5.  $x \in \left( -2\pi, -\dfrac{3\pi}{2} \right) \cup \left( -\dfrac{3\pi}{2},-\pi, \right) \cup \left( 0, \dfrac{\pi}{2} \right) \cup \left( \dfrac{\pi}{2},\pi \right)$

    6.  <!-- -->

        a.  ![Graph of y=tan(x), y=cot(x) for -pi/2 = x = pi](../../../assets/cemc/advanced-functions-and-pre-calculus/625c7749-answer-solution6a.png)
        b.  ![Graph from part a with intersection points labelled A, B, C](../../../assets/cemc/advanced-functions-and-pre-calculus/47b71144-answer-solution6b.png)
        c.  area $\triangle ABC =\pi$ units$^2$, perimeter $\triangle ABC =\left(\pi + \sqrt{\pi^2 + 16}\right)$ units

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  The $x$-intercepts of $y = \cot(x) = \dfrac{\cos(x)}{\sin(x)}$ occur when the numerator $\cos(x) = 0$ and the denominator $\sin(x) \neq 0$.

            $\cos(x) = 0$ when $x = \tfrac{\pi}{2} + k\pi, k \in \mathbb{Z}$. Note that $\sin(x)$ is either $1$ or $-1$ for these values; therefore, the $x$-intercepts of $y = \cot(x)$ occur when $x = \tfrac{\pi}{2} + k\pi, k \in \mathbb{Z}$.

        b.  The vertical asymptotes of $y = \cot(x) = \dfrac{\cos(x)}{\sin(x)}$ occur when the denominator $\sin(x) = 0$ and the numerator $\cos(x) \neq 0$.

            $\sin(x) = 0$ when $x = k\pi, k \in \mathbb{Z}$. Note that $\cos(x)$ is either $1$ or $-1$ for these values; therefore, the vertical asymptotes of $y = \cot(x)$ occur when $x = k\pi, k \in \mathbb{Z}$.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  From question 2), the graph of $y = \cot(x)$ will have vertical asymptotes at $x = k\pi, k \in \mathbb{Z}$, and $x$-intercepts at $x = \tfrac{\pi}{2} + k\pi, k \in \mathbb{Z}$.

            The graph will be decreasing between its asymptotes, giving\
            ![Graph of y=cot(x) between -2pi and 2pi](../../../assets/cemc/advanced-functions-and-pre-calculus/4d59a464-answer-solution4a.png)

        b.  ![Graph of y=cot(x) and y=3 between -2pi and 2pi](../../../assets/cemc/advanced-functions-and-pre-calculus/f2c22757-answer-solution4b.png)

        c.  Draw vertical lines through the points of intersection marked in part b). The regions between these lines and the asymptotes are where the graph of $y = \cot(x)$ lies above the line $y = 3$ and hence $\cot(x) \gt 3$.\
            ![Graph of y=cot(x) and y=3 between -2pi and 2pi](../../../assets/cemc/advanced-functions-and-pre-calculus/980bc862-answer-solution4c.png)

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  The graph of $\cot(x)$ can be obtained by placing asymptotes at the zeros of the graph of $\tan(x)$, and zeros at the asymptotes of $\tan(x)$. Furthermore, wherever $\tan(x)$ is increasing and positive, $\cot(x)$ is decreasing and positive; similarly, wherever $\tan(x)$ is increasing and negative, $\cot(x)$ is decreasing and negative. This gives the following:\
            ![Graph of y=tan(x), y=cot(x) for -pi/2 = x = pi](../../../assets/cemc/advanced-functions-and-pre-calculus/625c7749-answer-solution6a.png)

        b.  Label the points of intersection on the diagram from part a) with $A, B, C$ as shown:

            ![Graph from part a with points A, B, C marked; coordinates described in solution](../../../assets/cemc/advanced-functions-and-pre-calculus/47b71144-answer-solution6b.png)

            To solve for $A$, solve $\tan(x) = \cot(x) = 1$ on $-\tfrac{\pi}{2} \leq x \leq \pi$. This occurs when $x = \tfrac{\pi}{4}$. Thus $A~\left( \tfrac{\pi}{4}, 1 \right)$.

            To solve for $B$, solve $\tan(x) = \cot(x) = -1$ on $-\tfrac{\pi}{2} \leq x \leq \tfrac{\pi}{4}$. This occurs when $x = -\tfrac{\pi}{4}$. Thus $B~\left( -\tfrac{\pi}{4}, -1 \right)$.

            To solve for $C$, solve $\tan(x) = \cot(x) = -1$ on $\tfrac{\pi}{4} \leq x \leq \pi$. This occurs when $x = \tfrac{3\pi}{4}$. Thus $C~\left( \tfrac{3\pi}{4}, -1 \right)$.

        c.  ![Graph of from part b of solution with triangle ABC filled in](../../../assets/cemc/advanced-functions-and-pre-calculus/a4f39bfe-solution6c.png)

            **Area:** Using the diagram and the coordinates of the points obtained in part b), the length of the base is

            $$
            BC = \tfrac{3\pi}{4} - \left( -\tfrac{\pi}{4} \right) = \pi
            $$

            and the height is $2$ by inspection. Therefore, the area of $\triangle{ABC}$ is

            $$
            \begin{align*} \dfrac{1}{2}bh &= \dfrac{(BC)(h)}{2} \\ &= \dfrac{2\pi}{2} \\ &= \pi \text{ units}^2 \end{align*}
            $$

            **Perimeter:** Using the coordinates of the points obtained in part b), we calculate the lengths of the sides.

            Using the distance formula,

            $$
            \begin{align*} AB &= \sqrt{ \left( x_{A} - x_{B} \right)^2 + \left( y_{A} - y_{B} \right)^2 } \\ &= \sqrt{ \left( \tfrac{\pi}{4} - \left( -\tfrac{\pi}{4} \right) \right)^2 + \left( 1 - (-1) \right)^2 } \\ &= \sqrt{ \left( \tfrac{\pi}{2} \right)^2 + \left( 2 \right)^2 } \\ &= \sqrt{ \tfrac{\pi^2}{4} + 4 } \\ &= \sqrt{ \tfrac{\pi^2 + 16}{4} } \\ &= \dfrac{\sqrt{\pi^2 + 16}}{2} \end{align*}
            $$

            $BC = \pi$, from the area calculation.

            $AC = AB = \dfrac{\sqrt{\pi^2 + 16}}{2}$ by symmetry.

            Therefore, the perimeter of $\triangle{ABC}$ is

            $$
            AB + BC + AC = \dfrac{\sqrt{\pi^2 + 16}}{2} + \pi + \dfrac{\sqrt{\pi^2 + 16}}{2} = \left(\pi + \sqrt{\pi^2 + 16}\right) \text{ units}
            $$
