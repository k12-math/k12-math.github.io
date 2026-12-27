---
title: "Factoring"
source: "https://courseware.cemc.uwaterloo.ca/40/124/assignments/1049"
course: "Problem Solving and Mathematical Discovery"
---

# Factoring

## Written solutions — Problem 71

!!! info ""

    **Problem 71**

    If $x$ and $y$ are real numbers, determine the minimum possible value of the following expression.

    $$
    (x+3)^2+2(y-2)^2+4(x-7)^2+(y+4)^2
    $$

### Solution 1

We expand the given expression to obtain

$$
(x^2+6x+9) + 2(y^2 - 4y + 4) + 4(x^2 - 14x + 49) + (y^2 + 8y + 16)
$$

We expand further to obtain

$$
x^2+6x+9 + 2y^2 - 8y + 8 + 4x^2 - 56x + 196 + y^2 + 8y + 16
$$

We simplify to obtain

$$
5x^2 - 50x + 3y^2 + 229
$$

We remove a common factor of $5$ from the first two terms

$$
5(x^2 - 10x) + 3y^2 + 229
$$

and then complete the square to obtain

$$
5(x^2 - 10x + 5^2 - 5^2) + 3y^2 + 229
$$

This gives

$$
5(x-5)^2 - 125 + 3y^2 + 229
$$

or

$$
5(x-5)^2 + 3y^2 + 104
$$

Since $(x-5)^2 \geq 0$ for all real numbers $x$ and $3y^2 \geq 0$ for all real numbers $y$, then the minimum value of $5(x-5)^2 + 3y^2 + 104$ (and hence of the original expression) is $5(0)+3(0)+104$ or $104$.

We note that this value is actually achieved when $x = 5$ (which gives $(x-5)^2 = 0$) and $y=0$ (which gives $3y^2 = 0$). $\square$

### Solution 2

We expand the given expression to obtain

$$
(x^2+6x+9) + 2(y^2 - 4y + 4) + 4(x^2 - 14x + 49) + (y^2 + 8y + 16)
$$

We expand further to obtain

$$
x^2+6x+9 + 2y^2 - 8y + 8 + 4x^2 - 56x + 196 + y^2 + 8y + 16
$$

The terms involving $x$ are

$$
x^2+6x+9+ 4x^2 - 56x + 196 = 5x^2 - 50x + 205 = 5x^2-50x+125+80 = 5(x-5)^2 + 80
$$

The terms involving $y$ are

$$
2y^2 - 8y + 8 + y^2 + 8y + 16 = 3y^2 + 24
$$

Since $(x-5)^2 \geq 0$ for all real numbers $x$, then the minimum value of $5(x-5)^2 + 80$ is $80$.

Since $y^2 \geq 0$ for all real numbers $y$, then the minimum value of $3y^2+24$ is $24$.

Since the minimum value of $(x-3)^2 + 4(x-7)^2$ is 80 and the minimum value of $2(y-2)^2 + (y+4)^2$ is $24$, then the minimum value of $(x-3)^2+2(y-2)^2 + 4(x-7)^2 + (y+4)^2$ is $80 + 24 = 104$. $\square$

## Written solution — Problem 73

!!! info ""

    **Problem 73**

    Alex chose positive integers $a,b,c,d,e,f$ and completely multiplied out the polynomial product

    $$
    (1-x)^a (1+x)^b (1-x+x^2)^c (1+x^2)^d (1+x+x^2)^e (1+x+x^2+x^3+x^4)^f
    $$

    After she simplified her result, she discarded any term involving $x$ to any power larger than $6$ and was astonished to see that what was left was $1-2x$. If $a\gt d+e+f$ and $b\gt c+d$ and $e\gt c$, what value of $a$ did she choose?

