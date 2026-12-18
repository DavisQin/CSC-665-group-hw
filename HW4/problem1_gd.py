import numpy as np

X = np.array([[1, -4, 0], 
              [1, -1, 1], 
              [1, 0, -1],
              [1, 2, 1], 
              [1, 3, 0], 
              [1, 6, -1]], dtype=float)
y = np.array([-1, 1, -1, 1, 1, -1])


def train_gd(initial_lr=0.1, tolerance=1e-5, max_iterations=2000000):
    w = np.zeros(3)
    for t in range(max_iterations):
        margins = y * (X @ w)
        # Zero subgradient at margin == 1.
        active = margins < 1
        gradient = -(X[active].T @ y[active]) / len(y)
        lr = initial_lr / np.sqrt(t + 1)
        new_w = w - lr * gradient
        change = np.max(np.abs(new_w - w))
        w = new_w
        if change < tolerance:
            return w, t + 1, change, True
    return w, max_iterations, change, False


def report(name, w):
    scores = X @ w
    predictions = np.where(scores >= 0, 1, -1)
    error = np.mean(predictions != y)
    loss = np.mean(np.maximum(0, 1 - y * scores))
    print(f'{name} weights: {w}')
    print(f'{name} predictions: {predictions}')
    print(f'{name} training error: {error:.2%}')
    print(f'{name} mean hinge loss: {loss:.6f}')


if __name__ == '__main__':
    w, iterations, change, stopped = train_gd()
    print(f'Iterations: {iterations}')
    print(f'Maximum weight change: {change:.8g}')
    print(f'Tolerance reached: {stopped}')
    report('GD', w)
    report('SGD', np.array([-0.1, -0.1, 0.4]))