import cadquery as cq

# Create a long cylinder
cylinder = cq.Workplane("XY").circle(0.27226).extrude(1.23718)

# Export to STL
cylinder.val().exportStl("ToT.stl")