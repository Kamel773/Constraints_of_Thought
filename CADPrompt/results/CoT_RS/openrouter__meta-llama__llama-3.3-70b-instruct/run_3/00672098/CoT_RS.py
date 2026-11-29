from cadquery import cq

# Create a new CadQuery assembly
result = cq

# Create a rectangular base
base = cq.Workplane("XY").rect(0.337772, 0.75).extrude(0.021792)

# Create a smaller rectangle to subtract from the center of the base
small_rect = cq.Workplane("XY").rect(0.337772 - 2 *0.01816, 0.75 - 2 * 0.01816).extrude(0.021792)

# Subtract the smaller rectangle from the base to form the "U" shape
u_shape = base.cut(small_rect)

# Extrude the "U" shaped sketch by a small amount to create the 3D object
obj = u_shape.faces("<Z").fillet(0.001)

# Since the obj is already a 3D object after fillet, we can't use extrude directly. We need to use the faces or edges to extrude or use a different method.
obj = u_shape.faces("<Z").fillet(0.001).val()

# Save the object as an STL file
obj.exportStl("CoT_RS.stl")