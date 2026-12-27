---
title: "Implicit Differentiation"
source: "https://courseware.cemc.uwaterloo.ca/11/23/assignments/171"
course: "Calculus and Vectors"
---

# Implicit Differentiation

## Lesson Part 1

### Differentiating Implicit Equations

Up to this point, all of the equations that we have differentiated have had one variable (e.g., $y$, $f(x)$, or $P$) defined explicitly with respect to another variable (e.g., $x$ or $t$).

For example, the equation $y= 3x^2 - 2x + 1$ has $y$ explicitly defined in terms of $x$.

But how would we differentiate an equation, such as $x^2+y^2=16$, where the variables are defined implicitly with respect to one another?

This equation represents a circle centred at $(0,0)$ with radius $4$ units and relates the two variables $x$ and $y$.

To better understand the derivative of this equation, let's think about this problem geometrically.

Visualize a circle centered at $(0, 0)$ with a radius of $4$ units represented by the equation $x^2+y^2=16$. Now visualize a tangent drawn to a point on the circle.

![](../../../assets/cemc/calculus-and-vectors/553ecfcc-circle2_2.png)

It seems clear that a tangent line exists at each point on the circle. But does this mean a derivative $\dfrac{dy}{dx}$ exists?

If so, how can we determine how it depends on $x$?

Since we already know how to differentiate explicitly defined functions, we could rearrange this equation to define one variable in terms of another. Solving for $y$, we have

$$
\begin{align*} x^2+y^2 &=16\\ y^2 &=16-x^2\\ y &=\pm \sqrt{16-x^2} \end{align*}
$$

Rearranging this equation results in two explicitly defined functions: $y=\sqrt{16-x^2}$ and $y=-\sqrt{16-x^2}$, representing the upper and lower semi-circles.

Using the differentiation techniques that we have learned so far, we could differentiate both functions separately.

For example, we could differentiate $y=\sqrt{16-x^2}$ by first writing this as $y=(16-x^2)^{\frac{1}{2}}$ and then applying the chain rule and power rule to differentiate this function.

$$
\begin{align*}\dfrac{dy}{dx} & =\dfrac{1}{2}(16-x^2)^{-\frac{1}{2}}(-2x) & \text{ by the chain rule} \\ & =\dfrac{-x}{\sqrt{16-x^2}} & \end{align*}
$$

Thus, for the upper circle, $\dfrac{dy}{dx}$ exists for $-4 \lt x \lt 4$.

However, $\dfrac{dy}{dx}$ does not exist at $x=4$ and $x=-4$, reflecting the fact that the tangent lines are vertical at those points.

So when $x = \pm 4$, the derivative does not exist.

Similarly, we could differentiate the lower half of the circle and find where $\dfrac{dy}{dx}$ exists.

But what do we do for an equation, such as $x^4+12xy^3+4y^4=20$, which cannot be easily solved for $y(x)$? That is, it is not easy to explicitly define $y$ in terms of $x$ in this equation.

Fortunately, there is a more general way to differentiate implicit equations.

This process is known as implicit differentiation.

## Lesson Part 2

### Introducing Implicit Differentiation

To differentiate an equation that implicitly relates variables, we differentiate both sides of the equation in terms of one variable and then solve for the resulting $f'(x)$, $y'$, or $\dfrac{dy}{dx}$.

Recall the Leibniz symbol, $\dfrac{dy}{dx}$, for the derivative which differentiates $y$ with respect to $x$.

The $dx$ tells us that $x$ is the independent variable that we are differentiating the equation with respect to, while the $dy$ tells us that $y$ is the dependent variable within the equation.

Before differentiating an implicitly defined function, we must first decide which variable we will differentiate with respect to. In other words, which variable is to be independent and which variable is to be dependent?

It's not always the case that $x$ is our independent variable. Sometimes we have seen that time, $t$, is the independent variable. You will see this a lot when we do other rates of change problems.

So let's now go back to the equation of the circle in its implicit form: $x^2+y^2=16$.

Let's assume that the equation of the circle relates $y$ in terms of $x$.

Differentiating $x^2+y^2=16$ with respect to $x$ $\left(\text{i.e.,}\ \dfrac{d}{dx}\right)$ gives

That is, differentiating this equation with respect to $x$, means we have taken $\dfrac{d}{dx}$ of both sides of the equation.

$$
\dfrac{d}{dx}\Big(x^2+y^2\Big)=\dfrac{d}{dx}\Big(16\Big)
$$

