import cadquery as cq

# Step 1: Sketch the parallelogram base profile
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

# Step 2: Extrude the parallelogram upward
height = 0.425326
solid = parallelogram_sketch.extrude(height)

# Step 3 & 4: Draw a square (rectangle) on the top face and cut it through the solid
square_width = 0.306589
square_height = 0.25874

# The bug: cq.Workplane(obj=solid) creates a blank workplane, not attached to the solid's stack.
# The correct approach is to continue from the result of the extrusion.
# Use solid.faces("+Z") to get the top face, create a workplane there, draw the rectangle, and cut through.

result = (
    solid
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .rect(square_width, square_height, centered=True)
    .cutBlind(-height)
)

# Export to STL
result.val().exportStl("Const.stl")