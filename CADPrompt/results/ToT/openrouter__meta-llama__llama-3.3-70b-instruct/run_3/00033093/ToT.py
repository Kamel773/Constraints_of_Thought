from cadquery import cq

def create_plate():
    # Create a rectangle with the given dimensions
    plate = (cq.Workplane("XY")
              .rect(1.16102, 0.0729)
              .extrude(1.5))

    # Cut out two small symmetric holes
    hole_diameter = 0.072899
    hole1_x = 0.252909
    hole2_x = 1.16102 - 0.127776
    hole_y = 0.595655

    hole1 = (cq.Workplane("XY")
             .moveTo(hole1_x, 0)
             .circle(hole_diameter / 2)
             .extrude(-1.5))

    hole2 = (cq.Workplane("XY")
             .moveTo(hole2_x, 0)
             .circle(hole_diameter / 2)
             .extrude(-1.5))

    # Cut the holes out of the plate
    plate = plate.cut(hole1)
    plate = plate.cut(hole2)

    return plate

plate = create_plate()
result = plate.val().exportStl("ToT.stl")