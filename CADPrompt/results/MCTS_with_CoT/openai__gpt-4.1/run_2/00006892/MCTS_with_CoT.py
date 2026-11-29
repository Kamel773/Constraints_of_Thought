import cadquery as cq

# Dimensions
length = 1.5
width = 0.52105
height = 0.15789
semi_diameter = 1.701232

# Step 1: Create the rectangular prism
prism = cq.Workplane('XY').box(length, width, height)

# Step 2: Sketch a semi-circle on the center of one long side face (positive X face)
# The face center is at (length/2, 0, 0)
# The semi-circle will be centered on the face, extending above and below the face
semi_center_y = 0  # Centered along width
semi_center_z = 0  # Centered along height
semi_center_offset_x = length / 2 + 0.0001  # Slightly offset to ensure selection

# Select the +X face
semi_face = prism.faces(">X")

# Draw the semi-circle profile
semi_sketch = (
    semi_face.workplane(centerOption="CenterOfBoundBox")
    .center(0, 0)
    .moveTo(0, -semi_diameter/2)
    .threePointArc((semi_diameter/2, 0), (0, semi_diameter/2))
    .lineTo(0, -semi_diameter/2)
    .close()
)

# Step 3: Cut the semi-circle through the full height of the prism
result = semi_sketch.cutBlind(-width)

# Export the result
result.val().exportStl("MCTS_with_CoT.stl")