Now by the sum rule, we can differentiate terms separately. So on the left side of our equation, we could distribute the $\dfrac{d}{dx}$ to each term. So we're going to differentiate $x^2$ in terms of $x$. And we're going to differentiate $y^2$ in terms of $x$. This is the part that's going to feel unfamiliar to you, but we'll talk it through in just a minute. On the right side, we already had $\dfrac{d}{dx}\Big(16\Big)$.

$$
\dfrac{d}{dx}\Big(x^2\Big)+\dfrac{d}{dx}\Big(y^2\Big) = \dfrac{d}{dx}\Big(16\Big)
$$

Now, we know how to differentiate the term $x^2$. We also know how to differentiate the constant $16$. So let's do that now using the power rule and the constant rule.

$$
2x+\dfrac{d}{dx}\Big(y^2\Big) = 0
$$

Summarizing our steps so far, we have

$$
\begin{align*} \dfrac{d}{dx}\Big(x^2+y^2\Big) & =\dfrac{d}{dx}\Big(16\Big) & \\ \dfrac{d}{dx}\Big(x^2\Big)+\dfrac{d}{dx}\Big(y^2\Big) & =\dfrac{d}{dx}\Big(16\Big) &\text{ by the derivative sum rule} \\ 2x+\dfrac{d}{dx}\Big(y^2\Big) & =0 & \text{by the power rule and the constant rule}\end{align*}
$$

Recall that $y$ is a function of $x$. We showed that previously. We showed that we could solve for $y$ directly in terms of $x$. So if $y$ is a function of $x$, then to differentiate $y^2$, we apply the chain rule.

$$
\dfrac{d}{dx}\Big(y^2\Big)=\dfrac{d}{dy}\Big(y^2\Big)\dfrac{dy}{dx}=2y \left( \dfrac{dy}{dx} \right)
$$

The result, $2y \left( \dfrac{dy}{dx} \right)$, is the derivative of $y^2$ times the derivative of the inner function, which would be the derivative $y$ with respect to $x$.

So, the derivative of this circle equation now is

$$
2x+2y\left(\dfrac{dy}{dx}\right)=0
$$

Now to find the derivative function, we just need to solve this equation for $\dfrac{dy}{dx}$:

$$
\begin{align*} 2x+2y\left( \dfrac{dy}{dx} \right) & =0 \\ 2y\left( \dfrac{dy}{dx} \right) & =-2x \\ \dfrac{dy}{dx} & = -\dfrac{x}{y} \text{ for } y\ne0\end{align*}
$$

Since $y$ is in the denominator, we know that $y$ cannot equal $0$.

Therefore, the derivative of the implicitly defined equation $x^2+y^2=16$, with respect to $x$, is $-\dfrac{x}{y}$, provided $y\ne0$.

### Check Your Understanding A

#### Question

Find $\dfrac{d y}{d x}$ if $7 y^2=4 x^2-2$.

??? success "Answer"

    $\dfrac{d y}{d x}=\dfrac{4 x}{7 y}$

    **Feedback**

    Differentiating the equation $7 y^2=4 x^2-2$ implicitly, with respect to $x$, gives

    $$
    \begin{align*} \dfrac{d}{d x}\left(7 y^2\right) &=\dfrac{d}{d x}\left(4 x^2-2\right) \\ \dfrac{d}{d x}\left(7 y^2\right) &=\dfrac{d}{d x}\left(4 x^2\right)+\dfrac{d}{d x}(-2) \text{ by the derivative sum rule}\\ \dfrac{d}{d x}\left(7 y^2\right) &=8 x \text{ by the power rule and the constant rule} \end{align*}
    $$

    Recall that $y$ is a function of $x$.

    To differentiate $\left(7 y^2\right)$, we apply the chain rule.

    $$
    \dfrac{d}{d x}\left(7 y^2\right)=14 y\left(\dfrac{d y}{d x}\right)
    $$

    So we have

    $$
    14 y\left(\dfrac{d y}{d x}\right)=8 x
    $$

    Solving this equation for $\dfrac{d y}{d x}$ :

    $$
    \begin{aligned} 14 y\left(\dfrac{d y}{d x}\right) &=8 x \\ \dfrac{d y}{d x} &=\dfrac{4 x}{7 y} \text { for } y \neq 0 \end{aligned}
    $$

    Therefore $\dfrac{d y}{d x}=\dfrac{4 x}{7 y}$, provided $y \neq 0$.

## Lesson Part 3

### Examples

So now that we have learned the method of implicit differentiation, let's put this method to work in the first example.

#### Example 1

