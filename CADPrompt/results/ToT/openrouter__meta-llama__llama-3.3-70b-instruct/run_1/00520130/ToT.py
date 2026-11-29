from cadquery import cq

def create_grooved_rectangle():
    # Create the main rectangle
    main_rect = (cq.Workplane("XY")
                  .rect(1.05, 0.375)
                  .extrude(0.9))

    # Create the smaller rectangles for the grooves
    groove_rect = (cq.Workplane("XY")
                   .rect(0.6, 0.15)
                   .extrude(-0.9))

    # Attach the smaller rectangles to the main rectangle
    left_groove = main_rect.faces("<X").workplane().moveTo(-0.525, 0).moveTo(0, -0.1875).rect(0.6, 0.15).cutThruAll()
    right_groove = main_rect.faces(">X").workplane().moveTo(0.525, 0).moveTo(0, -0.1875).rect(0.6, 0.15).cutThruAll()

    # Combine the main rectangle with the grooves
    result = left_groove.union(right_groove)

    return result

result = create_grooved_rectangle()
result.val().exportStl("ToT.stl")