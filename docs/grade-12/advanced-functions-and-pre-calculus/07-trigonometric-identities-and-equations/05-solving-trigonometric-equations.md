---
title: "Solving Trigonometric Equations"
source: "https://courseware.cemc.uwaterloo.ca/8/37/assignments/301"
course: "Advanced Functions and Pre-Calculus"
---

# Solving Trigonometric Equations

## Lesson Part 1

You have previously developed skills to solve basic linear trigonometric equations and finding roots to the equation within a specified domain in degrees or radians.

### In This Module

<!-- -->

-   We will discuss a variety of strategies to solve both linear and nonlinear trigonometric equations algebraically.
-   We will use fundamental identities and formulas studied in this unit to assist us in solving equations involving more than one trigonometric function.
-   We will discuss how graphing technology can be used to solve trigonometric equations and verify solutions.

### Examples

#### Example 1

Solve $\csc(x)+6 = 1-3\csc(x)$, where $0\leq x \leq 2\pi$, correct to two decimal places. Verify the solution using graphing technology.

??? success "Solution"

    First, we identify any non-permissible values of $x$.

    Cosecant of $x$ is undefined when $x= n\pi$, $n\in\mathbb{Z}$. Those values are when $\sin(x)=0$.

    Thus, $x\neq n\pi$, $n\in \mathbb{Z}$.

    To solve this equation, we can use the same techniques used in solving linear equations.

    By rearranging the terms and simplifying, we isolate the trigonometric ratio, $\csc(x)$.

    $$
    \begin{align*} \csc(x) + 6 &= 1-3\csc(x) \\ 4\csc(x) &= -5 \\ \csc(x) &= -\dfrac{5}{4} \end{align*}
    $$

    Since $\csc(x)=\dfrac{1}{\sin(x)}$,

    $$
    \begin{align*} \sin(x) &= -\dfrac{4}{5} \end{align*}
    $$

    This ratio, $\dfrac{4}{5}$, is not in any special triangle. So we will need to use a calculator to determine the value of $x$. Be sure that your calculator is in radian mode.

    $$
    \begin{align*} x &= \sin^{-1}\left(-\dfrac{4}{5}\right) \\ x &\approx -0.9273 \end{align*}
    $$

    This angle value is not in the domain $[0,2\pi]$, that is, approximately, $[0, 6.28]$.

    This answer provides us with the related acute angle, or reference angle, which is approximately $0.9273$ radians.

    The sine function is negative for any angle with a terminal arm in quadrant $3$ or quadrant $4$. Therefore, the two values of $x$ in $[0,2\pi]$ can be found in these quadrants:

    $x\approx \pi +0.9273$ or $x\approx 2\pi - 0.9273$

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/089111c3-ex1-1.png)

    To two decimal places of accuracy,

    $x\approx \color{Mulberry}4.07$ radians or $x\approx \color{NavyBlue}5.36$ radians

    You will need to carry at least three decimal places of accuracy for the reference angle to allow for two decimal places of accuracy in the final answer. Better yet, use the initial calculator value as you move forward with your calculations, rounding only your final answer.

    All possible solutions are defined by

    $x\approx 4.0689+2\pi n$, $n\in \mathbb{Z}$ or $x\approx 5.3559+2\pi n$, $n\in \mathbb{Z}$

    However, $\color{Mulberry}4.07$ and $\color{NavyBlue}5.36$ are the only two solutions within the specified domain from $0\leq x \leq 2\pi$.

    Note that these values are permissible values of the cosecant function.

    Therefore, the roots in the domain $0\leq x\leq 2\pi$ are approximately $4.07$ and $5.36$.

    When working in radian measure, angles will often be written without reference to the unit of measure, as we've done here.

    We will now verify the solutions to this equation using graphing technology. One way to do this is to determine the point of intersection of the two functions derived using the expression from each side of the equation: $\color{BrickRed} f(x)=\csc(x)+6$ and $\color{NavyBlue} g(x)=1-3\csc(x)$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/17db6a59-ex1-2.png)

    Using graphing technology, we see that ${\color{BrickRed}f(x)}={\color{NavyBlue}g(x)}$ at $x\approx 4.07$ and $x\approx 5.36$, thus verifying the solution. Note that this same approach can be used to solve trigonometric equations using graphing technology, as we have done in earlier units with other types of equations.

### Check Your Understanding A and B

These questions are not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 2

### Examples

Our next example is a trigonometric equation involving two trigonometric functions, cosine and sine.

#### Example 2

Determine the exact roots of $\sqrt{2}\sin(x)\cos(x)=\cos(x)$, where $-\pi\leq x \leq 2\pi$.

??? success "Solution"

    The word “exact” implies that the solution will be obtained using a special triangle as opposed to using a calculator.

    First, we note that there are no restrictions on the variable $x$, since sine and cosine are defined for all real values of $x$.

    When solving this equation, you may be tempted to divide each side of the equation by $\cos(x)$ to simplify. Don't.

    $$
    \begin{align*} \cancel{\dfrac{\sqrt{2}\sin(x)\cos(x)}{\cos(x)}} &=\cancel{\dfrac{\cos(x)}{\cos(x)}} \end{align*}
    $$

    Dividing both sides by $\cos(x)$ is incorrect, since $\cos(x)$ may equal $0$. In fact, part of the solution to the equation is obtained when $\cos(x)=0$.

    Collect the terms to one side of the equation and factor, since $\cos(x)$ is a factor of both terms in the equation:

    $$
    \begin{align*} \sqrt{2}\sin(x)\cos(x) &=\cos(x) \\ \sqrt{2}\sin(x)\cos(x)-\cos(x) &= 0 \\ \cos(x)\Big(\sqrt{2}\sin(x)-1\Big) &= 0 \end{align*}
    $$

    Each factor provides us with a linear equation in terms of one trigonometric ratio:

    $$
    \cos(x)=0 \text{ or } \sqrt{2}\sin(x)=1
    $$

    We now solve these equations.

    The solution to $\cos(x)=0$ can be found by identifying the $x$-intercepts of the cosine function.

    We know $\cos(x)=0$ when $x=\dfrac{\pi}{2}+n\pi$, $n \in \mathbb{Z}$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/51f55036-ex2-1.png)

    Thus, for $-\pi \leq x \leq 2\pi$, $x=-\dfrac{\pi}{2}$, $\dfrac{\pi}{2}$, and $\dfrac{3\pi}{2}$.

    We know $\sqrt{2}\sin(x)-1=0$ when $\sin(x)=\dfrac{1}{\sqrt{2}}$, a ratio from the special triangle with side lengths $1:1:\sqrt{2}$.

    The reference angle is $\dfrac{\pi}{4}$ and sine is positive for any angle with a terminal arm in quadrant $1$ or quadrant $2$.

    For $0\leq x \leq 2\pi$, $x=\dfrac{\pi}{4}$ and $x=\pi - \dfrac{\pi}{4} = \dfrac{3\pi}{4}$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/5940522f-ex2-2.png)

    For $-\pi \leq x \leq 0$, $\sin(x) \leq 0$ so no additional solutions lie in this part of the required domain.

    Thus, $x=\dfrac{\pi}{4}$ and $x=\dfrac{3\pi}{4}$.

    Therefore, the exact roots of $\sqrt{2}\sin(x)\cos(x)=\cos(x)$, where $-\pi \leq x \leq 2\pi$ are $-\dfrac{\pi}{2}$, $\dfrac{\pi}{4}$, $\dfrac{\pi}{2}$, $\dfrac{3\pi}{4}$, and $\dfrac{3\pi}{2}$.

    One way to verify this solution graphically using technology, is to graph

    $$
    f(x)=\sqrt{2}\sin(x)\cos(x)-\cos(x)
    $$

    and determine the zeros or $x$-intercepts of the function.

    When using graphing technology, the $x$-intercepts may not be given as exact values. The exact value of the roots to this equation will need to be converted to decimal form for the purpose of comparing values and verifying the solution.

    The graph presented here was obtained using the graphing tool provided in this module. The graph allows for a quick visual check of the solution.

    The zeros occur occur when $f(x)=0$; that is, when $\sqrt{2}\sin(x)\cos(x)-\cos(x)=0$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/5f358c89-ex2-3.png)

    Zeros shown in the domain $-\pi \leq x \leq 2\pi$ are $-\dfrac{\pi}{2}$, $\dfrac{\pi}{4}$, $\dfrac{\pi}{2}$, $\dfrac{3\pi}{4}$, and $\dfrac{3\pi}{2}$.

    This verifies our solution.

