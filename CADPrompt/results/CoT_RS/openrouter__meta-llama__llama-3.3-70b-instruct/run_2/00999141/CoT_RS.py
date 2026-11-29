from cadquery import cq

# Create a new CadQuery assembly
plate = cq.Workplane("XY").moveTo(0.314051 + 0.009237, 0.361000).lineTo(0.314051 + 0.009237 -0.120078, 0).lineTo(-0.314051 + 0.009237 -0.120078, 0).lineTo(-0.314051 + 0.009237, 0.361000).close().extrude(0.011084).translate((-0.018474, 0, 0))

# Save the plate to an STL file
plate.val().exportStl("CoT_RS.stl")