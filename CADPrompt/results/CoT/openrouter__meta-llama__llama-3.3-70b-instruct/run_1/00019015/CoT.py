from cadquery import Workplane, Assembly, Plane

# Create a cylinder
result = Workplane("XY").cylinder(0.468766,0.65929)

# Create a rectangular prism
prism = Workplane("XY").rect(1.5, 0.1875).extrude(0.075)

# Position the rectangular prism on top of the cylinder
combined = result.union(prism.translate((0, 0,0.468766)))

# Save the result to an STL file
combined.val().exportStl("CoT.stl")