## Lesson Part 3

### Examples

In our next example, we have a second degree trigonometric equation involving $\tan(x)$.

#### Example 3

Solve $3\tan^2(x)+\tan(x) = 2+2\tan(x)$, where $0^\circ \leq x \leq 360^\circ$. Round answers to one decimal place of accuracy when necessary.

??? success "Solution"

    Before starting, identify the restrictions on $x$. $\tan(x)$ is undefined when $\cos(x)=0$. So,

    $3\tan^2(x)+\tan(x)=2+2\tan(x)$, $x\neq 90^\circ + 180^\circ n$, $n\in\mathbb{Z}$

    We begin solving the second degree equation as we would a second degree polynomial equation, rearranging the equation by bringing all terms to one side of the equation:

    $$
    3\tan^2(x)-\tan(x)-2=0
    $$

    This equation is quadratic in form and may be solved by factoring or by using the quadratic formula.

    To assist in factoring, we may wish to make a substitution of $t=\tan(x)$:

    $$
    \begin{align*} 3(\tan(x))^2-\tan(x)-2 &= 0 \\ 3t^2-t-2 &= 0 \\ (3t+2)(t-1) &= 0 \\ t &= -\dfrac{2}{3} \quad \text{or} \quad t = 1 \end{align*}
    $$

    A reverse substitution must be made once the values of $t$ are determined. Thus,

    $$
    \tan(x)=-\dfrac{2}{3} \quad \text{or} \quad \tan(x)=1
    $$

    Alternatively, we can work directly with the equation given and factor:

    $$
    \begin{align*} 3(\tan(x))^2-\tan(x)-2 &= 0 \\ \Big(3\tan(x)+2\Big)\Big(\tan(x)-1\Big) &= 0 \end{align*}
    $$

    $$
    \tan(x)=-\dfrac{2}{3} \quad \text{or} \quad \tan(x)=1
    $$

??? success "Solution"

    We must now solve

    $$
    \tan(x)=-\dfrac{2}{3} \quad \text{and} \quad \tan(x)=1.
    $$

    To solve for $\tan(x)=-\dfrac{2}{3}$, we use our calculator and determine $\tan^{-1}\left(\dfrac{2}{3}\right)$. Be sure the calculator is set to degree mode. We must work in degrees since the domain of the solution is specified in degrees.

    For $\tan(x)=-\dfrac{2}{3}$, $x=\tan^{-1}\left (-\dfrac{2}{3}\right)$. Thus,

    $$
    x \approx -33.7^\circ
    $$

    This angle is not in the specified domain $0^{\circ}\leq x \leq 360^{\circ}$.

    However, the reference or related acute angle is approximately $33.7^\circ$.

    The tangent function is negative for any angle with a terminal arm in quadrant 2 or quadrant 4, so

    $\begin{aligned} x&\approx 180^\circ -33.7^\circ \\ &= 146.3^\circ \end{aligned}$ or $\begin{aligned} x &\approx 360^\circ -33.7^\circ \\ &= 326.3^\circ \end{aligned}$

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/00663874-ex3-1.png)

    For $\tan(x)=1$, we note the tangent function is positive for any angle with a terminal arm in quadrant 1 or quadrant 3.

    Thus, $x=45^\circ$ or $x=180^\circ +45^\circ=225^\circ$.

    These solutions can be obtained using the $1$, $1$, $\sqrt{2}$ triangle for $45^\circ$.

    ![Showing two terminal arms pointing to 45 degrees and 225 degrees.](../../../assets/cemc/advanced-functions-and-pre-calculus/1445830d-ex3-2.png)

    Therefore, the solutions to the equation are $45^\circ$, $146.3^\circ$, $225^\circ$, and $326.3^\circ$.

    Other possible solutions to the equation can be produced by adding integer multiples of $360^{\circ}$ to generate coterminal angles. However, doing so results in values outside the interval specified in the question.

    Remember to check that non-permissible values of $x$ are not included in the solution.

### Check Your Understanding C

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 4

### Examples

In the next example, we will solve a second degree equation involving two trigonometric functions, $\cos(x)$ and $\sin(x)$. In these situations, a typical approach is to express the equation in terms of one trigonometric ratio before attempting to solve it. This is done by making appropriate substitutions using basic identities or formulas.

#### Example 4

Solve $\cos^2(x)=3-4\sin(x)$ in the interval $[0,3\pi]$. Round solutions to two decimal places of accuracy.

??? success "Solution"

    Note the specific domain of the solution and that there are no restrictions on the value of $x$.

    Using a Pythagorean identity, we can replace $\cos^2(x)$ with $1-\sin^2(x)$ to obtain a quadratic equation in terms of $\sin(x)$.

    $$
    \begin{align*} {\color{BrickRed}\cos^2(x)} &= 3-4\sin(x) \\ {\color{BrickRed}1-\sin^2(x)} &= 3-4\sin(x) \\ \sin^2(x)-4\sin(x)+2 &= 0 \end{align*}
    $$

    This second degree trigonometric equation cannot be factored using the conventional methods.

    The quadratic formula will provide the values for $\sin(x)$ since the equation is quadratic in $\sin(x)$.

    Substituting $a=1$, $b=-4$, and $c=2$, we have

    $$
    \begin{align*} \sin(x) &= \dfrac{-b\pm \sqrt{b^2-4ac}}{2a} \\ \sin(x) &= \dfrac{-(-4)\pm\sqrt{(-4)^2-4(1)(2)}}{2(1)} \\ \sin(x) &= \dfrac{4\pm2\sqrt{2}}{2} \\ \sin(x) &= 2\pm \sqrt{2} \end{align*}
    $$

    We must now solve the two equations $\sin(x)=2+\sqrt{2}$ and $\sin(x)=2-\sqrt{2}$.

    No solution exists for $\sin(x)=2+\sqrt{2}$, since $2+\sqrt{2}\gt 1$ and $-1\leq \sin(x)\leq 1$.

    For $\sin(x) = 2-\sqrt{2}$,

    $$
    x = \sin^{-1}(2-\sqrt{2})
    $$

    so

    $$
    x = 0.6259 \quad \text{or} \quad x=\pi-0.6259
    $$

    Therefore, for $x\in[0,2\pi]$ we have $x\approx 0.63$ or $x\approx 2.52$, rounded to two decimal places of accuracy.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/fedea3ff-ex4-1.png)

    All possible solutions can be found by adding integer multiples of $2\pi$ to these two solutions.

    Thus, all possible solutions include $0.6259+2\pi n$ and $2.5157+2\pi n$, $n\in\mathbb{Z}$.

    So, $\color{Mulberry}0.6259+2\pi$ and $\color{NavyBlue}2.5157+2\pi$ are also roots to the equation in the interval from $2\pi$ to $3\pi$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/294c0987-ex4-2.png)

    Therefore, the roots to the equation in the interval $[0,3\pi]$ are approximately $0.63$, $2.52$, $6.91$, and $8.80$ radians.

