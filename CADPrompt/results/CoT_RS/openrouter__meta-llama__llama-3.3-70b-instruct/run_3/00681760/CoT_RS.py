from cadquery import cq

def create_tiered_object():
    # Define the rectangle
    rect = cq.Workplane("XY").rect(0.525, 0.75).extrude(0.1125)
    
    # Create a sketch of an isosceles trapezium
    trap = (cq.Workplane("XY")
            .moveTo(0, 0.3/2)
            .lineTo(0.525, 0.3/2)
            .lineTo(0.525, 0.525-0.3/2)
            .lineTo(0, 0.525-0.3/2)
            .close()
            .extrude(0.1125)
           )
    
    # Attach the smaller base of the trapezium to one of the longer edges of the rectangle
    # Translate the trapezium to align properly with the rectangle
    assembled = rect.union(trap.translate((0, -0.75/2 + 0.3/2, 0)))
    
    # Extrude the entire sketch by the width of the rectangle
    tiered_object = assembled.translate((0, 0, 0.1125)).union(assembled)
    return tiered_object

tiered_object = create_tiered_object()
tiered_object.val().exportStl("CoT_RS.stl")