import cadquery as cq
# Define the diameter and height of the heart-shaped object
pedido_diameter = 0.374906
pedido_height = 0.1875
# Create a new CadQuery workplane
result = cq.Workplane('XY')
# Define the circle in the 2D sketch
circle = result.moveTo(pedido_diameter/2, pedido_diameter*2 - 0.187124).circle(pedido_diameter/2)
# Define the custom polygon in the 2D sketch
polygon = result.moveTo(0, 0).lineTo(0, pedido_diameter).lineTo((pedido_diameter*0.7) + 0.01883 - 0.0001, pedido_diameter)
# Combine the circle and polygon to form the heart shape
heart_shape = circle.combine(polygon)
# Extrude the combined 2D shape to the specified height
result = heart_shape.extrude(pedido_height)
# Translate the 3D model to center it vertically
result = result.translate((0, 0, -pedido_height/2))
# Export the final solid as an STL file
result.val().exportStl("MCTS_with_CoT.stl")