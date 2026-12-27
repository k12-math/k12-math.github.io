---
title: "Properties of Limits"
source: "https://courseware.cemc.uwaterloo.ca/11/19/assignments/67"
course: "Calculus and Vectors"
---

# Properties of Limits

## Lesson Part 1

### Recall

To this point, we have seen that the graph of $f(x)$ can be very helpful in evaluating $\displaystyle \lim_{x\to a} f(x)$.

But, what if we wanted to evaluate this limit algebraically without the aid of the graph?

The following properties of limits can be used to algebraically evaluate a limit.

Here is a list of properties of limits.

If $\displaystyle \lim_{x\to a} f(x)$ and $\displaystyle \lim_{x \to a} g(x)$ exist, then we have the following properties:

Suppose that we are evaluating the limit as $x$ approaches $a$ of a function where the function is a constant. For example, $k$ might be the number $5$. The value of this limit is also $5$. So when we are evaluating the limit as $x$ approaches $a$ of a constant $k$, the value of that limit is $k$.

When evaluating the limit as $x$ approaches $a$ of function $x$, the value of the limit is $a$.

If we are adding two functions together, $f(x) + g(x)$, and we are asked to evaluate the limit as $x$ approaches $a$, then the limit of $f(x) + g(x)$ is the same as calculating the limit of each function separately and then adding those values together. So here we see that the limit as $x$ approaches $a$ of $f(x) + g(x)$ is the same as the limit as $x$ approaches $a$ of $f(x)$ plus the limit as $x$ approaches $a$ of $g(x)$. This is also the case when we are subtracting $g(x)$ from $f(x)$.

If we are multiplying a function times a constant, in this case we're using $c$ to represent that constant, we see that the limit as $x$ approaches $a$ of a constant $c$ times $f(x)$ is the same as multiplying the value of the limit as $x$ approaches $a$ of $f(x)$ by $c$. In other words, if we are multiplying by a constant inside the limit, we can remove that constant from inside the limit and multiply by it after we've evaluated the limit on $f(x)$.

If we have a product of two functions, in this case, we're multiplying $f(x)$ times $g(x)$, and we are asked to find the limit as $x$ approaches $a$, then the value of this limit is equal to finding the limit of each function separately and then multiplying these two values together. So in this case, the limit as $x$ approaches $a$ of $f(x)$ times $g(x)$ is the same as the limit as $x$ approaches $a$ of $f(x)$ times the limit as $x$ approaches $a$ of $g(x)$.

If we have a quotient of two functions, say $f(x)$ divided by $g(x)$, and we're asked to evaluate the limit as $x$ approaches $a$, the value of this limit is equal to calculating the limit of both functions separately and then dividing their two values. So here we write this as the limit as $x$ approaches $a$ of $f(x)$ divided by $g(x)$ is equal to the limit as $x$ approaches $a$ of $f(x)$ divided by the limit as $x$ approaches $a$ of $g(x)$. Since the limit as $x$ approaches $a$ of $g(x)$ is in the denominator, the value of this limit cannot be zero.

If we are asked to evaluate the limit as $x$ approaches $a$ of a function and on that function is an exponent, the value of this limit is the same as evaluating the limit as $x$ approaches $a$ of $f(x)$ and then applying the exponent after we have evaluated this limit. It should be noted here that this works in most cases but not always.\
**Note:** If $r$ is negative, then we are assuming $\displaystyle \lim_{x\to a} f(x) \neq 0$. If $r=\frac{p}{q}$ in lowest terms with $q$ even, then we are assuming that $\displaystyle \lim_{x\to a} f(x) \geq 0$. For example, if $r$ is equal to $\dfrac{1}{2}$, and the limit of $f(x)$ is a negative number, then we can't calculate the square root of this negative limit. So we need to make sure that we take extra care when applying limit property seven.

<!-- -->

1.  $\displaystyle \lim_{x\to a} k = k$, where $k$ is a constant.
2.  $\displaystyle \lim_{x\to a} x = a$.
3.  $\displaystyle \lim_{x\to a} \left [ f(x)\pm g(x) \right ] = \lim_{x\to a} f(x) \pm \lim_{x\to a} g(x)$.
4.  $\displaystyle \lim_{x\to a} cf(x) = c \left[ \lim_{x\to a} f(x) \right]$.
5.  $\displaystyle \lim_{x\to a} \left [ f(x)g(x)\right ] = \left [ \lim_{x\to a} f(x) \right ] \left [ \lim_{x\to a} g(x) \right ]$.
6.  $\displaystyle \lim_{x\to a} \dfrac{f(x)}{g(x)} = \dfrac{\displaystyle\lim_{x\to a} f(x)}{\displaystyle\lim_{x\to a} g(x)}$, provided $\displaystyle\lim_{x\to a} g(x) \neq 0$.
7.  $\displaystyle \lim_{x\to a} \left [ f(x) \right ]^{~r} = \left [ \lim_{x\to a} f(x) \right ]^r$, for most real numbers, $r$.

## Lesson Part 2

### Examples

#### Example 1

Let's now try the following example. Consider the limit $\displaystyle L=\lim_{x\to 2} \left ( x^2+5x-7\right )$. Look at the list of the limit properties and spot the limit property that we can apply to evaluate this limit.

If $\displaystyle \lim_{x\to a} f(x)$ and $\displaystyle \lim_{x \to a} g(x)$ exist, then we have the following properties

<!-- -->

1.  $\displaystyle \lim_{x\to a} k = k$, where $k$ is a constant.
2.  $\displaystyle \lim_{x\to a} x = a$.
3.  $\displaystyle \lim_{x\to a} \left [ f(x)\pm g(x) \right ] = \lim_{x\to a} f(x) \pm \lim_{x\to a} g(x)$.
4.  $\displaystyle \lim_{x\to a} cf(x) = c \left[ \lim_{x\to a} f(x) \right]$.
5.  $\displaystyle \lim_{x\to a} \left [ f(x)g(x)\right ] = \left [ \lim_{x\to a} f(x) \right ] \left [ \lim_{x\to a} g(x) \right ]$.
6.  $\displaystyle \lim_{x\to a} \dfrac{f(x)}{g(x)} = \dfrac{\displaystyle\lim_{x\to a} f(x)}{\displaystyle\lim_{x\to a} g(x)}$, provided $\displaystyle\lim_{x\to a} g(x) \neq 0$.
7.  $\displaystyle \lim_{x\to a} \left [ f(x) \right ]^{~r} = \left [ \lim_{x\to a} f(x) \right ]^r$, for most real numbers, $r$.\
    **Note:** If $r$ is negative, then we are assuming $\displaystyle \lim_{x\to a} f(x) \neq 0$. If $r=\frac{p}{q}$ in lowest terms with $q$ even, then we are assuming that $\displaystyle \lim_{x\to a} f(x) \geq 0$.

