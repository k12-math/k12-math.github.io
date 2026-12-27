---
title: "Proving Trigonometric Identities"
source: "https://courseware.cemc.uwaterloo.ca/8/37/assignments/298"
course: "Advanced Functions and Pre-Calculus"
---

# Proving Trigonometric Identities

## Lesson Part 1

### In This Module

<!-- -->

-   We will analyze trigonometric identities numerically and graphically.
-   We will discuss techniques used to manipulate and simplify expressions in order to prove trigonometric identities algebraically.

**Recall:** A trigonometric identity is an equation formed by the equivalence of two trigonometric expressions.

The solution to the equation must be the set of all values of the variable, in which both expressions are defined.

### Examples

#### Example 1

Consider the trigonometric equation

$$
\sin^2(x) - \cos^2(x) = \sin(x) - \cos(x)
$$

Is this equation an identity?

Is this statement true for all values of $x$?

??? success "Solution"

    When $x = \dfrac{\pi}{4}$, we can show through substitution that the left side of the equation is equal to $0$, and the right side of the equation is also equal to $0$.

    $$
    \begin{align*} \text{L.S.} &= \sin^2\left(x\right) - \cos^2\left(x\right) \\ &= \sin^2\left(\dfrac{\pi}{4}\right) - \cos^2\left(\dfrac{\pi}{4}\right) \\ &= \left(\dfrac{1}{\sqrt{2}}\right)^2 - \left(\dfrac{1}{\sqrt{2}}\right)^2 \\ &= 0 \end{align*}
    $$

    $$
    \begin{align*} \text{R.S.} &= \sin\left(x\right) - \cos\left(x\right) \\ &= \sin\left(\dfrac{\pi}{4}\right) - \cos\left(\dfrac{\pi}{4}\right) \\ &= \dfrac{1}{\sqrt{2}} - \dfrac{1}{\sqrt{2}} \\ &= 0 \end{align*}
    $$

    Therefore, $\text{L.S.} = \text{R.S.}$ and the statement is true when $x = \dfrac{\pi}{4}$.

    When $x = \dfrac{\pi}{2}$, we can show the left side of the equation is equal to $1$, and the right side of the equation is also equal to $1$.

    $$
    \begin{align*} \text{L.S.} &= \sin^2\left(x\right) - \cos^2\left(x\right) \\ &= \sin^2\left(\dfrac{\pi}{2}\right) - \cos^2\left(\dfrac{\pi}{2}\right) \\ &= \left(1\right)^2 - \left(0\right)^2 \\ &= 1 \end{align*}
    $$

    $$
    \begin{align*} \text{R.S.} &= \sin\left(x\right) - \cos\left(x\right) \\ &= \sin\left(\dfrac{\pi}{2}\right) - \cos\left(\dfrac{\pi}{2}\right) \\ &= 1 - 0 \\ &= 1 \end{align*}
    $$

    Therefore, $\text{L.S.} = \text{R.S.}$

    This equality statement holds true for $x = \dfrac{\pi}{4}$ and $x = \dfrac{\pi}{2}$.

    Can we conclude that $\sin^2(x) - \cos^2(x) = \sin(x) - \cos(x)$ is an identity?

    If we graph the functions $f(x) = \sin^2(x) - \cos^2(x)$ and $g(x) = \sin(x) - \cos(x)$, using technology, we see that $f(x) = g(x)$ for an infinite number of values of $x$ due to the periodic nature of the two functions.

    ![f at x and g at x cross one another periodically but are distinct curves with different amplitudes and periods.](../../../assets/cemc/advanced-functions-and-pre-calculus/16193f19-e1.png)

    However, we cannot say $f(x) = g(x)$ for all values of $x$ within the domains of the two functions (in this case, for all real values of $x$). The graphs of $f(x)$ and $g(x)$ are not the same.

    $\sin^2(x) - \cos^2(x) = \sin(x) - \cos(x)$ is not an identity, but a conditional equation that is true for certain values of $x$.

    We don't need to use this graphical approach to verify an equality statement is not an identity.

    Finding one value of the variable that does not satisfy the equation is sufficient.

    For example, when $x = \dfrac{\pi}{3}$

    $$
    \begin{align*} \text{L.S.} &= \sin^2\left(x\right) - \cos^2\left(x\right) \\ &= \sin^2\left(\dfrac{\pi}{3}\right) - \cos^2\left(\dfrac{\pi}{3}\right) \\ &= \left(\dfrac{\sqrt{3}}{2}\right)^2 - \left(\dfrac{1}{2}\right)^2 \\ &= \dfrac{1}{2} \end{align*}
    $$

    $$
    \begin{align*} \text{R.S.} &= \sin\left(x\right) - \cos\left(x\right) \\ &= \sin\left(\dfrac{\pi}{3}\right) - \cos\left(\dfrac{\pi}{3}\right) \\ &= \dfrac{\sqrt{3}}{2} - \dfrac{1}{2} \\ &= \dfrac{\sqrt{3}-1}{2} \end{align*}
    $$

    Therefore, $\text{L.S.} \neq \text{R.S.}$

    Since $x = \dfrac{\pi}{3}$ does not satisfy the equation, but is in the domain of the expression on each side of the equation, $\sin^2(x) - \cos^2(x) = \sin(x) - \cos(x)$ is not an identity.

    It was good to discuss the validity of the statement. Simplifying $\sin^2(x) - \cos^2(x)$ to $\sin(x) - \cos(x)$ is a common error. We have shown numerically and graphically that $\sin^2(x) - \cos^2(x) \neq \sin(x) - \cos(x)$ for all permissible values of $x$.

    Algebraically, if we consider the left side of the statement, $\sin^2(x) - \cos^2(x)$, it's a difference of perfect squares, and can be factored as such.

    $$
    \sin^2(x) - \cos^2(x) = \Big(\sin(x) + \cos(x)\Big)\Big(\sin(x) - \cos(x)\Big)
    $$

    and

    $$
    \Big(\sin(x) + \cos(x)\Big)\Big(\sin(x) - \cos(x)\Big) \neq \sin(x) - \cos(x)
    $$

    unless

    $$
    \sin(x) - \cos(x) = 0 \text{ or } \sin(x) + \cos(x) = 1
    $$

    Again, we can conclude that $\sin^2(x) - \cos^2(x) = \sin(x) - \cos(x)$ is not a trigonometric identity, but rather a conditional equation satisfied only by a specific set of values.

## Lesson Part 2

### Examples

#### Example 2

Is the statement $\dfrac{1}{1 + \sin(x)} + \dfrac{1}{1 - \sin(x)} = 2 \sec^2(x)$ an identity?

