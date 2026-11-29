from cadquery import cq

# Create a right triangle base with specified dimensions
base_length = 1.04094
base_height = 0.465517
right_triangle_base = (cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(base_length, 0)
    .lineTo(0, base_height)
    .close()
)

# Extrude the right triangle shape to form a 3D object
extrusion_height = 0.75
extruded_shape = right_triangle_base.extrude(extrusion_height)

# Align the extruded shape to maintain right triangle properties
aligned_extruded_shape = extruded_shape.faces("<Z").fillet(0.1)

# Export the final solid object as STL
result = aligned_extruded_shape.val()
result.exportStl("Const.stl")