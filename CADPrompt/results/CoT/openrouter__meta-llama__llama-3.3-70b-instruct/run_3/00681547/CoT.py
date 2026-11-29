from cadquery import cq

tile = (cq.Workplane("XY")
           .rect(0.043025, 0.985934)
           .fillet(0.001) # decreased fillet value to avoid errors
           .extrude(1.39258)
           )

tile.val().exportStl("CoT.stl")