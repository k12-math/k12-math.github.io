---
title: "Linearization and Newton’s Method"
source: "https://courseware.cemc.uwaterloo.ca/11/23/assignments/282"
course: "Calculus and Vectors"
---

# Linearization and Newton’s Method

## Lesson Part 1

### In This Module

<!-- -->

-   We will learn Newton's method for approximating the roots of an equation of the form $f(x)=0$.

We know that the quadratic formula will find the exact roots in the case where $f(x)$ is a quadratic polynomial, but how about the roots of a function like $f(x) = \sin(x) - x^{2}$ where there is no such formula to calculate the exact roots?

What are the roots of the equation $f(x) = \sin(x) - x^{2}$?

The fundamental tool used in this method is the tangent line approximation.

### Finding Roots

#### Question

What are the roots of the equation $ax^{2} + bx + c = 0$?

??? success "Solution"

    This equation should look very familiar. We have a well-known quadratic formula that finds the roots of any quadratic equation

    $$
    x = \dfrac{-b \pm \sqrt{b^{2}-4ac}}{2a}
    $$

    There are also formulas for finding the roots of equations involving $3^{rd}$ and $4^{th}$-degree polynomials, although they are much more complicated than the above.

    For polynomials that are degree $5$ and above, there is no such formula.

    How might we approximate the roots of such an equation? What if our equation involves functions other than polynomials?

#### Question

What are the roots of the equation $\sin(x)-x^{2}=0$?

![The two functions have two intersection points, one at x = 0 and the other unknown but close to x = 1.](../../../assets/cemc/calculus-and-vectors/3f532163-sinequad.png)

If you graph the curves $y=\sin(x)$ and $y=x^{2}$, then you will see that these functions intersect at exactly $2$ points, and hence there are exactly $2$ roots of the above equation.

One of these roots is $x=0$ but what is the value of the other root?

We cannot get an exact answer for the $2^{nd}$ root of this equation, but we can approximate the root to any degree of accuracy that we would like.

One method to do so is called Newton's method (also called the Newton-Raphson method) and is a relatively straightforward application of tangent line approximation.

### Linearization

If there is a tangent line to the curve $y=f(x)$ at the point $(a,f(a))$, then this tangent line may provide a good approximation of the curve near $x=a$.

That is, since the curve lies close to this tangent line near the point $(a,f(a))$, this line can be used to approximate the values of the function.

Recall that the equation of the line having slope $m$ and passing through the point $(x_{1}, y_{1})$ is given by

$$
y - y_{1} = m (x-x_{1})
$$

The tangent line to $y=f(x)$ at the point $x=a$ has slope $f'(a)$ and passes through the point $(a, f(a))$, and hence the equation of this tangent line is $y -f(a) = f'(a)(x-a)$ or equivalently

$$
y =f(a) + f'(a)(x-a)
$$

Of course, this formula holds provided that the tangent line does not have an infinite slope.

If $f(a)$ and $f'(a)$ can be readily calculated, then this tangent line can be useful for approximating values of $f(x)$ for $x$ near $a$. So we make the following definition:

The linearization of $f$ at $a$ is defined to be the function

$$
L(x)=f(a)+f'(a)(x-a)
$$

Here, $L(x)$ is equal to the right-hand side of the tangent line equation. By our earlier comments, we have $f(x)\approx L(x)$ if $x\approx a$. This is the idea of using a line to approximate a function. This approximation is called the linear approximation of $f(x)$ at $x=a$.

## Lesson Part 2

### Using Linearization to Approximate Square Roots

#### Example 1

Use the linearization of $f(x) = \sqrt{x}$ at $x=1$ to approximate the value of $\sqrt{1.1}$.

??? success "Solution"

    We know that if we zoom in enough on the graph of a smooth curve, then the curve is close to a straight line.

    ![](../../../assets/cemc/calculus-and-vectors/7616e783-sqrtx1.png)

    As such, the linearization of $f(x)$ at $x=1$ should provide a reasonably good approximation for the values of $f(x)$ for $x \approx 1$.

    Since $f(x)= \sqrt{x}$, we have $f'(x) = \dfrac{1}{2\sqrt{x}}$, so $f(1) = \sqrt{1} = 1$ and $f'(1) = \dfrac{1}{2\sqrt{1}} = \dfrac{1}{2}$.

    Therefore, the linearization of $f$ at $x=1$ is

    $$
    L(x) = f(1) + f'(1)(x-1) = 1 + \dfrac{1}{2}(x-1)
    $$

    ![](../../../assets/cemc/calculus-and-vectors/9d7888a0-sqrtx2.png)

    As we can see in the picture, when $x=1.1$, we have $L(1.1) \approx f(1.1)$.

    This is because the tangent line to $f(x) = 1$ is very close to the curve as long as you keep the values of $x$ close to $x = 1$. In fact, we would have to zoom in pretty close in this picture to see any difference at all between the value of $L(x)$ and the value of $f(x) = 1.1$.

    Now we use the linearization to approximate $f(1.1)$ by substituting $x = 1.1$ into the formula. We can easily calculate

    $$
    L(1.1) = 1+\dfrac{1}{2}(1.1-1)=1.05
    $$

    So, we estimate that

    $$
    \sqrt{1.1} = f(1.1)\approx L(1.1)=1.05
    $$

    That is, the linear approximation of $\sqrt{1.1}$, which is equal to $f(1.1)$, is equal to $1.05$.

    So how good is this approximation?

    Checking with a calculator, we get $\sqrt{1.1} \approx 1.0488\ldots$ and so the approximation is correct up to two decimal places.

    Now, why is this linearization useful? Well, since the square root of $1$ is an integer, $f (1)$ and $f'(1)$ are both integers and easy to calculate. And so the formula for $L (x)$ is easy to calculate. It's not so easy to calculate $f$ of values of $x$ that are near $1$, e.g., $1.1$, $1.2$, or $0.9$, $0.8$. So we use the fact that the square root of $1$ is easy to compute to approximate more difficult square roots near $1$.

    We could use the linearization of $\sqrt{x}$ at $x = 4$ in a similar way to approximate the square roots of numbers that are close to $4$. What about the square roots of values of $x$ where $x$ is not close to a perfect square?

#### Example 2

Use the linearization of $f(x)=\sqrt{x}$ at $x=1$ to approximate the value of $\sqrt{2}$.

??? success "Solution"

    From the previous example, the linearization of $f(x)=\sqrt{x}$ at $x=1$ is given by

    $$
    L(x)=1+\dfrac{1}{2}(x-1)
    $$

    ![The function square root of x at x=2 is square root 2 whereas at x=2 the value of capital L of x is 1.5.](../../../assets/cemc/calculus-and-vectors/d97929ab-sqrtx3.png)

    Since $x=2$ is farther from $x=1$, we would expect this linearization to give a worse approximation of $\sqrt{2}$ than it gave for $\sqrt{1.1}$.

    This is apparent in the graph shown.

    Here we see again the tangent line to the curve at $x = 1$ and the curve $f(x)=\sqrt{x}$. Notice that the tangent line is very close to the curve near $x = 1.1$, but much farther from the curve around $x = 2$.

    Here, we have

    $$
    L(2)=1+\dfrac{1}{2}(2-1)=1+\dfrac{1}{2}=1.5
    $$

    How good is this approximation? Using a calculator, $\sqrt{2}\approx 1.414$, so the linear approximation $\sqrt{2}=f(2)\approx L(2)$ is not correct up to a single decimal place. (Recall that the approximation of $\sqrt{1.1}=f(1.1) \approx L(1.1)$ was correct up to two decimal places.)

    So how do we approximate square roots when the value of x is not close to a perfect square? How do we approximate $\sqrt{2}$ more accurately?

### Check Your Understanding A

#### Question

Find the linearization of $f(x)=3 x^3+4 x+4$ at $x=2$.

??? success "Answer"

    $L(x)=40 x-44$

    **Feedback**

    Since $f^{\prime}(x)=9 x^2+4$ we have $f^{\prime}(2)=40$. Substituting $x=2$, we get a corresponding $y$ value of $f(2)=36$, and so the linearization is

    $$
    \begin{align*} L(x)-36 &=40(x-2) \\ L(x) &=40 x-44 \end{align*}
    $$

### Lesson Part 3

### Newton's Method

Now we're ready to introduce the topic of Newton's method. One application of the method of linearization is Newton's method.

Newton's method can be used to approximate the roots of equations of the form $f(x)=0$.

In particular, it can be used to approximate the positive root of the equation $x^2-2=0$ to any degree of accuracy we would like. (This is, of course, equivalent to approximating the value of $\sqrt{2}$ to any degree of accuracy.)

We will now introduce the theory behind Newton's method, while attempting to approximate the positive root of the equation $x^2-2=0$ more accurately.

First, we guess that the positive root of the equation $f(x)=x^2-2=0$ is near $x=3$.

![The function f of x = x squared minus 2 drawn for positive x values. The root is close to x = 1.5.](../../../assets/cemc/calculus-and-vectors/fb94a675-newton0.png)

Now, of course, we just discussed how the square root is actually around $1.4$. Well, let's pretend that we have no analysis or no immediate knowledge of the value of $\sqrt{2}$. The fact that this initial guess is so far from the exact value will actually show us how powerful Newton's method is.

The next step is to find the linearization of $f(x)$ at $x=3$:

$$
L(x)=f(3)+f'(3)(x-3)=7+6(x-3)
$$

Then, our linear approximation gives us $f(x)\approx L(x)$ for $x\approx 3$.

Since $L(x)$ is our approximation of $f(x)$, we use the $x$-intercept of $L(x)$ to approximate the $x$-intercept of $f(x)$ (that is, the root of $f(x)=0$).

If the root of $f(x)=0$ is indeed near $x=3$, then this approximation will be useful.

Here, we see a graphical representation of this process.

![The function f of x and the function capital L of x drawn as a tangent to the point x=3; it intersects the x-axis just before 2.](../../../assets/cemc/calculus-and-vectors/a5596d67-newton1.png)

Here we see a graphical representation of this process. Here we have our plotted guess $x=3$, the tangent line to the curve, or the linearization of $f (x)$ at $x= 3$, and the location of the actual root of $f (x)= 0$. In the picture, it is clear that the $x$-intercept of $L(x)$ is a better approximation to the root of $f (x)= 0$ than $x = 3$.

Setting $L(x)=0$ and solving for the $x$-intercept, we get

$$
0=7+6(x-3)\implies x-3=-\dfrac{7}{6} \implies x=3-\dfrac{7}{6}=\dfrac{11}{6}
$$

We take $x=\frac{11}{6}$ as our “updated approximation” of the root.

Now, we repeat this process, this time with $x=\frac{11}{6}$ instead of the original guess of $x=3$.

To keep track of the process we're developing, we will introduce some notation:

Let $x_{1} = 3$ denote our first guess, and let $x_{2} = \dfrac{11}{6}$ denote our second approximation.

Now, we repeat the same process with our new guess $x_{2}$.

First, we find the linearization of $f$ at $x_{2}=\dfrac{11}{6}$.

Evaluating, we have $f\left(\dfrac{11}{6}\right) = \left(\dfrac{11}{6}\right)^{2} - 2 = \dfrac{121}{36} - 2 = \dfrac{49}{36}$ and $f'\left(\dfrac{11}{6}\right) = 2 \left(\dfrac{11}{6}\right) = \dfrac{11}{3}$

Substituting these values into the equation for our tangent line approximation, we get that the linearization is

$$
L(x) = f(x_{2}) + f'(x_{2})(x-x_{2}) = \dfrac{49}{36} + \dfrac{11}{3}\left(x-\dfrac{11}{6}\right)
$$

![The line capital L of x is drawn to the point x2 and intersects the x-axis just to the left of 1.5 but to the right of the actual root.](../../../assets/cemc/calculus-and-vectors/77e669dc-newton4.png)

Now, again, look at the picture. We have our new guess $x_2$, the point $(x_2, f(x_2))$, and the tangent line drawn at that point.

Again, as we see in the picture, the $x$-intercept of this new line is even “closer” to the desired root than our second approximation $x_{2} = \dfrac{11}{6}$.

By setting $y=0$ and solving for $x$, we get the $x$-intercept:

$$
0 = \dfrac{49}{36} + \dfrac{11}{3}\left(x-\dfrac{11}{6}\right)
$$

Rearranging this equation and multiplying through by $\dfrac{3}{11}$, we get

$$
\begin{align*}\Longrightarrow x-\dfrac{11}{6} & = -\left(\dfrac{49}{36}\right)\left(\dfrac{3}{11} \right) \\ \Longrightarrow x & = \dfrac{11}{6} - \dfrac{49}{132} = \dfrac{193}{132} \end{align*}
$$

Hence the $x$-intercept is $\dfrac{193}{132} \approx 1.46$, to two decimal places.

As this guess is even better than $x_2$, we will make our next approximation $x_{3} = \dfrac{193}{132}$.

Now, here's a graphical summary of what was happening with our first three approximations. We're generating a sequence of approximations for the root $x_1$, $x_2$, $x_3$, and each one is better than the last.

![Tangent lines are drawn from each of the three approximations. We notice they are moving very close to the actual root of f of x.](../../../assets/cemc/calculus-and-vectors/b6fcb433-newtonsummary.png)

If we repeat this process, then we get the following sequence of numbers. Here we present the exact values, along with their decimal values rounded to three decimal places.

$$
\begin{align*} x_{1}&=3 \\ x_{2} &= \dfrac{11}{6} \approx 1.833 \\ x_{3} &= \dfrac{193}{132} \approx 1.462 \\ x_{4} &=\dfrac{72097}{50952} \approx 1.415 \\ x_{5} &= \dfrac{10390190017}{7346972688} \approx 1.414 \end{align*}
$$

We got the fractions for $x_4$ and $x_5$ using the help of technology.

If we look at the decimal expansion for these fractions and round it to three decimal places, we notice that the $5^{th}$ approximation, $x_{5}$, is correct up to at least three decimal places with the number $\sqrt{2}$.

In fact, if you check on your calculator, $x_{5}$ agrees with the value of $\sqrt{2}$ up to six decimal places!

Here we see the decimal expansion of $x_5$ up to eight decimal places.

$$
\begin{align*} x_{5} = \dfrac{10390190017}{7346972688} &=1.41421378 \ldots \\ \sqrt{2} &= 1.41421356\ldots \end{align*}
$$

This method for approximating roots of equations is called Newton's method (or the Newton-Raphson method).

## Lesson Part 4

### Newton's Method

Let's try and formalize this process.

Let's recap this process for finding roots of an equation $f(x) = 0$. We have the following steps:

<!-- -->

1.  Make a guess at a root of $f$ and call this guess $x_{1}$.