## Lesson Part 5

### Examples

The final example presents a few challenges. We must solve an equation involving two trigonometric functions, sine and cosine, as well as two different arguments or angles, $x$ and $2x$. We will need to deal with both of these concerns.

#### Example 5

Determine the roots of $\cos(x)-\sin(x)=\cos(2x)$ where $-\pi \leq x \leq \pi$.

??? success "Solution"

    Replacing $\cos(2x)$ with $\cos^2(x)-\sin^2(x)$, the double angle identity for cosine, we have

    $$
    \begin{align*} \cos(x)-\sin(x) &= \cos(2x) \\ \cos(x)-\sin(x) &= \cos^2(x)-\sin^2(x) \end{align*}
    $$

    Generally, we would like to work with an equation involving a single trigonometric function. This is not possible to achieve using basic trigonometric identities. Substitutions can be made for $\cos^2(x)$ or $\sin^2(x)$ on the right side. But no substitutions using identities can be made for $\cos(x)$ or $\sin(x)$ on the left side.

    Manipulating what we have, the left side of the equation is the difference of perfect squares and can be factored as such:

    $$
    \begin{align*} \cos(x)-\sin(x) &= \Big(\cos(x)+\sin(x)\Big)\Big(\cos(x)-\sin(x)\Big) \\ \end{align*}
    $$

    Notice now the expression $\cos(x)-\sin(x)$ is common to both sides of the equation. When rearranging the terms to the one side, group $\cos(x)-\sin(x)$, as this expression is a factor each group of terms:

    $$
    \begin{align*} 0 &= \Big(\cos(x)+\sin(x)\Big) {\color{BrickRed}\Big(\cos(x)-\sin(x)\Big)} - {\color{BrickRed}\Big(\cos(x)-\sin(x)\Big)} \end{align*}
    $$

    Factoring out $\cos(x)-\sin(x)$ from each grouping, we have

    $$
    \begin{align*} 0 &= {\color{BrickRed}\Big(\cos(x)-\sin(x)\Big)} \Big (\cos(x)+\sin(x) - 1\Big) \end{align*}
    $$

    Here is the complete simplification procedure when all steps are put together:

    $$
    \begin{align*} \cos(x)-\sin(x) &= \cos(2x) \\ \cos(x)-\sin(x) &= \cos^2(x)-\sin^2(x) \\ \cos(x)-\sin(x) &= \Big(\cos(x)+\sin(x)\Big)\Big(\cos(x)-\sin(x)\Big) \\ 0 &= \Big(\cos(x)+\sin(x)\Big) {\color{BrickRed}\Big(\cos(x)-\sin(x)\Big)} - {\color{BrickRed}\Big(\cos(x)-\sin(x)\Big)} \\ 0 &= {\color{BrickRed}\Big(\cos(x)-\sin(x)\Big)} \Big (\cos(x)+\sin(x) - 1\Big) \end{align*}
    $$

    So,

    $$
    \cos(x)-\sin(x)=0 \quad \text{or} \quad \cos(x)+\sin(x)-1=0.
    $$

    Solving the first equation:

    $$
    \begin{align*} \cos(x)-\sin(x) &= 0 \\ \sin(x) &= \cos(x) \end{align*}
    $$

    Dividing each side by $\cos(x)$, we obtain

    $$
    \begin{align*} \phantom{\cos(x)-} \dfrac{\sin(x)}{\cos(x)} &= \dfrac{\cos(x)}{\cos(x)} \\ \tan(x) &= 1 \end{align*}
    $$

    We are able to do this division since $\cos(x)\neq 0$ for this equation. If $\cos(x)=0$, this would imply that $\sin(x)=0$. There is no value for $x$ where both $\cos(x)=0$ and $\sin(x)=0$. This division by $\cos(x)=0$ creates a linear equation in terms of one trigonometric ratio.

    The reference angle of the solution is $\dfrac{\pi}{4}$.

    Tangent is positive for any angle with a terminal arm in quadrant $1$ or quadrant $3$.

    For $-\pi \leq x \leq \pi$, $\tan(x)=1$ when $x=\dfrac{\pi}{4}$ or $x=-\dfrac{3\pi}{4}$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/ccc8480b-ex5-1.png)

    We now solve the second equation $\cos(x)+\sin(x)-1=0$. Let's look at what happens when we move the constant $-1$ to the right hand side of this equation and square both sides:

    $$
    \begin{align*} \cos(x)+\sin(x) &= 1 \\ \Big(\cos(x)+\sin(x)\Big)^2 &= 1^2 \\ \end{align*}
    $$

    We need to be aware that by squaring both sides, we create an equation that may not necessarily be equivalent to the original equation. We will need to verify any solution we find with this equation. We will discuss this later. For now, let's just solve it.

    $$
    \begin{align*} \cos^2(x)+2\sin(x)\cos(x)+\sin^2(x) &= 1 \\ \end{align*}
    $$

    Using a Pythagorean identity, $\cos^2(x)+\sin^2(x)=1$, and simplifying, we obtain

    $$
    \begin{align*} 2\sin(x)\cos(x) + 1 &= 1 \\ 2\sin(x)\cos(x) &= 0 \end{align*}
    $$

    Here is the simplification procedure so far when all steps are put together:

    $$
    \begin{align*} \cos(x)+\sin(x) &= 1 \\ \Big(\cos(x)+\sin(x)\Big)^2 &= 1^2 \\ \cos^2(x)+2\sin(x)\cos(x)+\sin^2(x) &= 1 \\ 2\sin(x)\cos(x) + 1 &= 1 \\ 2\sin(x)\cos(x) &= 0 \end{align*}
    $$

    One approach to solving this equation is to replace $2\sin(x)\cos(x)$ with $\sin(2x)$ and solve

    $$
    \sin(2x)=0
    $$

    To determine the values of $x$ in the domain, $-\pi \leq x \leq \pi$, find values for $2x$ where $-2\pi \leq 2x \leq 2\pi$.

    We know $\sin(\theta) = 0$ when $\theta =n \pi$, $n\in \mathbb{Z}$ so

    $$
    \begin{align*} 2x &= -2\pi, \ -\pi, \ 0, \ \pi, \ 2\pi \\ x &= -\pi, \ -\frac{\pi}{2}, \ 0, \ \tfrac{\pi}{2}, \ \pi \end{align*}
    $$

    Alternatively,

    $$
    2\sin(x)\cos(x) =0
    $$

    when $\sin(x)=0$ or $\cos(x)=0$.

    Thus,

    $$
    x = -\pi, \ 0, \ \pi \quad \text{or} \quad x= -\frac{\pi}{2}, \ \frac{\pi}{2}
    $$

    This may have been an easier you approach. But I wanted to review a procedure to use when working with a multiple angle such as $2x$.

    Since squaring was used to solve the equation $\cos(x)+\sin(x)-1=0$, we must check for extraneous roots (roots that are not solutions to the original equation).

    Which of these values for $x$, $-\pi$, $-\frac{\pi}{2}$, $0$, $\frac{\pi}{2}$, and $\pi$, are actual solutions to $\cos(x)+\sin(x)-1=0$?

    We can show that

    $$
    \begin{align*} \cos(-\pi)+\sin(-\pi) - 1 &\neq 0, \\ \cos\left (-\dfrac{\pi}{2}\right) + \sin\left ( -\dfrac{\pi}{2}\right) - 1 &\neq 0, \quad \text{and} \\ \cos(\pi)+\sin(\pi) -1 &\neq 0 \end{align*}
    $$

    However, $x =0$ and $x=\dfrac{\pi}{2}$ satisfy $\cos(x)+\sin(x)-1=0$, so $0$ and $\dfrac{\pi}{2}$ are the roots of this equation in the specified domain.

    Summarizing,

    $$
    \begin{align*} \cos(x)-\sin(x) &= \cos(2x) \\ \cos(x)-\sin(x) &= \cos^2(x)-\sin^2(x) \\ 0 &= \Big(\cos(x)+\sin(x)\Big)\Big(\cos(x)+\sin(x) -1\Big) \end{align*}
    $$

    Thus, either $\cos(x)-\sin(x)=0$ or $\cos(x)+\sin(x)-1=0$.

    We have determined that $\cos(x)-\sin(x)=0$ has solutions $-\dfrac{3\pi}{4}$ and $\dfrac{\pi}{4}$ and $\cos(x)+\sin(x)-1=0$ has solutions $0$ and $\dfrac{\pi}{2}$. So $x=0$ and $x=\dfrac{\pi}{2}$ are the roots of this equation in the specified domain.

    Therefore, the roots of the equation, $\cos(x)-\sin(x)=\cos(2x)$, in the domain $-\pi\leq x \leq \pi$ are $-\dfrac{3\pi}{4}$, $0$, $\dfrac{\pi}{4}$, and $\dfrac{\pi}{2}$.

    The graph shown here verifies the solutions for $-\pi \leq x \leq \pi$.

    The zeros of the function $f(x)=\cos(x)-\sin(x)-\cos(2x)$, located at $x=-\dfrac{3\pi}{4}, 0, \dfrac{\pi}{4}, \dfrac{\pi}{2}$, are the roots of the equation

    $$
    \cos(x)-\sin(x)=\cos(2x)
    $$

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/76104550-ex5-2.png)