??? success "Solution"

    Let's first consider the graphs of the two functions representing the expression on each side of the statement using graphing technology.

    $$
    {\color{NavyBlue}f(x) = \dfrac{1}{1 + \sin(x)} + \dfrac{1}{1 - \sin(x)}}
    $$

    $$
    {\color{BrickRed}g(x) =2\sec^2(x)}
    $$

    The graphs of $f(x)$ and $g(x)$ appear identical.

    Each function shares the same restrictions on $x$.

    ![f at x and g at x both have periodic troughs with minimum value 2.](../../../assets/cemc/advanced-functions-and-pre-calculus/977eb5f2-e2_1.png)

    For $f(x) = \dfrac{1}{1+\sin(x)} + \dfrac{1}{1 - \sin(x)}$, $\sin(x) \neq \pm 1$ and $g(x) = 2\sec^2(x)$ is undefined when $\cos(x) = 0$. Therefore, for both functions, $x \neq \dfrac{\pi}{2} + n\pi, n \in \mathbb{Z}$.

    Vertical asymptotes are $x = \dfrac{\pi}{2} + n\pi, n \in \mathbb{Z}$, for both functions, and they occur where the function is not defined.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/153c6d5a-e2_2.png)

    The fact that the graphs of these two functions appear identical suggests that

    $$
    \dfrac{1}{1+\sin(x)} + \dfrac{1}{1 - \sin(x)} = 2\sec^2(x)
    $$

    may be an identity; however, these graphs show the behaviour of the functions within a specific set of values only (in this case, for $x$ between $-\dfrac{7\pi}{2}$ and $\dfrac{7\pi}{2}$) and not for all values in the domain of each function. To prove this statement is an identity, we must take an algebraic approach.

    When proving an identity we do not assume equality.

    For this reason, we work with each side of the equation, left and right sides, independently.

    By making substitutions using basic fundamental identities discussed in the previous module and simplifying the expression on one or both sides of the equation, we will show that the left side of the equation equals the right side.

    $$
    \text{L.S.} = \dfrac{1}{1 + \sin(x)} + \dfrac{1}{1 - \sin(x)}\qquad\text{R.S.} = 2 \sec^2(x)
    $$

    We begin with the more complicated expression on the left side. There's no substitution that can be made at this point. So we will begin to simplify by finding a common denominator and adding the two terms.

    $$
    \begin{align*} \text{L.S.} &= \dfrac{1}{1 + \sin(x)} + \dfrac{1}{1 - \sin(x)} \\ &=\dfrac{1{\color{BrickRed}\Big(1 - \sin(x)\Big)}}{\Big(1 + \sin(x)\Big){\color{BrickRed}\Big(1 - \sin(x)\Big)}} + \dfrac{1{\color{BrickRed}\Big(1 + \sin(x)\Big)}}{\Big(1 - \sin(x)\Big){\color{BrickRed}\Big(1+\sin(x)\Big)}} \\ &= \dfrac{1 - \sin(x) + 1 + \sin(x)}{\Big(1 + \sin(x)\Big)\Big(1 - \sin(x)\Big)} \\ &= \dfrac{2}{\Big(1 + \sin(x)\Big)\Big(1 - \sin(x)\Big)} \end{align*}
    $$

    The numerator simplifies to $2$. Should we multiply the factors of the denominator? That depends. If we were able to find a factor in the numerator equivalent to one of the factors in the denominator, allowing us to simplify the rational expression, then we would want to work with the denominator in factored form. That is not the case here. So we will expand the denominator.

    $$
    \dfrac{2}{\Big(1 + \sin(x)\Big)\Big(1 - \sin(x)\Big)} = \dfrac{2}{{\color{BrickRed}1 - \sin^2(x)}}
    $$

    It is important to keep in mind where you are headed. The right side of the equation is $2 \sec^2(x)$, or $\dfrac{2}{\cos^2(x)}$. By expanding and simplifying the denominator, we have $\dfrac{2}{1 - \sin^2(x)}$. Using the Pythagorean identity, we can substitute $\cos^2(x)$ in for $1 - \sin^2(x)$.

    $$
    \dfrac{2}{{\color{BrickRed}1 - \sin^2(x)}} = \dfrac{2}{{\color{BrickRed}\cos^2(x)}}
    $$

    Finally, we can replace $\dfrac{1}{\cos^2(x)}$ with $\sec^2(x)$ to show that the left side is equal to the right side:

    $$
    \begin{align*} \dfrac{2}{{\color{BrickRed}\cos^2(x)}} & = 2\left(\dfrac{1}{\cos^2(x)}\right) \\ &= 2\sec^2(x) \\ &= \text{R.S.} \end{align*}
    $$

    Thus, $\dfrac{1}{1 + \sin(x)} + \dfrac{1}{1 - \sin(x)} = 2\sec^2(x)$ is an identity. This statement holds true for all permissible values of the variable.

## Lesson Part 3

### Examples

#### Example 3

Prove $\dfrac{\tan(x) - \sin(x)}{1 - \sec(x)} = -\sin(x)$.

??? success "Solution"

    We will work with each side of the statement independently beginning with the more complicated expression on the left-hand side.

    A typical first step in proving an identity is to express all ratios in terms of $\sin(x)$ and $\cos(x)$. We do so using the quotient and reciprocal identities:

    $$
    \begin{align*} \text{L.S.} &=\dfrac{\tan(x) - \sin(x)}{1 - \sec(x)} \\ &= \dfrac{\dfrac{\sin(x)}{\cos(x)} - \sin(x)}{1 - \dfrac{1}{\cos(x)}} \end{align*}
    $$

    One way to deal with the rational forms within the rational expression here is to multiply numerator and denominator by $\cos(x)$. This is equivalent to multiplying by $1$. We can assume $\cos(x)\neq 0$ since the left side expression is undefined when $\cos(x)=0$ and thus not in the domain of this identity.

    $$
    \begin{align*} \text{L.S.} &=\dfrac{\left(\dfrac{\sin(x)}{\cos(x)}-\sin(x)\right)}{\left(1 - \dfrac{1}{\cos(x)}\right)} \times \dfrac{{\color{BrickRed}\cos(x)}}{{\color{BrickRed}\cos(x)}} \\ &=\dfrac{\left(\dfrac{\sin(x)}{\cancel{\cos(x)}}\right){\color{BrickRed}\cancel{(\cos(x))}} - \sin(x){\color{BrickRed}(\cos(x))}}{1{\color{BrickRed}(\cos(x))} - \dfrac{1}{\cancel{\cos(x)}}{\color{BrickRed}\cancel{(\cos(x))}}} \\ & = \dfrac{\sin(x) - \sin(x)\cos(x)}{\cos(x) - 1} \end{align*}
    $$

    We know that we must simplify this expression to $-\sin(x)$ when we simplify the rational expressions by factoring. If we factor $\sin(x)$ from the two terms in the numerator, we get

    $$
    \begin{align*} \text{L.S.} &= \dfrac{{\color{BrickRed}\sin(x)}(1 - \cos(x))}{\cos(x) - 1} \end{align*}
    $$

    This leaves us with $1-\cos(x)$, which is negative of $\cos(x)-1$, a factor in the denominator. By factoring $-1$ from the terms in the denominator, we can eliminate $1-\cos(x)$ from the numerator and denominator:

    $$
    \begin{align*} \text{L.S.} &= \dfrac{{\color{BrickRed}\sin(x)}\cancel{(1 - \cos(x))}}{{\color{BrickRed}-1}\cancel{(1 - \cos(x))}} \\ &= -\sin(x) \\ &= \text{R.S.} \end{align*}
    $$

    Here is the complete simplification procedure when all steps are put together:

    $$
    \begin{align*} \text{L.S.} &=\dfrac{\tan(x) - \sin(x)}{1 - \sec(x)} \\ &= \dfrac{\dfrac{\sin(x)}{\cos(x)} - \sin(x)}{1 - \dfrac{1}{\cos(x)}} \\ &=\dfrac{\left(\dfrac{\sin(x)}{\cos(x)}-\sin(x)\right)}{\left(1 - \dfrac{1}{\cos(x)}\right)} \times \dfrac{{\color{BrickRed}\cos(x)}}{{\color{BrickRed}\cos(x)}} \\ &=\dfrac{\left(\dfrac{\sin(x)}{\cancel{\cos(x)}}\right){\color{BrickRed}\cancel{(\cos(x))}} - \sin(x){\color{BrickRed}(\cos(x))}}{1{\color{BrickRed}(\cos(x))} - \dfrac{1}{\cancel{\cos(x)}}{\color{BrickRed}\cancel{(\cos(x))}}} \\ & = \dfrac{\sin(x) - \sin(x)\cos(x)}{\cos(x) - 1} \\ &= \dfrac{{\color{BrickRed}\sin(x)}(1 - \cos(x))}{\cos(x) - 1} \\ &= \dfrac{{\color{BrickRed}\sin(x)}\cancel{(1 - \cos(x))}}{{\color{BrickRed}-1}\cancel{(1 - \cos(x))}} \\ &= -\sin(x) \\ &= \text{R.S.} \end{align*}
    $$

    Therefore,

    $$
    \dfrac{\tan(x) - \sin(x)}{1 - \sec(x)} = -\sin(x)
    $$

    It is important to communicate all your steps when proving an identity to present a clear argument. The proof presented here demonstrates a variety of practises used to transform one side of an identity to equal the other.

    Before moving on, let's take another look at this identity. You may or may not have noticed after expressing the ratios in terms of $\sin(x)$ and $\cos(x)$, that $\sin(x)$ is a factor common to both terms in the numerator:

    $$
    \begin{align*} \text{L.S.} &= \dfrac{\tan(x) - \sin(x)}{1 - \sec(x)} \\ &= \dfrac{\dfrac{\sin(x)}{\cos(x)} - \sin(x)}{1 - \dfrac{1}{\cos(x)}} \end{align*}
    $$

    After factoring, the remaining factor in the numerator, $\dfrac{1}{\cos(x)}-1$, is the negative of the denominator, thus simplifying the procedure:

    $$
    \begin{align*} \text{L.S.}&= \dfrac{{\color{BrickRed}\sin(x)}\left(\dfrac{1}{\cos(x)} - 1\right)}{\left(1 - \dfrac{1}{\cos(x)}\right)} \\ &= \dfrac{\sin(x)\left(\dfrac{1}{\cos(x)} - 1\right)}{{\color{BrickRed}-1}\left(\dfrac{1}{\cos(x)} - 1\right)} \\ &= -\sin(x) \\ &= \text{R.S.} \end{align*}
    $$

    There is more than one way to manipulate these trigonometric expressions. Keep your eyes peeled for more efficient methods.

    We have proven this identity in two different ways. But before moving on, let's take a moment to analyse graphically using technology.

    Graph of the functions $f(x) = \dfrac{\tan(x) - \sin(x)}{1 - \sec(x)}$ and $g(x) = -\sin(x)$, which represent the expressions on each side of the identity equation $\dfrac{\tan(x) - \sin(x)}{1 - \sec(x)} = -\sin(x)$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/10e5afa6-e3.png)

    The graphs of the functions $f(x) = \dfrac{\tan(x) - \sin(x)}{1 - \sec(x)}$ and $g(x) = -\sin(x)$ are almost identical.

    However, the function $f(x) = \dfrac{\tan(x) - \sin(x)}{1 - \sec(x)}$ has non-permissible values for $x$.

    The ratios, $\tan(x)$ and $\sec(x)$, are undefined when $\cos(x) = 0$, therefore $x \neq \dfrac{\pi}{2} + n\pi, n \in \mathbb{Z}$.

    As well, $1 - \sec(x) = 0$ when $\sec(x) = 1$, that is, when $\cos(x) = 1$, so $x \neq 2n\pi, n \in \mathbb{Z}$.

    There are holes in the graph of the function $f(x) = \dfrac{\tan(x) - \sin(x)}{1 - \sec(x)}$ at $x = \dfrac{\pi}{2} + n\pi \text{ and } x = 2n\pi, n \in \mathbb{Z}$ as shown in the figure. Hole discontinuity may not be evident on graphs obtained using graphing technology. Care should be taken when graphing these functions with or without technology.

    We may prove an identity without concern for or mention of these non-permissible values, which is fine since we are proving that the statement is true for all permissible values of the variable only. However, we should be aware that restrictions on the variable may exist, since it is these restrictions that allow us to carry out certain steps in our algebraic proof of the identity.

