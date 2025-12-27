import time


class GCDRecursive:

    def __init__(self):
        self.operation_count = 0

    def calculate(self, a, b):
        self.operation_count = 0
        return self._gcd(a, b)

    def _gcd(self, a, b):
        self.operation_count += 1

        if b == 0:
            return a
        return self._gcd(b, a % b)

    def get_operation_count(self):
        return self.operation_count

    def reset_operation_count(self):
        self.operation_count = 0

    def measure_execution_time(self, a, b, iterations=1000):
        start = time.perf_counter()
        for _ in range(iterations):
            self.calculate(a, b)
        end = time.perf_counter()
        return (end - start) / iterations
