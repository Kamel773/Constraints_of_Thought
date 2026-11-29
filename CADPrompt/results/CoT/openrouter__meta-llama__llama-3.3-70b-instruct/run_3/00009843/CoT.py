from cadquery import cq

# Create the first rectangle
result = (cq.Workplane("XY")
          .rect(1.40217, 0.062517)
          .extrude(0.75)
           )

# Create the second rectangle on top of the first one
result = (result
          .workplane(offset=0.75)
          .rect(1.27174, 0.103421)
          .extrude(0.75)
          .combine()
           )

# Create the isosceles trapezoid on top of the second rectangle
trapezoid = (cq.Workplane("XY")
            .workplane(offset=1.5)
            .move(0.062517/2 - 0.103421/2, 0)
            .line(0.5, 0.33696/2)
            .line(0, 0.75)
            .line(-0.5, 0.33696/2)
            .close()
            .extrude(0.1)
             )

# Rotate the trapezoid to achieve the desired angle
trapezoid = trapezoid.rotate((0,0,0), (0,0,1), 72)

# Combine the trapezoid with the rest of the object and export as STL
result = result.union(trapezoid)
result.val().exportStl("CoT.stl")