## Lesson Part 4

### Examples

#### Example 4

Prove $\dfrac{\cos(\theta)\cot(\theta)}{\cot(\theta) - \cos(\theta)} = \dfrac{\cot(\theta) + \cos(\theta)}{\cos(\theta)\cot(\theta)}$.

You may need to manipulate and simplify both sides of the equation to show that the left side equals the right side. The proof to this example is fairly challenging.

??? success "Solution"

    Because there are many different approaches that can be taken to simplify these expressions, your solution may look different from the one that is presented here.

    Beginning on the left side, we can replace $\cot(\theta)$ with $\dfrac{\cos(\theta)}{\sin(\theta)}$:

    $$
    \begin{align*} \text{L.S.} &= \dfrac{\cos(\theta)\cot(\theta)}{\cot(\theta) - \cos(\theta)} \\ &= \dfrac{\cos(\theta){\color{BrickRed}\left(\dfrac{\cos(\theta)}{\sin(\theta)}\right)}}{{\color{BrickRed}\left(\dfrac{\cos(\theta)}{\sin(\theta)}\right)} - \cos(\theta)} \\ \end{align*}
    $$

    If we multiply the numerator and denominator by $\sin(\theta)$, we can simplify the fractional form within the rational trigonometric expression:

    $$
    \begin{align*} \text{L.S.} &= \dfrac{\left(\dfrac{\cos^2(\theta)}{\sin(\theta)}\right)}{\left(\dfrac{\cos(\theta)}{\sin(\theta)} - \cos(\theta)\right)} \times \dfrac{{\color{BrickRed}\sin(\theta)}}{{\color{BrickRed}\sin(\theta)}} \\ &= \dfrac{\left(\dfrac{\cos^2(\theta)}{\sin(\theta)}\right){\color{BrickRed}\sin(\theta)}}{\left(\dfrac{\cos(\theta)}{\sin(\theta)}\right){\color{BrickRed}\sin(\theta)} - \cos(\theta){\color{BrickRed}\sin(\theta)}} \\ &= \dfrac{\cos^2(\theta)}{\cos(\theta) - \cos(\theta)\sin(\theta)} \\ \end{align*}
    $$

    Finally, to simplify the rational trigonometric expression further, we factor out $\cos(\theta)$ in the denominator:

    $$
    \begin{align*} \text{L.S.} &= \dfrac{\cos^{\cancel{2}}(\theta)}{\color{BrickRed}{\cancel{\cos(\theta)}}(1 - \sin(\theta))} \\ &= \dfrac{\cos(\theta)}{1 - \sin(\theta)} \end{align*}
    $$

    We can simplify no further.

    We now work with the right side of the equation. After replacing $\cot(\theta)$ with $\dfrac{\cos(\theta)}{\sin(\theta)}$, we can simplify the expression the same way we did the left side:

    $$
    \begin{align*} \text{R.S.} &= \dfrac{\cot(\theta) + \cos(\theta)}{\cos(\theta)\cot(\theta)} \\ &= \dfrac{{\color{BrickRed}\dfrac{\cos(\theta)}{\sin(\theta)}}+\cos(\theta)}{\cos(\theta){\color{BrickRed}\left(\dfrac{\cos(\theta)}{\sin(\theta)}\right)}} \\ \end{align*}
    $$

    Let's take a slightly different approach. First, add the terms of the numerator by finding a common denominator:

    $$
    \begin{align*} \text{R.S.} &= \dfrac{\dfrac{\cos(\theta)}{\sin(\theta)} + \cos(\theta)\Big(\dfrac{{\color{BrickRed}\sin(\theta)}}{{\color{BrickRed}\sin(\theta)}}\Big)}{\dfrac{\cos^2(\theta)}{\sin(\theta)}} \\ \end{align*}
    $$

    To divide the numerator by $\dfrac{\cos^2(\theta)}{\sin(\theta)}$, we multiply by its reciprocal. Then, a factor of $\sin(\theta)$ can be cancelled from the numerator and denominator.

    $$
    \begin{align*} \text{R.S.}&= \dfrac{\cos(\theta) + \cos(\theta)\sin(\theta)}{\cancel{\sin(\theta)}} \times \dfrac{\cancel{\sin(\theta)}}{\cos^2(\theta)} \\ &= \dfrac{\cos(\theta) + \cos(\theta)\sin(\theta)}{\cos^2(\theta)} \\ \end{align*}
    $$

    Finally, by factoring $\cos(\theta)$ from each term in the numerator and simplifying, we obtain

    $$
    \begin{align*} \text{R.S.}&= \dfrac{\color{BrickRed}\cancel{\cos(\theta)}\Big(1 + \sin(\theta)\Big)}{\cos^{\cancel{2}}(\theta)} \\ &= \dfrac{1 + \sin(\theta)}{\cos(\theta)} \end{align*}
    $$

    The right side is simplified, but does not equal the left side. It appears we have hit a dead end.

    However, here's a trick. By multiplying the numerator and denominator of the left side by the conjugate form of $1-\sin(\theta)$, that is multiplying by, $1+\sin(\theta)$, we obtain an expression that is equal to $\cos^2(\theta)$:

    $$
    \begin{align*} \text{L.S.} &= \dfrac{\cos(\theta)}{1 - \sin(\theta)} \\ &= \dfrac{\cos(\theta)}{(1 - \sin(\theta))} \times \dfrac{{\color{BrickRed}1 + \sin(\theta)}}{{\color{BrickRed}1 + \sin(\theta)}} \\ &= \dfrac{\cos(\theta)(1 + \sin(\theta))}{\color{BrickRed}1 - \sin^2(\theta)} \\ &= \dfrac{\cos(\theta)\Big(1 + \sin(\theta)\Big)}{\cos^2(\theta)} \\ \end{align*}
    $$

    Now, $1+\sin(\theta)$ is a factor of the numerator, which appears in the numerator expression on the right side of the equation. Leaving the numerator in factored form allows us to simplify the expression by eliminating a factor of $\cos(\theta)$:

    $$
    \begin{align*} \text{L.S.} &= \dfrac{\cancel{\cos(\theta)}\Big(1 + \sin(\theta)\Big)}{\cos^{\cancel{2}}(\theta)} \\ &= \dfrac{1 + \sin(\theta)}{\cos(\theta)} \\ &= \text{R.S.} \end{align*}
    $$

    Here is the complete simplification procedure when all steps are put together:

    $$
    \begin{align*} \text{L.S.} &= \dfrac{\cos(\theta)\cot(\theta)}{\cot(\theta) - \cos(\theta)} \\ &= \dfrac{\cos(\theta){\color{BrickRed}\left(\dfrac{\cos(\theta)}{\sin(\theta)}\right)}}{{\color{BrickRed}\left(\dfrac{\cos(\theta)}{\sin(\theta)}\right)} - \cos(\theta)} \\ &= \dfrac{\left(\dfrac{\cos^2(\theta)}{\sin(\theta)}\right)}{\left(\dfrac{\cos(\theta)}{\sin(\theta)} - \cos(\theta)\right)} \times \dfrac{{\color{BrickRed}\sin(\theta)}}{{\color{BrickRed}\sin(\theta)}} \\ &= \dfrac{\left(\dfrac{\cos^2(\theta)}{\sin(\theta)}\right){\color{BrickRed}\sin(\theta)}}{\left(\dfrac{\cos(\theta)}{\sin(\theta)}\right){\color{BrickRed}\sin(\theta)} - \cos(\theta){\color{BrickRed}\sin(\theta)}} \\ &= \dfrac{\cos^2(\theta)}{\cos(\theta) - \cos(\theta)\sin(\theta)} \\ &= \dfrac{\cos^{\cancel{2}}(\theta)}{\color{BrickRed}{\cancel{\cos(\theta)}}(1 - \sin(\theta))} \\ &= \dfrac{\cos(\theta)}{1 - \sin(\theta)} \\ &= \dfrac{\cos(\theta)}{(1 - \sin(\theta))} \times \dfrac{{\color{BrickRed}1 + \sin(\theta)}}{{\color{BrickRed}1 + \sin(\theta)}} \\ &= \dfrac{\cos(\theta)(1 + \sin(\theta))}{\color{BrickRed}1 - \sin^2(\theta)} \\ &= \dfrac{\cos(\theta)\Big(1 + \sin(\theta)\Big)}{\cos^2(\theta)} \\ &= \dfrac{\cancel{\cos(\theta)}\Big(1 + \sin(\theta)\Big)}{\cos^{\cancel{2}}(\theta)} \\ &= \dfrac{1 + \sin(\theta)}{\cos(\theta)} \\ &= \text{R.S.} \end{align*}
    $$

    $$
    \begin{align*} \text{R.S.} &= \dfrac{\cot(\theta) + \cos(\theta)}{\cos(\theta)\cot(\theta)} \\ &= \dfrac{{\color{BrickRed}\dfrac{\cos(\theta)}{\sin(\theta)}}+\cos(\theta)}{\cos(\theta){\color{BrickRed}\left(\dfrac{\cos(\theta)}{\sin(\theta)}\right)}} \\ &= \dfrac{\dfrac{\cos(\theta)}{\sin(\theta)} + \cos(\theta)\Big(\dfrac{{\color{BrickRed}\sin(\theta)}}{{\color{BrickRed}\sin(\theta)}}\Big)}{\dfrac{\cos^2(\theta)}{\sin(\theta)}} \\ &= \dfrac{\cos(\theta) + \cos(\theta)\sin(\theta)}{\cancel{\sin(\theta)}} \times \dfrac{\cancel{\sin(\theta)}}{\cos^2(\theta)} \\ &= \dfrac{\cos(\theta) + \cos(\theta)\sin(\theta)}{\cos^2(\theta)} \\ &= \dfrac{\color{BrickRed}\cancel{\cos(\theta)}\Big(1 + \sin(\theta)\Big)}{\cos^{\cancel{2}}(\theta)} \\ &= \dfrac{1 + \sin(\theta)}{\cos(\theta)} \end{align*}
    $$

    Therefore, $\dfrac{\cos(\theta)\cot(\theta)}{\cot(\theta) - \cos(\theta)} = \dfrac{\cot(\theta) + \cos(\theta)}{\cos(\theta)\cot(\theta)}$ for all permissible values of $\theta$.

    Now that we are aware of the techniques of multiplying by the conjugate, let's take another look at this identity. The conjugate of the denominator on the left side of the equation is $\cot(\theta)+\cos(\theta)$, which is the numerator of the right side. See what happens if we start manipulating the left side by multiplying by this conjugate:

    $$
    \begin{align*} \text{L.S.} &= \dfrac{\cos(\theta)\cot(\theta)}{\cot(\theta) - \cos(\theta)} \\ &= \dfrac{\Big(\cos(\theta)\cot(\theta)\Big)}{\Big(\cot(\theta) - \cos(\theta)\Big)} \times \dfrac{{\color{BrickRed}\Big(\cot(\theta) + \cos(\theta)\Big)}}{{\color{BrickRed}\Big(\cot(\theta) + \cos(\theta)\Big)}} \\ \end{align*}
    $$

    Notice that the numerator is left in factored form. Keeping in mind the right side, we know that we must simplify this rational form, leaving only the factor cotangent theta plus cosine theta in the numerator. We expand the denominator to produce the difference of squares:

    $$
    \begin{align*} \text{L.S.} &= \dfrac{\Big(\cos(\theta)\cot(\theta)\Big)\Big(\cot(\theta) + \cos(\theta)\Big)}{\color{BrickRed}\cot^2(\theta) - \cos^2(\theta)} \\ \end{align*}
    $$

    Then, we work with the denominator:

    $$
    \begin{align*} \text{L.S.} &= \dfrac{(\cos(\theta)\cot(\theta))(\cot(\theta) + \cos(\theta))}{{\color{BrickRed}\dfrac{\cos^2(\theta)}{\sin^2(\theta)}} - \cos^2(\theta)} \\ &= \dfrac{\Big(\cos(\theta)\cot(\theta)\Big)\Big(\cot(\theta) + \cos(\theta)\Big)}{{\color{BrickRed}\cos^2(\theta)}\left(\dfrac{1}{\sin^2(\theta)} - 1\right)} \\ &= \dfrac{\Big(\cos(\theta)\cot(\theta)\Big)\Big(\cot(\theta) + \cos(\theta)\Big)}{{\color{BrickRed}\cos^2(\theta)}\Big(\csc^2(\theta) - 1\Big)} \\ \end{align*}
    $$

    Using the fact that $1 + \cot^2(\theta) = \csc^2(\theta)$,

    $$
    \begin{align*} \text{L.S.} &= \dfrac{\Big(\cancel{\cos(\theta)}\cancel{\cot(\theta)}\Big)\Big(\cot(\theta) + \cos(\theta)\Big)}{{\color{BrickRed}\cos^{\cancel{2}}(\theta)}\cot^{\cancel{2}}(\theta)} \\ &= \dfrac{\cot(\theta) + \cos(\theta)}{\cos(\theta)\cot(\theta)} \\ &= \text{R.S.} \end{align*}
    $$

    Here is the complete simplification procedure when all steps are put together:

    $$
    \begin{align*} \text{L.S.} &= \dfrac{\cos(\theta)\cot(\theta)}{\cot(\theta) - \cos(\theta)} \\ &= \dfrac{\Big(\cos(\theta)\cot(\theta)\Big)}{\Big(\cot(\theta) - \cos(\theta)\Big)} \times \dfrac{{\color{BrickRed}\Big(\cot(\theta) + \cos(\theta)\Big)}}{{\color{BrickRed}\Big(\cot(\theta) + \cos(\theta)\Big)}} \\ &= \dfrac{\Big(\cos(\theta)\cot(\theta)\Big)\Big(\cot(\theta) + \cos(\theta)\Big)}{\color{BrickRed}\cot^2(\theta) - \cos^2(\theta)} \\ &= \dfrac{(\cos(\theta)\cot(\theta))(\cot(\theta) + \cos(\theta))}{{\color{BrickRed}\dfrac{\cos^2(\theta)}{\sin^2(\theta)}} - \cos^2(\theta)} \\ &= \dfrac{\Big(\cos(\theta)\cot(\theta)\Big)\Big(\cot(\theta) + \cos(\theta)\Big)}{{\color{BrickRed}\cos^2(\theta)}\left(\dfrac{1}{\sin^2(\theta)} - 1\right)} \\ &= \dfrac{\Big(\cos(\theta)\cot(\theta)\Big)\Big(\cot(\theta) + \cos(\theta)\Big)}{{\color{BrickRed}\cos^2(\theta)}\Big(\csc^2(\theta) - 1\Big)} \\ &= \dfrac{\Big(\cancel{\cos(\theta)}\cancel{\cot(\theta)}\Big)\Big(\cot(\theta) + \cos(\theta)\Big)}{{\color{BrickRed}\cos^{\cancel{2}}(\theta)}\cot^{\cancel{2}}(\theta)} \\ &= \dfrac{\cot(\theta) + \cos(\theta)}{\cos(\theta)\cot(\theta)} \\ &= \text{R.S.} \end{align*}
    $$

