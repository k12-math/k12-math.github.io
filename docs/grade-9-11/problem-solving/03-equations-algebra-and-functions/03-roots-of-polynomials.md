---
title: "Roots of polynomials"
source: "https://courseware.cemc.uwaterloo.ca/40/124/assignments/1050"
course: "Problem Solving and Mathematical Discovery"
---

# Roots of polynomials

## Roots of polynomial

Polynomials are perhaps the most fundamental types of functions. Many problems involve trying to find roots of polynomials. For quadratic polynomials, this is well known and easy to solve. For higher degrees, this is much harder. In some cases, we can't find roots directly, but might want to determine properties of the roots.

!!! info ""

    **Problem 74**

    The graphs of the equations $y = x^3-x^2 +3x-4$ and $y = ax^2 -x-4$ intersect at exactly two points. Determine all possible values of $a$.

### Thinking through the problem

Yes, this problem does seem like a graphing question.

But underneath, there are equations in algebra. And in fact, we can't really graph these at least by hand because of the unknown value of $a$.

Try moving the slider, which changes the value of $a$, to see where the graphs appear to intersect in two places.

<div class="applet" style="aspect-ratio: 580 / 512"><iframe src="https://www.geogebra.org/material/iframe/id/CU3sMSxF/width/580/height/512/border/888888/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/true/rc/false/ld/false/sdz/true/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/CU3sMSxF)

**Interaction description:** A graph of the cubic function $y=x^3-x^2+3x-4$and the parabola $y=ax^2-x-4$for $-8 \leq a \leq 8$. As you move the slider, you can see that these two equations always intersect at approximately $(0, -4)$. For example, when $a=1.2$, it appears that the only point of intersection is at approximately $(0, -4)$; when $a=3$, it appears that there are two points of intersection, at approximately $(0, -4)$ and at approximately $(2, 6)$; and when $a=-5.2$, it appears that there are three points of intersection, at approximately $(0, -4)$, approximately $(-1.5, -14)$, and approximately $(-2.5, -30)$.

### Rough Work

To find the point of intersection of the two graphs, we equate values of $y$ and solve for $x$.

$$
x^3 - x^2 + 3x - 4 = ax^2 - x - 4
$$

We want to find all values of $a$ for which there are exactly two values of $x$, which are solutions to the resulting equation.

$$
\begin{align*} x^3 - x^2 - ax^2 + 4x & = 0 \\ x^3 - (a+1)x^2 + 4x & = 0 \\ x(x^2 - (a+1)x + 4) & = 0 \end{align*}
$$

We collect like terms, and then we get one root for free since we can factor out an $x$.

Therefore, $x=0$ or $x^2-(a+1)x+4=0$. Be careful about and versus or here.

Notice that $x=0$ is not a solution to the quadratic equation, $x^2-(a+1)x+4=0$, since when $x=0$ is substituted into the left side, we obtain $4$ and not $0$.

For there to be exactly two points of intersection between the two graphs, the quadratic equation, $x^2-(a+1)x+4=0$, thus, must itself, have exactly one solution.

We've already got one solution, which isn't doubled, so the remaining quadratic, which in theory has two solutions, needs to have just one.

We set the discriminant equal to $0$ to obtain a single root. This gives

$$
\begin{align*} (a+1)^2 - 4(1)(4) & = 0 \\ (a+1)^2 & = 16 \\ a+1 & = \pm 4 \end{align*}
$$

If $a+1=4$, then $a=3$; if $a+1=-4$, then $a=-5$.

Therefore, the values of $a$ for which the graphs with equations $y = x^3 - x^2 + 3x - 4$ and $y = ax^2 - x - 4$ intersect at exactly two points are $a=3$ and $a=-5$. $\square$

We can check that when $a=3$, the points of intersection are exactly when $x=0$, and $x=2$; and when $a=-5$, the points of intersection occur when $x=0$, and $x=-2$.

!!! info ""

    **Problem 75**

    Let $r = \sqrt{\dfrac{\sqrt{53}}{2}+\dfrac{3}{2}}$. Find the value of $r^{100} - 2r^{98}-14r^{96}-11r^{94}+92$.

What on earth does this have to do with roots of polynomials?

Maybe $r$ is the root of the given polynomial? That seems as if it would be very hard to calculate either by calculator (since $r$ is between $4$ and $5$ and so $r^{100}$ is enormous), or by substituting and expanding directly. Yuk.

### Rough work

Sometimes, it can be useful to find a simple equation that has $r$ as a root.

Because $r$ contains square roots it's tempting to square $r$ twice. But this won't eliminate the square root.

Let's square, then isolate the square root, and then square again.

First, we square $r$

$$
r^2=\dfrac{\sqrt{53}}{2}+\dfrac{3}{2}
$$

Then multiply through by $2$ to clear fractions, and subtract $3$ from both sides

$$
2r^2 - 3 =\sqrt{53}
$$

