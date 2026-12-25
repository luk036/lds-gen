from importlib.metadata import PackageNotFoundError, version

from lds_gen.lds import Circle, Disk, Halton, HaltonN, Sphere, Sphere3Hopf, VdCorput
from lds_gen.sphere_n import Sphere3, SphereN

try:
    dist_name = "lds-gen"
    __version__ = version(dist_name)
except PackageNotFoundError:  # pragma: no cover
    __version__ = "unknown"
finally:
    del version, PackageNotFoundError

__all__ = [
    "VdCorput",
    "Halton",
    "Circle",
    "Disk",
    "Sphere",
    "Sphere3Hopf",
    "HaltonN",
    "Sphere3",
    "SphereN",
    "__version__",
]
