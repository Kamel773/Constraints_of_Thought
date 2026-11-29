from cadquery import cq

def create_square():
    # Create a square base plate with a length and width of 1.5 units.
    square_base = cq.Workplane("XY").rect(1.5, 1.5)
    
    # Extrude the square base plate to a height of 0.75 units.
    square_extruded = square_base.extrude(0.75)
    
    return square_extruded

result = create_square().val()
result.exportStl("Const.stl")