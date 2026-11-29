from cadquery import cq

def create_grooved_rectangle():
    # Create the initial rectangle
    rect = cq.Workplane("XY").rect(1.05, 0.375).extrude(0.9)

    # Create the smaller rectangles
    small_rect = cq.Workplane("XY").rect(0.6, 0.15)

    # Attach the smaller rectangles to the left and right sides of the initial rectangle
    left_side = rect.faces("<X").workplane().moveTo(-0.225, 0).moveTo(-0.525, 0).center(0.6, 0.15).rect(0.6, 0.15).cutThruAll()
    right_side = rect.faces(">X").workplane().moveTo(0.225, 0).moveTo(0.525, 0).center(0.6, 0.15).rect(0.6, 0.15).cutThruAll()

    # Extrude the smaller rectangles to the same height of 0.9 units, but in the opposite direction
    grooved_rect = left_side.faces("<Z").workplane().moveTo(-0.225, 0).moveTo(-0.525, 0).center(0.6, 0.15).rect(0.6, 0.15).extrude(-0.9)
    grooved_rect = right_side.faces("<Z").workplane().moveTo(0.225, 0).moveTo(0.525, 0).center(0.6, 0.15).rect(0.6, 0.15).extrude(-0.9)

    # Combine the two sides
    result = grooved_rect.union(right_side)

    return result

grooved_rect = create_grooved_rectangle()
grooved_rect.val().exportStl("CoT_RS.stl")