??? success "Solution"

    Define $f(x) = (1-x)^a (1+x)^b (1-x+x^2)^c (1+x^2)^d (1+x+x^2)^e (1+x+x^2+x^3+x^4)^f$.

    We note several algebraic identities, each of which can be checked by expanding and simplifying:

    $$
    \begin{align*} 1-x^5 & = & (1-x)(1+x+x^2+x^3+x^4)\\ 1-x^3 & = & (1-x)(1+x+x^2) \\ 1-x^4 & = & (1-x^2)(1+x^2) = (1-x)(1+x)(1+x^2) \\ 1+x^3 & = & (1+x)(1-x+x^2) \\ 1-x^6 & = & (1-x^3)(1+x^3) = (1-x)(1+x)(1-x+x^2)(1+x+x^2) \end{align*}
    $$

    This allows us to regroup the terms successively in the given expansion to create the simpler left sides in the equation above:

    $$
    \begin{align*} &&\hspace{-1cm}(1-x)^a (1+x)^b (1-x+x^2)^c (1+x^2)^d (1+x+x^2)^e (1+x+x^2+x^3+x^4)^f\\ & = & (1-x)^{a-e-f} (1+x)^b (1-x+x^2)^c (1+x^2)^d (1+x+x^2)^e (1-x)^e (1+x+x^2+x^3+x^4)^f (1-x)^f\\ & = & (1-x)^{a-e-f} (1+x)^b (1-x+x^2)^c (1+x^2)^d (1-x^3)^e (1-x^5)^f\\ & = & (1-x)^{a-e-f} (1+x)^{b-c} (1-x+x^2)^c (1+x)^c (1+x^2)^d (1-x^3)^e (1-x^5)^f\\ & = & (1-x)^{a-e-f} (1+x)^{b-c} (1+x^3)^c (1+x^2)^d (1-x^3)^e (1-x^5)^f\\ & = & (1-x)^{a-e-f} (1+x)^{b-c} (1+x^3)^c (1-x^3)^c (1+x^2)^d (1-x^3)^{e-c} (1-x^5)^f\\ & = & (1-x)^{a-e-f} (1+x)^{b-c} (1-x^6)^c (1+x^2)^d (1-x^3)^{e-c} (1-x^5)^f\\ & = & (1-x)^{a-e-f-d} (1+x)^{b-c-d} (1-x^6)^c (1+x^2)^d (1-x)^d (1+x)^d (1-x^3)^{e-c} (1-x^5)^f\\ & = & (1-x)^{a-e-f-d} (1+x)^{b-c-d} (1-x^6)^c (1-x^4)^d (1-x^3)^{e-c} (1-x^5)^f\\ & = & (1-x)^{a-d-e-f} (1+x)^{b-c-d} (1-x^3)^{e-c} (1-x^4)^{d} (1-x^5)^f (1-x^6)^c \end{align*}
    $$

    Since $a\gt d+e+f$ and $e\gt c$ and $b\gt c+d$, then the exponents $a-d-e-f$ and $b-c-d$ and $e-c$ are positive integers.

    Define $A=a-d-e-f$, $B=b-c-d$, $C=e-c$, $D=d$, $E=f$, and $F=c$.

    We want the expansion of

    $$
    f(x)=(1-x)^{A} (1+x)^{B} (1-x^3)^{C} (1-x^4)^{D} (1-x^5)^E (1-x^6)^F
    $$

    to have only terms $1-2x$ when all terms involving $x^7$ or larger are removed.

    We use the facts that

    $$
    (1+y)^n = 1+ny + \dfrac{n(n-1)}{2}y^2 + \cdots \qquad\phantom{*}(*)
    $$

    and

    $$
    (1-y)^n = 1-ny + \dfrac{n(n-1)}{2}y^2 + \cdots \qquad(**)
    $$

    which can be derived by multiplying out directly or by using the Binomial Theorem.

    Since each factor contains a constant term of $1$, then $f(x)$ will have a constant term of $1$, regardless of the values of $A$, $B$, $C$, $D$, $E$, $F$.

    Consider the first two factors. Only these factors can affect the coefficients of $x$ and $x^2$ in the final product. Any terms involving $x$ and $x^2$ in the final product will come from these factors multiplied by the constant $1$ from each of the other factors.

    We consider the product of the first two factors ignoring any terms of degree three or higher:

    $$
    \begin{align*} (1-x)^A (1+x)^B &=& (1-Ax+\dfrac{A(A-1)}{2}x^2 - \cdots)(1+Bx+\dfrac{B(B-1)}{2}x^2+\cdots)\\ & = & 1-Ax + \dfrac{A(A-1)}{2}x^2 +Bx - ABx^2 +\dfrac{B(B-1)}{2}x^2 + \cdots \\ & = & 1 - (A-B)x + \left[\dfrac{A(A-1)}{2} + \dfrac{B(B-1)}{2} - AB\right]x^2 + \cdots \end{align*}
    $$

    These will be the terms involving $1$, $x$, and $x^2$ in the final expansion of $f(x)$.

    Since $f(x)$ has a term $-2x$ and no $x^2$ term, then $A-B=2$ and $\dfrac{A(A-1)}{2} + \dfrac{B(B-1)}{2} - AB = 0$.

    The second equation becomes $A^2 - A + B^2 - B - 2AB = 0$ or $(A-B)^2 = A+B$.

    Since $A-B=2$, then $A+B=4$, whence $2A = (A+B)+(A-B)=6$, so $A=3$ and $B=1$.

    Thus, the first two factors are $(1-x)^3(1+x)$.

    Note that $(1-x)^3(1+x)=(1-3x+3x^2-x^3)(1+x)=1-2x+2x^3-x^4$.

    Therefore, $f(x)= (1-2x+2x^3-x^4)(1-x^3)^{C} (1-x^4)^{D} (1-x^5)^E (1-x^6)^F$.

    The final result contains no $x^3$ term. Since the first factor contains a term “$+2x^3$” which will appear in the final product by multiplying by all of the constant terms in subsequent factors, then this “$+2x^3$” must be balanced by a “$-2x^3$”. The only other factor possibly containing an $x^3$ is $(1-x^3)^C$. To balance the “$+2x^3$” term, the expansion of $(1-x^3)^C$ must include a term “$-2x^3$” which will be multiplied by the constant terms in the other factors to provide a “$-2x^3$” in the final expansion, balancing the “$+2x^3$”.

    For $(1-x^3)^C$ to include $-2x^3$, we must have $C=2$, from $(*)$.

    Therefore,

    $$
    \begin{align*} f(x) & = & (1-2x+2x^3-x^4)(1-x^3)^{2} (1-x^4)^{D} (1-x^5)^E (1-x^6)^F\\ &=& (1-2x+2x^3-x^4)(1-2x^3+x^6) (1-x^4)^{D} (1-x^5)^E (1-x^6)^F\\ &=& (1-2x+3x^4-3x^6+\cdots) (1-x^4)^{D} (1-x^5)^E (1-x^6)^F \end{align*}
    $$

    When we simplify at this stage, we can ignore any terms with exponent greater than $6$, since we do not care about these terms and they do not affect terms with smaller exponents when we multiply out.

    To balance the “$+3x^4$”, the factor $(1-x^4)^D$ needs to include “$-3x^4$” and so $D=3$.

    Therefore,

    $$
    \begin{align*} f(x) & = & (1-2x+3x^4-3x^6+\cdots) (1-x^4)^{3} (1-x^5)^E (1-x^6)^F\\ & = & (1-2x+3x^4-3x^6+\cdots)(1-3x^4+\cdots)(1-x^5)^E(1-x^6)^F\\ &=& (1-2x+6x^5-3x^6+\cdots) (1-x^5)^E (1-x^6)^F \end{align*}
    $$

    To balance the “$+6x^5$”, the factor $(1-x^5)^E$ needs to include “$-6x^5$” and so $E=6$.

    Therefore,

    $$
    \begin{align*} f(x) & = & (1-2x+6x^5-3x^6+\cdots) (1-x^5)^6 (1-x^6)^F\\ & = &(1-2x+6x^5-3x^6+\cdots) (1-6x^5+\cdots) (1-x^6)^F\\ &=& (1-2x+9x^6+\cdots) (1-x^6)^F \end{align*}
    $$

    To balance the “$+9x^6$”, the factor $(1-x^6)^F$ needs to include “$-9x^6$” and so $F=9$.

    We now know that $A=3$, $B=1$, $C=2$, $D=3$, $E=6$, and $F=9$.

    Since $D=d$, $E=f$, and $F=c$, then $c=9$, $f=6$, and $d=3$.

    Since $C=e-c$, $C=2$ and $c=9$, then $e=11$.

    Since $A=a-d-e-f$, $d=3$, $e=11$, $f=6$, and $A=3$, then $a = 3+3+11+6$, or $a=23$. $\square$

