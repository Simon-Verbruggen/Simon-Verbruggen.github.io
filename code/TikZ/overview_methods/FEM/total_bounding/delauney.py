import gmsh
from scipy import interpolate
import numpy as np
import matplotlib.pyplot as plt
import os

gmsh.initialize()
gmsh.model.add("domain")

# ------------------------------------------------------------------
# Parameters
# ------------------------------------------------------------------
N_points = 500
N_points_gmsh = 25
gmsh_density = 3.0        # mesh size at the domain boundary (unchanged)
box_margin = 1.4          # distance between domain and bounding box
box_density = 1.1         # mesh size at the box corners (larger => coarser far away)
show_gui = True

# ------------------------------------------------------------------
# Smooth domain (unchanged)
# ------------------------------------------------------------------
points = np.array([
    (1.5,-0.1), (2.2,0.8), (2.4,1.8), (2.0,2.6), (1.2,2.3), (0.2,2.3),
    (-1.0,2.6), (-2.1,2.2), (-2.5,1.0), (-1.7,-0.2), (-0.0,-0.6)
])
points = np.vstack([points, points[0]])

subdivide = N_points // N_points_gmsh
tck, u = interpolate.splprep(points.T, s=0, per=True)
unew = np.linspace(0, 1.0, N_points)
out = interpolate.splev(unew, tck)
x, y = out[0], out[1]

points_out_full = np.column_stack((x, y))
points_out = points_out_full[:-1][::subdivide]

plt.plot(x, y, 'b-')
plt.plot(points_out[:, 0], points_out[:, 1], 'ro')
plt.title("Main domain and its waypoints (red)")
plt.show()

# ------------------------------------------------------------------
# Bounding box (computed from the spline, so it always encloses the domain)
# ------------------------------------------------------------------
xmin, xmax = x.min() - box_margin, x.max() + box_margin
ymin, ymax = y.min() - box_margin, y.max() + box_margin

# ------------------------------------------------------------------
# Geometry: domain boundary
# ------------------------------------------------------------------
pts_dom = [gmsh.model.geo.addPoint(p[0], p[1], 0, gmsh_density) for p in points_out]

lines_dom = [gmsh.model.geo.addLine(pts_dom[i], pts_dom[(i + 1) % len(pts_dom)])
             for i in range(len(pts_dom))]

loop_dom = gmsh.model.geo.addCurveLoop(lines_dom)

# ------------------------------------------------------------------
# Geometry: bounding box
# ------------------------------------------------------------------
pb = [
    gmsh.model.geo.addPoint(xmin, ymin, 0, box_density),
    gmsh.model.geo.addPoint(xmax, ymin, 0, box_density),
    gmsh.model.geo.addPoint(xmax, ymax, 0, box_density),
    gmsh.model.geo.addPoint(xmin, ymax, 0, box_density),
]
lines_box = [gmsh.model.geo.addLine(pb[i], pb[(i + 1) % 4]) for i in range(4)]
loop_box = gmsh.model.geo.addCurveLoop(lines_box)

# ------------------------------------------------------------------
# Surfaces: interior, and exterior = box minus domain (domain loop is the hole)
# Both share the SAME line entities => conforming mesh on the interface.
# ------------------------------------------------------------------
surf_in = gmsh.model.geo.addPlaneSurface([loop_dom])
surf_out = gmsh.model.geo.addPlaneSurface([loop_box, loop_dom])

gmsh.model.geo.synchronize()

gmsh.model.addPhysicalGroup(2, [surf_in], name="interior")
gmsh.model.addPhysicalGroup(2, [surf_out], name="exterior")

gmsh.model.mesh.generate(2)

if show_gui:
    gmsh.fltk.run()

# ------------------------------------------------------------------
# Extract mesh
# ------------------------------------------------------------------
node_tags, node_coords, _ = gmsh.model.mesh.getNodes()
coords = node_coords.reshape(-1, 3)[:, :2]
tag_to_idx = {tag: i for i, tag in enumerate(node_tags)}


def surface_edges(surface_tag):
    """Unique edges (as index pairs into coords) of the triangles on one surface."""
    types, _, conns = gmsh.model.mesh.getElements(2, surface_tag)
    edges = set()
    for t, conn in zip(types, conns):
        if t == 2:  # linear triangles
            for tri in conn.reshape(-1, 3):
                a, b, c = (tag_to_idx[tag] for tag in tri)
                edges.add(tuple(sorted((a, b))))
                edges.add(tuple(sorted((b, c))))
                edges.add(tuple(sorted((c, a))))
    return edges


edges_in = surface_edges(surf_in)
edges_out = surface_edges(surf_out)

# ------------------------------------------------------------------
# Output paths
# ------------------------------------------------------------------
dir_path = os.path.dirname(os.path.abspath(__file__))
output_path_support = os.path.join(dir_path, "support_tex")
os.makedirs(output_path_support, exist_ok=True)

output_path = os.path.join(output_path_support, "mesh.tex")                  # interior (as before)
output_path_ext = os.path.join(output_path_support, "mesh_exterior.tex")     # NEW: exterior
output_path_box = os.path.join(output_path_support, "box.tex")               # NEW: box outline
parent_dir = os.path.dirname(os.path.dirname(dir_path))
output_path_BEM = os.path.join(parent_dir, "BEM", "total", "support_tex", "boundary.tex")

def write_edges(path, edges):
    with open(path, "w") as f:
        for i, j in edges:
            x1, y1 = coords[i]
            x2, y2 = coords[j]
            f.write(f"  \\draw ({x1:.5f},{y1:.5f}) -- ({x2:.5f},{y2:.5f});\n")


write_edges(output_path, edges_in)
write_edges(output_path_ext, edges_out)

with open(output_path_box, "w") as f:
    f.write(f"  \\draw ({xmin:.5f},{ymin:.5f}) rectangle ({xmax:.5f},{ymax:.5f});\n")

'''
with open(output_path_BEM, "w") as f:
    for px, py in points_out:
        f.write(f"  \\fill ({px:.5f},{py:.5f}) circle (\\CircleSize);\n")
'''

def draw(coordinates):
    return " -- ".join(f"({a:.4f},{b:.4f})" for a, b in coordinates)

print(f"interior edges: {len(edges_in)}, exterior edges: {len(edges_out)}")
print(f"box: x in [{xmin:.3f},{xmax:.3f}], y in [{ymin:.3f},{ymax:.3f}]")

gmsh.finalize()