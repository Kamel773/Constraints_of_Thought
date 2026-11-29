import cadquery as cq

# Parameters
base_width = 0.440093
base_length = 0.143395  # NOTE: description uses length/width interchangeably
base_depth = 0.143395
outer_wall_width = base_width
outer_wall_length = base_length
inner_wall_width = 0.382387
inner_wall_length = 0.721321
wall_height = 0.131228
fillet_radius = 0.017381

# Step 1: Sketch base rectangle (XY plane, centered at origin)
base = (
    cq.Workplane("XY")
    .rect(base_width, base_length, centered=True)
    .extrude(base_depth)
)

# Step 2: Ensure inner wall is smaller than outer in both dimensions
if inner_wall_width > outer_wall_width:
    inner_wall_width, outer_wall_width = outer_wall_width, inner_wall_width
if inner_wall_length > outer_wall_length:
    inner_wall_length, outer_wall_length = outer_wall_length, inner_wall_length

# Step 3: Make outer and inner extrusions separately
outer = (
    base.faces(">Z")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(outer_wall_width, outer_wall_length, centered=True)
    .extrude(wall_height)
)

inner = (
    base.faces(">Z")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(inner_wall_width, inner_wall_length, centered=True)
    .extrude(wall_height)
)

walls = outer.cut(inner)

# Step 4: Fillet vertical inside edges at inner cutout
# We'll select the vertical edges (|Z) where x or y matches the inner rectangle (corners of the inner cutout)
tol = 1e-6

# Select vertical edges at the inner cutout
def is_vertical_inner_edge(e):
    sp = e.startPoint()
    ep = e.endPoint()
    inner_x = abs(sp.x) >= (inner_wall_width/2 - tol) or abs(ep.x) >= (inner_wall_width/2 - tol)
    inner_y = abs(sp.y) >= (inner_wall_length/2 - tol) or abs(ep.y) >= (inner_wall_length/2 - tol)
    outer_x = abs(sp.x) >= (outer_wall_width/2 - tol) or abs(ep.x) >= (outer_wall_width/2 - tol)
    outer_y = abs(sp.y) >= (outer_wall_length/2 - tol) or abs(ep.y) >= (outer_wall_length/2 - tol)
    return (inner_x or inner_y) and not (outer_x or outer_y)

# Apply fillet to the selected inner vertical edges
walls = walls.edges("|Z").filter(is_vertical_inner_edge).fillet(fillet_radius)

# Step 5: Combine base and walls
box = base.union(walls)

# Step 6: Translate to center at specified offset
x_offset = (base_length / 2) - 0.030417
y_offset = (base_width / 2) - 0.030417 + 0.001564
z_offset = (base_depth + wall_height) / 2
final_box = box.translate((x_offset, y_offset, z_offset))

# Export STL
final_box.val().exportStl("Const.stl")