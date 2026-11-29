import cadquery as cq

# Step 1: Sketch base rectangle (0.75 x 0.5)
length = 0.75
width = 0.5
height = 0.375
semicircle_diameter = 0.5357
semicircle_radius = semicircle_diameter / 2

# Create main block
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 3: Sketch semicircle on one of the longer (0.75) sides
# Place the semicircle centered along the length, flat edge coincident with the side face
# Let's choose the front face (along +Y direction)
# The center of the semicircle should be at (0, width/2, height/2) in the YZ plane
# But we project onto the face, so we work in local face coordinates

# Select the front (+Y) face
face = result.faces("+Y")

# Create the semicircle sketch
# The center of the semicircle is at the middle of the face in X (length), and at Y=width/2
# The semicircle's flat edge (diameter) will be coincident with the rectangle's side.
# We draw the semicircle in the face's local coordinates, so center is at (0,0)
# The flat edge should be at the bottom of the sketch

semicircle_sketch = (
    face.workplane(centerOption="CenterOfBoundBox")
    .center(0, 0)  # Centered along X
    .moveTo(0, -semicircle_radius)
    .threePointArc((semicircle_radius, 0), (0, semicircle_radius))
    .threePointArc((-semicircle_radius, 0), (0, -semicircle_radius))
    .close()
)

# Step 4: Cut the semicircle through the entire width of the block
# Since the face is on +Y, we cut inward (negative Y), depth=width
result = semicircle_sketch.cutBlind(-width)

# Export the result
result.val().exportStl("Const.stl")