#### Example 5

Prove $\dfrac{1 + 2\sin(\theta)\cos(\theta)}{\sin^2(\theta) - \cos^2(\theta)} = \dfrac{\sec(\theta) + \csc(\theta)}{\sec(\theta) - \csc(\theta)}$.

??? success "Solution"

    Begin with the right hand side, where substitution can be made for $\sec(\theta)$ and $\csc(\theta)$ using the reciprocal identities:

    $$
    \begin{align*} \text{R.S.} &= \dfrac{\sec(\theta) + \csc(\theta)}{\sec(\theta) - \csc(\theta)} \\ &= \dfrac{\dfrac{1}{\cos(\theta)}+\dfrac{1}{\sin(\theta)}}{\dfrac{1}{\cos(\theta)} - \dfrac{1}{\sin(\theta)}} \\ \end{align*}
    $$

    The simplified form of the right side will help to decide what might be done with the expression on the left side:

    $$
    \begin{align*} \text{R.S.} &= \dfrac{\dfrac{1}{\cos(\theta)}+\dfrac{1}{\sin(\theta)}}{\dfrac{1}{\cos(\theta)} - \dfrac{1}{\sin(\theta)}} \times \dfrac{{\color{BrickRed}\sin(\theta)\cos(\theta)}}{{\color{BrickRed}\sin(\theta)\cos(\theta)}} \\ &= \dfrac{\sin(\theta) + \cos(\theta)}{\sin(\theta) - \cos(\theta)} \end{align*}
    $$

    The denominator of the left side can be factored as the difference of perfect squares. By replacing the $1$ in the numerator with $\sin^2(\theta) + \cos^2(\theta)$, a quadratic trigonometric expression is formed that can also be factored.

    $$
    \begin{align*} \text{L.S.} &= \dfrac{{\color{BrickRed}1} + 2\sin(\theta)\cos(\theta)}{\sin^2(\theta) - \cos^2(\theta)} \\ &= \dfrac{{\color{BrickRed}\sin^2(\theta) + \cos^2(\theta)} + 2\sin(\theta)\cos(\theta)}{\Big(\sin(\theta) + \cos(\theta)\Big)\Big(\sin(\theta) - \cos(\theta)\Big)} \\ &= \dfrac{{\color{BrickRed}\sin^2(\theta)} + 2\sin(\theta)\cos(\theta) + {\color{BrickRed}\cos^2(\theta)}}{\Big(\sin(\theta) + \cos(\theta)\Big)\Big(\sin(\theta) - \cos(\theta)\Big)} \\ &= \dfrac{\Big(\sin(\theta) + \cos(\theta)\Big)\Big(\sin(\theta) + \cos(\theta)\Big)}{\Big(\sin(\theta) + \cos(\theta)\Big)\Big(\sin(\theta) - \cos(\theta)\Big)} \\ \end{align*}
    $$

    On simplification,

    $$
    \begin{align*} \text{L.S.} &= \dfrac{\sin(\theta) + \cos(\theta)}{\sin(\theta) - \cos(\theta)} \\ &= \text{R.S.} \end{align*}
    $$

    Here is the complete simplification procedure when all steps are put together:

    $$
    \begin{align*} &\text{R.S.} = \dfrac{\sec(\theta) + \csc(\theta)}{\sec(\theta) - \csc(\theta)} \\ &= \dfrac{\dfrac{1}{\cos(\theta)}+\dfrac{1}{\sin(\theta)}}{\dfrac{1}{\cos(\theta)} - \dfrac{1}{\sin(\theta)}} \\ &= \dfrac{\dfrac{1}{\cos(\theta)}+\dfrac{1}{\sin(\theta)}}{\dfrac{1}{\cos(\theta)} - \dfrac{1}{\sin(\theta)}} \times \dfrac{{\color{BrickRed}\sin(\theta)\cos(\theta)}}{{\color{BrickRed}\sin(\theta)\cos(\theta)}} \\ &= \dfrac{\sin(\theta) + \cos(\theta)}{\sin(\theta) - \cos(\theta)} \end{align*}
    $$

    $$
    \begin{align*} &\text{L.S.} = \dfrac{{\color{BrickRed}1} + 2\sin(\theta)\cos(\theta)}{\sin^2(\theta) - \cos^2(\theta)} \\ &= \dfrac{{\color{BrickRed}\sin^2(\theta) + \cos^2(\theta)} + 2\sin(\theta)\cos(\theta)}{\Big(\sin(\theta) + \cos(\theta)\Big)\Big(\sin(\theta) - \cos(\theta)\Big)} \\ &= \dfrac{{\color{BrickRed}\sin^2(\theta)} + 2\sin(\theta)\cos(\theta) + {\color{BrickRed}\cos^2(\theta)}}{\Big(\sin(\theta) + \cos(\theta)\Big)\Big(\sin(\theta) - \cos(\theta)\Big)} \\ &= \dfrac{\Big(\sin(\theta) + \cos(\theta)\Big)\Big(\sin(\theta) + \cos(\theta)\Big)}{\Big(\sin(\theta) + \cos(\theta)\Big)\Big(\sin(\theta) - \cos(\theta)\Big)} \\ &= \dfrac{\sin(\theta) + \cos(\theta)}{\sin(\theta) - \cos(\theta)} \end{align*}
    $$

    Therefore,

    $$
    \dfrac{1 + 2\sin(\theta)\cos(\theta)}{\sin^2(\theta) - \cos^2(\theta)} = \dfrac{\sec(\theta) + \csc(\theta)}{\sec(\theta) - \csc(\theta)}
    $$

    This particular approach of manipulating the left side of this identity was taken to demonstrate factoring and a slightly different substitution of the Pythagorean identity.

    As an alternate approach, this identity can also be proven working with the right side only. This would require multiplying the numerator and denominator in the last step of the earlier simplification procedure by $\sin(\theta)+\cos(\theta)$, the conjugate of the denominator. Continuing from the right side of the simplification procedure:

    $$
    \begin{align*} \text{R.S.} &= \dfrac{\sin(\theta) +\cos(\theta)}{\sin(\theta) - \cos(\theta)} \\ &= \dfrac{\Big(\sin(\theta) + \cos(\theta)\Big)}{\Big(\sin(\theta) - \cos(\theta)\Big)} \times \dfrac{{\color{BrickRed}\Big(\sin(\theta) + \cos(\theta)\Big)}}{{\color{BrickRed}\Big(\sin(\theta) + \cos(\theta)\Big)}} \\ &= \dfrac{\sin^2(\theta) + 2\sin(\theta)\cos(\theta) + \cos^2(\theta)}{\sin^2(\theta) - \cos^2(\theta)} \\ &= \dfrac{{\color{BrickRed}\sin^2(\theta) + \cos^2(\theta)} + 2\sin(\theta)\cos(\theta)}{\sin^2(\theta) - \cos^2(\theta)} \\ &= \dfrac{{\color{BrickRed}1} + 2\sin(\theta)\cos(\theta)}{\sin^2(\theta) - \cos^2(\theta)} \\ &= \text{L.S.} \end{align*}
    $$

    It takes practise to become proficient at proving identities. It is somewhat a trial and error process. Always keep in mind where you are headed. Working the left side, keep an eye on the right side, or vice versa. When the proof is completed, review your steps to see if a more efficient method can be used.

