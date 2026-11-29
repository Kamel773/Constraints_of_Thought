from cadquery import Assembly, Color
from cadquery import cq

# Create a sketch of a long rectangle
rect = cq.Workplane("XY").rect(0.848067, 0.197368)

# Replace the ends of the rectangle with two circles
sketch = (cq.Workplane("XY")
           .moveTo(-0.424034, -0.098684)
           .circle(0.078891).moveTo(0.424034, -0.098684)
           .circle(0.098313))

# Extrude this sketch to form the basic shape of the wrench
wrench = sketch.extrude(0.1)

# Create two circular holes within the two circular ends of this object
hole1 = cq.Workplane("XY").moveTo(-0.424034, 0)
hole1 = hole1.circle(0.0473685).extrude(-0.05)
hole2 = cq.Workplane("XY").moveTo(0.424034, 0)
hole2 = hole2.circle(0.0473685).extrude(-0.05)

# Subtract the holes from the wrench
result = wrench - hole1 - hole2

# Save the output as STL file
result.val().exportStl("ToT.stl")