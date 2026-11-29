from cadquery import cq

# Create a sketch of a long rectangle
rect = cq.Workplane('XY').rect(0.051687, 0.120604).extrude(0.75)

# Create a sketch of an isosceles trapezium
trap_base = 0.051687
trap_top = 0.08  # Assuming the top length of the trapezium is 0.08 units
trap_height = 0.060604  # Assuming the height of the trapezium is 0.060604 units
trap = (cq.Workplane('XY')
       .moveTo(trap_base/2, -trap_height/2)
       .lineTo(-trap_base/2, -trap_height/2)
       .lineTo(-trap_top/2, trap_height/2)
       .lineTo(trap_base/2, trap_height/2)
       .close()).extrude(0.75)

# Combine the rectangle and trapezium
combined = rect.union(trap)

# Save the result as an STL file
combined.val().exportStl("CoT.stl")