??? success "Solution"

    The first limit property that we will apply is limit property three, which tells us when we are evaluating a limit that has addition and subtraction contained within the function, we can evaluate the limit of each term in the addition and subtraction sentence separately, and then add and subtract the re-evaluated amounts.

    $$
    L = \displaystyle \lim_{x\to 2} x^2 + \lim_{x\to 2} 5x - \lim_{x\to 2} 7
    $$

    Now that we have applied limit property three, consider each of these limits separately. Let's look at the first limit. Which limit property should we apply to the limit as $x$ approaches $2$ of $x$ all raised to the exponent $2$? Limit properly seven talks about a function raised to an exponent. So we can apply limit property seven here to change the limit as $x$ approaches $2$ of $x^2$, to become the limit as $x$ approaches $2$ of $x$ all raised to the exponent $2$. Moving to the second limit, we see that we have a constant times a function of $x$. Limit property four tells us that we can remove the constant multiple of $5$ from the limit and evaluate the limit on $x$. So the limit as $x$ approaches $2$ of $5x$ becomes $5$ times the limit as $x$ approaches $2$ of $x$. The last limit is a limit of a constant. We will use limit property one in the next line to evaluate this limit.

    $$
    \displaystyle \lim_{x\to 2} x^2 + \lim_{x\to 2} 5x - \lim_{x\to 2} 7 =\displaystyle \left (\lim_{x\to 2} x \right )^2 +5 \left ( \lim_{x\to 2} x \right ) - \lim_{x\to 2} 7
    $$

    Now that we have applied limit properties three, four, and seven, we can use limit properties one and two to finally evaluate this limit. So for the limit as $x$ approaches $2$ of $x$ we will apply limit property two, which tells us that the value of this limit is the value that is approached. So we will substitute the value of $2$ for the limit. When we look at the second limit, we notice that the limit inside the brackets is equal to the limit that we just evaluated. Again, we will substitute $2$ in for the limit. The last limit is just the limit of a constant. And limit property one tells us that the limit of a constant evaluates to the constant itself.

    $$
    \displaystyle \left (\lim_{x\to 2} x \right )^2 +5 \left ( \lim_{x\to 2} x \right ) - \lim_{x\to 2} 7 = (2)^2 +5(2)-7
    $$

    $$
    (2)^2 +5(2)-7 = 7
    $$

    Putting it all together, we have

    $$
    \begin{align*}L &= \displaystyle \lim_{x\to 2} x^2 + \lim_{x\to 2} 5x - \lim_{x\to 2} 7 &\text{ by property 3}\\ L &=\displaystyle \left (\lim_{x\to 2} x \right )^2 +5 \left ( \lim_{x\to 2} x \right ) - \lim_{x\to 2} 7 &\text{ by properties 7 and 4}\\ L &= (2)^2 +5(2)-7 &\text{by properties 1 and 2}\\ L &= 7\end{align*}
    $$

#### Example 2

Now try the next example on your own, and then we will look at which limit properties we will apply and the order at which they will be applied.

Evaluate $\displaystyle L = \lim_{x\to -1} \dfrac{2x+3}{x-5}$.

??? success "Solution"

    When we look at the function $\dfrac{2x + 3}{x - 5}$, we see a quotient. So the very first limit property to apply is limit property six.

    $$
    L = \dfrac{\displaystyle \lim_{x\to -1} (2x+3)}{\displaystyle \lim_{x\to -1} (x-5)}
    $$

    We now have a limit in the numerator and a separate limit in the denominator. So we look at these on their own. Let's consider the numerator. The numerator is the addition of two functions. We know, then, to apply limit properly three. In the denominator, we have the difference of two functions. So again, we will apply limit property three.

    $$
    \dfrac{\displaystyle \lim_{x\to -1} (2x+3)}{\displaystyle \lim_{x\to -1} (x-5)} = \dfrac{\displaystyle \lim_{x\to -1} 2x + \lim_{x\to -1} 3}{\displaystyle \lim_{x\to -1} x -\lim_{x\to -1} 5}
    $$

    Now we have four separate limits. Let's begin with the first term in the numerator. In this case, we have a constant multiple of $2$ applied to the function $x$. Limit property four tells us that we can remove the $2$ from inside the limit. In the second term of the numerator, we see that it's a limit of a constant. We will deal with that on our next line. In the denominator, we have the limit of the function $x$, and we also have the limit of a constant. Let's wait till the next line to evaluate these two limits.

    $$
    \dfrac{\displaystyle \lim_{x\to -1} 2x + \lim_{x\to -1} 3}{\displaystyle \lim_{x\to -1} x -\lim_{x\to -1} 5} = \dfrac{\displaystyle 2\left (\lim_{x\to -1} x \right )+ \lim_{x\to -1} 3}{\displaystyle \lim_{x\to -1} x -\lim_{x\to -1} 5}
    $$

    Since we are left with only the limit as $x$ approaches $-1$ of $x$, or the limit as $x$ approaches $-1$ of a constant, we're going to apply limit properties one and two to evaluate this limit.

    $$
    \dfrac{\displaystyle 2\left (\lim_{x\to -1} x \right )+ \lim_{x\to -1} 3}{\displaystyle \lim_{x\to -1} x -\lim_{x\to -1} 5} = \dfrac{2(-1)+3}{(-1)-5}
    $$

    $$
    \dfrac{2(-1)+3}{(-1)-5} = -\dfrac{1}{6}
    $$

    You should arrive at the answer $-\dfrac{1}{6}$. Putting it all together, we have

    $$
    \begin{align*}L &= \dfrac{\displaystyle \lim_{x\to -1} (2x+3)}{\displaystyle \lim_{x\to -1} (x-5)} &\text{by property 6}\\ L &= \dfrac{\displaystyle \lim_{x\to -1} 2x + \lim_{x\to -1} 3}{\displaystyle \lim_{x\to -1} x -\lim_{x\to -1} 5} &\text{by property 3}\\ L &= \dfrac{\displaystyle 2\left (\lim_{x\to -1} x \right )+ \lim_{x\to -1} 3}{\displaystyle \lim_{x\to -1} x -\lim_{x\to -1} 5} &\text{by property 4}\\ L &= \dfrac{2(-1)+3}{(-1)-5} &\text{by properties 1 and 2}\\ L &= -\dfrac{1}{6}\end{align*}
    $$

