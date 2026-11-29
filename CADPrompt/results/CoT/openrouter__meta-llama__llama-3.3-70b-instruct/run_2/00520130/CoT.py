from cadquery import cq

def create_grooved_rectangle():
    # Create the main rectangle
    main_rect = (cq.Workplane("XY")
                    .rect(1.05, 0.375)
                    .extrude(0.9))

    # Create the smaller rectangles
    small_rect_left = (cq.Workplane("XY")
                        .moveTo(-0.525, -0.1875)
                        .rect(0.6, 0.15)
                        .extrude(-0.9))

    small_rect_right = (cq.Workplane("XY")
                         .moveTo(0.525 - 0.6, -0.1875)
                         .rect(0.6, 0.15)
                         .extrude(-0.9))

    # Combine the main rectangle and the smaller rectangles
    grooved_rect = main_rect.union(small_rect_left).union(small_rect_right)

    return grooved_rect

result = create_grooved_rectangle()
print(result.val().exportStl("CoT.stl"))