from cadquery import cq

# Create a sketch of a circle with a diameter of 0.567213 units
result = (cq.Workplane("XY")
            .circle(0.283607).extrude(0.5625)
            .faces(">Z")
            .workplane()
            .circle(0.133011).extrude(0.1875)
            ).val().exportStl("CoT.stl")