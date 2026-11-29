from cadquery import cq

# Create a new CadQuery assembly
plate = cq.Workplane("XY").moveTo(0.314051, 0.361000).lineTo(0.314051 + 0.628103/2, 0).threePointArc((0.314051 + 0.628103/2 - 0.722001 * 0.342020, -0.722001), (0.314051 - 0.628103/2 + 0.722001 * 0.342020, -0.722001)).lineTo(0.314051 - 0.628103/2, 0).close().extrude(0.011084).translate((-0.018474, 0, 0))

# Save the result to an STL file
plate.val().exportStl("CoT_RS.stl")