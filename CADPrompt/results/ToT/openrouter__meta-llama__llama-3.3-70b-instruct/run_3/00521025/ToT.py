from cadquery import cq

def create_prism():
    # Create a rectangular prism
    s = cq.Workplane("XY").rect(1, 0.1).extrude(1.25)
    # Extrude the rectangle slightly
    s = s.faces(">Z").fillet(0.01)
    # Create a rectangular hole
    hole = cq.Workplane("XY").rect(0.5, 0.1).extrude(0.075)
    # Position the hole
    s = s.cut(hole.translate((0.25, 0, 0.25)))
    # Translate the entire structure
    s = s.translate((0.5, 0, 0))
    return s

# Save the output as an STL file
result = create_prism().val()
result.exportStl("ToT.stl")