### In Summary

<!-- -->

-   Linear trigonometric equations involving one trigonometric function can be solved algebraically using the same techniques used to solve linear equations.
-   Solve second-degree equations, involving one trigonometric function, by factoring or using the quadratic formula.
-   If the equation involves more than one trigonometric function, try separating the functions by factoring, or make substitutions using fundamental identities to express the equation in terms of one trigonometric function.
-   Keep answers exact, using the special triangles for acute angles $\dfrac{\pi}{6}$, $\dfrac{\pi}{4}$, and $\dfrac{\pi}{3}$, whenever possible.
-   Due to the periodic nature of trigonometric functions, trigonometric equations may have an infinite number of solutions. For this reason, a defined domain is often specified. Be sure to find all roots to the equation within the indicated domain. Solutions must be stated using the same unit of measure as the domain.
-   Keep in mind any restrictions on the variable of the equation due to the trigonometric functions involved. Non-permissible values should never be included in the solution.
-   Trigonometric equations can be solved or solutions verified graphically using technology.

## Exercises

1.  Solve for $\theta$ within the specified domain. Keep answers exact whenever possible.

    <!-- -->

    a.  $\sqrt{2}\sin{(\theta)} + 2 = 1$, $0 \leq \theta \leq 2 \pi$
    b.  $3 \csc {(2\theta)} - 4 = 0$, $0^{\circ} \leq \theta \leq 360^{\circ}$
    c.  $5\cos {\left(\theta-\dfrac{\pi}{3}\right)} - 4= 0$, $0 \leq \theta \leq 2 \pi$
    d.  $4\sin{(\theta)} + 3 = 2(\sin{(\theta)} + 1)$, $0\leq \theta \leq 2 \pi$
    e.  $2\tan{(\theta)}-4 = 3(\tan{(\theta)}-2)$, $-2\pi \leq \theta \leq 2\pi$
    f.  $4\cot{\left(\dfrac{\theta}{2}\right)} - 3\sqrt{3}=\cot{\left(\dfrac{\theta}{2}\right)}$, $-2\pi \leq \theta \leq 2\pi$

2.  Solve for $x$ within the specified domain. Keep answers exact whenever possible.

    <!-- -->

    a.  $\tan{(x)}\cos{(x)} = 0$, $0 \leq x \leq 2\pi$
    b.  $\left(2\cos{(x)} + \sqrt{3}\right)\left(\csc{(x)} - \sqrt{2}\right) = 0$, $0 \leq x \leq 2\pi$
    c.  $2\cos^2{(x)} + \sqrt{3}\cos{(x)} = 0$, $-\pi \leq x \leq \pi$
    d.  $2\sin{(x)}\sec{(x)} = 6\sin{(x)}$, $0^{\circ} \leq x \leq 360^{\circ}$

3.  Determine the roots of each equation within the specified domain. Keep answers exact whenever possible.

    <!-- -->

    a.  $2 \cos^2 {(\theta)} - 1 = 0$, $0 \leq \theta \leq 2\pi$
    b.  $2 \sin^2 {(x)} + 3 \sin {(x)} -2 = 0$, $-2\pi \leq x \leq 2\pi$
    c.  $2 \cos^2 {(x)} = 5 \cos {(x)} + 4$, $0^{\circ} \leq x \leq 360^{\circ}$
    d.  $4\csc^2{(\theta)}-4\csc{(\theta)}=11$, $0 \leq \theta \leq 2\pi$
    e.  $3 \tan^4 {(\theta)} - 4 \tan^2 {(\theta)} +1 = 0$, $-\frac{\pi}{2} \leq \theta \leq \frac{\pi}{2}$

4.  Solve for $x$ in the interval $[0,2\pi]$. Make any necessary substitutions using identities. Keep answers exact whenever possible.

    <!-- -->

    a.  $8\sin{(x)} + 7= 4\cos^2{(x)}$
    b.  $5\cos{(2x)} + 3 \cos{(x)} + 4 = 0$
    c.  $2\tan^2{(x)} = \sec{(x)} + 4$
    d.  $\tan{(x)} \cos^2{(x)} = \sin{(x)}$
    e.  $\sin{(2x)} - 1 = \cos{(2x)}$
    f.  $4\cos{(2x)} = 2\left(\sin{(x)} + 1\right)$