#### Challenge Question

Now that we've done some practice with the first and second example, we now will know how to evaluate the limit of any polynomial or any rational function. The method of applying the limit properties is the same for any polynomial or rational function. Let's now try the following challenge question together.

Evaluate $\displaystyle L=\lim_{x\to 16} \dfrac{(2x-5)^{\frac{1}{3}}}{x-7}$.

??? success "Solution"

    When we look at the function inside the limit, we see a quotient, but we also see that the numerator is raised to the rational exponent $\dfrac{1}{3}$. What limit properties will we apply to evaluate this limit? The first limit property that we should use is limit property six. Since we have a quotient of two functions, applying limit property six gives us a limit in the numerator that's separate from the limit of the denominator.

    $$
    L = \dfrac{\displaystyle\lim_{x\to 16} \left [ (2x-5)^{\frac{1}{3}}\right ]}{\displaystyle\lim_{x\to 16} \left [ x-7 \right ]}
    $$

    Now let's consider the numerator. The function in the numerator has the rational exponent $\dfrac{1}{3}$. So we can apply limit properly seven to remove this rational exponent from inside the limit.

    $$
    L = \dfrac{\displaystyle \left [ \lim_{x\to 16} (2x-5)\right ]^{\frac{1}{3}}}{\displaystyle \lim_{x\to 16} \left [ x-7\right ]}
    $$

    In the denominator, we simply have a subtraction. In this case, we can apply limit property three to evaluate the limit of each term separately. We can also apply limit property three to the numerator since once the rational exponent has been removed from the function, we see that we still have a subtraction of two terms.

    $$
    L = \dfrac{\displaystyle \left [ \lim_{x\to 16} 2x-\lim_{x\to 16} 5 \right ]^{\frac{1}{3}}}{\left[ \displaystyle \lim_{x\to 16} x - \displaystyle \lim_{x\to 16} 7 \right]}
    $$

    Now, the first limit in the numerator has a constant multiple of $2$ applied to $x$. Limit property four tells us that we can remove this constant multiple from inside the limit.

    $$
    L = \dfrac{\displaystyle \left [ 2\left (\lim_{x\to 16} x \right )-\lim_{x\to 16} 5 \right ]^{\frac{1}{3}}}{\left [ \displaystyle \lim_{x\to 16} x -\lim_{x\to 16} 7 \right ]}
    $$

    Once we have applied limit properties six, seven, three, and four, we are now ready to evaluate this limit by applying limit properties one and two, which leaves us with

    $$
    L = \dfrac{\left [ 2(16)-5 \right ]^{\frac{1}{3}}}{[(16)-7]}
    $$

    $$
    L = \dfrac{(27)^{\frac{1}{3}}}{9}
    $$

    $$
    L = \dfrac{3}{9}
    $$

    $$
    L = \dfrac{1}{3}
    $$

    Putting it all together, we have

    $$
    \begin{align*}L &= \dfrac{\displaystyle\lim_{x\to 16} \left [ (2x-5)^{\frac{1}{3}}\right ]}{\displaystyle\lim_{x\to 16} \left [ x-7 \right ]} &\text{by property 6}\\ L &= \dfrac{\displaystyle \left [ \lim_{x\to 16} (2x-5)\right ]^{\frac{1}{3}}}{\displaystyle \lim_{x\to 16} \left [ x-7\right ]} &\text{by property 7}\\ L &= \dfrac{\displaystyle \left [ \lim_{x\to 16} 2x-\lim_{x\to 16} 5 \right ]^{\frac{1}{3}}}{\left[ \displaystyle \lim_{x\to 16} x - \displaystyle \lim_{x\to 16} 7 \right]} &\text{by property 3}\\ L &= \dfrac{\displaystyle \left [ 2\left (\lim_{x\to 16} x \right )-\lim_{x\to 16} 5 \right ]^{\frac{1}{3}}}{\left [ \displaystyle \lim_{x\to 16} x -\lim_{x\to 16} 7 \right ]} &\text{by property 4}\\ L &= \dfrac{\left [ 2(16)-5 \right ]^{\frac{1}{3}}}{[(16)-7]} &\text{by properties 1 and 2}\\ L &= \dfrac{(27)^{\frac{1}{3}}}{9}\\ L &= \dfrac{3}{9}\\ L &= \dfrac{1}{3}\end{align*}
    $$

### Check Your Understanding A

#### Question

Using the properties of limits, evaluate $\displaystyle \lim_{x \rightarrow 3} \left[\left(-4 x^2-3 x+4\right) \sqrt{(4 x-3)}\right]$.

??? success "Answer"

    $-123$

    **Feedback**

    <!-- -->

    1.  $\displaystyle \lim _{x \rightarrow a} k=k$, where $k$ is constant.
    2.  $\displaystyle \lim_{x \rightarrow a} x=a$.
    3.  $\displaystyle \lim_{x \rightarrow a}[f(x) \pm g(x)]=\lim _{x \rightarrow a} f(x) \pm \lim _{x \rightarrow a} g(x)$.
    4.  $\displaystyle \lim_{x \rightarrow a} c f(x)=c\left[\lim _{x \rightarrow a} f(x)\right]$
    5.  $\displaystyle \lim_{x \rightarrow a}[f(x) g(x)]=\left[\lim _{x \rightarrow a} f(x)\right]\left[\lim _{x \rightarrow a} g(x)\right]$.
    6.  $\displaystyle \lim_{x \rightarrow a} \dfrac{f(x)}{g(x)}=\dfrac{\displaystyle \lim _{x \rightarrow a} f(x)}{\displaystyle \lim _{x \rightarrow a} g(x)}$, provided $\displaystyle \lim _{x \rightarrow a} g(x) \neq 0$.
    7.  $\displaystyle \lim_{x \rightarrow a}[f(x)]^r=\left[\lim _{x \rightarrow a} f(x)\right]^r$, for most real numbers $r$.

    Therefore $\displaystyle \lim_{x \rightarrow3} \left[\left(-4x^2 - 3x + 4\right) \sqrt{(4x-3)}\right] = -123$.

### Check Your Understanding B

#### Question

If $\displaystyle \lim _{x \rightarrow 5} f(x)=-3$, use the properties of limits to evaluate $\displaystyle \lim_{x \rightarrow 5}\left[\sqrt{\left([f(x)]^4+x^4\right)}\right]$

