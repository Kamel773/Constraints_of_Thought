from cadquery import cq

def create_square_with_hole():
    # Create a square sketch
    square = cq.Workplane('XY').rect(1.5, 1.5)
    # Extrude the square to create a 3D object
    square = square.extrude(0.1125)
    # Create a hole in the center of the square
    hole = cq.Workplane('XY').circle(0.075).extrude(0.1125)
    # Subtract the hole from the square
    result = square.cut(hole)
    return result

result = create_square_with_hole()
print(result.val().exportStl('CoT.stl'))