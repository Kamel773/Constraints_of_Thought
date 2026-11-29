from cadquery import cq

tile = (cq.Workplane("XY")
          .rect(0.043025, 0.985934)
          .vertices()
          .fillet(0.1)
          .wires()
          .toPending()
          .extrude(1.39258)
          .faces(">Z")
          .fillet(1.19693)
          .cut(cq.Workplane("XY")
                .rect(043025 - (0.985934 - 0.563939) / 2, (0.985934 -0.563939) / 2)
                .extrude(1.39258))
           )

tile.val().exportStl("CoT_RS.stl")