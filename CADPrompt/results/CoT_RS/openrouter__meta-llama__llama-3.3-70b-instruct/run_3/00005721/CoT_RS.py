from cadquery import cq

# Create a new CadQuery workplane
workplane = cq.Workplane('XY').polyline([(0, -0.365565), (1.5, -0.365565), (0.75, 0.73113)]).close().extrude(0.00472)

# Save the model to an STL file
workplane.val().exportStl("CoT_RS.stl")