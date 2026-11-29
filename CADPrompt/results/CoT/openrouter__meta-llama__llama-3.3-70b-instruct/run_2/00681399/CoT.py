from cadquery import cq

# Create a square with dimensions 0.990099 units in length and 0.415842 units in width, and extrude it to a height of 0.990099 units to form the square block
result = (cq.Workplane("XY").rect(0.990099, 0.415842).extrude(0.990099)

# On the center of the top surface of this block, sketch a circle and perform a negative extrusion to create a circular hole with a diameter of 0.471867 units
      .faces(">Z").workplane().circle(0.471867 / 2).cutThruAll()

# Next, sketch an annulus on the same surface where the inner circle matches the diameter of the hole
      .faces(">Z").workplane().circle(0.517113 / 2).circle(0.471867 / 2).extrude(0.334158)

# Adjust the entire assembly to be centered and slightly raised by translating it by (0, -0.207921, 0.025308) units
      .translate((0, -0.207921, 0.025308)))

# Save the output with.val().exportStl("CoT.stl")
result.val().exportStl("CoT.stl")