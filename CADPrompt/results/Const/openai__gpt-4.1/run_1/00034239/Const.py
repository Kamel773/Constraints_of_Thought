import cadquery as cq

# Parameters
total_length = 1.5
width = 1.2
height = 0.15
center_hole_diameter = 0.675
small_hole_diameter = 0.1968
edge_offset = 0.033

# Step 1: Create the base rectangular prism
base = cq.Workplane("XY").box(total_length, width, height)

# Step 2: Locate center of top face for central hole
center_x = 0  # box is centered at origin in CadQuery
center_y = 0
center_z = height / 2

# Step 3: Cut the large central hole
# Correction: 'centerOption' should be 'CenterOfMass' or 'Center'. Valid values are 'CenterOfMass', 'ProjectedOrigin', 'Center'.
# Use 'centerOfMass' -> 'CenterOfMass'
base = base.faces(">Z").workplane(centerOption="CenterOfMass").hole(center_hole_diameter)

# Step 4: Compute positions for the two small holes
# Since the box is centered at origin, X runs from -total_length/2 to +total_length/2
left_hole_x = -total_length / 2 + edge_offset + small_hole_diameter / 2
right_hole_x = total_length / 2 - edge_offset - small_hole_diameter / 2
y_pos = 0  # centered in Y

# Step 5: Cut the two small holes on the left and right sides
base = base.faces(">Z").workplane(centerOption="CenterOfMass") \
    .pushPoints([(left_hole_x, y_pos), (right_hole_x, y_pos)]) \
    .hole(small_hole_diameter)

# Export the result
base.val().exportStl("Const.stl")