2.  Find the tangent line approximation to $f$, or the linearization of $f$, at $x_{1}$:

    $$
    y = f(x_{1}) + f'(x_{1})(x-x_{1})
    $$

    Remember, we did so in our example for $x_1= 3$.

    Next we find the $x$-intercept of this line. We do so by setting $y= 0$ and rearrage to solve for $x$.

    $$
    \begin{align*} 0 & = f(x_{1}) + f'(x_{1})(x-x_{1})\\ \Longrightarrow x-x_{1} & = -\dfrac{f(x_{1})}{f'(x_{1})} \\ \Longrightarrow x & = x_{1} -\dfrac{f(x_{1})}{f'(x_{1})}\end{align*}
    $$

    So here we have an equation for computing the next guess given the guess of $x_1$.

3.  Let $x_{2} = x_{1} -\dfrac{f(x_{1})}{f'(x_{1})}$, the $x$-intercept found in step 2), and now we repeat the process by returning to step 1) with $x_{2}$ in place of $x_{1}$.

Repeating this process, we generate the following sequence of approximations:

$$
\begin{align*} x_{1} & = \text{ guess at root} \\ x_{2} & = x_{1} -\dfrac{f(x_{1})}{f'(x_{1})}\\ x_{3} & = x_{2} -\dfrac{f(x_{2})}{f'(x_{2})} \\ x_{4} & = x_{3} -\dfrac{f(x_{3})}{f'(x_{3})} \\ & \vdots\end{align*}
$$

In general, if we have the $n^{th}$ term in the sequence, $x_n$, we can get the next term, $x_{n+ 1}$, using the following equation.

$$
x_{n+1} = x_{n} -\dfrac{f(x_{n})}{f'(x_{n})}
$$

Now we have a formula for generating the terms in the sequence using Newton's method without explicitly referring to tangent lines or $x$-intercepts. But it's important to remember how we derived this formula, that in fact it did come from this geometric argument. This fact will be important when later on we attempt to predict for which initial guesses will Newton's method be successful.

Under which conditions does Newton's method produce a sequence that converges to a root of $f(x)=0$?

### Check Your Understanding B

#### Question

Starting with $x_1=2$, use Newton's method to find the second approximation, $x_2$, to the root of the equation

$$
f(x)=x^3-4 x-2=0
$$

??? success "Answer"

    $x_2 =\dfrac{9}{4}$

    **Feedback**

    The second approximation, $x_2$, is calculated using the formula:

    $$
    x_2=x_1-\dfrac{f\left(x_1\right)}{f^{\prime}\left(x_1\right)}
    $$

    where $f(x)=x^3-4 x-2$, $f^{\prime}(x)=3 x^2-4$, and $x_1=2$.

    Substituting the value $x_1=2$ into the above formula gives

    $$
    \begin{aligned} x_2 &=2-\dfrac{f(2)}{f^{\prime}(2)} \\ &=2-\dfrac{(2)^3-4(2)-2}{3(2)^2-4} \\ &=2-\dfrac{-2}{8} \\ &=\dfrac{9}{4} \end{aligned}
    $$

### Lesson Part 5

### Newton's Method

#### Example 3

Starting with $x_{1} = 1$, find the $3^{rd}$ approximation $x_{3}$ to the positive root of the equation $x^{2}+x-1=0$. Check the accuracy of the approximation using the quadratic formula.

??? success "Solution"

    Let $f(x) = x^{2}+x-1$, then by the power rule, we have $f'(x) = 2x + 1$.

    Now let's apply the formula for Newton's method. Computing $x_2$, we use the following formula:

    $$
    \begin{align*} x_{1} & = 1 \\ x_{2} & = x_{1} - \dfrac{f(x_{1})}{f'(x_{1})}= 1 - \dfrac{f(1)}{f'(1)} = 1- \dfrac{(1)^2+1-1}{2(1)+1} = 1 - \dfrac{1}{3} = \dfrac{2}{3} \end{align*}
    $$

    Simplifying this expression, we get an answer of $\dfrac{2}{3}$. Therefore, our second approximation is equal to $\dfrac{2}{3}$.

    Finally, we need to find the third approximation, $x_3$, using the same formula, but with $x_2$ in place of $x_1$.

    $$
    x_{3} =x_2 - \dfrac{f(x_2)}{f'(x_2)}=\dfrac{2}{3} - \dfrac{f\left(\frac{2}{3}\right)}{f'\left(\frac{2}{3}\right)} = \dfrac{2}{3} - \dfrac{\frac{1}{9}}{\frac{7}{3}} = \dfrac{13}{21}
    $$

    Therefore, our third approximation, as asked for in the question, is $\dfrac{13}{21}$.

    Now, since we started with a quadratic equation, we can, of course, find the exact value of this route using the quadratic formula.

    Since $a= 1$, $b= 1$, and $c-1$, we have

    $$
    x = \dfrac{-1 \pm \sqrt{1^{2} - 4(1)(-1)}}{2(1)} = \dfrac{-1 \pm \sqrt{5} }{2}
    $$

    Exactly one of these roots is positive, which is the root we're looking for. So the positive root is

    $$
    x = \dfrac{-1+\sqrt{5}}{2} \approx 0.618
    $$

    Using our calculator and rounding to three decimal places, we get that $x$ is approximately equal to $0.618$.

    If we check out the decimal expansion of $x_{3} = \dfrac{13}{21} \approx 0.619$, our approximation was correct up to two decimal places.

    Now at this point, you should ask yourself, what happens if we start with $x_{1} = -1$ instead? What about $x_{1} = 0$?

    Now would be a good time to pause the lesson and work out the third approximation's $x_3$ for each of these two cases. Are they similar approximations to the case of $x_1= 1$? Are they different? How different?

#### Remarks

For certain functions $f(x)$ and guesses $x_{1}$, the sequence of numbers generated by Newton's method $x_{1}, x_{2} ,x_{3},\ldots$ will converge to a root of the equation $f(x)=0$ quite quickly (like in the previous examples).

However, in many cases, the sequence may converge very slowly, or not at all.

This is often the case if the tangent line to $f$ at $x_{1}$ is close to horizontal.

Can you explain why?

What happens if the equation, $f(x) = 0$, has more than one root? This was the case in example 1 and example 2. Will different guesses converge to different roots?

Now it's time to explore the given Maple worksheet. Here, you be asked to use Newton's method to attempt to locate roots of various equations. The goal is to think about what types of guesses are successful or unsuccessful. Can you figure out why, geometrically, this might be the case?

Another question to ask is how sensitive is Newton's method to your initial guess. Can initial guesses that are very close together generate vastly different sequences? Try and figure out what happens in the case of multiple roots. Once you finish, come back, and we'll try and summarize this worksheet with a final example.

### Check Your Understanding C

#### Question

Consider the function $f(x)=x^3-4 x-2$ and suppose that Newton's method is being used to find the root of the equation $f(x)=0$. If you are given the $n$th approximation, $x_n$, to the root, then which of the following formulas computes the $(n+1)$ st approximation to the root?

<!-- -->

a.  $x_{n+1}=x_n-\dfrac{x_n^3-4 x_n-2}{3 x_n^2-4}$
b.  $x_{n+1}=x_n+\dfrac{3 x_n^3-4}{x_n^3-4 x_n-2}$
c.  $x_{n+1}=x_n+\dfrac{x_n^3-4 x_n-2}{3 x_n^2-4}$
d.  $x_{n+1}=x_n-\dfrac{3 x_n^3-4}{x_n^3-4 x_n-2}$

??? success "Answer"

    <!-- -->

    a.  $x_{n+1}=x_n-\dfrac{x_n^3-4 x_n-2}{3 x_n^2-4}$

    **Feedback**

    The formula for Newton's method is:

    $x_{n+1}=x_n-\dfrac{f\left(x_n\right)}{f^{\prime}\left(x_n\right)}$

    Since $f(x)=x^3+4 x-2$ we have $f^{\prime}(x)=3 x^2-4$. Substituting the variable $x_n$ into the expressions for $f(x)$ and $f^{\prime}(x)$ results in the formula:

    $x_{n+1}=x_n-\dfrac{x_n^3-4 x_n-2}{3 x_n^2-4}$

## Investigation

See the investigation in the side navigation.

## Lesson Part 6

### Newton's Method

#### Example 4

The equation $x^{3} - 4x -1 = 0$ has three real roots, exactly one of which is positive. Find the value of the positive root correct to five decimal places.

??? success "Solution"

    Here we have a cubic equation. So naturally, the first thing to do is see if we can factor it. First, we check if the equation has any rational roots.

    By the rational roots theorem, the only possible rational roots are $\pm 1$ and so we check $f(-1) = (-1)^{3} - 4(-1) - 1 = 2$ and $f(1) = (1)^{3} - 4(1) - 1 = -4$ neither of which is equal to $0$. So we conclude that the equation has no rational roots.

    Since we cannot factor the cubic polynomial easily, we will use Newton's method to locate the positive root.

    Let's generate Newton's formula. Let $f(x) = x^{3} - 4x - 1$, then $f'(x) = 3x^{2} - 4$.

    Therefore, the formula for Newton's method is given by

    $$
    x_{n+1} = x_{n} - \dfrac{f(x_{n})}{f'(x_{n})} = x_{n} - \dfrac{x_{n}^{3} - 4x_{n} - 1}{3x_{n}^{2} - 4}
    $$

    for all $n \geq 1$. That is, this formula holds for all approximations past our first guess.

    Since we are looking for a positive root, let's start with a positive number as our guess: $x_{1} = 1$.

    Using the formula for Newton's method, we generate the following sequence of approximations:

    $$
    x_{2} = x_{1} - \dfrac{x_{1}^{3} - 4x_{1} - 1}{3x_{1}^{2} - 4} = 1 - \dfrac{(1)^{3} - 4(1) - 1}{3(1)^{2} - 4} = 1 - \dfrac{(-4)}{(-1)} = 1 - 4 = -3
    $$

    So right away, we see something going wrong. If we're looking for a sequence that approaches a positive root, our next approximation has already moved to a negative number. If we continue on and compute $x_3$ using the same formula, now with $x_2 = -3$, then we get

    $$
    \begin{align*} x_{3} & =x_{2} - \dfrac{x_{2}^{3} - 4x_{2} - 1}{3x_{2}^{2} - 4} = -3 - \dfrac{(-3)^{3} - 4(-3) - 1}{3(-3)^{2} - 4} \\ & = -3 - \dfrac{(-16)}{(23)} = -3 + \dfrac{16}{23} \\ & = -\dfrac{53}{23} \approx -2.30435 \end{align*}
    $$

    Okay, so we have another negative number. But it is moving in the positive direction. If we compute $x_4$, $x_5$, and $x_6$, we get the following approximations rounded to five decimal places.

    $$
    \begin{align*} x_{4} & \approx -1.96749 \\ x_{5} & \approx -1.86947 \\ x_{6} & \approx -1.86087 \end{align*}
    $$

    It looks as though this sequence is approaching a number. But the sequence seems to be approaching a number around $-1.86$, and so we suspect that we have chosen a bad guess $x_{1}$ for finding the positive root.

    In fact, this sequence is approaching one of the negative roots of the equation.

    Hopefully, if you looked at the Maple worksheet, you figured out that your best chance for success with Newton's method is to find a guess, $x_1$, that's as close as possible to the root you're trying to find.

    To determine a better initial guess, we need further analysis to narrow down the location of the positive root. Let's do so without trying to graph the function.

    If we evaluate the function, $f$, at various small integer values, $x=0, 1, 2, 3, \ldots$, we get the following. Hopefully, we'll get lucky and figure out a way to locate the root.

    $$
    \begin{align*} f(0) & = -1\\ f(1) & = -4\\ f(2)& = -1\\ f(3) & = 14 \end{align*}
    $$

    So here we see the function go from a negative value to a positive value.

    Since $f(2)=-1$ is negative and $f(3) =14$ is positive, we conclude that we must have a root in the interval $[2,3]$. Why can we conclude that?

    The continuous polynomial must cross the $x$-axis at some point between $x=2$ and $x=3$.

    Therefore, there must be some number $a$ in the interval $(2,3)$ such that $f(a)=0$.

    A formal justification of this fact is the content of what is called the intermediate value theorem.

    This theorem is generally presented in any university calculus class.

    Since $f(2)=-1$ is much closer to zero than $f(3)=14$, we suspect that the root may be closer to $2$ and so we choose $x_{1} = 2$.

    Again, we apply Newton's method. Notice that we do get positive numbers.

    $$
    \begin{align*} x_{1} & =2 \\ x_{2} & =x_{1} - \dfrac{x_{1}^{3} - 4x_{1} - 1}{3x_{1}^{2} - 4} = 2 - \dfrac{(2)^{3} - 4(2) - 1}{3(2)^{2} - 4} = 2 - \dfrac{(-1)}{(8)} = 1+ \dfrac{1}{8} = \dfrac{17}{8} = 2.125 \\ x_{3} & \approx 2.114975450 \\ x_{4} & \approx 2.114907545 \\ x_{5} & \approx 2.114907541 \end{align*}
    $$

    We've expanded the fractions and rounded them to nine decimal places of accuracy. It appears that this sequence is settling down.

    Since $x_{4}$ and $x_{5}$ agree on (at least) five decimal places, we conclude that the positive root of the equation, to five decimal places of accuracy, is $x = 2.11491$.

## Lesson Part 7

### Newton's Method

#### Example 4

The equation $x^{3} - 4x -1 = 0$ has three real roots, exactly one of which is positive. Find the value of the positive root correct to five decimal places.

??? success "Solution"

    Why was $x_{1} = 1$ a bad guess, while $x_{1} = 2$ was a good guess?

    Generally, the best guesses are numbers $x_{1}$ that are relatively close to the root in question.

    What does relatively close mean? That's a little vague. Well, it's vague, because that depends on the function being considered. There's no absolute way of defining how close you need to be to the root to have success.

    Consider the graph of the cubic $f(x) = x^{3} - 4x - 1$.

    ![f of x has three roots: one near negative 2, one negative, but near zero, and the third just past positive 2.](../../../assets/cemc/calculus-and-vectors/0ea57228-cubic1.png)

    The three roots lie in the intervals $[-2,-1]$, $[-1,0]$, and $[2,3]$.

    (Note that we can also locate the intervals in which the two negative roots lie by evaluating the function $f$ at various negative points $x=-1,-2,-3,\dots$)

    Now, let's discuss briefly what happens if we pick $x_1$ to be these various interval endpoints.

    <!-- -->

    -   If we choose $x_{1}=-2$ or $x_{1}=-1$, then the sequence approaches the root in the interval $[-2, -1]$.
    -   If we choose $x_{1}=0$, then the sequence approaches the root in the interval $[-1,0]$.
    -   If we choose $x_{1} =2$ or $x_{1} = 3$, then the sequence approaches the positive root.

    It looks like within reason, if we pick these endpoints to be our starting guesses, then the generated sequences are converging to roots that are pretty close to the starting point.

    But recall that we had this strange behavior for $x_1= 1$. Can you see why $x_{1} = 1$ generated a sequence approaching the root in the interval $[-2,-1]$ instead of the other two roots that are actually closer?

    ![The point (1, f of 1) lies near a local minimum on the function f of x.](../../../assets/cemc/calculus-and-vectors/96ecd202-cubic5.png)

    This has everything to do with the fact that the slope of $f(x)$ around $x=1$ is close to horizontal. What is the tangent line at that point going to look like, and what is its corresponding $x$-intercept. In other words, what $x_2$ will that generate?

    As you can see in the picture, the $x$-intercept of the tangent line drawn to $(1, f (1))$ is negative. It moves us from a positive number to a number so negative it's moved past all three roots.

    ![](../../../assets/cemc/calculus-and-vectors/f66a3ddb-cubic6.png)

    What would happen with other initial guesses $x_1$. To further examine the sensitivity of Newton's method to the initial guess chosen, we present the following summary.

    In this table, we present many initial guesses, $x_1$ ranging from $- 1000$ to $1000$. In the right hand column, you'll see a particular approximation from the sequence. The particular term from the sequence that is given represents the time at which the sequence has stopped changing on the first two decimal places. For example, if we choose $x_1$ to be equal to $- 1000$, we see that $x_{19}$ is equal to $-1.86$ up to two decimal places. And moreover, $x_{20}$, $x_{21}$, and every other term in the sequence will agree with $x_{19}$ on the first two decimal places.

    Now take a second to have a look at this table and see what you notice.

    |   |   |
    | --- | --- |
    | $x_{1}$ | Correct to two<br> decimal places |
    | $-1000$ | $x_{19} = -1.86\ldots$ |
    | $-100$ | $x_{14} = -1.86\ldots$ |
    | $-30$ | $x_{11} = -1.86\ldots$ |
    | $-5$ | $x_{7} = -1.86\ldots$ |
    | $-3$ | $x_{5} = -1.86\ldots$ |
    | $-2$ | $x_{3} = -1.86\ldots$ |
    | $-1.2$ | $x_{8} = -1.86\ldots$ |
    | $-1.1$ | $x_{7} = 2.11\ldots$ |
    | $-1$ | $x_{7} = -1.86\ldots$ |
    | $-0.9$ | $x_{4} = -0.25\ldots$ |
    | $-0.5$ | $x_{3} = -0.25\ldots$ |
    | $0$ | $x_{2} = -0.25\ldots$ |
    | $0.5$ | $x_{4} = -0.25\ldots$ |
    | $0.8$ | $x_{7} = -0.25\ldots$ |
    | $0.9$ | $x_{5} = -1.86\ldots$ |
    | $1$ | $x_{6} = -1.86\ldots$ |
    | $1.1$ | $x_{9} = -1.86\ldots$ |
    | $1.2$ | $x_{10} = 2.11\ldots$ |
    | $2$ | $x_{3} = 2.11\ldots$ |
    | $3$ | $x_{5} = 2.11\ldots$ |
    | $5$ | $x_{6} = 2.11\ldots$ |
    | $30$ | $x_{11} = 2.11\ldots$ |
    | $100$ | $x_{14} = 2.11\ldots$ |
    | $1000$ | $x_{20}= 2.11\ldots$ |

    It seems like, within reason, if we pick $x_1$ to be around the point $- 1.86$, then our sequence converges to $- 1.86$. Similarly for numbers around $- 0.25$, they seem to converge for the most part to the root $- 0.25$. And the same thing holds for the root $2.11$.

    Now, you'll see that there's two problems with this pattern. At $- 1.1$, which is relatively close to $- 1.86$, we have this sequence converging to the root $2.11$. And then we go back at $- 1$ to converging to $- 1.86$ again.

    A similar strange thing happens around the point positive $1$. Here we see this area where instead of converging to the closest roots either $- 0.25$ or $2.11$, we're converging to the most negative root, $- 1.86$.

    If you have a look at the graph of $f(x)$, then you'll see that these problem areas correspond quite nicely to the areas where the tangent line to the function $f(x)$ is close to horizontal. So have a look at the function and draw some tangent lines around these problem areas and try and figure out geometrically why these sequences are behaving the way that they do.

    One other thing to note is that the farther we get from the root in question with our starting guess, the longer it takes for the sequences to converge. For example, if we start with $x_1= 1000$, right at the bottom of the table, then we don't see convergence on the first two decimal places until we get to the $20^{th}$ approximation. In contrast, if we start with $x_1= 2$, then we see this convergence after only three approximations. If you look at the graph again, can you see why this happens in terms of tangent lines and x-intercepts?

    ![The tangent drawn to x=2 has an x-intercept much closer to the actual root (e.g., it's a steep line), whereas the tangent drawn to x=1 has an x-intercept far from the nearest root (e.g., it's a flatter line).](../../../assets/cemc/calculus-and-vectors/29aa6534-cubic7.png)

    Observe that the success of Newton's method can be very sensitive to small changes in the initial guess, $x_{1}$.

    (For example, $x_{1} = 1.2$ would have been successful in locating the positive root, but $x_{1}=1.1$ would have failed.)

    So in this particular example, a difference of $0.1$ makes a huge difference to the sequence generated.

    In fact, there are cases where a small change in the guess $x_{1}$ can mean the difference between a sequence which approaches a root, and a sequence that does not approach any number at all.

    You will explore such examples in the student exercises.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 2: Check Your Understanding A | Question 01 |
| Lesson Part 4: Check Your Understanding B | Question 03 |
| Lesson Part 5: Check Your Understanding C | Question 04 |

## Review

### Question 01

Find the linearization of $f(x)=3 x^3+4 x+4$ at $x=2$.

??? success "Answer"

    $L(x)=40 x-44$

    **Feedback**

    Since $f^{\prime}(x)=9 x^2+4$ we have $f^{\prime}(2)=40$. Substituting $x=2$, we get a corresponding $y$ value of $f(2)=36$, and so the linearization is

    $$
    \begin{align*} L(x)-36 &=40(x-2) \\ L(x) &=40 x-44 \end{align*}
    $$

### Question 02

Suppose the tangent line to the curve $y=f(x)$ at the point $(3,1)$ has the equation:

$$
y=3 x-8
$$

If Newton's method is used to find a root of the equation $f(x)=0$, and the first approximation is $x_1=3$, then what is the second approximation $x_2$?

??? success "Answer"

    $x_2=\dfrac{8}{3}$

    **Feedback**

    If Newton's Method is used, with initial guess $x_1$, then the second approximation to the root is given by the formula:

    $$
    x_2=x_1-\dfrac{f\left(x_1\right)}{f^{\prime}\left(x_1\right)}
    $$

    Since the equation of the tangent line at $x=x_1=3$ is $y=3 x-8$, we must have $f^{\prime}\left(x_1\right)=f^{\prime}(3)=3$ (the slope of this tangent line). We are given that $f\left(x_1\right)=f(3)=1$ and so we have:

    $$
    \begin{aligned} x_2 &=x_1-\dfrac{f\left(x_1\right)}{f^{\prime}\left(x_1\right)} \\ &=3-\dfrac{f(3)}{f^{\prime}(3)} \\ &=3-\dfrac{(1)}{(3)} \\ &=3-\dfrac{1}{3}=\dfrac{8}{3} \end{aligned}
    $$

### Question 03

Starting with $x_1=2$, use Newton's method to find the second approximation, $x_2$, to the root of the equation

$$
f(x)=x^3-4 x-2=0
$$

??? success "Answer"

    $x_2 =\dfrac{9}{4}$

    **Feedback**

    The second approximation, $x_2$, is calculated using the formula:

    $$
    x_2=x_1-\dfrac{f\left(x_1\right)}{f^{\prime}\left(x_1\right)}
    $$

    where $f(x)=x^3-4 x-2$, $f^{\prime}(x)=3 x^2-4$, and $x_1=2$.

    Substituting the value $x_1=2$ into the above formula gives

    $$
    \begin{aligned} x_2 &=2-\dfrac{f(2)}{f^{\prime}(2)} \\ &=2-\dfrac{(2)^3-4(2)-2}{3(2)^2-4} \\ &=2-\dfrac{-2}{8} \\ &=\dfrac{9}{4} \end{aligned}
    $$

### Question 04

Consider the function $f(x)=x^3-4 x-2$ and suppose that Newton's method is being used to find the root of the equation $f(x)=0$. If you are given the $n$th approximation, $x_n$, to the root, then which of the following formulas computes the $(n+1)$ st approximation to the root?

<!-- -->

a.  $x_{n+1}=x_n-\dfrac{x_n^3-4 x_n-2}{3 x_n^2-4}$
b.  $x_{n+1}=x_n+\dfrac{3 x_n^3-4}{x_n^3-4 x_n-2}$
c.  $x_{n+1}=x_n+\dfrac{x_n^3-4 x_n-2}{3 x_n^2-4}$
d.  $x_{n+1}=x_n-\dfrac{3 x_n^3-4}{x_n^3-4 x_n-2}$

??? success "Answer"

    <!-- -->

    a.  $x_{n+1}=x_n-\dfrac{x_n^3-4 x_n-2}{3 x_n^2-4}$

    **Feedback**

    The formula for Newton's method is:

    $x_{n+1}=x_n-\dfrac{f\left(x_n\right)}{f^{\prime}\left(x_n\right)}$

    Since $f(x)=x^3+4 x-2$ we have $f^{\prime}(x)=3 x^2-4$. Substituting the variable $x_n$ into the expressions for $f(x)$ and $f^{\prime}(x)$ results in the formula:

    $x_{n+1}=x_n-\dfrac{x_n^3-4 x_n-2}{3 x_n^2-4}$

## Exercises

1.  Find the linearization of the given function at the given point.

    <!-- -->

    a.  $f(x) = x^{3} + 2x^{2} - 5$, $x=1$
    b.  $f(x) = x^{4} - x^{3} + 3x$, $x = 2$
    c.  $f(x) = \dfrac{x^{3} - 2}{x^{2} +1}$, $x=-1$

2.  Find the linearization of the given function at the given point, then use it to approximate the given value. Compare these approximations to the value computed by your calculator.

    <!-- -->

    a.  $f(x) = \sqrt{x}$ at $x = 4$ to approximate $\sqrt{3.9}$
    b.  $f(x) = \dfrac{1}{x}$ at $x=1$ to approximate $\dfrac{1}{0.99}$
    c.  $f(x) = \sqrt{3x+9}$ at $x=0$ to approximate $\sqrt{9.2}$

3.  <!-- -->

    a.  Use the linear approximation of $f(x) = \sqrt{x}$ at $x=4$ to approximate the value of $\sqrt{3}$.
    b.  Starting with $x_{1} = 2$, use Newton's method to find $x_{2}$, the second approximation to the positive root of the equation $x^{2} - 3 = 0$.
    c.  Compare the approximations from a) and b) to the value of $\sqrt{3}$ given by your calculator.

4.  <!-- -->

    a.  Use the linear approximation of $f(x) = \sqrt[3]{x+1}$ at $x=0$ to approximate the value of $\sqrt[3]{2}$.
    b.  Starting with $x_{1} = 1$, use Newton's method to find $x_{3}$, the third approximation to the positive root of the equation $x^{3} - 2=0$.
    c.  Compare the approximations from a) and b) to the value of $\sqrt[3]{2}$ given by your calculator.

5.  Use Newton's method with the given initial guess $x_{1}$ to find $x_{2}$, the second approximation of the root of the given equation.

    <!-- -->

    a.  $x^{7} + 4 = 0$, $x_{1} = -1$
    b.  $2x - 2x^{3} +1=0$, $x_{1} = 1$
    c.  $x^{5} - 2x + 2$, $x_{1} = -2$

6.  Use Newton's method with the given initial guess $x_{1}$ to find $x_{3}$, the third approximation of the root of the given equation. (Answer to $5$ decimal places.)

    <!-- -->

    a.  $\dfrac{1}{3}x^{3}+x+5 = 0$, $x_{1} = -3$
    b.  $x^{5} +x^{4} + 2x - 1$, $x_{1} = 0$
    c.  $3-x^{5} = 0$, $x_{1} = 1$

7.  <!-- -->

    a.  Use Newton's method with $x_{1}=2$ to find the fourth approximation $x_{4}$ of the root of the quadratic equation $x^{2} -2x+1=0$. Compare this approximation to the exact value of the root, found by factoring the given equation.
    b.  Use Newton's method with $x_{1}=-2$ to find the third approximation $x_{3}$ of the *negative* root of the quadratic equation $x^{2} +x-3= 0$. Compare this approximation with the value of the root obtained using the quadratic formula.

8.  <!-- -->

    a.  Explain, both computationally and in terms of $x$-intercepts of tangent lines, why Newton's method fails if $f'(x_{1}) = 0$.

    b.  For each of the given initial guesses, determine graphically what happens if Newton's method is used to find the roots of the equation $f(x) = 0$, for the function $f(x)$ in the diagram. ![StewartGraph.pdf](../../../assets/cemc/calculus-and-vectors/2c64376e-exercise8b.png)

        <!-- -->

        i.  $x_1 = 0$
        ii. $x_1 = 1$
        iii. $x_1 = 2$
        iv. $x_1 = 3$
        v.  $x_1 = 4$
        vi. $x_1 = 5$

9.  Use Newton's method to approximate the root of the equation $x^{5}+3x+2= 0$ that lies in the interval $[-1,0]$ correct to $3$ decimal places.

10. Use Newton's method to approximate the root of the equation $3x-x^{3}+4=0$ that lies in the interval $[2,3]$ correct to $3$ decimal places.

11. Let $f(x) = x^{5}-3x+1$.

    <!-- -->

    a.  Calculate $f(x)$ for $x = 0, \pm 1, \pm 2, \pm 3$ and use this data to narrow down the locations of the three real roots of the equation $f(x) = 0$.
    b.  Use Newton's method to find the negative root of the equation $f(x) = 0$ correct to $5$ decimal places.

12. Use Newton's method to find all the roots of the equation $x^{3}-5x+1= 0$ correct to $5$ decimal places. You may want to first graph the function, using technology, to aid with the selection of the initial guesses.

**Note:** For the remaining questions below, use the investigation accompanying this module.

<!-- -->

13. Answer the following questions about Newton's method applied to the equation $x^{3}+2x^{2}-x+1 = 0$.

    <!-- -->

    a.  Compute the first $10$ approximations of the root of the equation starting with $x_{1} = -1$. Describe what is happening to the sequence in terms of convergence. Can you explain, graphically, why this is happening?
    b.  Repeat part a) with $x_{1} = -2$.
    c.  Repeat part a) with $x_{1} = -1.6$.
    d.  Repeat part a) with $x_{1}=-1.55$.
    e.  Find the value of the root correct to $9$ decimal places.

