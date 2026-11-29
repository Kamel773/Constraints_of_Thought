from cadquery import cq

# Step 1: Create a rectangular base
rect_base = (cq.Workplane("XY")
              .rect(0.5, 0.5)
              .extrude(0.633333)
               )

# Step 2: Create a cylindrical shape and position it at the center of the top surface of the rectangular block
cyl_shape = (cq.Workplane("XY")
             .circle(0.158333)
             .extrude(0.116667)
             .translate((0, 0, 0.633333))
              )

# Step 3: Cut out a cavity from the bottom of the rectangular block
cavity = (cq.Workplane("XY")
          .rect(0.411666, 0.411666)
          .extrude(0.533333)
          .translate((0, 0, -0.583333))
           )

# Combine all the shapes into a single workflow and perform the necessary operations
result = (rect_base
          .union(cyl_shape)
          .cut(cavity)
          .translate((0, 0, -0.633333))
           )

# Export the result as an STL file
result.val().exportStl("MCTS.stl")