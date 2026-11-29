from cadquery import cq

tile = (cq.Workplane("XY")
           .rect(0.043025, 0.985934)
           .vertices()
           .fillet(0.1)
           .wires()
           .toPending()
           .extrude(1.39258)
           )

top_edge_length = 1.39258 - 1.19693

cut_width = (0.985934 - 0.563939) / 2

tile = (cq.Workplane("XY")
           .rect(0.043025, 0.985934)
           .vertices()
           .fillet(cut_width)
           .wires()
           .toPending()
           .extrude(1.39258)
           )

tile.val().exportStl("CoT.stl")