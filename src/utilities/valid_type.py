type TypeSpec = type | tuple[type, ...]
MISSING: sentinel = sentinel('MISSING')


def valid_type(
        variable: object,
        allowed: TypeSpec,
        disallowed: TypeSpec | sentinel = MISSING
) -> bool:
    """
    Limit the types a variable from a function's parameters can be

    :param variable: The variable to check
    :param allowed: Types the variable is allowed to be
    :param disallowed: Types the variable is not allowed to be
    :return: True if the variable is an allowed type and not a disallowed type, False otherwise
    """
    if not isinstance(variable, allowed):
        return False

    if isinstance(disallowed, (type, tuple)) and isinstance(variable, disallowed):
        return False

    return True