??? success "Answer"

    $\sqrt{706}$

    **Feedback**

    Recall the following list of limit properties.

    <!-- -->

    1.  $\displaystyle \lim _{x \rightarrow a} k=k$, where $k$ is constant.
    2.  $\displaystyle \lim _{x \rightarrow a} x=a$.
    3.  $\displaystyle \lim _{x \rightarrow a}[f(x) \pm g(x)]=\lim _{x \rightarrow a} f(x) \pm \lim _{x \rightarrow a} g(x)$.
    4.  $\displaystyle \lim _{x \rightarrow a} c f(x)=c\left[\lim _{x \rightarrow a} f(x)\right]$.
    5.  $\displaystyle \lim _{x \rightarrow a}[f(x) g(x)]=\left[\lim _{x \rightarrow a} f(x)\right]\left[\lim _{x \rightarrow a} g(x)\right]$
    6.  $\displaystyle \lim _{x \rightarrow a} \dfrac{f(x)}{g(x)}=\dfrac{\displaystyle \lim _{x \rightarrow a} f(x)}{\displaystyle \lim _{x \rightarrow a} g(x)}$, provided $\displaystyle \lim _{x \rightarrow a} g(x) \neq 0$.
    7.  $\displaystyle \lim _{x \rightarrow a}[f(x)]^r=\left[\lim _{x \rightarrow a} f(x)\right]^r$, for most real numbers $r$.

    Therefore, $\displaystyle \lim _{x \rightarrow 5}\left[\sqrt{\left([f(x)]^4+x^4\right)}\right] = \sqrt{706}$.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 2: Check Your Understanding A | Question 04 |
| Lesson Part 2: Check Your Understanding B | Question 02 |

## Review

### Question 01—Version 1

Below is a list of properties of limits.

<!-- -->

1.  $\displaystyle \lim_{x \to a} k = k$, where $k$ is constant
2.  $\displaystyle \lim_{x \to a} x = a$
3.  $\displaystyle \lim_{x \to a} \left[f(x) \pm g(x)\right] = \lim_{x \to a}f(x) + \lim_{x \to a}g(x)$
4.  $\displaystyle \lim_{x \to a} cf(x) = c\left[\lim_{x \to a} f(x)\right]$
5.  $\displaystyle \lim_{x \to a} \left[f(x) g(x)\right] = \left[\lim_{x \to a} f(x)\right] \left[\lim_{x \to a} g(x)\right]$
6.  $\displaystyle \lim_{x \to a} \dfrac{f(x)}{g(x)} = \dfrac{\displaystyle \lim_{x \to a} f(x)}{\displaystyle \lim_{x \to a} g(x)}$, provided $\displaystyle \lim_{x \to a} g(x) \ne 0$
7.  $\displaystyle \lim_{x \to a} \left[f(x)\right]^r = \left[\lim_{x \to a} f(x)\right]^r$, for most real number $r$

From the listed limit properties above, select which is used in each step of the following limit calculation

$\begin{aligned} \lim _{x \rightarrow 4} \dfrac{(-(4 x))+4}{4 x-3} &=\dfrac{\displaystyle \lim _{x \rightarrow 4}(-4 x+4)}{\displaystyle \lim _{x \rightarrow 4}(4 x-3)} \\ &=\dfrac{\displaystyle \lim _{x \rightarrow 4}-4 x+\lim _{x \rightarrow 4} 4}{\displaystyle \lim _{x \rightarrow 4} 4 x-\lim _{x \rightarrow 4} 3} \\ &=\dfrac{\displaystyle -4 \lim _{x \rightarrow 4} x+\lim _{x \rightarrow 4} 4}{\displaystyle 4 \lim _{x \rightarrow 4} x-\lim _{x \rightarrow 4} 3} \\ &=\dfrac{\displaystyle -4(4)+\lim _{x \rightarrow 4} 4}{\displaystyle 4(4)-\lim _{x \rightarrow 4} 3} \\ &=\dfrac{-4(4)+4}{4(4)-3} \\ &=-\dfrac{12}{13} \end{aligned}$

<!-- -->

a.  $\displaystyle \lim _{x \rightarrow 4} \dfrac{(-(4 x))+4}{4 x-3} =\dfrac{ \displaystyle \lim _{x \rightarrow 4}(-4 x+4)}{\displaystyle \lim _{x \rightarrow 4}(4 x-3)}$
b.  $\dfrac{\displaystyle \lim _{x \rightarrow 4}(-4 x+4)}{\displaystyle \lim _{x \rightarrow 4}(4 x-3)} =\dfrac{ \displaystyle \lim _{x \rightarrow 4}-4 x+\lim _{x \rightarrow 4} 4}{\displaystyle \lim _{x \rightarrow 4} 4 x-\lim _{x \rightarrow 4} 3}$
c.  $\dfrac{\displaystyle \lim _{x \rightarrow 4}-4 x+\lim _{x \rightarrow 4} 4}{\displaystyle \lim _{x \rightarrow 4} 4 x-\lim _{x \rightarrow 4} 3} =\dfrac{\displaystyle -4 \lim _{x \rightarrow 4} x+\lim _{x \rightarrow 4} 4}{\displaystyle 4 \lim _{x \rightarrow 4} x-\lim _{x \rightarrow 4} 3}$
d.  $\dfrac{-4 \displaystyle \lim _{x \rightarrow 4} x+ \displaystyle \lim _{x \rightarrow 4} 4}{4 \displaystyle \lim _{x \rightarrow 4} x-\lim _{x \rightarrow 4} 3} =\dfrac{\displaystyle -4(4)+\lim _{x \rightarrow 4} 4}{\displaystyle 4(4)-\lim _{x \rightarrow 4} 3}$
e.  $\dfrac{-4(4)+\displaystyle \lim _{x \rightarrow 4} 4}{4(4)- \displaystyle \lim _{x \rightarrow 4} 3} =\dfrac{-4(4)+4}{4(4)-3}$

??? success "Answer"

    <!-- -->

    a.  6\. $\displaystyle \lim_{x \to a} \dfrac{f(x)}{g(x)} = \dfrac{\displaystyle \lim_{x \to a} f(x)}{\displaystyle \lim_{x \to a} g(x)}$, provided $\displaystyle \lim_{x \to a} g(x) \ne 0$
    b.  3\. $\displaystyle \lim_{x \to a} \left[f(x) \pm g(x)\right] = \lim_{x \to a}f(x) + \lim_{x \to a}g(x)$
    c.  4\. $\displaystyle \lim_{x \to a} cf(x) = c\left[\lim_{x \to a} f(x)\right]$
    d.  2\. $\displaystyle \lim_{x \to a} x = a$
    e.  1\. $\displaystyle \lim_{x \to a} k = k$, where $k$ is constant

