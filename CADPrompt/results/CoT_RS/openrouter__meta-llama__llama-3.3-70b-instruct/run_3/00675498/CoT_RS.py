from cadquery import cq

def create_tiered_object():
    # Create a sketch of a rectangle
    rect = cq.Workplane("XY").rect(0.75, 0.664347)
    
    # Create a sketch of a right trapezoid
    trap = (cq.Workplane("XY")
             .moveTo(0, 0)
             .lineTo(0.280836, 0)
             .lineTo(0.562673, 0.374227)
             .lineTo(0, 0.374227)
             .close()
             )
    
    # Attach the longer base of the trapezoid to one end of the rectangle
    assembly = (rect
                .union(trap.translate((0.75 - 0.562673, 0)))
                )
    
    # Extrude this entire sketch to a depth of 0.664347 units
    tiered_object = assembly.extrude(0.664347)
    
    return tiered_object

tiered_object = create_tiered_object()
tiered_object.val().exportStl("CoT_RS.stl")