class IdempotencyConflictException(Exception):
    pass


class IdempotencyAlreadyProcessed(Exception):
    pass