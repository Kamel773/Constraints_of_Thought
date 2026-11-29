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

result = (
    cq.Workplane("XY")
    .rect(base_width, base_length)
    .extrude(base_thickness)
)

walls = (
    cq.Workplane("XY")
    .workplane(offset=base_thickness)
    .rect(wall_outer_width, wall_outer_length)
    .rect(wall_inner_width, wall_inner_length)
    .extrude(wall_height)
)

result = result.union(walls)

# Select the vertical inside edges of the walls created by the inner rectangle.
# These are vertical edges on the wall inside at (\pm wall_inner_width/2, \pm wall_inner_length/2) positions.
# We'll select edges parallel to Z at those X/Y positions.
inside_x = wall_inner_width / 2
inside_y = wall_inner_length / 2

def is_inside_vertical_edge(edge):
    p = edge.Center().toTuple()
    x, y, z = p
    # Must be vertical
    if abs(edge.tangentAt(0.5).z) < 0.99:
        return False
    # Must be near inside rectangle corners for both X and Y
    tol = 1e-5
    return (abs(abs(x) - inside_x) < tol) and (abs(abs(y) - inside_y) < tol)

edges_to_fillet = [e for e in result.edges("<Z").vals() if is_inside_vertical_edge(e)]

if edges_to_fillet:
    result = result.edges(lambda e: e in edges_to_fillet).fillet(corner_radius)

final_x = (base_length / 2) - 0.030417
final_y = (base_width / 2) - 0.030417 + 0.001564
final_z = (base_thickness + wall_height) / 2
result = result.translate((final_x, final_y, final_z))

result.val().exportStl("MCTS_with_Const.stl")
