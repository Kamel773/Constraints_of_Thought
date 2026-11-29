from cadquery import cq

def create_cylinder():
    # Create a cylinder with a height of 0.6 units and a diameter of 1.5 units
    cylinder = cq.Workplane("XY").circle(0.75).extrude(0.6)
    
    # Shell the top face of the cylinder inward by 0.075 units
    shelled_cylinder = cylinder.faces(">Z").shell(-0.075)
    
    # Translate the cylinder so that its base is centered at the origin
    translated_cylinder = shelled_cylinder.translate((0, 0, -0.3))
    
    return translated_cylinder

result = create_cylinder()
result.val().exportStl("ToT.stl")