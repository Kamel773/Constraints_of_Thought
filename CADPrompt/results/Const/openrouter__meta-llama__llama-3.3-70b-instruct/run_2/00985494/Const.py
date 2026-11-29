from cadquery import cq

# Define the dimensions of the trapezium base
length_base = 0.495408
length_top = 0.148743
height_trapezium = 0.233091
width_prism = 0.744939

# Create a trapezium base with the given dimensions
trapezium = (cq.Sketch()
               .segment((0, height_trapezium/2), (length_base/2, height_trapezium/2))
               .segment((length_base/2, height_trapezium/2), (length_base/2, -height_trapezium/2))
               .segment((length_base/2, -height_trapezium/2), (length_top/2, -height_trapezium/2))
               .segment((length_top/2, -height_trapezium/2), (-length_top/2, -height_trapezium/2))
               .segment((-length_top/2, -height_trapezium/2), (-length_base/2, -height_trapezium/2))
               .segment((-length_base/2, -height_trapezium/2), (-length_base/2, height_trapezium/2))
               .segment((-length_base/2, height_trapezium/2), (0, height_trapezium/2))
               .close())

# Extrude the trapezium base to form the prism
prism = cq.Workplane('XY').placeSketch(trapezium).extrude(width_prism)

# Center the prism
prism = prism.translate((0, 0, -width_prism/2))

# Export the solid object as an STL file
prism.val().exportStl("Const.stl")