14. Answer the following questions about Newton's method applied to the equation $\cos(x) =x$.

    <!-- -->

    a.  Compute the first $10$ approximations of the root of the equation starting with $x_{1}=-3$. Describe what is happening to the sequence in terms of convergence.
    b.  Repeat part a) with $x_{1} = 3$.
    c.  Repeat part a) with $x_{1} = 0$.
    d.  Repeat part a) with $x_{1}=2$.
    e.  Find the value of the root correct to $9$ decimal places.

15. Calculate the following numbers to $9$ decimal places of accuracy.

    <!-- -->

    a.  The positive root of the equation $x^{4} + x-1=0$.
    b.  The root of the equation $5^{x}+x = 0$.
    c.  The two real roots of the equation $5\sin(x) = x^{2}$.
    d.  The three real roots of the equation $x^5+3x^4+2x^3+x^2-1 = 0$.

??? success "Answers"

    1.  <!-- -->

        a.  $y = -2 + 7(x-1)$
        b.  $y = 14 + 23(x-2)$
        c.  $y = -\dfrac{3}{2}$

    2.  Answers may have varying degrees of accuracy.

        <!-- -->

        a.  $\sqrt{3.9} \approx 1.975$
        b.  $\dfrac{1}{0.99} \approx 1.01$
        c.  $\sqrt{9.2} \approx 3.0\overline{3}$

    3.  <!-- -->

        a.  $1.75$
        b.  $1.75$
        c.  $\sqrt{3} = 1.732...$

    4.  Answers may have varying degrees of accuracy.

        <!-- -->

        a.  $\dfrac{\sqrt{3}}{2} \approx 1.\overline{3}$
        b.  $\dfrac{91}{72} = 1.263\overline{8}$
        c.  $\sqrt[3]{2} \approx 1.25992105$

    5.  <!-- -->

        a.  $x_{2} = -\frac{10}{7} = -1.42857...$
        b.  $x_{2} = \frac{5}{4} =1.25$
        c.  $x_{2} = -\frac{5}{3} =-1.\overline{6}$

    6.  <!-- -->

        a.  $x_3 \approx -2.08447$
        b.  $x_3 \approx 0.4\overline{6}$
        c.  $x_3 \approx 1.27618$

    7.  <!-- -->

        a.  $x_{4} = \frac{9}{8} = 1.125$ and $x = 1$
        b.  $x_{4} = -\frac{76}{33} = -2.\overline{30}$ and $x = \dfrac{-1 - \sqrt{13}}{2} =-2.302775638...$

    8.  <!-- -->

        a.  See solutions.

        b.  <!-- -->

            i.  Will not converge.
            ii. Will not converge.
            iii. Will converge.
            iv. Will converge.
            v.  Will not converge.
            vi. Will converge.

    9.  $x \approx -0.633$

    10. $x \approx 2.196$

    11. <!-- -->

        a.  The roots are located in the intervals $[-2,-1]$, $[0,1]$, and $[1,2]$.
        b.  $x \approx -1.38879$

    12. The root in the interval $[-2,-1]$, correct to $5$ decimal places, is $x=-2.33006$. The root in the interval $[-0,1]$, correct to $5$ decimal places, is $x=0.20164$. The root in the interval $[1,2]$, correct to $5$ decimal places, is $x=2.12842$.

    13. <!-- -->

        a.  The sequence does not appear to be approaching any number. If this sequence does converge to the root, then it does so very slowly. Computing more terms,

            |   |   |
            | --- | --- |
            | $n$ | $x_{n}$ |
            | $1$ | $-1$ |
            | $2$ | $-0.5$ |
            | $3$ | $-0.1428571429$ |
            | $4$ | $-0.6389961391$ |
            | $5$ | $-0.1217062548$ |
            | $6$ | $-2.062495846$ |
            | $7$ | $-1.252022425$ |
            | $8$ | $-0.6957319643$ |
            | $9$ | $-0.1983316855$ |
            | $10$ | $-10.21493136$ |

        b.  The sequence converges to the root $x \approx -2.546818277$. The seventh approximation is correct up to $9$ decimal places.

            |   |   |
            | --- | --- |
            | $n$ | $x_{n}$ |
            | $1$ | $-2$ |
            | $2$ | $-3$ |
            | $3$ | $-2.642857143$ |
            | $4$ | $-2.552551853$ |
            | $5$ | $-2.546840564$ |
            | $6$ | $-2.546818278$ |
            | $7$ | $-2.546818277$ |
            | $8$ | $-2.546818277$ |
            | $9$ | $-2.546818277$ |
            | $10$ | $-2.546818277$ |

        c.  The sequence converges slowly to the root $x \approx -2.546818277$. The tenth approximation is correct up to $4$ decimal places.

            |   |   |
            | --- | --- |
            | $n$ | $x_{n}$ |
            | $1$ | $-1.6$ |
            | $2$ | $-14.54285714$ |
            | $3$ | $-9.958906378$ |
            | $4$ | $-6.926602629$ |
            | $5$ | $-4.944072932$ |
            | $6$ | $-3.687863745$ |
            | $7$ | $-2.958603275$ |
            | $8$ | $-2.628459740$ |
            | $9$ | $-2.551017306$ |
            | $10$ | $-2.546830250$ |

        d.  The sequence may be converging to the root extremely slowly. Computing more terms,

            |   |   |
            | --- | --- |
            | $n$ | $x_{n}$ |
            | $1$ | $-1.55$ |
            | $2$ | $-485.7000000$ |
            | $3$ | $-324.0232945$ |
            | $4$ | $-216.2393626$ |
            | $5$ | $-144.3842188$ |
            | $6$ | $-96.48201259$ |
            | $7$ | $-64.54905809$ |
            | $8$ | $-43.26323051$ |
            | $9$ | $-29.07696912$ |
            | $10$ | $-19.62607091$ |

        e.  $x \approx -2.54681828$

    14. <!-- -->

        a.  The sequence does not appear to be approaching any number. *If we compute more terms, however, then we see that the sequence actually does converge to the root, but it does so very slowly. The approximation $x_{20}$ is correct up to $3$ decimal places and $x_{22}$ is correct up to $9$*.

            |   |   |
            | --- | --- |
            | $n$ | $x_{n}$ |
            | $1$ | $-3$ |
            | $2$ | $-0.659734163$ |
            | $3$ | $3.085848128$ |
            | $4$ | $-0.782896988$ |
            | $5$ | $4.279716763$ |
            | $6$ | $-46.71258265$ |
            | $7$ | $29.58961528$ |
            | $8$ | $-889.5780099$ |
            | $9$ | $-291.4501799$ |
            | $10$ | $-558.1242731$ |

        b.  The sequence converges to the root $x \approx 0 .739085133$. The seventh approximation is correct up to $9$ decimal places.

            |   |   |
            | --- | --- |
            | $n$ | $x_{n}$ |
            | $1$ | $-3$ |
            | $2$ | $-0.496558179$ |
            | $3$ | $2.131003846$ |
            | $4$ | $0.689662720$ |
            | $5$ | $0.7396529976$ |
            | $6$ | $0.7390852044$ |
            | $7$ | $0.7390851332$ |
            | $8$ | $0.7390851332$ |
            | $9$ | $0.7390851332$ |
            | $10$ | $0.7390851332$ |

        c.  The sequence converges quickly to the root $x \approx 0.739085133$. The fifth approximation is correct up to $9$ decimal places.

            |   |   |
            | --- | --- |
            | $n$ | $x_{n}$ |
            | $1$ | $0$ |
            | $2$ | $1$ |
            | $3$ | $0.7503638679$ |
            | $4$ | $0.7391128909$ |
            | $5$ | $0.7390851334$ |
            | $6$ | $0.7390851332$ |
            | $7$ | $0.7390851332$ |
            | $8$ | $0.7390851332$ |
            | $9$ | $0.7390851332$ |
            | $10$ | $0.7390851332$ |

        d.  The sequence converges quickly to the root $x \approx 0.739085133$. The fourth approximation is correct up to $9$ decimal places.

            |   |   |
            | --- | --- |
            | $n$ | $x_{n}$ |
            | $1$ | $2$ |
            | $2$ | $0.734536169$ |
            | $3$ | $0.7390897242$ |
            | $4$ | $0.7390851332$ |
            | $5$ | $0.7390851332$ |
            | $6$ | $0.7390851332$ |
            | $7$ | $0.7390851332$ |
            | $8$ | $0.7390851332$ |
            | $9$ | $0.7390851332$ |
            | $10$ | $0.7390851332$ |

        e.  $x \approx 0.739085133$

    15. <!-- -->

        a.  $x \approx 0.724491959$
        b.  $x \approx -0.469621923$
        c.  $x=0$ and $x \approx 2.085934584$
        d.  $x \approx -2.28$, $x = -1$, and $x \approx 0.56$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  $f'(x) = \dfrac{1}{2\sqrt{x}}$ by the power rule, and so $f(4) = \sqrt{4} = 2$ and $f'(4) = \dfrac{1}{2\sqrt{4}} = \dfrac{1}{4}$. Therefore, the linearization of $f$ at $x=4$ is

            $$
            L(4) = f(4) + f'(4)(x-4) = 2 + \frac{1}{4}(x-4)
            $$

            When $x = 3.9$, we have

            $$
            L(3.9) = 2 + \frac{1}{4}(3.9-4) = 2 + \frac{-0.1}{4} = 2 - 0.025 = 1.975
            $$

            and so we estimate that

            $$
            \sqrt{3.9} = f(3.9) \approx y = 1.975
            $$

            *(The actual value is $1.9748\ldots$)*

        b.  Since $f(x) = \dfrac{1}{x} = x^{-1}$, we find $f'(x) = -x^{-2} = - \dfrac{1}{x^{2}}$ by the power rule. Therefore, we have $f(1) =\dfrac{1}{1} = 1$ and $f'(1) = - \dfrac{1}{(1)^{2}} = -1$ and so the linearization of $f$ at $x=1$ is

            $$
            L(1) = f(1) + f'(1)(x-1) = 1 - 1(x-1) = 2-x.
            $$

            When $x=0.99$, we have

            $$
            L(0.99) = 2 - (0.99) = 1.01
            $$

            and so we estimate that

            $$
            \frac{1}{0.99} = f(0.99) \approx y = 1.01
            $$

            *(The actual value is $1.\overline{01}$)*

        c.  Since $f(x) = \sqrt{3x+9}=(3x+9)^{\frac{1}{2}}$, we have $f'(x) = \dfrac{1}{2} (3x+9)^{-\frac{1}{2}} (3)$ using the power rule and the chain rule. Simplifying this expression, we get

            $$
            f'(x) = \frac{3}{2\sqrt{3x+9}}
            $$

            So, we have $f(0) = \sqrt{3(0)+9} = 3$ and $f'(0) = \dfrac{3}{2\sqrt{3(0)+9}}= \dfrac{3}{2 \cdot 3} = \dfrac{1}{2}$ and hence the linearization of $f$ at $x=0$ is

            $$
            L(0) = f(0) + f'(0)(x-0) = 3 + \frac{1}{2}x
            $$

            We would like to approximate $\sqrt{9.2}$ using this linearization. If we solve the equation $3x+9 = 9.2$, then we get $x = \dfrac{0.2}{3} = \dfrac{1}{15}$, and so $f\left(\dfrac{1}{15}\right) = \sqrt{9.2}$.

            Therefore, we are looking for an approximation of $f(x)$ at $x=\dfrac{1}{15} \approx 0.07$, which is reasonably close to zero. If $x=\dfrac{1}{15}$, then we have

            $$
            L\left(\dfrac{1}{15}\right) = 3 + \frac{1}{2}\left(\frac{1}{15} \right)= 3 + \frac{1}{30} = \frac{91}{30} =3.0\overline{3}
            $$

            and so we estimate that

            $$
            \sqrt{9.2} = f\left(\dfrac{1}{15}\right) \approx L\left(\dfrac{1}{15}\right) = 3.0\overline{3}
            $$

            *(The actual value is 3.03315...)*

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  Since $f(x) = \sqrt[3]{x+1} = (x+1)^{\frac{1}{3}}$, we find $f'(x) = \dfrac{1}{3}(x+1)^{-\frac{2}{3}}(1) = \dfrac{1}{3 (x+1)^{\frac{2}{3}}}$ by the power rule and the chain rule. We have $f(0) = 1$ and $f'(1) = \dfrac{1}{3}$ and hence the linearization of $f$ at $x=0$ is

            $$
            L(0) = f(0) + f'(0)(x-0) = 1 + \frac{1}{3}x
            $$

            Since we are asked to approximate $\sqrt[3]{2}$, and $f(1) = (1 +1)^{1/3} = \sqrt[3]{2}$, we are approximating $f(x)$ at $x=1$. When $x=1$, we have

            $$
            L(1) = 1 + \frac{1}{3}(1) = \frac{4}{3}
            $$

            and so, we estimate that

            $$
            \sqrt[3]{2} = f(1) \approx y = \frac{4}{3} = 1.\overline{3}.
            $$

        b.  Here we let $g(x) = x^{3}-2$ and so $g'(x) = 3x^{2}$. Using the formula for Newton's method, applied to $g(x)$, we get

            $$
            \begin{align*} x_{2} &= x_{1} - \frac{g(x_{1})}{g'(x_{1})} \\ &= 1 - \frac{g(1)}{g'(1)} \\ &= 1 - \tfrac{1-2}{3} \\ &= 1 +\tfrac{1}{3} \\ &= \tfrac{4}{3} \\ x_{3} &= x_{2} - \frac{g(x_{2})}{g'(x_{2})} \\ &= \frac{4}{3} - \frac{g\left(\frac{4}{3}\right)}{g'\left(\frac{4}{3}\right)} \\ &= \frac{4}{3} - \frac{\frac{64}{27} - 2}{3\left(\frac{16}{9}\right)} \\ &= \frac{4}{3} - \frac{~\frac{10}{27}~}{~\frac{16}{3}~} \\ &= \tfrac{4}{3} - \tfrac{5}{72} \\ &= \tfrac{91}{72} \end{align*}
            $$

        c.  Observe that the computation in part a) and the computation of $x_{2}$ in part b) amount to the same approximation. Can you see why this is the case? If we check with a calculator, we get the following.

            $$
            \begin{align*} \sqrt[3]{2} &= 1.25992105 \\ \text{approx. from part a)} &= 1.33333333\\ x_{2} &= 1.33333333\\ x_{3} &= 1.26388889 \end{align*}
            $$

            The third approximation using Newton's method is correct to two decimal places.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  Since $f(x) = \dfrac{1}{3}x^{3} + x + 5$, we have $f'(x) = x^{2} + 1$. Starting with $x_{1} = -3$ we get

            $$
            \begin{align*} x_{2} &= x_{1} - \frac{f(x_{1})}{f'(x_{1})} \\ &= -3 - \frac{f(-3)}{f'(-3)} \\ &= -3 - \frac{\frac{(-27)}{3} -3 + 5}{9 + 1} \\ &= -3 - \tfrac{-7}{10} \\ &= -3 + \tfrac{7}{10} \\ &= -\tfrac{23}{10} \\ &= -2.3 \\ x_{3} &= x_{2} - \frac{f(x_{2})}{f'(x_{2})} \\ &= -2.3 - \frac{f\left(-2.3\right)}{f'\left(-2.3\right)} \end{align*}
            $$

            We have $f(-2.3) = \dfrac{1}{3}(-2.3)^{3} - 2.3 + 5 = \dfrac{1}{3}(-12.167) + 2.7 = -1.355\overline{6}$ and $f'(-2.3) = (-2.3)^{2} + 1 = 5.29 + 1 = 6.29$ and so

            $$
            x_{3} = -2.3 - \frac{-1.355\overline{6}}{6.29} \approx -2.08447
            $$

        b.  Since $f(x) = x^{5} + x^{4} + 2x - 1$, we have $f'(x) = 5x^{4} + 4x^{3} + 2$. Starting with $x_{1} = 0$, we get

            $$
            \begin{align*} x_{2} &= x_{1} - \frac{f(x_{1})}{f'(x_{1})} \\ &= 0 - \frac{f(0)}{f'(0)} \\ &= 0 - \frac{(-1)}{2} \\ &= \tfrac{1}{2} \\ x_{3} &= x_{2} - \frac{f(x_{2})}{f'(x_{2})} \\ &= \frac{1}{2} - \frac{f\left(\frac{1}{2}\right)}{f'\left(\frac{1}{2}\right)} \end{align*}
            $$

            We have $f(0.5) = (0.5)^{5} + (0.5)^{4} + 2(0.5) -1 = 0.09375$ and $f'(0.5) = 5(0.5)^{4} + 4(0.5)^{3} + 2 = 2.8125$ and so

            $$
            x_{3} = 0.5 - \frac{0.09375}{2.8125} = 0.4\overline{6}
            $$

        c.  Since $f(x) = 3-x^{5}$, we have $f'(x) = -5x^{4}$. Starting with $x_{1} = 1$, we get

            $$
            \begin{align*} x_{2} &= x_{1} - \frac{f(x_{1})}{f'(x_{1})} \\ &= 1 - \frac{f(1)}{f'(1)} \\ &= 1 - \frac{3-1}{-5} \\ &= 1 + \frac{2}{5} \\ &= \frac{7}{5}\\ x_{3} &= x_{2} - \frac{f(x_{2})}{f'(x_{2})} \\ &= \frac{7}{5} - \frac{f\left(\frac{7}{5}\right)}{f'\left(\frac{7}{5}\right)} \end{align*}
            $$

            Since $f\left(\frac{7}{5}\right) = 3 - \left(\frac{7}{5}\right)^{5} = 3 - 5.37824 = -2.37824$ and $f'\left(\frac{7}{5}\right) = -5 \left(\frac{7}{5}\right)^{4} = -19.208$ we have

            $$
            x_{3} = \frac{7}{5} - \frac{(-2.37824)}{(-19.208)} = \frac{7}{5} - \frac{2.37824}{19.208} \approx 1.27618
            $$

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  Computationally, we use the formula $x_{2} = x_{1} - \dfrac{f(x_{1})}{f'(x_{1})}$ to find the second approximation in Newton's method. If $f'(x_{1}) = 0$, then we are dividing by zero, hence $x_{2}$ is undefined.

            In term of tangent lines, the value $x_{2}$ is equal to the $x$-intercept of the tangent line approximation to $f$ at $x_{1}$. Since $f'(x_{1})=0$, the linearization is

            $$
            L(x_1) = f(x_{1}) + f'(x_{1})(x-x_{1}) = f(x_{1}) + 0(x-x_{1}) = f(x_{1})
            $$

            and so the tangent line is horizontal. A horizontal line is parallel to the $x$-axis and hence cannot have an $x$-intercept. It follows that $x_{2}$ is undefined.

            Either explanation provides justification that Newton's method fails in the case where $f'(x_{1})=0$.

        b.  <!-- -->

            i.  The tangent line to the curve at $x=0$ has a negative $x$-intercept, $x_{2}$. Since the tangent line to the curve at $x_{2}$ is positive but close to horizontal, the $x$-intercept of this tangent, $x_{3}$, will be even more negative than $x_{2}$. This process will continue and so the sequence generated using Newton's method with $x_{1} = 0$ will not converge to a root.

            ii. It appears that the curve has a horizontal tangent at $x_{1} = 1$. Therefore, by part a), $x_{2}$ is undefined and hence Newton's method fails here.

            iii. From the graph, we see that $x_{1} = 2$ is a root of the equation $f(x)=0$. Therefore, we have

                $$
                x_{2} = x_{1} - \frac{f(x_{1})}{f'(x_{1})} = x_{1} - \frac{0}{f'(x_{1})} =x_{1}.
                $$

                Similarly, we have $x_{n} = x_{1} = 2$ for all $n \geq 2$ and so we generate the constant sequence $2,2,2,\ldots$ which converges to the root $x=2$.

            iv. The tangent line at $x_{1} = 3$ crosses the $x$-axis somewhere in the interval $[-1,1)$, and so in particular $x_{2} \lt 1$. The behaviour of the sequence from this point on is similar to the case from i) and so Newton's method will not converge to a root here for the same reason as in i) with $x_{2}$ in place of $x_{1}=0$.

            v.  It appears that the curve has a horizontal tangent at $x_{1}=4$ and so Newton's method fails here, for the same reason as in ii).

            vi. The tangent line at $x_{1} = 5$ crosses the $x$-axis at some point $x_{2} \gt 6$. The tangent line at $x_{2}$ has a large positive slope, which intersects the $x$-axis at a point $x_{3} \lt x_{2}$. Using similar reasoning we find that $x_{4} \lt x_{3}$ and so on. This sequence will converge to the root $x=6$.

    9.  There is no solution provided for this question.

    10. One (of many) successful initial guesses is $x_{1}=2$. (The initial guess $x_{1}=1$ does not work. Why?) We have $f(x) = 3x-x^{3}+4$ and so $f'(x) = 3 - 3x^{2}$ and therefore the formula for Newton's method is

        $$
        x_{n+1} = x_{n} - \frac{f(x_{n})}{f'(x_{n})} = x_{n} - \frac{3x_{n} - x_{n}^{3} + 4}{3 - 3x_{n}^{2}}.
        $$

        Using a calculator that can store large decimals, we calculate the following approximations.

        $$
        \begin{align*} x_{1} &= 2 \\ x_{2} &= 2 - \frac{f(2)}{f'(2)} = 2 - \frac{3(2) - (2)^{3} + 4}{3 - 3(2)^{2}} = \frac{20}{9} = 2.\overline{2} \\ x_{3} &= -\frac{2}{3} - \frac{f\left(-\frac{2}{3}\right)}{f'\left(-\frac{2}{3}\right)} = \frac{18916}{8613} \approx 2.196215024 \\ x_{4} &= x_{3} - \frac{f(x_{3})}{f'(x_{3})} \approx 2.195823434 \\ x_{5} &= x_{4} - \frac{f(x_{4})}{f'(x_{4})} \approx 2.195823346 \end{align*}
        $$

        We conclude that the root, correct to 3 decimal places, is $x=2.196$. (*In fact, we have found the root correct to 6 decimals places: $x=2.195823$.)*

        We can check if our answer is reasonable by calculating $f(x)$ for our estimate of the root. We have $f(2.196) \approx -0.00203$ which is very close to zero, considering we that have only calculated the root to $3$ decimal places of accuracy.

    11. There is no solution provided for this question.

    12. Using Maple, we graph the function:\
        ![Graph of y=x^3-5x+1](../../../assets/cemc/calculus-and-vectors/2469e5f2-solution12.png)\
        We will use these initial guesses to locate each of the three roots.

        As $f(x) = x^{3} - 5x +1$ we have $f'(x) = 3x^{2} - 5$ and hence the formula for Newton's method is

        $$
        x_{n+1} = x_{n} - \frac{f(x_{n})}{f'(x_{n})} = x_{n} - \frac{x_{n}^{3} - 5x_{n} + 1}{3x_{n}^{2} - 5}
        $$

        $$
        \begin{align*} x_{1} &= -2 \\ x_{2} &= -2 - \frac{f(-2)}{f'(-2)} = -2 - \frac{(-2)^{3} - 5(-2) + 1}{3 (-2)^{2} -5} = -\frac{17}{7} \approx -2.428571429 \\ x_{3} &= -\frac{17}{7} - \frac{f\left(-\frac{17}{7}\right)}{f'\left(-\frac{17}{7}\right)} = -\frac{10169}{4354} \approx 2.335553514 \\ x_{4} &= x_{3} - \frac{x_{3}^{3} - 5x_{3} + 1}{3x_{3}^{2} - 5} \approx -2.330077340\\ x_{5} &= x_{4} - \frac{x_{4}^{3} - 5x_{4} + 1}{3x_{4}^{2} - 5} \approx -2.330058739 \\ x_{6} &= x_{5} - \frac{x_{5}^{3} - 5x_{5} + 1}{3x_{5}^{2} - 5} \approx -2.330058740 \end{align*}
        $$

        Therefore, the root in the interval $[-2,-1]$, correct to $5$ decimal places, is $x=-2.33006$.

        $$
        \begin{align*} x_{1} &= 0 \\ x_{2} &= 0- \frac{f(0)}{f'(0)} = 0 - \frac{1}{(-5)} = \frac{1}{5} \approx 0.2 \\ x_{3} &= \frac{1}{5} - \frac{f\left(\frac{1}{5}\right)}{f'\left(\frac{1}{5}\right)} = \frac{123}{610} \approx 0.2016393443 \\ x_{4} &= x_{3} - \frac{x_{3}^{3} - 5x_{3} + 1}{3x_{3}^{2} - 5} \approx 0.2016396756\\ x_{5} &= x_{4} - \frac{x_{4}^{3} - 5x_{4} + 1}{3x_{4}^{2} - 5} \approx 0.2016396757 \end{align*}
        $$

        Therefore, the root in the interval $[-0,1]$, correct to $5$ decimal places, is $x=0.20164$.

        $$
        \begin{align*} x_{1} &= 2 \\ x_{2} &= 2 - \frac{f(2)}{f'(2)} = \frac{15}{7} \approx 2.142857143 \\ x_{3} &= \frac{15}{7} - \frac{f\left(\frac{15}{7}\right)}{f'\left(\frac{15}{7}\right)} = \frac{149}{70} \approx 2.128571429 \\ x_{4} &= x_{3} - \frac{x_{3}^{3} - 5x_{3} + 1}{3x_{3}^{2} - 5} \approx 2.128419080\\ x_{5} &= x_{4} - \frac{x_{4}^{3} - 5x_{4} + 1}{3x_{4}^{2} - 5} \approx 2.128419064 \end{align*}
        $$

        Therefore, the root in the interval $[1,2]$, correct to $5$ decimal places, is $x=2.12842$.

        We can check that our answers are reasonable by looking at the graph and by calculating the value of $f(x)$ for our estimates. We have

        $$
        \begin{align*} f(-2.33006) &\approx -0.0000142\\ f(0.20164) &\approx -0.0000015\\ f(2.12842) &\approx 0.0000080 \end{align*}
        $$

        and so the function values are very close to zero, considering that we calculated the roots up to only $5$ decimal places of accuracy.

    13. There is no solution provided for this question.

    14. <!-- -->

        a.  The sequence does not appear to be approaching any number. *If we compute more terms, however, then we see that the sequence actually does converge to the root, but it does so very slowly. The approximation $x_{20}$ is correct up to $3$ decimal places and $x_{22}$ is correct up to $9$*.

            |   |   |
            | --- | --- |
            | $n$ | $x_{n}$ |
            | $1$ | $-3$ |
            | $2$ | $-0.659734163$ |
            | $3$ | $3.085848128$ |
            | $4$ | $-0.782896988$ |
            | $5$ | $4.279716763$ |
            | $6$ | $-46.71258265$ |
            | $7$ | $29.58961528$ |
            | $8$ | $-889.5780099$ |
            | $9$ | $-291.4501799$ |
            | $10$ | $-558.1242731$ |

            For computational purposes, the initial guess of $x_{1} = -3$ is not useful.

        b.  The sequence converges to the root $x \approx 0 .739085133$. The seventh approximation is correct up to $9$ decimal places.

            |   |   |
            | --- | --- |
            | $n$ | $x_{n}$ |
            | $1$ | $-3$ |
            | $2$ | $-0.496558179$ |
            | $3$ | $2.131003846$ |
            | $4$ | $0.689662720$ |
            | $5$ | $0.7396529976$ |
            | $6$ | $0.7390852044$ |
            | $7$ | $0.7390851332$ |
            | $8$ | $0.7390851332$ |
            | $9$ | $0.7390851332$ |
            | $10$ | $0.7390851332$ |

        c.  The sequence converges quickly to the root $x \approx 0.739085133$. The fifth approximation is correct up to $9$ decimal places.

            |   |   |
            | --- | --- |
            | $n$ | $x_{n}$ |
            | $1$ | $0$ |
            | $2$ | $1$ |
            | $3$ | $0.7503638679$ |
            | $4$ | $0.7391128909$ |
            | $5$ | $0.7390851334$ |
            | $6$ | $0.7390851332$ |
            | $7$ | $0.7390851332$ |
            | $8$ | $0.7390851332$ |
            | $9$ | $0.7390851332$ |
            | $10$ | $0.7390851332$ |

            This table also suggests that $x_{1}=1$ would have been a slightly better initial guess.

        d.  The sequence converges quickly to the root $x \approx 0.739085133$. The fourth approximation is correct up to $9$ decimal places.

            |   |   |
            | --- | --- |
            | $n$ | $x_{n}$ |
            | $1$ | $2$ |
            | $2$ | $0.734536169$ |
            | $3$ | $0.7390897242$ |
            | $4$ | $0.7390851332$ |
            | $5$ | $0.7390851332$ |
            | $6$ | $0.7390851332$ |
            | $7$ | $0.7390851332$ |
            | $8$ | $0.7390851332$ |
            | $9$ | $0.7390851332$ |
            | $10$ | $0.7390851332$ |

            The initial guess of $x_{1}=2$ appears to be the best.

        e.  $x \approx 0.739085133$

    15. There is no solution provided for this question.
