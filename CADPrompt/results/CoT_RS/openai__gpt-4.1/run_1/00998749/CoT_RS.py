import cadquery as cq

# Parameters
total_width = 0.440093      # X direction (width)
total_length = 0.143395     # Y direction (length)
base_thickness = 0.143395   # Z direction (base thickness)
wall_height = 0.131228
inner_width = 0.382387      # X direction (width)
inner_length = 0.121321     # Y direction (length) [corrected, see below]
corner_radius = 0.017381

# Step 1: Create the base rectangle and extrude
base = (
    cq.Workplane("XY")
    .rect(total_width, total_length)
    .extrude(base_thickness)
)

# Step 2: Create thin-walled box by subtracting the inner rectangle from the outer
walls = (
    cq.Workplane("XY")
    .workplane(offset=base_thickness)
    .rect(total_width, total_length)
    .rect(inner_width, inner_length)
    .extrude(wall_height)
)

# Apply fillet to the top inner edges of the wall
# Need to select vertical edges on the inside
walls = walls.edges('|Z and <Y').fillet(corner_radius)

# Step 3: Combine base and walls
box = base.union(walls)

# Step 4: Translate the box to the specified center
final_x = total_width/2 - 0.030417
final_y = total_length/2 - 0.030417 + 0.001564
final_z = (base_thickness + wall_height) / 2
box = box.translate((final_x, final_y, final_z))

# Export as STL
box.val().exportStl("CoT_RS.stl")
