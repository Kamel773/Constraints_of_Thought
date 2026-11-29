from cadquery import cq

diameter = 0.374906
height = 0.1875
radius = diameter / 2

# Sketch a circle with the specified radius and center, and a custom polygon defined by the given points, combining them to form the heart shape.
result = (cq.Workplane("XY")
          .moveTo(diameter/2, diameter*2 - 0.187124)
          .circle(radius)
          .moveTo(0, 0)
          .lineTo(0, diameter)
          .lineTo((diameter*0.7) + 0.01883 - 0.0001, diameter)
          .close()
          # Extrude the combined heart shape to the specified height of 0.1875 units.
          .extrude(height)
          # Translate the extruded heart shape to center it vertically around the mid-point of its height.
          .translate((0, 0, -height/2)))

result.val().exportStl("MCTS.stl")