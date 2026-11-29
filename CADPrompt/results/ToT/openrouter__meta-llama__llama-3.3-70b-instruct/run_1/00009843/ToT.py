from cadquery import cq

def create_3d_object():
    # Create the first rectangle
    rect1 = (cq.Workplane("XY")
               .rect(1.40217, 0.062517)
               .extrude(0.75)
              )

    # Create the second rectangle on top of the first one
    rect2 = (cq.Workplane("XY")
               .rect(1.27174, 0.103421)
               .extrude(0.75)
               .translate((0, 0, 0.75))
              )

    # Create the isosceles trapezoid on top of the second rectangle
    trap = (cq.Workplane("XY")
             .moveTo(0.5 * (1.33696 - 1.27174) / 2, 0)
             .line(1.33696, 0)
             .line(0, 0.75)
             .line(-1.33696 + (1.33696 - 1.27174) * 0.5, 0)
             .close()
             .extrude(0.062517 / 2, both=True)
             .rotate((0, 0, 0), (0, 0, 1), 72)
             .translate((0, 0, 1.5))
            )

    # Combine the three parts into one object
    obj = rect1.union(rect2).union(trap)

    return obj

obj = create_3d_object()
obj.val().exportStl("ToT.stl")