Factoring is an important skill that enters into many problems.

Having fluency in factoring more basic expressions is important. This requires practice.

Knowing some factoring tricks can be helpful too. We'll see a bit of this.

Understanding when you might want to factor can also be crucial.

Here are three problems that will help us think a bit more about factoring.

!!! info ""

    **Problem 71**

    If $x$ and $y$ are real numbers, determine the minimum possible value of the following expression.

    $$
    (x+3)^2+2(y-2)^2+4(x-7)^2+(y+4)^2
    $$

## Thinking through the problem

Graphing worked in Problem 70. Why won't it work so well for this problem?

The expression has two independent variables, so to graph it properly would require three dimensions: $x$ and $y$ as independants and $z$ as dependant. Thus, probably not a good idea.

We could try trial and error to at least get a few values, but that also would be challenging because there are two independent variables.

Let's try expanding and collecting like terms to see what happens.

## Rough work

First we expand the given expressions

$$
(x^2+6x+9) + 2(y^2 - 4y + 4) + 4(x^2 - 14x + 49) + (y^2 + 8y + 16)
$$

Then we expand further by distributing the contstants through the brackets

$$
x^2+6x+9 + 2y^2 - 8y + 8 + 4x^2 - 56x + 196 + y^2 + 8y + 16
$$

