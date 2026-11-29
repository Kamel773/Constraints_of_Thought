from cadquery import cq

cq = cq

# Create a new CADQuery assembly
plate = cq.Workplane("XY").moveTo(0.314051 + 0.009237, 0).lineTo(0.314051 + 0.009237 + 0.120078, 0).lineTo(0.120078 + 0.009237 + 0.120078, 0.722001).lineTo(-0.120078 + 0.009237, 0.722001).close().extrude(0.011084).translate((-0.018474, 0, 0))

# Export the plate as an STL file
plate.val().exportStl("ToT.stl")