import cadquery as cq

# Dimensions
g_base_width = 0.440093    # X direction (length)
g_base_height = 0.143395   # Y direction (width)
g_base_thickness = 0.143395  # Z direction (base thickness)
g_wall_height = 0.131228

g_inner_width = 0.382387    # X direction (length)
g_inner_height = 0.0721321   # Y direction (width)

g_corner_radius = 0.017381

g_translation_x = (g_base_width / 2) - 0.030417
g_translation_y = (g_base_height / 2) - 0.030417 + 0.001564
g_translation_z = (g_base_thickness + g_wall_height) / 2

# Step 1: Make the base
base = (
    cq.Workplane("XY")
    .rect(g_base_width, g_base_height)
    .extrude(g_base_thickness)
)

# Step 2: Make the wall as a 'frame' (Make a base, then cut a hole in it, then extrude it as a wall)
wall_frame = (
    cq.Workplane("XY")
    .rect(g_base_width, g_base_height)
    .rect(g_inner_width, g_inner_height)
    .extrude(g_wall_height)
)

# Hollow the wall by cutting out the inner rectangle
walls = (
    wall_frame
    .faces(">Z")
    .workplane()
    .rect(g_inner_width, g_inner_height)
    .cutBlind(-g_wall_height)
)

# Step 3: Add fillet to inner vertical edges (inside corners)
walls = (
    walls.edges('|Z and (<X or >X) and (<Y or >Y)').fillet(g_corner_radius)
)

# Step 4: Move walls up so they rest on top of the base
walls = walls.translate((0, 0, g_base_thickness))

# Step 5: Combine base and walls
box = base.union(walls)

# Step 6: Translate the box to the final position
final_box = box.translate((g_translation_x, g_translation_y, g_translation_z))

# Export to STL
final_box.val().exportStl("CoT.stl")
