---
title: "Integration by Substitution"
source: "https://courseware.cemc.uwaterloo.ca/11/26/assignments/88"
course: "Calculus and Vectors"
---

# Integration by Substitution

## Lesson Part 1

We can now integrate sums and differences of certain families of functions, but we'd like to expand the collection of integrands that we can deal with. In particular, we want to start talking about products and compositions of our known functions.

### In This Module

<!-- -->

-   We will learn one of the two main methods of integration: the method of substitution.

The second method is called integration by parts, and it will be covered in the next module.

As we have seen, every differentiation rule gives rise to a corresponding integration rule. The method of substitution arises from the chain rule for differentiation.

It is often the case that a simple change of variables can change an unfamiliar integral into an integral found in our table of formulas.

Roughly speaking, the method of substitution is used when the integrand involves a composition of functions and a change of variables can be used to simplify the integrand.

Let's motivate this with an example.

### Examples

#### Example 1

Determine $\displaystyle \int 2x \sqrt{x^{2}+1} ~dx$.

??? success "Solution"

    So notice this involves many familiar functions-- the function $2x$, the function $x^2 + 1$, and the square root function. We have a composition of functions, $\sqrt{x^2 + 1}$, and we have a product with this $2x$ factor.

    This integrand cannot be found in the table of known antiderivatives, so we need a new method to evaluate this integral.

    We will proceed with a change of variables to simplify this integral.

    With a change of variables $u=x^{2}+1$, we can rewrite $\sqrt{x^{2}+1}$ as $\sqrt{u}$. Now this function looks familiar and appears in our table.

    This function can be integrated with respect to $u$ using the power rule.

    Recall from our table that

    $$
    \begin{align*} \displaystyle \int \sqrt{u} ~du &= \int u^{\frac{1}{2}}~du \\ &= \dfrac{u^{\frac{3}{2}}}{\left(\frac{3}{2}\right)} + c \\ &= \dfrac{2}{3} u^{\frac{3}{2}} +c \end{align*}
    $$

    Let's ignore the factor of $2x$ for a moment and let's see what happens when we differentiate $g\Big(u(x)\Big) = \dfrac{2}{3} \Big(u(x)\Big)^{\frac{3}{2}} = \dfrac{2}{3} (x^{2}+1)^{\frac{3}{2}}$ with respect to $x$, using the chain rule.

    $$
    \dfrac{d}{dx}\Bigr(g\bigr(u(x)\bigr)\Bigr) = \dfrac{d}{du} \Big(g(u)\Big) \left( \dfrac{du}{dx}\right) \quad \text{by the chain rule}
    $$

    Let's substitute our expressions for $g(u)$ and $u(x)$

    $$
    \dfrac{d}{dx}\Bigr(g\bigr(u(x)\bigr)\Bigr) =\dfrac{d}{du} \left(\dfrac{2}{3} u^{\frac{3}{2}} \right) \dfrac{d}{dx}\Big(x^{2}+1\Big)
    $$

    Then we differentiate,

    $$
    \begin{align*} \dfrac{d}{du} \left(\dfrac{2}{3} u^{\frac{3}{2}} \right) \dfrac{d}{dx}\Big(x^{2}+1\Big) &=\left(\dfrac{2}{3}\right)\left(\dfrac{3}{2}u^{\frac{1}{2}}\right) (2x) \\ &=\left(\sqrt{u}\right) (2x) \end{align*}
    $$

    Now this function looks a little strange, since we have $u$'s and $x$'s, but remember that $u$ is a function of $x$. So let's plug back in $u = x^2 + 1$.

    $$
    \begin{align*} \left(\sqrt{u}\right) (2x) &= \left(\sqrt{x^{2}+1}\right)(2x) \\ &=2x\sqrt{x^{2}+1} \end{align*}
    $$

    This was our original integrand.

    Since $\dfrac{d}{dx}\left( \dfrac{2}{3} (x^{2}+1)^{\frac{3}{2}} +c\right) = 2x \sqrt{x^{2}+1}$, we have verified the following indefinite integral

    $$
    \displaystyle \int 2x \sqrt{x^{2}+1} ~dx = \dfrac{2}{3} (x^{2}+1)^{\frac{3}{2}} +c
    $$

    Now we ignored this factor of $2x$ when we were working through this problem because it seemed a little bit like a nuisance, but in fact, it's necessary to make this problem doable for us.

##### Remark

So let's take a quick second to summarize what we've done to solve $\displaystyle \int 2x \sqrt{x^{2}+1} ~dx$.

If you worked through the last problem of the previous module, you would have seen a naive approach to this type of substitution.

The solution works here for the same reason as our method for integrating $\displaystyle \int \sqrt{x+1}~dx$ at the end of the previous module.

We can think of $\displaystyle \int \sqrt{x+1}~dx$ as $\displaystyle \int (1)\left( \sqrt{x+1}\right)~dx$ where $1$ is the derivative of $u = x+1$ with respect to $x$.

Similarly, we have $\displaystyle \int 2x \sqrt{x^{2}+1} ~dx$ where $2x$ is the derivative of $u= x^{2}+1$ with respect to $x$.

This suggests a general method for dealing with any integral of the form

$$
\int \left(\dfrac{du}{dx}\right)\Big( f(u)\Big) ~dx
$$

for any function $f(u)$ that appears in our table of known integrals.

## Lesson Part 2

### The Method of Substitution

We will introduce the method of substitution using the following example. The formal rule will follow.

#### Example 2

Determine $\displaystyle \int \dfrac{3x^{2}}{\sqrt{x^{3}-2} }~dx$.

??? success "Solution"

    So this integrand isn't pretty. It involves a radical, and now the radical is in the denominator as well. And we have a polynomial in the numerator and in the denominator beneath the radical.

    First, note that we have not yet seen an antiderivative of the function $f(x) =\dfrac{3x^{2}}{\sqrt{x^{3}-2} }$.

    Second, observe that we cannot simplify this integrand in any meaningful way.

    We will proceed with the method used in example 1.

    If we let $u= x^{3}-2$, then we have $\dfrac{du}{dx} = 3 x^{2}$, and we will rewrite our integral as follows:

    $$
    \int \dfrac{3x^{2}}{\sqrt{x^{3}-2} }~dx = \int \dfrac{1}{\sqrt{x^{3}-2} }\left(3x^{2}\right)~dx
    $$

    Instead of a quotient, we're going to write it as a product. The first term is $\dfrac{1}{\sqrt{x^{3}-2}}$, and the second term is $3x^{2}$. Again, we seem to have a similar structure as we had before. We have a composition of functions followed by the derivative of the inner function, the function under the square root.

    Let's not go with a guess-and-test approach this time. Let's try and figure out a systematic approach to solve this integral.

    We will abuse the notation for a moment and rewrite the equation $\dfrac{du}{dx} = 3 x^{2}$ as $du = 3x^{2}~dx$, treating the term $\dfrac{du}{dx}$ as a fraction of differentials.

    Notice that the term $3x^{2}~dx$ “appears” in our integral.

    Recall, $u = x^{3}-2$ and $du = 3x^{2} dx$.

    Now, what we notice is that this term, $3x^2~dx$, appears in some sense in our integral.

    Next, we will attempt to rewrite the entire integral in terms of the new variable, $u$.

    In other words, we are substituting the new variable $u$ for our old variable of integration, $x$.

    Without formally justifying our steps, let's proceed.

    We can split up our integral into two terms,

    $$
    \displaystyle\int \dfrac{3x^{2}}{\sqrt{x^{3}-2} }~dx = \displaystyle\int \underbrace{\left(\dfrac{1}{\sqrt{x^{3}-2}}\right)}_{1/\sqrt{u}} \underbrace{\left(3x^{2}~dx\right)}_{du}
    $$

    One term is $\dfrac{1}{\sqrt{u}}$, and the second term is $3x^2 dx$, in other words, $du$. Now we replace all occurrences of $x$ with $u$'s in the most natural way,

    $$
    \begin{align*} \displaystyle\int \left(\dfrac{1}{\sqrt{x^{3}-2}}\right) \left(3x^{2}~dx\right) &= \displaystyle \int \dfrac{1}{\sqrt{u}}~ du \\ &= \displaystyle \int u^{-\frac{1}{2}} ~du \end{align*}
    $$

    Now we have a new integral in terms of $u$. Let's see what happens when we integrate.

    $$
    \begin{align*} \displaystyle \int u^{-\frac{1}{2}} ~du &= \displaystyle \dfrac{u^{-\frac{1}{2} + 1}}{\frac{-1}{2}+1} + c \\ &= 2 u^{\frac{1}{2}}+c \quad \text{using the known indefinite integral} \end{align*}
    $$

    Now again, we have a function of $u$, but we were integrating originally with respect to $x$, so our final step must be to plug in $u$ as a function of $x$, $u = x^{3} -2$.

    $$
    2 u^{\frac{1}{2}}+c = 2 \sqrt{x^{3} -2} + c
    $$

    Now, we didn't justify this. We just proceeded in some natural way. Now we need to check, using the chain rule, that our approach led us to the correct indefinite integral.

    $$
    \begin{align*} \dfrac{d}{dx} \Bigr(2 \sqrt{x^{3} -2} + c \Bigr) &= 2 \left( \dfrac{1}{2}\right) (x^{3} -2)^{-\frac{1}{2}} (3x^{2}) + 0 \\ &= \dfrac{3x^{2}}{\sqrt{x^{3}-2}} \end{align*}
    $$

    and therefore our answer is correct.

#### Summary

If an integral is of the form $\displaystyle \int f(g(x))g'(x)~dx$ for some functions $f$ and $g$, then by substituting $u=g(x)$, we can rewrite the integral as $\displaystyle \int f(u) ~du$, effectively eliminating the composition of functions. More formally,

##### Substitution Rule

