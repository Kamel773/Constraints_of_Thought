from cadquery import cq

def create_3d_object():
    # Create the first rectangle
    rect1 = (cq.Workplane("XY")
                .rect(1.40217, 0.062517)
                .extrude(0.75)
                )

    # Create the second rectangle on top of the first one
    rect2 = (cq.Workplane("XY", origin=(0, 0, 0.75))
                .rect(1.27174, 0.103421)
                .extrude(0.75)
                )

    # Create the isosceles trapezoid on top of the second rectangle
    trap = (cq.Workplane("XY", origin=(0, 0, 1.5))
              .moveTo(-0.66848, -0.0517105)
              .lineTo(0.66848, -0.0517105)
              .lineTo(0.63648, 0.017)
              .lineTo(-0.63648, 0.017)
              .close()
              .extrude(0.75)
              )

    # Combine the three parts into a single object
    obj = rect1.union(rect2).union(trap)

    return obj

obj = create_3d_object()
obj.val().exportStl("ToT.stl")