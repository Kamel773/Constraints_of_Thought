from cadquery import cq

def create_part():
    # Define the rectangle
    plate = cq.Workplane("XY").rect(1.5, 0.017559).extrude(0.546823)
    
    # Define the holes
    holes = [
        cq.Workplane("XY").circle(0.301003 / 2).extrude(0.546823),
        cq.Workplane("XY").circle(0.301003 / 2).extrude(0.546823),
        cq.Workplane("XY").circle(0.301003 / 2).extrude(0.546823)
    ]
    
    # Position the holes
    holes[0] = holes[0].translate((0.446488, 0.050167, 0))
    holes[1] = holes[1].translate((0.446488 + 0.301003 + 0.050167, 0.050167, 0))
    holes[2] = holes[2].translate((0.446488 + 2 * (0.301003 + 0.050167), 0.050167, 0))
    
    # Cut the holes from the plate
    for hole in holes:
        plate = plate.cut(hole)
    
    # Rotate the part 180 degrees around the Z-axis
    plate = plate.rotate((0, 0, 0), (0, 0, 1), 180)
    
    return plate

result = create_part()
result.val().exportStl("ToT.stl")