If $u = g(x)$, then

$$
\displaystyle \int f\Big(g(x)\Big) g'(x) ~dx = \int f(u) ~du
$$

Integrating $f$ with respect to $u$ will, of course, produce a function in terms of $u$. Don't forget to plug in $u=g(x)$ at the end to get back to a function of $x$.

A formal proof that this rule is correct is not difficult, and it only requires the chain rule and the definition of an antiderivative. You will be asked to do this in the exercises.

For now, we'll deal with examples in this more informal sense of splitting up the integral and figuring out how to rewrite it in terms of u with this little differential trick. Of course, once we've finished our substitution, we can always check if our method was correct by differentiating.

### Check Your Understanding A

#### Question—Version 1

The integral $\displaystyle\int x^2\left(4 x^3+2\right)^4 d x$ can be rewritten as $\displaystyle\int f(u) d u$ by making the substitution $u=4 x^3+2$.

What is the function $f(u)$ ?

#### Answer—Version 1

$f(u)=\dfrac{1}{12} u^4$

#### Feedback—Version 1

If we let $u=4 x^3+2$ then $\dfrac{d u}{d x}=12 x^2$ or $\dfrac{1}{12} d u=x^2 d x$.

By the substitution rule

$$
\int x^2\left(4 x^3+2\right)^4 d x=\int u^4\left(\dfrac{1}{12} d u\right)=\int \dfrac{1}{12} u^4 d u
$$

and therefore $f(u)=\dfrac{1}{12} u^4$

#### Question—Version 2

The integral $\displaystyle\int x^2 \sqrt{2 x^3+5} d x$ can be rewritten as $\displaystyle\int f(u) d u$ by making the substitution $u=2 x^3+5$.

What is the function $f(u)$ ?

#### Answer—Version 2

$f(u)=\dfrac{1}{6} \sqrt{u}$

#### Feedback—Version 2

If we let $u=2 x^3+5$ then $\dfrac{d u}{d x}=6 x^2$ or $\dfrac{1}{6} d u=x^2 d x$.

By the substitution rule

$$
\int x^2 \sqrt{2 x^3+5} d x=\int \sqrt{u}\left(\dfrac{1}{6} d u\right)=\int \dfrac{1}{6} \sqrt{u} d u
$$

and therefore $f(u)=\dfrac{1}{6} \sqrt{u}$.

#### Question—Version 3

The integral $\displaystyle\int \dfrac{x^2}{\sqrt{5 x^3+2}} d x$ can be rewritten as $\displaystyle\int f(u) d u$ by making the substitution $u=5 x^3+2$.

What is the function $f(u)$ ?

#### Answer—Version 3

$f(u)=\dfrac{1}{15 \sqrt{u}}$

#### Feedback—Version 3

If we let $u=5 x^3+2$ then $\dfrac{d u}{d x}=15 x^2$ or $\dfrac{1}{15} d u=x^2 d x$.

By the substitution rule

$$
\int \dfrac{x^2}{\sqrt{5 x^3+2}} d x=\int \dfrac{1}{\sqrt{u}}\left(\dfrac{1}{15} d u\right)=\int \dfrac{1}{15 \sqrt{u}} d u
$$

and therefore $f(u)=\dfrac{1}{15 \sqrt{u}}$

## Lesson Part 3

### Examples

#### Example 3—Part A

Rewrite the following integrals using the substitution rule and then integrate.

<!-- -->

a.  $\displaystyle \int e^{7x}~dx \hspace{5mm}$
b.  $\displaystyle \int \dfrac{3x}{\cos^{2}(5x^{2}+2)}~dx$

##### Solution—Part A

The important part of substitution is figuring out how to define our new variable $u$.

Here it is clear that we're looking at the exponential family for our indefinite integral. We don't have $e^x$, but we have $e^{7x}$. This suggests substituting our new variable $u$ and letting $u = 7x$. Then we're looking at a function of the form $e^u$, which is indeed in our table of known integrals.

Next thing we do is we differentiate $u$ with respect to $x$. Here $\dfrac{du}{dx} = 7$. Abusing notation again, we rewrite this in terms of differentials as $du = 7dx$.

Now again, we want to use these two pieces of information to change from the variable $x$ to the variable $u$ using our systematic approach.

Substituting our variable $u$ for the variable $x$ gives the following:

$$
\displaystyle \int \underbrace{e^{7x}}_{e^u} \ \underbrace{dx}_{du/7} =\displaystyle \int \left(e^{u} \right) \left( \dfrac{1}{7}~du\right)
$$

Now we have a new integral. We can use our general integration rules with respect to $u$ to integrate this.

First thing, using the constant multiple rule, we pull out the factor of $\dfrac{1}{7}$.

$$
\displaystyle \int \left(e^{u} \right) \left( \dfrac{1}{7}~du\right)= \dfrac{1}{7} \displaystyle \int e^{u}~du
$$

Using our table of known integrals, we know that the $\displaystyle \int e^u du = e^u + c$.

$$
\begin{align*} \dfrac{1}{7} \displaystyle \int e^{u}~du &=\dfrac{1}{7}\Bigr[e^{u} + c\Bigr] \\ &= \dfrac{1}{7} e^{u} + \dfrac{1}{7}c \\ &= \dfrac{1}{7}e^{u} + C &\text{letting}~C=\dfrac{1}{7}c\\ &= \dfrac{1}{7}e^{7x} + C &\text{as}~u=7x \end{align*}
$$

Finally, the last step to get this function in terms of $x$, not $u$, we plug-in $u = 7x$ to get our final answer. Of course, you could probably do this integral by guess-and-test as well, but it's good to have a systematic approach that will always work.

#### Example 3—Part B

Rewrite the following integrals using the substitution rule and then integrate.

<!-- -->

b.  $\displaystyle \int \dfrac{3x}{\cos^{2}(5x^{2}+2)}~dx$

##### Solution—Part B

First, we'll do a bit of simplification. We know that 1 over the cosine is equal to the secant, so we'll rewrite this integral as

$$
\displaystyle \int \dfrac{3x}{\cos^{2}(5x^{2}+2)}~ dx = \int 3x\sec^{2}(5x^{2}+2)~ dx
$$

We know that we have a formula for $\displaystyle \int \sec^{2}(u)~du$.

Also, we see that the derivative of what's inside, in particular $\dfrac{d(5x^2 + 2)}{du} = 10x$. We also have that $x$ factor floating around in our integrand as well.

This suggests letting $u = 5x^{2}+2$.

Then we have $\dfrac{du}{dx} = 10x$, or rearranging, $x~dx=\dfrac{1}{10}du$.

Substituting our new variable $u$, we have

$$
\begin{align*} \displaystyle 3\int x\sec^{2}(5x^{2}+2)~ dx &= \displaystyle 3\int\underbrace{\sec^{2}(5x^{2}+2)}_{\sec^2(u)} \ \underbrace{x~dx}_{\frac{1}{10}~du} \\ &= 3 \displaystyle \int\sec^{2}(u) \dfrac{1}{10}~du \end{align*}
$$

Now again we have a new integral, this time in terms of $u$, so we can integrate as usual.

First, using the constant multiple rule, we bring the factor of $\dfrac{1}{10}$ out.

$$
\begin{align*} \displaystyle 3\int\sec^{2}(u) \dfrac{1}{10}~du &= \dfrac{3}{10} \displaystyle \int\sec^{2}(u)~du \end{align*}
$$

Using our table of known integrals, we see that the $\displaystyle \int \sec^2(u) du = \tan(u)$.

$$
\dfrac{3}{10} \displaystyle \int\sec^{2}(u)~du = \dfrac{3}{10} \tan(u) + c
$$

Finally, plugging in our function of $x$, we get a final answer.

$$
\dfrac{3}{10} \tan(u) + c = \dfrac{3}{10} \tan(5x^{2}+2) + c
$$

Note that, here, we skipped the step of setting $C = \dfrac{3}{10}c$ and just went straight to the final constant, $c$.

So now is the time to get some practice for indefinite integration using substitution.

## Lesson Part 4

### Substitution for Definite Integrals

How do we apply the method of substitution to evaluate definite integrals?

For example, how do we evaluate the integral

$$
\displaystyle \int_{0}^{1} 2x \sqrt{x^{2}+1} ~dx
$$

Here we have two choices. We have already seen how to evaluate indefinite integrals using substitution, so we can use this method to find an antiderivative of the integrand $2x \sqrt{x^{2}+1}$ and then apply the fundamental theorem as usual.

Alternatively, we can transform the entire integral, including the limits of integration, using a change of variables and evaluate a new definite integral of the form $\displaystyle \int_{\color{NavyBlue}c}^{\color{NavyBlue}d} f(u) ~du$.

### Examples

Let's try this example.

#### Example 4

Evaluate $\displaystyle \int_{0}^{1} 2x \sqrt{x^{2}+1} ~dx$ using the method of substitution.

