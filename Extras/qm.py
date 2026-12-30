import numpy as np
import matplotlib.pyplot as plt

# --- Parameters (ℏ = 1) ---
gamma = 1.0                    # gyromagnetic ratio
B = np.array([0.0, 0.0, 1.0])  # magnetic field along z

# --- Pauli matrices ---
sx = np.array([[0, 1], [1, 0]], dtype=complex)
sy = np.array([[0, -1j], [1j, 0]], dtype=complex)
sz = np.array([[1, 0], [0, -1]], dtype=complex)

# --- Hamiltonian: H = -γ B·S = -(γ/2) B·σ ---
H = -0.5 * gamma * (B[0]*sx + B[1]*sy + B[2]*sz)

# --- Initial state: spin along +x ---
psi0 = np.array([1, 1], dtype=complex) / np.sqrt(2)

# --- Time evolution via eigendecomposition ---
t = np.linspace(0, 10, 500)
evals, evecs = np.linalg.eigh(H)          # H = V diag(E) V†
coeffs = evecs.conj().T @ psi0
psi_t = (evecs @ (np.exp(-1j * np.outer(evals, t)) * coeffs[:, None])).T

# --- Expectation values ---
Sx = 0.5 * np.einsum('ti,ij,tj->t', psi_t.conj(), sx, psi_t).real
Sy = 0.5 * np.einsum('ti,ij,tj->t', psi_t.conj(), sy, psi_t).real
Sz = 0.5 * np.einsum('ti,ij,tj->t', psi_t.conj(), sz, psi_t).real

# --- Check against the exact solution (field along z, spin starting along +x) ---
omega = gamma * B[2]                      # Larmor frequency
Sx_exact = 0.5 * np.cos(omega * t)
Sy_exact = -0.5 * np.sin(omega * t)
Sz_exact = np.zeros_like(t)
error = max(np.abs(Sx - Sx_exact).max(), np.abs(Sy - Sy_exact).max(), np.abs(Sz - Sz_exact).max())
print(f'Largest difference from the exact solution: {error:.1e}')

# --- Plot ---
plt.plot(t, Sx, label='⟨Sx⟩')
plt.plot(t, Sy, label='⟨Sy⟩')
plt.plot(t, Sz, label='⟨Sz⟩')
plt.plot(t, Sx_exact, 'k--', lw=1, label='exact')
plt.plot(t, Sy_exact, 'k--', lw=1)
plt.plot(t, Sz_exact, 'k--', lw=1)
plt.xlabel('time')
plt.ylabel('spin expectation value')
plt.title(r'Spin-1/2 precession in $\mathbf{B} = B\hat{z}$')
plt.legend(loc='upper right')
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig('spin_precession.png', dpi=150)
plt.show()
