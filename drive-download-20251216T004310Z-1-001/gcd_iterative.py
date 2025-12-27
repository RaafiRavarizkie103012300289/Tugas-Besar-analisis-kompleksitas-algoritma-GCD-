import time

class GCDIterative:
    
    def __init__(self):
        self.operation_count = 0
    
    def calculate(self, a, b):
 
        self.operation_count = 0
        
        while b != 0:
            self.operation_count += 1
            temp = b
            b = a % b
            a = temp
        
        return a
    
    def get_operation_count(self):
        return self.operation_count

    def reset_operation_count(self):
        self.operation_count = 0
    
    def measure_execution_time(self, a, b, iterations=1000):
        start_time = time.perf_counter()
        for _ in range(iterations):
            self.calculate(a, b)
        end_time = time.perf_counter()
        return (end_time - start_time) / iterations
