from cadquery import cq

# Create the base rectangle
base = cq.Workplane("XY").rect(0.337772, 0.75).extrude(0.021792)

# Create the smaller rectangle to subtract from the base
small_rect = cq.Workplane("XY").rect(0.337772 - 2*0.01816, 0.75 - 2 * 0.01816).extrude(0.021792)

# Subtract the smaller rectangle from the base to form the "U" shape
u_shape = base.cut(small_rect)

# Fillet the edges of the U shape
u_shape = u_shape.edges().fillet(0.001)

# Extrude the "U" shaped sketch by a small amount to create the 3D object
obj = u_shape.faces("+Z").extrude(0.01)

# Save the object as an STL file
obj.val().exportStl("CoT.stl")