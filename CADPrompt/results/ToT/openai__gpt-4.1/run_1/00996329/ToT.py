import cadquery as cq

# Dimensions
width = 0.333333          # x-axis (thickness of bracket arm)
height = 0.083333         # y-axis (vertical arm height)
length = 0.666667         # z-axis (horizontal arm length = 0.75 - height)

arm_thickness = height    # Both arms of L have the same thickness as the bracket height

# Start with a 2D sketch of the "L" shape
l_sketch = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(0, height + length)
    .lineTo(arm_thickness, height + length)
    .lineTo(arm_thickness, height)
    .lineTo(width, height)
    .lineTo(width, 0)
    .close()
)

# Extrude the 2D L-sketch to create the bracket
bracket = l_sketch.extrude(width)

# Export as STL
bracket.val().exportStl("ToT.stl")