## Lesson Part 5

### Summary

Demonstrating that a trigonometric equation is true for some specific value of the variable in the equation is not sufficient evidence to prove the equation is an identity.

However, a counter example, one showing that this statement isn't true for a specific value in the domain, is sufficient to confirm that an equation is **not** an identity.

To recognize a possible trigonometric identity graphically, create two functions using the expressions on each side of the equation.

If the graphs appear identical, the statement may be an identity.

These graphs show only the behaviour of the functions within a certain domain.

To prove the statement is true for all permissible values of the variable, an algebraic approach must be taken.

There are often many different approaches you can take to simplify trigonometric expressions and prove identities.

No matter what algebraic approach you take, it is important to communicate your steps fully to present a clear argument.

Work with each side of the equation independently and manipulate the expression on one or both sides to prove equivalence.

Keep in mind the following strategies:

<!-- -->

-   It is usually helpful to begin with simplifying the more complicated side to the equation first, keeping in mind the expression on the other side.
-   Make necessary substitutions using the fundamental identities such as the reciprocal, quotient, and Pythagorean identities.
-   It is sometimes beneficial to express each side of the equation in terms of the sine and cosine ratios, or, if possible, in terms of one trigonometric ratio.
-   Add and subtract rational expressions by obtaining a common denominator.
-   Factor to simplify rational trigonometric expressions.
-   Multiply the numerator and denominator of the rational trigonometric expression by the conjugate of either the numerator or denominator to create a difference of squares when simplified forms cannot be manipulated further.