This allows us to simplify and obtain

$$
5x^2 - 50x + 3y^2 + 229
$$

This looks much more simple, and perhaps more promising.

There is only one term involving $y$, namely $3y^2$, and so finding a minimum in the "$y$-direction" (whatever that means) is not that hard.

The $x$ and $x^2$ terms together need some work. Let's remove a common factor of $5$ from the first two terms to get

$$
5(x^2 - 10x) + 3y^2 + 229
$$

Completing the square gives

$$
5(x^2 - 10x + 5^2 - 5^2) + 3y^2 + 229
$$

Which leads to

$$
5(x-5)^2 - 125 + 3y^2 + 229
$$

or

$$
5(x-5)^2 + 3y^2 + 104
$$

!!! info ""

    **Important fact:** $a^2 \geq 0$ for all real numbers $a$.

We'll use this property over and over again.

For all real numbers $x$ and $y$, we have $(x-5)^2 \geq 0$ and $3y^2 \geq 0$.

Thus, the minimum value of $5(x-5)^2 + 3y^2 + 104$ (and hence the minimum value of the original expression) is\
$5(0)+3(0)+104$ or $104$. $\square$

Back in our lesson on eliminating possibilities, we talked about finding maxima and minima and determined that we have to eliminate the relevant other possiblities, but also to establish that we have acheived the max or min.

We note that the value of $104$ is actually acheived when $x=5$, which gives $(x-5)^2=0$, and $y=0$, which gives $3y^2=0$. We could substitute back into the original expression to check our arithmetic as well.

## Written solutions

See the side navigation for more formal written solutions to Problem 71.

!!! info ""

    **Problem 72**

    If $\dfrac{(x-2018)(y-2019)}{(x-2018)^2 + (y-2019)^2}=-\dfrac{1}{2}$, what is the value of $x+y$?

Hand-in-hand with factoring can be finding and making an appropriate substitution.

