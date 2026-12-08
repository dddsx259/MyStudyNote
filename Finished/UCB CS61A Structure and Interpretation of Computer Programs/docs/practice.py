def park(n): 
    """Yield the ways to park cars and motorcycles in n adjacent spots. 
    >>> sorted(park(1)) 
    ['%', '.'] 
    >>> sorted(park(2)) 
    ['%%', '%.', '.%', '..', '<>'] 
    >>> len(list(park(4)))  # some examples: '<><>', '.%%.', '%<>%', '%.<>' 
    29 
    """ 
    if n == 1:return ['.', '%']
    if n == 2:return ['%%', '%.', '.%', '..', '<>'] 
    return list(map(lambda s:'.'+s), park(n-1)) + list(map(lambda s:'.'+s))