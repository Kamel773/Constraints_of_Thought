from cadquery import cq

def create_part():
    # Create the main rectangle
    main_rect = (cq.Workplane("XY")
                   .rect(0.231564, 0.028954)
                   .extrude(0.926255))

    # Create the smaller rectangle for the hole
    hole_rect = (cq.Workplane("XY")
                  .rect(0.057886, 0.0072385)
                  .translate((0, 0, 0.005463))
                  .extrude(-0.479215))

    # Subtract the hole from the main rectangle
    part = main_rect.cut(hole_rect)

    # Translate the part to the desired position
    part = part.translate((-0.050509, -0.014477, 0.286873))

    return part

# Create and export the part
result = create_part()
result.val().exportStl("ToT.stl")