import numpy as np
from scipy.stats import chi2


class DartStats:

    def __init__(self, darts_xy):

        self.throws = np.array(darts_xy)

        self.means = self.calculate_means()
        self.cov_matrix = self.calculate_cov_matrix()

    def calculate_means(self):
        return self.throws.mean(axis=0)

    def calculate_cov_matrix(self):
        return np.cov(self.throws.T)

    def get_confidence_ellipse(self, conf_level=0.95):

        chi2_val = chi2.ppf(conf_level, df=2)

        eig_vals, eig_vecs = np.linalg.eigh(self.cov_matrix)
        angle = np.degrees(np.arctan2(eig_vecs[1, 0], eig_vecs[0, 0]))

        width, height = 2 * np.sqrt(eig_vals * chi2_val)
        return self.means, width, height, angle
