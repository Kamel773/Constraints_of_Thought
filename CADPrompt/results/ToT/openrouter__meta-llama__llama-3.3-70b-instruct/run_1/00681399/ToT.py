from cadquery import cq

# Create a square with dimensions 0.990099 units in length and 0.415842 units in width
result = cq.Workplane("XY").rect(0.990099, 0.415842).extrude(0.990099)

# Sketch a circle and perform a negative extrusion to create a circular hole with a diameter of 0.471867 units
result = result.faces("top").workplane().circle(0.2359335).extrude(-0.990099)

# Sketch an annulus on the same surface where the inner circle matches the diameter of the hole
result = result.faces("top").workplane().circle(0.2585565).circle(0.2359335).extrude(0.334158)

# Adjust the entire assembly to be centered and slightly raised by translating it by (0, -0.207921, 0.025308) units
result = result.translate((0, -0.207921, 0.025308))

# Save the output with .val().exportStl("ToT.stl")
result.val().exportStl("ToT.stl")