??? success "Solution"

    First, let's just use the method from indefinite integrals. We've already found the indefinite integral of this function. So we can select any antiderivative we like and use the fundamental theorem.

    **Method 1**

    Recall that $\displaystyle \int 2x \sqrt{x^{2}+1} ~dx =\dfrac{2}{3} (x^{2}+1)^{\frac{3}{2}} +c$, so we can apply the fundamental theorem using the simplest antiderivative $\dfrac{2}{3} (x^{2}+1)^{\frac{3}{2}}$.

    $$
    \displaystyle \int_{0}^{1} 2x \sqrt{x^{2}+1} ~dx = \left[ \dfrac{2}{3} (x^{2}+1)^{\frac{3}{2}} \right]_{0}^{1}
    $$

    Here our integral is the antiderivative evaluated at 1 minus the antiderivative evaluated at 0. Plugging in our two limits and simplifying the binomials inside our rational powers we evaluate.

    $$
    \begin{align*} \left[ \dfrac{2}{3} (x^{2}+1)^{\frac{3}{2}} \right]_{0}^{1} &= \dfrac{2}{3}\Bigr((1)^{2} + 1\Bigr)^{\frac{3}{2}} - \dfrac{2}{3}\Bigr((0)^{2} + 1\Bigr)^{\frac{3}{2}} \\ &= \dfrac{2}{3}(2)^{\frac{3}{2}} - \dfrac{2}{3}(1)^{\frac{3}{2}} \\ &= \dfrac{2}{3} \Bigr( \sqrt{8} - 1\Bigr) \\ &= \dfrac{4}{3} \sqrt{2} - \dfrac{2}{3} \end{align*}
    $$

    Now let's try this using the second equivalent method.

    **Method 2**

    Recall that we have $u=x^{2} + 1$ and $du=2x~dx$.

    Let's perform a change of variables as before, but now we also include a change in the limits of integration.

    We know that the integrand is the $\sqrt{u}$ from earlier work. But what are our new limits of integration? We have $x$ going from $x = 0$ to $x = 1$.

    $$
    \int_{0}^{1} 2x \sqrt{x^{2}+1} ~dx ~~=~~ \int_{\color{BrickRed}c}^{\color{NavyBlue}d} \sqrt{u}~du
    $$

    $$
    x=0 \text{ to } x=1 \hspace{20mm} u=c \text{ to } u=d
    $$

    Now we need to figure out the limits for $u$, which hear we've called $c$ and $d$.

    Observe that when $x=0$, $u = (0)^{2} + 1 = 1$ and when $x=1$, $u=(1)^{2} +1 = 2$. Therefore, we get

    $$
    \begin{align*} \displaystyle \int_{0}^{1} 2x \sqrt{x^{2}+1} ~dx &=\displaystyle \int_{1}^{2} \sqrt{u}~du \\ &= \left[ \dfrac{2}{3} u^{\frac{3}{2}}\right]_{1}^{2} \\ &= \dfrac{2}{3}(2)^{\frac{3}{2}} - \dfrac{2}{3}(1)^{\frac{3}{2}} \\ &= \dfrac{4}{3} \sqrt{2} - \dfrac{2}{3} \end{align*}
    $$

    Now this matches our computation from the first method.

##### Remark

While both methods are correct, we will often choose method 2 simply because it is quicker.

The first method requires us to go from the variable $x$ to the variable $u$, and from $u$ back again to $x$.

The second method requires us to compute a second set of limits of integration, but we can evaluate the integral without passing back to $x$.

Here's the formal substitution rule for definite integrals for our reference.

Substitution Rule for Definite Integrals

If $u=g(x)$, then

$$
\int_{a}^{b} f\Big(g(x)\Big) g'(x) ~dx = \int_{g(a)}^{g(b)} f(u) ~du
$$

Let's try another example.

#### Example 5

Evaluate the definite integral $\displaystyle \int_{\frac{\pi}{6}}^{\frac{\pi}{2}} \cos(x) \sin(x) ~dx$.

??? success "Solution"

    It may not be immediately clear how to use substitution here.

    Remember that, roughly speaking, we are looking for a function $f(u)$ along with the derivative $\dfrac{du}{dx}$, together in the integrand.

    Now, we do have a derivative relationship sitting in the integrand because $\dfrac{d(\sin(x))}{dx} = \cos(x)$, and $\dfrac{d(\cos(x))}{x} = - \sin(x)$.

    If we let $u = \sin(x)$, then we have $\dfrac{du}{dx} = \cos(x)$ or $du = \cos(x)~dx$.

    Here the function $f(u)$ is actually just the function $f(u) = u$.\
    So $f(\cos(x)) = \cos(x)$. So this really is a composition hiding in a sense.

    You could also pick $u= \cos(x)$ and then $du = -\sin(x)~dx$.

    Using method 2 we have $u = \sin(x)$. When $x=\dfrac{\pi}{6}$, $u = \sin\left(\dfrac{\pi}{6}\right) = \dfrac{1}{2}$ and when $x=\dfrac{\pi}{2}$, $u = \sin\left(\dfrac{\pi}{2}\right) = 1$.

    Now we're ready to substitute our variable $u$ and write our integral entirely in terms of $u$.

    Therefore, we have

    $$
    \begin{align*} \displaystyle \int_{\frac{\pi}{6}}^{\frac{\pi}{2}} \cos(x) \sin(x) ~dx &= \displaystyle \int_{\frac{\pi}{6}}^{\frac{\pi}{2}} \underbrace{\sin(x)}_{u} \underbrace{\cos(x) ~dx}_{du} \\ &= \displaystyle \int_{\frac{1}{2}}^{1} u ~du \end{align*}
    $$

    Now this is easy to integrate, we can use the power rule and the fundamental theorem to solve.

    $$
    \begin{align*} \displaystyle \displaystyle \int_{\frac{1}{2}}^{1} u ~du &= \left[ \dfrac{u^{2}}{2} \right]_{\frac{1}{2}}^{1} \\ &= \dfrac{1}{2}\left((1)^{2} - \left(\dfrac{1}{2}\right)^{2}\right) \\ &= \dfrac{3}{8} \end{align*}
    $$

    Notice that here it's not so easy to check our work and verify that our answer is correct. It's not like with indefinite integrals where we could simply verify our final answer by differentiating. So it's always a good idea to be careful when you're computing new limits of integration and carrying out the substitution.

    In fact, it would be a good idea to pause here and try this exact same question again, but this time using method one, and see if you get the same answer. Since method one and method two are both used to evaluate the exact same integral, the answer produced by each method better be the same.

### Check Your Understanding B

#### Question—Version 1

The integral $\displaystyle\int_0^3 x^2 \cos \left(2 x^3+5\right) d x$ can be rewritten as $\displaystyle\int_c^d f(u) d u$ by making the substitution $u=2 x^3+5$.

What are $f(u), c$ and $d$?

#### Answer—Version 1

$$
\begin{align*} f(u)&=\dfrac{1}{6} \cos (u) \\ c&=5 \\ d&=59 \end{align*}
$$

#### Feedback—Version 1

If we let $u=2 x^3+5$ then $\dfrac{d u}{d x}=6 x^2$ or $\dfrac{1}{6} d u=x^2 d x$.

The limits of integration in terms of $u$ are

$$
\begin{align*} x&=0 \Rightarrow u=2(0)^3+5=5 \\ x&=3 \Rightarrow u=2(3)^3+5=59 \end{align*}
$$

and therefore, by the substitution rule,

$$
\int_0^3 x^2 \cos \left(2 x^3+5\right) d x=\int_5^{59} \cos (u)\left(\dfrac{1}{6} d u\right)=\int_5^{59} \dfrac{1}{6} \cos (u) d u
$$

We conclude that

$$
\begin{align*} f(u)&=\dfrac{1}{6} \cos (u) \\ c&=5 \\ d&=59 \end{align*}
$$

#### Question—Version 2

The integral $\displaystyle\int_2^3 \dfrac{x}{\sqrt{4 x^2+4}} d x$ can be rewritten as $\displaystyle\int_c^d f(u) d u$ by making the substitution $u=4 x^2+4$

What are $f(u), c$ and $d$?

#### Answer—Version 2

$$
\begin{align*} f(u)&=\dfrac{1}{8 \sqrt{u}} \\ c&=20 \\ d&=40 \end{align*}
$$

#### Feedback—Version 2

If we let $u=4 x^2+4$ then $\dfrac{d u}{d x}=8 x$ or $\dfrac{1}{8} d u=x d x$.

The limits of integration in terms of $u$ are

$$
\begin{aligned} x&=2 \Rightarrow u=4(2)^2+4=20 \\ x&=3 \Rightarrow u=4(3)^2+4=40 \end{aligned}
$$

and therefore, by the substitution rule,

$$
\int_2^3 \dfrac{x}{\sqrt{4 x^2+4}} d x=\int_{20}^{40} \dfrac{1}{\sqrt{u}}\left(\dfrac{1}{8} d u\right)=\int_{20}^{40} \dfrac{1}{8 \sqrt{u}} d u
$$

We conclude that

$$
\begin{align*} f(u)&=\dfrac{1}{8 \sqrt{u}} \\ c&=20 \\ d&=40 \end{align*}
$$

#### Question—Version 3

The integral $\displaystyle\int_0^2 x^2\left(4 x^3+2\right)^5 d x$ can be rewritten as $\displaystyle\int_c^d f(u) d u$ by making the substitution $u=4 x^3+2$.

What are $f(u), c$ and $d$ ?

#### Answer—Version 3

$$
\begin{align*} f(u)&=\dfrac{1}{12} u^5 \\ c&=2 \\ d&=34 . \end{align*}
$$

#### Feedback—Version 3

If we let $u=4 x^3+2$ then $\dfrac{d u}{d x}=12 x^2$ or $\dfrac{1}{12} d u=x^2 d x$.

The limits of integration in terms of $u$ are

$$
\begin{align*} x&=0 \Rightarrow u=4(0)^3+2=2 \\ x&=2 \Rightarrow u=4(2)^3+2=34 \end{align*}
$$

and therefore, by the substitution rule,

$$
\int_0^2 x^2\left(4 x^3+2\right)^5 d x=\int_2^{34} u^5\left(\dfrac{1}{12} d u\right)=\int_2^{34} \dfrac{1}{12} u^5 d u
$$

We conclude that

$$
\begin{align*} f(u)&=\dfrac{1}{12} u^5 \\ c&=2 \\ d&=34 . \end{align*}
$$

## Lesson Part 5

### Examples

Now we're going to finish off with one last example, moving back to indefinite integration.

#### Example 6

Determine $\displaystyle \int \tan(x)~dx$.

