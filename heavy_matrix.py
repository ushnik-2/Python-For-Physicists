import numpy as np
import time

N = 12000
ITER = 50

#print(f"Running heavy computation with matrix size {N}x{N}")

start_time = time.time()

A = np.random.rand(N, N)
B = np.random.rand(N, N)


A = A + np.eye(N) * 0.01

print("Matrices created...")

X = np.random.rand(N, 1)

for i in range(ITER):
    X = np.tanh(A @ X + B @ X)
    
    if i % 10 == 0:
        print(f"Iteration {i} completed")
        
print("Solving large linear system...")

solution = np.linalg.solve(A, X)


print("Computing eigenvalues...")

eigenvalues = np.linalg.eigvals(A)

end_time = time.time()

print("\n Computation complete")
print("Sample output:", solution[:5])
print("Max eigenvalue:", np.max(eigenvalues))
print(f"Total time: {end_time - start_time:.2f} seconds")
