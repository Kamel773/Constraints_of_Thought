from cadquery import cq

def create_tiered_rectangle():
    # Create a sketch of a rectangle with a length of 0.475652 units, a width of 0.049547 units
    rect1 = cq.Workplane("XY").rect(0.475652, 0.049547)
    # Extrude it to a height of 0.317101 units
    rect1 = rect1.extrude(0.317101)
    
    # Create a sketch of a second rectangle with the same length of 0.475652 units but a slightly smaller width of 0.198188 units
    rect2 = cq.Workplane("XY").rect(0.475652, 0.198188)
    # This second rectangle should be centered at the same position as the original rectangle
    # and extruded by the same height of 0.317101 units
    rect2 = rect2.extrude(0.317101)
    
    # The final object should look like two rectangles placed on top of each other, 
    # with the rectangle on top being slightly narrower
    tiered_rect = rect1.union(rect2.translate((0, 0, 0.317101)))
    return tiered_rect

result = create_tiered_rectangle()
result.val().exportStl("CoT_RS.stl")