Mathematicians use the term folium when referring to a graph having a leaf-like pattern. The following graph shows the folium of Descartes (1638) defined by the equation $x^3 - 6xy + y^3 = 0$.

This graph is composed of three functions, shown in separate colours: $(1)$ in red is the function defined between approximately $x=0$ and $x=3$, $(2)$ in blue is the function defined between $-\infty$ and approximately $x=3$, and $(3)$ in green is the function defined between $x=0$ and $- \infty$.

![The folium looks like the line y equals negative x but includes a loop that passes through the origin and into quadrant 1.](../../../assets/cemc/calculus-and-vectors/a34ae9a5-folium_coloured.png)

Differentiate $x^3 - 6xy + y^3 = 0$ with respect to $x$.

??? success "Solution"

    It is possible, but not easy, to explicitly define $y$ in terms of $x$ in this equation. However, we would need three equations to do this.

    Instead, let's apply implicit differentiation. Since we need to differentiate in terms at $x$, we will take $\dfrac{d}{dx}$ of both sides of this equation.

    $$
    \dfrac{d}{dx}\Big(x^3 - 6xy + y^3\Big) = \dfrac{d}{dx}\Big(0\Big)
    $$

    Now let's focus on the left side, $\dfrac{d}{dx}\Big(x^3 - 6xy + y^3\Big)$. On the left side, we have three separate terms: $x^3$, $-6xy$, and $y^3$. We can differentiate each of these terms separately by applying the sum and difference rules. We now have

    $$
    \dfrac{d}{dx}\Big(x^3\Big) -\dfrac{d}{dx}\Big(6xy\Big) + \dfrac{d}{dx}\Big(y^3\Big)= \dfrac{d}{dx}\Big(0\Big)
    $$

    Let's look at the left side of the equation again and now differentiate each of the terms that are defined in terms of $x$. So the first term is $x^3$. We know how to differentiate that. That term differentiates to be $3x^2$.

    The next two terms, $6xy$ and $y^3$, contain $y$, so we need to apply the chain rule. Let's do this separately, and then we'll come back to finding the full derivative.

    Remember that $y$ is a function of $x$. Therefore, the term $6xy$ is a product of two functions of $x$, namely $6x$ times $y$. Thus, to differentiate $\dfrac{d}{dx}\Big(6xy\Big)$, we need to use the product rule to differentiate this term.

    $$
    \dfrac{d}{dx}\Big(6xy\Big) =y\dfrac{d}{dx}\Big(6x\Big)+ 6x\left(\dfrac{dy}{dx}\right) =y(6) + 6x \left(\dfrac{dy}{dx}\right)
    $$

    We need to differentiate $y^3$ in terms of $x$. Well, the derivative of $y^3$ is $3y^2$. However, we need to apply chain rule here since this expression is in terms of $y$, not $x$. So applying chain rule, we have

    $$
    3y^2 \left(\dfrac{dy}{dx}\right)
    $$

    On the right side of the equation, we simply have $\dfrac{d}{dx}\Big(0\Big)=0$.

    So, the derivative of Descartes' folium equation becomes

    $$
    3x^2 - 6y - 6x \left( \dfrac{dy}{dx} \right) + 3y^2 \left( \dfrac{dy}{dx} \right)= 0
    $$

    Remember that we are subtracting the term $\dfrac{d}{dx} \Big ( 6xy \Big)$.

    Now, solve for the derivative $\dfrac{dy}{dx}$.

    First, let's isolate the terms that contain $\dfrac{dy}{dx}$ on one side of the equation, and then we can solve for the derivative. We see that exactly two of the terms on the left-hand side contain a factor of $\dfrac{dy}{dx}$. Rearranging the equation accordingly, we get

    $$
    -6x \left( \dfrac{dy}{dx} \right) + 3y^2 \left( \dfrac{dy}{dx} \right) = -3x^2 + 6y
    $$

    Now we can factor out the common factor of $\dfrac{dy}{dx}$ that occurs in each term on the left-hand side.

    $$
    \left(-6x+ 3y^2\right) \left( \dfrac{dy}{dx} \right) = -3x^2 + 6y
    $$

    Let's divide both sides of the equation by the expression $-6x+ 3y^2$, which gives us the following expression for $\dfrac{dy}{dx}$.

    $$
    \dfrac{dy}{dx} =\dfrac{-3x^2 + 6y}{-6x + 3y^2}
    $$

    The last fraction is obtained by factoring out a $-1$ from both the numerator and the denominator and then simplifying.

    $$
    \dfrac{dy}{dx} =\dfrac{3x^2 - 6y}{6x - 3y^2} \text{ for } x\ne \dfrac{1}{2}y^2
    $$

    When dividing we introduce the restriction that $x \neq \dfrac{1}{2} y^2$. Can you see why?

    Putting all this together, we have

    $$
    \begin{align*}-6x \left( \dfrac{dy}{dx} \right) + 3y^2 \left( \dfrac{dy}{dx} \right) & = -3x^2 + 6y \\ \left(-6x+ 3y^2\right) \left( \dfrac{dy}{dx} \right) & = -3x^2 + 6y \\ \dfrac{dy}{dx} & =\dfrac{-3x^2 + 6y}{-6x + 3y^2} \\ \dfrac{dy}{dx} & =\dfrac{3x^2 - 6y}{6x - 3y^2} \text{ for } x\ne \dfrac{1}{2}y^2 \end{align*}
    $$

    Thus, we see that the folium of Descartes describes a curve which has a derivative except where $x=\dfrac{1}{2}y^2$.