### Question 01—Version 2

Below is a list of properties of limits.

<!-- -->

1.  $\displaystyle \lim_{x \to a} k = k$, where $k$ is constant
2.  $\displaystyle \lim_{x \to a} x = a$
3.  $\displaystyle \lim_{x \to a} \left[f(x) \pm g(x)\right] = \lim_{x \to a}f(x) + \lim_{x \to a}g(x)$
4.  $\displaystyle \lim_{x \to a} cf(x) = c\left[\lim_{x \to a} f(x)\right]$
5.  $\displaystyle \lim_{x \to a} \left[f(x) g(x)\right] = \left[\lim_{x \to a} f(x)\right] \left[\lim_{x \to a} g(x)\right]$
6.  $\displaystyle \lim_{x \to a} \dfrac{f(x)}{g(x)} = \dfrac{\displaystyle \lim_{x \to a} f(x)}{\displaystyle \lim_{x \to a} g(x)}$, provided $\displaystyle \lim_{x \to a} g(x) \ne 0$
7.  $\displaystyle \lim_{x \to a} \left[f(x)\right]^r = \left[\lim_{x \to a} f(x)\right]^r$, for most real number $r$

From the listed limit properties above, select which is used in each step of the following limit calculation

$$
\begin{align*} &\lim _{x \rightarrow 2}[(4 x+2)(-5 x+3)] \\ &=\left[\lim _{x \rightarrow 2}(4 x+2)\right]\left[\lim _{x \rightarrow 2}(-5 x+3)\right] \\ &=\left[\lim _{x \rightarrow 2} 4 x+\lim _{x \rightarrow 2} 2\right]\left[\lim _{x \rightarrow 2}-5 x+\lim _{x \rightarrow 2} 3\right] \\ &=\left[4 \lim _{x \rightarrow 2} x+\lim _{x \rightarrow 2} 2\right]\left[-5 \lim _{x \rightarrow 2} x+\lim _{x \rightarrow 2} 3\right] \\ &=\left[4(2)+\lim _{x \rightarrow 2} 2\right]\left[-5(2)+\lim _{x \rightarrow 2} 3\right] \\ &=[4(2)+2][-5(2)+3] \\ &=-70 \end{align*}
$$

<!-- -->

a.  $\displaystyle \lim _{x \rightarrow 2}[(4 x+2)(-5 x+3)] =\left[\lim _{x \rightarrow 2}(4 x+2)\right]\left[\lim _{x \rightarrow 2}(-5 x+3)\right]$
b.  $\displaystyle\left[\lim _{x \rightarrow 2}(4 x+2)\right]\left[\lim _{x \rightarrow 2}(-5 x+3)\right] =\left[\lim _{x \rightarrow 2} 4 x+\lim _{x \rightarrow 2} 2\right]\left[\lim _{x \rightarrow 2}-5 x+\lim _{x \rightarrow 2} 3\right]$
c.  $\displaystyle\left[\lim _{x \rightarrow 2} 4 x+\lim _{x \rightarrow 2} 2\right]\left[\lim _{x \rightarrow 2}-5 x+\lim _{x \rightarrow 2} 3\right] =\left[4 \lim _{x \rightarrow 2} x+\lim _{x \rightarrow 2} 2\right]\left[-5 \lim _{x \rightarrow 2} x+\lim _{x \rightarrow 2} 3\right]$
d.  $\displaystyle\left[4 \lim _{x \rightarrow 2} x+\lim _{x \rightarrow 2} 2\right]\left[-5 \lim _{x \rightarrow 2} x+\lim _{x \rightarrow 2} 3\right] =\left[4(2)+\lim _{x \rightarrow 2} 2\right]\left[-5(2)+\lim _{x \rightarrow 2} 3\right]$
e.  $\displaystyle\left[4(2)+\lim _{x \rightarrow 2} 2\right]\left[-5(2)+\lim _{x \rightarrow 2} 3\right] =[4(2)+2][-5(2)+3]$

??? success "Answer"

    <!-- -->

    a.  5\. $\displaystyle \lim_{x \to a} \left[f(x) g(x)\right] = \left[\lim_{x \to a} f(x)\right] \left[\lim_{x \to a} g(x)\right]$
    b.  3\. $\displaystyle \lim_{x \to a} \left[f(x) \pm g(x)\right] = \lim_{x \to a}f(x) + \lim_{x \to a}g(x)$
    c.  4\. $\displaystyle \lim_{x \to a} cf(x) = c\left[\lim_{x \to a} f(x)\right]$
    d.  2\. $\displaystyle \lim_{x \to a} x = a$
    e.  1\. $\displaystyle \lim_{x \to a} k = k$, where $k$ is constant

### Question 01—Version 3

Below is a list of properties of limits.

<!-- -->

1.  $\displaystyle \lim_{x \to a} k = k$, where $k$ is constant
2.  $\displaystyle \lim_{x \to a} x = a$
3.  $\displaystyle \lim_{x \to a} \left[f(x) \pm g(x)\right] = \lim_{x \to a}f(x) + \lim_{x \to a}g(x)$
4.  $\displaystyle \lim_{x \to a} cf(x) = c\left[\lim_{x \to a} f(x)\right]$
5.  $\displaystyle \lim_{x \to a} \left[f(x) g(x)\right] = \left[\lim_{x \to a} f(x)\right] \left[\lim_{x \to a} g(x)\right]$
6.  $\displaystyle \lim_{x \to a} \dfrac{f(x)}{g(x)} = \dfrac{\displaystyle \lim_{x \to a} f(x)}{\displaystyle \lim_{x \to a} g(x)}$, provided $\displaystyle \lim_{x \to a} g(x) \ne 0$
7.  $\displaystyle \lim_{x \to a} \left[f(x)\right]^r = \left[\lim_{x \to a} f(x)\right]^r$, for most real number $r$

From the listed limit properties above, select which is used in each step of the following limit calculation

$$
\begin{align*} \lim _{x \rightarrow 1}\left[2 x^2-3 x-4\right] &=\lim _{x \rightarrow 1} 2 x^2-\lim _{x \rightarrow 1} 3 x-\lim _{x \rightarrow 1} 4 \\ &=2 \lim _{x \rightarrow 1} x^2-3 \lim _{x \rightarrow 1} x-\lim _{x \rightarrow 1} 4 \\ &=2\left[\lim _{x \rightarrow 1} x\right]^2-3 \lim _{x \rightarrow 1} x-\lim _{x \rightarrow 1} 4 \\ &=2[1]^2-3(1)-\lim _{x \rightarrow 1} 4 \\ &=2[1]^2-3(1)-4 \\ &=-5 \end{align*}
$$