5.  Given $f(x) = 2\cos{(x)}$ and $g(x)= \sqrt{2}\sin{(2x)}$

    <!-- -->

    a.  Find the points of intersection of the two functions for $0 \leq x \leq 2\pi$. Illustrate the situation graphically.
    b.  Solve $2\cos{(x)} \gt \sqrt{2}\sin{(2x)}$ for $0 \leq x \leq 2\pi$.

6.  Determine the exact values of $a$ and $b$ such that the quadratic trigonometric equation $a\cos^2{(x)} + b\cos{(x)} -3 = 0$ has the solutions $\tfrac{\pi}{4}, \tfrac{2\pi}{3}, \tfrac{4\pi}{3}, \tfrac{7\pi}{4}$ in the interval $0 \leq x \leq 2\pi$.

7.  Determine roots of each equation within the domain specified. Keep answers exact whenever possible.

    <!-- -->

    a.  $\tan^2{(x)} -2\tan{(x)}\sin{(x)} = 0$, $0 \leq \theta \leq 2\pi$
    b.  $\sin{(3x)} - \sin{(6x)} = 0$, $0 \leq \theta \leq \pi$
    c.  $\cos{(3\theta)} + \cos{(2\theta)} + \cos{(\theta)} = 0$, $0 \leq \theta \leq 2\pi$

8.  Determine roots of $\sin{(x)} + \cos{(x)} = \sqrt{\dfrac{3}{2}}$ for $0 \leq x \leq 2\pi$. Verify your answer using graphing technology.

9.  Determine all possible values of $x$ such that $\sin{\left(x + \dfrac{\pi}{6}\right)} = \cos{(x)}$.

10. For what values of $\theta$, $0 \leq \theta \leq 2\pi$ , does the equation $2x^2 + (4\sin{(\theta)})x +\cos{(2\theta}) = 0$ have real roots?

