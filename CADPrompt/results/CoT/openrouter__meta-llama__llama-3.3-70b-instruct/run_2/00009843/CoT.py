from cadquery import cq


def create_3d_object():
    # Create the first rectangle
    rect1 = (cq.Workplane("XY")
              .rect(1.40217, 0.062517)
              .extrude(0.75))

    # Create the second rectangle on top of the first one
    rect2 = (cq.Workplane("XY")
              .rect(1.27174, 0.103421)
              .extrude(0.75)
              .translate((0, 0, 0.75)))

    # Create the isosceles trapezoid on top of the second rectangle
    trap = (cq.Workplane("XY")
            .moveTo(0.5 * (1.33696 - 1.27174) / 2, 0)
            .lineTo(0.5 * (1.33696 + 1.27174) / 2, 0)
            .lineTo(0.5 * (1.33696 - 1.23421) / 2 + 0.062517, 0.75)
            .lineTo(-0.5 * (1.33696 - 1.23421) / 2 + 0.062517, 0.75)
            .close()
            .extrude(0.1)  # Extrude with a non-zero value
            .translate((0, 0, 1.5)))

    # Combine the three parts into a single object
    obj = rect1.union(rect2).union(trap)
    return obj

result = create_3d_object()
result.val().exportStl("CoT.stl")