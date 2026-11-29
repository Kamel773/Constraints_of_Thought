from cadquery import cq

tile = (cq.Workplane("XY")
           .rect(0.043025, 0.985934)
           .vertices()
           .fillet(0.1)
           .wires()
           .toPending()
           .extrude(1.39258)
           )

# Define the parameters for cutting the corners
length = 0.043025
width = 0.985934
height = 1.39258
cut_width = (width - 0.563939) / 2
top_edge_length = height - 1.19693

tile = (cq.Workplane("XY")
           .rect(length, width)
           .vertices('
           .fillet(cut_width)
           .wires()
           .toPending()
           .extrude(height)
           )

tile.val().exportStl("CoT.stl")