<!-- -->

a.  $\displaystyle \lim _{x \rightarrow 1}\left[2 x^2-3 x-4\right] = \lim _{x \rightarrow 1} 2 x^2-\lim _{x \rightarrow 1} 3 x-\lim _{x \rightarrow 1} 4$
b.  $\displaystyle \lim _{x \rightarrow 1} 2 x^2-\lim _{x \rightarrow 1} 3 x-\lim _{x \rightarrow 1} 4 =2 \lim _{x \rightarrow 1} x^2-3 \lim _{x \rightarrow 1} x-\lim _{x \rightarrow 1} 4$
c.  $\displaystyle 2 \lim _{x \rightarrow 1} x^2-3 \lim _{x \rightarrow 1} x-\lim _{x \rightarrow 1} 4 =2\left[\lim _{x \rightarrow 1} x\right]^2-3 \lim _{x \rightarrow 1} x-\lim _{x \rightarrow 1} 4$
d.  $\displaystyle 2\left[\lim _{x \rightarrow 1} x\right]^2-3 \lim _{x \rightarrow 1} x-\lim _{x \rightarrow 1} 4 =2[1]^2-3(1)-\lim _{x \rightarrow 1} 4$
e.  $\displaystyle 2[1]^2-3(1)-\lim _{x \rightarrow 1} 4 =2[1]^2-3(1)-4$

??? success "Answer"

    <!-- -->

    a.  3\. $\displaystyle \lim_{x \to a} \left[f(x) \pm g(x)\right] = \lim_{x \to a}f(x) + \lim_{x \to a}g(x)$
    b.  4\. $\displaystyle \lim_{x \to a} cf(x) = c\left[\lim_{x \to a} f(x)\right]$
    c.  7\. $\displaystyle \lim_{x \to a} \left[f(x)\right]^r = \left[\lim_{x \to a} f(x)\right]^r$, for most real number $r$
    d.  2\. $\displaystyle \lim_{x \to a} x = a$
    e.  1\. $\displaystyle \lim_{x \to a} k = k$, where $k$ is constant

### Question 02

If $\displaystyle \lim _{x \rightarrow 5} f(x)=-3$, use the properties of limits to evaluate $\displaystyle \lim_{x \rightarrow 5}\left[\sqrt{\left([f(x)]^4+x^4\right)}\right]$

??? success "Answer"

    $\sqrt{706}$

    **Feedback**

    Recall the following list of limit properties.

    <!-- -->

    1.  $\displaystyle \lim _{x \rightarrow a} k=k$, where $k$ is constant.
    2.  $\displaystyle \lim _{x \rightarrow a} x=a$.
    3.  $\displaystyle \lim _{x \rightarrow a}[f(x) \pm g(x)]=\lim _{x \rightarrow a} f(x) \pm \lim _{x \rightarrow a} g(x)$.
    4.  $\displaystyle \lim _{x \rightarrow a} c f(x)=c\left[\lim _{x \rightarrow a} f(x)\right]$.
    5.  $\displaystyle \lim _{x \rightarrow a}[f(x) g(x)]=\left[\lim _{x \rightarrow a} f(x)\right]\left[\lim _{x \rightarrow a} g(x)\right]$
    6.  $\displaystyle \lim _{x \rightarrow a} \dfrac{f(x)}{g(x)}=\dfrac{\displaystyle \lim _{x \rightarrow a} f(x)}{\displaystyle \lim _{x \rightarrow a} g(x)}$, provided $\displaystyle \lim _{x \rightarrow a} g(x) \neq 0$.
    7.  $\displaystyle \lim _{x \rightarrow a}[f(x)]^r=\left[\lim _{x \rightarrow a} f(x)\right]^r$, for most real numbers $r$.

    Therefore, $\displaystyle \lim _{x \rightarrow 5}\left[\sqrt{\left([f(x)]^4+x^4\right)}\right] = \sqrt{706}$.

### Question 03

Given that $\displaystyle \lim _{x \rightarrow 4} f(x)=-3$, $\displaystyle \lim _{x \rightarrow 4} g(x)=-1$, $\displaystyle \lim _{x \rightarrow 4} h(x)=-2$ use the properties of limits to evaluate $\displaystyle \lim _{x \rightarrow 4}\left[g(x) f(x)-\frac{3}{h(x)}\right]$.

??? success "Answer"

    $\dfrac{9}{2}$

    **Feedback**

    Recall the following list of limit properties.

    <!-- -->

    1.  $\displaystyle \lim _{x \rightarrow a} k=k$, where $k$ is constant.
    2.  $\displaystyle \lim_{x \rightarrow a} x=a$.
    3.  $\displaystyle \lim_{x \rightarrow a}[f(x) \pm g(x)]=\lim _{x \rightarrow a} f(x) \pm \lim _{x \rightarrow a} g(x)$.
    4.  $\displaystyle \lim_{x \rightarrow a} c f(x)=c\left[\lim _{x \rightarrow a} f(x)\right]$
    5.  $\displaystyle \lim_{x \rightarrow a}[f(x) g(x)]=\left[\lim _{x \rightarrow a} f(x)\right]\left[\lim _{x \rightarrow a} g(x)\right]$.
    6.  $\displaystyle \lim_{x \rightarrow a} \dfrac{f(x)}{g(x)}=\dfrac{\displaystyle \lim _{x \rightarrow a} f(x)}{\displaystyle \lim _{x \rightarrow a} g(x)}$, provided $\displaystyle \lim _{x \rightarrow a} g(x) \neq 0$.
    7.  $\displaystyle \lim_{x \rightarrow a}[f(x)]^r=\left[\lim _{x \rightarrow a} f(x)\right]^r$, for most real numbers $r$.

    Therefore, $\displaystyle \lim_{x \rightarrow 4}\left[g(x) f(x)-\dfrac{3}{h(x)}\right] = \dfrac{9}{2}$.

### Question 04

Using the properties of limits, evaluate $\displaystyle \lim_{x \rightarrow 3} \left[\left(-4 x^2-3 x+4\right) \sqrt{(4 x-3)}\right]$.