First note: it seems somewhat surprising that we might be able to come up with a single answer for $x+y$. But, if the problem says so...?

Expanding doesn't really seem like a good idea here. Let's try a substitution to see if we can get any clarity.

Why would we try substitution? Well, there are a couple of pieces that recur in the algebra of the problem.

??? success "Solution"

    Let $a=x-2018$ and let $b=y-2019$.

    The given equation becomes

    $$
    \dfrac{ab}{a^2+b^2} = -\dfrac{1}{2}
    $$

    This seems easier to analyze. The terms $a^2$, $b^2$, and $ab$, hopefully make you think about $(a+b)^2$. If they don't, by the end of the lesson, they probably will.

    Let's clear fractions assuming that $a \neq 0$ and $b \neq 0$. The given equation is equivalent to

    $$
    2ab = -a^2-b^2
    $$

    which we simplify and factor to obtain

    $$
    \begin{align*} a^2+2ab+b^2 & = 0\\ (a+b)^2 & = 0 \\ a+b & = 0 \end{align*}
    $$

    Back substituting and noticing that $a+b$ and $x+y$ are likely to be connected, since $a=x-2018$ and $b=y-2019$,

    $$
    \begin{align*}x-2018+y-2019 & =0\\ x+y & =4037 \quad \square \end{align*}
    $$

    Here, we were able to obtain a value for $x+y$. There are very few other expressions for which we could determine one exact value. But here, the problem was structured so that we could find this particular value.

    !!! info ""

        **Problem 73**

        Alex chose positive integers $a,b,c,d,e,f$ and completely multiplied out the polynomial product

        $$
        (1-x)^a (1+x)^b (1-x+x^2)^c (1+x^2)^d (1+x+x^2)^e (1+x+x^2+x^3+x^4)^f
        $$

        After she simplified her result, she discarded any term involving $x$ to any power larger than $6$ and was astonished to see that what was left was $1-2x$. If $a\gt d+e+f$ and $b\gt c+d$ and $e\gt c$, what value of $a$ did she choose?

    Here's a much harder problem that involves unfactoring. Notice that I haven't said expanding because we don't want to just expand willy-nilly, but want to think about some standard, or almost standard, factorizations.

## Important factorizations to know and remember

Before we get into the solution, let's look at some important factorizations to know and remember. Take a couple of minutes to read, and digest these. Perhaps, you can see some patterns here.

$$
\begin{align*} 1-x^2 & = (1-x)(1+x) \\ 1-x^3 & = (1-x)(1+x+x^2) \\ 1+x^3 & = (1+x)(1-x+x^2) \\ 1-x^4 & = (1-x^2)(1+x^2) = (1-x)(1+x)(1+x^2)\\ 1-x^5 & = (1-x)(1+x+x^2+x^3+x^4) \\ 1-x^6 & = (1-x^3)(1+x^3) = (1-x)(1+x)(1-x+x^2)(1+x+x^2) \end{align*}
$$

In all but the third identity, you'll notice that $x=1$ is a root of the left side, which means that $1-x$ (well, $x-1$) is a factor of the right side. This comes from something called the Factor Theorem.

In the third identity, $x=-1$ is a root of the left side, and so $1+x$ is the factor of the right side.

We should also note that the first, fourth, and sixth of these identities involve factoring a difference of squares first.

Back to Problem 73. The key idea in this problem uses factorizations, and restrictions on $a,b,c,d,e,f$ to unfactor some of the expressions.

For the time being, let's ignore the inequalities that we're given, follow our nose, and see how things unfold.

## Narrated solution

### Step 1: Simplifying

Well, sort of simplifying. Hang onto your hats.

Let's define $f(x)$ to be equal to the big long expression given in the problem. That is

$$
f(x) = (1-x)^a (1+x)^b (1-x+x^2)^c (1+x^2)^d (1+x+x^2)^e (1+x+x^2+x^3+x^4)^f
$$

(the big long expression given in the problem).

The factorizations that we just saw allows to regroup the terms successively in the given expansion to create the simpler right sides in the equations above.

