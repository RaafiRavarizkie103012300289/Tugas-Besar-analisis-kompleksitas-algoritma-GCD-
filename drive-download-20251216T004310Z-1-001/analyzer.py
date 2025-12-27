import numpy as np
from gcd_iterative import GCDIterative
from gcd_recursive import GCDRecursive

class AlgorithmAnalyzer:
    def __init__(self):
        self.iterative = GCDIterative()
        self.recursive = GCDRecursive()
        self.results = None
    
    def run_comparison(self, test_cases, progress_callback=None):
        self.results = {
            "sizes": [],
            "iterative_times": [],
            "recursive_times": [],
            "iterative_operations": [],
            "recursive_operations": []
        }
        total = len(test_cases)
        for i, (a, b) in enumerate(test_cases):
            n = max(a, b)
            self.results["sizes"].append(n)
            
            self.iterative.reset_operation_count()
            t_iter = self.iterative.measure_execution_time(a, b, 1000)
            self.iterative.calculate(a, b)
            op_iter = self.iterative.get_operation_count()
            self.results["iterative_times"].append(t_iter * 1e6)
            self.results["iterative_operations"].append(op_iter)
            
            self.recursive.reset_operation_count()
            t_rec = self.recursive.measure_execution_time(a, b, 1000)
            self.recursive.calculate(a, b)
            op_rec = self.recursive.get_operation_count()
            self.results["recursive_times"].append(t_rec * 1e6)
            self.results["recursive_operations"].append(op_rec)
            
            if progress_callback:
                progress_callback((i + 1) / total * 100)
        
        return self.results
    
    def get_statistics(self):
        if not self.results:
            return None
        
        return {
            "iterative": {
                "avg_time": np.mean(self.results["iterative_times"]),
                "min_time": np.min(self.results["iterative_times"]),
                "max_time": np.max(self.results["iterative_times"]),
                "avg_ops": np.mean(self.results["iterative_operations"]),
            },
            "recursive": {
                "avg_time": np.mean(self.results["recursive_times"]),
                "min_time": np.min(self.results["recursive_times"]),
                "max_time": np.max(self.results["recursive_times"]),
                "avg_ops": np.mean(self.results["recursive_operations"]),
            },
            "complexity": "O(log n)"
        }
    
    @staticmethod
    def get_example_case():
        return {
            "title": "Membagi Kue",
            "desc": "Ada 24 kue coklat dan 36 kue vanilla. Ingin dibagi ke dalam paket yang sama banyak",
            "a": 24,
            "b": 36,
            "solution": "GCD(24, 36) = 12\nHasil: 12 paket\n(2 coklat + 3 vanilla per paket)",
            "explanation": "Untuk membagi barang ke dalam paket yang sama, cari GCD untuk menentukan jumlah paket maksimal."
        }