??? success "Solution"

    Now, this is not obvious how to use substitution. In fact, until we write it in terms of sines and cosines, there doesn't appear to be any kind of substitution sitting in there.

    We have $\displaystyle \int \tan(x) ~dx = \int \dfrac{\sin(x)}{\cos(x)} ~dx$, so now we have some options for a substitution.

    We could pick $u = \sin(x)$ because we see the derivative of sine $x$ lurking around, or we could take $u = \cos(x)$ because, again, the derivative of cosine of $x$ is also appearing.

    Here, there's actually one correct choice, and the other one won't work, unlike the previous example. Can you figure out which one will work, or, in other words, which one is going to fail?

    We will try the substitution $u = \cos(x)$ as we have the derivative of $\cos(x)$ appearing in the numerator.

    Why can't we use also the substitution $u=\sin(x)$ this time?

    If $u = \sin(x)$ then $du = \cos(x)~dx$, which does not appear in the integrand. We have the related expression $\dfrac{1}{\cos(x)}dx$, but it is not clear how to write this in terms of our new variable $u$. So we'll proceed with the substitution $u = \cos(x)$.

    If $u = \cos(x)$, then $du = -\sin(x)~dx$, so we have

    $$
    \begin{align*} \displaystyle \int \dfrac{\sin(x)}{\cos(x)} ~dx &=\displaystyle \int \underbrace{\dfrac{1}{\cos(x)}}_{1/u} \underbrace{\sin(x)~dx}_{-du} \\ &= \displaystyle \int \dfrac{1}{u} (-du) \\ &= - \displaystyle \int \dfrac{1}{u}~du \end{align*}
    $$

    This is a function from our table. We know that an antiderivative of $\dfrac{1}{u}$ is the function $\ln\lvert u\rvert$.

    Therefore,

    $$
    \begin{align*} \displaystyle \int \dfrac{1}{u}~du &= - \ln\lvert u\rvert + c \\ &= - \ln\lvert\cos(x)\rvert + c \end{align*}
    $$

    Since $-\ln\lvert\cos(x)\rvert = \ln\left(\left\lvert \cos(x)\right\rvert^{-1}\right)= \ln\left\lvert \dfrac{1}{\cos(x)}\right\rvert = \ln \lvert \sec(x)\rvert$, we often write this integration formula as follows:

    $$
    \displaystyle \int \tan(x)~dx = \ln \lvert \sec(x)\rvert + c
    $$

## Lesson Part 6

Let's now summarize our work with the substitution rule and discuss a strategy for using the method of substitution effectively.

### Summary

Substitution Rule

If $u = g(x)$, then

$$
\displaystyle \int f\left(g(x)\right)g'(x) ~ dx = \int f(u)~du
$$

So when is the method of substitution guaranteed to work? Let's look at a couple of familiar examples to illustrate this.

The method of substitution will be successful if

<!-- -->

1.  the integral can be decomposed as $\displaystyle \int f\left(g(x)\right)g'(x)~dx$, and
2.  an antiderivative of $f$ is known.

Some examples include

<!-- -->

-   $\displaystyle \int 2x \sqrt{x^2 + 1}~dx$ with $f(x) = \sqrt{x}$, $g(x) = x^2 + 1$, and $g'(x) = 2x$.

    Here we have the square root of the expression $x^2 + 1$ and the derivative of the expression, $2x$, is exactly the remaining term in the integrand.

    Well, since we know an antiderivative of the square root function, we will have success here with our substitution, $u= x ^2 + 1$.

Now we note that sometimes the term $g'(x)$ doesn't appear exactly in the integrand, but maybe some constant multiple of $g(x)$ appears instead. This isn't really a problem for us. We can still have success here.

<!-- -->

-   $\displaystyle \int x \sqrt{x^2 + 1}~dx = \int \dfrac{1}{2} \sqrt{x^2 + 1} (2x)~dx$ with $f(x) = \dfrac{1}{2}\sqrt{x}$, $g(x) = x^2 + 1$, and $g'(x) = 2x$.

    Here we have $\sqrt{x^2 + 1}$ again, but the derivative, which should be $2x$, isn't exactly the remaining term. But it pretty much is, up to a constant. So if we want, we can just add the needed factor of $2$ and then divide by $2$ to correct this.

    This results in choosing our function $f = \frac{1}{2} \sqrt{x}$, instead of just the $\sqrt{x}$.

Now of course, by the constant multiple rule, constants can actually move in and out of integrals as much as we'd like. So if we want, we can instead think of this as adding any constant that we might need to make the substitution work nicely, and then we can correct it by adding a constant in the front of the integral. One example of this is shown here.

<!-- -->

-   $\displaystyle \int 3x\sqrt{x^2+1}~dx = \dfrac{3}{2} \int 2x \sqrt{x^2 + 1}~dx$ with $f(x) = \sqrt{x}$, $g(x) = x^2 + 1$, and $g'(x) = 2x$.

What if the integrand cannot be decomposed as noted previously? Does that mean that substitution will not work? Let's again examine a few related examples to see if we can shed some light on this.

Can we use the method of substitution to do the following:

Now let's change it a little bit again and look at a similar integral.

What about one final integral with a completely different integrand in the first few?

<!-- -->

-   Determine $\displaystyle \int 2x^3 \sqrt{x^2 + 1}~dx$.

    What would happen if we make the usual substitution here?

    Let $u = x^2 + 1$, then $du = 2x~dx$.

    So here we can't actually rewrite this integral as the $\int \sqrt{u}~du$, even up to some constant. If we started making our substitutions from $x$ to $u$, then we've got $\sqrt{u}$ sitting there, and we can replace the term $2x~dx$ by $du$, but we'll still have this extra factor of $x^2$ sitting in the integrand.

    So here, the correct choice for the function $f$ is not the obvious choice, it's not the square root function, even though it kind of feels like it should be.

    What do we do with the extra factor of $x^2$ in the integrand?

    Can we also write this in terms of $u$ to complete the substitution?

    And in fact, we can. Remember that we defined $u = x^2 + 1$.

    So rearranging, notice that $x^2 = u - 1$.

    So try this substitution for yourself from start to finish. It turns out that this method will work here. We just can't use the obvious square root function as $f$. What is the correct choice for $f$? Can you figure that out for yourself?

-   Determine $\displaystyle \int 2x^2 \sqrt{x^2 + 1}~dx$.

    What happens here if you make the usual substitution of $u = x^2 + 1$?

    Let $u = x^2 + 1$, then $du = 2x~dx$.

    Well, here, we'll have an extra factor of $x$ instead of $x^2$, like we just had, lurking around in the integrand.

    Notice that $x = \pm \sqrt{u -1}$.

    So can we have success with this substitution? This one is actually a little trickier. And it will turn out that even after we've done all of the work it's not going to be clear how to integrate the resulting function. So see if you can work through these details as we just discussed for the $x^3$ case.

-   Determine $\displaystyle \int \cos(x) \ln(\sin(x))~dx$.

    This one should certainly be hinting at substitution because it's the $\ln$ of something, namely $\sin{x}$, and the derivative of this something, which is $\cos{x}$, appears exactly as the remaining term in the integrand.

    Let $u = \sin(x)$, then $du = \cos(x)~dx$.\
    Then the integral becomes $\displaystyle \int \cos(x) \ln(\sin(x))~dx = \int \ln(u)~du$.\
    This is certainly a simpler integrand, but do we know an antiderivative of $f(u) = \ln(u)$?

    In fact, we don't.

So what's the moral of the story here after our discussion, right now, if you're given a random integral, it would fall into one of a few categories.

It's certainly not clear just from looking at $\displaystyle \int 2x^3 \sqrt{x^2 + 1}~dx$ and $\displaystyle \int 2x^2 \sqrt{x^2 + 1}~dx$ examples that we will have success with the $x^3$ example, but not with the $x^2$ example. You only figure this out by trying. So I recommend that you do work through these examples for yourself and make your own conclusions.

**Final Thought**

We would like to know an antiderivate of $\ln(x)$.

None of our current methods will work. This is because we've only learned one of the two main methods of integration, namely, we've learned substitution.

We will learn a new method, called integration by parts, in the next module.

<!-- -->

1.  If it has a simple integrand with a known antiderivative, then we're set.

    E.g.,

    <!-- -->

    -   $\displaystyle \int 2x \sqrt{x^2 + 1}~dx=\int \sqrt{u} ~ du$
    -   $\displaystyle \int x \sqrt{x^2 + 1}~dx$
    -   $\displaystyle \int 3x\sqrt{x^2+1}~dx$

2.  The integral could involve a composition of functions that fits nicely into our formula for substitution, possibly with the need to add a constant.

    <!-- -->

    -   If the function $f$ is something we can integrate, then we're happy.
    -   If the function $f$ is not something that we can integrate, like for example $\ln(x)$, then we may be stuck.

3.  The integral could involve a composition of functions and feels like a substitution may work, but it just doesn't fit exactly into the mold that we want. Maybe the substitution would leave extra expressions lying around, like extra factors of $x$. In this case, it is worth following through.

    E.g.,

    <!-- -->

    -   $\displaystyle \int 2x^3 \sqrt{x^2 + 1}~dx$
    -   $\displaystyle \int 2x^2 \sqrt{x^2 + 1}~dx$
    -   $\displaystyle \int \cos(x) \ln(\sin(x))~dx = \int \ln(u) ~ du$

### Check Your Understanding C

#### Question 03—Version 1

Determine the indefinite integral $\displaystyle\int x^2 \sqrt{5 x^3+4} d x$ using the substitution $u=5 x^3+4$. Use $c$ to represent an arbitrary constant.

#### Answer—Version 1

$\displaystyle\int x^2 \sqrt{5 x^3+4} d x=\dfrac{2}{45}\left(5 x^3+4\right)^{3 / 2}+c$

#### Feedback—Version 1

