from cadquery import cq

diameter = 0.374906
height = 0.1875

# Sketch a circle centered at the calculated coordinates with the specified radius and a custom polygon defined by the given points.
result = (cq.Workplane("XY")
         #.circle(diameter/2).center(0, 0)
         .polygon([(0,0), (0,diameter), ((diameter*.7) + 0.01883 - 0.0001, diameter)])
         # Combine the circle and polygon to form a single, unified 2D shape.
         .consolidate()
         # Extrude the unified 2D shape to the specified height of 0.1875 units.
         .extrude(height)
         # Translate the resulting 3D model to center it vertically
         .translate((0, 0, -height/2)))

result.val().exportStl("MCTS.stl")