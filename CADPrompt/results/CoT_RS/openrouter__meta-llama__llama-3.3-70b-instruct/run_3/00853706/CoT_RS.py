from cadquery import cq

def create_shape():
    # Create the first hexagon
    hex1 = cq.Workplane("XY").polygon(6, 1.15342).extrude(0.249723)
    
    # Create the second hexagon on top of the first one, rotated by 10 degrees
    hex2 = hex1.faces("<Z").workplane().rotate(10, 0, 0).polygon(6, 0.865066).extrude(0.199778)
    
    # Create the third hexagon on top of the second one, rotated by 20 degrees
    hex3 = hex2.faces("<Z").workplane().rotate(20, 0, 0).polygon(6, 0.576711).extrude(0.099889)
    
    # Create the triangle on top of the third hexagon, rotated by 30 degrees
    triangle = hex3.faces("<Z").workplane().rotate(30, 0, 0)
    triangle_side_length = 0.228054 * 2 / (3 ** 0.5)
    triangle = triangle.polygon(3, triangle_side_length).extrude(0.079911)
    
    # Combine all shapes into one
    result = hex1.union(hex2).union(hex3).union(triangle)
    return result

result = create_shape()
result.val().exportStl("CoT_RS.stl")