??? success "Answer"

    $-123$

    **Feedback**

    <!-- -->

    1.  $\displaystyle \lim _{x \rightarrow a} k=k$, where $k$ is constant.
    2.  $\displaystyle \lim_{x \rightarrow a} x=a$.
    3.  $\displaystyle \lim_{x \rightarrow a}[f(x) \pm g(x)]=\lim _{x \rightarrow a} f(x) \pm \lim _{x \rightarrow a} g(x)$.
    4.  $\displaystyle \lim_{x \rightarrow a} c f(x)=c\left[\lim _{x \rightarrow a} f(x)\right]$
    5.  $\displaystyle \lim_{x \rightarrow a}[f(x) g(x)]=\left[\lim _{x \rightarrow a} f(x)\right]\left[\lim _{x \rightarrow a} g(x)\right]$.
    6.  $\displaystyle \lim_{x \rightarrow a} \dfrac{f(x)}{g(x)}=\dfrac{\displaystyle \lim _{x \rightarrow a} f(x)}{\displaystyle \lim _{x \rightarrow a} g(x)}$, provided $\displaystyle \lim _{x \rightarrow a} g(x) \neq 0$.
    7.  $\displaystyle \lim_{x \rightarrow a}[f(x)]^r=\left[\lim _{x \rightarrow a} f(x)\right]^r$, for most real numbers $r$.

    Therefore, $\displaystyle \lim_{x \rightarrow3} \left[\left(-4x^2 - 3x + 4\right) \sqrt{(4x-3)}\right] = -123$.

## Exercises

1.  Given that $\displaystyle \lim_{x \rightarrow a} ~ f(x) = 4$ and $\displaystyle \lim_{x \rightarrow a} ~ g(x) = -2$, find the following limits:

    <!-- -->

    a.  $\displaystyle \lim_{x \rightarrow a} ~ \left( f(x) + g(x) \right)$
    b.  $\displaystyle \lim_{x \rightarrow a} ~ f(x)g(x)$
    c.  $\displaystyle \lim_{x \rightarrow a} ~ 4 f(x)$
    d.  $\displaystyle \lim_{x \rightarrow a} ~ \dfrac{f(x)}{g(x)}$
    e.  $\displaystyle \lim_{x \rightarrow a} ~ \dfrac{\sqrt{f(x)}}{g(x)}$
    f.  $\displaystyle \lim_{x \rightarrow a} ~ \dfrac{f(x) + 2}{2 - 2g(x)}$

2.  Find the following limits.

    <!-- -->

    a.  $\displaystyle \lim_{x \rightarrow 5} ~ (2x + 3)$
    b.  $\displaystyle \lim_{x \rightarrow 2} ~ (-x^2 + 3x - 2)$
    c.  $\displaystyle \lim_{t \rightarrow -1} ~ 5(t - 2)(t - 3)$
    d.  $\displaystyle \lim_{x \rightarrow 3} ~ \dfrac{x + 3}{x - 2}$
    e.  $\displaystyle \lim_{x \rightarrow 0} ~ 2(2x - 1)^3$
    f.  $\displaystyle \lim_{x \rightarrow -3} ~ \left( 5 - x \right)^{\frac{4}{3}}$

3.  Suppose we have that $\displaystyle \lim_{x \rightarrow 0} ~ f(x) = 2$ and $\displaystyle \lim_{x \rightarrow 0} ~ g(x) = -10$. State the limit properties that are used to accomplish steps (a), (b), and (c) of the following calculation:

    $$
    \begin{align*} \lim_{x \rightarrow 0} ~ \dfrac{3f(x) - g(x)}{(g(x) + 2)^{\frac{1}{3}}} &= \dfrac{\left( \displaystyle \lim_{x \rightarrow 0} \left( 3f(x) - g(x) \right) \right)}{\displaystyle \lim_{x \rightarrow 0} \left( g(x) + 2 \right)^{\frac{1}{3}} } \tag{a} \\ &= \dfrac{\displaystyle \lim_{x \rightarrow 0} 3f(x) - \displaystyle \lim_{x \rightarrow 0} g(x)}{\displaystyle \left( \lim_{x \rightarrow 0} \left( g(x) + 2 \right) \right)^{\frac{1}{3}} } \tag{b} \\ &= \dfrac{\displaystyle 3\lim_{x \rightarrow 0} f(x) - \lim_{x \rightarrow 0} g(x) }{\displaystyle \left( \lim_{x \rightarrow 0} g(x) + \lim_{x \rightarrow 0} 2 \right)^{\frac{1}{3}} } \tag{c} \\ &= \dfrac{ 3(2) - (-10) }{\left( -10 + 2 \right)^{\frac{1}{3}} } \\ &= \dfrac{16}{-2} \\ &= -8 \end{align*}
    $$

4.  If $\displaystyle \lim_{x \rightarrow 1} ~ f(x) = -2$ and $\displaystyle \lim_{x \rightarrow 1} ~ g(x) = 3$, then what is the value of $\displaystyle \lim_{x \rightarrow 1} \dfrac{ [f(x)]^3 + [g(x)]^2 }{5 - 2g(x)}$?

5.  If $\displaystyle \lim_{x \rightarrow a} ~ f(x) = 4$ and $\displaystyle \lim_{x \rightarrow a} ~ g(x) = -1$, then what is the value of $\displaystyle \lim_{x \rightarrow a} \sqrt{\dfrac{ 2\sqrt{5 + g(x)} }{3f(x) + 2g(x) + 6}}$?

6.  ![Line f through (a, f(a)), (b, 6); line g through (a, f(a)), (b, 2)](../../../assets/cemc/calculus-and-vectors/e665a22d-exercise-solution6.png) Let $a \lt b$ be real numbers. Consider two linear functions as shown in the graph. Evaluate $\displaystyle \lim_{x \rightarrow a} ~ \dfrac{f(x)}{g(x)}$.

7.  Give an example of functions $f(x)$ and $g(x)$ such that $\displaystyle \lim_{x \rightarrow 0} \left( f(x) + g(x) \right)$ exists but $\displaystyle \lim_{x \rightarrow 0} ~ f(x)$ and $\displaystyle \lim_{x \rightarrow 0} ~ g(x)$ do not exist.

8.  Give an example of a function such that $\displaystyle \lim_{x \rightarrow 0} ~ [f(x)]^2$ exists but $\displaystyle \lim_{x \rightarrow 0} ~ f(x)$ does not exist.