The first thing we do is to move some factors of $1-x$ around to match with things that we can unfactor.

So we start with the $(1-x)^a$ and remove from that factors of $(1-x)^e$and $(1-x)^f$. We pair these up with the two factors with exponents $e$ and $f$ respectively.

$$
{(1-x)^{a-e-f}} (1+x)^b (1-x+x^2)^c (1+x^2)^d {(1+x+x^2)^e}\, {(1-x)^e}\; {(1+x+x^2+x^3+x^4)^f}\,{(1-x)^f}
$$

By doing this, we can unfactor to obtain $(1-x^3)^e$ and $(1-x^5)^f$. This already is a little bit simpler

$$
(1-x)^{a-e-f} (1+x)^b (1-x+x^2)^c (1+x^2)^d {(1-x^3)^e (1-x^5)^f}
$$

Next we'll move some factors of $1+x$ around. We'll take a factor of $(1+x)^c$ and remove it from $(1+x)^b$, pairing it with $(1-x+x^2)^c$.

$$
(1-x)^{a-e-f} {(1+x)^{b-c}}\; {(1-x+x^2)^c}\, {(1+x)^c} (1+x^2)^d (1-x^3)^e (1-x^5)^f
$$

Unfactoring there gives us a $(1+x^3)^c$.

$$
(1-x)^{a-e-f} (1+x)^{b-c} {(1+x^3)^c} (1+x^2)^d (1-x^3)^e (1-x^5)^f
$$

Next we will move factors of $1-x^3$ around taking out a $(1-x^3)^c$ from $(1-x^3)^e$and pairing it with the $(1+x^3)^c$.

$$
(1-x)^{a-e-f} (1+x)^{b-c} {(1+x^3)^c}\, {(1-x^3)^c} (1+x^2)^d {(1-x^3)^{e-c}} (1-x^5)^f
$$

We unfactor to obtain $(1-x^6)^c$

$$
(1-x)^{a-e-f} (1+x)^{b-c} {(1-x^6)^c} (1+x^2)^d (1-x^3)^{e-c} (1-x^5)^f
$$

And then finally we'll move some factors of $1-x$ and $1+x$, each to the exponent $d$, around (removed from the original $(1-x)^a$ and $(1+x)^b$, respectively) to be able to match with the $(1+x^2)^d$ to obtain a $(1-x^4)^d$.

$$
\begin{align*} &{(1-x)^{a-e-f-d}}\,{(1+x)^{b-c-d}} (1-x^6)^c {(1+x^2)^d}\, {(1-x)^d}\,{(1+x)^d} (1-x^3)^{e-c} (1-x^5)^f\\ &= (1-x)^{a-e-f-d} (1+x)^{b-c-d} (1-x^6)^c {(1-x^4)^d} (1-x^3)^{e-c} (1-x^5)^f \end{align*}
$$

After some rearranging terms and exponents, we obtain

$$
(1-x)^{a-d-e-f} (1+x)^{b-c-d} (1-x^3)^{e-c} (1-x^4)^{d} (1-x^5)^f (1-x^6)^c
$$

This would be a good time to pause and look carefully at what we've done here. I'm not so worried whether you can follow the exact process from step to step, although this is a good thing to try to work through. Do you understand the gist of what's gone on? See where we started. See where we ended. Try to understand a little bit of what happened.

Since $a\gt d+e+f$, $e\gt c$, and $b\gt c+d$, then the exponents $a-d-e-f$, $b-c-d$, and $e-c$ are positive integers. This is where the mysterious inequalities in the problem statement come from. You can think about this in a chemistry like way. We have enough atoms to make the molecules that we want.

Now we'll do a substitution.

Well define $A=a-d-e-f$, $B=b-c-d$, $C=e-c$, $D=d$, $E=f$, and $F=c$.

This gives $f(x)=(1-x)^{A} (1+x)^{B} (1-x^3)^{C} (1-x^4)^{D} (1-x^5)^E (1-x^6)^F$.

