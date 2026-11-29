import cadquery as cq

# Create a long cylinder with specified height and radius
cylinder = cq.Workplane("XY").circle(0.27226).extrude(1.23718)

# Export as STL
cylinder.val().exportStl("ToT.stl")