##### Exercise

What happens at the points on the folium that satisfy $x = \dfrac{1}{2}y^{2}$?

There are exactly two points on the curve $x^{3} - 6xy + y^{3} = 0$ that also satisfy $x = \dfrac{1}{2}y^{2}$. The derivative is undefined at these two points.

Can you locate these points by looking at the graph?

![The folium looks like the line y equals negative x but includes a loop at the origin.](../../../assets/cemc/calculus-and-vectors/a34ae9a5-folium_coloured.png)

One point is the origin, $(0, 0)$, where the curve crosses over itself. And the second point occurs where the curves $(1)$ and $(2)$ meet in the first quadrant near the $x$ value of $3$. Can you convince yourself that the derivative should not exist at these two points, but will exist at every other point on the curve?

Well, these are exactly the points that lie on the folium and the curve $x=\dfrac{1}{2}y^2$.

We can determine these points, algebraically, by substituting $x = \dfrac{1}{2}y^{2}$ into the equation for the folium, solving for $y$, and then finding the corresponding $x$-values.

If we do so, with a bit of effort, we obtain two points of intersection: $(0,0)$ and $\left(2 \sqrt[3]{4} , 2 \sqrt[3]{2}\right)$.

As we'd expect, the second point has $x$ value a little over $3$, and $y$ value a little over $2.5$.

What happens when you attempt to substitute these two points into the formula for the derivative?

### Check Your Understanding B

#### Question

Find $\dfrac{d y}{d x}$ at the point $P(2,-3)$ if $4 x^3-y^2=x^2+19$.

??? success "Answer"

    $\dfrac{d y}{d x}=-\dfrac{22}{3}$

    **Feedback**

    Differentiating the equation $4 x^3-y^2=x^2+19$ implicitly, with respect to $x$, gives

    $$
    \begin{align*} (4)(3) x^2+(-1)(2) y \dfrac{d y}{d x}&=2 x \\ 12 x^2-2 y \dfrac{d y}{d x}&=2 x \end{align*}
    $$

    Substituting the values of $x=2$ and $y=-3$ gives

    $$
    \begin{align*} 12(2)^2-2(-3) \dfrac{d y}{d x} &=4 \\ \dfrac{d y}{d x} &=\dfrac{4-48}{6}=-\dfrac{22}{3} \end{align*}
    $$

## Lesson Part 4

### Examples

So now that we have worked through an example, let's try a more challenging question.

#### Challenge Question

Find the equation(s) of the tangent line(s) to the relation $x^2 + 2xy + 3y^2 = 33$ when $x = 3$.