## Exercises

1.  Use a counterexample to show that $\tan{(\theta)} + \sin{(\theta)}=\cot{(\theta)} + \cos{(\theta)}$ is not an identity.

2.  Consider the trigonometric equation $2\sin{(x)}\tan{(x)} -1= \tan{(x)} -2 \sin{(x)}$.

    <!-- -->

    a.  Identify the non-permissible values of $x$.
    b.  Show the equation is true for $x = \frac{\pi}{6}$ and $x = \frac{3\pi}{4}$. Is this sufficient evidence to conclude that the equation is an identity? Why or why not?
    c.  Graph $f(x)=2\sin{(x)}\tan{(x)} -1$ and $g(x)= \tan{(x)} -2 \sin{(x)}$ using graphing technology. Compare the two graphs. What can you conclude?

3.  Consider $f(x) = \dfrac{\tan{(x)} +1}{\sec{(x)}}$ and $g(x) = \sin{(x)}+\cos{(x)}$.

    <!-- -->

    a.  Identify any non-permissible values of $x$ for each function.
    b.  Using graphing technology, graph $y=f(x)$ and $y=g(x)$. Can we conclude that $\dfrac{\tan{(x)} +1}{\sec{(x)}} = \sin{(x)}+\cos{(x)}$ is an identity? Explain.
    c.  Algebraically prove $\dfrac{\tan{(x)} +1}{\sec{(x)}} = \sin{(x)}+\cos{(x)}$, for all permissible values of the variable.

4.  Consider the trigonometric function $f(x) = \dfrac{\tan{(x)} + \sin{(x)}}{1 + \cos{(x)}}$.

    <!-- -->

    a.  Identify the non-permissible values of $x$.
    b.  Graph $y=f(x)$ using graphing technology.
    c.  Use this graph to help create a possible trigonometric identity involving $f(x)$.
    d.  Prove your identity from part b) is true for all permissible values of the variable.

5.  Prove the following identities.

    <!-- -->

    a.  $\cos{(\beta)}+\tan{(\beta)}\sin{(\beta)}=\sec{(\beta)}$
    b.  $\cot{(x)} + \dfrac{\sin{(x)} }{1+\cos{(x)}}=\csc{(x)}$
    c.  $\dfrac{\tan{(y)}-1}{1-\cot{(y})}=\tan{(y)}$
    d.  $\dfrac{1}{\csc^2{(x)}-1} + 1 =\sec^2{(x)}$
    e.  $\dfrac{\cot{(\theta)}+\sin{(\theta)}}{\cos{(\theta)}}=\csc{(\theta)} + \tan{(\theta)}$

6.  Prove.

    <!-- -->

    a.  $\csc^2{(x)}-\csc{(x)}\cot{(x)}= \dfrac{1}{1+\cos{(x)}}$
    b.  $\dfrac{\sin{(\theta)}+1}{1-\sin{(\theta)}}=(\tan{(\theta)}+\sec{(\theta)})^2$
    c.  $\dfrac{\tan{(\beta)} - \sin{(\beta)}}{\sin^3{(\beta)}} = \dfrac{\sec{(\beta)}}{1+\cos{(\beta)}}$
    d.  $\dfrac{\cos^3{(\theta)}+\sin^3{(\theta)}}{\sin{(\theta)}+\cos{(\theta)}}=1-\sin{(\theta)}\cos{(\theta)}$

7.  Show that $\Big( x\sin{(\theta)} - y\cos{(\theta)} \Big)^2 + \Big( x\cos{(\theta)} + y\sin{(\theta)} \Big)^2 = x^2 + y^2$.

8.  Prove $\Big( \csc{(\theta)}\sec{(\theta)} \Big)^2 - \dfrac{\left(1-\tan^2{(\theta)}\right)^2}{\tan^2{(\theta)}} = 4$ for all permissible values of $\theta$.

9.  Show that $\log{\Big(\sec{(x)}+\tan{(x)}\Big)}+\log{\Big( \sec{(x)}-\tan{(x)} \Big)} = 0$ for all permissible values of $x$.

10. Prove that $\dfrac{\tan{(\beta)}+\sec{(\beta)}-1}{\tan{(\beta)}-\sec{(\beta)}+1}=\dfrac{\sin{(\beta)} + 1}{\cos{(\beta)}}$.

