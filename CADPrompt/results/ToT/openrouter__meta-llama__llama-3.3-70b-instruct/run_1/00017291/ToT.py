import cadquery as cq

cq.Workplane("XY").box(0.747683, 0.747683, 0.747683).val().exportStl("cube.stl")

cq.Workplane("XY").rect(0.498375, 0.498375).extrude(0.747683).val().exportStl("triangle.stl")

# To position the triangular prism such that two of its edges align with the edges of the cube,
# we need to create an assembly. However, CadQuery does not directly support assemblies.
# Instead, we can use the 'union' method to combine the two shapes into one.

# Create the cube
cube = cq.Workplane("XY").box(0.747683, 0.747683, 0.747683)

# Create the triangular prism
triangle = (cq.Workplane("XY")
             .polygon(3, 0.498375)  # Create an equilateral triangle with side length 0.498375
             .extrude(0.747683))

# Position the triangular prism to align with the cube
combined = cube.union(triangle.translate((0.124654, 0.124654, 0)))

# Export the combined shape as an STL file
combined.val().exportStl("ToT.stl")