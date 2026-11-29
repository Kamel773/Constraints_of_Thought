from cadquery import cq

def create_part():
    # Create a rectangular base plate with specified dimensions.
    length = 1.5
    width = 0.40625
    height = 0.023438
    rectangle = cq.Workplane("XY").rect(length, width)
    
    # Extrude the rectangle to create a 3D object.
    part = rectangle.extrude(height)
    
    # Create three small cylindrical holes with specified diameter.
    diameter = 0.046875
    hole1 = cq.Workplane("XY").circle(diameter/2).extrude(height)
    hole2 = cq.Workplane("XY").circle(diameter/2).extrude(height)
    hole3 = cq.Workplane("XY").circle(diameter/2).extrude(height)
    
    # Position one hole centered along the width near one end of the rectangle.
    hole1 = hole1.translate((length/2 - 0.242188, 0, 0))
    
    # Position the other two holes symmetrically near the opposite end of the rectangle.
    hole2 = hole2.translate((0.242228 - length/2, width/2 - 0.039062, 0))
    hole3 = hole3.translate((0.242228 - length/2, -width/2 + 0.039062, 0))
    
    # Apply side padding to the holes.
    side_padding = 0.048699
    hole1 = hole1.translate((0, side_padding, 0))
    hole2 = hole2.translate((0, -side_padding, 0))
    hole3 = hole3.translate((0, -side_padding, 0))
    
    # Apply width padding to the holes.
    width_padding = 0.039062
    hole1 = hole1.translate((0, 0, 0))
    hole2 = hole2.translate((0, 0, 0))
    hole3 = hole3.translate((0, 0, 0))
    
    # Cut the holes from the part.
    part = part.cut(hole1)
    part = part.cut(hole2)
    part = part.cut(hole3)
    
    # Translate the entire part to align the base with the origin in the Z-axis.
    part = part.translate((0, 0, -height/2))
    
    return part

def main():
    part = create_part()
    part.val().exportStl("Const.stl")

if __name__ == '__main__':
    main()