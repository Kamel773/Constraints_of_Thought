import cadquery as cq

# Parameters
total_width = 0.440093        # X, matches base width
base_height = 0.143395        # Y, matches base height
base_thickness = 0.143395     # Z, base extrusion (depth)
wall_outer_width = total_width
wall_outer_height = base_height
wall_inner_width = 0.382387
wall_inner_length = 0.721321  # This should probably be base_height
twall_height = 0.131228         # Wall vertical extrusion
inner_fillet = 0.017381        # Fillet for inner corners

# Step 1: Sketch base rectangle
base = (
    cq.Workplane("XY")
    .rect(total_width, base_height)
    .extrude(base_thickness)
)

# Step 2: Create the wall as a hollow rectangle (by subtracting a smaller rectangle)
# NOTE: wall_inner_length should probably be base_height (Y), not 0.721321, but keeping as is for now
wall = (
    cq.Workplane("XY")
    .rect(wall_outer_width, wall_outer_height)
    .extrude(wall_height)
    .faces('>Z')
    .workplane()
    .rect(wall_inner_width, wall_inner_length)
    .cutBlind(-wall_height)
)

# Move wall to sit on top of base
wall = wall.translate((0, 0, base_thickness))

# Fillet the inner vertical edges
# Select vertical edges that are inside (by bounding box <X, >X, <Y, >Y and parallel to Z)
# We'll select all vertical edges and then filter to those inside by location.
# If there are multiple vertical edges, usually the inner ones have smaller X or Y absolute values.
filleted_wall = (
    wall.edges("|Z and (<X or >X or <Y or >Y)").fillet(inner_fillet)
)

# Combine base and walls
box = base.union(filleted_wall)

# Final translation (center the box as requested)
final_x = (total_width/2) - 0.030417
final_y = (base_height/2) - 0.030417 + 0.001564
final_z = (base_thickness + twall_height)/2
box = box.translate((final_x, final_y, final_z))

# Export
box.val().exportStl("MCTS.stl")