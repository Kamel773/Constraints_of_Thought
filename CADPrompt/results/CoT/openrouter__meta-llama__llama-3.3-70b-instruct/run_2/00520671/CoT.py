from cadquery import cq

def create_cylinder_cutout():
    # Create the first cylinder
    cylinder1 = cq.Workplane("XY").circle(0.75).extrude(0.06)
    
    # Create the second cylinder
    cylinder2 = (cq.Workplane("XY")
                   .circle(0.375)
                   .extrude(0.375))
    
    # Create the rectangle to be cut off
    rectangle = (cq.Workplane("XY")
                  .rect(0.21, 0.45)
                  .extrude(-0.06))
    
    # Position the rectangle on the right side of the second cylinder
    # with a padding of 0.12 units from the edge of the first cylinder
    rectangle = rectangle.translate((0.75 / 2 + 0.12 + 0.21 / 2, 0, 0))
    
    # Cut off the rectangle from the first cylinder
    result = cylinder1.cut(rectangle)
    
    # Combine the first cylinder with the second cylinder
    result = result.union(cylinder2)
    
    return result

result = create_cylinder_cutout()
print(result.val().exportStl("CoT.stl"))