??? success "Answers"

    1.  Answers may vary; one possible counterexample is $\theta=\dfrac{\pi}{3}$, since $\tan{\left( \dfrac{\pi}{3} \right)} + \sin{\left( \dfrac{\pi}{3} \right)}=\dfrac{3\sqrt{3}}{2}$ and $\cot{\left( \dfrac{\pi}{3} \right)} + \cos{\left( \dfrac{\pi}{3} \right)}=\dfrac{2+\sqrt{3}}{6}$ (note:$\dfrac{\pi}{3}$ is a permissible value of $\theta$).

    2.  <!-- -->

        a.  $\theta \neq \dfrac{\pi}{2}+n\pi, n\in\mathbb{Z}$
        b.  Proof; see solutions.
        c.  $2\sin{(x)}\tan{(x)} -1= \tan{(x)} -2 \sin{(x)}$ is not an identity (see below diagram). ![graphs of both functions, not identical](../../../assets/cemc/advanced-functions-and-pre-calculus/172fa12d-answer-solution2c.png)

    3.  <!-- -->

        a.  $f(x): x \neq \dfrac{\pi}{2}+n\pi, n\in\mathbb{Z}$, $g(x)$: no non-permissible values.
        b.  Although the two graphs are the same for all permissible values of $x$ in the domain $-\dfrac{\pi}{2} \lt x \lt 2\pi$ (window view of each graph), the graphs do not show that $f(x)=g(x)$ for <u>all</u> permissible values of $x$ for both functions, so we cannot conclude that the statement is an identity.\
            ![graphs of both functions, not identical](../../../assets/cemc/advanced-functions-and-pre-calculus/8e1882b0-answer3bi.png) ![graphs of both functions, not identical](../../../assets/cemc/advanced-functions-and-pre-calculus/d0cf6476-answer3bii.png)
        c.  Proof.

    4.  <!-- -->

        a.  $x \neq \dfrac{\pi}{2}+n\pi, n\in\mathbb{Z}$ and $x \neq \pi+2\pi n, n\in\mathbb{Z}$
        b.  ![Graph of f(x) = (tan(x)+sin(x))/(1+cos(x)); holes at non-permissible values given in part a](../../../assets/cemc/advanced-functions-and-pre-calculus/24da7f2d-solution4b.png)
        c.  Answers may vary; a possible identity could be $\dfrac{\tan{(x)} + \sin{(x)}}{1 + \cos{(x)}}= \tan{(x)}$.
        d.  Proof; see solutions.

    5.  <!-- -->

        a.  Proof.
        b.  Proof.
        c.  Proof.
        d.  Proof.
        e.  Proof.

    6.  <!-- -->

        a.  Proof; see solutions.
        b.  Proof; see solutions.
        c.  Proof; see solutions.
        d.  Proof; see solutions.

    7.  Proof.

    8.  Proof; see solutions.

    9.  Proof; (hint: simplify the argument of each logarithm first then apply the product law for logarithms).

    10. Proof; see solutions.

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Non-permissible values: $\tan{(\theta)}$ is undefined when $\cos{(\theta)}=0$ so $\theta \neq \frac{\pi}{2}+n\pi, n\in\mathbb{Z}$.

        b.  &nbsp;

            $$
            \begin{align*} & 2\sin{\left(\dfrac{\pi}{6}\right)}\tan{\left(\dfrac{\pi}{6}\right)} -1 \\ & = 2\left(\dfrac{1}{2}\right)\left(\dfrac{1}{\sqrt{3}}\right)-1 \\ & = \dfrac{\sqrt{3}}{3}-1 \\ & = \dfrac{\sqrt{3}-3}{3}\\ \end{align*}
            $$

            $$
            \begin{align*} & \tan{\left(\dfrac{\pi}{6}\right)} -2 \sin{\left(\dfrac{\pi}{6}\right)} \\ & = \dfrac{1}{\sqrt{3}} - 2\left(\dfrac{1}{2}\right) \\ & = \dfrac{\sqrt{3}}{3}-1 \\ & = \dfrac{\sqrt{3}-3}{3}\\ \end{align*}
            $$

            So, $2\sin{\left(\dfrac{\pi}{6}\right)}\tan{\left(\dfrac{\pi}{6}\right)} -1 = \tan{\left(\dfrac{\pi}{6}\right)} -2 \sin{\left(\dfrac{\pi}{6}\right)}$

            $$
            \begin{align*} & 2\sin{\left(\dfrac{3\pi}{4}\right)}\tan{\left(\dfrac{3\pi}{4}\right)} -1 \\ & = 2\left(\dfrac{1}{\sqrt{2}}\right)\left(-1\right)-1 \\ & = -\sqrt{2}-1 \\ \end{align*}
            $$

            $$
            \begin{align*} & \tan{\left(\dfrac{3\pi}{4}\right)} -2 \sin{\left(\dfrac{3\pi}{4}\right)} \\ & = -1 - 2\left(\dfrac{1}{\sqrt{2}}\right) \\ & = -1 - \sqrt{2}\\ \end{align*}
            $$

            So, $2\sin{\left(\dfrac{3\pi}{4}\right)}\tan{\left(\dfrac{3\pi}{4}\right)} -1 = \tan{\left(\dfrac{3\pi}{4}\right)} -2 \sin{\left(\dfrac{3\pi}{4}\right)}$. Therefore, the equation is true for $x = \dfrac{\pi}{6}$ and $x = \dfrac{3\pi}{4}$.

            This is not sufficient evidence to conclude that $2\sin{(x)}\tan{(x)} -1= \tan{(x)} -2 \sin{(x)}$ is an identity since this does not prove that the statement is true for all permissible values of the variable $x$.

        c.  The graphs of the two functions are different, although they share common points such as $\left(\dfrac{\pi}{6},\dfrac{\sqrt{3}-3}{3}\right)$ and $\left(\dfrac{3\pi}{4},-1-\sqrt{2}\right)$. Therefore, $2\sin{(x)}\tan{(x)} -1= \tan{(x)} -2 \sin{(x)}$ is not an identity (see below diagram). ![Graphs of both functions, not identical](../../../assets/cemc/advanced-functions-and-pre-calculus/172fa12d-answer-solution2c.png)

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  $\tan{(x)}$ is undefined when $\cos{(x)}=0$ so $x \neq \dfrac{\pi}{2}+n\pi, n\in\mathbb{Z}$. The denominator $1+\cos{(x)}$ is zero when $\cos{(x)}=-1$, so $x \neq \pi+2\pi n, n\in\mathbb{Z}$. Therefore, $x \neq \dfrac{\pi}{2}+n\pi, n\in\mathbb{Z}$ and $x \neq \pi+2\pi n$, $n\in\mathbb{Z}$.

        b.  ![Graph of f(x) = (tan(x)+sin(x))/(1+cos(x)); holes at non-permissible values given in part a](../../../assets/cemc/advanced-functions-and-pre-calculus/24da7f2d-solution4b.png)

            Note: Holes in the graph of a function may not be obvious when graphing with technology.

        c.  Since the graph of the function appears to be equivalent to the graph of $y=\tan{(x)}$ for permissible values of $x$, a possible identity could be $\dfrac{\tan{(x)} + \sin{(x)}}{1 + \cos{(x)}}= \tan{(x)}$.

        d.  &nbsp;

            $$
            \begin{align*} L.S. &= \dfrac{\tan{(x)} +\sin{(x)}}{1+\cos{(x)}} \\ &= \dfrac{\frac{\sin{(x)}}{\cos{(x)}}+\sin{(x)}}{1+\cos{(x)}}\\ &= \left(\dfrac{\sin{(x)}+\sin{(x)}\cos{(x)}}{\cos{(x)}}\right) \times \dfrac{1}{1+\cos{(x)}}\\ &= \dfrac{\sin{(x)}\left(1+\cos{(x)}\right)}{\cos{(x)}\left(1+\cos{(x)}\right)} \\ &= \tan{(x)}\\ &= R.S. \end{align*}
            $$

    5.  There is no solution provided for this question.

    6.  Proofs may vary.

        <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} L.S. &= \csc^2{(x)} - \csc{(x)}\cot{(x)} \\ &= \dfrac{1}{\sin^2{(x)}} - \dfrac{1}{\sin{(x)}}\left(\dfrac{\cos{(x)}}{\sin{(x)}}\right) \\ &= \dfrac{1-\cos{(x)}}{\sin^2{(x)}} \\ &= \dfrac{1-\cos{(x)}}{1-\cos^2{(x)}}\\ &= \dfrac{1-\cos{(x)}}{(1-\cos{(x)})(1+\cos{(x)})}\\ &= \dfrac{1}{1+\cos{(x)}}\\ &= R.S. \end{align*}
            $$

        b.  &nbsp;

            $$
            \begin{align*} R.S. &= \Big(\tan{(\theta)} + \sec{(\theta)}\Big)^{2} \\ &= \left(\dfrac{\sin{(\theta)}}{\cos{(\theta)}} + \dfrac{1}{\cos{(\theta)}}\right)^{2} \\ &= \left(\dfrac{\sin{(\theta)}+1}{\cos{(\theta)}} \right)^{2} \\ &= \dfrac{\left(\sin{(\theta)} + 1\right)^2}{\cos^2{(\theta)}}\\ &= \dfrac{\left(\sin{(\theta)} + 1\right)^2}{1-\sin^2{(\theta)}}\\ &= \dfrac{(\sin{(x)} + 1)^{2}}{(1+\sin{(x)})(1-\sin{(x)})}\\ &= \dfrac{\sin{(x)} + 1}{1-\sin{(x)}}\\ &= L.S. \end{align*}
            $$

        c.  &nbsp;

            $$
            \begin{align*} L.S. &= \dfrac{\tan{(\beta)} - \sin{(\beta)}}{\sin^3{(\beta)}} \\ &= \left(\dfrac{\sin{(\beta)}}{\cos{(\beta)}} - \sin{(\beta)}\right) \times \dfrac{1}{\sin^3{(\beta)}} \\ &= \dfrac{\sin{(\beta)} - \sin{(\beta)}\cos{(\beta)}}{\cos{(\beta)}\sin^3{(\beta)}} \\ &= \dfrac{\sin{(\beta)}\left(1-\cos{(\beta)}\right)}{\cos{(\beta)} \sin^3{(\beta)}} \\ &= \dfrac{1-\cos{(\beta)}}{\cos{(\beta)} \sin^2{(\beta)}} \\ &= \dfrac{(1-\cos{(\beta)}) }{\cos{(\beta)}\left(1-\cos^2{(\beta)}\right)} \\ &= \dfrac{(1-\cos{(\beta)})}{\cos{(\beta)}(1-\cos{(\beta)})(1+\cos{(\beta)})} \\ &= \dfrac{1}{\cos{(\beta)}} \times \dfrac{1}{(1+\cos{(\beta)})}\\ &= \dfrac{\sec{(\beta)}}{(1+\cos{(\beta)})}\\ &= R.S. \end{align*}
            $$

        d.  Factoring the sum of cubes, $\cos^3{(\theta)}+\sin^3{(\theta)}$, using $a^3+b^3 = a^2 -ab +b^2$, where $a = \cos{(\theta)}$ and $b = \sin {(\theta)}$,

            $$
            \begin{align*} L.S. &= \dfrac{\cos^3{(\theta)}+\sin^3{(\theta)}}{\sin{(\theta)}+\cos{(\theta)}} \\ &= \dfrac{\left(\cos{(\theta)}+\sin{(\theta)}\right)\left(\cos^2{(\theta)}-\sin{(\theta)}\cos{(\theta)} + \sin^2{(\theta)}\right)}{\sin{(\theta)}+\cos{(\theta)}} \\ &= \sin^2{(\theta)}+ \cos^2{(\theta)} -\sin{(\theta)}\cos{(\theta)} \\ &= 1 - \sin{(\theta)}\cos{(\theta)}\\ &= R.S. \end{align*}
            $$

    7.  There is no solution provided for this question.

    8.  Proof may vary.

        $$
        \begin{align*} L.S. &= (\csc{(\theta)}\sec{(\theta)})^2 - \dfrac{\left(1-\tan^2{(\theta)}\right)^2}{\tan^2{(\theta)}}\\ &= \dfrac{1}{\sin^2{(\theta)}\cos^2{(\theta)}}- \dfrac{1-2\tan^2{(\theta)}+\tan^4{(\theta)}}{\tan^2{(\theta)}}\\ &= \dfrac{1}{\sin^2{(\theta)}\cos^2{(\theta)}} - \dfrac{\left(1-\frac{2\sin^2{(\theta)}}{\cos^2{(\theta)}}+\frac{\sin^4{(\theta)}}{\cos^4{(\theta)}}\right)\times \cos^4{(\theta)}}{\left(\frac{\sin^2{(\theta)}}{\cos^2{(\theta)}}\right)\times \cos^4{(\theta)}}\\ &= \dfrac{1}{\sin^2{(\theta)}\cos^2{(\theta)}} - \dfrac{\cos^4{(\theta)}-2\sin^2{(\theta)}\cos^2{(\theta)}+\sin^4{(\theta)}}{\sin^2{(\theta)}\cos^2{(\theta)}} \\ &= \dfrac{1-\cos^4{(\theta)} + 2\left(1-\cos^2{(\theta)}\right)\cos^2{(\theta)}-\left(1-\cos^2{(\theta)}\right)^2}{\sin^2{(\theta)}\cos^2{(\theta)}} \\ &= \dfrac{1-\cos^4{(\theta)} + 2\cos^2{(\theta)}-2\cos^4{(\theta)}-1+2\cos^2{(\theta)}-\cos^4{(\theta)}}{\sin^2{(\theta)}\cos^2{(\theta)}} \\ &= \dfrac{4\cos^2{(\theta)}-4\cos^4{(\theta)}}{\sin^2{(\theta)}\cos^2{(\theta)}} \\ &= \dfrac{4\cos^2{(\theta)}\left(1-\cos^2{(\theta)}\right)}{\sin^2{(\theta)}\cos^2{(\theta)}} \\ &= \dfrac{4\cos^2{(\theta)}\sin^2{(\theta)}}{\sin^2{(\theta)}\cos^2{(\theta)}} \\ &= 4\\ &= R.S. \end{align*}
        $$

    9.  There is no solution provided for this question.

    10. Proof may vary.

        $$
        \begin{align*} L.S. &= \dfrac{\tan{(\beta)}+\sec{(\beta)}-1}{\tan{(\beta)}-\sec{(\beta)}+1}\\ &= \dfrac{\dfrac{\sin{(\beta)}}{\cos{(\beta)}}+\dfrac{1}{\cos{(\beta)}}-1}{\dfrac{\sin{(\beta)}}{\cos{(\beta)}}-\dfrac{1}{\cos{(\beta)}}+1}\\ &= \dfrac{\sin{(\beta)}+ 1 - \cos{(\beta)}}{\cos{(\beta)}} \times \dfrac{\cos{(\beta)}}{\sin{(\beta)} - 1 + \cos{(\beta)}} \\ &= \dfrac{\sin{(\beta)}- \cos{(\beta)}+1}{\sin{(\beta)} + \cos{(\beta)}- 1} \\ &= \dfrac{\sin{(\beta)}- (\cos{(\beta)}-1)}{\sin{(\beta)} + (\cos{(\beta)}- 1)} \times \dfrac{\sin{(\beta)}- (\cos{(\beta)}-1)}{\sin{(\beta)}- (\cos{(\beta)}-1)} \\ &= \dfrac{\sin^2{(\beta)} - 2\sin{(\beta)} (\cos{(\beta)}-1) + (\cos{(\beta)} - 1)^2}{\sin^2{(\beta)} - (\cos{(\beta)} - 1)^2} \\ &= \dfrac{\sin^2{(\beta)} - 2\sin{(\beta)}\cos{(\beta)}+2\sin{(\beta)} + \cos^2{(\beta)} - 2\cos{(\beta)} +1}{\sin^2{(\beta)} - \cos^2{(\beta)} +2\cos{(\beta)} -1} \\ &= \dfrac{2 - 2\sin{(\beta)}\cos{(\beta)}+2\sin{(\beta)} - 2\cos{(\beta)} }{1-\cos^2{(\beta)} - \cos^2{(\beta)} +2\cos{(\beta)} -1} \\ &= \dfrac{2\sin{(\beta)} - 2\sin{(\beta)}\cos{(\beta)}+ 2 - 2\cos{(\beta)} }{ 2\cos{(\beta)}-2\cos^2{(\beta)} } \\ &= \dfrac{2\sin{(\beta)}(1 - \cos{(\beta)})+ 2(1 - \cos{(\beta)})}{ 2\cos{(\beta)}(1-\cos{(\beta)}) } \\ &= \dfrac{2(\sin{(\beta)}+1)(1 - \cos{(\beta)})}{ 2\cos{(\beta)}(1-\cos{(\beta)}) } \\ &= \dfrac{\sin{(\beta)} + 1}{\cos{(\beta)}}\\ &= R.S. \end{align*}
        $$
