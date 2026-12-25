---
tags:
  - general-math
---
partial fractions is the process of *breaking* a complicated fraction into a sum of simpler ones
it has many applications as is used in: integration, solving differential equations, and getting the inverse of a transform *(e.g. inverse Laplace)*

$$
\frac{3x+5}{(x+1)(x+3)} \quad\Longrightarrow\quad \frac{1}{x+1} + \frac{2}{x+3}
$$

it's basically the *reverse* of adding fractions with a common denominator

# Before you start

the technique is applied on a rational function $\dfrac{N(x)}{D(x)}$ and has 2 requirements:

1. **proper fraction**: the degree of $N(x)$ must be *less than* the degree of $D(x)$
2. **factored denominator**: $D(x)$ must be factored as much as possible

if the fraction is *improper* (degree of $N \ge$ degree of $D$), do **polynomial long division** first
you'll get a polynomial plus a proper fraction, then apply partial fractions only on the proper part

# The 4 cases
each factor in the denominator gives a specific form of terms, depending on its type:

## 1. Distinct linear factors
for each factor $(x-a)$ that appears once:
$$
\frac{N(x)}{(x-a)(x-b)} = \frac{A}{x-a} + \frac{B}{x-b}
$$

## 2. Repeated linear factors
a factor $(x-a)^n$ gives $n$ terms, *one for every power* from 1 up to $n$:
$$
\frac{N(x)}{(x-a)^3} = \frac{A}{x-a} + \frac{B}{(x-a)^2} + \frac{C}{(x-a)^3}
$$

## 3. Irreducible quadratic factors
an *irreducible* quadratic is one that can't be factored into real linear factors *(e.g. $x^2+1$, $x^2+x+1$)*
it gets a **linear numerator**:
$$
\frac{N(x)}{(x-a)(x^2+bx+c)} = \frac{A}{x-a} + \frac{Bx+C}{x^2+bx+c}
$$
## 4. Repeated irreducible quadratic factors
same idea as case 2, one term for every power:
$$
\frac{N(x)}{(x^2+1)^2} = \frac{Ax+B}{x^2+1} + \frac{Cx+D}{(x^2+1)^2}
$$

# Finding the constants

there are 3 ways, and they can be mixed together:

## Method 1: Cover-up (for distinct linear factors)
the fastest way for case 1:
1. pick a factor $(x-a)$
2. *cover it up* (remove it) from the original fraction
3. substitute $x = a$ in whatever is left, that's the constant of this factor

*for the repeated case, this only works for the **highest power** term*

## Method 2: Plug in values
multiply both sides by the full denominator to get rid of the fractions, then substitute *convenient values* of $x$
- the roots of the denominator make most terms vanish
- for the remaining constants use any easy value *(e.g. $x = 0, 1, -1$)*

## Method 3: Compare coefficients
multiply both sides by the denominator, expand, then equate the coefficients of the same powers of $x$ on both sides
gives a system of linear equations in the constants

> [!tip] Tip
> a good workflow is to get as many constants as possible using **cover-up**, then use **plug in values** or **compare coefficients** for the rest
> after you finish, plug in any value of $x$ in both sides to check your answer

# Examples

> [!example]- Example 1: distinct linear factors
> 
> $$
> \frac{3x+5}{(x+1)(x+3)}
> $$
> 
> the form is:
> $$
> \frac{3x+5}{(x+1)(x+3)} = \frac{A}{x+1} + \frac{B}{x+3}
> $$
> 
> using **cover-up**:
> - for $A$: cover $(x+1)$ and put $x=-1$
> $$
> A = \frac{3x+5}{x+3} = \frac{3(-1)+5}{(-1)+3} = \frac{2}{2} = 1
> $$
> - for $B$: cover $(x+3)$ and put $x=-3$
> $$
> B = \frac{3x+5}{x+1} = \frac{3(-3)+5}{(-3)+1} = \frac{-4}{-2} = 2
> $$
> 
> result:
> $$
> \frac{3x+5}{(x+1)(x+3)} = \frac{1}{x+1} + \frac{2}{x+3}
> $$

> [!example]- Example 2: repeated linear factor
> 
> $$
> \frac{3x^2+7x+1}{x(x+1)^2}
> $$
> 
> the form is:
> $$
> \frac{3x^2+7x+1}{x(x+1)^2} = \frac{A}{x} + \frac{B}{x+1} + \frac{C}{(x+1)^2}
> $$
> 
> multiplying both sides by $x(x+1)^2$:
> $$
> 3x^2+7x+1 = A(x+1)^2 + Bx(x+1) + Cx
> $$
> 
> ### cover-up
> - $A$ *(put $x=0$)*: $\quad A = \dfrac{1}{(1)^2} = 1$
> - $C$ *(put $x=-1$, highest power term)*: $\quad C = \dfrac{3-7+1}{-1} = 3$
> 
> ### plug in a value for the rest
> put $x = 1$ in the equation above:
> $$
> 3+7+1 = A(4) + B(2) + C
> $$
> $$
> 11 = 4 + 2B + 3 \quad\Rightarrow\quad B = 2
> $$
> 
> result:
> $$
> \frac{3x^2+7x+1}{x(x+1)^2} = \frac{1}{x} + \frac{2}{x+1} + \frac{3}{(x+1)^2}
> $$

> [!example]- Example 3: irreducible quadratic factor
> 
> $$
> \frac{2x^2+3x+3}{(x+1)(x^2+1)}
> $$
> 
> $x^2+1$ is irreducible, so the form is:
> $$
> \frac{2x^2+3x+3}{(x+1)(x^2+1)} = \frac{A}{x+1} + \frac{Bx+C}{x^2+1}
> $$
> 
> multiplying both sides by $(x+1)(x^2+1)$:
> $$
> 2x^2+3x+3 = A(x^2+1) + (Bx+C)(x+1)
> $$
> 
> - $A$ *(cover-up, $x=-1$)*: $\quad A = \dfrac{2-3+3}{(-1)^2+1} = \dfrac{2}{2} = 1$
> 
> ### compare coefficients
> - $x^2$ terms: $\quad 2 = A + B \quad\Rightarrow\quad B = 1$
> - constant terms: $\quad 3 = A + C \quad\Rightarrow\quad C = 2$
> 
> result:
> $$
> \frac{2x^2+3x+3}{(x+1)(x^2+1)} = \frac{1}{x+1} + \frac{x+2}{x^2+1}
> $$

> [!example]- Example 4: improper fraction
> 
> $$
> \frac{x^2+1}{x^2-1}
> $$
> 
> degrees are equal, so it's *improper*, we divide first:
> $$
> \frac{x^2+1}{x^2-1} = 1 + \frac{2}{x^2-1}
> $$
> 
> now factor the denominator of the remainder $x^2-1 = (x-1)(x+1)$:
> $$
> \frac{2}{(x-1)(x+1)} = \frac{A}{x-1} + \frac{B}{x+1}
> $$
> 
> using cover-up:
> $$
> A = \frac{2}{1+1} = 1 \qquad B = \frac{2}{-1-1} = -1
> $$
> 
> result:
> $$
> \frac{x^2+1}{x^2-1} = 1 + \frac{1}{x-1} - \frac{1}{x+1}
> $$


## common mistakes
- forgetting the long division when the fraction is improper
- skipping the lower powers of a repeated factor *(e.g. writing only $\frac{A}{(x-1)^2}$)*
- using a constant instead of $Bx+C$ over a quadratic
- using cover-up on a repeated factor for anything other than the highest power
- not factoring the denominator completely before starting

