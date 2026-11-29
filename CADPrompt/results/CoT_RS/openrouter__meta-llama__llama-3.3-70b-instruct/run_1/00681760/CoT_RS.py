from cadquery import cq

def create_tiered_object():
    # Create a rectangle with dimensions 0.525 units in length,0.75units in width, and 0.1125 units in height
    rect = cq.Workplane('XY').rect(0.525, 0.75).extrude(0.1125)
    
    # Create a sketch of an isosceles trapezium
    trap = (cq.Workplane('XY')
            .moveTo(0, 0.225)
            .lineTo(0.525, 0.225)
            .lineTo(0.525, -0.075)
            .lineTo(0, -0.075)
            .close()
            .extrude(0.1125))
    
    # Attach the smaller base of the trapezium to one of the longer edges of the rectangle
    combined = rect.union(trap.translate((0, -0.375, 0)))
    
    # Extrude this entire sketch by the width of the rectangle (0.75units) to form the 3D object
    result = combined
    
    return result

result = create_tiered_object()
result.val().exportStl("CoT_RS.stl")