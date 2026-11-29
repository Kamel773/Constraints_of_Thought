import cadquery as cq

# Step 1: Define the 2D profile of the base parallelogram
parallelogram_pts = [
    (0.6147, 0),
    (1.500795, 0),
    (0.886095, 0.354438),
    (0, 0.354438)
]

parallelogram_sketch = (
    cq.Workplane("XY")
    .polyline(parallelogram_pts)
    .close()
)

# Step 2: Extrude the parallelogram to specified height
parallelogram_height = 0.425326
parallelogram_solid = parallelogram_sketch.extrude(parallelogram_height)

# Step 3: Create a square for the hole
square_width = 0.306589
square_height = 0.25874

# Step 4: Position the square centrally within the top face
# Find the center of the parallelogram's top face
# We'll work on the top face by selecting the largest face parallel to XY at max Z
faces = parallelogram_solid.faces("<Z")
top_face = faces.val()
top_center = top_face.Center()

# On the top face, center the rectangle
square_hole = (
    parallelogram_solid
    .faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .center(0, 0)
    .rect(square_width, square_height, centered=True)
    .cutBlind(-parallelogram_height)
)

# Resulting solid
result = square_hole

# Export as STL
result.val().exportStl("Const.stl")