??? success "Answers"

    1.  <!-- -->

        a.  $2$
        b.  $-8$
        c.  $16$
        d.  $-2$
        e.  $-1$
        f.  $1$

    2.  <!-- -->

        a.  $13$
        b.  $0$
        c.  $60$
        d.  $6$
        e.  $-2$
        f.  $16$

    3.  <!-- -->

        a.  Property $6$
        b.  Properties $3$ and $7$
        c.  Properties $3$ and $4$

    4.  $-1$

    5.  $\frac{1}{2}$

    6.  $3$

    7.  Answers may vary; two such functions are $f(x) = \dfrac{1}{x}$ and $g(x) = -\dfrac{1}{x}$.

    8.  Answers may vary; one such function is

        $$
        f(x) = \begin{cases} 1 &\text{if } x \gt 0 \\ -1 &\text{if } x \leq 0 \end{cases}
        $$

        ![Piecewise function; y=-1 for x=0, y=1 for x0](../../../assets/cemc/calculus-and-vectors/becc2be5-answer-solution8.png)

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} \lim_{x \rightarrow 5} ~ (2x + 3) &= \lim_{x \to 5} ~ 2x + \lim_{x \to 5} ~ 3 & \text{property 3} \\ &= 2 \lim_{x \rightarrow 5} ~ x + \lim_{x \rightarrow 5} ~ 3 & \text{property 4} \\ &= 2(5) + 3 & \text{properties 2 and 1} \\ &= 13 \end{align*}
            $$

        b.  &nbsp;

            $$
            \begin{align*} \lim_{x \rightarrow 2} ~ (-x^2 + 3x - 2) &= \lim_{x \to 2} ~ (-x^2) + \lim_{x \to 2} ~ (3x) - \lim_{x \to 2}~2 & \text{property 3} \\ &= -\left( \lim_{x \rightarrow 2} ~ x \right)^2 + 3\lim_{x \rightarrow 2} ~ x - \lim_{x \rightarrow 2} ~ 2 & \text{properties 4 and 7}\\ &= -\left( 2 \right)^2 + 3(2) - 2 & \text{properties 2 and 1} \\ &= 0 \end{align*}
            $$

        c.  &nbsp;

            $$
            \begin{align*} \lim_{t \rightarrow -1} ~ 5(t - 2)(t - 3) &= 5 \left( \lim_{t \rightarrow -1} ~ (t - 2) \right) \left( \lim_{t \rightarrow -1} ~ (t - 3) \right) & \text{properties 4 and 5} \\ &= 5 \left( \lim_{t \rightarrow -1} ~ t - \lim_{t \rightarrow -1} 2 \right) \left( \lim_{t \rightarrow -1} ~ t - \lim_{t \rightarrow -1} ~ 3 \right) & \text{property 3} \\ &= 5 \left( -1 - 2 \right) \left( -1 - 3 \right) & \text{properties 2 and 1} \\ &= 60 \end{align*}
            $$

        d.  &nbsp;

            $$
            \begin{align*} \lim_{x \rightarrow 3} ~ \dfrac{x + 3}{x - 2} &= \dfrac{ \displaystyle \lim_{x \rightarrow 3} ~ (x + 3)}{ \displaystyle \lim_{x \rightarrow 3} ~ (x - 2)} & \text{property 6} \\ &= \dfrac{ \displaystyle \lim_{x \rightarrow 3} ~ x + \lim_{x \rightarrow 3} 3}{ \displaystyle \lim_{x \rightarrow 3} ~ x - \lim_{x \rightarrow 3} 2} & \text{property 3} \\ &= \dfrac{3 + 3}{3 - 2} & \text{properties 1 and 2} \\ &= \dfrac{6}{1} \\ &= 6 \end{align*}
            $$

        e.  &nbsp;

            $$
            \begin{align*} \lim_{x \rightarrow 0} ~ 2(2x - 1)^3 &= 2 \left( 2 \lim_{x \rightarrow 0} ~ x - \lim_{x \rightarrow 0} ~ 1 \right)^3 & \text{properties 4, 3, and 7} \\ &= 2(2(0) - 1)^3 & \text{properties 1 and 2} \\ &= -2 \end{align*}
            $$

        f.  &nbsp;

            $$
            \begin{align*} \lim_{x \rightarrow -3} ~ (5 - x)^{\frac{4}{3}} &= \left( \lim_{x \rightarrow -3} 5 - \lim_{x \rightarrow -3} x \right)^{\frac{4}{3}} & \text{properties 3 and 7} \\ &= (5 - (-3))^{\frac{4}{3}} & \text{properties 1 and 2} \\ &= 16 \end{align*}
            $$

    3.  There is no solution provided for this question.

    4.  &nbsp;

        $$
        \begin{align*} \lim_{x \rightarrow 1} \dfrac{[f(x)]^3 + [g(x)]^2}{5 - 2g(x)} &= \dfrac{ \left( \displaystyle \lim_{x \rightarrow 1} ~ f(x) \right)^3 + \left( \displaystyle \lim_{x \rightarrow 1} ~ g(x) \right)^2}{\displaystyle \lim_{x \rightarrow 1} ~ 5 - 2 \lim_{x \rightarrow 1} g(x)} \\ &= \dfrac{(-2)^3 + (3)^2}{5 - 2(3)} \\ &= -1 \end{align*}
        $$

    5.  There is no solution provided for this question.

    6.  ![Line f through (a, f(a)), (b, 6); line g through (a, f(a)), (b, 2)](../../../assets/cemc/calculus-and-vectors/e665a22d-exercise-solution6.png)

        The points $(a, 0)$ and $(b, a)$ lie on the line $y = f(x)$ and so an equation to the line is

        $$
        f(x) = \dfrac{6}{b - a} (x - a)
        $$

        Similarly, an equation for the line $y = g(x)$ is

        $$
        g(x) = \dfrac{2}{b - a}(x - a)
        $$

        If $x \neq a$, then $g(x) \neq 0$ and $\dfrac{f(x)}{g(x)} = 3$. Therefore, $\displaystyle\lim_{x \to a} ~ \dfrac{f(x)}{g(x)} = 3$.

        This limit can also be evaluated using similar triangles.

    7.  There is no solution provided for this question.

    8.  There are many possible solutions to this question. One possible function is

        $$
        f(x) = \begin{cases} 1 &\text{if } x \gt 0 \\ -1 &\text{if } x \leq 0 \end{cases}
        $$

        Observe that $f(x)^2 = 1$ for all $x \in \mathbb{R}$. Then $\displaystyle \lim_{x \rightarrow 0} ~ [f(x)]^2 = 1$. However, by definition of $f(x)$,

        $$
        \displaystyle \lim_{x \rightarrow 0^-} ~ f(x) = -1 \neq 1 = \lim_{x \rightarrow 0^+} ~ f(x)
        $$

        so $\displaystyle \lim_{x \rightarrow 0} ~ f(x)$ does not exist. ![Piecewise function; y=-1 for x=0, y=1 for x0](../../../assets/cemc/calculus-and-vectors/becc2be5-answer-solution8.png)