Let $u=5 x^3+4$, then $\dfrac{d u}{d x}=15 x^2$ or $\dfrac{1}{15} d u=x^2 d x$.

By the substitution rule,

$$
\begin{align*} \int x^2 \sqrt{5 x^3+4} d x &=\int \sqrt{u}\left(\dfrac{1}{15} d u\right) \\ &=\int \dfrac{1}{15} \sqrt{u} d u \\ &=\dfrac{2}{45} u^{3 / 2}+c \quad \text { by the power rule } \\ &=\dfrac{2}{45}\left(5 x^3+4\right)^{3 / 2}+c \quad\text { since } u=5 x^3+4 \end{align*}
$$

#### Question 03—Version 2

Determine the following indefinite integral $\displaystyle\int x^2\left(4 x^3+2\right)^3 d x$ using the substitution $u=4 x^3+2$. Use $c$ to represent an arbitrary constant.

#### Answer—Version 2

$\displaystyle\int x^2\left(4 x^3+2\right)^3 d x=\dfrac{1}{48}\left(4 x^3+2\right)^4+c$

#### Feedback—Version 2

Let $u=4 x^3+2$, then $\dfrac{d u}{d x}=12 x^2$ or $\dfrac{1}{12} d u=x^2 d x$.

By the substitution rule,

$$
\begin{align*} \int x^2\left(4 x^3+2\right)^3 d x &=\int u^3\left(\dfrac{1}{12} d u\right) \\ &=\int \dfrac{1}{12} u^3 d u \\ &=\dfrac{1}{48} u^4+c \quad \text { by the power rule } \\ &=\dfrac{1}{48}\left(4 x^3+2\right)^4+c \quad\text { since } u=4 x^3+2 \end{align*}
$$

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 2: Check Your Understanding A | Question 01 |
| Lesson Part 4: Check Your Understanding B | Question 02 |
| Lesson Part 6: Check Your Understanding C | Question 03 |

## Review

### Question 01—Version 1

The integral $\displaystyle\int x^2\left(4 x^3+2\right)^4 d x$ can be rewritten as $\displaystyle\int f(u) d u$ by making the substitution $u=4 x^3+2$.

What is the function $f(u)$ ?

#### Answer—Version 1

$f(u)=\dfrac{1}{12} u^4$

#### Feedback—Version 1

If we let $u=4 x^3+2$ then $\dfrac{d u}{d x}=12 x^2$ or $\dfrac{1}{12} d u=x^2 d x$.

By the substitution rule

$$
\int x^2\left(4 x^3+2\right)^4 d x=\int u^4\left(\dfrac{1}{12} d u\right)=\int \dfrac{1}{12} u^4 d u
$$

and therefore $f(u)=\dfrac{1}{12} u^4$

### Question 01—Version 2

The integral $\displaystyle\int x^2 \sqrt{2 x^3+5} d x$ can be rewritten as $\displaystyle\int f(u) d u$ by making the substitution $u=2 x^3+5$.

What is the function $f(u)$ ?

#### Answer—Version 2

$f(u)=\dfrac{1}{6} \sqrt{u}$

#### Feedback—Version 2

If we let $u=2 x^3+5$ then $\dfrac{d u}{d x}=6 x^2$ or $\dfrac{1}{6} d u=x^2 d x$.

By the substitution rule

$$
\int x^2 \sqrt{2 x^3+5} d x=\int \sqrt{u}\left(\dfrac{1}{6} d u\right)=\int \dfrac{1}{6} \sqrt{u} d u
$$

and therefore $f(u)=\dfrac{1}{6} \sqrt{u}$.

### Question 01—Version 3

The integral $\displaystyle\int \dfrac{x^2}{\sqrt{5 x^3+2}} d x$ can be rewritten as $\displaystyle\int f(u) d u$ by making the substitution $u=5 x^3+2$.

What is the function $f(u)$ ?

#### Answer—Version 3

$f(u)=\dfrac{1}{15 \sqrt{u}}$

#### Feedback—Version 3

If we let $u=5 x^3+2$ then $\dfrac{d u}{d x}=15 x^2$ or $\dfrac{1}{15} d u=x^2 d x$.

By the substitution rule

$$
\int \dfrac{x^2}{\sqrt{5 x^3+2}} d x=\int \dfrac{1}{\sqrt{u}}\left(\dfrac{1}{15} d u\right)=\int \dfrac{1}{15 \sqrt{u}} d u
$$

and therefore $f(u)=\dfrac{1}{15 \sqrt{u}}$

### Question 02—Version 1

The integral $\displaystyle\int_0^3 x^2 \cos \left(2 x^3+5\right) d x$ can be rewritten as $\displaystyle\int_c^d f(u) d u$ by making the substitution $u=2 x^3+5$.

What are $f(u), c$ and $d$?

#### Answer—Version 1

$$
\begin{align*} f(u)&=\dfrac{1}{6} \cos (u) \\ c&=5 \\ d&=59 \end{align*}
$$

#### Feedback—Version 1

If we let $u=2 x^3+5$ then $\dfrac{d u}{d x}=6 x^2$ or $\dfrac{1}{6} d u=x^2 d x$.

The limits of integration in terms of $u$ are

$$
\begin{align*} x&=0 \Rightarrow u=2(0)^3+5=5 \\ x&=3 \Rightarrow u=2(3)^3+5=59 \end{align*}
$$

and therefore, by the substitution rule,

$$
\int_0^3 x^2 \cos \left(2 x^3+5\right) d x=\int_5^{59} \cos (u)\left(\dfrac{1}{6} d u\right)=\int_5^{59} \dfrac{1}{6} \cos (u) d u
$$

We conclude that

$$
\begin{align*} f(u)&=\dfrac{1}{6} \cos (u) \\ c&=5 \\ d&=59 \end{align*}
$$

### Question 02—Version 2

The integral $\displaystyle\int_2^3 \dfrac{x}{\sqrt{4 x^2+4}} d x$ can be rewritten as $\displaystyle\int_c^d f(u) d u$ by making the substitution $u=4 x^2+4$

What are $f(u), c$ and $d$?

#### Answer—Version 2

$$
\begin{align*} f(u)&=\dfrac{1}{8 \sqrt{u}} \\ c&=20 \\ d&=40 \end{align*}
$$

#### Feedback—Version 2

If we let $u=4 x^2+4$ then $\dfrac{d u}{d x}=8 x$ or $\dfrac{1}{8} d u=x d x$.

The limits of integration in terms of $u$ are

$$
\begin{aligned} x&=2 \Rightarrow u=4(2)^2+4=20 \\ x&=3 \Rightarrow u=4(3)^2+4=40 \end{aligned}
$$

and therefore, by the substitution rule,

$$
\int_2^3 \dfrac{x}{\sqrt{4 x^2+4}} d x=\int_{20}^{40} \dfrac{1}{\sqrt{u}}\left(\dfrac{1}{8} d u\right)=\int_{20}^{40} \dfrac{1}{8 \sqrt{u}} d u
$$

We conclude that

$$
\begin{align*} f(u)&=\dfrac{1}{8 \sqrt{u}} \\ c&=20 \\ d&=40 \end{align*}
$$

### Question 02—Version 3

The integral $\displaystyle\int_0^2 x^2\left(4 x^3+2\right)^5 d x$ can be rewritten as $\displaystyle\int_c^d f(u) d u$ by making the substitution $u=4 x^3+2$.

What are $f(u), c$ and $d$ ?

#### Answer—Version 3

$$
\begin{align*} f(u)&=\dfrac{1}{12} u^5 \\ c&=2 \\ d&=34 . \end{align*}
$$

#### Feedback—Version 3

If we let $u=4 x^3+2$ then $\dfrac{d u}{d x}=12 x^2$ or $\dfrac{1}{12} d u=x^2 d x$.

The limits of integration in terms of $u$ are

$$
\begin{align*} x&=0 \Rightarrow u=4(0)^3+2=2 \\ x&=2 \Rightarrow u=4(2)^3+2=34 \end{align*}
$$

and therefore, by the substitution rule,

$$
\int_0^2 x^2\left(4 x^3+2\right)^5 d x=\int_2^{34} u^5\left(\dfrac{1}{12} d u\right)=\int_2^{34} \dfrac{1}{12} u^5 d u
$$

We conclude that

$$
\begin{align*} f(u)&=\dfrac{1}{12} u^5 \\ c&=2 \\ d&=34 . \end{align*}
$$

### Question 03—Version 1

Determine the indefinite integral $\displaystyle\int x^2 \sqrt{5 x^3+4} d x$ using the substitution $u=5 x^3+4$. Use $c$ to represent an arbitrary constant.

#### Answer—Version 1

$\displaystyle\int x^2 \sqrt{5 x^3+4} d x=\dfrac{2}{45}\left(5 x^3+4\right)^{3 / 2}+c$

#### Feedback—Version 1

Let $u=5 x^3+4$, then $\dfrac{d u}{d x}=15 x^2$ or $\dfrac{1}{15} d u=x^2 d x$.

By the substitution rule,

$$
\begin{align*} \int x^2 \sqrt{5 x^3+4} d x &=\int \sqrt{u}\left(\dfrac{1}{15} d u\right) \\ &=\int \dfrac{1}{15} \sqrt{u} d u \\ &=\dfrac{2}{45} u^{3 / 2}+c \quad \text { by the power rule } \\ &=\dfrac{2}{45}\left(5 x^3+4\right)^{3 / 2}+c \quad\text { since } u=5 x^3+4 \end{align*}
$$

### Question 03—Version 2

Determine the following indefinite integral $\displaystyle\int x^2\left(4 x^3+2\right)^3 d x$ using the substitution $u=4 x^3+2$. Use $c$ to represent an arbitrary constant.

#### Answer—Version 2

$\displaystyle\int x^2\left(4 x^3+2\right)^3 d x=\dfrac{1}{48}\left(4 x^3+2\right)^4+c$

