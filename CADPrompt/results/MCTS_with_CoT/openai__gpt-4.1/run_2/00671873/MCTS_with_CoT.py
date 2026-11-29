import cadquery as cq

base_length = 0.75
base_height = 0.284211
width = 0.658737
step_length = 0.347368
step_height = 0.135789

wp = cq.Workplane("XY")
profile = (
    wp.moveTo(0, 0)
    .lineTo(base_length, 0)
    .lineTo(base_length, base_height)
    .lineTo(base_length - step_length, base_height)
    .lineTo(base_length - step_length, base_height + step_height)
    .lineTo(0, base_height + step_height)
    .close()
)
solid = profile.extrude(width)

step_y = base_height
step_x1 = base_length - step_length
step_x2 = base_length

def is_step_edge(e):
    verts = list(e.Vertices())
    if len(verts) != 2:
        return False
    coords = [(v.X, v.Y, v.Z) for v in verts]
    y_vals = [v[1] for v in coords]
    # The step vertical edges are at x = step_x1 or step_x2, and range from z = step_y to z = step_y + step_height
    x_vals = [v[0] for v in coords]
    z_vals = [v[2] for v in coords]
    # Check vertical edges at the step faces
    is_vert = abs(x_vals[0] - x_vals[1]) < 1e-6 and abs(z_vals[0] - z_vals[1]) > 1e-6
    is_at_step = (abs(x_vals[0] - step_x1) < 1e-6 or abs(x_vals[0] - step_x2) < 1e-6)
    min_z = min(z_vals)
    max_z = max(z_vals)
    is_step_range = abs(min_z - step_y) < 1e-6 and abs(max_z - (step_y + step_height)) < 1e-6
    return is_vert and is_at_step and is_step_range

# Select edges actually present before fillet
edges_for_fillet = solid.edges().filter(is_step_edge).vals()

if edges_for_fillet:
    solid = solid.edges(cq.Selection(edges_for_fillet)).fillet(0.02)

solid.val().exportStl("MCTS_with_CoT.stl")