### Step 2: How factors contribute

We want the expansion of

$$
f(x)=(1-x)^{A} (1+x)^{B} (1-x^3)^{C} (1-x^4)^{D} (1-x^5)^E (1-x^6)^F
$$

to have only terms $1-2x$ when all terms involving $x^7$ or larger are removed.

!!! info ""

    We use the facts that

    $$
    (1+y)^n = 1+ny + \dfrac{n(n-1)}{2}y^2 + \cdots \qquad (\star)
    $$

    and

    $$
    (1-y)^n = 1-ny + \dfrac{n(n-1)}{2}y^2 + \cdots \qquad(\star \star)
    $$

    which can be derived by multiplying out directly or by using the Binomial Theorem.

Since each factor in the product, equal to $f(x)$, above contains a constant term of $1$, then $f(x)$ will have a constant term of $1$, regardless of the values of $A$, $B$, $C$, $D$, $E$, $F$.

Consider the first two factors. Only these factors can affect the coefficients of $x$ and $x^2$ in the final product. Think back to the problems involving digits in patterns. This is kind of similar to that.

Any terms involving $x$ and $x^2$ in the final product will come from these factors multiplied by the constant $1$ coming out of each of the other factors.

### Step 3: Solving for $A$ and $B$

We consider the product of the first two factors, using the expansions $(\star)$ and $(\star\star)$ or the binomial theorem, ignoring any terms of degree three or higher:

$$
\begin{align*} (1-x)^A (1+x)^B &= \left(1-Ax+\dfrac{A(A-1)}{2}x^2 - \cdots\right)\left(1+Bx+\dfrac{B(B-1)}{2}x^2+\cdots\right)\\ & = 1-Ax + \dfrac{A(A-1)}{2}x^2 +Bx - ABx^2 +\dfrac{B(B-1)}{2}x^2 + \cdots \\ & = 1 - (A-B)x + \left[\dfrac{A(A-1)}{2} + \dfrac{B(B-1)}{2} - AB\right]x^2 + \cdots \end{align*}
$$

These will be the terms involving $1$, $x$, and $x^2$ in the final expansion of $f(x)$. To get this, we used the binomial theorem, or the expansion $(\star)$ and $(\star\star)$; we expanded term by term; discarded terms with degrees higher than $2$; and collected like terms.

Since $f(x)$ has a term $-2x$ and no $x^2$ term, then $A-B=2$ and the coefficient of $x^2$,$\frac{A(A-1)}{2} + \frac{B(B-1)}{2}-AB$, equals $0$. This is a system of equations. We start with the second equation, multiply by $2$, and expand, move things around and factor to obtain

$$
\begin{align*} \dfrac{A(A-1)}{2} + \dfrac{B(B-1)}{2} - AB & = 0 \\ A^2 - A + B^2 - B - 2AB & = 0 \\ (A-B)^2 & = A+B \\ 4 & = A+B & \text{since }A-B=2 \end{align*}
$$

We combine $A+B=4$ with $A-B=2$ to obtain $2A=(A+B)+(A-B)=6$, which gives $A=3$ and $B=1$.

Thus, the first two factors are $(1-x)^3$ and $1+x$. Notice that

$\begin{aligned} (1-x)^3(1+x)& =(1-3x+3x^2-x^3)(1+x)\\ & =1-2x+2x^3-x^4 \end{aligned}$

The $1-2x$ is what we wanted. There's no $x^2$ term, and then we have some $x^3$ and $x^4$ terms.

Therefore, $f(x)= (1-2x+2x^3-x^4)(1-x^3)^{C} (1-x^4)^{D} (1-x^5)^E (1-x^6)^F$.

### Step 4: Solving for $C$

Are you still with me? I'm not too worried if you're not following all of the details, but try to follow the big plan.

The final result of $f(x)$ contains no $x^3$ term.

Since the first factor contains a term $+2x^3$, which will appear in the final product by multiplying by all of the constant terms in the subsequent factors, then this $+2x^3$ must be balanced by a $-2x^3$.

