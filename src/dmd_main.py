import os
import numpy as np
import matplotlib.pyplot as plt
from numpy.linalg import svd, eig, pinv, norm

def generate_data(nx=80, ny=80, nt=60):
    x = np.linspace(-10, 10, nx)
    y = np.linspace(-10, 10, ny)
    t = np.linspace(0, 6, nt)
    Xg, Yg = np.meshgrid(x, y)

    mode1 = np.sin(Xg) * np.cos(Yg)
    mode2 = np.cos(2 * Xg) * np.sin(Yg)

    snapshots = []
    for ti in t:
        field = mode1 * np.exp(0.12 * ti) + mode2 * np.exp(-0.08 * ti) * np.cos(2 * ti)
        snapshots.append(field.flatten())

    snapshots = np.array(snapshots).T
    return x, y, t, snapshots

def dmd(X, rank):
    X1 = X[:, :-1]
    X2 = X[:, 1:]

    U, S, Vh = svd(X1, full_matrices=False)

    Ur = U[:, :rank]
    Sr = np.diag(S[:rank])
    Vr = Vh.conj().T[:, :rank]

    Atilde = Ur.conj().T @ X2 @ Vr @ pinv(Sr)
    eigvals, W = eig(Atilde)
    Phi = X2 @ Vr @ pinv(Sr) @ W

    return eigvals, Phi

def reconstruct(Phi, eigvals, x0, t):
    b = pinv(Phi) @ x0
    dt = t[1] - t[0]
    omega = np.log(eigvals) / dt

    time_dynamics = np.zeros((len(eigvals), len(t)), dtype=complex)
    for i, ti in enumerate(t):
        time_dynamics[:, i] = b * np.exp(omega * ti)

    return (Phi @ time_dynamics).real

def save_image(img, title, path):
    plt.figure(figsize=(6, 5))
    plt.imshow(img, origin="lower", aspect="auto")
    plt.title(title)
    plt.colorbar()
    plt.tight_layout()
    plt.savefig(path, dpi=300)
    plt.close()

def main():
    root = os.path.dirname(os.path.dirname(__file__))
    results = os.path.join(root, "results")
    os.makedirs(results, exist_ok=True)

    x, y, t, X = generate_data()
    nx = len(x)
    ny = len(y)

    print("Snapshot matrix shape:", X.shape)
    print("Rows = spatial points, columns = time snapshots")

    rank = 2
    eigvals, Phi = dmd(X, rank)
    Xrec = reconstruct(Phi, eigvals, X[:, 0], t)

    print("\nDMD eigenvalues:")
    print(eigvals)

    rel_error = norm(X - Xrec) / norm(X)
    print("\nRelative reconstruction error:", rel_error)

    idx = 20
    original = X[:, idx].reshape(ny, nx)
    reconstructed = Xrec[:, idx].reshape(ny, nx)
    error_img = np.abs(original - reconstructed)

    save_image(original, "Original Snapshot", os.path.join(results, "original_snapshot.png"))
    save_image(reconstructed, "DMD Reconstructed Snapshot", os.path.join(results, "dmd_reconstructed_snapshot.png"))
    save_image(error_img, "Absolute Reconstruction Error", os.path.join(results, "reconstruction_error.png"))

    theta = np.linspace(0, 2*np.pi, 300)
    plt.figure(figsize=(6, 6))
    plt.plot(np.cos(theta), np.sin(theta), "--", label="Unit circle")
    plt.scatter(eigvals.real, eigvals.imag, label="DMD eigenvalues")
    plt.xlabel("Real")
    plt.ylabel("Imaginary")
    plt.title("DMD Eigenvalues")
    plt.axis("equal")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(results, "dmd_eigenvalues.png"), dpi=300)
    plt.close()

    for i in range(rank):
        mode = Phi[:, i].real.reshape(ny, nx)
        save_image(mode, f"DMD Mode {i+1}", os.path.join(results, f"dmd_mode_{i+1}.png"))

    print("\nRank comparison:")
    for r in [1, 2, 3, 5, 10]:
        ev, ph = dmd(X, r)
        xr = reconstruct(ph, ev, X[:, 0], t)
        err = norm(X - xr) / norm(X)
        print(f"Rank {r}: relative error = {err}")

    print("\nDone. Check the results folder.")

if __name__ == "__main__":
    main()
