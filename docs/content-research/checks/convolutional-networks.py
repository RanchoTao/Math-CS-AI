"""Check the CNN lesson, every exercise, and finite differences using exact arithmetic."""

from fractions import Fraction
from itertools import product


def output_length(length, kernel, stride=1, padding=0, dilation=1):
    return (length + 2 * padding - 1 - (kernel - 1) * dilation) // stride + 1


def correlate(signal, kernel, stride=1, padding=0, dilation=1):
    count = output_length(len(signal), len(kernel), stride, padding, dilation)
    values = []
    for output in range(count):
        response = 0
        for offset, weight in enumerate(kernel):
            position = output * stride - padding + offset * dilation
            if 0 <= position < len(signal):
                response += signal[position] * weight
        values.append(response)
    return values


def receptive_width(layers):
    width = step = 1
    for kernel, stride, _, dilation in layers:
        width += (kernel - 1) * dilation * step
        step *= stride
    return width, step


def dependencies(output, layers, input_length=None):
    lengths = None
    if input_length is not None:
        lengths = [input_length]
        for layer in layers:
            lengths.append(output_length(lengths[-1], *layer))
        if not 0 <= output < lengths[-1]:
            raise ValueError('invalid output index')
    positions = {output}
    for level in range(len(layers) - 1, -1, -1):
        kernel, stride, padding, dilation = layers[level]
        positions = {location * stride - padding + offset * dilation
                     for location in positions for offset in range(kernel)}
        if lengths is not None:
            positions = {i for i in positions if 0 <= i < lengths[level]}
    return positions


def axis_parameters(kernel_h, kernel_w, in_channels, out_channels, bias=True):
    return (kernel_h * kernel_w * in_channels + int(bias)) * out_channels


def gradient(x, w, upstream):
    grad_x, grad_w = [0] * len(x), [0] * len(w)
    for i, g in enumerate(upstream):
        for j, weight in enumerate(w):
            grad_x[i + j] += g * weight
            grad_w[j] += g * x[i + j]
    return grad_x, grad_w


def difference(function, arguments):
    epsilon = Fraction(1, 10000)
    estimates = []
    for i in range(len(arguments)):
        plus, minus = list(arguments), list(arguments)
        plus[i] += epsilon
        minus[i] -= epsilon
        estimates.append((function(plus) - function(minus)) / (2 * epsilon))
    return estimates


