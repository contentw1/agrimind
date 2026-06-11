import pytest
import numpy as np
from agrimind.edge_layer import FeatureFusion


def test_feature_fusion():
    fusion = FeatureFusion()
    features = {
        "image": np.random.rand(512),
        "numeric": np.random.rand(128)
    }
    fused = fusion.fuse(features)
    assert fused.shape == (640,)
