from cadquery import cq

# Step 1: Sketch an equilateral triangle with each side measuring 0.929516 units, pointing downwards.
result = (cq.Workplane("XY")
    .polygon(3, 0.929516)
    .translate([0, -0.929516/2, 0]) # Move to the bottom of the triangle
    .circle(0.619677/2).extrude(-0.01, combine=False) # Cut out the semicircle
    .combine(
           True
       )
    .extrude(0.3) # Extrude to the desired height
      )

# Save the result as an STL file
result.val().exportStl("MCTS.stl")