#### Feedback—Version 2

Let $u=4 x^3+2$, then $\dfrac{d u}{d x}=12 x^2$ or $\dfrac{1}{12} d u=x^2 d x$.

By the substitution rule,

$$
\begin{align*} \int x^2\left(4 x^3+2\right)^3 d x &=\int u^3\left(\dfrac{1}{12} d u\right) \\ &=\int \dfrac{1}{12} u^3 d u \\ &=\dfrac{1}{48} u^4+c \quad \text { by the power rule } \\ &=\dfrac{1}{48}\left(4 x^3+2\right)^4+c \quad\text { since } u=4 x^3+2 \end{align*}
$$

## Exercises

1.  Determine the following indefinite integrals using the given substitution and a known integration formula.

    <!-- -->

    a.  $\displaystyle \int \sin(2x + 1) ~ dx$, $u = 2x + 1$
    b.  $\displaystyle \int \sqrt{3 - x} ~ dx$, $u = 3 - x$
    c.  $\displaystyle \int e^{x - 1} ~ dx$, $u = x - 1$
    d.  $\displaystyle \int \sec^2\left( 2\pi x + 2 \right) ~ dx$, $u = 2\pi x + 2$

2.  Determine the following indefinite integrals using a substitution and a known integration formula.

    <!-- -->

    a.  $\displaystyle \int \cos(7x - 5) ~ dx$
    b.  $\displaystyle \int 5(x + 3)^4 ~ dx$
    c.  $\displaystyle \int \sqrt{1 - 5x} ~ dx$
    d.  $\displaystyle \int \dfrac{1}{\cot(6x)} ~ dx$

3.  Determine the following indefinite integrals using the given substitution.

    <!-- -->

    a.  $\displaystyle \int x \cos\left( 3x^2 \right) dx$, $u = 3x^2$
    b.  $\displaystyle \int \sec(4\theta)\tan(4\theta) ~ d\theta$, $u = 4\theta$
    c.  $\displaystyle \int \left( x^5 + 5x^3 + 1 \right) \left( x^4 + 3x^2 \right) dx$, $u = x^5 + 5x^3 + 1$
    d.  $\displaystyle \int \dfrac{\pi r^2}{\sqrt{1 - 2r^3}} ~ dr$, $u = 1 - 2r^3$

4.  Determine the following indefinite integrals.

    <!-- -->

    a.  $\displaystyle \int 2e^x \cos{(e^x)} ~ dx$
    b.  $\displaystyle \int \big( 2 \tan(\theta) + 4 \big)^5 \sec^2(\theta) ~ d\theta$
    c.  $\displaystyle \int 4 \left( 3x^2 + 2 \right)\left( x^3 + 2x \right)^3 ~ dx$

5.  Determine the indefinite integral $\displaystyle \int \left( 2x + 3 \right)^3 ~ dx$ first by expanding the integrand and using the power rule, and second by using the method of substitution.

6.  Evaluate the following definite integrals using the given substitution in two ways:

    <!-- -->

    -   Use the method of substitution to find an antiderivative of the integrand and then use the fundamental theorem to evaluate.
    -   Use substitution to rewrite the entire integral, including the limits of integration, in terms of a new variable $u$, and then evaluate.

    <!-- -->

    a.  $\displaystyle \int^{1}_{0} 3x \sqrt{x^2 + 1} ~ dx$, $u = x^2 + 1$
    b.  $\displaystyle \int^{\frac{\pi}{3}}_{\frac{\pi}{6}} \sin^3(x) \cos(x) ~ dx$, $u = \sin(x)$
    c.  $\displaystyle \int^{1}_{-1} x^3 \left( x^4 - 2 \right)^3 ~ dx$, $u = x^4 - 2$
    d.  $\displaystyle \int^{\frac{\pi}{2}}_{-\frac{\pi}{2}} \cos(x) \left( 4 + \frac{1}{3} \sin(x) \right)^2 ~ dx$, $u = 4 + \frac{1}{3} \sin(x)$

7.  Evaluate the following integrals.

    <!-- -->

    a.  $\displaystyle \int^{1}_{-1} 2x \left( x^2 - 1 \right)^2 ~ dx$
    b.  $\displaystyle \int^{\frac{\pi}{4}}_{0} \big( \tan(\theta) \sec(\theta) \big)^2 ~ d\theta$
    c.  $\displaystyle \int^{e}_{1} \dfrac{\ln(x)}{x} ~ dx$
    d.  $\displaystyle \int^{1}_{0} 3x e^{x^2} ~ dx$
    e.  $\displaystyle \int^{\frac{\pi^2}{16}}_{\frac{\pi^2}{9}} \dfrac{\sin{(\sqrt{x})}}{\sqrt{x}} ~ dx$ (hint: let $u = \sqrt{x}$)

8.  <!-- -->

    a.  Derive the identity

        $$
        \cos(x)\cos(y) = \frac{1}{2} \big[ \cos(x + y) + \cos(x - y) \big]
        $$

        using the sum and difference formulas for cosine.

    b.  Let $m$ and $n$ be distinct non-negative integers. Verify the identity

        $$
        \int^{2\pi}_{0} \cos(mx) \cos(nx) ~ dx = 0
        $$

        Indicate where in your solution you are using the fact that $m$ and $n$ are distinct, that $m$ and $n$ are non-negative, and that $m$ and $n$ are integers.

    c.  Let $m$ be any integer. Verify the following:

        $$
        \int^{2\pi}_{0} \cos^2(mx) ~ dx = \begin{cases} 2\pi & \text{if } m = 0 \\ \pi & \text{if } m \neq 0 \end{cases}
        $$

9.  Determine $\displaystyle \int x \sqrt{1 - x} ~ dx$ using the method of substitution.

10. In this exercise, you will prove the substitution rule for indefinite integrals using the following steps.

    Let $f$ be a continuous function with $F' = f$ and let $g$ be any continuous function.

    <!-- -->

    a.  Explain why $\displaystyle \int F'(g(x)) g'(x) ~ dx = F(g(x)) + c$.

    b.  Explain why $\displaystyle \int F'(u) ~ du = F(u) + c$ for any variable $u$.

    c.  Let $u = g(x)$. Prove the substitution rule

        $$
        \int f(g(x))g'(x) ~ dx = \int f(u) ~ du
        $$

        using the results from part a) and part b).

