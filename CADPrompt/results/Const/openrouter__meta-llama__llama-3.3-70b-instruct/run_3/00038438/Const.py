from cadquery import cq

# Define the length and width of the rhombus
length = 0.375
width = 0.11438
height = 0.75

# Create a rhombus base
rhombus_base = cq.Workplane("XY").rect(length, width, centered=True)

# Extrude the rectangle to create a 3D solid before fillet
extruded_rhombus_base = rhombus_base.extrude(height)

# Fillet the edges of the solid
filleted_rhombus_base = extruded_rhombus_base.fillet(0.05)

# Export the result as an STL file
filleted_rhombus_base.val().exportStl("Const.stl")