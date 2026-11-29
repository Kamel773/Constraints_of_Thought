from cadquery import cq

# Create a new CadQuery assembly
plate = (cq.Workplane("XY")
            .rect(1.16102, 0.0729)
            .extrude(1.5)
            # Cut out two small symmetric holes
            .faces("+Z")
            .fillet(0.01)
            .workplane(offset=0.595655)
            .circle(0.0364495).extrude(-1.5)
            .workplane(offset=0.595655)
            .transformed(offset=(0.252909 -0.58101, 0, 0))
            .circle(0.0364495).extrude(-1.5)
            .workplane(offset=0.595655)
            .transformed(offset=(0.58101 - 0.127776, 0, 0))
            .circle(0.0364495).extrude(-1.5)
            )

# Save the plate as an STL file
plate.val().exportStl("CoT.stl")