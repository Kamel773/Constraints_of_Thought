from cadquery import cq

# Create a new CadQuery assembly
result = cq

# Create the base rectangle
base = cq.Workplane("XY").rect(0.337772, 0.75).extrude(0.021792)

# Create the smaller rectangle to subtract from the center
small_rect = cq.Workplane("XY").rect(0.337772 - 2 * 0.01816, 0.75 - 2 * 0.01816).extrude(0.021792)

# Subtract the smaller rectangle from the base
u_shape = base.cut(small_rect)

# Fillet the U-shaped sketch
final_shape = u_shape.faces("<Z").fillet(0.001)

# Extrude is not needed here as we are working with a 3D object, not a 2D sketch.
# Instead, we can directly export the final shape as an STL file
final_shape.val().exportStl("CoT.stl")