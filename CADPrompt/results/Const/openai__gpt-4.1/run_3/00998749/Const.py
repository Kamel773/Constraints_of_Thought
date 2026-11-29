import cadquery as cq

# Parameters
base_width = 0.440093
base_length = 0.143395  # Interpreted as Y direction (height)
base_depth = 0.143395
wall_outer_width = base_width
wall_outer_length = base_length
wall_inner_width = 0.382387
wall_inner_length = 0.121321
wall_thickness = (wall_outer_width - wall_inner_width) / 2
wall_height = 0.131228
fillet_radius = 0.017381

# Step 1: Sketch base rectangle
base = (
    cq.Workplane("XY")
    .rect(base_width, base_length)
    .extrude(base_depth)
)

# Step 2: On top face, sketch wall profile (outer minus inner rectangle)
wall_sketch = (
    base.faces("+Z")
    .workplane()
    .rect(wall_outer_width, wall_outer_length)
    .rect(wall_inner_width, wall_inner_length)
    .extrude(wall_height, combine=False)
)
# The above creates two solids: outer and inner. Subtract inner from outer to get annular wall.
outer = wall_sketch.objects[0]
inner = wall_sketch.objects[1]
wall = outer.cut(inner)

# Apply fillet to the edges of the inner rectangle (the inside vertical edges)
# These are the shortest edges in the wall solid (4 vertical inner corners).
wall = wall.edges("<Z").sortByLength()[0:4].fillet(fillet_radius)

# Step 3: Combine base and wall
box = base.union(wall)

# Step 4: Translate to the specified center
translate_x = 0.721321 / 2 - 0.030417
translate_y = 0.440093 / 2 - 0.030417 + 0.001564
translate_z = (base_depth + wall_height) / 2
final_box = box.translate((translate_x, translate_y, translate_z))

# Export
final_box.val().exportStl("Const.stl")