Then we can square both sides again and this gets rid of the second square root.

$$
4r^4 - 12r^2 + 9=53
$$

Once we've done this, we isolate for the $r^4$ terms on the left, everything else on the right, divide through by the common factor $4$ and obtain

$$
r^4= 3r^2 + 11
$$

From this, we can start building the required expression. We multiply both sides by $r^{96}$ to give

$$
r^{100} = 3r^{98} + 11r^{96}
$$

We're starting to get some of the right pieces in.

Let's move some terms around to continue to build the kind of expression we want. We rearrange to obtai

$$
r^{100} - 2r^{98} - 14r^{96} = r^{98} - 3r^{96}
$$

On the left side, we have the pieces we want. On the right side, we substitute $3r^{96}+11r^{94}$ for $r^{98}$. Here we reused our expression for $r^4$, this time multiplying through by $r^{94}$.

$$
r^{100} - 2r^{98} - 14r^{96} = (3r^{96} + 11r^{94}) - 3r^{96}
$$

We cancel and rearrange again to obtain

$$
r^{100} - 2r^{98} - 14r^{96} - 11r^{94}=0
$$

But I need a $92$ in there. How am I going to get $92$ in there?

Well, add $92$ to both sides.

$$
r^{100} - 2r^{98} - 14r^{96} - 11r^{94} + 92 = 92
$$

Thus, the value of the given expression is $92$. $\square$

Here we've taken the given number and turned it into an equation rather than starting with an equation and turning it into a root or a number. This is a good technique to remember.

!!! info ""

    **Problem 76**

    Determine all real and complex values of $x$ for which $x^4 - 4x^3 + 2x^2 - 4x + 1 = 0$.

### Possible strategies

When confronted with a new polynomial with of degree $\gt$ $2$ that we want to solve, our options can be limited. Usually we use some combination of trial and error (to find even one root), the Factor Theorem (to remove linear factors and reduce the degree once a root is found), and the Rational Roots Theorem (which allows us to come up with a short list of all of the possible integer and/or rational roots.). If the Rational Roots Theorem or Factor Theorem are less familiar, I encourage you to look these up.

### Rough work

It turns out that the only possible rational or integer roots of this polynomial are $1$ and $-1$, neither of which is a root.

#### Strategy

What follows is a technique that works well on polynomials with even degree that have symmetric coefficients; that is, when the coefficients are the same when read from left to right as from right to left.

In this case, the polynomial has degree $4$ (which is even), and the coefficients read from either direction are $1,-4,2,-4,1$.

Before we solve, let's consider $T = x + \dfrac{1}{x}$. What on earth is the connection here?

Note that $T^2 = \left(x + \dfrac{1}{x}\right)^2$ $= x^2 + 2x\cdot \dfrac{1}{x} + \dfrac{1}{x^2}$ $= x^2 + \dfrac{1}{x^2} + 2$. I don't know about you, but I still fail to see how this might be useful.

#### Back to the problem

Let's go back to the original equation.

$$
x^4 - 4x^3 + 2x^2 - 4x + 1 = 0
$$

Since $x=0$ is not a solution, then we can divide by $x^2$ to obtain

$$
x^2 - 4x + 2 - \dfrac{4}{x} + \dfrac{1}{x^2} = 0
$$

Suggestively grouping terms gives

$$
\left(x^2 + \dfrac{1}{x^2}\right) - 4\left(x + \dfrac{1}{x}\right) + 2 = 0
$$

Substituting our random substitution of $T$ above, we get

$$
(T^2 - 2) - 4T + 2 = 0
$$

Or simplifying and factoring

$$
T(T-4) =0
$$

Therefore, $T=0$ or $T = 4$. In other words, $x+\dfrac{1}{x}=0$ or $x + \dfrac{1}{x} = 4$

Rearranging the two equations in $x$ gives $x^2 = - 1$ or $x^2 - 4x + 1 = 0$.

Solving, we obtain $x = \pm i$ (remember $i^2=-1$) or $x = 2 \pm \sqrt{3}$. $\square$

(We were definitely unlikely to get these by trial and error.)

This technique works well when the coefficients of $x$ are symmetric and $x$ is a polynomial of even degree. We haven't talked much about symmetry, but remember that Polya was a big fan of this.

!!! info ""

    **Problem 77**

    If $x^3+2x^2+7x-19=0$ has roots $p$, $q$, and $r$, determine the values of $p^2+q^2+r^2$, $p^3+q^3+r^3$, and $p^5+q^5+r^5$.

### Important connection

Before solving this problem, let's investigate the connection between the coefficients of a polynomial equation and sums and products of its roots.

**Consider the equation $x^2 + bx + c = 0$.**

If this equation has roots $r_1$ and $r_2$, then

