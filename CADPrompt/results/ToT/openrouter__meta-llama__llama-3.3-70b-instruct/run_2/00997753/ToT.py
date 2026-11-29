from cadquery import cq

# Create a new CADQuery assembly
assembly = cq

# Create a sketch of a square with rounded corners
outer_square = cq.Sketch()
outer_square.rect(1.5, 1.5)
outer_square = outer_square.fillet(0.157235, [[0, 1], [1, 1], [1, 0], [0, 0]])

# Extrude the sketch to a height of 0.655147 units
outer_extrude = outer_square.extrude(0.655147)

# Create a sketch of an inner square with rounded corners on the top surface of the extruded object
inner_square = cq.Sketch()
inner_square.rect(1.44759, 1.44759)
inner_square = inner_square.fillet(0.13103, [[0, 1], [1, 1], [1, 0], [0, 0]])

# Negatively extrude the inner square by 0.655147 units
inner_extrude = inner_square.extrude(-0.655147)

# Combine the outer extrude and inner extrude to form the mold
mold = outer_extrude.cut(inner_extrude)

# Translate the mold vertically by half the height of the extrusion
mold = mold.translate((0, 0, 0.655147 / 2))

# Export the mold as an STL file
mold.val().exportStl("ToT.stl")