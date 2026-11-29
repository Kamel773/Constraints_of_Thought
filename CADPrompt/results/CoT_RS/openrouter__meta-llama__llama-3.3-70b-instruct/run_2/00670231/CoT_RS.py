from cadquery import cq

def create_rectangle_with_hole():
    # Create a rectangle with a length of 0.9 units, a width of 1.5 units, and a height of 0.75 units
    rect = cq.Workplane("XY").rect(0.9, 1.5).extrude(0.75)
    
    # Add a circular hole with a diameter of 0.45 units in the middle of the rectangle
    # The hole is slightly closer to the left side, offset by 0.075 units from the center towards the left
    hole = cq.Workplane("XY").move(-0.075, 0).circle(0.225).extrude(0.75)
    
    # Subtract the hole from the rectangle
    result = rect.cut(hole)
    
    return result

result = create_rectangle_with_hole()
result.val().exportStl("CoT_RS.stl")