$$
\begin{align*} x^2+bx+c & =(x-r_1)(x-r_2) && \text{(by the Factor Theorem)}\\ & = x^2 - r_1x-r_2x+r_1r_2 && \text{(expanding)} \\ & = x^2 - (r_1+r_2)x + r_1r_2 && \text{(collecting like terms)} \end{align*}
$$

Comparing coefficients, we obtain $b = -(r_1+r_2)$ and $c = r_1r_2$. We say that $b$ is the negative of the sum of the roots, and $c$ is the product of the roots of the original equation.

**Consider the equation $ax^3 + bx^2 + cx + d = 0$**(a cubic equation with a non-zero leading coefficient that is not necessarily equal to one).

If this equation has roots $r_1$, $r_2$, and $r_3$, then

$$
ax^3 + bx^2 + cx + d = a(x-r_1)(x-r_2)(x-r_3)
$$

Why is there this coefficient of $a$ on the right hand side? The coefficient of $a$ is there to match the coefficient of $x^3$ on the left side, which is $a$.

We then expand the product of the first two factors on the right side, simplify a little bit, and then expand again, divide through the whole equation by $a$ (being very careful with the algebra), and obtain

$$
\begin{align*} ax^3 + bx^2 + cx + d &= a(x^2 - (r_1+r_2)x+r_1r_2)(x-r_3) \\ x^3 + \dfrac{b}{a}x^2 + \dfrac{c}{a}x + \dfrac{d}{a} &= x^3 - (r_1+r_2)x^2 - r_3 x^2 + r_1r_2x + r_3(r_1+r_2)x - r_1r_2r_3 \\ &= x^3 - (r_1+r_2+r_3)x^2 + (r_1r_2 + r_1r_3 + r_2r_3) x - r_1r_2r_3 \end{align*}
$$

Comparing coefficients, $\dfrac{b}{a} = -(r_1+r_2+r_3)$(the negative of the sum of the roots), $\dfrac{c}{a} = r_1r_2 + r_1 r_3 + r_2 r_3$ (the sum of the products of the roots taken two at a time), and $\dfrac{d}{a} = -r_1r_2r_3$ (the negative of the product of the roots).

This gives us enough information to be able to solve our problem.

### Rough work

Since $p,q,r$ are the roots of $x^3+2x^2+7x-19=0$, then $p+q+r=-2$, $pq+pr+qr=7$, and $pqr=19$. (Here we are exploiting the connection between these sums and products and the coefficients of the polynomial.)

How do you get $p^2+q^2+r^2$? Squaring $p+q+r$ seems like a good start, but not a good ending. This is a kind of a work backwards idea here.

$$
\begin{align*} (p+q+r)^2 & = p^2+q^2+r^2 + 2pq+2pr+2qr \\ (-2)^2 & = p^2+q^2+r^2 + 2(7) & \text{substituting}\\ p^2+q^2+r^2 &= {-10} \end{align*}
$$

Wait, the sum of the squares is negative. Is this a problem?

No, it means that at least one of the roots is complex.

How many complex roots will there be? It turns out there will be exactly two. Why? There has to be at least one real root (every cubic polynomial with real coefficients has at least one real root) and complex roots of real polynomials occur in pairs.

So in fact, irrelevant to the problem, but interesting, there is one real root and two complex roots.

Now, how do we get $p^3+q^3+r^3$? I suppose we could try cubing $p+q+r$, but let's use a different technique.

Since $p$ is a root, then $p^3 + 2p^2 + 7p-19=0$. (If we substitute a root in, it satisfies the equation.) So $p^3 = -2p^2 - 7p + 19$.

Similarly, $q^3 = -2q^2 - 7q + 19$ and $r^3 = -2r^2 - 7r + 19$ (since $q$ and $r$ are both roots).

Adding these three equations, we obtain

$$
\begin{align*} p^3+q^3+r^3 & {\; = -2(p^2+q^2+r^2) - 7(p+q+r)+57} \\ & {\; = -2(-10) - 7(-2) + 57} \\ & {\; = 91} \end{align*}
$$

Lastly, to find $p^5+q^5+r^5$, we combine this idea with the inductive approach we used in Problem 75.

Since $p^3 = -2p^2 - 7p + 19$, then, multiplying through by $p^2$ gives, $p^5 = -2p^4 - 7p^3 + 19p^2$.

Repeating this for $q$ and $r$ and adding the three equations, we obtain an expression for $p^5+q^5+r^5$ in terms of the sums of the fourth powers, third powers, and squares of the roots:

$$
p^5+q^5+r^5 = -2(p^4+q^4+r^4) - 7(p^3+q^3+r^3) + 19(p^2+q^2+r^2)
$$

We know that $p^3+q^3+r^3 = 91$ and $p^2+q^2+r^2 = -10$, but we don't yet know $p^4+q^4+r^4$. Well, use the same idea.

I'll leave this to you, after which you can verify that $p^5+q^5+r^5 = -527$. $\square$

To emphasize, we have used the think inductively strategy here.

This ends our section on roots of polynomials.
