from cadquery import cq

tile = (cq.Workplane("XY")
          .rect(0.043025, 0.985934)
          .extrude(1.39258)
          .faces("<Z")
          .fillet(0.1)
          .edges("<X")
          .fillet(0.1)
       )

tile_val = tile.val()

tile_val.exportStl("CoT_RS.stl")