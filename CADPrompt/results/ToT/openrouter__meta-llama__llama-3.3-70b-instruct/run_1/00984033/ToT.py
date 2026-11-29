from cadquery import cq

def create_rectangular_plate():
    # Define the rectangle
    rect = cq.Workplane("XY").rect(1.5, 0.017559).extrude(0.546823)
    
    # Define the circular holes
    hole_diameter = 0.301003
    hole1 = cq.Workplane("XY").circle(hole_diameter/2).extrude(-0.546823)
    hole1 = hole1.translate((0.446488, 0.050167, 0))
    
    hole2 = hole1.translate((hole_diameter + 0.050167, 0, 0))
    hole3 = hole2.translate((hole_diameter + 0.050167, 0, 0))
    
    # Cut out the holes from the rectangle
    result = rect.cut(hole1).cut(hole2).cut(hole3)
    
    # Rotate the final part 180 degrees around the Z-axis
    result = result.rotate((0,0,1), (0,0,0), 180)
    
    return result

result = create_rectangular_plate()
result.val().exportStl("ToT.stl")