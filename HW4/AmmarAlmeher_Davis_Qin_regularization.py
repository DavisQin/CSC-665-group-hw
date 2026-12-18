#------------------------------------
# Author: T. D. Devlin 
#-----------------------------------

import math
from math import sin, pi
from random import random
import matplotlib.pyplot as plt
from pathlib import Path


def f(x):
    return sin(pi * x)


def generate_training_examples(n=2):
    xs = [random() * 2 - 1 for _ in range(n)]
    return [(x, f(x)) for x in xs]


def fit_without_reg(examples):
    """Computes values of w0 and w1 that minimize the sum-of-squared-errors cost function

    Args:
    - examples: a list of two (x, y) tuples, where x is the feature and y is the label
    """
    w0 = 0
    w1 = 0
    ## BEGIN YOUR CODE ##

    (x1, y1), (x2, y2) = examples
    w1 = (y2 - y1) / (x2 - x1)
    w0 = y1 - w1 * x1

    ## END YOUR CODE ##
    return w0, w1


def fit_with_reg(examples, lambda_hp):
    """Computes values of w0 and w1 that minimize the regularized sum-of-squared-errors cost function

    Args:
    - examples: a list of two (x, y) tuples, where x is the feature and y is the label
    - lambda_hp: a float representing the value of the lambda hyperparameter; a larger value means more regularization
    """
    w0 = 0
    w1 = 0
    ## BEGIN YOUR CODE ##

    (x1, y1), (x2, y2) = examples

    eta = 0.05

    for i in range (1000):
        #calculate residuals
        e1 = y1 - (w0 + w1 * x1)
        e2 = y2 - (w0 + w1 * x2)

        #calculate gradients
        grad_w0 = -2 * (e1 + e2) + 2 * lambda_hp * w0
        grad_w1 = -2 * (e1 * x1 + e2 * x2) + 2 * lambda_hp * w1

        #update weights
        w0 = w0 - eta * grad_w0
        w1 = w1 - eta * grad_w1
    ## END YOUR CODE ##
    return (w0, w1)


def test_error(w0, w1):
    n = 100
    xs = [i/n for i in range(-n, n + 1)]
    return sum((w0 + w1 * x - f(x)) ** 2 for x in xs) / len(xs)


if __name__ == "__main__": 
    
    ## BEGIN YOUR SIMULATION CODE ##

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5), sharey=True)

    xs = [i/100 for i in range(-100, 101)]

    trials = 1000
    total_error_without_reg = 0
    total_error_with_reg = 0

    for _ in range(trials):
        examples = generate_training_examples()

        w0, w1 = fit_without_reg(examples)
        total_error_without_reg += test_error(w0, w1)

        ys = [w0 + w1 * x for x in xs]
        ax1.plot(xs, ys, color='blue', linewidth=0.5, alpha=0.05)

        w0, w1 = fit_with_reg(examples, lambda_hp=1)
        total_error_with_reg += test_error(w0, w1)

        ys = [w0 + w1 * x for x in xs]
        ax2.plot(xs, ys, color='blue', linewidth=0.5, alpha=0.05)

    avg_error_without_reg = total_error_without_reg / trials
    avg_error_with_reg = total_error_with_reg / trials

    print(f"Average test error without regularization: {avg_error_without_reg:.4f}")   
    print(f"Average test error with regularization: {avg_error_with_reg:.4f}")

    target_ys = [f(x) for x in xs]
    ax1.plot(xs, target_ys, color='red', linewidth=2)
    ax2.plot(xs, target_ys, color='red', linewidth=2)

    ax1.set_title("Without Regularization")
    ax2.set_title("With Regularization (Î»=1)")

    for ax in (ax1, ax2):
        ax.set_xlabel("x")
        ax.set_ylabel("y")
        ax.set_xlim(-1, 1)

    plt.tight_layout()
    plt.savefig(Path(__file__).with_name("regularization.png"), dpi=300)
    plt.show()