??? success "Solution"

    Well, this question sort of hints towards that there is more than one tangent line when $x=3$. So just to visualize this, let's begin by considering the graph of this equation.

    When $x=3$, we see that there is a top curve and a bottom curve, and at each of these curves, we could draw a tangent line. So there are two possible tangents that can be drawn when $x= 3$. So let's find them now.

    ![The relation looks like a rotated oval about the origin.](../../../assets/cemc/calculus-and-vectors/0bf1d991-challenge2_2.png)

    There are two possible tangents at the two points on the curve where $x=3$.

    When $x=3$, we can solve for $y$ by substituting $3$ into our equation.

    $$
    \begin{align*}(3)^2 + 2(3)(y) + 3y^2 &= 33 \\ 6y + 3y^2 & = 24\end{align*}
    $$

    Rearranging this equation to have $0$ on the right side, we have

    $$
    3y^2+6y -24 = 0
    $$

    When we look at these three terms, we see that there is a common factor of $3$ that can be removed. So factoring out the $3$, we are left with the trinomial, $y^2+2y -8$. Factoring this, we have

    $$
    \begin{align*}3(y^2+2y -8) & =0 \\ 3(y+4)(y-2) & =0\end{align*}
    $$

    So, $y= -4$ or $y= 2$ when $x=3$.

    This confirms that there are two points where we can draw a tangent at $x= 3$.

    Now to find the equation of the tangent line at each of these points, we need to start by finding the slope of the tangent at each point. To find the slope of the tangent at each of these points, we need to differentiate the equation.

    Let's apply implicit differentiation to find the derivative of $y$ with respect to $x$, assuming $x^2 + 2xy + 3y^2 = 33$ defines $y$ as a function of $x$. Differentiating both sides of the equation with respect to $x$, we have

    $$
    \dfrac{d}{dx}\Big(x^2 + 2xy + 3y^2\Big)= \dfrac{d}{dx}\Big(33\Big)
    $$

    Since the left side is a sum of three terms, we can differentiate each of these terms separately using derivative rules.

    $$
    \dfrac{d}{dx}\Big(x^2\Big)+\dfrac{d}{dx}\Big(2xy\Big)+\dfrac{d}{dx}\Big(3y^2\Big) = \dfrac{d}{dx}\Big(33\Big)
    $$

    The derivative of $x^2$ with respect to $x$ is $2x$. Now to differentiate the middle term, $2xy$, we will need to apply product rule, since we have the product of $x$ and $y$. So applying the product rule, we have the derivative of $2x$, which is $2$ times $y$ plus $2x$ times the derivative of $y$, which is $1 \left (\dfrac{dy}{dx}\right)$. So the derivative of the middle term is

    $$
    2y+2x\left(\dfrac{dy}{dx}\right)
    $$

    The derivative of the last term is $6y\left(\dfrac{dy}{dx}\right)$. On the right side, we had $33$. The derivative of a constant is, of course, $0$.

    So after applying implicit differentiation, the derivative of our equation is

    $$
    2x+2y+2x\left(\dfrac{dy}{dx}\right)+6y\left(\dfrac{dy}{dx}\right) = 0
    $$

    Collecting terms in $\dfrac{dy}{dx}$ and then solving for $\dfrac{dy}{dx}$ to find the derivative, we get

    $$
    \begin{align*} 2x\left(\dfrac{dy}{dx}\right)+6y\left(\dfrac{dy}{dx}\right) & = -(2x+2y) & \text{subtract } 2x+2y \text{ from both sides} \\ (2x+6y)\left(\dfrac{dy}{dx}\right) & = -(2x+2y) & \text{factoring } \dfrac{dy}{dx}\\ (2x+6y)\left(\dfrac{dy}{dx}\right) & = -2(x+y) & \text{factoring } 2\end{align*}
    $$

    Now dividing both sides of the equation by $2x+ 6y$, and solving for $\dfrac{dy}{dx}$, we get

    $$
    \begin{align*}\dfrac{dy}{dx} & =-\dfrac{2(x+y)}{(2x+6y)} \\ \dfrac{dy}{dx} & = -\dfrac{x+y}{x+3y}, \text{ for } y\ne-\dfrac{1}{3}x\end{align*}
    $$

    Here, $y \neq \dfrac{1}{3} x$, since that would lead to a denominator of $0$. And of course, we can't divide by $0$.

    ![Graph of the equation with two tangent lines at the two points when x=3.](../../../assets/cemc/calculus-and-vectors/0bf1d991-challenge2_2.png)

    So we now have an equation that will allow us to calculate the slope of the tangent at the point $(3, 2)$. Substituting $x= 3$ and $y = 2$ into $\dfrac{dy}{dx}$, we calculate that the slope of the tangent is

    $$
    \begin{align*} \dfrac{dy}{dx} &= -\dfrac{x+y}{x+3y}\\ \text{i.e., } m_\textrm{tangent}&= -\dfrac{(3)+(2)}{(3)+3(2)}\\ &= -\dfrac{5}{9} \end{align*}
    $$

    Let's use the slope-point formula, $y-y_1= m(x-x_1)$, to find the equation of this tangent with $x_1=3$, $y_1=2$, and the slope $m=-\dfrac{5}{9}$.

    After substituting in our point and our slope, we can expand and simplify the terms in this equation. And then we will rearrange these terms to be all on the left side with $0$ on the right side. So after doing a bit of math, we now have

    $$
    \begin{align*} (x-3)\left(-\dfrac{5}{9}\right) &=y-2\\ -5(x-3) &=9y-18\\ 5x+9y-33 &=0 \end{align*}
    $$

    Therefore, the equation of the tangent line at $(3, 2)$ is $5x+9y-33=0$.

    Let's do this process again, but this time for the point $(3, - 4)$.

    The slope of the tangent at the point $(3,-4)$ is calculated again by the formula we found for $\dfrac{dy}{dx}$. So let's substitute $x= 3$, but this time, let's substitute $y =- 4$ in for $x$ and $y$ in the formula for $\dfrac{dy}{dx}$.

    $$
    \begin{align*} \dfrac{dy}{dx} &= -\dfrac{x+y}{x+3y}\\ \text{i.e., } m_\textrm{tangent} &= -\dfrac{(3)+(-4)}{(3)+3(-4)}\\ &= -\dfrac{1}{9} \end{align*}
    $$

    This time, the slope of the tangent is calculated to be $-\dfrac{1}{9}$.

    Let's use the slope-point formula, $y-y_1=m(x-x_1)$, to find the equation of this tangent with $x_1=3$, $y_1=-4$, and $m=-\dfrac{1}{9}$.

    Let's substitute those values now into the slope point formula for the equation of a line. After expanding and simplifying and then rearranging the terms so that all terms, including $x$, $y$, and the constant are on the left side, leaving $0$ on the right side, we have

    $$
    \begin{align*} (x-3)\left(-\dfrac{1}{9}\right) &=y-(-4)\\ (x-3) &=-9y-36\\ x+9y+33 &=0 \end{align*}
    $$

    Therefore, the equation of the tangent line at $(3, -4)$ is $x+9y+33=0$.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 2: Check Your Understanding A | Question 01 |
