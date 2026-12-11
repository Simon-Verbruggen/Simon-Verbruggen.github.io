import gmsh
from scipy import interpolate
import numpy as np
import matplotlib.pyplot as plt
import os

gmsh.initialize()

gmsh.model.add("domain")


# define and plot the MainDomain (by way of waypoints)
points = np.array([
    (1.5,-0.1), (2.2,0.8), (2.4,1.8), (2.0,2.6), (1.2,2.3), (0.2,2.3), (-1.0,2.6), (-2.1,2.2), (-2.5,1.0), (-1.7,-0.2), (-0.0,-0.6)
])
points = np.vstack([points, points[0]])  # close the loop

# fit a splines representation
N_points = 500
N_points_gmsh = 25
offset=0
gmsh_density = 3.0
subdivide = N_points//N_points_gmsh
tck, u = interpolate.splprep(points.T, s=0, per=True)
unew = np.linspace(0, 1.0, N_points)
out = interpolate.splev(unew, tck)
x = out[0]
y = out[1]

# processing fitted points

points_out = np.column_stack((x, y))
points_out_full = points_out
points_out = points_out[:-1]
points_out = points_out[::subdivide]    # only take a specifiec amount of points for gmsh (controls density)

plt.plot(x, y, 'b-')             # smooth curve
plt.plot(points_out[:,0], points_out[:,1], 'ro')             # smooth curve
plt.title("Main domain and its waypoints (red)")
plt.show()


points = points[:-1]
print(points)
print(points_out)

points = points_out



points_gmsh = []

for point in points:
    point_gmsh = gmsh.model.geo.addPoint(point[0], point[1], 0, gmsh_density)
    points_gmsh.append(point_gmsh)

lines_gmsh = []

for index in range(len(points_gmsh)-1):
    line_gmsh = gmsh.model.geo.addLine(points_gmsh[index], points_gmsh[index+1])
    lines_gmsh.append(line_gmsh)

line_gmsh = gmsh.model.geo.addLine(points_gmsh[-1], points_gmsh[0])
lines_gmsh.append(line_gmsh)
# Geometry

loop = gmsh.model.geo.addCurveLoop(lines_gmsh)
surface = gmsh.model.geo.addPlaneSurface([loop])

gmsh.model.geo.synchronize()

gmsh.model.mesh.generate(2)

gmsh.fltk.run()      # visualize

# now extract coordinates and export to Tikz

node_tags, node_coords, _ = gmsh.model.mesh.getNodes()

coords = node_coords.reshape(-1, 3)[:, :2]  # x,y only

tag_to_idx = {tag: i for i, tag in enumerate(node_tags)}

types, element_tags, node_tags_per_element = gmsh.model.mesh.getElements(2)
for t, conn in zip(types, node_tags_per_element):
    print(t)

triangles = []

for t, conn in zip(types, node_tags_per_element):
    if t == 2:  # linear triangles
        tris = conn.reshape(-1, 3)

        for tri in tris:
            triangles.append(
                [tag_to_idx[tag] for tag in tri]
            )

edges = set()

for a, b, c in triangles:
    edges.add(tuple(sorted((a, b))))
    edges.add(tuple(sorted((b, c))))
    edges.add(tuple(sorted((c, a))))

dir_path = os.path.dirname(os.path.abspath(__file__))
output_path_support = os.path.join(dir_path, "support_tex")
# paths of the subdivided main domain (still together and separated, respectively)
output_path= os.path.join(output_path_support, "mesh.tex")
parent_dir = os.path.dirname(dir_path)
output_path_BEM = os.path.join(parent_dir,"0.0_BEM", "support_tex", "boundary.tex")
output_path_domain_draw = os.path.join(parent_dir, "example_domain_draw.tex")
output_path_domain_fill = os.path.join(parent_dir, "example_domain_fill.tex")

with open(output_path, "w") as f:
    for i, j in edges:
        x1, y1 = coords[i]
        x2, y2 = coords[j]

        print(
            f"\\draw ({x1:.5f},{y1:.5f}) -- ({x2:.5f},{y2:.5f});"
        )
        f.write(f"  \\draw ({x1:.5f},{y1:.5f}) -- ({x2:.5f},{y2:.5f});\n")

with open(output_path_BEM, "w") as f:
    for point in points_out:
        x1, y1 = point

        f.write(f"  \\fill ({x1:.5f},{y1:.5f}) circle (\CircleSize);\n")

def draw(coordinates):
    "parser for drawing (straight) lines: internal point main domain"
    path = " -- ".join(f"({x:.4f},{y:.4f})" for x, y in coordinates)
    return  path

with open(output_path_domain_draw, "w") as f:
    path = draw(points_out_full)
    f.write(f"  \\draw {path} -- cycle;\n")

with open(output_path_domain_fill, "w") as f:
    path = draw(points_out_full)
    f.write(f"  \\fill {path} -- cycle;\n")

gmsh.finalize()

