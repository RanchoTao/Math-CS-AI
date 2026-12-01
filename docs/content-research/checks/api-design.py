"""Exercise the toy API contracts and both client fixtures with standard-library Python."""

from itertools import product


def prefix(ids, amount):
    if type(amount) is not int or not 0 <= amount <= len(ids):
        raise ValueError('amount')
    return ids[:amount]


def valid_item(body):
    identifier = body.get('id')
    stock = body.get('stock')
    return isinstance(identifier, str) and bool(identifier) and type(stock) is int and stock >= 0


old_fields = {200: ('id', 'stock'), 400: ('code',), 404: ('code',)}


def read_response(response, strict=False):
    status, body = response
    keys = old_fields[status]
    if strict and set(body) != set(keys):
        raise ValueError('unknown or missing keys')
    if status == 200 and not valid_item(body):
        raise ValueError('invalid item')
    if status != 200 and not isinstance(body.get('code'), str):
        raise ValueError('invalid error code')
    return status, tuple(body[key] for key in keys)


def fetch(item, added=False, add_error_message=False):
    if not item:
        return 400, {'code': 'BAD_REQUEST'}
    if item != 'A':
        body = {'code': 'ITEM_NOT_FOUND'}
        if add_error_message:
            body['message'] = 'Item not found'
        return 404, body
    body = {'id': 'A', 'stock': 4}
    if added:
        body['bins'] = 1
    return 200, body


def compatible(before, after, strict=False):
    try:
        return read_response(before, strict) == read_response(after, strict)
    except ValueError:
        return False


class Stock:
    def __init__(self):
        self.quantity = 0
        self.writes = 0
        self.cached = {}

    def increment(self, key, delta):
        if key in self.cached:
            original_delta, response = self.cached[key]
            return response if delta == original_delta else (409, None)
        self.quantity += delta
        self.writes += 1
        response = 201, self.quantity
        self.cached[key] = delta, response
        return response


def page(ids, size, cursor=None):
    available = [key for key in ids if cursor is None or key > cursor]
    selected = available[:size]
    next_cursor = selected[-1] if len(available) > size else None
    return selected, next_cursor


def main():
    example = []
    for strict in (False, True):
        statuses = []
        for item in ('A', 'Z'):
            before = fetch(item)
            after = fetch(item, added=True, add_error_message=True)
            statuses.append(compatible(before, after, strict))
        example.append(statuses)
    assert example == [[True, True], [False, False]]
    assert read_response(fetch('A', added=True)) == (200, ('A', 4))
    assert read_response(fetch('Z', add_error_message=True)) == (404, ('ITEM_NOT_FOUND',))
    print('Lesson example:', example, '(tolerant, strict)')

    original = ['a', 'b']
    assert prefix(original, 0) == [] and prefix(original, 2) == original
    assert prefix(original, 2) is not original
    try:
        prefix(original, 3)
    except ValueError:
        print('API-E01:', prefix(original, 0), prefix(original, 2), 'range error')
    else:
        raise AssertionError('range error missing')

    payloads = [{'id': 'A', 'stock': val} for val in (0, '0')]
    payloads += [{'id': 'A'}, {'id': 'A', 'stock': -1}, {'id': 'A', 'stock': True}]
    flags = list(map(valid_item, payloads))
    assert flags == [True, False, False, False, False]
    print('API-E02:', flags)

    before = fetch('A')
    variants = [{'id': 'A', 'stock': 4, 'priority': False},
                {'id': 'A', 'stock': '4'}, {'id': 'A', 'stock': 6}]
    compatibility = [compatible(before, (200, variant)) for variant in variants]
    assert compatibility == [True, False, False]
    assert read_response((200, variants[2])) == (200, ('A', 6))
    print('API-E03:', compatibility, 'last wire-compatible but observationally different')

    items = list('ABCDEFG')

    def list_items(limit=None, default=None):
        return items[:limit if limit is not None else default]

    full, limited = list_items(), list_items(default=3)
    assert full == items and limited == list_items(limit=3) == list('ABC')
    assert len(full) - len(limited) == 4 and len(full) == 7
    print('API-E04:', full, limited, len(full) - len(limited), 'missing')

    def replay(operation, times):
        quantity = 3
        for _ in range(times):
            quantity = operation(quantity)
        return quantity

    effects = [replay(operation, times)
               for operation, times in product((lambda _: 7, lambda q: q + 4), (1, 2))]
    assert effects == [7, 7, 7, 11]
    print('API-E05:', effects)

    service = Stock()
    codes, quantities = [], []
    for key, delta in [('K', 5), ('K', 5), ('K', 2), ('L', 2)]:
        code, _ = service.increment(key, delta)
        codes.append(code)
        quantities.append(service.quantity)
    assert codes == [201, 201, 409, 201] and quantities == [5, 5, 5, 7]
    assert service.increment('K', 5) == (201, 5) and service.quantity == 7
    print('API-E06:', quantities, codes, 'cached 5 and actual 7 may differ')

    def is_missing(status, payload):
        return status == 404 and payload.get('code') == 'NOT_FOUND'

    checks = [is_missing(status, {'code': 'NOT_FOUND', 'message': message})
              for status, message in ((404, 'Missing'), (404, 'Record not found'), (200, 'Missing'))]
    assert checks == [True, True, False]
    print('API-E07:', checks)

    ids = [2, 4, 7, 9, 11, 15, 20]
    cursor, pages = None, []
    while True:
        items_on_page, cursor = page(ids, 3, cursor)
        pages.append((items_on_page, cursor))
        if cursor is None:
            break
    assert pages == [([2, 4, 7], 7), ([9, 11, 15], 15), ([20], None)]
    assert [key for group, _ in pages for key in group] == ids
    print('API-E08:', pages)

    available, reserved = 4, 2
    v1 = {'stock': available}
    v2 = {'available': available, 'reserved': reserved, 'total': available + reserved}
    assert v1 == {'stock': 4} and v2 == {'available': 4, 'reserved': 2, 'total': 6}
    print('API-E09:', v1, v2)

    effects = []
    for retry_key in ('first', 'new'):
        service = Stock()
        service.increment('first', 2)
        retry = service.increment(retry_key, 2)
        effects.append((retry, service.quantity, service.writes))
    assert effects == [((201, 2), 2, 1), ((201, 4), 4, 2)]
    print('API-E10:', effects)

    requests = {13: 1, **{day: 0 for day in range(14, 21)}}
    earliest = next(day for day in range(14, 22)
                    if all(requests.get(previous) == 0 for previous in range(day - 7, day)))
    assert earliest == 21
    print('API-E11:', earliest)

    matrix = {(strict, request): compatible(fetch(request), fetch(request, added=True), strict)
              for strict, request in product((False, True), ('A', 'Z', ''))}
    assert len(matrix) == 6 and sum(matrix.values()) == 5
    assert [key for key, passed in matrix.items() if not passed] == [(True, 'A')]
    print('API-E12:', sum(matrix.values()), '/', len(matrix), 'strict client fails only on success')

    old_route_regressions = [compatible(fetch(item), fetch(item), strict) for strict, item in matrix]
    new_bins = read_response(fetch('A', added=True))
    assert all(old_route_regressions) and new_bins == (200, ('A', 4)) and fetch('A', added=True)[1]['bins'] == 1
    print('Project:', sum(old_route_regressions), 'old-route cells passed; new route contains bins=1')


if __name__ == '__main__':
    main()
