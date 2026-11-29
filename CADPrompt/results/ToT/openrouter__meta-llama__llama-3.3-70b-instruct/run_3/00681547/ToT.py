from cadquery import cq

tile = (cq.Workplane("XY")
          .rect(0.043025, 0.985934)
          .extrude(1.39258)
          .faces('>Z')
          .fillet(0.01)  # Reduced fillet radius
          .cut(
               cq.Workplane("XY")
              .moveTo(0, 0.985934)
              .lineTo(0.043025/2 - (0.985934 - 0.563939)/2, 0.985934)
              .lineTo(0.043025/2 - (0.985934 - 0.563939)/2, 0)
              .close()
           )
          .cut(
               cq.Workplane("XY")
              .moveTo(0.043025, 0.985934)
              .lineTo(0.043025 - (0.043025/2 - (0.985934 - 0.563939)/2), 0.985934)
              .lineTo(0.043025 - (0.043025/2 - (0.985934 - 0.563939)/2), 0)
              .close()
           )
       )

tile.val().exportStl("ToT.stl")