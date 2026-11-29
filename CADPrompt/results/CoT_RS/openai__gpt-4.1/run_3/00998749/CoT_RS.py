import cadquery as cq

# Dimensions
base_width = 0.440093
base_length = 0.143395
base_thickness = 0.143395
wall_height = 0.131228
wall_outer_width = base_width
wall_outer_length = base_length
wall_inner_width = 0.382387
wall_inner_length = 0.121321  # inner size < outer size
chamfer_radius = 0.017381

# Step 1: Base
box = cq.Workplane("XY").rect(base_width, base_length).extrude(base_thickness)

# Step 2: Extrude walls over the top face of the box
walls = (
    box.faces(">Z").workplane()
    .rect(wall_outer_width, wall_outer_length)
    .rect(wall_inner_width, wall_inner_length)
    .extrude(wall_height)
)

# Step 3: Select inner vertical edges for fillet (i.e., edges at the inner rectangle, vertical in Z)
# Get all edges of walls
edges = walls.edges()
# Filter for edges at the inner rectangle, vertical in Z (constant X/Y, Z runs 0 to wall_height)
inner_vertical_edges = edges.filter(
    lambda e: (
        # Vertical in Z
        abs(e.startPoint().x - e.endPoint().x) < 1e-7 and
        abs(e.startPoint().y - e.endPoint().y) < 1e-7 and
        abs(e.startPoint().z - e.endPoint().z) > 1e-7 and
        # Their X/Y location matches (approximately) the inner wall's rectangle
        abs(abs(e.startPoint().x) - wall_inner_width/2) < 1e-4 or abs(abs(e.startPoint().y) - wall_inner_length/2) < 1e-4
    )
)

# Apply fillet only if at least one edge is selected
if inner_vertical_edges.size() > 0:
    final_box = inner_vertical_edges.fillet(chamfer_radius)
else:
    final_box = walls  # fallback - no fillet applied

# Step 4: Translate to target center
final_length = base_length
final_width = base_width
final_height = base_thickness + wall_height

translate_x = final_length/2 - 0.030417
translate_y = final_width/2 - 0.030417 + 0.001564
translate_z = final_height/2

final_box = final_box.translate((translate_x, translate_y, translate_z))

# Export as STL
final_box.val().exportStl("CoT_RS.stl")
