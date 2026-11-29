from cadquery import cq

# Create a 3D box with the specified dimensions
box = (cq.Workplane("XY")
       .rect(0.70588, 0.40809)
       .extrude(0.22059)
       # Fillet the vertical edges with a radius of 0.08 units
       .fillet(0.08)
      )

# Since we are only creating a single part, we can directly export it as STL
box.val().exportStl("CoT.stl")