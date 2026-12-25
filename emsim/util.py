import numpy as np

def extract_and_ravel(F: np.ndarray):
    assert len(F.shape) == 4

    return (
        F[0].ravel(),
        F[1].ravel(),
        F[2].ravel()
    )
