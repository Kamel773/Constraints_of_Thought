from cadquery import Workplane, Assembly

# Create a new CadQuery assembly
assembly = Assembly()

# Create a 3D box with the specified dimensions
box = Workplane("XY").rect(0.70588, 0.40809).extrude(0.22059)

# Apply a fillet to the vertical edges of the box
box = box.fillet(0.08)

# Translate the box so that its base is centered at the origin
box = box.translate((-(0.70588/2), -(0.40809/2), 0))

# Export the box as an STL file
result = box.val().exportStl("CoT.stl")