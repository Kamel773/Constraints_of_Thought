import cadquery as cq

# Box parameters
def mm(val):
    return val  # No unit conversion needed, dimensions are in units

base_width = 0.440093
base_height = 0.143395
base_depth = 0.143395  # Extrusion depth for the base

wall_height = 0.131228
inner_width = 0.382387
inner_length = 0.721321

chamfer_radius = 0.017381

# Step 1: Sketch base rectangle and extrude
base = (
    cq.Workplane("XY")
    .rect(base_width, base_height)
    .extrude(base_depth)
)

# Step 2: On top face, sketch the walls using two concentric rectangles
walls_sketch = (
    base.faces("+Z")
    .workplane()
    .rect(base_width, base_height)
    .rect(inner_length, inner_width, forConstruction=False)
)

# Step 3: Cut out the inner rectangle to leave the wall profile
# (If forConstruction=True was set, would need to cut, but since forConstruction=False, we get a closed profile for walls)
# Extrude walls upwards
walls = (
    walls_sketch
    .extrude(wall_height)
)

# Step 4: Chamfer the inside top corners of the walls
# To do this, select the inner top edges
# These are the four top edges of the inner rectangle
# We need to select edges that are on the top face (+Z) and are inside
box = (
    walls
    .edges("<Z and |Y")  # X-direction inner top edges
    .chamfer(chamfer_radius)
    .edges("<Z and |X")  # Y-direction inner top edges
    .chamfer(chamfer_radius)
)

# Step 5: Translate the box to the specified center position
# Final position: (length/2 - 0.030417, width/2 - 0.030417 + 0.001564, height/2)
# The 'length' and 'width' in the translation appear to refer to the base dimensions.
final_x = base_width / 2 - 0.030417
final_y = base_height / 2 - 0.030417 + 0.001564
final_z = (base_depth + wall_height) / 2

box = box.translate((final_x, final_y, final_z))

# Export as STL
box.val().exportStl("MCTS.stl")