??? success "Answers"

    1.  <!-- -->

        a.  $-\dfrac{1}{2} \cos(2x + 1) + c$
        b.  $-\dfrac{2}{3} \sqrt{(3 - x)^3} + c$
        c.  $e^{x - 1} + c$
        d.  $\dfrac{1}{2\pi} \tan(2\pi x + 2) + c$

    2.  <!-- -->

        a.  $\frac{1}{7} \sin(7x - 5) + c$
        b.  $(x + 3)^5 + c$
        c.  $-\frac{2}{15} (1 - 5x)^{\frac{3}{2}} + c$
        d.  $\frac{1}{6} \ln\left\lvert \sec(6x) \right\rvert + c$

    3.  <!-- -->

        a.  $\dfrac{1}{6}\sin\left( 3x^2 \right) + c$
        b.  $\dfrac{1}{4}\sec(4\theta) + c$
        c.  $\dfrac{1}{10} \left( x^5 + 5x^3 + 1 \right)^2 + c$
        d.  $-\dfrac{\pi}{3} \sqrt{1 - 2r^3} + c$

    4.  <!-- -->

        a.  $2\sin(e^x) + c$
        b.  $\dfrac{1}{12} \left( 2 \tan(\theta) + 4 \right)^6 + c$
        c.  $\left( x^3 + 2x \right)^4 + c$

    5.  $2x^4 + 12x^3 + 27x^2 + 27x + c$

    6.  <!-- -->

        a.  $2\sqrt{2} - 1$
        b.  $\dfrac{1}{8}$
        c.  $0$
        d.  $\dfrac{866}{27}$

    7.  <!-- -->

        a.  $0$
        b.  $\dfrac{1}{3}$
        c.  $\dfrac{1}{2}$
        d.  $\dfrac{3}{2} (e - 1)$
        e.  $1 - \sqrt{2}$

    8.  See solutions.

    9.  $\dfrac{2(1-x)^{\frac{5}{2}}}{5} - \dfrac{2(1-x)^{\frac{3}{2}}}{3} + c = \dfrac{-2}{15}(3x+2)(1-x)^{\frac{3}{2}} + c$

    10. See solutions.

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Letting $u = 7x - 5$, then $du = 7 ~ dx$ and hence $dx = \frac{1}{7} ~ du$. Substituting,

            $$
            \begin{align*} \int \cos(7x-5) ~ dx &= \int \cos(u) \frac{1}{7} ~ du \\ &= \int \frac{1}{7} \cos(u) ~ du \\ &= \frac{1}{7} \sin(u) + c \\ &= \frac{1}{7} \sin(7x-5) + c \end{align*}
            $$

            since $u = 7x - 5$.

        b.  Letting $u = x + 3$, then $du = dx$. Substituting,

            $$
            \begin{align*} \int 5(x + 3)^4 ~ dx &= \int 5u^4 ~ du \\ &= u^5 + c \\ &= (x + 3)^5 + c \end{align*}
            $$

            since $u = x + 3$.

        c.  Letting $u = 1 - 5x$, then $du = -5 ~ dx$ and hence $dx = -\frac{1}{5} ~ du$. Substituting,

            $$
            \begin{align*} \int \sqrt{1 - 5x} ~ dx &= \int \sqrt{u} -\frac{1}{5} ~ du \\ &= \int -\frac{1}{5} \sqrt(u) ~ du \\ &= -\frac{1}{5} \left( \frac{2}{3} u^{\frac{3}{2}} + c \right) \\ &= -\frac{2}{15} (1 - 5x)^{\frac{3}{2}} + C \end{align*}
            $$

            since $u = 1 - 5x$, and where $C = -\frac{1}{5}c$.

        d.  Rewrite $\displaystyle \int \dfrac{1}{\cot(6x)} ~ dx$ as $\displaystyle \int \tan(6x) ~ dx$. Making the substitution $u = 6x$ gives $du = 6 ~ dx$, so $dx = \frac{1}{6} ~ du$. Then

            $$
            \begin{align*} \int \dfrac{1}{\cot(6x)} ~ dx &= \int \tan(6x) ~ dx \\ &= \int \tan(u) \left( \frac{1}{6} ~ du \right) \\ &= \int \frac{1}{6} \tan(u) ~ du \\ &= \frac{1}{6} \ln\left\lvert \sec(u) \right\rvert + c \\ &= \frac{1}{6} \ln\left\lvert \sec(6x) \right\rvert + c \end{align*}
            $$

            since $u = 6x$.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  Making the substitution $u = e^x$ gives $du = e^x ~ dx$, so $2 du = 2 e^x ~ dx$. Then,

            $$
            \begin{align*} \int 2e^x \cos(e^x) ~ dx &= \int 2\cos(u) ~ du \\ &= 2 \sin(u) + c \\ &= 2 \sin(e^x) + c \end{align*}
            $$

        b.  Making the substitution $u = 2\tan(\theta) + 4$ gives $du = 2\sec^2(\theta) ~ d\theta$, so $\frac{1}{2} du = \sec^2(\theta) ~ d\theta$. Then,

            $$
            \begin{align*} \int \left( 2 \tan(\theta) + 4 \right)^5 \sec^2(\theta) ~ d\theta &= \int u^5 \left( \frac{1}{2} ~ du \right) \\ &= \int \frac{1}{2} u^5 ~ du \\ &= \frac{1}{12} u^6 + c \\ &= \frac{1}{12} \left( 2 \tan(\theta) + 4 \right)^6 + c \\ \end{align*}
            $$

        c.  Making the substitution $u = x^3 + 2x$ gives $du = \left( 3x^2 + 2 \right) ~ dx$. Then,

            $$
            \begin{align*} \int 4\left( 3x^2 + 2 \right)\left( x^3 + 2x \right)^3 ~ dx &= \int 4\left( x^3 + 2x \right)\left( 3x^2 + 2 \right) ~ dx \\ &= \int 4u^3 ~ du \\ &= u^4 + c \\ &= \left( x^3 + 2x \right)^4 + c \end{align*}
            $$

            *Note that this integral can also be found by expanding the integrand and using the power rule, but the substitution rule provides a significant short cut here.*

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  Let $u = x^2 + 1$. Then $du = 2x ~ dx$ and so $\frac{1}{2} du = x ~ dx$.

            **Method 1:** First, find an antiderivative for $f(x) = 3x \sqrt{x^2 + 1}$ using substitution.

            $$
            \begin{align*} \int 3x \sqrt{x^2 + 1} ~ dx &= \int 3 \sqrt{x^2 + 1} ~ dx \\ &= \int 3 \sqrt{u} \left( \frac{1}{2} \right) ~ du \\ &= \int \frac{3}{2} \sqrt{u} ~ du \\ &= \frac{3}{2} \cdot \frac{2}{3} u^{\frac{3}{2}} + c \\ &= \sqrt{u^3} + c \\ &= \sqrt{\left( x^2 + 1 \right)^3} + c \end{align*}
            $$

            Applying the fundamental theorem,

            $$
            \int^{1}_{0} 3x \sqrt{x^2 + 1} ~ dx = \left[ \sqrt{\left( x^2 + 1 \right)^3} \right]^{1}_{0} = \left( \sqrt{8} - \sqrt{1} \right) = 2\sqrt{2} - 1
            $$

            **Method 2:** Rewrite the integral, including the limits of integration.

            If $x = 0$, then $u = 0^2 + 1 = 1$. If $x = 1$, then $u = 1^2 + 1 = 2$. Rewriting the integral in terms of $u$,

            $$
            \begin{align*} \int^{1}_{0} 3x \sqrt{x^2 + 1} ~ dx &= \int^{2}_{1} 3 \sqrt{u} \left( \frac{1}{2} \right) ~ du \\ &= \left[ \frac{3}{2} \cdot \frac{2}{3} u^{\frac{3}{2}} \right]^{2}_{1} \\ &= (2)^{\frac{3}{2}} - (1)^{\frac{3}{2}} \\ &= \sqrt{8} - \sqrt{1} \\ &= 2\sqrt{2} - 1 \end{align*}
            $$

        b.  Let $u = \sin(x)$. Then $du = \cos(x) ~ dx$.

            **Method 1:** First, find an antiderivative for $f(x) = \sin^{3}(x)\cos(x)$ using substitution. Substituting $u = \sin(x)$,

            $$
            \begin{align*} \int \sin^3(x)\cos(x) ~ dx &= \int u^3 ~ du \\ &= \frac{1}{4} u^4 + c \\ &= \frac{1}{4}\sin^4(x) + c \end{align*}
            $$

            Applying the fundamental theorem,

            $$
            \begin{align*} \int^{\frac{\pi}{3}}_{\frac{\pi}{6}} \sin^3(x)\cos(x) ~ dx &= \left[ \frac{1}{4} \sin^4(x) \right]^{\frac{\pi}{3}}_{\frac{\pi}{6}} \\ &= \frac{1}{4} \sin^4\left( \frac{\pi}{3} \right) - \frac{1}{4} \sin^4\left( \frac{\pi}{6} \right) \\ &= \frac{1}{4} \left[ \left( \frac{\sqrt{3}}{2} \right)^4 - \left( \frac{1}{2} \right)^4 \right] \\ &= \frac{1}{4} \left[ \frac{3^2}{2^4} - \frac{1}{2^4} \right] \\ &= \frac{1}{4} \left[ \frac{8}{16} \right] \\ &= \frac{1}{8} \end{align*}
            $$

            **Method 2:** Rewrite the integral, including the limits of integration.

            If $x = \frac{\pi}{6}$, then $u = \sin\left( \frac{\pi}{6} \right) = \frac{1}{2}$. If $x = \frac{\pi}{3}$, then $u = \sin\left( \frac{\pi}{3} \right) = \frac{\sqrt{3}}{2}$. Rewriting the integral in terms of $u$,

            $$
            \begin{align*} \int^{\frac{\pi}{3}}_{\frac{\pi}{6}} \sin^3(x)\cos(x) ~ dx &= \int^{\frac{\pi}{3}}_{\frac{\pi}{6}} u^3 ~ du \\ &= \left[ \frac{1}{4} u^4 \right]^{\frac{\sqrt{3}}{2}}_{\frac{1}{2}} \\ &= \frac{1}{4} \left( \frac{\sqrt{3}}{2} \right)^4 - \frac{1}{4} \left( \frac{1}{2} \right)^4 \\ &= \frac{1}{4} \left[ \frac{3^2}{2^4} - \frac{1}{2^4} \right] \\ &= \frac{1}{8} \end{align*}
            $$

        c.  Let $u = x^4 - 2$. Then $du = 4x^3 ~ dx$, and so $\frac{1}{4} du = x^3 ~ dx$.

            **Method 1:** First, find an antiderivative for $f(x) = x^3 \left( x^4 - 2 \right)^3$ using substitution.

            $$
            \begin{align*} \int x^3 \left( x^4 - 2 \right)^3 ~ dx &= \int u^3 \left( \frac{1}{4} \right) ~ du \\ &= \frac{1}{4} \left[ \frac{u^4}{4} + c \right] \\ &= \frac{1}{16} u^4 + c' \\ &= \frac{1}{16}\left( x^4 - 2 \right)^4 + c' \end{align*}
            $$

            Applying the fundamental theorem,

            $$
            \begin{align*} \int^{1}_{-1} x^3 \left( x^4 - 2 \right)^3 ~ dx &= \left[ \frac{1}{16} \left( x^4 - 2 \right)^4 \right]^{1}_{-1} \\ &= \frac{1}{16} \left( (1)^4 - 2 \right)^4 - \frac{1}{16} \left( (-1)^2 - 2 \right)^4 \\ &= \frac{1}{16} \left( (-1)^4 - (-1)^4 \right) \\ &= 0 \end{align*}
            $$

            **Method 2:** Rewrite the integral, including the limits of integration.

            If $x = -1$, then $u = (-1)^4 - 2 = 1 - 2 = -1$. If $x = 1$, then $u = (1)^4 - 2 = -1$. Rewriting the integral in terms of $u$,

            $$
            \int^{1}_{-1} x^3 \left( x^4 - 2 \right)^3 ~ dx = \int^{-1}_{-1} u^3 \left( \frac{1}{4} \right) ~ du = \int^{-1}_{-1} \frac{1}{4} u^3 ~ du = 0
            $$

            by the zero rule for definite integrals.

            Note: Alternatively it can be verified that $f(x) = x^3\left(x^{4} - 2\right)^{3}$is an odd function. As we are integrating an odd function from $x = -1$ to $x = 1$ (an interval symmetric about $x=0$), the net area under the curve must be equal to zero.

        d.  Let $u = 4 + \frac{1}{3} \sin(x)$. Then $du = \frac{1}{3} \cos(x) ~ dx$, and so $3 du = \cos(x) ~ dx$.

            **Method 1:** First, find an antiderivative for $f(x) = \cos(x) \left( 4 + \frac{1}{3} \sin(x) \right)^2$ using substitution.

            $$
            \begin{align*} \int \cos(x) \left( 4 + \frac{1}{3} \sin(x) \right)^2 ~ dx &= \int \left( 4 + \frac{1}{3} \sin(x) \right)^2 \cos(x) ~ dx \\ &= \int u^2 (3) ~ du \\ &= 3 \int u^2 ~ du \\ &= u^3 + c \end{align*}
            $$

            Substituting $u = 4 + \frac{1}{3} \sin(x)$ back,

            $$
            \int \cos(x) \left( 4 + \frac{1}{3} \sin(x) \right)^2 ~ dx = \left( 4 + \frac{1}{3}\sin(x) \right)^3 + c
            $$

            Applying the fundamental theorem,

            $$
            \begin{align*} \int^{\frac{\pi}{2}}_{-\frac{\pi}{2}} \cos(x) \left( 4 + \frac{1}{3} \sin(x) \right)^2 ~ dx &= \left[ \left( 4 + \frac{1}{3}\sin(x) \right)^3 \right]^{\frac{\pi}{2}}_{-\frac{\pi}{2}} \\ &= \left( 4 + \frac{1}{3} \sin{\left( \frac{\pi}{2} \right)} \right)^3 - \left( 4 + \frac{1}{3} \sin{\left( -\frac{\pi}{2} \right)} \right)^3 \\ &= \left( 4 + \frac{1}{3} (1) \right)^3 - \left( 4 + \frac{1}{3} (-1) \right)^3 \\ &= \left( \frac{13}{3} \right)^3 - \left( \frac{11}{3} \right)^3 \\ &= \frac{866}{27} \end{align*}
            $$

            **Method 2:** Rewrite the integral, including the limits of integration.

            If $x = -\dfrac{\pi}{2}$, then $u = 4 + \dfrac{1}{3} \sin\left( -\dfrac{\pi}{2} \right) = 4 + \dfrac{1}{3}(-1) = \dfrac{11}{3}$. If $x = \dfrac{\pi}{2}$, then $u = 4 + \dfrac{1}{3}\sin\left( \dfrac{\pi}{2} \right) = 4 + \dfrac{1}{3}(1) = \dfrac{13}{3}$. Substituting,

            $$
            \begin{align*} \int^{\frac{\pi}{2}}_{-\frac{\pi}{2}} \cos(x) \left( 4 + \frac{1}{3} \sin(x) \right)^2 ~ dx &= \int^{\frac{13}{3}}_{\frac{11}{3}} 3u^2 ~ du \\ &= \Big[ u^3 \Big]^{\frac{13}{3}}_{\frac{11}{3}} \\ &= \left( \frac{13}{3} \right)^3 - \left( \frac{11}{3} \right)^3 \\ &= \frac{866}{27} \end{align*}
            $$

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  Recall the sum and difference formulas for the cosine function:

            $$
            \begin{align*} \cos(x+y) &= \cos(x)\cos(y) - \sin(x)\sin(y) \\ \cos(x-y) &= \cos(x)\cos(y) + \sin(x)\sin(y) \\ \end{align*}
            $$

            Adding these two equations

            $$
            \cos(x+y) + \cos(x-y) = 2\cos(x)\cos(y)
            $$

            gives the desired identity

            $$
            \cos(x)\cos(y) = \frac{1}{2} \big[ \cos(x+y) + \cos(x-y) \big]
            $$

        b.  The given integral can be evaluated using the identity from part a) and substitution. First, rewrite the integrand using the identity derived in part a):

            $$
            \begin{align*} \int^{2\pi}_{0} \cos(mx) \cos(nx) ~ dx &= \int^{2\pi}_{0} \big[ \cos(mx + nx) + \cos(mx - nx) \big] ~ dx \\ &= \int^{2\pi}_{0} \left[ \cos{\big((m + n)x\big)} + \cos{\big( (m - n)x \big)} \right] ~ dx \end{align*}
            $$

            To find an antiderivative of $\cos\big( (m + n)x \big)$, use substitution. Let $u = (m + n)x$. Since $m$ and $n$ are distinct and non-negative, $m + n \neq 0$. Thus, $du = (m + n) ~ dx$, so $dx = \dfrac{1}{m + n} ~ du$. It follows that

            $$
            \begin{align*} \int \cos{\big( (m + n)x \big)} &= \int \cos(u) \left( \dfrac{1}{m + n} \right) ~ du \\ &= \int \dfrac{1}{m + n} \cos(u) ~ du \\ &= \dfrac{1}{m + n} \sin(u) + c \\ &= \dfrac{1}{m + n} \sin{\big( (m + n)x \big)} + c \end{align*}
            $$

            Similarly, since $m$ and $n$ are distinct numbers, $m - n \neq 0$ and

            $$
            \int \cos{\big( (m - n) x \big)} ~ dx = \dfrac{1}{m - n} \sin\big( (m - n) x \big) + c
            $$

            It follows that an antiderivative of our integrand $f(x) = \cos(mx)\cos(nx)$ is the function

            $$
            F(x) = \dfrac{1}{m + n} \sin{\big( (m + n) x \big)} + \dfrac{1}{m - n} \sin{\big( ( m - n) x \big)}
            $$

            *Note that this antiderivative formula holds for any real numbers $m$ and $n$ that are distinct and non-negative.*

            By the fundamental theorem of calculus, part 2,

            $$
            \begin{align*} \int^{2\pi}_{0} \cos(mx)\cos(nx) ~ dx &= \left[ \dfrac{1}{m + n} \sin{\big( (m + n)x \big)} + \dfrac{1}{m - n} \sin{\big( (m - n)x \big)} \right]^{2\pi}_{0} \\ & \begin{split} = \left[ \dfrac{1}{m + n} \sin{\big( (m + n) (2\pi) \big)} + \dfrac{1}{m - n} \sin{\big( (m - n)(2\pi) \big)} \right] \\ - \left[ \dfrac{1}{m + n} \sin(0) - \dfrac{1}{m - n} \sin(0) \right] \end{split} \\ &= \left[ \dfrac{1}{m + n} \sin{\big( 2(m + n)\pi \big)} + \dfrac{1}{m - n} \sin{\big( 2(m - n)\pi \big)} \right] - \left[ 0 - 0 \right] \end{align*}
            $$

            Since $m, n$ are integers, so too are $2(m + n)$ and $2(m - n)$, and therefore,

            $$
            \sin\big( 2 (m + n) \pi \big) = \sin\big( 2( m - n )\pi \big) = 0
            $$

            It follows that the integral in question evaluates to $0$.

        c.  From the identity proven in a), letting $x = y$ gives $\cos^2(y) = \frac{1}{2} \left[ \cos{(2y)} + 1 \right]$. Applying this identity,

            $$
            \begin{align*} \int^{2\pi}_{0} \cos^2(mx) ~ dx &= \int^{2\pi}_{0} \frac{1}{2} \big[ \cos(2mx) + 1 \big] ~ dx \\ &= \frac{1}{2} \int^{2\pi}_{0} \cos(2mx) ~ dx + \frac{1}{2} \int^{2\pi}_{0} 1 ~ dx \\ &= \frac{1}{2} \int^{2\pi}_{0} \cos(2mx) ~ dx + \frac{1}{2}(2\pi) \\ &= \pi + \frac{1}{2} \int^{2\pi}_{0} \cos(2mx) ~ dx \end{align*}
            $$

            If $m = 0$, then

            $$
            \int^{2\pi}_{0} \cos^2(2mx) ~ dx = \int^{2\pi}_{0} \cos^2(0) ~ dx = \int^{2\pi}_{0} 1 ~ dx = 2\pi
            $$

            and therefore

            $$
            \int^{2\pi}_{0} \cos^2(mx) ~ dx = \pi + \frac{1}{2} (2\pi) = 2\pi
            $$

            If $m \neq 0$, then substitution can be used to find an antiderivative of $f(x) = \cos(2mx)$. Using the substitution $u = 2mx$,

            $$
            \int \cos(2mx) ~ dx = \int \dfrac{1}{2m} \cos(u) ~ du = \sin(u) + c = \sin(2mx) + c
            $$

            By the fundamental theorem, part 2,

            $$
            \begin{align*} \int^{2\pi}_{0} \cos(2mx) ~ dx &= \left[ \frac{1}{2m} \sin(2mx) \right]^{2\pi}_{0} \\ &= \left( \frac{1}{2m} \sin(4m\pi) - \frac{1}{2m} \sin(0) \right) \\ &= \frac{1}{2m} ( 0 - 0 ) \\ &= 0 \end{align*}
            $$

            It follows that, if $m \neq 0$, then

            $$
            \int^{2\pi}_{0} \cos^2(2mx) ~ dx = \pi + \frac{1}{2} (0) = \pi
            $$

            as desired.

    9.  There is no solution provided for this question.

    10. <!-- -->

        a.  We can verify this integral formula by differentiating the right hand side. By the chain rule,

            $$
            \begin{align*} \dfrac{d}{dx} \Big( F\big(g(x)\big) + c \Big) &= \dfrac{d}{dx} \Big( F\big(g(x)\big) \Big) + \dfrac{d}{dx} (c) \\ &= F'\big(g(x)\big) g'(x) \end{align*}
            $$

            and hence $\displaystyle \int F'\Big(g(x)\Big) g'(x) ~ dx = F\Big(g(x)\Big) + c$ as desired.

        b.  Since $F$ is an antiderivative of $F'$, $\displaystyle \int F'(u) ~ du = F(u) + c$ by the definiton of the indefinite integral.

        c.  Starting from the left-hand side of the equation,

            $$
            \begin{align*} \int f\big(g(x)\big) g'(x) ~ dx &= \int F'\big(g(x)\big) g'(x) ~ dx & & F' = f \text{ by assumption} \\ &= F\big(g(x)\big) + c & & \text{by part a)} \\ &= F(u) + c & & \text{by substituting } u = g(x) \\ &= \int F'(u) ~ du & & \text{by part b)} \\ &= \int f(u) ~ du & & \text{as } F' = f \end{align*}
            $$

            we see that it equals the right-hand side, thus proving the original statement.
