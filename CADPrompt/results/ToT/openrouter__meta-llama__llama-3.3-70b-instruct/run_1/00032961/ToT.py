from cadquery import cq

# Create a new CADQuery assembly
assembly = cq.Assembly()

# Sketch a rectangle with semi-circular ends
plate = (cq.Workplane("XY")
            .rect(1.49973, 0.16071)
            .fillet(0.080357/2)
            .extrude(0.05357)
            )

# Create two holes near the center of the semi-circular ends
holes = (cq.Workplane("XY")
           .pushPoints([(0.374865, 0.080357/2), (0.374865, -0.080357/2)])
           .hole(0.080357)
           )

# Combine the plate and holes into a single object
corner_brace = plate.cut(holes)

# Export the object as an STL file
corner_brace.val().exportStl("ToT.stl")