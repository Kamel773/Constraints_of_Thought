import cadquery as cq

# Dimensions
width = 0.440093       # X direction
length = 0.143395      # Y direction
base_thickness = 0.143395  # Z thickness of the base
wall_height = 0.131228     # Height of the walls
inner_width = 0.382387     # Inner X
inner_length = 0.721321    # Inner Y
fillet_radius = 0.017381

def is_inner_vertical_edge(edge):
    v1 = edge.Vertices()[0].toTuple()
    v2 = edge.Vertices()[1].toTuple()
    tol = 1e-5
    # Z direction is vertical; check both X/Y same, Z different
    if abs(v1[0] - v2[0]) < tol and abs(v1[1] - v2[1]) < tol and abs(v1[2] - v2[2]) > tol:
        cx, cy = abs(v1[0]), abs(v1[1])
        inner_x = inner_width / 2
        inner_y = inner_length / 2
        if abs(cx - inner_x) < tol and abs(cy - inner_y) < tol:
            return True
    return False

# Step 1: Create the base
box = (
    cq.Workplane('XY')
    .rect(width, length)
    .extrude(base_thickness)
)

# Step 2: Create the four walls
walls = (
    cq.Workplane('XY')
    .workplane(offset=base_thickness)
    .rect(width, length)
    .rect(inner_width, inner_length)
    .extrude(wall_height)
)

# Step 3: Fillet/chamfer the inner corners of the walls
# Use filter() method instead of passing the function directly
walls = walls.edges().filter(is_inner_vertical_edge).fillet(fillet_radius)

# Step 4: Combine base and walls
open_box = box.union(walls)

# Step 5: Translate to required center
trans_x = length/2 - 0.030417
trans_y = width/2 - 0.030417 + 0.001564
trans_z = (base_thickness + wall_height)/2
open_box = open_box.translate((trans_x, trans_y, trans_z))

# Export
open_box.val().exportStl("CoT_RS.stl")