| Lesson Part 3: Check Your Understanding B | Question 02 |

## Review

### Question 01

Find $\dfrac{d y}{d x}$ if $7 y^2=4 x^2-2$.

??? success "Answer"

    $\dfrac{d y}{d x}=\dfrac{4 x}{7 y}$

    **Feedback**

    Differentiating the equation $7 y^2=4 x^2-2$ implicitly, with respect to $x$, gives

    $$
    \begin{align*} \dfrac{d}{d x}\left(7 y^2\right) &=\dfrac{d}{d x}\left(4 x^2-2\right) \\ \dfrac{d}{d x}\left(7 y^2\right) &=\dfrac{d}{d x}\left(4 x^2\right)+\dfrac{d}{d x}(-2) \text{ by the derivative sum rule}\\ \dfrac{d}{d x}\left(7 y^2\right) &=8 x \text{ by the power rule and the constant rule} \end{align*}
    $$

    Recall that $y$ is a function of $x$.

    To differentiate $\left(7 y^2\right)$, we apply the chain rule.

    $$
    \dfrac{d}{d x}\left(7 y^2\right)=14 y\left(\dfrac{d y}{d x}\right)
    $$

    So we have

    $$
    14 y\left(\dfrac{d y}{d x}\right)=8 x
    $$

    Solving this equation for $\dfrac{d y}{d x}$ :

    $$
    \begin{aligned} 14 y\left(\dfrac{d y}{d x}\right) &=8 x \\ \dfrac{d y}{d x} &=\dfrac{4 x}{7 y} \text { for } y \neq 0 \end{aligned}
    $$

    Therefore $\dfrac{d y}{d x}=\dfrac{4 x}{7 y}$, provided $y \neq 0$.

### Question 02

Find $\dfrac{d y}{d x}$ at the point $P(2,-3)$ if $4 x^3-y^2=x^2+19$.

??? success "Answer"

    $\dfrac{d y}{d x}=-\dfrac{22}{3}$

    **Feedback**

    Differentiating the equation $4 x^3-y^2=x^2+19$ implicitly, with respect to $x$, gives

    $$
    \begin{align*} (4)(3) x^2+(-1)(2) y \dfrac{d y}{d x}&=2 x \\ 12 x^2-2 y \dfrac{d y}{d x}&=2 x \end{align*}
    $$

    Substituting the values of $x=2$ and $y=-3$ gives

    $$
    \begin{align*} 12(2)^2-2(-3) \dfrac{d y}{d x}&=4 \\ \dfrac{d y}{d x}&=\dfrac{4-48}{6}=-\dfrac{22}{3} \end{align*}
    $$

## Exercises

1.  Determine the derivative, $\dfrac{dy}{dx}$, from the following relations.

    <!-- -->

    a.  $10x^3 - 2y^5 + 6 = 0$
    b.  $5\sqrt{x} = 2\sqrt{y} + 1$
    c.  $x^2y + y^2 = x^3$

