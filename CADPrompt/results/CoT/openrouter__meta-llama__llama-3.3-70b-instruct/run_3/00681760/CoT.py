from cadquery import cq


def create_tiered_object():
    # Create a rectangle with dimensions 0.525 units in length, 0.75 units in width, and 0.1125 units in height
    rect = cq.Workplane('XY').rect(0.525, 0.75).extrude(0.1125)
    
    # Create a sketch of an isosceles trapezium where the longer base is equal to the rectangle's length (0.525 units) and the shorter base is 0.3 units
    trap = (cq.Workplane('XY')
           .moveTo(-0.2625, 0.1125)
           .lineTo(0.2625, 0.1125)
           .lineTo(0.15, -0.1125)
           .lineTo(-0.15, -0.1125)
           .close()
           )
    
    # Attach the smaller base of the trapezium to one of the longer edges of the rectangle
    trap = trap.translate((0, 0.375))
    assembly = rect.union(trap.extrude(0.75))
    
    # Adjust the position of the trapezium by translating it so that it aligns properly with the rectangle
    result = assembly.val().exportStl("CoT.stl")
    return result

result = create_tiered_object()
print(result)