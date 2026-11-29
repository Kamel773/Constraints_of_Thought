from cadquery import cq

def create_rectangular_prism():
    # Create a new CAD query workspace
    s = cq.Workplane("XY").rect(0.75, 0.06429).extrude(0.03929)
    # Position the prism such that its center aligns with the origin
    s = s.translate((0, 0, -0.03929 / 2)).translate((-0.75 / 2, -0.06429 / 2, 0))
    return s

# Save the prism as an STL file
assembly = create_rectangular_prism()
result = assembly.val()
result.exportStl("ToT.stl")