2.  Determine the slope of the tangent to each of the given curves at the point $(2, 1)$.

    <!-- -->

    a.  $x^2 + 4y^2 = 8$
    b.  $x^2 - 4y^3 = 0$
    c.  $x^2y^2 = 4y$

3.  Determine the slope of the tangent line to the circle $x^2 + y^2 = 25$ at the given point.

    <!-- -->

    a.  $D\,(3, 4)$
    b.  $E\,(3, -4)$

4.  ![Graph of ellipse with equation given in question](../../../assets/cemc/calculus-and-vectors/b60e3f15-exercise4.png) Determine the slope of the tangent line to the ellipse $5x^2 - 6xy + 5y^2 = 16$ at the point $F \,(1, -1)$.

5.  ![Graph of hyperbola with equation given in question](../../../assets/cemc/calculus-and-vectors/a1457704-exercise5.png) Determine all points on the graph of the hyperbola $x^2 - y^2 = 2x + 4y$ where the tangent line is horizontal.

6.  ![Graph of hyperbola with equation given in question](../../../assets/cemc/calculus-and-vectors/96e51021-exercise6.png) Determine the equation of the tangent to the curve $x^2 + y^3 - 2y = 3$ at the point $G\,(2, 1)$.

7.  ![Graph of hyperbola with equation given in question](../../../assets/cemc/calculus-and-vectors/2ab86e74-exercise7.png) Determine the equation of the tangent to the curve $x^2y^2 - 2x = 4 - 4y$ at the point $H\,(2, -2)$.

8.  ![Graph of hyperbola with equation given in question](../../../assets/cemc/calculus-and-vectors/ca20dfd5-exercise8.png) A folium of Descartes is a curve with equation $x^3 + y^3 = 6xy$. Determine the equation of the tangent line at the point $(3, 3)$.

9.  The manager of a band has determined that the demand to download a single by his band is approximated by $100p^2 + 9q^2 = 900$, where $p$ is the price (in dollars) and $q$ is the quantity demanded (in thousands). Determine and interpret $\dfrac{dp}{dq}$ when the price is $\$1.80$ and the demand is $8000$ downloads.

10. For a large company, the relationship between revenue $R$ (in millions) and the number of employees $n$ (in thousands) is approximated by $4R^2 = 961n^3$. Determine and interpret $\dfrac{dR}{dn}$ when $n = 160$ and $R = 31~370$.

