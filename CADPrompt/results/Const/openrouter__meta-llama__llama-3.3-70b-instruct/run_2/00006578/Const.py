from cadquery import cq

def create_rectangular_prism():
    # Define the dimensions of the rectangular prism
    length = 1.5
    width = 1.02857
    height = 0.17143
    
    # Create the rectangular prism
    rect_prism = cq.Workplane("XY").rect(length, width).extrude(height)
    
    # Define the position of the holes
    hole1_x = 0.263507
    hole1_y = 0.219429
    hole2_x = (length - 0.263507)
    hole2_y = 0.219429
    hole3_x = 0.263507
    hole3_y = (width - 0.219429)
    hole4_x = (length - 0.263507)
    hole4_y = (width - 0.219429)
    
    # Define the diameter of the holes
    hole_diameter = 0.095635
    
    # Create the holes in the top face of the rectangular prism
    hole1 = cq.Workplane("XY").moveTo(hole1_x, hole1_y).circle(hole_diameter/2).extrude(-height)
    hole2 = cq.Workplane("XY").moveTo(hole2_x, hole2_y).circle(hole_diameter/2).extrude(-height)
    hole3 = cq.Workplane("XY").moveTo(hole3_x, hole3_y).circle(hole_diameter/2).extrude(-height)
    hole4 = cq.Workplane("XY").moveTo(hole4_x, hole4_y).circle(hole_diameter/2).extrude(-height)
    
    # Subtract the holes from the rectangular prism
    result = rect_prism - hole1 - hole2 - hole3 - hole4
    
    return result

result = create_rectangular_prism()
result.val().exportStl("Const.stl")