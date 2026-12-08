import os
import numpy as np
import cv2
from skimage import feature
from skimage.feature import graycomatrix, graycoprops
from sklearn.base import BaseEstimator, TransformerMixin
from joblib import Parallel, delayed
import hashlib
import json
import logging
from . import logger_setter
from . import constants
from datetime import datetime


class extract_features(BaseEstimator, TransformerMixin):
    def __init__(
        self,
        cache_dir=constants.FEATURES_CACHE_DIR, 
        hog_pixels_per_cell=(8, 8), 
        hog_cells_per_block=(2, 2), 
        hog_orientations=16, 
        lbp_P=8, 
        lbp_Rs=(1, 2),
        lbp_grid_size=(2, 2),
        color_hist_bins=(8, 8, 8),
        glcm_distances=(1, 2, 3, 4),
        glcm_angles=(0, np.pi / 4, np.pi / 2, 3 * np.pi / 4),
        glcm_levels=32,
        color_moment_space='HSV',
        n_jobs=1
        ):
        logger_setter.set_logger(log_dir=constants.LOG_DIR, 
                                 log_name=f"feature_extractor/{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}",
                                 log_level=logging.INFO)
        self.hog_pixels_per_cell = hog_pixels_per_cell
        self.hog_cells_per_block = hog_cells_per_block
        self.hog_orientations = hog_orientations
        self.lbp_P = lbp_P
        self.lbp_Rs = lbp_Rs
        self.lbp_grid_size = lbp_grid_size
        self.color_hist_bins = color_hist_bins
        self.glcm_distances = glcm_distances
        self.glcm_angles = glcm_angles
        self.glcm_levels = glcm_levels
        self.color_moment_space = color_moment_space
        self.cache_dir = cache_dir
        self.n_jobs = n_jobs
        logging.debug(
            "Initialized extract_features with parameters: "
            f"hog_pixels_per_cell={hog_pixels_per_cell}, hog_cells_per_block={hog_cells_per_block}, "
            f"hog_orientations={hog_orientations}, lbp_P={lbp_P}, lbp_Rs={lbp_Rs}, "
            f"lbp_grid_size={lbp_grid_size}, color_hist_bins={color_hist_bins}, "
            f"glcm_distances={glcm_distances}, glcm_angles={glcm_angles}, glcm_levels={glcm_levels}, "
            f"color_moment_space={color_moment_space}, cache_dir='{cache_dir}', n_jobs={n_jobs}"
        )
    
    def _extract_HOG(self, img, pixels_per_cell, cells_per_block, orientations):
        hog_features = feature.hog(
            img,
            pixels_per_cell=pixels_per_cell,
            cells_per_block=cells_per_block,
            orientations=orientations,
            visualize=False,
            feature_vector=True,
            transform_sqrt=True,
            block_norm='L2-Hys'
        )
        return hog_features
    
    def _extract_LBP(self, img, P, Rs, grid_size):
        h, w = img.shape[:2]
        cell_h, cell_w = h // grid_size[0], w // grid_size[1]
        lbp_features_list = []
        for R in Rs:
            lbp = feature.local_binary_pattern(
                img,
                P=P,
                R=R,
                method='uniform'
            )
            for i in range(grid_size[0]):
                for j in range(grid_size[1]):
                    y1, y2 = i * cell_h, (i + 1) * cell_h
                    x1, x2 = j * cell_w, (j + 1) * cell_w
                    region_lbp = lbp[y1:y2, x1:x2]
                    (hist, _) = np.histogram(region_lbp.ravel(), bins = P+2, range=(0, P + 2))
                    hist = hist.astype("float")
                    lbp_features_list.append(hist / (hist.sum() + 1e-7))
        lbp_features = np.hstack(lbp_features_list)
        return lbp_features

    def _extract_color_histogram(self, img, bins):
        
        h_hist = cv2.calcHist([img], [0], None, [bins[0]], [0, 180])
        s_hist = cv2.calcHist([img], [1], None, [bins[1]], [0, 256])
        v_hist = cv2.calcHist([img], [2], None, [bins[2]], [0, 256])
        
        cv2.normalize(h_hist, h_hist, alpha=0, beta=1, norm_type=cv2.NORM_MINMAX)
        cv2.normalize(s_hist, s_hist, alpha=0, beta=1, norm_type=cv2.NORM_MINMAX)
        cv2.normalize(v_hist, v_hist, alpha=0, beta=1, norm_type=cv2.NORM_MINMAX)
        
        feature_vector = np.concatenate([h_hist.flatten(), s_hist.flatten(), v_hist.flatten()])
        return feature_vector

    def _extract_GLCM(self, img_gray):
        levels = int(self.glcm_levels)
        scale = 256 / levels
        quantized = np.floor(img_gray / scale).astype(np.uint8)
        quantized = np.clip(quantized, 0, levels - 1)

        glcm = graycomatrix(
            quantized,
            distances=self.glcm_distances,
            angles=self.glcm_angles,
            levels=levels,
            symmetric=True,
            normed=True
        )

        props = []
        for prop in ('contrast', 'dissimilarity', 'homogeneity', 'energy', 'correlation', 'ASM'):
            props.extend(graycoprops(glcm, prop).ravel())
        return np.asarray(props, dtype=np.float32)

    def _extract_hu_moments(self, img_gray):
        hu = cv2.HuMoments(cv2.moments(img_gray)).flatten()
        hu = -np.sign(hu) * np.log10(np.abs(hu) + 1e-12)
        return hu.astype(np.float32)

    def _extract_color_moments(self, img_bgr):
        if self.color_moment_space.upper() == 'HSV':
            img = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)
        elif self.color_moment_space.upper() == 'LAB':
            img = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2LAB)
        else:
            img = img_bgr

        moments = []
        for channel_index in range(3):
            channel = img[:, :, channel_index].astype(np.float32).ravel()
            mean = channel.mean()
            std = channel.std()
            skew = np.mean(((channel - mean) / (std + 1e-7)) ** 3)
            moments.extend([mean, std, skew])
        return np.asarray(moments, dtype=np.float32)
    
    def _process_single_image(self, img_path):
        img = cv2.imread(img_path)
        if img is None:
            raise ValueError(f"Failed to load image: {img_path}. File may not exist or be corrupted.")
        
        if img.ndim == 2:
            img_bgr = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
            img_gray = img
        else:
            img_bgr = img
            img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        img_hsv_uint8 = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)
        
        hog_features = self._extract_HOG(
            img_gray, 
            pixels_per_cell=self.hog_pixels_per_cell, 
            cells_per_block=self.hog_cells_per_block, 
            orientations=self.hog_orientations
        )
        lbp_features = self._extract_LBP(
            img_gray, 
            P=self.lbp_P, 
            Rs=self.lbp_Rs,
            grid_size=self.lbp_grid_size
        )
        color_hist_features = self._extract_color_histogram(
            img_hsv_uint8, 
            bins=self.color_hist_bins
        )
        glcm_features = self._extract_GLCM(img_gray)
        hu_moments = self._extract_hu_moments(img_gray)
        color_moments = self._extract_color_moments(img_bgr)
        combined_features = np.concatenate((
            hog_features,
            lbp_features,
            color_hist_features,
            glcm_features,
            hu_moments,
            color_moments,
        ))
        return combined_features
    
    def fit(self, X, y=None):
        return self

    def transform(self, X):
        sample_data = []
        for img_path in X[::max(1, len(X)//42)]: 
            sample_data.append(img_path)
        data_hash = hashlib.md5(np.array(sample_data).tobytes()).hexdigest()[:12]
        
        self._paras = {
            "hog_pixels_per_cell": tuple(self.hog_pixels_per_cell) if isinstance(self.hog_pixels_per_cell, list) else self.hog_pixels_per_cell,
            "hog_cells_per_block": tuple(self.hog_cells_per_block) if isinstance(self.hog_cells_per_block, list) else self.hog_cells_per_block,
            "hog_orientations": int(self.hog_orientations),
            "lbp_P": int(self.lbp_P),
            "lbp_Rs": tuple(sorted(self.lbp_Rs)) if isinstance(self.lbp_Rs, list) else self.lbp_Rs,
            "lbp_grid_size": tuple(self.lbp_grid_size) if isinstance(self.lbp_grid_size, list) else self.lbp_grid_size,
            "color_hist_bins": tuple(self.color_hist_bins) if isinstance(self.color_hist_bins, list) else self.color_hist_bins,
            "glcm_distances": tuple(sorted(self.glcm_distances)) if isinstance(self.glcm_distances, list) else self.glcm_distances,
            "glcm_angles": tuple(self.glcm_angles) if isinstance(self.glcm_angles, list) else self.glcm_angles,
            "glcm_levels": int(self.glcm_levels),
            "color_moment_space": str(self.color_moment_space),
            "data_fingerprint": data_hash,
            "n_samples": len(X),
        }
        param_str = json.dumps(self._paras, sort_keys=True)
        self._cache_path = os.path.join(self.cache_dir, hashlib.md5(param_str.encode('utf-8')).hexdigest()[:12])
        if os.path.exists(f"{self._cache_path}.npz"):
            data = np.load(f"{self._cache_path}.npz")
            features = data['features']
            if features.shape[0] == len(X):
                logging.debug(f"Loaded cached features: {self._cache_path}.npz, samples={len(X)}")
                return features
            else:
                logging.warning(f"Warning: Cached features have {features.shape[0]} samples, but expected {len(X)}. Recomputing features. The _paras is: {self._paras}")
        logging.debug(f"Cache miss. Extracting features for {len(X)} images...")
        features = []
        features = Parallel(n_jobs=self.n_jobs, verbose=0)(
            delayed(self._process_single_image)(img_path) for img_path in X
        )
        features = np.array(features, dtype=np.float32)
        logging.debug(f"Feature extraction finished: samples={len(X)}, dim={features.shape[1]}")
        try:
            os.makedirs(self.cache_dir, exist_ok=True)
            np.savez(f"{self._cache_path}.npz", features=features)
            logging.debug(f"Saved feature cache: {self._cache_path}.npz")
        except Exception as e:
            logging.error(f"Error saving features: {e}")
        return features