The only other factor possibly containing an $x^3$ is $(1-x^3)^C$. To balance the $+2x^3$ term the expansion of 1$(1-x^3)^C$ must include a term $-2x^3$ which will be multiplied by the constant terms in the other factors, all of which are $1$, to provide a $-2x^3$ in the final expansion (balancing the $+2x^3$).

For $(1-x^3)^C$ to include $-2x^3$, we must have $C=2$, from $(\star \star)$. Therefore, $C=2$.

We substitute $C=2$ into the expansion for f of x, multiply the known bits together, and leave the powers of $1-x^4$, $1-x^5$, and $1-x^6$, on the end to get

$$
\begin{align*} f(x) & = (1-2x+2x^3-x^4)(1-x^3)^{2} (1-x^4)^{D} (1-x^5)^E (1-x^6)^F\\ &= (1-2x+2x^3-x^4)(1-2x^3+x^6) (1-x^4)^{D} (1-x^5)^E (1-x^6)^F\\ &= (1-2x+3x^4-3x^6+\cdots) (1-x^4)^{D} (1-x^5)^E (1-x^6)^F \end{align*}
$$

When we're simplifying the product of the known bits, at this stage, we can ignore any terms with exponent greater than $6$, since we do not care about these terms (we're not given any information about them) and they do not affect terms with smaller exponents when we multiply out.

### Step 5: Solving for $D$, $E$, and $F$

In similar ways, we now calculate the values of $D$, $E$, and $F$.

To balance the $+3x^4$, the factor $(1-x^4)^D$ needs to include $-3x^4$ and so $D=3$.

Therefore,

$$
\begin{align*} f(x) & = (1-2x+3x^4-3x^6+\cdots) (1-x^4)^{3} (1-x^5)^E (1-x^6)^F\\ & = (1-2x+3x^4-3x^6+\cdots)(1-3x^4+\cdots)(1-x^5)^E(1-x^6)^F\\ &= (1-2x+6x^5-3x^6+\cdots) (1-x^5)^E (1-x^6)^F \end{align*}
$$

To balance the $+6x^5$, the factor $(1-x^5)^E$ needs to include $-6x^5$ and so $E=6$.

Therefore,

$$
\begin{align*} f(x) & = (1-2x+6x^5-3x^6+\cdots) (1-x^5)^6 (1-x^6)^F\\ & = (1-2x+6x^5-3x^6+\cdots) (1-6x^5+\cdots) (1-x^6)^F\\ &= (1-2x+9x^6+\cdots) (1-x^6)^F \end{align*}
$$

To balance the $+9x^6$, the factor $(1-x^6)^F$ needs to include $-9x^6$ and so $F=9$.

### Step 6: Completing the solution

We now know that $A=3$, $B=1$, $C=2$, $D=3$, $E=6$, and $F=9$.

We want to unravel back to the original exponents. We will use the substitutions we made earlier: $A=a-d-e-f$, $B=b-c-d$, $C=e-c$, $D=d$, $E=f$, and $F=c$.

Since $D=d$, $E=f$, and $F=c$, then $c=9$, $f=6$, and $d=3$.

Since $C=e-c$, $C=2$, and $c=9$, then $e=11$.

Since $A=a-d-e-f$, $d=3$, $e=11$, $f=6$, and $A=3$, then $a = 3+3+11+6$, or $a=23$. $\square$

This is a very hard problem, both technically, and in terms of thinking.

## Written solution

See the side navigation for a formal written solution to Problem 73.

## Take-aways

What do I want you to take away from this problem?

<!-- -->

1.  It involves special factorizations (lots of work with expanding and factoring).
2.  It involves lots of accounting in the analysis of terms under $x^7$.
3.  It involves lots of removing higher order terms. (The basic idea of ignoring what we don't need and using what we need. How comfortable were you in this last step?)
4.  The ideas of walking along the factorization is also a really important idea.

This ends our lesson on factoring.
