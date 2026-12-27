---
title: "Lesson 2: Problem Solving With Slopes, Lengths, and Midpoints"
source: "https://courseware.cemc.uwaterloo.ca/42/143/assignments/1139"
course: "Linear Relations, Analytic Geometry, and Statistics"
---

# Lesson 2: Problem Solving With Slopes, Lengths, and Midpoints

## Let's Start Thinking

### Multiple Tools

Throughout your studies of mathematics you have gathered many tools to help you problem solve. Part of problem solving in math is trying to decide which tool to use and when. If you are working on a construction project, you would never use a saw to hit a nail head. This would be inefficient and frustrating.

[:material-image-outline: Figure: A toolbox full of many tools (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9001/LR7/LR7-02/LR7-02-P1/red-toolbox.jpg){ .figure-link }

<small>Source: Toolbox - macida/E+/Getty Images</small>

In math, when we are working with several equations and concepts to solve a problem, in addition to choosing the right tool, it is also important to ensure we communicate our solution in a well-organized and easy to follow solution so others can understand our thought process. An organized solution also helps if we make a mistake and need to go back to find where an error is made.

In this lesson, we will work with the concepts of slope, midpoint, and length of a line segment to solve various application problems. We will need to use ideas and tools learned in previous lessons as we work through our solutions

!!! abstract "Lesson goals"

    <!-- -->

    -   Solve problems using the concepts of slope, length, and midpoint of a line segment.

## Problem Solving With Lines

### Review

!!! info ""

    In this lesson, we will need to use many of the concepts discussed in previous lessons.

    Before moving forward, take a moment to re-familiarize yourself with the following key ideas, as we will need them to work through the problems asked in this lesson.

**Slope**

<!-- -->

-   Recall that the slope of a line can be calculated using the formula:

    $$
    \begin{align*} m&=\dfrac{\text{rise}}{\text{run}}\\ m&=\dfrac{\Delta y}{\Delta x}\\ m&=\dfrac{y_2-y_1}{x_2-x_1} \end{align*}
    $$

-   Two lines are perpendicular if they have slopes that are negative reciprocals of each other. For example, a line with a slope of $\dfrac{2}{5}$ is perpendicular to a line with a slope of $\dfrac{-5}{2}$.

-   Two lines are parallel if they have the same slope.

**Equation of a Line**

<!-- -->

-   A line can be represented by the equation:

    $$
    y=mx+b
    $$

    where $m$ represents the slope and $b$ represents the $y$-intercept.

**Intersection of Two Lines**

<!-- -->

-   To determine the point of intersection for two lines algebraically, we can use the method of substitution or elimination.

    <!-- -->

    -   The method of substitution involves isolating one variable in terms of the second, and then substituting this expression into the second equation to start solving.
    -   The method of elimination involves ensuring both equations have an $x$ or $y$ coefficient that is equal or opposite to each other, and then eliminating a variable by adding or subtracting the equations so we can start to solve.

**Midpont and Length of a Line Segment**

<!-- -->

-   If we are given a line segment with the endpoints $(x_1,y_1)$ and $(x_2,y_2)$, we can determine the midpoint of the line segment as follows:

    $$
    \left(\dfrac{x_1+x_2}{2},\dfrac{y_1+y_2}{2}\right)
    $$

-   The length of a line segment with the endpoints $(x_1,y_1)$ and $(x_2,y_2)$ can be calculated using the following distance formula:

    $$
    \begin{align*} d&=\sqrt{(\Delta x)^2 +(\Delta y)^2}\\ d&=\sqrt{(x_2-x_1)^2 +(y_2-y_1)^2}\\ \end{align*}
    $$

Let's consider an example.

### Example 1

!!! info ""

    Line A passes through $(6,-2)$ and the midpoint of a line segment with endpoints $(-3,4)$ and $(5,11)$. Determine the equation of Line A in the form $y=mx+b$.

??? success "Solution"

    First, we will consider the strategy we will use to answer this question.

    **Strategy to Solve:**

    <!-- -->

    1.  Determine the midpoint of the line segment with endpoints $(-3,4)$ and $(5,11)$.
    2.  Determine the slope of Line A using the given point $(6,-2)$ and the calculated midpoint.
    3.  Calculate the $y$-intercept of Line A using the calculated slope​ and the given point $(6,-2)$.
    4.  Write the equation of Line A using the slope and $y$-intercept.

    **Step 1: Determine the midpoint of the line segment**

    Using the formula $\left(\dfrac{x_{1}+x_{2}}{2}, \dfrac{y_{1}+y_{2}}{2}\right)$, and $(-3, 4)$ as point one and $(5, 11)$ as point two, we can substitute and simplify to get the midpoint.

    $\begin{aligned}\left(\frac{x_{1}+x_{2}}{2}, \frac{y_{1}+y_{2}}{2}\right) &=\left(\frac{-3+5}{2}, \frac{4+11}{2}\right) \\ &=\left(\frac{2}{2}, \frac{15}{2}\right) \\ &=\left(1, \frac{15}{2}\right) \end{aligned}$

    **Step 2: Determine the slope of Line A using the points $(6,-2)$ and $\left(1,\dfrac{15}{2}\right)$**

    Remember that in the equation $y=mx+b$, $m$ is equal to the slope of the line and $b$ is equal to the $y$-intercept of the line. Now, we know line $A$ passes through the points $(6, -2)$ and $\left(1, \dfrac{15}{2}\right)$. Using these two points, we can calculate the slope of line $A$.

    We will use $(6, -2)$ as point one and $\left(1, \dfrac{15}{2}\right)$ as point two. We know $m\,=\dfrac{\Delta y}{\Delta x}\,=\dfrac{y_2-y_1}{x_2-x_1}$.

    Substitution gives us

    $\begin{aligned} m&\,=\dfrac{\Delta y}{\Delta x}\\ m&\,=\dfrac{y_2-y_1}{x_2-x_1}\\ m&\,=\dfrac{\frac{15}{2}-(-2)}{1-6}\\ \end{aligned}$

    Simplifying, we get

    $\begin{aligned} m&\,=\dfrac{\frac{15}{2}+\frac{4}{2}}{1-6}\\ m&\,=\dfrac{\frac{19}{2}}{-5}\\ m&\,=\dfrac{19}{2}\div(-5)\\ \end{aligned}$

    To divide fractions, we invert and multiply.

    $\begin{aligned} m&\,=\dfrac{19}{2}\times \dfrac{1}{-5}\\ m&\,=-\dfrac{19}{10} \end{aligned}$

    And we get that the slope of line $A$ is equal to $-\dfrac{19}{10}$.

    **Step 3: Calculate the $y$-intercept of Line A using the slope $-\dfrac{19}{10}$, and the point $(6,-2)$**

    Using the slope we just calculated and the given point **$(6,-2)$**, we can substitute into the equation $y=mx+b$ and solve for the $y$-intercept $b$.

    $\begin{aligned} y&\,=mx+b\\ -2&\,=-\dfrac{19}{10}(6)+b\\ -2&\,=-\dfrac{114}{10}+b\\ -2+\dfrac{114}{10}&\,=b\\ -\dfrac{20}{10}+\dfrac{114}{10}&\,=b\\ \dfrac{94}{10}&\,=b\\ \dfrac{47}{5}&\,=b \end{aligned}$

    After substituting and isolating $b$, we calculate the $y$-intercept of line A is equal to **$\dfrac{47}{5}$**.

    **Step 4: Write the equation of Line A using the slope and $y$-intercept**

    Now that we know both the slope and $y$-intercept of line $A$, we can write the equation of the line as $y=-\dfrac{19}{10}x+\dfrac{47}{5}$.

    Let's take a moment to graph the given line segment with endpoints $(-3, 4)$ and $(5, 11)$, and the calculated midpoint $\left(1, \dfrac{15}{2}\right)$.

    ![](../../../assets/cemc/linear-relations-and-analytic-geometry/b6808021-midpoint-and-point-example1-2.svg)

    Let's also graph the point **$(6,-2)$** and line A.

    ![A graph shows a line passing through the point (6, negative 2) and the midpoint we calculated at (1, 15/2)](../../../assets/cemc/linear-relations-and-analytic-geometry/e0159ab9-midpoint-and-point-example1-4.svg)

    We can see that line $A$ does pass through both the midpoint of the line segment and the given point **$(6,-2)$.**

### Check Your Understanding 1

#### Question

Line K passes through point $A(6,8)$ and the midpoint of a line segment with endpoints $B(7,-5)$ and $C(1,5)$. Identify the steps required to find the equation of Line K.

![Line K passes through point A, and the midpoint of points B and C.](../../../assets/cemc/linear-relations-and-analytic-geometry/9df95c22-CYU1_1.png)

<small>Created with [GeoGebra](https://www.geogebra.org/). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

Data List:

<!-- -->

-   $A(6,8)$
-   $B(7,-5)$
-   $C(1,5)$

Choose steps from the following list. Known values can be points from the Data List, or calculated values from a previous step.

<!-- -->

-   Find the midpoint between two known points.
-   Find the slope between two known points.
-   Find the equation of a line through a point with a given slope.

??? success "Answer"

    Here is one possible solution.

    <!-- -->

    1.  Find the midpoint between points $B(7,-5)$ and $C(1,5)$. Call this point $D(4,0)$.
    2.  Find the slope between points $A(6,8)$ and $D(4,0)$. Call this slope $m_{DA}=4$.
    3.  Find the equation of Line K through point $A(6,8)$ with slope $m_{DA}=4$. Line $K$ is $y=4x-16$.

#### Interactive Version

[Equation of a Line Through a Midpoint](https://ggbm.at/k3kaj99j)

### Perpendicular Bisector

!!! info ""

    A line that passes through the midpoint of a line segment at a $90^\circ$ angle is called a **perpendicular bisector.**

The figures below illustrate examples of perpendicular bisectors. In each example, line segment $AB$ is divided into two equal segments by another perpendicular line, which passes through point $Q$.

![](../../../assets/cemc/linear-relations-and-analytic-geometry/59116221-P2-perp_bisector-1.png)

![](../../../assets/cemc/linear-relations-and-analytic-geometry/69cbcc77-P2-perp_bisector-2.png)

![](../../../assets/cemc/linear-relations-and-analytic-geometry/52f11514-P2-perp_bisector-3.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Interactive Version

[Perpendicular Bisector of a Line Segment](https://ggbm.at/znsmgqcs)

!!! info ""

    Any point that lies on the perpendicular bisector is the same distance from either endpoint of the line segment.

### Example 2

!!! info ""

    Determine the equation of the perpendicular bisector of the line segment with endpoints at $A(-15,5)$ and $B(-25,-15)$.

??? success "Solution"

    <!-- -->

    -   First we will calculate the midpoint of line segment $AB$.

        $$
        \begin{align*} \left(\dfrac{x_1+x_2}{2},\dfrac{y_1+y_2}{2}\right)&=\left(\dfrac{-15+(-25)}{2},\dfrac{5+(-15)}{2}\right)\\ &=\left(\dfrac{-40}{2},\dfrac{-10}{2}\right)\\ &=(-20,-5) \end{align*}
        $$

    -   To determine the slope of the perpendicular bisector, we first need to know the slope of the given line segment. Therefore we will calculate the slope of line segment $AB$.

        $$
        \begin{align*} m_{AB}&=\dfrac{\Delta y}{\Delta x}\\ &=\dfrac{y_2-y_1}{x_2-x_1}\\ &=\dfrac{-15-5}{-25-(-15)}\\ &=\dfrac{-20}{-10}\\ &=2 \end{align*}
        $$

        Perpendicular lines have slopes that are negative reciprocals of each other. Therefore, the slope of the perpendicular bisector of line segment $AB$ is the negative reciprocal of $2$, or $-\dfrac{1}{2}$.

    -   The perpendicular bisector passes through the point $(-20,-5)$ and has a slope of $-\dfrac{1}{2}$. Substituting these values into $y=mx+b$ we can determine the $y$-intercept, $b$.

        $$
        \begin{align*} y&=mx+b\\ -5&=-\dfrac{1}{2}(-20)+b\\ -5&=10+b\\ -5-10&=b\\ -15&=b \end{align*}
        $$

    -   Substitute the slope, $m$, and the $y$-intercept, $b$, into $y=mx+b$ to write the equation of the perpendicular bisector.

        $$
        y=-\dfrac{1}{2}x-15
        $$

    -   Using a graph, we can show the perpendicular bisector and the line segment.

    ![The line segment from (negative 25, negative 15) to (negative 15, 5) is shown, along with its perpendicular bisector, the line x + 2y = negative 30](../../../assets/cemc/linear-relations-and-analytic-geometry/8d172951-perpendicular-bisector-example2.svg)

### Check Your Understanding 2

#### Question

Line K is the perpendicular bisector of line segment $AB$ . What steps are required to find the equation of Line K?

![Line K passes through point A, and the midpoint of points B and C.](../../../assets/cemc/linear-relations-and-analytic-geometry/592aa8ef-CYU2_1.png)

<small>Created with [GeoGebra](https://www.geogebra.org/). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

Data List:

<!-- -->

-   $A(0,6)$
-   $B(8,-8)$

Choose steps from the following list. Known values can be points from the Data List, or calculated values from a previous step.

<!-- -->

-   Find the midpoint between two known points.
-   Find the slope between two known points.
-   Find the equation of a line through a point with a known slope.
-   Calculate the negative reciprocal of a known slope.

??? success "Answer"

    Here is one possible solution.

    <!-- -->

    1.  Find the midpoint between points $A(0,6)$ and $B(8,-8)$. Call this point $C(4,-1)$.
    2.  Find the slope between points $A(0,6)$ and $B(8,-8)$. Call this slope $m_{AB}=-\dfrac{7}{4}$.
    3.  Calculate the negative reciprocal of $m_{AB}=-\dfrac{7}{4}$. Call this $m_{\perp AB}=\dfrac{4}{7}$.
    4.  Find the equation of a Line $K$ through point $C(4,-1)$ with slope $m_{\perp AB}=\dfrac{4}{7}$. Line $K$ is $y=\dfrac{4}{7}x-\dfrac{23}{7}$.

#### Interactive Version

[Equation of a Perpendicular Bisector](https://ggbm.at/uvhhyjz8)

### Shortest Distance

!!! info ""

    The **shortest distance** from any point to a line will be the length that is perpendicular to the line.

![Multiple lines are drawn between point G, and a given line which does not contain point G. The shortest of those distances, highlighted here, is perpendicular to the line. The highlighted line meets the original line at point H.](../../../assets/cemc/linear-relations-and-analytic-geometry/60bece76-shortest-distance-graph.svg)

As we can see in the figure, all the dashed lines are not perpendicular to the line shown, and are longer than the shortest distance $GH$. We know this because each of the dashed lines form a hypotenuse of a right triangle. In every right triangle, the hypotenuse is longer than each of the other sides. Thus, the length of $GH$ (the perpendicular distance from $G$ to the line) is less than the length of any possible non-perpendicular dashed line from $G$ to the line.

Let's look at an example that involves the shortest distance from a point to a line.

### Example 3

!!! info ""

    Determine the shortest distance from the point $(-10,10)$ to Line A represented by the equation $-4x+3y=-55$.

??? success "Solution"

    Let's consider the strategy we will use to solve this question. We will need to know the point that lies on the line $-4x+3y=-55$ and forms a perpendicular line segment with the given point $(-10,10)$.

    ![](../../../assets/cemc/linear-relations-and-analytic-geometry/0a3959f1-example3-slide1-strategy-01.svg)

    Therefore, we will use the following strategy.

    **Strategy to Solve:**

    <!-- -->

    1.  Determine the slope of Line A.

        ![Line A is highlighted. m=?](../../../assets/cemc/linear-relations-and-analytic-geometry/fa0aca47-example3-slide1-strategy-02.svg)

    2.  Determine the negative reciprocal of Line $A$'s slope, which is the value of the slope of a line that is perpendicular to Line $A$.

        ![Line A is highlighted. m=?. Perpendicular slope=?](../../../assets/cemc/linear-relations-and-analytic-geometry/ea2023fd-example3-slide1-strategy-03.svg)

    3.  Using the negative reciprocal of Line A's slope, determine the equation of the line that is perpendicular to Line A and passes through the point $(-10,10)$.

        ![A line is drawn through (negative 10, 10), perpendicular to Line A](../../../assets/cemc/linear-relations-and-analytic-geometry/43067d5a-example3-slide1-strategy-04.svg)

    4.  Determine the point of intersection of the two lines. This will be the end point of the line segment drawn from our given point to the given line.

        ![The point of intersection is highlighted](../../../assets/cemc/linear-relations-and-analytic-geometry/2d235d23-example3-slide1-strategy-05.svg)

    5.  Calculate the length of the line segment with endpoints $(-10,10)$ and the point of intersection.

        ![A line segment between (negative 10, 10) and the point of intersection is highlighted.](../../../assets/cemc/linear-relations-and-analytic-geometry/691aa075-example3-slide1-strategy-06.svg)

    **Step 1:** Determine the slope of Line $A$

    To determine the slope, we can rearrange the given equation into the form $y=mx+b$, where $m$ represents the slope of the line and $b$ represents the $y$-intercept. Given the equation of line $A$ is $-4x+3y=-55$, we can use inverse operations and isolate for $y$ in terms of $x$.

    $\begin{aligned}-4 x+3 y &=-55 \\ 3 y &=4 x-55 \\ y &=\frac{4}{3} x-\frac{55}{3} \end{aligned}$

    Therefore, the slope of Line A is $\dfrac{4}{3}$.

    **Step 2:** Determine the slope of a line perpendicular to Line $A$

    $m_A=\dfrac{4}{3}$

    We need the negative reciprocal of $\dfrac{4}{3}$. We know this is $-\dfrac{3}{4}$. Therefore, $m_{\perp A}=-\dfrac{3}{4}$.

    !!! info ""

        We can use the notation $m_{\perp A}$ to represent the slope of a line perpendicular to Line A.

    **Step 3:** Determine the equation of the line that is perpendicular to Line $A$ and passes through the point $(-10,10)$

    We know the slope of this line is equal to $-\dfrac{3}{4}$. But we still need to determine the $y$-intercept. We can calculate this by substituting $m=-\dfrac{3}{4}$, $x=-10$, and $y=10$ into $y=mx+b$.

    This gives us $10=-\dfrac{3}{4}(-10)+b$, leaving us with $b$, or the $y$-intercept, as our only unknown. Working through the calculations to solve for $b$:

    $\begin{aligned} y &=m x+b \\ y &=-\frac{3}{4} x+b \\ 10 &=-\frac{3}{4}(-10)+b \\ 10 &=\frac{30}{4}+b \\ 10-\frac{30}{4} &=b \\ \end{aligned}$

    Simplify and reduce, remembering to use common denominators when subtracting fractions.

    $\begin{aligned} \frac{40}{4}-\frac{30}{4} &=b \\ \frac{10}{4} &=b \\ \frac{5}{2} &=b \end{aligned}$

    Now we have a slope of $-\dfrac{3}{4}$ and a $y$-intercept of $\dfrac{5}{2}$. Therefore, the equation of the line perpendicular to Line $A$ passing through the point $(-10,10)$ is

    $y=-\dfrac{3}{4}x+\dfrac{5}{2}$

    We can graph both line $A$ and the perpendicular line to confirm our calculations.

    ![The given line negative 4x + 3y = negative 55, and the perpendicular line that we calculated, y= negative 3/4 x + 5/2, are plotted on a graph.](../../../assets/cemc/linear-relations-and-analytic-geometry/60dd497b-example3-shortest-distance-1.svg)

    **Step 4:** Determine the point of intersection of the two lines

    Remember, we need the intersection point because it will be the second end point on our line segment with the other end point at $(-10,10)$. We will begin by labeling our equations:

    $$
    \begin{align} -4 x+3 y &=-55 \tag{1}\\ y &=-\dfrac{3}{4} x+\dfrac{5}{2} \tag{2} \end{align}
    $$

    Because Equation $(2)$ already has $y$ isolated, we will use the method of substitution to solve for the point of intersection.

    Substituting Equation $(2)$ into Equation $(1)$:

    $\begin{aligned}-4 x+3\left(-\frac{3}{4} x+\frac{5}{2}\right) &=-55 \\-4 x-\frac{9}{4} x+\frac{15}{2} &=-55 \\-\frac{16}{4} x-\frac{9}{4} x &=-\frac{220}{4}-\frac{30}{4} \\-\frac{25}{4} x &=-\frac{250}{4} \\ 25 x &=250 \\ x &=10 \end{aligned}$

    Now we know the $x$-coordinate of the intersection point is equal to $10$. We can substitute this value into either Equation $(1)$ or Equation $(2)$ to solve for the $y$-coordinate. We will use Equation $(2)$ for our solution.

    $\begin{aligned} y &=-\frac{3}{4} x+\frac{5}{2} \\ y &=-\frac{3}{4}(10)+\frac{5}{2} \\ y &=-\frac{30}{4}+\frac{10}{4} \\ y &=-\frac{20}{4} \\ y &=-5 \end{aligned}$

    Because we used Equation $(2)$ to calculate the value of our second unknown, $y$, in this case, we will now use Equation $(1)$ to verify that the point of intersection, $(10,-5)$, is correct by checking to make sure the left side of the equation is equal to the right side.

    $\begin{aligned} \text{LS} &=-4 x+3 y \\ &=-4(10)+3(-5) \\ &=-40-15 \\ &=-55 \end{aligned}$

    $\begin{aligned} \text{RS} &=-55 \end{aligned}$

    $\begin{aligned} \text{LS} &=\text{RS} \end{aligned}$

    Therefore, the point of intersection is $(10,-5)$. Now we know the line segment we need to find the length of has endpoints $(-10,10)$ and $(10,-5)$.

    **Step 5:** Calculate the length of the line segment with endpoints $(-10,10)$ and $(10,-5)$

    To calculate the length, we can use the distance formula. Substituting our end points, we get

    $\begin{aligned} d &=\sqrt{(\Delta x)^{2}+(\Delta y)^{2}} \\ &=\sqrt{\left(x_{2}-x_{1}\right)^{2}+\left(y_{2}-y_{1}\right)^{2}} \\ &=\sqrt{(10-(-10))^{2}+(-5-10)^{2}} \\ &=\sqrt{(20)^{2}+(-15)^{2}} \\ &=\sqrt{400+225} \\ &=\sqrt{625} \\ &=25 \end{aligned}$

    Therefore, the shortest distance from the point $(-10,10)$ to Line $A$ is $25$ units.

    Let's take a moment to look at a graphical representation of our solution. First, we can plot the point $(-10,10)$ and graph the line $-4x+3y=-55$.

    ![](../../../assets/cemc/linear-relations-and-analytic-geometry/4c846bdc-example3-shortest-distance-2.svg)

    Next, we will plot the perpendicular line to line $A$ that passes through the point $(-10,10)$, or $y=-\dfrac{3}{4}x+\dfrac{5}{2}$.

    ![](../../../assets/cemc/linear-relations-and-analytic-geometry/a8e4a996-example3-shortest-distance-3.svg)

    We will label the point of intersection at $(10,-5)$.

    ![](../../../assets/cemc/linear-relations-and-analytic-geometry/50e87238-example3-shortest-distance-4.svg)

    Lastly, we can show the line segment from $(-10,10)$ to ‌$(10,-5)$. We calculated that the length of this line segment is $25$ units.

    ![](../../../assets/cemc/linear-relations-and-analytic-geometry/60de538e-example3-shortest-distance-5.svg)

## Problem Solving With Triangles

### Collinear or Non-Collinear

If points lie on the same line, they are said to be collinear.

![Three points, A, B, and C, all lie on the same line.](../../../assets/cemc/linear-relations-and-analytic-geometry/9132e858-collinear-vs-noncollinear-1.svg)

If three points do not lie on the same line, they will form a triangle, and are non-collinear.

![Three points, A, B, and C, do not all fall on the same line. They form a triangle.](../../../assets/cemc/linear-relations-and-analytic-geometry/cb09113a-collinear-vs-noncollinear-2.svg)

### Example 4

!!! info ""

    <!-- -->

    a.  Show that the points $A(-4,3)$, $B(2,-2)$, and $C(-1,1)$ are not collinear.
    b.  Determine the perimeter of the triangle that the points form. State your answer rounded to the nearest hundredth.

#### Solution — Part A

To determine if points are collinear, we can check for equal slopes. For example, we can compare the slope of $AB$ to $AC$. If the slopes are the same, the points lie on the same line, if the slopes are different, the points are not collinear.

**Determine slope using points** $A(-4,3)$ **and** $B(2,-2)$:

$$
\begin{align*} m_{AB}&=\dfrac{\Delta y}{\Delta x}\\ &=\dfrac{y_2-y_1}{x_2-x_1}\\ &=\dfrac{-2-3}{2-(-4)}\\ &=\dfrac{-5}{6} \end{align*}
$$

**Determine slope using points $A(-4,3)$ **and** $C(-1,1)$:**

$$
\begin{align*} m_{AC}&=\dfrac{\Delta y}{\Delta x}\\ &=\dfrac{y_2-y_1}{x_2-x_1}\\ &=\dfrac{1-3}{-1-(-4)}\\ &=\dfrac{-2}{3} \end{align*}
$$

$m_{AB}\ne m_{AC}$, therefore, the points $A(-4,3)$, $B(2,-2)$, and $C(-1,1)$ are not collinear.

We can use graphing technology to confirm our algebra showing these points are not collinear.

**![The lines through AC, BC, and AB are non-collinear.](../../../assets/cemc/linear-relations-and-analytic-geometry/ad460aa6-example4-noncollinear.svg)**

#### Solution — Part B

To calculate the perimeter of the triangle formed by the points $A(-4,3)$, $B(2,-2)$, and $C(-1,1)$, we will need to determine the distance between each pair of points, and then sum the lengths. We will round to two decimal places in our final answer, as stated in the question.

**Length of $AB$** **using points** $A(-4,3)$ **and** $B(2,-2)$:

$$
\begin{align*} d_{AB}&=\sqrt{(\Delta x)^2 +(\Delta y)^2}\\ &=\sqrt{(x_2-x_1)^2 +(y_2-y_1)^2}\\ &=\sqrt{(2-(-4))^2 +(-2-3)^2}\\ &=\sqrt{(6)^2 +(-5)^2}\\ &=\sqrt{36 +25}\\ &=\sqrt{61}\\ &\approx 7.8102 \end{align*}
$$

**Length of $BC$** **using points** $B(2,-2)$ **and** $C(-1,1)$:

$$
\begin{align*} d_{BC}&=\sqrt{(\Delta x)^2 +(\Delta y)^2}\\ &=\sqrt{(x_2-x_1)^2 +(y_2-y_1)^2}\\ &=\sqrt{(-1-2)^2 +(1-(-2))^2}\\ &=\sqrt{(-3)^2 +(3)^2}\\ &=\sqrt{9 +9}\\ &=\sqrt{18}\\ &\approx 4.2426 \end{align*}
$$

**Length of $AC$** **using points $A(-4,3)$ **and** $C(-1,1)$:**

$$
\begin{align*} d_{AC}&=\sqrt{(\Delta x)^2 +(\Delta y)^2}\\ &=\sqrt{(x_2-x_1)^2 +(y_2-y_1)^2}\\ &=\sqrt{(-1-(-4))^2 +(1-3)^2}\\ &=\sqrt{(3)^2 +(-2)^2}\\ &=\sqrt{9 +4}\\ &=\sqrt{13}\\ &\approx 3.6056 \end{align*}
$$

The perimeter of the triangle formed by the points $A(-4,3)$, $B(2,-2)$, and $C(-1,1)$ can be calculated as follows:

$$
\begin{align*} P&=d_{AB}+d_{BC}+d_{AC}\\ &=7.8102+4.2426+3.6056\\ &=15.66 \end{align*}
$$

The perimeter of the triangle is approximately **$15.66$** units**.**

Let's consider another example involving triangles.

### Example 5

!!! info ""

    Points $D(-30,10)$, $E(-10,-10)$, and $F(8,2)$ are the vertices of a triangle as shown.

    ![](../../../assets/cemc/linear-relations-and-analytic-geometry/cf1f8b71-example5-triangle-noncollinear-1.svg)

    The midpoint of $DE$ is $P$ and the midpoint of $DF$ is $Q$.

    Show that $PQ=\dfrac{1}{2}EF$, and that $PQ$ is parallel to $EF$.

??? success "Solution"

    To start this question, we will determine the midpoints $P$ and $Q$.

    **Determine midpoint** $P$

    Using the point ${D(-30,10)}$, which we'll use as $(x_1,y_1)$, and point ${E(-10,-10)}$, which we'll use as $(x_2,y_2)$, we calculate

    $\begin{aligned} &\left(\frac{x_{1}+x_{2}}{2}, \frac{y_{1}+y_{2}}{2}\right) \\ =&\left(\frac{{-30}+({-10})}{2}, \frac{{10}+({-10})}{2}\right) \\ =&\left(\frac{-40}{2}, \frac{0}{2}\right) \\ =&(-20,0) \end{aligned}$

    Therefore, the midpoint $P$ is $(-20,0)$.

    **Determine midpoint** $Q$

    Using ${D(-30,10)}$ again as $(x_1,y_1)$, and ${F(8,2)}$ as $(x_2,y_2)$, we calculate

    $\begin{aligned} &\left(\frac{x_{1}+x_{2}}{2}, \frac{y_{1}+y_{2}}{2}\right) \\ =&\left(\frac{{-30}+{8}}{2}, \frac{{10}+{2}}{2}\right) \\ =&\left(\frac{-22}{2}, \frac{12}{2}\right) \\ =&(-11,6) \end{aligned}$

    Therefore, the midpoint $Q$ is $(-11,6)$.

    We will use the distance formula to show that the length of $PQ$ is half of the length of $EF$. We now know the midpoints $P(-20,0)$ and $Q(-11,6)$.

    Determine length of line segment $PQ$ and line segment $EF$.

    Using the points $P$ and $Q$, we calculate

    $\begin{aligned} d_{P Q} &=\sqrt{(\Delta x)^{2}+(\Delta y)^{2}} \\ &=\sqrt{(-11-(-20))^{2}+(6-0)^{2}} \\ &=\sqrt{(9)^{2}+(6)^{2}} \\ &=\sqrt{81+36} \\ &=\sqrt{117} \end{aligned}$

    The length of $PQ$ is equal to $\sqrt{117}$.

    Using the points $E$ and $F$, we calculate

    $\begin{aligned} d_{E F} &=\sqrt{(\Delta x)^{2}+(\Delta y)^{2}} \\ &=\sqrt{(8-(-10))^{2}+(2-(-10))^{2}} \\ &=\sqrt{(18)^{2}+(12)^{2}} \\ &=\sqrt{324+144} \\ &=\sqrt{468} \end{aligned}$

    The length of $EF$ is equal to $\sqrt{468}$.

    If we use a calculator to evaluate $\sqrt{117}=10.816\ldots$ and $\dfrac{1}{2}\sqrt{468}=10.816\ldots$, we can see that these values are equivalent. Therefore, we have shown that $PQ$ is equal to $\dfrac{1}{2}\times EF$.

    Next, we want to show that $PQ$ is parallel to $EF$. Remember, parallel lines have the same slope. We will calculate the slope of each line segment to see if they are equivalent.

    Recall that $P(-20,0)$ and $Q(-11,6)$. We know slope equals $\dfrac{\Delta y}{\Delta x}$. Substituting in the points $P$ and $Q$, we calculate

    $\begin{aligned} m_{P Q} &=\frac{\Delta y}{\Delta x} \\ &=\frac{6-0}{-11-(-20)} \\ &=\frac{6}{9} \\ &=\frac{2}{3} \end{aligned}$

    Completing the slope calculation again using the points $E$ and $F$, we find

    $\begin{aligned} m_{E F} &=\frac{\Delta y}{\Delta x} \\ &=\frac{2-(-10)}{8-(-10)} \\ &=\frac{12}{18} \\ &=\frac{2}{3} \end{aligned}$

    Therefore, $m_{PQ}=m_{EF}=\dfrac{2}{3}$, and the line segments $PQ$ and $EF$ are parallel.

    Using graphing technology, we can show our solution visually.

    ![The points D (negative 30, 10), E (negative 10, negative 10), and F (8, 2) form the vertices of a triangle on a graph. The segment joining the midpoints of DE and DF is parallel to EF, and has half the length.](../../../assets/cemc/linear-relations-and-analytic-geometry/acd15bc4-example5-triangle-noncollinear-2.svg)

    In fact, what we have shown in this example is true for all triangles and is known as the midsegment theorem.

    !!! info ""

        Midsegment Theorem

        When a line segment is drawn from the midpoints of two sides in any triangle, that line segment will be half the length of, and parallel to, the third side of the triangle.

### Altitude

!!! info ""

    An **altitude** of a triangle is a line segment through a vertex and perpendicular to a line containing the base (the opposite side of the triangle).

    Three altitudes exist for every triangle.

The figures below illustrate examples of altitudes. In each example, triangle $ABC$ is shown with an altitude drawn from vertex $A$ to the line containing $BC$.

![Notice that the altitude is inside the triangle](../../../assets/cemc/linear-relations-and-analytic-geometry/45cbe587-P3-altitude-1.png)

![Notice that the altitude is inside the triangle](../../../assets/cemc/linear-relations-and-analytic-geometry/a6da0906-P3-altitude-2.png)

![Notice that the altitude is outside the triangle](../../../assets/cemc/linear-relations-and-analytic-geometry/34f969d1-P3-altitude-3.png)

![Notice that the altitude is outside the triangle](../../../assets/cemc/linear-relations-and-analytic-geometry/b3f5aa43-P3-altitude-4.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Interactive Version

[Altitude of a Triangle](https://ggbm.at/txzk82ad)

!!! info ""

    We often refer to the altitude of a triangle as its height.

    Sometimes, the altitude of an obtuse triangle is located outside the triangle.

### Example 6

!!! info ""

    Determine the area of an acute triangle with vertices at $A(-8,6)$, $C(-2,-6)$, and $E(10,10)$ as shown.

    ![](../../../assets/cemc/linear-relations-and-analytic-geometry/622ca4f4-altitude-sequence-1.svg)

??? success "Solution"

    For our solution, we will use the line segment $AC$ as the base of our triangle, and determine an altitude through vertex $E$ to this base. Note that we could choose a different line segment as the base and still calculate the same area.

    <!-- -->

    -   Begin by calculating the slope of side $AC$:

        $$
        \begin{align*} m_{AC}&=\dfrac{\Delta y}{\Delta x}\\ &=\dfrac{y_2-y_1}{x_2-x_1}\\ &=\dfrac{-6-6}{-2-(-8)}\\ &=\dfrac{-12}{6}\\ &=-2 \end{align*}
        $$

    -   Determine the equation of the line that lies along the line segment $AC$:

        <!-- -->

        -   Using point $A(-8,6)$ and $m=-2$, determine the value of $b$:

            $$
            \begin{align*} y&=mx+b\\ 6&=-2(-8)+b\\ 6&=16+b\\ 6-16&=b\\ -10&=b \end{align*}
            $$

        -   The equation of the line that lies along the line segment $AC$ is $y=-2x-10$:

            ![](../../../assets/cemc/linear-relations-and-analytic-geometry/306fc7d5-altitude-sequence-2.svg)

        -   We know the slope perpendicular to $m_{AC}$ is the negative reciprocal of $-2$. Therefore the slope of the altitude through $E$ is $\dfrac{1}{2}$.

    -   Next we will need the equation of the altitude line.

        <!-- -->

        -   Using point $E(10,10)$ and $m=\dfrac{1}{2}$, determine the value of $b$:

            $$
            \begin{align*} y&=mx+b\\ 10&=\dfrac{1}{2}(10)+b\\ 10&=5+b\\ 10-5&=b\\ 5&=b \end{align*}
            $$

        -   The equation of the altitude line is $y=\dfrac{1}{2}x+5$:

            ![The line y = 1/2 x plus 5 is is the altitude of the triangle through vertex E](../../../assets/cemc/linear-relations-and-analytic-geometry/ef65bf44-altitude-sequence-3.svg)

    -   Determine the intersection point between $y=\dfrac{1}{2}x+5$ and $y=-2x-10$:

        $$
        \begin{align*} y&=\dfrac{1}{2}x+5 \tag{1}\\ y&=-2x-10 \tag{2} \end{align*}
        $$

        <!-- -->

        -   Using the method of substitution, substitute Equation $(2)$ into Equation $(1)$ to solve for $x$:

            $$
            \begin{align*} -2x-10&=\dfrac{1}{2}x+5\\ -2x-\dfrac{1}{2}x&=10+5\\ -\dfrac{5}{2}x&=15\\ -5x&=30\\ x&=-6 \end{align*}
            $$

        -   Substitute $x=-6$ into Equation $(2)$ to solve for $y$:

            $$
            \begin{align*} y&=-2x-10\\ y&=-2(-6)-10\\ y&=12-10\\ y&=2 \end{align*}
            $$

        -   The altitude intersects line segment $AC$ at the point $(-6,2)$:

            ![](../../../assets/cemc/linear-relations-and-analytic-geometry/80392649-altitude-sequence-4.svg)

    -   Determine the height of the triangle, or the length of the line segment with endpoints $E(10,10)$ and $(-6,2)$:

        $$
        \begin{align*} d&=\sqrt{(\Delta x)^2 +(\Delta y)^2}\\ &=\sqrt{(x_2-x_1)^2 +(y_2-y_1)^2}\\ &=\sqrt{(10-(-6))^2 +(10-2)^2}\\ &=\sqrt{(16)^2 +(8)^2}\\ &=\sqrt{256 +64}\\ &=\sqrt{320}\\ &\approx17.89 \end{align*}
        $$

        The height of the triangle is approximately $17.89$ units.

    -   Now we will determine the length of the base, $AC$:

        $$
        \begin{align*} d_{AC}&=\sqrt{(\Delta x)^2 +(\Delta y)^2}\\ &=\sqrt{(x_2-x_1)^2 +(y_2-y_1)^2}\\ &=\sqrt{(-2-(-8))^2 +(-6-6)^2}\\ &=\sqrt{(6)^2 +(-12)^2}\\ &=\sqrt{36 +144}\\ &=\sqrt{180}\\ &\approx13.42 \end{align*}
        $$

        The base of the triangle is approximately $13.42$ units.

    -   Finally, we determine the area of the triangle:

        $$
        \begin{align*} A&=\dfrac{bh}{2}\\ &=\dfrac{(13.42)(17.89)}{2}\\ &=120.0419\\ &\approx120 \end{align*}
        $$

        Therefore, the area of the triangle is approximately $120$ square units.

### Check Your Understanding 3

#### Question

What steps are required to calculate the area of $\triangle ABC$?

![](../../../assets/cemc/linear-relations-and-analytic-geometry/fd8d35b6-CYU3_1.png)

<small>Created with [GeoGebra](https://www.geogebra.org/). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

Data List:

<!-- -->

-   $A(6,-10)$
-   $B(-8,-4)$
-   $C(4,8)$

Choose steps from the following list. Known values can be points from the Data List, or calculated values from a previous step.

<!-- -->

-   Find the midpoint between two known points.
-   Find the slope between two known points.
-   Find the equation of a line through a point with a known slope.
-   Calculate the negative reciprocal of a known slope.
-   Find the **area** of a triangle from a known base length and a known altitude.
-   Find the length of a line segment between two known points.
-   Find the intersection point of two lines with known equations.

??? success "Answer"

    Here is one possible solution.

    <!-- -->

    1.  Find the slope between points $A(6,-10)$ and $B(-8,-4)$. Call this slope $m_{AB}=-\dfrac{3}{7}$.
    2.  Find the equation of a Line $D$ through point $A(6,-10)$ with slope $m_{AB}=-\dfrac{3}{7}$. Line $D$ is $y=-\dfrac{3}{7}x-\dfrac{52}{7}$.
    3.  Calculate the negative reciprocal of $m_{AB}=-\dfrac{3}{7}$. Call this $m_{\perp AB}=\dfrac{7}{3}$.
    4.  Find the equation of a Line $E$ through point $C(4,8)$ with slope $m_{\perp AB}=\dfrac{7}{3}$. Line $E$ is $y=\dfrac{7}{3}x-\dfrac{4}{3}$.
    5.  Find the intersection point of lines $D$ and $E$. Call this point $F(-2.21,-6.48)$.
    6.  Find the length of $CF$. $CF=15.76$.
    7.  Find the length of $AB$. $AB=15.23$.
    8.  Find the **area** of $\triangle ABC$ from base length $AB=15.23$ and altitude $CF=15.76$. $\text{Area}_{\triangle ABC}=120$.

    ![Triangle ABC with altitude CF indicated.](../../../assets/cemc/linear-relations-and-analytic-geometry/9d665063-CYU3_2.png)

#### Interactive Version

[Area of a Triangle](https://ggbm.at/tnnzsccg)

## Wrap-Up

!!! abstract "Lesson summary"

    <!-- -->

    -   In this lesson, we used various strategies to solve problems involving the concepts of slope, length, and midpoint of a line segment. We looked at problems involving lines and triangles.

### Take It With You

Two polygons are similar when all corresponding angles are equal and all corresponding sides are proportional.

**Side-Angle-Side (SAS) Similar Triangles**

For a triangle, the side-angle-side (SAS) similarity rule says that when two pairs of corresponding sides are in the same proportion and the contained angle is equal, the triangles are similar.

![See alternative format for similar triangles image for description.](../../../assets/cemc/linear-relations-and-analytic-geometry/2b7e7181-sas-similar-triangles.svg)

In $\triangle ABC$, $AB=10$ and $AC=8$.

In $\triangle DEF$, $DE=12.5$ and $DF=10$.

In $\triangle GHI$, $GH=15$ and $GI=12$.

$\angle BAC = \angle EDF = \angle HGI$.

<!-- -->

a.  Show that the two triangles formed when a line segment is drawn between the midpoints of two sides in any triangle are similar using the side-angle-side (SAS) similarity rule.
b.  Using the similarity from part a), show that the Midsegment Theorem is true for any triangle.

!!! info ""

    Recall

    The Midsegment Theorem states that when a line segment is drawn between the midpoints of two sides in any triangle, that line segment will be half the length of, and parallel to, the third side of the triangle.

## Extension: Triangle Centres

The study of triangle centres involves calculations of slope, midpoint, and lengths of line segments.

### Centroid of a Triangle

!!! info ""

    A line segment that joins a vertex of a triangle to the midpoint of the opposite side is called a median.

The triangles below illustrate examples of medians. In each triangle, vertex $A$ is joined to the midpoint of its opposite side by a line segment.

![](../../../assets/cemc/linear-relations-and-analytic-geometry/0422d5e5-P5-median-1.png)

![](../../../assets/cemc/linear-relations-and-analytic-geometry/94f38456-P5-median-2.png)

![](../../../assets/cemc/linear-relations-and-analytic-geometry/66323103-P5-median-3.png)

Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

#### Interactive Version

[Median of a Triangle](https://ggbm.at/ryh7zbax)

The point where the three medians of a triangle meet is called the centroid.

The centroid divides each median in the ratio of $1:2$.

The centroid of a triangle is also its centre of mass, or the point where the triangle can be balanced.

The triangles below illustrate examples of centroids. In each triangle, vertices $A$, $B$, and $C$ are joined to their respective opposite sides by a median, and the three medians intersect at a common point.

![](../../../assets/cemc/linear-relations-and-analytic-geometry/71f1213b-P5-centroid-1.png)

![](../../../assets/cemc/linear-relations-and-analytic-geometry/7f588522-P5-centroid-2.png)

![](../../../assets/cemc/linear-relations-and-analytic-geometry/47762fe4-P5-centroid-3.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Interactive Version

[Centroid of a Triangle](https://ggbm.at/v5j9rypw)

### Centroid of a Triangle Example

!!! info ""

    Renshu wishes to hang a triangular-shaped light from the ceiling in his classroom with a cord such that the light is hanging parallel to the ceiling. On a Cartesian Plane, Renshu's triangle can be drawn using the coordinates $A(4,3)$, $B(14,7)$, and $C(6,8)$. Determine the location where the cord should be attached to the triangle.

??? success "Solution"

    <!-- -->

    -   The cord needs to be attached at the triangle's centroid. Recall that the centroid is where the medians intersect, and a median is a line segment drawn from a vertex to the midpoint of the opposite side.
    -   To start, we will find the midpoint of each side and determine the equation of each line that lies along the median. We know each line on a median passes through the vertex opposite the midpoint. This give us two points on the line that we can use to determine the slope, the $y$-intercept and the equation of the line.

    **Midpoint $AB$**

    $$
    \begin{align*} &\,\left(\dfrac{x_1+x_2}{2}, \dfrac{y_1+y_2}{2}\right)\\ =&\,\left(\dfrac{4+14}{2}, \dfrac{3+7}{2}\right)\\ =&\,\left(\dfrac{18}{2}, \dfrac{10}{2}\right)\\ =&\,(9, 5) \end{align*}
    $$

    The midpoint of line segment $AB$ is $(9,5)$.

    ![](../../../assets/cemc/linear-relations-and-analytic-geometry/82d8b13a-centroid-sequence-1.svg)

    Determine the equation of the line that lies along the median through vertex $C$ and midpoint **$AB$**:

    <!-- -->

    -   Calculate the slope using $C(6,8)$ and the midpoint of $AB$ $\left(9,5\right)$:

        $$
        \begin{align*} m&=\dfrac{\Delta y}{\Delta x}\\ &=\dfrac{y_2-y_1}{x_2-x_1}\\ &=\dfrac{5-8}{9-6}\\ &=\dfrac{-3}{3}\\ &=-1 \end{align*}
        $$

    <!-- -->

    -   Use point $C(6,8)$ and $m=-1$ to determine the $y$-intercept, $b$:

        $$
        \begin{align*} y&=mx+b\\ 8&=-1(6)+b\\ 8&=-6+b\\ 14&=b \end{align*}
        $$

    The equation of the line that lies along the median through vertex $C$ and midpoint $AB$ is $y=-x+14$.

    ![](../../../assets/cemc/linear-relations-and-analytic-geometry/e4d23fe2-centroid-sequence-2.svg)

    **Midpoint $BC$**

    $$
    \begin{align*} &\,\left(\dfrac{x_1+x_2}{2},\dfrac{y_1+y_2}{2}\right)\\ =&\,\left(\dfrac{14+6}{2},\dfrac{7+8}{2}\right)\\ =&\,\left(\dfrac{20}{2},\dfrac{15}{2}\right)\\ =&\,\left(10,\dfrac{15}{2}\right) \end{align*}
    $$

    The midpoint of line segment $BC$ is $\left(10,\dfrac{15}{2}\right)$.

    ![](../../../assets/cemc/linear-relations-and-analytic-geometry/92ea3416-centroid-sequence-3.svg)

    Determine the equation of the line that lies along the median through vertex $A$ and midpoint **$BC$**:

    <!-- -->

    -   Calculate the slope using $A(4,3)$ and $\left(10,\dfrac{15}{2}\right)$:

        $$
        \begin{align*} m&=\dfrac{\Delta y}{\Delta x}\\ &=\dfrac{y_2-y_1}{x_2-x_1}\\ &=\dfrac{\frac{15}{2}-3}{10-4}\\ &=\dfrac{\frac{9}{2}}{6}\\ &=\dfrac{9}{12}\\ &=\dfrac{3}{4}\\ \end{align*}
        $$

    <!-- -->

    -   Use point $A(4,3)$ and $m=\dfrac{3}{4}$ to determine the $y$-intercept, $b$:

        $$
        \begin{align*} y&=mx+b\\ 3&=\dfrac{3}{4}(4)+b\\ 3&=3+b\\ 0&=b \end{align*}
        $$

    The equation of the line that lies on the median through vertex $A$ and midpoint $BC$ is $y=\dfrac{3}{4}x$.

    ![](../../../assets/cemc/linear-relations-and-analytic-geometry/8ad50869-centroid-sequence-4.svg)

    **Midpoint $AC$**

    $$
    \begin{align*} &\,\left(\dfrac{x_1+x_2}{2},\dfrac{y_1+y_2}{2}\right)\\ =&\,\left(\dfrac{4+6}{2},\dfrac{3+8)}{2}\right)\\ =&\,\left(\dfrac{10}{2},\dfrac{11}{2}\right)\\ =&\,\left(5,\dfrac{11}{2}\right)\\ \end{align*}
    $$

    The midpoint of line segment $AC$ is $\left(5,\dfrac{11}{2}\right)$.

    ![](../../../assets/cemc/linear-relations-and-analytic-geometry/4310abe0-centroid-sequence-5.svg)

    Determine the equation of the line that lies along the median through vertex $B$ and midpoint **$AC$**:

    <!-- -->

    -   Calculate the slope using $B(14,7)$ and $\left(5,\dfrac{11}{2}\right)$:

        $$
        \begin{align*} m&=\dfrac{\Delta y}{\Delta x}\\ &=\dfrac{y_2-y_1}{x_2-x_1}\\ &=\dfrac{\frac{11}{2}-7}{5-14}\\ &=\dfrac{-\frac{3}{2}}{-9}\\ &=\dfrac{1}{6}\\ \end{align*}
        $$

    <!-- -->

    -   Use point $B(14,7)$ and $m=\dfrac{1}{6}$ to determine the $y$-intercept, $b$:

        $$
        \begin{align*} y&=mx+b\\ 7&=\dfrac{1}{6}(14)+b\\ 7&=\dfrac{14}{6}+b\\ 7-\dfrac{14}{6}&=b\\ \dfrac{28}{6}&=b \\ \dfrac{14}{3}&=b \end{align*}
        $$

    The equation of the line that lies along the median through vertex $B$ and midpoint $AC$ is $y=\dfrac{1}{6}x+\dfrac{14}{3}$.

    ![](../../../assets/cemc/linear-relations-and-analytic-geometry/afe87e04-centroid-sequence-6.svg)

    To find the location of the centroid, we will find the intersection point of two median lines and then check to make sure this point lies on the third line. We will use the equations $y=-x+14$ and $y=\dfrac{3}{4}x$ to calculate the intersection and check our answer in the equation $y=\dfrac{1}{6}x+\dfrac{14}{3}$.

    We will use the method of substitution to find our intersection point.

    $$
    \begin{align*} y&=-x+14\tag{1}\\ y&=\dfrac{3}{4}x\tag{2} \end{align*}
    $$

    <!-- -->

    -   Substitute Equation $(1)$ into Equation $(2)$ and solve for $x$:

        $$
        \begin{align*} -x+14&=\dfrac{3}{4}x\\ -x-\dfrac{3}{4}x&=-14\\ -\dfrac{7}{4}x&=-14\\ -7x&=-56\\ x&=8\\ \end{align*}
        $$

    -   Substitute $x=8$ into Equation $(1)$ to solve for $y$:

        $$
        \begin{align*} y&=-x+14\\ y&=-8+14\\ y&=6 \end{align*}
        $$

    -   Check solution in Equation $(2)$:

        $\begin{aligned} LS&=y\\ &=6 \end{aligned}$

        $\begin{aligned} RS&=\dfrac{3}{4}x\\ &=\dfrac{3}{4}(8)\\ &=\dfrac{24}{4}\\ &=6 \end{aligned}$

        $LS=RS$. Therefore, the two lines intersect at the point $(8,6)$.

    Now we will check to make sure our intersection point lies on the third line to verify that this is the centroid of the triangle.

    <!-- -->

    -   Check point of intersection in $y=\dfrac{1}{6}x+\dfrac{14}{3}$:

        $\begin{aligned} LS&=y\\ &=6 \end{aligned}$

        $\begin{aligned} RS&=\dfrac{1}{6}x+\dfrac{14}{3}\\ &=\dfrac{1}{6}(8)+\dfrac{14}{3}\\ &=\dfrac{8}{6}+\dfrac{28}{6}\\ &=\dfrac{36}{6}\\ &=6 \end{aligned}$

        $LS=RS$. Therefore the centroid of the triangle is located at the point $(8,6)$.

    ![](../../../assets/cemc/linear-relations-and-analytic-geometry/eee0e866-centroid-large-final-image.svg)

    !!! info ""

        Did You Know?

        The coordinates of the centroid of a triangle are equal to the mean of the coordinates of the triangle's vertices.

    $$
    \begin{align*} &\left(\dfrac{x_1+x_2+x_3}{3},\dfrac{y_1+y_2+y_3}{3}\right)\\ &=\left(\dfrac{4+14+6}{3},\dfrac{3+7+8}{3}\right)\\ &=\left(\dfrac{24}{3},\dfrac{18}{3}\right)\\ &=(8,6) \end{align*}
    $$

### Circumcentre of a Triangle

Recall, a line that intersects the midpoint of a line segment at a $90$ degree angle is called a perpendicular bisector.

In a triangle, the point where the three perpendicular bisectors of a triangle meet is called the circumcentre. The circumcentre can lie outside the triangle and is the centre of a circle that passes through all three vertices of the triangle. This circle is called a circumscribed circle. This means the circumcentre is the same distance from each of the three vertices of the triangle. A line segment drawn from the circumcentre to any vertex is the radius of the circumscribed circle.

In each $\triangle ABC$ below, each side is bisected by a perpendicular line. These lines intersect at the circumcentre. Examine the relationships between the vertices, the circumscribed circle, and the circumcentre.

![](../../../assets/cemc/linear-relations-and-analytic-geometry/acce0d69-P5-circumcentre-1.png)

![](../../../assets/cemc/linear-relations-and-analytic-geometry/9c853a2b-P5-circumcentre-2.png)

![](../../../assets/cemc/linear-relations-and-analytic-geometry/ce3c049a-P5-circumcentre-3.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Interactive Version

[Circumcentre of a Triangle](https://ggbm.at/pwuevjvw)

### Circumcentre of a Triangle Example

!!! info ""

    A town wishes to build a library that is equal distance from its community centre, high school, and hospital. On a grid, the community centre is located at the point $(10,10)$, the high school at point $(20,40)$, and the hospital at $(70,30)$. Determine the point where the library should be constructed.

??? success "Solution"

    The library needs to be located at the circumcentre of the triangle formed by the community centre, high school and hospital.

    ![](../../../assets/cemc/linear-relations-and-analytic-geometry/acc63146-circumcenter-intro.svg)

    Recall that the circumcentre is where the perpendicular bisectors intersect.

    **Midpoint of the community centre $(10,10)$ and high school $(20,40)$**

    $$
    \begin{align*} &\,\left(\dfrac{x_1+x_2}{2},\dfrac{y_1+y_2}{2}\right)\\ =&\,\left(\dfrac{10+20}{2},\dfrac{10+40}{2}\right)\\ =&\,\left(\dfrac{30}{2},\dfrac{50}{2}\right)\\ =&\,(15,25) \end{align*}
    $$

    The midpoint of community centre and high school is $(15,25)$.

    ![](../../../assets/cemc/linear-relations-and-analytic-geometry/902f3a74-circumcenter-sequence-1.svg)

    **Slope of line segment from community centre $(10,10)$ to high school $(20,40)$**

    $$
    \begin{align*} m&=\dfrac{\Delta y}{\Delta x}\\ &=\dfrac{y_2-y_1}{x_2-x_1}\\ &=\dfrac{40-10}{20-10}\\ &=\dfrac{30}{10}\\ &=3 \end{align*}
    $$

    Therefore, the perpendicular bisector of the line segment joining the community centre to the high school will have a slope of $-\dfrac{1}{3}$.

    **Equation of the perpendicular bisector of the line segment from the high school to the hospital**

    Using $(15,25)$ and $m=-\dfrac{1}{3}$ to determine the $y$-intercept, $b$:

    $$
    \begin{align*} y&=mx+b\\ 25&=-\dfrac{1}{3}(15)+b\\ 25&=-5+b\\ 30&=b \end{align*}
    $$

    Therefore the equation of the perpendicular bisector is $y=-\dfrac{1}{3}x+30$.

    ![](../../../assets/cemc/linear-relations-and-analytic-geometry/46a968bd-circumcenter-sequence-2.svg)

    **Midpoint of the high school $(20,40)$ and the hospital $(70,30)$**

    $$
    \begin{align*} &\,\left(\dfrac{x_1+x_2}{2},\dfrac{y_1+y_2}{2}\right)\\ =&\,\left(\dfrac{20+70}{2},\dfrac{40+30}{2}\right)\\ =&\,\left(\dfrac{90}{2},\dfrac{70}{2}\right)\\ =&\,(45,35) \end{align*}
    $$

    The midpoint of line segment $BC$ is $\left(45,35\right)$.

    ![](../../../assets/cemc/linear-relations-and-analytic-geometry/0d96fc5a-circumcenter-sequence-3.svg)

    **Slope of line segment from high school $(20,40)$ to hospital $(70,30)$**

    $$
    \begin{align*} m&=\dfrac{\Delta y}{\Delta x}\\ &=\dfrac{y_2-y_1}{x_2-x_1}\\ &=\dfrac{30-40}{70-20}\\ &=\dfrac{-10}{50}\\ &=-\dfrac{1}{5} \end{align*}
    $$

    Therefore, the perpendicular bisector of the line segment from the community centre to the high school will have a slope of $5$.

    **Equation of the perpendicular bisector of the line segment from the high school to the hospital**

    Using $(45,35)$ and $m=5$ to determine the $y$-intercept, $b$:

    $$
    \begin{align*} y&=mx+b\\ 35&=5(45)+b\\ 35&=225+b\\ -190&=b \end{align*}
    $$

    Therefore, the equation of the perpendicular bisector is $y=5x-190$.

    ![](../../../assets/cemc/linear-relations-and-analytic-geometry/4b67a206-circumcenter-sequence-4.svg)

    **Midpoint of the hospital $(70,30)$ and community centre $(10,10)$**

    $$
    \begin{align*} &\,\left(\dfrac{x_1+x_2}{2},\dfrac{y_1+y_2}{2}\right)\\ =&\,\left(\dfrac{70+10}{2},\dfrac{30+10)}{2}\right)\\ =&\,\left(\dfrac{80}{2},\dfrac{40}{2}\right)\\ =&\,\left(40,20\right)\\ \end{align*}
    $$

    The midpoint of line segment $AC$ is $\left(40,20\right)$.

    ![](../../../assets/cemc/linear-relations-and-analytic-geometry/2f9e16c4-circumcenter-sequence-5.svg)

    **Slope of line segment from the hospital $(70,30)$ to the community centre $(10,10)$**

    $$
    \begin{align*} m&=\dfrac{\Delta y}{\Delta x}\\ &=\dfrac{y_2-y_1}{x_2-x_1}\\ &=\dfrac{30-10}{70-10}\\ &=\dfrac{20}{60}\\ &=\dfrac{1}{3} \end{align*}
    $$

    Therefore, the perpendicular bisector along the line segment from the hospital to the community centre will have a slope of $-3$.

    **Equation of the perpendicular bisector of the line segment from the hospital to the community centre**

    Using $(40,20)$ and $m=-3$ to determine the $y$-intercept, $b$:

    $$
    \begin{align*} y&=mx+b\\ 20&=-3(40)+b\\ 20&=-120+b\\ 140&=b \end{align*}
    $$

    Therefore, the equation of the perpendicular bisector is $y=-3x+140$.

    ![](../../../assets/cemc/linear-relations-and-analytic-geometry/e83d199f-circumcenter-sequence-6.svg)

    **Finding the Circumcentre**

    To find the location of the circumcentre, we will find the intersection point of two of the perpendicular bisectors, and then check to make sure this point lies on the third line. We will use the equations $y=5x-190$ and $y=-3x+140$ to calculate the intersection and check our answer in the equation $y=-\dfrac{1}{3}x+30$.

    Use the method of substitution to find the intersection point:

    $$
    \begin{align*} y&=5x-190\tag{1}\\ y&=-3x+140\tag{2} \end{align*}
    $$

    <!-- -->

    -   Substitute Equation $(1)$ into Equation $(2)$ and solve for $x$:

        $$
        \begin{align*} 5x-190&=-3x+140\\ 8x&=330\\ x&=\dfrac{330}{8}\\ x&=\dfrac{165}{4} \end{align*}
        $$

    -   Substitute $x=\dfrac{165}{4}$ into Equation $(1)$ to solve for $y$:

        $$
        \begin{align*} y&=5x-190\\ y&=5\left(\dfrac{165}{4}\right)-190\\ y&=\dfrac{825}{4}-\dfrac{760}{4}\\ y&=\dfrac{65}{4} \end{align*}
        $$

    -   Check solution in Equation $(2)$:

        $\begin{aligned} LS&=y\\ &=\dfrac{65}{4} \end{aligned}$

        $\begin{aligned} RS&=-3x+140\\ &=-3\left(\dfrac{165}{4}\right)+140\\ &=-\dfrac{495}{4}+\dfrac{560}{4}\\ &=\dfrac{65}{4} \end{aligned}$

        $LS=RS$. Therefore, the two lines intersect at the point $\left(\dfrac{165}{4},\dfrac{65}{4}\right)$.

    Now we will check to make sure our intersection point lies on the third line, to verify that this is the circumcentre of the triangle.

    <!-- -->

    -   Check point of intersection in $y=-\dfrac{1}{3}x+30$:

        $\begin{aligned} LS&=y\\ &=\dfrac{65}{4} \end{aligned}$

        $\begin{aligned} RS&=-\dfrac{1}{3}x+30\\ &=-\dfrac{1}{3}\left(\dfrac{165}{4}\right)+30\\ &=-\dfrac{165}{12}+\dfrac{360}{12}\\ &=\dfrac{195}{12} \\ &=\dfrac{65}{4} \end{aligned}$

        $LS=RS$. Therefore, the circumcentre of the triangle is located at the point $\left(\dfrac{165}{4},\dfrac{65}{4}\right)$.

    Notice this is an example where the circumcentre is outside the triangle. It is located an equal distance from the high school, hospital and community centre.

    ![The circumcentre, at point (165 over 4, 65 over 4), is equally distant from the High School, Community Centre and Hospital.](../../../assets/cemc/linear-relations-and-analytic-geometry/5ff45355-circumcentre-large-final-image.svg)

### Orthocentre of a Triangle

Recall, the altitude of a triangle is a line segment through a vertex and perpendicular to a line containing the base (the opposite side of the triangle). We previously used altitude to calculate the area of a triangle.

The point where the three altitudes of a triangle meet is called the orthocentre.

In each $\triangle ABC$ below, an altitude is drawn from each vertex to its respective opposite side. These lines intersect at the orthocentre. Explore the relationships between the vertices, the altitudes, and the placement of the orthocentre.

![](../../../assets/cemc/linear-relations-and-analytic-geometry/52923abf-P5-orthocentre-1.png)

![](../../../assets/cemc/linear-relations-and-analytic-geometry/0509a253-P5-orthocentre-2.png)

![The orthocenter may fall outside of the triangle, as in this image.](../../../assets/cemc/linear-relations-and-analytic-geometry/74321452-P5-orthocentre-3.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Interactive Version

[Orthocentre of a Triangle](https://ggbm.at/aeuw2gmb)

### Orthocentre of a Triangle Example — Try on Your Own

!!! info ""

    A triangle has vertices $A(5,5)$, $B(15,-10)$, and $C(-5,-5)$.

    Verify that the orthocentre of this triangle is at the point $(4,1)$.

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Problem Solving With Lines.

<div class="applet" style="aspect-ratio: 820 / 650"><iframe src="https://www.geogebra.org/material/iframe/id/k3kaj99j/width/820/height/650/border/ffffff/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/k3kaj99j)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/k3kaj99j#](https://ggbm.at/k3kaj99j)</small>

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Problem Solving With Lines.

<div class="applet" style="aspect-ratio: 820 / 655"><iframe src="https://www.geogebra.org/material/iframe/id/uvhhyjz8/width/820/height/655/border/ffffff/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/uvhhyjz8)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/uvhhyjz8#](https://ggbm.at/uvhhyjz8)</small>

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Problem Solving With Triangles.

<div class="applet" style="aspect-ratio: 860 / 665"><iframe src="https://www.geogebra.org/material/iframe/id/tnnzsccg/width/860/height/665/border/ffffff/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/tnnzsccg)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/tnnzsccg#](https://ggbm.at/tnnzsccg)</small>

## Exercises

1.  Find the equation of a line passing through the point $A(2,4)$ and the midpoint of the line segment between $B(-3,7)$ and $C(5,10)$.

2.  Determine whether the point $P(4,-2)$ lies on the perpendicular bisector of the line segment with endpoints $A(3,5)$ and $B(-3,-1)$.

3.  Determine the equation of a line perpendicular to the line segment with endpoints $(-1,6)$ and $(5,-3)$ and sharing the same $x$-intercept as $2x-5y=0$.

4.  Determine the shortest distance from the point $(10,0)$ to the line represented by the equation $y=-2x+1$.

5.  Find the area of a triangle with vertices $E(1,3)$, $F(-4,-3)$, and $G(5,-4)$.

6.  A circle centered at the origin passes through the point $A(4,-3)$. A radius is drawn from the origin to point $A$. Determine the equation of a line perpendicular to the radius that also passes through the point $A$.

7.  A triangle has vertices at $A(-10,30)$, $B(30,50)$, and $C(-40,20)$. A new smaller triangle is formed by joining the midpoints of each edge, $AB$, $BC$, and $AC$; points $X$, $Y$, and $Z$ respectively.

    What is the ratio of the area of the large triangle to the area of the small triangle?

8.  The point $A$ is on the line $2x+3y-12=0$ and the point $B$ is on the line $x+3y+24=0$. If the midpoint of $AB$ is $(9,-7)$, find the coordinates of $A$ and $B$.

??? success "Answers"

    1.  The equation of the line is $y=-\dfrac{9}{2}x+13$.

    2.  The point $P(4,-2)$ does lie on the perpendicular bisector of the line segment with endpoints $A(3,5)$ and $B(-3,-1)$.

    3.  The equation of the line is $y=\dfrac{2}{3}x$.

    4.  The shortest distance from the point $(10,0)$ to the line represented by the equation $y=-2x+1$ is approximately $8.5$ units.

    5.  The area of the triangle with vertices $E(1,3)$, $F(-4,-3)$, and $G(5,-4)$ is equal to $29.5$ square units.

    6.  The perpendicular line can be represented by the equation $y=\dfrac{4}{3}x-\dfrac{25}{3}$, which we can rewrite as $-4x+3y=-25$.

    7.  The ratio of the area of the large triangle to the area of the small triangle is $4:1$.

    8.  The coordinates of point $A$ are $(12,-4)$.

        The coordinates of point $B$ are $(6,-10)$.

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  We will refer the the line segment with endpoints $A(3,5)$ and $B(-3,-1)$ as $AB$.

        We need to first determine the equation of the perpendicular bisector of $AB$.

        <!-- -->

        a.  **Step 1: Calculate the slope of $AB$**

            $\begin{aligned} m_{AB} &=\dfrac{\Delta y}{\Delta x}\\ &=\dfrac{-1-5}{-3-3}\\ &=\dfrac{-6}{-6}\\ &=1 \end{aligned}$

            Since $m_{AB}=1$, we know the slope of the perpendicular bisector of $AB$ is $m_{\perp AB}=-1$.

        b.  **Step 2: Calculate the midpoint of $AB$, which we will call $Q$**

            $\begin{aligned} \left(\dfrac{x_1+x_2}{2},\dfrac{y_1+y_2}{2}\right) &=\left(\dfrac{3+(-3)}{2},\dfrac{5+(-1)}{2}\right)\\ &=(0,2) \end{aligned}$

            The midpoint of $AB$ is $Q(0,2)$. The perpendicular bisector must pass through this point.

            We will also note that because the $x$-coordinate of $Q$ is equal to $0$, the midpoint also gives us the $y$-intercept of the perpendicular bisector is $2$.

        c.  **Step 3: Using $m_{\perp AB}=-1$ and $b=2$, write the equation of the perpendicular bisector**

            $\begin{aligned} y&=mx+b\\ y&=-x+2 \end{aligned}$

        Now that we have the equation of the perpendicular bisector, we can check to see if the point $P(4,-2)$ satisfies the equation by checking to see if $LS=RS$.

        $\begin{aligned} LS&=y\\ &=-2 \end{aligned}$

        $\begin{aligned} RS&=-x+2\\ &=-(4)+2\\ &=-2 \end{aligned}$

        $LS=RS$

        The point $P(4,-2)$ does lie on the perpendicular bisector of the line segment with endpoints $A(3,5)$ and $B(-3,-1)$.

    3.  There is no solution provided for this question.

    4.  The shortest distance from any point to a line will be the length that is perpendicular to the line. We are given the equation of the line as $y=-2x+1$, which gives us the slope of the line as $m=-2$. Therefore, the slope of the perpendicular line will be $m_{\perp}=\dfrac{1}{2}$.

        We know the perpendicular line must pass through the point $(10,0)$. Using this point and $m_{\perp}=\dfrac{1}{2}$ we can calculate the $y$-intercept of the perpendicular line and write the equation of this line.

        <!-- -->

        a.  $\begin{aligned} y&=mx+b\\ 0&=\dfrac{1}{2}(10)+b\\ -5&=b \end{aligned}$

        b.  Therefore, the equation of the perpendicular line is $y=\dfrac{1}{2}x-5$.

        c.  Next we will use substitution to calculate the point of intersection of the lines $y=-2x+1$ and $y=\dfrac{1}{2}x-5$.

        d.  &nbsp;

            $$
            \begin{align*} y&=-2x+1 \tag{1}\\ y&=\dfrac{1}{2}x-5 \tag{2}\\ \end{align*}
            $$

        e.  Substitute Equation $(2)$ into Equation $(1)$ and solve for $x$.

        f.  $\begin{aligned} \dfrac{1}{2}x-5&=-2x+1\\ \dfrac{1}{2}x+2x&=1+5\\ \dfrac{5}{2}x&=6 \\ x&=\dfrac{12}{5} \end{aligned}$

        g.  Substitute $x=\dfrac{12}{5}$ into Equation $(1)$ and solve for $y$.

        h.  $\begin{aligned} y&=-2\left(\dfrac{12}{5}\right)+1\\ y&=-\dfrac{24}{5}+\dfrac{5}{5}\\ y&=-\dfrac{19}{5} \\ \end{aligned}$

        i.  Therefore, the point of intersection is $\left(\dfrac{12}{5},-\dfrac{19}{5}\right)$.

        j.  Now we can calculate the distance between the points $\left(\dfrac{12}{5},-\dfrac{19}{5}\right)$ and $(10,0)$ using the distance formula.

        k.  $\begin{aligned} d&=\sqrt{(\Delta x)^2+(\Delta y)^2}\\ d&=\sqrt{\left(10-\dfrac{12}{5}\right)^2+\left(0-\left(-\dfrac{19}{5}\right)\right)^2}\\ d&=\sqrt{\left(\dfrac{50}{5}-\dfrac{12}{5}\right)^2+\left(\dfrac{19}{5}\right)^2}\\ d&=\sqrt{\left(\dfrac{38}{5}\right)^2+\left(\dfrac{19}{5}\right)^2}\\ d&=\sqrt{\dfrac{1444}{25}+\dfrac{361}{25}}\\ d&=\sqrt{\dfrac{1805}{25}}\\ d&=\sqrt{72.2}\\ d&\approx 8.5 \end{aligned}$

        l.  Therefore, the shortest distance between the point $(10,0)$ and the line $y=-2x+1$ is approximately $8.5$ units.

    5.  There is no solution provided for this question.

    6.  We will first determine the slope of the radius of the circle. Because one of the endpoints of the radius is located at the origin, the slope of the radius is equal to: $m_{radius}=\dfrac{-3}{4}$.

        The slope of a line perpendicular to the radius will be the negative reciprocal of the radius slope. Therefore, the slope of the perpendicular line is equal to: $m_{\perp radius}=\dfrac{4}{3}$.

        Using $m_{\perp radius}=\dfrac{4}{3}$ and the point $A(4,-3)$ we can calculate the $y$-intercept of the perpendicular line.

        $\begin{aligned} y&=mx+b\\ (-3)&=\dfrac{4}{3}(4)+b\\ \dfrac{-9}{3}-\dfrac{16}{3}&=b\\ -\dfrac{25}{3}&=b \end{aligned}$

        This give us an equation of the perpendicular line as $y=\dfrac{4}{3}x-\dfrac{25}{3}$, which we can rewrite as $-4x+3y=-25$.

    7.  There is no solution provided for this question.

    8.  If $A(a,c)$ and $B(b,d)$ then we can substitute into the equations to get:

        $2a+3c-12=0$ and $b+3d+24=0$.

        We also know the midpoint of $AB$ is $(9,-7)$, so we can write the following equations:

        $\begin{aligned} 9&=\dfrac{x_1+x_2}{2} \\9&=\dfrac{a+b}{2}\\ \end{aligned}$

        and

        $\begin{aligned} -7&=\dfrac{y_1+y_2}{2} \\ -7&=\dfrac{c+d}{2}\\ \end{aligned}$

        This gives us $b=18-a$ and $d=-14-c$. Substituting these into the equation $b+3d+24=0$ gives us:

        $18-a+3(-14-c)+24=0$, which simplifies to $-a-3c=0$.

        Now we have the system of equations:

        $$
        \begin{align*} 2a+3c-12&=0 \tag{1}\\ -a-3c&=0 \tag{2} \end{align*}
        $$

        Using elimination, we can add Equation $(1)$ to Equation $(2)$ and solve for $a$.

        $$
        \begin{align*} 2a+3c-12&=0 \tag{1}\\ -a-3c&=0 \tag{2} \\ \hline a-12&=0\\ a&=12 \end{align*}
        $$

        Using Equation $(2)$, we can now substitute $a=12$ and solve for $c$.

        $\begin{aligned} -a-3c&=0\\ -12-3c&=0\\ c&=-4 \end{aligned}$

        Knowing $b=18-a$, we substitute $a=12$ and calculate that $b=6$.

        Knowing $d=-14-c$, we substitute $c=-4$ and calculate that $d=-10$.

        Therefore, the coordinates of point $A$ are $(12,-4)$, and the coordinates of point $B$ are $(6,-10)$.

        We can see the solution on the figure shown here.

        ![Point A (12, negative 4) lies on the line 2x + 3y minus 12 = 0 and point B (6, negative 10) lies on the line x + 3y minus 24 = 0. The midpoint of segment AB is (9, negative 7).](../../../assets/cemc/linear-relations-and-analytic-geometry/26741752-Q8.svg)
