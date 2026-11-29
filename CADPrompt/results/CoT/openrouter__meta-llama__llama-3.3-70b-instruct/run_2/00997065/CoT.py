from cadquery import cq

# Create a new CadQuery assembly
assembly = cq.Assembly()

# Create the top profile of the object
profile = (cq.Sketch()
             .rect(1.1056, 1.22951)
             .edges('
             ).fillet(0.1)
             )

# Add two small rectangles to the left and right edges of the square
profile = (profile
             .rect(-0.5*1.76342, -0.5*1.22951 + 0.5*0.368852, 1.76342, 0.368852)
             .rect(0.5*1.1056 - 0.5*1.76342, -0.5*1.22951 + 0.5*0.368852, 1.76342, 0.368852)
             )

# Extrude the entire sketch to a depth of 0.122951 units
obj = (cq.Workplane('XY')
         .placeSketch(profile)
         .extrude(0.122951)
         )

# Save the output as an STL file
obj.val().exportStl('CoT.stl')