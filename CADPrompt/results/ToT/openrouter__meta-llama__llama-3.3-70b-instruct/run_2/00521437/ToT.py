from cadquery import cq

def create_part():
    # Create the base plate
    plate = (cq.Workplane("XY").rect(0.03547, 1.27689).extrude(0.14188))

    # Create the first hole
    hole1 = (cq.Workplane("XY").rect(0.03547, 0.5677508).extrude(-0.094585))
    hole1 = hole1.translate((0, (1.27689 - 0.5677508 - 0.047292) / 2, 0))

    # Create the second hole
    hole2 = (cq.Workplane("XY").rect(0.03547, 0.5677508).extrude(-0.094585))
    hole2 = hole2.translate((0, -(1.27689 - 0.5677508 - 0.047292) / 2, 0))

    # Cut the holes from the plate
    part = plate.cut(hole1).cut(hole2)

    # Center the part and translate it
    part = part.translate((0, 0.111555, -0.14188 / 2))

    return part

# Create and export the part
part = create_part()
part.val().exportStl("ToT.stl")