def main():
    layers = [(3, 2, 1, 1), (3, 1, 0, 1)]
    lengths = output_length(11, *layers[0]), output_length(6, *layers[1])
    focus = sorted(dependencies(2, layers, 11))
    assert lengths == (6, 4) and receptive_width(layers) == (7, 2)
    assert focus == list(range(3, 10))
    assert len(dependencies(2, layers)) == 7
    print('Lesson example:', lengths, receptive_width(layers), focus)

    choices = [(k, s, p, d) for k, s, p, d in product((1, 2, 3), (1, 2), (0, 1), (1, 2))]
    checked = 0
    for pair in product(choices, repeat=2):
        width, step = receptive_width(pair)
        zero = dependencies(0, pair)
        one = dependencies(1, pair)
        assert max(zero) - min(zero) + 1 == width
        assert {i + step for i in zero} == one
        checked += 1
    assert checked == 576
    print('Lesson derivation:', checked, 'nominal chains checked')

    signal, kernel = [2, 1, 0, 3], [1, -2]
    correlation = correlate(signal, kernel)
    flipped = correlate(signal, kernel[::-1])
    assert correlation == [0, 1, -6] and flipped == [-3, -2, 3]
    print('CN-E01:', correlation, flipped)

    height_width = output_length(9, 3, 2, 1), output_length(8, 2, 1, 0)
    assert height_width == (5, 7)
    print('CN-E02:', height_width)

    params = axis_parameters(3, 3, 3, 8)
    assert params == 224
    print('CN-E03:', params, 'independent of input area')

    windows = [[2, -1], [0, 3]]
    kernels = [[1, 2], [-1, 4]]
    contributions = [correlate(window, weight)[0] for window, weight in zip(windows, kernels)]
    biased = sum(contributions) - 2
    assert contributions == [0, 12] and biased == 10
    print('CN-E04:', contributions, biased)

    dilated = [(3, 2, 0, 1), (3, 1, 0, 2)]
    actual = dependencies(0, dilated, 11)
    assert actual == {0, 1, 2, 4, 5, 6, 8, 9, 10}
    assert receptive_width(dilated) == (11, 2) and len(actual) == 9
    print('CN-E05:', sorted(actual), receptive_width(dilated), 'with holes', sorted(set(range(11)) - actual))

    x = [4, 1, 2]
    padded, valid = correlate(x, [1] * 3, padding=1), correlate(x, [1] * 3)
    assert padded == [5, 7, 3] and valid == [7]
    print('CN-E06:', padded, valid)

    window = [1, 4, 2, -3]
    maximum, mean = max(window), Fraction(sum(window), len(window))
    argmax = window.index(maximum)
    max_grad = [8 if i == argmax else 0 for i in range(len(window))]
    mean_grad = [Fraction(8, len(window))] * len(window)
    assert (maximum, mean) == (4, 1) and max_grad == [0, 8, 0, 0] and mean_grad == [2] * 4
    print('CN-E07:', maximum, mean, max_grad, mean_grad)

    counts = axis_parameters(5, 5, 4, 4, False), 2 * axis_parameters(3, 3, 4, 4, False)
    wide = receptive_width([(5, 1, 2, 1)])
    stacked = receptive_width([(3, 1, 1, 1)] * 2)
    assert counts == (400, 288) and wide == stacked == (5, 1)
    print('CN-E08:', counts, wide, stacked)

    shortcut = (1, 8, output_length(8, 1, 2), output_length(8, 1, 2))
    assert shortcut == (1, 8, 4, 4) and axis_parameters(1, 1, 4, 8, False) == 32
    print('CN-E09:', shortcut, '32 weights')

    x, w, grad_out = [1, 2, -1], [2, -1], [3, -2]
    y = correlate(x, w)
    grad_x, grad_w = gradient(x, w, grad_out)
    assert y == [0, 5] and grad_x == [6, -7, 2] and grad_w == [-1, 8]

    def loss(signal, weights):
        return sum(value * g for value, g in zip(correlate(signal, weights), grad_out))

    nx = difference(lambda signal: loss(signal, w), x)
    nw = difference(lambda weights: loss(x, weights), w)
    assert nx == grad_x and nw == grad_w
    print('CN-E10:', y, 'loss', loss(x, w), grad_w, grad_x, 'exact finite-difference match')

    outputs = [correlate([int(i == 2 + shift) for i in range(7)], [1], stride=2) for shift in range(3)]
    assert outputs == [[0, 1, 0, 0], [0, 0, 0, 0], [0, 0, 1, 0]]
    print('CN-E11:', outputs)

    sample = [int(i == 5) for i in range(9)], [int(i == 6) for i in range(9)]
    dilation_shapes = [output_length(9, 3, 1, d, d) for d in (1, 2)]
    widths = [receptive_width([(3, 1, d, d)])[0] for d in (1, 2)]
    responses = [[correlate(signal, [1] * 3, padding=d, dilation=d)[4] for signal in sample]
                 for d in (1, 2)]
    assert dilation_shapes == [9, 9] and widths == [3, 5] and responses == [[1, 0], [0, 1]]
    assert axis_parameters(1, 3, 1, 1, False) == 3
    print('CN-E12:', dilation_shapes, widths, responses, '3 weights each')

    border = sorted(dependencies(0, layers, 11))
    assert border == list(range(0, 6)) and len(border) < receptive_width(layers)[0]
    print('Project:', 'border', border, 'interior', focus, 'gradient errors all zero for the toy loss')


if __name__ == '__main__':
    main()