??? success "Answers"

    1.  <!-- -->

        a.  $\dfrac{dy}{dx} = \dfrac{3x^2}{y^4}$
        b.  $\dfrac{dy}{dx} = \dfrac{5\sqrt{y}}{2\sqrt{x}}$
        c.  $\dfrac{dy}{dx} = \dfrac{3x^2 - 2xy}{x^2 + 2y}$

    2.  <!-- -->

        a.  $-\frac{1}{2}$
        b.  $\frac{1}{3}$
        c.  $-1$

    3.  <!-- -->

        a.  $-\frac{3}{4}$
        b.  $\frac{3}{4}$

    4.  $1$

    5.  $(1, -2 + \sqrt{3}), (1, -2 - \sqrt{3})$

    6.  $4x + y - 9 = 0$

    7.  $7x - 6y - 26 = 0$

    8.  $x + y - 6 = 0$

    9.  An increase in price by $\$1.00$ will result in a loss in demand of $400$ singles.

    10. $\dfrac{dR}{dn} = 294$; an increase of $1000$ employees will result in a revenue increase of $294$ million.

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} x^2 + 4y^2 &= 8 \\ 2x + 8y \dfrac{dy}{dx} &= 0 \\ \dfrac{dy}{dx} &= \dfrac{-2x}{8y} \\ &= \dfrac{-x}{4y} \end{align*}
            $$

            At $(2, 1)$, $\dfrac{dy}{dx} = \dfrac{-(2)}{4(1)} = -\dfrac{1}{2}$. Therefore, at $(2, 1)$, the slope of the tangent is $-\frac{1}{2}$.

        b.  &nbsp;

            $$
            \begin{align*} x^2 - 4y^3 &= 0 \\ 2x - 12y^2 \dfrac{dy}{dx} &= 0 \\ \dfrac{dy}{dx} &= \dfrac{-2x}{-12y^2} \\ &= \dfrac{x}{6y^2} \end{align*}
            $$

            At $(2, 1)$, $\dfrac{dy}{dx} = \dfrac{(2)}{6(1)^2} = -\dfrac{1}{3}$. Therefore, at $(2, 1)$, the slope of the tangent is $\frac{1}{3}$.

        c.  &nbsp;

            $$
            \begin{align*} x^2y^2 &= 4y \\ 2xy^2 + 2y \dfrac{dy}{dx} x^2 &= 4 \dfrac{dy}{dx} \\ 2x^2y \dfrac{dy}{dx} - 4 \dfrac{dy}{dx} &= -2xy^2 \\ \left( 2x^2y - 4 \right) \dfrac{dy}{dx} &= -2xy^2 \\ \dfrac{dy}{dx} &= \dfrac{-2xy^2}{2x^2y - 4} \\ \end{align*}
            $$

            At $(2, 1)$, $\dfrac{dy}{dx} = \dfrac{-2(2)(1)^2}{2(2)^2(1) - 4} = -\dfrac{4}{4} = -1$. Therefore, at $(2, 1)$, the slope of the tangent is $-1$.

    3.  There is no solution provided for this question.

    4.  &nbsp;

        $$
        \begin{align*} 5x^2 - 6xy + 5y^2 &= 16 \\ 10x - 6y - 6x \dfrac{dy}{dx} + 10y \dfrac{dy}{dx} &= 0 \\ (-6x + 10y) \dfrac{dy}{dx} &= -10x + 6y \\ \dfrac{dy}{dx} &= \dfrac{-10x + 6y}{-6x + 10y} \\ \dfrac{dy}{dx} &= \dfrac{-5x + 3y}{-3x + 5y} \\ \end{align*}
        $$

        At $F\,(1, -1)$, $\dfrac{dy}{dx} = \dfrac{-5(1) + 3(-1)}{-3(1) + 5(-1)} = \dfrac{-8}{-8} = 1$. Therefore, at $F\,(1, 1)$, the slope of the tangent is $1$.

    5.  There is no solution provided for this question.

    6.  &nbsp;

        $$
        \begin{align*} x^2 + y^3 - 2y &= 3 \\ 2x + 3y^2 \dfrac{dy}{dx} - 2 \dfrac{dy}{dx} &= 0 \\ (3y^2 - 2) \dfrac{dy}{dx} &= -2x \\ \dfrac{dy}{dx} &= \dfrac{-2x}{3y^2 - 2} \\ \end{align*}
        $$

        At $G\,(2, 1)$, $\dfrac{dy}{dx} = \dfrac{-2(2)}{3(1)^2 - 2} = \dfrac{-4}{1} = -4$.

        Since $G\,(2, 1)$ is a point on the tangent line, an equation for the line is

        $$
        \begin{align*} y - 1 &= -4(x - 2) \\ y - 1 &= -4x + 8 \\ y &= -4x + 9 \end{align*}
        $$

        Therefore, the equation of the tangent is $4x + y - 9 = 0$.

    7.  There is no solution provided for this question.

    8.  &nbsp;

        $$
        \begin{align*} x^3 + y^3 &= 6xy \\ 3x^2 + 3y^2 \dfrac{dy}{dx} &= 6y + 6x \dfrac{dy}{dx} \\ 3y^2 \dfrac{dy}{dx} - 6x \dfrac{dy}{dx} &= 6y - 3x^2 \\ \dfrac{dy}{dx} &= \dfrac{6y - 3x^2}{3y^2 - 6x} \\ &= \dfrac{2y - x^2}{y^2 - 2x} \\ \end{align*}
        $$

        The slope of the tangent at the point $(3,3)$ is equal to the value of $\dfrac{dy}{dx}$ when $x=3$ and $y=3$:

        $$
        m = \frac{2(3)-(3)^2}{(3)^2-2(3)} = -\dfrac{3}{3} = -1
        $$

        Since $(3, 3)$ is a point on the tangent line, an equation for the line is

        $$
        \begin{align*} y - 3 &= -(x - 3) \\ &= -x + 3 \\ x + y - 6 &= 0 \end{align*}
        $$

        Therefore, the equation of the tangent is $x + y - 6 = 0$.

    9.  There is no solution provided for this question.

    10. &nbsp;

        $$
        \begin{align*} 4R^2 &= 961n^3 \\ 8R \dfrac{dR}{dn} &= 2883n^2 \\ \dfrac{dR}{dn} &= \dfrac{2883n^2}{8R} \\ \end{align*}
        $$

        When $n = 160$ and $R = 31370$, $\dfrac{dR}{dn} = \dfrac{2883(160)^2}{8(31370)} \approx 294$.

        Therefore, if the number of employees is increased by $1000$, the revenue will go up by approximately $294$ million.
