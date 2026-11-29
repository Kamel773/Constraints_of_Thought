import cadquery as cq

# Dimensions from the request
base_width = 0.440093       # X direction
base_length = 0.143395      # Y direction
base_thickness = 0.143395   # Z thickness of base
wall_outer_width = base_width
wall_outer_length = base_length
wall_inner_width = 0.382387
wall_inner_length = 0.721321
wall_height = 0.131228
corner_radius = 0.017381

# 1. Create the base
result = (
    cq.Workplane("XY")
    .rect(base_width, base_length)
    .extrude(base_thickness)
)

# 2. Create the walls as a hollow extrusion on top of the base
# To ensure the inner rectangle is centered, we use the same center
walls = (
    cq.Workplane("XY")
    .workplane(offset=base_thickness)
    .rect(wall_outer_width, wall_outer_length)
    .rect(wall_inner_width, wall_inner_length)
    .extrude(wall_height)
)

# 3. Union walls with base
result = result.union(walls)

# 4. Fillet the inside vertical edges of wall (where wall_inner rectangle is)
# These are the 4 vertical edges at (\pm wall_inner_width/2, \pm wall_inner_length/2)
# at top of base, going up wall_height
inside_x = wall_inner_width / 2
inside_y = wall_inner_length / 2

tol = 1e-5

def is_inside_vertical_edge(edge):
    p1 = edge.startPoint().toTuple()
    p2 = edge.endPoint().toTuple()
    # Must be vertical (Z changes, X/Y constant)
    if abs(p1[0] - p2[0]) > tol or abs(p1[1] - p2[1]) > tol:
        return False
    # X and Y near inside rectangle corners
    x = p1[0]
    y = p1[1]
    return (
        abs(abs(x) - inside_x) < tol and
        abs(abs(y) - inside_y) < tol
    )

edges_to_fillet = [e for e in result.edges("<Z").vals() if is_inside_vertical_edge(e)]

if edges_to_fillet:
    result = result.edges(lambda e: e in edges_to_fillet).fillet(corner_radius)

# 5. Translate to requested center
# The request says: (length/2 - 0.030417, width/2 - 0.030417 + 0.001564, height/2)
final_x = (base_length / 2) - 0.030417
final_y = (base_width / 2) - 0.030417 + 0.001564
final_z = (base_thickness + wall_height) / 2
result = result.translate((final_x, final_y, final_z))

# 6. Export
result.val().exportStl("MCTS_with_Const.stl")
