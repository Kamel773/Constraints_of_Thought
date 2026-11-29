import cadquery as cq

# Parameters
base_width = 0.440093
base_height = 0.143395  # This is the base's short side
base_thickness = 0.143395
wall_outer_width = base_width
wall_outer_height = base_height
wall_inner_width = 0.382387
wall_inner_height = 0.0721321  # Must be less than wall_outer_height
wall_height = 0.131228
inside_corner_radius = 0.017381

# Step 1: Create the base rectangle and extrude
base = (
    cq.Workplane("XY")
    .rect(base_width, base_height)
    .extrude(base_thickness)
)

# Step 2: Create the wall on top face with a cutout for the interior
# The wall is a rectangle with an internal rectangular cutout (makeHole)
walls = (
    cq.Workplane("XY")
    .workplane(offset=base_thickness)
    .rect(wall_outer_width, wall_outer_height)
    .rect(wall_inner_width, wall_inner_height)
    .extrude(wall_height)
)

# Step 3: Fillet the inside vertical edges of the walls
# We'll select the inner vertical edges by working with faces and edges
# No 'tag' argument available for rect(). Select by geometry.
walls_for_fillet = (
    cq.Workplane("XY")
    .workplane(offset=base_thickness)
    .rect(wall_outer_width, wall_outer_height)
    .rect(wall_inner_width, wall_inner_height)
    .extrude(wall_height)
)

# Select the inner vertical edges (inside wall, parallel to Z)
# One reliable way: find edges whose length is close to wall_height and which are internal
# We select faces that correspond to the interior wall, then select their vertical edges
inner_edges = (
    walls_for_fillet
    .edges("<Z")
    .filter(lambda e: abs(e.length() - wall_height) < 1e-5 and min(e.startPoint().toTuple()[0:2]) > -wall_inner_width/2 - 1e-4 and max(e.startPoint().toTuple()[0:2]) < wall_inner_width/2 + 1e-4)
)

# Fillet the selected edges
walls_fillet = inner_edges.fillet(inside_corner_radius)

# Step 4: Combine base and walls
box = base.union(walls_fillet)

# Step 5: Translate the box to the specified center
length = base_width
width = base_height
height = base_thickness + wall_height
translate_x = length / 2 - 0.030417
translate_y = width / 2 - 0.030417 + 0.001564
translate_z = height / 2
final_box = box.translate((translate_x, translate_y, translate_z))

# Export the result
final_box.val().exportStl("CoT.stl")
