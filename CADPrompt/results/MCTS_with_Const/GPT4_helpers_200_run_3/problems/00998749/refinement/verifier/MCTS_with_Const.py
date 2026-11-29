import cadquery as cq

base_width = 0.440093
base_length = 0.143395
base_thickness = 0.143395
wall_outer_width = base_width
wall_outer_length = base_length
wall_inner_width = 0.382387
wall_inner_length = 0.121321
wall_height = 0.131228
corner_radius = 0.017381

# Create the base
result = (
    cq.Workplane("XY")
    .rect(base_width, base_length)
    .extrude(base_thickness)
)

# Create the walls as a hollow extrusion (outer rectangle minus inner rectangle)
walls = (
    cq.Workplane("XY")
    .workplane(offset=base_thickness)
    .rect(wall_outer_width, wall_outer_length)
    .rect(wall_inner_width, wall_inner_length)
    .extrude(wall_height)
)

# Combine base and walls
result = result.union(walls)

# Select the vertical inside edges of the wall for filleting
inside_x = wall_inner_width / 2
inside_y = wall_inner_length / 2
tol = 1e-5
edges_to_fillet = []
for e in result.edges("<Z").vals():
    # Only consider vertical edges
    tang = e.tangentAt(0.5)
    if abs(tang.z) < 0.99:
        continue
    x, y, z = e.Center().toTuple()
    if abs(abs(x) - inside_x) < tol and abs(abs(y) - inside_y) < tol:
        edges_to_fillet.append(e)

if edges_to_fillet:
    result = result.edges(lambda e: e in edges_to_fillet).fillet(corner_radius)

# Final translation
final_x = (base_length / 2) - 0.030417
final_y = (base_width / 2) - 0.030417 + 0.001564
final_z = (base_thickness + wall_height) / 2
result = result.translate((final_x, final_y, final_z))

result.val().exportStl("MCTS_with_Const.stl")
