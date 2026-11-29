from cadquery import cq

def create_3d_object():
    # Sketch a square in the X-Y plane with dimensions 0.75 units by 0.75 units
    s = cq.Workplane("XY").rect(0.75, 0.75)
    # Extrude it along the Z-axis to a height of 0.25 units
    base = s.extrude(0.25)
    # Sketch another square at the top-right corner of the original square with dimensions approximately 0.15 units by 0.15 units
    s2 = cq.Workplane("XY").rect(0.15, 0.15).translate((0.75 - 0.15, 0.75 - 0.15, 0.25))
    # Negatively extrude this smaller square by 0.5 units
    cut = s2.extrude(-0.5)
    # Create the final object by subtracting the cut from the base
    obj = base.cut(cut)
    return obj

# Save the output with .val().exportStl("CoT.stl")
result = create_3d_object().val().exportStl("CoT.stl")