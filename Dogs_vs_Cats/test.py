import matplotlib.pyplot as plt

p = [1, 2, 5, 10, 20]
T = [4.00, 2.05, 0.85, 0.45, 0.27]

T1 = T[0]
S = [T1 / t for t in T]
E = [S[i] / p[i] for i in range(len(p))]

# Przyśpieszenie
plt.figure()
plt.plot(p, S, marker='o')
plt.xlabel("Liczba procesów")
plt.ylabel("Przyśpieszenie S(p)")
plt.title("Przyśpieszenie programu MPI")
plt.grid()
plt.show()

# Efektywność
plt.figure()
plt.plot(p, E, marker='o')
plt.xlabel("Liczba procesów")
plt.ylabel("Efektywność E(p)")
plt.title("Efektywność programu MPI")
plt.ylim(0, 1.05)
plt.grid()
plt.show()