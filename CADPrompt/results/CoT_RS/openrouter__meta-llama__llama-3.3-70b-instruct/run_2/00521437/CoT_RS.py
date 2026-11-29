from cadquery import cq

def create_part():
    # Create the initial extruded rectangle
    plate = cq.Workplane("XY").rect(0.03547, 1.27689).extrude(0.14188)

    # Sketch two symmetric rectangles for the holes
    hole1 = cq.Workplane("XY").rect(0.03547, 0.5677508).extrude(-0.094585)
    hole2 = hole1.translate((0, (1.27689 - 0.5677508 * 2 - 0.047292), 0))

    # Position the holes on the plate
    plate = plate.faces("+Z").workplane().moveTo(0.03547/2 + 0.03547/2, (1.27689 - 0.5677508)/2).rect(0.03547, 0.5677508).cutThruAll()
    plate = plate.faces("+Z").workplane().moveTo(0.03547/2 + 0.03547/2, (1.27689 - 0.5677508)/2 + 0.5677508 + 0.047292).rect(0.03547, 0.5677508).cutThruAll()

    # Translate the final part
    plate = plate.translate((0, 0.111555, 0.14188/2))

    return plate

result = create_part()
result.val().exportStl("CoT_RS.stl")