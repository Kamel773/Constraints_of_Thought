from cadquery import cadquery as cq

# Create a new CadQuery assembly
assy = cq.Assembly()

# Create a sketch of the rectangle
rect = cq.Workplane("XY").rect(0.25, 0.75).extrude(0.02)

# Draw two small circles on one end of the rectangle
_cyl1 = cq.Workplane("XY").moveTo(0.1, 0.35).circle(0.035).extrude(0.04)
_cyl2 = cq.Workplane("XY").moveTo(0.1, 0.4).circle(0.035).extrude(0.04)

# Combine the rectangle and the two cylinders
result = rect.union(_cyl1).union(_cyl2)

# Save the result to an STL file
result.val().exportStl("CoT.stl")