??? success "Answers"

    1.  <!-- -->

        a.  $\theta = \dfrac{5\pi}{4},\dfrac{7 \pi}{4}$
        b.  $\theta \approx 24.3^{\circ}, 65.7^{\circ}, 204.3^{\circ}, 245.7^{\circ}$
        c.  $\theta \approx 0.41, 1.69$
        d.  $\theta = \dfrac{7\pi}{6}, \dfrac{11\pi}{6}$
        e.  $\theta \approx -5.17, -2.03, 1.11, 4.25$
        f.  $\theta = -\dfrac{5\pi}{3}, \dfrac{\pi}{3}$

    2.  <!-- -->

        a.  $x = 0, \pi, 2\pi$
        b.  $x = \dfrac{\pi}{4}, \dfrac{3\pi}{4}, \dfrac{5\pi}{6}, \dfrac{7\pi}{6}$
        c.  $x = -\dfrac{5\pi}{6}, -\dfrac{\pi}{2}, \dfrac{\pi}{2}, \dfrac{5\pi}{6}$
        d.  $x \approx 0^{\circ}, 70.5^{\circ}, 180^{\circ}, 289.5^{\circ}, 360^{\circ}$

    3.  <!-- -->

        a.  $\theta = \dfrac{\pi}{4},\dfrac{3 \pi}{4},\dfrac{5\pi}{4},\dfrac{7\pi}{4}$
        b.  $\theta = -\dfrac{11\pi}{6},-\dfrac{7 \pi}{6},\dfrac{\pi}{6},\dfrac{5 \pi}{6}$
        c.  $x \approx 129.6^{\circ}, 230.4^{\circ}$
        d.  $\theta \approx 0.46, 2.68, 4.09, 5.34$
        e.  $\theta = -\dfrac{\pi}{4}, -\dfrac{\pi}{6}, \dfrac{\pi}{6},\dfrac{\pi}{4}$

    4.  <!-- -->

        a.  $\dfrac{7\pi}{6}, \dfrac{11\pi}{6}$
        b.  $1.37, \dfrac{2\pi}{3}, \dfrac{4\pi}{3}, 4.91$
        c.  $\dfrac{\pi}{3}, 2.30, 3.98, \dfrac{5\pi}{3}$
        d.  $0, \pi, 2\pi$
        e.  $\dfrac{\pi}{4}, \dfrac{\pi}{2}, \dfrac{5\pi}{4}, \dfrac{3\pi}{2}$
        f.  $0.40, 2.74, 3.84, 5.58$

    5.  <!-- -->

        a.  $\left(\dfrac{\pi}{4}, \sqrt{2} \right), \left(\dfrac{\pi}{2}, 0 \right), \left(\dfrac{3\pi}{4}, -\sqrt{2} \right), \left(\dfrac{3\pi}{2}, 0\right)$\
            ![Graphs of y=2cos(x), y=sqrt(2)sin(2x) intersecting at points listed in answer](../../../assets/cemc/advanced-functions-and-pre-calculus/9c744b69-answer5a.png)
        b.  $x \in \left[0,\dfrac{\pi}{4}\right) \cup \left(\dfrac{\pi}{2},\dfrac{3\pi}{4}\right) \cup \left(\dfrac{3\pi}{2},2\pi\right]$

    6.  <!-- -->

        a.  $a=6\sqrt{2}$ and $b=3\sqrt{2}-6$

    7.  <!-- -->

        a.  $x = 0, \dfrac{\pi}{3}, \pi, \dfrac{5\pi}{3}, 2\pi$
        b.  $x = 0, \dfrac{\pi}{9}, \dfrac{\pi}{3}, \dfrac{5\pi}{9}, \dfrac{2\pi}{3}, \dfrac{7\pi}{9}, \pi$
        c.  $\theta = \dfrac{\pi}{4}, \dfrac{2\pi}{3}, \dfrac{3\pi}{4}, \dfrac{5\pi}{4}, \dfrac{4\pi}{3}, \dfrac{7\pi}{4}$

    8.  $x = \dfrac{\pi}{12}, \dfrac{5\pi}{12}$

        ![Graphs of y=sin(x)+cos(x), y=sqrt(3/2) intersecting at points listed in answer](../../../assets/cemc/advanced-functions-and-pre-calculus/5e6bf753-answer-solution8.png)

    9.  $x = \dfrac{\pi}{6}+n\pi, n \in Z$

    10. $\theta \in \left[\dfrac{\pi}{6},\dfrac{5\pi}{6}\right] \cup \left[\dfrac{7\pi}{6},\dfrac{11\pi}{6}\right]$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  $\tan{(x)}\cos{(x)}$ = 0 when $\tan{(x)} = 0$ or $\cos{(x)} = 0$. However, $\tan{(x)} = \dfrac{\sin{(x)}}{\cos{(x)}}$, so $\cos{(x)} \not = 0$.

            For $0 \leq x \leq 2\pi$, $\tan{(x)} = 0$ when $x = 0, \pi, 2\pi$.

            Therefore, $x = 0, \pi, 2\pi$.

            Alternatively, using the quotient identity for $\tan{(x)}$,

            $$
            \begin{align*} \dfrac{\sin{(x)}}{\cancel{\cos{(x)}}} \cancel{\cos{(x)}}& = 0\\ \sin{(x)} & = 0\\ \therefore x & = 0, \pi, 2\pi \end{align*}
            $$

        b.  $\Big(2\cos{(x)} + \sqrt{3}\Big)\Big(\csc{(x)} - \sqrt{2}\Big) = 0$ when $\Big(2\cos{(x)} + \sqrt{3}\Big) = 0$ or $\Big(\csc{(x)} - \sqrt{2}\Big) = 0$.

            $$
            \begin{align*} 2\cos{(x)} + \sqrt{3}& = 0\\ 2\cos{(x)} & = -\sqrt{3}\\ \cos{(x)} & = -\frac{\sqrt{3}}{2}\\ x &= \frac{5\pi}{6}, \frac{7\pi}{6} \end{align*}
            $$

            or

            $$
            \begin{align*} \csc{(x)} - \sqrt{2}& = 0\\ \csc{(x)} & = \sqrt{2}\\ \sin{(x)} & = \frac{1}{\sqrt{2}}\\ x &= \frac{\pi}{4}, \frac{3\pi}{4} \end{align*}
            $$

            Therefore, for $0 \leq x \leq 2\pi$, $x = \dfrac{\pi}{4}, \dfrac{3\pi}{4}, \dfrac{5\pi}{6}, \dfrac{7\pi}{6}$.

        c.  Factoring,

            $$
            \begin{align*} 2\cos^2{(x)} + \sqrt{3}\cos{(x)} &= 0\\ \cos{(x)}\left(2 \cos{(x)} +\sqrt{3}\right) &= 0 \end{align*}
            $$

            So,

            $$
            \begin{align*} \cos{(x)} & = 0\\ x & = -\frac{\pi}{2}, \frac{\pi}{2}\\ \end{align*}
            $$

            or

            $$
            \begin{align*} 2 \cos{(x)} +\sqrt{3} & = 0\\ \cos{(x)} & = -\frac{\sqrt{3}}{2}\\ x &= -\frac{5\pi}{6}, \frac{5\pi}{6} \end{align*}
            $$

            Therefore, for $-\pi \leq x \leq \pi$, $x = -\dfrac{5\pi}{6}, -\dfrac{\pi}{2}, \dfrac{\pi}{2}, \dfrac{5\pi}{6}$.

        d.  Rearranging and factoring,

            $$
            \begin{align*} 2\sin{(x)}\sec{(x)} & = 6\sin{(x)}\\ 2\sin{(x)}\sec{(x)} - 6\sin{(x)} & = 0\\ 2\sin{(x)}\left(\sec{(x)} - 3\right) & = 0 \end{align*}
            $$

            So,

            $$
            \begin{align*} \sin{(x)} & = 0\\ x &= 0^{\circ}, 180^{\circ}, 360^{\circ} \end{align*}
            $$

            or

            $$
            \begin{align*} \sec{(x)} - 3& = 0\\ \sec{(x)} & = 3\\ \cos{(x)} & = \frac{1}{3}\\ x & = 70.5^{\circ}, 289.5^{\circ} \end{align*}
            $$

            Therefore, for $0^{\circ} \leq x \leq 360^{\circ}$, $x = 0^{\circ}, 70.5^{\circ}, 180^{\circ}, 289.5^{\circ}, 360^{\circ}$.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} 8\sin{(x)} + 7 & = 4\cos^2{(x)} \\ -4\cos^2{(x)} +8\sin{(x)} + 7 & = 0\\ -4\left(1 - \sin^2{(x)}\right) +8\sin{(x)} + 7 & = 0\\ 4\sin^2{(x)} +8\sin{(x)} + 3 & = 0\\ \left(2\sin{(x)} + 3\right)\left(2\sin{(x)} + 1\right)& = 0 \end{align*}
            $$

            So,

            $$
            \begin{align*} 2\sin{(x)} + 3& = 0\\ \sin{(x)} & = -\dfrac{3}{2}\\ \end{align*}
            $$

            No solution since $-1 \leq \sin{(x)} \leq 1$.

            or

            $$
            \begin{align*} 2\sin{(x)} + 1& = 0\\ \sin{(x)} & = -\dfrac{1}{2}\\ x & = \frac{7\pi}{6}, \frac{11\pi}{6} \end{align*}
            $$

            Therefore, solutions in the interval $[0,2\pi]$ are $\dfrac{7\pi}{6}$ and $\dfrac{11\pi}{6}$.

        b.  Using a double angle formula for cosine,

            $$
            \begin{align*} 5\cos{(2x)} + 3 \cos{(x)} + 4 & = 0 \\ 5\left(2\cos^2{(x)} - 1\right) + 3 \cos{(x)} + 4 & = 0\\ 10\cos^2{(x)} + 3 \cos{(x)} - 1 & = 0\\ \left(5\cos{(x)} - 1\right)\left(2\cos{(x)} + 1\right) & = 0 \end{align*}
            $$

            So,

            $$
            \begin{align*} 5\cos{(x)} - 1& = 0\\ \cos{(x)} & = \frac{1}{5}\\ x & = 1.37, 4.91 \end{align*}
            $$

            or

            $$
            \begin{align*} 2\cos{(x)} + 1& = 0\\ \cos{(x)} & = -\frac{1}{2}\\ x & = \frac{2\pi}{3}, \frac{4\pi}{3} \end{align*}
            $$

            Therefore, solutions in the interval $[0,2\pi]$ are $\dfrac{2\pi}{3}$, $\dfrac{4\pi}{3}$ and approximately $1.37$ and $4.91$.

        c.  In the domain $[0,2\pi]$, $\tan{(x)}$ and $\sec{(x)}$ are undefined when $x=\dfrac{\pi}{2}, \dfrac{3\pi}{2}$ so $x \neq \dfrac{\pi}{2}, \dfrac{3\pi}{2}$.

            $$
            \begin{align*} 2\tan^2{(x)} & = \sec{(x)} + 4 \\ 2\left(\sec^2{(x)} - 1\right)& = \sec{(x)} + 4\\ 2\sec^2{(x)} - \sec{(x)} - 6 & = 0\\ \left(2\sec{(x)} + 3\right)\left(\sec{(x)} - 2\right) & = 0 \end{align*}
            $$

            So,

            $$
            \begin{align*} 2\sec{(x)} + 3 & = 0\\ \sec{(x)} & = -\dfrac{3}{2}\\ \cos{(x)} & = -\dfrac{2}{3}\\ x & = 2.30, 3.98 \end{align*}
            $$

            or

            $$
            \begin{align*} \sec{(x)} - 2& = 0\\ \sec{(x)} & = 2\\ \cos{(x)} & = \frac{1}{2}\\ x & = \frac{\pi}{3}, \frac{5\pi}{3} \end{align*}
            $$

            Therefore, solutions in the interval $[0,2\pi]$ are $\dfrac{\pi}{3}$, $\dfrac{5\pi}{3}$, and approximately $2.30$ and $3.98$.

        d.  In the domain $[0,2\pi]$, $\tan{(x)}$ is undefined when $x=\dfrac{\pi}{2}, \dfrac{3\pi}{2}$ so $x \neq \dfrac{\pi}{2}, \dfrac{3\pi}{2}$.

            $$
            \begin{align*} \tan{(x)} \cos^2{(x)} & = \sin{(x)} \\ \dfrac{\sin{(x)}}{\cancel{\cos{(x)}}}\cos^{\cancel{2}}{(x)}& = \sin{(x)}, ~\cos{(x)}\neq 0\\ \sin{(x)}\cos{(x)} - \sin{(x)} & = 0\\ \sin{(x)}\left(\cos{(x)} - 1\right) & = 0 \end{align*}
            $$

            So,

            $$
            \begin{align*} \sin{(x)} & = 0\\ x & = 0, \pi, 2\pi \end{align*}
            $$

            or

            $$
            \begin{align*} \cos{(x)} - 1& = 0\\ \cos{(x)} & = 1\\ x & = 0, 2\pi \end{align*}
            $$

            Therefore, solutions in the interval $[0,2\pi]$ are $0, \pi$ and $2\pi$.

        e.  Using double angle formulas,

            $$
            \begin{align*} \sin{(2x)} - 1 & = \cos{(2x)} \\ \sin{(2x)} - 1 & = 2\cos^2{(x)} - 1\\ \sin{(2x)} & = 2\cos^2{(x)}\\ 2\sin{(x)}\cos{(x)} & = 2\cos^2{(x)}\\ 2\sin{(x)}\cos{(x)} - 2\cos^2{(x)} & = 0\\ 2\cos{(x)}\left(\sin{(x)} - \cos{(x)}\right) & = 0\\ \end{align*}
            $$

            So,

            $$
            \begin{align*} \cos{(x)} & = 0\\ \therefore x & = \dfrac{\pi}{2}, \dfrac{3\pi}{2} \end{align*}
            $$

            or

            $$
            \begin{align*} \sin{(x)} - \cos{(x)}& = 0\\ \sin{(x)} & = \cos{(x)}\\ \tan{(x)} & = 1\\ x & = \frac{\pi}{4}, \frac{5\pi}{4} \end{align*}
            $$

            Therefore, solutions in the interval $[0,2\pi]$ are $\dfrac{\pi}{4}$, $\dfrac{\pi}{2}$, $\dfrac{5\pi}{4}$, and $\dfrac{3\pi}{2}$.

        f.  Rearranging and using double angle formulas,

            $$
            \begin{align*} 4\cos{(2x)} & = 2\left(\sin{(x)} + 1\right)\\ 4\cos{(2x)} & = 2\sin{(x)} + 2\\ -4\cos{(2x)} + 2\sin{(x)} + 2 & = 0\\ -4\left(1 - 2\sin^2{(x)}\right) + 2\sin{(x)} + 2 & = 0\\ 8\sin^2{(x)} + 2\sin{(x)} - 2 & = 0 \end{align*}
            $$

            Let $u = \sin{(x)}$. Then, the equation becomes $8u^2 + 2u - 2 = 0$.

            By the quadratic formula,

            $$
            \begin{align*} u & =\dfrac{-2 \pm \sqrt{2^2 - 4(8)(-2)}}{2(8)}\\ & = \dfrac{-2 \pm \sqrt{68}}{16}\\ & = \dfrac{- 1 \pm \sqrt{17}}{8} \end{align*}
            $$

            Substituting $\sin{(x)} = u$,

            $$
            \begin{align*} \sin{(x)} & = \dfrac{- 1 + \sqrt{17}}{8}\\ x & = 0.40, 2.74 \end{align*}
            $$

            or

            $$
            \begin{align*} \sin{(x)} & = \dfrac{- 1 - \sqrt{17}}{8}\\ x & = 3.84, 5.58 \end{align*}
            $$

            Therefore, solutions in the interval $[0,2\pi]$ are approximately $0.40$, $2.74$, $3.84$, and $5.58$

    5.  There is no solution provided for this question.

    6.  Since $\cos{(x)}=\dfrac{1}{\sqrt{2}}$ when $x= \dfrac{\pi}{4}$ and $x= \dfrac{7\pi}{4}$, $\Big(\sqrt{2}\cos{(x)}-1\Big)$ is a factor of the quadratic.

        Similarly, $\cos{(x)}=-\dfrac{1}{2}$ when $x= \dfrac{2\pi}{3}$ and $x= \dfrac{4\pi}{3}$, so $(2\cos{(x)}+1)$ is also a factor.

        So,

        $$
        \begin{align*} k\left(\sqrt{2}\cos{(x)}-1)(2\cos{(x)}+1\right) &= 0 \\ k\left(2\sqrt{2}\cos^2{(x)}+(\sqrt{2}-2)\cos{(x)}-1\right) &= 0 \\ 2\sqrt{2}k\cos^2{(x)}+(\sqrt{2}-2)k\cos{(x)}-k &= 0 \end{align*}
        $$

        Now, $2\sqrt{2}k\cos^2{(x)}+(\sqrt{2}-2)k\cos{(x)}-k=a\cos^2{(x)} + b\cos{(x)} -3$.

        Equating the coefficients, we have $a = 2\sqrt{2}k$, $b= (\sqrt{2}-2)k$ and $k = 3$.

        Therefore, $a=6\sqrt{2}$ and $b=3\sqrt{2}-6$.

        **Alternatively,**

        Since $x=\dfrac{\pi}{4}$ and $x=\dfrac{2\pi}{3}$ are solutions to the equation $a\cos^2(x)+b\cos(x)-3=0$, they must satisfy the equation. Thus,

        $$
        \begin{align*} a\cos^2\left(\dfrac{\pi}{4}\right)+b\cos\left(\dfrac{\pi}{4}\right)-3 & = 0 \\ a\left(\dfrac{1}{\sqrt{2}}\right)^2+b\left(\dfrac{1}{\sqrt{2}}\right)-3 & = 0 \\ \left(\dfrac{1}{2}\right)a+\left(\dfrac{\sqrt{2}}{2}\right)b-3 & = 0 \\ a+\sqrt{2}b-6 & =0 \qquad (1) \end{align*}
        $$

        and

        $$
        \begin{align*} a\cos^2\left(\dfrac{2\pi}{3}\right)+b\cos\left(\dfrac{2\pi}{3}\right)-3 & = 0 \\ a\left(-\dfrac{1}{2}\right)^2+b\left(-\dfrac{1}{2}\right)-3 & = 0 \\ \left(\dfrac{1}{4}\right)a-\left(\dfrac{1}{2}\right)b-3 & = 0 \\ a-2b-12 & =0 \qquad (2) \end{align*}
        $$

        Substitute $(2)$, $a=2b+12$, into $(1)$:

        $$
        \begin{align*} 2b+12+\sqrt{2}b -6 & = 0 \\ \left(2+\sqrt{2}\right) b & = -6 \\ b & = \dfrac{-6}{2+\sqrt{2}} \end{align*}
        $$

        Rationalizing the denominator, we have

        $$
        \begin{align*} b & = \dfrac{-6\left(2-\sqrt{2}\right)}{\left(2+\sqrt{2}\right)\left(2-\sqrt{2}\right)} \\ & = \dfrac{-6\left(2-\sqrt{2}\right)}{2} \\ & = -6+3\sqrt{2} \end{align*}
        $$

        Substituting $b=-6+3\sqrt{2}$ into $(2)$,

        $$
        \begin{align*} a & = 2\left(-6+3\sqrt{2}\right)+12 \\ & = 6\sqrt{2} \end{align*}
        $$

        Therefore, $a=6\sqrt{2}$ and $b=-6+3\sqrt{2}$.

    7.  There is no solution provided for this question.

    8.  To solve $\sin{(x)} + \cos{(x)} = \sqrt{\dfrac{3}{2}}$, $0 \leq x \leq 2\pi$, find an $a$ and $h$ such that $\sin{(x)} + \cos{(x)} = a\sin{(x-h)}$.

        $$
        \sin{(x)} + \cos{(x)} = a\sin{(x)}\cos{(h)} - a\cos{(x)}\sin{(h)}
        $$

        Then,

        $$
        \begin{align*} a\cos{(h)} & = 1 \tag{1} \\ a\sin{(h)} & = -1 \tag{2} \end{align*}
        $$

        Dividing $(2)$ by $(1)$, $\tan{(h)}=-1$. So, $h=\dfrac{3\pi}{4}$ is one possible value of $h$.

        Substitute $h=\dfrac{3\pi}{4}$ into $(1)$,

        $$
        \begin{align*} a\cos{\left(\frac{3\pi}{4}\right)} &= 1 \\ a\left(-\frac{1}{\sqrt{2}}\right) &= 1 \\ a & = -\sqrt{2}\\ \end{align*}
        $$

        Thus, $\sin{(x)} + \cos{(x)} = -\sqrt{2}\sin{\left(x-\tfrac{3\pi}{4}\right)}$.

        Now solve,

        $$
        \begin{align*} -\sqrt{2}\sin{\left(x-\frac{3\pi}{4}\right)} &= \sqrt{\frac{3}{2}}\\ \sin{\left(x-\frac{3\pi}{4}\right)} &= -\frac{\sqrt{3}}{2}\\ x-\frac{3\pi}{4} &= -\frac{2\pi}{3}, -\frac{\pi}{3}, \text { for } -\frac{3\pi}{4} \leq x-\frac{3\pi}{4} \leq \frac{5\pi}{4} \\ x &= -\frac{2\pi}{3} + \frac{3\pi}{4}, -\frac{\pi}{3} + \frac{3\pi}{4}\\ x &= \frac{\pi}{12}, \frac{5\pi}{12} \\ \end{align*}
        $$

        Therefore, in the domain $0 \leq x \leq 2\pi$, $x = \dfrac{\pi}{12}, \dfrac{5\pi}{12}$.

        **Alternatively,**

        $$
        \begin{align*} \sin{(x)} + \cos{(x)} &= \sqrt{\frac{3}{2}}\\ \left(\sin{(x)} + \cos{(x)}\right)^2 &= \left(\sqrt{\frac{3}{2}}\right)^2\\ \sin^2{(x)} + 2\sin{(x)}\cos{(x)} + \cos^2{(x)} &= \frac{3}{2}\\ 1 + 2\sin{(x)}\cos{(x)} &= \frac{3}{2}\\ \sin{(2x)} &= \frac{1}{2}\\ \end{align*}
        $$

        Now, $0 \leq 2x \leq 4\pi$, so $2x = \dfrac{\pi}{6}, \dfrac{5\pi}{6}, \dfrac{13\pi}{6}, \dfrac{17\pi}{6}$.

        Thus, $x = \dfrac{\pi}{12}, \dfrac{5\pi}{12}, \dfrac{13\pi}{12}, \dfrac{17\pi}{12}$.

        Since squaring both sides of the equation was used to solve for $x$, we must check for extraneous roots.

        Note,

        $$
        \sin{\left(\frac{\pi}{12}\right)} + \cos{\left(\frac{\pi}{12}\right)} = \sin{\left(\frac{5\pi}{12}\right)} + \cos{\left(\frac{5\pi}{12}\right)} = \sqrt{\frac{3}{2}}
        $$

        and

        $$
        \sin{\left(\frac{13\pi}{12}\right)} + \cos{\left(\frac{13\pi}{12}\right)} = \sin{\left(\frac{17\pi}{12}\right)} + \cos{\left(\frac{17\pi}{12}\right)} \not = \sqrt{\frac{3}{2}}
        $$

        Therefore, $x = \dfrac{\pi}{12}, \dfrac{5\pi}{12}$.

        ![Graphs of y=sin(x)+cos(x), y=sqrt(3/2) intersecting at points listed in answer](../../../assets/cemc/advanced-functions-and-pre-calculus/5e6bf753-answer-solution8.png)

    9.  There is no solution provided for this question.

    10. A quadratic equation, of the form $ax^2 + bx + c = 0$ where $a,b,c \in \mathbb{R}$, will have real roots if $b^2 - 4ac \geq 0$.

        For $2x^2 + \Big(4\sin{(\theta)}\Big)x +\cos{(2\theta)} = 0$, $a = 2, b=4\sin{(\theta)}$ and $c =\cos{(2\theta)}$.

        Thus,

        $$
        \begin{align*} \Big(4\sin{(\theta)}\Big)^2 - 4(2)\cos{(2\theta)} & \geq 0\\ 16\sin^2{(\theta)}- 8\cos{(2\theta)} & \geq 0\\ 8(2\sin^2{(\theta)} - \cos{(2\theta)} & \geq 0\\ 2\sin^2{(\theta)} - \cos{(2\theta)}) & \geq 0\\ 2\sin^2{(\theta)} - \Big(1 - 2\sin^2{(\theta)}\Big) & \geq 0\\ 4\sin^2{(\theta)} - 1 & \geq 0\\ \sin^2{(\theta)} & \geq \frac{1}{4}\\ \end{align*}
        $$

        Thus, $\sin{(\theta)} \geq \dfrac{1}{2}$ or $\sin{(\theta)} \leq -\dfrac{1}{2}$.

        Now, $\sin{(\theta)} = \dfrac{1}{2}$ when $\theta = \dfrac{\pi}{6}$ or $\dfrac{5\pi}{6}$, and $\sin{(\theta)} = -\dfrac{1}{2}$ when $\theta = \dfrac{7\pi}{6}$ or $\dfrac{11\pi}{6}$.

        Using the graphs of $y=\sin{(\theta)}$, $y=\dfrac{1}{2}$ and $y=-\dfrac{1}{2}$ (shown below), ![Graphs of y=sin(x),y=1/2,y=+1/2 intersecting at points described in solution](../../../assets/cemc/advanced-functions-and-pre-calculus/5d19ca24-solution10.png)

        We see that $\sin{(\theta)} \geq \dfrac{1}{2}$ when $\dfrac{\pi}{6} \leq \theta \leq \dfrac{5\pi}{6}$, and $\sin{(\theta)} \leq -\dfrac{1}{2}$ when $\dfrac{7\pi}{6} \leq \theta \leq \dfrac{11\pi}{6}$.

        Therefore, $2x^2 + (4\sin{(\theta)})x +\cos{(2\theta}) = 0$ has real roots when $\theta \in \left[\dfrac{\pi}{6},\dfrac{5\pi}{6}\right] \cup \left[\dfrac{7\pi}{6},\dfrac{11\pi}{6}\right]$
